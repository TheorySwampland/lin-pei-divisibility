# Cauchy creation transfer for the actual quadratic lift row

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were reread. An actual ordinary Cauchy current moves each critical root state in the quadratic lift row to the auxiliary mark. Its three-current boundary retains a finite fused OPE list. The resulting auxiliary/fused residual is a literal cycle, and its action-cone image gives an explicit remaining filling equation.

This uses the nonconformal states in the actual row, rather than repeated holomorphic stress translation. It does not yet fill the residual or construct the prescribed retraction-kernel class. In particular an ordinary-current boundary is not identified with the additional component needed to preserve \(Z=-4\Gamma\).

## The actual row and current

Retain odd \(n\ge3\), the conformal-line branch, and

\[
P=A_n,\qquad \nu=n/12,\qquad S=\nu B|_P.
\tag{1}
\]

Let \(\mu\) generate the normalized-pairing conductor, and choose \(p_i,w_i\in P\) with

\[
S(w_i,p_j)=\mu\delta_{ij}.
\tag{2}
\]

For an actual critical matrix \(X=(x_{ij})\), put

\[
v_i(X)=\sum_{j>i}
\bigl(x_{jj}Xp_i-x_{ji}Xp_j\bigr).
\tag{3}
\]

The [original row placement](quadratic-old-source-placement.md) gives the literal relation

\[
\boxed{
c_X^\mu=\frac13\sum_i v_i(X)\otimes w_i
=4\mu t_X\in P\otimes A_n\subseteq P\otimes C_n.
}
\tag{4}
\]

Here \(C\to U\) is the original free coefficient inclusion. The ordinary states \(v_i,w_i\) belong to \(I\), and \(w_i\in C_n\). The integrated dual label \(\epsilon w_i\) is nevertheless retained freely.

Work over the accepted separated-mark Tate base. Write

\[
H_t(z)=Z(z/t,Q)-Z(z,Q),\qquad P_{\rm ell}(z,Q)=-z\partial_zZ(z,Q),
\tag{5}
\]

where \(P_{\rm ell}\) is distinguished from the critical module \(P\). Use the existing Cauchy and old-node state frames. In an ordinary-coordinate trivialization, denote by \(\mathcal J(u;h(z)\,dz)\) the raw integrated current, so that no additional state-weight power of \(z\) is hidden in this notation. Set

\[
f(z)=-H_t(z)z^{n-1},\qquad
g(z)=z^nZ'(z,Q)=-P_{\rm ell}(z,Q)z^{n-1},
\]
\[
\boxed{
a_i=\mathcal J(v_i;f\,dz)=-D_{v_i},\qquad
k_i=\mathcal J(\epsilon w_i;g\,dz)=O_{w_i}.
}
\tag{6}
\]

The current \(a_i\) is an ordinary \(I\)-labelled current with both marked poles. The current \(k_i\) is the actual old dual-\(C\) current. These are the established global Cauchy and old kernels, with their node and deck terms; their Lie bracket is taken in that actual current algebra.

Let

\[
m_0=\mathbf1\otimes\mathbf1,\qquad
m_1(v)=v\otimes\mathbf1,\qquad
m_t(v)=\mathbf1\otimes\vartheta_t(v),
\qquad e=E_d.
\tag{7}
\]

Here \(\vartheta_t\) is the supplied coordinate transport at the auxiliary mark. Both \(m_1(v)\) and \(m_t(v)\) have physical color zero; no \(\epsilon\) is inserted in them. The exact vacuum creation action is

\[
\boxed{a_i m_0=m_1(v_i)-m_t(v_i).}
\tag{8}
\]

Moreover \(k_i m_0=k_i m_1(v_i)=0\): its main action lands in the actual quotient by \(\epsilon C\), and its auxiliary action is regular on the vacuum. The same current can act nontrivially on \(m_t(v_i)\), since the auxiliary dual coefficient remains free. The scalar current \(e\) is central and acts by zero on these marked coefficients.

## A three-current boundary with both marked faces

Use the actual augmented module-bar differential and write

\[
A_2(m;e,k)=m[e|k]-m[k|e].
\tag{9}
\]

Let \(\operatorname{Alt}_3(m;e,a,k)\) be the signed six-term antisymmetrization. Its boundary, using the preceding actions, is

\[
\boxed{
\beta\operatorname{Alt}_3(m_0;e,a_i,k_i)
=
A_2(m_1(v_i);e,k_i)
-A_2(m_t(v_i);e,k_i)
+A_2(m_0;e,[a_i,k_i]).
}
\tag{10}
\]

