# Formal search protocol (Section 4.1)

Run everything on **one fixed date** and write that date at the top of `screening_log.csv`.
Record every query, even ones that return nothing.

## Sources
1. OpenAlex (https://api.openalex.org/works?search=...), which indexes the ACL Anthology and arXiv and gives repeatable counts. Google Scholar blocks automated queries and its counts are not reproducible, so it is not used for the logged search.
2. GitHub repository search (sorted by stars) and Hugging Face models (keyword `tamil` filtered by task: automatic-speech-recognition, text-to-speech, token-classification, translation, image-to-text, text-generation)
3. AI4Bharat, Bhashini, Tamil Virtual Academy, INFITT, Sarvam, university language labs
4. Reference lists of the surveys in Section 3 (Tissera & Saadhiq 2025, BhashaSutra 2026, Rajendran et al. 2023, Sarveswaran 2024)

## Queries (run each in sources 1 and 2)
For each layer: one general query (what the world uses) and one Tamil query.

| Layer | General query | Tamil query |
|---|---|---|
| 1 Text foundations | Unicode text normalisation library; language identification toolkit | Tamil transliteration; Tamil text normalisation; romanized Tamil language identification |
| 2 Morphology and lexicon | morphological analyser toolkit; spell checker framework | Tamil morphological analyser; Tamil spell checker; Tamil wordnet |
| 3 Syntax and annotation | multilingual dependency parser toolkit; named entity recognition toolkit | Tamil POS tagger; Tamil dependency parser; Tamil NER |
| 4 Corpora and pipelines | web corpus cleaning pipeline; deduplication toolkit | Tamil corpus; Tamil web crawl |
| 5 Speech | speech recognition toolkit; text to speech toolkit; forced aligner | Tamil speech recognition; Tamil text to speech |
| 6 OCR and documents | OCR engine; historical document recognition | Tamil OCR; Tamil palm leaf manuscript; Tamil inscription recognition |
| 7 Translation | machine translation toolkit; word alignment | Tamil machine translation; English Tamil translation |
| 8 Evaluation | evaluation harness language models; MT metric | Tamil benchmark; Tamil evaluation dataset |
| 9 Interfaces | screen reader; dialogue framework; grammar checker | Tamil keyboard; Tamil screen reader; Tamil grammar checker |
| 10 Heritage and fieldwork | epigraphy deep learning; manuscript collation; language documentation software | Tamil epigraphy; Tamil manuscript digitisation |

## Screening
- Screen the top 10 results per source per query.
- Read titles and descriptions; keep a record only if it names a usable tool (code, binary, model or service).
- Apply the inclusion rules in Section 4.1: public release, usable documentation, and either widely used for its layer or claims Tamil/Indic support. Exclude paper-only systems and tools abandoned before 2018 with no Tamil use.
- Log a reason for every exclusion.

## Numbers to report in the paper
queries run · records retrieved · duplicates removed · records screened · tools included (new vs already in matrix v0.1)
