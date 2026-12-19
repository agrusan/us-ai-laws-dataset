"""Download the latest AI Threads open data into data/. Standard library only."""
import pathlib
import urllib.request

BASE = "https://aithreads.org"
FILES = {
    "state-ai-laws.json": "/data/state-ai-laws.json",
    "state-ai-laws.csv": "/data/state-ai-laws.csv",
    "deadlines.json": "/data/deadlines.json",
    "all-tracked-items.csv": "/research/ai-regulation-2026-year-in-review.csv",
}
out = pathlib.Path(__file__).resolve().parent.parent / "data"
out.mkdir(exist_ok=True)
for name, path in FILES.items():
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "us-ai-laws-dataset-refresh"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        (out / name).write_bytes(resp.read())
    print("updated", name)
