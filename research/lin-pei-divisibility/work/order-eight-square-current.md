# Current trace in the order-eight square orbifold

## Result and scope

Let \(L\) be positive definite even unimodular of rank \(24n\), and let

\[
g=\widehat\nu e^{2\pi i h_0}
\]

have actual order eight and type zero, with \(\nu\) of order eight and the shift \(h\) fixed by \(\nu\). Put

\[
N=L\cap\ker(\nu+1),\qquad
Q=L^{\nu^4},\qquad
U=V_L^{\operatorname{orb}(g^2)}.
\]

Write \(u\) for the multiplicity of each primitive eighth root of \(\nu\), and \(\det Q=2^c\). The defect factor in the \(g^4\)-twisted character is

\[
D_4=2^{2u-c/2}.
\tag{1}
\]

Assume the pairing content of \(N\) is two. Then

\[
\boxed{D_4\text{ even}\quad\Longrightarrow\quad24\mid\dim U_n.}
\tag{2}
\]

This result is compatible with arbitrary actual shift and lift phases. Its proof keeps the selected \(g^4\) sector distinct from the whole integer-weight twisted space.

Combined with the [order-eight tower criterion](lattice-order-eight-defect.md#exact-intermediate-obstruction), equation (2) proves twelve-divisibility of the final orbifold dimension whenever its total odd grade has dimension divisible by eight. In particular, for full nonzero fixed-lattice content eight, it proves Lin–Pei under the additional assumptions above, with the stronger divisor twelve whenever \(4\nmid n\).

The boundary \(D_4=1\) occurs in an actual full-content-eight, content-two-minus, odd-\(n\) example. The exact remaining current-trace parity is recorded below. The [later content-two theorem](order-eight-even-minus.md) resolves that boundary when the full fixed lattice has content eight, using the [fixed-lattice projection](order-eight-fixed-lattice.md). This note retains the general even-defect statement; higher minus-one content and the defect-one case without that full-fixed-lattice hypothesis remain outside it.

## Canonical sector

Use the canonical order-eight labels \(X_{ij}\), with quadratic form \(ij/8\). The canonical order-four labels for \(g^2\) are

\[
Y_{ab}=X_{2a,b}\oplus X_{2a,b+4},
\qquad a,b\in\mathbb Z/4.
\tag{3}
\]

Thus

\[
U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30},
\qquad Y_{00}=(V_L)^{g^2}.
\]

The modules \(Y_{10}\) and \(Y_{30}\) are the entire integer-weight subspaces of \(V_L(g^2)\) and \(V_L(g^6)\), respectively. By contrast,

\[
V_L(g^4)_{\mathbb Z}=Y_{20}\oplus Y_{22},
\qquad
Y_{20}=X_{40}\oplus X_{44},\quad
Y_{22}=X_{42}\oplus X_{46}.
\tag{4}
\]

The \(g^2\)-phase on \(Y_{20}\) is positive and on \(Y_{22}\) is negative. Only \(Y_{20}\) is part of \(U\).

