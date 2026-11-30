# Local video editing workspace

Free local workflow: Kdenlive for timeline editing, FFmpeg for processing,
Auto-Editor for silence removal, and faster-whisper for captions.

## Folders

- `media/`: original footage; preserve originals.
- `projects/`: editable project files.
- `exports/`: rendered deliverables.
- `captions/`: SRT subtitle files.
- `tools/`: local helper executables.

## Captions

From this folder in PowerShell:

```powershell
.venv/Scripts/python.exe scripts/transcribe_local.py media/clip.mp4
```

The first run downloads the free `base` Whisper model. Processing runs locally
on CPU with int8 precision and four threads. Use `--model small` for a larger
model, or `--language en` when you know the language. No API key is required.
Review names, punctuation, and caption timing before delivery.

## Automatic rough cuts

```powershell
./tools/auto-editor.exe media/clip.mp4 --output exports/rough-cut.mp4
```

Silence removal is a rough-cut aid; review pauses and pacing before final export.

## Editing and rendering

Open Kdenlive from the Start menu. Use proxy clips if high-resolution footage
plays slowly. FFmpeg and FFprobe are available in a fresh terminal after install.

Installed Codex skills: `remotion-best-practices`, `remotion-captions`,
`remotion-render`. They become available on the next turn. Remotion runtime
dependencies are installed per project when needed. Its free license covers
individuals and companies of up to three people; see current license terms.

Previously installed `speech` and `transcribe` skills use paid OpenAI APIs.
For free captions, use the local command above instead.

## Sources

- https://kdenlive.org/
- https://ffmpeg.org/download.html
- https://github.com/WyattBlue/auto-editor
- https://github.com/SYSTRAN/faster-whisper
- https://github.com/remotion-dev/skills
- https://www.remotion.dev/pricing
