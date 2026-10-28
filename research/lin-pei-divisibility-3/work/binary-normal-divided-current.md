# The binary divided normal column and its coefficient cone

Thirteenth-batch author derivation, 2026-10-28; awaiting independent review. The entry and input boundary were read in full. The actual \(Q_8\) separating family, its finite Hodge frame, and the bounded second family Hasse column are accepted inputs. They are not rechecked.

The complete normal-order-four column has a further actual division inside the original selected module:

\[
\mathcal C_4(b)\in2L_e,\qquad 2\mathcal C_4(b)\in S.
\]

Consequently \(q_b=\mathcal C_4(b)/2\) gives a specified four-torsion class in the original coefficient quotient \(E_e=L_e/S\), with coefficient boundary \(4q_b=2\mathcal C_4(b)\). Its original relative evaluator retains the selected half-class for \(n\equiv2\pmod4\). Ordinary reduction of \(\mathcal C_4\) into \(L_e/2L_e\) deletes this data.

This note derives the literal state expression and retains the \(Q_8\) \(r\)- and \(r^2\)-components, central involution, scalar endpoint, and original normalization. No scalar genus-two evaluator, general ordinary Hasse action, new integral vertex order, or arithmetic vanishing is assumed.

## Accepted actual source

Work over the selected dyadic DVR \(R\), with

\[
e=\omega/12,\qquad L=L_e=S+\frac1{12}I_\omega
\subseteq S^\#\cap\frac1{12}S,\qquad E=L/S.
\]

Use the actual elliptic chart and meromorphic Ward lift of [dyadic-separating-current-jet.md](dyadic-separating-current-jet.md):

\[
E_b:\ y^2+bxy+y=x^3,\quad
\Delta=b^3-27,\quad
\nabla_b=\partial_b+N(b)+h(b),
\]
\[
K(b)=-9/\Delta,\qquad h(b)=12nb^2/\Delta,\qquad
\nabla_b\mathbf1=K\omega+h\mathbf1.
\]

The particular bounded family coefficient is
\[
\mathcal H_2(b)=\nabla_b^2\mathbf1/2\in L,
\]
and the complete displacement column is
\[
\mathcal C_4(b)=\Delta^2\mathcal H_2(b)+b^2\nabla_b\mathbf1.
\]
The second term is retained even where its selected evaluated coefficient vanishes.

## The exact column and its further division

Put \(A=L_{-2}^2\mathbf1\). The accepted local component
\[
H(z)=\frac{9xz+5b^2z+6bz/x-6b}{\Delta}
\]
gives, on the particular states of weight at most two,
\[
N(b)=\frac{-9L_{-2}+15bT-5b^2L_0+9L_1+3bL_2+\cdots}{\Delta}.
\tag{1}
\]
The omitted positive modes annihilate those inputs. The scalar phase \(h\) remains, so
\[
\boxed{\nabla_b\omega
=\frac{-9A+15bT\omega+(12n-10)b^2\omega+36nb\mathbf1}{\Delta}.}
\tag{2}
\]

Substitution into the complete accepted \(\Delta^2\mathcal H_2\), followed by the required \(b^2\nabla_b\mathbf1\) term, gives the literal state expression
\[
\boxed{
\begin{aligned}
\mathcal C_4(b)={}&\frac{81}{2}A-\frac{135b}{2}T\omega\\
&+b^2\left(\frac{117-216n}{2}-\frac9\Delta\right)\omega
+\Gamma(b)\mathbf1,
\end{aligned}}
\tag{3}
\]
where
\[
\Gamma(b)=-486nb+(72n^2-6n)b^4+\frac{12nb^4}{\Delta}\in2R[[b]].
\tag{4}
\]
Every positive-weight summand in (3) is in \(2L\): \(A/2=6L_{-2}e\), \(T\omega/2=6Te\), and \(\omega/2=6e\). Therefore
\[
\boxed{\mathcal C_4\in2L[[b]],\qquad 2\mathcal C_4\in S[[b]],\qquad
q_b:=\mathcal C_4/2\in L[[b]].}
\tag{5}
\]
This membership is established before reduction, not by dividing a congruence.

