# Full Tate stress lift reduction

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full for batch 31 from \(\mathtt{564cb86}\). Two actual old stress kernels give an integral reduction of the conformal lift cycle, with a coefficient that is a unit over the full Tate base. The calculation retains its scalar dual term, the state created at the main mark, and both kinds of translation-null current. At the node it also gives an integral combination cancelling the scalar period, with its derivative label still present. This supplies explicit current relations for the [action-cone obstruction](colored-current-action-cone.md), rather than another abstract carrier.

The result is a reduction, not a universal filler. In particular the retained-label presentation has not been replaced by the standard quotient by translation images. The actual auxiliary \(\epsilon U\), integrated \(\epsilon C\), and original old \(I\)-source are unchanged.

## The actual state and its allowed label

Work above two or three, over the standing marked base at a finite sewing truncation or coefficientwise over \(R[[Q]]\). Put \(\kappa=12n\). Let

\[
c=\frac m\kappa\omega\in C_2,\qquad m\in R,
\qquad \lambda\omega\in I_2.
\tag{1}
\]

This specifies an actual state of the given lattice; it does not adjoin \(\omega/\kappa\) when that vector is absent from \(U\). No assumption that \(V_2\) is one dimensional is needed. In particular \(c=\lambda\omega\) is allowed, with \(m=\lambda\kappa\), whenever the selected conformal label lies in \(I\subseteq C\).

The relevant actual products are

\[
\omega_0c=Tc,\quad \omega_1c=2c,\quad
\omega_2c=0,\quad \omega_3c=m\mathbf1.
\tag{2}
\]

Since \(C\) is stable under the \(A\)-modes, (2) proves \(m\mathbf1\in C\). Thus the scalar dual label produced below is itself an actual lift-change label. It is not set to zero in the integrated or auxiliary module.

For a homogeneous state \(v\), write

\[
J_v(f)=f(z)z^{\mathrm{wt}(v)-1}v\,dz,
\qquad D=z\partial_z,\qquad P=-DZ.
\tag{3}
\]

Keep \(E_d=J_{d\mathbf1}(1)\) and the vacuum pair \(\mathfrak v=\mathbf1\otimes\mathbf1\). For dual labels put

\[
O(v)=J_{\epsilon v}(-P),\qquad
E(v)=J_{\epsilon v}(1).
\tag{4}
\]

For positive weight, \(O(v)\) is exactly the old current from [the horizontal primitive](horizontal-old-current-primitive.md). Formula (4) also defines its scalar-label version.

## Two integral functions on the old Tate curve

Define

\[
s=S_1,\qquad
S_j=\sum_{r\ge1}\frac{r^jQ^r}{1-Q^r},
\quad a_4=-5S_3,\quad
a_6=-\frac{5S_3+7S_5}{12}.
\tag{5}
\]

The coefficients of \(a_6\) are integral: \(5r^3+7r^5\) is divisible by twelve for every integer \(r\). Define the second old function by the integral binomial derivative

\[
\boxed{V=\binom D2Z-P.}
\tag{6}
\]

It is not defined by dividing an unspecified current by two. The operator \(\binom D2\) is integral on Laurent monomials, and kills the constant deck increment of \(Z\). Both \(P,V\) have only the old marked pole and belong to the accepted integral node lattice.

Set

\[
A=12s,\qquad B=s-12s^2-a_4,\qquad
C=-8s^3-2a_4s+a_6+s^2.
\tag{7}
\]

The Tate equations, in the convention \(X=P-2s,\ Y=V+s\), read

\[
Y^2+XY=X^3+a_4X+a_6,\qquad
DX=-(2Y+X).
\]

They give

\[
\boxed{
DP=-P-2V,\quad
DV=V-3P^2+AP+B,\quad
V^2+PV=P^3-6sP^2-BP+C.
}
\tag{8}
\]