This is a direct ordinary-current identity. It retains the two marked coefficient faces and the fused-current face.

Define the actual lift-cycle family and its displayed transfer chain by

\[
q_X^\mu=\frac13\sum_iA_2(m_1(v_i);e,k_i),
\qquad
\mathcal T_X^\mu
=\frac13\sum_i\operatorname{Alt}_3(m_0;e,a_i,k_i).
\tag{11}
\]

The first is a literal cycle, since \(k_i m_1(v_i)=0\). Equation (10) gives

\[
\boxed{
q_X^\mu=\beta\mathcal T_X^\mu+\mathcal R_X^\mu,
}
\tag{12}
\]

where

\[
\boxed{
\mathcal R_X^\mu
=\frac13\sum_iA_2(m_t(v_i);e,k_i)
-\frac13\sum_iA_2(m_0;e,[a_i,k_i]).
}
\tag{13}
\]

Thus the old dual-\(C\) cycle has been reduced to a specified auxiliary/fused cycle. The relation uses the actual critical states in (4), not an auxiliary representation of their matrix labels.

The two summands in (13) need not be cycles separately. The actual current action gives

\[
\boxed{
[a_i,k_i]m_0=k_i m_t(v_i).
}
\tag{14}
\]

Indeed \(k_i m_0=0\) and \(k_i m_1(v_i)=0\), while (8) is retained. Since
\(\beta A_2(m;e,k)=km[e]\) under these scalar-current conditions, equation (14) proves
\(\beta\mathcal R_X^\mu=0\) directly. Discarding the auxiliary free-color action would destroy this equality.

## The complete finite fused state list

The actual raw current bracket is

\[
[\mathcal J(v;f\,dz),\mathcal J(\epsilon w;g\,dz)]
=
\sum_{j\ge0}
\mathcal J\!\left(\epsilon(v_jw);
(\partial_z^{[j]}f)g\,dz\right),
\qquad
\partial_z^{[j]}=\frac1{j!}\partial_z^j.
\tag{15}
\]

The divided derivative is integral on the accepted Laurent expansions. No factorial is inverted in applying (15).

For the row (4), define actual states

\[
\boxed{
F_j^\mu(X)=\frac13\sum_i(v_i(X))_j w_i.
}
\tag{16}
\]

They have weight \(2n-j-1\). Truncation and CFT type make the whole list finite:

\[
0\le j\le2n-1.
\tag{17}
\]

The states belong to \(I\cap C\): the ordinary \(I\)-state products remain in the ideal \(I\), and every ordinary mode preserves the actual \(C\)-lattice. Consequently

\[
\boxed{
\mathcal F_X^\mu:=\frac13\sum_i[a_i,k_i]
=
\sum_{j=0}^{2n-1}
\mathcal J\!\left(\epsilon F_j^\mu(X);
(\partial_z^{[j]}f)g\,dz\right).
}
\tag{18}
\]

The entire bracket has the original global current admissibility. Formula (18) is its expression in the indicated local trivialization; no separate global extension of a truncated subset of its terms is assumed.

The conformal-line hypothesis gives \(A_1=0\), so \(F_{2n-2}^\mu=0\). The term \(F_{2n-3}^\mu\) lies on the conformal line, the term \(F_{2n-1}^\mu\) is scalar, and all remaining nonzero terms are the actual nonvacuum fused states. They are retained in (18), with their coefficients.

The raw scalar and conformal terms cannot generally be replaced by invariant-pairing contractions of \(v_i,w_i\). The rows need not be primary. The opposite-coordinate corrections used next are therefore kept explicitly.

## The conformal and vacuum returns have different coefficients

