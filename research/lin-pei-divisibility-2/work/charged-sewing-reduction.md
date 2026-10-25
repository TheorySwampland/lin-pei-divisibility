# Charged sewing reduction

## Scope

The retained charged interface correction admits an exact reduction to a finite Zhu-algebra trace on the selected seed space \(V_n\). The charged level-\(2N\) inverse Gram matrix in the preceding calculation is not an independent arithmetic input: adjointness and skew symmetry remove it. The remaining inputs are actual base pairings at weights \(N\) and \(2N\), coordinate factorials, and the resulting Zhu action.

The new nonopposite three-charge product and the four-charge normal-product pairing have a precise geometric interpretation. For the large prime permutation base, they are seed conformal-block data at genus at least \(n\) and \(2n\), respectively. A concrete three-charge curve has smooth proper reduction at two and three. These statements identify the retained multiplication data; they do not give integral conformal-block descent or a new divisibility conclusion.

## Actual setup

Use [the selected charged interface construction](selected-charged-interface-trace.md), with \(V\) eligible of central charge \(24n\), a prime \(m>\max(2n,3)\), and

\[
U=(V^{\otimes m})^{C_m},\qquad
B=U\otimes U,\qquad
N=2nm.
\tag{1}
\]

The actual endpoint \(W=W_+\) contains

\[
\mathcal M=U_{1,0}\otimes U_{-1,0},\qquad
\overline{\mathcal M}=U_{-1,0}\otimes U_{1,0},
\qquad
\mathcal M_N\cong V_n\otimes V_n,
\tag{2}
\]

and both charged modules vanish below weight \(N\). Their weight-\(N\) states are primary. The physical reflection \(r_0\) gives a semilinear isomorphism \(f:U_{1,0}\to U_{-1,0}\), and

\[
J(v\otimes w)=f^{-1}(w)\otimes f(v),\qquad
J^2=1,\qquad
\operatorname{Tr}_{\mathcal M_N}J=d_n.
\tag{3}
\]

The choice of scalar in \(f\) cancels from \(J\). No lift of \(J\) to the full extension is used.

Normalize the invariant bilinear form by \((\mathbf1,\mathbf1)=1\). Let \(x_i\in\mathcal M_N\), \(y^i\in\overline{\mathcal M}_N\) be actual OPE-dual bases. Since \(N\) is even and these states are primary, their OPE pairing equals their invariant pairing. Define

\[
X_i=(Jx_i)_{2N-1},\qquad
Y_i=(y^i)_{-1},\qquad
r=1\otimes r_0,\qquad
D=mrP_B.
\tag{4}
\]

In the notation of the preceding note, put

\[
\begin{aligned}
F_0&=[q^0]\sum_i\operatorname{Tr}_W(DX_iY_iq^{L_0-N}),\\
G_{\mathrm{sh}}&=[q^N]\sum_i\operatorname{Tr}_W(DY_iX_iq^{L_0-N}),\\
E_0&=[q^0]\sum_i\operatorname{Tr}_W([D,X_i]Y_iq^{L_0-N}).
\end{aligned}
\tag{5}
\]

The already established exact cyclicity identity gives \(E_0=F_0-G_{\mathrm{sh}}\). The calculation here addresses these retained coefficients, not the previously evaluated vacuum coefficient of the correction.

All adjoints below use the nondegenerate invariant bilinear form. No positive Hermitian form is assumed.

## Top-space reduction

For \(b\in B_N\), define a mode word on either charged top space by

\[
S_b=\sum_{j=0}^{N}\frac{(-1)^j}{j!}
L_{-1}^j b_{j-1}.
\tag{6}
\]

Skew symmetry, expanded at the coefficient of \(z^0\), gives

\[
x_{-1}b=S_bx,\qquad x\in\mathcal M_N
\text{ or }\overline{\mathcal M}_N.
\tag{7}
\]

The sum truncates at \(N\), since \(b_{j-1}x\) would otherwise have weight below the charged ground weight. The primary adjoint formula is

