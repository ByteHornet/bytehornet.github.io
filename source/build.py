#!/usr/bin/env python3
"""Static site generator: source/ -> the folder above it (the repository root)."""
import pathlib, re, shutil
import markdown, yaml
from PIL import Image, ImageOps
from jinja2 import Environment, FileSystemLoader

ROOT = pathlib.Path(__file__).parent
OUT = ROOT.parent
site = yaml.safe_load((ROOT / "content/site.yml").read_text())
career = yaml.safe_load((ROOT / "content/career.yml").read_text())
news = yaml.safe_load((ROOT / "content/news.yml").read_text())
env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True, trim_blocks=True, lstrip_blocks=True)

CATEGORIES = ["Market commentary", "Cryptocurrency research", "Forex analysis",
              "Equity market observations", "Macroeconomic developments",
              "Technical market analysis", "Financial technology"]

def load_articles():
    items = []
    for path in (ROOT / "content/research").glob("*.md"):
        if path.name.startswith("_"):
            continue
        _, front, body = path.read_text().split("---", 2)
        a = yaml.safe_load(front)
        if a["category"] not in CATEGORIES:
            raise SystemExit(f"{path.name}: unknown category {a['category']!r}")
        a["slug"] = path.stem
        a["html"] = markdown.markdown(body, extensions=["tables", "footnotes"])
        a["date_text"] = f"{a['date'].day} {a['date']:%B %Y}"
        items.append(a)
    return sorted(items, key=lambda a: a["date"], reverse=True)

def month(text):
    y, m = map(int, text.split("-"))
    return (y - 2012) * 12 + m

for r in career:
    r["row"], r["span"] = month(r["start"]), month(r["end"]) - month(r["start"]) + 1

def load_images():
    """Resize photos in images/ and drop metadata. Returns (portrait, gallery)."""
    portrait, gallery = None, []
    for path in sorted((ROOT / "images").glob("*")):
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        name = re.sub(r"[^a-z0-9]+", "-", path.stem.lower()).strip("-")
        (OUT / "assets/img").mkdir(parents=True, exist_ok=True)
        sizes = []
        for width in sorted({min(w, im.width) for w in (640, 1280)}):
            copy = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            file = f"assets/img/{name}-{width}.webp"
            copy.save(OUT / file, quality=82)
            sizes.append((file, width, copy.height))
        item = {"sizes": sizes, "caption": name.replace("-", " ").capitalize()}
        if name == "portrait":
            portrait = item
        else:
            gallery.append(item)
    return portrait, gallery

def file_links(html):
    """Point relative folder links at index.html so they also work opened from disk."""
    def fix(m):
        link, anchor = m.group(1), m.group(2) or ""
        if ":" in link or link.startswith("/"):
            return m.group(0)
        return f'href="{"" if link == "./" else link}index.html{anchor}"'
    return re.sub(r'href="([^"#]*/)(#[^"]*)?"', fix, html)

pages = []
def render(template, path, root, **ctx):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    url_path = path.removesuffix("index.html")
    html = env.get_template(template).render(
        site=site, career=career, root=root, url_path=url_path, **ctx)
    target.write_text(file_links(html))
    pages.append(url_path)

# Remove only what this script generates; never the whole repository folder.
for folder in ["assets", "profile", "career", "markets", "research", "news", "technology", "contact"]:
    shutil.rmtree(OUT / folder, ignore_errors=True)
for file in ["sitemap.xml", "robots.txt"]:
    (OUT / file).unlink(missing_ok=True)
shutil.copytree(ROOT / "static", OUT / "assets")
articles = load_articles()
portrait, gallery = load_images()
env.globals.update(news=news, portrait=portrait, gallery=gallery)
common = dict(articles=articles, categories=CATEGORIES)
render("home.html", "index.html", "", page="home", **common)
for name in ["profile", "career", "markets", "research", "news", "technology", "contact"]:
    render(f"{name}.html", f"{name}/index.html", "../", page=name, **common)
for a in articles:
    render("article.html", f"research/{a['slug']}/index.html", "../../", page="research", a=a)

# 404 is served from any depth, so it needs an absolute base.
base = "/"
if site["url"]:
    from urllib.parse import urlparse
    base = urlparse(site["url"]).path.rstrip("/") + "/"
(OUT / "404.html").write_text(env.get_template("404.html").render(site=site, root=base, page="404", url_path="404.html"))
(OUT / ".nojekyll").write_text("")
if site["url"] and not site["draft"]:
    locs = "".join(f"<url><loc>{site['url']}/{p}</loc></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</urlset>')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site['url']}/sitemap.xml\n")
print(f"Built {len(pages)} pages, {len(articles)} research notes -> {OUT}")
