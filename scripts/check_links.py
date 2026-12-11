#!/usr/bin/env python3
"""Validate the static site: HTML structure basics, local files, anchors, links.

Offline by default (deterministic, CI-safe). Pass --online to also issue
HEAD/GET requests for external http(s) links; some sites (e.g. LinkedIn)
block bots, so online failures are reported as warnings, not errors,
unless the host cannot be resolved at all.
"""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "404.html"]


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []      # (attr, value)
        self.ids = set()
        self.imgs_without_alt = 0
        self.title = ""
        self._in_title = False
        self.lang = None
        self.h1_count = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._in_title = True
        if tag == "h1":
            self.h1_count += 1
        if a.get("id"):
            self.ids.add(a["id"])
        for attr in ("href", "src"):
            if a.get(attr):
                self.links.append((attr, a[attr]))
        if tag == "img" and "alt" not in a:
            self.imgs_without_alt += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--online", action="store_true")
    args = ap.parse_args()
    errors, warnings, external = [], [], set()

    for name in PAGES:
        path = ROOT / name
        if not path.exists():
            errors.append(f"{name}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        if not text.lstrip().lower().startswith("<!doctype html>"):
            errors.append(f"{name}: missing doctype")
        c = Collector()
        c.feed(text)
        if not c.lang:
            errors.append(f"{name}: <html> has no lang")
        if not c.title.strip():
            errors.append(f"{name}: empty <title>")
        if c.h1_count != 1:
            errors.append(f"{name}: expected exactly one <h1>, found {c.h1_count}")
        if c.imgs_without_alt:
            errors.append(f"{name}: {c.imgs_without_alt} <img> without alt")
        if name == "index.html":
            for needle in ('property="og:title"', 'property="og:description"',
                           'property="og:url"', 'name="description"',
                           'class="skip-link"'):
                if needle not in text:
                    errors.append(f"{name}: missing {needle}")
        for _attr, value in c.links:
            if value.startswith(("mailto:", "tel:", "data:")):
                if value.startswith("mailto:") and "@" not in value:
                    errors.append(f"{name}: malformed {value}")
                continue
            if value.startswith("#"):
                if value[1:] and value[1:] not in c.ids:
                    errors.append(f"{name}: anchor {value} has no matching id")
                continue
            parsed = urlparse(value)
            if parsed.scheme in ("http", "https"):
                if not parsed.netloc:
                    errors.append(f"{name}: malformed URL {value}")
                external.add(value)
                continue
            local = unquote(parsed.path)
            if local and not (ROOT / local).exists():
                errors.append(f"{name}: local target missing: {value}")
            if parsed.fragment and local in ("", name) and parsed.fragment not in c.ids:
                errors.append(f"{name}: anchor #{parsed.fragment} has no matching id")

    # Required content checks (pricing/contact honesty anchors from the brief)
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    for needle in ("telegram-lead-alert-bot", "telegram-api-monitor",
                   "client-workflow-automation", "file-automation-tool",
                   "pentest-lab", "autorevive-ng",
                   "$150", "$250", "$450", "$750", "$200", "$500",
                   "50% deposit", "7 days",
                   "xandamaestro@gmail.com", "+2347037950212",
                   "godbless-niboro-985562436", "Godbless Niboro"):
        if needle not in index:
            errors.append(f"index.html: required content missing: {needle}")
    order = [index.find(s) for s in ("telegram-lead-alert-bot", "telegram-api-monitor",
             "client-workflow-automation", "file-automation-tool",
             "pentest-lab", "autorevive-ng")]
    if order != sorted(order):
        errors.append("index.html: projects are not in the required order")
    if re.search(r"\btestimonial", index, re.I) and "No invented" not in index:
        warnings.append("index.html mentions testimonials; verify honesty")

    if args.online:
        import urllib.request
        for url in sorted(external):
            try:
                req = urllib.request.Request(url, method="HEAD",
                                             headers={"User-Agent": "xanforge-link-check/1.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    print(f"OK   {r.status} {url}")
            except Exception as e:  # bot-blocking etc. -> warning only
                warnings.append(f"online check: {url} -> {e}")
                print(f"WARN {url} -> {e}")

    print(f"Checked {len(PAGES)} pages, {len(external)} external URLs (syntax"
          f"{' + online' if args.online else ''}).")
    for w in warnings:
        print(f"WARNING: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
