# Order-eight orbifold with content-two minus lattice

## Result and scope

Let \(L\) be positive definite even unimodular of rank \(24n\). Let

\[
g=\widehat\nu e^{2\pi i h_0},
\qquad h\in(L^\nu)\otimes\mathbb Q,
\]

have actual order eight and type zero, with \(\nu\) of order eight. Put

\[
K=L^\nu,\qquad N=L\cap\ker(\nu+1),\qquad
F=L^{\nu^2},\qquad Q=L^{\nu^4},
\]

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)}.
\]

Assume \(K\ne0\), the full lattice \(K\) has bilinear pairing content eight, and \(N\) has pairing content two. Then

\[
\boxed{24\mid\dim U_n.}
\tag{1}
\]

Consequently

\[
\boxed{
6\mid\dim W_n,\qquad 12\mid n\dim W_n,\qquad
4\nmid n\ \Longrightarrow\ 12\mid\dim W_n.
}
\tag{2}
\]

The actual shift is retained throughout. In particular the original standard lift may have order sixteen, cancelled by the shift. The hypothesis is on the full fixed lattice \(K\), not a surviving phase kernel. This note does not settle minus lattices of content four or eight, or arbitrary order-eight lattice actions.

The new step is the defect-one case left open in the [square-current theorem](order-eight-square-current.md). The [fixed-lattice calculation](order-eight-fixed-lattice.md#even-charge-at-defect-one) supplies an exact even-charge statement there. The canonical complementary-sector argument then gives the selected trace required for (1).

## Exact fourth-power phase

Write the eigenvalue multiplicities as \(r,t,s,s,u,u,u,u\), with the last four belonging to the primitive eighth roots. Thus

\[
r+t+2s+4u=24n,\qquad
\operatorname{rk}Q=r+t+2s,\qquad
S=L\cap\ker(\nu^2+1).
\]

Full content eight gives \(K=(P,8C)\), with \(P\) integral unimodular. Choose its characteristic vector \(\kappa\) so that \(h=\kappa/16\) exactly. This is possible by absorbing the ambiguity \(K^*=P/8\) into an even change of \(\kappa\). The exact fourth-power character on \(Q\) is

\[
\psi_4(q)=e^{2\pi i B(z,q)},
\qquad z=\kappa/4\in K_{\mathbb R}.
\tag{3}
\]

Thus the \(g^4\)-twisted momentum set is \(Q^*-z\). Equation (3) includes the standard-lift power sign, which is trivial on \(Q\) under the full-content-eight hypothesis; its derivation is in [the phase calculation](order-eight-fixed-lattice.md#exact-square-and-fourth-power-phase). No assumption that \(P\) is even is made.

If \(\det Q=2^c\), the fourth-twist defect is

\[
D_4=2^{2u-c/2}.
\tag{4}
\]

It is a positive integral power of two. If it is even, equation (1) is already the [reviewed square-current theorem](order-eight-square-current.md#result-and-scope). It remains to handle \(D_4=1\).

## Defect-one projection

The structural calculation uses graph glue for \(F\perp S\subset Q\). When \(D_4=1\), its projection to the first discriminant is all of \(A_F[2]\), where \(A_F=F^*/F\). Moreover \(B(F,F)\subset2\mathbb Z\). The inverse image of \(A_F[2]\) in \(F^*\) is consequently \(F/2\), so

\[
\pi_F(Q)=F/2.
\tag{5}
\]

These are the conclusions of the [defect-one discriminant argument](order-eight-fixed-lattice.md#defect-one-boundary). They use the actual primitive complement of \(Q\), whose reduction has only size-four Jordan blocks for \(\nu-1\); they are not inferred from feasible eigenvalue multiplicities alone.

For each \(v\in N\), choose \(q_v\in Q\) with \(\pi_Fq_v=v/2\). Its \(K\)-component vanishes. Since \(z\in K_{\mathbb R}\),

\[
B(q_v,z)=0,\qquad \psi_4(q_v)=1.
\tag{6}
\]

For any \(p\in(Q^*-z)\cap F_{\mathbb R}\), its pairing with the \(S\)-component of \(q_v\) is zero. Hence

\[
\boxed{
B(v,p)=2B(q_v,p)=2B(q_v,p+z)\in2\mathbb Z.
}
\tag{7}
\]

This proves evenness of every \(N\)-charge on every fourth-twist momentum lying in \(F_{\mathbb R}\), including momenta with both \(K\) and \(N\) components. In particular, if \(Q_0=\ker\psi_4\), equations (5)–(6) give \(N\cap2\pi_N(Q_0)=N\).

## Full fourth-twist trace

Fix \(v,w\in N\). All their charges on \(Q^*-z\) are integral, since \(v,w\in Q\) and both are perpendicular to \(z\). Consider

\[
\Theta_{v,w}(\tau)
=\sum_{p\in Q^*-z}B(v,p)B(w,p)q^{B(p,p)/2}.
\]

The momentum set is \(\nu\)-stable because \(z\) is fixed by \(\nu\). The charge product and momentum norm are also invariant under \(\nu\).

A momentum with a nonzero \(S\)-component has a four-element \(\nu\)-orbit: \(\nu^4=1\) on \(Q_{\mathbb R}\), while \(\nu^2=-1\) on \(S_{\mathbb R}\). Its orbit contributes a multiple of four.

Every remaining momentum lies in \(F_{\mathbb R}\). A \(\nu\)-fixed momentum has zero \(N\)-charge. Otherwise its orbit has size two, and both charges are even by (7), so its orbit contributes a multiple of eight. Therefore every coefficient of \(\Theta_{v,w}\) is divisible by four.

The twisted Heisenberg oscillator factor has integer coefficients and is independent of momentum. Current zero modes act by the displayed charges. Consequently, when \(D_4=1\),

\[
\operatorname{Tr}_{V_L(g^4)}
v_0w_0q^{L_0-n}\in4\mathbb Z((q^{1/8})).
\tag{8}
\]

In particular this holds on the full integer-weight part. No division by an eigenspace multiplicity has been used.

## Selected sector

Use the canonical order-eight labels \(X_{ij}\) with quadratic form \(ij/8\), and set

\[
Y_{ab}=X_{2a,b}\oplus X_{2a,b+4},
\qquad a,b\in\mathbb Z/4.
\]

Then

\[
U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30},
\qquad
V_L(g^4)_{\mathbb Z}=Y_{20}\oplus Y_{22}.
\tag{9}
\]

The [reviewed canonical trace decomposition](order-eight-square-current.md#alternating-form-in-the-opposite-sector) gives

\[
\operatorname{Tr}_{Y_{00}}v_0w_0q^{L_0-n}\in4\mathbb Z((q)),
\qquad
\operatorname{Tr}_{Y_{10}\oplus Y_{30}}v_0w_0q^{L_0-n}\in4\mathbb Z((q)),
\]

\[
\operatorname{Tr}_{Y_{22}}v_0w_0q^{L_0-n}\in4\mathbb Z((q)).
\tag{10}
\]

For clarity, the last assertion follows from the actual holomorphic extension \(\Omega=V_L^{\operatorname{orb}(g^4)}\). Its automorphism \(a|_{X_{ij}}=\zeta_8^j\) negates \(N\)-currents and has \(a^2=-1\) on \(Y_{22}\). On each simultaneous current-charge space, the nondegenerate form \(\langle x,ay\rangle\) is alternating. Its even dimension, followed by pairing opposite charges, gives the factor four. This applies to the complementary sector itself, not just to its union with \(Y_{20}\).

Subtracting the \(Y_{22}\) trace in (10) from the integer part of (8) proves the same divisibility on the selected \(Y_{20}\). Thus, in the defect-one case as well as the even-defect case,

\[
\operatorname{Tr}_{U}v_0w_0q^{L_0-n}\in4\mathbb Z((q))
\qquad(v,w\in N).
\tag{11}
\]

The integral charges needed here hold on every selected module because the actual \(g^2\) fixes \(V_N\) pointwise.

## Dimension consequence

Put \(d_U=\dim U_n\) and

\[
S_U=\sum_{m=1}^n\sigma_1(m)\dim U_{n-m}.
\]

The corrected current identity is

\[
\operatorname{Tr}_{U_n}v_0w_0
=B(v,w)\left(\frac{d_U}{12}-2S_U\right).
\]

By (11),

\[
48\mid B(v,w)(d_U-24S_U)
\qquad(v,w\in N).
\]

The pairing ideal of \(N\) is \(2\mathbb Z\). Taking an integral Bézout combination of its pairings gives \(24\mid d_U-24S_U\), hence \(24\mid d_U\), proving (1).

For the final orbifold, write

\[
E=\sum_{i\in\{1,3,5,7\}}\dim(X_{i0})_n,
\qquad d_W=\dim W_n.
\]

The [canonical involution tower](lattice-order-eight-defect.md#exact-intermediate-obstruction) gives

\[
2d_W\equiv d_U+3E\pmod{24}.
\tag{12}
\]

Under full fixed-lattice content eight, the four odd twisted characters agree and \(4D\mid E\), where \(D\) is their common defect factor. Thus \(4\mid E\) for every \(n\). Equations (1), (12) give \(12\mid2d_W\), hence \(6\mid d_W\) for every \(n\).

The actual type-zero arithmetic gives \(D\ge4\) whenever \(4\nmid n\). Then \(16\mid E\), and (1), (12) give \(12\mid d_W\). If \(4\mid n\), the established divisor six already implies \(12\mid n d_W\). This proves (2) for every \(n\).

The actual rank-120 product in the [defect-one example](order-eight-square-current.md#actual-defect-one-boundary) has \(D_4=1\) and satisfies all the hypotheses of this theorem. Its square-orbifold divisibility is therefore included here; the example remains a counterexample only to automatic evenness of \(D_4\).

## Review

The selected-sector trace arguments were independently reviewed in the square-current note. The order_eight_square_current agent freshly reviewed the structural projection and exact phase, then passed this whole proof, including the defect-one orbit count, canonical subtraction, Bézout argument, and all-\(n\) consequence. The supervising arithmetic reviewer independently passed the assembled note. Both reviewers also confirmed the divisor six for every \(n\). The note is stable within its stated content-eight/content-two scope.
