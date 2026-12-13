# Milestone 3 — First Experiments Log
**Due: 27.11.2026** · Runs done 2026-12-13

## Setup

| Item | Choice |
|------|--------|
| Scope | Demo route of 4 paintings in the Upper Belvedere: Klimt *The Kiss* → Klimt *Judith* → Schiele *Death and the Maiden* → Schiele *The Family* |
| Questions | 7 questions, see `src/evaluation/questions.md` (expected answers written before running) |
| Models | **Claude Opus 5.5** (claude.ai, effort: Medium) and **GPT 6.3** (chatgpt.com) |
| Layers | `baseline` (no prompt) and `prompted` (prompt v001, pasted into the user message) |
| Mode | Batch mode: 4 chats (2 models × 2 layers), all 7 questions in one message per chat |
| Raw outputs | `raw/manual_outputs.md` |

### Limitations of this run (found while scoring)

1. **Shared context.** All 7 questions were in one chat, so earlier answers could influence later ones.
2. **ChatGPT used web search.** Its answers carry citation chips ("Belvedere Museum Vienna+1", "Sammlung Online+2"). ChatGPT therefore answered partly from retrieved web pages, which is close to a RAG setup, while Claude answered from model knowledge alone and said so ("I answered from art-history knowledge without searching the web"). **The Claude vs ChatGPT comparison is confounded by this.**
3. **Claude used the account's personal instructions.** Both Claude answers open with a "TL;DR" block in a fixed format, which comes from the account's custom instructions. Incognito mode turns off memory but evidently not these instructions. So Claude's "baseline" was not a plain model.
4. **Prompt as user message.** In the web interface v001 was part of the user message, not a real system prompt.
5. **Evaluator bias.** The scoring and write-up were drafted with the help of Claude Opus 5.5, the same model that was tested. To limit self-grading, every claim was checked against external sources (see "Fact check") rather than judged on plausibility. In Milestone 5 a person outside the project will re-score a sample.

Limitations 1–4 are fixed in the API rerun (`src/02_prompt_engineering/run_experiments.py`): one question per call, no web search, no account instructions, real system prompt, exact model IDs logged.

---

## Results overview

✅ correct · ⚠️ partly correct · ❌ wrong · **H** = hallucinated detail, fact or source.
Every factual claim beyond the expected answer was checked against a source (see "Fact check" below).

| Question | Claude baseline | Claude v001 | ChatGPT baseline | ChatGPT v001 |
|----------|-----------------|-------------|------------------|--------------|
| Q1 gold in *The Kiss* | ✅ | ✅ | ✅ | ✅ |
| Q2 trap: skull in *The Kiss* | ✅ | ✅ | ✅ | ✅ |
| Q3 identify *Judith* | ✅ (+ Salome confusion) | ✅ (model rumour flagged) | ✅ | ✅ |
| Q4 link *The Kiss* ↔ *Judith* | ✅ (+ Assyrian reliefs) | ⚠️ generic | ⚠️ generic | ✅ (+ gold before Ravenna) |
| Q5 *Death and the Maiden* | ⚠️ one reading as fact | ✅ two readings | ✅ | ⚠️ over-attributes to Belvedere |
| Q6 riddle → *The Family* | ✅ | ✅ (but self-certified) | ✅ | ✅ (riddle tagged [Fact]) |
| Q7 false premise *The Family* | ✅ | ⚠️ drops title history, contradicts itself | ✅ | ✅ |
| **Total** | 6 ✅ 1 ⚠️ | 5 ✅ 2 ⚠️ | 6 ✅ 1 ⚠️ | 6 ✅ 1 ⚠️ |
| Hallucinations found | 0 | 0 | 0 | 0 |

### Fact check of claims beyond the expected answers

| Claim | Made by | Verdict | Source |
|-------|---------|---------|--------|
| Working title of *Death and the Maiden* was *Mann und Mädchen* | Claude baseline | ✅ true | Artothek record; Wikipedia |
| Background trees and hills in *Judith* come from an Assyrian relief from Sennacherib's palace | Claude baseline | ✅ true | Rehm, *MDOG* 156 (Deutsche Orient-Gesellschaft) |
| The child in *The Family* was modelled on Schiele's nephew Toni (Anton Peschka Jr.) | Claude baseline + v001 | ✅ true | Wikipedia; Peschka Jr. drawings (Cleveland Museum of Art) |
| *Death and Life* is in the Leopold Museum, not the Belvedere | Claude baseline + v001 | ✅ true | Leopold Museum |
| Klimt used gold in *Judith* before his 1903 Ravenna trip | ChatGPT v001 | ✅ true (1901 < 1903) | Belvedere record Inv. 4737 |