Every even power of \(g\) fixes \(V_N\) pointwise. Its shift is perpendicular to \(N\), while the restriction of the lift to \(V_N\) is a lift of inversion whose square is the identity. In particular \(V_N\subset Y_{00}\), and the lattice-VOA regularity argument used in the [integral-current criterion](trace-review.md#integral-current-extension) gives integral semisimple \(N\)-charges on all modules considered below.

To avoid confusion with the shift \(h\), denote a pair of \(N\)-currents by \(v,w\in N\). Their product \(v_0w_0\) preserves each \(Y_{ab}\). The order-eight action negates both currents, so it preserves their charge product.

## Untwisted invariant trace

Assume for this section only that every pairing on \(N\) is even. Then

\[
\operatorname{Tr}_{Y_{00}}v_0w_0q^{L_0-n}
\in4\mathbb Z((q)).
\tag{5}
\]

Decompose the lattice VOA by the \(\nu^2\)-orbits \(\mathcal O\) of momentum vectors. Each orbit block is stable under \(g^2\), including its actual lift and shift phases. Its invariant subspace has an integer graded dimension. The action of \(g\) identifies the invariant blocks for \(\mathcal O\) and \(\nu\mathcal O\), since it commutes with \(g^2\). The invariant bilinear form pairs the blocks for \(\mathcal O\) and \(-\mathcal O\) perfectly, including after projection to \(g^2\)-invariants. Thus those projected graded dimensions are equal as well.

If the \(N\)-component of a momentum \(\lambda\) is nonzero and \(\lambda\notin N\), the four blocks

\[
\mathcal O,\quad\nu\mathcal O,\quad
-\mathcal O,\quad-\nu\mathcal O
\]

are distinct. Equality of the first two would make an odd power of \(\nu\) fix \(\lambda\), forcing its \(N\)-component to vanish. Equality with its negative under an even power is similarly impossible. Equality \(\nu^{2a+1}\lambda=-\lambda\) forces \(\lambda\in N\), because an odd power sends an eighth root of unity to \(-1\) only when that root was already \(-1\).

The current charge product is constant on the four blocks, so their combined contribution is divisible by four. For a pure \(N\)-momentum, both charges are even and their product is itself divisible by four. A zero \(N\)-component contributes zero. This proves (5).

This argument does not assume that a chosen lift of global lattice negation commutes with \(g^2\). It uses the invariant bilinear pairing on the actual projected spaces, and so retains oscillator and shift phases.

## Primitive square-twist pair

The combined contribution of the two primitive \(g^2\)-twisted sectors always satisfies

\[
\operatorname{Tr}_{Y_{10}\oplus Y_{30}}
v_0w_0q^{L_0-n}\in4\mathbb Z((q)).
\tag{6}
\]

Within each entire integer-weight space \(Y_{10}\) or \(Y_{30}\), the canonical action of \(g\) pairs simultaneous integer charges \((a,b)\) with \((-a,-b)\). Their equal dimensions make the trace even; a zero charge product contributes nothing. Contragredience identifies \(Y_{30}\) with \(Y_{10}'\), and \(v_0w_0\) has the same trace on these two spaces because both individual current zero modes are skew adjoint. Their sum is therefore divisible by four.

No lower bound on the \(g^2\)-twisted defect is used here. Keeping the complete integer parts \(Y_{10}\) and \(Y_{30}\), rather than a single \(X\)-summand, is essential.

## Alternating form in the opposite sector

The complementary sector in (4) satisfies

\[
\boxed{
\operatorname{Tr}_{Y_{22}}v_0w_0q^{L_0-n}
\in4\mathbb Z((q)).
}
\tag{7}
\]

Form the actual holomorphic involution orbifold

\[
\Omega=V_L^{\operatorname{orb}(g^4)}
=\bigoplus_{\substack{i=0,4\\j\ {\rm even}}}X_{ij}.
\]

Its grading character

\[
a|_{X_{ij}}=\zeta_8^j
\]

is an actual order-four automorphism of \(\Omega\). It negates \(N\)-currents, which lie in \(X_{04}\), and satisfies \(a^2=-1\) on \(Y_{22}=X_{42}\oplus X_{46}\). The symmetric invariant form of \(\Omega\) restricts nondegenerately to \(Y_{22}\), since these two summands are contragredient.

Fix a grade and a simultaneous charge space \(V_{p,q}\subset Y_{22}\) for \(v_0,w_0\). The automorphism \(a\) maps it onto \(V_{-p,-q}\). Define

\[
\omega(x,y)=\langle x,ay\rangle
\qquad(x,y\in V_{p,q}).
\]

This form is nondegenerate. Since \(a\) is an isometry and \(a^{-1}=-a\) on \(Y_{22}\),

\[
\omega(y,x)=\langle x,a^{-1}y\rangle
=-\omega(x,y).
\]

Thus each such charge space has even dimension. Pairing the spaces with charges \((p,q)\) and \((-p,-q)\) contributes a multiple of four to the trace when their product is nonzero; the zero product contributes nothing. This proves (7).

The order-four action on the opposite sector is the source of the extra factor. There is no corresponding alternating-form assertion on \(Y_{20}\), where \(a^2=1\).

## Full fourth-twist trace

The full \(g^4\)-twisted current trace at every integer grade is divisible by \(2D_4\):

\[
\operatorname{Tr}_{V_L(g^4)_{\mathbb Z}}
v_0w_0q^{L_0-n}\in2D_4\mathbb Z((q)).
\tag{8}
\]

Indeed the \(g^4\)-twisted lattice construction has a uniform defect factor \(D_4\) for each momentum in its shifted \(Q^*\)-coset, with an oscillator multiplicity independent of that momentum. Refining its theta series by \(N\)-charge preserves this factor. All these charges are integral because \(g^4\) fixes \(V_N\).

The canonical action of \(g\) preserves grade and sends both charges to their negatives. Equal dimensions of opposite charge spaces remain equal after dividing their common multiplicities by \(D_4\). Each pair with nonzero charge product consequently contributes a multiple of \(2D_4\), proving (8).

For normalization, let \(s\) be the multiplicity of each of \(i\) and \(-i\), and write \(\det L^{\nu^2}=2^b\). The analogous defect factors are

\[
D_2=D_6=2^{s+u-b/2},\qquad
D_4=2^{2u-c/2}.
\tag{9}
\]

The shifts change the momentum cosets, not these factors. The \(g^4\) formula is the ordinary involution defect: the moving space has dimension \(4u\) and the fixed determinant is \(2^c\).

Subtracting (7) from (8), using the exact decomposition (4), proves

\[
D_4\text{ even}
\quad\Longrightarrow\quad
\operatorname{Tr}_{Y_{20}}v_0w_0q^{L_0-n}
\in4\mathbb Z((q)).
\tag{10}
\]

This is a subtraction of two controlled canonical spaces. It does not divide an unprojected trace by two without controlling the inserted trace.

## Current criterion and the remaining parity

Under the content-two hypothesis on \(N\), equations (5), (6), and (10) give a trace divisible by four on \(U\) when \(D_4\) is even. The corrected current identity is

\[
\operatorname{Tr}_{U_n}v_0w_0
=B(v,w)\left(\frac{d_U}{12}-2S_U\right),
\quad
d_U=\dim U_n,\quad
S_U=\sum_{m=1}^n\sigma_1(m)\dim U_{n-m}.
\tag{11}
\]

Thus \(48\mid B(v,w)(d_U-24S_U)\) for every current pair. The pairing ideal is \(2\mathbb Z\), so Bézout's identity yields \(24\mid d_U\). This proves (2).

There is also an exact description of the unsolved defect-one case. Content two supplies a pair \(v,w\in N\) with \(B(v,w)=2m\), \(m\) odd; it need not supply a pairing exactly equal to two. The ordinary integral-current criterion already gives \(12\mid d_U\). Equation (11) then implies

\[
\frac{d_U}{12}
\equiv\frac12\operatorname{Tr}_{U_n}v_0w_0\pmod2.
\]

Using (5)–(7), this becomes the exact equivalence

\[
\boxed{
24\mid d_U
\Longleftrightarrow
\operatorname{Tr}_{(Y_{20})_n}v_0w_0\in4\mathbb Z
\Longleftrightarrow
\operatorname{Tr}_{(V_L(g^4)_{\mathbb Z})_n}v_0w_0\in4\mathbb Z.
}
\tag{12}
\]

All three traces in this comparison are even, so the divisions by two are ordinary integer divisions. The last trace is automatically in \(2D_4\mathbb Z\), but (8) alone does not settle (12) when \(D_4=1\).

## Actual defect-one boundary

Use the [reviewed Leech action](lattice-order-four-shift.md#actual-example-without-an-odd-minus-one-pairing) \(\nu_0\), with multiplicities \((r,t,s)=(0,8,8)\), minus-one lattice \(\sqrt2E_8\), and an order-four type-zero standard lift. Let \(J\) be the coordinate fourvolution of \(E_8\) used in the [order-eight sharp example](lattice-order-eight-defect.md#actual-sharp-example). Take

\[
L=E_8^8\perp\mathrm{Leech}\perp E_8^4,
\qquad
\nu=(\text{eight-cycle})\perp\nu_0\perp J^{\oplus4}.
\tag{13}
\]

The standard product lift has actual order eight. Here

\[
\begin{gathered}
\operatorname{rank}L=120,\quad n=5,\quad
(r,t,s,u)=(8,16,32,8),\\
K=L^\nu=\sqrt8E_8,\qquad
N=\sqrt8E_8\perp\sqrt2E_8,\qquad
\rho_g=\frac{43}{8}.
\end{gathered}
\tag{14}
\]

Thus \(K\) has full pairing content eight, \(N\) has content two, and the lift has type zero. Yet

\[
Q=L^{\nu^4}
=(\sqrt2E_8)^4\perp\mathrm{Leech}\perp E_8^4,
\qquad
\det Q=2^{32}.
\]

Its moving rank is \(32=4u\), so \(D_4=2^{16-16}=1\). This is an actual example under the arithmetic hypotheses, not merely a feasible multiplicity tuple. It disproves an automatic even-defect assertion. It makes no assertion of failure of orbifold divisibility.

## Review

The order_eight_square_current agent independently passed the projected untwisted orbit argument, primitive square-twist pairing, alternating form on \(Y_{22}\), and charge-refined defect factor in the full \(g^4\) trace. Its final whole-note audit passed the canonical projections, Bézout step, exact equivalence (12), and the rank-120 example (13)–(14). It also independently found a larger actual product example with \(D_4=1\). The assembled note is stable within its stated conditional scope.
