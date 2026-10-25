# Nodal bottom trace

Author derivation, 2026-10-25, continuing from commit `6eb1618`. The [entry](../ENTRY.md) was reread in full. The actual grade-two trace is integral on the entire projected input lattice, and its reduction modulo three is a bottom-space Zhu functional. An exact binary product formula controls complementary returns before reduction; the corresponding mixed integral formula also applies to the row \(C\). This supplies an all-weight theorem on actual state products and on the integral nodal stress boundary. It does not establish saturation of that boundary inside the characteristic-zero polynomial kernel.

The inputs are the [original-row module](original-row-invariant.md), [conformal-line lattice](torsion-stress-restriction.md#the-conformal-line-coefficient-module), [stress trace formula](stress-trace-two-jet.md#the-vacuum-level-two-trace), and [projected lattice](stress-projection-glue.md). No family scan or independent review is undertaken. Only explicit zero-mode identities are needed below; in particular no associativity assertion about a circle-only quotient over an arbitrary coefficient ring is used.

## The integral trace

Work above three, with \(3\nmid n\), \(c=24n\), and \(V_2=F\omega\). Put

\[
\kappa=12n,\qquad \nu=n/12,\qquad
A\subseteq L=L^\#\subseteq U=A^\#,\qquad
I=A\cap3U,\qquad C=L\cap3U.
\tag{1}
\]

These descriptions of \(I,C\) use that \(\nu^{-1}\) is a unit times three. The actual conformal-line identities are

\[
A_0=U_0=S\mathbf1,\quad C_0=I_0=3S\mathbf1,\quad
A_2=I_2=C_2=S\omega,\quad
U_2=\kappa^{-1}S\omega.
\tag{2}
\]

First, \(V_1=0\). Indeed, \(Tv\in V_2=F\omega\) for \(v\in V_1\), while \(L_1\omega=0\) and \(L_1Tv=2v+TL_1v=2v\), because \(L_1v\in V_0\) and \(T\mathbf1=0\).

Let \(\mathcal W\) be the vacuum Virasoro summand and \(\pi:V\to\mathcal W\) its orthogonal projection. Extend the grade-two trace to every state by

\[
o(a)\omega=\mathcal E(a)\omega.
\tag{3}
\]

For homogeneous \(a\in V_b\), skew symmetry gives

\[
o(a)\omega=(-1)^bL_{b-2}a,\qquad
\mathcal E(a)=\frac1\kappa B(q_b,a),\qquad
q_b=(-1)^bL_{2-b}\omega\in A_b\cap\mathcal W.
\tag{4}
\]

The terms with an intervening weight-one state vanish, and all positive derivatives of a vacuum state vanish. Thus the earlier vacuum-Virasoro formula applies to all of \(V\). In particular \(\mathcal E=\mathcal E\pi\).

**Integral trace theorem.** With \(\mathcal K=(\pi(A+C))_{>0}\), one has

\[
\boxed{\mathcal E(\pi A)\subseteq S,\qquad
\mathcal E(\pi C)\subseteq S,\qquad
\mathcal E(\mathcal K)\subseteq S.}
\tag{5}
\]

For \(a\in A\), its zero mode preserves \(A_2=S\omega\), proving the first inclusion. For \(c\in C_b\subseteq3U_b\), equation (4) gives \(B(q_b,c)\in3S=\kappa S\), proving the second. This uses neither preservation of \(A,C\) by \(\pi\) nor a splitting of the actual lattice along \(\mathcal W\).

Consequently the source character in the [nodal extension criterion](nodal-functional-extension.md) has the canonical factorization

\[
\boxed{
\alpha:\mathcal K\xrightarrow{\ \overline{\mathcal E}\ }S/3S
\xrightarrow{\ s\mapsto\nu s+S\ }F/S.
}
\tag{6}
\]

Its image is exactly \(\nu S/S\): \(\omega\in\mathcal K\) and \(\mathcal E(\omega)=2\in S^\times\). Thus this source has additive order exactly three, even though other graded linking quotients can have unbounded exponents. This is a bound on the actual source, not its vanishing on the required kernel.

## The bottom module

The actual \(A\)-module \(U/A\) has zero grades zero and one and bottom grade

\[
(U/A)_2=\kappa^{-1}S\omega/S\omega\simeq S/\kappa S=S/3S.
\tag{7}
\]

On this line, \(o(a)\) acts by

\[
\boxed{\tau_2(a)=\mathcal E(\pi a)\pmod{3S}\qquad(a\in A).}
\tag{8}
\]

Every strictly degree-lowering mode kills the bottom line in the quotient. The integral zero-mode identities therefore give, for ordinary Zhu products

\[
a*b=\sum_{i\ge0}\binom{\operatorname{wt}(a)}i a_{i-1}b,\qquad
a\circ b=\sum_{i\ge0}\binom{\operatorname{wt}(a)}i a_{i-2}b,
\tag{9}
\]

the exact congruences

\[
\boxed{\tau_2(a*b)=\tau_2(a)\tau_2(b),\qquad
\tau_2(a\circ b)=0.}
\tag{10}
\]

These identities are derived explicitly in the next section. They require no division by a state weight or by three.

There are two compatible bottom modules. Both \(I/3A\) and \(C/3A\) are actual \(A\)-modules with bottom grade \((S/3S)\omega\), by (2) and \(3A\subseteq I\subseteq C\). Scalar multiplication by \(1/\kappa\) embeds each in \(U/A\): for example \(\kappa^{-1}C\subseteq U\), and its kernel modulo \(A\) is \(C\cap\kappa A=3A\). Their bottom actions agree with (8). By contrast \(C/I\) has zero grade two, so that quotient supplies no additional bottom-line functional.

## The exact binary identity

The reduction in (10) has a stronger characteristic-zero form. For a homogeneous positive-weight state \(a\in V_p\), define

\[
r(a)=\operatorname{coeff}_{\mathbf1}(a_{p+1}\omega),\qquad
s(a)=
\begin{cases}
\operatorname{coeff}_{\omega}(a),&p=2,\\
0,&p>2.
\end{cases}
\tag{11}
\]

The weight-one case is absent. Extend \(r,s,\mathcal E\) additively to finite sums of homogeneous positive states. All three functionals depend only on \(\pi a\): for \(r\), skew symmetry and invariance give

\[
r(a)=(-1)^p\operatorname{coeff}_{\mathbf1}(L_pa)
=(-1)^pB(L_{-p}\mathbf1,a).
\tag{12}
\]

**Binary return formula.** For arbitrary homogeneous positive states \(a\in V_p\), \(b\in V_q\),

\[
\boxed{
\begin{aligned}
\mathcal E(a*b)&=\mathcal E(a)\mathcal E(b)+s(a)r(b)+s(b)r(a),\\
\mathcal E(a\circ b)&=2s(a)r(b)-2s(b)r(a).
\end{aligned}}
\tag{13}
\]

Here \( * ,\circ\) use the full actual state-field map, not a projected product. The identities extend bilinearly to finite sums.

To prove (13), apply the mode iterate identity

\[
(a_m b)_k
=\sum_{j\ge0}(-1)^j\binom mj
\left(a_{m-j}b_{k+j}-(-1)^m b_{m+k-j}a_j\right)
\tag{14}
\]

to \(\omega\), and then sum over \(i\) in (9). In the first half of the star calculation, the mode of \(b\) lowers degree by \(p+j-i\ge0\). Its degree-zero term is \(o(a)o(b)\omega\); every remaining nonzero term must lower \(\omega\) to the vacuum, because \(V_1=0\). The combined coefficient of this vacuum term is

\[
\binom p2-p(p-2)+\binom{p-1}2=1.
\tag{15}
\]

Its remaining creation mode is \(a_{p-3}\mathbf1=s(a)\omega\). In the second half of the star calculation, the coefficient of \(b_{p+q-2-j}a_j\) is zero for \(j<p\), and one for \(j\ge p\). This follows by extracting coefficients from

\[
\sum_{i=0}^p(-1)^i\binom pi(1+z)^{i-1}
=(-z)^p(1+z)^{-1}.
\tag{16}
\]

Only \(j=p+1\) can then survive on \(\omega\), and it contributes \(s(b)r(a)\omega\). This proves the first identity.

For the circle calculation there is no degree-preserving first term. The two possible first-half vacuum contributions have combined coefficient \(p-(p-2)=2\). Replacing \((1+z)^{-1}\) by \((1+z)^{-2}\) in (16) gives second-half coefficient \(-(j-p+1)\) for \(j\ge p\), hence coefficient \(-2\) for the only possible term \(j=p+1\). This proves the second identity.

For example \(\mathcal E(\omega*\omega)=4+2\kappa\), while \(\mathcal E(\omega\circ\omega)=0\). If both labels have weight greater than two, the star identity is exactly multiplicative over \(F\), and the circle trace is exactly zero.

## The actual mixed row

For \(a\in A\), one has \(r(a)\in3S\), because \(a_{p+1}\omega\in I_0=3S\mathbf1\) and \(I\) is an actual ideal containing \(\omega\). For \(b\in C\), skew symmetry expresses \(b_{q+1}\omega\) through ordinary stress modes of \(b\), so it belongs to \(C_0=3S\mathbf1\). Also \(s(A),s(C)\subseteq S\), by (2). Equation (13) consequently proves

\[
\boxed{
\begin{aligned}
\mathcal E(a*b)&\equiv\mathcal E(a)\mathcal E(b)
\equiv\mathcal E(b*a)\pmod{3S},\\
\mathcal E(a\circ b)&\equiv\mathcal E(b\circ a)\equiv0\pmod{3S}
\qquad(a\in A, b\in C).
\end{aligned}}
\tag{17}
\]

All displayed mixed products belong to \(C\). Products with the \(A\)-label on the left use the actual module structure; products in the other order use skew symmetry and the supplied divided translations. Thus (17) concerns actual states, with no assumed multiplication of two arbitrary elements of \(C\).

In particular, the standard left and right Zhu actions on the actual module \(C\) have the same one-dimensional scalar quotient. For the standard right action

\[
b*_r a=\sum_{i\ge0}\binom{p-1}i a_{i-1}b,
\tag{18}
\]

Pascal's identity gives \(a*b-b*_r a=\sum_i\binom{p-1}i a_i b\). Its zero mode is exactly \([o(a),o(b)]\), by the ordinary mode commutator formula. Both operators are scalar on \(V_2\), so \(\mathcal E(a*b)=\mathcal E(b*_r a)\) over \(F\). Consequently \(\mathcal E(b*_r a)\equiv\mathcal E(b)\tau_2(a)\pmod{3S}\). Equation (17), rather than any assertion about an abstract quotient, is the part needed for the present row calculation.

## The complementary return

If \(a\in\mathcal W^\perp\), equations (4), (11), and (12) give

\[
\mathcal E(a)=s(a)=r(a)=0.
\tag{19}
\]

Hence the binary return theorem has the exact consequence

\[
\boxed{
\mathcal E\pi(a*b)=\mathcal E\pi(b*a)
=\mathcal E\pi(a\circ b)=\mathcal E\pi(b\circ a)=0
\qquad(a\in\mathcal W^\perp, b\in V).
}
\tag{20}
\]

The vacuum-label case follows directly and the positive-label case is (13). Thus two complementary states can have a nonzero vacuum-Virasoro return, but its ordinary grade-two trace in these binary Zhu combinations is exactly zero.

Equivalently, bilinearity gives the exact projection-return identities

\[
\boxed{
\mathcal E\pi(a*b)=\mathcal E(\pi a*\pi b),\qquad
\mathcal E\pi(a\circ b)=\mathcal E(\pi a\circ\pi b)
\qquad(a,b\in V).
}
\tag{20a}
\]

These assertions remain true for merely rational complementary pieces; their proof does not require those pieces to lie in an actual lattice. The projection issue concerns which products and relations belong to the actual projected lattice, not an additional binary source contributed by a complementary return.

If the labels are actual, \(a\in A\cap\mathcal W^\perp\) and \(b\in A\), arbitrary finite iterated star products containing such a label have trace in \(3S\), by repeated use of (10), with any fixed bracketing. The same statement holds for a mixed expression having one \(C\)-label and all other labels in \(A\), by (17), provided the expression is built by these actual mixed actions. Every circle insertion of the corresponding kind has divisible trace as well. These are explicit actual return statements; no integral projection is used.

Equation (20) alone does not permit division of an actual relation by three. Nor does it make \(\pi(a*b)\) an element of \(A\), or make the individual pieces \(\pi a\) and \(a-\pi a\) actual lattice labels. The scalar invariants \(\mathcal E,r,s\) retain their integral values after projection, because each factors through \(\pi\). However, products built from those projected pieces need not belong to the actual projected lattice \(\mathcal K\). Consequently the binary identities do not turn an arbitrary projected \(P\)-kernel state into an actual integral circle or star relation.

## The integral nodal boundary

Use the [actual nodal operators](simultaneous-virasoro-relation.md)

\[
H=T+L_0,\quad
\mathsf A=L_{-3}+2L_{-2}+T,\quad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\tag{21}
\]

and

\[
\mathsf P_2=4L_1+\sum_{j\ge4}(-1)^jL_{j-1}.
\tag{22}
\]

The exact stress trace identities are

\[
\mathcal E H=0,\qquad
\mathcal E\mathsf A=-2\operatorname{pr}_0\mathsf P_2,\qquad
\mathcal E\mathsf B=-\operatorname{pr}_0\mathsf P_2.
\tag{23}
\]

On an input from \(A\), every ordinary stress mode takes values in \(I\), since \(\omega\in I\). Thus \(\operatorname{pr}_0\mathsf P_2 A\subseteq I_0=3S\mathbf1\). On an input from \(C\), the stress modes preserve \(C\), and \(C_0=3S\mathbf1\). Projection commutes with all the operators in (21)–(22). Therefore

\[
\boxed{
\mathcal E(H\mathcal K+\mathsf A\mathcal K+\mathsf B\mathcal K)
\subseteq3S,\qquad
\alpha(H\mathcal K+\mathsf A\mathcal K+\mathsf B\mathcal K)=0.
}
\tag{24}
\]

The nodal global stress generation theorem identifies this span with the integral ordinary nodal stress boundary on \(\mathcal K\). Thus (24) is an all-input, all-weight statement on the actual projected lattice. It does not assert that every element of \(\mathcal K\cap\ker P\) belongs to that integral span. The rational reduction to \(F[x]\) only supplies such generation after extension of scalars, and denominators can affect the source (6).

The distinction is already visible in the full state Zhu relation. In the holomorphic characteristic-zero fiber, \(\omega\) vanishes in the rational Zhu algebra, as recalled in [holomorphic coinvariant descent](holomorphic-coinvariant-descent.md). But \(\tau_2(\omega)=2\pmod{3S}\ne0\). Hence \(\omega\) has no actual presentation by ordinary circle relations together with \(3A\); (10) would annihilate such a presentation. More generally no expression of \(\omega\) using those relations, \(3A\), and actual iterated star products containing a complementary label can exist. Holomorphicity cannot therefore be used to replace the missing integral saturation by its characteristic-zero counterpart.

The open step remains the specific source test

\[
\nu\mathcal E(v)\in S
\quad\text{for}\quad
v\in\mathcal K,\quad P(v)=0,\quad D(v)\in P(\mathcal K).
\tag{25}
\]

The results above establish its source bound and its vanishing on actual product and nodal relations. They supply neither the required saturation theorem nor a nonzero-source witness in the remaining kernel.
