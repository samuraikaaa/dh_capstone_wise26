# Milestone 2 — Material and Ethics Note
**Due: 13.11.2026**

---

## Your collection

**What is it?**
<!-- Describe the body of material your system will draw on -->
A curated set of 20 paintings from the permanent collection of the Belvedere, Vienna. The works are chosen so that they share recurring figures, symbols and stories (for example saints and their attributes, apples, skulls, flowers, the kiss). Each painting comes with its museum metadata, the museum’s description, and Iconclass codes describing what it depicts. These shared codes form the links between paintings and so define the quest routes.

**Where does it come from?**
<!-- Source(s), institution(s), creator(s), date range -->
- [Belvedere Sammlung Online](https://sammlung.belvedere.at/opencontent/images?): images, titles, artists, dates, inventory numbers and descriptions. The Belvedere was the first art museum in Austria to adopt an Open Content Policy for images of works no longer protected by copyright, making them available free of charge in print quality. 
belvedere
- Iconclass, the standard classification system for iconographic subjects, maintained by the RKD in The Hague, as the shared vocabulary of symbols and themes.
- My own annotations: the links between works and short notes on what each symbol means in that particular painting.

**How will you prepare it?**
<!-- Cleaning, chunking, OCR, transcription, format — describe your pipeline -->
1. Select 20 public-domain works on display in the Upper Belvedere and record title, artist, date, inventory number, room and description for each.
2. Assign Iconclass codes to each work, reusing the museum’s codes where they exist and tagging manually otherwise.
3. Remove or clearly flag AI-generated descriptions. Some Belvedere records carry text marked as AI-generated, and these will not be treated as curatorial sources.
4. Build one document per painting, the unit of retrieval for RAG.
5. Build a link table (painting A → shared symbol → painting B) and check every link by hand against a source.
6. Assemble 3–4 quest routes of 5–7 stops each from the verified links.

**Size and scope**
<!-- Approximate number of documents / images / recordings, word count, etc. -->
- 20 paintings, roughly 15th century to early 20th century.
- Upper Belvedere permanent collection only, so a quest can be completed in a single visit.
- About 20 source documents, around 50–80 Iconclass concepts, and 3–4 routes.
- The deliberately small scope allows every link to be verified by hand.

---

## Ethical considerations

**Copyright and licensing**
<!-- Is the material in the public domain? Under a Creative Commons licence? Used with permission? -->
**Images**: images of Belvedere works whose copyright has expired are in the public domain under CC0. Works by artists who died less than 70 years ago remain under copyright, so I will select only public-domain works. 
belvedere
**Descriptive texts**: these are not covered by the CC0 image licence, so I treat them as copyrighted by the museum. The system will quote them briefly with attribution and use them as retrieval sources only, not republish them in full.
**Iconclass**: freely reusable open data. One distribution states it is made available under the Open Database License (ODbL), so it will be credited. 
[oeaw](https://vocabs.acdh.oeaw.ac.at/iconclass/en/index/Y?clang=de)
The project is not affiliated with or endorsed by the Belvedere, and the system will say so.

**Consent**
<!-- If the material involves living people or community archives: how was consent obtained? -->
- The collection contains no personal data and no living people, and all artists and sitters are long deceased.
- Consent applies to the user testing in Milestones 4–5. Testers will be informed that they are talking to an AI, that their answers are used for evaluation, and that chat logs are stored anonymously and deleted after the course.
- No photos of visitors will be collected.

**Whose voices are present?**
<!-- Who created this material, and whose perspectives does it centre? -->
*The institution*: Belvedere curators and their framing of each work.
*The art-historical canon*: Iconclass reflects a Western, largely Christian scholarly tradition of reading images.
*The artists*: predominantly male Austrian and Central European painters.
*Patrons*: the Church, the aristocracy and the Habsburg court, who commissioned much of this art and shaped its meanings.
*Personal interest*: as the curator of the routes, I decide which connections count.

**Whose voices are absent or marginalised?**
<!-- Who is missing, and does that matter for your question? -->
1. Women artists. They are underrepresented in the collection and therefore in any symbol-driven selection. I will deliberately include some, for example Tina Blau or Broncia Koller-Pinell.
2. The depicted. Models, servants and women appear as symbols (“Eve,” “Vanitas”) rather than as people with their own stories.
3. Non-Western and non-Christian readings of the same motifs.
4. Ambiguity. Art historians often disagree about meaning, but a quest structure pushes toward a single “correct” answer.

**Limits you will communicate to users**
<!-- What should users know before trusting the system's outputs? -->
Every answer marks what comes from the Belvedere or Iconclass and what is the AI’s interpretation. Symbols often carry several meanings, and the quest shows one reading, not the only one. The AI can be wrong or describe details that are not in the painting, so visitors should trust their own eyes and the museum’s labels. The routes are curated by a student, not approved by the Belvedere. Paintings may be moved, lent out or rehung, so some stops may be unavailable. If the system has no source for a claim, it says “I don’t know” rather than guessing.
