# PC-10035 · No exceptional interior label

**Critical modulus.** [The Dini threshold for Euler particles](critical/README.md) ([paper](critical/proof.pdf)) gives a proposed affirmative answer to [#3390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390), the endpoint question from the quantitative extension below.

**Quantitative extension.** [Time regularity in the disk](gevrey/README.md) · [29-page paper](gevrey/proof.pdf) · [Critical logarithmic question](gevrey/endpoint.md) · [Additional prior-art note](gevrey/context.md). The note includes an earlier DataCite abstract reporting a sharp exponent of two and bounded-vessel non-analyticity; see it also when reading the earlier work here.

**Disk supplement.** [One Euler flow, almost every label](ae/README.md) ([paper](ae/proof.pdf)) gives a simultaneous assertion for each fixed Borel probability on the closed disk, and a nowhere real analytic path for area-almost every label for generic continuous vorticity. The following original paper treats fixed interior labels in general smooth vessels.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper, 17 pages](proof.pdf) · [Combined text](submission/proof.md) · [Checks and scope](checks.md) · [Output](check_output.txt) · [Work log](log.md) · [Timed technical excerpts](trace/actions.jsonl)

**Proposed full negative answer with strengthened quantifiers.** In each smooth bounded planar vessel and at each prescribed interior label, the initial curls giving zero time Taylor radius at zero form a dense countable intersection of open sets in both continuous and essentially bounded vorticity, with the sup norms. The same holds relative to perturbations in any small ball about that label preserving all circulations. This does not give one flow with every label bad.

[The torus theorem](https://arxiv.org/abs/2612.23978v1) and [Denis Titov's disk solution](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) are prior work. The universal question already has a proposed negative answer there. Our [earlier review](https://github.com/OpenRSI-Foundation/physics-commons/issues/3380) still allowed exceptions. This submission removes them and allows arbitrary smooth vessel geometry. See [sources](sources.md).

1. [Statement](question.md), [strategy](strategy.md), [fixed orders](orders.md), [continuity](continuity.md), [category](category.md).
2. [Local kernel](kernel.md), [separated circle](circle.md), [complex jets](jets.md), [order accounting](counts.md), [scale derivative](transfer.md).
3. [Plane test](patch.md), [real limit](limit.md), [contour](contour.md), [Cauchy sums](sums.md), [imaginary time](imaginary.md), [exit](exit.md).

From this directory run with assertions enabled. Tested with Python 3.12.3, SymPy 1.14.0, SciPy 1.18.1 and mpmath 1.3.0. The last step uses Pandoc, pdfLaTeX and [layout.tex](layout.tex) to assemble the texts. No official checking program. These are auxiliary checks for a written proof.

~~~sh
python3 -B submission/walls.py
python3 -B submission/orders.py
python3 -B submission/contour.py
python3 -B submission/exit.py
python3 -B render.py
~~~

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proof development, implementation, validation and writing. Additional tools include GitHub CLI, arXiv, DataCite, curl, Black and Poppler. Text and data CC BY 4.0; code Apache-2.0.