Its primal coefficient boundary and selected reduction are
\[
\boxed{4q_b=2\mathcal C_4(b)\equiv A+bT\omega+b^2\omega\pmod{2S},}
\tag{6}
\]
\[
\boxed{
q_b\equiv d_2+T^{[2]}e+bTe+b^2e+nb(1+b^3)\mathbf1\pmod{2L},
\quad d_2=\frac{A-L_{-4}\mathbf1}{4}.}
\tag{7}
\]
The derivative and vacuum terms remain. For \(n\equiv2\pmod4\), the last coefficient vanishes modulo two, but the original half-valued observation does not consequently vanish.

## A genuine coefficient class of order four

The class \(\eta_q=[q_b]\in E[[b]]\) is killed by four. Its original coefficient boundary is
\[
\boxed{
E[4]=\operatorname{Tor}_1^R(E,R/4R)\longrightarrow S/4S,\qquad
\eta_q\longmapsto4q_b=2\mathcal C_4(b)\pmod{4S}.}
\tag{8}
\]
This uses \(0\to S\to L\to E\to0\), with the actual inclusion.

At \(b=0\), this coefficient class has exact order four for every target:
\[
q_0=\frac{81}{4}A.
\tag{9}
\]
On the nonzero grade-three vacuum-Virasoro line \(K\,T\omega\), the exact operator
\[
o(A)=L_0^2+2L_0+2\sum_{j\geq1}L_{-j}L_j
\]
has eigenvalue
\[
9+6+2(4+2c)=23+4c=23+96n.
\tag{10}
\]
Only return modes \(j=1,3\) contribute. Thus \(o(81A/4)\) and \(o(81A/2)\) have nonintegral dyadic eigenvalues. If either state belonged to a full mode-closed integral order with finite grades, its zero mode would preserve the intersection of that order with this rational invariant line, forcing the eigenvalue to be integral. Neither belongs to \(S\), whereas \(81A\in S\).

This is a finite actual-state test, not a family survey. It proves the coefficient order, not an injection into full current homology. Genuine current relations may still affect the class. Ordinary reduction of \(\mathcal C_4\) in \(L/2L\), where it is zero by (5), loses precisely this coefficient information.

## Original relative evaluation

The original Ward evaluator satisfies
\[
\sigma(\mathcal C_4)
=\Delta^2D_b^{[2]}f(E_b)+b^2f'(E_b)\in R[[b]].
\tag{11}
\]
Consequently \(\sigma(q_b)\in\frac12R[[b]]\). The numerator map
\[
\operatorname{num}_4:(4^{-1}R)/R\longrightarrow R/4R,\qquad
[u/4]\longmapsto u\bmod4R
\tag{12}
\]
takes its original relative evaluation to
\[
\boxed{\operatorname{num}_4[\sigma(q_b)]
=2\sigma(\mathcal C_4)\pmod{4R}.}
\tag{13}
\]
The image lies in \(2R/4R\). Its canonical division-by-two map to \(R/2R\) recovers \(\sigma(\mathcal C_4)\bmod2R\); this is not division of a zero class inside \(K/R\).

After the first original elliptic vacuum is contracted, the \(b^4\) coefficient is
\[
\boxed{2\left(\binom n2+n\right)a_n^2\pmod4.}
\tag{14}
\]
On \(n\equiv2\pmod4\), this is \(2\binom n2a_n^2\), and its image in \(R/2R\) is \((n/2)a_n^2\). The additional \(n\) term is the first-derivative contribution already retained in \(\mathcal C_4\); it must not be deleted before restricting to this branch. The odd units from the fixed discriminant frame are retained in (11). This locates the active branch in an actual modulo-four coefficient column although the geometric \(Q_8\) action presently used below is over the residue field.

## A bounded third vacuum jet with its half

Write
\[
H_1=\nabla_b\mathbf1,\qquad
H_2=\nabla_b^2\mathbf1/2,\qquad
H_3=\nabla_bH_2/3=\nabla_b^3\mathbf1/6.
\tag{15}
\]
The first expression for \(H_3\) proves membership in \(L[[b]]\), since three is a unit and the original connection preserves \(L\). No ordinary Hasse action on every module is assumed.

