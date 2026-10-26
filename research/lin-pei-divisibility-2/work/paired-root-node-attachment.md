# Paired root node attachment

Research date: 2026-10-27. Batch 42 began from synchronized commit 58fa43f; the [entry](../ENTRY.md) was reread in full and the latest next step inspected. The actual root-node calculation has a nonzero kernel return before any annular residue. A specified Cauchy correction makes the scalar root diagram match at the two branches and preserves its annular normalization, while retaining an additional cycle and its old-source term.

The smallest dual-stress calculation also separates a regular node from a punctured node. An actual typed Ward boundary has unit input-vacuum/output-vacuum annular value in the punctured carrier. Its current requires a factor \(Q^2\) in the regular plumbing lattice. This is a coefficient-endpoint incoming test, not a boundary of \(\Omega\) or a contradiction to the established finite annular cocycle.

## Actual coefficient node rule

Retain the ordinary algebra \(A\), moving ideal \(I\), free dual labels \(U\), coordinate-stable inclusion \(C\hookrightarrow U\), and main quotient \(M=U/C\). The main coefficient is \(A\oplus\epsilon M\); integrated and auxiliary dual labels remain free in \(U\).

Use the actual local plumbing lattice from [integral node transport](nodal-current-transport.md):
\[
\mathscr B=R_t[[Q,\rho,\sigma]]/(\rho\sigma-Q),
\qquad
\lambda=\frac{d\rho}{\rho}=-\frac{d\sigma}{\sigma},
\qquad
\gamma=e^{L_1}(-1)^{L_0}.
\tag{1}
\]
For a free state \(a\), the logarithmic branch frames are
\[
\bigl(\rho^{L_0}a,\ \sigma^{L_0}\gamma a\bigr).
\tag{2}
\]
Both \(C\) and \(U\) are transported before taking the main quotient. Formula (2) does not replace a main coefficient by a moving \(I\)-label.

For an ordinary homogeneous state \(a\in A_h\), the actual opposite mode is
\[
\theta(a_m)=(-1)^h\sum_{j\ge0}
(L_1^{[j]}a)_{2h-m-j-2}.
\tag{3}
\]
A regular node monomial \(\rho^i\sigma^j a\), \(i,j\ge0\), gives the paired residue operators
\[
\boxed{
\left(
Q^j a_{h+i-j-1},
-Q^i\theta(a_{h+i-j-1})
\right).
}
\tag{4}
\]
This is the actual field-coordinate calculation with the dualizing differential. Its canonical sewing cancellation uses the typed ordinary lattice and its graded dual. No invariant Gram matrix or sewing parameter is inverted.

For the ordinary main vacuum, \(\gamma\mathbf1=\mathbf1\) and \(\mathbf1_{-1}=\mathrm{Id}\). A scalar kernel regular at both branches therefore has vacuum-channel node output
\[
\boxed{F_0\,\mathrm{Id}_{+}-F_\infty\,\mathrm{Id}_{-}.}
\tag{5}
\]
After the prescribed vacuum sewing this is \((F_0-F_\infty)\) times the vacuum coefficient. All other moving states and free labels remain. In particular (5) does not authorize the vacuum as a moving element of \(I_0=dR\mathbf1\).

For a dual main coefficient, use the native actual right field
\[
\mathscr R_w(s)b=e^{sT}Y_U(b,-s)w,
\qquad
\mathscr R_w(s):A\longrightarrow\widehat U,
\qquad
X\cdot F=X^UF-FX^A.
\tag{6}
\]
This is the carrier of the [derived node comparison](derived-node-comparison.md). Reduction \(U\to M\) follows the retained \(C\to U\) resolution. A coevaluation or trace of a different full cotangent algebra is not substituted for (6).

## Actual scalar root mismatch

