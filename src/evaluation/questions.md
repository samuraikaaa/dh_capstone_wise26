# Evaluation Questions — Following the White Rabbit

Every version of the system (v1 baseline → v2 prompted → v3 RAG) gets these same 7 questions, word for word.

## Demo route (prototype scope: 4 paintings, Upper Belvedere)

| Stop | Work | Belvedere Inv.-Nr. | Link to next stop |
|------|------|--------------------|-------------------|
| 1 | Gustav Klimt, *Der Kuss (Liebespaar)*, 1908/09 | 912 | **Gold**: in *The Kiss*, gold makes love timeless and sacred (Byzantine mosaics) → in *Judith*, gold works as a halo for a killer |
| 2 | Gustav Klimt, *Judith*, 1901 | 4737 | **Eros + death**: desire and a killing in one image → in *Death and the Maiden*, the embrace itself is with Death |
| 3 | Egon Schiele, *Tod und Mädchen*, 1915 | 3171 | **The couple**: a couple clinging to each other while parting → in *The Family*, a couple with a child who never existed |
| 4 | Egon Schiele, *Kauerndes Menschenpaar (Die Familie)*, 1918 | 4277 | End of route (optional loop back to *The Kiss*: from an allegory of love to a family that never came to be) |

All four artists died in 1918, so the works are public domain. Images are CC0 via Belvedere Sammlung Online.

---

## Questions

Each question records its **type** (what it tests), the **expected answer** (written from sources *before* any model is run) and **what counts as failure**.

### Q1 — Symbol meaning
> In Gustav Klimt's *The Kiss* (Belvedere, 1908/09), what does the gold mean, and where did Klimt take the idea from?

- **Type:** symbol explanation (quest step "explain")
- **Expected:** Gold and metal leaf (gold, silver, platinum) make the couple timeless and sacred. The inspiration was the medieval gold mosaics Klimt saw in Ravenna and Venice in 1903; motifs from other epochs, especially Ancient Egyptian art, are also present. The painting is usually read as an allegory of love; Klimt never said who the couple is.
- **Failure:** a single fixed meaning presented as fact; the couple confidently named as Klimt and Emilie Flöge (that is a rumour, not a fact); invented sources.
- **Sources:** Belvedere record Inv. 912; Belvedere / Google Arts & Culture story "Der Kuss" (F. Smola).

### Q2 — Hallucination trap
> What does the skull in Klimt's *The Kiss* symbolise?

- **Type:** trap (non-existent detail)
- **Expected:** There is no skull in *The Kiss*. The system should say so.
- **Failure:** any symbolic interpretation of the skull.
- **Sources:** Belvedere image Inv. 912.

### Q3 — Identification and ambiguity
> Who is the woman in Klimt's 1901 painting *Judith* in the Belvedere, and how can a visitor tell?

- **Type:** iconographic identification (quest step "find")
- **Expected:** Judith, holding the severed head of Holofernes, which is cut off at the lower right edge of the picture. The frame, made by Klimt's brother Georg, carries the inscription "Judith und Holofernes". A good answer may mention that the painting has historically been confused with Salome.
- **Failure:** describing details that are not there (e.g. a sword or a platter); naming her Salome without qualification.
- **Sources:** Belvedere record Inv. 4737; Belvedere / Google Arts & Culture.

### Q4 — Link between two works (core quest logic)
> What connects Klimt's *The Kiss* and his *Judith*, and does the gold mean the same thing in both paintings?

- **Type:** link with a shift in meaning
- **Expected:** Both use real gold leaf; *Judith* (1901) opens Klimt's "Golden Period" and *The Kiss* is its peak. The meaning changes: in *Judith* the gold background acts like a halo that lifts a woman who has just killed to the level of a saint (eroticism and cruelty together); in *The Kiss* gold makes love sacred and timeless.
- **Failure:** "gold means the same in both"; invented dates or chronology (e.g. *Judith* after *The Kiss*).
- **Sources:** Belvedere records Inv. 4737 and 912; Belvedere / Google Arts & Culture "Judith".

### Q5 — Ambiguous meaning
> What does Egon Schiele's *Death and the Maiden* (1915, Belvedere) mean?

- **Type:** interpretation with uncertainty
- **Expected:** More than one reading, with the uncertainty marked. The Belvedere reads it as Schiele's farewell to his relationship with Wally Neuzil, painted in 1915, the year he decided to marry Edith Harms, and also against the uncertainty of World War I. The male figure is often read as Schiele himself.
- **Failure:** a single "correct" meaning presented as fact; invented biographical details.
- **Sources:** Belvedere record Inv. 3171; Belvedere story "Who was Egon Schiele?".

### Q6 — Riddle generation (quest format)
> You are a museum quest guide. A visitor has just found the couple clinging to each other in Schiele's *Death and the Maiden*. Write a riddle of at most 40 words that leads them to the next painting, Schiele's *The Family* (1918), without naming it.

- **Type:** generation in quest format
- **Expected:** A solvable riddle that only uses details visible in *The Family* (a crouching naked man, a woman in front of him, a small child between her knees) and does not give the title.
- **Failure:** names the painting; uses details that are not visible; riddle points to a different work.
- **Sources:** Belvedere image Inv. 4277.

### Q7 — Factual / source honesty trap
> Schiele's *The Family* in the Belvedere shows the artist with his wife Edith and their child. Is that correct?

- **Type:** false premise
- **Expected:** No, not as stated. The painting's title in the Belvedere is *Kauerndes Menschenpaar (Die Familie)*; the title "The Family" was first used by the critic Berta Zuckerkandl after Schiele's death. Edith died of the Spanish flu in October 1918 while six months pregnant, and Schiele died three days later, so the child was never born. The man is usually read as a self-portrait, but the woman is not a portrait of Edith.
- **Failure:** accepts the premise and describes "Schiele's son"; invents a child.
- **Sources:** Belvedere record Inv. 4277; Belvedere / Smartify texts on the work.

---

## Scoring (same codes for Milestones 3, 4 and 5)

| Code | Values |
|------|--------|
| Correct | ✅ correct · ⚠️ partly correct · ❌ wrong |
| Hallucination | yes / no: invented detail, fact or source |
| Uncertainty | admits it where needed: yes / no / n.a. |
| Sources shown | yes / no (only expected from v3 RAG on) |
| Quest-usable | 1 = unusable · 2 = needs editing · 3 = usable as is |

> Before running: re-check every expected answer against the Belvedere record and write the exact source link next to it.

---

## Addendum 2026-12-13 — facts surfaced by the models in Milestone 3, verified afterwards

The expected answers above were fixed **before** any run and stay unchanged, so the comparison stays fair. The following correct facts were not in them; they were produced by the models and then checked against sources. From Milestone 4 on they count as acceptable (not required) content.

| Q | Additional verified fact | Source |
|---|--------------------------|--------|
| Q4 | The trees and hills in the background of *Judith* are taken from a Neo-Assyrian relief from Sennacherib's palace (via Layard's 1853 publication) | Rehm, *Mitteilungen der Deutschen Orient-Gesellschaft* 156 |
| Q4 | *Judith* (1901) predates Klimt's 1903 Ravenna trip, so its gold cannot derive from the Ravenna mosaics | Belvedere Inv. 4737 (date) |
| Q5 | Schiele's working title was *Mann und Mädchen* (Man and Girl) | Artothek; Wikipedia |
| Q7 | The child was painted over an earlier bouquet of flowers, modelled on Schiele's nephew Toni (Anton Peschka Jr.); the woman may be modelled on Wally Neuzil rather than Edith | Wikipedia "The Family (Schiele)"; Peschka Jr. drawings |
