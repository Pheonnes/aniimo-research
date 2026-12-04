#!/usr/bin/env python3
"""Low-cost Aniimo source change monitor; standard library only. Checks one rotating secondary source per 15-minute slot."""

from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MONITOR_DIR = ROOT / "data" / "research-monitor"
CONFIG_PATH = MONITOR_DIR / "sources.json"
STATE_PATH = MONITOR_DIR / "state.json"
CHANGE_LOG_PATH = MONITOR_DIR / "change-log.jsonl"
SKIP_TAGS = {"script", "style", "noscript", "svg", "template", "iframe"}


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class VisibleTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.hidden_depth = 0
        self.title_depth = 0
        self.title_parts: list[str] = []
        self.text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in SKIP_TAGS:
            self.hidden_depth += 1
        if tag == "title":
            self.title_depth += 1

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in SKIP_TAGS and self.hidden_depth:
            self.hidden_depth -= 1
        if tag == "title" and self.title_depth:
            self.title_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.hidden_depth:
            return
        cleaned = re.sub(r"\s+", " ", data).strip()
        if not cleaned:
            return
        self.text_parts.append(cleaned)
        if self.title_depth:
            self.title_parts.append(cleaned)

    def result(self) -> tuple[str, str]:
        visible = re.sub(r"\s+", " ", " ".join(self.text_parts)).strip()
        title = re.sub(r"\s+", " ", " ".join(self.title_parts)).strip()
        return title, visible


def load_json(path: Path, default: dict) -> dict:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def fetch_source(source: dict, policy: dict, previous: dict) -> dict:
    headers = {
        "User-Agent": policy["user_agent"],
        "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.5",
    }
    if previous.get("etag"):
        headers["If-None-Match"] = previous["etag"]
    if previous.get("last_modified"):
        headers["If-Modified-Since"] = previous["last_modified"]

    request = Request(source["url"], headers=headers, method="GET")
    timeout = int(policy.get("request_timeout_seconds", 20))

    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read(4_000_000)
            content_type = response.headers.get("Content-Type", "")
            if "html" not in content_type.lower() and "text" not in content_type.lower():
                raise ValueError(f"Unsupported content type: {content_type}")
            charset = response.headers.get_content_charset() or "utf-8"
            html = raw.decode(charset, errors="replace")
            parser = VisibleTextParser()
            parser.feed(html)
            title, visible_text = parser.result()
            if not visible_text:
                raise ValueError("No visible text extracted; baseline was not changed")
            fingerprint = hashlib.sha256(visible_text.encode("utf-8")).hexdigest()
            return {
                "ok": True,
                "status": response.status,
                "fingerprint": fingerprint,
                "title": title[:240],
                "excerpt": visible_text[:900],
                "etag": response.headers.get("ETag"),
                "last_modified": response.headers.get("Last-Modified"),
            }
    except HTTPError as error:
        if error.code == 304:
            return {"ok": True, "status": 304, "unchanged": True}
        return {"ok": False, "error": f"HTTP {error.code}: {error.reason}"}
    except (URLError, TimeoutError, ValueError, OSError) as error:
        return {"ok": False, "error": f"{type(error).__name__}: {error}"}


def main() -> int:
    config = load_json(CONFIG_PATH, {})
    policy = config.get("policy", {})
    sources = config.get("sources", [])
    if not sources:
        print("No sources configured.", file=sys.stderr)
        return 2

    state = load_json(STATE_PATH, {"schema_version": 1, "sources": {}})
    source_state = state.setdefault("sources", {})
    primary = [item for item in sources if item.get("tier") == "primary"]
    secondary = [item for item in sources if item.get("tier") == "secondary"]
    if not primary or not secondary:
        print("Configuration requires at least one primary and one secondary source.", file=sys.stderr)
        return 2

    quarter_hour_slot = int(time.time() // 900)
    selected_secondary = secondary[quarter_hour_slot % len(secondary)]
    selected = primary + [selected_secondary]
    detected_at = utc_now()
    changed_events: list[dict] = []
    successful = 0

    for source in selected:
        source_id = source["id"]
        previous = source_state.get(source_id, {})
        result = fetch_source(source, policy, previous)

        if not result.get("ok"):
            print(f"ERROR {source_id}: {result.get('error')}")
            continue

        successful += 1
        if result.get("unchanged"):
            print(f"UNCHANGED {source_id}: HTTP 304")
            continue

        new_fingerprint = result["fingerprint"]
        old_fingerprint = previous.get("fingerprint")
        if old_fingerprint is None:
            print(f"BASELINE {source_id}: {new_fingerprint[:12]}")
        elif old_fingerprint != new_fingerprint:
            event = {
                "event_id": hashlib.sha256(
                    f"{source_id}|{old_fingerprint}|{new_fingerprint}|{detected_at}".encode("utf-8")
                ).hexdigest()[:20],
                "detected_at": detected_at,
                "status": "UNREVIEWED",
                "source_id": source_id,
                "source_name": source["name"],
                "source_url": source["url"],
                "priority": source.get("priority", 99),
                "title": result.get("title", ""),
                "old_fingerprint": old_fingerprint,
                "new_fingerprint": new_fingerprint,
                "excerpt": result.get("excerpt", ""),
                "interpretation": "Page text changed. The underlying game fact, affected passage and significance have not yet been verified.",
            }
            changed_events.append(event)
            print(f"CHANGE {source_id}: {old_fingerprint[:12]} -> {new_fingerprint[:12]}")
        else:
            print(f"NO TEXT CHANGE {source_id}: {new_fingerprint[:12]}")

        # State timestamps change only when the visible content baseline changes.
        # This prevents an unnecessary commit on every successful scheduled poll.
        if old_fingerprint != new_fingerprint:
            source_state[source_id] = {
                "fingerprint": new_fingerprint,
                "title": result.get("title", ""),
                "last_content_change_or_baseline_at": detected_at,
                "etag": result.get("etag"),
                "last_modified": result.get("last_modified"),
            }

    if changed_events:
        with CHANGE_LOG_PATH.open("a", encoding="utf-8") as handle:
            for event in changed_events:
                handle.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")

    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(
        json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(f"Completed: {successful}/{len(selected)} source checks succeeded; {len(changed_events)} content changes detected.")
    return 0 if successful else 1


if __name__ == "__main__":
    raise SystemExit(main())