There is stronger actual divisibility:
\[
\boxed{H_1\in4L,\qquad H_2\in2L,\qquad H_3\in2L.}
\tag{16}
\]
The first follows from \(H_1=K\omega+h\mathbf1\). The second follows from
\(\Delta^2H_2=\mathcal C_4-b^2H_1\), using (5). The third follows by applying \(\nabla_b/3\). Thus
\[
\boxed{\widehat H_3:=H_3/2\in L[[b]].}
\tag{17}
\]
The accepted complete third-jet formula gives
\[
\widehat H_3|_{b=0}
=\frac{L_{-2}^3\mathbf1}{324}
-\frac2{81}T\omega-\frac n3\mathbf1,
\tag{18}
\]
including its scalar endpoint, and
\[
\sigma(\widehat H_3)|_{b=0}
=\frac{(-27)^{n-1}}2\left(n a_n-13824a_{n-1}\right).
\tag{19}
\]
For \(n\equiv2\pmod4\), it is integral and reduces to
\[
\boxed{\sigma(\widehat H_3)|_{b=0}=(n/2)a_n\pmod2.}
\tag{20}
\]
The same value is constant modulo two on the boundary truncated modulo \(b^8\). Terms below the terminal modular coefficient begin beyond that degree modulo four. The other third Hasse coefficients of \((1+b^3)^n\) have factors \(20\) or \(84\), still even after taking the half in (17). This is an integral calculation before reduction, not an iteration of a reduced derivative.

## Complete parameter displacement through normal order six

Use the established finite geometric base
\[
\mathcal A=k[a,b,s]/(a^2,as,b^8,s^7),\qquad \Delta=1+b^3.
\tag{21}
\]
For \(r\in\mathbb F_4^\times\), the actual \(Q_8\) overlap has
\[
\delta a=r^2\Delta s^6,\qquad
\delta b=r\Delta s^2+r^2b^2s^4+rs^5+\eta b^4\Delta s^6,
\tag{22}
\]
with the full \(s\)-transformation of [binary-genus-two-overlap.md](binary-genus-two-overlap.md). Its center has
\[
\delta_\iota a=0,\qquad
\delta_\iota b=b^4\Delta s^6,\qquad
\iota(s)=s+\Delta s^4.
\tag{23}
\]
The original weight-\(12n\) Hodge multiplier is one on this base. It is not replaced by a new scalar gauge.

Let \(v=\mathbf1\otimes\mathbf1\) in the transported external elliptic boundary source and \(K_1=\nabla_a v\) its first-component vacuum derivative at \(a=0\). The Taylor identity in the generic fiber, applied only to this specified vacuum jet, has integral coefficients through every needed order by (15). The full parameter-displacement column is
\[
\boxed{
\begin{aligned}
\mathcal T_rv={}&v+r\Delta s^2H_1+r^2s^4\mathcal C_4+rs^5H_1\\
&+s^6\left(\eta b^4\Delta H_1+\Delta^3H_3+r^2\Delta K_1\right).
\end{aligned}}
\tag{24}
\]
The first vacuum is understood on the \(H_i\) terms. The \(K_1\) term retains the first elliptic modulus displacement at order six.

Equation (24) is the complete **parameter-displacement part** on this bounded boundary jet carrier. It is not an identification with the invariant vacuum of the full genus-two current source. The marked-coordinate and node-current comparison remains separate.

The displayed columns are retained with the original \(S\to L\) coefficient cone before ordinary reduction. Their divisibilities in (16) mean that some images vanish in \(L/2L\), while their primal lifts and divided coefficient classes remain. The original evaluator is not asserted to be an integral scalar functional on all of \(L/2L\); its relative target and numerator maps are essential. Thus reduction of (24) in one coefficient module cannot replace the geometric scalar boundary calculation.

