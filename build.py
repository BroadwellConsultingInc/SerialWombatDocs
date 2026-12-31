"""Build and verify the guide and its text exports."""
import json
import os
import subprocess
import sys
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
    for nav in article.select(".chapter-index"):
        nav.decompose()
    for row in article.select("tr"):
        for td in row.select("td"):
            td.append("\t")
    for el in article.select("h1,h2,h3,h4,p,li,tr"):
        el.append("\n")
    full.append(article.get_text().strip())
(site/"llms.txt").write_text("\n".join(index)+"\n", encoding="utf8")
(site/"llms-full.txt").write_text("\n\n".join(full)+"\n", encoding="utf8")
(site/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+base+"sitemap.xml\n", encoding="utf8")
