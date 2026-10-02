# The symmetric primary product in the extremal charge-48 case

Status: conditional on an actual VOA in the fixed class with \(c=48\), \(V_1=0\), and \(V_2=\mathbb C\omega\). The symmetric OPE map from two weight-three primaries onto weight-four primaries is surjective, and its adjoint composition is an explicit scaled projection. A crossing identity determines the nonsymmetric part of its Gram tensor. These are necessary algebraic constraints, not a VOA construction or a divisibility theorem. Independent whole-note review passed.

Use the normalized invariant complex bilinear form \(B\), and put

\[
P=P_3,\qquad D=\dim P=42987519,\qquad
K=-\frac{104725}{4},\qquad g=\frac{75}{2096}.
\tag{1}
\]

All primary spaces and modes without square brackets are ordinary. The [reviewed primary moment](extremal-primary-moment.md) and [associativity calculation](extremal-primary-associativity.md) supply

\[
\begin{gathered}
V_3=\mathbb Ce\mathbin\perp P,\quad e=L(-3)\mathbf1,\quad B(e,e)=96,\\
\psi(a,b)=a_2b+\frac{B(a,b)}{16}e,\qquad
\operatorname{Tr}_P\psi_a\psi_b=K B(a,b),\\
S(a,b)=\Pi_{P_4}(a_1b),\qquad
F(a,b)=\Pi_{P_5}(a_0b).
\end{gathered}
\tag{2}
\]

The form \(B(\psi(a,b),c)\) is alternating, \(S\) is symmetric, and \(F\) is alternating. No Lie identity or positive real form is assumed.

## The weight-four trace

For \(p\in P_4\), write \(R_p=o(p)|_P=p_3|_P\). Primary adjointness makes \(R_p\) symmetric for \(B\). Moreover,

\[
o(p)e=[p_3,L(-3)]\mathbf1=9p_0\mathbf1=0.
\]

Thus \(o(p)\) preserves \(P\). Design eleven gives \(\operatorname{Tr}_P R_p=0\).

For \(p,q\in P_4\), set \(N=B(p,q)\), \(A=Z_V(p[1]q)\), and \(T=\operatorname{Tr}_Vo(p)o(q)q^{L(0)-2}\). The ordinary two-insertion Zhu recursion gives

\[
A\in M_6^!,\qquad T-\frac{E_2}{12}A\in M_8^!,
\]

