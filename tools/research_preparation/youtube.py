import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlparse, parse_qs

VIDEO_ID = re.compile(r"^[a-zA-Z0-9_-]{11}$")

def parse_video(url):
    p = urlparse(url)
    if p.scheme != "https" or p.username or p.password or p.port:
        raise ValueError("Only HTTPS YouTube URLs allowed")
    if p.hostname in ("youtube.com", "www.youtube.com", "m.youtube.com") and p.path == "/watch":
        video = parse_qs(p.query).get("v", [""])[0]
    elif p.hostname == "youtu.be" and p.path.count("/") == 1:
        video = p.path[1:]
    else:
        raise ValueError("Only single YouTube videos allowed")
    if not VIDEO_ID.fullmatch(video):
        raise ValueError("Invalid video identifier")
    return video

def vtt_to_md(text, url):
    output = ["# YouTube transcript", "", f"Source: {url}", "", "## Timestamped cues", ""]
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n")):
        rows = block.splitlines()
        marker = next((i for i, line in enumerate(rows) if "-->" in line), None)
        if marker is None:
            continue
        stamp = rows[marker].split("-->")[0].strip().split()[0]
        words = re.sub(r"<[^>]*>", "", " ".join(rows[marker + 1:])).strip()
        if words:
            output.append(f"- [{stamp}] {words}")
    if len(output) == 6:
        raise ValueError("No subtitle cues available")
    return "\n".join(output) + "\n"

def acquire(url, languages="vi,en"):
    video = parse_video(url)
    if not re.fullmatch(r"[a-z]{2}(,[a-z]{2}){0,3}", languages):
        raise ValueError("Invalid language codes")
    canonical = f"https://www.youtube.com/watch?v={video}"
    with tempfile.TemporaryDirectory() as directory:
        cmd = ["yt-dlp", "--ignore-config", "--no-playlist", "--skip-download",
               "--write-subs", "--write-auto-subs", "--sub-langs", languages,
               "--sub-format", "vtt", "--socket-timeout", "15", "--retries", "1",
               "-o", str(Path(directory) / "%(id)s.%(ext)s"), canonical]
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if run.returncode:
            raise RuntimeError("Could not retrieve captions; inspect yt-dlp on device")
        files = sorted(Path(directory).glob(f"{video}.*.vtt"))
        if not files:
            raise RuntimeError("No available captions; human transcription required")
        return vtt_to_md(files[0].read_text(encoding="utf-8"), canonical)
