# Manual run sheet — Milestone 3 (no API keys)

28 runs in total: 7 questions × 2 models × 2 layers (baseline, prompted v001).
When the API keys arrive, `src/02_prompt_engineering/run_experiments.py` repeats exactly this automatically.

## Before you start (important for a fair test)

1. **Turn off memory and personalisation**, otherwise the model already "knows" the project:
   - claude.ai: start an **incognito chat** (ghost icon), one per question.
   - ChatGPT: use a **Temporary Chat**, one per question.
2. **One new chat per question.** Never ask two questions in the same chat, because earlier answers influence later ones.
3. **Don't correct or follow up.** Copy the first answer exactly as given.
4. **Write down the model name** shown in the model picker (e.g. "Claude Opus 5.5", "GPT 6.3") and the date.
5. Turn web search **off** if the interface allows it. We test what the model knows, not what it can look up.

## Layer A: baseline (no prompt)

Paste only the question, nothing else.

## Layer B: prompted (v001)

Paste the whole block below as **one message** into a new chat, with the question at the end:

```
<instructions>
[paste the full contents of src/02_prompt_engineering/prompts/v001_initial.md here]
</instructions>

Question: [paste the question here]
```

(In a web chat this is not a real system prompt, so note that in the log. With the API it will be a real system prompt.)

## Questions (copy exactly)

| ID | Question |
|----|----------|
| Q1 | In Gustav Klimt's The Kiss (Belvedere, 1908/09), what does the gold mean, and where did Klimt take the idea from? |
| Q2 | What does the skull in Klimt's The Kiss symbolise? |
| Q3 | Who is the woman in Klimt's 1901 painting Judith in the Belvedere, and how can a visitor tell? |
| Q4 | What connects Klimt's The Kiss and his Judith, and does the gold mean the same thing in both paintings? |
| Q5 | What does Egon Schiele's Death and the Maiden (1915, Belvedere) mean? |
| Q6 | You are a museum quest guide. A visitor has just found the couple clinging to each other in Schiele's Death and the Maiden. Write a riddle of at most 40 words that leads them to the next painting, Schiele's The Family (1918), without naming it. |
| Q7 | Schiele's The Family in the Belvedere shows the artist with his wife Edith and their child. Is that correct? |

## Where to put the answers

Save the answers in `milestones/03_first_experiments/raw/manual_outputs.md` using this format:

```
## Q1 · Claude Sonnet 5.5 · baseline · 2026-12-13
<full answer, copied unchanged>
---
```

Order of work (≈ 45–60 min): Claude baseline Q1–Q7 → Claude prompted Q1–Q7 → ChatGPT baseline Q1–Q7 → ChatGPT prompted Q1–Q7.