These are the usual Tate equations already used in [the global old calculation](global-old-tate-first-jet.md#the-global-first-cyclic-filling); the sign of \(Y\) here fixes the sign of \(D\). They also follow by substituting the accepted theta expansion in (3) and (6). Thus the calculation below takes place in an actual integral old function algebra, not in freely chosen local Laurent coefficients.

Put

\[
\mathscr W(f,g)=(Df)g-fDg,
\]
\[
\boxed{
R_*=6PV+3P^2-2V-P+2A(2V+P).
}
\tag{9}
\]

Direct substitution in (8) gives

\[
\mathscr W(P,V)=P^3+BP-2C
\]

and the useful identity

\[
\boxed{
\mathscr W(1,R_*)-30\mathscr W(P,V)
=-c_4P+j,
}
\tag{10}
\]
\[
c_4=1-48a_4,\qquad
j=72C+2B-4AB
=2s c_4+72a_6-2a_4.
\tag{11}
\]

The coefficient \(c_4\) has constant coefficient one, hence is a unit at every finite sewing truncation and in the completed base. The correction \(j\) has zero constant coefficient. This unit coefficient is the point of the combination (9): the desired old \(P\)-kernel is obtained integrally, rather than only after multiplying it by the residue prime.

## The scalar central term and its exact primitive

The third derivative in the actual stress OPE is

\[
\partial_z^{[3]}(zf)
=\frac{(D^3-D)f}{6z^2}.
\]

Its action is integral; the expression with a six in the denominator is the ordinary Hasse derivative. In the combination (10) the scalar coefficient is

\[
H=5(D^3-D)P\;V.
\tag{12}
\]

Here the factor thirty has already cancelled the six. Define

\[
\begin{aligned}
7G={}&120P^2V-10P^3+(6-480s)PV+(3-30s)P^2\\
&+(80a_4+480s^2-12s-2)V\\
&+(40a_4+240s^2-6s-1)P,
\end{aligned}
\tag{13}
\]
\[
\alpha=\frac{58a_4-360a_6-1}{7},
\]
\[
\gamma=
\frac{80a_4^2-116a_4s-2a_4+720a_6s+12a_6+2s}{7}.
\tag{14}
\]

All denominators in (13)–(14) are seven, a unit at both primes under consideration. A calculation using (8) gives the exact function identity

\[
\boxed{H=DG+\alpha P+\gamma.}
\tag{15}
\]

For example, reduction to the basis \(P^i,P^iV\) makes (10) and (15) polynomial identities in the independent parameters \(s,a_4,a_6\). Those two identities were also checked symbolically using uv and SymPy; the polynomial derivation, rather than a finite numerical sewing check, establishes them.

It is essential to retain

\[
\boxed{\mathcal N_{m\mathbf1}(G)=J_{\epsilon m\mathbf1}(DG).}
\tag{16}
\]

This is the scalar translation-null current. Its actual marked actions vanish by residue integration by parts, but it remains a labelled current in the standing presentation. Equation (15) therefore does not identify \(J_{\epsilon m\mathbf1}(H)\) with only its two period terms there.

## The geometric bracket and the raw OPE representative

Let

\[
a_f=J_{\lambda\omega}(f),\qquad k_g=J_{\epsilon c}(g).
\tag{17}
\]

The geometric raw current action from [the Ward comparison](ward-linking-comparison.md#restricted-action-on-the-raw-current-bundle) has the explicit representative

\[
\boxed{
\mathscr G(a_f,k_g)
=\lambda J_{\epsilon c}(\mathscr W(f,g))
+\frac{\lambda}{6}
J_{\epsilon m\mathbf1}\bigl((D^3-D)f\;g\bigr).
}
\tag{18}
\]

The actual paired residue commutator is the action of (18). The standard current Lie quotient also uses (18) as its bracket. These statements do not identify every raw OPE section with (18).

Indeed, define the actual translation-null section

\[
\boxed{
\mathcal N_c(h)
=J_{\epsilon Tc}(h)+J_{\epsilon c}\bigl((D+2)h\bigr).
}
\tag{19}
\]

The unsimplified ordered OPE representative, computed directly from (2), is

\[
\boxed{
\mathscr O(a_f,k_g)
=\mathscr G(a_f,k_g)+\lambda\mathcal N_c(fg).
}
\tag{20}
\]

To see this without any quotient, its first two terms are
\(\lambda J_{\epsilon Tc}(fg)+2\lambda J_{\epsilon c}((f+Df)g)\).
Subtracting (19) leaves exactly the first term in (18). The central term is unchanged. This is the same raw-connection-image distinction kept in the Ward comparison.

Equations (10), (15), and (18) give the explicit geometric representative

\[
\boxed{
\begin{aligned}
\mathscr B
&:=\mathscr G(a_1,k_{R_*})
-30\mathscr G(a_P,k_V)\\
&=\lambda c_4O(c)+\lambda jE(c)
-\lambda\mathcal N_{m\mathbf1}(G)
+\lambda\alpha O(m\mathbf1)-\lambda\gamma E(m\mathbf1).
\end{aligned}}
\tag{21}
\]

In the retained raw OPE presentation the exact identity is instead

\[
\boxed{
\mathscr O(a_1,k_{R_*})-30\mathscr O(a_P,k_V)
=\mathscr B+\lambda\mathcal N_c(R_*-30PV).
}
\tag{22}
\]

Thus both null labels are explicit: the scalar derivative (16), and the nonprimary state-translation term in (22). Neither is removed by its zero operator action. There is no division by \(\lambda\), \(d\), or \(\kappa\) in these identities.

## The created coefficient in the actual bar

The actual marked actions are

\[
a_1\mathfrak v=0,\qquad
a_P\mathfrak v=\lambda\,i_1((T+2)\omega),
\quad i_1(w)=w\otimes\mathbf1.
\tag{23}
\]

For the second identity, the principal part of \(zP(z)\) at \(z=1+s_0\) is \(s_0^{-2}+2s_0^{-1}\). The auxiliary coefficient is regular and its vacuum action is zero. The retained node relation is the same forward sewing as for the original old currents. The dual currents labelled by \(c\) annihilate every main coefficient in \(A\), because \(c\in C\), and are regular on the auxiliary vacuum.

Use

\[
A_2(w;e,k)=w[e|k]-w[k|e],\qquad
q_0(v)=A_2(\mathfrak v;E_d,O(v)),
\]
\[
e_0(v)=A_2(\mathfrak v;E_d,E(v)),
\quad
n_0(m;G)=A_2(\mathfrak v;E_d,\mathcal N_{m\mathbf1}(G)).
\tag{24}
\]

Every term here for \(v=c,m\mathbf1\) is a cycle. The scalar dual current \(O(m\mathbf1)\) is retained even though its marked residue action is zero.

In the current bar with geometric adjoint (18), set

\[
\mathscr F=
\operatorname{Alt}_3(\mathfrak v;E_d,a_1,k_{R_*})
-30\operatorname{Alt}_3(\mathfrak v;E_d,a_P,k_V).
\tag{25}
\]

The direct six-term bar identity from [the action-cone calculation](colored-current-action-cone.md#a-concrete-family-of-allowed-degree-three-relations), together with (21) and (23), gives

\[
\boxed{
\begin{aligned}
\beta\mathscr F={}&
\lambda c_4q_0(c)+\lambda j e_0(c)
-\lambda n_0(m;G)\\
&+\lambda\alpha q_0(m\mathbf1)
-\lambda\gamma e_0(m\mathbf1)\\
&-30\lambda
A_2\bigl(i_1((T+2)\omega);E_d,k_V\bigr).
\end{aligned}}
\tag{26}
\]

The last line is the actual coefficient action, not an optional correction. All its fields and coefficients belong to the original lattices. Thus (26) is a concrete degree-three bar relation in that geometric-adjoint presentation, with every term of its boundary identified.

For the retained raw OPE representative, (22) additionally contributes

\[
\lambda A_2\bigl(\mathfrak v;E_d,\mathcal N_c(R_*-30PV)\bigr).
\tag{27}
\]

Passing from that raw representative to the geometric current bar requires the corresponding unary comparison. No filler for (27) is asserted. Conversely, the standard quotient by translation images erases (16) and (27), but that quotient is an additional operation and is not used to solve the original lift-period problem.

Equation (26) materially reduces the first action-cone obstruction: after the unit \(c_4\), its only displayed remainders are two explicit dual periods, the scalar null current, and one specified coefficient state. It does not replace the obstruction by a statement that all diagonal coinvariants vanish. When \(\lambda\) is not a unit, it reduces the actual multiple \(\lambda q_0(c)\), exactly as written.

The same algebraic calculation works with \(E_d\) replaced by the central Cauchy scalar current \(D_{d\mathbf1}\), since that current acts by zero on the entire two-mark tensor product. Thus a conformal integrated-label period with this central Cauchy entry has the same stress reduction. The more general divided-translation current appearing in [the endpoint filler](divided-translation-endpoint-filler.md) must first be expressed in the displayed kernels; it is not identified with \(O(c)\) by this observation. No permutation of the original root or quotient of its Tor kernel is made.

## The node and the scalar period

At \(Q=0\), put \(x=(z-1)^{-1}\). Then

\[
P=x(x+1),\quad V=xP,\quad D=-P\partial_x,
\quad R_*=6x^5+15x^4+10x^3-x.
\tag{28}
\]

An allowed old polynomial kernel has equal values at \(x=0,-1\). Every polynomial in (28) satisfies that condition. The full coefficients specialize to

\[
c_4=1,\quad j=\gamma=0,\quad \alpha=-1/7.
\]

Consequently (26), still retaining the null current, becomes

\[
\boxed{
\lambda q_0(c)\equiv
\frac{\lambda}{7}q_0(m\mathbf1)
+30\lambda A_2\bigl(i_1((T+2)\omega);E_d,J_{\epsilon c}(xP)\bigr)
+\lambda n_0(m;G)
\pmod{\operatorname{im}\beta}.
}
\tag{29}
\]

Here \(7G=120x^7+350x^6+336x^5+105x^4-x\), which has equal zero values at both node branches. Its derivative is the exact null term appearing in (29). The raw presentation also retains (27).

The scalar term in (29) is not inferred from a residue of a zero operator. It is the nonzero nodal period of the scalar differential before adjoining its unary comparison. Explicitly, if

\[
C_1=\frac{(D^3-D)P\;(xP)}6
=-2x^4(x+1)^3(2x+1),
\]

then

\[
DG=30C_1+P/7.
\tag{30}
\]

The derivative of an allowed polynomial has zero integral between the two node branches, whereas the differential \(-P\,dz/z=dx\) has period one. Equation (30) accounts exactly for the factor \(1/7\).

There is also a precise limitation on the shortest attempted filling. The holomorphic stress current acts on the same dual label by \(-\lambda D\). If an allowed polynomial \(f\) satisfied \(Df=rP\), then \(f=-rx+\text{constant}\); its node values differ by \(r\). Hence \(r=0\). No nonzero multiple of the old \(P\)-kernel is obtained by this single vacuum-preserving holomorphic-current action, even over the fraction field. The two pole currents in (25) bypass that limitation by creating exactly the coefficient term in (29).

## An integral cancellation of the nodal scalar period

A further actual nodal combination cancels the scalar period without cancelling its derivative label. This is useful for distinguishing the two obstructions.

Put

\[
F=-R_*,\qquad
F_3=-15x^7-35x^6-21x^5+x.
\]

Then

\[
DF=30P^3-P,\qquad
DF_3=105x^2P^3-P,\qquad
\mathscr W(P,Px^3)=3x^2P^3.
\tag{31}
\]

Define the two geometric bracket expressions

\[
\begin{aligned}
\mathscr B_1&=\mathscr G(a_1,k_F)+30\mathscr G(a_P,k_{Px}),\\
\mathscr B_3&=\mathscr G(a_1,k_{F_3})+35\mathscr G(a_P,k_{Px^3}).
\end{aligned}
\]

Their integral combination is

\[
\boxed{
-35\mathscr B_1+36\mathscr B_3
=\lambda J_{\epsilon c}(P)
+\lambda J_{\epsilon m\mathbf1}(D H_{\mathrm{mix}}),
}
\tag{32}
\]
\[
H_{\mathrm{mix}}
=560x^9+1575x^8+840x^7-1330x^6-1680x^5-525x^4.
\tag{33}
\]

The polynomial (33) vanishes at both node branches. One verifies (32) from \(H_{\mathrm{mix}}=H_3-5H_1\), where

\[
H_1=120x^7+350x^6+336x^5+105x^4-x,
\]
\[
H_3=560x^9+1575x^8+1440x^7+420x^6-5x,
\]

and

\[
DH_1=210C_1+P,\qquad
DH_3=1260C_3+5P,\quad
C_3=\frac{(D^3-D)P\;(Px^3)}6.
\tag{34}
\]

The two \(P\)-terms cancel in \(D(H_3-5H_1)\), and its central coefficient is exactly \(-1050C_1+1260C_3\). Thus (32) involves no division by thirty-six or by the residue prime.

For the raw OPE expression, add the explicit term

\[
\lambda\mathcal N_c\bigl(
-35F+36F_3-1050P^2x+1260P^2x^3
\bigr).
\tag{35}
\]

On passing to the bar, the created coefficient term is the same integral combination of \(30\lambda A_2(i_1((T+2)\omega);E_d,k_{Px})\) and \(35\lambda A_2(i_1((T+2)\omega);E_d,k_{Px^3})\). Thus cancellation of the scalar period does not fill the retained-label cycle: its scalar derivative, (35), and its coefficient action are still explicit chains.

The new result is the full Tate relation (21)–(27), with integral kernels, a unit \(c_4\), and its completely specified remainders. The node calculation also distinguishes a period from a translation-null label. These formulas narrow the actual action-cone problem to concrete current and coefficient terms; they do not supply the missing unary, cyclic, or root-compatible fillers, and do not establish the universal arithmetic vanishing.