\[
(x_s)^\dagger=x_{2N-s-2}.
\tag{8}
\]

For general \(b\in B_N\), the full adjoint in (6) is

\[
S_b^\dagger=
\sum_{j,u=0}^{N}\frac{(-1)^j}{j!u!}
(L_1^u b)_{2N-u-j-1}L_1^j.
\tag{9}
\]

Choose actual Gram-dual bases \(b_\alpha,b^\alpha\) of \(B_N\). Moving the mode in (8) across the pairing and using (7) gives

\[
\begin{aligned}
\frac{F_0}{m}
&=\sum_{i,\alpha}
\bigl(S_{r b^\alpha}Jx_i,S_{b_\alpha}y^i\bigr)\\
&=\sum_\alpha\operatorname{Tr}_{\mathcal M_N}
\bigl(S_{b_\alpha}^\dagger S_{r b^\alpha}J\bigr).
\end{aligned}
\tag{10}
\]

Thus the inverse Gram matrix on \(\overline{\mathcal M}_{2N}\) disappears. The top OPE-dual contraction is exactly the ordinary trace in the second line; no independent top Gram inverse remains there either. The actual base dual \(b^\alpha\), the displayed factorials and the charged module action remain.

Equation (10) is an explicit Zhu-algebra trace. Write \(A(B)\) for the ordinary Zhu algebra and \(\rho\) for its action on the lowest space \(\mathcal M_N\). Every finite degree-zero word in (9) times (6) can be reduced to such an action. For example, for a degree-zero two-mode word \(u_pv_q\), let \(d=\operatorname{wt}(v)-q-1\). On a lowest space its reduction is

\[
u_pv_q\longmapsto
\begin{cases}
0,&d<0,\\
o(u*v),&d=0,\\
\displaystyle\sum_{j\geq0}\binom pj o(u_jv),&d>0.
\end{cases}
\tag{11}
\]

The last case moves the lowering mode to the right, where it kills the lowest space. The commutator sum is finite. Repeating this operation for longer words, and combining the remaining zero modes with the Zhu product, gives an explicit class \(\Theta_N(b,c)\in A(B)\) representing \(S_b^\dagger S_c\) on the top space. Consequently,

\[
K_N=\sum_\alpha\Theta_N(b_\alpha,r b^\alpha),\qquad
F_0=m\operatorname{Tr}_{\mathcal M_N}(J\rho(K_N)).
\tag{12}
\]

This is a finite mode calculation in the actual base, rather than a claim that \(K_N\) is scalar or central.

## Shifted return and selected defect

The second retained term has its own exact top-space reduction. For \(d\in B_{2N}\) and a charged top state \(x\), skew symmetry gives

\[
x_{2N-1}d=o(d)x.
\tag{13}
\]

Indeed, every positive derivative term would contain a vector below the charged ground weight, and the remaining sign is positive because \(2N\) is even.

Let \(d_\beta,d^\beta\) be actual Gram-dual bases of \(B_{2N}\), and use the standard bilinear adjoint anti-involution on the Zhu algebra,

\[
\tau=e^{L_1}(-1)^{L_0}.
\tag{14}
\]

Taking the trace on \(B_{2N}\), applying (8) and (13), and moving the remaining zero mode across the pairing gives

\[
\begin{aligned}
C_{2N}&=\sum_\beta\tau(r d^\beta)*d_\beta\in A(B),\\
G_{\mathrm{sh}}&=m\operatorname{Tr}_{\mathcal M_N}
\bigl(J\rho(C_{2N})\bigr).
\end{aligned}
\tag{15}
\]

The order in \(\tau(r d^\beta)*d_\beta\) is part of the formula. In particular, the retained correction is

\[
\boxed{E_0=m\operatorname{Tr}_{\mathcal M_N}
\bigl(J\rho(K_N-C_{2N})\bigr).}
\tag{16}
\]

