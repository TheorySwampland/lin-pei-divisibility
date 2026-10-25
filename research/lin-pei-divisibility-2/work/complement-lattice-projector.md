# Complement lattice projector

Author derivation, 2026-10-25, continuing from clean `47c991a`. The [entry](../ENTRY.md) and current next step were read in full. The original complementary carrier has an exact linking dual and two finite membership tests using the actual selfdual lattice. Separately, the conformal line supplies an actual finite-grade projector with a normalized Gram denominator and no extra central-charge denominator. These give a sufficient lift of any specified finite projected stress-kernel witness after multiplication by an explicit scalar. They retain the cost to the source: the generic frame bound already loses the source of the accepted divided-descendant witness.

The inputs are [projected lattice duality](stress-projection-glue.md), the [actual conformal row](low-grade-vacuum-lattice.md), and the accepted [weight-eight split](weight-eight-coordinate-glue.md). This note does not construct integral triangular preimages for the actual polynomial secondary witness, and does not discard any unprojected complementary output or divided translation relation.

## The actual complementary detector

Retain the standing branch above three, with \(3\nmid n\), \(V_2=F\omega\), \(\kappa=12n\), \(\nu=n/12\), and

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I=A\cap3U,
\qquad C=L\cap3U.
\]

Put

\[
K=A+C,
\qquad J=K^\#=L+\nu I,
\qquad
\mathcal V=\mathcal W\perp\mathcal Z,
\qquad e=1-\pi.
\tag{1}
\]

Here \(\mathcal W\) is the rational vacuum Virasoro summand. For a fixed conformal grade, define the original complementary carrier

\[
Y=U_{\mathcal Z}/K_{\mathcal Z},
\qquad
U_{\mathcal Z}=U\cap\mathcal Z,
\qquad K_{\mathcal Z}=K\cap\mathcal Z.
\tag{2}
\]

The intersection \(K_{\mathcal Z}\) is retained literally. It is not replaced by \((A\cap\mathcal Z)+(C\cap\mathcal Z)\): the two summands of an element of \(A+C\) can have cancelling vacuum-summand projections.

Finite lattice duality gives

\[
(U\cap\mathcal Z)^\#=eA,
\qquad
(K\cap\mathcal Z)^\#=eJ.
\]

For example, these are the same projection/intersection dual identities used for \(\pi U\), now on the orthogonal summand \(\mathcal Z\). Consequently the exact complementary linking is

\[
\boxed{
Y^\vee=eJ/eA,
\qquad
\langle[y],[ez]\rangle=B(y,z)\pmod S.
}
\tag{3}
\]

No integral projection is assumed. The equality \(B(y,ez)=B(y,z)\) uses \(y\in\mathcal Z\).

Using \(J=L+\nu I\) and selfduality of \(L\), (3) yields the useful finite test

\[
\boxed{
y\in U\cap\mathcal Z:\quad
y\in K
\iff
B(y,L)\subseteq S
\ \text{and}\ B(y,I)\subseteq3S
\iff
y\in L\ \text{and}\ B(y,I)\subseteq3S.
}
\tag{4}
\]

The factor three is exact because \(\nu\) is a unit times \(1/3\). A basis of the actual finite-grade lattices \(L_b\) and \(I_b\) therefore gives a finite matrix test for each complementary output in grade \(b\). If the first condition fails, one actual \(L_b\)-basis pairing detects it; if the first holds and the second fails, one actual \(I_b\)-basis pairing detects the retained ternary defect.

These are tests of the original state quotient. A nonzero class in (2) can still become zero after the supplied translation relations. To test a proposed finite lifted kernel witness, retain its explicit translation terms, subtract them, and apply (4) to the remaining complementary outputs. Formula (4) alone is not a detector on translation coinvariants. The companion [original lift criterion](original-triangular-lift.md) retains those relations and the full connecting class; the present tests apply to its specified state representatives.

## The exact complementary conductor

The annihilator of (2) is the intersection of two actual pairing ideals:

