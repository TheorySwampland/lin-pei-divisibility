# The integral elliptic stress obstruction

The cyclic part of the cohomology relevant to the stress extension is completely explicit. On

\[
X=\overline{\mathcal M}_{1,1,R},
\]

where \(R\) is a characteristic-zero DVR above two or three, let \(\lambda\) be the Hodge line and let \(\nu\in H^1(X,\lambda^2)\) be the extended Hodge–de Rham class. Then

\[
12\nu=0,\qquad c_4\nu=c_6\nu=0,
\qquad
\operatorname{Ann}_R(\Delta^j\nu)=12R
\quad(j\geq0).
\tag{1}
\]

These assertions concern the indicated cyclic submodule; a calculation of all of \(H^1(X,\lambda^k)\) is unnecessary. The identities and the exact-annihilator argument below are author derivations, pending review.

## A universal integral representative

For a Weierstrass equation

\[
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6,
\]

use

\[
b_2=a_1^2+4a_2,\quad
b_4=2a_4+a_1a_3,\quad
b_6=a_3^2+4a_6.
\]

Under a strict Weierstrass change \(x\mapsto x+r\), \(y\mapsto y+sx+t\), the right-unit formulas give

\[
\delta b_2=12r.
\tag{2}
\]

Here \(\delta\) is the Čech or cobar differential, including the Hodge grading. The section \(\bar b_2\) therefore descends modulo twelve to a section of \(\lambda^2/12\lambda^2\). Its connecting image under

\[
0\longrightarrow\lambda^2
\xrightarrow{12}\lambda^2
\longrightarrow\lambda^2/12\lambda^2
\longrightarrow0
\tag{3}
\]

is \([r]=\nu\).

Devalapurkar identifies \([r]\) with the Hodge–de Rham extension class and extends the bundle from smooth elliptic curves to cubic curves, so this cocycle is defined over the compactification as well. Tensoring the Hodge–de Rham sequence by \(\lambda^{-1}\) puts it in the state-bundle convention

\[
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal H\otimes\lambda^{-1}
\longrightarrow\lambda^{-2}
\longrightarrow0.
\tag{4}
\]

