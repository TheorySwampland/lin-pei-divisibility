# Cyclic OPE collision complex

Status: explicit integral cyclic OPE collision chain maps for orders three and four, available for every target VOA through the accepted DVR coordinate model. The divided Euler operator retains the original diagonal weight modulo the required prime power. The vacuum scalar part of the order-four target has a proved exponent-two limitation. No finite trace or vanishing theorem proving Lin–Pei is obtained. Sources accessed on 2026-10-22.

## Arithmetic model

For every VOA in the [specified complex class](../input/01-lin-pei-divisibility.md) and each prescribed residue characteristic $p=2,3$, the accepted [genus-zero coordinate-hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) supplies a graded mode-closed model $V_A$ over a DVR $A$, inside a characteristic-zero form whose complex extension is the given VOA. Every graded piece is finite free of the original dimension; the model contains the vacuum and conformal vector and is stable under divided translations and all coordinate distributions.

Use this $V_A$ for the integral construction, and its residue vertex algebra $V_\kappa=V_A\otimes_A\kappa$ when passing to characteristic $p$. Thus these constructions are available for every target VOA through the supplied DVR model. They require neither a perfect invariant pairing nor $C_2$-cofiniteness, simplicity, or rationality of the reduction. The coordinate-hull theorem is used in its stated scope; none of these extra reduction properties is inferred.

For the algebraic formulas, write $V_R$ over a commutative base ring $R$; the intended instances are $R=A$ and $R=\kappa$. No perfection assumption on the residue field is needed. When a diagonal comparison $a\mapsto a^{\otimes p}$ is used, it is Frobenius-semilinear and should be written as a linear map from $F_\kappa^*V_\kappa=\kappa\otimes_{\kappa,F_\kappa}V_\kappa$, rather than identified with $V_\kappa$ by taking scalar roots. One may also extend the residue field; this does not change the finite graded ranks.

Write

\[
D^{(m)}a=a_{(-m-1)}\mathbf1,\qquad T=D^{(1)},\qquad
E(z)=\sum_{m\geq0}z^mD^{(m)}.
\]

The vertex identities give

\[
D^{(a)}D^{(b)}=\binom{a+b}{a}D^{(a+b)},\qquad
E(z)E(w)=E(z+w),
\tag{1}
\]

together with skew symmetry and translation covariance

\[
Y(a,z)b=E(z)Y(b,-z)a,\qquad
E(z)Y(a,w)E(-z)=Y(a,w+z).
\tag{2}
\]

