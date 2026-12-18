#!/usr/bin/env python3
"""Fits this rescued site to its address on august.style. GitHub Pages serves the files, and the portfolio proxies them.

    python3 scripts/hosting/mount.py           rewrites the pages in place; a second run changes nothing
    python3 scripts/hosting/mount.py --check   lists what it would change, and exits 1 if there is anything

mount.json holds the addresses: each folder, where the portfolio serves it, and its front page. Then:

    Front pages, and every page of a folder with its own address, link by absolute path. The portfolio serves pages
    without a trailing slash or ".html", so a front page's relative links would resolve one level too high.
    Every other page keeps its relative links, so it still previews locally.
    A link from a page to itself ("page.html#") becomes "#". Without it, the portfolio's ".html" redirect reloads the page.
    A path the rescue left broken is repaired when the file it meant is here (see repairs). Nothing else is touched.
    Each page names its one address in a canonical link, since GitHub Pages and every portfolio host serve a copy.
"""
import html
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
CONFIG = json.loads((Path(__file__).parent / "mount.json").read_text(encoding="utf-8"))
MOUNTS = CONFIG["mounts"]  # the longest folder first
FILES = {f for f in subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0") if f and (ROOT / f).exists()}
PREFIXED = {}
for f in FILES:
    PREFIXED.setdefault(re.sub(r"(^|/)[0-9a-f]{24}_([^/]+)$", r"\1\2", f), []).append(f)
SAFE = "/:@!$&'()*+,;=~"

ATTRIBUTE = re.compile(r'(\s(?:href|src|data-src|poster|data-poster-url|srcset|imagesrcset)=")([^"]*)(")')
CANONICAL = re.compile(r'<link rel="canonical" href="[^"]*" */?>')


def mount(file):
    return next(m for m in MOUNTS if file.startswith(m["folder"]))


def address(file):
    """Where the portfolio serves a file."""
    m = mount(file)
    if file == m["folder"] + m["front"]:
        return m["at"]
    if not file.endswith(".html"):
        m = MOUNTS[-1]  # every asset is served from the root's address
    return m["at"] + "/" + quote(re.sub(r"\.html$", "", file[len(m["folder"]):]), safe=SAFE)


def absolute(file):
    m = mount(file)
    return m["folder"] != "" or file == m["front"]


def find(path):
    return next((p for p in (path, path + ".html") if p in FILES), None)


def repairs(path):
    """The files a broken path could have meant, by the ways the rescue broke them."""
    yield unquote(path)                                                       # encoded twice
    yield re.sub(r"\?[0-9a-f]{8}_page=(\d+)(\.html)?$", r"-page\1.html", path)  # Webflow's pagination query
    yield path.split("/index.html/", 1)[-1]                                   # "index.html" left inside a path
    yield re.sub(r"^(.+/)\1", r"\1", path)                                    # the folder named twice
    if not path.endswith(".js"):                                              # a page's missing "../", images only
        yield re.sub(r"^.+/(assets/)", r"\1", path)
    for old, new in CONFIG.get("renamed", {}).items():
        yield path.replace(old, new)
    if len(PREFIXED.get(path, [])) == 1:                                      # the ID Webflow put before a file's name
        yield PREFIXED[path][0]


def target(page, url):
    """The repo file a link means, or None for another site or a file that isn't here. The second value: was it repaired?"""
    parts = urlsplit(url)
    if parts.scheme or parts.netloc or not parts.path:
        return None, False
    path = posixpath.normpath(posixpath.join("/" + posixpath.dirname(page), unquote(parts.path))).lstrip("/")
    if path in ("", "."):
        path = "index.html"
    found = find(path)
    if found:
        return found, False
    for guess in repairs(path):
        if find(guess):
            return find(guess), True
    if path.endswith("/index.html"):
        return "index.html", True
    return None, False


def link(page, url):
    raw = html.unescape(url.strip())
    if raw.startswith("#./"):  # a path the rescue turned into a fragment, so a click did nothing
        raw = raw[1:]
    file, repaired = target(page, raw)
    if not file:
        # Still missing. An absolute path has to miss inside the site, where 404.html answers.
        parts = urlsplit(raw)
        fitted = raw.startswith(tuple(m["at"] for m in MOUNTS))
        if parts.scheme or parts.netloc or not parts.path or fitted or not (absolute(page) or raw.startswith("/")):
            return url
        return html.escape(MOUNTS[-1]["at"] + posixpath.normpath(posixpath.join("/" + posixpath.dirname(page), raw)))
    tail = raw[raw.index("#"):] if "#" in raw else ""
    if file == page and tail:
        return html.escape(tail)
    if absolute(page):
        return html.escape(address(file) + tail)
    if repaired or raw.startswith("/"):
        return html.escape(quote(posixpath.relpath(file, posixpath.dirname(page) or "."), safe=SAFE) + tail)
    return url


def fit(page, text):
    def attribute(m):
        if "srcset" in m[1]:
            parts = [p.strip().split(None, 1) for p in re.split(r",\s+", m[2]) if p.strip()]
            new = [" ".join([link(page, p[0]), *p[1:]]) for p in parts]
            changed = any(a[0] != b.split(" ", 1)[0] for a, b in zip(parts, new))
            return m[1] + (", ".join(new) if changed else m[2]) + m[3]
        return m[1] + link(page, m[2]) + m[3]

    tag = f'<link rel="canonical" href="{CONFIG["host"]}{html.escape(address(page))}">'
    text = ATTRIBUTE.sub(attribute, text)
    return CANONICAL.sub(tag, text, count=1) if CANONICAL.search(text) else text.replace("</head>", tag + "</head>", 1)


def main():
    changed = 0
    pages = sorted(f for f in FILES if f.endswith(".html") and f != "404.html")  # it links by absolute path already
    for page in pages:
        path = ROOT / page
        old = path.read_bytes().decode("utf-8")
        new = fit(page, old)
        if new != old:
            changed += 1
            if "--check" in sys.argv:
                print(page)
            else:
                path.write_bytes(new.encode("utf-8"))
    print(f"{changed} of {len(pages)} pages {'need a run' if '--check' in sys.argv else 'changed'}.")
    sys.exit(bool(changed and "--check" in sys.argv))


if __name__ == "__main__":
    main()
