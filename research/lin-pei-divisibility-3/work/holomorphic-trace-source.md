# A finite holomorphic relation for the complete trace source

A characteristic-zero holomorphic Zhu primitive gives an explicit integral recursion for the original graded coevaluations. It also gives chain maps between the finite mode-path complexes and a complete lower-grade formula for the marked trace-state image. The latter contains a Ward commutator term that cannot be omitted when transporting the critical energy insertion.

This is a genuine use of holomorphicity beyond \(\tau_n=(\dim V_n/12)\omega\). The remaining gap is precise: the primitive may require a nonunit clearing scalar, and the integral recursion does not permit division by that scalar in the bounded marked discriminant image. No annihilation \(nt_n=0\) is proved here. The results are author derivations, without an independent proof review.

## A literal finite primitive over the arithmetic seed

Use the character-preserving arithmetic representative and the global conformal seed from [conformal-dvr-seed.md](conformal-dvr-seed.md). Let \(K\) be its number field, \(\mathcal O=\mathcal O_K\), and \(\mathcal S\) its graded seed. Every grade is finite projective, the normalized invariant form is integral, and all modes and divided \(L_{\pm1}\) preserve \(\mathcal S\).

Holomorphicity and rationality give
\[
A_0(V_K)=K,\qquad [\omega]=0.
\]
Thus \(\omega\in O(V_K)\). Expanding one finite witness into homogeneous inputs and clearing its finitely many coefficients gives
\[
\boxed{
\alpha\omega=\sum_{i=1}^{N}u_i\circ v_i,\qquad
0\ne\alpha\in\mathcal O,\qquad
u_i,v_i\in\mathcal S\text{ homogeneous}.
}
\tag{1}
\]
Here
\[
u\circ v=\operatorname{Res}_z\frac{(1+z)^{\operatorname{wt}u}}{z^2}Y(u,z)v.
\]
Integral scalar coefficients can be absorbed into the \(u_i\). The familiar relation \((T+L_0)u=u\circ\mathbf1\) is included; no additional zero-mode relation is discarded.

