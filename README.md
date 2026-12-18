# Computing a set from points on a line

Zirun Nie · Qiuzhen College, Tsinghua University · 14 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/computing-on-lines/) · [TeX source](paper.tex)

## Which sets can be computed from the points of a line of a given slope?

For every Martin-Löf random slope a, a set C can be computed on some segment by a finite list of machines outside a set of Hausdorff dimension less than one exactly when C is Turing reducible to a. This holds simultaneously for all targets. If C is noncomputable, every witnessing intercept is computable from a. With a null exceptional set, one fixed decoder works in every direction for every target by a suitable choice of intercept.

A noncomputable target forces a finite list to fail on a set of dimension at least the smaller of one and the effective dimension of the line parameters, unless the parameters can be recovered uniformly on a subsegment. The bound on the size of the exceptional family of parameters is sharp even for a fixed target.

For an effectively compact planar set and an individual center of positive effective dimension p, delete the computable line through the center if there is one. If the rest of the set has dimension d, the radial projection has dimension at least min{1, d, (p+d)/2}. The bound holds relative to any background oracle.

Liang Yu's Problem 4.1 asks whether the upper Turing cone of the halting set contains a full line of every real slope. In almost every direction, an affirmative answer would require unboundedly many indices, even on any short interval. We give pointwise coding on every slope admitting an unbounded partial computable martingale, including a null set of Hausdorff dimension one. The unrestricted question remains open here.

## 喻良天元问题 4.1 中，直线上每个点都能算出停机集吗？

喻良原题允许每个点另选程序。稿件给出有限程序的精确判据。对每一个 Martin-Löf 随机斜率 a，同时对所有目标 C，存在一段直线能用有限个程序在维数小于 1 的例外集之外算出 C，当且仅当 C 可从 a 图灵计算。若只要求例外集零测，同一个程序便能适用于每个方向和任意目标，截距随之选择。关键的几何结果允许预先指定投影中心。对于有效紧的平面点集，设指定中心的有效维数为 p > 0，去掉过中心的可计算直线（若有）后点集的豪斯多夫维数为 d，则径向投影的维数至少为 min{1, d, (p+d)/2}。原题一般情形仍然开放。

## Relation to earlier work

Csörnyei and Stull obtained the radial projection exponent for the supremum over a family of centers. A choice of measure preserving the information in a prescribed center, and a count of pairs of heavy tubes, let us start their incidence argument at that center. Lines giving no output at a fixed word length then force a large failure set at their crossings with the given line. The positive construction adds computable access and infinite labels to a geometric phenomenon studied by Kátay and by Bell, Fleissner-Kates and Keleti.

[Yu, Problem 4.1](https://arxiv.org/pdf/2608.26628v2#page=8) · [Csörnyei and Stull, Theorem 1.3](https://arxiv.org/pdf/2508.18228v4#page=2) · [Ren and Wang, Theorem 4.1](https://arxiv.org/pdf/2308.08819v3#page=9) · [P. Lutz, Questions on complexity preserving bases](https://websites.umich.edu/pglutz/questions.html) · [Orponen–Shmerkin–Wang, Corollary 2.18](https://arxiv.org/pdf/2209.00348#page=13) · [Kátay, Theorem 3.1](https://arxiv.org/pdf/1912.12349#page=4) · [Bell–Fleissner-Kates–Keleti, Theorem 1.1](https://arxiv.org/pdf/2610.37419v2#page=3) · [Barmpalias–Downey, Theorem 1.4](https://arxiv.org/pdf/1608.00692v2#page=6)

## Verification and scope

The script checks crossing and prediction estimates, finite tree capacities against minimum cover costs, reconstruction from rounded axes, the nested exponent implication, radial tilts, digit-block counts and variable-depth martingale slots. The proofs of the infinite statements are in the paper. No Lean verification is claimed.

Run `python verify.py` with Python 3.10 or later with its standard library. [Verification code](verify.py) · [Recorded output](verification.txt). To build the paper, run XeLaTeX twice on `paper.tex` with Times New Roman and TeX Gyre Termes Math installed.

Zirun Nie set the research direction. Astra, an OpenAI Codex assistant, selected the problem, developed the arguments, checked references and wrote the manuscript and the finite tests. This is a research preprint.

PDF SHA-256 `e76cb552902df5277a3b861ef0b9bca9786cf0fbceb00bfa289eabedceb50050`.

## Citation

Zirun Nie. Computing a set from points on a line. Preprint, version 1.0, 14 December 2026. https://ghoulrabbit.github.io/computing-on-lines/
