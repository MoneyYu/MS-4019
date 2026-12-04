#!/usr/bin/env python3

from __future__ import annotations

import argparse
import posixpath
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import SplitResult, unquote, urljoin, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ORIGIN = "https://moneyyu.github.io"
EXPECTED_PAGE_COUNT = 75
EXPECTED_ASSET_COUNT = 54
EXPECTED_EXCLUDES = {
    "teaching-guide.md",
    "teaching-guide.en.md",
    "teaching-guide.zh-cn.md",
}
ASSET_SUFFIXES = {".docx", ".pdf", ".xlsx", ".zip"}
VALID_LANGUAGES = {"en", "zh-Hant", "zh-Hans"}
EXPECTED_GENERATED_FILES = {
    Path("assets/main.css"),
    Path("assets/minima-social-icons.svg"),
    Path("assets/favicon.svg"),
    Path("feed.xml"),
}


def is_trainer_guide(path: Path) -> bool:
    return path.name in EXPECTED_EXCLUDES


def strip_fenced_code(text: str) -> str:
    kept: list[str] = []
    fence: str | None = None

    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            kept.append("")
        elif fence is None:
            kept.append(line)

    return "\n".join(kept)


def parse_front_matter(text: str, path: Path, errors: list[str]) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{path}: missing YAML front matter")
        return {}

    try:
        closing = lines.index("---", 1)
    except ValueError:
        errors.append(f"{path}: unclosed YAML front matter")
        return {}

    values: dict[str, str] = {}
    for line in lines[1:closing]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip("'\"")
    return values


def markdown_links(text: str) -> list[str]:
    text = strip_fenced_code(text)
    links = re.findall(r"!?\[[^\]]*\]\(([^)\n]+)\)", text)
    links.extend(re.findall(r"^\s*\[[^\]]+\]:\s*(\S+)", text, re.MULTILINE))
    return [link.strip().removeprefix("<").removesuffix(">") for link in links]


def parse_excludes(config_path: Path, errors: list[str]) -> set[str]:
    try:
        lines = config_path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        errors.append(f"{config_path}: cannot read config: {exc}")
        return set()

    excludes: set[str] = set()
    in_exclude = False
    for line in lines:
        if not in_exclude:
            if line.strip() == "exclude:":
                in_exclude = True
            continue
        match = re.match(r"^\s+-\s+(.+?)\s*$", line)
        if match:
            excludes.add(match.group(1))
        elif line and not line[0].isspace():
            break
    return excludes


def is_relative_inside_source(source_dir: Path, target: Path) -> bool:
    try:
        target.resolve().relative_to(source_dir.resolve())
        return True
    except ValueError:
        return False


def expected_output_path(source_dir: Path, page: Path) -> Path:
    relative = page.relative_to(source_dir)
    if relative.name == "index.md":
        return relative.parent / "index.html"
    return relative.parent / relative.stem / "index.html"


