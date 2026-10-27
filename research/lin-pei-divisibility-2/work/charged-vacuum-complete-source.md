# Complete charged source on the physical vacuum

Author derivation, 2026-10-27, batch 45, from synchronized commit `3e3b2d6`. The [entry](../ENTRY.md) and current next step were reread. The particular state \(Y_h^{\rm sel}=F_h-X_h\) has an exact scalar evaluation on the genuine permutation-twisted seed vacuum. A common singular kernel evaluates both its primitive factor and its nested term, independently of the weight of the raised second input. The complete subtraction therefore has a finite formula with precisely the two original top coevaluations and no output dual basis.

The endpoint coefficients have an exact prime valuation formula. At two, they select at most one actual fractional path. A binary expansion of the common singular kernel retains the entire remaining state contribution and identifies its first possible singular index. These are complete-source identities and coefficient gains. They do not establish integrality of the fractional paths at the original clearing, evaluate a surviving scalar universally, or place this magnetic state in the physical circle module.

## Actual vacuum functional

Use the actual extension, seed order and original dual top bases of [canonical reconstruction](charged-neutral-source-reconstruction.md). Put

\[
h=nm,\qquad \beta=n/m,\qquad
\lambda_0=h-\beta,\qquad b=-n\pmod m,
\qquad m>\max(2n,3).
\tag{1}
\]

The canonical permutation-twisted seed vacuum \(V_0=K\mathbf1\) is the bottom of \(U_{1,b}\). Define its actual neutral zero-mode functional by

\[
o_g(a)\mathbf1=\ell_0(a)\mathbf1,\qquad a\in U.
\tag{2}
\]

The canonical tensor action makes \(\ell_0(L)\subset R\), where \(L=(S^{\otimes m})^{C_m}\). This functional annihilates the full ordinary physical twisted-circle span \(O_g(S^{\otimes m})\). It is therefore a genuine detector for that source quotient. It is not the action on the magnetic grade \(h\) or on the selected seed grade \(V_n\).

