# Normalization of the three twist collision

In the explicit geometric cover normalization described below, the order-three bare-twist collision factor is

\[
\boxed{\kappa_V=3^{-6n}P_V(0),\qquad c=24n.}
\tag{1}
\]

The factor is not a three-adic unit. Its inverse is the explicit integer \(3^{6n}\), so the arithmetic Jacobi candidate is \(3^{6n}\Phi_{\mathrm e}\), with no unspecified complex rescaling. Roots of unity from coherent alternative branch markings do not change the valuation \(-6n\).

Equation (1) uses the holomorphic determinant anomaly normalization, the opposite vacuum cap of coefficient one, and the ordered real branch fixed below. The comparison is with the geometric cover intertwiner. An independently chosen multiplication system in a magnetic extension is not identified with that intertwiner merely because the underlying twisted modules agree.

The selected polar-integrality assertion for \(3^{6n}\Phi_{\mathrm e}\) remains open. The computations are author derivations awaiting independent review.

## State and branch marking

Label the three tensor factors by \(j\in\mathbb Z/3\). Construct the BDM modules for \(g\) and \(g^{-1}\) using the same \(\Delta_3\), with branches \(\zeta^jz^{1/3}\) and \(\zeta^{-j}z^{1/3}\), respectively. Their bare vectors are the seed vacuum \(\mathbf1\), of twisted weight

\[
h=\frac{c}{24}\left(3-\frac13\right)=\frac{8n}{3}.
\]

For the tensor permutation \(r:j\mapsto-j\), the defining fields give literally

\[
Y_{g^{-1}}(v^{(j)},z)=Y_g(v^{(-j)},z).
\tag{2}
\]

Thus the identity on the underlying seed space marks the module inverter and fixes both bare vectors. No factor \(\exp(2\pi iL_0/3)\) occurs with these branch labels.

