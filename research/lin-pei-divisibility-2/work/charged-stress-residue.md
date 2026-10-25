# Charged stress residue

## Scope

The total Virasoro stress state gives an explicitly computable part of the specific charged operator \(\Omega_{m,n}\). Splitting the actual base coevaluation at both required weights gives

\[
o(\Omega_{m,n})\big|_{V_n}
=\delta_N\operatorname{id}_{V_n}+\mathcal R_{m,n},
\qquad
\delta_N\in\frac14+2\mathbb Z_{(2)}.
\tag{1}
\]

The remainder in (1) is defined by the actual orthogonal complementary coevaluations. It is not discarded. In particular, their integral conductors can retain the stress-line denominators even when the full base lattice is unimodular. The calculation identifies a precise complementary trace cancellation needed for an arithmetic improvement; the isolated quarter residue does not prove failure or divisibility of the full trace.

## Actual setup

Use the notation and actual products of [the charged sewing reduction](charged-sewing-reduction.md) and [the higher-Zhu operator construction](charged-higher-zhu-operator.md):

\[
U=(V^{\otimes m})^{C_m},\qquad
B=U\otimes U,\qquad
N=2nm,\qquad
c_B=24N,
\tag{2}
\]

where \(c_V=24n\) and the prime \(m>\max(2n,3)\). The charged module \(\mathcal M\) has lowest space

\[
\mathcal M_N\cong V_n\otimes V_n,
\qquad
\operatorname{Tr}_{\mathcal M_N}J=d_n.
\tag{3}
\]

Every state of this lowest space is primary for the total Virasoro algebra. The physical reflection \(r=1\otimes r_0\) fixes the total conformal vector and all its Virasoro descendants.

For actual Gram-dual bases at weights \(N\) and \(2N\), the retained classes are

\[
K_N=\sum_\alpha\Theta_N(b_\alpha,r b^\alpha),\qquad
C_{2N}=\sum_\beta\tau(r d^\beta)*d_\beta.
\tag{4}
\]

Here \(\Theta_N(b,c)\) represents \(S_b^\dagger S_c\) on the charged top, \(S_bx=x_{-1}b\), and \(\tau=e^{L_1}(-1)^{L_0}\) is the bilinear adjoint anti-involution. The actual selected operator and trace are

\[
\begin{aligned}
\Omega_{m,n}&=\Phi_{m,n}\bigl(\mu_{r_0}(K_N-C_{2N})\bigr),\\
E_0&=m\operatorname{Tr}_{V_n}\bigl(o(\Omega_{m,n})\bigr).
\end{aligned}
\tag{5}
\]

Only its selected \(V_n\) block is evaluated below. No scalar assertion about the full higher Zhu algebra is made.

## Orthogonal split

Normalize the invariant bilinear form by \((\mathbf1,\mathbf1)=1\), and put

\[
b=L_{-N}\mathbf1,\qquad d=L_{-2N}\mathbf1.
\tag{6}
\]

Their nonzero norms are

\[
\begin{aligned}
\beta_N=(b,b)&=\frac{c_B}{12}N(N^2-1)
=2N^2(N^2-1),\\
\beta_{2N}=(d,d)&=\frac{c_B}{12}(2N)(4N^2-1)
=4N^2(4N^2-1).
\end{aligned}
\tag{7}
\]

Consequently the actual weight spaces have nondegenerate orthogonal decompositions

\[
B_N=\mathbb Cb\perp b^\perp,\qquad
B_{2N}=\mathbb Cd\perp d^\perp.
\tag{8}
\]

The projections onto the first summands are

\[
P_N(u)=\frac{(u,b)}{\beta_N}b,\qquad
P_{2N}(u)=\frac{(u,d)}{\beta_{2N}}d.
\tag{9}
\]

Both projections and complements commute with \(r\). Writing \(\Gamma_s\) for the actual coevaluation tensor at weight \(s\), the simultaneous split is

\[
\Gamma_N=\frac{b\otimes b}{\beta_N}+\Gamma_N^\perp,
\qquad
\Gamma_{2N}=\frac{d\otimes d}{\beta_{2N}}+\Gamma_{2N}^\perp.
\tag{10}
\]

Define \(K_N^\perp\) and \(C_{2N}^\perp\) by applying the contractions in (4) to the corresponding complementary tensors. Then, with the same representative convention for \(\Theta_N\),

