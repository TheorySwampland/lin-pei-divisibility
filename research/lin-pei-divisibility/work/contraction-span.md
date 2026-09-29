# Primary contraction span

Status: the simple weight-seven normalization is impossible whenever \(V_1=0\). More generally, a vacuum-descendant gap gives an exact lower bound on the cusp pole of a fixed-weight multiplier construction. For the actual Moonshine VOA, weight-seven contractions nevertheless span the full permitted two-dimensional complex trace space, and multipliers of cusp pole order two give a complex normalization attaining this bound. The subsequent [arithmetic analysis](contraction-arithmetic.md) proves that integral normalization under the required characteristic-polynomial hypothesis is impossible at both 2 and 3, at every cusp pole order.

This note continues [the reviewed second-moment criterion](intrinsic-second-moment.md) under [the fixed problem](../input/problem.md). Write \(c=24n\), \(f=Z_V\), and

\[
A_a=Z(a[1]a,\tau),\qquad
T_a=\operatorname{Tr}_V o(a)^2q^{L_0-n}
\]

for an ordinary odd-weight Virasoro-primary state \(a\). The desired modular normalization is \(\sum_i C_i A_{a_i}=2nf\). The additional arithmetic hypotheses from the earlier criterion are retained; none is inferred from the complex-span results below.

## A missing-grade obstruction

If \(V_1=0\), every one-point function has

\[
[q^{1-n}]Z(v,\tau)=\operatorname{Tr}_{V_1}o(v)=0.
\]

On the other hand, \([q^{1-n}]\,2n\Delta f=2n\). Consequently

\[
\sum_i b_i A_{a_i}=2n\Delta f
\tag{1}
\]

is impossible, even with arbitrary complex coefficients \(b_i\) and arbitrary states in the left-hand one-point traces. In particular, the simple weight-seven specialization in the preceding note cannot hold for any \(V_1=0\) VOA. The conditional implication in that note remains valid; its normalization hypothesis fails on this class. Every Moonshine tensor power is an actual example of this failure.

## Vacuum contraction and the primary gap

Let \(W\subset V\) be the vacuum Virasoro subalgebra, and suppose

\[
V_s=W_s\qquad(0\leq s<h).
\tag{2}
\]

This is the precise vacuum-descendant gap used below. In the usual primary decomposition, \(h\) is the first nonvacuum primary weight. Let \(\langle\ ,\ \rangle\) denote the invariant form normalized by \(\langle\mathbf1,\mathbf1\rangle=1\).

**Lemma.** For primary states \(a\) of one fixed weight \(k\), the coefficient of \(A_a\) in each grade satisfying (2) is a fixed scalar times \(\langle a,a\rangle\). Its leading coefficient is

\[
[q^{-n}]A_a
=-\kappa_k\langle a,a\rangle,
\qquad
\kappa_k=\frac{((k-1)!)^2}{(2k-1)!}\neq0.
\tag{3}
\]

**Proof.** The square-bracket mode formula gives

\[
a[1]a
=\operatorname{Res}_x\log(1+x)(1+x)^{k-1}Y(a,x)a.
\]

Its vacuum component comes from \(a_{2k-1}a=(-1)^k\langle a,a\rangle\mathbf1\). Differentiating \(\binom{t}{2k-1}\) at \(t=k-1\) yields

\[
[x^{2k-1}]\log(1+x)(1+x)^{k-1}
=(-1)^{k-1}\kappa_k,
\]

which proves (3). For \(k=7\), \(\kappa_7=1/12012\).

To treat the other vacuum grades, pair \(a_j a\) against a vacuum descendant. Move its Virasoro lowering operators across the invariant pairing. Since \(a\) is primary, each step reduces using

\[
L_m(a_j a)=\bigl((m+1)(k-1)-j\bigr)a_{j+m}a,
\qquad m>0.
\tag{4}
\]