For fusion lines, use the geometric permutation-cover construction. [Gui, arXiv:2111.04662v3, Theorem 2.2.6](https://arxiv.org/html/2111.04662v3#S2.SS2) identifies the underlying multilinear functional itself, and compares its sewing. Relabeling the sheets \(j\mapsto-j\), fixing sheet zero at the marked points, leaves that cover functional unchanged. This supplies the inverter marking on these cover lines, rather than inferring it from (2) alone.

The opposite cap is normalized to coefficient one. In the ordered sphere convention

\[
x_1=y^{-1}>x_2=1>x_3=y,\qquad 0<y<1,
\]

all \(x_i-x_j\), \(i<j\), are positive. Take the fractional powers continuously from this region and write

\[
\langle A(x_1)A(x_2)A(x_3)\rangle
=\kappa_V\prod_{i<j}(x_i-x_j)^{-h}.
\tag{3}
\]

This is the branch used in the [Jacobi construction](jacobi-extraction.md#a-complementary-order-three-construction). Its prime-form correction makes the sphere vacuum term exactly \(\kappa_V\).

## Degree three cover calculation

Keep all three branch values finite, and put

\[
\mathcal E:\quad Y^3=\prod_{i=1}^3(x-x_i),\qquad
\delta_x=\prod_{i<j}(x_i-x_j).
\tag{4}
\]

The cover has three ramification points of index three and three simple poles of \(x\). It has genus one and \(j=0\). In a flat torus coordinate \(t\), write

\[
\frac{dx}{dt}=\alpha
\left(\prod_i(x-x_i)\right)^{2/3}.
\tag{5}
\]

The nonzero constant \(\alpha\) retains the period scale; it will cancel.

At the ramification point over \(x_i\), let

\[
x-x_i=a_i(t-t_i)^3+\cdots,\qquad
d_i=\prod_{j\ne i}(x_i-x_j).
\]

Comparing leading terms in (5) gives

\[
a_i=\frac{\alpha^3d_i^2}{27},
\qquad
\boxed{\prod_i a_i=\frac{\alpha^9\delta_x^4}{3^9}.}
\tag{6}
\]

At the three poles, write \(x=\beta_j/(t-t_j^\infty)+\cdots\). The three sheet choices in (5) give

\[
\boxed{\prod_j\beta_j=-\alpha^{-3}.}
\tag{7}
\]

These formulas are sufficient to compute the anomaly; no numerical CM period is needed.

## Determinant anomaly and the opposite cap

Use the holomorphic version of the covering determinant/Liouville normalization, with the same local-coordinate cutoff at each bare branch. Its standard nonchiral local formula at a ramification point of index \(e\) is

\[
S_{\mathrm{ram}}=
-\frac{c}{12}(e-1)
\left(\frac1e\log|a|+\log e+
\frac{e-1}{e}\log\epsilon\right),
\tag{8}
\]

and at a simple pole it is

\[
S_{\mathrm{pole}}=
-\frac c6\log(|\beta|\delta^2).
\tag{9}
\]

These local formulas, and the unit opposite-pair normalization, are stated in Harper–Takayanagi–Tsuda, [arXiv:2401.04236v3, equations (130), (144)–(150)](https://arxiv.org/html/2401.04236v3#S3.SS5). Their example has nine sheets; here (8) and (9) are applied directly to the three ramification points and three poles of (4).

For the holomorphic determinant factors, the coordinate-dependent part before normalizing the external caps is

\[
3^{-c/4}
\left(\prod_i a_i\right)^{-c/36}
\left(\prod_j\beta_j\right)^{-c/12}.
\tag{10}
\]

Substituting (6) and (7), with the branches of (3), gives

\[
3^{-c/4}\,
\alpha^{-c/4}\delta_x^{-c/9}3^{c/4}\,
(-1)^{-c/12}\alpha^{c/4}
=\delta_x^{-h}.
\tag{11}
\]

Here \(c/12=2n\), so the displayed sign is one. All period dependence cancels before a CM period is chosen.

The regulator and reference-sphere factors cancel against the opposite caps. For a single three-cycle, the raw opposite two-point coefficient has the nonchiral factor \(3^{c/3}\), or holomorphic factor \(3^{c/6}\). Therefore identification with the cap of coefficient one contributes \(3^{-c/12}\) for each external chiral bare field. For three external fields this is

\[
3^{-c/4}=3^{-6n}.
\tag{12}
\]

This is the normalization needed to identify the raw covering insertion with the already specified unit-paired BDM vacuum line; it is not a later rescaling chosen to force a desired collision value. The covering torus contributes \(Z_V(\rho)=P_V(0)\), with \(\rho=e^{2\pi i/3}\). Equations (11) and (12) prove (1) in this geometric determinant convention.

The calculation concerns the universal conformal anomaly line, whose exponent is \(c\); positivity is not used to alter a seed OPE or to replace the seed character by its absolute value. The holomorphic branch must be retained. Taking an arbitrary square root of a nonchiral correlator would not by itself fix (1).

## Arithmetic comparison of Hodge frames

The [equianharmonic differential calculation](equianharmonic-differential.md) fixes an algebraic model and its periods. In the two-finite-branch presentation

\[
y^3=x(x-1),\qquad
U=y,\quad V=x,
\]

the minimal Weierstrass equation and differential are

\[
V^2-V=U^3,\qquad
\omega_{\min}=\frac{dU}{2V-1},\qquad
\Delta_{\min}=-27.
\]

The cover differential satisfies \(\omega_{\mathrm{cov}}=dx/y^2=3\omega_{\min}\), so

\[
\Delta(E,\omega_{\mathrm{cov}})=-3^{-9}.
\tag{13}
\]

After the explicitly fixed ramified extension

\[
\beta^2=-3,\qquad\alpha_0^3=-\frac14,\qquad
u^2=-\beta\alpha_0,
\]

the change \(U=\alpha_0+u^2X\), \(V-\tfrac12=u^3Y\) gives

\[
E_{\mathrm{good}}:\quad
Y^2=X^3+\beta X^2-X,\qquad
\Delta_{\mathrm{good}}=16,\qquad
v_3(u)=\frac14.
\tag{14}
\]

Its differential is \(\omega_{\mathrm{good}}=dX/(2Y)\), and
\(\omega_{\mathrm{cov}}=(3/u)\omega_{\mathrm{good}}\).

For the Hodge-normalized form \(f_V=\Delta^nP_V(j)\), the three evaluations are

\[
\begin{array}{c|c|c}
\omega&f_V(E,\omega)&\kappa_V/f_V(E,\omega)\\ \hline
\omega_{\mathrm{cov}}&
(-1)^n3^{-9n}P_V(0)&(-1)^n3^{3n}\\
\omega_{\min}&
(-1)^n3^{3n}P_V(0)&(-1)^n3^{-9n}\\
\omega_{\mathrm{good}}&
2^{4n}P_V(0)&2^{-4n}3^{-6n}
\end{array}
\tag{15}
\]

The ratios mean identities of universal factors, including when \(P_V(0)=0\). This table keeps the Heisenberg/Hodge correction separate from the twist-cap normalization. Changing to a good-reduction differential does not make the original \(C_n\) a unit: its compensating comparison factor retains valuation \(-6n\).

The fixed complex periods in the differential note give
\(\Delta(\rho)=-27\Gamma(1/3)^{36}/(2\pi)^{24}\). These transcendental factors cancel in (11); no three-adic valuation of a gamma value or of an arbitrarily chosen complex period is being assigned.

## The attachment nodes are tame at three

The collision tail is attached to the main cover at the three unramified points over infinity in the symmetric branch coordinate \(s\), with branch values \(-1,0,1\). Use

\[
x=\frac{s+1}{2s}.
\]

Then the nodes have \(x=\tfrac12\), so on the minimal model they are

\[
(U,V)=(\zeta^j\alpha_0,\tfrac12),\qquad j=0,1,2.
\tag{16}
\]

They are the three nonzero two-torsion points, not the ramification points. On (14) they become

\[
Y=0,\qquad
X=0,\quad\frac{-\beta-1}{2},\quad\frac{-\beta+1}{2},
\tag{17}
\]

which are distinct modulo three. Thus the marked attachment sections survive integrally even though the ramification sections coalesce.

For the original attachment parameter \(q_{\mathrm{node}}=1/s\),

\[
q_{\mathrm{node}}=2x-1=2u^3Y,\qquad
\left.\frac{dq_{\mathrm{node}}}{\omega_{\mathrm{good}}}\right|_{P_j}
=-2u^3\zeta^{2j}.
\tag{18}
\]

Its tangent valuation is \(3/4\). The whole good-coordinate differential is

\[
\omega_{\mathrm{good}}
=-\zeta^{-2j}(1+3\beta Y^2)^{-2/3}dY.
\tag{19}
\]

The coefficient of \(Y^{2r}\) has valuation
\(r/2-v_3(r!)=s_3(r)/2\ge0\), where \(s_3(r)\) is the base-three digit sum. This is genuine coefficientwise integrality in the algebraic parameter \(Y\). Integrating to an Abel coordinate divides by \(2r+1\) and can reintroduce unbounded denominators. The integral node chart therefore does not justify discarding the original parameter comparison in (18).

## What the normalization now permits

With the cover marking fixed, define

\[
\widehat\Phi_{\mathrm e}=3^{6n}\Phi_{\mathrm e}.
\]

Its collision is exactly

\[
\widehat\Phi_{\mathrm e}(\tau,0)
=P_V(0)Z_V(\tau)^3.
\tag{20}
\]

Therefore selected three-integrality for this form would imply the ternary Lin–Pei condition by the Jacobi moment identity. In the original unscaled form the equivalent sufficient bound is that the relevant selected polar functional has valuation at least \(-6n\), with its complete return terms retained.

A coherent alternative to the geometric fusion marking that preserves the opposite products and the actual inverter can change the reciprocal same-charge multiplication scale only by a sign, as in [the fixed-inverter argument](twist-associative-order.md#fixing-the-actual-inverter-fixes-the-valuation-scale). Local branch choices can add roots of unity. These are units at three; they cannot clear or increase the valuation \(-6n\). Without that fusion-line marking, opposite-pair normalization alone still permits the arbitrary reciprocal rescaling described in the Jacobi note.

Neither (19) nor the integral factor \(3^{6n}\) proves the required polar bound. Bare twisted \(L_0\) has eigenvalue \(8n/3\), so an integral model of each individual unscaled twisted module cannot be assumed when \(3\nmid n\). The remaining arithmetic concerns the complete three-twist composite, its original node-coordinate maps, and its selected trace. The normalization obstacle has been replaced by explicit rational factors; that trace-integrality step remains.
