# Stress projection and integral glue

Author derivation, 2026-10-25. The [entry](../ENTRY.md) was read in full. This note gives an exact reduction of the completed stress problem to corrections represented in the vacuum Virasoro summand, and identifies the additional finite lattice obstruction encountered by an auxiliary Virasoro block. It also proves that ordinary enveloping-algebra and divided-coordinate syzygies have zero prescribed vacuum source. Neither statement resolves the full six-input kernel criterion.

The inputs are the [original-row module](original-row-invariant.md), [completed translation quotient](completed-translation-invariant.md), and [simultaneous stress presentation](simultaneous-virasoro-relation.md). The nondegeneracy of the characteristic-zero vacuum Virasoro summand is the already established [Virasoro decomposition](unitarity-reduction.md#virasoro-positivity). No new unitarity assumption, independent proof review, or family calculation is used.

## The vacuum projection

Retain the standing coefficient DVR \(S\), fraction field \(F\), invariant symmetric pairing \(B\), and actual lattices

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad \nu=n/12,
\qquad I=A\cap\nu^{-1}U,
\qquad C=L\cap\nu^{-1}U.
\tag{1}
\]

The stress problem is above three with \(3\nmid n\) and \(V_2=F\omega\). Let \(\mathcal V\) denote the characteristic-zero state space over \(F\), and let

\[
\mathcal W=U(\mathrm{Vir})\mathbf1\subseteq\mathcal V
\]

be its vacuum Virasoro summand. The restriction of \(B\) to \(\mathcal W\) is nondegenerate in every grade. Thus there is a canonical graded orthogonal projection

\[
\pi:\mathcal V\longrightarrow\mathcal W,
\qquad
\mathcal V=\mathcal W\oplus\mathcal W^\perp.
\tag{2}
\]

Both summands are invariant under every Virasoro mode. Consequently \(\pi\) commutes with all stress-current operators, their sewing coefficients, and every supplied divided translation. This assertion concerns the characteristic-zero linear maps. It does **not** assert that \(\pi A\subseteq A\), \(\pi C\subseteq C\), or \(\pi U\subseteq U\).

Write

\[
A_{\mathcal W}=A\cap\mathcal W,
\qquad C_{\mathcal W}=C\cap\mathcal W,
\qquad U_\pi=\pi U,
\qquad P_\pi=\pi(A+C).
\tag{3}
\]

These are graded \(S\)-lattices in \(\mathcal W\), finite free in each grade. All are stable under the stress operators and divided translations for which the corresponding original lattice is stable. In particular \(P_\pi\subseteq U_\pi\), and the projected linking carrier

\[
X_\pi=U_\pi/P_\pi
\tag{4}
\]

is well defined. There is a surjective map

\[
\boxed{W_\nu=U/(A+C)\longrightarrow X_\pi,
\qquad u+(A+C)\longmapsto\pi u+P_\pi.}
\tag{5}
\]

This is why no integral preservation assertion for \(\pi\) is needed. Equation (5), followed by the quotient by all divided translation relations, is also surjective and commutes with the actual relation maps used in the six-input criterion.

## Exact dual lattice

The first useful identity is

