"""Validate resources.json and guides/, and generate README.md.

Usage: python3 scripts/build_readme.py           write README.md
       python3 scripts/build_readme.py --check   fail if README.md is stale
       python3 scripts/build_readme.py --links   fail if a link is dead
"""
import datetime
import json
import re
import struct
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("beginner", "intermediate", "advanced")  # easiest first
ENUMS = {
    "type": {"course", "book", "docs", "repo", "article", "tool", "certification"},
    "level": set(LEVELS),
    "cost": {"free", "paid", "mixed"},
}
TEXT = ("id", "title", "url", "author", "topic", "type", "level", "cost", "why")

GUIDES = ROOT / "guides"
GUIDE_TEXT = ("slug", "title", "description", "repo", "updated")
IMAGE_SIZE = (1600, 1000)  # nimat.dev reserves this space while an image loads
FENCE = re.compile(r"^(`{3,}).*?^\1`*[ \t]*$", re.M | re.S)
# A lookahead, so that an image inside a link counts too. The text may hold one level of brackets.
LINK = re.compile(r"(?=(!?)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(\s*<?([^)\s>]+)>?(?:\s+[\"'(][^)]*)?\s*\))")


def validate(data):
    errors = []
    try:
        datetime.date.fromisoformat(data["lastReviewed"])
    except (KeyError, TypeError, ValueError):
        errors.append("lastReviewed must be YYYY-MM-DD")
    topics = [t.get("id") for t in data["topics"]]
    for i, t in enumerate(data["topics"]):
        for field in ("id", "title", "scope"):
            if not isinstance(t.get(field), str) or not t[field].strip():
                errors.append(f"topic {t.get('id') or f'#{i + 1}'}: missing {field}")
    if len(topics) != len(set(topics)):
        errors.append("duplicate topic id")
    ids, urls = set(), set()
    for i, r in enumerate(data["resources"]):
        name = r.get("id") or f"resource #{i + 1}"
        for field in TEXT:
            value = r.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{name}: missing {field}")
        for field, allowed in ENUMS.items():
            if r.get(field) and r[field] not in allowed:
                errors.append(f"{name}: {field} must be one of {sorted(allowed)}")
        if not isinstance(r.get("featured"), bool):
            errors.append(f"{name}: featured must be true or false")
        if r.get("topic") and r["topic"] not in topics:
            errors.append(f"{name}: unknown topic {r['topic']}")
        url = r.get("url") or ""
        if url and not url.startswith("https://"):
            errors.append(f"{name}: url must use https")
        key = url.rstrip("/").lower()
        if r.get("id") in ids:
            errors.append(f"{name}: duplicate id")
        if key and key in urls:
            errors.append(f"{name}: duplicate url")
        ids.add(r.get("id"))
        urls.add(key)
    return errors


def guide_links(slug):
    """Yield (is_image, text, target) for each link in the guide, code blocks left out."""
    text = FENCE.sub("", (GUIDES / slug / "README.md").read_text(encoding="utf-8"))
    for bang, label, target in LINK.findall(text):
        yield bool(bang), label, target


def png_size(path):
    head = path.read_bytes()[:24]
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else None


def validate_guides(guides):
    errors, slugs = [], set()
    for i, g in enumerate(guides):
        name = f"guide {g.get('slug') or f'#{i + 1}'}"
        missing = [f for f in GUIDE_TEXT if not isinstance(g.get(f), str) or not g[f].strip()]
        if missing:
            errors.append(f"{name}: missing {', '.join(missing)}")
            continue
        slug = g["slug"]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            errors.append(f"{name}: slug must be lowercase words joined by hyphens")
            continue
        if slug in slugs:
            errors.append(f"{name}: duplicate slug")
        slugs.add(slug)
        if not g["repo"].startswith("https://"):
            errors.append(f"{name}: repo must use https")
        try:
            if datetime.date.fromisoformat(g["updated"]).isoformat() != g["updated"]:
                raise ValueError
        except ValueError:
            errors.append(f"{name}: updated must be YYYY-MM-DD")
        if not (GUIDES / slug / "README.md").is_file():
            errors.append(f"{name}: guides/{slug}/README.md not found")
            continue
        for is_image, label, target in guide_links(slug):
            if is_image and not label.strip():
                errors.append(f"{name}: image without alt text: {target}")
            if target.startswith(("#", "https://")):
                continue
            path = GUIDES / slug / target.split("#")[0]
            if not path.exists():
                errors.append(f"{name}: broken link: {target}")
            elif is_image and png_size(path) != IMAGE_SIZE:
                errors.append(f"{name}: image must be a {IMAGE_SIZE[0]}x{IMAGE_SIZE[1]} PNG: {target}")
    return errors


