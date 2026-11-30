import json
import os
import re
import shutil
import subprocess
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
DATA.mkdir(exist_ok=True)
app = FastAPI(title='Cutroom', docs_url='/api/docs')
pool = ThreadPoolExecutor(max_workers=1)
lock = threading.Lock()
jobs = {}
FFMPEG = shutil.which('ffmpeg') or imageio_ffmpeg.get_ffmpeg_exe()
AUTO = os.environ.get('AUTO_EDITOR_PATH') or shutil.which('auto-editor') or str(ROOT / 'tools' / 'auto-editor.exe')

def update(job_id, **values):
    with lock:
        jobs[job_id].update(values)
        (DATA / job_id / 'job.json').write_text(json.dumps(jobs[job_id]), encoding='utf-8')

def run(command, cwd):
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, errors='replace', timeout=3600)
    if result.returncode:
        (cwd / 'processing.log').write_text(result.stderr + result.stdout, encoding='utf-8')
        raise RuntimeError('Processing failed. Try a shorter video with an audible speech track.')

def process(job_id, source, pacing, captions):
    folder = source.parent
    try:
        update(job_id, status='processing', stage='Removing pauses' if pacing != 'original' else 'Preparing video')
        rough = folder / 'rough.mp4'
        if pacing == 'original':
            shutil.copyfile(source, rough)
        else:
            run([AUTO, str(source), '--output', str(rough), '--margin', '0.35s' if pacing == 'natural' else '0.15s', '--video-codec', 'libx264', '--preset', 'fast', '--no-open', '--progress', 'none'], folder)
        update(job_id, stage='Balancing audio and exporting')
        run([FFMPEG, '-y', '-i', str(rough), '-map', '0:v:0', '-map', '0:a:0?', '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-preset', 'fast', '-crf', '21', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:a', 'aac', '-movflags', '+faststart', str(folder / 'edited.mp4')], folder)
        if captions:
            update(job_id, stage='Generating captions (first use downloads a free model)')
            run([str(ROOT / '.venv' / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')), str(ROOT / 'scripts/transcribe_local.py'), str(folder / 'edited.mp4'), '--output', str(folder / 'captions.srt')], folder)
        update(job_id, status='complete', stage='Ready to review', video=f'/api/jobs/{job_id}/video', captions=f'/api/jobs/{job_id}/captions' if captions else None)
    except Exception as error:
        update(job_id, status='failed', stage='Edit stopped', error=str(error) if isinstance(error, RuntimeError) else 'The edit could not finish. Check disk space and tool installation, then try again.')

@app.get('/api/health')
def health():
    return {'status': 'ok', 'auto_editor': Path(AUTO).is_file() or bool(shutil.which(AUTO)), 'mode': 'local'}

@app.post('/api/jobs', status_code=202)
async def create_job(file: UploadFile = File(...), pacing: str = Form('natural'), captions: bool = Form(False)):
    if pacing not in {'natural', 'tight', 'original'}:
        raise HTTPException(400, 'Choose a valid pacing preset.')
    suffix = Path(file.filename or '').suffix.lower()
    if suffix not in {'.mp4', '.mov', '.mkv', '.webm'}:
        raise HTTPException(400, 'Upload an MP4, MOV, MKV or WebM video.')
    with lock:
        if sum(j['status'] in {'queued', 'processing', 'uploading'} for j in jobs.values()) >= 3:
            raise HTTPException(429, 'The local queue is full. Wait for an edit to finish.')
        job_id = uuid.uuid4().hex
        jobs[job_id] = {'id': job_id, 'name': Path(file.filename).name, 'status': 'uploading', 'stage': 'Uploading'}
    folder = DATA / job_id
    folder.mkdir()
    source = folder / ('source' + suffix)
    try:
        size = 0
        with source.open('wb') as handle:
            while chunk := await file.read(1024 * 1024):
                size += len(chunk)
                if size > 500 * 1024 * 1024:
                    raise HTTPException(413, 'Video exceeds the 500 MB local upload limit.')
                handle.write(chunk)
        if not size:
            raise HTTPException(400, 'The video is empty.')
        update(job_id, status='queued', stage='Waiting to edit')
        pool.submit(process, job_id, source, pacing, captions)
        return jobs[job_id]
    except Exception:
        with lock:
            jobs.pop(job_id, None)
        shutil.rmtree(folder, ignore_errors=True)
        raise
    finally:
        await file.close()

def get_job(job_id):
    if not re.fullmatch(r'[a-f0-9]{32}', job_id):
        raise HTTPException(404, 'Edit not found.')
    if job_id not in jobs:
        metadata = DATA / job_id / 'job.json'
        if not metadata.exists():
            raise HTTPException(404, 'Edit not found.')
        job = json.loads(metadata.read_text(encoding='utf-8'))
        if job['status'] != 'complete':
            job.update(status='failed', error='The server restarted before this edit finished. Upload again.')
        jobs[job_id] = job
    return jobs[job_id]

@app.get('/api/jobs/{job_id}')
def job_status(job_id: str):
    return get_job(job_id)

@app.get('/api/jobs/{job_id}/{asset}')
def download(job_id: str, asset: str):
    job = get_job(job_id)
    name = {'video': 'edited.mp4', 'captions': 'captions.srt'}.get(asset)
    if job['status'] != 'complete' or not name or not (DATA / job_id / name).exists():
        raise HTTPException(404, 'This output is not ready.')
    return FileResponse(DATA / job_id / name, media_type='video/mp4' if asset == 'video' else 'text/plain', filename='cutroom-' + name)

if (ROOT / 'dist').exists():
    app.mount('/', StaticFiles(directory=ROOT / 'dist', html=True), name='web')
