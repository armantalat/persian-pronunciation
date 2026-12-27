#!/usr/bin/env python3
"""check / validate / page / export / add -- standard library only."""
import argparse, csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEX = ROOT / "references" / "lexicon.csv"
FIELDS = ["word", "type", "roman", "model", "wrong", "note"]
MARKS = re.compile(r"[\u064B-\u065F\u0670]")
SUFFIXES = [
    "", "ی", "‌ی", "ها", "‌ها", "های", "‌های",
    "ام", "ات", "اش", "‌ام", "‌ات", "‌اش",
    "مان", "تان", "شان", "‌مان", "‌تان", "‌شان",
]

def norm(s):
    return MARKS.sub("", s.replace("ي", "ی").replace("ك", "ک").replace("ة", "ه"))

def skeleton(s):
    s = norm(s).replace("ۀ", "ه").replace("ه\u200cی", "ه").replace("\u0654", "")
    return re.sub(r"[^\w]|_", "", s)

def words(s):
    return re.findall(r"[\w\u200c\u064B-\u065F\u0670]+", s)

def lexicon():
    with LEX.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def matches(line):
    toks = [norm(t) for t in words(line)]
    return [e for e in lexicon() if any(t == norm(e["word"]) + s for t in toks for s in SUFFIXES)]

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def validate(data):
    errors = []
    lines = data.get("lines") or []
    if not lines:
        return ["no lines"]
    for i, x in enumerate(lines, 1):
        p = f"line {i}: "
        if x.get("n") != i:
            errors.append(p + "n must be sequential")
        missing = [k for k in ("original", "roman", "model") if not str(x.get(k, "")).strip()]
        if missing:
            errors.append(p + "empty " + ",".join(missing)); continue
        if not x.get("respelled") and skeleton(x["original"]) != skeleton(x["model"]):
            errors.append(p + "model changes the words (set respelled + note if intended)")
        if (x.get("flag") or x.get("respelled")) and not x.get("note", "").strip():
            errors.append(p + "flag/respelled needs a note")
        if re.search(r"[\u0600-\u06FF]", x["roman"]):
            errors.append(p + "roman must be Latin")
        for e in matches(x["original"]):
            if e["type"] == "fixed" and not x.get("respelled") and e["model"] not in x["model"]:
                errors.append(p + f"lexicon: write {e['word']} as {e['model']}")
            if e["type"] == "ambiguous" and not x.get("note", "").strip():
                errors.append(p + f"homograph {e['word']}: state the reading in note")
    return errors

def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").add_argument("file")
    sub.add_parser("validate").add_argument("file")
    for name in ("page", "export"):
        s = sub.add_parser(name); s.add_argument("file"); s.add_argument("out")
    a = sub.add_parser("add")
    for k in FIELDS:
        a.add_argument("--" + k, default="fixed" if k == "type" else "", required=k in ("word", "roman"))
    args = ap.parse_args(argv)

    if args.cmd == "check":
        text = Path(args.file).read_text(encoding="utf-8-sig")
        for n, line in enumerate([l for l in text.splitlines() if l.strip()], 1):
            for e in matches(line):
                print(f"{n}\t{e['type']}\t{e['word']}\t{e['roman']}\t{e['model']}\t{e['note']}")
        return 0
    if args.cmd == "add":
        row = {k: getattr(args, k) for k in FIELDS}
        if row["type"] not in ("fixed", "ambiguous"):
            sys.exit("type must be fixed or ambiguous")
        if row["type"] == "fixed" and not row["model"]:
            sys.exit("--model is required for fixed entries")
        rows = [r for r in lexicon() if norm(r["word"]) != norm(row["word"])] + [row]
        with LEX.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(rows)
        print("saved", row["word"]); return 0

    data = load(args.file)
    errors = validate(data)
    if errors:
        print("\n".join(errors)); return 1
    if args.cmd == "validate":
        print("OK", len(data["lines"]), "lines"); return 0
    if args.cmd == "page":
        tpl = (ROOT / "assets" / "review.html").read_text(encoding="utf-8")
        blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
        Path(args.out).write_text(tpl.replace("__DATA__", blob), encoding="utf-8")
    else:
        bad = [x["n"] for x in data["lines"] if x.get("status") != "approved"]
        if bad:
            print("BLOCKED, not approved:", bad); return 1
        Path(args.out).write_text("\n".join(x["model"] for x in data["lines"]) + "\n", encoding="utf-8")
    print("wrote", args.out); return 0

if __name__ == "__main__":
    sys.exit(main())