The relation (1) is an equality of actual states. Its construction needs no associative integral Zhu algebra at residue characteristic two. It does not say that \(\alpha\) is a unit. The actual examples in [arithmetic-descent.md](arithmetic-descent.md#unbounded-conformal-zhu-torsion) prohibit a universal replacement of (1) by a relation with unit clearing at the relevant primes.

Localize \(\mathcal O\) at a prime over two or three and write \(R\) for the DVR and \(S\) for the localized seed. All formulas below also make sense globally with finite projective grades.

## The complete coevaluation recursion

For a homogeneous state \(u\) of weight \(h\), write
\[
U_s=u_{h-1-s}.
\]
Thus \(U_s\) raises ordinary conformal degree by \(s\). Use \(V_s\) for the corresponding modes of \(v\). The exact balanced-circle identity is
\[
o(u\circ v)=\sum_{s\ge1}s(U_sV_{-s}-V_sU_{-s}).
\tag{2}
\]
This is the inherited [ordinary circle transgression](../../lin-pei-divisibility-2/work/selected-kdv-cycle.md). It is a literal mode identity on each finite grade, not a statement that the circle has zero action there. On grade \(m\), the sum stops at \(s=m\).

Put
\[
P_m=S_m,\qquad
P_m^\#=\{x:B(x,P_m)\subset R\},\qquad
\mathsf c_m=\sum_a e_a\otimes e^a\in P_m\otimes_RP_m^\#,
\tag{3}
\]
where \(e^a\) is the original invariant-form dual. The tensor is canonical, so local dual frames glue over \(\mathcal O\). If \(P_m=0\), set \(\mathsf c_m=0\).

For \(r=m-s\), define the actual transfer
\[
\begin{aligned}
\mathsf T_{i,s}^{(m)}:P_r\otimes P_r^\#&\longrightarrow P_m\otimes P_m^\#,\\
x\otimes y&\longmapsto
U_{i,s}x\otimes V_{i,-s}^{\dagger}y
-V_{i,s}x\otimes U_{i,-s}^{\dagger}y.
\end{aligned}
\tag{4}
\]
The adjoints are the complete VOA adjoints. For example, if \(\operatorname{wt}v_i=k_i\),
\[
V_{i,-s}^{\dagger}
=(-1)^{k_i}\sum_{j\ge0}
\bigl(L_1^{[j]}v_i\bigr)_{k_i-1-s-j}.
\tag{5}
\]
Every sum is finite on the retained grade. Divided Möbius stability makes (5) integral on the seed. By duality it also preserves the required dual lattices. Consequently (4) is integral and carries \(P_r\otimes P_r\) into \(P_m\otimes P_m\).

**Complete source relation.** For every \(m\ge1\),
\[
\boxed{
\alpha m\,\mathsf c_m
=\sum_{i=1}^{N}\sum_{s=1}^{m}
s\,\mathsf T_{i,s}^{(m)}(\mathsf c_{m-s}).
}
\tag{6}
\]

Indeed, the canonical identification
\[
P_m\otimes_RP_m^\#\longrightarrow\operatorname{End}_R(P_m),
\qquad x\otimes y\longmapsto\bigl(z\mapsto xB(y,z)\bigr)
\]
sends \(\mathsf c_m\) to \(I_{P_m}\). Under this identification,
\[
(U_s\otimes V_{-s}^\dagger)\mathsf c_{m-s}
\longmapsto U_sV_{-s}.
\]
Thus (6) is exactly the zero-mode action of (1), using (2) and \(L_0|_{P_m}=mI\). No coevaluation is replaced, and neither factor in (4) is suppressed.

For a fixed target grade \(n\), relation (6) uses only \(P_0,\ldots,P_n\) and finitely many restricted modes of the fixed finite primitive (1). Its fields can have weights above \(n\); those actual witness fields must be retained. No intermediate energy grade above \(n\) occurs in the balanced products.

## An integral relation on the finite path complex

Use the actual finite complex from [integral-nodal-source.md](integral-nodal-source.md):
\[
F_m=\left[P_m\otimes_RP_m
\xrightarrow{\mu_m}\operatorname{End}_R(P_m)\right],
\qquad
\mu_m(x\otimes y)(z)=xB(y,z),
\tag{7}
\]
in homological degrees one and zero. Denote its marked class by
\[
\iota_m=[I_{P_m}]\in H_0(F_m).
\]
The source pairing is generally nonperfect. In fact,
\[
H_0(F_m)\cong P_m\otimes_R(P_m^\#/P_m),
\]
with \(\iota_m\) corresponding to the original coevaluation modulo primal tensors.

For \(r=m-s\), the maps
\[
g_{i,s}^1=\mathsf T_{i,s}^{(m)}|_{P_r\otimes P_r},
\qquad
g_{i,s}^0(X)=U_{i,s}XV_{i,-s}-V_{i,s}XU_{i,-s}
\tag{8}
\]
are integral and satisfy
\[
\mu_mg_{i,s}^1=g_{i,s}^0\mu_r.
\]
Thus they give literal chain maps \(F_r\to F_m\). Equation (6) becomes the finite holomorphic relation
\[
\boxed{
\alpha m\,\iota_m
=\sum_{i=1}^{N}\sum_{s=1}^{m}
s\,(g_{i,s})_*\iota_{m-s}
\quad\text{in }H_0(F_m).
}
\tag{9}
\]
Since the vacuum pairing is perfect, \(F_0\) is acyclic and \(\iota_0=0\). The terms returning through the vacuum nevertheless remain present in the chain-level formula (6).

The source relation also gives a uniform finite consequence:
\[
\boxed{\alpha^m m!\,\mathsf c_m\in P_m\otimes_RP_m.}
\tag{10}
\]
To prove it, assume the assertion through \(m-1\), and multiply (6) by \(\alpha^{m-1}(m-1)!\). With \(r=m-s\), each summand is an integral multiple of
\[
\mathsf T_{i,s}^{(m)}(\alpha^r r!\mathsf c_r),
\]
because the remaining coefficient is
\[
s\,\alpha^{s-1}\frac{(m-1)!}{r!}\in R.
\]
The vacuum starts the induction. If \(\delta_m\) is the critical inverse-Gram conductor, then
\[
\delta_m\le m\,v_\pi(\alpha)+v_\pi(m!).
\tag{11}
\]
This bound is a consequence of the actual holomorphic primitive, not an assumed bound on arbitrary integral models. Its purpose here is to exhibit finite control of the complete source; it is not the selected cancellation required by Lin–Pei.

## Transport to the weight-two state retains a Ward defect

Put \(M=S_2\), and let
\[
G=\left[M\xrightarrow{\beta_M}M^*\right],
\qquad \beta_M(a)=B(a,-).
\]
For every grade \(r\), define
\[
f_r^0(X)(a)=\operatorname{Tr}_{P_r}(Xa_1),
\]
and
\[
f_r^1(x\otimes y)=\Phi_r(x,y)
=(-1)^r\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}x\bigr)_{2r-j-k-3}L_1^{[j]}y.
\tag{12}
\]
The actual invariant-form transpose gives
\[
\beta_Mf_r^1=f_r^0\mu_r.
\]
Thus \(f_r:F_r\to G\) is an integral chain map. Write
\[
\Xi_r(X)=\beta_{M,K}^{-1}f_r^0(X)\in M_K.
\]
For the critical grade only,
\[
\Xi_n(I)=\tau_n=\frac{\dim V_n}{12}\omega,\qquad
(f_n)_*\iota_n=t_n.
\tag{13}
\]
No conformal-line formula for a general lower-grade \(\Xi_r(X)\) is assumed.

