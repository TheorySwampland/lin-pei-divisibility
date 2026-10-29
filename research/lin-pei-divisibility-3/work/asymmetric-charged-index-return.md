# Asymmetric charged index return

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fourteenth batch. This is a new construction from the [charged elliptic composition](charged-elliptic-index.md), not a recheck of its exhausted symmetric-square cone. All new derivations are author derivations awaiting independent review.

The asymmetric operation has an actual two-term complex with the original selected rank difference. Its complete Möbius correction preserves the full opposite-endpoint trace identity. Its physical coefficient is also a specific graph residue on a product of the original equianharmonic curves. No integral scalar return or vanishing of the original selected index is yet asserted.

## Original source

Retain the actual full rank-one associated lattice \(\langle12\rangle\), current \(h\) with \([h_m,h_{-m}]=12m\), and positive strongly rational commutant \(C\) with \(C[1]=0\). Let

\[
M_x=C_x,\quad h(M_x)\equiv-\frac{x^2}{24}\pmod1,
\quad E=n-\frac1{24},\quad H_1=M_1[E],\quad H_5=M_5[E].
\]

The original selected ternary residue is

\[
D\equiv\dim H_1-\dim H_5\pmod3.
\tag{1}
\]

Take actual primary ground states \(u,v,w\in M_8[d]\), with \(d=4/3+k\), \(k\ge0\), and put \(\Delta=d+2/3\in\mathbb Z\). Their original dressed fields have charge \(-4\) and weight \(\Delta\). Write

\[
A_{u,v}=\mathscr S_{u,v}:H_1\longrightarrow H_5,
\qquad B_w=w_{d-1}:H_5\longrightarrow H_1.
\tag{2}
\]

