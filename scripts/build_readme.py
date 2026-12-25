"""Validate resources.json and generate README.md.

Usage: python3 scripts/build_readme.py           write README.md
       python3 scripts/build_readme.py --check   fail if README.md is stale
       python3 scripts/build_readme.py --links   fail if a link is dead
"""
import datetime
import json
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENUMS = {
    "type": {"course", "book", "docs", "repo", "article", "tool", "certification"},
    "level": {"beginner", "intermediate", "advanced"},
    "cost": {"free", "paid", "mixed"},
}
TEXT = ("id", "title", "url", "author", "topic", "type", "level", "cost", "why")


def validate(data):
    errors = []
    try:
        datetime.date.fromisoformat(data["lastReviewed"])
    except (KeyError, TypeError, ValueError):
        errors.append("lastReviewed must be YYYY-MM-DD")
    topics = [t["id"] for t in data["topics"]]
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


def render(data):
    out = [
        "# Learning resources",
        "",
        "Courses, books, docs and repos that helped me learn, with a note on why.",
        "",
        "Browse them at [nimat.dev/resources](https://nimat.dev/resources).",
        "",
        "All credit goes to the original authors.",
        "",
        "Know a good one? [Suggest a resource]"
        "(https://github.com/nimatrazmjo/learning-resources/issues/new?template=suggest-resource.yml). "
        "I add it once it has helped me too.",
        "",
        f"Last reviewed: {data['lastReviewed']}"
        if data["resources"]
        else "I'm choosing the first picks now.",
    ]
    for topic in data["topics"]:
        items = [r for r in data["resources"] if r["topic"] == topic["id"]]
        if not items:
            continue
        out += ["", f"## {topic['title']}", ""]
        for r in items:
            out.append(
                f"- [**{r['title']}**]({r['url']}) by {r['author']} "
                f"({r['type']}, {r['level']}, {r['cost']})<br>{r['why']}"
            )
    out += [
        "",
        "---",
        "",
        "Generated from `resources.json`. Edit that file, then run "
        "`python3 scripts/build_readme.py`.",
    ]
    return "\n".join(out) + "\n"


def check_link(resource):
    request = urllib.request.Request(resource["url"], headers={"User-Agent": "Mozilla/5.0"})
    error = "unknown"
    for _ in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20):
                return True
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429):  # bot blocking, not a dead link
                print(f"warning: {resource['url']} returned {exc.code}")
                return True
            error = exc
        except OSError as exc:
            error = exc
    print(f"dead: {resource['url']} ({error})")
    return False


def main():
    data = json.loads((ROOT / "resources.json").read_text(encoding="utf-8"))
    errors = validate(data)
    if errors:
        sys.exit("\n".join(errors))
    readme = ROOT / "README.md"
    if "--links" in sys.argv:
        with ThreadPoolExecutor(8) as pool:
            if not all(list(pool.map(check_link, data["resources"]))):
                sys.exit(1)
    elif "--check" in sys.argv:
        if not readme.exists() or readme.read_text(encoding="utf-8") != render(data):
            sys.exit("README.md is stale: run python3 scripts/build_readme.py")
    else:
        readme.write_text(render(data), encoding="utf-8")
    print("ok")


if __name__ == "__main__":
    main()
