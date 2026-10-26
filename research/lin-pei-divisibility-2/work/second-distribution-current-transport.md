# Second distribution current transport

Research date: 2026-10-27. This continues the [minimal signed stress descent](minimal-signed-stress-descent.md). The first two multiplicative distributions extend integrally from scalar functions to actual non-scalar state sections. Their Hopf coproduct gives the full coefficient product rule, their antipode gives the node transition, and their second unary image has zero actual marked residue by an integral Hasse identity. The native marked connection therefore extends to this unary comparison diagram.

The extension retains the earlier order-two comparison class and its modulo-four Tor. It also has a new kernel obstruction: multiplication by the actual old function \(X^4\) is compatible with the ordinary unary differential modulo four, but its second-distribution defect is the nonzero ordinary unary class \(2X^4\). Thus insertion of a configuration kernel needs the explicit cross return, even when its ordinary derivative vanishes.

These constructions establish a non-scalar unary and marked compatibility step. They do not construct the full collision, cyclic, or native-root comparison.

## The actual Hopf algebra

Keep the dyadic ring \(S=R[[Q]]\), the old function algebra \(A\), and the integral distributions

\[
D=z\partial_z,\qquad
\delta_2=\binom D2.
\]

The actual algebra from the preceding note is

\[
\mathscr D_2
=S[\mathsf d,\mathsf h]/
(\mathsf d^2-\mathsf d-2\mathsf h).
\tag{1}
\]

Its coproduct, augmentation, and antipode are

\[
\boxed{
\begin{aligned}
\Delta\mathsf d&=\mathsf d\otimes1+1\otimes\mathsf d,\\
\Delta\mathsf h&=\mathsf h\otimes1+1\otimes\mathsf h
+\mathsf d\otimes\mathsf d,\\
\varepsilon(\mathsf d)&=\varepsilon(\mathsf h)=0,\\
\mathsf S(\mathsf d)&=-\mathsf d,
&\mathsf S(\mathsf h)&=\mathsf h+\mathsf d.
\end{aligned}}
\tag{2}
\]

The extra cross term in \(\Delta\mathsf h\) cancels the \(2\mathsf d\otimes\mathsf d\) term in \((\Delta\mathsf d)^2\), so the defining relation is preserved. Coassociativity follows directly, and the two antipode identities are integral. This is a cocommutative Hopf algebra; its coproduct realizes

\[
\delta_2(fg)
=(\delta_2f)g+(Df)(Dg)+f\delta_2g.
\tag{3}
\]

No quotient of the field-permutation source is needed to obtain (2)–(3).

## Non-scalar state action

Use either actual free state lattice \(L=U\) or \(L=C\subseteq U\), with its supplied divided translations. Put

\[
K_0=T+L_0,
\qquad
N=D+K_0.
\tag{4}
\]

