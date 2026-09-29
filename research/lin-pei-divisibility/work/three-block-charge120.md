# Three charge-sixteen blocks at charge 120

The full [entry](../ENTRY.md), [problem](../input/problem.md), [mixed module model](mixed-block-filtration.md), and [balanced quotient comparison](unrestricted-pair-count.md) were read. The Markdown style skill is applied. This note extends that comparison to a different charge and proves a general bound for a fixed ground pattern with no outside-perpendicular singular label. Independent whole-proof and saved-artifact reviews passed.

## Result

Let \(U_8=V_{\sqrt2E_8}^{+}\) and \(U_{16}=V_{\sqrt2D_{16}^{+}}^{+}\). Every actual holomorphic simple-current extension \(V\) of

\[
U_8^{\otimes9}\otimes U_{16}^{\otimes3}
\]

satisfies

\[
\boxed{12\mid\dim V_5.}
\tag{1}
\]

There is no restriction on currents or supported intersections. Together with the [small-block charge-72 theorem](small-block-charge-seventy-two.md), the balanced charge-72 theorem, and the earlier filtration and even-charge results, this proves Lin–Pei for every mixed extension with at most three \(U_{16}\) blocks. It does not cover every mixed extension or every framed VOA.

## Fourier input

Use the actual quadratic module spaces \(A_8,A_{16}\), of dimensions ten and eighteen, and a maximal totally singular extension space

\[
L\subset A_8^M\perp A_{16}^N,\qquad
M+2N=3n,\qquad \dim L=15n-N.
\]

Write \(\delta\) for the vacuum indicator, \(B_8,B_{16}\) for the nonsingular half-weight types, and \(Q_8=(-1)^{q_8}\). The normalized Fourier transforms are

\[
\mathcal S_8\delta=\frac1{32},\qquad
\mathcal S_8\mathbf1_{B_8}=\frac{H_8}{2},
\qquad H_8=32\delta-Q_8,
\]

\[
\mathcal S_{16}\delta=\frac1{512},\qquad
\mathcal S_{16}\mathbf1=\ 512\delta,\qquad
\mathcal S_{16}\mathbf1_{B_{16}}=\frac h{16},
\tag{2}
\]

where \(h\) has actual orbit values \((15,15,8,3,0,-1,0,0)\). It is supported on \(E=P^\perp\) and invariant under the distinguished singular plane \(P\). These are the [reviewed actual Fourier identities](module-orbit-fourier.md) and [dual-count function](balanced-dual-count.md).

Use the integral Boolean filtration \(\mathcal F\): the coefficient of each degree-\(d\) multilinear monomial is divisible by \(2^{\lceil d/2\rceil}\). Products and binary-linear substitutions preserve it. Summation over a linear space of dimension \(m\) gives a multiple of \(2^{\lceil m/2\rceil}\).

Both \(H_8\) and \(2h|_E\) belong to this filtration. For \(32\delta\), every multilinear coefficient has valuation five, and its degree is at most ten. Every quadratic sign belongs to \(\mathcal F\), so \(H_8\) does too. The complete finite-difference certificate for \(2h\) is in the [unrestricted-pair theorem](unrestricted-pair-count.md). Thus no separate expansion into further vacuum restrictions is needed when using \(H_8\).

## A general vacuum-and-half-weight pattern bound

Fix a critical ground pattern with \(b\) coordinates of type \(B_{16}\), \(c=2n-b\) coordinates of type \(B_8\), and every other coordinate vacuum. In particular there is no \(S_{16}\) coordinate. Assume this type assignment is feasible, and let \(C\) count its vectors in \(L\). Then

\[
\boxed{
2^{\max(0,\lceil(n+N-2b)/2\rceil)}\mid C.
}
\tag{3}
\]

This is positionwise; it does not require summing over choices of the active coordinates.

To prove it, apply Poisson summation on \(L=L^\perp\) using (2). The vacuum and half-weight transforms give the exact identity

