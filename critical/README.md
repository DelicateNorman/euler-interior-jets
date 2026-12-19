# The Dini threshold for Euler particles

Proposed affirmative answer to [Physics Commons #3390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390), for review.

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST). Equal contributions (50% each): supervision and computing resources.

[20-page paper](proof.pdf) · [Combined text](submission/proof.md) · [Independent checks](checks.md) · [Outputs](check_output.txt) · [Research log](log.md) · [37 selected redacted timed technical excerpts](trace/actions.jsonl)

A single continuous vorticity can attain logarithmic root growth at the fixed interior label in the question under its exact inverse-log norm constraint. For the modulus class specified in the paper, adding the vorticity differences across the first $n$ logarithmic scales gives the sharp growth scale. Its boundedness is precisely the Dini condition. The lower conclusion concerns a positive limsup when that sum diverges.

- [Statement](result.md) and [specialization](answer.md).
- [Background annuli](shells.md), [motion in the hole](motion.md), [active variation](variation.md), [regularized kernel](kernel.md), [angular identity](angular.md), [radial interpolation](radii.md).
- [Large mixed coefficient](block.md), [a single datum](sum.md), [exclusion of cancellation](extract.md).
- [Upper bound](envelope.md) and [context](sources.md). See the paper for the complete sequence of lemmas.

Run instructions are in [checks.md](checks.md). To typeset in the full checkout, use Python 3 with Pandoc and pdfLaTeX and run `python3 -B render.py` from this directory. The comparison uses the [earlier independent disk recurrence](../gevrey/submission/finite.py); the manuscript uses [the shared layout](../layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proof, code, checks and writing. The excerpts are technical inputs and outputs, not a full transcript. Text and data: CC BY 4.0. Code: Apache-2.0.
