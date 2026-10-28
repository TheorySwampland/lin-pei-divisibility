# Four-insertion OPE source at the dyadic collision

There is an integral finite source for the four actual state insertions, their Hasse collision residues, and their collective evaluation on \(x^4-1\). It is constructed before pulling back diagonal poles to the nonreduced root divisor. Rational coefficient lifts and their regular Čech terms must remain until all collisions have been taken.

The resulting collective residue is integral on the diagonally regularized four-field tensor. Undoing that regularization is a different operation and is generally nonintegral: the universal four-stress vacuum correlator at \((1,i,-1,-i)\) equals \(9n(33n+4)/16\) at central charge \(24n\). This has exact denominator sixteen when \(n\) is odd.

The construction also retains the original dual endpoints of \(h_n^{\otimes4}\). Its open OPE evaluation is defined, but a scalar fusion of those four dual endpoints is not supplied. A separately defined cyclic endpoint contraction has value \(D\); moving its endpoint operators through the four fields produces explicit nonzero contact terms, so it cannot be identified with an adjacent four-field correlator by omission of those terms.

These are author derivations awaiting independent review. The unit entry was reread in full for this batch. The [integral seed](conformal-dvr-seed.md), [sphere primitive](holomorphic-vacuum-nullhomotopy.md), and [Hasse current construction](integral-hasse-residue.md) are adopted with their stated scope. No universal divisibility is asserted.

## Finite coefficient lift

