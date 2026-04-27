import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

RSS_FEEDS = [
    ("Reuters World", "https://feeds.reuters.com/reuters/worldNews"),
    ("BBC World", "http://feeds.bbci.co.uk/news/world/rss.xml"),
    ("AP News", "https://rsshub.app/apnews/topics/world-news"),
    ("El País Internacional", "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/section/internacional/portada"),
    ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"),
]

_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; newsletter-digest/1.0)",
    "Accept": "application/rss+xml, application/xml, text/xml",
}


def _fetch_feed(name: str, url: str, max_items: int = 5) -> list[dict]:
    try:
        req = urllib.request.Request(url, headers=_HEADERS)
        with urllib.request.urlopen(req, timeout=8) as resp:
            raw = resp.read()
        root = ET.fromstring(raw)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        items = root.findall(".//item") or root.findall(".//atom:entry", ns)
        results = []
        for item in items[:max_items]:
            title_el = item.find("title")
            desc_el = item.find("description") or item.find("atom:summary", ns)
            title = title_el.text.strip() if title_el is not None and title_el.text else ""
            desc = desc_el.text.strip() if desc_el is not None and desc_el.text else ""
            if title:
                results.append({"source": name, "title": title, "summary": desc[:300]})
        return results
    except Exception:
        return []


def fetch_geopolitical_news(max_per_feed: int = 5) -> str:
    """Return a plain-text block of current world headlines for Claude context."""
    all_items: list[dict] = []
    for name, url in RSS_FEEDS:
        all_items.extend(_fetch_feed(name, url, max_per_feed))

    if not all_items:
        return "No se pudieron obtener noticias geopolíticas en este momento."

    today = datetime.now().strftime("%d de %B de %Y")
    lines = [f"Titulares internacionales del {today}:\n"]
    for item in all_items:
        lines.append(f"[{item['source']}] {item['title']}")
        if item["summary"]:
            lines.append(f"  {item['summary']}")
    return "\n".join(lines)
