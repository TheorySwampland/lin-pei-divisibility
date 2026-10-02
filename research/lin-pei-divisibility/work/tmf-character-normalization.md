# TMF character normalization

Audit date: 2026-10-02. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown style skill were read. This note clarifies an equivalent formulation of the target and the scope of recent primary literature. It proves no new universal divisibility theorem and leaves the predecessor [literature audit](literature-audit.md) unchanged.

## Exact image criterion

Let $V$ be in the specified strongly rational holomorphic class, with central charge $24n$, $n\ge1$. Put

\[
Z_V(q)=\operatorname{ch}(V)=q^{-n}\sum_{m\ge0}\dim V_mq^m
=\sum_{p=0}^{n}b_pj^p,
\qquad j=c_4^3/\Delta,\qquad b_p\in\mathbb Z.
\]

Modularity gives the polynomial in $j$; its coefficients are integral by successively subtracting the monic integral Laurent series $j^p$. Write $D_n=\dim V_n$ and $d_n=24/\gcd(24,2n)$. The correctly normalized image-membership statement is

\[
\boxed{
\exists x\in\pi_{-48n}\mathrm{TMF}\text{ with }
\phi(x)=\Delta^{-2n}Z_V
\quad\Longleftrightarrow\quad d_n\mid D_n.}
\tag{1}
\]

