# Elliptic return contact of the critical sphere primitive

The actual sphere primitive deforms under elliptic sewing by a definite vacuum return term:

\[
d_qh_n=c_n-Dq^nc_0.
\]

Its coherent tensor square also deforms integrally, without averaging over the swap. The ordinary elliptic return is a chain map and kills these boundaries. The selected weight-two sewing evaluator retains the original marked quadratic defect. Replacing ordinary energy by cylinder energy moves the entire stress contact to the vacuum return; it does not remove that contact.

These calculations give an actual finite seam source and identify the additional two-loop sewing compatibility still required. They do not prove the distinguished vanishing or identify the whole integral seam complex with global elliptic chiral homology. These are new author derivations awaiting independent review. The unit entry was reread in full for this batch.

## Source and convention

Use the arithmetic representative and integral conformal seed \(S\) from [conformal-dvr-seed.md](conformal-dvr-seed.md), over a characteristic-zero DVR \(R\) with fraction field \(K\). Put

\[
c=24n,\qquad D=\operatorname{rank}_R S_n,\qquad
\kappa=\frac D{12},\qquad \tau=\kappa\omega.
\]

The letter \(c\) in the displayed central-charge formula is not used below for a chain until explicitly renamed. Take the even grade-two seed \(M=S_2\) of [discriminant-quadratic.md](discriminant-quadratic.md). The distinguished value is

\[
a_n=nq(t)=\frac{n^2D^2}{24}\bmod R,
\qquad t=\tau+M\in M^\#/M.
\tag{1}
\]