\[
\begin{aligned}
K_N&=\frac{\Theta_N(b,b)}{\beta_N}+K_N^\perp,\\
C_{2N}&=\frac{\tau(d)*d}{\beta_{2N}}+C_{2N}^\perp.
\end{aligned}
\tag{11}
\]

These are actual coevaluation decompositions. The reflection fixes \(b,d\), so no reflected charged state or unchosen extension lift appears in (11).

## Primary stress product

Let \(x\) be a charged top state of weight \(N\). The primary commutator

\[
[L_p,x_q]=\bigl((p+1)(N-1)-q\bigr)x_{p+q}
\tag{12}
\]

and creation from the vacuum give

\[
S_bx=x_{-1}L_{-N}\mathbf1
=L_{-N}x+A_NL_{-1}^Nx,
\qquad
A_N=\frac{N(N-2)}{N!}.
\tag{13}
\]

All inner products in the next calculation use the invariant bilinear pairing with the oppositely charged top. On a primary vector of weight \(N\), the Virasoro relations give

\[
\begin{aligned}
L_NL_{-N}x&=2N^4x,\\
L_NL_{-1}^Nx&=N(N+1)!x,\\
L_1^NL_{-1}^Nx&=N!(2N)_N x.
\end{aligned}
\tag{14}
\]

Here \((2N)_N=(2N)(2N+1)\cdots(3N-1)\). Thus

\[
\begin{aligned}
S_b^\dagger S_b\big|_{\mathcal M_N}
&=T_N\operatorname{id}_{\mathcal M_N},\\
T_N
&=2N^4+2A_NN(N+1)!+A_N^2N!(2N)_N\\
&=N^2\left[
2(2N^2-N-2)+(N-2)^2\binom{3N-1}{N}
\right].
\end{aligned}
\tag{15}
\]

Nondegeneracy of the charged top pairing makes this an operator identity. Dividing by the actual stress norm gives the contribution of the first term in (11):

\[
\boxed{
\lambda_N=\frac{T_N}{\beta_N}
=\frac{2(2N^2-N-2)+(N-2)^2\binom{3N-1}{N}}
{2(N^2-1)}.}
\tag{16}
\]

This evaluation uses the full descendant return in (13), including its cross term.

## Shifted stress return

For every \(s\geq2\), the derivative identity for the conformal vector yields

\[
o(L_{-s}\mathbf1)=(-1)^s(s-1)L_0.
\tag{17}
\]

In particular, \([d]=(2N-1)[\omega_B]\) in the ordinary Zhu algebra, and \(\tau([d])=[d]\). Since \(L_0=N\) on \(\mathcal M_N\), the second stress contribution in (11) is

\[
\boxed{
\mu_N=\frac{((2N-1)N)^2}{\beta_{2N}}
=\frac{2N-1}{4(2N+1)}.}
\tag{18}
\]

Both (16) and (18) are scalar operators on the tensor-product top. Under the identification supplied by \(f:U_{1,0}\to U_{-1,0}\), the map induced by \(\mu_{r_0}\) is the linear multiplication map
\(\operatorname{End}(V_n)\otimes\operatorname{End}(V_n)\to\operatorname{End}(V_n)\). It sends a scalar identity on the product top to the same scalar identity on \(V_n\). This uses the actual representation and does not require \(\mu_{r_0}\) to be an algebra homomorphism.

Define the retained selected operator by

\[
\mathcal R_{m,n}
=\rho_+\!\left(\mu_{r_0}(K_N^\perp-C_{2N}^\perp)\right),
\qquad
\delta_N=\lambda_N-\mu_N.
\tag{19}
\]

Equations (11), (16) and (18) prove (1) and the exact trace identity

\[
\boxed{
\frac{E_0}{m}=\delta_Nd_n+\operatorname{Tr}_{V_n}\mathcal R_{m,n}.}
\tag{20}
\]

The operator \(\mathcal R_{m,n}\) retains the complete complementary base multiplication and pairing. Formula (20) is not a truncation of those data.

## Dyadic residue

Since \(N\) is even, the numerator of (16) is divisible by four and \(N^2-1\) is odd. Therefore

\[
\lambda_N\in2\mathbb Z_{(2)}.
\tag{21}
\]

The other term has the exact rearrangement

\[
\mu_N=\frac{N}{2N+1}-\frac14,
\qquad
\frac{N}{2N+1}\in2\mathbb Z_{(2)}.
\tag{22}
\]

