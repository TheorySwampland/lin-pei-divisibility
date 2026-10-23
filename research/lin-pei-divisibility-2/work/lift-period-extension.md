# Lift period extension

Status: the lift-change cycles of the colored primitive determine a precise strict obstruction in \(\operatorname{Ext}^1(T,Z_2)\) and a derived obstruction in \(\operatorname{Ext}^1(T,H_2)\). The latter is the extension class of an explicit mapping-cone homology group. That cone carries a canonical degree-two relative functional retaining the selected normalization even when the primitive does not descend to the torsion carrier. No native chiral identification or vanishing of these obstruction classes is assumed. Written 2026-10-23.

## Scope and input

The [entry](../ENTRY.md) was read in full. Work over the coefficient DVR \(R\), with fraction field \(F\). The following calculation is performed over \(R\), or on a specified finite coefficient carrier before extension in the geometric parameters. It does not infer projectivity over a larger parameter ring from projectivity over \(R\).

Let \(A\to B\) be the actual inclusion of the fixed-color relative collision diagram into its colored enlargement. Only their displayed chain complexes are used. Suppose the selected torsion carrier has a presentation

\[
0\longrightarrow N\xrightarrow{\iota}\widetilde T
\xrightarrow{\pi}T\longrightarrow0,
\tag{1}
\]

where \(\widetilde T\) is finite free. Then \(N\) is also finite free. Let

\[
q:T\longrightarrow Z_1(A)
\]

be the selected cycle assignment, and let \(j:A\to B\) denote the inclusion. An actual lift-dependent primitive is an \(R\)-linear map

\[
\boxed{
h:\widetilde T\longrightarrow B_2,
\qquad d h=j q\pi.
}
\tag{2}
\]

For the scalar endpoint alone, take \(\widetilde T=U_n\), \(N=C_n\), and \(T=M_n=U_n/C_n\). For the selected conformal tensor carrier, take \(\widetilde T=A_n\otimes_RU_n\) and \(N=A_n\otimes_RC_n\). The binary product homotopy followed by the color-moving primitive supplies (2). On \(N\), its values include the explicit lift-change cycles \((\mathcal P(c),0)\) of [the colored unit-current calculation](colored-unit-current-primitive.md).

Write

\[
Z_2=\ker(d:B_2\to B_1),
\qquad H_2=H_2(B).
\tag{3}
\]

Equation (2) gives a cycle map \(h\iota:N\to Z_2\). The distinction between that map and its image in \(H_2\) is essential.

## Strict descent of the primitive

Every change of the primitive retaining the same cycle assignment has the form

\[
h'=h-z,
\qquad z:\widetilde T\longrightarrow Z_2.
\tag{4}
\]

Such an \(h'\) descends to an actual linear map \(\bar h:T\to B_2\) exactly when \(h'\iota=0\). Therefore the precise strict obstruction is

\[
\boxed{
\omega_{\mathrm{str}}
=[h\iota]\in
\frac{\operatorname{Hom}_R(N,Z_2)}
{\operatorname{res}\operatorname{Hom}_R(\widetilde T,Z_2)}
\cong\operatorname{Ext}^1_R(T,Z_2).
}
\tag{5}
\]

In particular,

\[
\omega_{\mathrm{str}}=0
\quad\Longleftrightarrow\quad
\exists\bar h:T\to B_2\text{ with }d\bar h=jq.
\tag{6}
\]

For completeness, the isomorphism in (5) is obtained by applying \(\operatorname{Hom}_R(-,Z_2)\) to the free presentation (1). Equivalently, (5) is the pullback along \(jq:T\to\operatorname{im}(d:B_2\to B_1)\) of the extension

\[
0\to Z_2\to B_2\to\operatorname{im}d\to0.
\]