Let \(S^\vee\) be the literal restricted linear dual. Its identification with \(S^\#\) always uses the inherited invariant form. Write the actual [sphere primitive](holomorphic-vacuum-nullhomotopy.md#a-finite-sphere-primitive-with-the-original-dual) as

\[
c_n=\sum_i\varphi_i\otimes u_i,\qquad
c_0=\varphi_0\otimes\mathbf1,\qquad
h_n=\sum_i z^{-1}u_i\otimes\varphi_i\otimes\mathbf1,
\]

where \(u_i\) and \(\varphi_i\) are dual bases of \(S_n\) and \(S_n^\vee\). Thus \(d h_n=c_n-Dc_0\) before sewing.

Throughout this note \(c_m\) is an **unweighted** zero-chain. The power \(q^{m-n}\) belongs to its return functional. Equivalently one may weight the propagator by \(q^m\) and then use ordinary evaluation, but these conventions must not be applied simultaneously.

## The deformed primitive and actual return map

For a homogeneous mode \(A=a_j\) of degree

\[
d=\operatorname{wt}(a)-j-1,
\]

crossing the elliptic seam conjugates it by \(q^{L_0}\):

\[
q^{L_0}Aq^{-L_0}=q^dA.
\tag{2}
\]

The corresponding two-endpoint boundary is

\[
d_q(A\otimes\varphi\otimes v)
=\varphi\otimes Av-q^d(\varphi\circ A)\otimes v.
\tag{3}
\]

For unrestricted positive and negative mode degrees, (3) is written over the punctured Laurent base. The [actual integral node construction](nodal-twisted-trace.md) supplies its Rees version and the associated mode-path trace map. On the selected creator chain \(h_n\), all powers used below are nonnegative, so the entire small complex is already over \(R[[q]]\).

Define the physical return on zero-chains by

\[
\rho_q(\varphi\otimes v)=\varphi(q^{L_0-n}v).
\tag{4}
\]

For a term of total degree zero, with \(v\in S_r\) and \(\varphi\) supported in grade \(r+d\), the two contributions in \(\rho_qd_q\) are

\[
q^{r+d-n}\varphi(Av)
\quad\text{and}\quad
q^dq^{r-n}\varphi(Av).
\]

They cancel exactly. Thus (4), with zero on positive chain degree, is the actual trace chain map on this seam complex. This is the mode form of the standard torus cyclicity identity; the field version is van Ekeren–Heluani, [arXiv:2103.06322v1, Lemma 7.2](https://arxiv.org/html/2103.06322v1#S7), equation (7.2).

The creation mode \((u_i)_{-1}\) has degree \(n\). Applying (3) to the original chain, without changing either dual endpoint, gives

\[
\boxed{d_qh_n=c_n-Dq^nc_0.}
\tag{5}
\]

Both endpoint terms have return \(D\):

\[
\rho_q(c_n)=D,
\qquad
\rho_q(Dq^nc_0)=D.
\tag{6}
\]

In contrast, applying the same physical return to the *undeformed* sphere boundary gives

\[
\rho_q(c_n-Dc_0)=D(1-q^{-n}).
\tag{7}
\]

Consequently a trace-compatible elliptic chain cannot have boundary \(c_n-Dc_0\) at generic \(q\) when \(D>0\). The vacuum return correction in (5) is forced, rather than optional.

## What the nodal fiber omits

Use the unshifted return \(\rho_q^+=q^n\rho_q\), which is regular at \(q=0\). Equation (5) says

\[
c_n=d_qh_n\pmod{q^n},
\qquad
\rho_q^+(c_n)=Dq^n.
\tag{8}
\]

Thus the critical coevaluation is a boundary through order \(n-1\), and its first return term is exactly \(Dq^nc_0\). The physical factor \(q^{-n}\) selects this \(n\)-th jet. Passing only to the nodal fiber discards it.

Specializing the algebraic twist to \(q=1\) recovers the original untwisted sphere formula, but \(q=1\) is not the nodal specialization of the Tate smoothing. The node is \(q=0\). This distinction matters when comparing a normalization formula on the sphere to smoothing data on the elliptic curve.

The general characteristic-zero nodal gluing theorem does not by itself provide the integral smoothing comparison used in an arithmetic conclusion. Nafcha's [arXiv:2603.30037v3](https://arxiv.org/html/2603.30037v3), Theorem 1.3 and its subsequent discussion, distinguishes derived gluing at the node from sewing over its formal neighborhood. Here (5)–(8) are explicit calculations in the retained integral seam source.

## The stress contact is the derivative of the seam boundary

Let \(\partial=q\,d/dq\), and differentiate the coefficients of (3), holding its chain generators fixed. Write

\[
\beta_q=\partial d_q.
\]

For the selected primitive,

\[
\boxed{\beta_qh_n=-nDq^nc_0.}
\tag{9}
\]

Define the ordinary stress insertion on zero-chains by

\[
F_{\omega,q}(\varphi\otimes v)
=\varphi(L_0q^{L_0-n}v).
\]

Differentiating \(\rho_qd_q=0\) gives the exact contact identity

\[
\boxed{F_{\omega,q}d_q=-\rho_q\beta_q.}
\tag{10}
\]

Indeed the derivative of the map \(\rho_q\), on fixed generators, is \(F_{\omega,q}-n\rho_q\), and the extra term annihilates \(d_q\). Multiplying (10) by \(\kappa\) gives the actual trace-state insertion. In particular,

\[
F_{\tau,q}d_qh_n=\kappa nD
=\frac{nD^2}{12}=\mathcal T_2,
\]

and hence

\[
\boxed{a_n=-\frac{nD}{24}\rho_q\beta_qh_n\bmod R.}
\tag{11}
\]

The coefficient \(nD/24\) in (11) is part of the selected evaluator. The integral chain \(\beta_qh_n\) does not make this coefficient integral.

The cylinder stress is \(L_0-n\). This is the usual central-charge shift under the exponential coordinate; see van Ekeren–Heluani, [§2.8 and equation (9.19)](https://arxiv.org/html/2103.06322v1#S2), where the conformal vector becomes \((2\pi i)^2(\omega-c\mathbf1/24)\). Define

\[
F_{\tau,q}^{\mathrm{cyl}}
=F_{\tau,q}-\kappa n\rho_q.
\tag{12}
\]

The two endpoint values are then

| Endpoint | \(\rho_q\) | \(F_{\tau,q}\) | \(F_{\tau,q}^{\mathrm{cyl}}\) |
| --- | --- | --- | --- |
| \(c_n\) | \(D\) | \(\mathcal T_2\) | \(0\) |
| \(Dq^nc_0\) | \(D\) | \(0\) | \(-\mathcal T_2\) |

Thus cylinder normalization moves the complete contact to the vacuum endpoint:

\[
F_{\tau,q}^{\mathrm{cyl}}d_qh_n
=F_{\tau,q}d_qh_n=\mathcal T_2.
\tag{13}
\]

The critical energy vanishes on \(c_n\), but the marked boundary evaluation does not.

## A coherent quadratic deformation

Write, for this section only,

\[
c=c_n,\qquad v=Dc_0,\qquad h=h_n,
\qquad x=q^n,
\qquad d_qh=c-xv.
\]

The integral chains

\[
K_q=h\otimes c+xv\otimes h,
\qquad J_q=h\otimes h
\tag{14}
\]

satisfy

\[
\boxed{
d_qK_q=c\otimes c-x^2v\otimes v,
\qquad
(\sigma-1)K_q=d_qJ_q,
\qquad
(\sigma+1)J_q=0,
}
\tag{15}
\]

where \(\sigma\) is the Koszul swap. The proof is the same direct tensor differential calculation as for the sphere, with its vacuum endpoint now weighted by \(x\). The odd chain degree of \(h\) supplies \(\sigma J_q=-J_q\). No average and no division by two are used.

The return of the two endpoint tensors in (15) is \(D^2\), so their difference has zero ordinary elliptic return. To retain two independent critical selections in a full generating series, use independent parameters \(q_1,q_2\):

\[
K_{12}=h_1\otimes c_2+q_1^nv_1\otimes h_2,
\qquad
 dK_{12}=c_1\otimes c_2-(q_1q_2)^nv_1\otimes v_2.
\tag{16}
\]

Swapping both the factors and the parameters gives the same coherence with \(J=h_1\otimes h_2\). Taking a constant coefficient after first identifying the parameters would mix other physical grades in a full trace series; it is not a substitute for the two separate critical selections.

The logarithmic variation of the common-parameter square is also explicit. Set

\[
W_q=\partial K_q=nxv\otimes h,
\qquad \partial J_q=0,
\]

and let \(\beta_q^{(2)}\) be the derivative of the tensor-product differential. Then

\[
\boxed{
 d_qW_q+\beta_q^{(2)}K_q=-2nx^2v\otimes v,
\qquad
(\sigma-1)W_q=\beta_q^{(2)}J_q.
}
\tag{17}
\]

These identities record the mixed stress/symmetry contact, including its factor two.

## The actual weight-two bridge still sees the marked defect

The returned trace-state map is

\[
\Theta_q(\varphi\otimes v)(a)
=\varphi(o(a)q^{L_0-n}v),\qquad a\in M.
\tag{18}
\]

It uses integral zero modes to produce a functional in the original \(M^\#\) after extension of scalars. On the selected endpoints,

\[
\Theta_q(c_n)=\tau,
\qquad
\Theta_q(Dq^nc_0)=0.
\tag{19}
\]

There is a literal two-return, weight-two bridge evaluator

\[
\Psi_{q_1,q_2}(z_1\otimes z_2)
=\frac n2B\bigl(\Theta_{q_1}(z_1),\Theta_{q_2}(z_2)\bigr).
\tag{20}
\]

For clarity, if \(a_j\) is a basis of \(M\) and \(a^j\) its original \(B\)-dual, then (20) is the finite actual mode expression

\[
\frac n2\sum_j
F_{a_j,q_1}(z_1)F_{a^j,q_2}(z_2).
\tag{21}
\]

The dual bridge states \(a^j\) need not lie in \(M\); this is the inherited pairing, not a replacement integral pairing. On the quadratic boundary (16),

\[
\boxed{
\Psi_{q_1,q_2}(dK_{12})
=\frac n2B(\tau,\tau)
=\frac{n^2D^2}{24}.
}
\tag{22}
\]

Thus the scalar selected from the two returned sphere primitives is exactly the original marked defect. It is independent of the sewing parameters on this finite critical source.

This persistence has a precise chain explanation. In the small tensor complex let \(I_v\) be the subcomplex generated by tensors with at least one vacuum endpoint \(v\). All deformation terms in \(d_q-d\), \(K_q-K\), \(W_q\), and the right sides of (17) lie in \(I_v\). Modulo \(I_v\), the complex is independent of \(q\), with \(dh=c\). The evaluator (20) kills \(I_v\) because \(\Theta_q(v)=0\). Therefore the explicit seam return and its stress variation cannot alter the secondary quadratic obstruction already computed on the sphere.

The additional datum required is a genuine chiral sewing extension of the bridge evaluator (20) across \(J_q=h_n\otimes h_n\), with its two-insertion collision terms and original weight-two duality retained. A correction supported only in the displayed vacuum-return subcomplex cannot supply it. Ordinary trace cyclicity constructs (4), but it does not extend the dual-state bridge (21) through those higher chains.

## The same contact in the full torus character

There is an independent exact operator check that retains the full character. Put

\[
Z(q)=\operatorname{Tr}_Vq^{L_0-n},\qquad
A=o(\tau)=\kappa L_0,
\qquad A_{\mathrm{cyl}}=\kappa(L_0-n).
\]

Coefficientwise differentiation of the actual trace gives

\[
\begin{aligned}
\operatorname{Tr}(Aq^{L_0-n})&=\kappa(\partial+n)Z,\\
\operatorname{Tr}(A_{\mathrm{cyl}}q^{L_0-n})&=\kappa\partial Z,\\
\operatorname{Tr}\bigl((A^2-A_{\mathrm{cyl}}^2)q^{L_0-n}\bigr)
&=\kappa^2(2n\partial+n^2)Z.
\end{aligned}
\tag{23}
\]

Every logarithmic derivative of a Laurent series has zero constant coefficient. Therefore

\[
\begin{aligned}
\operatorname{CT}\operatorname{Tr}(A_{\mathrm{cyl}}q^{L_0-n})&=0,\\
\operatorname{CT}\operatorname{Tr}(A_{\mathrm{cyl}}^2q^{L_0-n})&=0,\\
\frac n2\operatorname{CT}\operatorname{Tr}(Aq^{L_0-n})&=\frac{n^2D^2}{24},\\
\operatorname{CT}\operatorname{Tr}(A^2q^{L_0-n})&=\frac{n^2D^3}{144}=\mathcal T_3.
\end{aligned}
\tag{24}
\]

In particular the entire original cubic survives as the constant coefficient of the return contact in the last line of (23). Killing critical cylinder energy while dropping that return term would discard the selected scalar itself.

The established advance is the explicit deformation (5), coherent quadratic source (14)–(17), and exact returned bridge (20)–(22). A global holomorphic compatibility forcing (22) to be integral has not been constructed. The full elliptic field comparison must preserve the nodal jet, the vacuum return contact, and the two-insertion bridge; none is removed by the generic vanishing of the critical cylinder energy.
