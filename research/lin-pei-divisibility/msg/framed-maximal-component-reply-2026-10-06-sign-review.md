# Maximal component and local current review

This is the independent reply to the [maximal-component question](framed-maximal-component-question-2026-10-06.md). The full unit entry and the relevant current records were read. The component reduction passes. Combined with the reviewed multiplicity-one Hamming switch and the supercode anchor, it proves critical evenness whenever one frame has $h\le7$. The weight-sixteen local current proposal has an exact obstruction: its globally integral current lattice has primitive norm eight, so its pairings supply no factor of two. No canonical file is changed here.

## Component indicator

Suppose $\beta\ne0$ is a multiplicity-one support, $I=\operatorname{supp}\beta$, and

\[
R=D|_I=C_I=R_1\oplus\cdots\oplus R_c
\]

is its Type II self-dual restriction, decomposed on indecomposable coordinate blocks $I_j$. Let $\alpha_j$ be the indicator of $I_j$, extended by zero outside $I$.

Each Type II component has length divisible by eight. This familiar length condition also follows directly from MacWilliams: for a doubly even self-dual code $S$ of length $m$, evaluating its weight enumerator at $(1,i)$ gives

\[
|S|=|S|^{-1}(1+i)^m W_S(1,-i)=(1+i)^m.
\]

Since $|S|=2^{m/2}$, the phase is $e^{\pi i m/4}=1$, hence $8\mid m$.

For every $d\in D$, the restriction $d|_{I_j}$ belongs to $R_j$, so its weight is divisible by four. Therefore

\[
\operatorname{wt}(d+\alpha_j)
=\operatorname{wt}(d)+|I_j|-2\operatorname{wt}(d|_{I_j})
\equiv0\pmod8.
\tag{1}
\]

Thus $D+\langle\alpha_j\rangle$ is triply even. If $D$ is maximal among triply even codes of its length, then

\[
\boxed{\alpha_j\in D.}
\tag{2}
\]

Moreover $D|_{I_j}=R_j$: restriction onto $I$ is onto $R$, and projection of the direct sum onto $R_j$ is onto. Consequently

\[
C_{I_j}=(D|_{I_j})^\perp=R_j,
\qquad
u_{\alpha_j}=|I_j|/2,
\qquad
m_{\alpha_j}=2^{|I_j|/2-u_{\alpha_j}}=1.
\tag{3}
\]

Every component indicator is therefore an actual multiplicity-one support of the original frame. This conclusion requires maximality of $D$. The membership of $\alpha_j$ in the local code $C_I$ alone would not imply membership in $D$.

## Critical consequence

The reviewed [multiplicity-one Hamming switch](framed-hamming-switch-reply-2026-10-06-trace-review.md) supplies an actual different frame of the same VOA, with coordinate labels chosen so that

\[
D'=D\cap\eta^\perp\subsetneq D
\tag{4}
\]

when $D$ contains a multiplicity-one octad. The old $D$ is a proper triply even supercode of the new $D'$. The [supercode anchor](../work/code-nonmaximal-parity.md), applied to this actual new frame, therefore gives

