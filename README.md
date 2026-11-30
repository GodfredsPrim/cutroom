# Cutroom

A self-hostable video editing workspace. Upload talking-head footage, remove pauses, balance audio, optionally generate SRT captions, then preview and download the MP4. React + Python, with no required paid AI API.

## Run locally

Requires Node.js 22+, Python 3.12, FFmpeg and Auto-Editor.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
npm ci
npm run build
.venv/Scripts/python.exe -m uvicorn backend.app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. For frontend development, run `npm run dev` in a second terminal and open http://127.0.0.1:5173.

On Linux/macOS use `.venv/bin/python` instead of `.venv/Scripts/python.exe`.

Install FFmpeg from https://ffmpeg.org/download.html and Auto-Editor from https://auto-editor.com/installing . Put Auto-Editor on PATH, set `AUTO_EDITOR_PATH` to its executable, or on Windows place it at `tools/auto-editor.exe`.

## Current capabilities

- MP4, MOV, MKV and WebM uploads up to 500 MB.
- Natural, tight or original pacing.
- H.264/AAC export and audio loudness normalization.
- Optional local Whisper SRT subtitles, generated against the edited video.
- Live job status, video preview, downloads and retry after failure.
- One processing worker and at most three active uploads/jobs.

First caption use downloads the free `base` Whisper model. Captions are separate SRT files, not burned-in or word-animated captions. Review generated text. No automatic highlight selection, face tracking or vertical reframing is implemented yet. Videos without audible speech may not suit pause removal.

## Local-first release

This is a single-user local MVP, not a public multi-tenant deployment. Keep the server bound to localhost. Public operation still requires authentication, upload validation/duration and resolution limits, resource isolation, per-user ownership, cancellation, retention/deletion, monitoring and a durable queue. Job IDs are not an authorization mechanism.

Uploads and results persist in `data/`, excluded from Git. Processing has a one-hour timeout per stage; restarting interrupts queued jobs. Completed jobs remain accessible by their ID. Refreshing the UI starts a new editing session.

## Open source

Application source is MIT licensed. Third-party tools, codecs, models and fonts keep their own licenses; the application license does not relicense them. Remotion runtime is not a dependency of this release. No footage, executable tools, API keys or local Python environment is committed.

See [WORKSPACE.md](WORKSPACE.md) for the original editing workstation setup.
