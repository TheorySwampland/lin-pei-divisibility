# The marked ternary current relation

Research date: 2026-10-28. The residual current-dual state \(\kappa\) is now realized by one exact global circle-current row with no positive-\(q\) correction. Its coefficient-dependent local collision map has an explicit finite formula, including the original singular kernel. Thus the full marked current row reduces to original current traces and finite mode-word commutators.

The complete unmarked current-descendant component vanishes before an invariant-form inverse is applied. This gives an actual cancellation on the finite separating target's unmarked left leg, while its conformal and vacuum components remain. The entry was reread in full. These are author derivations awaiting review. The original \(\alpha^3\), \(1/27\), physical vacuum, Gram pairing, Hasse/node/Tor and coefficient-action terms are retained.

## The literal residual current

Keep the complete marked trace state and current-dual functional from [the preceding source relation](marked-ternary-polarization.md#the-residual-current-image-of-a-marked-coevaluation):

\[
(L_3-2L_1L_2+3L_1^{[3]})\tau^B_{r,4}=3\kappa_r^B,
\qquad
B(\kappa_r^B,x)=\operatorname{Tr}_{P_r}B_r\,o(\omega\circ x).
\tag{1}
\]

Here \(x\in V_1\) is the original current, possibly the actual physical-dual current specified by the source. No primal replacement is made. For an integral mode-word mark \(B_r\), \(\kappa_r^B\in S_1^\#\); no primal membership is asserted. The actual residual descendant map is

\[
\Upsilon_{\tau^B_{r,4}}
=\frac{3}{2(24n-1)}\kappa_r^B.
\tag{2}
\]

Only the three-local unit \(2(24n-1)\) is inverted.

Write the original finite traces

\[
\chi_r=\operatorname{Tr}_{P_r}(B_r x_0),\quad
A_{r,p}=\operatorname{Tr}_{P_r}(B_rL_{-p}x_p),\quad
C_{r,p}=\operatorname{Tr}_{P_r}(B_rx_{-p}L_p).
\]

The circle-current operator is exactly

\[
\boxed{
\mathcal C_r(x)=o(\omega\circ x)|_{P_r}
=\sum_{p=1}^{r}p(L_{-p}x_p-x_{-p}L_p),
\qquad
B(\kappa_r^B,x)=\sum_{p=1}^{r}p(A_{r,p}-C_{r,p}).
}
\tag{3}
\]

All intermediate grades are original grades at most \(r\).

## An exact global row without an elliptic tail

Use the actual integral Tate kernel

\[
X(x,q)=\frac{x}{(x-1)^2}+\sum_{m\ge1}q^mX_m(x),
\qquad
X_m(x)=\sum_{d\mid m}d(x^d+x^{-d}-2).
\]

Every \(X_m(1+t)\), \(m>0\), vanishes to order two at \(t=0\). A current is Virasoro primary, so

\[
Y(\omega,t)x=t^{-2}x+t^{-1}Tx+L_{-2}x+tL_{-3}x+\cdots.
\]

Therefore the accepted elliptic residue operation gives the exact state equality

\[
\boxed{
\mathcal R_X(\omega,x;q)
=\operatorname{Res}_{t=0}X(1+t,q)(1+t)Y(\omega,t)x\,dt
=\omega\circ x
=L_{-3}x+2L_{-2}x+Tx.
}
\tag{4}
\]

There is no positive-\(q\) state tail in this row. This is an identity in the original Tate stress/current frame; it is not an assertion that a general holomorphic witness has no elliptic correction.

The finite marked transport formula also has a global generating expression. Put

\[
\begin{aligned}
\mathcal D_{s,p}(B,x)
=\operatorname{Tr}_{P_s}\bigl[
&(x_pB_{s+p}-B_sx_p)L_{-p}\\
&-(L_pB_{s+p}-B_sL_p)x_{-p}
\bigr].
\end{aligned}
\]

Rectangular cyclicity and the actual current–Virasoro commutator give

\[
A_{r,p}-C_{r,p}
=A_{r-p,p}-C_{r-p,p}+\mathcal D_{r-p,p}.
\]

Consequently

\[
\boxed{
\sum_{r\ge0}q^r B(\kappa_r^B,x)
=\sum_{p\ge1}\frac{p q^p}{1-q^p}
\sum_{s\ge0}q^s\mathcal D_{s,p}(B,x).
}
\tag{5}
\]

At every retained \(q\)-degree the sum is finite. Only the unit \(1-q^p\) is inverted. Equation (5) is the actual marked global Ward row; its right side keeps the insertion's original mode-word commutators. It is not set to zero by the unmarked global residue identity.

## The coefficient-dependent collision map

The coefficient placement matters. In a two-variable pre-collision coefficient, expand the actual stress variable at the retained current point. In the normalized relative coordinate \(t\), write that coefficient as \(k(t)\). This section computes that precise local residue. A coefficient frozen in the second variable has only its constant relative jet; its other point, Čech and endpoint derivatives remain in their own source faces.

If \(k(t)=\sum_{j\ge0}k_jt^j\) is regular at the collision, the complete state formula is

\[
\boxed{
\begin{aligned}
\mathcal R_{kX}(\omega,x)
={}&k_0(\omega\circ x)
+k_1(\omega*x)
+k_2(Tx+2x)+k_3x,\\
\omega*x={}&L_{-2}x+2Tx+x.
\end{aligned}
}
\tag{6}
\]

Again there is no positive-\(q\) correction: the positive-\(q\) part of \(X\) starts at \(t^2\). Expanding the nodal factor \((1+t)^2/t^2\) against the full stress/current OPE proves every term of (6).

Its marked trace is

\[
\boxed{
\operatorname{Tr}_{P_r}B_r\,o(\mathcal R_{kX}(\omega,x))
=k_0B(\kappa_r^B,x)
+k_1\left(r\chi_r+\sum_{p=1}^{r}(A_{r,p}+C_{r,p})\right)
+(k_2+k_3)\chi_r.
}
\tag{7}
\]

Thus moving a nonconstant coefficient through the literal circle-current row produces the actual stress-star/current trace and current-zero-mode contacts. They do not all carry the factor three of (1).

For a singular coefficient, keep its complete Laurent series rather than replacing it by (6). If \(k\) has a pole of order at most \(P\) at this collision, set

\[
\gamma_m(k)=[t^{\,1-m}]
\left((1+t)X(1+t,q)k(t)\right).
\]

Then

\[
\boxed{
\mathcal R_{kX}(\omega,x)
=\sum_{m=0}^{P+3}\gamma_m(k)L_{-m}x.
}
\tag{8}
\]

Here \(L_0x=x\), \(L_{-1}x=Tx\), and all positive Virasoro modes kill the current. The original \(\Delta_3X\) has identity pole order six, so the product \(X\Delta_3X\) uses only \(L_{-m}x\) with \(m\le9\). All regular kernel coefficients that multiply singular OPE terms remain in \(\gamma_m\).

## Every polar descendant has a finite marked trace

For \(m\ge2\), the exact formula is

\[
\boxed{
\begin{aligned}
Z_{r,m}^B(x)
:={}&\operatorname{Tr}_{P_r}B_r\,o(L_{-m}x)\\
={}&(-1)^{m-2}\bigl(1+(m-1)r\bigr)\chi_r\\
&+\sum_{p=1}^{r}\binom{p-2}{m-2}A_{r,p}
+(-1)^{m-2}\sum_{p=1}^{r}
\binom{p+m-1}{m-2}C_{r,p}.
\end{aligned}
}
\tag{9}
\]

Use generalized integral binomial coefficients; in particular
\(\binom{-1}{m-2}=(-1)^{m-2}\).
The other two values are \(Z_{r,0}^B=\chi_r\) and
\(Z_{r,1}^B=-\chi_r\).

For a direct source derivation,
\(L_{-m}x=(T^{[m-2]}\omega)_{-1}x\).
The original normal-order formula and
\[
(T^{[m-2]}\omega)_j
=(-1)^{m-2}\binom{j}{m-2}L_{j-m+1}
\]
give the two sums in (9). The sole boundary term
\(x_1L_{-1}=L_{-1}x_1+x_0\)
gives its displayed \(\chi_r\) coefficient. No mode is projected away before its return closes.

Combining (8) and (9) gives the complete finite marked value for the singular identity row:

\[
\boxed{
\operatorname{Tr}_{P_r}B_r\,o(\mathcal R_{kX}(\omega,x))
=\sum_{m=0}^{P+3}\gamma_m(k)Z_{r,m}^B(x).
}
\tag{10}
\]

For the fixed divided cubic kernel this needs only the ten displayed descendant types \(m=0,\ldots,9\), and the original modes through grade \(r\). A later coefficient/Hasse operation uses its actual shifted pole order and the same formula; it is not assigned the old cutoff.

New finite poles, opposite-node frames and state-coordinate corrections remain separate source rows. They are evaluated by the same finite extraction after using their actual local variable. In particular (8) is not a reidentification of the Tate three-torsion divisor with the good-CM orbit.

## Complete unmarked current-descendant vanishing

For an unmarked coevaluation, or any scalar mark on each fixed grade,

\[
\chi_r=A_{r,p}=C_{r,p}=0.
\tag{11}
\]

The current zero mode is skew-adjoint. The current–Virasoro traces vanish by
\([L_p,x_{-p}]=p x_0\) and rectangular cyclicity down to a negative-grade endpoint. Thus every complete value in (7), (9) and (10) is zero, before any inverse Gram or separated pole denominator is used.

There is a full-coordinate version. Let \(\mathcal M_{\mathrm{cur}}\) be the generic-fiber Virasoro module generated by the original currents. Its entire genus-one one-point function is zero:

\[
\boxed{\mathsf Z(v;q)=0\qquad(v\in\mathcal M_{\mathrm{cur}}).}
\tag{12}
\]

Start with \(\mathsf Z(x;q)=0\). The Virasoro one-point Ward recursion expresses a negative-mode descendant through the modular derivative of a lower descendant and one-point functions of its positive-mode returns. Induction on level gives zero throughout the module. This uses the ordinary generic-fiber recursion, including every positive-mode term; see [Mason–Tuite, equations (201)–(202)](https://library.slmath.org/books/Book57/files/40mason.pdf). The finite coordinate change between ordinary and square-bracket fields preserves this Virasoro module. No integral primary projection or integral logarithmic coordinate is asserted.

All coordinate transports and Hasse derivatives of this zero block remain zero. The two-current stress/current block is also identically zero before collision: its finite mode coefficients are precisely the unmarked current–Virasoro returns above. Therefore its actual pole and endpoint rows cannot recover a nonzero value by multiplying the zero block with a fixed meromorphic coefficient. This is a vanishing of the full labelled block, not cancellation between individually divergent disc values.

## Adjoint of the full marked current row

The [original-adjoint calculation](ternary-adjoint-current-return.md#full-mode-adjoint) uses
\(L_p^\dagger=L_{-p}\) and \(x_p^\dagger=-x_{-p}\), with the full original Gram matrix. Each summand of (3) is self-adjoint. Consequently

\[
\boxed{
\mathcal C_r(x)^\dagger=\mathcal C_r(x),\qquad
\kappa_r^{B^\dagger}=\kappa_r^B.
}
\tag{13}
\]

For an actual primal mode word, its full opposite-mode adjoint preserves the original seed. This does not hold for every arbitrary integral endomorphism, and any retained physical-dual input keeps its conductor.

At three, split an actual adjoint-stable mark as
\(B=B^++B^-\), \(B^\pm=(B\pm B^\dagger)/2\).
The preceding projection coordinates obey

\[
u(B^\dagger)=-u(B),\qquad
w(B^\dagger)=-w(B)-2\kappa,\qquad
\kappa(B^\dagger)=\kappa(B).
\tag{14}
\]

Thus \(\kappa(B^-)=0\) exactly, while \(u(B^+)=0\) and \(w(B^+)=-\kappa(B^+)\). This retains the original current-dual state in (1).

For the regular relative coefficient (6), there is a sharper exact decomposition. The stress-star operator
\[
o(\omega*x)|_{P_r}
=r x_0+\sum_{p=1}^r(L_{-p}x_p+x_{-p}L_p)
\]
is skew-adjoint, as is \(x_0\). Therefore

\[
\boxed{
\operatorname{Tr}B\,o(\mathcal R_{kX})
=k_0\,\kappa(B^+)
+k_1\,\operatorname{Tr}B^-o(\omega*x)
+(k_2+k_3)\operatorname{Tr}B^-x_0.
}
\tag{15}
\]

The constant circle row and the coefficient-derivative rows see different actual parts of the mark. A skew mark cannot be discarded from the full coefficient-dependent source merely because its \(\kappa\) is zero.

## A state lift for the complete polar current

The singular coefficient has an exact finite state reduction, beyond its zero-mode image. Let
\[
v_m=L_{-m}x,\qquad r_x=Tx+x=x\circ\mathbf1,\qquad
\theta=e^{L_1}(-1)^{L_0}.
\]
For \(m\ge1\), the full opposite action is
\[
\theta v_m=(-1)^{m+1}
\sum_{j=0}^{m}\binom{m+1}{j}v_{m-j},
\qquad v_0=x.
\tag{16}
\]

Define the actual higher-circle states
\[
c_j(x)=\omega\circ_j x
=\operatorname{Res}_{t=0}
\frac{(1+t)^{j+2}}{t^{2j+2}}Y(\omega,t)x\,dt,
\qquad j=0,1,2,3.
\]
Their complete mode return is
\[
\boxed{
o(c_j(x))|_{P_r}
=\sum_{p=1}^{r}\binom{p+j}{2j+1}
(L_{-p}x_p-x_{-p}L_p).
}
\tag{17}
\]
The generating coefficient is \(z^{j+1}/(1-z)^{2j+2}\). This is the full iterate identity, including both return directions.

For \(v_m^+=(v_m+\theta v_m)/2\), direct expansion of (16) gives the following exact **state** table:

| \(m\) | \(c_0\) coefficient | \(c_1\) coefficient | \(c_2\) coefficient | \(c_3\) coefficient | \(r_x\) coefficient |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(1\) | \(0\) | \(0\) | \(0\) | \(0\) | \(1\) |
| \(2\) | \(0\) | \(0\) | \(0\) | \(0\) | \(-3/2\) |
| \(3\) | \(1\) | \(0\) | \(0\) | \(0\) | \(2\) |
| \(4\) | \(-5/2\) | \(0\) | \(0\) | \(0\) | \(-5/2\) |
| \(5\) | \(9/2\) | \(1\) | \(0\) | \(0\) | \(3\) |
| \(6\) | \(-7\) | \(-7/2\) | \(0\) | \(0\) | \(-7/2\) |
| \(7\) | \(10\) | \(8\) | \(1\) | \(0\) | \(4\) |
| \(8\) | \(-27/2\) | \(-15\) | \(-9/2\) | \(0\) | \(-9/2\) |
| \(9\) | \(35/2\) | \(25\) | \(25/2\) | \(1\) | \(5\) |

The \(r_x\) coefficient is \((-1)^{m+1}(m+1)/2\). The triangular leading terms of the four \(c_j\), together with \(r_x\), also prove the table without a zero-mode quotient. All denominators are units at three.

Thus the full self-adjoint state part of (8) is obtained by multiplying this table by the original \(\gamma_m(k)\). It retains four actual higher circles and the original translation/current-vacuum row. The latter has zero zero-mode operator but must still be kept before polar multiplication and Hasse transport.

Only \(c_0=\omega\circ x\) has the no-tail global lift (4). The global \(X^{j+1}\) row for \(j>0\) has its own positive-\(q\) current-descendant corrections, already retained by the complete coefficient extraction in (8). The higher marked circles in (17) are not set to zero.

This table is at a fixed state coefficient. A geometric reflection also pulls back that coefficient and the ordered points. The actual fixed coefficient satisfies
\[
((x-1)^2\Delta_3X)(x^{-1})=x^{-2}(x-1)^2\Delta_3X(x),
\]
and its Cauchy coefficient changes as recorded in the child note. The state table does not remove those faces.

## Same clearing scalar and the remaining cubic cycle

There is an actual integral opposite map on the literal Zhu witness. If
\(dH_\alpha=\alpha\omega\), define
\[
\Theta_1[a,b]=-[\theta a,\theta b],
\]
expanding the finite homogeneous components of the opposite states. The exact Möbius residue identity is

\[
\boxed{
\theta(a\circ b)=-(\theta a)\circ(\theta b),\qquad
d\Theta_1=\theta d,\qquad
H_\alpha^{\mathrm{sym}}=\frac{H_\alpha+\Theta_1H_\alpha}{2},
\qquad dH_\alpha^{\mathrm{sym}}=\alpha\omega.
}
\tag{18}
\]

The original \(\alpha\) is unchanged. The critical mode words occur in full adjoint pairs. This supplies a valid local source construction; it is not an assumed symmetry of the fixed global collision cycle.

Its change \(z=(\Theta_1H_\alpha-H_\alpha)/2\) is an actual closed chain. The [complete cubic primitive comparison](ternary-adjoint-current-return.md) retains

\[
DQ(H_\alpha,z)=P_{H_\alpha+z}-P_{H_\alpha}+z^{\otimes3}.
\tag{19}
\]

Thus the cubic cycle period, the reflected coefficient, the reversed cyclic seam, and the original node transport remain. Neither (18) nor self-adjointness cancels the prescribed \(\alpha^3\) or \(\Xi_\alpha\).

For an actual simultaneous adjoint pairing, the mixed detector has a concrete surviving sector. If legs one and two carry skew-adjoint mode-word marks, and leg three a self-adjoint mark, then
\[
\boxed{
\Lambda(B_1^-,B_2^-,B_3^+)
=\kappa_3(-u_1u_2+u_1w_2+u_2w_1).
}
\tag{20}
\]
The other odd-parity sectors cancel only when the actual source supplies their complete adjoint pairs. Equation (20) is an explicit marked circle-current obstruction, not an assertion that the original coefficient is reflection-invariant.

## Application to the actual finite separating target

The [original nodal boundary evaluator](scalar-separating-evaluator.md#the-original-nodal-boundary-evaluator) has the complete **unmarked** left functional
\(\lambda_L(u)=\sigma_{E_\beta}(u)\), with the right functional evaluated on the deformed marked component. It uses the original physical node coevaluation. This is the actual target functional, not a proposed replacement by a more convenient trace.

By (11)–(12), its labelled left current-descendant block is zero before the original Gram inverse is applied. This includes the complete coefficient-dependent stress/current row (6)–(10), its Taylor divided differences, all its translation/Hasse descendants and full coordinate transport. A physical-dual current may be inserted by the original generic-fiber linear extension: the whole covector is already zero on the current module.

For example, if an actual right leg has been identified with a vector in this current-descendant subspace, pairing with the unmarked left covector gives zero. No integral primary projector or cancellation of a nonunit Gram determinant is needed. A mode-word mark on the left is a different map and retains (5), (7), (9), (15), and (20).

This does not discard the other endpoint of a paired primitive. In particular, acting on the original dual current can produce a scalar \(\varphi(x)\) multiplying the pure stress/vacuum \(\mathcal B_0\) row. Its left state is no longer in \(\mathcal M_{\mathrm{cur}}\). That endpoint and the full conformal channel remain.

The [complete finite mixed functional](separating-mixed-functional.md#the-actual-relative-two-marked-functional) identifies the remaining original left partial cap as
\[
\tau_L^r=-2\beta f_L\,e,\qquad e=\omega/12,
\]
with the physical conformal norm \(12n\). After the actual right deformation, plumbing and integral Hodge comparison, the residual value is

\[
\boxed{
\mathfrak R_{\mathrm{sep}}
=\left[\frac{n(1-24n)a^2}{2\beta}\right]\in K/R,
\qquad a=P_V(0).
}
\tag{21}
\]

The current-descendant cancellation changes neither this value nor its normalization. For the original integer \(n,a\), its vanishing is the ternary condition stated in that source. No vanishing of (21) is established here.

## The physical endpoint leaves the zero current module

The current-descendant cancellation cannot be moved through an arbitrary physical creation mode. The [complete coefficient-current comparison](marked-coefficient-current-comparison.md) gives a concrete original endpoint.

Let \(x\in S_1\), let \(a_\varphi\in S_1^\#\) be the original physical-dual current, and put \(\rho=\varphi(x)\). Use the actual low-grade projections
\(p_1=I\) and \(p_2=TL_1/2\).
Their creation-mode commutator is the specified state

\[
\boxed{
R_{\varphi,x}
=(a_{\varphi,-1}p_1-p_2a_{\varphi,-1})x
=a_{\varphi,-1}x-\frac12T(a_{\varphi,0}x).
}
\tag{22}
\]

The original current central form is \(\kappa=-B|_{V_1}\). Hence

\[
L_1R_{\varphi,x}=0,\qquad
L_2R_{\varphi,x}=-\rho\,\mathbf1.
\tag{23}
\]

The first equality uses \(L_1T=2\) on currents; the second uses the actual current pairing
\(a_{\varphi,1}x=-B(a_\varphi,x)\mathbf1=-\rho\mathbf1\).
The divided translation term has zero \(L_2\)-image. No perfect pairing or new dual is used.

At the fixed left CM component, the primary weight-two part has zero value, but the conformal part remains. The original \(r\)-plumbing stress value is
\(\sigma_L^r(\omega)=-2n\beta f_L\), with
\(B(\omega,\omega)=12n\).
Thus

\[
\boxed{
\sigma_L^r(R_{\varphi,x})
=-\frac{\rho}{12n}\sigma_L^r(\omega)
=-\frac{f_L\rho}{2\beta}.
}
\tag{24}
\]

This is an actual nonzero candidate contact in the original normalization. It is not a failure of the current-descendant vanishing theorem: the state (22) has left that module. In particular, that zero module is not being declared a vertex ideal or an invariant kernel under arbitrary physical current insertions.

The same original scalar \(\rho\) occurs in the retained coefficient-relocation row
\[
\rho\bigl(2Q'\mathsf Z(\omega)+2nQ'''\mathsf Z(\mathbf1)\bigr),
\]
with \(Q'\) and \(Q'''\) the derivatives of the original coefficient in its stated local coordinate. Its stress and vacuum terms are kept together. No identification of that Tate coefficient with a good-CM selector is made.


## Full pre-collision scope

For every actual sphere primitive \(\Phi_i\), coefficient map \(M_{K_i}\), and translation endpoint \(t(\nu_i)\), the source comparison still has the complete form

\[
\sum_iM_{K_i}Q_i
=D\sum_iM_{K_i}\Phi_i
-\sum_i\left(
M_{K_i}t(\nu_i)+
[D,M_{K_i}]\Phi_i+
M_{K_i}(D-d_{\mathrm{res}})\Phi_i
\right).
\tag{25}
\]

The coefficient-dependent calculation above evaluates the literal stress/current components in this expression. It does not replace the other components by their fused diagonal.

When a coefficient depends on both points, its actual divided difference from its diagonal restriction remains in \([D,M_K]\). The original point/sheet norm, marked adjoint, nonelliptic Čech seam, opposite-node frame, and higher Tor comparison retain their original labels and weights. The \(1/27\) new-pole coefficient is not cancelled by the factor three in (1). The original physical vacuum endpoint also remains.

The new conclusion on the actual target is the complete vanishing of its unmarked-left current-descendant channel, including the specified coefficient/Hasse/frame operations. The original endpoint (22)–(24) explicitly leaves that zero module and restores a conformal fraction. The residual conformal/vacuum channel (21), and the full source implication sending the remaining pre-collision marked row into its kernel, are still unresolved.