This is the ordinary pushout/pullback description of the connecting extension; see [Stacks, Section 12.6](https://stacks.math.columbia.edu/tag/010I). The explicit proof above fixes the precise map needed here.

If \(T\) is torsion and \(B_2\) is torsion-free, a strict map \(T\to B_2\) is necessarily zero. Thus individual boundaries \(jq(t)\) can have perfectly explicit integral primitives while (6) fails. Passing to a torsion-colored coefficient model can change this obstruction because it changes \(B_2\); it is not merely a choice of integral lift inside the original model.

## The obstruction on a free carrier resolution

Resolve \(T[1]\) by the two-term complex

\[
P_2=N\xrightarrow{\iota}P_1=\widetilde T.
\tag{7}
\]

There is a chain map

\[
f:P\longrightarrow B,
\qquad f_1=jq\pi,\qquad f_2=0.
\tag{8}
\]

A nullhomotopy of (8) consists of maps \(h':\widetilde T\to B_2\) and \(k:N\to B_3\) satisfying

\[
d h'=jq\pi,
\qquad d k=-h'\iota.
\tag{9}
\]

Hence it is enough for the lift-change cycles to become boundaries after changing \(h\) by a cycle-valued map. The exact obstruction is

\[
\boxed{
\omega_{\mathrm{der}}
=[[h\iota]]\in
\frac{\operatorname{Hom}_R(N,H_2)}
{\operatorname{res}\operatorname{Hom}_R(\widetilde T,H_2)}
\cong\operatorname{Ext}^1_R(T,H_2).
}
\tag{10}
\]

The square brackets inside the numerator denote passage from cycles to homology. Formula (10) is the pushforward of (5) along \(Z_2\to H_2\).

The criterion is necessary and sufficient. If (9) holds, the homology period map is the restriction of a cycle correction. Conversely, if (10) vanishes, choose an extension \(\widetilde T\to H_2\) of the homology period map. Projectivity of \(\widetilde T\) lifts it to a map \(z:\widetilde T\to Z_2\). Then \((h-z)\iota\) lands in \(\operatorname{im}(d:B_3\to B_2)\). Projectivity of \(N\) gives \(k\) as in (9).

Consequently,

\[
\boxed{\omega_{\mathrm{der}}=0\iff f:P\to B\text{ is nullhomotopic}.}
\tag{11}
\]

No claim that each individual period must vanish in \(H_2\) is needed: a nonzero period map may extend from \(N\) to \(\widetilde T\) and then be removed by an allowed cycle correction. Conversely, vanishing scalar evaluations of the periods alone need not supply such a correction.

## A cofiber retaining the lift extension

Use the homological cone convention

\[
\operatorname{Cone}(f)_r=B_r\oplus P_{r-1},
\qquad
d(b,p)=(d_Bb+f(p),-d_Pp).
\tag{12}
\]

Let \(H:P\to B\) be the degree-one map with \(H_1=h\) and \(H_2=0\). Subtracting its homotopy differential from \(f\) gives a chain map \(g\) with

\[
g_1=0,
\qquad g_2=-h\iota.
\tag{13}
\]

The cone isomorphism is completely explicit:

\[
\boxed{
\operatorname{Cone}(f)\xrightarrow{\sim}\operatorname{Cone}(g),
\qquad (b,p)\longmapsto(b+H(p),p).
}
\tag{14}
\]

The equality \(f-g=dH+Hd\) verifies (14) directly. This is the concrete cone realization of the usual homotopy-invariance statement; the general cone exact sequence is recorded in [Stacks, Section 22.9](https://stacks.math.columbia.edu/tag/09P1).

Since (2) makes \(H_1(f)=0\), the cone has an exact sequence

\[
\boxed{
0\longrightarrow H_2(B)
\longrightarrow H_2(\operatorname{Cone}(f))
\longrightarrow T\longrightarrow0.
}
\tag{15}
\]

Using (13), this extension has the concrete presentation

\[
\boxed{
E_h=
\frac{H_2(B)\oplus\widetilde T}
{\langle([h\iota(n)],\iota(n)):n\in N\rangle}.
}
\tag{16}
\]

Its extension class is \(-\omega_{\mathrm{der}}\) with the signs in (12). Thus the cofiber remembers precisely the derived lift obstruction, rather than discarding the lift-change cycles after observing that \(jq(T)\) consists of boundaries. The extension (15) splits exactly when (10) vanishes. A change of the original primitive alters the presentation (16) by the corresponding triangular isomorphism; it does not change the extension class.

For a small algebraic illustration, take \(T=R/dR\), \(\widetilde T=R\), \(N=dR\), and the complex \(B_2=R\to B_1=R/dR\) with reduction differential. Let \(q\) be the identity on \(B_1\), and \(h\) the identity on \(R\). Every selected cycle is a boundary, but \(H_2(B)=dR\), and (15) is the nonsplit sequence \(0\to dR\to R\to R/dR\to0\). The primitive cannot descend to the torsion carrier. This example illustrates the distinction between pointwise exactness and the linear higher comparison; it is not a VOA counterexample or family calculation.

## A canonical shifted scalar pairing

Let \(\ell:T\to F/R\) be the selected normalized scalar functional. There is always a strict chain map

\[
\boxed{
\widehat\ell:\operatorname{Cone}(f)\longrightarrow(F/R)[2],
\qquad
\widehat\ell_2(b,\widetilde t)=\ell(\pi\widetilde t),
}
\tag{17}
\]

with all other components zero. Indeed, the only relevant cone boundary from degree three has second component in \(\iota(N)\), which \(\ell\pi\) annihilates. The map is zero on the entire \(B\)-subcomplex.

The actual primitive produces a cone cycle

\[
\chi(\widetilde t)=(-h(\widetilde t),\widetilde t)
\in Z_2(\operatorname{Cone}(f)),
\tag{18}
\]

and its value is exactly

\[
\boxed{\widehat\ell(\chi(\widetilde t))=\ell(\pi\widetilde t).}
\tag{19}
\]

Changing the lift by \(\iota(n)\) changes (18), modulo a cone boundary, by the absolute class \(-[h\iota(n)]\in H_2(B)\). The pairing (17) kills that submodule. Therefore (19) is lift independent even when the primitive itself is not, and even when \(\omega_{\mathrm{der}}\ne0\).

This is a precise relative alternative preserving the selected normalization: the number is retained as a degree-two period of the cofiber of the selected carrier map. It is not represented as a degree-one closed scalar functional on \(B\). Such a functional would still vanish on \(jq(t)=dh(\widetilde t)\). The shift and the selected boundary condition in (17) are mathematical content, not a proof that the original scalar obstruction vanishes.

Finally, \(F/R\) is injective over the DVR, so pushing (10) forward along any homomorphism \(H_2(B)\to F/R\) gives zero in \(\operatorname{Ext}^1_R(T,F/R)\). Numerical compatibility of lift periods can therefore be weaker than an actual chain-level lift. The extension (15), or equivalently the unpushed class (10), must remain if the intended comparison requires a genuine linear homotopy in the colored integral complex.