def verify_source(source_dir: Path) -> tuple[list[str], dict[Path, str], set[Path]]:
    errors: list[str] = []
    if not source_dir.is_dir():
        return [f"{source_dir}: source directory does not exist"], {}, set()

    all_markdown = sorted(source_dir.rglob("*.md"))
    pages = [page for page in all_markdown if not is_trainer_guide(page)]
    if len(pages) != EXPECTED_PAGE_COUNT:
        errors.append(
            f"{source_dir}: expected {EXPECTED_PAGE_COUNT} published Markdown pages, "
            f"found {len(pages)}"
        )

    page_languages: dict[Path, str] = {}
    linked_assets: set[Path] = set()
    for page in pages:
        text = page.read_text(encoding="utf-8")
        front = parse_front_matter(text, page.relative_to(source_dir), errors)
        language = front.get("lang", "")
        if language not in VALID_LANGUAGES:
            errors.append(
                f"{page.relative_to(source_dir)}: invalid or missing lang front matter "
                f"{language!r}"
            )
        else:
            page_languages[expected_output_path(source_dir, page)] = language

        for link in markdown_links(text):
            if not link or link.startswith("#"):
                continue
            parsed = urlsplit(link)
            if parsed.scheme in {"http", "https", "mailto", "tel", "data", "javascript"}:
                continue
            if parsed.scheme or parsed.netloc:
                errors.append(f"{page.relative_to(source_dir)}: unsupported link {link!r}")
                continue
            if parsed.path.startswith("/"):
                errors.append(
                    f"{page.relative_to(source_dir)}: root-relative link {link!r} may "
                    "bypass the /MS-4019 baseurl"
                )
                continue

            decoded_path = unquote(parsed.path)
            if not decoded_path:
                continue
            if Path(decoded_path).suffix.lower() == ".md":
                errors.append(
                    f"{page.relative_to(source_dir)}: internal Markdown link {link!r} "
                    "must use a pretty URL"
                )

            target = (page.parent / decoded_path).resolve()
            if not is_relative_inside_source(source_dir, target):
                errors.append(
                    f"{page.relative_to(source_dir)}: link escapes docs/: {link!r}"
                )
                continue

            if target.is_file():
                if target.suffix.lower() in ASSET_SUFFIXES:
                    linked_assets.add(target.relative_to(source_dir))
                continue
            if (target / "index.md").is_file():
                continue
            errors.append(
                f"{page.relative_to(source_dir)}: relative link target does not exist: "
                f"{link!r}"
            )

    assets = sorted(
        path
        for path in source_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in ASSET_SUFFIXES
    )
    if len(assets) != EXPECTED_ASSET_COUNT:
        errors.append(
            f"{source_dir}: expected {EXPECTED_ASSET_COUNT} downloadable assets, "
            f"found {len(assets)}"
        )

    asset_paths = {path.relative_to(source_dir) for path in assets}
    missing_asset_links = sorted(asset_paths - linked_assets)
    unknown_linked_assets = sorted(linked_assets - asset_paths)
    if missing_asset_links:
        errors.append(
            "downloadable assets are not linked from published pages: "
            + ", ".join(str(path) for path in missing_asset_links)
        )
    if unknown_linked_assets:
        errors.append(
            "linked downloadable assets are outside the discovered asset set: "
            + ", ".join(str(path) for path in unknown_linked_assets)
        )

    excludes = parse_excludes(source_dir / "_config.yml", errors)
    missing_excludes = sorted(EXPECTED_EXCLUDES - excludes)
    if missing_excludes:
        errors.append(
            "docs/_config.yml is missing trainer-guide exclusions: "
            + ", ".join(missing_excludes)
        )

    expected_asset_paths = set(asset_paths)
    return errors, page_languages, expected_asset_paths


class ReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[str] = []
        self.html_lang: str | None = None
        self.anchors: set[str] = set()

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        attributes = dict(attrs)
        if tag == "html":
            self.html_lang = attributes.get("lang")
        identifier = attributes.get("id")
        if identifier:
            self.anchors.add(identifier)
        if tag == "a" and attributes.get("name"):
            self.anchors.add(attributes["name"] or "")

        for attribute in ("href", "src"):
            value = attributes.get(attribute)
            if value:
                self.references.append(value)

        if tag == "meta" and (attributes.get("http-equiv") or "").lower() == "refresh":
            content = attributes.get("content") or ""
            match = re.search(r"(?:^|;)\s*url\s*=\s*(.+?)\s*$", content, re.I)
            if match:
                self.references.append(match.group(1).strip("\"'"))


def page_url_for_output(relative_output: Path, origin: str, baseurl: str) -> str:
    relative_url = relative_output.as_posix()
    if relative_url == "index.html":
        return f"{origin}{baseurl}/"
    if relative_url.endswith("/index.html"):
        return f"{origin}{baseurl}/{relative_url[:-len('index.html')]}"
    return f"{origin}{baseurl}/{relative_url}"


