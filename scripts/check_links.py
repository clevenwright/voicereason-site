"""Every page in sitemap.xml must be reachable by clicking from the home page.

Why: on 27 Dec 2026, 23 of 33 pages could not be. Search engines find and value pages by links.
A new article fails this check until it is linked from guides.html (or another reachable page).
"""
import re, sys
from collections import deque
from pathlib import Path

root = Path(__file__).resolve().parent.parent
listed = [u.rsplit("/", 1)[1] or "index.html" for u in re.findall(r"<loc>(.*?)</loc>", (root / "sitemap.xml").read_text())]
seen, todo = {"index.html"}, deque(["index.html"])
while todo:
    for href in re.findall(r'<a\b[^>]*href="(?:https://www\.voicereason\.ai)?/([^"#?]*)', (root / todo.popleft()).read_text()):
        if href.endswith(".html") and href not in seen and (root / href).exists():
            seen.add(href)
            todo.append(href)
missing = [p for p in listed if not (root / p).exists()]
lost = [p for p in listed if p not in seen]
print(f"{len(listed)} pages listed, {len(lost)} not reachable from home, {len(missing)} missing")
for p in lost + missing:
    print("  ", p)
sys.exit(1 if lost or missing else 0)
