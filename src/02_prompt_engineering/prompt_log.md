# Prompt Version Log

Every prompt version tested, what changed and what that change did.
Test questions: `src/evaluation/questions.md`. Raw outputs: `milestones/03_first_experiments/raw/`.

| Version | File | Date | What changed | Effect observed |
|---------|------|------|--------------|-----------------|
| none | — | 2026-12-13 | Baseline: no system prompt, plain model | See experiments log (baseline rows) |
| v001 | prompts/v001_initial.md | 2026-12-13 | First designed prompt: quest-guide role; only visible details; [Fact] / [Interpretation] tags; ≥ 2 meanings for ambiguous symbols; "I don't know" rule; no invented sources or room numbers; correct false premises; riddle format (≤ 40 words, visible details only, no title) | Claude: two readings instead of one on Q5 (helped). But dropped documented facts (Q4, Q7), used "I don't know" as a closing formula and contradicted itself (Q7), tagged its own visual check as [Fact] (Q6). ChatGPT: cleaner tags, found the "gold before Ravenna" argument (Q4); over-attributed an interpretation to the Belvedere (Q5), tagged a riddle (Q6). See experiments 3–7. |
| v002 | prompts/v002_uncertainty.md | 2026-12-13 | One theme, how uncertainty is expressed: "you cannot see the painting, never claim an image check" (rule 1); no tags on riddles (2); "I don't know" only for one specific item, never as a closing line or after giving that information (4); no "the museum states" without certainty (5); when correcting a false premise, include the documented facts (6). Length cap unchanged, so its effect can be tested separately later. | To test in the API rerun (Milestone 4) |

---

## Design rationale for v001

Each rule targets a failure mode found in the pitch or expected from the test questions:

| Rule | Failure it targets | Tested by |
|------|--------------------|-----------|
| Only visible details | Describing objects that are not in the painting | Q2 (skull), Q3, Q6 |
| [Fact] / [Interpretation] tags | Interpretation presented as established fact | Q1, Q4, Q5 |
| ≥ 2 meanings | Forcing one "correct" meaning onto an ambiguous symbol | Q1, Q5 |
| "I don't know" rule | Invented rooms, dates, identities | Q1 (who is the couple), Q7 |
| Correct false premises | Accepting a wrong claim in the question | Q2, Q7 |
| Riddle format | Riddles that name the work or use invisible details | Q6 |

## How to create a new version

1. Copy the latest prompt to `prompts/v00N_<short-description>.md`.
2. Change **one thing at a time**, so the effect can be attributed.
3. Run `python src/02_prompt_engineering/run_experiments.py --prompt v00N_<short-description> ...`
4. Add a row to the table above.
