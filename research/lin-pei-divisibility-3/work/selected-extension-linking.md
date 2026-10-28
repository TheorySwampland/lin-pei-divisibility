# A physical rank-one linking carrier for the selected extension

Research date: 2026-10-28. At a prime where \(n\) is a unit, the actual refined grade-two lattice, with the original selected weighting \(nB\), has a canonical integral orthogonal summand of norm twelve. The complete corrected OPE chain map projects to its scalar Gram complex by \(X\mapsto n\operatorname{Tr}X\). Its original identity mark is exactly \(nD\bmod12\). This gives the selected scalar extension a source-compatible quadratic linking presentation, rather than an abstract chosen form.

The resulting rank-one carrier is not a scalar quotient of the whole selected state module: actual divided Möbius operators prevent any finite-weight quotient retaining \(\omega/12\). A holomorphic pairing must therefore be transported through the full residue complex and the actual coefficient pushout. The companion [selected duality calculation](selected-extension-duality.md) constructs those coefficient adjoints and identifies their remaining normalization difference. No marked null-bordism or vanishing theorem is proved. The new deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The source remains the character-preserving arithmetic representative with its full-coordinate integral seed. The finite sphere residue complex retains diagonal poles, both endpoint actions and every Hasse relation. No unmarked metabolicity or perfect critical order is substituted for the selected problem.

## The selected extension and its scalar basis

