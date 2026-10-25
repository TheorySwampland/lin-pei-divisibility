# Global old Tate continuation

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The actual global first jet in [the preceding comparison](global-old-tate-first-jet.md) extends to a full integral negative cyclic cycle, with a compatible full comparison to the supplied old-cover cycle and its deck homotopy. The higher even Hochschild groups do not vanish. Instead, completion at the smoothing node detects each obstruction, and the already constructed full local cycle makes that detected obstruction zero. This is a continuation of the established construction, not an additional assumption of negative cyclic descent.

The argument uses continuous Hochschild chains and an explicit finite-free diagonal resolution. Flatness alone is not used to assert arbitrary Hochschild base change, and no statement about noncontinuous Hochschild homology of formal power-series rings is required.

## The local input

Keep \(K=R[[Q]]\) and the completed global old Tate algebra

\[
A=K[x,y]/(F),\qquad
F=y^2-xy-x^3-a_4x-a_6.
\tag{1}
\]

Let \(J=(F_x,F_y)\) and \(I=(Q,x,y)\). The preceding global calculation gives

\[
A/J\cong R,\qquad I(A/J)=0,
\tag{2}
\]

and the continuous Hochschild groups

\[
HH_{2r}(A/K)\cong A/J\quad(r\ge1),
\qquad HH_{2r+1}(A/K)=0\quad(r\ge1).
\tag{3}
\]

The entire old-cover negative cyclic degree-one pair from [the deck normalization](tate-deck-bockstein-layer.md) is

\[
\mathbf Z_m=(Z_m,K_m),
\quad Z_m=\frac{D\widetilde F_m}{mu},
\quad K_m=\frac{(T-1)\widetilde F_m+1+D\widetilde P_m}{mu},
\tag{4}
\]
\[
DZ_m=0,\qquad (T-1)Z_m=DK_m,
\qquad m\in\{2,3,4\}.
\]

Its scalar leading class is the specified global one-form

\[
\beta_m=\frac1m df_m^\sharp\in\Omega^1_{A/K}.
\tag{5}
\]

The local cycle in (4) exists to every cyclic order on the actual semistable chart \(ab=Q\), not merely on its normalization. The substitutions are

\[
Q^sz=Q^sa,
\qquad Q^s/z=Q^{s-1}b\quad(s\ge1).
\tag{6}
\]

Every elementary bar entering (4) is polynomial in \((x-1)^{-1}\). These substitutions, the one-sided theta correction, and the integral functions \(P,Y\) are regular near \(a=b=0\). The series converge after completion there. Their defining modulo-\(m\) chain identities continue to hold, and the completed normal-monomial presentation is \(R\)-flat. Consequently the coefficient division by \(m\) in (4) is still valid, in every cyclic degree. This is the local full cycle used below.

## Completion detects the even obstruction

Let

\[
\widehat A=\varprojlim_n A/I^n.
\tag{7}
\]