It follows that

\[
\boxed{
\delta_N\in\frac14+2\mathbb Z_{(2)},\qquad
4\delta_N\in1+8\mathbb Z_{(2)},\qquad
v_2(\delta_N)=-2.}
\tag{23}
\]

The exact Virasoro derivation above was also checked by finite Gram recursion at \(N=2,4,6,8\); this check concerns universal mode identities and uses no VOA family enumeration.

## Complement conductor

The arithmetic qualification can be made exact at the level of the split itself. Let \(R\) be a characteristic-zero discrete valuation ring of residue characteristic two, with uniformizer \(\pi\). Suppose the actual base form and stress states are defined over its fraction field, and choose an integral nondegenerate finite free lattice \(L_s\subset B_s\) containing the stress vector \(v_s=L_{-s}\mathbf1\), for \(s=N,2N\). Assume \(r\) preserves these lattices. No global integral VOA model is inferred from these finite hypotheses.

Write

\[
\begin{aligned}
e_s&=\max\{e\geq0:v_s\in\pi^eL_s\},\\
(v_s,L_s)&=\pi^{t_s}R,\\
\gamma_s&=\min\{c\geq0:\pi^cL_s^\vee\subseteq L_s\}.
\end{aligned}
\tag{24}
\]

The exact denominator conductor of the rank-one projector in (9), measured in \(\operatorname{End}_R(L_s)\), is

\[
c(P_s)=\max\bigl(0,v_\pi(\beta_s)-e_s-t_s\bigr).
\tag{25}
\]

Indeed, \(P_s(L_s)=\beta_s^{-1}\pi^{t_s}Rv_s\). The complementary projector \(1-P_s\) has the same conductor, since either projector is the difference of the other from the integral identity.

The stress coevaluation tensor has the exact conductor, measured in the ambient lattice \(L_s\otimes_RL_s\),

\[
\ell_s=
\max\bigl(0,v_\pi(\beta_s)-2e_s\bigr).
\tag{26}
\]

The full tensor \(\Gamma_s\) has conductor \(\gamma_s\). Consequently

\[
c(\Gamma_s^\perp)\leq\max(\gamma_s,\ell_s),
\quad\text{with equality to }\ell_s
\text{ if }\ell_s>\gamma_s.
\tag{27}
\]

The equality follows because a tensor with strictly smaller denominator cannot cancel the leading nonintegral part of the stress tensor. These are conductors in the ambient tensor lattice; no unimodularity of the restricted pairing on \(L_s\cap v_s^\perp\) is asserted.

For example, if \(L_s\) is unimodular and \(v_s\) is primitive, then \(e_s=t_s=\gamma_s=0\). Both the projector conductor and the complementary coevaluation conductor equal \(v_\pi(\beta_s)\). With \(e_R=v_\pi(2)\) and \(\nu=v_2(N)\), equation (7) gives

\[
\begin{aligned}
v_\pi(\beta_N)&=e_R(1+2\nu),\\
v_\pi(\beta_{2N})&=e_R(2+2\nu).
\end{aligned}
\tag{28}
\]

Thus even this favorable full-lattice hypothesis leaves a nonintegral complementary coevaluation. Neither primitivity nor unimodularity is assumed for the actual VOA. Equations (24)–(27) retain the exact dependence when either property fails. Subsequent mode contractions and the permutation-coordinate action still have their own actual conductor inputs.

## Remaining trace condition

Over any such local field in which (20) is defined, the odd prime \(m\) is a unit. For every integer \(a\geq0\), equation (20) is the exact equivalence

\[
E_0\in2^aR
\quad\Longleftrightarrow\quad
\operatorname{Tr}_{V_n}\mathcal R_{m,n}
\equiv-\delta_Nd_n\pmod{2^aR}.
\tag{29}
\]

At the integrality level \(a=0\), its required complementary residue is

\[
\operatorname{Tr}_{V_n}\mathcal R_{m,n}
\equiv-\frac{d_n}{4}\pmod R.
\tag{30}
\]

No integrality of either trace in (20) has been supplied automatically. The concrete new calculation is the specific scalar part (16), (18), its dyadic residue (23), and the simultaneous complementary conductor record (25)–(28). An arithmetic conclusion for the full charged correction requires the actual complementary trace in (29).
