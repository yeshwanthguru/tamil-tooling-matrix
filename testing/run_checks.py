"""Hand checks for the Tamil Tooling Matrix (tier 1 and tier 2).

Each check reads the Tamil test set, runs one tool, and writes the raw output
next to the input so errors can be coded by hand in error_coding_template.csv.
Where a reference exists, an automatic score is added.

Usage:
    python run_checks.py --tool indiclid --testset testset.tsv --out results/
    python run_checks.py --list

The test set is a TSV with columns: id, register, text, reference
(register is one of formal, colloquial, codemixed, romanized, verse;
reference is optional and holds the expected output for the task).

Most tools are installed separately and may need a GPU or large downloads;
run them on a local machine. Install only what a check needs.
"""
import argparse, csv, json, os, sys, time

from metrics import cer, wer, chrf, letters

CHECKS = {}


def check(name, needs):
    def wrap(fn):
        CHECKS[name] = (fn, needs)
        return fn
    return wrap


# ---- Layer 1: text foundations -------------------------------------------
@check("grapheme", "regex")
def run_grapheme(rows):
    """Does code-point slicing break letters? Compares code points with letters."""
    out = []
    for r in rows:
        t = r["text"]
        out.append({"codepoints": len(t), "letters": len(letters(t)),
                    "first5_codepoints": t[:5], "first5_letters": "".join(letters(t)[:5])})
    return out


@check("opentamil", "open-tamil")
def run_opentamil(rows):
    import tamil
    return [{"letters": "|".join(tamil.utf8.get_letters(r["text"]))} for r in rows]


@check("indiclid", "IndicLID (github.com/AI4Bharat/IndicLID)")
def run_indiclid(rows):
    from ai4bharat.IndicLID import IndicLID
    model = IndicLID(input_threshold=0.5, roman_lid_threshold=0.6)
    preds = model.batch_predict([r["text"] for r in rows], 16)
    return [{"label": p[1], "score": float(p[2])} for p in preds]


@check("fasttext_lid", "fasttext + lid.176.bin")
def run_fasttext(rows, model_path=os.environ.get("FT_LID", "lid.176.bin")):
    import fasttext
    m = fasttext.load_model(model_path)
    res = []
    for r in rows:
        lab, p = m.predict(r["text"].replace("\n", " "))
        res.append({"label": lab[0].replace("__label__", ""), "score": float(p[0])})
    return res


@check("glotlid", "fasttext + huggingface_hub (cis-lmu/glotlid)")
def run_glotlid(rows):
    import fasttext
    from huggingface_hub import hf_hub_download
    m = fasttext.load_model(hf_hub_download("cis-lmu/glotlid", "model.bin"))
    res = []
    for r in rows:
        lab, p = m.predict(r["text"].replace("\n", " "))
        res.append({"label": lab[0].replace("__label__", ""), "score": float(p[0])})
    return res


@check("indicxlit", "ai4bharat-transliteration")
def run_indicxlit(rows):
    from ai4bharat.transliteration import XlitEngine
    e = XlitEngine("ta", beam_width=4, rescore=True)
    res = []
    for r in rows:
        if r["register"] != "romanized":
            res.append({"output": ""}); continue
        hyp = e.translit_sentence(r["text"])["ta"]
        d = {"output": hyp}
        if r.get("reference"):
            d["cer"] = round(cer(r["reference"], hyp), 4)
        res.append(d)
    return res


# ---- Layers 2 and 3: morphology, syntax ----------------------------------
@check("stanza", "stanza")
def run_stanza(rows):
    import stanza
    nlp = stanza.Pipeline("ta", processors="tokenize,pos,lemma,depparse", verbose=False)
    res = []
    for r in rows:
        doc = nlp(r["text"])
        toks = [f"{w.text}/{w.upos}/{w.lemma}/{w.head}:{w.deprel}" for s in doc.sentences for w in s.words]
        res.append({"analysis": " ".join(toks)})
    return res


