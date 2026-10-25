# Cubic coordinate distribution

Author derivation, 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full. The first nonintegral pure-flow coefficient at three occurs for the \(L_{-3}\) flow in weight nine. Its actual integral replacement contains an essential \(L_{-9}\) term. The corrected state is the Frobenius translate of the divided cubic modulo the ordinary vacuum lattice. An exact coordinate chart determines the entire weight-nine coordinate lattice, and its Gram matrix has one unit line, six uniformly \(\kappa\)-unimodular directions, and the translated weight-eight discriminant line.

The accepted inputs are the [vacuum orbit equality and weight-eight coordinate chart](weight-eight-coordinate-glue.md), [actual ordinary row bound](low-grade-vacuum-lattice.md#actual-row-bound), and full supplied coordinate action. The calculations below are new distribution and state calculations, not an independent review or a VOA-family scan.

## The first nonintegral pure flow

Work over the coefficient DVR \(S\) above three, with

\[
c=24n,\qquad \kappa=12n,\qquad 3\nmid n.
\tag{1}
\]

Use the convention \(U(z+\epsilon z^{1-m})=1-\epsilon L_{-m}\). The characteristic-zero flow of \(z^{-2}\partial_z\) is

\[
z(1+3sz^{-3})^{1/3}
=z+sz^{-2}-s^2z^{-5}+\frac53s^3z^{-8}+O(s^4).
\tag{2}
\]

The coefficient \(5/3\) prevents using this as an integral coordinate family through its third parameter order. Instead retain the literal integral family

\[
g_{m,s}(z)=z+sz^{1-m},\qquad m\ge1,
\quad
Q_{m,r}=[s^r]U(g_{m,s}).
\tag{3}
\]

These are actual coordinate distributions on every supplied coordinate-stable lattice. No ordinary division of a torsion relation is used in their definition.

For a uniform calculation, let \(D_j=z^{1-jm}\partial_z\). The substitution logarithm of (3), through order three, is

\[
\log g_{m,s}
=sD_1+\frac{m-1}{2}s^2D_2
+\frac{(m-1)(5m-4)}{12}s^3D_3+O(s^4).
\tag{4}
\]

Indeed, write the coefficients of \(s^2D_2,s^3D_3\) as \(a,b\). Expanding the flow on \(z\), its second and third parameter coefficients are

\[
a+\frac{1-m}{2},
\qquad
b+\frac{a(2-3m)}2+\frac{(1-m)(1-2m)}6.
\]

Their vanishing gives (4). This logarithm is used over characteristic zero to compute the coefficients of the already integral family (3).

Put \(A=L_{-m}\), \(B=L_{-2m}\), and \(C=L_{-3m}\). Since \([A,B]=mC\), expansion and negative-mode PBW ordering give

\[
\boxed{
\begin{aligned}
Q_{m,1}&=-A,\\
Q_{m,2}&=\frac{A^2-(m-1)B}{2},\\
Q_{m,3}&=-\frac{A^3}{6}
+\frac{m-1}{2}BA
-\frac{(m-1)(m-2)}6C.
\end{aligned}}
\tag{5}
\]

All central terms are absent in this computation because every Lie mode is negative. The formula is independent of the central charge, although its actual integral action uses the supplied coordinate representation.

## An integral cubic defect in every mode

Define

\[
\varepsilon_m=
\begin{cases}
1,&3\mid m,\\
0,&3\nmid m,
\end{cases}
\qquad
b_m=\frac{(m-1)(m-2)+\varepsilon_m}{3}\in\mathbb Z.
\tag{6}
\]

Equation (5) is the following actual integral operator identity:

\[
\boxed{
\frac{L_{-m}^3-\varepsilon_m L_{-3m}}3
=-2Q_{m,3}+(m-1)L_{-2m}L_{-m}-b_mL_{-3m}.
}
\tag{7}
\]

The right side preserves every lattice preserved by the full coordinate distributions and ordinary Virasoro modes. Thus the left side is integral on those lattices, in every conformal weight. Its numerator vanishes modulo three:

\[
L_{-m}^3\equiv
\begin{cases}
L_{-3m},&3\mid m,\\
0,&3\nmid m.
\end{cases}
\pmod3.
\tag{8}
\]

This is the explicit integral lift of the restricted negative-vector-field identity. It distinguishes the modes divisible by three from the \(L_{-2}\) case. In particular, coordinate stability does not make every pure cube divided by \(3!\) an allowed state.

## The actual state in weight nine

For \(m=3\), equation (5) reads

\[
Q_{3,3}
=-\frac{L_{-3}^3}{6}+L_{-6}L_{-3}
-\frac{L_{-9}}3.
\]

Consequently the state

\[
\boxed{
v_9=\frac{L_{-3}^3\mathbf1+2L_{-9}\mathbf1}{6}
=-Q_{3,3}\mathbf1+L_{-6}L_{-3}\mathbf1
}
\tag{9}
\]

belongs to the actual coordinate lattice \(\mathcal B_c\). Also put

\[
u_9=L_{-3}w_3
=\frac{L_{-3}L_{-2}^3\mathbf1}{6},
\qquad
w_3=\frac{L_{-2}^3\mathbf1}{6}.
\tag{10}
\]

The corrected cubic is the divided translate of the already surviving Frobenius state, up to ordinary rows:

\[
\begin{aligned}
T^{[3]}w_3={}&v_9
+L_{-4}L_{-3}L_{-2}\mathbf1
+2L_{-7}L_{-2}\mathbf1\\
&+\frac12L_{-5}L_{-4}\mathbf1
+L_{-6}L_{-3}\mathbf1
+\frac12L_{-5}L_{-2}^2\mathbf1
+\frac92L_{-9}\mathbf1.
\end{aligned}
\tag{11}
\]

Every additional term lies in the ordinary vacuum lattice \(O_9\), hence in the actual radical row \(I\). Thus \(v_9\) and \(T^{[3]}w_3\) have the same class in the Frobenius conformal quotient. The \(L_{-9}\) correction is not a freely added normalization: it is forced by the integral coordinate family.

## Exact coordinate lattice in weight nine

Give the coefficient of \(z^{1-m}\) coordinate weight \(m\). Work over the finite free universal parameter ring obtained by discarding monomials of total coordinate weight greater than nine.

Use the integral \(m=2\) flow, the plain family \(g_{3,s}\), the flows

\[
f_m(s;z)=z(1+msz^{-m})^{1/m},
\qquad 4\le m\le9,
\tag{12}
\]

and translation. Order their coordinate factors so that their operators have descending negative-mode order, with translation rightmost. Only powers at most two occur in (12), with coefficients \(1,(1-m)/2\), so every required coordinate coefficient is integral at three. For \(g_{3,s}\), integrality is literal.

The ordinary coordinate coefficient of weight \(m\) is its new parameter with coefficient one, plus a polynomial in parameters of smaller weight. Recursively solving in increasing weight gives an integral inverse to this coordinate chart. This proves that the extracted orbit coefficient lattices agree, rather than only showing that the displayed states belong to the orbit.

The rightmost translation fixes the vacuum. The only nonordinary factors at weight nine are the fourth divided \(L_{-2}\) power, which cannot be combined with a mode of weight one after removing that translation, the third divided \(L_{-2}\) power followed by \(L_{-3}\), and the corrected third \(g_3\)-coefficient (5). Therefore

\[
\boxed{
(\mathcal B_c)_9=O_9+Sv_9+Su_9.
}
\tag{13}
\]

A basis is

\[
\begin{aligned}
e_1&=L_{-9}\mathbf1,&
e_2&=L_{-7}L_{-2}\mathbf1,&
e_3&=L_{-6}L_{-3}\mathbf1,\\
e_4&=L_{-5}L_{-4}\mathbf1,&
e_5&=L_{-5}L_{-2}^2\mathbf1,&
e_6&=L_{-4}L_{-3}L_{-2}\mathbf1,
\end{aligned}
\qquad v_9,\ u_9.
\tag{14}
\]

Relative to the ordinary PBW basis, its determinant is \(1/36\); the quotient by \(O_9\) has length \(2v_\varpi(3)\). In particular

\[
\frac{L_{-3}^3\mathbf1}{6}
=v_9-\frac13e_1\notin(\mathcal B_c)_9.
\tag{15}
\]

This is a coordinate-lattice exclusion. It does not exclude membership in a larger target projection lattice.

## Integral ordered distribution basis

There is a reusable form of the chart argument avoiding pure flows at arbitrary weight. Use the plain integral families \(g_{m,s}\) of (3) for every \(m\ge1\). At each finite total coordinate weight, their ordered composition map is again weighted triangular with diagonal one. It has an integral inverse at that weight. Passing coefficientwise through these compatible finite charts gives

\[
\mathcal B_c
=\operatorname{span}_S
\left\{
\prod_{m\ge2}^{\longleftarrow}Q_{m,r_m}\mathbf1:
r_m\ge0,\ \text{finitely many }r_m\ne0
\right\}.
\tag{16}
\]

Here the arrow means descending mode order. In the characteristic-zero PBW filtration,

\[
Q_{m,r}
=\frac{(-1)^r}{r!}L_{-m}^r
+\text{terms of strictly smaller PBW length}.
\tag{17}
\]

To see this, the logarithm of \(g_{m,s}\) has its coefficient of \(s^j\) proportional to the single mode \(L_{-jm}\). In the exponential, length \(r\) at parameter order \(r\) can only come from \(r\) copies of the first coefficient. Reordering negative modes only decreases length in commutator terms.

At fixed weight, the vectors in (16) consequently have distinct nonzero leading ordinary PBW monomials. The standing vacuum Virasoro summand has no additional characteristic-zero vacuum relation beyond \(L_{-1}\mathbf1=0\), so these vectors are independent and form an \(S\)-basis. Thus (16) supplies a finite, exact coordinate-lattice computation in every conformal weight, even where pure divided powers cease to be integral. It is not an identification with a naively divided universal enveloping lattice.

## Gram splitting

Every ordinary row in (14) belongs to the actual integral distribution orbit \(J\) of \(\omega\), so its pairing against \(\pi(A+C)\) lies in \(\kappa S\). The new cubic has

\[
\boxed{
B(v_9,v_9)=\frac{4\kappa}{3}
(8\kappa^2+54\kappa+127)\in S^\times,
}
\tag{18}
\]

and

\[
\begin{aligned}
B(u_9,u_9)&=\frac{\kappa}{3}
(2\kappa^3+42\kappa^2+280\kappa+651)\in\kappa S,\\
B(v_9,u_9)&=2\kappa(10\kappa+61)\in\kappa S.
\end{aligned}
\tag{19}
\]

All ordinary PBW row pairings with either state belong to \(\kappa S\). The state \(u_9=L_{-3}w_3\) itself belongs to the actual ideal \(I\), since \(\omega\in I\) and \(w_3\in A\). Hence \(B(u_9,\pi A)\subseteq\kappa S\); the inclusion \(C\subseteq3U\) gives the same bound against \(\pi C\). The unit state \(v_9\in A\) instead has integral pairing against \(\pi A\), and pairing in \(\kappa S\) against \(\pi C\). In addition,

\[
\kappa v_9,\ \kappa u_9\in O_9.
\tag{20}
\]

Therefore orthogonalizing an ordinary row against the unit line \(Sv_9\) changes it by an element of \(O_9\) with the same actual \(\kappa\)-pairing bound.

Put

\[
Q=8\kappa^2+54\kappa+127,\qquad
R=4200\kappa^2+6610\kappa-251.
\]

Both are units in \(S\). After splitting off \(Sv_9\), divide the remaining seven-dimensional Gram matrix by \(\kappa\), and call the result \(H_9\). Its determinant is

\[
\det H_9
=\frac{16384(3\kappa+23)(4\kappa-1)^3
(5\kappa+11)^5(7\kappa+34)^2(10\kappa+3)}
{3Q}.
\tag{21}
\]

The principal minor \(H_9^0\) on the six orthogonalized ordinary rows \(e_1,\ldots,e_6\) satisfies

\[
\boxed{
\det H_9^0
=\frac{8192(4\kappa-1)^2(5\kappa+11)^4
(7\kappa+34)R}{Q}\in S^\times.
}
\tag{22}
\]

Its reduction is \(-1\) modulo three. Orthogonalizing \(u_9\) against these six rows and \(v_9\) leaves a line of norm

\[
\frac{2\kappa(40n+1)(3\kappa+23)(4\kappa-1)
(5\kappa+11)(7\kappa+34)}R.
\tag{23}
\]

This line is precisely \(Tz\), where \(z\) is the [weight-eight discriminant vector](weight-eight-coordinate-glue.md#the-state-generator). Indeed, \(L_1v_9\) and every \(L_1e_i\) belong to the first six ordinary rows in weight eight, which are orthogonal to \(z\). Thus \(Tz\) is orthogonal to the seven preceding directions. The coefficient of \(u_9\) in \(Tz\) is one, because the coefficient of \(w_4\) in \(z\) is one. This identifies the orthogonalized vector, and

\[
B(Tz,Tz)=16B(z,z)
\tag{24}
\]

also follows from \(L_1z=0\), \(\operatorname{wt}(z)=8\).

The cubic unit line is a necessary new coordinate direction; it does not add a second discriminant direction. The only potentially nonunit factor after the displayed unit and \(\kappa\)-unimodular pieces is the inherited \(40n+1\). The companion [projected translation-glue theorem](projected-translation-glue.md) uses these actual row bounds and the reverse operator \(L_1/16\) to determine the target enlargement in weight nine. Its secondary-source conclusion requires that additional projected-lattice argument; the distribution basis alone does not prove source cancellation.

## Certificate

The [symbolic certificate](cubic-coordinate-distribution.py) verifies the general substitution logarithm and the PBW coefficient (5), the weight-nine state (11), its Gram values, and the determinant and minor in (21)–(22). It keeps \(\kappa\) symbolic and uses \(3\nmid n\) only for the stated unit reductions. Run it with the command shown in the certificate's opening documentation.

The all-weight lattice basis and integral chart inverse are proved above; they are not inferred from the finite Gram calculation.