\[
\boxed{D\text{ contains a multiplicity-one octad}
\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{5}
\]

This step uses both the actual frame replacement and the binary inclusion (4). Merely lowering the numerical code dimension, or merely adjoining a binary word to the old code, would not prove it. This review needs only the multiplicity-one switch; it makes no assertion here about the scope of switching an arbitrary octad.

An unresolved critical-evenness example must consequently have maximal support code and no multiplicity-one octad. For any of its nonzero multiplicity-one supports $\beta$, (2)–(3) show that every Type II component has length at least sixteen. Writing $|\beta|=8k$ yields

\[
c\le k/2.
\]

The independently reviewed [contracted-tensor bound](framed-supported-code-reply-2026-10-06-a.md) is

\[
4k-c\le h-1,
\qquad h=\dim(D/\operatorname{rad}T).
\]

Combining the inequalities gives

\[
\boxed{7k\le2(h-1).}
\tag{6}
\]

There is also $k\ge2$, since at least one nonempty component is present. Hence $h\le7$ makes (6) impossible. Every nonzero sector then has even Ising multiplicity. At any frame coordinate $i$, the critical dimension $a_i$ of all support sectors containing $i$ is even; the individual Ising trace gives $\dim V_n\equiv3a_i\pmod{24}$, proving evenness while retaining the support-zero term. The already established framed factor of three gives

\[
\boxed{\text{One frame with }h\le7
\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{7}
\]

The argument divides into three exhaustive cases: nonmaximal $D$ is covered directly by the supercode anchor; a maximal $D$ with a multiplicity-one octad is covered by (5); a maximal $D$ without one is covered by (6). Thus no monotonicity claim about $h$ under a succession of frame changes is required for (7). This proves the full target when $n$ is even, but does not supply its extra factor of two when $n$ is odd.

At the next value $h=8$, the bound permits $k=2,c=1$. Its Type II restriction is precisely the indecomposable length-sixteen case posed in the question.

## Actual local lattice model

The following calculation was independently derived by the delegated `local_d16_current` reader and checked here against the primary branching formulas and module classification. Use an orthonormal basis $e_1,\ldots,e_8$ and set

\[
j=e_1+\cdots+e_8,
\qquad
L=2\mathbb Z^8+\mathbb Zj,
\qquad
\lambda=j/2,
\qquad
K=L+\mathbb Z\lambda=2\mathbb Z^8+\mathbb Z\lambda.
\tag{8}
\]

The paired Ising branching formulas in [Dong–Griess–Höhn, Lemma 3.1 and Corollary 3.3](https://arxiv.org/html/q-alg/9707008) identify

\[
V_{2\mathbb Z}^{+}=L(1/2,0)^{\otimes2},
\qquad
V_{2\mathbb Z}^{-}=L(1/2,1/2)^{\otimes2}.
\]

For integral odd momentum, the two eigenspaces have local labels $(1/2,0)$ and $(0,1/2)$; for half-integral momentum the local label is $(1/16,1/16)$. Taking the eight tensor factors shows, with the usual harmless choice of ordering inside each pair, that

\[
V_L^+
=V_{d(\operatorname{Even}_8)}\oplus
 V_{a_8+d(\operatorname{Even}_8)}
\cong V_{d_{16}^+},
\qquad a_8=(10)^8.
\tag{9}
\]

This is an identification of actual code subalgebras and their frame branching, not just an equality of unrefined characters.

The full-spin multiplicity-one modules of (9) are

\[
V_{\lambda_s+L}^{\pm},
\qquad
\lambda_s=\tfrac12(s_1,\ldots,s_8),
\quad s_i\in\{1,-1\}.
\tag{10}
\]

The two sign vectors $s,-s$ give the same coset, and there are no further identifications of these cosets. Thus there are 128 cosets and two eigenspaces per coset, giving all 256 full-spin modules of the self-dual code. Completeness also follows directly by applying the Abe–Dong classification cited below to $L$: twisted modules have one spin per pair, whereas an untwisted full-spin module requires half-integral momentum in every coordinate, precisely the cosets in (10). Each eigenspace is exactly one full-spin tensor module and has a one-dimensional weight-one ground space.

Coordinate sign changes preserve $L$ and identify the choices of $s$. The two eigenspace choices are also conjugate: the lattice character automorphism $\exp(2\pi i(e_1/2)_0)$ preserves $V_L^+$ and interchanges the two eigenspaces on $V_{\lambda+L}$. Indeed it takes values in $\{1,-1\}$ on $L$ and in $\{i,-i\}$ on $\lambda+L$, so it commutes with the negation lift on the former and anticommutes on the latter. Uniqueness of the order-two simple-current extension consequently gives, for every choice of the local full-support module $M$,

\[
\boxed{U=V_{d_{16}^+}\oplus M\cong V_K^+.}
\tag{11}
\]

The finite quadratic-space section theorem permits choosing an actual global extension with this singular support-sixteen module and the outside vacuum. The outside-vacuum part then contains (11) as an actual conformal subalgebra on the selected sixteen coordinates. Relative parity permits using this reference extension for the original global code. Nothing below replaces the global extension by the isolated local character.

## Current and universal normalization

The lattice $K$ is even, has determinant $2^{12}$, and its roots are exactly $\lambda,-\lambda$, with $\lambda^2=2$. The Heisenberg weight-one space is negated by the involution, while the two root vectors contribute one fixed line. Therefore

\[
\dim U_1=1.
\]

Choose a generator $x$ of this line with $B(x,x)=2$. In the root subalgebra

\[
V_{\mathbb Z\lambda}\cong L_{\mathfrak{sl}_2}(1,0),
\]

an inner automorphism sends $x$ to $H=\lambda(-1)\mathbf1$. It simultaneously conjugates the involution, on this root subalgebra, to

\[
g=\exp(\pi iH_0/2).
\]

The latter fixes the Cartan current and negates the two root vectors. Hence its fixed root subalgebra is the rank-one lattice VOA

\[
V_{\mathbb Z\lambda}^{g}=V_{2\mathbb Z\lambda},
\qquad (2\lambda)^2=8.
\tag{12}
\]

After this conjugation, every ordinary $U$-module restricts to a weak module for the regular lattice VOA in (12). Its momentum lies in

\[
(2\mathbb Z\lambda)^*=\tfrac14\mathbb Z\lambda,
\]

and its $H_0$-charges therefore lie in $\tfrac12\mathbb Z$. Transporting back to $x$ proves that $2x$ acts semisimply with integral charges on every ordinary $U$-module, including every actual local constituent of the global reference extension. Its normalization is

\[
\boxed{B(2x,2x)=8.}
\tag{13}
\]

The use of all local modules is essential: choosing a nonzero abelian current, or checking charges only in $U$ itself, would not justify applying the global integral-current theorem.

## Half-integral charge is forced globally

The normalization (13) cannot be improved in the stated global setting. The condition

\[
D|_I=d_{16}^+=d(\operatorname{Even}_8)+\langle a_8\rangle
\]

ensures that some actual global support restricts to $a_8$. Its local tensor constituents have exactly one Ising spin in every paired coordinate.

Every irreducible $V_K^+$-module has untwisted lattice type or twisted lattice type, by [Abe–Dong, Theorem 7.7](https://arxiv.org/html/math/0210274). Because $2\mathbb Z^8\subset K$, an untwisted module restricts to the corresponding coordinate lattice modules. The formulas used in (9) show that it has zero or two spins in each pair; it cannot supply the one-spin pattern. Thus an actual constituent carrying the $a_8$ pattern has twisted lattice type. The one-spin branching is also directly displayed in Dong–Griess–Höhn, Lemma 3.4.

Restrict its ambient twisted $V_K$-module to the root subalgebra and apply the above inner conjugacy. This gives a $g$-twisted $V_{\mathbb Z\lambda}$-module. The rank-one inner twist shifts an ordinary momentum by $\lambda/4$. More explicitly, [Li, Proposition 2.1 and equation (2.4)](https://arxiv.org/html/1004.0864), with $h=H/4$, gives $\Delta(H/4,z)H=H+\tfrac12z^{-1}\mathbf1$, so the charge shift is $1/2$. The inverse operator $\Delta(-H/4,z)$ and regularity of the rank-one lattice VOA give completeness even for a weak twisted restriction. The two momentum cosets are

\[
\mathbb Z\lambda+\lambda/4,
\qquad
\mathbb Z\lambda+3\lambda/4.
\]

Their Cartan charges are $2\mathbb Z+1/2$ and $2\mathbb Z+3/2$. After conjugacy, the orbifold operator commutes with $H_0$ because the conjugated involution fixes $H$. The selected nonzero twisted eigenspace is therefore $H_0$-stable and still has only odd half-integral charges. Consequently the actual global reference VOA contains an $x_0$-charge

\[
q=(2m+1)/2
\quad\text{for some }m\in\mathbb Z.
\tag{14}
\]

Meanwhile the conjugated local subalgebra (12) contains $e^{\pm2\lambda}$, which have charges $\pm4$. If $ax$ has integral charges on the global VOA, then $4a\in\mathbb Z$ and $a(2m+1)/2\in\mathbb Z$. Writing $a=b/4$ shows that $8\mid b(2m+1)$, hence $8\mid b$ and $a\in2\mathbb Z$. Together with the sufficiency already proved, this establishes the exact local integral-current lattice

\[
\boxed{\{h\in U_1:h_0\text{ has integral charges on the global VOA}\}
=2\mathbb Zx.}
\tag{15}
\]

Every pairing between two such local currents is therefore a multiple of eight. The [intrinsic integral-current theorem](../work/voa-route.md#integral-charge-torus-criterion) gives only

\[
24\mid8\dim V_n,
\]

which recovers $3\mid\dim V_n$ and provides no critical evenness. This is an exact obstruction to the proposed current normalization on one indecomposable length-sixteen component. It does not exclude a pairing with another global current, a construction using several components, or a frame replacement in an enlarged ambient algebra. No such frame replacement has been proved in this review.

## Review status

The component proof, the inequality (6), and the deduction (7) were independently checked from the supported-code result and the actual Hamming-switch inclusion. The local lattice model and charge obstruction were independently derived by `local_d16_current`; the supervising reader checked the lattice index and roots, the complete full-spin module count, the eigenspace conjugacy, the primary untwisted-versus-twisted branching, and the primitive normalization argument. A second saved-file review of the local section passed and supplied the explicit Li reference and eigenspace-commutation clarification above. The primary module classification covers arbitrary positive-definite even lattices, so no rootless-lattice assumption is being imported into its use for $K$.
