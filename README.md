# plain-voice

A Claude Code skill and a small linter for writing that goes out under your name. It removes
the habits that make text read as model-written ("X, not Y", triplets, label-colon lead-ins,
staccato fragments, justifying tails, em dashes, the usual vocabulary) and keeps a calibration
log, so every edit you make to a draft becomes a rule for the next one.

## Install

As a Claude Code plugin:

```
/plugin marketplace add mihailevimarian/claude-plain-voice
/plugin install plain-voice@plain-voice
```

Or copy `skills/plain-voice/` into `~/.claude/skills/` and `scripts/` plus `rules/` anywhere.

## Use

Ask Claude to draft or edit something; the skill loads when the task is prose for a person. To
lint a file yourself:

```
python3 scripts/voice_lint.py draft.md          # exit 1 on any block hit
python3 scripts/voice_lint.py --rules my.tsv draft.md
```

`rules/banned.tsv` is tab-separated: level (`block` or `warn`), a case-insensitive regex, and a
reason. Add your own lines. `block` fails the run; `warn` prints for a judgment call. Front matter,
code fences, HTML comments and link targets are skipped. Python 3 standard library only.

To learn your voice, copy `templates/calibration.md` to `voice/calibration.md` in your project
and tell Claude in `CLAUDE.md` to log every edit you make to its drafts there. The skill reads
that log first; your rules override the defaults.

## Why these rules

They come from a few months of drafting essays, posts and applications with Claude and logging
every edit. Most edits were the same dozen patterns. A regex catches the vocabulary and some of
the structure; the skill tells the model to count the rest by hand.

## Test

```
bash tests/test_lint.sh
```

## License

MIT