\[
2^{7n-N-b}C
=\sum_{v\in L}\prod_{j\in I_{16}}h(v_j)
                    \prod_{i\in I_8}H_8(v_i),
\tag{4}
\]

where \(|I_{16}|=b\), \(|I_8|=c\). Indeed the Fourier denominator exponent is

\[
5(M-c)+c+9(N-b)+4b=7n-N-b.
\]

Only vectors whose \(b\) indicated charge-sixteen coordinates lie in \(E\) contribute to (4). This linear subspace has dimension at least \(15n-N-2b\). After multiplication by \(2^b\), its summand belongs to \(\mathcal F\). Hence its sum has valuation at least

\[
\left\lceil\frac{15n-N-2b}{2}\right\rceil-b.
\]

Subtracting the exponent in (4) gives \(\lceil(n+N-2b)/2\rceil\), proving (3), with integrality handling a negative bound. All spaces and predicates in this argument are those of actual module labels.

## The charge-120 ground reduction

Now take \((n,M,N)=(5,9,3)\), so \(\dim L=72\). As in the [ground-count theorem](maximal-singular-parity.md), let \(C_{abc}\) count critical ground labels with \(a\) coordinates of type \(S_{16}\), \(b\) of type \(B_{16}\), and \(c\) of type \(B_8\), all other coordinates vacuum. Then

\[
2a+b+c=10,\qquad a+b\le3,\qquad c\le9,
\qquad
\dim V_5\equiv\sum C_{abc}\pmod4.
\tag{5}
\]

Each specified position pattern is even: its Boolean indicator degree is at most \(14n-2=68<72\), by the reviewed total-singularity reduction. The [conformal ground trace](ground-trace-cancellation.md) gives

\[
\sum (b+2a)C_{abc}\equiv0\pmod4.
\tag{6}
\]

Because all \(C_{abc}\) are even, the terms with even \(b\) vanish in (6), while each term with odd \(b\) is congruent to its unweighted count. Thus the total contribution of all odd-\(b\) patterns vanishes modulo four.

The [quadratic pattern theorem](quadratic-ground-count.md) kills every \(b=0\) pattern modulo four because \(N\ne n\). The only remaining even-\(b\) families are \(C_{028}\) and \(C_{126}\). Formula (3) with \(b=2\) gives exponent two for every \(C_{028}\) position pattern. Consequently

\[
\boxed{\dim V_5\equiv C_{126}\pmod4.}
\tag{7}
\]

This reduction is valid for every actual extension, including the comparison extension below.

## An unrestricted marginal

Fix the six \(B_8\) positions and the two \(B_{16}\) positions in a \(C_{126}\) pattern. Keep the other three \(U_8\) coordinates vacuum, but allow the third \(U_{16}\) coordinate to be unrestricted. Let \(D\) count these labels in \(L\). Total singularity forces the unrestricted coordinate to be singular, because the other eight half-weight labels have even total quadratic value.

Poisson summation now gives

\[
2^{20}D
=\sum_{v\in L}\delta(v_{16,k})h(v_{16,j})h(v_{16,\ell})
                 \prod_{i\in I_8}H_8(v_i).
\tag{8}
\]

The prefactor is \(32^{-3}2^{-6}16^{-2}512=2^{-20}\). Its support imposes one charge-sixteen vacuum and two \(E\) conditions, of total codimension at most \(18+2+2=22\). Its dimension is therefore at least fifty. Multiplying the summand by four puts it in \(\mathcal F\), so the right side of (8) is divisible by \(2^{25-2}\). Therefore

\[
\boxed{8\mid D.}
\tag{9}
\]

Write \(R\) for the same count with the previously unrestricted coordinate required to lie in \(E\) and be singular. The complementary singular orbit is precisely \(S_{16}\), so \(D=C+R\), where \(C\) is the chosen \(C_{126}\) position count. Summing over every choice of positions, and denoting the corresponding total by \(R(L)\), gives

\[
C_{126}(L)\equiv-R(L)\pmod4,\qquad
\boxed{\dim V(L)_5\equiv-R(L)\pmod4.}
\tag{10}
\]