Finally, \(A(B)=A(U)\otimes A(U)\). Let \(\rho_+\) denote the action of \(A(U)\) on the lowest space of \(U_{1,0}\), identified as a vector space with \(V_n\). Under \(f\), the operator \(J\) is the interchange of the two tensor factors, so

\[
\operatorname{Tr}_{\mathcal M_N}(J\rho(a\otimes b))
=\operatorname{Tr}_{V_n}\bigl(\rho_+(a*r_0(b))\bigr).
\tag{17}
\]

Define the linear multiplication map

\[
\mu_{r_0}:A(U)\otimes A(U)\longrightarrow A(U),\qquad
\mu_{r_0}(a\otimes b)=a*r_0(b).
\tag{18}
\]

It is not asserted to be an algebra homomorphism. With

\[
\kappa_N=\mu_{r_0}(K_N-C_{2N}),
\tag{19}
\]

the exact selected defect is

\[
\boxed{E_0=m\operatorname{Tr}_{V_n}\bigl(\rho_+(\kappa_N)\bigr).}
\tag{20}
\]

The action in (20) is the \(U\)-module Zhu action supplied by the permutation-twisted realization, not the Zhu action of the holomorphic seed VOA \(V\). The distinction permits a non-scalar action on \(V_n\).

Equations (12), (15) and (20) remove an independent charged sewing Gram from the problem. They retain the inverse base Gram matrices at weights \(N\) and \(2N\), the factorials in (6), (9) and (14), and the actual action of \(\kappa_N\). No unimodularity, arithmetic lattice stability, or vanishing of this selected trace has been proved. In particular, transposing the bilinear pairing reverses the charged orientation of each term; it does not identify the distinct base-weight contributions in (12) and (15).

## Three-charge product

There is a new genus-zero VOA product when the charges are not opposite. For every nonzero \(a\in\mathbb Z/m\), set

\[
\mathcal M_a=U_{a,0}\otimes U_{-a,0}.
\tag{21}
\]

Its critical top again has weight \(N\) and is \(V_n\otimes V_n\). For \(a,b,c\ne0\) with \(a+b+c=0\), and primary top states \(x,y,z\) of those charges, put

\[
x\star y=x_{N-1}y.
\tag{22}
\]

All pair sums are nonzero charges, so the outputs in (22) are again top states. The vacuum projection of the full iterate identity gives only the invariant-pairing symmetry

\[
(x\star y)_{2N-1}z
=y_{2N-1}(x\star z).
\tag{23}
\]

The descendant terms are essential in this reduction. More explicitly,

\[
\frac{L_1^{N-1-i}(x_i z)}{(N-1-i)!}
=\binom{2N-i-2}{N-1-i}(x\star z),
\qquad 0\leq i\leq N-1,
\tag{24}
\]

and their total coefficient in the iterate identity is

\[
\sum_{i=0}^{N-1}(-1)^i
\binom{N-1}{i}\binom{2N-i-2}{N-1-i}=1.
\tag{25}
\]

To verify (25), take the coefficient of \(t^{N-1}\) in
\((1+t)^{2N-2}(1-(1+t)^{-1})^{N-1}\).
Thus this vacuum Jacobi projection supplies symmetry, not a new vanishing relation. The nonvacuum channels retain further actual products.

## Cover and genus threshold

