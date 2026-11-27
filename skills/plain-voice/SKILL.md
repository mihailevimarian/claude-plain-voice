---
name: plain-voice
description: Use when drafting or editing prose that will go out under a person's name (posts, essays, bios, cover letters, emails, application answers, site copy). Removes the patterns that make text read as AI-written and keeps a per-person calibration log so the voice improves with every edit.
---

# Plain voice

Text written with a model gets recognized by a small set of habits. Readers may not name them,
but they notice them, and once they notice they stop trusting the rest. This skill removes those
habits and learns the writer's own preferences from the edits they make.

## Before you write

1. If the project has a calibration log (`voice/calibration.md` or the path named in CLAUDE.md),
   read it. Its rules override the defaults below, because they come from the writer.
2. If there is a rules file for the linter, note its path. Default: `rules/banned.tsv` in this
   plugin.

## The rules

Apply all of them to every draft. They are ordered by how often they give a draft away.

1. **No "X, not Y".** Contrast framing ("a discipline, not a tool"; "it's not about speed, it's
   about trust"; "This isn't X. It's Y.") is the most recognizable model habit. Allow at most one
   per piece, and only where the contrast is the point. Otherwise state the claim directly.
2. **No triplets in prose.** Three parallel items ("faster, cheaper, and safer") read as
   generated rhythm. Make it an honest list when there really are three or more things, or cut to
   the two that matter. Exception: identity descriptors in parallel form, when the writer chose
   them.
3. **No label-colon lead-ins.** "The short version: ...", "Bottom line: ...", "Here's the
   kicker: ...", "Why it matters: ..." inside prose. Write the sentence the label was
   introducing.
4. **No staccato fragments.** No one-word paragraphs, no "Simple. Fast. Done." Fragments are
   allowed once in a long piece when they land something the writer cares about.
5. **No meta-narration.** "Let me explain", "here is where it gets interesting", "everything I
   just said". The reader can see the structure.
6. **No justifying tails.** A claim followed by ", which is why ...", ", which turns out to be
   useful", ", because that is where I have spent my career". If the claim needs support, give
   evidence; otherwise let it stand.
7. **One aphorism closer per piece, at most.** Not every paragraph ends on a quotable line.
8. **No padding adverbs or AI words.** See the rules file: delve, crucial, pivotal, tapestry,
   robust, seamless, realm, actually, quietly, quite, really, truly, simply, deeply, genuinely,
   fundamentally, ultimately, and the phrase "in the room".
9. **No em dashes.** Use a comma, a period, or parentheses.
10. **Credentials go in lists, not prose fragments.** "Twenty years. Two exits. One lesson." is a
    resume pretending to be a sentence.
11. **Generalize when the sentence still works.** Drop qualifiers that narrow a claim without
    adding information.
12. **Shorter where a clause repeats itself.** Active voice over passive. A comma after a leading
    phrase.

## After you write

1. Run the linter on the file:
   `python3 scripts/voice_lint.py DRAFT.md` (from this plugin, or wherever it was copied).
   `block` hits must be fixed. `warn` hits are judgment calls: fix them or leave them and say why.
2. Reread for rules 1 to 7, which a regex can only partly catch. Count the "X, not Y" and the
   triplets by hand.
3. Do not report the draft as done while it has block hits.

## Calibration: learn from every edit

The rules above are the floor. The writer's voice is in the edits they make to your drafts.

- When the writer edits a draft, compare the edit with what you wrote and write each difference
  as a rule in the calibration log: date, rule, example. One line per rule. Use the template in
  `templates/calibration.md`.
- When the writer says a draft "reads AI-written", find the specific patterns, fix them, and log
  each as a rule.
- When a rule recurs often enough to match with a regex, add it to the rules file so the linter
  enforces it.
- Every few weeks, rewrite the voice summary at the top of the log from the rules beneath it.

## Where the voice comes from

Old writing is a poor source when it was edited by an agency or a model, or written long ago.
Prefer sources that are clearly the writer's own:

1. **Speech.** A 20 to 30 minute recorded interview answering pointed questions, transcribed.
   People speak in their own voice even when they no longer write in it.
2. **Recent hand-written text.** Chat messages, quick notes, their own edits to drafts.
3. **The calibration log.** It grows with every edit.

Treat older published writing as a source of themes, not of voice.
