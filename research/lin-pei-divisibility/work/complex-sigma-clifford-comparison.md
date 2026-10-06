# Complex sigma and Clifford comparison

Status: proved and independently reviewed comparison for coordinate representations whose character multiplicities are all even. This settles the reference phase in this complex case, including the spectral Euler evaluation and its zeros. The general real representation additionally requires the [partial Thom comparison](framed-sigma-comparison.md), which uses the present result as a dependency.

## Statement

Let $D\subset\mathbb F_2^r$ be triply even, contain the all-one word $t$, and satisfy $16\mid r$. Suppose every coordinate character $p\in D^*$ occurs with even multiplicity. For any actual holomorphic framed extension with this structure code, there is a String structure on its coordinate-sign representation whose sigma Euler characters, after the affine holonomy change, have its actual Clifford signs on every nonzero term. Terms with a trivial coordinate vanish on both sides.

In particular, if $r=48n$, the normalized height-two trace $x_\ell$ of the [topological construction](tmf-k2-character-obstruction.md) satisfies

\[
\phi_2(x_\ell)=\Delta^{-2n}Z_V.
\tag{1}
\]

The proof constructs the reference complex lift and its phase, then uses the complete [relative Clifford family](framed-clifford-phase.md). It uses no division by a vanishing Euler value.

## Cubical lift

Write the coordinate representation as the realification of $W=\sum_pq_pp$, of complex dimension $N=r/2$, by pairing equal real characters. Its complex sign weights $w_W(v)=|v|/2$ are divisible by four, and its pair intersections are even. It is an $SU(N)$ representation with $c_2=0$.

Here is an explicit representation-ring description of a lift. Choose basis characters $\chi_i$ of $D^*$ and put $u_i=1-\chi_i$. The products $u_S=\prod_{i\in S}u_i$ form an integral basis of $R(D)$; $u_i^2=2u_i$. If $I$ is the augmentation ideal, then

\[
I^3=\left\{\sum_{\varnothing\ne S}a_Su_S:
4\mid a_i,\quad2\mid a_{ij}\right\}.
\tag{2}
\]

For a rank-zero virtual sign representation $v$, $c_1(v)=c_2(v)=0$ is equivalent to (2). Indeed, writing $x_i=c_1(\chi_i)$, the first condition makes every $a_i$ even, and then

\[
c_2(v)=\sum_i(a_i/2)x_i^2-\sum_{i<j}a_{ij}x_ix_j.
\]

The displayed classes are independent over $\mathbb F_2$. No additional degree-four Bockstein triple class occurs in Chern classes of sums of sign lines. For the formula, $c(a_i(1-\chi_i))=(1+x_i)^{-a_i}$, $c_2(u_i u_j)=-x_ix_j$, and products of at least three $u_i$ have $c_1=c_2=0$.

Moreover $I^3$ is generated additively by $C(\alpha,\beta,\gamma)=(1-\alpha)(1-\beta)(1-\gamma)$, allowing repeated characters. The one- and two-index generators are $u_i^3$ and $u_i^2u_j$; longer products reduce to triples using $u_\alpha u_\beta=u_\alpha+u_\beta-u_{\alpha\beta}$. Choose

\[
W-N=\sum_a n_a C(\alpha_a,\beta_a,\gamma_a).
\tag{3}
\]

Pull back the canonical connective-$K$ lift of each universal triple difference and add these lifts with coefficients $n_a$. Together with a fixed stable identification realizing (3), this specifies a $BU\langle6\rangle$ lift $\ell_0$. Its dependence on the presentation is retained; no independence is needed.

## Spectral Euler evaluation

Let $C$ be the elliptic curve of the height-two spectrum, $J=\mathcal I_C(0)$, and $\omega=J|_0$. Let $s$ be its canonical algebraic cubical section of $\Theta^3J$. At an HKR point $p:D^*\to C[2]$, put $\mathcal L(W)=\bigotimes_\chi J_{p(\chi)}^{q_\chi}$. Equation (3) identifies