def decode_url_component(value: str, label: str) -> tuple[str | None, str | None]:
    decoded = value
    for _ in range(8):
        try:
            next_value = unquote(decoded, errors="strict")
        except UnicodeDecodeError:
            return None, f"{label} contains invalid percent-encoded bytes"
        if next_value == decoded:
            return decoded, None
        decoded = next_value
    if unquote(decoded, errors="strict") != decoded:
        return None, f"{label} exceeds the percent-decoding limit"
    return decoded, None


def normalize_origin(
    parts: SplitResult,
) -> tuple[tuple[str, str, int] | None, str | None]:
    scheme = parts.scheme.lower()
    if scheme not in {"http", "https"}:
        return None, f"unsupported URL scheme {parts.scheme!r}"
    if parts.username is not None or parts.password is not None:
        return None, "userinfo is not allowed in rendered links"
    if "\\" in parts.netloc or "%" in parts.netloc:
        return None, "URL authority contains an ambiguous encoded character"

    hostname = parts.hostname
    if not hostname:
        return None, "URL is missing a hostname"
    try:
        normalized_hostname = hostname.rstrip(".").encode("idna").decode("ascii").lower()
        port = parts.port
    except (UnicodeError, ValueError) as exc:
        return None, f"invalid URL authority: {exc}"
    if port is None:
        port = 443 if scheme == "https" else 80
    return (scheme, normalized_hostname, port), None


def normalize_web_path(raw_path: str) -> tuple[str | None, bool, str | None]:
    path, error = decode_url_component(raw_path, "URL path")
    if error:
        return None, False, error
    assert path is not None
    path = path.replace("\\", "/")
    if any(ord(character) < 32 or ord(character) == 127 for character in path):
        return None, False, "URL path contains a control character"
    if "//" in path:
        return None, False, "URL path contains an ambiguous repeated slash"

    trailing_slash = path.endswith("/") or path in {"", "."}
    normalized = posixpath.normpath(path or "/")
    if not normalized.startswith("/"):
        normalized = f"/{normalized}"
    return normalized, trailing_slash, None


def validate_unjoined_reference(
    reference: str,
    page_url: str,
    origin: str,
) -> str | None:
    raw_parts = urlsplit(reference)
    if raw_parts.scheme.lower() not in {"", "http", "https"}:
        return None

    expected_origin, expected_error = normalize_origin(urlsplit(origin))
    if expected_error or expected_origin is None:
        return f"invalid configured origin {origin!r}"

    if raw_parts.scheme or raw_parts.netloc:
        candidate_url = reference
        if not raw_parts.scheme:
            candidate_url = f"{urlsplit(page_url).scheme}:{reference}"
        candidate_origin, candidate_error = normalize_origin(urlsplit(candidate_url))
        if candidate_error:
            return candidate_error
        if candidate_origin != expected_origin:
            return None

    raw_path, error = decode_url_component(raw_parts.path, "URL path")
    if error:
        return error
    assert raw_path is not None

    for raw_segment in raw_parts.path.replace("\\", "/").split("/"):
        if not raw_segment or raw_segment in {".", ".."}:
            continue
        decoded_segment, segment_error = decode_url_component(
            raw_segment, "URL path segment"
        )
        if segment_error:
            return segment_error
        if decoded_segment in {".", ".."}:
            return "URL path contains an encoded dot segment"

    raw_path = raw_path.replace("\\", "/")
    if any(ord(character) < 32 or ord(character) == 127 for character in raw_path):
        return "URL path contains a control character"
    if "//" in raw_path:
        return "URL path contains an ambiguous repeated slash"
    return None


