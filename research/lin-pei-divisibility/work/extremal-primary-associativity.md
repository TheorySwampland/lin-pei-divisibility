# Primary associativity in the extremal charge-48 case

Status: if the extremal charge-48 candidate exists in the fixed VOA class, its weight-three primary product cannot be a Lie bracket. Its primary weight-five OPE map is surjective and gives an exact quadratic projection identity, or equivalently a quartic equation in the weight-three structure constants. These are necessary algebraic constraints consistent with the character; they neither exclude the candidate nor supply an integral form. Independent review passed.

Throughout, \(c=48\), \(V_1=0\), and \(V_2=\mathbb C\omega\). Write \(P=P_3\), \(D=\dim P=42987519\), and \(B=\langle\ ,\ \rangle\) for the normalized invariant complex bilinear form. No full VOA unitarity is used. Retain the notation and reviewed identities of [the first primary moment](extremal-primary-moment.md):

\[
\begin{gathered}
e=L(-3)\mathbf1,\qquad V_3=\mathbb Ce\mathbin\perp P,\qquad B(e,e)=96,\\
\psi(a,b)=a_2b+\frac{B(a,b)}{16}e,\qquad
Q_a=o(a),\qquad \psi_a=\psi(a,\cdot),\\
Q_ae=6a,\qquad Q_ab=\psi(a,b)-\frac{B(a,b)}{16}e,\\
\operatorname{Tr}_{P}\psi_a\psi_b=K B(a,b),
\qquad K=-\frac{104725}{4}.
\end{gathered}
\tag{1}
\]

The trilinear form \(f(a,b,c)=B(\psi(a,b),c)\) is alternating. All primary spaces below are ordinary Virasoro-primary spaces, and all modes without square brackets are ordinary modes.

## The two higher OPE components

For \(a,b\in P\), put \(N=B(a,b)\), and define

\[
S(a,b)=\Pi_{P_4}(a_1b),\qquad
F(a,b)=\Pi_{P_5}(a_0b).
\tag{2}
\]

The algebraic Virasoro decomposition gives the following exact expressions:

\[
\begin{aligned}
a_1b&=S(a,b)+\frac12L(-1)\psi(a,b)+Nw_4,\\
a_0b&=F(a,b)+\frac12L(-1)S(a,b)
+\frac8{75}L(-2)\psi(a,b)
+\frac3{25}L(-1)^2\psi(a,b)+Nw_5,
\end{aligned}
\tag{3}
\]

where

\[
\begin{aligned}
w_4&=-\frac{69}{2096}L(-4)\mathbf1
-\frac1{131}L(-2)^2\mathbf1,\\
w_5&=-\frac{23}{1048}L(-5)\mathbf1
-\frac1{131}L(-3)L(-2)\mathbf1\\
&=\frac12L(-1)w_4+\frac1{32}L(-5)\mathbf1.
\end{aligned}
\tag{4}
\]

For a direct check, the primary commutator is

\[
[L(m),a_r]=(2(m+1)-r)a_{m+r}.
\]

Thus \(L(1)a_1b=3a_2b\) and \(L(2)a_1b=5a_3b\), which determine the coefficients of the primary-three descendant and the vacuum component. For the two primary-three descendants in \(a_0b\), the coefficients \(u,v\) satisfy

\[
3u+14v=2,\qquad36u+18v=6;
\]

their solution is \(u=8/75,v=3/25\). The remaining positive Virasoro modes verify (3)–(4). Skew symmetry makes \(S\) symmetric and \(F\) antisymmetric. In particular, \(F\) defines a map \(\Lambda^2P\to P_5\).

