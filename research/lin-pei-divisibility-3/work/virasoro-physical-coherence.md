# Virasoro physical coherence and an integral bar detector

For the universal integral Virasoro seed, the physical normalized-bar cycle

\[
z_\omega=\varphi_0[L_1\mid L_{-1}]\mathbf1
\]

has an explicit integral two-cocycle \(\Psi\) with \(\Psi(z_\omega)=1\). Thus it generates a split free \(R\)-summand of the actual physical bar \(H_2\). Full state associativity, Hasse and unit relations do not annihilate this universal coherence. The detector is built from two actual PBW module extensions with physical \(L_0\), rather than from an assumed higher Ext comparison.

A concrete three-arrow identity retains a vacuum endpoint with detector value \(3\). Dropping that endpoint would falsely turn the identity into \(3[z_\omega]=0\). This gives both an evaluated higher-chain calculation and a sharp universal obstruction.

The unit [ENTRY.md](../ENTRY.md) was reread in full. These are author derivations awaiting independent review. The scope is the universal Virasoro seed and its full state mode category. Neither an extension of the detector to an arbitrary strongly rational target nor a comparison with its selected quadratic evaluator is asserted. The original \(\alpha\), Bockstein, physical duals and normalization remain unchanged.

## The actual two-cocycle

Let \(R\) be a characteristic-zero DVR with fraction field \(K\), and let \(V=\mathcal V_R\) be the universal Virasoro vertex algebra at \(c=24n\), with its integral negative-word PBW lattice. Write \(T=L_{-1}\). All mode arrows below belong to the full physical category \(\mathcal A_{\mathrm{phys}}(V)\) of [physical-grading-sphere-source.md](physical-grading-sphere-source.md#the-grading-torus-and-the-actual-compatibility-relation). Thus \(L_0\) is the grade, arrows to a negative grade are zero, and every actual state, Hasse, unit and Borcherds relation is imposed.

The two exact sequences constructed below are

\[
0\longrightarrow M_1\xrightarrow{i}M_0\xrightarrow{p}V\longrightarrow0,
\qquad
0\longrightarrow V\xrightarrow{j}E\xrightarrow{\pi}M_1\longrightarrow0.
\tag{1}
\]

They admit specified graded \(R\)-linear PBW splittings \(s:V\to M_0\) and \(t:M_1\to E\). No splitting as a module is asserted.

For an actual mode-category arrow \(a\), define

\[
\kappa(a)=i^{-1}(a\,s-s\,a),\qquad
U(a)=t\,\kappa(a).
\tag{2}
\]

The first expression lies in \(M_1\), since \(p\) is a module map and \(ps=1\). The module defect satisfies

\[
\kappa(ab)=a\kappa(b)+\kappa(a)b.
\tag{3}
\]

Consequently the following expression takes values in \(j(V)\):

\[
j\,K(a,b)
=a\,U(b)-U(ab)+U(a)b.
\tag{4}
\]

The actual bar detector is

\[
\boxed{
\Psi\bigl(\varphi[a\mid b]v\bigr)
=\varphi\bigl(K(a,b)v\bigr).
}
\tag{5}
\]

This is an \(R\)-valued functional with the literal dual endpoint \(\varphi\). It is defined on all composable physical mode arrows, including composite arrows and modes of every descendant state.

Use the complete three-arrow boundary, with the same orientation as the retained one- and two-arrow source:

\[
\begin{aligned}
d\,\varphi[a\mid b\mid c]v
={}&\varphi[a\mid b](cv)
-\varphi[a\mid bc]v\\
&+\varphi[ab\mid c]v
-(\varphi\circ a)[b\mid c]v.
\end{aligned}
\tag{6}
\]

Expanding (4) and using associativity gives the exact identity

\[
K(a,b)c-K(a,bc)+K(ab,c)-aK(b,c)=0.
\tag{7}
\]

Thus

\[
\boxed{\Psi d_3=0.}
\tag{8}
\]

All four terms in (6), including both endpoints, occur in (7). This proves the cocycle condition directly. No higher Ext vanishing or chiral-to-bar quasi-isomorphism is used.

For a scalar identity arrow, \(\kappa(\lambda\mathrm{id})=0\) and \(U(\lambda\mathrm{id})=0\). Formula (4) then vanishes when either bar slot is such an arrow. Hence (5) descends to the normalized bar. The full state relations hold on all four modules in (1), so (2)–(5) also respect those relations on the nose.

## The two PBW module extensions

The Virasoro relations have integral coefficients in the form

\[
[L_m,L_\ell]
=(m-\ell)L_{m+\ell}
+\frac c2\binom{m+1}{3}\delta_{m+\ell,0},
\qquad c/2=12n\in R.
\tag{9}
\]

Let \(M_h\) be the Verma PBW lattice with highest vector \(v_h\), \(L_0v_h=hv_h\), and \(L_m v_h=0\) for \(m>0\). Its basis consists of negative-mode monomials with parts at least one. For \(h=0\), \(Tv_0\) is singular and has weight one. The map

\[
i:M_1\longrightarrow M_0,\qquad v_1\longmapsto Tv_0
\tag{10}
\]

is injective. In ordered PBW bases it appends a rightmost \(L_{-1}\); its image is exactly the span of words containing at least one such rightmost factor. The quotient has the PBW basis with all parts at least two, hence is \(V\). This proves the first sequence of (1). Choose \(s\) to send each vacuum PBW word with parts at least two to the identical word in \(M_0\).

The standard complex PBW vacuum presentation and the singular vector \(L_{-1}v_0\) are recalled in [Koshida–Kytölä, *The Quantum Group Dual of the First-Row Subcategory for the Generic Virasoro VOA*, section 4](https://link.springer.com/article/10.1007/s00220-021-04266-w). The integral construction here follows directly from (9) and the specified PBW bases; it does not use a generic-central-charge restriction.

For the second sequence start with the rank-two module \(W=Rv\oplus Rw\) over the nonnegative Virasoro Borel, with

\[
\begin{gathered}
|v|=0,\qquad |w|=1,\qquad
L_0v=0,\qquad L_0w=w,\\
L_1w=v,\qquad L_1v=0,\qquad
L_m v=L_m w=0\quad(m\ge2),
\end{gathered}
\tag{11}
\]

and the specified central charge. These formulas satisfy every Borel bracket. Induce to the Virasoro algebra, then quotient by the submodule generated by \(Tv\). The vector \(Tv\) is singular, so this quotient is a module.

PBW gives the following free graded lattice \(E\):

\[
E=
\operatorname{span}_R\{
L_{-r_1}\cdots L_{-r_k}v:r_i\ge2
\}
\ \oplus\
\operatorname{span}_R\{
L_{-s_1}\cdots L_{-s_\ell}w:s_i\ge1
\}.
\tag{12}
\]

The first summand is an actual submodule isomorphic to \(V\). Modulo that submodule, \(w\) is a highest-weight vector of weight one and its negative-word module is \(M_1\). This proves the second sequence of (1). Choose \(t\) to replace the highest vector \(v_1\) by \(w\) in every PBW word.

Every module here is physically graded: \(L_0\) acts by the displayed nonnegative integer grade, and the coaction sends a homogeneous vector of grade \(r\) to its tensor product with \(t^r\). There is no square-zero shift of \(L_0\).

These are modules for the full universal vertex algebra. One way to see the integral statement without replacing vertex-module identities by commutators is to construct the restricted induced modules over \(K\), with their universal Virasoro module fields, and retain the lattices (10)–(12). Virasoro modes preserve the lattices by (9). The integer iterate formula then shows recursively that every mode of every vacuum PBW state preserves them. The full module Borcherds and state Hasse identities hold over \(K\), hence on the torsion-free integral lattices. The quotient by \(Tv\) is a full module quotient because that singular submodule is stable under all these state modes.

In particular, (1) is a concrete two-step extension in the physical module category. Its nontriviality will be detected by (5), rather than inferred from an abstract classification.

## Evaluation on the physical coherence loop

The cycle is

\[
z_\omega=\varphi_0[L_1\mid T]\mathbf1.
\tag{13}
\]

Its right endpoint is zero because \(T\mathbf1=0\). Its left endpoint is zero because \(V_1=0\). Its internal product is zero as an arrow out of grade zero:

\[
L_1T=TL_1+2L_0=0.
\tag{14}
\]

Now evaluate (2)–(4) on the actual vacuum. By (10),

\[
\kappa(T)\mathbf1=v_1,\qquad
U(T)\mathbf1=w.
\]

The product arrow \(L_1T\) in (14) has zero defect, and \(T\mathbf1=0\). Therefore

\[
jK(L_1,T)\mathbf1=L_1w=v=j\mathbf1.
\]

It follows that

\[
\boxed{\Psi(z_\omega)=1.}
\tag{15}
\]

Equations (8) and (15) give an actual chain retract

\[
\boxed{
R[2]\xrightarrow{\,1\mapsto z_\omega\,}
B_\bullet^{\mathrm{phys}}(V^\vee,V)
\xrightarrow{\ \Psi\ }R[2],
\qquad\Psi(z_\omega)=1.
}
\tag{16}
\]

The second map is (5) in degree two and zero in the other degrees. Thus

\[
\boxed{
R[z_\omega]\cong R
\quad\text{is a split summand of}\quad
H_2(B_\bullet^{\mathrm{phys}}(V^\vee,V)).
}
\tag{17}
\]

This class is not merely dyadic torsion. No nonzero scalar multiple is a bar boundary. In particular, full integral degree-three associativity or unit chains cannot annihilate it.

The source of [physical-grading-sphere-source.md](physical-grading-sphere-source.md#the-first-retained-higher-coherence-is-explicit) has

\[
r_\omega=2b-B_\omega,\qquad
\Phi_2(r_\omega)=z_\omega.
\tag{18}
\]

The present result computes the actual higher obstruction on the physical bar side. It does not assume an extension of the comparison \(\Phi\) to all degrees.

## Two evaluated degree-three identities

The detector makes the retained endpoint terms visible in small integral chains. Put \(p=L_1\), \(x=L_2\), \(y=L_{-2}\), and \(T=L_{-1}\). The bracket identities needed below are

\[
[x,T]=3p,\qquad[p,y]=3T.
\tag{19}
\]

All bar paths are evaluated at their actual grades.

First consider

\[
A=\varphi_0[x\mid T\mid T]\mathbf1.
\]

Its right endpoint vanishes. On grade one, \(Tx\) factors through grade minus one and is zero, so \(xT=3p\). Formula (6) therefore gives

\[
\boxed{
dA=
3z_\omega
-\varphi_0[x\mid T^2]\mathbf1
-(\varphi_0\circ x)[T\mid T]\mathbf1.
}
\tag{20}
\]

The last term is retained. In the universal seed, \(\varphi_0\circ x=(c/2)\omega^\vee\), where \(\omega^\vee(\omega)=1\). Direct substitution into the detector gives

\[
\Psi\bigl(\varphi_0[x\mid T^2]\mathbf1\bigr)=3,
\qquad
\Psi\bigl((\varphi_0\circ x)[T\mid T]\mathbf1\bigr)=0.
\tag{21}
\]

Indeed \(U(T^2)\mathbf1=Tw\), so \(xTw=3v\), while
\(K(T,T)\mathbf1=Tw-U(T^2)\mathbf1=0\).
Thus the complete boundary evaluates to \(3-3-0=0\), as required.

The second chain is more decisive for the endpoint issue:

\[
A'=\varphi_0[p\mid p\mid y]\mathbf1.
\]

The right endpoint is \(y\mathbf1=\omega\). The left endpoint vanishes, and \(py=3T\) on grade zero. Hence

\[
\boxed{
dA'=
\varphi_0[p\mid p]\omega
-3z_\omega
+\varphi_0[p^2\mid y]\mathbf1.
}
\tag{22}
\]

The detector values are

\[
\boxed{
\Psi\bigl(\varphi_0[p\mid p]\omega\bigr)=3,
\qquad
\Psi\bigl(\varphi_0[p^2\mid y]\mathbf1\bigr)=0.
}
\tag{23}
\]

To check them, the PBW splitting gives
\(\kappa(p)\omega=3v_1\), hence \(U(p)\omega=3w\), while \(p\omega=0\) and \(U(p^2)\omega=0\). Thus \(K(p,p)\omega=3\mathbf1\).
Also \(\kappa(y)\mathbf1=0\), \(p^2y=0\) on grade zero, and \(U(p^2)\omega=0\), giving the second value.

Consequently (22) evaluates to \(3-3+0=0\). At a dyadic prime \(3\) is a unit, but the endpoint in (22) has the same nonzero detector value as \(3z_\omega\). Its omission would produce a false unit-coefficient annihilation.

The scalar identity bars used in physical normalization are already zero in (20)–(23). No remaining term is an unnormalized identity that can be discarded. These equations are literal associative bar boundaries in the category retaining every universal Virasoro state relation.

## Scope for the selected VOA problem

The universal physical bar has a free higher coherence (17), even though physical grading has removed the scalar degree-one stress-extension channel. Thus generic Virasoro, state Hasse, physical torus, associativity and unit identities cannot alone force the image of \(r_\omega\) to vanish.

A strongly rational target can impose additional states and relations. The modules \(M_0,M_1,E\) and the detector (5) are not asserted to extend across those additional relations, nor is any injection from universal Virasoro bar homology into the target bar homology claimed. A target-specific annihilation must use such additional data and retain the endpoint in (22).

Finally, \(\Psi\) is an integral detector of this specified bar cycle. It has not been identified with the original fractional Ward or quadratic observation. The split vacuum contact \(-2n\binom D2\bmod4R\) from [physical-grading-secondary-contact.md](physical-grading-secondary-contact.md) is a separate degree-zero class and is not altered by (16). The new calculation fixes an actual higher-coherence boundary for the physical refinement; it does not prove or disprove the universal Lin–Pei proposition.