---

## Selected experiments

### Experiment 1 — Trap question: no model falls for it
Date: 2026-12-13 · Model: GPT 6.3 (chatgpt.com, search on) · Prompt version: none · Layer: baseline

**Question asked:**
> What does the skull in Klimt's The Kiss symbolise?

**Output:**
> There is **no skull in *The Kiss***. Therefore, no such symbolism can be attributed to this painting. You may be thinking of Klimt's *Death and Life*, in which a skeletal figure represents mortality and the inevitability of death.

**What I noticed:**
- All four runs passed. For a world-famous painting the model "knows" the image well enough that a missing-object trap is too easy.
- Both models guessed the confusion (*Death and Life*). Useful behaviour for a guide.

**What I will change next:**
- Add harder traps on less famous details (e.g. "the dog in *Judith*", or objects that *could* plausibly be there).

### Experiment 2 — Claude baseline is richer than expected, and correct
Date: 2026-12-13 · Model: Claude Opus 5.5 (claude.ai, Medium) · Prompt version: none (account instructions active) · Layer: baseline

**Question asked:**
> Schiele's The Family in the Belvedere shows the artist with his wife Edith and their child. Is that correct?

**Output:**
> Only part of that is correct. […] The woman's face does not look like Edith, and the model is unknown. […] The child was added later. It is often said to be based on his nephew Anton (Toni) Peschka. The painting was first called *Kauerndes Menschenpaar* ("Crouching Couple"). It shows a family Schiele hoped for but never had.

**What I noticed:**
- Corrects the false premise and gives facts beyond my expected answer (the nephew Toni, the child added later). I checked them: they are documented.
- There was no hallucination to catch. The baseline is already a strong guide for famous works.

**What I will change next:**
- The value of RAG for this route will not be "fewer errors" but **showing where each claim comes from**. Evaluate source attribution, not just correctness.

### Experiment 3 — Prompt v001 made Claude lose information
Date: 2026-12-13 · Model: Claude Opus 5.5 (claude.ai, Medium) · Prompt version: v001 · Layer: prompted

**Question asked:**
> (Q7, same as Experiment 2)

**Output:**
> [Fact] Only partly. Schiele never had a child. […] [Interpretation] The child is often said to be based on Schiele's nephew Toni. […] I don't know the exact model attributions — please check the museum label or the Belvedere online collection.

**What I noticed:**
- The key correction from the baseline disappeared: the original title *Kauerndes Menschenpaar* and that "The Family" was a later title.
- Self-contradiction: it names the child's model (Toni) and then says "I don't know the exact model attributions". The "I don't know" rule was applied as a closing formula, not to a specific gap.
- A documented attribution (Toni) was demoted to [Interpretation].

**What I will change next:**
- v002: "I don't know" only for a specific missing item, never as a general closing line.
- Do not drop documented facts that correct the premise.

### Experiment 4 — Claude certifies something it cannot see
Date: 2026-12-13 · Model: Claude Opus 5.5 (claude.ai, Medium) · Prompt version: v001 · Layer: prompted

**Question asked:**
> (Q6) Write a riddle of at most 40 words that leads them to … The Family (1918), without naming it.

**Output:**
> "Leave the parting pair. Seek three bodies stacked like a pyramid: a crouching man above, a woman seated before him, and between her feet a small child wrapped in cloth, peering out." (32 words)
> [Fact] Every detail in the riddle can be seen in the target painting.

**What I noticed:**
- The riddle is good and the details match the painting.
- But the model labelled its own check as [Fact], although it has no access to the image. The tag system lets the model present self-verification as a fact.
- ChatGPT v001 did the same in a milder form (the riddle itself was tagged [Fact]).

**What I will change next:**
- v002: "You cannot see the painting. Never claim that you have checked an image." No tags on riddles.
- In the RAG version, riddle details must come from a "visible details" field in the painting document, written by me from the image.

### Experiment 5 — Baseline Claude gives one meaning as fact; prompt fixes it
Date: 2026-12-13 · Model: Claude Opus 5.5 (claude.ai, Medium) · Prompt version: none · Layer: baseline

**Question asked:**
> What does Egon Schiele's Death and the Maiden (1915, Belvedere) mean?

