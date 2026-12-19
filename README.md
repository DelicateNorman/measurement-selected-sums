# Selected sums of projectors and higher unbiasedness

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal contributions (50% each), including supervision and computing resources, to formulation, supporting results and verification. The open question is from [Designolle and Farkas, §V.A after Theorem 9](https://arxiv.org/pdf/2609.20728v1#page=7).

[16-page paper](proof.pdf) · [continuous text](submission/proof.md) · [results](result.md) · [scope and attribution](sources.md) · [literature check](status.md)

The general arbitrary-rank lower bound remains open here. The supporting note proves it for up to four settings, up to three outcomes, five settings with up to 21 outcomes, and six settings with four outcomes. It characterizes equality in those ranges. The separate equivalence and joint-measurement results in §§3–6 do not depend on those restrictions.

## Testing a negative answer

Run `python3 -B counterexample.py witness.json` (standard library). A positive answer from the checker requires a nonzero finite space, at least two settings with the same number of outcomes (at least two), Hermitian projections summing to one within each setting, and a strict spectral separator for **all** strings. The program infers both counts. See [the criterion](method.md).

* `dimension` and `denominator` are positive integers.
* `measurements[setting][outcome][row][column]` is a pair of integers giving real and imaginary numerators over the common denominator. Include every labelled outcome, even if a projection is zero.
* `separator` is a pair of positive integers giving a rational number strictly above every selected norm and with strictly negative target polynomial value.

[Example format](boundary.json): this is a **failing** input using two Pauli settings (exit 1). No counterexample is claimed. A different exact representation or analytic proof is welcome. Failure to find a witness does not establish the lower bound.

## Reproduction of the supporting results

With assertions enabled, from this directory:

```sh
python3 -B signs.py
python3 -B division.py
python3 -B frames.py
python3 -B moments.py
python3 -B controls.py
python3 -B counterexample.py boundary.json
```

Compare [output](check_output.txt). The last failure is expected. Python 3.12.3, SymPy 1.14.0 and NumPy 2.5.5 were used. [signs.py](signs.py) uses only the standard library and checks the finite inequalities in §12. [division.py](division.py) verifies the algebra and uses Sturm counts. [Examples](examples.md) describe the independent raw-matrix tests. For typesetting, run `python3 -B render.py` with Pandoc and pdfLaTeX (newtx, Source Sans Pro). It also regenerates the combined text.

OpenAI Codex (gpt-6.3-astra xhigh) for literature and status checks, derivations, programming, verification and writing. [Research record](log.md) · [82 selected redacted technical tool excerpts](trace/actions.jsonl). They include exploratory tests and failed controls, with shortened paths and outputs. This is not a complete session export.

Original text and data CC BY 4.0. Original code Apache-2.0. Cited works retain their own licenses.
