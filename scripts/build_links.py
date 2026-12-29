#!/usr/bin/env python3
"""Cross-links inside the text: a company name, a concept or a topic that has its own page
becomes a link to that page (class "xl"), in the same language as the text around it.

  - terms come from data/links.json (topics) and from each company page's h1 (company names)
  - a term is used only if the target page itself contains it, each target is linked once per
    page and language, never from a page to itself, never inside headings, links or buttons
  - Persian text links to X.html, English text to X.en.html, other editions to X.<lang>.html

Run it last in the build chain. The other build scripts call strip() on what they read, because
translations are keyed by whole text nodes; running this script twice changes nothing.
  python3 scripts/build_links.py           write the links
  python3 scripts/build_links.py --strip   remove them
  python3 scripts/build_links.py --report  print what links where, write nothing
  python3 scripts/build_links.py --changed only the pages changed since the last Search upkeep commit
                                           ("Update search metadata") or in the working tree; a full run
                                           when anything the links depend on changed (see changed_pages)
  python3 scripts/build_links.py --light   like --changed, but never a full run (18 Dec 2026): when the terms, targets
                                           or script changed, only the changed pages are linked and the saved
                                           fingerprint is kept, so the nightly full run (no option) redoes every page
A full run links the pages in parallel, one process per CPU.
"""
import functools
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)
LANGS = ("en", "ar", "tr", "ru", "zh", "pt", "es", "fr", "de")
XL = re.compile(r'<a class="xl" href="[^"]*">(.*?)</a>', re.S)
TOK = re.compile(r"<!--.*?-->|<(script|style|svg|template|noscript|textarea)\b.*?</\1\s*>|"
                 r"<[a-zA-Z/!][^<>\"']*(?:(?:\"[^\"]*\"|'[^']*')[^<>\"']*)*>|[^<]+|<", re.S | re.I)
TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "li", "dd", "blockquote", "td"}
NEVER = {"a", "button", "h1", "h2", "h3", "h4", "h5", "h6", "nav", "header", "footer", "label", "select", "option",
         "sup", "sub", "code", "pre", "summary", "th", "dt", "figcaption", "caption", "title", "head", "time", "cite"}
NOCLASS = re.compile(r"\b(sources|subtitle|k-tagline|k-ref|tagline|breadcrumb|byline|meta|lang-btn|language-toggle|"
                     r"ir-rank|ir-tags|ir-v|quiz|self-check|answer|option|disclaimer|share|toc|chip|tag|badge|kicker|"
                     r"hero-lede|hero-paths|art-tag|foot|caption|credit|note-src)\b")
FA = re.compile(r"[؀-ۿ]")
ZW = "‌"
MAX_PER_BLOCK = 3
SUFFIX = {"en": ("s", "es"), "ru": None, "tr": None, "de": None, "pt": ("s", "es"), "es": ("s", "es"), "fr": ("s",)}


def strip(s):
    """Remove the links this script wrote, leaving the words."""
    return XL.sub(r"\1", s) if 'class="xl"' in s else s


