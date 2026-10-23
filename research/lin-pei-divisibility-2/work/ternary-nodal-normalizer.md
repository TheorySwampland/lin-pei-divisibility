# Ternary nodal normalizer

Author derivation, 2026-10-23, continuing from clean `516ca1c`. The [entry](../ENTRY.md) was reread in full. The exact restricted defect is an actual integral normalizer, but it is the nodal specialization of the already constructed divided Tate operator. It does not by itself supply a new Ward equation or a finite inconsistency.

## The actual divided defect

At the nodal point put \(z=1+u\), and write

\[
\mathcal L_g=\operatorname{Res}_{u=0}g(u)Y(\omega,u)\,du.
\]

Let

\[
v=\frac{z^2}{u},\qquad
X=\mathcal L_v=L_{-2}+2T+L_0,
\qquad
w=\frac{z^2}{u^4},\qquad
Y=\mathcal L_w=L_{-5}+2L_{-4}+L_{-3}.
\tag{1}
\]

The scalar \(w/z=z/u^4\) is regular at both node branches, with common value zero; hence \(Y\) is an actual outgoing stress current. The scalar \(v/z=z/u\) has branch values zero and one, so \(X\) is a normalizer rather than a matching-branch outgoing current.

Put \(a=L_{-2}\), \(b=T\), \(c=L_0\), \(q=2b+c\), \(d=L_{-3}\), \(e=L_{-4}\), and \(f=L_{-5}\). An exact enveloping-algebra identity is

\[
X^3-X-Y=a^3+8b^3+(c^3-c)+3P,
\tag{2}
\]

where

\[
P=aXq+2(d+a)X+2bq(c+1)+f+2e+3d+a.
\tag{3}
\]

