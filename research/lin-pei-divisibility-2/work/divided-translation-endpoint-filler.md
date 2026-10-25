# Divided translation endpoint filler

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 31 from `564cb86`. Actual old dual currents solve the ordinary current-bar endpoint equation on the full divided-translation relation module. On the selected endpoint they give an explicit annihilator improvement, and an unscaled filler whenever the retained denominator divides \(n-1\). The filler keeps the prescribed old face. Its integral lift period remains an explicit degree-two current-bar cycle, so endpoint filling alone does not cancel the selected secondary normalization.

The constructions use the already established [Hasse old currents](horizontal-old-current-primitive.md#the-divided-translation-extension) and the actual [colored action cone](colored-current-action-cone.md). They do not add a carrier or replace the free integrated and auxiliary dual states by their main quotient.

## Actual currents for a divided-translation relation

Retain

\[
M=U/C,
\quad I_0=dR\mathbf1,
\quad \mathfrak v=\mathbf1\otimes\mathbf1,
\quad i_1(w)=\epsilon w\otimes\mathbf1.
\tag{1}
\]

The original old source has only \(I\)-labels. The new colored current algebra has integrated dual labels in \(\epsilon U\), with the genuine auxiliary \(\epsilon U\)-summand retained. Work over the standing marked coefficient ring \(S\), with the accepted full node sewing.

For \(v\in U_k\), \(k>0\), the actual geometrically old current

\[
O_j(v)=(-1)^j z^{k+j-1}\partial_z^{[j]}Z(z,Q)\,\epsilon v\,dz,
\qquad j\ge1,
\tag{2}
\]

is integral and elliptic, and has the complete vacuum action

\[
O_j(v)\mathfrak v=i_1(R_j(\bar v)),
\qquad
R_j(v)=\sum_{i=0}^j
\binom{k+j-1}{j-i}T^{(i)}v.
\tag{3}
\]

Its auxiliary action on the vacuum is zero. These statements include the full old-node condition; (2) is not a meromorphic function with an omitted deck increment.

Set

\[
\delta_r(v)=T^{(r)}v-\binom{-k}{r}v.
\tag{4}
\]

For \(r\ge1\), define the explicit allowed current

\[
\boxed{
J_r(v)=\sum_{j=1}^r
(-1)^{r-j}\binom{k+r-1}{r-j}O_j(v).
}
\tag{5}
\]

Put \(J_0=0\). The coefficients in (5) are integral. The triangular identity for (3) has the inverse

\[
\sum_{j=i}^r(-1)^{r-j}
\binom{k+r-1}{r-j}
\binom{k+j-1}{j-i}
=\delta_{ri}
\qquad(1\le i\le r).
\tag{6}
\]

Indeed the product of binomial coefficients is
\(\binom{k+r-1}{r-i}\binom{r-i}{r-j}\), and the alternating sum vanishes unless \(r=i\). Combining this with the already established Vandermonde identity for the constant coefficient gives

\[
\boxed{J_r(v)\mathfrak v=i_1(\delta_r(\bar v)).}
\tag{7}
\]

In particular the current is not introduced only by its desired action: its full global coefficient is the finite integral expression (5). Equivalently,

\[
J_r(v)=(-1)^r\left(
\partial_z^{[r]}\bigl(z^{k+r-1}Z(z,Q)\bigr)
-\binom{k+r-1}{r}z^{k-1}Z(z,Q)
\right)\epsilon v\,dz.
\tag{8}
\]

The separate terms in (8) need not be elliptic; their combination is the elliptic sum (5). Formula (5), rather than an individually quasiperiodic summand of (8), specifies the allowed current.

## An actual solution of the action-cone endpoint equation

Use the retained scalar Cauchy current

\[
\mathsf c=D_{d\mathbf1}
=\bigl(Z(z/t,Q)-Z(z,Q)\bigr)d\mathbf1\,\frac{dz}{z}.
\tag{9}
\]

It is central in the labelled current algebra and has total action zero on the actual two-mark coefficient module. Its separate scalar actions are still \((-d,+d)\); it is not divided by \(d\) or erased by passing to its total operator image.

Let

\[
\sigma(w)=[\mathsf c;i_1(w)].
\]

Since \([\mathsf c,J_r(v)]=0\) and \(\mathsf c\mathfrak v=0\), the actual two-current chain

\[
\boxed{\Psi_r(v)=[\mathsf c,J_r(v);\mathfrak v]}
\tag{10}
\]

satisfies

\[
\boxed{b\Psi_r(v)=\sigma(\delta_r(\bar v)).}
\tag{11}
\]

There is no state-product diagonal in (10). Its differential uses only the genuine current bracket and the coefficient action (7).

For the actual current-to-Hochschild map, write \(n_0=\iota(\mathfrak v)\), and put

\[
\boxed{
P_r(v)=-n_0[\mathsf c|J_r(v)]
+n_0[J_r(v)|\mathsf c].
}
\tag{12}
\]

With \(z_\sigma(w)=-\iota(i_1(w))[\mathsf c]\), the ordinary bar calculation gives

\[
\boxed{bP_r(v)=z_\sigma(\delta_r(\bar v)).}
\tag{13}
\]

This also supplies an explicit solution of the action-cone criterion. In the notation of that contraction, \(\mathsf V=\mathfrak k\otimes\mathsf M_0\) and \(\mu_{\rm act}(k\otimes m)=km\). Define the genuine ordinary-current bar chain

\[
\boxed{
y_r(v)=-(J_r(v)\otimes\mathfrak v)[\mathsf c]
\in\mathcal B_1(U(\mathfrak l),\mathsf V).
}
\tag{14}
\]

Centrality and the zero total scalar action give

\[
\beta y_r(v)=0,
\qquad
\mu_{\rm act}y_r(v)
=-i_1(\delta_r(\bar v))[\mathsf c].
\tag{15}
\]

Thus the endpoint lies in the image of \(\mu_{{\rm act},*}\) on \(H_1\) for every divided-translation relation, with \(x=0\) in the criterion. Formula (12) is its explicit ordinary-bar filler, including both orderings. This is an actual annihilation statement, rather than a restatement of the action-cone obstruction.

For constant \(v\), \(J_r(v)\) is horizontal for the marked connection. The scalar current \(\mathsf c\) still depends on \(t\). Differentiating (12) therefore retains the corresponding terms with \(\nabla_t\mathsf c\). They are not discarded merely because the differentiated scalar current has zero total action. The current-bar connection commutes with \(b\), so differentiating (13) gives the exact derivative identity with these terms present.

## The selected endpoint and its improved annihilator

Consider the actual selected endpoint from [scalar current saturation](scalar-current-saturation.md#the-actual-scalar-line):

\[
v_n=f_{2,n+1}(t,Q)T^{(n-2)}w\pmod C,
\qquad
w=\frac{\lambda}{d}\omega,
\qquad n\ge2.
\tag{16}
\]

The standing local normalization is \(\nu=u_0/d\), with \(u_0\in R^\times\), and the allowed condition is \(\lambda\omega\in I=A\cap\nu^{-1}U\). Consequently

\[
w=u_0^{-1}\nu\lambda\omega\in U_2,
\qquad dw=\lambda\omega\in I\subseteq C.
\tag{17}
\]

These are actual lattice memberships. No conformal-line assumption on all of \(V_2\) is needed. In particular \(d\bar w=0\).

Write \(r=n-2\) and \(f=f_{2,n+1}(t,Q)\). Since

\[
\binom{-2}{r}=(-1)^r(r+1)=(-1)^{n-2}(n-1),
\]

equation (13) gives the exact chain relation

\[
\boxed{
z_\sigma(v_n)
=(-1)^{n-2}(n-1)f\,z_\sigma(\bar w)
+b\bigl(fP_{n-2}(w)\bigr).
}
\tag{18}
\]

Hence the ordinary current-bar endpoint class is annihilated by the ideal quotient

\[
\boxed{((d):(n-1))\subseteq
\operatorname{Ann}_R[z_\sigma(v_n)].}
\tag{19}
\]

For a DVR this says that its order divides \(d/\gcd(d,n-1)\), up to the choice of generator. It is an upper bound; additional current relations may lower the order further. More explicitly, whenever \(a(n-1)\in dR\), the actual chain \(afP_{n-2}(w)\) fills \(a z_\sigma(v_n)\), because the first term of (18) then vanishes already in the main coefficient module.

In particular,

\[
\boxed{
d\mid(n-1)\quad\Longrightarrow\quad
p_\sigma=fP_{n-2}(w),\qquad bp_\sigma=z_\sigma(v_n).
}
\tag{20}
\]

At the relevant local-unit weights this includes \(n\equiv1\pmod4\) at two, where \((d)=(4)\), and \(n\equiv1\pmod3\) at three, where \((d)=(3)\). At odd dyadic weights \(n\equiv3\pmod4\), (19) gives an actual filler of twice the endpoint. At the relevant even dyadic weights, \((d)=(2)\) and \(n-1\) is odd, so this particular relation gives no improvement over the original coefficient annihilator. These are uniform arithmetic weight conditions, not checks of individual VOA families.

## The prescribed old face is retained

Let \(v=fT^{(n-2)}w\in U\) be the integral lift in (16). The known horizontal old-current bar satisfies

\[
bp_0(v)=-\jmath\Phi_1\Omega(v),
\tag{21}
\]

where \(\jmath\) is the actual old-source inclusion. In the sector \(d\mid(n-1)\), (20) gives the explicit solution

\[
\boxed{
p=p_\sigma-p_0(v),
\qquad bp=z_\sigma(v_n)+\jmath\Phi_1\Omega(v).
}
\tag{22}
\]

Thus the ordinary-bar extension of the actual colored degree-two primitive exists with its original old face fixed on these selected endpoints. The relative chain is \((p,-\Phi_1\Omega(v))\). Its genuine current-bar Connes image is now defined and has the required degree-three boundary. No old dual current is adjoined to the original \(I\)-source by this construction; all integrated dual fields in (12) and \(p_0\) occur in the new colored complex.

This solves the displayed degree-two comparison equation on the indicated input. It does not yet give a map on every state-product collision, every lift relation, or the full root operation.

## The remaining source period is an actual current-bar cycle

The unscaled primitive (20) is linear in the integral state \(w\), not only in its quotient class. Its value on the actual relation \(dw=\lambda\omega\) is

\[
\boxed{
d p_\sigma=fP_{n-2}(\lambda\omega),
\qquad b(d p_\sigma)=0.
}
\tag{23}
\]

The second equality follows from \(d v_n=0\); it does not set the integrated \(\epsilon\lambda\omega\)-label to zero.

This is the precise remaining period on the original coefficient resolution. Put \(L_2=R\xrightarrow{d}L_1=R\), and map its degree-one generator to \(z_\sigma(v_n)\), its degree-two generator to zero. The actual degree-one homotopy sending the degree-one generator to \(p_\sigma\) changes that source map to

\[
\boxed{F'_1=0,\qquad F'_2=-d p_\sigma.}
\tag{24}
\]

Thus the endpoint has been filled, while its derived torsion source has moved to a specified degree-two cycle. This is a chain homotopy inside the actual current bar, not a proposed map from an unrelated free carrier.

The action-cone contraction makes that period explicit. Let

\[
\zeta_r^{\mathsf c}
=(J_r(\lambda\omega)\otimes\mathfrak v)[\mathsf c].
\tag{25}
\]

The module-bar image of \(d p_\sigma\) retracts exactly to

\[
\boxed{(0,-f\zeta_r^{\mathsf c}).}
\tag{26}
\]

Both \(\beta\zeta_r^{\mathsf c}=0\) and \(\mu_{\rm act}\zeta_r^{\mathsf c}=0\) hold. The current \(J_r(\lambda\omega)\) remains integrated in the free dual lattice, while its main action vanishes because \(\lambda\omega\in C\); its auxiliary action on the chosen vacuum is zero. A filler of (23) therefore requires actual ordinary-current chains \(Y,X\) satisfying

\[
\boxed{\beta Y=f\zeta_r^{\mathsf c},
\qquad \beta X=-\mu_{\rm act}Y.}
\tag{27}
\]

This is a specific new instance of the two-stage action-cone obstruction, now with the concrete integrated state \(\lambda\omega\), the explicit Hasse kernel \(J_r\), and the retained scalar Cauchy label \(\mathsf c\). The preceding endpoint filler does not solve (27). The same issue appears for arbitrary lift changes: replacing \(w\) by \(w+c\), \(c\in C\), changes (12) by the closed chain \(P_r(c)\).

The full torsion source and its root comparison must retain (23)–(27). In particular a secondary functional on the selected cofiber can still have the original value \(\lambda n d_n/12\bmod R\); the existence of \(p_\sigma\) alone does not make that value zero or prove that the functional extends across the remaining period. The exact new result is the actual endpoint action transgression (14)–(15), the selected annihilator (19), and the fixed-old-face filler (22). The next unresolved current relation is concretely (27), together with the existing unscaled old lift-cycle equation.