The ring \(A\) is Noetherian, so \(A\to\widehat A\) is flat; see [Stacks Project, completion for Noetherian rings](https://stacks.math.columbia.edu/tag/0BNH). The actual split-node chart identifies the completed neighborhood with

\[
\widehat A\cong R[[Q,a,b]]/(ab-Q),
\tag{8}
\]

with its indicated \(K\)-algebra structure. The completion is in the node coordinates as well as \(Q\). It is not the singular reduction \(Q=0\), and it does not replace the base by \(K/(Q^N)\).

The continuous diagonal Tate model for (1), after tensoring along the diagonal, is

\[
\mathcal H_A=A\otimes\Lambda(\xi_x,\xi_y)\otimes\Gamma(\tau),
\qquad b\tau=F_x\xi_x+F_y\xi_y,
\tag{9}
\]

with \(|\xi_i|=1\) and \(|\tau|=2\). Each homological degree is finite free over \(A\). Complete the corresponding diagonal resolution on both coordinate copies. Its completed terms and divided-difference differential are the diagonal Tate resolution of \(\widehat A\); after diagonal tensoring they give precisely \(\mathcal H_A\otimes_A\widehat A\). This identifies the map induced by the continuous bar completion with the base-change map of (9). Flatness therefore gives the particular natural isomorphisms

\[
HH_j(A/K)\otimes_A\widehat A
\cong HH_j^{\mathrm{cont}}(\widehat A/K).
\tag{10}
\]

Thus (10) follows from the same explicit diagonal resolution before and after completion. It is not an appeal to flat base change for an arbitrary algebra map and arbitrary Hochschild theory.

For \(j=2r\ge2\), (2) now gives

\[
\boxed{
HH_{2r}(A/K)=A/J
\longrightarrow\widehat A/J\widehat A
=HH_{2r}^{\mathrm{cont}}(\widehat A/K)
\text{ is an isomorphism.}}
\tag{11}
\]

Indeed, the finite module \(A/J\) is already \(I\)-adically complete because \(I\) acts by zero. In the split-node coordinates, the last module is again \(R\), with Jacobian ideal \((a,b)\). A change of the hypersurface equation by a unit and the invertible change of coordinates alter a chosen Tate generator only by units. There is no factor of \(r\), no factorial, and no inversion of the residue prime in (11).

The same resolution gives

\[
HH_{2r+1}^{\mathrm{cont}}(\widehat A/K)=0\quad(r\ge1).
\tag{12}
\]

Only the injectivity in (11) and the vanishing (12) are needed for the induction. A general faithfully flat étale descent theorem for completed negative cyclic complexes is unnecessary.

## The obstruction induction

Let \(C=C_\bullet^{\mathrm{cont}}(A/K)\), \(L=C_\bullet^{\mathrm{cont}}(\widehat A/K)\), and let \(f:C\to L\) be the actual continuous bar map. It commutes with both \(b\) and \(B\). Denote by \(z\in CC^-_1(L)\) the full local cycle furnished by (4), and fix a global one-bar \(c_1\) with class \(\beta_m\).

Suppose that, for some \(r\ge0\), global coefficients have been chosen with

\[
c^{(r)}=c_1+uc_3+\cdots+u^r c_{2r+1},
\qquad Dc^{(r)}=u^{r+1}Bc_{2r+1}.
\tag{13}
\]

Suppose also that local comparison bars have been retained with

\[
H^{(r)}=h_2+uh_4+\cdots+u^r h_{2r+2},
\]
\[
f(c^{(r)})-z-DH^{(r)}\in u^{r+1}CC^-_1(L).
\tag{14}
\]

The initial case follows from equality of the leading \(HH_1\)-classes: choose \(h_2\) with \(bh_2=f(c_1)-z_1\).

The next obstruction is the actual class

\[
o_{r+1}=[Bc_{2r+1}]\in HH_{2r+2}(A/K).
\tag{15}
\]

It is a Hochschild cycle because \(bB=-Bb\), \(B^2=0\), and the preceding coefficient equation in (13) holds. Let \(e_{2r+3}\) be the coefficient of \(u^{r+1}\) in the left side of (14). Applying \(D\) to (14) and taking that coefficient gives the explicit local identity

\[
\boxed{f(Bc_{2r+1})=b e_{2r+3}.}
\tag{16}
\]

Thus \(o_{r+1}\) maps to zero in the completed-node Hochschild group. Injectivity (11) forces \(o_{r+1}=0\) globally. Choose an actual integral global bar satisfying

\[
bc_{2r+3}=-Bc_{2r+1}.
\tag{17}
\]

The lower global coefficients remain unchanged. With \(c^{(r+1)}=c^{(r)}+u^{r+1}c_{2r+3}\), the new coefficient of the residual comparison (14) is a Hochschild cycle of degree \(2r+3\). Equation (12) supplies \(h_{2r+4}\) filling it. Adding \(u^{r+1}h_{2r+4}\) extends (14) to the next order, again without changing the previous comparison bars.

This proves every induction step. It also shows precisely why the nonzero group \(HH_{2r+2}\cong R\) is harmless for this particular cycle: its obstruction is detected faithfully at a location where a full cyclic lift has already been supplied.

The compatible coefficients define the genuine completed chain

\[
\boxed{
\mathcal Z_m^- =\sum_{r\ge0}u^r c_{2r+1}
\in Z_1(CC^-(A/K)).}
\tag{18}
\]

Every coefficient is an actual \(Q\)-completed global bar. The \(u\)-adic sum in (18) is exactly the defining product of the negative cyclic complex. No inverse limit of unrelated finite-level homology classes is substituted for a chain, and no interchange of an arbitrary coefficient tensor with an infinite product is made.

The same argument can begin with the already chosen global first jet and its local comparison. Hence the established finite jet need not be replaced to obtain (18).

## The complete deck comparison

Return to the semistable refinement of the actual Tate cover used in the first-jet comparison. On each node chart, the odd Hochschild groups in degree at least three vanish by the regular-gradient calculation; on each smooth chart they vanish by the one-coordinate Koszul calculation. Therefore the scalar difference between the restriction of (18) and the full local cycle \(Z_m\), whose leading one-forms agree, is filled successively in every cyclic degree by even bar homotopies. This gives a full chart homotopy \(h\) with

\[
i\mathcal Z_m^- -Z_m=Dh.
\tag{19}
\]

After this choice, the remaining transition discrepancy is a negative cyclic cycle of degree two on a smooth Laurent overlap. Its leading component, and every successive residual component, is in an even Hochschild degree at least two. All of those groups vanish on the overlap. Successive odd bar fillings therefore produce the complete transition homotopy as well.

Consequently there is a full degree-two homotopy \(\mathcal H_m\) in the actual refined deck diagram such that

\[
\boxed{
i\mathcal Z_m^--(Z_m,K_m)=D_{\mathrm{deck}}\mathcal H_m.}
\tag{20}
\]

The previously chosen finite comparison can be retained during these recursions. Formula (20) includes every coefficient of the specified deck primitive \(K_m\). All transition calculations occur in actual charts and their restrictions; no new action of \(T\) on a naive completed Laurent ring is assumed.

Two global full cycles having the same leading \(HH_1\)-class are globally negative cyclic homotopic: fill their leading difference by a degree-two bar, then use \(HH_{2r+1}(A/K)=0\) for each remaining coefficient. Thus the global class (18) is independent of the filling choices once \(\beta_m\) is fixed. This uniqueness statement is over the full smoothing algebra, not over the singular specialization \(A/(Q)\).

## The arithmetic and parameter comparison

The integral absolute logarithmic operation from [the parameter construction](absolute-marked-parameter.md) now gives a full global old cycle

\[
\mathcal Y_m^- =\mathcal Z_m^-\star\chi(t),
\qquad |\mathcal Y_m^-|=2,
\qquad D\mathcal Y_m^-=0.
\tag{21}
\]

Combining (20) with the exact full identity (4) yields

\[
\boxed{
i(u\mathcal Y_m^-)-U_m
=D_{\mathrm{deck}}\bigl(u\mathcal H_m\star\chi(t)\bigr).}
\tag{22}
\]

If \(mU_m=D_{\mathrm{deck}}\widetilde X_m\), its global-old representative has the compatible integral primitive

\[
m\,i(u\mathcal Y_m^-)
=D_{\mathrm{deck}}
\left(\widetilde X_m+m u\mathcal H_m\star\chi(t)\right).
\tag{23}
\]

The new primitive has the same reduction modulo \(m\) as \(\widetilde X_m\). Hence (23) retains the original prescribed scalar Tate cycle and its coefficient connecting datum. It does not replace it by another residue-one class.

The marked connection remains the actual one in the parameter note, with connecting map \(u\nabla_t\). The sewing correction to the global old leading form remains essential: in particular the nonzero order-three discrepancy from the earlier polynomial deformation is still

\[
Q(2e^2-e+1)de+O(Q^2)\pmod3.
\tag{24}
\]

The continuation removes the higher global scalar cyclic-filling gap for the corrected old class. It leaves the state-labelled old-source identification, the one-color reference lift, and root compatibility as their actual separate requirements. The arithmetic class and selected secondary trace are preserved; no phase cancellation follows from global cyclic descent.