At \(Q=0\), put \(Z(s)=s/(s-1)\) and retain
\[
\begin{aligned}
H_{\rho,t}(z)&=Z(z/t)-Z(z/\rho),\\
\widehat K&=Z(x/y)-Z(x/\rho)+Z(y/\rho)-Z(t/\rho),\\
\widehat L&=Z(y/z)-Z(y/t)+Z(z/\rho)-Z(t/\rho).
\end{aligned}
\tag{7}
\]
With all other smooth positions fixed, \(Z(a/\rho)\) tends to one at zero and to zero at infinity. Writing \(L_*=Z(y/z)-Z(y/t)\), one obtains
\[
\boxed{
\widehat K_0=Z(x/y)-1,\quad
\widehat K_\infty=Z(x/y),\quad
\widehat L_0=\widehat L_\infty=L_*.
}
\tag{8}
\]
The scalar root family \(\widehat{\mathscr R}\), with labels \((e,e,v)\), \(e=d\mathbf1\), \(v=\epsilon\mathbf1\), and vacuum coefficients therefore has actual paired-node output
\[
\boxed{
(\widehat K\widehat L)_0
-(\widehat K\widehat L)_\infty=-L_*,
\qquad
(H_{\rho,t})_0-(H_{\rho,t})_\infty=-1.
}
\tag{9}
\]
The state factor is the identity in (5). These are actual coefficient-node returns. Full Tate quasiperiodicity gives the same defect:
\[
\widehat K(Q\rho)=\widehat K(\rho)-1,
\qquad
\widehat L(Q\rho)=\widehat L(\rho).
\]
The fixed-variable branch maps precede the ordered moving residues. They cannot be replaced by the opposite residues of the already integrated form \(d\rho/\rho\).

## Finite matching repair and its source

The actual separating Cauchy function is
\[
\alpha(\rho)=Z(t/\rho)=\frac{t}{t-\rho},
\qquad \alpha_0=1,\quad\alpha_\infty=0.
\]
The corrected kernel
\[
\boxed{
\widetilde K=\widehat K+\alpha
=Z(x/y)-Z(x/\rho)+Z(y/\rho)
}
\tag{10}
\]
has equal node values \(Z(x/y)\) and is root-deck invariant in the full Tate expression.

The added section is an actual chain:
\[
\mathscr S_\rho=(e,e,v;\widehat L),
\qquad
T_{\mathrm{flat}}=(e,e;1;\epsilon\bar{\mathbf1}\otimes\mathbf1),
\tag{11}
\]
with the free main lift retained. The first variable of \(\mathscr S_\rho\) is a holomorphic scalar spectator. The auxiliary and diagonal faces of its remaining two-field kernel cancel by their actual scalar products; the last main face has the inherited negative orientation. Thus
\[
\boxed{b\mathscr S_\rho=-T_{\mathrm{flat}},
\qquad bT_{\mathrm{flat}}=0.}
\tag{12}
\]
All scalar spectator node faces remain paired. The ordered chain \(T_{\mathrm{flat}}\) is retained; its zero exterior-current antisymmetrization is not imposed here.

Consequently
\[
\boxed{
\begin{aligned}
\widetilde{\mathscr R}
&=\widehat{\mathscr R}+\alpha\mathscr S_\rho,\\
\widetilde T&=T_{\mathrm{old}}+\alpha T_{\mathrm{flat}},\\
b\widetilde{\mathscr R}
&=d\widehat{\mathcal Q}-\widetilde T.
\end{aligned}
}
\tag{13}
\]
The kernels of \(\widetilde{\mathscr R},\widehat{\mathcal Q},\widetilde T\) have matched scalar node coefficients. Their scalar main states are fixed by the actual transition, so their displayed paired vacuum-node operators cancel by (5), with the main resolution retained.