\[
\mathcal L(W)\otimes\omega^{-N}
\cong\bigotimes_a(\Theta^3J)_{p(\alpha_a),p(\beta_a),p(\gamma_a)}^{n_a}.
\]

Let $\tau_{\ell_0}$ be the product of the sections $s^{n_a}$ under this identification. Then

\[
\Xi_p(e_\sigma(W,\ell_0))
=\left(\bigotimes_\chi[J_{p(\chi)}\longrightarrow\mathcal O]^{q_\chi}\right)
(\tau_{\ell_0})\in\omega^{-N}.
\tag{4}
\]

This is the cubical construction of the sigma Thom class followed by the zero-section map. The required Thom-line identification and algebraic section are given by [Ando–Hopkins–Strickland, §2.4.5, Corollary 2.52, and Theorem 2.59](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/musix2.pdf#page=23). HKR evaluation pulls these data to the torsion point and commutes with their tensor products. Thus (4) is a spectral formula, not an inference from analytic equality.

Negative $n_a$ invert only nowhere-zero sections of invertible lines. At $p(\chi)=0$, the fibre map $J_0\to\mathcal O$ is zero, so an actual trivial summand makes (4) vanish without an undefined quotient. Changing the identified lift by $H^3(BD;\mathbb Z)$ multiplies (4) by its alternating discrete-torsion bicharacter, as in the reviewed topological construction.

## Explicit phase

On a complex elliptic curve the same algebraic section can be expressed using an odd theta frame. This compatibility is also explicit in [Berwick-Evans–Tripathy, Theorem 7.11](https://arxiv.org/html/1908.02868#S7.SS3). Use

\[
\theta(z+m+n\tau)=(-1)^{m+n}
e^{-\pi i n^2\tau-2\pi i nz}\theta(z).
\]

At $(g,h)\in D^2$, write $a_\alpha=\alpha(g)$, $b_\alpha=\alpha(h)$ and represent its half-period by $(a_\alpha+b_\alpha\tau)/2$. Reducing the pair and triple sums of these representatives in the cubical frame gives

\[
(-1)^{\kappa_{\alpha\beta\gamma}(g,h)}
e^{-\pi i\tau b_\alpha b_\beta b_\gamma},
\qquad
\kappa_{\alpha\beta\gamma}
=a_\alpha b_\beta b_\gamma+b_\alpha a_\beta b_\gamma+b_\alpha b_\beta a_\gamma.
\tag{5}
\]

For completeness, a subset with coordinate sums $A,B$ has carries $M=\lfloor A/2\rfloor$, $L=\lfloor B/2\rfloor$. Its transition sign is $M+L+L(A-2M)$ and its exponential exponent is $L^2+L(B-2L)$. In the three pair factors divided by the triple factor, the pure carry signs cancel, leaving $\kappa$; the exponential exponents leave the product of the three $b$ values. This computes transitions of ideal-line frames even at a zero of their image under the ideal inclusion.

Put $k(g,h)=\sum_a n_a\kappa_a(g,h)\pmod2$. The exponential in (5) sums to $e^{\pi i\tau w_W(h)/4}$, since a cube has negative-weight function $-4b_\alpha b_\beta b_\gamma$. It cancels the half-period theta exponentials. On a nonzero Euler pair, each of the three nontrivial complex character multiplicities is divisible by four: each equals $N$ minus one complex sign weight. Hence the remaining $i$ factor from $\theta(\tau/2)$ is one. The Euler sign on every nonzero pair is exactly $(-1)^{k(g,h)}$.

## Clifford law and normalization

Define

\[
M(x,y,z)=\sum_p q_p p(x)p(y)p(z),
\qquad Q(x)=w_W(x)/4\pmod2.
\]

Pair intersections are even, so $M$ is alternating and $M(t,x,y)=0$. The cube formula gives

\[
\begin{aligned}
k(g,h+h')+k(g,h)+k(g,h')&=M(g,h,h'),\\
k(g+h,u)&=k(g,u)+k(h,u),\\
k(g,g)&=Q(g),\\
k(g,h)+k(h,g)&=Q(g+h)+Q(g)+Q(h).
\end{aligned}
\tag{6}
\]

Thus $\lambda(u)=k(t,u)=k(u,t)$ is linear and $\lambda(t)=0$, using $Q(t)=0$ and $Q(t+u)=Q(u)$. Choose an alternating bilinear form $A$ with $A(t,u)=\lambda(u)$ and change the specified lift by its discrete-torsion class. The adjusted $k'=k+A$ vanishes in both $t$ rows and obeys

\[
k'(t+\beta,t+u)=k'(\beta,u).
\tag{7}
\]

Order the real coordinates by their paired equal-character blocks. The internal ordered Clifford coefficient is $\binom{2q_p}{2}\equiv q_p$, and all cross-block coefficients are even. Therefore

\[
E(\beta u,\beta v)=M(\beta,u,v),
\qquad
E(\beta u,\delta u)+|\beta\delta u|/2=0.
\]

Equations (6) say exactly that $t_\beta(u)=k'(\beta,u)$ has the actual Clifford row polarization and fusion law. Its integral-weight condition is

\[
|\beta|/8+t_\beta(t+\beta)=Q(\beta)+k'(\beta,\beta)=0.
\]

It also has the normalized vacuum row. The frozen actual-module theorem therefore realizes this section as a holomorphic framed extension. Its nonzero Euler signs equal its actual framed signs by (7).

To reach any other actual extension, its full reference difference is a symmetric bilinear form $B$ with $B(v,t+v)=0$. Choose a coordinate functional $\gamma$ representing $B(t,-)$ and set $\eta_\gamma(\beta,u)=\gamma\cdot(\beta u)$. This vanishes on disjoint pairs, and $B_0=B+\eta_\gamma$ is alternating with $t$ in its radical. A further String change by $B_0$ gives exactly the desired disjoint-pair signs. This uses actual relative sections, not arbitrary partial signs.

## Trace and boundary

The reviewed scalar normalization identifies each Euler term with $\eta^{-r}$ times a framed character term after $(g,h)=(t+\beta,t+u)$. With the half-period convention in (5), the theta product is $x^{r-|\beta|-|u|}y^{|\beta|}z^{|u|}$, where $(x,y,z)=(\sqrt{\theta_3/\eta},\sqrt{\theta_4/\eta},\sqrt{\theta_2/\eta})$. Thus its framed indices are interchanged. The actual singular-section identity $t_\beta(u)+t_u(\beta)=|\beta u|/4$ gives equal signs on disjoint pairs, so exchanging the two variables produces exactly the framed sum. Their forbidden terms coincide. The HKR trace and the framed sum both have denominator $|D|$, so summing gives $\eta^{-r}Z_V$. For $r=48n$, $\eta^{-r}=\Delta^{-2n}$, proving (1).

This comparison covers globally even coordinate-character multiplicities. Although every rank-four overlap subgroup has the [matched complex description](sigma-overlap-complex-restriction.md), applying this proof separately to those subgroups alone does not identify compatible full Clifford rows for a general real representation, especially on zero Euler terms. That compatibility is supplied by the additional [partial Thom construction](framed-sigma-comparison.md).

## Review

An independent reader checked the augmentation lemma and the spectral recipe against the primary AHS Thom-line construction, including its direction, degree, and zero handling. The same reader independently checked the theta carries, half-period factors, finite laws, and paired-coordinate Clifford comparison, then passed this complete saved note, including the added relative-family transfer and trace conclusion. The supervising Clifford reader also passed the later explicit holonomy-index clarification in the [final saved review](../msg/fusion-review-saved-framed-sigma-2026-10-06.md). No checker inventory was rerun; the reviews directly checked the exact algebra and cited Thom-line construction.