Here $\phi$ is the modular-form edge map. The degree is $-48n$ and the modular weight is $-24n$. In the physical normalization used by [Lin–Pei, Section 2.1, equations (2.7)–(2.9), PDF p.4](https://arxiv.org/pdf/2112.10724v2#page=4), the gravitational anomaly is $-48n$ and the Witten genus is $\eta^{-48n}Z_V=\Delta^{-2n}Z_V$. Equation (1) is a consequence of the known image computation; it does not assume a field-theory correspondence or construct a natural class from $V$.

[Hopkins, Proposition 4.6, printed p.292/PDF p.10](https://abel.math.harvard.edu/~dafr/M392C-2012/Readings/Hopkins.pdf#page=10), gives the connective image basis

\[
a_{i,\epsilon,k}c_4^ic_6^\epsilon\Delta^k,
\qquad i,k\ge0,\quad\epsilon\in\{0,1\},
\]

where

\[
a_{i,\epsilon,k}=
\begin{cases}
24/\gcd(24,k),&i=\epsilon=0,\\
2,&\epsilon=1,\\
1,&i>0,\ \epsilon=0.
\end{cases}
\tag{2}
\]

Periodic $\mathrm{TMF}$ is obtained by inverting the class whose image is $\Delta^{24}$; see [Tachikawa, Section 3.2, equation (3.8), PDF p.8](https://arxiv.org/pdf/2103.12211v1#page=8). Consequently (2) also describes the periodic image with $k\in\mathbb Z$: adding $24N$ to $k$ does not change the multiplier.

Now

\[
\Delta^{-2n}Z_V
=\sum_{p=0}^{n}b_pc_4^{3p}\Delta^{-p-2n}.
\tag{3}
\]

Every term with $p>0$ has multiplier one in (2), whereas $p=0$ requires precisely $d_n\mid b_0$. There are no $c_6$ terms. For explicit sufficiency, choose $24N\ge3n$, lift $\Delta^{24N-2n}Z_V$ using the connective basis, and divide its lift by the periodicity class to power $N$. Necessity follows by the same localization and the basis computation.

The polynomial coefficient $b_0$ is generally not $D_n$. The needed relation is

\[
[q^0]j^p\equiv0\pmod{24}\quad(p>0),
\qquad D_n=[q^0]Z_V\equiv b_0\pmod{24}.
\tag{4}
\]

[Lin–Pei, Section 3.1, equation (3.1), PDF p.5](https://arxiv.org/pdf/2112.10724v2#page=5), obtains this from Borcherds's lattice divisibility theorem and tensor powers of the Leech lattice theory, whose character is $j-720$. Since $d_n\mid24$, equations (3)–(4) prove (1).

Thus merely asserting the existence of the correctly normalized coefficient class restates the unresolved arithmetic assertion. A construction of that class, or an independent image-membership proof, would be new input.

## Positive theta normalization

The different normalization

\[
\Theta_V:=\Delta^nZ_V
=\sum_{p=0}^{n}b_pc_4^{3p}\Delta^{n-p}
\tag{5}
\]

has weight $12n$. The same image basis gives

\[
\Theta_V\in\operatorname{im}(\pi_{24n}\mathrm{tmf}\to MF_{12n})
\quad\Longleftrightarrow\quad
\frac{24}{\gcd(24,n)}\mid b_0.
\tag{6}
\]

This condition implies the Lin–Pei condition and can be strictly stronger. For example, an actual central-charge-24 VOA with affine structure $A_{1,4}^{12}$ has $\dim V_1=36$ and $Z_V=j-708$. Its $b_0=-708$ is divisible by 12 but not by 24, so its positive normalization has no lift in (6). The realization theorem in the introduction and entry D1f of [van Ekeren–Lam–Möller–Shimakura, Table 2](https://arxiv.org/html/2005.12248v2#A1.T2) certify that this is a strongly rational holomorphic VOA. A universal positive theta lift is therefore not available.

For a lattice VOA, (5) is the actual lattice theta series. [Hopkins, Proposition 5.12, PDF p.15](https://abel.math.harvard.edu/~dafr/M392C-2012/Readings/Hopkins.pdf#page=15), supplies its integral positive-degree lift. Through (6), this already proves lattice Lin–Pei divisibility arithmetically. Borcherds's theorem gives the stronger factor 24, as recorded in the predecessor audit. It is unnecessary to divide a chosen theta lift by $\Delta^{3n}$ to obtain that arithmetic conclusion.

The formal identity $\Delta^{-2n}Z_V=\Delta^{-3n}\Theta_V$ does not by itself construct the negative-degree class: $\Delta$ is not an integral TMF unit supplied by the periodicity construction. Only $\Delta^{24}$ is inverted there. For lattices, one can instead obtain the negative-degree class noncanonically from the already-proved arithmetic condition and (1).

## Recent source boundary

The following bounded audit checked primary material from 2024–2026. Failure to find a universal theorem is not proof that none exists.

* **Field-theory approximation.** [Berwick-Evans, 2024 survey, Conjecture 1.1, p.1](https://arxiv.org/pdf/2408.07693#page=1), still presents the field-theory-to-TMF cocycle map as conjectural. Corollary 4.13, p.25, and Remark 4.14, p.26, explain why the weaker category permitting all integral modular forms cannot establish that map. The rigorous [2023 Theorem 1.1, p.1](https://arxiv.org/pdf/2303.09138#page=1), maps partially defined Euclidean field theories with the stated cutoff condition to $KO_{\mathrm{MF}}$. The further lift to TMF remains distinct; see its p.4, diagram (8).

* **Cusp construction.** The official [Yamashita abstract of 2 October 2025, p.1](https://icms.ac.uk/wp-content/uploads/2025/03/Yamashita-Mayuko.pdf), describes the joint Berwick-Evans–Johnson-Freyd–Yamashita VOA/MTC construction of equivariant $Tmf$ as ongoing work. [Johnson-Freyd's primary talk abstract of 10 September 2025](https://categorified.net/talks.html) discusses $Tmf[V]^G$ under a faithfulness condition, where $V$ denotes a real representation. His 16 December 2024 abstract describes the refinement of rational unitary VOA characters as expected, with mathematical details open. These announcements do not state a universal integral character-lift theorem. No corresponding manuscript was found in the checked author publication lists.

* **Topological Jacobi surjectivity.** [Bauer–Yamashita, arXiv:2604.22949v1, Theorem 1.1, p.2](https://arxiv.org/pdf/2604.22949v1#page=2), lifts $MTSU(m)\to TJF_m$ to connective $tjF_m$. Theorem 1.2 proves surjectivity of the stable map $MSU_*\to\pi_*tjF$. Corollary 1.3 and Remark 1.4, p.3, identify the classical SU-genus image and a nonzero mod-two cokernel inside integral Jacobi forms; unstable genera need not be surjective even at odd primes. This realizes existing stable topological classes by bordism. It neither lifts every integral Jacobi form nor assigns a class to an arbitrary VOA.

* **Universal complex modular geometry.** [Carpi–Codogni, arXiv:2605.26972v1, Theorem 1.1, pp.3–4](https://arxiv.org/pdf/2605.26972v1#page=3), constructs arbitrary-genus Teichmüller modular forms/Hodge-line sections for holomorphic VOAs. The ground field is $\mathbb C$ (p.8), and their holomorphic hypothesis includes strong rationality (p.15). This supplies complex-geometric structure, not an integral TMF or Jacobi lift. Likewise [Barake–Chuchman–Franc–Mason–Nasserden, arXiv:2601.10686v1, Theorems 1.1–1.2, p.4](https://arxiv.org/pdf/2601.10686v1#page=4), describes modular sections of VOA bundles over the complex modular curve, with coefficient ring $\mathbb C[E_4,E_6]$.

The earlier lattice-module and finite-gauging checks remain compatible with these boundaries: a level-structure coefficient correspondence, a complex modular section, or a transfer map does not alone provide the integral class and character compatibility in (1).

## Review

An independent calculation checked the negative-degree localization, the image multipliers, and the distinction between $b_0$ and $D_n$ before this note was written. A separate reader reviewed the complete saved note against its primary sources and returned PASS on the formulas, hypotheses, actual VOA counterexample, and recent-source scope. The supervising literature reviewer independently read the complete saved note and reopened the cited primary image, normalization, classification, Jacobi, and VOA-geometry results, also returning PASS without correction. This note is now frozen. The conclusions are an exact reformulation and a literature boundary, not a proof of the universal conjecture.