See [Devalapurkar, *Hodge theory for elliptic curves and the Hopf element* \(\nu\), arXiv:1912.02548v1, §2 and Proposition 3.4](https://arxiv.org/html/1912.02548v1#S2). His full cubic-stack computation gives \(H^1(\mathcal M_{\mathrm{cub}},\lambda^2)=\mathbb Z/12\), but the argument here establishes the needed order directly on \(X\).

## An explicit annihilator

The integral invariant formulas

\[
c_4=b_2^2-24b_4,\qquad
c_6=-b_2^3+36b_2b_4-216b_6
\]

are recorded with the Weierstrass Hopf algebroid in [Bauer, *Computation of the homotopy of the spectrum tmf*, §3](https://msp.org/gtm/2008/13/gtm-2008-13-002s.pdf).

Define two literal integral polynomials

\[
h_6=\frac{b_2c_4+c_6}{12}
=b_2b_4-18b_6,
\tag{5}
\]

\[
h_8=\frac{b_2c_6+c_4^2}{12}
=-b_2^2b_4-18b_2b_6+48b_4^2.
\tag{6}
\]

Since \(c_4\) and \(c_6\) are invariant, equation (2) gives

\[
\delta h_6=c_4r,\qquad
\delta h_8=c_6r.
\tag{7}
\]

Consequently \(c_4\nu=c_6\nu=0\) already on the cubic stack, and hence also on \(X\). This establishes the product vanishing with an explicit integral cochain, without importing a spectral-sequence chart.

## Exact order on the compactification

The discriminant \(\Delta\) is invariant, so the Bockstein of

\[
\bar b_2\Delta^j\in
H^0(X,\lambda^{12j+2}/12\lambda^{12j+2})
\]

is \(\Delta^j\nu\). It is killed by twelve.

Suppose that \(a\Delta^j\nu=0\) for some \(a\in R\). Exactness of the Bockstein sequence then gives an integral modular form

\[
G\in H^0(X,\lambda^{12j+2})
\]

whose reduction modulo twelve is \(a\bar b_2\Delta^j\).

Use the minimal integral Tate Weierstrass equation

\[
y^2+xy=x^3+a_4(q)x+a_6(q).
\]

In its invariant-differential frame, \(b_2=1\). Consequently

\[
\frac{G(q)}{\Delta(q)^j}\equiv a\pmod{12R((q))}.
\tag{8}
\]

The quotient \(G/\Delta^j\) is a weight-two weakly holomorphic modular form with no possible pole away from the cusp. Its associated differential has no residue away from that cusp. The residue theorem therefore gives

\[
\operatorname{CT}\frac{G}{\Delta^j}=0.
\tag{9}
\]

Taking the constant coefficient of (8) yields \(a\in12R\). This proves the exact annihilator in (1), including for a ramified DVR. At the prime two the cyclic obstruction has annihilator \(4R\), and at three it has annihilator \(3R\), since the complementary factor is a unit.

The use of the minimal Weierstrass Tate equation avoids a frame ambiguity. On the torsor of Hodge splittings, a common quasimodular frame has \(b_2(q)=E_2(q)\), as in Devalapurkar's Remark 4.6. These are different splittings. They agree modulo twelve because

\[
E_2(q)=1-24\sum_{m\ge1}\sigma_1(m)q^m\equiv1\pmod{12}.
\]

Neither frame identifies a global integral splitting of (4).

## The obstruction after the vacuum pushout

Let \(\mathcal E_n\) be the rank-two extension of \(\lambda^{-2}\) by \(\mathcal O_X\) with class \(n\nu\), up to an immaterial overall sign from the coordinate convention. If

\[
f\in H^0(X,\lambda^{12n}),
\]

then applying \(\operatorname{Hom}(-,\lambda^{12n})\) to its defining sequence gives an exact segment

\[
H^0(X,\mathcal E_n^\vee\otimes\lambda^{12n})
\longrightarrow H^0(X,\lambda^{12n})
\xrightarrow{\partial_n}
H^1(X,\lambda^{12n+2}),
\tag{10}
\]

with

\[
\partial_n(f)=nf\nu.
\tag{11}
\]

Thus an integral map \(\mathcal E_n\to\lambda^{12n}\) restricting to \(f\) on the vacuum exists exactly when \(nf\nu=0\).

Write the integral weight-\(12n\) form in the standard triangular basis

\[
f=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i.
\tag{12}
\]

The explicit cochain (5) kills every term with \(i<n\). Equations (1) and (11) therefore give

\[
\boxed{
nf\nu=na_n\Delta^n\nu,
\qquad
nf\nu=0\iff na_n\in12R.
}
\tag{13}
\]

For the normalized VOA form \(f=\Delta^nZ_V\), the coefficient \(a_n\) is the constant term of the polynomial \(Z_V=P_V(j)\). For \(r>0\), one has \(\operatorname{CT}j^r\in24\mathbb Z\): put \(F=\prod_{m\ge1}(1-q^m)^{-1}\), use \(c_4\equiv1\pmod{24}\), and observe

\[
\operatorname{CT}j^r\equiv[q^r]F^{24r}
=24[q^{r-1}]F^{24r-1}F'\equiv0\pmod{24}.
\]

Thus \(a_n\equiv D\pmod{24R}\), with \(D=\dim V_n\). Hence

\[
nf\nu=0\iff nD\in12R.
\tag{14}
\]

This is a concrete geometric lift criterion. It is not evidence that the lift exists for every VOA.

When \(na_n\in12R\), a literal integral coboundary realizing the lift is

\[
h_{n,f}
=n\sum_{i=0}^{n-1}a_i c_4^{3(n-i)-1}\Delta^i h_6
+\frac{na_n}{12}b_2\Delta^n,
\qquad
\delta h_{n,f}=nf r.
\tag{15}
\]

Thus the geometric sufficiency does not require an existence argument beyond these explicit polynomials. The last summand is exactly where the target divisibility is used.

## The distinction from a canonical VOA map

The universal extension itself splits exactly when \(n\in12R\), because \(\nu\) has annihilator \(12R\). Requiring that splitting would ignore the actual vacuum form and would be too strong. The pushout criterion (13) is the relevant one.

When an integral lift in (10) exists, the collection of lifts is a torsor under

\[
H^0(X,\lambda^{12n+2}).
\]

Adding such a modular correction is therefore a freedom after the obstruction has vanished; it cannot make a nonzero obstruction vanish. In particular, a primary correction with zero selected critical constant can alter an already defined lift without changing (14).

The accepted primal source supplies a map from the bundle generated by \(\mathbf1\) and \(\omega\). In that unscaled bundle the extension is \(12n\nu=0\). Dividing the stress generator by twelve replaces this split class by \(n\nu\), exactly where the new integral lift condition appears. A construction of the source bundle or its rational one-point map does not provide the missing integral extension across this change of lattice.

The next useful VOA input would be a natural map from the actual full-current source to a complex or bundle that gives a nullhomotopy of \(nf\nu\), or equivalently an integral map in (10) with its vacuum component fixed to \(f\). Merely choosing a quasimodular refinement, splitting after inverting six, or adding a modular primary term does not produce that nullhomotopy.
