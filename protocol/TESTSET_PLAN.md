# Tamil test set plan (Section 4.4)

Target: about 200 text items, 40 per register, plus 20 speech clips and 10 scanned pages.
Rule: every item must be redistributable or written/recorded for this survey with consent. **Nothing from Paper 1's data. No Project Madurai text.**
Record source, licence and register for every item in `testing/testset_template.tsv`.

| Register | Items | Suggested sources | Licence note |
|---|---|---|---|
| Formal prose (encyclopaedic, news) | 40 | Tamil Wikipedia articles; FLORES-200 Tamil devtest sentences | CC BY-SA 4.0 for both (attribute) |
| Colloquial written Tamil | 40 | Written for this survey by you and 2–3 volunteers (chat-style sentences on everyday topics) | Your own release (CC BY 4.0) with volunteers' written consent |
| Code-mixed Tamil–English (Tamil script) | 40 | Written for this survey by volunteers | Same as above |
| Romanized Tamil (Tanglish) | 40 | Volunteers type the colloquial and code-mixed sentences in Latin script, as they normally would | Same as above |
| Classical verse | 40 | Thirukkural couplets and Sangam lines from Tamil Wikisource | Ancient texts; Wikisource pages are CC BY-SA – confirm per page |

**Speech (20 clips):** 10 from Mozilla Common Voice Tamil (CC0) + 10 recorded by volunteers reading colloquial items (consent form).
**Scans (10 pages):** pages you print in common Tamil fonts and scan yourself, plus a few pages from pre-1929 printed Tamil books if a clearly public-domain scan is available – confirm status first.

**Reference outputs** for each item: correct Unicode text (for OCR/ASR), gold tags only where a tool needs them (keep this small), and a reference English translation for 40 formal items (FLORES already has them).

**Volunteer consent:** one short form stating the items will be released openly under CC BY 4.0, with no personal details.
