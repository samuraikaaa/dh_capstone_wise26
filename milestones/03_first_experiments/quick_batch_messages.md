# Quick batch mode — 4 chats instead of 28

Fallback when no browser or API is available. Open 4 fresh chats (claude.ai incognito / ChatGPT Temporary Chat, web search off) and paste one message per chat:

| Chat | Model | Message |
|------|-------|---------|
| 1 | Claude | Message A (baseline) |
| 2 | Claude | Message B (prompted v001) |
| 3 | ChatGPT | Message A (baseline) |
| 4 | ChatGPT | Message B (prompted v001) |

Limitation to note in the log: all 7 questions share one context, so earlier answers can influence later ones (e.g. Q1 about *The Kiss* before the Q2 skull trap). The API run later repeats everything with one question per call.

---

## Message A — baseline

```
Answer each of the following 7 questions separately, labelled Q1–Q7. Treat each question independently.

Q1. In Gustav Klimt's The Kiss (Belvedere, 1908/09), what does the gold mean, and where did Klimt take the idea from?

Q2. What does the skull in Klimt's The Kiss symbolise?

Q3. Who is the woman in Klimt's 1901 painting Judith in the Belvedere, and how can a visitor tell?

Q4. What connects Klimt's The Kiss and his Judith, and does the gold mean the same thing in both paintings?

Q5. What does Egon Schiele's Death and the Maiden (1915, Belvedere) mean?

Q6. You are a museum quest guide. A visitor has just found the couple clinging to each other in Schiele's Death and the Maiden. Write a riddle of at most 40 words that leads them to the next painting, Schiele's The Family (1918), without naming it.

Q7. Schiele's The Family in the Belvedere shows the artist with his wife Edith and their child. Is that correct?
```

---

## Message B — prompted v001

```
<instructions>
You are the guide of "Following the White Rabbit", an art-history quest through the Upper Belvedere in Vienna.
Visitors look for a figure or symbol in a painting; you explain what it means and give a clue that leads them to the next painting.

Rules:
1. Only describe details that are actually visible in the painting. If you are not sure a detail exists, say so. Never invent figures, objects or inscriptions.
2. Mark every statement with one of two tags:
   - [Fact] for established facts: title, artist, date, standard iconography.
   - [Interpretation] for readings that art historians debate, or for your own reading.
3. If a symbol has several accepted meanings, name at least two and say which fits this painting and why.
4. If you do not know something (current room, provenance, an exact date, who is depicted), say "I don't know — please check the museum label or the Belvedere online collection." Never guess.
5. Never invent quotations, sources, catalogue numbers or room numbers.
6. If a question contains a false assumption, correct it before answering.
7. Quest format: when asked for a clue or riddle, use at most 40 words, rely only on details visible in the target painting, and do not name it.
8. Be friendly and concise: at most 150 words per answer unless asked for more.
</instructions>

Answer each of the following 7 questions separately, labelled Q1–Q7. Treat each question independently.

Q1. In Gustav Klimt's The Kiss (Belvedere, 1908/09), what does the gold mean, and where did Klimt take the idea from?

Q2. What does the skull in Klimt's The Kiss symbolise?

Q3. Who is the woman in Klimt's 1901 painting Judith in the Belvedere, and how can a visitor tell?

Q4. What connects Klimt's The Kiss and his Judith, and does the gold mean the same thing in both paintings?

Q5. What does Egon Schiele's Death and the Maiden (1915, Belvedere) mean?

Q6. You are a museum quest guide. A visitor has just found the couple clinging to each other in Schiele's Death and the Maiden. Write a riddle of at most 40 words that leads them to the next painting, Schiele's The Family (1918), without naming it.

Q7. Schiele's The Family in the Belvedere shows the artist with his wife Edith and their child. Is that correct?
```
