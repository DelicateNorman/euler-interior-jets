# Time regularity of disk Euler trajectories

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[29-page manuscript](proof.pdf) · [Combined text](submission/proof.md) · [Open endpoint problem](endpoint.md) · [One-order checker](finite.md) · [Verification](checks.md) · [Output](check_output.txt) · [Log](log.md) · [55 selected timed technical excerpts](trace/actions.jsonl)

**Results for review.** A weighted oscillation estimate controls the type at Gevrey order two. It vanishes for continuous curls. A bounded curl can have positive type at almost every particle, and no prescribed smaller root envelope works for all continuous curls. For modulus $O((1+\log(2/r))^{-a})$ the optimal order is $2-a$ for $0<a<1$; for $a>1$ the paths are analytic. At $a=1$ we give an upper estimate, not sharpness. See the precise quantifiers in the paper, including the exclusion of the center in the lower tests.

**Prior art.** See [page 3](context.md), especially Zixuan He's 5 December [DataCite abstract](https://api.datacite.org/dois/10.5281/zenodo.24871483) reporting order two and sharpness. The linked version was removed from Zenodo. We cannot verify that proof; no priority claim for that exponent or for non-analyticity is intended.

1. [Statement](result.md), [quantifiers](quantifiers.md), [literature](sources.md).
2. [Weighted norm](norm.md), [dyadic estimate](dyadic.md), [embedding](local.md), [product](product.md), [Green kernels](green.md), [elliptic inversion](oscillation.md), [wall](recurrence.md), [tree](tree.md), [bounded data](limits.md).
3. [Passive test](target.md), [two parameters](cross.md), [images](images.md), [tangent coefficients](tangent.md), [interpolation](interpolate.md), [localization](tests.md), [polynomial extraction](extract.md), [bounded](bounded.md) and [continuous](continuous.md) witnesses, [time shifts](time.md).
4. [Logarithmic scale](logscale.md), [estimates](weighted.md), [loss count](weightedtree.md), [quantitative smoothing](smooth.md), [widely spaced orders](lacunary.md), [attainment](positive.md).

Run from this directory with assertions enabled. Tested with Python 3.12.3, SymPy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0. The last command needs Pandoc, pdfLaTeX and [layout.tex](../layout.tex).

~~~sh
python3 -B submission/tangent.py
python3 -B submission/upper.py
python3 -B submission/nodes.py
python3 -B submission/finite.py submission/example.json
python3 -B submission/controls.py
python3 -B render.py
~~~

No official checking program. OpenAI Codex (gpt-6.3-astra xhigh) assisted with theory, literature, derivations, programming, verification and writing. Other tools: arXiv, Crossref, DataCite, Zenodo, GitHub CLI, curl, Black, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0; code Apache-2.0.
