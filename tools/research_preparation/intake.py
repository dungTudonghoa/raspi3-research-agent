import base64
import binascii
import hashlib
import re
from pathlib import Path
from .storage import add, get
from .youtube import acquire, parse_video

MAX_PDF = 15 * 1024 * 1024

def pdf(root, filename, encoded):
    name = re.sub(r"[^a-zA-Z0-9_.-]", "-", filename)[:90]
    if not name.lower().endswith(".pdf") or name.startswith("."):
        raise ValueError("Invalid PDF filename")
    if len(encoded) > MAX_PDF * 4 // 3 + 16:
        raise ValueError("PDF size limit exceeded")
    try:
        content = base64.b64decode(encoded, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise ValueError("Bad base64") from exc
    if len(content) > MAX_PDF or not content.startswith(b"%PDF-"):
        raise ValueError("Invalid PDF header or size")
    sha = hashlib.sha256(content).hexdigest()
    path = root / "sources" / f"{sha[:16]}-{name}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    return {"id": add(root, "pdf", name, None, path), "sha256": sha}

def youtube(root, url, languages="vi,en"):
    video = parse_video(url)
    transcript = acquire(url, languages)
    path = root / "sources" / f"youtube-{video}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(transcript, encoding="utf-8")
    return {"id": add(root, "youtube", video, url, path), "transcript": transcript}

def manifest(root, identifiers):
    if not isinstance(identifiers, list) or not 1 <= len(identifiers) <= 100:
        raise ValueError("Expected 1-100 source IDs")
    files = []
    for identifier in identifiers:
        item = get(root, identifier)
        if item is None:
            raise ValueError(f"Unknown source: {identifier}")
        path = Path(item["path"]).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError("Source path invalid")
        files.append({"id": identifier, "kind": item["kind"],
                      "name": path.name, "url": item["url"],
                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    return {"version": 1, "status": "requires_human_review", "sources": files}