The established [full conformal channel](full-dyadic-channel.md#the-entire-critical-pairing-channel) supplies actual finite ordinary words \(B_w^\dagger\), with

\[
B_w^\dagger v=\frac{B(w,v)}{12}\omega
\quad(v,w\in P).
\tag{19}
\]

Replacing its single \(w\)-label by the physical dual label gives the corresponding one-color word on the free auxiliary module. Applying it to the actual row gives the exact conformal readout

\[
\boxed{
\frac13\sum_iB_{w_i}^\dagger v_i(X)
=\frac{\mu}{3n}c_2(X)\omega.
}
\tag{20}
\]

Here
\(\sum_i S(w_i,v_i(X))=\mu c_2(X)\), by (2)–(3). Thus (20) has a unit coefficient on a unimodular normalized channel when \(c_2(X)\) is a unit. It is a return to the conformal line, not to the original vacuum.

The actual opposite-coordinate vacuum contraction instead is

\[
\boxed{
\frac{(-1)^n}{3}
\sum_i\sum_{r\ge0}
(L_1^{[r]}v_i(X))_{\,2n-r-1}w_i
=\frac{4\mu}{n}c_2(X)\mathbf1.
}
\tag{21}
\]

The sum is finite. To prove (21), expand the opposite field

\[
Y^o(v,z)
=Y(e^{zL_1}(-z^{-2})^{L_0}v,z^{-1}).
\]

For two weight-\(n\) states, its vacuum component is \(B(v,w)\), and its constant term is exactly
\((-1)^n\sum_r(L_1^{[r]}v)_{2n-r-1}w\).
Summing and using \(B=\nu^{-1}S\) gives the coefficient in (21).

All divided positive-coordinate states in (21) belong to the supplied lattice. The \(r>0\) terms cannot be removed unless they actually vanish. In particular the single raw coefficient \(F_{2n-1}^\mu\) is not silently identified with (21).

The scalar return in (21) lies in the original scalar-label ideal \(4R\mathbf1\) on this odd dyadic branch. It is not a unit vacuum comparison. Closing the earlier tensor channel through the original vacuum still retains
\(\kappa^2=(12n)^2\).
Equations (20) and (21) give exact physical normalization data for a proposed comparison of the residual; they are not asserted to be chain projections annihilating \(\mathcal R_X^\mu\).

## The exact remaining action-cone equation

The [actual current action-cone projection](colored-current-action-cone.md#an-explicit-projection-to-the-action-cone) sends (13) to

\[
\boxed{
\mathcal R(\mathcal R_X^\mu)=(0,r_X^\mu[e]),
}
\tag{22}
\]

where the coefficient is the actual vector

\[
\boxed{
r_X^\mu
=\frac13\sum_i
\left(
k_i\otimes m_t(v_i)
-[a_i,k_i]\otimes m_0
\right).
}
\tag{23}
\]

Both integrated dual labels remain free. The actual diagonal action satisfies

\[
\mu_{\rm act}(r_X^\mu)=0
\tag{24}
\]

by (14), and \(r_X^\mu[e]\) is an ordinary-bar cycle because the central scalar current acts by zero.

The residual has an ordinary-current filler exactly when there are actual finite chains \(y,x\) satisfying

\[
\boxed{
\beta y=-r_X^\mu[e],\qquad
\beta x=-\mu_{\rm act}y.
}
\tag{25}
\]

The finite inverse construction of the action-cone comparison then recovers its filler in the original current module bar. Together with \(\mathcal T_X^\mu\), this would fill the displayed cycle \(q_X^\mu\).

Unlike a primary filler confined to old dual-\(C\) currents with auxiliary vacuum, a filler of (23) can involve auxiliary nonvacuum states and currents with an auxiliary pole. The second equation in (25) therefore cannot be omitted merely because (24) holds for the original coefficient cycle. Formula (24) ensures that the second obstruction is defined; it does not fill it.

## The original source remains present

For \(\mu=1\), (4) is the literal four-lift \(c_X=4t_X\). For a general conductor it is the actual \(4\mu\)-lift, and (12) is a relation on that very input. It does not turn \(4\mu\) into the original coefficient denominator four.

The same construction is linear in the input row and therefore applies to the actual four-lift of the selected remainder \(s_T\). Its corresponding auxiliary/fused residual remains part of the comparison. The zero scalar period of \(s_T\) does not discard its order-four coefficient class or the nonzero root Tor cycle.

Finally \(\mathcal T_X^\mu\) is an ordinary-current chain and its Hopf image lies in the current section. It does not itself produce the required kernel component
\(\eta_t=p_t-J\rho p_t\).
A native comparison preserving the original connecting class must still retain
\(Z_t=[4\eta_t]\), as in the [prescribed relative Connes condition](prescribed-relative-connes-class.md#the-connecting-class-must-lie-in-the-retraction-kernel).

The concrete new multiplication step is (12)–(18): the ordinary quadratic row is transferred to an explicit closed auxiliary/fused residual involving the full finite OPE list. Its conformal and original-vacuum normalizations are (20)–(21), and its exact remaining filling equation is (25). No filler of that residual, no native \(h_2\) for the prescribed source family, and no selected-phase cancellation are asserted.