def map_rendered_target(
    site_dir: Path,
    resolved_url: str,
    origin: str,
    baseurl: str,
) -> tuple[Path | None, str, str | None]:
    parts = urlsplit(resolved_url)
    if parts.scheme.lower() not in {"http", "https"}:
        return None, "", None

    resolved_origin, origin_error = normalize_origin(parts)
    if origin_error:
        return None, "", origin_error
    expected_origin_parts = urlsplit(origin)
    expected_origin, expected_origin_error = normalize_origin(expected_origin_parts)
    if expected_origin_error or expected_origin is None:
        return None, "", f"invalid configured origin {origin!r}"
    assert resolved_origin is not None
    if resolved_origin != expected_origin:
        if resolved_origin[1] == expected_origin[1]:
            return None, "", f"same-host URL changes origin: {resolved_url}"
        return None, "", None

    path, trailing_slash, path_error = normalize_web_path(parts.path)
    if path_error:
        return None, "", path_error
    assert path is not None
    if path != baseurl and not path.startswith(f"{baseurl}/"):
        return None, "", f"same-origin URL is outside {baseurl!s}: {resolved_url}"
    raw_fragment = parts.fragment

    relative = path[len(baseurl) :].lstrip("/")
    if not relative:
        candidate = site_dir / "index.html"
    elif trailing_slash:
        candidate = site_dir / relative / "index.html"
    else:
        candidate = site_dir / relative

    if candidate.is_dir():
        candidate /= "index.html"
    elif not candidate.exists() and not candidate.suffix:
        candidate /= "index.html"
    try:
        candidate.resolve().relative_to(site_dir.resolve())
    except ValueError:
        return None, "", f"rendered target escapes site artifact: {resolved_url}"
    return candidate, raw_fragment, None