Here \(A\) is the fixed two-field elliptic operation, with \(I(1)=1\) and \(I(3t(t-1)f'+(2t-1)f)=0\). It is Möbius linear and symmetric in \(u,v\). The single charged mode \(B_w\) preserves the conformal grade but is not Möbius linear. Their asymmetric returns are \(B_wA_{u,v}\) and \(A_{u,v}B_w\), on the original two spaces in (1).

All arithmetic statements refer to an actual arithmetic realization with its accepted conformal seed, over a DVR \(R\) above three and fraction field \(K\). The formulas are first constructed over \(K\). Neither the fieldwise Koszul extension nor an integral physical cap is assumed. Original inverse Gram matrices, lattice cocycles, and the Hodge conversion of the fixed evaluator remain.

## Physical grade and coherent composition

The actual physical path is

\[
1\xrightarrow{A}\!-7\xrightarrow{B}\!-11
\xrightarrow{(e^h)_{10}}1,
\qquad \Delta\mathrm{wt}=+2,+3,-5.
\tag{3}
\]

Indeed, the charge-\(-7\) lattice ground has momentum \(-7h/12\), and a charge-\(-4\) field gives

\[
Y(e^{-h/3},z)e^{-7h/12}
=\varepsilon_B z^{7/3}
\bigl(e^{-11h/12}+\text{positive oscillator powers of }z\bigr).
\]

Consequently the actual dressed mode recovering \(B_w\) after ground extraction is

\[
W_{\Delta-4},\qquad W=w\otimes e^{-h/3},
\tag{4}
\]

with physical shift three. Its characteristic-zero creation-Koszul comparison is

\[
F_B=\varepsilon_B^{-1}\operatorname{CT}_z
\left(z^{\Delta-3}Y(W,z)T_B(z)\right),
\quad T_B(z)=\exp\left(-\sum_{m>0}\frac{z^{-m}}{3m}h_m\right).
\tag{5}
\]

It fixes original source ground vectors before applying the field and commutes with creators after the field is applied. This is not an assertion of integral preservation of the full original carrier.

Let \(O_A(s,t)=Y(U,st)Y(V,s)\), and retain its original coherent comparison and kernel
\(s^{2\Delta-2}\varepsilon_A^{-1}t(t-1)^{2\Delta-4}\). Moving (5) through that actual product gives

\[
\boxed{T_B(z)O_A(s,t)
=\bigl((1-st/z)(1-s/z)\bigr)^{-4/3}
O_A(s,t)T_B(z).}
\tag{6}
\]

The same-charge lattice contractions of the full three-field product contain exactly the inverse factor, with power \(+4/3\). Thus (6) cancels the mixed Heisenberg contraction before the final ground cap, leaving the original two-field ground factor and the single-field ground factor \(z^{7/3}\). No scalar estimate for (6) alone determines the arithmetic of the complete return.

The lattice state \(e^h\) has weight six, and

\[
Y(e^h,z)e^{-11h/12}
=\varepsilon_h z^{-11}\bigl(e^{h/12}+\cdots\bigr).
\tag{7}
\]

Hence its genuine mode \((e^h)_{10}\) performs the last step of (3), with the original cocycle unit \(\varepsilon_h\). The preceding ground extraction is still necessary; this mode is not silently replaced by the identity on the full oscillator carrier.

## An original-index homotopy

For each fixed \(u,v\), use the actual two-term complex

\[
\mathsf C_{u,v}=[H_1\xrightarrow{A_{u,v}}H_5]
\]

in cohomological degrees zero and one. Its Euler characteristic is exactly the original index \(\dim H_1-\dim H_5\). The actual single-field return is a degree-minus-one map \(H=B_w\), and

\[
\boxed{dH+Hd=
\operatorname{diag}(B_wA_{u,v},A_{u,v}B_w).}
\tag{8}
\]

This is a literal homotopy identity on the original two graded spaces, without a \(\operatorname{Sym}^2M_8[d]\) factor in either chain group. It proves the original endpoint trace equality

\[
\operatorname{Tr}_{H_1}(B_wA_{u,v})
=\operatorname{Tr}_{H_5}(A_{u,v}B_w).
\tag{9}
\]

It does not identify the nullhomotopic endomorphism in (8) with a three-unit multiple of the identity. That scalar-return comparison is the remaining index question.

The [complete Möbius calculation](asymmetric-mobius-return.md) replaces \(B_w\) by its actual primary-string completion \(\widehat B_w\), retaining every lower block and original Gram factor. Since \(A\) preserves all primary strings, completion commutes with these asymmetric products:

\[
\widehat{B_wA_{u,v}}=\widehat B_wA_{u,v},\qquad
\widehat{A_{u,v}B_w}=A_{u,v}\widehat B_w.
\tag{10}
\]

The old product correction for two local charged operators is absent here. Both \(B_w\) and \(\widehat B_w\) are homotopies on the same original-index complex; their difference gives the exact homotopy for the difference of returns. This does not make either map integral.

The complete descendant trace correction is explicit. Put \(P_i(p)=\ker L_1\cap M_i[p]\), \(S_p=A|_{P_1(p)}\), and \(\psi_p=\Pi_{1,p}B|_{P_5(p)}\). If \(p+k=E\), retain the original descendant Gram factor \(k!(2p)_k\). The exact diagonal multiplier is

\[
f_{p,d}(k)={}_3F_2\!\left(\begin{matrix}-k,d,1-d\\2p,1\end{matrix};1\right)
=\sum_{j=0}^k\binom kj
\frac{(d)_j(d-1)_{\underline j}}{j!(2p)_j}.
\tag{10a}
\]

With \(\tau_p=\operatorname{Tr}_{P_1(p)}(\psi_pS_p)=\operatorname{Tr}_{P_5(p)}(S_p\psi_p)\), the original-minus-completed trace at either endpoint is

\[
\sum_{p+k=E}(f_{p,d}(k)-1)\tau_p.
\tag{10b}
\]

Thus the complete two-endpoint correction cancels exactly, including after the original cubic coefficient cap below. Individual terms have real scalar costs: for \(k\ge1\), \(v_3(f_{p,d}(k)-1)=-k-v_3(k!)\). These are not valuations of the actual \(\tau_p\) or their capped sum. The full off-diagonal shifted-mode matrix is retained in the linked calculation before taking its trace.

Higher Virasoro data are also retained. For every integer \(m\), the actual local mode has \([L_m,B_w]=m(d-1)w_{d-1+m}\). The two-field map has the original Ward defect obtained by inserting

\[
(d-1)\left[(m+1)(z_1^m+z_2^m)
-2\frac{z_1^{m+1}-z_2^{m+1}}{z_1-z_2}\right]
\]

into its complete density. On the full graded two-term carrier, these defects satisfy the exact operator identity

\[
[L_m,dH+Hd]=[L_m,d]H+H[L_m,d]
d[L_m,H]+[L_m,H]d.
\tag{10c}
\]

In particular, Möbius completion and its trace cancellation do not declare the \(m=2\) contact or neutral primary returns zero. Equation (10c) is the full remaining Ward data for the actual homotopy, with every mode and endpoint present.

## A canonical cubic coefficient cap

There is an actual cubic parameter contraction that uses no inverse cubic form. Let \(U=M_8[d]\), \(V=M_4[d]\), and let

\[
\tau_+:V^{\otimes3}\longrightarrow K
\]

be the original vacuum three-point coupling of the three \(M_4\) fields, with its original branches and fusion normalization. Transport \(\tau_+\) through the three original \(U\)-\(V\) coevaluations to obtain

\[
c_+\in U^{\otimes3}.
\tag{11}
\]

The resulting actual cubic returns are

\[
R_1^{\mathrm{cub}}=\sum c_{ijk}B_{u_k}A_{u_i,u_j},\qquad
R_5^{\mathrm{cub}}=\sum c_{ijk}A_{u_i,u_j}B_{u_k}.
\tag{12}
\]

The coefficients \(c_{ijk}\) retain all three original inverse Gram factors. No nondegeneracy or unit norm of \(\tau_+\) is assumed.

Its exchange symmetry is determined by an actual dressed coefficient. Dress three \(M_4[d]\) fields by \(e^{h/3}\) and cap their total charge with the original lattice state \(e^{-h}\). Their primary vacuum coefficient is proportional to

\[
\varepsilon_+\tau_+(v_1,v_2,v_3)
\prod_{i<j}(z_i-z_j)^{4/3-d}
=\varepsilon_+\tau_+(v_1,v_2,v_3)
\prod_{i<j}(z_i-z_j)^{2-\Delta}.
\tag{13}
\]

Ordinary locality of these dressed VOA fields proves that every transposition acts on \(\tau_+\) by \((-1)^\Delta\). Therefore

\[
\boxed{\Delta\text{ odd}\quad\Longrightarrow\quad
R_1^{\mathrm{cub}}=R_5^{\mathrm{cub}}=0.}
\tag{14}
\]

This uses the already proved symmetry of \(A_{u,v}\) in its first two inputs. For even \(\Delta\), the cubic tensor is symmetric and (12) may be nonzero. The argument does not replace the charged braiding by a trivial one; (13) keeps the lattice factor that makes ordinary locality applicable.

For even \(\Delta\), the same construction has a polynomial family with the original rank difference. Put \(u(x)=\sum_i x_iu_i\), \(A(x)=A_{u(x),u(x)}\), and \(B(x)=B_{u(x)}\). Over \(K[x]\),

\[
[H_1\otimes K[x]\xrightarrow{A(x)}H_5\otimes K[x]]
\]

has the same Euler rank as (1), and (8) holds coefficientwise with homotopy \(B(x)\). The invariant tensor \(c_+\) defines a coefficient functional on the ordinary cubic polynomial quotient, by pairing with ordered tensors before taking the quotient. No averaging by \(3!\) is used. Applied to the cubic return in (8), it gives precisely (12). This coefficient functional is not a ring homomorphism, so it does not by itself specialize the entire family to a single integral complex; its actual trace identity is nevertheless well-defined and retains the original cap.

## The geometric asymmetric residue

Set \(\rho=s/z\) in the three-field composition. After selecting the common scale, the exact commutant density is

\[
\rho^{2d-1}(t-1)^{2d-2}
F_C(\rho t,\rho,1)\,d\rho\,dt.
\tag{15}
\]

This is different from the translation-invariant Möbius three-field density whose compact periods vanish. In ordinary dressed variables, using the exact lattice factor and (6), (15) becomes

\[
\boxed{
\varepsilon^{-1}\rho^{2\Delta-3}t(t-1)^{2\Delta-4}
\bigl((1-\rho)(1-t\rho)\bigr)^{-4/3}
F_V(\rho t,\rho,1)\,\omega_t\,d\rho,
\quad\omega_t=\frac{dt}{a^2},\quad a^3=t(t-1).
}
\tag{16}
\]

The original asymmetric return is the \(\rho=0\) residue followed by the fixed coefficient evaluator \(I_t\). The power \(2\Delta-3\) is integral, and \(\rho=0\) is unramified. The other two finite \(\rho\)-branch points are \(1\) and \(1/t\), each with monodromy \(\zeta_3^2\); infinity has the same monodromy. The actual two-dimensional source therefore contains an additional equianharmonic fiber, rather than the genus-zero collision source of the vanishing compact triple operation.

Entrywise this marked evaluation is the actual operator \(B_wA_{u,v}\). After the cubic coefficient cap and original outer trace, it is the return trace in (9), not already the dimension difference in (1). The comparison with a common scalar identity is still required to obtain an index statement.

Introduce its actual algebraic cover

\[
a^3=t(t-1),\qquad b^3=(1-\rho)(1-t\rho).
\tag{17}
\]

On the open set away from the original collision boundary, the explicit coordinate change

\[
\boxed{x=\frac{t(\rho-1)}{1-t},\qquad
y=\frac{ab}{t-1}}
\tag{18}
\]

gives \(y^3=x(x-1)\). Thus after the original elliptic base change, this surface is an open subset of the product of two copies of the same equianharmonic curve. The three lifts of the marked residue \(\rho=0\) are the actual graphs

\[
\boxed{\sigma_j(t,a)=\left(\frac{t}{t-1},\frac{\zeta_3^j a}{t-1}\right),
\qquad j=0,1,2.}
\tag{19}
\]

Their intersections lie over the original boundary values \(t=0,1,\infty\), so those boundary terms are retained in any global comparison. No integral extension over the bad fiber has been inferred from this characteristic-zero coordinate identity.

The original deck characters of (16) are \(\zeta_3\) for \(a\) and \(\zeta_3^2\) for \(b\). Under (18), they become \((\zeta_3^2,\zeta_3^2)\) for the two independent product-curve deck actions. The corresponding \(H^3\) of the compact product is zero: each summand of \(H^3(E\times E)\) has trivial character in one factor. In contrast, the three-graph first cohomology has an allowed one-dimensional component in this character, restricting to the \(\zeta_3\)-eigenspace on the diagonal parameter. Thus the asymmetric graph residue is not forced to vanish by the compact-product Gysin target. The exact puncture and boundary extension, and its actual VOA numerator, remain to be compared.

## Integral graph intersection and residue

Use the fixed good reduction from [the equianharmonic normalization](equianharmonic-differential.md). Write \(s_0^3=2\), \(\gamma^4=-3\), \(\beta=\gamma^2\), \(u_0=\gamma/s_0\), and \(\alpha_0=-s_0^{-2}\). Thus

\[
\beta^2=-3,\quad a=\alpha_0+u_0^2X,\quad
t-\frac12=u_0^3Y,\quad
Y^2=X^3+\beta X^2-X,
\quad \omega_t=\frac3{u_0}\omega_{\mathrm{good}}.
\tag{20}
\]

The original deck map has the exact integral expression

\[
\alpha(X,Y)=(\zeta_3X+r_1,Y),\qquad
r_j=\frac{1-\zeta_3^j}{\beta}.
\tag{21}
\]

Both \(r_1,r_2\) and their difference are units. On the good special fiber this is the nontrivial automorphism \((X,Y)\mapsto(X+1,Y)\). Consequently the three graphs are distinct away from their fixed-point intersection; they do not become one graph everywhere after reduction. The involution \(\sigma_0\) in (19) is translation by the original branch section \((t,a)=(1,0)\), followed by negation. It extends over the good elliptic scheme and changes the invariant differential by the fixed unit \(-1\). Transporting the full form by it turns the graph set into \(\Gamma_1,\Gamma_\alpha,\Gamma_{\alpha^2}\).

At the good origin use the actual formal parameter \(T=-X/Y\), and put \(q(T)=-1/Y\). Its exact equation is

\[
q=T^3+\beta T^2q-Tq^2.
\]

Then

\[
\alpha^j(T)=\zeta_3^jT+r_jq(T),\quad
F(T)=\beta T-q(T),\quad
\alpha^i(T)-\alpha^j(T)=\frac{\zeta_3^i-\zeta_3^j}{\beta}F(T).
\tag{22}
\]

All displayed difference coefficients are units. Moreover

\[
F(T)\bigl(1+\beta T^2-TF(T)\bigr)=T(\beta-T^2).
\tag{23}
\]

Thus the three fixed sections form the actual finite flat scheme
\(R[T]/(T^3-\beta T)\), with coordinates \(0,\gamma,-\gamma\); they coalesce at the good origin in characteristic three.

Put \(B_0=R[[T]]\), \(a_j(T)=\alpha^j(T)\), and
\(P(S)=\prod_j(S-a_j(T))\). The actual local union of graph divisors has normalization

\[
B_0[S]/P(S)\hookrightarrow B_0^{\oplus3}.
\]

Translating \(S\) by \(T\), equation (22) makes its evaluation matrix a unit Vandermonde matrix times \(\operatorname{diag}(1,F,F^2)\). Hence

\[
\boxed{\operatorname{coker}\cong B_0/(F)\oplus B_0/(F^2),
\qquad\text{conductor}=F^2B_0^{\oplus3}.}
\tag{24}
\]

This is a function-theoretic intersection conductor. It is not a scalar factor three. The normalization of the fixed scheme itself has elementary factors \(1,\gamma,\gamma^2\), conductor \(\beta R^3\), trace ideal \(\beta R\), and codifferent \(\beta^{-1}\) times a unit. Its combination with the original Hodge factor is exactly

\[
\frac3{u_0\beta}=-s_0\gamma,
\qquad v_3\left(\frac3{u_0\beta}\right)=\frac14.
\tag{25}
\]

Equation (25) is a coordinate and dualizing comparison, not the valuation of a capped VOA scalar.

The original residue map is explicit on this intersection lattice. Using the original iterated residue orientation, an integral local numerator \(H\) gives

\[
\operatorname{Res}_{j}\frac{H(T,S)\,dT\,dS}{P(S)}
=\frac{H(T,a_j(T))}{P'(a_j(T))}\,dT,
\qquad P'(a_j(T))\in F(T)^2B_0^\times.
\tag{26}
\]

In particular, every integral residue tuple \((r_j)\) has an integral numerator
\(H=\sum_jr_j\prod_{k\ne j}(S-a_k)\). Collision of the graphs does not force each integral residue to be three-divisible.

The full higher pole remains finite and explicit. For pole order \(m\),

\[
\boxed{\operatorname{Res}_{j}\frac{H(T,S)\,dT\,dS}{P(S)^m}
=[z^{m-1}]\frac{H(T,a_j+z)}
{\prod_{k\ne j}(z+a_j-a_k)^m}\,dT.}
\tag{27}
\]

This is a Hasse coefficient, not a replacement by the simple-pole term. For integral \(H\), it lies in \(F^{-(3m-1)}B_0\,dT\); extra cancellation depends on the actual numerator. In the original selected commutant channel, the \(\rho\)-pole order is at most \(E-h(M_5)+1\le n\). Thus (27) gives a bounded carrier retaining every lower-grade OPE return. Transport of its actual VOA numerator, including its original cap conductor and the full coordinate (20), is still required before assigning any scalar valuation.

The original normal coordinate has not been replaced by a unit multiple of \(P\). In the standard graph coordinates,

\[
\rho=\frac{x'-t}{t(x'-1)}
=-\frac{u_0^3(q(S)-q(T))}
{(q(T)/2-u_0^3)(q(S)/2+u_0^3)}.
\tag{27a}
\]

Its nonunit scale and both original boundary factors therefore remain in every higher-pole transport. The residue comparison below is obtained from the full differential and numerator, rather than by discarding these factors.

## An integral lift of the original graph mark

The [explicit graph-character construction](asymmetric-graph-character.md) goes beyond the conductor calculation. On the good curve put \(W=\beta X-1\). Then

\[
\alpha(W)=\zeta_3W,\qquad
\frac{d}{dX}(X^3+\beta X^2-X)=-W^2.
\]

On the product, the actual two-form

\[
\Omega=-\frac{W_1W_2}{Y_2-Y_1}
\omega_{\mathrm{good},1}\,\omega_{\mathrm{good},2}
\tag{28}
\]

is an integral global section of \(\omega_{E\times E/R}(D)\), where \(D\) is the union of the three graphs. It has the required character \((\zeta_3^2,\zeta_3^2)\), and its graph residues are \(\zeta_3^{2j}\omega_{\mathrm{good},1}\). At the common origin its numerator is \(-F(T)F(S)\), with denominator \(q(S)-q(T)\); equation (22) gives \(F(a_j(T))=\zeta_3^jF(T)\). Hence it meets the exact conductor \(F^2\) in (24), and its residues extend integrally through the collision. No averaging by three is used.

Retaining the original Hodge scale, \((3/u_0)\Omega\) has residues \(\zeta_3^{2j}\omega_t\). In the original cover coordinates it is exactly

\[
\frac{dt\,dx'}{a\,a'(x'-t)},
\]

and in the original asymmetric variables it simplifies to

\[
\boxed{\eta_* =\omega_t\,\frac{d\rho}{\rho b}
=\bigl(\rho^{-1}-(1+t)+t\rho\bigr)b^{-4}\omega_t\,d\rho.}
\tag{29}
\]

The numerator on the right is integral in the original coefficient ring. For every original integral rational coefficient \(f(t)\), the map

\[
\Sigma(f)=f(t)\eta_*
\tag{30}
\]

is an explicit integral coefficient-level lift of the graph residue tuple
\(\zeta_3^{2j}f(t)\omega_t\). In particular,

\[
I_t\operatorname{Res}_{\rho=0}\Sigma(1)=1.
\tag{31}
\]

Thus the fixed original geometric coefficient lattice admits a unit marked return coefficient integrally. A factor three cannot be obtained merely from graph collision, the phase, or the existence of an integral residue lift. This is a statement about the actual coefficient geometry; it neither identifies this coefficient with the original dimension index nor claims that the numerator in (29) is realized by a holomorphic VOA with a violating selected index.

Higher poles still have genuine arithmetic. For example, the complete coefficient of \(\rho^2\) in \(b^{-4}\) is \((14t^2+16t+14)/9\). Its image against arbitrary original integral multipliers under \(I_t\) is \(3^{-1}R\), with value \(46/15\) for multiplier one. This is the entire scalar coefficient in this marked mixed factor, not a valuation of an actual VOA or cubic-cap scalar. Its full physical multiplier and all terms in (27) remain.

## The exact ambient correction

The residue lift (30) does not descend through the original elliptic evaluator by dropping its exact forms. Put

\[
\mathscr Lg=3t(t-1)g'+(2t-1)g,\qquad
\theta=\frac{d\rho}{\rho b}.
\]

The original identities \(d(3ga)=(\mathscr Lg)\omega_t\) and
\(d\theta=(1-\rho)dt\,d\rho/(3b^4)\) give

\[
\boxed{\Sigma(\mathscr Lg)
=d(3ga\theta)-\mathcal J_g,\qquad
\mathcal J_g=g\,t(t-1)(1-\rho)b^{-4}\omega_t\,d\rho.}
\tag{32}
\]

The complete counterterm \(\mathcal J_g\) is integral in the original coefficient frame and has zero marked \(\rho=0\) residue. In the product coordinates it is the particularly simple ambient form

\[
\boxed{\mathcal J_g=g(t)\eta_-(t)\,\eta_-(x'),\qquad
\eta_-=\frac{dt}{a}.}
\tag{33}
\]

The opposite deck eigenspace has its own integral evaluator \(J\), fixed by \(J(1)=1\) and

\[
\mathscr L_-g=3t(t-1)g'+2(2t-1)g,
\qquad J(t^{m+1})=\frac{3m+2}{3m+4}J(t^m).
\tag{34}
\]

The same partial-fraction reduction as for \(I\) uses only three-units; it gives \(\mathcal A/\mathscr L_-\mathcal A\cong R\). In particular \([\eta_-]\ne0\). The original normalization is measurable: with the standard residue convention for the de Rham pairing,

\[
\langle\omega_t,\eta_-\rangle=9.
\tag{35}
\]

Indeed, \(\omega_t=(3/u_0)\omega_{\mathrm{good}}\) and
\(\eta_-=(3\alpha_0/u_0)\omega_{\mathrm{good}}+3u_0X\omega_{\mathrm{good}}\), while
\(\operatorname{Res}_O((\int\omega_{\mathrm{good}})X\omega_{\mathrm{good}})=1\).

Taking \(g=1\) in (32) gives the nonzero ambient class

\[
[\Sigma(2t-1)]=-[\eta_-\otimes\eta_-].
\tag{36}
\]

Consequently even an original elliptic coefficient with \(I=0\) can retain this specific ambient return after the graph lift. The vanishing compact Möbius triple period does not remove it, because its density and local system are different.

More generally, the exact ambient coefficient is \([\mathcal J_g]=J(g)[\eta_-\otimes\eta_-]\). The form (33), rather than only this cohomology coefficient, remains in an integral Ward comparison.

Its good-frame divisibility is explicit and compatible with its nonzero characteristic-zero class:

\[
\eta_-=-u_0\beta W\omega_{\mathrm{good}},\qquad
\mathcal J_g=-3u_0^2gW_1W_2\omega_1\omega_2,
\]

\[
3ga\theta
=3\alpha_0g\,
\frac{W_1W_2(W_1\omega_2-W_2\omega_1)}{Y_2-Y_1}.
\tag{36a}
\]

For an integral marked coefficient \(g\), both terms in (32) are thus three times integral meromorphic forms in the stated good carrier, with their boundary poles retained. This does not make their quotient by the original Hodge frame or their original-character projection integral.

For the full actual cubic coefficient form, let \(r_0(t)\omega_t\) be its marked residue, with all original Gram and OPE contributions included. Equation (30) separates it as
\(\eta_{\mathrm{actual}}=\Sigma(r_0)+\eta_0\), where \(\eta_0\) has zero marked residue. When the relevant original coefficient conductor has been retained, write the integral evaluator decomposition \(r_0=I(r_0)+\mathscr Lg\). Equations (32)–(33) then retain the actual comparison

\[
[\eta_{\mathrm{actual}}]
=I(r_0)[\eta_*]+[\eta_0]-[\mathcal J_g].
\tag{37}
\]

No zero-residue term in (37) is discarded. The further integral comparison between this full physical source and the original-index homotopy (8) is precisely where the selected scalar remains.

## A good-frame homotopy and its strict-character conductor

There is a further bounded positive result in the good meromorphic carrier. It must be distinguished from the original marked current lattice. Put

\[
\lambda=\frac3{u_0},\quad G=Y_2-Y_1,\quad
P=X_1+X_2-\beta X_1X_2=\frac{1-W_1W_2}{\beta},
\]

and allow the actual graph divisor and the displayed original boundary poles in the meromorphic form module. Define

\[
\boxed{\mathcal H_*=-\lambda Y_1\,d\log G,\qquad
\mathcal K=\frac\beta{u_0}P\,\Omega.}
\tag{38}
\]

Both forms are integral in this good-frame carrier: \(\lambda\in R\), \(\beta/u_0\in R\), and every coordinate and denominator is explicitly retained. Since \(dY_i=-W_i^2\omega_i\), the complete identity is

\[
\boxed{\eta_*=d\mathcal H_*+3\mathcal K.}
\tag{39}
\]

Thus the marked geometric lift is nullhomotopic modulo three in this specified meromorphic carrier. In the original standard product coordinates its primitive is exactly

\[
\mathcal H_*=\frac{t-1/2}{\alpha_0^2}\,d\log(x'-t).
\tag{40}
\]

No period normalization is used in (39)–(40). The pole of (Y_1), and the full graph logarithmic pole, remain; inclusion of this primitive in an original finite VOA current carrier is not supplied by the calculation.

The phase statement must be made over the full ramified base. The primitive \(\mathcal H_*\) is invariant under each product deck action, whereas \(\eta_*\) has character \(\chi=(\zeta_3^2,\zeta_3^2)\). Nevertheless its phase defect in the good carrier is divisible by three:

\[
(1-\zeta_3^2)\mathcal H_*
=-3\frac{1-\zeta_3^2}{u_0}Y_1\,d\log G,
\qquad v_3\left(\frac{1-\zeta_3^2}{u_0}\right)=\frac14.
\tag{41}
\]

Consequently (39) really is equivariant modulo three there. This does not replace the phase by one on the entire source; (41) proves its annihilation on this specifically scaled primitive.

The exact cost of returning to the strict original character is also visible. Decompose the actual integral correction as

\[
\boxed{\mathcal K
=\frac1{u_0}\Omega-\frac1{u_0}W_1W_2\Omega.}
\tag{42}
\]

The first summand has character \(\chi\), and the second is invariant. Their difference is integral because \(1-W_1W_2=\beta P\), but each summand separately has denominator \(u_0\). In particular the fraction-field character projector gives

\[
\boxed{\Pi_\chi\mathcal K=\frac1{u_0}\Omega=\frac{\eta_*}{3}.}
\tag{43}
\]

The form \(\Omega\) is primitive in the good meromorphic form lattice: its reduction is the nonzero rational two-form \(-\omega_1\omega_2/(Y_2-Y_1)\). Hence (43) has the exact form-level conductor \(u_0^{-1}\), of valuation \(-1/4\). It is not an integral correction in that strict character lattice. This is a conductor of the displayed construction, not a proof that no different physical correction can exist.

The original elliptic Ward source remains \(\mathcal A\xrightarrow{\mathscr L}\mathcal A\xrightarrow I R\), with its specified \(\omega_t\) mark and actual primitive \(3ga\). Its unit class cannot be erased by (39) without comparing that source to the larger good meromorphic carrier. Equations (32) and (42) exhibit the ambient correction and character cost in that comparison. In particular the original normalized evaluator does not turn the good-frame statement “three times an integral form” into “three times an original integral coefficient.”

For completeness, at the scalar **form-module** level the image of \(c\mapsto\lambda c\Omega\bmod3\) is \(R/u_0R\), because \(\lambda\) has valuation \(3/4\) and \(\Omega\) is primitive. This is not asserted to be its de Rham or current homology: (39) already supplies a primitive in the enlarged meromorphic complex. An original integer mark would be detected by this scalar module, but the current graph coefficient is the asymmetric return coefficient; its identification with the selected dimension-index defect remains a separate physical map.

## Retained question

The homotopy (8) now preserves the original selected index, and its coefficient cap (12) retains the physical cubic fusion and Gram normalization. A proof would still need an integral three-unit scalar \(\lambda\) such that the complete returns satisfy

\[
\lambda(\dim H_1-\dim H_5)
=\operatorname{Tr}_{H_1}(\lambda1-R_1^{\mathrm{cub}})
-\operatorname{Tr}_{H_5}(\lambda1-R_5^{\mathrm{cub}}),
\]

with the full right side zero modulo three. This displayed identity is exact by (9); its required arithmetic vanishing is not established. Neutral primary returns have not been removed. The fixed elliptic Hodge scale, the true grade return (7), and the integral cap conductor remain. The separate inverse quantum trace still obeys

\[
\Phi_b(\tau,z+\tau)=\zeta_3^{-b}q^{-R_0}y^{-2R_0}\Phi_b(\tau,z).
\]

The graph construction retains that charge information and does not supply an inner inverse. No integral nullhomotopy of the full physical scalar defect, universal divisibility theorem, or eligible counterexample is claimed.

The fourteenth-batch checkpoint is therefore the following exact comparison problem. Start with the full cubic coefficient cap (12) and the original-index complex (8), retain every lower-mode term in (10a)–(10c) and every graph-pole term in (27), and map that actual marked VOA source to the good meromorphic homotopy (39). Such a map must preserve the original outer cap and evaluator while accounting for the explicit ambient term (33) and strict-character conductor (43). No such map is constructed here. The scalar residue section, good-frame nullhomotopy, or rational vanishing of an unrelated compact three-field period cannot substitute for it.
