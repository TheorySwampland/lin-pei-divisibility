# Flip periods in the actual tensor sphere source

The full tensor sphere source has integral projections to its two single-factor sources. They contract the passive matrix element and retain its complete rational two-point function in degree two. Hence the anti-diagonal map on first homology is split injective, without an integral Künneth theorem.

For the original collision transfer with \(a\in S_2\), \(b\in S_k\), \(k>0\), the full flip obstruction is equivalent to one explicit single-factor period. Its crossed terms have a strict flip-odd two-current primitive. Total physical grading changes the criterion precisely by the single-factor stress line.

The unit [ENTRY.md](../ENTRY.md) was reread in full. These are author derivations awaiting independent review. The original literal duals, shared tensor vacuum, full Hasse relations and all endpoint contacts remain. No generic higher Ext vanishing or perfect invariant pairing is assumed.

## The passive matrix-element chain map

Put \(\mathcal T=S\otimes_R S\), with flip \(\tau\). Use the full sphere residue sources in total conformal degree zero. For factorized inputs define
\[
\begin{aligned}
r_{L,0}((\varphi\otimes\eta)\otimes(v\otimes w))
&=\eta(w)\,\varphi\otimes v,\\
r_{L,1}[(a\otimes b);m;\varphi\otimes\eta;v\otimes w]
&=\sum_j\eta(b_{m-j-1}w)[a;j;\varphi;v].
\end{aligned}
\tag{1}
\]
For homogeneous grades the sum has at most one nonzero index. General finite inputs are handled by multilinearity. The tensor field identity
\[
(a\otimes b)_m=\sum_j a_j\otimes b_{m-j-1}
\]
and both endpoint actions give \(d_1r_{L,1}=r_{L,0}d_1\) directly.

For a two-current kernel \(f\), inserted states \(a_1\otimes b_1,a_2\otimes b_2\), and endpoints \(\varphi\otimes\eta,v\otimes w\), let \(F(z_1,z_2)\) be the actual passive rational matrix element with first-region expansion
\[
\eta Y(b_1,z_1)Y(b_2,z_2)w.
\]
Define
\[
\boxed{
r_{L,2}\bigl(
f(a_1\otimes b_1)\otimes(a_2\otimes b_2)
\otimes(\varphi\otimes\eta)\otimes(v\otimes w)
\bigr)
=fF\,a_1\otimes a_2\otimes\varphi\otimes v.
}
\tag{2}
\]

This is an allowed integral kernel. Locality bounds the diagonal pole; lower truncation bounds the endpoint poles; the homogeneous dual grade bounds the remaining Laurent polynomial. Multiplying by suitable powers of \(z_1,z_2,z_1-z_2\) leaves a polynomial over \(R\). All clearing factors are monic, so no scalar or Gram determinant is inverted.

