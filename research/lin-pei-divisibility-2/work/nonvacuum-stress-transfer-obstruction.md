# Nonvacuum stress transfer obstruction

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 32 from \(\mathtt{2e9d65c}\). The nonvacuum term in [the full Tate stress reduction](full-tate-stress-lift-reduction.md) has an explicit integral current-bar transfer to a derivative kernel. An integral detector on the entire actual divided-translation string proves that repeated holomorphic stress transfers cannot fill the resulting cycle. The detector is nonzero already at the node and is witnessed by the retained auxiliary \(\epsilon U\)-action.

This is an obstruction for a specified current and coefficient sector. Additional pole currents, other coefficient states, and native collision relations are not excluded. The fixed-root coefficient is not made exact by adjoining a unary cell for an integrated field.

## The actual coefficient and current

Keep the notation and lattice conditions of the full Tate reduction:

\[
c=\frac m\kappa\omega\in C_2,\qquad
\kappa=12n,\qquad \lambda\omega\in I_2,
\]
\[
e=E_d,\qquad a=J_{\lambda\omega}(1),\qquad
k_g=J_{\epsilon c}(g),\qquad D=z\partial_z.
\tag{1}
\]

Assume \(c\ne0\) and \(\lambda\ne0\) when asserting nonvanishing. The old function \(g\) is integral, has only the old marked pole, and satisfies the specified node condition. The auxiliary coefficient is the genuine vacuum. Write

\[
\widehat v=v\otimes\mathbf1,\qquad K_0=T+L_0,
\qquad
A_2(w;e,k)=w[e|k]-w[k|e].
\tag{2}
\]

The actual marked actions and geometric adjoint are

\[
a\widehat v=\lambda\widehat{K_0v},\qquad
[a,k_g]_{\rm geom}=-\lambda k_{Dg}.
\tag{3}
\]

The first formula follows by expanding \(z=1+s\): the holomorphic stress current has precisely the local coefficients giving \(T+L_0\). It is regular at the auxiliary vacuum. The second formula is the \(f=1\) case of the established geometric stress bracket; its central term is zero.

Every \(k_g\) annihilates \(\widehat v\) for \(v\in A\). Its main action factors through \(\epsilon C=0\), and its auxiliary coefficient is regular on the vacuum. This does not kill the integrated current or its action on other auxiliary states. The scalar current \(e\) is central and acts by zero on these coefficients.

## The explicit transfer chain

Put

\[
\mathcal T_g(v)=
\operatorname{Alt}_3(\widehat v;e,a,k_g).
\tag{4}
\]

The direct six-term module-bar boundary gives

\[
\boxed{
\beta\mathcal T_g(v)
=\lambda A_2(\widehat{K_0v};e,k_g)
-\lambda A_2(\widehat v;e,k_{Dg}).
}
\tag{5}
\]

This is an actual degree-three chain in the geometric-adjoint current bar. No inverse to \(\lambda\) is used.

For the nonvacuum remainder of the Tate reduction, take \(v=\omega\) and \(g=V\). With

\[
\mathcal R_V=A_2(\widehat{K_0\omega};e,k_V),
\qquad
\mathcal S_V=A_2(\widehat\omega;e,k_{DV}),
\]

equation (5) reads

\[
\boxed{\lambda(\mathcal R_V-\mathcal S_V)
=\beta\mathcal T_V(\omega).}
\tag{6}
\]

In particular, adding \(30\mathcal T_V(\omega)\) to the chain \(\mathscr F\) of the full Tate reduction replaces its boundary term \(-30\lambda\mathcal R_V\) by \(-30\lambda\mathcal S_V\), with every other displayed term retained. The derivative kernel is completely explicit:

\[
\boxed{DV=V-3P^2+12S_1P+(S_1-12S_1^2-a_4).}
\tag{7}
\]

For the raw OPE representative, the same transfer additionally retains

\[
\lambda A_2(\widehat v;e,\mathcal N_c(g)),
\qquad
\mathcal N_c(g)
=J_{\epsilon Tc}(g)+J_{\epsilon c}((D+2)g).
\tag{8}
\]

Thus (5) does not remove an integrated translation-null label in the raw presentation. Nor does it install a unary differential on \(\widehat v\) at the fixed root.

## An integral detector for every divided translate

Let

\[
\mathcal L_\omega
=\bigoplus_{r\ge0}R\,T^{(r)}\omega
\subseteq A,\qquad T^{(r)}=T^r/r!.
\tag{9}
\]

These are actual states of the integral coordinate-stable lattice. They have distinct conformal weights, and none is zero: the identity
\(L_1T^{(r)}\omega=(r+3)T^{(r-1)}\omega\) proves this inductively in characteristic zero. Consequently the displayed sum is free, whether or not it is saturated in \(A\). Only finite sums in (9) are used.

Let \(\mathcal F_{\rm old}\) denote the actual integral old kernel lattice. Define

\[
\boxed{
\Pi\bigl(k_g\otimes\widehat{T^{(r)}\omega}\bigr)
=k_{\binom{D-2}{r}g}.
}
\tag{10}
\]

The operator in (10) is integral on that lattice:

\[
\boxed{
\binom{D-2}{r}g
=z^{r+2}\partial_z^{[r]}(z^{-2}g).
}
\tag{11}
\]

On a Laurent monomial \(z^\ell\) it multiplies by the integer \(\binom{\ell-2}{r}\). It commutes with the Tate deck action, preserves the integral branch expansions, and only increases the existing old pole. At the node the two constant branch values are both multiplied by \(\binom{-2}{r}\), so their equality is preserved. Thus (10) is defined in the actual old kernel lattice, not merely after tensoring with the fraction field.

The coefficient action is

\[
K_0T^{(r)}\omega
=(r+1)T^{(r+1)}\omega+(r+2)T^{(r)}\omega.
\tag{12}
\]

Using (3), the diagonal action on the source of (10) is therefore

\[
\begin{aligned}
a\cdot(k_g\otimes\widehat{T^{(r)}\omega})
=\lambda\bigl(
&-k_{Dg}\otimes\widehat{T^{(r)}\omega}\\
&+(r+1)k_g\otimes\widehat{T^{(r+1)}\omega}
+(r+2)k_g\otimes\widehat{T^{(r)}\omega}\bigr).
\end{aligned}
\tag{13}
\]

The polynomial identity

\[
(r+1)\binom{D-2}{r+1}
+(r+2)\binom{D-2}{r}
=D\binom{D-2}{r}
\tag{14}
\]

proves

\[
\boxed{\Pi(a\cdot u)=0.}
\tag{15}
\]

This works with the actual allowed \(\lambda\), including when it is a nonunit. The scalar current \(e\) already acts by zero. Thus \(\Pi\) is an explicit map from this diagonal coefficient module to a trivial module for the two displayed ordinary currents.

For the selected coefficient,

\[
\boxed{
\Pi(k_V\otimes\widehat{K_0\omega})=k_{DV}.
}
\tag{16}
\]

The detector therefore controls every finite sequence of holomorphic stress transfers involving actual divided translates, rather than only the single step (6).

## The detected current is nonzero

At \(Q=0\), with \(x=(z-1)^{-1}\), the actual kernels satisfy

\[
P=x(x+1),\qquad V=xP,\qquad D=-P\partial_x.
\]

Hence

\[
\boxed{DV=-x^2(x+1)(3x+2)\ne0.}
\tag{17}
\]

This is also a nonzero actual current, rather than only a nonzero formal kernel. Its coefficient \(h(z)=zDV(z)\) is regular at the generic auxiliary mark \(z=t\). Act there on the allowed ordinary state \(\lambda\omega\in I\subseteq A_I^\circ\). The output has weight-three component

\[
\lambda h(t)\,\epsilon Tc,
\tag{18}
\]

up to the specified invertible coordinate transport. It is nonzero in the retained free auxiliary \(\epsilon U\): \(h(t)\ne0\), \(c\ne0\), and \(Tc\ne0\). The remaining stress terms have weights two and zero and cannot cancel this component. Thus \(k_{DV}\) is nonzero in the geometric current image as well. Its nonzero nodal coefficient proves nonvanishing over the full Tate base.

The same argument shows that any nonzero scalar multiple of \(k_{DV}\) remains nonzero over the standing characteristic-zero coefficient ring. In particular the factors \(30\lambda\) in the actual reduction do not nullify the detector.

## The precise restricted bar obstruction

Restrict the ordinary current algebra to the commuting labelled lines generated by \(a\) and \(e\), and restrict the color-zero coefficient states to (9) with auxiliary vacuum. The integrated dual kernels are \(k_g\) with \(g\in\mathcal F_{\rm old}\). This is a stable sector for the geometric adjoint and the actual coefficient action.

The first source component in the accepted action-cone contraction sends the nonvacuum two-cycle to

\[
\zeta_V=(k_V\otimes\widehat{K_0\omega})[e].
\tag{19}
\]

The map (10), together with the ordinary-current quotient \(a\mapsto0\), sends (19) to

\[
k_{DV}[e]
\tag{20}
\]

in the augmented bar of the single polynomial current \(S[e]\) with trivial coefficient module. This degree-one class is nonzero. Explicitly, the functional extracting the coefficient of \(e\) from an augmentation-ideal entry kills every degree-two bar boundary and takes (20) to \(k_{DV}\ne0\). This argument uses the explicit polynomial algebra of one free central line, not a PBW assertion about the full current algebra.

Consequently, **no finite ordinary-bar filler of \(\mathcal R_V\) exists using only these holomorphic stress actions and divided translates.**

The same conclusion holds for every nonzero scalar multiple, including the actual \(30\lambda\mathcal R_V\). A raw filler confined to this sector would give a geometric filler after its specified comparison; retaining the additional labels in (8) therefore cannot make this restricted strategy succeed. This is not permission to erase those labels in the original complex.

No conclusion about survival after adjoining arbitrary pole-current actions, other coefficient states, or actual collision boundaries follows from this restricted obstruction. Those additions can supply relations not seen by \(\Pi\). The result identifies precisely why repeated transfer of \(K_0\) from the fixed coefficient to the kernel does not close the full Tate reduction. The original old \(I\)-source, free integrated and auxiliary colors, source degree, and root Tor term remain unchanged.
