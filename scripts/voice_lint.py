#!/usr/bin/env python3
"""Check prose against a rules file of banned patterns.

  voice_lint.py FILE [FILE...]          exit 1 if any block-level hit
  voice_lint.py -                       read text from stdin
  voice_lint.py --rules PATH FILE...    use a different rules file

Rules default to ../rules/banned.tsv next to this script, or $VOICE_RULES if set.
Skips front matter, fenced code, HTML comments and markdown link targets.
"""
import os, pathlib, re, sys

DEFAULT_RULES = pathlib.Path(__file__).resolve().parent.parent / "rules" / "banned.tsv"


def load_rules(path):
    rules = []
    for line in pathlib.Path(path).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        lvl, rx, why = line.split("\t")
        rules.append((lvl, re.compile(rx, re.I), why))
    return rules


def clean(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = "\n" * text[:end + 4].count("\n") + text[end + 4:]
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return re.sub(r"\]\([^)]*\)", "]", text)


def lint(text, rules):
    hits = []
    for n, line in enumerate(clean(text).splitlines(), 1):
        for lvl, rx, why in rules:
            for m in rx.finditer(line):
                hits.append((n, lvl, m.group(0), why))
    return hits


def main(argv):
    rules_path = os.environ.get("VOICE_RULES", DEFAULT_RULES)
    if argv[:1] == ["--rules"]:
        rules_path, argv = argv[1], argv[2:]
    rules = load_rules(rules_path)
    blocked = False
    for f in argv or ["-"]:
        text = sys.stdin.read() if f == "-" else pathlib.Path(f).read_text()
        for n, lvl, word, why in lint(text, rules):
            blocked |= lvl == "block"
            print(f"{f}:{n}: {lvl}: \"{word}\" ({why})")
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