Passive locality identifies the two ordered expansions. Passive associativity identifies the diagonal expansion with
\[
\eta Y(Y(b_1,z_1-z_2)b_2,z_2)w.
\]
At each endpoint the expansion retains its action on \(w\) or precomposition on \(\eta\). Multiplying by the active kernel therefore gives all five residues, with their original signs:
\[
\boxed{d_2r_{L,2}=r_{L,1}d_2.}
\tag{3}
\]
The differential is the full one of [Cardoso–van Ekeren–Guzman–Heluani, section 4](https://arxiv.org/html/2408.06444v1#S4), including the diagonal collision and all four endpoint terms.

Full Hasse compatibility is also integral. Tensor Hasse translation is the divided coproduct, while the passive matrix element of \(T^{[r]}b\) is its \(r\)-th Hasse derivative. The divided product rule for \(\partial^{[r]}(fF)\) converts the tensor relation into the active Hasse relation. Thus (1)–(3) define a chain map through the degrees required for \(H_1\). Set \(r_R=r_L\tau\).

## The split anti-diagonal map

There are literal chain inclusions
\[
\iota_L[a;m;\varphi;v]
=[a\otimes1;m;\varphi\otimes\varphi_0;v\otimes1],
\qquad \iota_R=\tau\iota_L.
\tag{4}
\]
The same formulas on zero- and two-chains retain every residue. The passive matrix element is one on \(\iota_L\), so \(r_L\iota_L=1\).

For a total-degree-zero one-chain in \(\iota_R\), the active unit-current index in (1) is forced to be \(-1\). Its image is
\[
\varphi(a_m v)[1;-1;\varphi_0;1].
\]
This is the actual unit-current boundary with primitive
\[
\frac{\varphi(a_m v)\,1\otimes1\otimes\varphi_0\otimes1}
{z_2(z_1-z_2)}.
\]
Consequently on first homology
\[
\boxed{
r_L\iota_L=r_R\iota_R=1,\qquad
r_L\iota_R=r_R\iota_L=0.
}
\tag{5}
\]
Thus \(x\mapsto\iota_Lx-\iota_Rx\) is injective, with retraction \(r_L\).

Writing \(H=H_1(C^{\mathrm{sp}}(S))\), one obtains
\[
\boxed{
H_1(C^{\mathrm{sp}}(\mathcal T))
\cong \iota_LH\oplus\iota_RH\oplus K_{\mathrm{int}},
\qquad K_{\mathrm{int}}=\ker(r_L,r_R).
}
\tag{6}
\]
No vanishing of \(K_{\mathrm{int}}\) is asserted.

For vacuum-right cycles the projection reads
\[
\boxed{
r_LQ(a\otimes b,m;\Phi)
=\sum_{j\ge m}
Q(a,j;\Phi(-\otimes T^{[j-m]}b)).
}
\tag{7}
\]
This is exactly the character induced by tensoring an actual normalized single-factor vacuum extension with the free second-factor lattice. The tensor fields satisfy the full module identities coefficientwise. The integral extension comparison of [finite-sphere-period-saturation.md](finite-sphere-period-saturation.md#an-integral-low-degree-extension-comparison) therefore agrees with these chain maps, without a tensor-product Ext formula.

The strong-generator presentation shows that \(K_{\mathrm{int}}\) is generated by crossed-dual cycles
\[
Q(g^L,j;\varphi_a\otimes\eta_b),\qquad
a+b=\operatorname{wt}g-j-1,\quad b>0,
\]
and their flips. They have the actual annihilator
\[
\boxed{
d_2\bigl(
z_1z_2^j\,\omega^R\otimes g^L
\otimes(\varphi_a\otimes\eta_b)\otimes1_{\mathcal T}
\bigr)
=b\,Q(g^L,j;\varphi_a\otimes\eta_b).
}
\tag{8}
\]
The inter-factor collision is regular; both right actions kill the vacuum; the passive \(L_0\) dual action gives \(b\); the other dual endpoint factors through a negative active grade. At a bad residue degree, (8) is an annihilator and cannot be divided.

No vanishing of single-factor \(H_0\) in nonzero physical degree is used. Possible passive torsion remains in (6). If \(S_1=0\) and the actual dyadic seed is strongly generated in weights at most three, the full translation residue removes all weight-three cycles, leaving only weight-two cycles with vacuum dual. Then (5) proves \(H_1(C^{\mathrm{sp}}(\mathcal T))\cong H\oplus H\). This is an actual finite-generator consequence, not a general Künneth claim.

## The complete weight-two collision

Take \(a\in S_2\), \(b\in S_k\), \(k>0\), \(n=k+2\), and \(\varphi\in S_n^\vee\). Retain original dual frames \(e_i,\eta_i\) of \(S_k\), and put
\[
w_i=a_{-1}e_i,\qquad
X_i=w_i^L-w_i^R,\qquad
\beta=b^L+b^R,\qquad
S_i=\varphi\otimes\eta_i+\eta_i\otimes\varphi.
\]
The complete representative from [undoubled-creator-comparison.md](undoubled-creator-comparison.md#a-finite-original-dual-representative-of-the-obstruction) is
\[
\begin{aligned}
\mathfrak V_{\mathcal O}
={}&\sum_{i,r\ge1}Q(X_i,r-1;S_i\beta_{-r-1})\\
&+\sum_{i,r\ge0}Q(\beta,r;S_i(X_i)_{-r-2}),
\end{aligned}
\tag{9}
\]
with its finite dual-support bounds.

The whole second sum vanishes as an actual functional: its mode raises one factor by \(n+r+1\), above both dual grades \(n,k\). In the first sum \(\eta_i b_{-r-1}=0\). Put
\[
\ell=\varphi b_{-2}\in S_1^\vee,\qquad
c=\varphi(T^{[2]}b)\in R.
\]
Then \(\varphi b_{-3}=c\varphi_0\), and \(r>2\) is zero. Hence the full original coevaluation sum is
\[
\boxed{
\begin{aligned}
\mathfrak V_{\mathcal O}
=\sum_i\{&
Q(X_i,0;\ell\otimes\eta_i+\eta_i\otimes\ell)\\
&+cQ(X_i,1;\varphi_0\otimes\eta_i+\eta_i\otimes\varphi_0)\}.
\end{aligned}
}
\tag{10}
\]
This retains the same-factor terms with unused positive duals.

Define actual two-current chains
\[
\begin{aligned}
E_i&=z_1\omega^R\otimes w_i^L
\otimes(\eta_i\otimes\ell)\otimes1_{\mathcal T},\\
B_i&=(z_1-z_2)^{-1}a^L\otimes e_i^L
\otimes(\ell\otimes\eta_i)\otimes1_{\mathcal T}.
\end{aligned}
\]
Their complete boundaries are
\[
\begin{aligned}
dE_i&=Q(w_i^L,0;\eta_i\otimes\ell),\\
dB_i&=-Q(w_i^L,0;\ell\otimes\eta_i)
+\delta_{k,1}\ell(e_i)Q(a^L,0;\varphi_0\otimes\eta_i).
\end{aligned}
\tag{11}
\]
For \(k\ge2\), every endpoint functional in the second row has negative active input grade. For \(k=1\), precisely the displayed vacuum contact remains. It has the Euler primitive
\[
E'_i=z_1\omega^R\otimes a^L
\otimes(\varphi_0\otimes\eta_i)\otimes1_{\mathcal T}.
\]
Set
\[
A_0=\sum_i(E_i-B_i+\delta_{k,1}\ell(e_i)E'_i).
\tag{12}
\]
Then \(d((1-\tau)A_0)\) is the entire index-zero line of (10).

For the crossed index-one terms take
\[
B_1=\sum_i\frac{z_2}{z_1-z_2}\,
a^L\otimes e_i^L
\otimes(\varphi_0\otimes\eta_i)\otimes1_{\mathcal T}.
\]
The full residue formula gives
\[
dB_1=-\sum_iQ(w_i^L,1;\varphi_0\otimes\eta_i).
\tag{13}
\]
All endpoint functionals vanish by grade. At \(k=1\), the only possible grade-zero endpoint is \((e_i)_0 1=0\).

Now define the actual single-factor period
\[
\Theta_{k,a}=\sum_iQ(a_{-1}e_i,1;\eta_i).
\]
Combining every term gives the finite source identity
\[
\boxed{
\mathfrak V_{\mathcal O}
=c(\iota_L\Theta_{k,a}-\iota_R\Theta_{k,a})
+d((1-\tau)(A_0-cB_1)).
}
\tag{14}
\]
The displayed correction is strictly flip odd and has norm zero. The split projection (5) proves
\[
\boxed{
[\mathfrak V_{\mathcal O}]=0
\iff c[\Theta_{k,a}]=0\text{ in }H.
}
\tag{15}
\]
This equivalence does not require \(K_{\mathrm{int}}=0\).

## Explicit single-factor fillings

The original normal-product chain
\[
D_{k,a}=\sum_i\frac{z_2}{z_1-z_2}\,
a\otimes e_i\otimes\eta_i\otimes1
\]
has
\[
\begin{aligned}
dD_{k,a}={}&-\Theta_{k,a}
+\sum_{i,j\ge0}Q(e_i,j+1;\eta_i a_{-j-1})\\
&+\sum_{i,j\ge0}Q(a,j;\eta_i(e_i)_{-j}).
\end{aligned}
\tag{16}
\]
All sums are finite original mode returns.

If \(k=2\) and \(S_1=0\), only the first \(j=0\) and second \(j=1\) terms remain. Writing \(d_2=\operatorname{rank}S_2\) and \(q_a=Q(a,1;\varphi_0)\),
\[
\boxed{dD_{2,a}=-\Theta_{2,a}+(d_2+1)q_a.}
\tag{17}
\]
The complete translation residue gives
\[
dB_a=2q_a,\qquad
B_a=z_2^2\omega\otimes a\otimes\varphi_0\otimes1.
\tag{18}
\]
Thus when \(c(d_2+1)\in2R\), including when \(d_2\) is odd, a literal primitive of (14) is
\[
(1-\tau)(A_0-cB_1)
-c(\iota_LD_{2,a}-\iota_RD_{2,a})
+\frac{c(d_2+1)}2(\iota_LB_a-\iota_RB_a).
\tag{19}
\]
The displayed coefficient is integral under the stated condition. If \(a\) is an integral sum of Griess products, the actual Griess-product primitive from [hasse-generator-period.md](hasse-generator-period.md#a-griess-product-boundary-at-two) fills \(q_a\) and gives a filling without the rank-parity condition.

For \(k=1\), the first sum in (16) vanishes. The second \(j=0\) functional is
\[
x\longmapsto\sum_i\eta_i((e_i)_0x)
=-\operatorname{Tr}_{S_1}(\operatorname{ad}_x)=0.
\]
The original generically nondegenerate invariant current pairing makes \(\operatorname{ad}_x\) skew-adjoint, hence trace zero over \(K\) and therefore over \(R\). No integral perfectness is used. The \(j=1\) term gives
\[
\boxed{[\Theta_{1,a}]=(\operatorname{rank}S_1)[q_a].}
\tag{20}
\]
For general \(a\) and nonzero \(S_1\), its translation contact remains; (18) is not asserted in that setting.

## Total physical grading and its exact scope

Write \(q_\omega^L=\iota_Lq_\omega\), \(q_\omega^R=\iota_Rq_\omega\). The total physical Euler cell and the original stress two-chain satisfy
\[
db_{\mathrm{tot}}=q_\omega^L+q_\omega^R,\qquad dB_\omega=2q_\omega.
\]
Consequently
\[
\boxed{
d(b_{\mathrm{tot}}-\iota_RB_\omega)
=q_\omega^L-q_\omega^R.
}
\tag{21}
\]
This uses total physical grading alone.

The integral extension comparison gives
\[
H_{\mathcal T,\mathrm{phys}}
=H_{\mathcal T}/R(q_\omega^L+q_\omega^R).
\]
Since \(2q_\omega=0\) and the two factor images split, the anti-diagonal map has kernel exactly \(Rq_\omega\) after this quotient. Therefore the precise total-physical version of (15) is
\[
\boxed{
[\mathfrak V_{\mathcal O}]=0
\text{ in the total physical source}
\iff c[\Theta_{k,a}]\in Rq_\omega.
}
\tag{22}
\]
For \(a=\omega\), (17) or (20) is filled by (21), with every crossed correction from (14) retained.

This does not provide separate integrated grading tori. For the universal Virasoro seed the actual single-factor theorem gives \(H=R/2R\); the tensor generator presentation and (5) give \(H_{\mathcal T}=(R/2R)^2\). The two detectors are actual tensor products of its PBW torsion extension with the other vacuum module. Thus the anti-diagonal stress cycle is nonzero before total physical grading. Afterwards one \(R/2R\) remains, with trivial flip. The Baer sum of the two tensor extensions has factor defects \(s,s\), \(2s=0\), so the total \(L_0\) is physical while the factor defects remain.

The result is the actual chain projection, split anti-diagonal injection, exact collision criterion (15), strict flip-odd primitive (14), and the physical criterion (22). General merge cycles can be tested by (1) or (7) on their retained finite vacuum-right representative; their interaction-kernel contribution has not been discarded. These source fillings do not remove the separate selected quadratic vacuum contact.