Applying \(f_n\) to (9) now gives an actual finite marked relation:
\[
\boxed{
\alpha n\,t_n
=\sum_{i,s}s\,(f_n\circ g_{i,s})_*\iota_{n-s}.
}
\tag{14}
\]

The right side can be transported into lower-grade trace data, but not without a correction. Set \(r=n-s\) and
\[
K_{i,s}=V_{i,-s}U_{i,s}-U_{i,-s}V_{i,s}
\in\operatorname{End}_R(P_r).
\]
Right multiplication by this operator gives an integral chain endomorphism of \(F_r\):
\[
h_{i,s}^0(X)=XK_{i,s},\qquad
h_{i,s}^1(x\otimes y)=x\otimes K_{i,s}^\dagger y.
\tag{15}
\]
Define
\[
\Delta_{i,s}=f_n\circ g_{i,s}-f_r\circ h_{i,s}.
\tag{16}
\]
This is again an integral chain map \(F_r\to G\). Its degree-zero component is the explicit Ward functional
\[
\boxed{
\Delta_{i,s}^0(X)(a)
=\operatorname{Tr}_{P_r}
X\left(
V_{i,-s}[a_1,U_{i,s}]
-U_{i,-s}[a_1,V_{i,s}]
\right).
}
\tag{17}
\]
For example, if \(h_i=\operatorname{wt}u_i\), the first commutator is the actual finite OPE expression
\[
[a_1,U_{i,s}]
=(a_0u_i)_{h_i-s}+(a_1u_i)_{h_i-1-s}.
\tag{18}
\]
The degree-one component of (16) is the complete difference
\[
\begin{aligned}
\Delta_{i,s}^1(x\otimes y)
={}&\Phi_n(U_{i,s}x,V_{i,-s}^{\dagger}y)
-\Phi_n(V_{i,s}x,U_{i,-s}^{\dagger}y)\\
&-\Phi_r(x,K_{i,s}^{\dagger}y).
\end{aligned}
\tag{19}
\]
Every term lies in the original \(S_2\). Thus the correction is supplied as an actual OPE chain map, not only as an unidentified scalar error.

Equations (15)–(19) prove the complete lower-grade form of (14):
\[
\boxed{
\alpha n\,t_n
=\sum_{i,s}s\left(
(f_{n-s}\circ h_{i,s})_*\iota_{n-s}
+(\Delta_{i,s})_*\iota_{n-s}
\right).
}
\tag{20}
\]
Both terms must be retained. In particular, for \(a=\omega\),
\[
[\omega_1,U_{i,s}]=sU_{i,s},\qquad
\Delta_{i,s}^0(X)(\omega)=s\,\operatorname{Tr}_{P_r}(XK_{i,s}).
\tag{21}
\]
The uncorrected lower-grade trace contributes \(r\operatorname{Tr}(XK_{i,s})\); (21) restores the actual energy \(r+s=n\). Dropping the correction would change the marked coefficient.

## What remains to be cancelled

Relations (6), (9), and (20) use holomorphicity through the literal source (1). They therefore contain information absent from the strongly rational affine countermodel in [cubic-ope-identity.md](cubic-ope-identity.md). They are valid at both relevant primes without a native integral Zhu associativity theorem.

The target remains \(nt_n=0\). The bounded marked class has order dividing twelve, but \(\alpha\) in (1) can have arbitrarily deep valuation. Accordingly, neither vanishing of \(\alpha nt_n\) nor the conductor bound (11) permits cancellation of \(\alpha\). Such cancellation would need an actual saturation or secondary argument for the selected complete source in (20), with the Ward map (17) and the original coevaluations retained. It cannot be obtained by declaring the whole integral Zhu algebra flat or by dropping its torsion.

The accompanying [marked Euler calculation](euler-marked-source.md) identifies a second obstruction to a shortcut: ordinary and cylinder energy have the same inner derivation on the finite path order, but their complete state observations differ by \(nt_n\). An inner Cartan homotopy alone therefore cannot supply the missing normalization in (20).

The useful new source is finite and explicit. It can receive a geometric nodal or elliptic comparison: such a comparison must carry the chosen primitive and its clearing scalar, the transfers (8), and the full correction (17) to the same selected integral observation. No such comparison or cancellation theorem has been established here.