Let \(R\) be the characteristic-zero DVR above two, let \(S\) be the integral conformal seed, and retain its original restricted dual \(S^\vee\simeq S^\#\). Put

\[
f(x)=x^4-1.
\]

For integers \(C,B\ge0\) and \(M\ge1\), use the finite free module of literal rational functions

\[
\mathcal L_{C,B,M}
=x^{-C}f(x)^{-M}R[x]_{\le B}\subset K(x).
\tag{1}
\]

This is a module of specified lifts, not a quotient modulo regular functions. For a finite Tate parameter cutoff, set

\[
R_N=R[q]/(q^{N+1}),\qquad
\mathcal L^{(N)}_{C,B,M}=R_N\otimes_R\mathcal L_{C,B,M}.
\tag{2}
\]

The collective kernels in the parent construction, truncated through \(q^N\), can use \(C=N\) initially. Terms supported at \(x=0\) are retained as actual rational functions; they are not discarded in advance as regular terms at the root divisor.

The pole growth under every Hasse derivative has an explicit integral formula. Define

\[
D_M^{[r]}p
=f^{M+r}\partial_x^{[r]}(p/f^M).
\tag{3}
\]

Expanding

\[
f(x+t)^{-M}
=\sum_{k\ge0}(-1)^k\binom{M+k-1}{k}
 f(x)^{-M-k}(f(x+t)-f(x))^k
\]

shows

\[
D_M^{[r]}p\in R[x],\qquad
\deg D_M^{[r]}p\le B+3r.
\tag{4}
\]

There is no factorial denominator. More generally,

\[
\boxed{
 x^{C+r}f^{M+r}\partial_x^{[r]}(x^{-C}p/f^M)
 =\sum_{a=0}^r\binom{-C}{a}x^{r-a}f^aD_M^{[r-a]}p.
}
\tag{5}
\]

Every numerator on the right has degree at most \(B+4r\). Thus

\[
\partial_x^{[r]}\mathcal L_{C,B,M}
\subseteq\mathcal L_{C+r,B+4r,M+r}.
\tag{6}
\]

The same maps exist coefficientwise over \(R_N\).

## Actual collision residue and descendant bound

Let \(u\in S_h\), \(v\in S_k\), and let \(F,G\) be literal coefficient lifts as in (1). The collision of the two current insertions is the actual residue

\[
\begin{aligned}
\operatorname{Col}(F u,G v)
&=\operatorname{Res}_{t=0}F(x+t)G(x)Y(u,t)v\,dt\\
&=\boxed{\sum_{r=0}^{h+k-1}
(\partial_x^{[r]}F)G\,(u_rv).}
\end{aligned}
\tag{7}
\]

Truncation follows from \(u_rv\in S_{h+k-r-1}\). Thus (7) is an integral finite OPE operation, including every actual singular product. This is the scalar-coefficient realization of the Hasse current bracket; all translation relations are retained as in [integral-hasse-residue.md](integral-hasse-residue.md).

If a specified diagonal test principal part contributes \(t^{-a}\), \(a\ge0\), the complete formula is instead

\[
\boxed{
\operatorname{Col}^{(a)}(F u,G v)
=\sum_{r=0}^{h+k+a-1}
(\partial_x^{[r]}F)G\,(u_{r-a}v).
}
\tag{8}
\]

The negative modes in (8) must remain. They are actual regular OPE terms and descendants, not disposable corrections to the singular part.

Set \(L=h+k+a-1\). If the two inputs have parameters \((C_i,B_i,M_i)\), then (5)–(8), after multiplication to a common denominator, land in

\[
\boxed{
S_{\le L}\otimes_R
\mathcal L_{C_1+C_2+L,\ B_1+B_2+5L,\ M_1+M_2+L}.
}
\tag{9}
\]

Indeed the term indexed by \(r\) has denominator \(x^{C_1+C_2+r}f^{M_1+M_2+r}\) and numerator degree at most \(B_1+B_2+4r\); bringing it to the denominator in (9) raises that degree by at most \(5(L-r)\).

For four inputs of weights at most \(H\), initial coefficient bounds \((C,B,M)\), and ordinary collision faces \(a=0\), all three successive collision stages fit inside the explicit uniform bounds

\[
\boxed{
\begin{gathered}
\text{state weight}\le4H-3,\\
C_{\rm out}\le4C+9H-6,\qquad
M_{\rm out}\le4M+9H-6,\\
B_{\rm out}\le4B+45H-30.
\end{gathered}}
\tag{10}
\]

An unbalanced fusion tree has successive maxima \(2H-1,3H-2,4H-3\); their sum is \(9H-6\). Balanced trees obey the same bound. For extra diagonal principal parts, use the exact recursive bound (9) with the retained pole order at each step, rather than silently reusing (10).

The signed sum of these pair-collision maps is the collision part of the chiral differential on the finite inputs. Its triple-collision compatibility is the actual residue/Borcherds identity before any reduction of the coefficient lifts. No division by two or three is needed. Endpoint action terms and regular Čech terms remain part of the full differential; (7) alone is not being identified with a quotient complex from which they have been removed.

## Why the lift cannot be reduced before collision

The principal-part module

\[
P_M=f^{-M}R[x,x^{-1}]/R[x,x^{-1}]
\]

is appropriate for the final residue pairing, but not for replacing the lift in (7) before the collision. A regular representative in one factor can have a nonzero collision with a polar representative in the other factor.

For example, take \(F=1\), \(G=f^{-1}\), and \(u=v=\omega\). The class of \(F\) is zero in \(P_1\), whereas (7) gives

\[
\operatorname{Col}(\omega,f^{-1}\omega)
=f^{-1}T\omega.
\tag{11}
\]

The coefficient and state in (11) are retained in the source. Its eventual treatment uses the full translation and Čech differential, not an assertion that each collision term is independent of an arbitrary principal-part representative.

There is also a useful fully polar stress example. With \(F=G=f^{-1}\), the actual Virasoro OPE gives

\[
\begin{aligned}
\operatorname{Col}(f^{-1}\omega,f^{-1}\omega)
={}&f^{-2}T\omega-8x^3f^{-3}\omega\\
&+12n\left(-4xf^{-3}+48x^5f^{-4}-64x^9f^{-5}\right)\mathbf1.
\end{aligned}
\tag{12}
\]

Here \(\omega_0\omega=T\omega\), \(\omega_1\omega=2\omega\), \(\omega_2\omega=0\), and \(\omega_3\omega=12n\mathbf1\). Formula (12) lies inside the predicted collective pole bound five. Its square relation can be checked with literal integral boundaries: the first two terms cancel using \((T\omega)F^2\equiv-\omega\,\partial(F^2)\), and its central term is

\[
12nF\,\partial^{[3]}F
=\partial\left(4nF\,\partial^{[2]}F-n(\partial F)^2\right),
\qquad F=f^{-1}.
\]

Thus the complete expression vanishes in the full Hasse current quotient. Dropping its derivative or central terms before applying that quotient would change the source.

## Diagonal regularization of the four-field product

Now take four actual inputs \(u_j\in S_n\). Pairwise locality has the uniform exponent \(2n\), since \((u_i)_ru_j=0\) for \(r\ge2n\). Put

\[
\Delta(\boldsymbol x)=\prod_{1\le i<j\le4}(x_i-x_j),
\qquad
\mathcal R(\boldsymbol x)
=\Delta(\boldsymbol x)^{2n}
Y(u_1,x_1)Y(u_2,x_2)Y(u_3,x_3)Y(u_4,x_4)\mathbf1.
\tag{13}
\]

Locality and creation give

\[
\mathcal R(\boldsymbol x)\in S[[x_1,x_2,x_3,x_4]].
\tag{14}
\]

One direct proof multiplies by all six locality factors and moves any selected field to the right; creation then removes negative powers of its variable. Every coefficient is an integral finite sum of actual mode products.

After projection to \(S_{\le W}\), this is a polynomial. The coefficient in output weight \(w\) has total polynomial degree

\[
w-4n+12n=w+8n.
\tag{15}
\]

Thus output cutoff \(W\) gives the exact total degree bound \(W+8n\). For a finite state set of weights at most \(H\), use locality exponent \(2H\) and the conservative bound \(W+12H\). These bounds make the ensuing specialization and residue literal finite maps.

The intermediate state cutoff can also be fixed in advance. For a monomial of the regularized numerator, write its exponent vector as \(\boldsymbol k\), and a monomial exponent vector of \(\Delta^{2n}\) as \(\boldsymbol e\). Then \(0\le e_j\le6n\), and the corresponding mode in the original product is \((u_j)_{e_j-k_j-1}\). Consequently, with \(L=W+8n\), only modes in the range

\[
-L-1\le m\le6n-1
\]

are required. Every intermediate suffix product has grade at most \(4n+L=W+12n\): the sum of its positive coordinate exponents is at most \(\lvert\boldsymbol k\rvert\le L\). Thus grades through \(W+12n\), together with the finite mode range displayed, suffice for the entire regularized output through \(W\). Truncating all intermediate states already at \(W\) would not be justified.

The Hasse coefficients at the common point \(x_j=1\) are integral. When they are expressed as descendants, the full product rule must be used:

\[
\partial_{\boldsymbol x}^{[\boldsymbol r]}
\bigl(\Delta^{2n}\,Y(u_1,x_1)\cdots Y(u_4,x_4)\mathbf1\bigr).
\tag{16}
\]

Derivatives acting on a field produce \(Y(T^{[r]}u_j,x_j)\). Derivatives acting on the pole-clearing factor also remain. Thus (16) gives actual divided descendants without assuming that the derivative of the regularized product is just the product of descendant fields multiplied by the unchanged regularizer.

The collision differential on the regularized numerator has an equally explicit interpretation. Fix a pair \(i,j\), put \(t=x_i-x_j\), \(N_0=2n\), and factor

\[
\Delta^{N_0}=t^{N_0}G_{ij}.
\]

Before pulling back to the root divisor, work on the configuration chart where the other diagonal equations in \(G_{ij}\) are invertible. For an actual scalar test lift \(F\), the original collision residue is the finite Hasse coefficient

\[
\boxed{
\operatorname{Res}_{t=0}
\frac{F\mathcal R}{t^{N_0}G_{ij}}\,dt
=[t^{N_0-1}]\frac{F\mathcal R}{G_{ij}}.
}
\]

All derivatives of \(F\), \(\mathcal R\), and \(G_{ij}^{-1}\) occur in this coefficient. VOA associativity rewrites it as the three-field product with the finite fused-state sum (7), including the coefficient derivatives displayed there. One then uses the locality bound for those three fused fields to form their regularized numerator. Repeating this procedure along any of the finitely many fusion trees on four leaves gives the collision maps with bounds (9)–(10). At no stage is \(G_{ij}^{-1}\) evaluated after setting its diagonal factors to nonunits on \(D_4^4\).

This explains how the regularized finite source and the collision differential fit together: each collision stratum has its own regularizer, and the transition is the full Hasse coefficient followed by the actual OPE rewrite. Taking the residue of \(\mathcal R\) alone would give zero and would omit the original collision. Dividing its specialization by the vanished diagonal factors would be undefined. The finite fusion-tree source avoids both operations.

## Finite-flat collective evaluation

For \(M\ge1\), use

\[
\Lambda_M=R[x,x^{-1}]/(f^M).
\]

It is finite free of rank \(4M\), and its collective residue is

\[
\lambda_M(\bar p)
=\operatorname{Res}_{f=0}\frac{p(x)}{f(x)^M}\,dx.
\tag{17}
\]

After reduction to the unique polynomial representative of degree below \(4M\), this is its coefficient of \(x^{4M-1}\). Negative powers are reduced integrally, since

\[
x^{-1}\equiv x^3\sum_{j=0}^{M-1}(-f)^j\pmod{f^M}.
\tag{18}
\]

The resulting pairing between \(\Lambda_M\) and \(P_M\) is perfect. With \(dx/x\) instead, first multiply the numerator by the integral unit class \(x^{-1}\).

The fourfold tensor product of (17) therefore evaluates every finite projected numerator from (13) integrally:

\[
\boxed{
(\lambda_{M_1}\otimes\cdots\otimes\lambda_{M_4})
\bigl(\mathcal R_{\le W}\bmod(f(x_1)^{M_1},\ldots,f(x_4)^{M_4})\bigr)
\in S_{\le W}.
}
\tag{19}
\]

The same statement holds with all original dual endpoints left as spectator tensor factors and with coefficients in \(R_N\). Every collision output from (7)–(10) can likewise be evaluated after its final pole bound has been fixed. Reduction modulo \(f^M\) occurs at this last evaluation, not before the collision map.

Writing \(x=1+t\) gives

\[
f(1+t)=t^4+4t^3+6t^2+4t.
\tag{20}
\]

Modulo the dyadic residue field this is \(t^4\). Thus \(\Lambda_M\) specializes to the length-\(4M\) confluent jet algebra, and (17) becomes the top Hasse coefficient at the common root. No separate residue denominator \(1/f'(\zeta)=1/(4\zeta^3)\) has been introduced. The different \(f'(x)=4x^3\) reappears precisely if one tries to split this collective functional into individually normalized root residues.

Pulling back the *unregularized* diagonal localization to \(D_4^4\) is not this construction. The diagonal equations are not units on the special fiber; localizing by them there removes the collision locus. Equations (7)–(19) instead take OPE residues before the pullback and carry their finite fusion terms into the collective source.

## A genuinely defined top component

The vacuum component of the four-stress field product supplies a universal check of both regularization and collective evaluation. The Virasoro OPE determines

\[
\begin{aligned}
\langle T_1T_2T_3T_4\rangle
={}&\frac{c^2}{4}\sum_{\text{three pairings}}
\frac1{x_{ij}^4x_{k\ell}^4}\\
&+c\sum_{\text{three undirected four-cycles}}
\frac1{x_{ij}^2x_{jk}^2x_{k\ell}^2x_{\ell i}^2},
\end{aligned}
\tag{21}
\]

where \(x_{ij}=x_i-x_j\). The leading fourth-order pole is \((c/2)\langle T_kT_\ell\rangle\), and the two cycles through a collision supply the required double and simple poles. These OPE conditions and decay at infinity determine (21).

At the ordered roots \((1,i,-1,-i)\),

\[
\Delta=-16i,
\qquad
\langle T(1)T(i)T(-1)T(-i)\rangle
=\frac{33c^2}{1024}+\frac{3c}{32}
=\frac{9n(33n+4)}{16}.
\tag{22}
\]

Thus raw rootwise evaluation is not generally integral even for these universal conformal states. With the integral regularizer \(\Delta^4\), its root value is instead

\[
36864\,n(33n+4).
\tag{23}
\]

There are also literal collective evaluations over the original ring. Let \(P=\Delta^4\langle T_1T_2T_3T_4\rangle\), and take \(M_j=1\). Polynomial reduction by \(x_j^4=1\) gives

\[
\boxed{
\begin{aligned}
\operatorname{Res}_{D_4^4}
\frac{P\,dx_1dx_2dx_3dx_4}{\prod_j f(x_j)}
&=13824\,n(24n-1),\\
\operatorname{Res}_{D_4^4}
\frac{P\,\prod_j(dx_j/x_j)}{\prod_j f(x_j)}
&=13824\,n(57n+1).
\end{aligned}}
\tag{24}
\]

These finite polynomial coefficients were calculated exactly with SymPy through `uv run --with sympy python`. In the first line one sums the coefficients of monomials whose four exponents are each congruent to three modulo four; in the second each exponent is congruent to zero. Equation (21) makes the calculation reproducible without any VOA-family input. The values in (24) concern the regularized top component, not the original critical mark.

## Original dual endpoints and the first comparison contact

The fourth tensor power of the original sphere primitive has four state legs in \(S_n\), four dual endpoints in \(S_n^\vee\), and four vacuum endpoints. Applying the regularized state product (13), with a finite output cutoff, gives an actual open tensor

\[
\sum_{i_1,\ldots,i_4}
\mathcal R(u_{i_1},\ldots,u_{i_4})
\otimes\varphi_{i_1}\otimes\cdots\otimes\varphi_{i_4}.
\tag{25}
\]

Equations (7)–(19) act integrally on its primal state factors and leave the dual endpoints intact. This does not define a multiplication of its four dual factors, or a scalar closure by an unspecified integral fusion of \(S^\#\).

One scalar endpoint contraction is nevertheless literally defined. A simple-pole current kernel at \(x\) returns \(Y(u,x)\); on the vacuum this is the complete translated creator \(e^{xT}u\). A grade-\(n\) dual endpoint then selects its original creation coefficient. Put

\[
E_\varphi(w)=\varphi(w)\mathbf1.
\]

In the cyclic interleaved expression

\[
\sum_{i_1,\ldots,i_4}
\operatorname{Tr}\left(
Y(u_{i_1},x_1)E_{\varphi_{i_1}}\cdots
Y(u_{i_4},x_4)E_{\varphi_{i_4}}
\right),
\tag{26}
\]

creation and the retained grade-\(n\) dual give

\[
\varphi_i(Y(u_j,x)\mathbf1)
=\varphi_i(e^{xT}u_j)=\delta_{ij}.
\]

Every operator in (26) is finite rank in the required graded sense, and the cyclic trace is consequently

\[
\boxed{D.}
\tag{27}
\]

However, the endpoint operators separate the four fields in (26). Moving them out to form an adjacent four-field OPE produces the exact contact

\[
\boxed{
[E_\varphi,Y(u,x)]w
=\varphi(Y(u,x)w)\mathbf1
-\varphi(w)e^{xT}u.
}
\tag{28}
\]

Both terms are defined using the original primal-dual evaluation and actual divided translations. For \(n>0\), products of two consecutive endpoint operators satisfy \(E_{\varphi_i}E_{\varphi_j}=0\), because \(\varphi_i(\mathbf1)=0\). Hence the endpoint-free adjacent product obtained by naively commuting all endpoints together would contribute zero, while the genuine cyclic contraction (27) is \(D\). Its nonzero value is carried by the contacts in (28).

The first such contact already occurs on the vacuum:

\[
[E_{\varphi_i},Y(u_j,x)]\mathbf1=\delta_{ij}\mathbf1.
\tag{29}
\]

For a homogeneous input \(w\in S_r\), its first term in (28) is the single Laurent monomial \(x^{-r}\varphi_i((u_j)_{r-1}w)\mathbf1\). Thus its finite pole bound and its actual mode are explicit; there is no hidden product of dual states in this correction.

This is the first concrete obstruction to identifying the original cyclic fourth sphere source with the regularized adjacent four-field tensor: the integral collision faces (7) and the endpoint contacts (28) must be included in the chain map. Collective residue regularizes their scalar kernels; it does not make these state contacts vanish or authorize dual-by-dual multiplication.

The source constructed here provides those finite operations and bounds. A comparison carrying all collision faces and endpoint contacts to the original selected quadratic or cyclic mark remains to be completed.
