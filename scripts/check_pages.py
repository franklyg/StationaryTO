"""Offline checks for the generated site. Run after build_pages.py."""
import json
import re
from html.parser import HTMLParser
from urllib.parse import parse_qs, urljoin, urlsplit
from xml.etree import ElementTree

from build_pages import BASE, COPY, DIST, GUIDES, PUB, load_stations, ttc_station_url


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.canonicals = []
        self.scripts = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if tag == "script" and "src" in attrs:
            self.scripts.append(attrs["src"])
        if tag in ("a", "link") and "href" in attrs:
            self.links.append(attrs["href"])


def check():
    data = load_stations()
    stations = {s["id"]: s for s in data["stations"]}
    guides = {f'/guides/{g["slug"]}/' for g in GUIDES}
    assert len(guides) == len(GUIDES)
    assert set(stations) == set(COPY)
    assert len({info[-1] for info in COPY.values()}) == len(stations)
    urls = [node.text for node in ElementTree.parse(DIST / "sitemap.xml").findall(".//{*}loc")]
    pages = {"/" + str(p.relative_to(DIST))[:-len("index.html")]: p for p in DIST.rglob("index.html")}
    assert len(urls) == len(pages) and set(urls) == {BASE + path for path in pages}
    assert (DIST / "ads.txt").read_text().startswith(f"google.com, {PUB[3:]}, DIRECT,")
    graph = {}
    for path, file in pages.items():
        html = file.read_text()
        page = Page(html)
        assert page.canonicals == [BASE + path], path
        assert len([s for s in page.scripts if "adsbygoogle.js" in s]) == int(path in guides), path
        assert "ad-region" not in html and 'name="google-adsense-account"' in html, path
        for obj in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            json.loads(obj)
        graph[path] = set()
        for link in page.links + page.scripts:
            url = urlsplit(urljoin(BASE + path, link))
            if url.netloc != urlsplit(BASE).netloc:
                continue
            if url.path in pages:
                graph[path].add(url.path)
            else:
                assert (DIST / url.path.lstrip("/")).is_file(), (path, link)
            for sid in parse_qs(url.query).get("station", []):
                assert sid in stations, (path, link)
        if path == "/stations/":
            links = [link for link in page.links if re.fullmatch("/stations/[^/]+/", link)]
            assert links == [f"/stations/{k}/" for ids in data["routes"].values() for k in ids]
        elif path.startswith("/stations/"):
            sid = path.split("/")[2]
            assert ttc_station_url(sid) in page.links and f"/?station={sid}" in page.links, path
            adjacent = []
            for line in stations[sid]["lines"]:
                ids = data["routes"][str(line)]
                adjacent.extend(k for i, k in enumerate(ids) if abs(i - ids.index(sid)) == 1)
            assert html.count('class="card"') == len(adjacent), path
            assert all(f"/stations/{k}/" in page.links for k in adjacent), path
    seen, stack = set(), ["/"]
    while stack:
        path = stack.pop()
        seen.add(path)
        stack.extend(graph[path] - seen)
    assert seen == set(pages), set(pages) - seen
    print(f"Checked {len(pages)} pages, {len(stations)} stations and {len(guides)} guides.")


if __name__ == "__main__":
    check()