The last expression uses the usual formal expansion, or the corresponding identity after clearing poles. Jiao–Li–Mu, [arXiv:1711.00985v2, Section 2, equations (2.4), (2.8)–(2.11)](https://arxiv.org/html/1711.00985v2#S2), records this divided-power formalism. That paper's standing characteristic assumption is $p>2$; the characteristic-two statements below follow directly from the displayed integral identities.

## Full collision map

For two insertions, define

\[
\mu_2(a\otimes b)=Y(a,z)b,\qquad
(R_2f)(z)=E(z)f(-z).
\tag{3}
\]

Equation (2) gives $\mu_2\tau=R_2\mu_2$, where $\tau$ swaps the factors, and equation (1) gives $R_2^2=1$. This already intertwines the complete cyclic Tate complexes, not only their degree-zero invariant spaces.

There are similarly direct constructions for the two required cyclic orders. They use state-valued rational OPEs, rather than an expansion in one ordered region. Here is a precise target convention. For either polynomial localization $A_r$ below, give $x,y$ degree one and set

\[
\mathscr W_{r,N}
=\prod_{k\geq0}V_{R,k}\otimes_R(A_r)_{k-N},
\qquad
\mathscr W_r=\bigoplus_N\mathscr W_{r,N}.
\tag{4}
\]

One may first multiply a product of fields by sufficiently high powers of the pairwise coordinate differences, use locality to obtain a regular series, and then divide by those differences in $A_r$. Equivalently, each outgoing-weight component is the rational continuation of the corresponding iterated formal product. The graded lower bound ensures that each coefficient before continuation is defined. Multiplication by $E(x)$ is defined in (4): its component of outgoing weight $k$ is a finite sum over divided translations of order at most $k$.

For order three, use the insertion points $(0,x,y)$ and put

\[
\begin{aligned}
A_3&=R[x,y,x^{-1},y^{-1},(x-y)^{-1}],\\
\sigma_3(x)&=y-x,\qquad \sigma_3(y)=-x,\\
R_3&=E(x)\sigma_3,\\
\mu_3(a_0\otimes a_1\otimes a_2)
&=Y(a_2,y)Y(a_1,x)a_0.
\end{aligned}
\tag{5}
\]

The expression for $\mu_3$ is interpreted in the rational completion (4). Substitution followed by translation takes the ordered insertion positions to

\[
(0,y-x,-x)+x=(x,y,0).
\tag{6}
\]

Locality therefore gives

\[
R_3\mu_3(a_0,a_1,a_2)=\mu_3(a_2,a_0,a_1).
\tag{7}
\]

Moreover, $\sigma_3^3=1$, and

\[
R_3^2=E(y)\sigma_3^2,\qquad R_3^3=1.
\tag{8}
\]

For order four, use the parallelogram $(0,x,x+y,y)$ and put

\[
\begin{aligned}
A_4&=R[x,y,x^{-1},y^{-1},(x+y)^{-1},(x-y)^{-1}],\\
\sigma_4(x)&=y,\qquad \sigma_4(y)=-x,\\
R_4&=E(x)\sigma_4,\\
\mu_4(a_0\otimes a_1\otimes a_2\otimes a_3)
&=Y(a_3,y)Y(a_2,x+y)Y(a_1,x)a_0.
\end{aligned}
\tag{9}
\]

Now the transformed positions are

\[
(0,y,y-x,-x)+x=(x,x+y,y,0),
\tag{10}
\]

so

\[
R_4\mu_4(a_0,a_1,a_2,a_3)
=\mu_4(a_3,a_0,a_1,a_2).
\tag{11}
\]

The operator identities are

\[
R_4^2=E(x+y)\sigma_4^2,\qquad
R_4^3=E(y)\sigma_4^3,\qquad R_4^4=1.
\tag{12}
\]

All pairwise differences of the four points are, up to sign, $x,y,x+y,x-y$. Thus this construction inverts no factor of two. The substitutions preserve the indicated localizations. The analogous triangle construction inverts no factor of three.

For $r=3,4$, let $\tau_r$ be the cyclic tensor rotation appearing in (7) or (11), and let $N_{\tau_r}=\sum_{j=0}^{r-1}\tau_r^j$ and $N_{R_r}=\sum_{j=0}^{r-1}R_r^j$. Equivariance gives an actual map of two-periodic complexes

\[
\begin{array}{ccccc}
\cdots\longrightarrow V_R^{\otimes r}
&\xrightarrow{1-\tau_r}&V_R^{\otimes r}
&\xrightarrow{N_{\tau_r}}&V_R^{\otimes r}\longrightarrow\cdots\\
& &\downarrow\mu_r&&\\[-4pt]
\cdots\longrightarrow\mathscr W_r
&\xrightarrow{1-R_r}&\mathscr W_r
&\xrightarrow{N_{R_r}}&\mathscr W_r\longrightarrow\cdots .
\end{array}
\tag{13}
\]

There is a copy of $\mu_r$ in every degree. In particular, after reduction modulo the corresponding prime, a diagonal Tate class has a closed image represented by the full non-vacuum OPE. Its singular terms are part of the map and cannot be discarded.

## Divided Euler moment

Suppose the grading operator $L_0$ acts by the integer $k$ on $V_{R,k}$. On the target define

\[
\mathcal E=L_0-x\partial_x-y\partial_y.
\tag{14}
\]

For the two-point construction, use $L_0-z\partial_z$ instead. This is the scalar $N$ on $\mathscr W_{r,N}$. Each summand $x^mD^{(m)}$ commutes with $\mathcal E$, and each $\sigma_r$ preserves polynomial degree. Hence $\mathcal E$ commutes with $R_r$, and $\mu_r$ intertwines $\mathcal E$ with total input weight.

For every integer $j\geq0$, define the integral operator $\binom{\mathcal E}{j}$ to act on weight $N$ by the integer $\binom Nj$. This definition does not require $j!$ to be invertible in $R$.

A diagonal tensor from $V_{R,h}$ has total weight $rh$. The following congruences recover its original weight:

\[
\binom{3h}{3}\equiv h\pmod3,\qquad
\binom{4h}{4}\equiv h\pmod4.
\tag{15}
\]

The first follows by taking the coefficient of $t^3$ in $(1+t)^{3h}$ modulo three. For the second, use

\[
(1+t)^{4h}\equiv(1+2t^2+t^4)^h\pmod4;
\]

the coefficient of $t^4$ is $h+4\binom h2\equiv h\pmod4$. Thus $\binom{\mathcal E}{3}$ and $\binom{\mathcal E}{4}$ retain the required diagonal Euler weight, whereas the ordinary total Euler operator would multiply it by three or four.

This supplies a weight-preserving collision chain map with the relevant divided moment. It does not yet identify a finite-rank target whose trace is $h d_h$, or prove that its image is a boundary. The weight spaces (4) are completed products and are generally infinite. In addition, the raw vacuum coefficient of $Y(a,z)b$ for arbitrary descendants is not simply a scalar multiple of the invariant pairing; an eventual trace comparison must retain the appropriate coordinate and descendant corrections.

Recovering the scalar weight is also distinct from recovering the desired rank. At order four, the ordinary tensor Tate group includes period-two classes in addition to diagonal classes; the [explicit calculation](sewing-symmetry-prime.md#tate-obstruction) gives dimension $d_h(d_h+1)/2$ over $\mathbb F_2$, rather than $d_h$. The present chain map does not remove those additional classes.

## Vacuum norm at order four

The target norm has a concrete limitation. In the allowed coefficient ring $A_4$, put

\[
f=\frac{x^2}{x^2-y^2}.
\]

Its denominator is invertible because $x^2-y^2=(x-y)(x+y)$. We have $\sigma_4^2f=f$ and $f+\sigma_4f=1$. Translation fixes the vacuum, so

\[
N_{R_4}(f\mathbf1)=2\mathbf1.
\tag{16}
\]

More generally, every $\sigma_4$-invariant scalar $g$ satisfies $N_{R_4}(fg\mathbf1)=2g\mathbf1$. Thus the invariant vacuum scalar sector contributes classes of exponent at most two to $\widehat H^0(C_4,\mathscr W_4)$.

Over the supplied characteristic-zero DVR $A$ of residue characteristic two, the class of $\mathbf1$ has exactly order two. Indeed, projection to outgoing weight zero sends $R_4$ to $\sigma_4$. After reduction to the residue field, $\sigma_4^2=1$ on the coefficient ring, so its four-term norm is zero. Therefore no element of the completed target can have norm $\mathbf1$, while (16) makes $2\mathbf1$ a norm. This argument allows ramification of $A$ and does not require a perfect residue field.

The [finite residue pushforward](collision-residue-pushforward.md#chain-homotopy-and-pushforward-limitation) strengthens this calculation: the scalar trace-two element induces a multiplication-by-two null-homotopy on the entire semilinear Tate complex. Thus every localized target Tate group has exponent at most two, without asserting that the full collision class is zero. A direct additive order-four obstruction must use additional boundary or refined data. A two-stage argument using separately established parity, or a quadratic refinement, is not excluded.

## Remaining realization

The maps (13) and divided moments (15) are explicit non-vacuum operations. They advance beyond the ordinary tensor symmetry analyzed in [the sewing note](sewing-symmetry-prime.md). The [translation Cartier quotient](translation-cartier.md) supplies a related characteristic-$p$ successor construction before passing to the commutative collision quotient.

These operations do not prove that the diagonal classes cancel. An application to Lin–Pei still needs a finite coefficient-sensitive contraction or index and an argument identifying its divided Euler trace with $n\dim V_n$ and forcing the relevant relative Tate class to vanish. The order-four norm calculation also identifies a precise loss of information in a proposed vacuum-only trace. The integral model is already supplied by the accepted coordinate-hull theorem; the remaining requirements are the trace comparison and relative cancellation.