The accepted [selected residue construction](selected-dual-residue.md#the-bockstein-extension-and-its-torsion) gives the actual extension

\[
0\longrightarrow Ru\longrightarrow
\mathcal E_m=\frac{Ru\oplus Rz}{(12z-mu)}
\longrightarrow R/12R\longrightarrow0,
\qquad m=nD.
\tag{1}
\]

Its class is \(m\bmod12R\), with the normalization fixed by

\[
\Lambda_{n,N}(f)=[q^n](P(q)f),\qquad
P(0)=1,\quad [q^n]P=D.
\tag{2}
\]

The original vacuum maps to \(Du\), not to \(u\). This is retained below. The scalar basis \(u\) is the coefficient-pushout basis; it is not assigned the VOA vacuum pairing.

Use the same full-coordinate seed refinement

\[
S=(S^{\mathrm{old}}\cap\operatorname{Vir}(\omega))+12S^{\mathrm{old}},
\qquad M=S_2=R\omega+12S^{\mathrm{old}}_2.
\tag{3}
\]

Then \(e=\omega/12\in M^\#\), and the actual bounded module is

\[
L_e=S+\frac1{12}I_\omega,\qquad E_e=L_e/S,\qquad 12E_e=0.
\tag{4}
\]

The complete trace state and its physical normalization are

\[
\tau=\frac D{12}\omega,\qquad
B(\tau,a)=\operatorname{Tr}_{S_n}o(a),\qquad
B(\omega,\omega)=12n.
\tag{5}
\]

## An integral physical rank-one summand

Assume throughout this construction that \(n\in R^\times\). Put

\[
B_{\mathrm{sel}}=nB,\qquad
h=\frac{\omega}{n},\qquad
p(x)=\frac{B(\omega,x)}{12}.
\tag{6}
\]

The form in (6) is exactly the original selected quadratic weighting, not a new perfect pairing. Since \(x=r\omega+12s\) in (3),

\[
p(x)=nr+B(\omega,s)\in R.
\tag{7}
\]

Moreover,

\[
B_{\mathrm{sel}}(h,h)=12,\qquad
p(h)=1,\qquad
B_{\mathrm{sel}}(h,x)=12p(x).
\tag{8}
\]

Hence the projection \(x\mapsto p(x)h\) is integral and orthogonal, and

\[
\boxed{(M,nB)=(Rh,\langle12\rangle)\perp(\ker p,nB).}
\tag{9}
\]

All maps in (9) come from the original conformal state and its actual vacuum pairing \(L_2x=B(\omega,x)\mathbf1\). No Lagrangian, splitting of a perfect critical order, or nonphysical dual is chosen.

The trace mark is entirely in this summand:

\[
\boxed{\tau=\frac{m}{12}h,\qquad m=nD.}
\tag{10}
\]

Since multiplication by the unit \(n\) does not change \(M^\#\), (9) splits the actual selected discriminant. Its scalar summand is

\[
A_{\mathrm{sc}}=R/12R,\qquad
b_{\mathrm{sc}}(\bar a,\bar b)=\frac{ab}{12}\pmod R,\qquad
q_{\mathrm{sc}}(\bar a)=\frac{a^2}{24}\pmod R.
\tag{11}
\]

The formula is well defined: replacing \(a\) by \(a+12r\) changes \(a^2/24\) by \(ar+6r^2\in R\). Its linking form is nonsingular. This is the standard discriminant construction of the actual even rank-one lattice in (9); compare [Deloup–Massuyeau, arXiv:math/0301040v3, §2.2](https://arxiv.org/html/math/0301040v3).

Under (11), the physical mark is \(\bar m\), with

\[
q_{\mathrm{sc}}(\bar m)=\frac{n^2D^2}{24}\pmod R.
\tag{12}
\]

The unit premise includes the unresolved odd-\(n\) dyadic branch and every nontrivial ternary branch. At two, the remaining \(v_2(n)=1\) case is already covered by the target if the weaker integral \(\mathcal T_2\) premise is established. No division by a nonunit \(n\) is made here.

There is also an unscaled presentation retaining \(B\) on \(n\) literal copies: in \(M^{\oplus n}\), the vector \((\omega,\ldots,\omega)/n\) has norm twelve and its integral orthogonal projection is
\[
(x_1,\ldots,x_n)\longmapsto\frac1{12n}\sum_iB(\omega,x_i).
\]
The diagonal trace mark again equals \(m/12\) times that vector. Formula (9) is the more economical one-copy realization of the same selected weighting.

## Split maps of the actual Gram complexes

Let \(\beta_{\mathrm{sel}}:M\to M^*\) be \(nB\), and let

\[
\mathcal K_{12}=[R\xrightarrow{12}R]
\tag{13}
\]

be the homological scalar Gram complex in degrees one and zero. Its integral maps to and from the physical complex \([M\xrightarrow{\beta_{\mathrm{sel}}}M^*]\) are

\[
i_1(1)=h,\quad i_0(1)=p,\qquad
j_1=p,\quad j_0(\varphi)=\varphi(h).
\tag{14}
\]

They satisfy

\[
\beta_{\mathrm{sel}}i_1=12i_0,\qquad
j_0\beta_{\mathrm{sel}}=12j_1,\qquad ji=I.
\tag{15}
\]

Thus (13) is an actual integral orthogonal direct summand of the physical symmetric presentation, with its basis and normalization fixed. The symmetric presentation supplies the linking form (11); it is stronger input than an ordinary determinant or a bare dual complex.

The original complete OPE source is

\[
F_n=[P\otimes P\xrightarrow{\mu}\operatorname{End}(P)],
\qquad P=S_n,\qquad
\mu(u\otimes v)(w)=uB(v,w).
\tag{16}
\]

Its [complete chain map](integral-nodal-source.md#the-complete-ope-chain-map) has

\[
f_0(X)(a)=\operatorname{Tr}(Xa_1),
\]

\[
f_1(u\otimes v)=
(-1)^n\sum_{j,k\ge0}(-1)^j
(L_1^{[k]}u)_{2n-j-k-3}L_1^{[j]}v,
\qquad \beta f_1=f_0\mu.
\tag{17}
\]

The selected map to the weighted Gram complex is \((nf_0,f_1)\). Composing it with (14) gives a completely explicit integral scalar chain map:

\[
\boxed{
\Psi:F_n\longrightarrow\mathcal K_{12},
\qquad
\Psi_0(X)=n\operatorname{Tr}(X),\qquad
\Psi_1(u\otimes v)=\frac n{12}B(u,v).
}
\tag{18}
\]

To verify (18), use \(o(h)|_{P}=I\) in degree zero. In degree one,

\[
p(f_1(u\otimes v))
=\frac1{12}B(\omega,f_1(u\otimes v))
=\frac n{12}\operatorname{Tr}\mu(u\otimes v)
=\frac n{12}B(u,v).
\]

The final fraction is integral because the left side is integral by (7) and (17). In particular, this source calculation proves \(B(P,P)\subset12R\) for this specified refinement when \(n\) is a unit. It does not assume that the divided pairing is perfect.

The chain identity is literal:

\[
12\Psi_1=\Psi_0\mu,\qquad
\boxed{\Psi_*[I_P]=m\bmod12R.}
\tag{19}
\]

For \(D>0\), the trace map on the finite free module \(P\) is surjective, so (18) gives a bounded quotient of the actual critical node torsion onto \(R/12R\). No canonical section of that trace quotient is asserted. The original identity mark, rather than a chosen trace-one projector, is retained in (19).

For a general source endomorphism the physical OPE state can also have a component in \(\ker p\). The scalar linking summand does not discard that component by fiat. It vanishes for the distinguished identity because of the actual trace-state identity (5), giving (10). Hence the selected quadratic value is fully carried by (11), while unrelated OPE states need not be.

## The relation with the actual scalar pushout

The Bockstein associated with (13) identifies

\[
\operatorname{Ext}^1_R(R/12R,R)\simeq R/12R.
\]

The element \(m\) gives precisely the presentation (1), with rational lift \(z\mapsto m/12\). Under the physical linking normalization (11),

\[
b_{\mathrm{sc}}(\bar m,\bar1)=\frac m{12}\pmod R,
\qquad
q_{\mathrm{sc}}(\bar m)=\frac{m^2}{24}\pmod R.
\tag{20}
\]

Thus the selected extension has a physically normalized secondary quadratic value, not just a freely assigned square of its scalar residue.

This comparison does not identify \(u\) with the VOA vacuum. In the physical summand, \(i_0(1)=p\) is a grade-two functional and \(i_1(1)=h\) is a grade-two state. In the current construction, \(u\) is the coefficient-pushout basis and the original vacuum maps to \(Du\), as in (2). The shared normalization is the actual trace image (19) and the actual coefficient image
\[
\Lambda_{n,N}\overline\pi_{N,e}([e])=m\bmod12R.
\]
No comparison of every chain in the two sources is inferred solely from equality of these marked images.

The remaining holomorphic problem is consequently a marked null-bordism or equivalent relation for \(\bar m\) compatible with (14), (18), and the full current pushout. Orthogonal splitting (9) does not prove that this element is isotropic.

## The scalar summand cannot replace the whole state module

The physical rank-one summand is a quadratic-lattice statement. It cannot be promoted to a finite-weight scalar quotient of the selected \(S\)-module \(E_e\).

The actual state \(e=\omega/12\) is quasiprimary of conformal weight two. The divided \(\mathfrak{sl}_2\) identity gives

\[
\boxed{
L_1^{[a]}T^{[a]}e=\binom{a+3}{3}e
\qquad(a\ge0).
}
\tag{21}
\]

It follows by applying the ordinary relation
\(L_1^aT^ae=a!(4)_ae\) and retaining the divided operators already defined over the integral seed. In particular,

\[
L_1^{[4]}T^{[4]}e=35e.
\tag{22}
\]

Since \(35\) is a unit at both relevant primes, a graded Hasse-compatible quotient that kills grade six but retains grade two cannot retain \(e\).

There is a stronger uniform statement. Choose \(a\) arbitrarily large and divisible by \(36\). Then
\[
\binom{a+3}{3}=\frac{(a+1)(a+2)(a+3)}6
\]
is a unit at both two and three: the numerator has exactly one factor of two and exactly one factor of three. A quotient supported in finitely many conformal grades kills \(T^{[a]}e\) for sufficiently large such \(a\), hence kills \(e\) by (21). Because \(E_e\) is generated by \(e\) under the retained modes and Hasse operators,

\[
\boxed{\text{Every finite-weight graded Hasse-compatible quotient of }E_e
\text{ is zero}.}
\tag{23}
\]

This does not obstruct finite generation, finite presentation, or finite homology after full current reduction. It excludes the specific shortcut of replacing the cyclic selected module by its grade-two quadratic summand before that reduction.

## The physical sphere trace is not already a cyclic orientation

The exact sphere residue differential is

\[
d[a;r;\varphi;v]
=\varphi\otimes a_rv-(\varphi\circ a_r)\otimes v.
\tag{24}
\]

For the actual state \(h=\omega/n\), define the physical observation

\[
F_h(\varphi\otimes v)=\varphi(o(h)v).
\]

Its complete boundary value is

\[
\boxed{
F_hd[a;r;\varphi;v]
=\frac{\operatorname{wt}a-r-1}{n}\,\varphi(a_rv).
}
\tag{25}
\]

This uses the actual commutator with \(L_0/n\). On the original critical sphere primitive \(dh_n=c_n-Dc_0\), it gives \(F_h(dh_n)=D\). Multiplication by the selected factor \(n\) returns \(m\).

The ordinary evaluation trace \(\varphi\otimes v\mapsto\varphi(v)\) annihilates (24), but has the same value \(D\) on \(c_n\) and \(Dc_0\). Subtracting a scalar multiple of that evaluation, as in the ordinary-to-cylinder shift, cannot change (25). Therefore the trace defining the scalar physical summand is not already a closed cyclic orientation on the sphere complex. Its Ward contact must be part of any relative Calabi–Yau comparison.

The [finite sphere presentation](finite-sphere-period-saturation.md) gives a genuine finite torsion module \(H_1\) and its evaluation linking dual, obtained from the transpose of actual residue relation rows. That construction pairs \(H_1\) with a derived dual torsion module; it does not identify the two by the physical form. The conformal vacuum \(L_0\)-defect in that source is also distinguished from imposing strict physical grading on a torsion-coefficient extension. Passing to the strict-grading quotient does not by itself provide the selected evaluator on an added boundary.

A quadratic linking pairing from a symmetric or relative Calabi–Yau chain structure requires the corresponding duality map and its chain homotopies, not only finite torsion homology. This is the distinction formalized in [Ranicki, *Algebraic Poincaré cobordism*, §§3–4](https://www.maths.ed.ac.uk/~v1ranick/papers/algpoinc.pdf). No such full self-duality of this sphere residue complex is assumed here.

## A quadratic map from an actual finite current presentation

When a finite presentation of the actual selected current coinvariant is available, the scalar quadratic structure above has a concrete presentation-level pullback. The parallel [coherence construction](cofinite-selected-evaluation.md) supplies, under its exact seed hypotheses, a finite actual relation matrix

\[
F_1\xrightarrow{\mathcal R}F_0\longrightarrow H_0\longrightarrow0,
\]

the actual selected row \(r:F_0\to R/12R\), and the original insertion column \(v_e\), with

\[
r\mathcal R=0,\qquad r(v_e)=m\bmod12R.
\tag{26}
\]

At three, its finite-presentation theorem retains the stated full \(C_2\) hypothesis on the exact seed. That hypothesis is not silently added to the universal VOA problem here.

Choose an integral lift \(\widetilde r:F_0\to R\). Since (26) holds, there is an integral row \(c:F_1\to R\) such that

\[
\widetilde r\mathcal R=12c.
\]

Therefore

\[
\boxed{
(c,\widetilde r):[F_1\xrightarrow{\mathcal R}F_0]
\longrightarrow[R\xrightarrow{12}R]
}
\tag{27}
\]

is an actual integral chain map. If the lift changes to \(\widetilde r+12a\), then \(c\) changes to \(c+a\mathcal R\). The degree-zero-to-degree-one map \(a\) is the explicit chain homotopy between the two maps (27). Thus the homotopy class retains the actual coefficient row without depending on a lift convention.

Pulling back (11) gives a quadratic function on the actual relation quotient:

\[
\boxed{
q_r([v])=\frac{(\widetilde r v)^2}{24}\pmod R,
\qquad
b_r([v],[w])=\frac{(\widetilde r v)(\widetilde r w)}{12}\pmod R.
}
\tag{28}
\]

Replacing \(v\) by \(v+\mathcal R y\) changes its numerator through \(\widetilde r v\mapsto\widetilde r v+12cy\), and hence changes the quadratic value by
\((\widetilde r v)cy+6(cy)^2\in R\). The same calculation proves independence of the lift. The original insertion has

\[
q_r([v_e])=\frac{m^2}{24}\pmod R.
\tag{29}
\]

This gives a source-compatible secondary quadratic operation on the finite current presentation, using the physical normalization (9) rather than choosing an unrelated rank-one form. It can be degenerate, and it supplies no assertion that (29) vanishes. The two-term presentation is not declared quasi-isomorphic to the entire derived current complex: higher homology and the actual maps to it remain present. The selected degree-zero row and its Bockstein are the data transported by (27).

## The actual coefficient dual and the remaining comparison

The companion [selected extension duality note](selected-extension-duality.md) constructs the literal dual current map and the dual of (1). The latter still has connecting map \(m\bmod12R\); duality does not split the selected extension.

Its positive coefficient result is especially relevant. At the minimal cutoff \(A_n=R[q]/(q^{n+1})\),

\[
B_{\Lambda}(f,g)=[q^n](P(q)fg)
\tag{30}
\]

is a perfect symmetric Frobenius pairing. The actual scalar functional \(\Lambda=\Lambda_{n,n}\) has adjoint \(\Lambda^\dagger(1)=1\), whereas its section \(j=q^n\) has adjoint equal to constant coefficient. These are different retractions, and

\[
B_{\Lambda}(1,1)=D,\qquad
B_{\Lambda}(1,j)=1,\qquad B_{\Lambda}(j,j)=0.
\tag{31}
\]

Thus even this available perfect coefficient pairing does not identify the normalized external scalar \(u\) with the actual vacuum unit. At larger cutoff the literal dual lies in the complementary jet polarization, with explicitly different cutoff transport.

There is an additional concrete dyadic quadratic carrier inside these coefficient data. Suppose \(R\) lies over two, \(n\) is odd and \(D\) is even. On the actual plane \(C=R\mathbf1\oplus Rj\subset A_n\), the form (30) has matrix

\[
G_C=\begin{pmatrix}D&1\\1&0\end{pmatrix}.
\tag{32}
\]

It is even and unimodular. Give \(C\) the even lattice form \(2G_C\). Its discriminant is \((\tfrac12 C)/C\), with its actual half-vacuum mark \(v=\mathbf1/2+C\), and

\[
Q_C(v)=\frac D4\pmod R,
\qquad
\frac{n^2D^2}{24}-\frac D4\in R.
\tag{33}
\]

For the last assertion, if \(4\mid D\) both terms are dyadically integral. If \(D=2d\) with \(d\) odd, the difference is \(d(n^2d-3)/6\), which is dyadically integral. Hence this specified coefficient plane retains the same residual secondary class.

Its normalization is visible without choosing a new pairing: \(w=\mathbf1-(D/2)j\) and \(j\) are isotropic for \(G_C\), with \(B_\Lambda(w,j)=1\), while the original unit is \(w+(D/2)j\). Thus the actual vacuum mark retains precisely the parity of \(D/2\). The unmarked hyperbolic description supplies no vanishing. A map from the physical summand (9) to this coefficient discriminant preserving the full current source is still required; (33) alone is not that map. In particular, the half-vacuum mark here is not identified with the external coefficient basis \(u\).

The source data now include the physical self-dual scalar presentation (13)–(19), the finite current quadratic pullback (27)–(29) where the stated finite-presentation hypothesis is available, the genuine derived dual current class, and the perfect minimal-cutoff coefficient pairing (30). The missing construction must compare them while preserving (2), the full state module (4), and the Ward contact (25). Such a relative quadratic comparison might force the marked scalar to be null; none is obtained merely by orthogonal splitting, by dualizing (1), or by choosing a self-duality on its generic one-dimensional middle term.

The useful next task is therefore a pairing-compatible map between the actual finite sphere residue data and the physical scalar summand, together with its specified current-coefficient pushout. The rank-one carrier and the coefficient adjoints make that problem concrete, but do not resolve the universal divisibility proposition.