def render(data, guides):
    out = [
        "# Learning resources",
        "",
        "AI, DevOps, and how to learn them: guides to tools I built, and the courses, books and docs that helped me, "
        "with a note on why.",
        "",
        "Browse them at [nimat.dev/resources](https://nimat.dev/resources).",
        "",
        "All credit goes to the original authors.",
        "",
        "Know a good one? [Suggest a resource]"
        "(https://github.com/nimatrazmjo/learning-resources/issues/new?template=suggest-resource.yml). "
        "I add it once it has helped me too.",
        "",
        f"Last reviewed: {data['lastReviewed']}. Easiest first in each topic."
        if data["resources"]
        else "I'm choosing the first picks now, in AI engineering, DevOps and how to learn.",
    ]
    if guides:
        out += ["", "## My guides", "", "Step-by-step guides to tools I built, with one example you can follow along.", ""]
        for g in guides:
            out.append(
                f"- [**{g['title']}**](guides/{g['slug']}/README.md) "
                f"([on nimat.dev](https://nimat.dev/resources/guides/{g['slug']}))<br>{g['description']}"
            )
    for topic in data["topics"]:
        items = [r for r in data["resources"] if r["topic"] == topic["id"]]
        if not items:
            continue
        items.sort(key=lambda r: LEVELS.index(r["level"]))
        out += ["", f"## {topic['title']}", "", topic["scope"], ""]
        for r in items:
            out.append(
                f"- [**{r['title']}**]({r['url']}) by {r['author']} "
                f"({r['type']}, {r['level']}, {r['cost']})<br>{r['why']}"
            )
    out += [
        "",
        "---",
        "",
        "Generated from `resources.json` and `guides/index.json`. Edit those files, then run "
        "`python3 scripts/build_readme.py`.",
    ]
    return "\n".join(out) + "\n"


def check_link(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    error = "unknown"
    for _ in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20):
                return True
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429):  # bot blocking, not a dead link
                print(f"warning: {url} returned {exc.code}")
                return True
            error = exc
        except OSError as exc:
            error = exc
    print(f"dead: {url} ({error})")
    return False


def main():
    data = json.loads((ROOT / "resources.json").read_text(encoding="utf-8"))
    index = json.loads((GUIDES / "index.json").read_text(encoding="utf-8"))
    guides = index.get("guides") if isinstance(index, dict) else None
    if not isinstance(guides, list) or not all(isinstance(g, dict) for g in guides):
        sys.exit("guides/index.json must hold a list of objects under guides")
    errors = validate(data) + validate_guides(guides)
    if errors:
        sys.exit("\n".join(errors))
    readme = ROOT / "README.md"
    if "--links" in sys.argv:
        with ThreadPoolExecutor(8) as pool:
            urls = {r["url"] for r in data["resources"]} | {g["repo"] for g in guides}
            for g in guides:
                urls |= {t.split("#")[0] for _, _, t in guide_links(g["slug"]) if t.startswith("https://")}
            if not all(list(pool.map(check_link, sorted(urls)))):
                sys.exit(1)
    elif "--check" in sys.argv:
        if not readme.exists() or readme.read_text(encoding="utf-8") != render(data, guides):
            sys.exit("README.md is stale: run python3 scripts/build_readme.py")
    else:
        readme.write_text(render(data, guides), encoding="utf-8")
    print("ok")


if __name__ == "__main__":
    main()