def text_of(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def page_lang(name):
    parts = name.split(".")
    return parts[-2] if len(parts) > 2 and parts[-2] in LANGS else "fa"


def file_of(stem, lang):
    return stem + (".html" if lang == "fa" else f".{lang}.html")


def norm(s):
    return s.replace(ZW, "").replace(" ", "").lower()


def company_names():
    out = {}
    for p in sorted(ROOT.glob("*.html")):
        if p.name.count(".") > 1:
            continue
        s = fa_only.restore(p.read_text(encoding="utf-8"))
        if "Iranian Companies" not in s[:4000]:
            continue
        m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        if not m:
            continue
        fa = re.search(r'lang="fa"[^>]*>(.*?)</span>', m.group(1), re.S)
        en = re.search(r'lang="en"[^>]*>(.*?)</span>', m.group(1), re.S)
        if not fa or not en:
            continue
        clean = lambda t: re.sub(r"\s*\(.*?\)", "", text_of(t)).strip()
        e = re.sub(r"\s+(Co\.|Company|Co)$", "", clean(en.group(1))).rstrip("!")
        out[p.stem] = {"fa": [clean(fa.group(1))], "en": ["=" + e]}
    return out


def term_regex(term, lang):
    cs = term.startswith("=")
    t = term[1:] if cs else term
    pat = re.escape(t).replace(re.escape(ZW), f"[{ZW} ]?").replace(r"\ ", r"[  ]")
    return pat, cs


def load():
    cfg = json.loads((ROOT / "data" / "links.json").read_text(encoding="utf-8"))
    targets = company_names()
    targets.update({k: v for k, v in cfg["company_names"].items()})
    for k, v in cfg["topics"].items():
        for lang, terms in v.items():
            targets.setdefault(k, {}).setdefault(lang, [])
            targets[k][lang] = targets[k][lang] + [t for t in terms if t not in targets[k][lang]]
    trusted = set(cfg.get("trusted", [])) | set(cfg["company_names"])
    dropped = []
    table = {}   # lang -> [(pattern, case_sensitive, target, term)]
    for stem, by_lang in targets.items():
        for lang, terms in by_lang.items():
            f = ROOT / file_of(stem, lang)
            if not f.exists():
                continue
            body = norm(text_of(strip(fa_only.restore(f.read_text(encoding="utf-8")))))
            for term in terms:
                bare = term.lstrip("=")
                if stem not in trusted and norm(bare) not in body:
                    dropped.append((stem, lang, bare))
                    continue
                pat, cs = term_regex(term, lang)
                table.setdefault(lang, []).append((pat, cs, stem, bare))
    rx = {}
    for lang, rows in table.items():
        rows.sort(key=lambda r: -len(r[3]))
        rx[lang] = (alternation(rows, range(len(rows))), rows)
    return cfg, rx, dropped


def alternation(rows, which):
    """These rows as one pattern, longest first, each row a named group."""
    parts = [f"(?P<g{i}>{'' if rows[i][1] else '(?i:'}{rows[i][0]}{'' if rows[i][1] else ')'})" for i in which]
    return re.compile("|".join(parts) or "(?!)")


LOOSE = {ord(c): None for c in ZW + " \u00a0\u0307"} | {0x131: "i"}


def loose(s):
    """A spelling in which a term equals every text its pattern accepts: no case, spaces or half-spaces."""
    return s.casefold().translate(LOOSE)


def on_page(rx, src):
    """The same tables with a pattern of only the terms that occur in this page (29 Dec 2026). Trying all 1,400 terms at
    every letter took close to an hour of computing for the whole site, more than a run may last; the links are the same."""
    have, out = loose(src), {}
    for lang, (_, rows) in rx.items():
        out[lang] = (alternation(rows, [i for i, r in enumerate(rows) if _loose_term(r[3]) in have]), rows)
    return out


@functools.lru_cache(maxsize=None)
def _loose_term(term):
    return loose(term)


def is_letter(ch, lang):
    if not ch:
        return False
    if lang == "zh":
        return False
    return ch.isalnum() or ch == ZW or ch == "_"


AVOID = []
# "Lesson 13" in the text of another lesson links to that lesson. Only there (24 Dec 2026): in a book summary "Lesson 5"
# is the book's own fifth lesson, and 694 book pages were linking theirs to the site's lessons on crypto and saving.
LESSON = {"fa": r"درس[ \u200c]([۰-۹]{1,2})", "en": r"Lesson (\d{1,2})", "ar": r"الدرس (\d{1,2})", "tr": r"Ders (\d{1,2})",
          "ru": r"[Уу]рок[а-я]{0,2} (\d{1,2})", "zh": r"第 ?(\d{1,2}) ?课", "pt": r"(?:[Ll]ição|[Aa]ula) (\d{1,2})",
          "es": r"[Ll]ección (\d{1,2})", "fr": r"[Ll]eçon (\d{1,2})", "de": r"Lektion (\d{1,2})"}
LESSON = {k: re.compile(v) for k, v in LESSON.items()}


def find(text, lang, rx, used, self_stem, budget):
    """Yield (start, end, target) for the links to make in one text node."""
    pattern, rows = rx
    pos, out = 0, []
    while budget > len(out):
        m = pattern.search(text, pos)
        if not m:
            break
        row = rows[int(m.lastgroup[1:])]
        a, b, stem = m.start(), m.end(), row[2]
        pos = a + 1
        if stem == self_stem or stem in used:
            pos = b
            continue
        if a and is_letter(text[a - 1], lang):
            continue
        around = text[max(0, a - 30):b + 30].lower()
        if any(x in around for x in AVOID):
            continue
        rest = text[b:]
        if lang in ("fa", "ar"):
            sfx = re.match("(?:" + ZW + r"(?:های|ها|هایی|ی)|های|ها)(?![\u0600-\u06FF" + ZW + "])", rest) if lang == "fa" else None
            if sfx:
                b += sfx.end()
            elif rest[:1] and is_letter(rest[0], lang):
                continue
        elif lang != "zh":
            tail = re.match(r"\w*", rest).group(0)
            allowed = SUFFIX.get(lang, ())
            if tail:
                if allowed is None and len(tail) <= 3:
                    b += len(tail)
                elif allowed and tail in allowed:
                    b += len(tail)
                else:
                    continue
        used.add(stem)
        out.append((a, b, stem))
        pos = b
    for m in LESSON[lang].finditer(text) if lang in LESSON and re.fullmatch(r"lesson\d\d", self_stem) else ():
        if len(out) >= budget:
            break
        n = int(m.group(1).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")))
        stem, a, b = f"lesson{n:02d}", m.start(), m.end()
        if stem == self_stem or stem in used or text[b:b + 1].isdigit() or any(a < y and x < b for x, y, _ in out):
            continue
        used.add(stem)
        out.append((a, b, stem))
    return sorted(out)


def link_page(src, name, rx, existing, stats):
    flang = page_lang(name)
    stem = name.split(".")[0]
    used = {}       # text language -> targets already linked
    stack = []      # (tag, region, block, never)
    out = []
    in_body = False
    block_count = [0]
    for m in TOK.finditer(src):
        tok = m.group(0)
        if tok[0] != "<" or tok == "<":
            if not in_body or not stack or not tok.strip():
                out.append(tok)
                continue
            region = next((s[1] for s in reversed(stack) if s[1]), None)
            blocked = any(s[3] for s in stack)
            in_block = any(s[2] for s in stack)
            if blocked or not in_block:
                out.append(tok)
                continue
            has_fa = bool(FA.search(tok))
            if flang in ("fa", "en"):
                tl = region if region in ("fa", "en") else ("fa" if has_fa else None)
                if tl == "en" and has_fa:
                    tl = None
            elif flang == "ar":
                tl = "ar" if (region in (None, "fa", "ar") and has_fa) else None
            else:
                tl = flang if (region != "fa" and not has_fa) else None
            if not tl or tl not in rx:
                out.append(tok)
                continue
            hits = find(tok, tl, rx[tl], used.setdefault(tl, set()), stem, MAX_PER_BLOCK - block_count[0])
            if not hits:
                out.append(tok)
                continue
            buf, last = [], 0
            for a, b, target in hits:
                href = file_of(target, tl)
                if href not in existing:
                    used[tl].discard(target)
                    continue
                buf.append(tok[last:a])
                buf.append(f'<a class="xl" href="{href}">{tok[a:b]}</a>')
                last = b
                block_count[0] += 1
                stats[(name, href)] = tok[a:b]
            buf.append(tok[last:])
            out.append("".join(buf))
            continue
        out.append(tok)
        t = TAG.match(tok)
        if not t:
            continue
        closing, tag = t.group(1) == "/", t.group(2).lower()
        if tag == "body":
            in_body = not closing
        if tag in VOID or tok.endswith("/>") or tag in ("script", "style", "svg", "template", "noscript", "textarea"):
            continue
        if closing:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == tag:
                    del stack[i:]
                    break
            if tag in BLOCK:
                block_count[0] = 0
            continue
        lang = re.search(r'\slang="([a-z]{2})', tok)
        region = lang.group(1) if lang else None
        cls = re.search(r'\sclass="([^"]*)"', tok)
        idm = re.search(r'\sid="([^"]*)"', tok)
        if not region and idm and idm.group(1) in ("fa-content", "en-content"):
            region = idm.group(1)[:2]
        never = tag in NEVER or bool(cls and NOCLASS.search(cls.group(1))) or 'translate="no"' in tok \
            or " data-en=" in tok or " hidden" in tok and tag != "div"
        if tag in BLOCK:
            block_count[0] = 0
        if tag == "a" and any(x[2] for x in stack):
            href = re.search(r'href="([^"#?:]+)\.html', tok)
            if href:   # already linked by hand in the text: do not link the same page again
                for l in ("fa", "en", flang):
                    used.setdefault(l, set()).add(href.group(1).split(".")[0])
        stack.append((tag, region, tag in BLOCK, never))
    return "".join(out)


STATE = ROOT / "data" / "seo" / "links-state.json"


def fingerprint(cfg, rx, existing):
    """Everything besides a page's own text that decides its links: the term table, the avoid and skip lists,
    which target pages exist (lesson pages included) and this script. Same fingerprint, same links on an
    unchanged page; so only changed pages need the work."""
    rows = sorted((lang, stem, term, pat, cs) for lang, (_, table) in rx.items() for (pat, cs, stem, term) in table)
    stems = {stem for (_, stem, _, _, _) in rows} | {f"lesson{n:02d}" for n in range(100)}
    targets = sorted(f for f in (file_of(st, lang) for st in stems for lang in ("fa",) + LANGS) if f in existing)
    blob = json.dumps([rows, sorted(cfg.get("avoid", [])), sorted(cfg["skip_sources"]), targets,
                       hashlib.sha256(Path(__file__).read_bytes()).hexdigest()], ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def _same(a, b, name):
    """The same page, links aside; the committed Persian page is packed (fa_only.py), the one just built is not."""
    form = lambda s: fa_only.apply(strip(fa_only.restore(s)), name)
    return strip(a) == strip(b) or form(a) == form(b)


def _only_pictures_moved(base, names):
    """Pages whose commits since base changed nothing but the address of their pictures (scripts/media_site.py): a
    night that moves a folder touches 2,000 pages, and none of them needs its links made again."""
    names, out = sorted(names), set()
    r = subprocess.run(["git", "cat-file", "--batch"], cwd=ROOT, capture_output=True,
                       input="".join(f"{c}:{n}\n" for n in names for c in (base, "HEAD")).encode())
    data, at, texts = r.stdout, 0, []
    for _ in range(2 * len(names)):
        end = data.find(b"\n", at)
        if r.returncode or end < 0:
            return set()
        head = data[at:end].split()
        at = end + 1
        if head[-1] == b"missing":
            texts.append(None)
            continue
        size = int(head[2])
        texts.append(data[at:at + size].decode("utf-8", "replace"))
        at += size + 1
    for n, old, new in zip(names, texts[::2], texts[1::2]):
        if old is not None and new is not None and fa_only.media_site.local(old) == fa_only.media_site.local(new):
            out.add(n)
    return out


def changed_pages(fp, light=False):
    """(pages to link, pages to restore) in --changed mode, or None for a full run.
    Full run: no saved fingerprint, a different one (a new company or topic page, data/links.json, this script, ...),
    or no earlier Search upkeep commit to compare with. Otherwise:
      * to link: top-level pages changed since that commit, and pages whose text the working tree changed;
      * to restore: pages the earlier build steps of this run only stripped of their links (same text as the
        committed page). The committed page is this script's own output for that text with the same fingerprint,
        so it is written back as it is, which is exactly what linking the page again would give."""
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        state = {}
    if state.get("fingerprint") != fp and not light:
        return None
    # the commit the last saved run linked (18 Dec 2026). The Search upkeep commit itself is no base: it is rebased onto
    # whatever reached main during the run, and those pages were never linked (the merges of 08:23 lost 23 links on
    # books.html that way). Older state files have no linked_at: then the last upkeep commit, as before.
    base = state.get("linked_at") or ""
    if not base or git("merge-base", "--is-ancestor", base, "HEAD") is None:
        base = (git("log", "-1", "--format=%H", "--grep=^Update search metadata$", "HEAD") or "").strip()
    committed = git("diff", "--name-only", f"{base}..HEAD") if base else None
    status = git("status", "--porcelain", "--untracked-files=all")
    if committed is None or status is None:
        return None
    page = lambda n: "/" not in n and n.endswith(".html") and (ROOT / n).is_file()
    since = {n for n in committed.split() if page(n)}
    since -= _only_pictures_moved(base, since)
    touched = {n for n in (line[3:].strip('"') for line in status.splitlines()) if page(n)} - since
    restore = {}
    for n in touched:
        head = git("show", f"HEAD:{n}")
        if head is not None and _same(head, (ROOT / n).read_text(encoding="utf-8"), n):
            restore[n] = head
    return since | (touched - set(restore)), restore


_JOB = {}


def _link_one(name):
    """One page, in a worker process: (name, new text or None when unchanged, its links). The term tables are
    inherited from the parent (fork), so every page gets exactly what a one-process run gives it."""
    rx, existing, skip = _JOB["rx"], _JOB["existing"], _JOB["skip"]
    s = fa_only.restore((ROOT / name).read_text(encoding="utf-8"))
    base = strip(s)
    stats = {}
    new = base if name.split(".")[0] in skip else link_page(base, name, on_page(rx, base), existing, stats)
    if strip(new) != base:
        return name, "", stats, True
    return name, (new if new != s else None), stats, False


def link_all(work, rx, existing, skip):
    """Link the pages (in parallel when there are many): {name: new text} for the pages that change, and the links."""
    _JOB.update(rx=rx, existing=existing, skip=skip)
    names = [p.name for p in work]
    procs = min(os.cpu_count() or 1, 8)
    if len(names) > 40 and procs > 1:
        import multiprocessing
        with multiprocessing.get_context("fork").Pool(procs) as pool:
            results = pool.map(_link_one, names, chunksize=8)
    else:
        results = [_link_one(n) for n in names]
    out, stats = {}, {}
    for name, new, st, bad in results:
        if bad:
            raise SystemExit(f"text changed on {name}; nothing written for it")
        stats.update(st)
        if new is not None:
            out[name] = new
    return out, stats


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    pages = sorted(p for p in ROOT.glob("*.html"))
    if mode == "--strip":
        n = 0
        for p in pages:
            s = p.read_text(encoding="utf-8")
            t = strip(s)
            if t != s:
                p.write_text(t, encoding="utf-8")
                n += 1
        print(f"links removed from {n} pages")
        return
    cfg, rx, dropped = load()
    AVOID[:] = [x.lower() for x in cfg.get("avoid", [])]
    skip = set(cfg["skip_sources"])
    existing = {p.name for p in pages}
    fp = fingerprint(cfg, rx, existing)
    work = pages
    keep_fp = False
    if mode in ("--changed", "--light"):
        old = {}
        try:
            old = json.loads(STATE.read_text(encoding="utf-8"))
        except (FileNotFoundError, ValueError):
            pass
        plan = changed_pages(fp, light=(mode == "--light"))
        if mode == "--light" and old.get("fingerprint") != fp:
            keep_fp = True   # terms, targets or script changed: the nightly full run links every page again
            print("cross-links: terms, targets or script changed; the nightly full run relinks every page")
        if plan is None and mode == "--changed":
            print("cross-links: full run (no saved fingerprint, or the terms, targets or script changed)")
        elif plan is None:
            pass
        else:
            only, restore = plan
            for n, head in restore.items():
                (ROOT / n).write_text(head, encoding="utf-8")
            work = [p for p in pages if p.name in only]
            print(f"cross-links: {len(work)} changed pages linked, {len(restore)} restored as committed, of {len(pages)}")
    if mode == "--light" and plan is None:
        # no saved state and no earlier upkeep commit to compare with: only the working tree's pages
        status = git("status", "--porcelain", "--untracked-files=all") or ""
        only = {n for n in (line[3:].strip('"') for line in status.splitlines()) if "/" not in n and n.endswith(".html")}
        work = [p for p in pages if p.name in only]
        print(f"cross-links: no saved state; {len(work)} pages of the working tree linked")
    new_text, stats = link_all(work, rx, existing, skip)
    changed = len(new_text)
    if mode != "--report":
        for name, text in new_text.items():
            (ROOT / name).write_text(text, encoding="utf-8")
        packed, _ = fa_only.tree_of_pages()   # last step of the page builds: Persian pages carry Persian only
        print(f"Persian only: {len(packed)} pages packed")
        media = fa_only.media_site.tree()   # and moved pictures are asked for at the media site
        print(f"media site: {len(media)} files point there")
        STATE.parent.mkdir(parents=True, exist_ok=True)
        saved = fp
        if keep_fp:
            saved = old.get("fingerprint") or ""
        STATE.write_text(json.dumps({"fingerprint": saved, "linked_at": (git("rev-parse", "HEAD") or "").strip()}, indent=1) + "\n", encoding="utf-8")
    by_target = Counter(h for (_, h) in stats)
    by_page = Counter(n for (n, _) in stats)
    print(f"{len(stats)} links on {len(by_page)} pages ({changed} files changed); {len(dropped)} glossary terms unused")
    if mode == "--report":
        for (n, h), w in sorted(stats.items()):
            print(f"{n}\t{h}\t{w}")
        print("-- terms not found on their own target page:")
        for d in dropped:
            print("  ", *d)
        print("-- most linked:", by_target.most_common(25))


if __name__ == "__main__":
    main()