The count \(R\) includes the vacuum and all singular labels in \(E\) in its free coordinate. It is not a critical-ground count; that distinction is retained in (10).

## Exact actual-extension comparison

The predicate defining \(R(L)\) is supported on all three \(E_i=P_i^\perp\) and is invariant under every \(P_i\). The \(B_{16}\) predicate has that invariance by the actual orbit table. The third predicate, singularity inside \(E_i\), also does: \(q(x+p)=q(x)\) when \(x\in E_i\) and \(p\in P_i\).

Choose the fixed actual Witt splitting

\[
A_8^9\perp A_{16}^3
=W\perp(P\oplus P^*),\qquad
P=\bigoplus_{i=1}^3P_i,\quad
\dim W=132,\quad \dim P=\dim P^*=6.
\]

For \(t=\dim(L\cap P)\), the image \(\overline S\) of \(L\cap P^\perp\) in \(W\) is totally singular of dimension \(66\): the intersection has dimension \(66+t\) and projection kernel \(L\cap P\). It is therefore maximal. Set

\[
L_0=\overline S\oplus P^*.
\tag{11}
\]

This is a maximal totally singular space of dimension 72 in the same original module group, so it defines an actual strongly rational holomorphic extension. The actual realization and positivity are the same [Lam–Shimakura module input](https://arxiv.org/html/1010.5303) and [EMS Theorem 4.2](https://arxiv.org/html/1507.08142) already audited in the [balanced comparison](unrestricted-pair-count.md#quotient-comparison). Each \(P_i^*\) is a local transverse singular plane. The [transverse-plane theorem](transverse-plane.md) gives \(12\mid\dim V(L_0)_5\).

Each element of \(\overline S\) has exactly \(2^t\) preimages in \(L\cap P^\perp\), and the \(R\) predicate is identical on all of them. Also \(L_0\cap P^\perp=\overline S\). Thus

\[
R(L)=2^t R(L_0).
\tag{12}
\]

Apply the universal reduction (10) to both actual extensions. Equations (11)–(12) yield

\[
\dim V(L)_5\equiv2^t\dim V(L_0)_5\equiv0\pmod4.
\]

The established framed divisor three proves (1). No full-character equality or automorphism realizing an arbitrary module isometry is used.

## At most three charge-sixteen blocks

The resulting complete coverage for \(N\le3\) follows as a finite scope check:

* \(N=0\) is the established pure-\(U_8\) theorem.
* Even \(n\) is covered for every \(N\) by unrestricted mixed six-divisibility.
* At \(n=1\), the charge-24 theorem applies.
* At \(n=3\), \(N=1,2\) are the small-block theorem and \(N=3\) is the balanced theorem.
* At \(n=5\), \(N\le2\) is the earlier filtration range and \(N=3\) is (1).
* Odd \(n\ge7\), \(N\le3\) has \(N\le n-3\) and is in the earlier filtration range.

Only feasible nonnegative block counts are included. This is the full Lin–Pei divisor; a uniform stronger divisor twelve at every even charge is not asserted.

## Check and review

The [exact check](three_block_charge120_check.py) verifies the local Fourier and Boolean-filtration inputs, the general exponent identity, the complete critical pattern and residue reduction, both new Fourier prefactors, and the actual invariant predicate used by the comparison. Run

    uv run research/lin-pei-divisibility/work/three_block_charge120_check.py

The independent framed_arithmetic reviewer rederived the general Fourier scalar and valuation, then passed the saved proof using the simplified \(H_8\in\mathcal F\) argument. The review checked every ground family and residue reduction, the unrestricted singular partition, all quotient dimensions, actual extension existence, and the full \(N\le3\) coverage list. It inspected and ran the complete check: all five assertions passed, including the 14,336 Fourier orbit combinations and all 262,144 local predicate checks. No correction was required. The arbitrary-extension argument is (4)–(12); finite checks do not extrapolate from sampled extensions.