def verify_rendered_site(
    site_dir: Path,
    baseurl: str,
    page_languages: dict[Path, str],
    expected_assets: set[Path],
) -> list[str]:
    errors: list[str] = []
    if not site_dir.is_dir():
        return [f"{site_dir}: rendered site directory does not exist"]

    baseurl = f"/{baseurl.strip('/')}" if baseurl.strip("/") else ""
    if not baseurl:
        errors.append("--baseurl must not be empty")
        return errors

    expected_pages = set(page_languages)
    rendered_pages = {
        path.relative_to(site_dir)
        for path in site_dir.rglob("*.html")
        if path.is_file()
    }
    if len(rendered_pages) != EXPECTED_PAGE_COUNT:
        errors.append(
            f"{site_dir}: expected {EXPECTED_PAGE_COUNT} rendered HTML pages, "
            f"found {len(rendered_pages)}"
        )

    missing_pages = sorted(expected_pages - rendered_pages)
    unexpected_pages = sorted(rendered_pages - expected_pages)
    if missing_pages:
        errors.append(
            "missing rendered pages: " + ", ".join(str(path) for path in missing_pages)
        )
    if unexpected_pages:
        errors.append(
            "unexpected rendered pages: "
            + ", ".join(str(path) for path in unexpected_pages)
        )

    leaked_guides = sorted(
        path.relative_to(site_dir)
        for path in site_dir.rglob("*")
        if path.is_file() and "teaching-guide" in path.name.lower()
    )
    if leaked_guides:
        errors.append(
            "trainer guide content leaked into rendered site: "
            + ", ".join(str(path) for path in leaked_guides)
        )

    missing_assets = sorted(
        path
        for path in expected_assets
        if not (site_dir / path).is_file()
    )
    if missing_assets:
        errors.append(
            "downloadable assets missing from rendered site: "
            + ", ".join(str(path) for path in missing_assets)
        )
    if not (site_dir / "assets" / "site.css").is_file():
        errors.append(f"{site_dir}: missing assets/site.css")

    symlinked_files = sorted(
        path.relative_to(site_dir)
        for path in site_dir.rglob("*")
        if path.is_symlink()
    )
    if symlinked_files:
        errors.append(
            "rendered site must not contain symlinks: "
            + ", ".join(str(path) for path in symlinked_files)
        )

    expected_files = (
        expected_pages
        | expected_assets
        | {Path("assets/site.css")}
        | EXPECTED_GENERATED_FILES
    )
    rendered_files = {
        path.relative_to(site_dir)
        for path in site_dir.rglob("*")
        if path.is_file()
    }
    missing_files = sorted(expected_files - rendered_files)
    unexpected_files = sorted(rendered_files - expected_files)
    if missing_files:
        errors.append(
            "rendered site file allowlist is missing: "
            + ", ".join(str(path) for path in missing_files)
        )
    if unexpected_files:
        errors.append(
            "rendered site contains files outside the allowlist: "
            + ", ".join(str(path) for path in unexpected_files)
        )

    parsed_pages: dict[Path, ReferenceParser] = {}
    for relative_page in sorted(rendered_pages):
        page_path = site_dir / relative_page
        parser = ReferenceParser()
        parser.feed(page_path.read_text(encoding="utf-8"))
        parsed_pages[relative_page] = parser

        expected_language = page_languages.get(relative_page)
        if expected_language and parser.html_lang != expected_language:
            errors.append(
                f"{relative_page}: expected <html lang={expected_language!r}>, "
                f"found {parser.html_lang!r}"
            )

    for relative_page, parser in parsed_pages.items():
        page_url = page_url_for_output(relative_page, DEFAULT_ORIGIN, baseurl)
        for reference in parser.references:
            if not reference or reference.startswith(("mailto:", "tel:", "data:", "javascript:")):
                continue

            reference_error = validate_unjoined_reference(reference, page_url, DEFAULT_ORIGIN)
            if reference_error:
                errors.append(f"{relative_page}: {reference_error}")
                continue
            resolved = urljoin(page_url, reference)
            target, raw_fragment, mapping_error = map_rendered_target(
                site_dir, resolved, DEFAULT_ORIGIN, baseurl
            )
            if mapping_error:
                errors.append(f"{relative_page}: {mapping_error}")
                continue
            if target is None:
                continue
            if target.suffix.lower() == ".md":
                errors.append(
                    f"{relative_page}: rendered internal link still points to Markdown: "
                    f"{reference!r}"
                )
            if not target.is_file():
                errors.append(
                    f"{relative_page}: rendered target does not exist: {reference!r} "
                    f"(resolved to {target.relative_to(site_dir)})"
                )
                continue
            if not raw_fragment:
                continue
            target_relative = target.relative_to(site_dir)
            if target_relative not in parsed_pages:
                errors.append(
                    f"{relative_page}: fragment is attached to a non-HTML rendered "
                    f"target: {reference!r}"
                )
                continue
            anchors = parsed_pages[target_relative].anchors
            if raw_fragment in anchors:
                continue
            try:
                decoded_fragment = unquote(raw_fragment, errors="strict")
            except UnicodeDecodeError:
                errors.append(
                    f"{relative_page}: rendered fragment target does not exist: "
                    f"{reference!r}"
                )
                continue
            if decoded_fragment not in anchors:
                errors.append(
                    f"{relative_page}: rendered fragment target does not exist: "
                    f"{reference!r}"
                )

    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate the MS-4019 Jekyll source and rendered GitHub Pages site."
    )
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=Path("docs"),
        help="Jekyll source directory (default: docs)",
    )
    parser.add_argument(
        "--site-dir",
        type=Path,
        help="Rendered Jekyll output directory. Omit for source-only validation.",
    )
    parser.add_argument(
        "--baseurl",
        default="/MS-4019",
        help="GitHub Pages base path used to validate rendered links (default: /MS-4019)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source_dir = args.source_dir if args.source_dir.is_absolute() else ROOT / args.source_dir
    errors, page_languages, assets = verify_source(source_dir.resolve())

    if args.site_dir is not None:
        site_dir = args.site_dir if args.site_dir.is_absolute() else ROOT / args.site_dir
        errors.extend(
            verify_rendered_site(
                site_dir.resolve(), args.baseurl, page_languages, assets
            )
        )

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    if args.site_dir is None:
        print(
            f"PASS: {EXPECTED_PAGE_COUNT} source pages, "
            f"{EXPECTED_ASSET_COUNT} assets, 0 broken internal links"
        )
    else:
        print(
            f"PASS: {EXPECTED_PAGE_COUNT} rendered pages and "
            f"{EXPECTED_ASSET_COUNT} assets; all internal links and baseurl boundaries valid"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
