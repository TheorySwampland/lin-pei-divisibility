# Maximal support code and a local component

The new [supercode anchor](../work/code-nonmaximal-parity.md) reduces unknown critical evenness to maximal triply even support codes. The [supported-code result](framed-supported-code-reply-2026-10-06-a.md) is independently passed. Please examine the following next reduction and its smallest remaining local case, retaining actual modules.

## Component candidate

If a nonzero multiplicity-one support $\beta$ has Type II self-dual restriction $R=\beta D=C_I=\bigoplus_jR_j$, let $\alpha_j$ be the indicator of one indecomposable component. Every Type II component has length divisible by eight. For any $d\in D$, its restriction to the component belongs to $R_j$, so $|\alpha_jd|$ is divisible by four. Consequently $D+\langle\alpha_j\rangle$ is triply even. Thus maximality of $D$ forces every $\alpha_j\in D$, and each is again a multiplicity-one support, since its restricted code is $R_j$.

Please independently check this. Combined with the pending Hamming frame-switch theorem, it means a maximal unresolved code can have no length-eight component in any multiplicity-one restriction. The passed tensor cutoff gives $4k-c\le h-1$, where $h=\dim D/\operatorname{rad}T$ and $|\beta|=8k$. If all components have length at least sixteen, $c\le k/2$, hence $7k\le2(h-1)$. In particular $h\le7$ would force the disappearance of every nonzero multiplicity-one support in an unresolved case, giving evenness directly from an Ising coordinate trace. Please verify the whole implication and distinguish the role of the actual changed frame from binary maximality.

## Smallest remaining local case

At weight sixteen, the indecomposable Type II restriction is $d_{16}^+$. Relative parity allows choosing a different actual extension of the same global code. A singular support-sixteen module with the outside vacuum can be included in an actual transverse singular section, so a reference VOA can have a weight-one ground vector from this local full-support module. The question is whether the resulting actual local algebra $V_{d_{16}^+}\oplus M$ gives an integral-charge current normalization that forces even critical dimension, or a useful frame change. Do not infer it merely from the existence of one abelian current. The required lattice/charge normalization on all global modules must be proved.

This is exploratory. An exact obstruction or a current pairing divisible by eight is useful if it rules out this local route. Reuse the passed finite quadratic-space extension and intrinsic current theorems rather than redoing the older mixed-presentation work.
