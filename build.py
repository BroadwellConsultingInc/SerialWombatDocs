"""Build and check the approved Google Doc conversion, then add legacy aliases."""
import json
import os
import subprocess
import sys
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from mkdocs.config import load_config
from mkdocs.commands.build import build

base = (os.environ.get("SITE_URL") or "https://docs.serialwombat.com").rstrip("/") + "/"
if urlsplit(base).scheme not in ("http", "https") or not urlsplit(base).netloc:
    raise ValueError("Invalid Pages URL")
build(load_config(site_url=base, strict=True))
subprocess.run([sys.executable, "tools/verify.py"], check=True)

site = Path("site")
entries = json.loads(Path("config/page-map.json").read_text(encoding="utf8"))["entries"]
index, full = [], []
for item in entries:
    if item["kind"] != "Page":
        continue
    slug = item["url"].strip("/")
    url = base + item["url"].lstrip("/")
    index.append(f"- [{item['title']}]({url})")
    article = BeautifulSoup((site/slug/"index.html").read_text(encoding="utf8"),"html.parser").select_one(".guide")
    for row in article.select("tr"):
        for td in row.select("td"):
            td.append("\t")
    for el in article.select("h1,h2,h3,h4,p,li,tr"):
        el.append("\n")
    full.append(article.get_text().strip())
(site/"llms.txt").write_text("\n".join(index)+"\n", encoding="utf8")
(site/"llms-full.txt").write_text("\n\n".join(full)+"\n", encoding="utf8")
(site/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+base+"sitemap.xml\n", encoding="utf8")
aliases = {
    "sw18ab-xiao-board-pcb0023": "serial-wombat-board-variants/#h.hbo1kg4jpo4o",
    "sw8b-board-variants": "serial-wombat-board-variants/#h.51qomb3s6nld",
    "firmware-updates-bootloader": "serial-wombat-sw18ab-firmware-update-procedure/",
    "chips": "serial-wombat-chip-models/",
    "modes": "pin-modes/",
    "firmware": "serial-wombat-sw8b-firmware-update-procedure/#h.a16webvi35me",
}
for old, new in aliases.items():
    item = next(e for e in entries if e["url"] == "/" + new)
    folder = site/old
    folder.mkdir()
    dest = escape("../" + new)
    (folder/"index.html").write_text(
        '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex">'
        f'<meta http-equiv="refresh" content="0;url={dest}">'
        f'<link rel="canonical" href="{escape(base+new)}">'
        f'<title>{escape(item["title"])}</title><a href="{dest}">{escape(item["title"])}</a>',
        encoding="utf8")