The [annular functional](coefficient-root-unary-extension.md#actual-root-annular-period) has
\(\Lambda_\rho(\mathscr S_\rho)=0\): its \(z=\rho\) residue is one and its \(z=t\) residue is zero, after which both \(y\)-residues of the constant vanish. Hence
\[
\boxed{
\widetilde\Omega
=\Omega+\mathsf u_3(\alpha\mathscr S_\rho),
\qquad
\Psi_{\mathrm{ann}}(\widetilde\Omega)=1.
}
\tag{14}
\]
The last-field marker in (12) is augmented on the main face, so the added unary cone chain is a cycle. Its ordinary-source entry remains.

Equation (14) does not prove that the added cycle is a boundary. Both \(\widetilde\Omega-\Omega=\mathsf u_3(\alpha\mathscr S_\rho)\) and \(\alpha T_{\mathrm{flat}}\) are retained. The original \(z\)-term in \(\partial c=du-z\) is not replaced by another old-source representative without its correction.

## The moving-node corner is an actual bubble

The simultaneous collision with the two moving marked variables has actual coordinates
\[
y=\rho\eta,\qquad z=\rho\xi,
\qquad
\frac{d\rho}{\rho}\wedge\frac{dy}{y}\wedge\frac{dz}{z}
=\frac{d\rho}{\rho}\wedge\frac{d\eta}{\eta}\wedge\frac{d\xi}{\xi}.
\tag{15}
\]
With \(x,t\) on the other component, the raw bubble coefficients are
\[
\begin{aligned}
F_{0,\mathrm{bub}}
&=(Z(\eta)-1)(Z(\eta/\xi)+Z(\xi)-1),\\
F_{\infty,\mathrm{bub}}
&=Z(\eta)(Z(\eta/\xi)+Z(\xi)-1).
\end{aligned}
\tag{16}
\]
Their difference is the bubble restriction of \(-\mathscr S_\rho\), agreeing with (9).

For (10), both coefficients in the same ratio notation are
\[
\boxed{
\widetilde F_{\mathrm{bub}}
=Z(\eta)(Z(\eta/\xi)+Z(\xi)-1),
\qquad
\operatorname{Res}_{\eta=1}\operatorname{Res}_{\xi=1}
\widetilde F_{\mathrm{bub}}\frac{d\xi}{\xi}\frac{d\eta}{\eta}=1.
}
\tag{17}
\]
On the opposite node chart the ratios become their inverses; both expressions and differentials must be pulled back by the same coordinate change. The scalar states are fixed by \(\gamma\). The root dualizing differential supplies the opposite signs, giving paired scalar corner periods \(+1,-1\). This checks the displayed corrected corner with its actual node and collision coefficients, rather than exchanging fixed-variable limits with moving residues.

The number in (17) uses the prescribed free spectator bases, as \(\Psi_{\mathrm{ann}}\) does. It is not a division of an actual product by \(d\). Literal collision faces still have \(e\cdot v=dv\); the free lift \(d\mathbf1\in C\) and its main-resolution term remain. The root Tor is not contracted by this scalar bubble calculation.

## Regular root coefficient ring

The annular carrier used
\[
B=R_t[\rho,\rho^{-1},(t-\rho)^{-1}],
\]
which contains poles at a node. With possible finite pole only at \(t\), functions regular at both zero and infinity are \(B_{\mathrm{reg}}=R_t[\alpha]\). Those gluing at the node form
\[
\boxed{
B_{\mathrm{nod}}
=\{p(\alpha):p(1)=p(0)\}
=R_t+\alpha(\alpha-1)R_t[\alpha].
}
\tag{18}
\]
This is the actual normalization matching condition. Both root Hasse operations preserve it, since
\[
D_\rho\alpha=\alpha(\alpha-1),\qquad
\delta_{2,\rho}\alpha=\alpha(\alpha-1)^2.
\tag{19}
\]
Their node values vanish.

The matched scalar diagram (13), its displayed finite face/source diagram, and backgrounds in (18) give a regular paired-node subcarrier with the compatibility above. This does not attach every punctured \(B\)-multiple in \(\mathcal N_{\mathrm{ann}}\) to a regular plumbing section. Such a section must satisfy the actual mode valuations (4), including its powers of \(Q\).

## Dual-stress state and path return

Use the standing conformal-line setup: \(\omega\in I\) is allowed and \(u=u_\omega=\omega/\kappa\in U_2\) is a free dual label with \(\omega_3u=\mathbf1\). Then \(L_1u=0\), so \(\gamma u=u\). The actual root coefficient is
\[
\Theta_\rho(\omega;\epsilon\bar u,1;z)
=\frac{\rho^2z^2}{(z-\rho)^4}.
\tag{20}
\]
With root-regular scalar background and fixed smooth \(z\), both node limits vanish. On the collision bubble \(z=\rho\xi\), the coefficient is instead \(\xi^2/(\xi-1)^4\), which is not zero. Its scalar OPE coefficient is the actual free-dual normalization \(\omega_3u=\mathbf1\), with no \(\kappa/d\) factor. Higher poles and positive-state terms remain even when a selected residue is zero.

The derivative-state transitions are
\[
\gamma Ku=-Ku,\qquad
\gamma H_{\mathrm{st}}u=(H_{\mathrm{st}}+K)u,
\quad
K=T+L_0,\quad
H_{\mathrm{st}}=T^{[2]}+TL_0+\binom{L_0}{2}.
\tag{21}
\]
These are the state terms of the root antipode, not deletion of a source entry.

The path mismatch in (9) has an actual correction. For a free dual \(w\in U\), or an allowed ordinary path state in \(I\), set
\[
\boxed{
\mathsf D_w^\dagger
=J_w(H_{\rho,t}+\alpha)
=\mathsf D_w+\alpha J_w(1).
}
\tag{22}
\]
The current has its original color. The constant-kernel current has zero vacuum marked boundary, with its node pair retained, so
\(\partial\mathsf D_w^\dagger=\operatorname{aux}(w)-\operatorname{main}(\bar w)\).
The scalar root-node coefficients now match. No ordinary path \(J_{\mathbf1}\) outside the native input lattice is assumed.

The full source corrections become
\[
\boxed{
\begin{aligned}
S_{\mathsf d}^\dagger(w)
&=S_{\mathsf d}(w)+(D_\rho\alpha)J_w(1)-\alpha J_{Kw}(1),\\
S_{\mathsf h}^\dagger(w)
&=S_{\mathsf h}(w)+(\delta_{2,\rho}\alpha)J_w(1)
-\alpha J_{H_{\mathrm{st}}w}(1),\\
S_{\mathsf h}^\dagger(Gw)
&=G S_{\mathsf h}^\dagger(w)
+(D_\rho G)S_{\mathsf d}^\dagger(w).
\end{aligned}
}
\tag{23}
\]
The maps \(S_x^\dagger=R_x\mathsf H^\dagger-\mathsf H^\dagger Q_x\) obey the same coefficient-path homotopy identities. Thus its actual bar formula remains
\[
F_p^\dagger(w[x_1|\cdots|x_p])
=i_{\mathrm a}^\dagger(w)[x_1|\cdots|x_p]
+(-1)^pS_{x_1}^\dagger(w)[x_2|\cdots|x_p].
\tag{24}
\]
In degree one the auxiliary source still includes \(\mathsf D_c^\dagger\) for \(c\in C\), including its constant-current correction.

The previously nonzero fusion return remains. For \(k=k_\omega\),
\[
\mathcal C_k(f)
=-\epsilon Tu\,\delta_2f
-6\epsilon u\,\mathscr Lf
-v\,\delta_2\mathscr Lf
\]
has \(\mathcal C_k(1)=0\). The constant-kernel returns for \(Kk,H_{\mathrm{st}}k\) also vanish by actual first-field unary identities. Repairing the active path coefficient by \(\alpha\) therefore leaves the genuine returns
\(\mathcal C_k(-P(s/t))\) and
\(\mathcal C_k(-t^2s/(s-t)^3)\) present. A changed spectator or retained-field background still has every term in (23).

Equations (22)–(24) are actual kernel/source corrections on the coefficient-path domain. They do not prove the missing collision or native cyclic compatibility beside arbitrary moving fields. The [native cyclic/source record](native-root-cyclic-source.md) retains that further source comparison.

## A typed punctured-node incoming test

Here the coefficient ring and regularity condition are essential. Work over the rational annular ring \(B\), permit punctured ordinary node modes, and use the right-field module (6), with input \(A\), free output \(U\), the original auxiliary vacuum, and differential \(X^UF-FX^A\). This is a larger coefficient-endpoint current carrier than the regular paired-node subcarrier. The unit calculation uses the standing allowed state \(\omega\in I\) and free \(u_\omega\) with \(\omega_3u_\omega=\mathbf1\).

Put
\[
\mathscr R_u^{\log}(\rho)=\mathscr R_{\rho^2u}(\rho).
\]
Creation and the normalized stress product give
\[
\boxed{
\mathscr R_u^{\log}(\rho)\mathbf1=e^{\rho T}\rho^2u,
\qquad
\operatorname{pr}_{U_0}\mathscr R_u^{\log}(\rho)\omega=\rho^{-2}.
}
\tag{25}
\]
For the actual ordinary punctured mode \(X=\omega_{-1}=L_{-2}\), using \(\omega\in I\),
\[
\operatorname{pr}_{U_0}
\left(X^U\mathscr R_u^{\log}
-\mathscr R_u^{\log}X^A\right)(\mathbf1)
=-\rho^{-2}.
\tag{26}
\]
The first term has no weight-zero output because \(L_{-2}\) raises weight; the second uses \(L_{-2}\mathbf1=\omega\).

Thus the genuine punctured Ward parent
\(\rho^2[X;\mathscr R_u^{\log}]\)
has unit boundary value under the specifically typed endpoint functional
\[
\boxed{
\mathcal E_{\mathrm{ann}}(F)
=\operatorname{CT}_\rho\operatorname{pr}_{U_0}F(\mathbf1),
\qquad
\mathcal E_{\mathrm{ann}}
\left(\partial\bigl(\rho^2[X;\mathscr R_u^{\log}]\bigr)\right)=-1.
}
\tag{27}
\]
This is integral before reduction through \(U_0\to M_0=R/dR\), and remains a unit modulo two. If only \(\lambda\omega\) is allowed in \(I\), the actual current is \(X=(\lambda\omega)_{-1}\) and the same endpoint is \(-\lambda\), which is a unit only when \(\lambda\) is.

The parent is not a regular plumbing current. For the primary stress state,
\(\theta(\omega_{-1})=\omega_3=L_2\).
Its primitive regular pair from (4) is exactly
\[
\boxed{(Q^2L_{-2},-L_2),}
\tag{28}
\]
with the opposite action on the typed dual branch. Omitting \(Q^2\) requires an inverse sewing power on the other branch. The weight-two sewing channel cannot be discarded before the nodal limit. The root-coordinate multiplier \(\rho^2\) in (27) does not supply the missing sewing factor \(Q^2\).

Equation (27) is an incoming failure of the uncorrected input-vacuum/output-vacuum annular functional on this punctured coefficient-endpoint carrier. It does not prove \(\Psi_{\mathrm{ann}}(\partial A)=1\) in the degree-four carrier with its three prescribed moving labels. Those labels, their scalar factors and the required source maps have not been attached to (27). No boundary of \(\Omega\), contradiction to the annular theorem, or regular-node arithmetic vanishing is inferred.

## Retained source and precise conclusion

The root bar still transforms by
\(\mathsf d_0\mapsto-\mathsf d_0\),
\(\mathsf h_0\mapsto\mathsf h_0+\mathsf d_0\).
Its ordinary source and mixed bars remain. The actual identity
\[
\mathsf u_0+\sum_i\mathsf u_i-\mathsf u_{\mathrm{tot}}
=-\partial_{\mathrm u}\mathsf t_q
\]
is not reduced by discarding the total direction.

The original relation \(\partial c=du-z\), its \(C\)-component, and
\(\partial_{\mathrm u}\mathsf k=-2\mathsf u\)
are retained. Neither the root Tor nor the modulo-four unary Tor \(2\mathsf k\) is contracted. Corrections (13) and (23) are additional actual chains, not replacements of the old source or of free integrated and auxiliary \(U\).

The new results are the actual paired-node return (9), the finite matched scalar diagram (13) with normalization and comparison cycle (14), the explicit moving-node bubble (17), the corrected path/source formulas (22)–(24), and the typed unit punctured-boundary test (27) with exact regularity exclusion (28).

These computations do not furnish paired-root-node closure for every element of the full annular \(B\)-carrier. They give a regular finite scalar/path attachment and an actual endpoint test for the larger punctured proposal. The next needed map is a genuine moving-diagonal/source filler compatible with these branch outputs, the full source bar correction, and the native unit-position comparison. Absolute old-source and positive-sewing conclusions remain open.

Seven new rational branch/repair identities and the corrected scalar bubble residue were checked exactly. No old certificate or family scan was rerun.