with cusp pole at most two. This uses [Tuite–Van, Proposition 3.4](https://arxiv.org/html/1401.5229#S3.SS2), with normalized \(E_2\); no multiple-zero-mode modularity assumption is needed.

Put \(t=2\sinh(z/2)\). The vacuum and conformal-line cylinder functions are

\[
Nt^{-8},\qquad
N\left(t^{-8}+\frac13t^{-6}+\frac23t^{-4}\right).
\]

Their coefficients of \(z^{-2}\) are \(-N/140\) and \(-3N/28\). As \(V_1=0\), these fix the three coefficients of \(A\) in \(E_6\operatorname{span}\{j^2,j,1\}\). The zero modes kill the vacuum and \(V_2=\mathbb C\omega\), so \(T=O(q)\); the three vanishing coefficients determine its modular correction in \(E_4^2\operatorname{span}\{j^2,j,1\}\). Explicitly,

\[
\begin{aligned}
A&=-\frac N{140}E_6(j^2-984j+55455),\\
T&=\frac N{1680}\left[
E_4^2(j^2-1992j+714687)
-E_2E_6(j^2-984j+55455)\right]\\
&=N\left(1593q+22699710q^2+O(q^3)\right).
\end{aligned}
\tag{3}
\]

Since \(o(p)e=0\), its first coefficient is exactly

\[
\boxed{\operatorname{Tr}_P R_pR_q=1593B(p,q).}
\tag{4}
\]

In particular, \(p\mapsto R_p\) is injective.

## The symmetric-square projection

The normalization of the symmetric square matters. Identify \(\operatorname{Sym}^2P\) with the \(B\)-symmetric endomorphisms by

\[
a\odot b\longmapsto T_{ab}:=\frac12\bigl(aB(b,\cdot)+bB(a,\cdot)\bigr),
\]

and use the nondegenerate bilinear form

\[
B_{\rm sym}(X,Y)=\operatorname{Tr}(XY),\qquad
B_{\rm sym}(a\odot b,c\odot d)
=\frac12\bigl(B(a,c)B(b,d)+B(a,d)B(b,c)\bigr).
\tag{5}
\]

Let \(S:\operatorname{Sym}^2P\to P_4\) send \(a\odot b\) to \(S(a,b)\), and let \(S^*\) be its adjoint. Nondegeneracy on these primary spaces follows from the reviewed [algebraic Virasoro decomposition](virasoro-arithmetic.md#a-global-virasoro-lattice). Primary adjointness and skew symmetry give

\[
\begin{aligned}
B(S(a,b),p)
&=B(a_1b,p)=-B(b,a_3p)\\
&=-B(b,p_3a)=-B(a,R_pb).
\end{aligned}
\tag{6}
\]

The derivative terms in the skew-symmetry step pair to zero with primary \(b\). Equations (5)–(6) say \(S^*p=-R_p\). Hence (4) proves

\[
\boxed{SS^*=1593I_{P_4}.}
\tag{7}
\]

Every weight-four primary is therefore a linear combination of \(\Pi_{P_4}(a_1b)\). The self-adjoint operator

\[
H=S^*S:\operatorname{Sym}^2P\longrightarrow\operatorname{Sym}^2P
\]

satisfies

\[
\boxed{H^2=1593H,\qquad
\operatorname{rank}H=\dim P_4=40448921875.}
\tag{8}
\]

Let \(I\in\operatorname{Sym}^2P\) denote the identity endomorphism. Since \(\operatorname{Tr}R_p=0\), equation (6) also gives

\[
S(I)=0,\qquad H(I)=0.
\tag{9}
\]

Thus the image of \(H\) lies in the trace-free symmetric endomorphisms. These conclusions use complex bilinear nondegeneracy, not positivity or a lattice.

## The crossing constraint

Define the Gram tensor

\[
\mathcal K(a,b,c,d)=B(S(a,b),S(c,d))
=B_{\rm sym}(H(a\odot b),c\odot d).
\]

It is symmetric in each pair and under exchange of the pairs. There is a further exact identity:

\[
\begin{aligned}
\mathcal K(a,b,c,d)-\mathcal K(a,c,b,d)
={}&-\frac12B(\psi(a,b),\psi(c,d))
+\frac12B(\psi(a,c),\psi(b,d))\\
&+B(\psi(a,d),\psi(b,c))\\
&+g\bigl(B(a,c)B(b,d)-B(a,b)B(c,d)\bigr).
\end{aligned}
\tag{10}
\]

Here is a derivation that fixes the constants. From the reviewed ordinary decomposition,

\[
a_1b=S(a,b)+\frac12L(-1)\psi(a,b)+B(a,b)w_4,
\]

where

\[
w_4=-\frac{69}{2096}L(-4)\mathbf1-\frac1{131}L(-2)^2\mathbf1,
\qquad B(w_4,w_4)=\frac{861}{2096}.
\tag{11}
\]

Ordinary adjointness gives \(B(a_1b,c_1d)=-B(b,a_3c_1d)\). Apply

\[
[a_3,c_1]=\sum_{i=0}^3\binom3i(a_i c)_{4-i}.
\]

Using the weight-five decomposition and the compression \(o(L(-2)x)|_P=6\psi_x\), already proved in the associativity note, gives

\[
\Pi_P[a_3,c_1]|_P
=R^{(5)}_{F(a,c)}+R_{S(a,c)}
+\frac{29}{50}\psi_{\psi(a,c)}-gB(a,c)I.
\tag{12}
\]

Here \(R^{(5)}\) denotes the weight-five primary zero-mode action, distinct from \(R\) for weight four. The vacuum scalar in (12) is \(o(w_4)|_P+3I/8=-75I/2096\). Also \(c_1a_3d=-3B(a,d)c/8\). Substituting the reviewed Gram formula for \(F\) and subtracting the descendant pairing \(3B(\psi(a,b),\psi(c,d))/2\) and the vacuum pairing from (11) yields (10).

Equivalently, define

\[
\begin{aligned}
\Phi(a,b,c,d):={}&\mathcal K(a,b,c,d)
-\frac12\bigl(B(\psi(a,c),\psi(b,d))
+B(\psi(a,d),\psi(b,c))\bigr)\\
&+gB(a,b)B(c,d).
\end{aligned}
\tag{13}
\]

The pair symmetries and (10) imply that \(\Phi\) is fully symmetric in all four arguments. Thus an explicit Gram description is

\[
\boxed{\displaystyle
\mathcal K(a,b,c,d)=\Phi(a,b,c,d)
+\frac12\bigl(B(\psi(a,c),\psi(b,d))+B(\psi(a,d),\psi(b,c))\bigr)
-gB(a,b)B(c,d).}
\tag{14}
\]

The crossing equation determines the displayed nonsymmetric contribution, while \(\Phi\) remains subject to the projection identity (8) and other VOA identities. It is not asserted to be independently realizable.

## The trace consistency and quartic limit

For an orthonormal complex basis \(u_i\) of \(P\), equations (9), (14), and the quadratic trace form in (2) give

\[
\sum_i\Phi(u_i,u_i,c,d)=(K+gD)B(c,d).
\tag{15}
\]

Consequently the trace of \(H\), calculated on the normalized symmetric-square basis, is

\[
\begin{aligned}
\operatorname{Tr}H
&=\sum_{i,j}\mathcal K(u_i,u_j,u_i,u_j)\\
&=\left(\frac32K+g(D-1)\right)D\\
&=64435132546875
=1593\cdot40448921875.
\end{aligned}
\tag{16}
\]

This recovers exactly the primary-four dimension from the extremal character and the Virasoro descendant count. It is a consistency check, not a construction.

For a single primary \(a\), (14) reduces to

\[
B(S(a,a),S(a,a))=\Phi(a,a,a,a)-gB(a,a)^2.
\tag{17}
\]

Thus the self-OPE norm that can enter the vacuum projections of [the quartic trace recursion](extremal-quartic-trace.md) has a precise remaining symmetric-tensor description. Equations (8), (14), and (15) constrain it but do not here evaluate it as a multiple of \(B(a,a)^2\). They also do not eliminate the separate weight-twelve Casimir functional in that recursion. No norm-only quartic trace formula, integral characteristic polynomial, or Lin–Pei conclusion follows from the present calculation.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_symmetric_product_check.py`. The exact check verifies the cylinder coefficients and modular trace, the vacuum and commutator constants, the symmetric-square normalization, and the Gram crossing and trace calculations. It does not construct a tensor satisfying all VOA identities.

## Review

An independent reviewer first rederived the cylinder and modular trace in (3), the adjoint sign, and the symmetric-square normalization. The subsequent whole-note audit rederived the commutator compression in (12), all crossing signs in (10), full symmetry of \(\Phi\), its contracted trace, and the dimension identity (16). The reviewer ran the exact check and confirmed the stated realization and arithmetic limitations. Review passed without correction.
