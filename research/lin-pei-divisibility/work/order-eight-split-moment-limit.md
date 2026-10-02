# Limit of the full quadratic moment condition

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown skill is applied. This note gives a positive weighted shell satisfying every ordinary quadratic critical seed identity, together with the local split-complement and numerical type conditions, while its formal seed constant is \(24\pmod{48}\). It isolates a limitation of those constraints; it does not construct an orbifold counterexample.

## Local carrier

Write \(B_m=A_2^m\), with the usual root norm two, and take the positive definite even lattice

\[
D=A_8^2\perp(B_2\perp B_2)^2\perp(B_4\perp B_4).
\tag{1}
\]

It has rank \(48\) and determinant \(3^{20}\). Thus \(D\otimes\mathbb Z_2\) is even unimodular, while \(D\) is not globally unimodular.

On each \(A_8=\{x\in\mathbb Z^9:\sum_i x_i=0\}\), let \(\nu\) cycle the first eight coordinates and fix the ninth. On each pair \(B_m\perp B_m\), use \(J_m\perp J_m\), where

\[
J_m(x_1,\ldots,x_m)=(-x_m,x_1,\ldots,x_{m-1}).
\]

Then \(\nu\) has order eight and multiplicities

\[
(r,t,s,u)=(2,2,10,6).
\tag{2}
\]

The fixed and minus-one lattices have Gram matrices \(72I_2\) and \(8I_2\), respectively. Both therefore have two-adic pairing content eight; the fixed lattice has global content seventy-two.

Put \(Q=D^{\nu^4}\). In each \(A_8\), its fourth-fixed Gram matrix is \(2I_4+4\mathbf1\mathbf1^t\), of determinant \(144\). The two \(B_2\)-pairs are also fixed, and the \(B_4\)-pair has no fourth-fixed vector. Hence

\[
\det Q=2^8\,3^{12},\qquad
\mathcal D_2=(Q^*\otimes\mathbb Z_2)/(Q\otimes\mathbb Z_2)
\cong\mathbb F_2^8.
\]

Using the [local complement notation](order-eight-complement-glue.md#local-discriminant), this gives

\[
e_2=\dim\mathcal D_2-4r=0,
\qquad D_{4,\mathrm{local}}=2^{2u-\dim\mathcal D_2/2}=256.
\tag{3}
\]

At \(n=2\), the numerical type congruence is also satisfied:

\[
r+4t+6s+11u=136\equiv0\pmod8.
\tag{4}
\]

Equations (3)–(4) are local discriminant and numerical compatibility statements. In particular, the global discriminant of \(Q\) is not an elementary two-group, and no type-zero VOA lift is asserted.

## Positive weighted shell

The norm-four shell of \(A_8\) consists of vectors with two coordinates \(+1\), two coordinates \(-1\), and five zero coordinates. Its size is \(\binom94\binom42=756\). Permutation invariance makes its moment tensor scalar on the sum-zero space, and its trace gives

\[
\sum_{x\in A_8,\ x^2=4}x\otimes x^\flat=378\,\mathrm{Id}_{A_8}.
\tag{5}
\]

Here \(x^\flat(y)=B(x,y)\). In \(A_2\), choose the oriented triangle of roots

\[
a_0=(1,-1,0),\qquad a_1=(0,1,-1),\qquad a_2=(-1,0,1).
\]

They satisfy \(\sum_i a_i=0\) and \(\sum_i a_i\otimes a_i^\flat=3\,\mathrm{Id}_{A_2}\). Put \(u_i=(a_i,0,\ldots,0)\in B_m\), and define

\[
S_m=\{(J_m^k u_i,J_m^k u_j):
0\le k<2m,\ 0\le i,j<3\}\subset B_m\perp B_m.
\tag{6}
\]

These are \(18m\) distinct norm-four vectors. The set is \(\nu\)-invariant, and negation sends \(k\) to \(k+m\). For each \(k\), its mixed moment tensor vanishes because the triangle sums to zero. Each coordinate position occurs twice as \(k\) varies, so each diagonal block has moment tensor \(18\,\mathrm{Id}_{B_m}\).

Take the two \(A_8\) shells with multiplicity one, and take \(S_2,S_2,S_4\) on the three remaining pairs with multiplicity twenty-one. The resulting positive integer weighted shell \(\mathcal S\) has every vector of norm four, is stable under \(\nu\) and negation, and satisfies

\[
\boxed{
|\mathcal S|_{\mathrm{weighted}}
=2\cdot756+21(36+36+72)=4536\equiv24\pmod{48},
}
\]

\[
\boxed{
\sum_{x\in\mathcal S}w_x\,x\otimes x^\flat
=378\,\mathrm{Id}_{D\otimes\mathbb Q}.
}
\tag{7}
\]

All mixed blocks in (7) vanish. Thus this is the complete tensor identity, including the complement and every cross term, rather than only the regular-coordinate trace identities.

## Critical normalization

Adjoin a formal vacuum and define

\[
\Theta_{\mathrm{form}}=1+4536q^2,
\qquad
C_{\mathrm{form}}=\operatorname{CT}
\bigl(E_2\eta^{-48}\Theta_{\mathrm{form}}\bigr).
\]

Since \(q\frac{d}{dq}\eta^{-48}=-2E_2\eta^{-48}\), its Fourier constant gives \(\operatorname{CT}(E_2\eta^{-48})=0\). Therefore

\[
C_{\mathrm{form}}=4536.
\tag{8}
\]

For every \(\mathbb Q_2\)-endomorphism \(P\) of the carrier, with no commutation or self-adjointness hypothesis, (7) gives

\[
\Theta_{P,\mathrm{form}}
=q^2\sum_{x\in\mathcal S}w_x B(x,Px)
=378\operatorname{Tr}(P)q^2.
\]

Consequently

\[
\boxed{
\operatorname{CT}(\eta^{-48}\Theta_{P,\mathrm{form}})
=378\operatorname{Tr}P
=\frac{\operatorname{Tr}P}{12}C_{\mathrm{form}}.
}
\tag{9}
\]

This is the full family of ordinary quadratic critical seed identities. With the quadratic-state normalization \(\tfrac12B(x,Sx)\), the momentum term receives that factor one-half; adding the usual oscillator term gives the corresponding critical state identity as well, using \(E_2=1-24\sum_{m\ge1}m q^m/(1-q^m)\).

Thus the local lattice, norm, numerical type and complete quadratic critical constraints retained here do not imply \(48\mid C_{\mathrm{form}}\). The weighted shell is not asserted to be a shell of a globally unimodular lattice, and \(\Theta_{\mathrm{form}}\) is not asserted to be an actual theta series or a modular form. No all-grade modularity, twisted-sector identity or VOA realization is supplied. Those additional structures remain available to an argument for the actual problem.

## Review

The author, supervising reviewer, and independent reviewer freshly read the complete saved note and passed its tensor construction, normalization, quadratic-state identity and scope. Two independent exact integer enumerations found support size \(1656\), weighted size \(4536\), norm four, \(\nu\)- and negation-invariance, and the full \(66\)-coordinate tensor in (7), including every mixed entry. The saved [exact check](order_eight_split_moment_check.py) also verifies the eight power traces and resulting multiplicities. It passes with `uv run python research/lin-pei-divisibility/work/order_eight_split_moment_check.py`; two reviewers independently read the complete checker and reran it successfully. The proof above uses the exact algebraic calculation, not finite sampling. Final review status: **PASS**.