\[
\boxed{
\operatorname{Ann}_S(Y)
=\{d\in S:dB(U_{\mathcal Z},L)\subseteq S\}
\cap
\{d\in S:dB(U_{\mathcal Z},I)\subseteq3S\}.
}
\tag{5}
\]

This follows by applying (4) to every \(dy\). Equivalently, it is the annihilator of the finite module \(eJ/eA\), so it can be computed from a Smith presentation of those actual projected lattices.

There is a useful bound without computing the second ideal. Since \(I\subseteq A\) and \(U=A^\#\), one has \(B(U_{\mathcal Z},I)\subseteq S\). If \(d_L\) generates

\[
\operatorname{Ann}_S\bigl(U_{\mathcal Z}/(L\cap\mathcal Z)\bigr),
\]

then a common multiple of \(d_L\) and \(3\) annihilates \(Y\). In valuation form,

\[
\boxed{
v_\varpi(\operatorname{Ann}Y)
\le\max\{v_\varpi(d_L),v_\varpi(3)\}.
}
\tag{6}
\]

Here the left side means the valuation of a generator of the annihilator ideal. There is no extra sum of the two exponents. The first quotient has dual \(eL/eA\), again by selfduality, so \(d_L\) is an actual finite lattice invariant.

A concrete sufficient condition for \(Y_b=0\) is a full-rank unimodular lattice

\[
M_b\subseteq A_b\cap\mathcal Z_b
\tag{7}
\]

for the restricted invariant pairing. Indeed an element of \(U_b\cap\mathcal Z_b\) pairs integrally with \(M_b\), and hence lies in \(M_b^\#=M_b\subseteq A_b\). Thus it is already zero in (2). If (7) holds in every grade, the original carrier projects isomorphically onto the vacuum projected carrier; the inverse is automatically compatible with the stress operators and every supplied translation distribution. This is a finite Gram criterion in each grade, not an assumption that \(\pi\) preserves the original lattices.

## A projector anchored at the conformal line

Fix a positive grade \(b\ge2\). Choose a rational basis of \(\mathcal W_b\) of the form

\[
w_i=Q_i\omega,
\tag{8}
\]

where each homogeneous operator \(Q_i\) and its invariant adjoint preserve the actual lattices \(A,L,U,C\). Ordinary negative Virasoro words and supplied negative-coordinate distributions provide such operators whenever the stated expression is integral. In particular a basis always exists: in an ordinary vacuum PBW word, replace its rightmost \(L_{-m}\mathbf1\) by \(T^{[m-2]}\omega\). The resulting \(Q_i\) uses ordinary negative modes and a supplied divided translation.

Define the normalized Gram matrix

\[
H_b=\left(\frac{B(w_i,w_j)}\kappa\right)_{i,j}.
\tag{9}
\]

This matrix is integral. Indeed \(Q_i^\dagger w_j\in A_2=S\omega\), and its coefficient of \(\omega\) is exactly the displayed normalized pairing. It is nonsingular over \(F\), by the nondegeneracy of the vacuum Virasoro summand.

Every \(Q_j^\dagger\) maps \(V_b\) into \(V_2=F\omega\). Moreover

\[
Q_j^\dagger w_k=(H_b)_{jk}\omega,
\qquad
Q_j^\dagger(\mathcal Z_b)=0.
\]

The second assertion follows by pairing its output with \(\omega\). Therefore

\[
\boxed{
\pi_b=\sum_{i,j}Q_i(H_b^{-1})_{ij}Q_j^\dagger.
}
\tag{10}
\]

The formula uses the actual conformal line as its return channel. It contains no additional \(1/\kappa\) operator: the normalization has already occurred in (9), through the actual return to \(A_2\).

Let \(d_b\in S\) satisfy \(d_bH_b^{-1}\in\operatorname{Mat}(S)\). Then (10) proves

\[
\boxed{
d_b\pi_b(A_b)\subseteq A_b,\quad
d_b\pi_b(L_b)\subseteq L_b,\quad
d_b\pi_b(U_b)\subseteq U_b,\quad
d_b\pi_b(C_b)\subseteq C_b.
}
\tag{11}
\]

The least scalar denominator for this chosen frame is the largest Smith elementary divisor of \(H_b\); its determinant is a possibly larger explicit bound. This does not assert that the frame denominator is the least possible conductor of the actual projection. Extra actual lattice relations can improve (11).

## A finite witness lifts after the retained scalar

Let \(\mathcal S\) be a finite set of grades containing every state used in a specified projected stress-kernel witness, including all its input states, its current outputs, and every state in its finite divided-translation witnesses. Choose a common multiple \(d\) of the frame denominators \(d_b\), \(b\in\mathcal S\). In those grades, (11) gives a well-defined map

\[
\boxed{
s_d:\bigoplus_{b\in\mathcal S}\pi U_b/\pi K_b
\longrightarrow\bigoplus_{b\in\mathcal S}U_b/K_b,
\qquad [x]\longmapsto[dx],
\qquad \pi s_d=d\,\operatorname{id}.
}
\tag{12}
\]

Indeed, if \(x=\pi u\), then \(dx\in U\); changing \(x\) by \(\pi k\), \(k\in K\), changes \(dx\) by an element of \(K\). The same scalar \(d\) must be used throughout the finite witness. A degree-dependent collection of scalars would not commute with the operators connecting its grades.

All stress modes and supplied translation distributions preserve the rational orthogonal decomposition. Thus their complete finite relations commute with (12). Replacing every projected input and translation witness by its pure vacuum-summand vector multiplied by \(d\) gives actual original inputs and an original kernel witness, with no complementary output left over. Every relation term remains; in particular no division by a translation coefficient is needed.

This construction starts with a projected kernel witness whose inputs already lie in \(\pi U\). A polynomial secondary triple alone is not such data: its required integral triangular preimages remain a separate issue.

If the projected source is \(\alpha\in F/S\), the lifted source is exactly \(d\alpha\). In particular, when \(\alpha\) has exact annihilator \(\varpi^sS\),

\[
\boxed{d\alpha\ne0\iff v_\varpi(d)<s.}
\tag{13}
\]

Consequently a unit frame denominator throughout the witness gives an unscaled actual lift. A nonunit denominator must be compared with the source order; it cannot be suppressed from the construction. If integral projectors of the form (10) exist in every grade, pure inclusion gives an actual Virasoro-equivariant splitting of the entire carrier, compatible with all divided translations.

## The generic weight-eight cost

The accepted weight-eight coordinate basis is an allowed anchor frame. Its first six rows are ordinary PBW states, and its final row satisfies

\[
w_4=\frac{L_{-2}^4\mathbf1}{24}
=\frac14L_{-2}^{[3]}\omega.
\tag{14}
\]

The negative \(L_{-2}\) flow supplies \(L_{-2}^{[3]}\) as an actual distribution, so the factor \(1/4\) is harmless. The accepted normalized Gram split is

\[
H_8\cong H_8^0\perp\bigl((40n+1)u_8\bigr),
\qquad H_8^0\text{ unimodular},\quad u_8\in S^\times.
\tag{15}
\]

Thus the exact scalar denominator of this frame is \(40n+1\), up to a unit. Write \(t=v_\varpi(40n+1)\). A common frame bound taken over all grades through any \(N\ge8\) necessarily has valuation at least \(t\).

On the accepted [resonant witness](actual-divided-kernel-witness.md) branch, its source order is \(\varpi^s\) with \(s\le r\le t\). Hence this generic common denominator kills that source by (13). The projector is an actual lifting construction, but this choice of conductor does not produce a nonzero-source original witness from it.

This conclusion limits the specified frame-clearing procedure. It does not prove that the actual projection has conductor \(40n+1\), that every original lift must be scaled by that factor, or that a state-specific complementary repair is impossible. The latter still has to satisfy the exact original tests (4), with all translation terms retained.
