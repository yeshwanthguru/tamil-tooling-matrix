# Tamil Tooling Matrix

An open, versioned catalogue of language-technology tools rated for Tamil:
**works**, **partial**, **adaptable** or **missing**, with the evidence for each
rating and the property of Tamil that causes trouble.

This repository accompanies the survey *The Tamil Tooling Matrix: A Tool-Level Survey of What Works,
What Can Be Adapted and What Is Missing in Tamil Language Technology* (Yeshwanth Guru).

## Contents

| Path | What it is |
|---|---|
| `catalogue/tamil_tooling_matrix.csv` | The matrix (version 0.1, documentation tier) |
| `catalogue/fig_ratings.py` | Draws the ratings-by-layer figure from the CSV |
| `catalogue/matrix_to_tex.py` | Writes the matrix as a LaTeX table |
| `testing/run_checks.py` | Hand checks (tier 1 and tier 2) for individual tools |
| `testing/metrics.py` | Letter-level (grapheme) CER, WER and chrF for Tamil |
| `testing/testset_template.tsv` | Format of the Tamil test set |
| `testing/error_coding_template.csv` | Sheet for coding errors by cause |
| `protocol/SEARCH_PROTOCOL.md` | How the literature and tool search is run and logged |
| `protocol/screening_log_template.csv` | Blank screening log |
| `protocol/TESTSET_PLAN.md` | Registers, sources and licences for the test set |

## Rating tiers

* **Tier 1** – deep test on the full Tamil test set, errors coded by cause.
* **Tier 2** – quick check on 20 items.
* **Tier 3** – documentation, published evaluations and issue trackers.

Version 0.1 is tier 3 throughout; the `planned_check` column lists the tier
each tool is scheduled for.

## Running a check

```bash
pip install regex sacrebleu open-tamil      # base
python testing/run_checks.py --list          # see available checks and what each needs
python testing/run_checks.py --tool grapheme --testset testset.tsv --out results/
```

## Contributing

Ratings date quickly. Open an issue or pull request with the tool, the rating
you propose and the evidence (a link, or the output of a check).

## Licence

Code: MIT. Catalogue data: CC BY 4.0.