\[
\boxed{\pi U=A_{\mathcal W}^{\#}.}
\tag{6}
\]

For one inclusion, \(B(\pi u,a)=B(u,a)\in S\) for \(u\in U\) and \(a\in A_{\mathcal W}\). Conversely, in a fixed finite grade the submodule \(A_{\mathcal W}\subseteq A\) is saturated: if a nonzero scalar multiple of an element of \(A\) belongs to the \(F\)-subspace \(\mathcal W\), the element already belongs to \(\mathcal W\). Hence \(A/A_{\mathcal W}\) is free over the DVR. Every integral linear functional on \(A_{\mathcal W}\) extends to one on \(A\). Nondegeneracy represents the extension by an element of \(U=A^\#\), whose projection is the prescribed element of \(A_{\mathcal W}^\#\). This proves (6) in each grade.

Finite lattice duality also gives

\[
C^\#=(L\cap\nu^{-1}U)^\#=L+\nu A,
\]

and therefore

\[
\begin{aligned}
(A+C)^\#
&=U\cap(L+\nu A)\\
&=L+\nu I.
\end{aligned}
\tag{7}
\]

The second equality follows directly: if \(l+\nu a\in U\), then \(\nu a\in U\), since \(l\in L\subseteq U\), so \(a\in I\).

Put

\[
J_\pi=(L+\nu I)\cap\mathcal W.
\tag{8}
\]

For \(w\in\mathcal W\), orthogonality gives \(B(w,\pi x)=B(w,x)\). Equations (7)–(8) now prove

\[
\boxed{P_\pi^\#=J_\pi,
\qquad X_\pi^\vee=J_\pi/A_{\mathcal W}.}
\tag{9}
\]

Here \(\vee=\operatorname{Hom}_S(-,F/S)\), and the second equality is the perfect grade-wise linking pairing, using \((\pi U)^\#=A_{\mathcal W}\) from (6).

The map

\[
J_\pi/A_{\mathcal W}\hookrightarrow H_I=(L+\nu I)/A
\tag{10}
\]

is injective. Its image consists exactly of the correction classes admitting representatives in \(\mathcal W\). This precise description avoids an ambiguous intersection between a torsion quotient and an \(F\)-subspace. Taking products of positive grades gives the corresponding completed submodule.

In particular, a positive completed vector \(h\in\widehat{\mathcal W}_{>0}\), with coefficients in \(F\), defines an allowed correction if and only if

\[
\boxed{B(h,P_\pi)\subseteq S}
\tag{11}
\]

coefficient by coefficient in conformal and sewing degree. No separate prior assertion that \(h\) belongs to \(E=(\nu A+L)/A\) is needed: (7) proves that (11) already puts every representative in \(L+\nu I\).

## The projected stress criterion

Let \(D(X_\pi)\) be the quotient of (4) by all divided translation relations. Its linking dual is exactly the fully translation-invariant part of the completed submodule (10), by the same direct-limit argument as for the original carrier.

Use \(\mathsf A,\mathsf B,P_1,P_2\) from the simultaneous presentation. Define \(M_{2,\pi}:U_\pi^6\to D(X_\pi)^3\) by

\[
\begin{aligned}
r_0&=\mathsf A u_0+\mathsf Bv_0,\\
r_1&=\mathsf A u_1+\mathsf Bv_1+P_1u_0,\\
r_2&=\mathsf A u_2+\mathsf Bv_2+P_1u_1
 +(P_1+2P_2)u_0+P_2v_0.
\end{aligned}
\tag{12}
\]

The source is

\[
e_{2,\pi}(u_\bullet,v_\bullet)
=\nu\operatorname{pr}_0P_2(2u_0+v_0)\pmod S.
\tag{13}
\]

It agrees with the original source after projection, since \(\pi\) fixes the vacuum and commutes with \(P_2\). The injectivity of \(F/S\) over \(S\) gives the exact restricted criterion

\[
\boxed{
e_{2,\pi}|_{\ker M_{2,\pi}}=0
\quad\Longleftrightarrow\quad
\text{a stress lift through }Q^2
\text{ exists with corrections represented in }\mathcal W.
}
\tag{14}
\]

The forward direction extends the source from the image to \(D(X_\pi)^3\); (9) supplies the three actual correction coefficients. Conversely, a correction in (10) defines that extension. Pullback along (5) turns such a solution into a solution of the entire original stress subsystem on every actual input in \(U\).

Thus (14) is a sufficient criterion for the unrestricted problem. It is not equivalent to that problem: corrections with components in other Virasoro summands can enlarge the solution space. Likewise, a nonzero-source kernel in (12) would exclude the vacuum-summand construction only; it would not automatically lift to a kernel of the original six-input map.

The source itself has a particularly simple vacuum-summand representative. From

\[
P_2=4L_1+\sum_{j\ge4}(-1)^jL_{j-1}
\]

and \(L_{-k}\mathbf1=T^{(k-2)}\omega\) for \(k\ge2\), one obtains

\[
P_2^\dagger\mathbf1
=-\sum_{r\ge1}(-1)^rT^{(r)}\omega
=\omega-e^{-T}\omega.
\tag{14a}
\]

Consequently

\[
e_{2,\pi}(u_\bullet,v_\bullet)
=B\!\left(\nu(\omega-e^{-T}\omega),\,2u_0+v_0\right)\pmod S.
\tag{14b}
\]

Each finite input sees finitely many terms. The completed representing class belongs to \(\widehat K=\prod_{b>0}(\nu I/A)_b\), since \(\omega\in I\) and \(I\) is stable under divided translation. It need not itself be translation invariant. Formula (14b) makes exact the assertion that the inhomogeneous source sees only the vacuum Virasoro projection; the difficulty lies in extending it through the simultaneous relation map.

## The finite glue obstruction

An auxiliary trace construction often controls its pairing only with actual vectors lying entirely in the vacuum summand. Define

\[
P_0=A_{\mathcal W}+C_{\mathcal W}\subseteq P_\pi,
\qquad G_\pi=P_\pi/P_0.
\tag{15}
\]

The module \(G_\pi\) has finite length in every conformal grade. A vector \(h\in P_0^\#\) has the well-defined obstruction character

\[
\boxed{
\gamma_h:G_\pi\longrightarrow F/S,
\qquad \pi(a+c)+P_0\longmapsto B(h,\pi(a+c))\pmod S.
}
\tag{16}
\]

It vanishes exactly when \(h\in J_\pi\). More precisely there is an exact sequence

\[
\boxed{
0\longrightarrow J_\pi/A_{\mathcal W}
\longrightarrow P_0^\#/A_{\mathcal W}
\longrightarrow G_\pi^\vee
\longrightarrow0.
}
\tag{17}
\]

The final map is (16). Its surjectivity is ordinary finite lattice duality; its kernel is \(P_\pi^\#/A_{\mathcal W}\). The quotient by \(A_{\mathcal W}\) is legitimate because \(A\subseteq L=L^\#\) and \(A+C\subseteq L\), so every element of \(A_{\mathcal W}\) pairs integrally with \(P_\pi\).

Already one portion of this defect has the familiar integral splitting description

\[
\pi A/A_{\mathcal W}
\cong A/\bigl(A_{\mathcal W}\oplus(A\cap\mathcal W^\perp)\bigr).
\tag{18}
\]

Therefore the mere existence of the characteristic-zero orthogonal splitting does not remove the obstruction. To apply a tensor-cube trace or another auxiliary block, one must control its pairings on the **projected** lattice \(P_\pi\). Divisibility on a smaller coordinate-generated Virasoro order does not establish this. Even after integrality on the whole \(P_0\) is obtained, the remaining condition is exactly (16), with no assumed integral projection.

More specifically, if \(\Gamma\subseteq A_{\mathcal W}\) is the actual coordinate-generated Virasoro order, the available integral vacuum pairings give

\[
\boxed{P_\pi\subseteq\Gamma^\#.}
\tag{18a}
\]

Indeed, \(A+C\subseteq L=L^\#\) and \(\Gamma\subseteq A\subseteq L\). This yields the dual order, not the inclusion \(P_\pi\subseteq\Gamma\). When the Gram matrix of \(\Gamma\) is not unimodular, its universal vacuum correlations alone do not identify these two orders. The [tensor-cube trace calculation](ternary-trace-cartier-support.md) proves the auxiliary low-order divisibility on its stated entire integral coordinate order; applying that result to the intrinsic correction still requires the projected-lattice test (11).

A finite lattice illustration separates these two tests without claiming a VOA or a coordinate-stable representation. Take \(S=\mathbb Z_{(3)}\), \(B(e_i,e_j)=\delta_{ij}\), \(L=Se_1\oplus Se_2\), \(\nu=1/3\), and

\[
A=S(e_1+e_2)+S(3e_2),\qquad
\mathcal W=Fe_1.
\]

Then

\[
C=\{xe_1+ye_2\in L:x+y\in3S\},\qquad A+C=L,
\]

while \(A_{\mathcal W}=C_{\mathcal W}=3Se_1\) and \(P_\pi=Se_1\). The vector \(h=e_1/3\) pairs integrally with \(P_0=3Se_1\), but its obstruction character on \(G_\pi\cong S/3S\) takes the value \(1/3\bmod S\). Thus the integral lattice sandwich and the pairing on the pure summand do not, by themselves, imply the required projection inclusion. The actual VOA's additional state and coordinate relations could still remove this defect; the illustration makes no assertion about them.

## Universal syzygies have zero source

There is a separate restriction on a search for a nonzero-source finite certificate. For actual global stress coefficients \(f,g\), use

\[
[R_f,R_g]=R_{g\delta f-f\delta g},
\tag{19}
\]

whose global central scalar is zero. On finite current/input chains define \(d[f;u]=R_fu\). The elementary enveloping-algebra syzygy

\[
[f;R_gu]-[g;R_fu]-[g\delta f-f\delta g;u]
\tag{20}
\]

has **exactly zero** state endpoint before passing to \(U/(A+C)\) or the translation quotient. Hence

\[
\nu\operatorname{pr}_0[Q^N]d(20)=0
\tag{21}
\]

for every sewing order \(N\). Linear combinations and higher Jacobi syzygies retain this property. This uses actual allowed transformed inputs, not an assertion that an individual current acts on the translation quotient.

The same conclusion holds for the syzygies obtained solely from divided-coordinate covariance. The primal translation \(V_{1+t}=e^{tT}(1+t)^{L_0}\) fixes the vacuum functional:

\[
\operatorname{pr}_0V_{1+t}=\operatorname{pr}_0.
\tag{22}
\]

Thus each positive coefficient \(V_k\), \(k>0\), has zero vacuum projection. The exact covariance identities express the difference between their transported current/input chains as a finite sum of output translation relations. Equivalently, the homogeneous relations

\[
T^{(j)}u-(-1)^j\binom{b+j-1}{j}u,
\qquad b>0,
\tag{23}
\]

have no vacuum component. Their prescribed source is therefore zero, including after sewing-coefficient extraction.

Consequently an attempted nonzero-source certificate cannot be generated only by exact stress commutators, Jacobi identities and divided translation covariance. It must use a genuine relation in the actual lattice quotient \(U/(A+C)\), beyond these zero-endpoint identities. This does not prove that every kernel element is generated by the listed syzygies, and does not prove source consistency on the full kernel.

## Remaining task

The projected construction gives a concrete sufficient version of the all-input stress problem and an exact test for auxiliary-block descent. The finite glue character (16), or a construction of corrections outside the vacuum Virasoro summand that compensates it, remains to be controlled. Conversely, a nonexistence certificate must use an actual quotient relation carrying a nonzero vacuum source; universal operator identities alone cannot supply one. No completed stress lift or nonzero-source kernel element is obtained in this note, and no Lin–Pei vanishing is inferred.