The [ordinary global unary construction](global-unary-stress-filler.md#the-actual-ordinary-unary-complex) identifies \(N\) with the logarithmic connection on state sections. The second action is

\[
\boxed{
H_N
=\delta_2+DK_0+T^{[2]}+TL_0+\binom{L_0}{2},
\qquad
2H_N=N^2-N.
}
\tag{5}
\]

Every summand is integral: \(T^{[2]}\) is a supplied divided translation, and \(\binom{L_0}{2}\) has integral values on the conformal grading. Formula (5) follows from \([L_0,T]=T\); it does not define \(H_N\) by dividing an unknown operator by two.

For \(v\in L_k\), its full expression is

\[
\boxed{
H_N(fv)
=fT^{[2]}v+(Df+kf)Tv
+\left(\delta_2f+kDf+\binom k2f\right)v.
}
\tag{6}
\]

Thus \(\mathsf d\mapsto N\), \(\mathsf h\mapsto H_N\) gives an actual \(\mathscr D_2\)-module on state-valued old functions. It preserves both free label lattices and their inclusion. Each operation uses only finitely many state weights at each sewing coefficient.

The same action is obtained by taking the first two coefficients of the genuine formal transport

\[
f(z)v\longmapsto
f(z(1+s))\,e^{sT}(1+s)^{L_0}v.
\tag{7}
\]

Only the order-two jet is needed. Equation (7) uses the actual divided translations, with its state translation and weight scaling in the displayed order.

## Actual fusion covariance

For a mode product, write

\[
\mu_m(fa,gb)=fg(a_m b),\qquad r=m+1.
\]

Translation and grading covariance give the exact identities

\[
\boxed{
N\mu_m(a,b)
=\mu_m(Na,b)+\mu_m(a,Nb)-r\mu_m(a,b),
}
\tag{8}
\]

\[
\boxed{
\begin{aligned}
H_N\mu_m(a,b)={}&
\mu_m(H_Na,b)+\mu_m(a,H_Nb)+\mu_m(Na,Nb)\\
&-r\mu_m(Na,b)-r\mu_m(a,Nb)
+\binom{-r}{2}\mu_m(a,b).
\end{aligned}}
\tag{9}
\]

The symbols \(a,b\) in (8)–(9) can include their actual scalar kernels. Over the fraction field the second identity follows by applying \(\binom{N_1+N_2-r}{2}\); (5), or equivalently the order-two expansion of (7), proves the identity integrally on the actual free lattice. The coefficient \(\binom{-r}{2}\) is an integer for every mode index.

For the actual normal product \(m=-1\), the last three correction terms in (9) vanish. Its coproduct is precisely (2), including the mixed term \(\mu_{-1}(Na,Nb)\). For singular products their weight corrections remain. In particular the vacuum return \(\omega_3\omega=\kappa\mathbf1\) is included in (8)–(9); it is not removed from a non-scalar fusion calculation.

These are covariance statements for the actual bilinear mode products. They make no associativity assertion about unrestricted VOA normal products and do not declare a non-scalar associative state bar.

## The second unary image has zero marked residue

The new unary current can be checked directly on every actual marked module, including the torsion main quotient. Use the centered coordinate \(s=z/p-1\) at a mark \(p\), and put \(f_p(s)=f(p(1+s))\). The ordinary logarithmic current action of a state \(v\in L_k\) is represented locally by

\[
(1+s)^{k-1}f_p(s)Y(v,s)\,ds.
\tag{10}
\]

The whole current associated to the three terms in (6) is the following exact integral expression:

\[
\boxed{
\begin{aligned}
\mathcal J_{H_N(fv)}(s)
={}&\partial_s^{[2]}
\left((1+s)^{k+1}f_p(s)Y(v,s)\right)\,ds\\
&-\partial_s
\left((1+s)^kf_p(s)Y(v,s)\right)\,ds.
\end{aligned}}
\tag{11}
\]

Indeed \(Y(T^{[2]}v,s)=\partial_s^{[2]}Y(v,s)\), and the Hasse product rule produces the coefficient \((D+k+1)f\) on \(Tv\) and \(\binom{D+k+1}{2}f\) on \(v\). Subtracting the ordinary derivative in the second line gives exactly (6), because \(\binom{x+1}{2}-x=\binom x2\).

Both terms in (11) have zero residue. For the second Hasse derivative this is the literal binomial calculation: only the input monomial \(s^1\) could contribute to \(s^{-1}\), and its coefficient is \(\binom12=0\). Thus

\[
\boxed{
\operatorname{Res}_{p}\mathcal J_{H_N(fv)}=0
\quad\text{at every actual marked module}.
}
\tag{12}
\]

The argument does not cancel a factor two on a torsion module. It proves the vanishing by the actual integral field identity, while retaining the raw current as a labelled unary boundary. Consequently the extended unary bar is compatible with these marked residue faces.

## Node gluing uses the antipode

On the accepted node chart, write

\[
zw=Q,\qquad
\lambda=dz/z=-dw/w,
\qquad
\gamma=e^{L_1}(-1)^{L_0}.
\tag{13}
\]

The existing branch transition has \(\gamma K_0\gamma^{-1}=-K_0\). The logarithmic vector fields on the two branches also have opposite signs. Hence the branch transition sends

\[
N\longmapsto-N,
\qquad
H_N\longmapsto H_N+N.
\tag{14}
\]

This is exactly the antipode in (2). The scalar \(\lambda\) changes sign as in (13). Therefore the complete module bar glues by applying the state/current branch transition to its coefficient and \(\mathsf S\) to every distribution entry. The action relation, bar multiplication faces, and unary differential are all preserved. It uses the actual node extension before any nodal specialization and inverts no power of \(Q\).

This is why the second unary symbol must not be glued as an independent copy of an ordinary zero-form: it mixes with the first unary symbol under (14).

## Complete kernel return

For any actual old or configuration coefficient \(F\), let \(m_F\) denote multiplication by \(F\). The coproduct gives

\[
\boxed{
[N,m_F]=m_{DF},
\qquad
[H_N,m_F]=m_{\delta_2F}+m_{DF}N.
}
\tag{15}
\]

Thus a second-distribution primitive multiplied by a kernel has two additional terms. Both its second Hasse derivative and its first derivative times the non-scalar connection must be retained.

There is an actual finite bar form of the integration-by-parts identity. For a raw coefficient section \(a\), use \(b(a[\mathsf d])=Na\), \(b(a[\mathsf h])=H_Na\). Then

\[
\boxed{
\begin{aligned}
FNa
&=b\bigl((Fa)[\mathsf d]\bigr)-(DF)a,\\
FH_Na
&=b\bigl((Fa)[\mathsf h]-((DF)a)[\mathsf d]\bigr)
+(\delta_2+D)(F)a.
\end{aligned}}
\tag{16}
\]

The second coefficient is the antipode action \(\mathsf S(\mathsf h)\) on the kernel. It is not an omitted boundary: the formula records it as the literal return.

For the universal symmetric scalar face from the preceding note, let its actual functions be \(K(f,g)\) and \(P(f,g)\), so \(\Sigma(f,g)=\delta_2K+DP\). Multiplication by \(F\) gives the complete scalar identity

\[
\boxed{
\begin{aligned}
F\Sigma(f,g)
={}&b\left(
(FK)[\mathsf h]+(FP-(DF)K)[\mathsf d]
\right)\\
&+(\delta_2+D)(F)K-(DF)P.
\end{aligned}}
\tag{17}
\]

Its stress-unary component has the first return in (16), with the original non-scalar label. Thus (17) accounts for what changes when the signed-permutation homotopy is inserted into a nonconstant configuration kernel. It does not infer that the two displayed returns vanish.

For comparison, insertion of \(F\) into the original ordered stress identity still has its previously retained \(-(DF)\mathscr U\) term. The existence of the second-distribution repair does not erase that term or provide a filler for \(Q^2T_2\).

## An ordinary-compatible multiplier can fail after the repair

The distinction in (15) is visible on an actual old function, without a hypothetical scalar model. In the standard Tate coordinates,

\[
DX=-X-2Y.
\]

Modulo four,

\[
\boxed{
D(X^4)=0,
\qquad
\delta_2(X^4)=2X^4\ne0.
}
\tag{18}
\]

For the second formula use the integral Hasse product rule:

\[
\delta_2(X^4)
=4X^3\delta_2X+6X^2(DX)^2
\equiv2X^4\pmod{4A}.
\tag{19}
\]

The nonvanishing follows from the actual free normal-monomial presentation of \(A\). Thus multiplication by \(X^4\) commutes with \(N\) modulo four, but

\[
\boxed{
[H_N,m_{X^4}]a=2X^4a\pmod4.
}
\tag{20}
\]

This applies to a primitive free state label as well as to the original free scalar basis. In particular it is a real coefficient return before passing to any operator image.

The scalar return \(2X^4\) is nonzero even in the **ordinary** unary cokernel modulo four. To see this, use the [exact quarter-order criterion](scalar-unary-cartier-criterion.md#exact-quarter-order-criterion). Since \(DX^4=0\pmod4\), its second obstruction is \(X^4\pmod2\). In the actual \(\mu_4\)-grading from the [ordered conductor calculation](ordered-stress-conductor-ideal.md#the-full-product-cartier-image), \(X=u+v\), with degrees one and three. Thus \(X^4=u^4+v^4\) has degree zero and is nonzero, while the image of the criterion's operator \(\overline N=-3\overline L\) is the degree-two summand. The primitive criterion fails.

Therefore \([2X^4]\) has exact order two in \(A/(DA+4A)\). The second-distribution carrier does supply its stated Hasse boundary, but using that boundary is precisely a further use of the computed unary source change. A comparison cannot regard the multiplier as horizontal for the enlarged unary differential merely because its ordinary derivative vanishes. Multiplication by a positive power of \(Q\) preserves the obstruction in the actual flat coefficient model.

## The actual marked connection

Keep the auxiliary mark \(t\), the actual main quotient, and the free auxiliary state factor. The [native mark calculation](native-mark-connection.md#the-connection-fixed-by-coordinate-motion) supplies

\[
\nabla_t^{\rm nat}
=\partial_t+t^{-1}(K_0)_{\rm aux}.
\tag{21}
\]

On the raw integrated state factor, \(N=D_z+(K_0)_{\rm int}\). Its operators commute with (21): \(\partial_t\) commutes with \(D_z\), while the two state operators act on distinct factors. Consequently

\[
\boxed{
[\nabla_t^{\rm nat},N]
=[\nabla_t^{\rm nat},H_N]=0.
}
\tag{22}
\]

Use (21) on the actual coefficient and on all parameter-dependent kernels, and keep the distribution symbols horizontal. This gives a connection on every term of the ordinary and second-distribution unary bars. Equation (22) proves that it commutes with their differentials and their inclusion. The residue compatibility in (12) and the native current covariance \([\nabla_t^{\rm nat},\rho(J)]=\rho(\partial_tJ)\) give the corresponding statement on the retained marked faces.

The signed transposition homotopy is compatible with this connection because its functions \(K(f,g),P(f,g)\) are built from multiplication and the \(t\)-independent operators \(D,\delta_2\). Differentiation gives their full bilinear product rule. This retains the true kernel derivatives; it does not replace them by a constant state-bar connection. In particular the actual root kernels still have

\[
D_tL(x,y)=P(t)-P(x/t),
\]

\[
D_t\bigl(K(x,y)L(y,z)\bigr)
=P(t)L(y,z)+K(x,y)\bigl(P(t)-P(y/t)\bigr),
\tag{23}
\]

as in the [root collision construction](root-unit-collision-homotopy.md#cyclic-and-marked-faces-remain-additional-conditions). Equations (15)–(17) and (21) specify how the new unary chains carry these terms.

The literal comparison cone therefore has a componentwise native marked connection. If this unary diagram is attached to a larger actual source diagram whose remaining maps are connection preserving, the [source correction fiber](scalar-source-change-fiber.md#marked-compatibility-is-functorial-in-the-actual-diagram) inherits this same connection and its recorded deformation retract. The construction here establishes the unary and marked-residue portion of that premise; it does not supply the remaining non-scalar collision or cyclic maps.

## The comparison class and Tor remain

The constant vacuum remains a split summand of this non-scalar unary diagram. In the logarithmic frame, \(K_0\) and its second distribution preserve the positive-weight submodule and kill \(\mathbf1\); Laurent constant term and vacuum projection commute with the action. Vacuum projection also commutes with the actual node transition: for positive-weight \(v\), every possible vacuum component of \(e^{L_1}v\) pairs with \(T^j\mathbf1=0\). Thus this split summand is compatible with both branches and with (21).

Retain the literal constant comparison chains of the preceding note, now writing their current coefficient \(\lambda\) explicitly:

\[
u=(\lambda[\mathsf h],0),
\qquad
k=(\lambda[\mathsf d|\mathsf d],\lambda[\mathsf d]),
\qquad
\partial k=-2u.
\tag{24}
\]

The second entry is in the shifted original ordinary source. Their actual labels can be any fixed original free scalar basis, and all formulas commute with \(C_0=dR\hookrightarrow U_0=R\) before taking a quotient.

Under the node transition \(\Theta\) in (13)–(14), put \(v=\lambda[\mathsf d]\) and \(w=\lambda[\mathsf d|\mathsf d]\) in the target bar. Then

\[
\Theta v=v,\qquad
\Theta u=-u-(v,0),\qquad
\Theta w=-w.
\tag{25}
\]

Since \(bw=-v-2\lambda[\mathsf h]\),

\[
\boxed{
\Theta u-u=\partial(w,0),
\qquad
\Theta(2k)=2k\pmod4.
}
\tag{26}
\]

The first homotopy is itself coherent under the involution, because \(\Theta w=-w\). Thus the old comparison class glues with its actual boundary correction, and the nonzero modulo-four Tor representative \(2k\) is fixed on chains. Both \(u\), \(k\), and the correction \(w\) are horizontal for the actual marked connection: their kernels are constant and their auxiliary coefficients are the vacuum.

The exact scalar summand consequently retains the previously computed groups

\[
H_1(\operatorname{Cone})=S/2S,
\qquad
H_1(\operatorname{Cone}\bmod4)
=H_2(\operatorname{Cone}\bmod4)=S/2S.
\tag{27}
\]

This persistence is established in the full non-scalar **unary** diagram with its marked and node transport. Singular collision faces can couple to the vacuum, as already retained in (8)–(9); no persistence theorem in the complete collision complex is inferred.

The original native relation remains \(\partial c=du-z\), with its separate free-lift class and root Tor. The classes (24)–(27) describe the second-distribution unary comparison and are not substitutes for those original classes. The new product-rule and transport formulas give concrete data for a future attachment while retaining both sets of source information. They establish no Lin–Pei cancellation.