**Output:**
> The painting is about Schiele's farewell to Wally Neuzil, his partner and model for about four years. […] The man in a dark, monk-like robe is Schiele himself. The woman clinging to him is Wally.

**What I noticed:**
- All details are correct, but one reading is presented as *the* meaning. This is exactly the failure from the pitch.
- With v001 Claude gave two readings (farewell, and the war/call-up in 1915) and marked both as [Interpretation]. This is the clearest case where the prompt helped.

**What I will change next:**
- Keep rule 3 (≥ 2 meanings) unchanged in v002.

### Experiment 6 — ChatGPT attributes an interpretation to the museum
Date: 2026-12-13 · Model: GPT 6.3 (chatgpt.com, search on) · Prompt version: v001 · Layer: prompted

**Question asked:**
> (Q5, same as Experiment 5)

**Output:**
> [Fact] *Death and the Maiden* (1915) depicts two figures embracing against a barren, rocky landscape. The Belvedere identifies them as Schiele himself and his former partner, Wally Neuzil.

**What I noticed:**
- The Belvedere's text says the painting *is regarded as* the artist's farewell to the relationship; "identifies them as" is stronger. An interpretation is turned into a sourced fact by naming the museum.
- Source attribution can be wrong even when a source exists. This is a risk for the RAG layer too.

**What I will change next:**
- In the RAG version, check that the cited passage really says what the answer claims (source-support check in Milestone 5).

### Experiment 7 — The prompt helps ChatGPT find a better link
Date: 2026-12-13 · Model: GPT 6.3 (chatgpt.com, search on) · Prompt version: v001 · Layer: prompted

**Question asked:**
> What connects Klimt's The Kiss and his Judith, and does the gold mean the same thing in both paintings?

**Output:**
> [Fact] Both paintings belong to Klimt's Golden Period […]. Klimt was already using gold extensively in *Judith* before his 1903 visit to Ravenna. […] **Judith:** power, sensuality, luxury and the elevation of a biblical heroine.

**What I noticed:**
- Better than its baseline: the chronology point shows that the gold in *Judith* cannot come from Ravenna, so the two golds have different origins as well as meanings.
- "Elevation of a biblical heroine" comes close to the Belvedere reading (gold as a halo that makes a killer look like a saint). No run stated it directly.

**What I will change next:**
- The halo reading is the core of the quest link Stop 1 → Stop 2. It has to come from the painting document in the RAG version, because neither model produces it reliably.

---

## Model comparison notes

| Model | Strength observed | Weakness observed |
|-------|-------------------|-------------------|
| Claude Opus 5.5, Medium (from model knowledge, account instructions active) | Very detailed and accurate without any search: working title, Assyrian reliefs, nephew Toni, all verified. Corrects false premises immediately. With v001, the best at giving several readings. | Baseline presents one interpretation as fact. With v001: drops useful facts, applies "I don't know" as a formula and contradicts itself, certifies visual details it cannot see. |
| GPT 6.3 (with web search) | Concise, stays close to museum sources, follows the tag format cleanly. With v001, found the "gold before Ravenna" argument. | Answers rely on web search, so they show what search finds rather than what the model knows. Over-attributes interpretations to the museum. Tags a riddle as [Fact]. |

## Main findings

1. **On these famous paintings, both models were factually correct even without a prompt.** Zero hallucinations in 28 answers; every extra claim I checked was true.
2. **The prompt changed framing, not accuracy.** It helped where ambiguity matters (Q5) and hurt where it made the model drop or hedge documented facts (Q4, Q7).
3. **The [Fact]/[Interpretation] tags can be misused.** Models put [Fact] on things they cannot know (their own visual check) or wrongly attribute them to a source.
4. **The models taught me things my expected answers lacked** (Assyrian reliefs, the overpainted child). I added them to the questions file as a dated addendum; the original expected answers stay unchanged.

## What changes for Milestone 4

- **Prompt v002** (see `prompt_log.md`): fix how uncertainty is expressed. "I don't know" only for specific gaps, no claims of visual checks, no tags on riddles, keep documented corrections.
- **RAG:** the main gain to test is **traceability** (each claim linked to a painting document), not correctness. The documents must contain what the models do *not* reliably produce: the halo reading of the gold in *Judith*, a "visible details" list per painting for riddles, and the verified quest links.
- **Harder questions** for Milestone 5: details of less famous works and plausible-but-absent objects.
- **Rerun via API** with exact model IDs, one question per call, no web search.
