"""Show the latest Substack articles on the homepage: title, cover, summary, date and link.
The full article is never copied. If anything looks wrong, it stops and leaves the page unchanged."""
import html, pathlib, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

SITE = "https://kirannaheedakhtar.substack.com"
SHOW = 4
ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- substack:start -->", "<!-- substack:end -->"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; portfolio-feed-reader)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(5_000_000)


def tidy(text):
    text = re.sub(r"\s+", " ", text or "").strip()
    return html.escape(text.replace("'", "\u2019"), quote=True)


def original(url):
    """The uploaded picture behind a Substack CDN address, or empty if it is not one."""
    found = re.search(r"https(?:%3A%2F%2F|://)substack-post-media\.s3\.amazonaws\.com.+$", url or "")
    return urllib.parse.unquote(found.group(0)) if found else ""


def cover(item, logo, slug):
    enclosure = item.find("enclosure")
    source = original(enclosure.get("url") if enclosure is not None else "")
    if not source or source == logo:
        return ""
    key = re.sub(r"[^a-z0-9]", "", source.rsplit("/", 1)[-1].split("_")[0].lower())[:8]
    name = f"assets/img/articles/{slug[:60]}-{key}.webp"
    if not (ROOT / name).exists():
        try:
            data = get("https://substackcdn.com/image/fetch/w_640,h_336,c_fill,f_webp,q_auto:good/" + urllib.parse.quote(source, safe=""))
        except OSError as error:
            print("Cover skipped:", error)
            return ""
        if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
            print("Cover skipped: not a WebP picture")
            return ""
        (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / name).write_bytes(data)
    return f'\n        <img src="{name}" alt="" width="640" height="336" loading="lazy" decoding="async">'


def main():
    channel = ET.fromstring(get(SITE + "/feed")).find("channel")
    logo = original(channel.findtext("image/url"))
    rows = []
    for item in channel.findall("item"):
        link = (item.findtext("link") or "").split("?")[0]
        slug = re.fullmatch(re.escape(SITE) + r"/p/([a-z0-9-]+)", link)
        title = tidy(item.findtext("title"))
        if not slug or not title:
            continue
        day = parsedate_to_datetime(item.findtext("pubDate"))
        rows.append(f"""      <li>{cover(item, logo, slug.group(1))}
        <h3><a href="{link}">{title}</a></h3>
        <p>{tidy(item.findtext("description"))}</p>
        <time datetime="{day:%Y-%m-%d}">{day.day} {day:%B %Y}</time>
      </li>""")
        if len(rows) == SHOW:
            break
    if not rows:
        sys.exit("No articles found in the feed; page left unchanged")

    page = ROOT / "index.html"
    text = page.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1:
        sys.exit("Markers missing in index.html; page left unchanged")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    new = before + START + "\n" + "\n".join(rows) + "\n      " + END + after
    if new == text:
        print("No change")
        return
    now = datetime.now(timezone.utc)
    new = re.sub(r'("dateModified":\s*")[^"]*', lambda m: m.group(1) + now.strftime("%Y-%m-%dT%H:%M:%S+00:00"), new)
    page.write_text(new, encoding="utf-8", newline="\n")
    sitemap = ROOT / "sitemap.xml"
    s = sitemap.read_text(encoding="utf-8")
    s = re.sub(r"(github\.io/</loc>\s*<lastmod>)[^<]*", lambda m: m.group(1) + now.strftime("%Y-%m-%d"), s, count=1)
    sitemap.write_text(s, encoding="utf-8", newline="\n")
    print("Updated:", len(rows), "articles")


main()
