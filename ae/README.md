# One Euler flow, almost every label

[15-page paper](proof.pdf) · [Combined proof](submission/proof.md) · [Verification and scope](checks.md) · [Observed output](check_output.txt) · [Work log](log.md) · [Selected timed records](trace/actions.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal solver contributions (50% each): supervision and computing resources.

**Supplement to [PC-10035 #3384](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384).** Fix a Borel probability on the closed **unit disk**. For a dense countable intersection of open sets of data in the continuous or essentially bounded curl norm, the particle path has zero time Taylor radius at zero for almost every starting point for that probability. There is a continuous zero-integral direction such that adding almost any real multiple of it to any fixed bounded background gives the same full-measure conclusion. For generic continuous data, area-almost every particle has a nowhere real analytic trajectory. See the [exact statements](result.md) for quantifiers, weak-star variant and scope.

1. [Overview](overview.md) · [Jet input](jets.md) · [Passive variations](variation.md) · [Response](response.md).
2. [Diagonal source](exit.md) · [Two time scales](bounds.md) · [Disk images](kernel.md) · [Remote singularity](readout.md) · [Localization](localize.md).
3. [Compact probe](blocks.md) · [Coefficient estimate](coefficient.md) · [Probability](probability.md) · [Genericity and time](generic.md) · [Sources](sources.md).

Run from this directory with assertions enabled. Tested with Python 3.12.3, NumPy 2.5.5, SymPy 1.14.0 and mpmath 1.3.0. The final command uses Pandoc, pdfLaTeX and [the parent layout](../layout.tex).

~~~sh
python3 -B submission/kernel.py
python3 -B submission/transport.py
python3 -B submission/readout.py
python3 -B submission/coefficients.py
python3 -B render.py
~~~

No official checking program for this problem. Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, checking, programming and writing; Python, NumPy, SymPy, mpmath, DataCite, Crossref, GitHub CLI, arXiv, Black, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0, code Apache-2.0.
