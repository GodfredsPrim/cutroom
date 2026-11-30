"""Create local SRT captions: .venv/Scripts/python scripts/transcribe_local.py media/clip.mp4"""
import argparse
from pathlib import Path
from faster_whisper import WhisperModel

def timestamp(seconds):
    ms = round(seconds * 1000)
    hours, ms = divmod(ms, 3600000)
    minutes, ms = divmod(ms, 60000)
    seconds, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--model", default="base")
    parser.add_argument("--language", default=None)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error("Input file does not exist")
    output = args.output or Path("captions") / (args.input.stem + ".srt")
    if output.exists():
        parser.error(f"Output already exists: {output}")
    model = WhisperModel(args.model, device="cpu", compute_type="int8", cpu_threads=4)
    segments, info = model.transcribe(str(args.input), language=args.language, vad_filter=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as handle:
        for index, segment in enumerate(segments, 1):
            handle.write(f"{index}\n{timestamp(segment.start)} --> {timestamp(segment.end)}\n{segment.text.strip()}\n\n")
    print(f"Saved {output}; detected language: {info.language}")
