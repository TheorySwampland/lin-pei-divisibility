# Polar multiplication of the mixed sphere primitive

Multiplying the actual weight-four/current sphere primitives by a nonconstant polar coefficient gives explicit endpoint and Hasse corrections. The formulas below retain all five original two-current residue rows. They are finite mode formulas for the original physical functional \(\varphi\), rather than scalar replacements for a sphere boundary. The specialization to the cubic divided Tate kernel keeps its sixth-order identity pole, its two \(1/27\) caps, and its node and state-frame factors.

The [entry](../ENTRY.md) was reread in full. This note adopts the concrete primitives from [the mixed-period calculation](cm-mixed-period-saturation.md#an-actual-integral-primitive-for-the-current-descendant-slot) and the original [raw sphere differential](holomorphic-cycle-period.md#the-precise-integral-sphere-complex). These are author derivations awaiting independent review.

## Source and coefficient convention

Fix \(u\in S_1\), \(\varphi\in S_1^\vee\), and the original vacuum dual \(\varphi_0\). Put

\[
r=\varphi(u),\qquad \chi=\varphi\circ u_0.
\tag{1}
\]

The functional \(\varphi\) is the literal original dual. Under the physical identification it is the given element of \(S_1^\#\); no Gram inverse is cleared or replaced.

Write

\[
\mathsf J(a;f;\psi;v)=f(z)\,a\otimes\psi\otimes v
\tag{2}
\]

for a labelled one-current source before applying the full Hasse relation. Its differential is the original residue action. Let \(K(z)\) be a retained rational polar coefficient, and set \(Q(z)=z^2K(z)\). On each of the following two-current chains, multiplication means multiplication by \(K(z_2)\) in the raw source:

\[
\begin{aligned}
\mathcal A_K&=K(z_2)\,u\otimes\omega\otimes\varphi\otimes\mathbf1,\\
\mathcal B_K&=Q(z_2)\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1,\\
\mathcal C_{1,K}
&=\frac{Q(z_2)}{z_1-z_2}\,
T\omega\otimes u\otimes\varphi\otimes\mathbf1,\\
\mathcal C_{2,K}
&=\frac{Q(z_2)}{z_1-z_2}\,
\omega\otimes Tu\otimes\varphi\otimes\mathbf1.
\end{aligned}
\tag{3}
\]

The actual multiplied primitives are

\[
\Phi_{1,K}=-\mathcal C_{1,K}-\mathcal A_K-r\mathcal B_K,
\qquad
\Phi_{2,K}=-\mathcal C_{2,K}-\mathcal A_K.
\tag{4}
\]

Multiplication is performed before any Hasse quotient. In particular, \(K\) is not treated as an endomorphism of the quotient current module.

## All five original residue rows

For a general retained coefficient \(Q\), define

\[
\mathcal C_Q(a,b;\psi,v)
=\frac{Q(z_2)}{z_1-z_2}\,
a\otimes b\otimes\psi\otimes v.
\tag{5}
\]

Write \(Q^0_\ell\) and \(Q^\infty_\ell\) for its Laurent coefficients in the expansions at zero and infinity, respectively. The complete original differential is

\[
\boxed{
\begin{aligned}
d_2\mathcal C_Q
={}&-\mathsf J(a_{-1}b;Q;\psi;v)\\
&+\sum_{j\ge0}\mathsf J(b;Qz^{-j-1};\psi;a_jv)\\
&+\sum_{j\ge0}\mathsf J(b;Qz^j;\psi\circ a_{-j-1};v)\\
&+\sum_{j\ge0}\mathsf J\left(
a;z^{-j-1};\psi;
\sum_\ell Q^0_\ell b_{\ell+j}v\right)\\
&+\sum_{j\ge0}\mathsf J\left(
a;z^j;\sum_\ell Q^\infty_\ell
\psi\circ b_{\ell-j-1};v\right).
\end{aligned}}
\tag{6}
\]

The five lines are the diagonal, the zero and infinity endpoints of the first current, and the zero and infinity endpoints of the second current. Their signs agree with the original formula. If \(Q=z^m\), (6) is exactly the five-row collision identity already used to define the sphere source.

Each sum is finite on the retained states and restricted duals: the pole order at zero bounds the creation terms, and the highest Laurent exponent at infinity bounds the remaining dual grades. If \(K\) has further poles, (6) is supplemented by the explicitly specified additional polar endpoints below. They are not silently declared zero.

For the constant-in-\(z_1\) chain \(F(z_2)a\otimes b\otimes\psi\otimes v\), the corresponding five rows are

\[
\boxed{
\begin{aligned}
d_2={}&-\mathsf J(a_0b;F;\psi;v)
-\mathsf J(b;F;\psi;a_0v)
+\mathsf J(b;F;\psi\circ a_0;v)\\
&+\mathsf J\left(a;1;\psi;\sum_\ell F^0_\ell b_\ell v\right)
-\mathsf J\left(a;1;\sum_\ell F^\infty_\ell\psi\circ b_\ell;v\right).
\end{aligned}}
\tag{7}
\]

The opposite signs in the final two lines of (7), compared with the Cauchy expansion in (6), are retained.

## Complete finite correction for both primitives

Use the actual endpoint operations

\[
\begin{aligned}
U_j^0(Q;b)&=\sum_\ell Q_\ell^0 b_{\ell+j}\mathbf1,\\
V_j^\infty(Q;u)&=\sum_\ell Q_\ell^\infty\,
\varphi\circ u_{\ell-j-1},\\
\widetilde V_j^\infty(Q;u)
&=\sum_\ell(\ell-j-1)Q_\ell^\infty\,
\varphi\circ u_{\ell-j-2},\\
\Omega^0(F)&=\sum_\ell F_\ell^0\omega_\ell\mathbf1,\\
\Omega^\infty(F;\psi)&=\sum_\ell F_\ell^\infty\,\psi\circ\omega_\ell.
\end{aligned}
\tag{8}
\]

These are literal vectors and literal composed functionals. In particular, \((Tu)_m=-m u_{m-1}\) is already included in \(\widetilde V\).

For \(\mathcal C_{1,K}\) and \(\mathcal C_{2,K}\), both first-current endpoint rows in (6) vanish by creation and by the original dual grade one. This statement is unchanged by \(K(z_2)\), which multiplies those rows in their surviving variable. For \(\mathcal A_K\), its first-current infinity row is exactly \(\mathsf J(\omega;K;\chi;\mathbf1)\); it is retained. For \(\mathcal B_K\), the diagonal row is \(-\mathsf J(T\omega;Q;\varphi_0;\mathbf1)\).

Apply the full first Hasse relation

\[
\mathsf J(Ta;f;\psi;v)
=-\mathsf J(a;f';\psi;v).
\tag{9}
\]

Then the two multiplied primitives have the exact form

\[
d_2\Phi_{i,K}
=\mathsf J(g_i;Q;\varphi;\mathbf1)
+\mathcal R_i^{0,\infty}(K)
+\mathcal R_i^{\mathrm{new}}(K),
\qquad
g_1=L_{-3}u,\quad g_2=L_{-2}Tu.
\tag{10}
\]

The complete correction from the two original endpoints is

\[
\boxed{
\begin{aligned}
\mathcal R_1^{0,\infty}(K)
={}&-\sum_{j\ge0}(j+1)
\mathsf J(\omega;z^{-j-2};\varphi;U_j^0(Q;u))\\
&+\sum_{j\ge1}j
\mathsf J(\omega;z^{j-1};V_j^\infty(Q;u);\mathbf1)\\
&-\mathsf J(\omega;K;\chi;\mathbf1)\\
&-\mathsf J(u;1;\varphi;\Omega^0(K))
+\mathsf J(u;1;\Omega^\infty(K;\varphi);\mathbf1)\\
&-r\mathsf J(\omega;Q';\varphi_0;\mathbf1)\\
&-r\mathsf J(\omega;1;\varphi_0;\Omega^0(Q))
+r\mathsf J(\omega;1;\Omega^\infty(Q;\varphi_0);\mathbf1).
\end{aligned}}
\tag{11}
\]

The second correction is

\[
\boxed{
\begin{aligned}
\mathcal R_2^{0,\infty}(K)
={}&-\sum_{j\ge0}
\mathsf J(\omega;z^{-j-1};\varphi;U_j^0(Q;Tu))\\
&+\sum_{j\ge0}
\mathsf J(\omega;z^j;\widetilde V_j^\infty(Q;u);\mathbf1)\\
&-\mathsf J(\omega;K;\chi;\mathbf1)\\
&-\mathsf J(u;1;\varphi;\Omega^0(K))
+\mathsf J(u;1;\Omega^\infty(K;\varphi);\mathbf1).
\end{aligned}}
\tag{12}
\]

Every summand in (11)–(12) is an explicit original mode or divided translation on an original state or functional. These formulas give the actual \(d_2\)-commutator, rather than leaving an unspecified weighted-boundary term.

When \(K=1\), the infinity row in (11) has precisely \(J+2r q_\omega\), its other retained stress row is \(-2r q_\omega\), and the displayed \(-J\) cancels the remainder. In (12), the infinity row is \(J\), which cancels its displayed \(-J\). Every other row vanishes for the same exact grade reasons used in the original primitive. Thus (10) specializes to the original unweighted identities.

## Full Hasse multiplication defect

For any divided translation index \(a\), the exact weighted current identity is

\[
\boxed{
\mathsf J(T^{[a]}b;z^mK;\psi;v)
=(-1)^a\sum_{i=0}^{a}
\binom m{a-i}
\mathsf J(b;z^{m-a+i}\partial_z^{[i]}K;\psi;v).
}
\tag{13}
\]

No factorial is divided in \(R\). In particular, the previously zero third-translation slot becomes

\[
\boxed{
\mathsf J(T^{[3]}u;z^2K;\varphi;\mathbf1)
=-\mathsf J\bigl(
u;K'+2z\partial_z^{[2]}K
+z^2\partial_z^{[3]}K;
\varphi;\mathbf1\bigr).
}
\tag{14}
\]

The coefficient is \(-\partial_z^{[3]}(z^2K)\). Thus \(Q(T^{[3]}u,2;\varphi)=0\) in the unweighted source does not make its polar multiple zero.

At the raw two-current level the analogous calculation gives

\[
\mathcal C_{1,K}+\mathcal C_{2,K}
\equiv
-\frac{Q'(z_2)}{z_1-z_2}
\,\omega\otimes u\otimes\varphi\otimes\mathbf1
\tag{15}
\]

modulo the actual degree-two Hasse relation source. The derivative of \(K\) is part of \(Q'\). Equation (15) is recorded with its Hasse witness; it is not an identification of raw ordered chains before that witness is included.

## Every additional finite polar endpoint

Let \(p\ne0,\infty\) be an additional pole of \(K\). Add its original vacuum or retained module label \(v_p\) to the source before taking its residue; the original \(\varphi\) and vacuum at zero are unchanged. In the translated additive parameter \(t=w-p\), write

\[
\operatorname{Ins}_p\!\left(a;F(z,w);b\right)
=\operatorname{Res}_{w=p}
F(z,w)\,
a\otimes\varphi\otimes\mathbf1\otimes
Y_p(b,w-p)v_p\,dw.
\tag{16}
\]

The remaining current is at \(z\), and the last factor is the actual state or module input created at \(p\). This notation retains its location; it is not a scalar rank.

The exact new-pole rows of (10), before moving a translation off the remaining current, are

\[
\boxed{
\begin{aligned}
\mathcal R_{1,p}^{\mathrm{new}}
={}&-\operatorname{Ins}_p\!\left(T\omega;
\frac{Q(w)}{z-w};u\right)
-\operatorname{Ins}_p(u;K(w);\omega)\\
&-r\operatorname{Ins}_p(\omega;Q(w);\omega),\\
\mathcal R_{2,p}^{\mathrm{new}}
={}&-\operatorname{Ins}_p\!\left(\omega;
\frac{Q(w)}{z-w};Tu\right)
-\operatorname{Ins}_p(u;K(w);\omega).
\end{aligned}}
\tag{17}
\]

Summing (17) over the additional poles gives \(\mathcal R_i^{\mathrm{new}}\). These are the second-current polar faces, with the same positive endpoint sign as its zero endpoint in (6), followed by the minus signs of the primitive (4).

The full Hasse identities give an equivalent useful form:

\[
\boxed{
\begin{aligned}
\mathcal R_{1,p}^{\mathrm{new}}
={}&-\operatorname{Ins}_p\!\left(\omega;
\frac{Q(w)}{(z-w)^2};u\right)
-\operatorname{Ins}_p(u;K(w);\omega)\\
&-r\operatorname{Ins}_p(\omega;Q(w);\omega),\\
\mathcal R_{2,p}^{\mathrm{new}}
={}&\operatorname{Ins}_p\!\left(\omega;
\frac{Q'(w)}{z-w}+\frac{Q(w)}{(z-w)^2};u\right)
-\operatorname{Ins}_p(u;K(w);\omega).
\end{aligned}}
\tag{18}
\]

The first equality differentiates the entire remaining-current coefficient in \(z\). The second integrates the actual identity \(Y(Tu,t)=\partial_tY(u,t)\) at the new pole. In particular the Cauchy-square rows cancel in the sum of the two primitive corrections, leaving the explicit \(Q'/(z-w)\) row and the marked stress/current rows. A selected linear combination with different original state coefficients is evaluated using those coefficients; this cancellation is not assumed for an arbitrary such combination.

Equations (17)–(18) are in the specified additive source. After changing frames, the derivatives act on the complete transported coefficient, including all differential and state-frame factors. The framed specialization below implements this requirement.

## Cubic divided kernel and the identity endpoint

Now put \(x=1+z\), with \(z\) the zero-endpoint parameter of (3), and take

\[
\boxed{
K(z,q)=\Delta_3X(1+z,q)
=\frac{X((1+z)^3,q^3)-X(1+z,q)^3}{3}.
}
\tag{19}
\]

This is the original collective coefficient from [the divided-kernel construction](ternary-regular-current-evaluation.md#collective-divided-kernel). It is integral in the collective pole localization, not in each separated cubic-torsion disc. Write

\[
S_3(q)=\sum_{m\ge1}\sigma_3(m)q^m,\qquad
c(q)=\frac1{27}-S_3(q).
\tag{20}
\]

The exact principal part against \(d\log x\) is

\[
K(z,q)\frac{dz}{1+z}
=\left(
-\frac1{3z^6}-\frac2{3z^5}-\frac1{3z^4}
+\frac{c(q)}{z^2}+O(1)\right)dz.
\tag{21}
\]

For the bare \(dz\) coefficients used in (6)–(12), this is the complete table

\[
\begin{array}{c|rrrrrr}
\ell&-6&-5&-4&-3&-2&-1\\ \hline
K_\ell^0&-1/3&-1&-1&-1/3&c(q)&c(q).
\end{array}
\tag{22}
\]

Since \(Q=z^2K\), put \(b_0=1/3\), \(b_1=1\), \(b_2=1\), \(b_3=1/3\). The actual zero-endpoint vectors in (8) are exactly

\[
\boxed{
\begin{aligned}
U_j^0(Q;u)
&=-\sum_{\substack{d\ge0\\d+j\le3}}
b_{d+j}\,T^{[d]}u,\\
U_j^0(Q;Tu)
&=-\sum_{\substack{d\ge0\\d+j\le3}}
b_{d+j}(d+1)\,T^{[d+1]}u,\\
\Omega^0(Q)
&=-\sum_{d=0}^{3}b_d T^{[d]}\omega,\\
\Omega^0(K)
&=c(q)(\omega+T\omega)
-\tfrac13T^{[2]}\omega-T^{[3]}\omega
-T^{[4]}\omega-\tfrac13T^{[5]}\omega.
\end{aligned}}
\tag{23}
\]

In particular \(U_j^0=0\) for \(j>3\). Substituting (23) into (11)–(12) is the complete identity-endpoint mode correction. For example its first line is the finite positive sum

\[
\sum_{\substack{j,d\ge0\\j+d\le3}}
(j+1)b_{j+d}\,
\mathsf J(\omega;z^{-j-2};\varphi;T^{[d]}u)
\tag{24}
\]

for \(\Phi_1\), and

\[
\sum_{\substack{j,d\ge0\\j+d\le3}}
(d+1)b_{j+d}\,
\mathsf J(\omega;z^{-j-1};\varphi;T^{[d+1]}u)
\tag{25}
\]

for \(\Phi_2\). The stress derivative row of \(\Phi_1\) is still the complete
\(-r\mathsf J(\omega;(z^2K)';\varphi_0;\mathbf1)\), including its regular coefficients. No residue contact has been removed by the unweighted sphere primitive.

All infinity coefficients are also explicit. Write

\[
X(x,q)=\sum_{m\ge0}q^mX_m(x),\qquad
X_0(x)=\frac{x}{(x-1)^2},\qquad
X_m(x)=\sum_{d\mid m}d(x^d+x^{-d}-2)\ (m>0).
\]

Then the finite rational function at every retained \(q\)-degree is

\[
\boxed{
[q^m]K(z,q)
=\frac13\left(
\mathbf1_{3\mid m}\,X_{m/3}((1+z)^3)
-\sum_{a+b+c=m}
X_a(1+z)X_b(1+z)X_c(1+z)
\right).
}
\tag{26}
\]

Its Laurent expansion at infinity gives the \(K_\ell^\infty\) in (8), and \(Q_\ell^\infty=K_{\ell-2}^\infty\). Formula (26), followed by the explicit sums in (8), gives every composed functional in (11)–(12). For \(m>0\), its highest possible exponent at infinity is at most \(m\); the nodal coefficient has degree minus four there. Thus at finite \(q\)-order \(N\), the displayed infinity sums involve no dual grade above \(N+1\). Their maps are evaluated on the full original grades before any cutoff.

## Exact separated cubic-torsion cap

Let \(\xi^3=1\), \(\xi\ne1\), put \(p=\xi-1\), and use the local parameter

\[
x=\xi(1+t),\qquad z=p+\xi t,\qquad d\log x=\frac{dt}{1+t}.
\tag{27}
\]

The original coefficient is

\[
K(p+\xi t,q)\,d\log x
=\left(\frac1{27t^2}+O(1)\right)dt.
\tag{28}
\]

There is no simple-residue term in (28). For a homogeneous state \(b\) of weight \(h\), retain the full local current frame by defining

\[
\boxed{
\mathscr P_\xi^h(f;b,v)
=\xi^h
\sum_j[t^j]\left(
K(p+\xi t,q)(1+t)^{h-1}
f(p+\xi t)\right)b_jv.
}
\tag{29}
\]

The factor \(\xi^h\) and the exponent \(h-1\) are part of the original local frame and logarithmic differential. If \(v\) has weight \(s\), the actual sum runs from \(j=-2\) through \(h+s-1\), for \(f\) regular in this transverse parameter. Every regular coefficient needed for singular OPE inputs is explicitly supplied by (26). At the identity the same rule has lower index \(-6\); multiplication by \(f=z^2\) lowers that pole bound to four.

For an added vacuum at the cap, (29) reduces to the following finite state formula:

\[
\boxed{
\mathscr P_\xi^h(f;b,\mathbf1)
=\frac{\xi^h}{27}
\left(f(p)\,Tb+
\bigl(hf(p)+\xi f'(p)\bigr)b\right).
}
\tag{30}
\]

The \(hf(p)b\) term is the derivative of the state frame. It is not omitted or absorbed into an unframed derivative.

Apply (29) separately to every new endpoint in (17), keeping the remaining current and the original \(\varphi\) as labels. With

\[
f_z(w)=\frac{w^2}{z-w},\qquad
f_z'(p)=\frac{2p}{z-p}+\frac{p^2}{(z-p)^2},
\tag{31}
\]

the nonidentity cap of \(\Phi_1\) has the explicit vacuum-state rows

\[
\boxed{
\begin{aligned}
\mathcal R_{1,\xi}^{\mathrm{new}}
={}&-\frac{\xi}{27}
\left[
T\omega\otimes
\left(\frac{p^2}{z-p}(Tu+u)
+\xi\left(\frac{2p}{z-p}
+\frac{p^2}{(z-p)^2}\right)u\right)
\right]\\
&-\frac{\xi^2}{27}
\left[u\otimes(T\omega+2\omega)\right]\\
&-\frac{r\xi^2}{27}
\left[\omega\otimes
\left(p^2(T\omega+2\omega)+2\xi p\,\omega\right)\right].
\end{aligned}}
\tag{32}
\]

The brackets in (32) mean the remaining current with its indicated coefficient in \(z\), tensor the created state at the cap; the original \(\varphi\), zero-endpoint vacuum, and remaining-current frame are retained. For \(\Phi_2\) they are

\[
\boxed{
\begin{aligned}
\mathcal R_{2,\xi}^{\mathrm{new}}
={}&-\frac{\xi^2}{27}
\left[
\omega\otimes
\left(\frac{p^2}{z-p}(T^2u+2Tu)
+\xi\left(\frac{2p}{z-p}
+\frac{p^2}{(z-p)^2}\right)Tu\right)
\right]\\
&-\frac{\xi^2}{27}
\left[u\otimes(T\omega+2\omega)\right].
\end{aligned}}
\tag{33}
\]

Here \(T^2u=2T^{[2]}u\), with that integral factor retained. For a nonvacuum original cap label, (29), rather than the vacuum specialization (30), is the complete finite OPE formula. The two generic caps \(\xi,\xi^2\) are added with their original labels. They are not treated as separate integral sections after the torsion divisor coalesces.

Although \(p^2=-3\xi\), this relation does not remove the other first-frame and Cauchy-derivative terms in (32)–(33). The full coefficient \(1/27\) has therefore been kept. In a scalar evaluation of three regular fully framed factors, the same operation is exactly

\[
\frac1{27}\sum_i
(D_xF_i)(\xi)\prod_{j\ne i}F_j(\xi),
\tag{34}
\]

including the derivative of each actual state and differential frame.

## Complete identity jet and original frame transport

For a regular fully framed state or scalar test \(G(t)=\sum_{j\ge0}G_jt^j\), the identity-disc value of the same kernel is exactly

\[
\boxed{
\operatorname{Res}_{x=1}\Delta_3X(x,q)G\,d\log x
=-\frac{G_5+2G_4+G_3}{3}
+\left(\frac1{27}-S_3(q)\right)G_1.
}
\tag{35}
\]

For a singular OPE test, the complete operator rule is (29) with \(\xi=1\) and the full finite index range starting at \(-6\). The coefficients are those of (26), so the regular kernel coefficients meeting singular OPE modes are included. Formula (35) is not substituted for that more general rule.

The weighted third-translation slot (14) also has an explicit identity principal part:

\[
\boxed{
\partial_z^{[3]}(z^2K)
=\frac{20}{3z^7}+\frac{10}{z^6}
+\frac4{z^5}+\frac1{3z^4}+O(1).
}
\tag{36}
\]

This is a direct Hasse derivative of the four negative coefficients of \(Q\). Its regular coefficients and its additional torsion-point poles are still specified by (26). In particular, it is an actual polar current row even though the corresponding unweighted sphere slot was zero.

The passage from the additive formulas to the multiplicative current keeps the full frame. For \(a\in S_h\), put

\[
J_F(a)=
\operatorname{Res}_{z=0}
F(1+z)(1+z)^{h-1}Y(a,z)\,dz.
\tag{37}
\]

The exact identity

\[
\boxed{[T+L_0,J_F(a)]=-J_{D_xF}(a),\qquad D_x=x\partial_x}
\tag{38}
\]

follows by differentiating the whole coefficient in (37). The derivative of \((1+z)^{h-1}\) cancels the explicit weight term in the \(L_0\) commutator. Thus an isolated unframed \(K'\) row is transported together with its state-frame row; the resulting global derivative is \(D_xK\), or \(D_xQ\) for the specified surviving coefficient. This is precisely the full Hasse/frame contact retained in (11)–(14), not a rule deleting it.

All infinity functionals in (8) are literal precompositions. In physical state language their full opposite adjoints are

\[
\begin{array}{c|c}
\text{state}&\text{opposite mode on the literal dual}\\ \hline
u&-u_{-k}^{\mathsf t}\\
\omega&\omega_{2-k}^{\mathsf t}\\
T\omega&-k\,\omega_{3-k}^{\mathsf t}\\
Tu&k\,u_{1-k}^{\mathsf t}.
\end{array}
\tag{39}
\]

Here the displayed row is the adjoint of that state's \(k\)-th mode. The last two formulas include \(L_1T\omega=4\omega\) and \(L_1Tu=2u\) in the full divided-adjoint formula; those descendant terms have not been dropped.

If the additive sphere coordinate is moved by \(x=1+z\), its infinity parameter changes by \(t\mapsto t/(1+t)\). The actual finite positive-coordinate operator \(e^{-L_1}\), with its ordinary dual inverse transpose, is retained in that leg. The further node inversion uses the original matched frame

\[
\left(
a x^h,\quad
(-1)^h\sum_{j\ge0}L_1^{[j]}a\,y^{h-j}
\right),\qquad xy=q.
\tag{40}
\]

Thus the local torsion-point factors in (29) are only part of the full transport, and do not change the physical dual at the opposite endpoint.

On the good-CM attachment, the original coordinate is
\(q_{\mathrm{node}}=a_{\mathrm{node}}Y\), with
\(a_{\mathrm{node}}^2=-3\beta\).
Each weight-\(h\) state leg therefore retains \(a_{\mathrm{node}}^{-h}\), and a first derivative in the original node parameter retains its additional factor \(a_{\mathrm{node}}^{-1}\). These factors are applied to the individual terms of (29), (32), and (33) with their actual state weights and derivative origins. A residue-dual coordinate leg is transported by its original adjoint Jacobian; it does not automatically cancel an unpaired physical-state factor. None of these nonunit factors has been divided away using a good-CM orbit congruence.

Explicitly, for the unchanged tangent scale,

\[
\partial_{q_{\mathrm{node}}}
\left(a_{\mathrm{node}}^{-h}F(Y)\right)
=a_{\mathrm{node}}^{-(h+1)}\partial_YF(Y).
\tag{40a}
\]

The weight-\((h+1)\) frame of a first descendant already includes that derivative scale. Equation (40a) prevents counting it a second time when (30) is written as a descendant-state insertion. For distinct legs, their separate scales remain inside the derivative sum in (34).

## Actual node residue and the retained Tor comparison

After transporting a complete row, expand its actual regular node section in the original frame (40). For a monomial \(x^iy^j\), its residue operator is exactly

\[
\boxed{
q^j(A\otimes1)-q^i(1\otimes A^{\mathsf t}),
\qquad
A=a_{h+i-j-1}.
}
\tag{41}
\]

For a general retained section, sum (41) with its actual node coefficients and its divided-adjoint state labels. On each fixed state, dual, and \(q\)-jet, only finitely many relevant modes remain. The original functional-dual propagator obeys

\[
q^{d_+}(A\otimes1)\Delta(q)
=q^{d_-}(1\otimes A^{\mathsf t})\Delta(q),
\qquad d=j-i.
\tag{42}
\]

Hence (41) gives the ordinary paired-seam cancellation with the original vacuum return and cylinder factor. The derivative rows are transported as complete state-current rows via (38)–(40), rather than treating \(\partial_x\) as a derivation of the singular node ring by itself.

The cubic comparison still retains

\[
A_{\mathrm{nd}}=R[[q,X,Y]]/(XY-q^3)
\longrightarrow
B_{\mathrm{nd}}=R[[x,y]],\qquad
X=x^3,\ Y=y^3,\ q=xy,
\tag{43}
\]

and its actual nonflat comparison fiber

\[
\operatorname{fib}
\left(B_{\mathrm{nd}}\otimes_{A_{\mathrm{nd}}}^{\mathbf L}B_{\mathrm{nd}}
\longrightarrow
B_{\mathrm{nd}}\otimes_{A_{\mathrm{nd}}}B_{\mathrm{nd}}\right).
\tag{44}
\]

The [explicit periodic node resolution](chiral-collision-cone.md#exact-cubic-node-module) and its [marked jet residues](marked-node-tate-evaluation.md#explicit-shifted-jet-residue) are retained in (44). Equations (41)–(42) concern the ordinary matched current action; they do not prove that the higher comparison fiber evaluates to zero. Likewise, the actual diagonal-pole cells in (3) are not replaced by ordinary CE or finite mode-matrix relations.

## Source implication

Equations (10)–(12), (17)–(18), and (23)–(36) specify the full polar correction to the two original sphere primitives. They provide the actual finite OPE/mode rows at the identity, infinity, and both extra cubic-torsion caps, with all original functionals, Hasse derivatives, and frame coefficients. A scalar evaluation is applied to those complete rows using the accepted global block; no unidentified correction term is substituted for them.

All formulas are linear in the original labelled current and functional. If these primitives occur inside the literal holomorphic row
\(\alpha\omega=\sum_i u_i\circ v_i\), the same \(\alpha\), witness states, and complete elliptic corrections remain in every substituted row. No cancellation of \(\alpha\), replacement by a deeper clearing, or deletion of a mixed endpoint is used.

The vanishing of the unweighted sphere period therefore supplies the exact weighted identity (10), with the displayed polar residual. It does not make that residual vanish. Determining its complete good-CM orbit value, and transporting it through (44) to the original selected mark, remains the global comparison addressed by the parent branch.
