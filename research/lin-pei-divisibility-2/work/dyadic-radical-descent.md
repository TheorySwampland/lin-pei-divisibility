# Dyadic radical descent

Research date: 2026-10-23. Status: an odd critical rank forces the nondegenerate residue quotient to be supported in weights divisible by four, with fields in the fourth power of the coordinate. An actual integral weight-eight coordinate state has unit norm when \(n\) is odd. Its divided translates give nonzero fixed-mode \(C_2\) torsion in infinitely many grades, with explicit annihilator bounds. This does not exclude the degeneration under the stated VOA hypotheses, and it does not treat the remaining case \(n\) odd and \(\dim V_n\equiv2\pmod4\).

Continuation: [quartic vacuum model](quartic-vacuum-model.md) constructs an admissible model with this fourth-power quotient for every target, independently of its critical rank. It also proves vanishing of every second coordinate coefficient on that quotient. Thus existence of the degeneration is not an exclusion argument; the conditional implications below remain valid for the original selected model.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the [integral coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md), its [low negative-coordinate distributions](higher-zhu-relative-trace.md#the-first-divided-energy-operators-in-the-mode-order), and the [holomorphic trace Casimir with its opposite-field operation](primary-sewing-relation.md#the-holomorphic-casimir-transports-the-pairing). No previously checked proof or individual VOA family is reexamined.

## An odd critical rank

Let \(R\) be the coefficient DVR above two, with fraction field \(F\), uniformizer \(\pi\), and residue field \(k=R/\pi R\). Let \(M\) be the coordinate hull, with normalized invariant form \(B\), and put \(N=M^\#\). Write \(D=\dim V_n\), and assume
\[
D\text{ is odd}.
\tag{1}
\]
The accepted holomorphic trace Casimir is \(\kappa_n=(D/12)\omega\in N_2\). Since \(D\) and three are units, this gives \(\omega/4\in N_2\). The opposite field \(Y(N,z)M\subseteq N((z))\) proves
\[
\boxed{L_mM\subseteq M\cap4N\qquad(m\in\mathbb Z).}
\tag{2}
\]
Let
\[
\mathcal Q=(M\otimes_Rk)/\operatorname{rad}B.
\tag{3}
\]
The radical is a vertex ideal by the integral adjoint formula. Every ordinary Virasoro mode is zero on \(\mathcal Q\). The quotient has a nondegenerate form in every grade and is nonzero, because its vacuum has norm one.

## A second coordinate layer also vanishes

The accepted negative-coordinate state is
\[
u_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1\in M_4.
\tag{4}
\]
Both numerator terms belong to \(4N\) by (2). Hence
\[
u_2\in M\cap2N,\qquad [u_2]=0\text{ in }\mathcal Q.
\tag{5}
\]
This is an actual state statement, so every mode of \(u_2\) vanishes on the quotient. Its accepted zero-mode identity is
\[
(u_2)_3=\binom H2+\sum_{m\ge1}L_{-m}L_m,\qquad H=L_0.
\tag{6}
\]
The Virasoro words vanish on \(\mathcal Q\). Since \(H\) is also zero there, its original grades are even. On grade \(h=2s\), \(\binom h2=s(2s-1)\equiv s\pmod2\). Thus
\[
\boxed{\mathcal Q_h=0\qquad(4\nmid h).}
\tag{7}
\]

There is a compatible divided-translation statement:
\[
(u_2)_1=T^{(2)}+\sum_{m\ge2}L_{-m}L_{m-2},
\qquad T=L_{-1}.
\tag{8}
\]
Indeed, normal ordering makes the coefficient of \(z^{-2}\) in \(Y(L_{-2}^2\mathbf1,z)\) equal to \(T^2+2\sum_{m\ge2}L_{-m}L_{m-2}\). That coefficient in \(Y(L_{-4}\mathbf1,z)=\partial^{(2)}Y(\omega,z)\) is zero. This proves (8) integrally.

Therefore \(T^{(2)}=0\) on \(\mathcal Q\); its adjoint \(L_1^{(2)}\) also vanishes. The divided composition identities now imply
\[
T^{(j)}=L_1^{(j)}=0\text{ on }\mathcal Q
\qquad(4\nmid j).
\tag{9}
\]
For odd \(j\), use \(T T^{(j-1)}=jT^{(j)}\). For \(j\equiv2\pmod4\), use \(T^{(2)}T^{(j-2)}=\binom j2T^{(j)}\), whose coefficient is odd. The positive operators obey the same identities.

## Fourth-power deflation

Equation (7) and the grading of state products imply that the fields of \(\mathcal Q\) have only powers \(z^{4j}\). Define
\[
\mathcal W_h=\mathcal Q_{4h},\qquad
a'_r=a_{4r+3},\qquad
T'^{(j)}=T^{(4j)},\qquad E'^{(j)}=L_1^{(4j)}.
\tag{10}
\]
These give a graded vertex algebra with
\[
Y_{\mathcal Q}(a,z)=Y_{\mathcal W}(a,z^4).
\tag{11}
\]
Creation and vacuum are inherited. Locality descends using \((z-w)^4=z^4-w^4\), after increasing the old locality exponent to a multiple of four. The Hasse composition and coefficient identities descend by Lucas reduction. Equation (9) also makes the opposite-field identity descend, so the induced form is normalized and nondegenerate with the inherited Hasse-Möbius invariance.

For example, the original divided Möbius relation with indices \(4a,4b\) retains only intermediate indices divisible by four. On old weight \(4h\), Lucas reduction gives the same relation with weight \(h\) and the operators in (10). This justifies the divided \(\mathfrak{sl}_2\) structure without dividing an operator by four in \(k\).

No conformal vector for \(\mathcal W\) is asserted here. The next state is proved to be a quasiprimary of the correct new weight; identifying all its modes with the descended coordinate action would require a further argument.

## The actual weight-eight coordinate state

Let \(Q_j\) be the accepted negative-coordinate distributions
\[
U(z+a/z)=\sum_{j\ge0}a^jQ_j,\qquad Q_0=1.
\]
The right logarithmic vector field is \(z^{-1}/(1-az^{-2})\), so
\[
rQ_r=-\sum_{j=0}^{r-1}L_{-2(j+1)}Q_{r-1-j}.
\tag{12}
\]
All these distributions preserve \(M\). Applying (12) at order four and ordering larger negative modes to the left gives
\[
\boxed{
v_4=Q_4\mathbf1
=\left(
\frac{L_{-2}^4}{24}
-\frac{L_{-4}L_{-2}^2}{4}
+\frac{L_{-4}^2}{8}
-\frac{L_{-8}}4
\right)\mathbf1\in M_8.
}
\tag{13}
\]
Its fractional expression is not its integrality proof; membership follows from the coordinate distribution.

The invariant norm is the exact polynomial
\[
\boxed{
B(v_4,v_4)=\frac{c(c+2)(c+6)(c+28)}{384}
=3n(4n+1)(6n+7)(12n+1),\qquad c=24n.
}
\tag{14}
\]
The required positive Möbius descendants are
\[
\begin{aligned}
E^{(1)}v_4
&=\tfrac12(-L_{-3}L_{-2}^2+2L_{-5}L_{-2}-L_{-7}
+L_{-4}L_{-3})\mathbf1,\\
E^{(2)}v_4
&=(\tfrac12L_{-3}^2-L_{-2}^3
+4L_{-4}L_{-2}-2L_{-6})\mathbf1,\\
E^{(3)}v_4&=(5L_{-3}L_{-2}-6L_{-5})\mathbf1,\\
E^{(4)}v_4&=(5L_{-2}^2-9L_{-4})\mathbf1,\\
E^{(5)}v_4&=-6L_{-3}\mathbf1,\qquad
E^{(6)}v_4=-4\omega,\qquad
E^{(j)}v_4=0\ (j\ge7),
\end{aligned}
\tag{15}
\]
where \(E^{(j)}=L_1^j/j!\) is the integral divided operator.

These identities follow from the finite recursion
\[
L_mL_{-a}v=L_{-a}L_mv+(m+a)L_{m-a}v
+\delta_{m,a}\frac{c(m^3-m)}{12}v
\]
and the vacuum relations, applied to (13). The norm follows from the same recursion after moving the negative modes across \(B\). They were also evaluated symbolically as universal polynomials in \(c\); no target VOA or family was sampled.

Every ordinary Virasoro word in (15) belongs to \(4N\) by (2). The first two lines, after possible division by two, belong to \(2N\). All are integral states and vanish in \(\mathcal Q\). Consequently
\[
\bar v_4\in\mathcal W_2,\qquad
E'^{(j)}\bar v_4=0\ (j>0),\qquad
B(\bar v_4,\bar v_4)=n\text{ in }k.
\tag{16}
\]
For odd \(n\), this is a nonzero quasiprimary of unit norm.

## Infinitely many fixed-mode torsion classes

Assume now that both \(n\) and \(D\) are odd. Define
\[
C_2^{(2)}(M)=\operatorname{span}_R\{a_{-2}b:a,b\in M\}.
\tag{17}
\]
The superscript specifies the mode exactly \(-2\). This differs from a modular convention generated by every mode \(-r\), \(r\ge2\).

Since \(a_{-2}b=(Ta)_{-1}b\), equation (2) and the opposite-field operation imply
\[
\boxed{C_2^{(2)}(M)\subseteq M\cap4N.}
\tag{18}
\]
For a positive odd integer \(t\), put
\[
a_t=T^{(16t)}v_4\in M_{16t+8}.
\tag{19}
\]
In the deflated quotient, this is \(T'^{(4t)}\bar v_4\). The divided Möbius relation and (16) give
\[
B(a_t,a_t)\equiv
\binom{4t+3}{4t}B(\bar v_4,\bar v_4)
=n\pmod\pi.
\tag{20}
\]
The binomial coefficient is odd by Lucas' theorem, so this norm is a unit.

The integral Hasse identity gives
\[
16t\,a_t=T T^{(16t-1)}v_4\in C_2^{(2)}(M).
\]
Since \(t\) is odd, \(16[a_t]=0\). Conversely, if \(b[a_t]=0\), pairing \(ba_t\) with \(a_t\) and using (18) forces \(b\in4R\). Thus
\[
\boxed{
16R\subseteq\operatorname{Ann}_R([a_t])\subseteq4R.
}
\tag{21}
\]
Every class (19) is nonzero, in infinitely many distinct grades. This does not identify the precise intermediate ideal or assert a splitting of its cyclic submodule.

There is also an explicit coefficient functional:
\[
[x]\longmapsto
\frac{B(x,a_t)}{B(a_t,a_t)}\pmod{4R}.
\tag{22}
\]
It is well-defined on the grade-\((16t+8)\) part of \(M/C_2^{(2)}(M)\) and sends \([a_t]\) to one. Hence that grade surjects onto \(R/4R\); no section is claimed.

Therefore \(M/C_2^{(2)}(M)\) is not a finite \(R\)-module under the odd-\(n\), odd-\(D\) hypothesis. Existence of an admissible coordinate model with finite fixed-mode quotient would force \(D\) even for odd \(n\). Such a model is not supplied by generic \(C_2\)-cofiniteness.

## Remaining arithmetic scope

The fourth-power support (7) holds for every odd \(D\). The unit-norm and infinite-torsion conclusions additionally require odd \(n\). These do not give the full dyadic divisor: for odd \(n\), excluding odd \(D\) still leaves \(D\equiv2\pmod4\); the case \(n\equiv2\pmod4\) also needs another use of the odd-rank degeneration.

The results identify concrete integral information for a future argument. They do not infer finite fixed-mode relations from characteristic-zero strong rationality, or treat the nondegenerate residue quotient as automatically holomorphic.
