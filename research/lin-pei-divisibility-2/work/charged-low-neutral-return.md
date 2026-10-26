# Charged low neutral return

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was reread in full. The actual selected return over neutral weight one reduces, at every charged level, to two fixed current moment maps on the seed. Their common image conductor is exactly independent of the auxiliary prime. Its ordinary and reflected traces reduce further to one fixed seed Casimir. Neutral weight two at charged level zero also has an explicit finite seed formula; its reflection defect is an exterior-current Casimir with no division by two.

These statements concern the original charged modes and their original traces. They do not bound the selected return at the growing neutral weights needed by the full defect.

## Normalization

Use the nonperfect, fully coordinate-stable seed order \(S\), its fixed top \(L=S_n\), and the canonical three-sector module setup from [the top-lattice construction](permutation-top-lattice.md). Put

\[
h=nm,\qquad N=2h,\qquad
\mathfrak g=V_1,\qquad\mathfrak g_{\mathcal O}=S_1,
\qquad d_1=\dim V_1.
\tag{1}
\]

For \(x\in V\), write \(Jx=\sum_{t=0}^{m-1}x^{(t)}\). In weight one,

\[
U_1=J\mathfrak g,\qquad
B_U(Jx,Jy)=mB_V(x,y),\qquad
\rho_m(Jx)=x_0\big|_L,
\qquad r_0|_{U_1}=1.
\tag{2}
\]

Every seed current is primary. Set

\[
[x,y]=x_0y,\qquad x_1y=\kappa(x,y)\mathbf1,
\qquad\kappa(x,y)=-B_V(x,y).
\tag{3}
\]

The last sign follows from the invariant bilinear form convention used throughout the charged calculation. The affine mode relation is

\[
[x_r,y_s]=[x,y]_{r+s}+r\kappa(x,y)\delta_{r,-s}.
\tag{4}
\]

For top states \(u\in L\), \(v\in L^\vee\subset P^-_h\), retain the actual neutral return with its harmless primary sign:

\[
\Phi_i(u,v)=(-1)^h
v_{2h+i-2}u_{-i}\big|_{U_1}.
\tag{5}
\]

