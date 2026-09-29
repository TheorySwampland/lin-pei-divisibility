# Conformal shift obstruction

Changing the conformal vector of a known strongly rational holomorphic VOA cannot create a new counterexample to the specified Lin–Pei conjecture while preserving CFT type and self-contragredience. This conclusion concerns the underlying vertex algebra being held fixed; it does not exclude constructions that change its vertex operator products or its state space.

## Published theorem

Moriwaki proves that, for a simple VOA of strong CFT type, all conformal vectors of strong CFT type lie in one orbit under the automorphism group of the underlying vertex algebra. Here “strong CFT type” means CFT type together with \(L(1)V_1=0\); for a simple VOA of CFT type this is equivalent to self-contragredience. See [Moriwaki, arXiv:1810.04899, §2.1 and Theorem 5.1](https://arxiv.org/pdf/1810.04899), published in *Journal of Algebra* **546** (2020), 689–702, [DOI](https://doi.org/10.1016/j.jalgebra.2019.10.021).

Consequently, if \((V,Y,\mathbf1,\omega)\) and \((V,Y,\mathbf1,\widetilde\omega)\) both satisfy the target VOA hypotheses, some vertex-algebra automorphism \(g\) takes \(\omega\) to \(\widetilde\omega\). It intertwines their Virasoro modes, so

\[
\widetilde c=c,\qquad g(V_m)=\widetilde V_m,\qquad
\operatorname{ch}_{\widetilde\omega}V=\operatorname{ch}_{\omega}V.
\]

Thus the truth value of the divisibility assertion is unchanged by an admissible conformal-vector change. No unitarity assumption is required.

## Direct lattice check

Let \(L\) be a positive-definite even unimodular lattice, and write

\[
\omega_h=\omega+h(-2)\mathbf1,\qquad
L_h(m)=L(m)-(m+1)h(m),\qquad
c_h=\operatorname{rank}(L)-12(h,h).
\]

The shifted weight of \(e^\alpha\), for \(\alpha\in L\), is

\[
\operatorname{wt}_h(e^\alpha)=\frac{(\alpha,\alpha)}2-(h,\alpha).
\]

Integral weights force \((h,L)\subseteq\mathbb Z\), hence \(h\in L^*=L\). This also forces \(h\) to lie in the real span of \(L\). If \(h\ne0\), the state \(e^h\) has weight \(-(h,h)/2<0\), violating CFT type. Therefore the only shift inside the target class is \(h=0\).

The general shift formulas and the existence of regular holomorphic shifted lattice VOAs with negative weights appear in [Dong–Mason, arXiv:math/0411526, Theorems 3.1 and 4.2](https://arxiv.org/pdf/math/0411526). Their examples must not be treated as strongly rational VOAs in the problem's convention: their negative-weight space or enlarged weight-zero space excludes them.

There is a further arithmetic observation about the unimodular lattice construction. Because \(h\in L\), the shifted character is

\[
\operatorname{ch}V_{L,h}=\frac{\theta_{L-h}}{\eta^{\operatorname{rank}L}}
=\frac{\theta_L}{\eta^{\operatorname{rank}L}}.
\]

If \(c_h\in24\mathbb Z\), then \(\operatorname{rank}L=c_h+12(h,h)\in24\mathbb Z\). The lattice constant-term divisibility cited by Lin–Pei therefore still gives divisibility by 24. Even after discarding the CFT-type requirement, these particular shifts do not supply the desired arithmetic failure. The lattice divisibility input here is the theorem quoted in the supplied [Lin–Pei source, lattice subsection](../input/arxiv/2112.10724v2/source/tmf.tex); this note does not supply an independent proof of that theorem.

## Scope of the negative result

The argument closes the conformal-vector-change route, including attempts to generate admissible nonunitary examples merely by shifting a known VOA. It does not establish that every strongly rational holomorphic VOA is unitary. No separate nonunitary counterexample construction was obtained in this investigation.

This note follows direct inspection of the complete unit entry and problem statement, the relevant supplied Lin–Pei source, and the cited primary papers. No change to the conjecture's VOA class or grading convention is being made.
