# Ghost supersymmetry and the relative BRST map

Research date: 2026-10-28. The entry was reread in full. The Berkovits–Vafa embedding gives a universal algebraic \(N=1\) completion of the charge-26 matter algebra constructed from the original VOA and the shifted Lorentzian lattice. The additional result here is an explicit deformation retract of the ordinary \(b_0\)-relative complex in the Neveu–Schwarz picture \(-1\), at each original additive lattice momentum. Consequently its relative Euler index remains

\[
I_Q(\alpha)=\dim V_{\,n-(\alpha-Q)^2/2},
\qquad I_Q(Q)=\dim V_n.
\tag{1}
\]

The construction uses nonunitary ghost fields and does not produce a positive-energy holomorphic VOA in the target class, a unitary conformal net, or a TMF lift. It supplies an actual supersymmetric BRST comparison, with no divisibility conclusion. The derivation below is an author result, not an independent review.

## Matter and convention

Use the charge-26 matter algebra \(M=V\otimes V_{II_{1,1},Q}\) from [the shifted BRST construction](brst-denominator.md#critical-brst-construction-at-general-charge). For \(n\ge2\),

\[
Q=e+(n-1)f,\qquad Q^2=2(n-1),\qquad
h_Q(\alpha)=\frac{\alpha^2}{2}-(Q,\alpha).
\]

For \(n=1\), take \(Q=0\). Write \(T_{\mathrm m}\) for the resulting matter stress tensor. The whole indefinite-lattice algebra is not bounded below, but every fixed momentum sector is bounded below with finite-dimensional weight spaces. The original momentum is \(\alpha\), without recentering.

There are three independent ghost pairs:

| Pair | Statistics | Conformal weight |
| --- | --- | --- |
| \(b,c\) | Odd | \(2,-1\) |
| \(b_1,c_1\) | Odd | \(3/2,-1/2\) |
| \(\beta,\gamma\) | Even | \(3/2,-1/2\) |

Normal ordering is understood. The nonzero elementary OPEs are

\[
b(z)c(w)\sim c(z)b(w)\sim\frac1{z-w},\quad
b_1(z)c_1(w)\sim c_1(z)b_1(w)\sim\frac1{z-w},
\]

\[
\beta(z)\gamma(w)\sim-\frac1{z-w},\qquad
\gamma(z)\beta(w)\sim\frac1{z-w}.
\tag{2}
\]

All residues below include \(1/(2\pi i)\). The original \(bc\) ghost degree is extended by \(\deg\gamma=1,\deg\beta=-1,\deg b_1=\deg c_1=0\). The quartet vacuum is assigned degree zero. This fixes the otherwise harmless picture-dependent additive shift in ghost degree.

## The universal local embedding

[Berkovits–Vafa, arXiv:hep-th/9310170v1, §1, equations (1)–(2)](https://arxiv.org/pdf/hep-th/9310170v1), constructs

\[
\begin{aligned}
T_{\mathrm s}
&=T_{\mathrm m}-\frac32b_1\partial c_1
-\frac12(\partial b_1)c_1
+\frac12\partial^2(c_1\partial c_1),\\
G_{\mathrm s}
&=b_1+c_1\bigl(T_{\mathrm m}+(\partial c_1)b_1\bigr)
+\frac52\partial^2c_1.
\end{aligned}
\tag{3}
\]

These fields satisfy the \(N=1\) OPE with central charge \(15\):

\[
G_{\mathrm s}(z)G_{\mathrm s}(w)
\sim\frac{10}{(z-w)^3}+\frac{2T_{\mathrm s}(w)}{z-w}.
\tag{4}
\]

The formula depends on the matter system only through its charge-26 Virasoro OPE. It therefore applies to the present momentum-graded matter algebra, including nonunitary \(V\).

Use the normalization of [Ishikawa–Kato, arXiv:hep-th/9311139v1, equations (8)–(12)](https://arxiv.org/pdf/hep-th/9311139v1):

\[
\begin{aligned}
d_{\mathrm s}
&=\operatorname{Res}\left(
cT_{\mathrm s}-\frac12\gamma G_{\mathrm s}
+bc\partial c-\frac14b\gamma^2
+\frac12(\partial c)\beta\gamma-c\beta\partial\gamma
\right),\\
d_{\mathrm b}
&=\operatorname{Res}\left(cT_{\mathrm m}+bc\partial c\right),\\
d_{\mathrm q}
&=-\frac12\operatorname{Res}(b_1\gamma),\\
R&=\operatorname{Res}\left[
c_1\left(
\frac12\gamma b-3(\partial c)\beta-2c\partial\beta
-\frac12(\partial c_1)cb+\frac14\beta\gamma\partial c_1
\right)\right].
\end{aligned}
\tag{5}
\]

Their similarity identity is

\[
S d_{\mathrm s}S^{-1}=d_{\mathrm b}+d_{\mathrm q},
\qquad S=e^R.
\tag{6}
\]

All terms have lattice momentum zero. The residue \(R\) has ghost degree zero and conformal weight zero as an operator. The improvement in (3) changes neither \(L_{-1}\) nor \(L_0\), because the residues of \(\partial^2(c_1\partial c_1)\) against \(1\) and \(z\) vanish. Thus \(S\) preserves the total \(L_0\) grading relevant below.

The source also gives the conjugated total stress tensor, equation (15):

\[
S T_{\mathrm{tot}}S^{-1}
=T_{\mathrm m}+T_{bc}+T_{\mathrm q},\quad
T_{bc}=-2b\partial c-(\partial b)c,
\]

\[
T_{\mathrm q}
=-\frac32b_1\partial c_1-\frac12(\partial b_1)c_1
-\frac32\beta\partial\gamma-\frac12(\partial\beta)\gamma.
\tag{7}
\]

## The transformed relative antighost

A similarity of absolute BRST complexes alone does not identify their usual relative subcomplexes, because \(R\) does not commute with \(b_0\). Here the transformed antighost can be computed exactly.

Set

\[
B_{\mathrm q}(z)=3\beta\partial c_1+(\partial\beta)c_1,
\qquad
B_{\mathrm q,0}=\operatorname{Res}_z zB_{\mathrm q}(z).
\tag{8}
\]

**Proposition.** With the conventions (2),

\[
\boxed{
S b(z)S^{-1}=b(z)+B_{\mathrm q}(z),\qquad
\{d_{\mathrm q},B_{\mathrm q}(z)\}=T_{\mathrm q}(z).
}
\tag{9}
\]

In particular,

\[
S b_0S^{-1}=b_0+B_{\mathrm q,0},
\qquad
\{d_{\mathrm q},B_{\mathrm q,0}\}=L_{0,\mathrm q},
\qquad
B_{\mathrm q,0}^2=0.
\tag{10}
\]

**Proof.** Write \(u=c_1\partial c_1\) and \(\delta=[R,-]\). Direct contraction with (5) gives

\[
\delta c_1=0,\qquad
\delta\beta=\frac12c_1b+\frac14u\beta,\qquad
\delta b=B_{\mathrm q}+\frac12ub.
\tag{11}
\]

Since the fields \(c_1,\partial c_1,\beta,b\) have no mutual singular OPE apart from the unrelated conjugate fields absent here, the resulting products can be reordered with their ordinary parity signs. One obtains

\[
\delta B_{\mathrm q}=-ub,\qquad
uB_{\mathrm q}=u^2=0,
\]

\[
\delta^2b=-ub,\qquad\delta^3b=0.
\tag{12}
\]

The two \(ub\) contributions in \(b+\delta b+\delta^2b/2\) cancel, proving the first identity in (9). For the second,

\[
\{d_{\mathrm q},c_1\}=-\frac12\gamma,\qquad
[d_{\mathrm q},\beta]=-\frac12b_1.
\]

Applying this odd derivation to (8) gives exactly \(T_{\mathrm q}\) in (7). Finally, \(B_{\mathrm q}(z)B_{\mathrm q}(w)\) has no singular OPE, so its odd modes anticommute. ∎

This calculation retains the ordinary original antighost \(b_0\); it does not silently replace the definition of relative cohomology.

## Neveu–Schwarz picture and finite contraction

Work in the unbosonized \(\beta\gamma\) Fock module of NS picture \(-1\). Its vacuum is characterized by \(\beta_r\Omega_{\beta\gamma}=\gamma_r\Omega_{\beta\gamma}=0\) for \(r\ge1/2\), and has weight \(1/2\). In bosonized notation it is \(e^{-\phi}|0\rangle\); no \(\xi_0\) or large-Hilbert-space extension is included.

For the fermionic pair, take the filled vacuum \(c_{1,1/2}|0\rangle_{b_1c_1}\), of weight \(-1/2\). It has the matching annihilation conditions \(b_{1,r}=c_{1,r}=0\) for \(r\ge1/2\). The quartet vacuum is therefore

\[
\Omega_{\mathrm q}
=c_{1,1/2}|0\rangle_{b_1c_1}
\otimes|-1\rangle_{\beta\gamma},
\qquad L_{0,\mathrm q}\Omega_{\mathrm q}=0.
\tag{13}
\]

All its quartet creation modes have positive half-integral energy. Thus

\[
\mathcal F_{\mathrm q}
=\mathbb C\Omega_{\mathrm q}\oplus
\bigoplus_{E>0}\mathcal F_{\mathrm q}[E],
\tag{14}
\]

with finite-dimensional energy spaces. Both \(d_{\mathrm q}\) and \(B_{\mathrm q,0}\) kill the unique weight-zero vacuum. On positive quartet energy define

\[
h_{\mathrm q}=\frac{B_{\mathrm q,0}}{L_{0,\mathrm q}},
\qquad h_{\mathrm q}\Omega_{\mathrm q}=0.
\tag{15}
\]

Equations (10) give the actual chain contraction

\[
d_{\mathrm q}h_{\mathrm q}+h_{\mathrm q}d_{\mathrm q}
=1-i_{\mathrm q}p_{\mathrm q},\qquad h_{\mathrm q}^2=0,
\tag{16}
\]

where \(i_{\mathrm q}(1)=\Omega_{\mathrm q}\) and \(p_{\mathrm q}\) is projection to the weight-zero line.

At fixed \(\alpha\) and total \(L_0\), every state space in the NS construction is finite-dimensional. Matter is bounded below at fixed momentum; the ordinary \(bc\) Fock space has lower bound \(-1\); and the quartet has nonnegative energy. Moreover \(R\) increases the \(c_1\)-minus-\(b_1\) charge by one or two. That charge is bounded on each such finite weight space. Hence \(R\) is locally nilpotent there, and \(e^{\pm R}\) are finite sums on every state. No analytic completion or convergence assumption is used in (6).

## Relative deformation retract

Let

\[
\mathcal C_{\mathrm s,\mathrm{rel}}(\alpha)
=\ker b_0\cap\ker L_{0,\mathrm{tot}}
\quad\text{with differential }d_{\mathrm s},
\]

\[
\mathcal C_{\mathrm b,\mathrm{rel}}(\alpha)
=\ker b_0\cap\ker L_{0,\mathrm b}
\quad\text{with differential }d_{\mathrm b}.
\tag{17}
\]

The first is the ordinary NS \(b_0\)-relative superstring complex in the specified picture. By (6), (9), and (10), \(S\) sends it to

\[
\mathcal D_{\mathrm{rel}}(\alpha)
=\ker(b_0+B_{\mathrm q,0})
\cap\ker(L_{0,\mathrm b}+L_{0,\mathrm q}),
\tag{18}
\]

with differential \(d_{\mathrm b}+d_{\mathrm q}\).

The contraction \(h_{\mathrm q}\) preserves (18). It commutes with total energy, and

\[
\{b_0+B_{\mathrm q,0},h_{\mathrm q}\}=0
\tag{19}
\]

because the two factors are independent odd operators and \(B_{\mathrm q,0}^2=0\). The bosonic differential anticommutes with \(h_{\mathrm q}\). Therefore (16) remains a chain contraction after restriction to (18). Its zero-quartet-energy subcomplex is exactly \(\mathcal C_{\mathrm b,\mathrm{rel}}(\alpha)\otimes\mathbb C\Omega_{\mathrm q}\).

Explicitly, put

\[
\begin{aligned}
\mathcal I(\psi)&=S^{-1}(\psi\otimes\Omega_{\mathrm q}),\\
\mathcal P(v)&=(1\otimes p_{\mathrm q})Sv,\\
\mathcal H&=S^{-1}(1\otimes h_{\mathrm q})S.
\end{aligned}
\tag{20}
\]

These maps preserve the original additive momentum. The maps \(\mathcal I,\mathcal P\) have ghost degree zero, and the homotopy \(\mathcal H\) has ghost degree \(-1\). They obey

\[
\boxed{
\mathcal P\mathcal I=1,\qquad
d_{\mathrm s}\mathcal H+\mathcal H d_{\mathrm s}
=1-\mathcal I\mathcal P.
}
\tag{21}
\]

Consequently

\[
\boxed{
H^\bullet_{\mathrm s,\mathrm{rel}}(\alpha;\mathrm{NS},-1)
\cong H^\bullet_{\mathrm b,\mathrm{rel}}(\alpha).
}
\tag{22}
\]

This is a chain-level statement for arbitrary matter states and ghost numbers, not just a comparison of the familiar ghost-number-one vertex representatives.

## Ramond qualification

The same argument also gives a \(b_0\)-relative comparison in the Ramond picture \(-1/2\), with a separate zero-mode contraction. Choose matched vacua such that \(b_{1,0}\) and \(\beta_0\) annihilate, while \(c_{1,0}\) and \(\gamma_0\) create; all strictly positive modes annihilate. Their vacuum weights are respectively \(-3/8\) and \(3/8\), giving quartet ground energy zero.

Write \(\theta=c_{1,0}\) and \(x=\gamma_0\). Its zero-mode space is

\[
\mathbb C[x]\otimes\Lambda(\theta),\qquad
d_{\mathrm q,0}=-\frac12x\partial_\theta.
\tag{23}
\]

For \(a_0=-2\theta\partial_x\) and
\(N_0=x\partial_x+\theta\partial_\theta\),

\[
\{d_{\mathrm q,0},a_0\}=N_0.
\tag{24}
\]

The coefficient of \(\beta_0c_{1,0}\) in \(B_{\mathrm q,0}\) is zero: its mode formula has coefficient \(2r\) on \(\beta_rc_{1,-r}\). Hence \(a_0\) anticommutes with \(B_{\mathrm q,0}\). Replace (15) by

\[
h_{\mathrm q}
=\frac{B_{\mathrm q,0}+a_0}{L_{0,\mathrm q}+N_0}
\tag{25}
\]

on the complement of the unique constant quartet vacuum. This preserves (18) and proves the analogue of (22).

The Ramond chain space at fixed energy is infinite-dimensional because of the powers of \(\gamma_0\). The \(c_1\)-minus-\(b_1\) charge is still bounded at fixed energy, so \(R\) remains locally nilpotent. The argument uses the explicit contraction (23)–(25), not a formal cancellation of divergent Euler series. Its cohomology is the finite bosonic relative cohomology at each fixed \(\alpha\). No statement about a Ramond subcomplex with additional \(\beta_0\) and supercurrent-zero-mode constraints is claimed, and no equivalence between different pictures is assumed.

## Preserved index and remaining arithmetic

Normalize the Euler sign exactly as in the original bosonic construction, with quartet vacuum degree zero. Equation (22) gives

\[
\begin{aligned}
I^{\mathrm s}_Q(\alpha)
&=\sum_g(-1)^{g+1}
\dim H^g_{\mathrm s,\mathrm{rel}}(\alpha;\mathrm{NS},-1)\\
&=\sum_g(-1)^{g+1}
\dim H^g_{\mathrm b,\mathrm{rel}}(\alpha)
=\dim V_{\,n-(\alpha-Q)^2/2}.
\end{aligned}
\tag{26}
\]

The \(b_0\)-relative Ramond comparison gives the same cohomological Euler index in the stated picture, by its deformation retract. In particular,

\[
\boxed{I^{\mathrm s}_Q(Q)=D,\qquad
I^{\mathrm s}_Q(-Q)=0\quad(n\ge2).}
\tag{27}
\]

Thus the universal ghost completion preserves the actual critical coefficient and its original additive momentum. It also preserves the momentum asymmetry of the shifted construction; adding worldsheet supersymmetry has not repaired that earlier denominator-algebra obstruction.

The next arithmetic input would have to act on this genuine relative complex or on its sewing and determinant data. The similarity map supplies no factor \(1/12\), and the ghost completion has neither positivity nor the holomorphic CFT-type hypotheses needed to apply a conjectural supersymmetric TMF divisibility statement directly.
