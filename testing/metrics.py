"""Grapheme-aware error rates for Tamil.

Character error rate is computed over Tamil letters (grapheme clusters), not
Unicode code points, so a missing vowel sign counts as one letter error.
"""
import regex


def letters(text):
    """Split text into grapheme clusters (one Tamil letter = one unit)."""
    return regex.findall(r"\X", text)


def _edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def cer(ref, hyp):
    """Letter error rate: edits over grapheme clusters, divided by reference length."""
    r, h = letters(ref.strip()), letters(hyp.strip())
    return _edit_distance(r, h) / max(len(r), 1)


def wer(ref, hyp):
    r, h = ref.split(), hyp.split()
    return _edit_distance(r, h) / max(len(r), 1)


def chrf(refs, hyps):
    import sacrebleu
    return sacrebleu.corpus_chrf(hyps, [refs]).score


if __name__ == "__main__":
    ref = "தமிழ் மொழி"
    hyp = "தமிழ மொழி"   # pulli (dot) dropped on the last letter of the first word
    print("letters:", letters(ref))
    print("CER (letters):", round(cer(ref, hyp), 3), " WER:", wer(ref, hyp))