@check("trankit", "trankit")
def run_trankit(rows):
    from trankit import Pipeline
    p = Pipeline("tamil", gpu=False)
    res = []
    for r in rows:
        d = p(r["text"])
        toks = [f"{t['text']}/{t.get('upos','')}/{t.get('head','')}:{t.get('deprel','')}"
                for s in d["sentences"] for t in s["tokens"]]
        res.append({"analysis": " ".join(toks)})
    return res


@check("spell_vaani", "tamilinayavaani")
def run_vaani(rows):
    from tamilinayavaani import SpellChecker  # API per package README; adjust if it changes
    sc = SpellChecker()
    return [{"flags": json.dumps(sc.check(r["text"]), ensure_ascii=False)} for r in rows]


# ---- Layer 7: translation -------------------------------------------------
def _translate_hf(rows, model_id, src="tam_Taml", tgt="eng_Latn"):
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
    tok = AutoTokenizer.from_pretrained(model_id, src_lang=src, trust_remote_code=True)
    mod = AutoModelForSeq2SeqLM.from_pretrained(model_id, trust_remote_code=True)
    hyps = []
    for r in rows:
        enc = tok(r["text"], return_tensors="pt")
        gen = mod.generate(**enc, forced_bos_token_id=tok.convert_tokens_to_ids(tgt), max_new_tokens=200)
        hyps.append(tok.batch_decode(gen, skip_special_tokens=True)[0])
    return hyps


@check("nllb", "transformers + facebook/nllb-200-distilled-600M")
def run_nllb(rows):
    hyps = _translate_hf(rows, "facebook/nllb-200-distilled-600M")
    return [{"output": h} for h in hyps]


# ---- Layer 5 and 6: speech and OCR (inputs are file paths in `text`) -----
@check("tesseract", "pytesseract + tesseract with tam.traineddata")
def run_tesseract(rows):
    import pytesseract
    from PIL import Image
    res = []
    for r in rows:
        hyp = pytesseract.image_to_string(Image.open(r["text"]), lang="tam").strip()
        d = {"output": hyp}
        if r.get("reference"):
            d.update(cer=round(cer(r["reference"], hyp), 4), wer=round(wer(r["reference"], hyp), 4))
        res.append(d)
    return res


@check("whisper", "openai-whisper (set WHISPER_MODEL, default small)")
def run_whisper(rows):
    import whisper
    m = whisper.load_model(os.environ.get("WHISPER_MODEL", "small"))
    res = []
    for r in rows:
        hyp = m.transcribe(r["text"], language="ta")["text"].strip()
        d = {"output": hyp}
        if r.get("reference"):
            d.update(cer=round(cer(r["reference"], hyp), 4), wer=round(wer(r["reference"], hyp), 4))
        res.append(d)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tool")
    ap.add_argument("--testset", default="testset.tsv")
    ap.add_argument("--out", default="results")
    ap.add_argument("--limit", type=int, default=0, help="first N items only (tier 2 uses 20)")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list or not a.tool:
        for k, (_, needs) in CHECKS.items():
            print(f"{k:14s} needs: {needs}")
        return
    rows = list(csv.DictReader(open(a.testset, encoding="utf-8"), delimiter="\t"))
    if a.limit:
        rows = rows[: a.limit]
    fn, _ = CHECKS[a.tool]
    t0 = time.time()
    outs = fn(rows)
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, f"{a.tool}.tsv")
    keys = sorted({k for o in outs for k in o})
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["id", "register", "text"] + keys)
        for r, o in zip(rows, outs):
            w.writerow([r["id"], r["register"], r["text"]] + [o.get(k, "") for k in keys])
    info = {"tool": a.tool, "items": len(rows), "seconds": round(time.time() - t0, 1),
            "python": sys.version.split()[0], "date": time.strftime("%Y-%m-%d")}
    json.dump(info, open(os.path.join(a.out, f"{a.tool}_run.json"), "w"), indent=2)
    print("wrote", path)


if __name__ == "__main__":
    main()