This sign does not change the image conductor. The original kernel matrix entry is \(\operatorname{Tr}_{U_1}\Phi_i(u,v)\), for both \(\mathcal C_{1,i}\) and \(\mathcal R_{1,i}\), by the [two-mode trace identity](charged-positive-level-reciprocity.md#actual-trace-of-two-charged-modes).

## Exact first-grade return

Define two fixed seed moment maps \(\mu_{u,v},\nu_{u,v}:\mathfrak g_{\mathcal O}\to\mathfrak g_{\mathcal O}^\#\) by

\[
\begin{aligned}
B_V(y,\mu_{u,v}(x))&=v(x_0y_0u),\\
B_V(y,\nu_{u,v}(x))&=v(y_0x_0u).
\end{aligned}
\tag{6}
\]

These definitions use only current zero modes on the fixed lattice \(S_n\). Their values are integral functionals on \(S_1\), so they lie in its actual form-dual lattice. No inverse pairing in a growing weight is present.

For \(i\ge0\), put

\[
\alpha_i=\binom{2h+i-2}{i-1},\qquad
\beta_i=\binom{2h+i-3}{i-1},\qquad
\gamma_i=\binom{2h+i-2}{i},
\tag{7}
\]

with \(\alpha_0=\beta_0=0\), \(\gamma_0=1\). Under the identification \(J:\mathfrak g\to U_1\), the exact original return is

\[
\boxed{
J^{-1}\Phi_i(u,v)J
=\alpha_i v(u)I+
\frac1m\left(\beta_i\mu_{u,v}-\gamma_i\nu_{u,v}\right).
}
\tag{8}
\]

Here is a direct current Ward derivation. Positive current modes kill the charged tops, so

\[
[(Jx)_r,Y(u,t)]=t^rY(x_0u,t),
\qquad
[(Jx)_r,Y(v,t)]=t^rY(x_0v,t).
\tag{9}
\]

Move \((Jy)_1\) through \(Y(v,1)Y(u,t)\), and then move the rightmost \((Jx)_{-1}\) to the vacuum on the left. Current zero modes are skew-adjoint, and the charged two-point function is

\[
B(\mathbf1,Y(v,1)Y(u,t)\mathbf1)
=(-1)^h v(u)(1-t)^{-2h}.
\]

The resulting actual matrix coefficient is

\[
\begin{aligned}
\sum_{i\ge0}B_U(Jy,\Phi_i(u,v)Jx)t^i
={}&t(1-t)^{-2h}B_U(Jy,Jx)v(u)\\
&+t(1-t)^{1-2h}v(x_0y_0u)\\
&-(1-t)^{1-2h}v(y_0x_0u).
\end{aligned}
\tag{10}
\]

Extracting the coefficient and using (2) gives (8). All charged intermediate levels are included in this generating identity.

## Exact image conductor and trace conductor

Let \(D_1^{\rm image}\) be the least nonnegative exponent such that both moment maps (6), for all \(u\in L\), \(v\in L^\vee\), satisfy

\[
\pi^{D_1^{\rm image}}\mu_{u,v}(S_1),\quad
\pi^{D_1^{\rm image}}\nu_{u,v}(S_1)
\subseteq S_1.
\tag{11}
\]

It is a finite calculation on the fixed spaces \(S_1\) and \(S_n\). Equation (8) proves that this exponent clears every selected first-grade image, uniformly in \(i\) and \(m\). It is the exact common exponent: the first two levels recover the two maps,

\[
\nu_{u,v}=-mJ^{-1}\Phi_0(u,v)J,
\qquad
\mu_{u,v}=m\left(J^{-1}\Phi_1(u,v)J-v(u)I\right)
+(2h-1)\nu_{u,v}.
\tag{12}
\]

Since \(m\) is a unit, the images of all the original quotient maps
\(\varepsilon^{(m)}_{1,i}\) generate exactly the same discriminant submodule as the two fixed maps (6). This is stronger than bounding them by the full seed discriminant.

In particular, if the seed current zero modes act trivially on \(V_n\), then both moment maps vanish and every \(\varepsilon^{(m)}_{1,i}\) is zero, even when the current pairing on \(S_1\) is nonperfect. This is an actual selected-image cancellation, not a consequence of perfection of the ambient neutral form.

There is a further exact collapse after the original neutral trace. Choose \(B_V\)-dual bases \(e_\alpha,e^\alpha\) of \(V_1\), and define the fixed operator

\[
\mathsf K_1=\sum_\alpha(e_\alpha)_0(e^\alpha)_0\big|_{V_n}.
\tag{13}
\]

Symmetry of the seed coevaluation gives

\[
\operatorname{Tr}_{V_1}\mu_{u,v}
=\operatorname{Tr}_{V_1}\nu_{u,v}
=v(\mathsf K_1u).
\]

Using \(\beta_i-\gamma_i=-\binom{2h+i-3}{i}\), one obtains the original matrix identity

\[
\boxed{
\mathcal C_{1,i}=\mathcal R_{1,i}
=d_1\binom{2h+i-2}{i-1}I_L
-\frac1m\binom{2h+i-3}{i}\mathsf K_1,
\qquad i\ge0.
}
\tag{14}
\]

The common matrix conductor of this entire family is exactly the conductor of \(\mathsf K_1\) in \(\operatorname{End}_{\mathcal O}(S_n)\), since level zero is \(-\mathsf K_1/m\). The common scalar conductor after taking \(\operatorname{Tr}_{V_n}\) is exactly the conductor of \(\operatorname{Tr}_{V_n}\mathsf K_1\). These three measured costs obey

\[
D_1^{\rm scalar}\le D_1^{\rm matrix}\le D_1^{\rm image}.
\tag{15}
\]

No equality between these different costs is assumed. Formula (14) also proves that the first neutral grade contributes no \(\mathcal C-\mathcal R\) reflection defect.

## Second-grade zero-level formula

The original neutral weight-two space has an orthogonal decomposition by tensor multidegree:

\[
U_2=JV_2\ \perp\ \bigoplus_{d\in\mathscr D}
\{B_d(x,y):x,y\in V_1\},
\qquad
B_d(x,y)=\sum_t x^{(t)}y^{(t+d)},
\tag{16}
\]

where \(\mathscr D\) contains one representative of each nonzero residue modulo \(d\sim-d\). Each summand is a copy of \(V_1\otimes V_1\). Its form and reflection are

\[
\begin{aligned}
B_U(Jb,Jc)&=mB_V(b,c),\\
B_U(B_d(x,y),B_d(x',y'))
&=mB_V(x,x')B_V(y,y'),\\
r_0B_d(x,y)&=B_d(y,x).
\end{aligned}
\tag{17}
\]

Define

\[
a_1=\frac{1-m}{2},\qquad a_2=\frac{m^2-1}{12},
\]

and the fixed-grade operators

\[
\begin{aligned}
\mathsf A_m(b)&=o(b)+a_1o(L_1b)+a_2B_V(b,\omega)I,\\
\widetilde{\mathsf A}_m(b)
&=o(b)+(a_1+m)o(L_1b)+a_2B_V(b,\omega)I.
\end{aligned}
\tag{18}
\]

The explicit permutation coordinate gives

\[
\rho_m(Jb)=m^{-1}\mathsf A_m(b),\qquad
\rho_m(\tau Jb)=m^{-1}\widetilde{\mathsf A}_m(b).
\tag{19}
\]

Here \(L_1^2b=0\), because \(L_1V_1=0\). Thus (18) retains the entire coordinate correction without a quasiprimary projection. The coefficients \(a_1,a_2\) are integers for the present prime \(m>3\).

For the two-current component, choose the branch convention of [the explicit root operator](permutation-return-root-operator.md), with positions \(\zeta_m^j\), and put \(\zeta=\zeta_m^d\). Reversing that convention replaces \(d\) by \(-d\). On the fixed seed space \(V_n\), define

\[
\begin{aligned}
\mathsf T_\zeta(x,y)={}&x_0y_0
+\sum_{\ell=1}^{n}
\left(\zeta^{-\ell}x_{-\ell}y_\ell
+\zeta^\ell y_{-\ell}x_\ell\right)\\
&+\frac{\zeta}{1-\zeta}[x,y]_0
+\frac{\zeta}{(1-\zeta)^2}\kappa(x,y)I.
\end{aligned}
\tag{20}
\]

This is an exact finite formula, not an infinite series evaluated outside its expansion region. Indeed, the weight-preserving rational product is initially
\(\zeta P_nY(x,1)Y(y,\zeta)P_n=\sum_s\zeta^{-s}x_{-s}y_s\).
The positive modes kill \(V_n\) when their index exceeds \(n\). Commute the remaining high negative-index terms by (4), and sum the two rational tails
\(\sum_{\ell\ge1}\zeta^\ell=\zeta/(1-\zeta)\) and
\(\sum_{\ell\ge1}\ell\zeta^\ell=\zeta/(1-\zeta)^2\).
This gives (20), and every displayed non-scalar mode word uses only seed grades at most \(n\).

The actual zero-mode action is

\[
\rho_m(B_d(x,y))=m^{-1}\mathsf T_\zeta(x,y),
\qquad
\mathsf T_{\zeta^{-1}}(x,y)=\mathsf T_\zeta(y,x).
\tag{21}
\]

The cyclotomic denominators in (20) are units at two and three. For fixed integral current inputs, its matrix on \(S_n\) is therefore integral.

Choose seed dual bases \(b_\lambda,b^\lambda\) of \(V_2\), in addition to the current dual bases in (13). Combining the exact neutral Gram factors in (17) with (19) and (21) gives

\[
\begin{aligned}
\mathcal C_{2,0}={}&m^{-3}
\sum_\lambda\widetilde{\mathsf A}_m(b_\lambda)
\mathsf A_m(b^\lambda)\\
&+m^{-3}\sum_{d\in\mathscr D}\sum_{\alpha,\beta}
\mathsf T_{\zeta_m^d}(e_\alpha,e_\beta)
\mathsf T_{\zeta_m^d}(e^\alpha,e^\beta),\\
\mathcal R_{2,0}={}&m^{-3}
\sum_\lambda\widetilde{\mathsf A}_m(b_\lambda)
\mathsf A_m(b^\lambda)\\
&+m^{-3}\sum_{d\in\mathscr D}\sum_{\alpha,\beta}
\mathsf T_{\zeta_m^d}(e_\alpha,e_\beta)
\mathsf T_{\zeta_m^d}(e^\beta,e^\alpha).
\end{aligned}
\tag{22}
\]

These are finite combinations of a fixed family of seed operators. Their coefficients depend on \(m\), but introduce no denominator at the arithmetic primes. If \(\delta_j\) is the inverse-pairing exponent of \(S_j\), the common matrix conductor in (22) is at most

\[
\max\{\delta_2,2\delta_1\},
\tag{23}
\]

independently of \(m\). This is a bound, whereas (11)–(15) give exact measured conductors for the first neutral grade.

As a useful specialization of the actual formula, if \(V_1=0\), put
\(\mathsf K_2=\sum_\lambda o(b_\lambda)o(b^\lambda)\big|_{V_n}\).
Then

\[
\boxed{
\mathcal C_{2,0}=\mathcal R_{2,0}
=m^{-3}\left(\mathsf K_2+
\frac{n(m^4-1)}{12}I\right).
}
\tag{24}
\]

This uses \(o(\omega)|_{V_n}=nI\) and \(B_V(\omega,\omega)=12n\). The displayed scalar is integral at two and three. In particular any nonzero denominator of this operator is precisely the fixed denominator of \(\mathsf K_2\); the permutation coordinate does not enlarge it.

## First reflected exterior return

Set

\[
\begin{aligned}
\mathsf D_\zeta(x,y)
&=\mathsf T_\zeta(x,y)-\mathsf T_\zeta(y,x)\\
&=\frac{1+\zeta}{1-\zeta}[x,y]_0
+\sum_{\ell=1}^n(\zeta^{-\ell}-\zeta^\ell)
\left(x_{-\ell}y_\ell-y_{-\ell}x_\ell\right).
\end{aligned}
\tag{25}
\]

The central current term cancels. Pairing the ordered indices \((\alpha,\beta)\), \((\beta,\alpha)\) in (22) gives the exact operator identity

\[
\boxed{
\mathcal C_{2,0}-\mathcal R_{2,0}
=m^{-3}\sum_{d\in\mathscr D}\sum_{\alpha<\beta}
\mathsf D_{\zeta_m^d}(e_\alpha,e_\beta)
\mathsf D_{\zeta_m^d}(e^\alpha,e^\beta).
}
\tag{26}
\]

No factor \(1/2\) has been introduced. This is the actual exterior-current Casimir selected by the first chiral neutral component. The [necklace conductor calculation](charged-necklace-conductor.md) identifies its canonical exterior coevaluation and the sharper conductor from the two largest current Gram exponents.

The ordinary seed adjoint satisfies \(x_\ell^\dagger=-x_{-\ell}\), and therefore

\[
\mathsf D_\zeta(x,y)^\dagger=-\mathsf D_\zeta(x,y),
\qquad\operatorname{Tr}_{V_n}\mathsf D_\zeta(x,y)=0.
\tag{27}
\]

This uses the actual complex bilinear form, not an integral orthonormal basis. It supports the scalar dyadic contraction in the linked necklace note. An additional matrix inserted in the original full convolution must still be retained; (26)–(27) do not independently prove cancellation of the full reflection defect \(\Xi\).

## A complete selected cancellation

There is an exact contraction in which all the current Gram denominators disappear. Suppose \(n=1\) and \(V_1\) is abelian, and put \(r=\dim V_1\). Then \(H=V_1\), current zero modes act trivially on \(H\), and the only nonzero positive current mode on \(H\) is its first mode. Equation (25) becomes

\[
\mathsf D_\zeta(x,y)
=(\zeta^{-1}-\zeta)
\left(x\otimes\kappa(y,-)-y\otimes\kappa(x,-)\right).
\tag{28}
\]

Ordinary rank-one composition with the actual dual basis gives

\[
\sum_{\alpha<\beta}
\mathsf D_\zeta(e_\alpha,e_\beta)
\mathsf D_\zeta(e^\alpha,e^\beta)
=-(r-1)(\zeta^{-1}-\zeta)^2I_H.
\]

This identity is independent of the integral elementary divisors of the current form; the two signs from using \(B_V\)-dual rather than \(\kappa\)-dual inputs cancel. Also,

\[
\sum_{d\in\mathscr D}(\zeta_m^{-d}-\zeta_m^d)^2
=\sum_{d=1}^{m-1}\zeta_m^{2d}-(m-1)
=-m.
\tag{29}
\]

Substituting in the original operator identity (26) proves

\[
\boxed{
\mathcal C_{2,0}-\mathcal R_{2,0}
=\frac{r-1}{m^2}I_H,
\qquad
\operatorname{Tr}_H(\mathcal C_{2,0}-\mathcal R_{2,0})
=\frac{r(r-1)}{m^2}.
}
\tag{30}
\]

Thus this selected matrix is integral on every prescribed seed top lattice, and its scalar trace lies in \(2\mathcal O\), even when the exterior coevaluation has a nonzero conductor. This is an actual mode-level cancellation and a countertest to identifying the ambient chiral conductor with the selected cost. It does not assert integrality of each untraced return \(\varepsilon^{(m)}_{2,0}\), or give a divisibility argument for a family of characters. Inserting an additional original matrix in the full convolution still replaces the scalar rank \(r\) by its actual trace and must be retained.

The new forward statements are the exact fixed-seed image reduction (8)–(12), its stricter trace reduction (14), and the finite seed operator formula (22), with actual reflected return (26) and complete cancellation (30). The selected maps at neutral weights comparable to \(m\), and their complete relative convolution, remain open.

Author readback retained all primary signs and the factor \(m^{-3}\). The rank-one contraction in (28) was also checked using exact rational arithmetic on five nonperfect symmetric Gram matrices of ranks two, three, and four, including forms nonperfect at both arithmetic primes. These checks concern the new finite operator identity; no unchanged result or family divisibility calculation was rerun.
