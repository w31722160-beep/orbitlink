import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


def extract_links(html: str) -> list[str]:
    return re.findall(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", html, flags=re.I)


def resolve_target(source: Path, href: str) -> Path | None:
    parts = urlsplit(href)
    if parts.scheme or parts.netloc or href.startswith("#"):
        return None
    clean = unquote(parts.path).replace("/", "\\")
    target = (source.parent / clean).resolve()
    return target


def check_directory(root: Path) -> list[dict]:
    findings = []
    for page in root.rglob("*"):
        if page.is_file() and page.suffix.lower() in {".html", ".htm"}:
            html = page.read_text(encoding="utf-8", errors="replace")
            for href in extract_links(html):
                target = resolve_target(page, href)
                if target is not None and not target.exists():
                    findings.append({"page": str(page), "link": href, "target": str(target)})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Check local links in HTML files")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("folder must be an existing directory")

    findings = check_directory(args.folder.resolve())
    if args.json_output:
        print(json.dumps(findings, indent=2))
    elif findings:
        for finding in findings:
            print(f"MISSING  {finding['link']}  in {finding['page']}")
    else:
        print("All checked local links resolve.")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