Every mode here is nonpositive, so no Virasoro central term occurs. The [accepted full negative coordinate flow](saturated-virasoro-invariant.md#the-surviving-cubic-state-and-all-of-its-modes) makes \(L_{-2}^{(3)}=L_{-2}^3/6\) actual; full translation makes \(T^{(3)}\) actual; and \((L_0^3-L_0)/3\) acts on grade \(m\) by the integer \((m^3-m)/3\). Consequently

\[
\boxed{
Z=\frac{X^3-X-Y}{3}
=2L_{-2}^{(3)}+16T^{(3)}+\frac{L_0^3-L_0}{3}+P
}
\tag{4}
\]

is an actual operator preserving \(A,L,U\), and hence \(I\), \(C\), and the original-row quotients. This is division on the torsion-free actual lattice, not division of a relation in a torsion quotient.

## The global boundary is preserved

There is a direct stress-current proof. Define

\[
Dg=gv'-vg',\qquad k=z^3/u^5.
\]

For every genuine nodal stress coefficient \(g\), all coefficients \(Dg\), \(D^2g\), and

\[
K(g)=D_k g-2vv'v''g+v^2v''g'-2v^3g^{[3]}
\tag{5}
\]

are integral and genuine nodal global coefficients; here \(D_kg=gk'-kg'\), and \(g^{[3]}\) is the third Hasse derivative. The identity behind (5) is

\[
(D^3-D-D_w)g=3K(g).
\tag{6}
\]

Indeed,

\[
v((v')^2+vv'')=v+w+3k,
\]

and the third commutator derivative differs from its restricted vector field by

\[
-6vv'v''+3v^2v''\partial_u-v^3\partial_u^3.
\]

All Hasse coefficients in (5) are integral. Globality follows also by dividing the coefficientwise integral global numerator (6) in the torsion-free nodal function ring. The matching branch values of the numerator are zero, and remain zero after division.

Central residues vanish in these commutators: the vector fields are regular at each node branch, while the only possible pole lies at the retained mark; at infinity their coefficients grow at most linearly. Thus

\[
\boxed{
[Z,\mathcal L_g]
=\mathcal L_{K(g)}+\mathcal L_{D^2g}X+\mathcal L_{Dg}X^2.
}
\tag{7}
\]

Every term on the right has an actual outgoing-current left factor. This proves preservation of the stress-current boundary span.

For all nonprimary \(I\)-labelled currents, the accepted raw-current chain lift gives the stronger statement directly. In the repository convention

\[
\nabla=D_Q+\operatorname{Res}F(u,Q)Y(\omega,u)\,du,
\]

one has \(\nabla|_{Q=0}=X\). The accepted choice \(H_0=-x_0^2-y_0-x_0\) gives \(\rho(J_{H_0})=-Y\). Therefore

\[
\boxed{Z=\mathcal R_3|_{Q=0}.}
\tag{8}
\]

Apply equations (14)–(17) of [the actual Ward chain lift](ward-linking-comparison.md) to the actual torsion-free raw current bundle with label lattice \(I\), and to state input lattice \(U\). Its full restricted coordinate action makes the numerator divisible by three inside \(I\), including the nonprimary vacuum-label terms. The resulting chain lift proves that \(Z\) preserves the full nodal \(I\)-Ward boundary span. Merely checking that a central coefficient is divisible by three in \(S\) would not suffice, because \(I_0=3S\mathbf1\); the raw-bundle theorem supplies the stronger needed divisibility.

Finally,

\[
[X,Y]=3\mathcal L_{z^4/u^6},
\qquad [X,Z]=-\mathcal L_{z^4/u^6}.
\tag{9}
\]

The latter is another genuine global stress current. Thus on the actual nodal \(I\)-Ward coinvariant quotient \(\mathscr C_{\rm nod}\),

\[
\boxed{[X,Z]=0,\qquad X^3-X=3Z.}
\tag{10}
\]

In particular \(X\) is toral on \(\mathscr C_{\rm nod}/3\mathscr C_{\rm nod}\). For each fixed \(e\), \((X^3-X)^e\) vanishes on \(\mathscr C_{\rm nod}/3^e\mathscr C_{\rm nod}\). This is not an assertion that \(X^3=X\) on the full higher-torsion quotient or its unbounded completed dual.

## The next divided action survives

The actual vacuum value is

\[
\begin{aligned}
Z\mathbf1={}&2w_3+2L_{-3}L_{-2}\mathbf1+L_{-5}\mathbf1
+2L_{-2}^2\mathbf1\\
&+2L_{-4}\mathbf1+3L_{-3}\mathbf1+\omega,
\qquad w_3=L_{-2}^3\mathbf1/6.
\end{aligned}
\tag{11}
\]

Every term after \(2w_3\) lies in \(I\), since every ordinary Virasoro mode acts as zero on \(A/I\). Hence

\[
\boxed{Z\mathbf1=2\bar w_3\ne0\quad\text{in }A/I.}
\tag{12}
\]

The nonvanishing is actual:

\[
B(w_3,w_3)=\frac{\kappa(\kappa+4)(\kappa+8)}6
=32n(3n+1)(3n+2)\equiv n\pmod3,
\]

which is a unit. This agrees with the accepted Frobenius conformal quotient: \(Z\) restricts to twice the successor nodal Tate operator, since \(C_3=(\mathcal R_3-\nabla^2+\nabla)/2\) and the ordinary \(X\) acts as zero on \(A/I\).

The primal statement (12) must not be confused with a dual vacuum obstruction at the node. Formula (4) has only nonpositive original modes and no scalar on grade zero, so

\[
Z^\dagger v_\nu=0\qquad(Q=0).
\tag{13}
\]

The known successor-horizontal obstruction uses nonzero sewing order. Ordinary Ward invariance still does not impose \(Z^\dagger s=0\), and the normalizer construction neither supplies a full divided torus averaging action nor proves that nodal Ward invariants attain or annihilate the conformal line. No finite kernel certificate or ordinary global Ward solution is obtained here.