The [actual deck bottom](charged-fractional-circle-return.md#exact-bottom-of-each-physical-deck) supplies

\[
\kappa=\begin{cases}1,&V_1\ne0,\\2,&V_1=0,\end{cases}
\qquad
\mu_{0,b}=\kappa,\qquad
\mu_{2,b}=h+1-2\beta.
\tag{3}
\]

Write \(\mathcal O_z(a)=a_{\operatorname{wt}a-1+z}\), componentwise for an inhomogeneous state. The first negative charged label has mode phase \(1-\beta\). For

\[
1\le k\le h-\kappa,\qquad x_k=k-\beta,
\tag{4}
\]

define the actual complete contractions

\[
\begin{aligned}
t_k&=\sum_i\mathcal O_{x_k}(v^i)\mathcal O_{-x_k}(u_i)\big|_{V_0},\\
x_k^{\rm ins}&=\sum_{i,j}\mathcal O_{x_k}(v^i)\,
o(K_{ij})\,\mathcal O_{-x_k}(u_j)\big|_{V_0},\\
K_{ij}&=\sum_{a=0}^{h-1}\binom{h-1}{a}(u_i)_a v^j.
\end{aligned}
\tag{5}
\]

The restrictions in (5) are scalars on the one-dimensional space, but their intermediate space is the entire actual grade \(h+k-2\beta\) of \(U_{2,b}\). No projector is inserted inside the path.

## One singular kernel for both terms

Set

\[
\begin{aligned}
S_h(z)&=\sum_{q=0}^h(-1)^q\binom{h+q}{q}z^{-h-q-1},\\
p&=2h-\kappa-\beta,\\
G(z)&=(1+z)^{\kappa+\beta}S_h(z),\\
\boxed{\sigma(z)}&\boxed{=(1+z)^p[G(z)]_{\ge0}
=\sum_{j\ge0}\sigma_jz^j.}
\end{aligned}
\tag{6}
\]

Here \([\ ]_{\ge0}\) takes the nonnegative Laurent part. Every coefficient belongs to \(\mathbb Z[1/m]\). Its explicit finite formula is

\[
\boxed{
\sigma_j=\sum_{l=0}^{j}\binom{2h-\kappa-\beta}{j-l}
\sum_{q=0}^{h}(-1)^q\binom{h+q}{q}
\binom{\kappa+\beta}{h+q+1+l}.}
\tag{7}
\]

For any actual homogeneous positive-charge state \(w\) of weight \(e\), and a negative top state \(v\) of weight \(h\), the exact identity on \(V_0\) is

\[
\boxed{
o(v*_h w)
=\sum_{k=1}^{h-\kappa}W_h(k-\beta)
\mathcal O_{k-\beta}(v)\mathcal O_{\beta-k}(w)
+o\left(\sum_{j=0}^{h+e-1}\sigma_jv_jw\right),
\quad
W_h(x)=\binom{h+x}{h}\binom{h-x}{h}.}
\tag{8}
\]

Thus the singular coefficients are independent of \(e\). Formula (8) retains every regular term of the original higher product through its full scalar kernel.

For the proof, the product kernel is \((1+z)^{2h}S_h(z)=(1+z)^pG(z)\). Apply twisted Borcherds to each negative Laurent term \(g_sz^s\), \(s<0\), using first mode parameter \(p\). The reverse ordering has a rightmost \(v_{p+i}\). It lands from \(V_0\) in electric weight \(\kappa-1-i\), below the actual bottom (3), and is zero. In the forward ordering put \(r=2h-\kappa+s-i\). Its actual bottom bounds give \(h\le r\le2h-\kappa-1\), or (4). The finite coefficient is

\[
\sum_{q=0}^{h}(-1)^q\binom{h+q}{q}
\binom{2h-r-(1-\beta)}{h+q}
=W_h(r+1-\beta-h).
\tag{9}
\]

Vandermonde gives the first expression; the finite alternating binomial identity gives the second. The nonnegative Laurent part is already the literal singular-state residue in (8). This proves (6)–(8) without replacing a state by its selected action. It also identifies (7) with the weight-dependent tail in [the complete fractional-star return](charged-contracted-fractional-star-return.md).

## Complete scalar before any valuation

Retain the actual raised states

\[
T_{i,e}=\left(\sum_jK_{ij}*_h u_j\right)_{[e]},
\qquad h\le e\le5h-1.
\tag{10}
\]

Their original full coefficient formula is supplied in the fractional-star return. Define two literal neutral states

\[
\boxed{
\begin{aligned}
Z_0&=\sum_i\sum_{j=0}^{2h-1}\sigma_j(v^i)_ju_i,\\
Z_{X,0}&=\sum_i\sum_{e=h}^{5h-1}
\sum_{j=0}^{h+e-1}\sigma_j(v^i)_jT_{i,e}.
\end{aligned}}
\tag{11}
\]

The second line retains all regular and nonprimary components of the inner product. Its endpoint path simplifies to the middle neutral action in (5), by the actual raised-grade calculation in [the surviving nested path](charged-contracted-fractional-star-return.md#surviving-nested-path). In that calculation every extra neutral-first term is zero by its actual intermediate bottom; the raised input in (11) is not shortened.

The entire requested source therefore has the exact evaluation

\[
\boxed{
\ell_0(F_h-X_h)
=\left(\sum_{k=1}^{h-\kappa}W_h(k-\beta)t_k+\ell_0(Z_0)\right)^2
-\sum_{k=1}^{h-\kappa}W_h(k-\beta)x_k^{\rm ins}
-\ell_0(Z_{X,0}).}
\tag{12}
\]

Indeed the neutral higher product factors on the true \(U\)-bottom, and the two signs \((-1)^h\) in \(F_h\) cancel. This evaluates \(F_h-X_h\), rather than the different source \(F_h-X_h-Y_h\). No quartic state or associator return is silently subtracted.

For the original clearing \(c=\pi^\delta\), multiply the one-dual quantities \(t_k,Z_0\) by \(c\), and the two-dual quantities \(x_k^{\rm ins},Z_{X,0}\) by \(c^2\). Then

\[
\boxed{
c^2\ell_0(F_h-X_h)
=\left(\sum_kW_h(k-\beta)ct_k+\ell_0(cZ_0)\right)^2
-\sum_kW_h(k-\beta)c^2x_k^{\rm ins}
-\ell_0(c^2Z_{X,0}).}
\tag{13}
\]

This is a particular complete-source scalar with exactly the original normalization. It has no new inverse Gram matrix. It does not assert that the individual actual quantities on the right are integral at this normalization.

## Exact endpoint coefficient valuation

For a prime \(p_0\nmid m\), an element \(x\in\mathbb Z_{p_0}\), and \(r\ge1\), write

\[
a_r=\langle x\rangle_{p_0^r}\in\{0,\ldots,p_0^r-1\},
\qquad t_r=h\bmod p_0^r.
\]

The exact coefficient valuation is

\[
\boxed{
v_{p_0}W_h(x)
=\sum_{\substack{r\ge1\\a_r\ne0}}
\left(\mathbf1_{a_r\le t_r}
+\mathbf1_{p_0^r-a_r\le t_r}\right).}
\tag{14}
\]

An infinite sum means \(W_h(x)=0\). To prove (14), use
\(W_h(x)=\prod_{j=1}^{h}(j-x)(j+x)/j^2\).
At precision \(p_0^r\), count the integers \(1\le j\le h\) in the two residue classes \(a_r,-a_r\), and subtract twice the count in class zero. If \(a_r=0\), the contribution cancels. Otherwise the quotient parts cancel and leave exactly the two indicated remainders. In particular every summand is nonnegative; no denominator bound is substituted for the value of this coefficient.

At two put

\[
Q=2^{1+\lfloor\log_2h\rfloor},\qquad h<Q\le2h.
\tag{15}
\]

If \(x\not\equiv0\pmod Q\), at precision \(Q\) at least one nonzero residue \(a,Q-a\) is at most \(h\), giving a positive contribution in (14). If \(x\equiv0\pmod Q\), all lower contributions vanish; at every higher precision a nonzero residue and its negative are both at least \(Q>h\). Consequently

\[
\boxed{W_h(x)\equiv
\begin{cases}1,&x\equiv0\pmod Q,\\0,&x\not\equiv0\pmod Q\end{cases}
\pmod2.}
\tag{16}
\]

There is at most one index in (4) with an odd coefficient: it is
\(k_*=\langle\beta\rangle_Q\), provided \(1\le k_*\le h-\kappa\). This is a coefficient identity for the actual full endpoint sum, not a newly inserted projection on its intermediate space.

## Full dyadic singular contribution

The [prime-power product identity](charged-prime-power-product.md) gives, coefficientwise on actual state inputs,

\[
(1+z)^{2h}S_h(z)
\equiv (1+z)^{h+Q-1}z^{-Q}\pmod2.
\tag{17}
\]

Put

\[
\nu=Q-h+\kappa-1+\beta,
\qquad \nu_0=\langle\nu\rangle_Q,
\qquad \eta=(\nu-\nu_0)/Q\in\mathbb Z_2.
\tag{18}
\]

Lucas expansion gives
\((1+z)^\nu\equiv(1+z)^{\nu_0}(1+z^Q)^\eta\pmod2\).
Taking the nonnegative part in (6), rather than dropping it, yields the complete series identity

\[
\boxed{
\sigma(z)\equiv
(1+z)^{h+Q-1}
\frac{1-(1+z^Q)^{-\eta}}{z^Q}
\pmod2.}
\tag{19}
\]

The numerator has zero constant coefficient, so the division removes that zero and introduces no scalar denominator. If \(\eta\ne0\), the first possible odd singular coefficient has index

\[
\boxed{J_0=Q\bigl(2^{v_2(\eta)}-1\bigr).}
\tag{20}
\]

If \(\eta=0\), every coefficient of \(\sigma\) is even. Formula (20) follows because the first nonconstant odd coefficient of \((1+t)^{-\eta}\) has degree \(2^{v_2(\eta)}\). The prefactor in (19) has constant coefficient one.

Apply (19) to both states in (11), including every raised input in the second. The required indices are \(j\le2h-1\) for \(Z_0\) and \(j\le6h-2\) for \(Z_{X,0}\). Thus (19) controls the entire singular contribution of this particular source, not a separately selected boundary.

Here and below a coefficient congruence is a congruence of the displayed actual source expressions, with their original coevaluation decorations retained. It becomes a congruence of evaluated scalars when the displayed original-cleared terms are integral. That evaluation premise is not supplied universally.

Let \(\bar Z_0,\bar Z_{X,0}\) denote (11) with the coefficients replaced using (19), and with the inner star in (10) replaced using the general prime-power product identity, componentwise at its actual first-input weight. Set \(t_*=x_*^{\rm ins}=0\) when \(k_*\) is absent. The whole normalized source in (13) reduces coefficientwise to

\[
\boxed{
c^2\ell_0(F_h-X_h)
\equiv c^2(t_*^2-x_*^{\rm ins})
+\ell_0(c\bar Z_0)^2
-\ell_0(c^2\bar Z_{X,0})\pmod2.}
\tag{21}
\]

The cross term has its literal factor two because the target is the one-dimensional vacuum. The final two terms in (21) are retained; endpoint selection alone does not remove them.

There is also an explicit reduction of the first difference. If \(k_*\) is present, put \(x_*=k_*-\beta\in Q\mathbb Z_2\), and define

\[
\begin{aligned}
q_*&=\sum_{i,j}
\mathcal O_{x_*}(v^i)\mathcal O_{x_*}(v^j)
\mathcal O_{-x_*}(u_i)\mathcal O_{-x_*}(u_j)\big|_{V_0},\\
n_a&=\sum_{i,j}\mathcal O_{x_*}(v^i)
o((u_i)_a v^j)\mathcal O_{-x_*}(u_j)\big|_{V_0}.
\end{aligned}
\tag{22}
\]

The full contracted commutator in the fractional-star return and Lucas expansion give

\[
\boxed{
t_*^2-x_*^{\rm ins}
\equiv q_*+
\left(\frac{x_*}{Q}\bmod2\right)
\sum_{a=Q}^{2h-1}\binom{h-1}{a-Q}n_a
\pmod2.}
\tag{23}
\]

Indeed the complete middle coefficient is
\(\binom{h-1-x_*}{a}-\binom{h-1}{a}\).
It vanishes modulo two for \(a<Q\); for \(Q\le a<2h<2Q\), it is exactly the coefficient in (23). The retained neutral states have weights at most \(2h-Q-1\). The quartet passes through the actual grades \(h+k_*-2\beta\), \(h+2k_*-3\beta\), and \(h+k_*-2\beta\); none is compressed to \(V_n\).

For example, the purely arithmetic condition \(v_2(\eta)\ge3\) makes \(J_0\ge7Q>6h-2\), so both complete singular contributions are even coefficientwise. If the endpoint is present, (18) then gives \(\eta=-x_*/Q\), and its carry coefficient in (23) is even as well. Under this condition the complete source coefficient reduction is the single actual quartet \(c^2q_*\), or zero if the endpoint is absent. This is an equality for the prescribed total source after all its other contributions have been combined. No unit value of that quartet is asserted.

## Canonical cost and physical scope

Equations (12)–(13) evaluate the same particular state as the complete numerators \(Z_{d,\Lambda}\) in canonical reconstruction. Evaluation of the returned numerator \(W_P\) additionally retains its declared actual state construction \(\mathcal R\). The formulas avoid an explicit output dual in this scalar evaluation. They do not prove that the original-cleared fractional mode paths, or the singular states (11), preserve the canonical order. A magnetic three-sector state bound does not supply those physical-module estimates. Consequently the coefficient gains (16), (19), and (23) are not silently promoted to the still-unproved canonical numerator bounds.

If the value in (13) were nonintegral, it would obstruct \(c^2(F_h-X_h)\in L+O_g(S^{\otimes m})_K\) with an integral representative. If it were an integral unit, it would obstruct membership in the integral full-circle span plus \(\pi L\). These implications use the actual functional (2); no such value has been established here.

For a reflected or reoriented source, apply the functional to its actual complete state, including the [orientation singular correction](charged-reflection-circle-source.md). A reflection changes the chosen twisted convention; it is not permission to delete that correction or to equate two endpoint functionals. Likewise \(F_h\) remains the primitive Ward square. Neither (12) nor its dyadic reduction replaces either physical square \(F_0,F_-\), the positive partners, or the original secondary and exterior terms.

The new author check made 700 exact rational coefficient comparisons between (7) and the full fractional-star tail, varying \(h=2,\ldots,6\), both values of \(\kappa\), two nonintegral phases, and three raised second weights. It also made 1,128 exact valuation comparisons, 612 dyadic selector comparisons, 1,218 common singular-series comparisons, and 3,600 contracted carry comparisons for (14), (16), (19), and (23). The displayed source, mode phases, intermediate grades, original normalization and scope were read back. The supplied full fractional-star source and earlier canonical reconstruction were not reaudited. No VOA-family divisibility scan was performed.