The finite Taylor cocycle obeys the actual base-composition laws. Only the columns in (24) and their ordinary derivatives at the allowed \(s\)-orders occur. No fourth vacuum Hasse coefficient contributes before \(s^8=0\). In particular its central displacement is
\[
\mathcal T_\iota v=v+b^4\Delta s^6H_1.
\tag{25}
\]
Both independent \(r\)- and \(r^2\)-components remain. The transported vacuum is not declared fixed.

## The half-column compensation

The next compensation on \(q_b\) is obtained before reduction. Differentiating
\(\mathcal C_4=\Delta^2H_2+b^2H_1\), with
\(\nabla_bH_1=2H_2\) and \(\nabla_bH_2=3H_3\), gives
\[
\boxed{
\nabla_bq_b
=\Delta\Delta'H_2+\frac32\Delta^2H_3+bH_1+b^2H_2.
}
\tag{26}
\]
Membership in \(L\) follows from (16), including the displayed half. Reduction gives
\[
\boxed{\nabla_bq_b\equiv\Delta^2\widehat H_3\pmod{2L}.}
\tag{27}
\]

On the weighted column \(s^4q_b\), only first-order parameter transport contributes before \(s^7=0\). Using (22), (27), and \(g_r(s)^4=s^4\pmod{s^7}\), one obtains
\[
\boxed{
(\mathcal T_r-1)(s^4q_b)
=r s^6\Delta^3\widehat H_3
\quad\pmod{2L,\ s^7}.
}
\tag{28}
\]
The center fixes both weighted columns to this order. The \(r\)-law is the actual additive character of the \(Q_8\) abelianization; the common involution does not require this contact to vanish.

For comparison the unhalved column gives
\[
(\mathcal T_r-1)(s^4\mathcal C_4)
=r s^6\Delta^3H_3.
\tag{29}
\]
Its boundary evaluation is zero modulo two on \(n\equiv2\pmod4\). Equation (28), derived through (26), instead retains \((n/2)a_n^2\) after contracting the other vacuum. This is a genuine bounded half-Hasse compensation, not division of the zero value in (29).

## Coordinate contact and remaining source comparison

The actual divided-center normalization is
\[
d_2=\frac{(L_{-2}^2-L_{-4})\mathbf1}{4}
=3(L_{-2}e-T^{[2]}e).
\tag{30}
\]
Its established full coordinate law is
\[
U(f)d_2=a_1^4d_2+n\beta(f)^2\mathbf1\pmod{2L},
\qquad
U(f)e=a_1^2e+n\beta(f)\mathbf1.
\tag{31}
\]
At the first physical separated mark, the actual binary germ has
\(f_r(u)=u+r^2u^2+O(u^4)\). It retains both character contacts
\[
e\longmapsto e+nr\mathbf1,\qquad
d_2\longmapsto d_2+nr^2\mathbf1.
\tag{32}
\]
The Hasse-translated stress term also remains:
\[
T^{[2]}e\longmapsto T^{[2]}e+r^2Te,\qquad
Te\longmapsto Te\pmod{2L}.
\tag{33}
\]
Thus \(q_0\equiv d_2+T^{[2]}e\) has first-mark defect \(r^2(Te+n\mathbf1)\). It is not substituted for the varying second-mark transport (28). The two physical legs and their node identification must be compared by their actual geometric maps.

For \(n\equiv2\pmod4\), the vacuum terms in (32) vanish modulo two, but the order-four coefficient class (8) and half-Hasse compensation (28) retain the selected value. The local ordinary restricted or Frobenius action alone therefore does not cover that branch.

The coefficient cone (8) is over the original mixed-characteristic elliptic source. The finite geometry (21) is over \(k\); its defining ideal is not silently lifted unchanged to \(R/4R\). A simultaneous mixed-characteristic geometric action requires the separately constructed stable thickening. The finite-prime-power conformal source preserves the bounded states at its stated precision, without deleting their coefficient kernel or making a physical dual primal.

The achieved relation is (28), with its literal state formula and original relative observation. A comparison from the invariant genus-two vacuum/current carrier to this transported boundary jet carrier, preserving normal coefficients and the coefficient cone, remains additional input. Without that map or an actual outgoing-current relation, neither \(q_b\), its half-Hasse return, nor the active \((n/2)a_n^2\) value is set to zero.