The relevant higher data have a rigorous cover interpretation. [Gui, Theorem 2.25](https://arxiv.org/html/2111.04662v4) identifies permutation-twisted sphere conformal blocks with the same linear functionals on their permutation covers. Theorems 3.4 and 3.6 preserve sewing and factorization; Theorems 4.10 and 4.12 identify the corresponding intertwining operators and OPE. The hypotheses apply to the present rational, \(C_2\)-cofinite, CFT-type seed. Apply this result to the full twisted tensor modules and then restrict to the charge-zero constituents, retaining the extension-product normalizations and local-coordinate choices.

For a connected prime-degree cyclic cover with \(s\) nonzero flux marks whose sum is zero, every marked monodromy is a full \(m\)-cycle. Riemann–Hurwitz gives

\[
2g-2=-2m+s(m-1),\qquad
g=\frac{(s-2)(m-1)}2.
\tag{26}
\]

For an ordinary product of the \(W_+\) sectors (21), the two physical blocks have inverse monodromies and give two components, one for each sign. Reflection identifies those covers geometrically; it supplies no complex conjugation or positive norm.

The opposite-charge contraction underlying (10) has two nonzero flux marks, hence genus zero. Its remaining insertions come from the base, consistent with the explicit base-action reduction. In contrast, the first nonopposite three-charge product has

\[
g=\frac{m-1}{2}\geq n
\tag{27}
\]

in each physical block. Thus even though (22) is a genus-zero product in the extension VOA, its full permutation-twisted realization uses seed sewing at genus at least \(n\).

The shifted return also has the actual normal-product expression

\[
\frac{G_{\mathrm{sh}}}{m}
=\sum_{i,a}
\bigl(r\bigl((y^i)_{-1}x_a\bigr),(Jx_i)_{-1}y^a\bigr)_{B_{2N}}.
\tag{28}
\]

Here \(r\) acts on the base product, not on either charged factor separately. This pairing is a coefficient of a four-twist sphere block. Applying the physical reflection to one pair still leaves four nonzero fluxes with sum zero in each block, so its cover has

\[
g=m-1\geq2n.
\tag{29}
\]

For the flux pattern \((1,1,-1,-1)\), a model is the normalization of
\(y^m=z(z-1)/(z-t)\), with four distinct branch points. Formula (15) is an exact base-Zhu encoding of this retained pairing; it does not remove its actual higher sewing content. Genus alone is not an arithmetic obstruction, and no claim is made that these data are independent of every lower-genus invariant.

## A smooth arithmetic carrier

For the three-charge pattern \((1,1,-2)\), choose the curve

\[
C_m:\quad y^m=x(x-1).
\tag{30}
\]

Write \(m=2g+1\). A smooth proper model over \(S=\mathbb Z[1/m]\) is obtained by gluing

\[
\begin{aligned}
C_0:&\quad x^2-x=y^m,\\
C_\infty:&\quad v^2-u^{g+1}v=u,
\end{aligned}
\qquad
u=y^{-1},\quad v=xu^{g+1}.
\tag{31}
\]

Each chart is finite free of degree two over the corresponding chart of \(\mathbb P^1_y\), so their union is proper and flat. The affine chart is smooth in characteristic two because its \(x\)-derivative is \(-1\). In any other residue characteristic not dividing \(m\), simultaneous vanishing of the two derivatives forces \(x=1/2\), \(y=0\), contradicting the equation. On the other chart the only point over infinity is \(u=v=0\), where the \(u\)-derivative is \(-1\). Hence the model is smooth at every prime not dividing \(m\), including two and three.

The transition in (31) gives

\[
\pi_*\mathcal O_{C_m}
=\mathcal O_{\mathbb P^1}\oplus
\mathcal O_{\mathbb P^1}(-g-1),
\tag{32}
\]

which also computes the genus as \(g=(m-1)/2\). The reflection exchanging the two equal branch fields is

\[
x\longmapsto1-x,\qquad
v\longmapsto u^{g+1}-v.
\tag{33}
\]

At two it is the nontrivial wild order-two involution of the Artin–Schreier model. The good reduction in (31) is a geometric statement. It does not provide an integral model of the seed conformal blocks, the required OPE normalization, or a selected trace cancellation.

## Record

The retained defect has been reduced to the explicit selected Zhu action (20). The apparent independent charged level-\(2N\) Gram is eliminated, while the base pairing and coordinate conductors remain. The three-charge vacuum Jacobi calculation gives the exact symmetry (23), with all descendant returns retained. The nonopposite three-charge and four-charge channels are identified with seed sewing of genus at least \(n\) and \(2n\); (31) provides a concrete curve with good reduction at the arithmetic primes. Further progress requires control of the actual class \(\kappa_N\), its selected trace, or the corresponding integral higher sewing data.