The VOA identities used here are the ordinary translation, skew-symmetry, and mode-commutator identities recalled in [Tuite–Van, §2, equations (6), (8), and (10)](https://arxiv.org/html/1401.5229). No Lie identity has been imposed on the primary projection.

## The zero-mode commutator

The ordinary mode commutator retains both higher OPE components:

\[
[Q_a,Q_b]=o(a_0b)+2o(a_1b)+o(a_2b).
\tag{5}
\]

Substitute (3), using \(o(L(-1)v)=-\operatorname{wt}(v)o(v)\). The primary-four terms cancel. The vacuum terms also cancel because (4) gives

\[
o(w_5)+2o(w_4)+\frac18L(0)=0.
\]

Consequently,

\[
[Q_a,Q_b]
=o(F(a,b))+\frac8{75}o(L(-2)\psi(a,b))
-\frac{14}{25}Q_{\psi(a,b)}.
\tag{6}
\]

For \(d\in P\), ordinary normal ordering gives

\[
o(L(-2)d)
=\sum_{m\le-2}L(m)d_{2-m}
+\sum_{m\ge-1}d_{2-m}L(m).
\tag{7}
\]

On a primary \(x\in P\), only the \(m=-1,0\) terms contribute to the primary projection, and together they give

\[
\Pi_Po(L(-2)d)|_P=6\psi_d.
\tag{8}
\]

For \(p\in P_5\), its zero mode kills \(e\) and preserves \(P\); set \(R_p=o(p)|_P\). This is skew for \(B\). Also put

\[
M_{ab}(x)=aB(b,x)-bB(a,x).
\]

The off-diagonal blocks in (1) then turn (6) into the exact identity

\[
\boxed{
R_{F(a,b)}
=[\psi_a,\psi_b]-\frac2{25}\psi_{\psi(a,b)}-\frac38M_{ab}.
}
\tag{9}
\]

Thus the primary-four OPE component cancels from this commutator for a specific reason, while the primary-five component survives.

## The mixed and weight-five trace

The [mixed bracket recursion](mixed-bracket-moment.md) and the same low-grade argument as in [the first moment](extremal-primary-moment.md#the-exact-modular-trace) give

\[
\operatorname{Tr}_P R_p\psi_a=0,
\qquad
\operatorname{Tr}_P R_pR_q=-82B(p,q)
\quad(a\in P,\ p,q\in P_5).
\tag{10}
\]

Here are the modular details. For distinct primary weights five and three, the vacuum cylinder two-point function and its conformal-line Ward matrix coefficient both vanish. Therefore \(Z_V(p[1]a)\) has zero coefficients at \(q^{-2},q^{-1},q^0\), and is a cusp form of weight six, hence zero. The quadratic trace is then a cusp form of weight eight, hence zero. Since \(o(p)e=0\), its grade-three coefficient is precisely the first expression in (10).

For equal primary weights five, put \(N=B(p,q)\). With \(t=2\sinh(z/2)\), the vacuum and conformal-line cylinder coefficients are obtained from

\[
-Nt^{-10},\qquad
-N\left(t^{-10}+\frac5{12}t^{-8}+\frac{25}{24}t^{-6}\right).
\]

Their \(z^{-2}\) coefficients are \(-N/630\) and \(-N/30\). The resulting unique modular expressions are

\[
\begin{aligned}
Z_V(p[1]q)
&=-\frac N{630}E_4^2(j^2-1968j+685389),\\
\operatorname{Tr}_V o(p)o(q)q^{L(0)-2}
&=\frac N{7560}\bigl[
E_4E_6(j^2-1248j+179949)\\
&\hspace{34mm}-E_2E_4^2(j^2-1968j+685389)\bigr]\\
&=-82Nq+O(q^2).
\end{aligned}
\tag{11}
\]

The modular correction has weight ten and cusp pole at most two; its three coefficients are fixed by the vanishing quadratic trace on grades zero, one, and two. Again \(o(p)e=0\), so its grade-three trace equals the trace on \(P\). This proves the second identity in (10). In particular, \(p\mapsto R_p\) is injective.

## The projection constraint

Equip \(\Lambda^2P\) with the nondegenerate symmetric bilinear form

\[
B_{\wedge}(a\wedge b,c\wedge d)
=B(a,c)B(b,d)-B(a,d)B(b,c).
\tag{12}
\]

Under \(a\wedge b\mapsto M_{ab}\), this form is \(-\frac12\operatorname{Tr}\) on \(\mathfrak{so}(P,B)\). The adjoint \(F^*:P_5\to\Lambda^2P\) is therefore well-defined over \(\mathbb C\).

Primary adjointness and skew symmetry give the sign-sensitive identity

\[
B(F(a,b),p)
=B(a_0b,p)
=-B(b,a_4p)
=B(b,p_4a)
=-B(a,R_pb).
\tag{13}
\]

The derivative terms in the skew-symmetry step pair to zero with the primary \(b\). Equation (13) means that \(F^*p\) corresponds to \(-R_p\) under the identification above. Thus (10) gives

\[
B(FF^*p,q)
=-\frac12\operatorname{Tr}_P R_pR_q
=41B(p,q),
\]

and nondegeneracy proves

\[
\boxed{FF^*=41I_{P_5}.}
\tag{14}
\]

In particular, every weight-five primary is a linear combination of the projections \(\Pi_{P_5}(a_0b)\). The self-adjoint operator \(G=F^*F\) on \(\Lambda^2P\) satisfies

\[
\boxed{G^2=41G,\qquad
\operatorname{rank}G=\dim P_5=8463511703277.}
\tag{15}
\]

Its coefficients are explicitly determined by \(\psi\): substituting (9) into (13) gives

\[
\begin{aligned}
B_\wedge(G(a\wedge b),c\wedge d)
={}&B(\psi(a,c),\psi(b,d))
-B(\psi(b,c),\psi(a,d))\\
&-\frac2{25}B(\psi(a,b),\psi(c,d))\\
&+\frac38\bigl(B(a,c)B(b,d)-B(a,d)B(b,c)\bigr).
\end{aligned}
\tag{16}
\]

Consequently (15) is a quartic polynomial constraint on the structure constants of the actual primary-three product.

As a consistency check, (16) at \((c,d)=(a,b)\) yields

\[
B(F(a,b),F(a,b))
=\frac{23}{25}B(\psi(a,b),\psi(a,b))
+\frac38\bigl(B(a,a)B(b,b)-B(a,b)^2\bigr).
\tag{17}
\]

Contracting with an orthonormal complex basis and using (1) gives

\[
\operatorname{Tr}G
=-\frac{23}{50}KD+\frac3{16}D(D-1)
=8072203D=41\cdot196883D.
\tag{18}
\]

Thus (14) also recovers \(\dim P_5=196883D\). This agrees exactly with the character: \(\dim V_4=40491909396\), \(\dim P_4=40448921875\), and \(\dim V_5=8504046600192\) give \(\dim P_5=\dim V_5-2-2D-\dim P_4\). The agreement is a necessary consistency check, not a construction of the OPE.

## The nonzero Jacobiator

Let

\[
\mathcal J_{a,b}=[\psi_a,\psi_b]-\psi_{\psi(a,b)}.
\]

Then \(\mathcal J_{a,b}(c)\) is the ordinary Jacobiator of \(\psi\). Take the trace pairing of (9) with \(\psi_c\). Equations (1), (10), and \(\operatorname{Tr}M_{ab}\psi_c=2f(a,b,c)\) give

\[
\operatorname{Tr}_P[\psi_a,\psi_b]\psi_c
=\left(\frac2{25}K+\frac34\right)f(a,b,c)
=-\frac{8375}{4}f(a,b,c).
\tag{19}
\]

It follows that

\[
\boxed{
\operatorname{Tr}_P\mathcal J_{a,b}\psi_c
=\frac{48175}{2}f(a,b,c).
}
\tag{20}
\]

The form \(f\) is not identically zero: otherwise \(\psi=0\), contrary to the nonzero nondegenerate quadratic trace form in (1). Hence some Jacobiator is nonzero. The weight-three primary product of the hypothetical VOA is therefore necessarily non-Lie.

This does not violate VOA associativity. The additional primary-five action in (9), together with the Virasoro descendant terms in (6), is exactly what a reduction to the projected product would omit.

## Primary-product stabilizer

The same identities determine the infinitesimal orthogonal stabilizer of \(f\). Use the natural exterior-power forms induced by \(B\), and retain \(a\wedge b\mapsto M_{ab}\). Define \(j:P\to\Lambda^2P\) and its adjoint \(j^*\) by

\[
\begin{gathered}
B_\wedge(j(a),b\wedge c)=f(a,b,c),\qquad
M_{j(a)}=-\psi_a,\qquad j^*(b\wedge c)=\psi(b,c),\\
S=jj^*,\qquad j^*j=-\frac K2I_P,\qquad Gj=0.
\end{gathered}
\tag{21}
\]

Here \(j^*j=-K I_P/2\) follows from the trace form in (1), and \(Gj=0\) follows from the mixed trace in (10) and \(F^*p\leftrightarrow-R_p\). Thus \(S\) and \(G\) are commuting self-adjoint operators with disjoint images.

For \(A\in\mathfrak{so}(P,B)\), put \(\delta_f(A)=A\cdot f\), where \((A\cdot f)(x,y,z)=-f(Ax,y,z)-f(x,Ay,z)-f(x,y,Az)\). If \(\alpha_a=\iota_a f\), then \(\delta_f(M_{ab})=a^\flat\wedge\alpha_b-b^\flat\wedge\alpha_a\), and \(B_{\wedge^2}(\alpha_a,\alpha_b)=-KB(a,b)/2\). Wedge–contraction adjunction now gives \(\delta_f^*\delta_f=-KI-2T\), where the matrix coefficient of \(T\) is the first line on the right of (16). Substituting (16) yields

\[
\boxed{\delta_f^*\delta_f
=\left(-K+\frac34\right)I-\frac4{25}S-2G
=26182I-\frac4{25}S-2G.}
\tag{22}
\]

The three diagonal terms in the contraction contribute \(-KI\), and the six mixed terms contribute \(-2T\); this also fixes the normalization of (22). Equations (15) and (21) give an orthogonal direct sum and its eigenvalues:

\[
\begin{array}{c|ccc}
\text{subspace}&j(P)&\operatorname{im}G&\ker S\cap\ker G\\ \hline
\delta_f^*\delta_f&48175/2&26100&26182
\end{array},
\qquad
\Lambda^2P=j(P)\mathbin\perp\operatorname{im}G
\mathbin\perp(\ker S\cap\ker G).
\tag{23}
\]

Every eigenvalue is nonzero. Therefore \(\delta_f\) is injective over \(\mathbb C\), without a positivity assumption, and the orthogonal stabilizer of \(f\) has zero Lie algebra.

This also excludes derivations of \(\psi\) that were not initially assumed skew. If \(X\) is any derivation of the anticommutative product \(\psi\), then \([X,\psi_a]=\psi_{Xa}\), and

\[
0=\operatorname{Tr}_P[X,\psi_a\psi_b]
=K\bigl(B(Xa,b)+B(a,Xb)\bigr).
\tag{24}
\]

Since \(K\ne0\), \(X\) is \(B\)-skew. Its derivation property then gives \(\delta_f(X)=0\), so \(X=0\). Hence \(\operatorname{Der}(P,\psi)=0\). Every algebra automorphism preserves \(B\) through the nondegenerate trace identity (1). The algebraic group \(\operatorname{Aut}(P,\psi)\) therefore has zero Lie algebra and is finite in characteristic zero. These are further necessary properties of the hypothetical primary product; they give no contradiction to the extremal VOA.

## The arithmetic limit

Equations (14)–(20) are actual algebraic restrictions on a hypothetical VOA. Their scalar constants do not make the unknown OPE coefficients integral. An operator satisfying \(G^2=41G\) is a scaled complex projection; choosing lattices separately in its eigenspaces would not give a lattice preserved by \(\psi\), the zero modes, or the VOA products.

The [previous norm obstruction](extremal-primary-moment.md#the-characteristic-polynomial-obstruction) therefore remains necessary-only. Nothing here asserts an integral characteristic polynomial for \(Q_a\), a rational or integral VOA form, or evenness of a normalized multiplier profile. The new result excludes a Lie-algebra shortcut and isolates a finite associativity constraint; it does not exclude the extremal VOA.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_primary_associativity_check.py`. The script checks the Virasoro projection coefficients, zero-mode commutator constants, weight-five modular trace, bilinear signs using an independent alternating tensor, and the dimension and Jacobiator constants. It does not construct a tensor satisfying (15) or assert existence of the candidate.

## Review

An independent reviewer rederived the ordinary Virasoro projections, the cancellation of the primary-four and vacuum terms in the zero-mode commutator, the compression in (8), both modular trace identities, and the sign \(F^*=-R\). The reviewer verified the full Gram formula, the projection and rank identities, and the nonzero Jacobiator coefficient, then ran the exact check. The review found no use of positivity, integral OPE coefficients, or an assumed realization. It passed without correction.

The primary-product stabilizer supplement (21)–(24) was derived separately by the author through an index contraction and independently checked by wedge–contraction adjunction. Exact small-tensor checks, including a general six-dimensional alternating tensor and the three-dimensional volume and seven-dimensional \(G_2\) forms, confirmed the sign and normalization. Complete root review of this supplement passed: it checked the sign of \(j\), the six-term contraction, the disjoint-image decomposition and eigenvalues, injectivity over \(\mathbb C\), and the derivation and algebraic-group arguments. The supplement is frozen. This review concerns only the supplement; the earlier reviewed proof is unchanged.
