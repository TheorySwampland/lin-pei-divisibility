# The marked coefficient and current comparison

Twelfth-batch author derivation, awaiting review. The [entry](../ENTRY.md) has been reread in full. This continuation keeps the coefficient-dependent maps before collision. The inputs are the complete [selected collision](selected-global-collision-cycle.md), [marked Čech seam](selected-polar-cech-seam.md), and [mixed CM functional](complete-mixed-cm-functional.md). Common fused columns and fully supplied closed-cut faces are already canceled; an isolated norm detector is not assigned to the selected class.

The new target is the original finite separating contraction. Its fixed left elliptic component retains a complete unmarked genus-one covector; the right component carries the actual deformation or marked jet. This permits an exact zero on the complete current-descendant propagator channel. It does not set its exposed stress/vacuum endpoint to zero term by term. The coefficient-dependent collision and endpoint identity below keeps that endpoint until its full paired sum is formed.

## Original finite separating evaluator

Let \(S\) be the full-coordinate seed over the original DVR \(R\), and let \(Q=S^\#\) be its original physical dual. For each retained weight \(m\), write

\[
\Omega_m=\sum_a e_{m,a}\otimes e_m^a\in S_m\otimes Q_m.
\tag{1}
\]

The two actual torus covectors are \(\alpha_{1,m},\alpha_{2,m}\). Their finite generic sewing coefficient is

\[
\mathscr S_m=(\alpha_{1,m}\otimes\alpha_{2,m}^{\#})(\Omega_m)
=\alpha_{1,m}^{\mathsf t}G_m^{-1}\alpha_{2,m}.
\tag{2}
\]

The finite separating series retains the original sewing power \(\varepsilon^m\), the two raw character normalizations, and the physical Gram matrix \(G_m\). Its relative value is the actual discriminant pairing from [the two-current separating source](genus-two-separating-source.md#literal-mixed-sewing). No integral extension of the generic genus-two vacuum form is asserted. The first primal and second relative current evaluators give a well-defined map on that actual tensor source to the original coefficient quotient \(K/R\); this map is not replaced by an ordinary-dual perfect pairing.

For an actual homogeneous mode word \(A:S_m\to S_{m+d}\), the original propagator has the exact identity

\[
(A\otimes1)\Omega_m=(1\otimes A^\dagger)\Omega_{m+d}.
\tag{3}
\]

Here the two sides lie in \(S_{m+d}\otimes Q_m\), and \(A^\dagger:Q_{m+d}\to Q_m\) is the complete original adjoint. For a mark \(B_m\), define \(\Omega_m(B)=(B_m\otimes1)\Omega_m\). Actual branch coefficients \(k_m^+,k_m^-\) then give

\[
\boxed{
\begin{aligned}
&k_m^+\varepsilon^m(A\otimes1)\Omega_m(B)
-k_m^-\varepsilon^{m+d}(1\otimes A^\dagger)\Omega_{m+d}(B)\\
&=(k_m^+\varepsilon^m-k_m^-\varepsilon^{m+d})
(AB_m\otimes1)\Omega_m\\
&\quad+k_m^-\varepsilon^{m+d}
((AB_m-B_{m+d}A)\otimes1)\Omega_m.
\end{aligned}}
\tag{4}
\]

This is a state-valued identity before either torus evaluator. It separates the actual coefficient mismatch from the actual marked endpoint action. All finite words are composed before the selected cutoff; a coefficient with a pole retains the necessary extra grades before truncation. Equation (4) is not the matched-coefficient relation with its mismatch deleted.

Applying (2) to (4) is the original scalar current/endpoint interface on the separating base. In particular, no matrix trace is substituted for a physical two-torus contraction. A vanishing established on one complete torus covector before this contraction is nevertheless an exact zero, even if the other physical leg has denominators.

## Current-descendant channel of the complete left covector

For \(x\in S_1\), the complete genus-one current trace is zero at every ordinary grade. For the retained grade \(r\), put

\[
\chi_r(x)=\operatorname{Tr}_{S_r}x_0,\quad
A_{p,r}(x)=\operatorname{Tr}_{S_r}L_{-p}x_p,\quad
C_{p,r}(x)=\operatorname{Tr}_{S_r}x_{-p}L_p.
\tag{5}
\]

The complete current trace gives \(\chi_r=0\). Rectangular cyclicity and \([x_p,L_{-p}]=[L_p,x_{-p}]=px_0\) give finite recursions with zero initial term, hence \(A_{p,r}=C_{p,r}=0\). The same holds after a scalar energy mark on each grade.

The [actual global circle-current row](ternary-marked-current-relation.md#an-exact-global-row-without-an-elliptic-tail) is \(R_X(\omega,x;q)=\omega\circ x\), with no positive-\(q\) tail. For a regular multiplier \(k(t)=\sum k_jt^j\), its exact state-valued coefficient map is

\[
R_{kX}(\omega,x)=k_0(\omega\circ x)+k_1(\omega*x)
+k_2(Tx+2x)+k_3x.
\]

Thus coefficient multiplication is not replaced by a scalar multiple of \(\kappa\). For the full singular original coefficient, every retained polar descendant has the [finite normal-order expression](ternary-marked-current-relation.md#every-polar-descendant-has-a-finite-marked-trace), for \(m\ge2\),

\[
\begin{aligned}
\operatorname{Tr}_{S_r}o(L_{-m}x)
={}&(-1)^{m-2}(1+(m-1)r)\chi_r\\
&+\sum_{p=1}^r\binom{p-2}{m-2}A_{p,r}
+(-1)^{m-2}\sum_{p=1}^r\binom{p+m-1}{m-2}C_{p,r}=0.
\end{aligned}
\tag{6}
\]

The binomial with upper entry \(-1\) has its usual integral generalized value. Formula (6) is the full descendant observation in the actual polar \(X\Delta_3X\) current, whose identity face has \(m\le9\). Every divided translation of a zero observation is zero by the exact zero-mode translation formula. This proves vanishing on the finite current-descendant submodule used by the coefficient comparison, not merely on a primary projection.

Positive Virasoro coordinate operators preserve this submodule: commuting them through a single \(L_{-m}\) and divided translations leaves the same current module, and no vacuum vector is created from a primary weight-one current. Thus the complete original coordinate transport preserves this zero.

On the actual separating chart the plumbing coordinates satisfy

\[
r_1r_2=s,\qquad
q_i=\frac{r_i}{(1+a_i r_i^2-r_i^4)^{1/2}},
\quad a_1=\beta,\ a_2=t.
\tag{7}
\]

The full state action of (7) is retained. In the current-descendant channel it has no vacuum contact. Its stress-state action does have the original conformal contact and is not included in the zero just proved.

Let \(C_m\) denote the resulting retained current-descendant block of the original propagator. The fixed left unmarked covector obeys \(\alpha_{1,m}|_{C_m}=0\). Consequently

\[
\boxed{
(\alpha_{1,m}\otimes\alpha_{2,m}^{\#})(\Omega_{C_m})=0
}
\tag{8}
\]

for the original block propagator, with any specified right deformation or marked covector. For the weight-four current-descendant block, its accepted unit projection supplies the actual block decomposition; no new perfect lattice is introduced. At weights with no such integral projection, (8) is used only for a supplied literal current-descendant tensor or after the actual generic block map, retaining its denominators. The zero itself precedes the physical pairing.

## Actual coefficient difference before collision

Use the raw ordered two-current source and its original functional-dual endpoint. For a coefficient regular along the collision diagonal, write

\[
k(z_1,z_2)=\sum_{j\ge0}k_j(z_2)(z_1-z_2)^j,
\qquad k_j=\left.\partial_1^{[j]}k\right|_{z_1=z_2}.
\]

Put \(Q(z_2)=z_2^2\Delta_3X(1+z_2)\). The actual source difference from pulling the coefficient to the diagonal is

\[
\mathcal D_k(a,b)
=Q(z_2)\frac{k(z_1,z_2)-k(z_2,z_2)}{z_1-z_2}
\,a\otimes b\otimes\varphi\otimes v.
\tag{9}
\]

Its diagonal face is the finite exact OPE expression

\[
\boxed{
-\sum_{j\ge1}\mathsf J(a_{j-1}b;Qk_j;\varphi;v).
}
\tag{10}
\]

All four original endpoints are the literal Laurent-coefficient mode actions of (9), as derived in [the pre-collision coefficient source](precollision-coefficient-residue.md). The new identity is before Hasse quotient, original dual contraction, or point permutation. A coefficient with a diagonal pole retains its finite principal part separately; it is not assigned a nonexistent diagonal value.

For the two actual primitive labels, the higher OPE polynomial inside (10) is

\[
\begin{aligned}
(T\omega,x):&\quad -k_2Tx-2k_3x,\\
(\omega,Tx):&\quad k_1T^2x+2k_2Tx+2k_3x.
\end{aligned}
\tag{11}
\]

Thus their literal common-label sum is \(k_1T^2x+k_2Tx\). This extends to every retained Laurent coefficient. For any integer \(\nu\),

\[
(T\omega)_{\nu-1}x+\omega_{\nu-1}Tx
=(1-\nu)L_{\nu-3}x+L_{\nu-2}Tx
=T L_{\nu-2}x.
\tag{12}
\]

The original \(x,\omega\) row has the same property; for \(\nu<0\),

\[
x_\nu\omega=L_{-2}T^{[-\nu-1]}x+\nu T^{[1-\nu]}x.
\tag{13}
\]

These are exact state identities, including the finite diagonal principal part. Every resulting state is in the accepted current-descendant zero module. The [completed endpoint equality](precollision-coefficient-residue.md#laurent-extension-and-the-actual-separating-zero) is therefore zero under the supplied finite separating Ward evaluator: its four original endpoints, new polar endpoints, Hasse witness, and marked Čech seam are evaluated together. This uses the original unmarked left covector from (2), not an independently unmarked replacement of an actual inserted word.

The scalar stress/vacuum row with coefficient \(\varphi(x)\) is kept separately in that completion. Its value is not set to zero by (12). The original source coefficient and every \(1/27\) torsion cap remain attached before this equality is evaluated.

## Actual point relocation of the stress coefficient

The remaining coefficient comparison has a concrete Virasoro source. Keep the original \(Q(z)=z^2\Delta_3X(1+z)\), and form the actual ordered point-relocation chain

\[
\mathcal D^Q_B=(Q(z_1)-Q(z_2))\,
\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
\tag{14}
\]

It is the difference of the same coefficient at the two original points; no new elliptic lift is chosen. The exact collision face is

\[
\boxed{
-2\mathsf J(\omega;Q';\varphi_0;\mathbf1)
-12n\mathsf J(\mathbf1;\partial^{[3]}Q;\varphi_0;\mathbf1).
}
\tag{15}
\]

Its four original endpoints reduce, before any new pole is omitted, to

\[
-2\mathsf J(\omega;1;\varphi_0;\Omega^0(Q))
+2\mathsf J(\omega;1;\Omega^\infty(Q;\varphi_0);\mathbf1).
\tag{16}
\]

Here \(\Omega^0\) and \(\Omega^\infty\) are the two actual Laurent expansions from the [full polar primitive](polar-primitive-residue.md); they are not identified with one expansion. The extra poles and nonelliptic Čech face of (14) remain as in [the explicit relocation calculation](precollision-coefficient-residue.md#actual-relocation-of-the-fixed-stress-coefficient).

The original primitive multiplies this row by \(-\rho\), where \(\rho=\varphi(x)\). Its capped diagonal is therefore the positive, precisely normalized pair

\[
\boxed{\rho\bigl(2Q'Z_\omega+2nQ'''Z_{\mathbf1}\bigr).}
\tag{17}
\]

The completed signed endpoint/pole/Čech value is its negative. This is an equality in the actual finite source and evaluator, not a statement that either side is separately zero. The conformal and vacuum parts in (17) are the third-derivative Virasoro contact with \(c/12=2n\). In a coordinate change the stress insertion uses its full Schwarzian action, so the pair is transported together; keeping only \(Q'''\) or only the derivative current changes the row.

For each separated cubic-torsion point \(\xi\), put \(p=\xi-1\). The extra cap in this signed row has the exact factor

\[
\frac{2\rho\xi^2}{27}
\left(p^2T\omega+(2p^2+2\xi p)\omega\right),
\tag{18}
\]

with its remaining original current, functional, and opposite frame unchanged. Equation (18) is retained inside the collective residue sum; no cancellation of \(27\) is made. A Laurent principal part in an additional multiplier also keeps its finite \(L_{-m}\omega\) terms, rather than replacing the whole stress row by (17).

## A finite endpoint action that leaves the zero submodule

The preceding zero cannot be promoted to arbitrary marked maps by quotienting out the current-descendant states. The actual source already supplies a precise obstruction. At node grades one and two, the integral current-descendant projectors are

\[
p_1=I_{S_1},\qquad p_2=\tfrac12TL_1:S_2\longrightarrow TS_1.
\tag{19}
\]

The denominator two is a unit above three. For an original current \(a\) and \(A=a_{-1}:S_1\to S_2\), the endpoint difference is the actual state

\[
\boxed{
(Ap_1-p_2A)x=a_{-1}x-\tfrac12T(a_0x)=:\mathcal R(a,x).
}
\tag{20}
\]

Its exact positive Virasoro images are

\[
L_1\mathcal R(a,x)=0,\qquad
L_2\mathcal R(a,x)=a_1x=:\kappa(a,x)\mathbf1.
\tag{21}
\]

Thus the current action can leave the current-descendant block and enter the conformal weight-two block. This is an explicit coefficient/current/endpoint obstruction on the original state module, not an unspecified missing face. Its original-CM value is obtained by subtracting the true primary state over the fraction field:

\[
\epsilon_L(\mathcal R(a,x))
=\frac{\kappa(a,x)}{12n}\epsilon_L(\omega).
\tag{22}
\]

The formula is coordinate-covariant when the same actual stress frame is used on both sides. It does not assert a primal splitting of the conformal line.

For the literal physical current \(a_\varphi\), the map in (20) takes values in the original physical module; it is not asserted to be a primal current endomorphism. Skew symmetry with the original primal current and full divided translation realizes that actual mixed state. The original invariant-form convention gives \(\kappa(a_\varphi,x)=-\varphi(x)=-\rho\). The actual separating plumbing in [the mixed functional](separating-mixed-functional.md) has

\[
\tau_L^r=-2\beta f_L e,\qquad
\epsilon_L^r(\omega)=-2n\beta f_L,
\quad e=\omega/12.
\]

Consequently the original physical endpoint in (20), before the right vacuum factor, has the exact value

\[
\boxed{
\epsilon_L^r(\mathcal R(a_\varphi,x))
=-\frac{f_L\rho}{2\beta}.
}
\tag{23}
\]

All original duals remain in (20)–(23). The current zero from (8) cannot remove this value: the operator in (20) has already left that submodule. Its scalar \(\rho\) is the same one in the stress primitive and (17), so this is not an additional freely chosen cap. The complete coefficient comparison must transport those two descriptions together.

This obstruction has an actual compositional source. For any retained compatible mode maps, put \(\delta_p(A)=Ap-pA\), with the source and target projectors in their actual grades. Then

\[
\delta_p(AB)=A\delta_p(B)+\delta_p(A)B,
\qquad
\delta_p([A,B])=[A,\delta_p(B)]-[B,\delta_p(A)].
\tag{24}
\]

These identities retain the two-current OPE relation and all intermediate grades. In particular, suppressing the explicit component (20) while keeping the diagonal current action changes the source relation (24). Under an original coordinate matrix \(U\), the projector, mode and physical dual are transported together: \(p\mapsto UpU^{-1}\), \(A\mapsto UAU^{-1}\), and the dual by inverse transpose. The formulas (19) are used in their stated plumbing frame, rather than reimposed after a coordinate change. Scalar coefficients and their actual Hasse/Čech derivatives are still those in (9) and (14).

## Value on the finite separating base

The [actual finite mixed functional](separating-mixed-functional.md) supplies a fixed scalar target, not a proposed integrality axiom. Its base and action are

\[
\mathcal A_R=R[\xi,z]/(\xi^3,z^3,\xi^2z^2),\qquad
g\xi=\xi+2\zeta z^2,\quad gz=\zeta z,
\quad \beta^2=-3.
\tag{25}
\]

The ordinary physical separating contraction through \(\xi z^2\), after its original boundary and plumbing factors, is

\[
H_{\mathrm{cap}}
=-na^2+\frac{n(1-24n)a^2}{2\beta}\xi,
\qquad a=P_V(0).
\tag{26}
\]

Its actual net scalar comparison is the integral unit

\[
U=1+\left(9n+\frac{3n\beta}{2}\xi\right)z^2.
\tag{27}
\]

Thus its relative mixed coefficient is precisely

\[
\boxed{\eta_{\mathrm{sep}}=
\left[\frac{n(1-24n)a^2}{2\beta}\right]\in K/R.}
\tag{28}
\]

This is sourced by the original left trace state \(\tau_L^r\), the right relative current evaluator, and the physical conformal norm \(12n\). The current and first-order primary channels vanish on that specified finite target. A new physical dual is not substituted to obtain (26).

Our formulas identify the coefficient-dependent source which can still reach its conformal channel: the stress pair (17), its full endpoints and torsion caps, and the projector-action state (20). The source value (23) already has the same single-\(\beta\) scale as (28), with a literal evaluated coefficient \(\rho\). This is a concrete compatibility to be checked in the selected sum. It is not an identification of the Tate polar function \(Q\) with a chosen CM selector or with the geometric automorphism in (25). That identification requires the actual global coefficient/current map with the full displayed endpoint relation.

The scalar comparison (27) cannot remove (28), since it is integral. For the original integers \(n,a\), its vanishing is exactly the selected ternary square condition, as proved in the cited finite mixed calculation. The present source identities do not establish that vanishing.

## The exact remaining comparison

The ordinary current channel is different from the conformal separating contact. The latter includes the first-node stress fourth pole, the original vacuum value, and the actual scalar gauge; they can remain after (8)–(11). The current comparison retains the point and sheet actions separately through the actual coefficient bar, all Hasse relation witnesses, and the independent nonflat node and own-current Tor corrections. The holomorphic row keeps \(\alpha^3\), and every separated cubic-torsion endpoint keeps \(1/27\).

The new result is the completed current-sector zero (9)–(13), the exact global coefficient-relocation stress pair (14)–(18), and the evaluated finite obstruction (20)–(24) to treating the current-zero submodule as a current quotient. The last obstruction lies in the actual original physical module and has the original-plumbing value (23); it is more specific than an unmatched-endpoint placeholder.

The finite relative scalar target (28) is now constructed independently with the same physical normalization. What remains is to transport the complete selected point/sheet and higher-current source to that target while canceling the precise conformal coefficient pair and its endpoint action. The original nonflat node observations and current-change Tor remain in that comparison. No integral regularity of the canonical finite scalar, and no universal Lin–Pei vanishing, is inferred from the current-sector cancellation.
