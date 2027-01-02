#!/usr/bin/env python3
"""Links inside a PDF lead to ditoman.com, never to the folder of the computer that made the PDF.

make_pdf.py prints a page opened from disk, so a link to another Ditoman page comes out as file:///…/ditoman/x.html and
opens nothing for the reader. fix() gives every such link the public address; a link whose page does not exist is taken
out (the words stay). Nothing else in the file is touched: pages, text, pictures and fonts are copied as they are.

  python3 scripts/pdf_links.py                 every PDF in pdf/
  python3 scripts/pdf_links.py pdf/x.pdf ...   only these
  python3 scripts/pdf_links.py --check         only count what is left; exit code 1 if anything is

make_pdf.py writes the public address itself (public() below), so this is for PDFs made before 2 January 2027 or by an
older copy of that script.
"""
import pathlib
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://ditoman.com/"


def public(uri):
    """file:///any/folder/x.html#part -> https://ditoman.com/x.html#part; None when the site has no such page."""
    rest = uri[len("file:"):].lstrip("/")
    cut = min([i for i in (rest.find("#"), rest.find("?")) if i >= 0] or [len(rest)])
    parts = urllib.parse.unquote(rest[:cut]).split("/")
    for i in range(len(parts)):   # the clone may have any name and place: the longest end of the path that is a file here
        rel = "/".join(parts[i:])
        if rel and (ROOT / rel).is_file():
            return BASE + urllib.parse.quote("" if rel == "index.html" else rel) + rest[cut:]
    return None


def fix(path, write=True):
    """-> (links repaired, links taken out)"""
    import pikepdf
    path, good, gone = pathlib.Path(path), 0, 0
    with pikepdf.open(path) as pdf:
        for page in pdf.pages:
            notes = page.obj.get("/Annots")
            if notes is None:
                continue
            drop = []
            for i, note in enumerate(notes):
                act = note.get("/A")
                uri = str(act.get("/URI", "")) if act is not None else ""
                if not uri.startswith("file:"):
                    continue
                new = public(uri)
                if new:
                    act.URI = pikepdf.String(new)
                    good += 1
                else:
                    drop.append(i)
                    gone += 1
            for i in reversed(drop):
                del notes[i]
        if write and (good or gone):
            tmp = path.with_name(path.name + ".links")
            pdf.save(tmp, object_stream_mode=pikepdf.ObjectStreamMode.preserve, compress_streams=True, recompress_flate=False,
                     stream_decode_level=pikepdf.StreamDecodeLevel.none, deterministic_id=True)
    if write and (good or gone):
        tmp.replace(path)
    return good, gone


def main():
    args, check = [a for a in sys.argv[1:] if not a.startswith("--")], "--check" in sys.argv
    files = [pathlib.Path(a) for a in args] or sorted((ROOT / "pdf").glob("*.pdf"))
    n = good = gone = 0
    for f in files:
        a, b = fix(f, write=not check)
        n, good, gone = n + bool(a or b), good + a, gone + b
        if b and not check:
            print(f"{f.name}: {b} link(s) to a page that does not exist taken out")
    print(f"{n} of {len(files)} PDFs: {good} local link(s) {'found' if check else 'now lead to ' + BASE}" + (f", {gone} without a page" if gone else ""))
    return 1 if check and n else 0


if __name__ == "__main__":
    sys.exit(main())