The final weight-zero pairing is a scalar multiple of \(\langle a,a\rangle\). Thus every pairing of \(a[1]a\) with a state of \(W\) has this form, with coefficients independent of \(a\).

For \(u,w\in W_s\), skew symmetry followed by invariance expresses \(\langle o(a[1]a)u,w\rangle\) through pairings of \(a[1]a\) with states of \(W\), since \(W\) is closed under its vertex operators. Hence these matrix coefficients are all proportional to \(\langle a,a\rangle\). When \(V_s=W_s\), the restricted pairing is nondegenerate, so the trace is proportional to the same norm. No unitarity or integral pairing is needed. ∎

The square-bracket mode formula is in [Dong–Mason, *Rational Vertex Operator Algebras and the Effective Central Charge*, §3](https://arxiv.org/html/math/0201318). The invariant adjoint formula used in (3) and (4) is recorded in [Mason–Tuite, §4.2](https://arxiv.org/pdf/0912.0117v1). The low-grade proportionality argument is the explicit Ward-identity reduction above, rather than an assumption about a Casimir lying in the vacuum module.

**Proposition.** Fix \(r\geq1\), set \(k=6r+1\), and take finitely many primary states \(a_i\in V_k\). Suppose the multiplier forms have the form

\[
C_i=\frac{P_i(j)}{\Delta^r},\qquad
P_i\in\mathbb C[j],\quad\deg P_i\leq d.
\]

If the vacuum-descendant gap (2) satisfies \(r+d<h\), the normalization \(\sum_i C_iA_{a_i}=2nf\) is impossible.

**Proof.** By the lemma there is a common Laurent polynomial \(U(q)\), beginning with \(-\kappa_kq^{-n}\), such that

\[
A_{a_i}=\langle a_i,a_i\rangle U(q)+O(q^{h-n}).
\]

Multiplying the proposed normalization by \(\Delta^r\) gives

\[
U(q)S(j)+O(q^{h-n-d})=2n\Delta^rf,
\qquad
S(j)=\sum_i\langle a_i,a_i\rangle P_i(j).
\tag{5}
\]

If \(S\neq0\) has degree \(e\), the first term has a nonzero coefficient at \(q^{-n-e}\). Under \(r+d<h\), neither the error nor the right-hand side can cancel this coefficient. Therefore \(S=0\). But then the left-hand side starts strictly after \(q^{r-n}\), while the right-hand side has coefficient \(2n\) at that power. This is again a contradiction. ∎

Every scalar weakly holomorphic multiplier of weight \(-12r\) is of the displayed form, because \(\Delta^rC_i\) is a modular function holomorphic on the upper half-plane. Its cusp pole order is \(r+\deg P_i\). Thus the proposition is a lower bound of \(h\) on the maximum cusp pole of any such fixed-weight normalization.

In particular, the simple normalization \(\sum b_iA_{a_i}=2n\Delta^rf\) requires \(r\geq h\), hence \(k\geq6h+1\). A hypothetical extremal VOA whose first primary weight is \(n+1\) would require \(k\geq6n+7\) for this simple construction. Even before this sharper bound, a gap \(h\geq8\) would exclude a weight-seven primary entirely. These statements do not assume the existence or nonexistence of such extremal VOAs.

The proposition fixes the primary weight. It does not exclude cancellations between different primary weights, or multipliers with larger cusp poles.

## The actual Moonshine contraction space

Now take \(V=V^\natural\), \(n=1\), and \(f=J=j-744\). Its gap is \(h=2\). Let \(P_7\subset V_7\) be the ordinary Virasoro-primary subspace. For \(a\in P_7\), write

\[
N_a=\langle a,a\rangle,\qquad
t_a=\operatorname{Tr}_{V_2}o(a)^2,
\qquad
H(j)=j^2-1464j+142560.
\]

**Theorem.** For every \(a\in P_7\),

\[
\boxed{\frac{A_a}{\Delta}=-\frac{N_a}{12012}H(j)+12t_a.}
\tag{6}
\]

Moreover,

\[
\boxed{\operatorname{span}_{\mathbb C}\{A_a:a\in P_7\}
=\Delta\operatorname{span}_{\mathbb C}\{H(j),1\}.}
\tag{7}
\]

**Proof of (6).** The form \(A_a\) has weight 12, a cusp pole of order at most one, and constant coefficient zero because \(V_1=0\). Consequently

\[
A_a/\Delta=\alpha(j^2-1464j)+\gamma,
\qquad \alpha=-N_a/12012.
\]

The constant 1464 follows from \(\operatorname{CT}(\Delta j^2)=1464\) and \(\operatorname{CT}(\Delta j)=1\). Zhu recursion gives

\[
\frac{T_a}{\Delta}-\frac1{12}E_2\frac{A_a}{\Delta}\in M_2^!.
\]

The first term has constant coefficient \(t_a\), since \(o(a)\mathbf1=0\) and \(V_1=0\). Taking constant coefficients therefore gives \(\operatorname{CT}(E_2A_a/\Delta)=12t_a\). Directly,

\[
\operatorname{CT}\bigl(E_2(j^2-1464j)\bigr)=-142560.
\]

Thus \(\gamma=142560\alpha+12t_a\), proving (6).

For context, [Dong–Mason, *Monstrous Moonshine of higher weight*, Theorem 1](https://arxiv.org/html/math/9803116) identifies the Moonshine one-point space with the linear span of modular forms of nonnegative weight, cusp pole order at most one, and zero constant coefficient. Equation (7) is more specific: it concerns only bracket-one contractions of weight-seven primaries, not arbitrary one-point insertions.

**Proof that both directions occur.** The Virasoro decomposition and the Moonshine character give

\[
\begin{aligned}
\dim P_7
&=[q^7]\left(qJ\prod_{m\geq1}(1-q^m)-(1-q)\right)\\
&=3,898,575,000,125,\\
\dim\mathfrak{so}(V_2)
&=196884\cdot196883/2\\
&=19,381,556,286.
\end{aligned}
\]

The linear map \(P_7\to\mathfrak{so}(V_2)\), \(a\mapsto o(a)|_{V_2}\), therefore has a kernel of dimension greater than \(\dim P_7/2\). The invariant form on \(P_7\) is nondegenerate. For Moonshine this also follows from its unitary Virasoro decomposition and the compatibility of its invariant form with the unitary involution. A totally isotropic subspace of a nondegenerate symmetric space has dimension at most half its dimension. Hence there is \(a_0\) in this kernel with \(N_{a_0}\neq0\). Formula (6) then gives a nonzero multiple of \(\Delta H\).

To produce the second direction, use the rank-two real Heisenberg subspace with orthonormal generators \(x,y\) inside the Leech-lattice construction of Moonshine. Its even-oscillator states belong to \(M(1)^+\subset V_\Lambda^+\subset V^\natural\). The explicit integral oscillator polynomial in [contraction_check.py](contraction_check.py) is a primary \(a_1\) of weight seven satisfying

\[
N_{a_1}=11,377,920,\qquad
\langle v,o(a_1)u\rangle=3840\neq0,
\]

where \(u=x(-1)^2\mathbf1-y(-1)^2\mathbf1\) and \(v=x(-1)y(-1)\mathbf1\).

The calculation checks every positive Virasoro mode \(L_1,\ldots,L_7\), evaluates the invariant norm, and computes the zero-mode matrix independently from normally ordered derivative Heisenberg fields. On the even Fock basis \((y(-1)^2\mathbf1,x(-1)y(-1)\mathbf1,x(-1)^2\mathbf1)\), the Gram matrix is \(\operatorname{diag}(2,1,2)\), and the zero-mode matrix is

\[
\begin{pmatrix}
0&960&0\\
-1920&0&1920\\
0&-960&0
\end{pmatrix}.
\]

Its squared trace is \(-7,372,800\), although only nonvanishing is needed. This even part belongs to Moonshine; the odd-oscillator part of the ambient Fock space is not being included in that claim. The independent pairing calculation gives \(\langle a_1,u_{-4}v\rangle=-3840\), consistent with the positive matrix entry above by skew symmetry.

This state is real and has an even number of Heisenberg oscillators, so the unitary involution of Moonshine fixes it. Odd primary weight then makes \(o(a_1)\) skew-Hermitian. Since it acts nontrivially on \(V_2\), \(t_{a_1}<0\). The relevant source is [Dong–Lin, *Unitary vertex operator algebras*, Definition 2.2, Theorem 4.12, and §4.5/Theorem 4.15](https://arxiv.org/pdf/1308.2361v1): the lattice unitary structure extends to Moonshine and acts on a real Heisenberg monomial by the parity of its oscillator count. Unitarity is used here only for this actual example.

Combining \(A_{a_1}\) with the nonzero \(\Delta H\) direction from \(a_0\) produces a nonzero multiple of \(\Delta\), by (6). This proves (7). ∎

## Complex normalization reaches the pole bound

Set \(\alpha_i=-N_{a_i}/12012\), where \(a_0,a_1\) are as above, and write \(t_1=t_{a_1}\neq0\). Then

\[
A_{a_1}-\frac{\alpha_1}{\alpha_0}A_{a_0}=12t_1\Delta.
\]

Consequently the explicit complex multipliers

\[
C_1=\frac{J}{6t_1\Delta},\qquad
C_0=-\frac{\alpha_1}{\alpha_0}\frac{J}{6t_1\Delta}
\tag{8}
\]

satisfy \(C_0A_{a_0}+C_1A_{a_1}=2J\). They have weight \(-12\), no poles in the upper half-plane, and cusp pole order two. The gap proposition forbids order one, so order two is optimal for this weight-seven complex normalization on Moonshine.

Equivalently, the quotients \(A_a/\Delta\) generate the unit ideal in \(\mathbb C[j]\). Thus a common interior zero or an insufficient complex contraction span is not the obstruction in this actual example. Constant multiples of \(1/\Delta\) fail, while the permitted nonconstant polynomial multipliers remove that failure.

Equation (8) supplies no integrality theorem. Its denominators involve \(t_1\) and a norm ratio, and the kernel argument does not give an arithmetic normalization of \(a_0\). In particular, the displayed integral oscillator coefficients are not asserted to put \(a_1\) in a chosen integral form of the full Moonshine VOA. Clearing denominators would also change the anomaly coefficient. None of these steps proves that the multipliers have integral Fourier coefficients or that the relevant characteristic polynomials satisfy the earlier criterion.

## Remaining arithmetic question

The fixed-weight gap obstruction rules out the simplest normalization in precisely the cases that motivated it. The Moonshine calculation shows that allowing a larger cusp pole can restore the complex normalization, with a sharp bound in that example. The later [denominator theorem](contraction-arithmetic.md) shows that increasing the pole cannot restore the all-weight-seven arithmetic criterion: integral characteristic polynomials on \(V_2\) force a common multiplier denominator divisible by 12. Higher or mixed primary weights, or cancellation that proves evenness without individually integral multipliers, remain outside that obstruction. Vacuum Casimir or complex span arguments alone do not supply the missing arithmetic.

## Verification

Run the exact check from the repository root with

```sh
uv run research/lin-pei-divisibility/work/contraction_check.py
```

The script declares its SymPy dependency. It reconstructs the required Moonshine dimensions from \(E_4^3/\Delta-744\), verifies the explicit Heisenberg primary and its zero-mode matrix, and checks the vacuum coefficient and modular polynomial identities.

An independent focused review checked the Ward reduction and gap theorem, all constants in the Moonshine formula, the nonisotropic-kernel argument, the unitary source, and the pole-two normalization. The reviewer also independently differentiated the oscillator polynomial and verified the matrix and pairing signs. Its source-wording clarification about the linear span of one-point modular forms has been incorporated.
