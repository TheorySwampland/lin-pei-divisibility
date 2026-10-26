# Charged integral Casimir normal form

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) was reread in full. Actual skew symmetry gives an integral normal form for the complete neutral and same-charge Casimir traces in [the charge-averaged return](charged-average-state-return.md). The neutral series is invariant under a Möbius involution. The same-charge series exchanges two different charged selectors under that involution, and therefore has an additional coefficient series which cannot be removed by averaging at two.

The original defect is an exact finite combination of these coefficient series. Its neutral coefficients have the known Fibonacci sparsity modulo two, while the additional same-charge series has a unit coefficient at its upper endpoint. That endpoint is precisely the complete zero-mode Ward residual. All statements retain the original full top coevaluation and its two-dual conductor. No arithmetic vanishing of the additional series is proved.

## Actual Casimir series

Use the actual magnetic extension and reflection

\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad
P^0=U,\qquad
\sigma^2=1,\qquad \sigma P^c=P^{-c},
\qquad h=nm,\qquad N=2h.
\tag{1}
\]

Here \(m>3\) is odd. On \(\mathcal T=A\otimes A\), put

\[
r=1\otimes\sigma,\qquad
t=\sigma\otimes1,\qquad
k=\sigma\otimes\sigma,\qquad
J=k\,s,\qquad Q=rJ=t\,s,
\tag{2}
\]

where \(s\) is the ordinary factor interchange. Let

\[
H=P^+_h,\qquad D=\dim H,
\qquad
B(u_i,v^j)=\delta_{ij},
\qquad b^i=\sigma v^i\in H.
\tag{3}
\]

The form \(\beta(u,v)=B(u,\sigma v)\) on \(H\) is symmetric and nondegenerate. Its full coevaluation \(\sum_i u_i\otimes b^i\) is consequently symmetric. This uses the actual dual basis; it does not require an orthogonal or integral self-dual basis.

The original tensor-top coevaluation can be written

\[
x_{ij}=u_i\otimes\sigma u_j,\qquad
y^{ij}=\sigma b^i\otimes b^j,\qquad
Jx_{ij}=u_j\otimes\sigma u_i,\qquad
Qx_{ij}=u_j\otimes u_i.
\tag{4}
\]

For \(P=J,Q\), define the complete formal OPE series

\[
\mathscr C_P(z)
=\sum_{i,j}Y(Px_{ij},z)y^{ij}
=z^{-2N}\sum_{d\geq0}c_{P,d}z^d,
\qquad
c_{P,d}
=\sum_{i,j}(Px_{ij})_{2N-d-1}y^{ij}.
\tag{5}
\]

Each \(c_{P,d}\) is an actual state of ordinary weight \(d\). The series includes every regular and singular product; the final selected kernel uses only \(d\leq2N-1\). Its first terms satisfy

\[
c_{J,0}=D\mathbf1,\qquad
c_{Q,d}=0\quad(0\leq d<h).
\tag{6}
\]

The latter vanishing follows from the charge \((0,2)\) and the lowest weight \(h\) of its second factor.

## Full coevaluation and skew symmetry

Let \(F\) interchange the two field inputs in \(\mathcal T\otimes\mathcal T\), and write

\[
\Gamma_J=\sum_{i,j}Jx_{ij}\otimes y^{ij},
\qquad
\Gamma_Q=\sum_{i,j}Qx_{ij}\otimes y^{ij}.
\]

Symmetry of each copy of \(\sum_i u_i\otimes b^i\) in (4) gives the literal tensor identities

\[
\boxed{
F\Gamma_J=(k\otimes k)\Gamma_J,
\qquad
F\Gamma_Q=(t\otimes t)\Gamma_Q.}
\tag{7}
\]

For example, after renaming the two indices, \(F\Gamma_Q\) has factors
\(\sigma b^j\otimes b^i\otimes u_i\otimes u_j\).
Symmetry of the two \(\beta\)-coevaluations changes this to
\(\sigma u_j\otimes u_i\otimes b^i\otimes b^j=(t\otimes t)\Gamma_Q\).
The same argument with the second \(\sigma\) retained proves the first identity.

Apply actual VOA skew symmetry to (7). With \(T=L_{-1}\) on \(\mathcal T\),

\[
\boxed{
\mathscr C_J(z)=e^{zT}k\,\mathscr C_J(-z),
\qquad
\mathscr C_Q(z)=e^{zT}t\,\mathscr C_Q(-z).}
\tag{8}
\]

There is also \(J\mathscr C_J(z)=\mathscr C_J(z)\), directly by interchanging \(i,j\) in (4). The second identity in (8) is not invariance of \(\mathscr C_Q\) under \(t\); its translation and reversed coordinate are essential.

## Exact charged selector

For a neutral state \(a\), and a state \(b\) of charge \((0,2)\), define

\[
\begin{aligned}
\lambda_0(a)&=\operatorname{Tr}_{B_N}(r\,o(a)),
&B&=U\otimes U,\\
\lambda_+(b)&=\operatorname{Tr}_{K_+}(r\,o(b)),
&K_+&=P^+_h\otimes P^-_h=\mathcal M_N,\\
\lambda_-(b)&=\operatorname{Tr}_{K_-}(r\,o(b)),
&K_-&=P^-_h\otimes P^-_h.
\end{aligned}
\tag{9}
\]

The state \(b\) changes the second charge from \(-1\) to \(+1\), and the final \(r\) returns it. Thus both latter expressions are traces of endomorphisms of the displayed spaces. In particular, \(K_-\) is a different selector from the original \(\mathcal M_N\). Since \(k\) preserves \(B_N\), while \(t\) exchanges \(K_+\) and \(K_-\), cyclicity gives

\[
\lambda_0(ka)=\lambda_0(a),
\qquad
\lambda_+(tb)=\lambda_-(b).
\tag{10}
\]

Set

\[
H_J(z)=\sum_{d\geq0}\lambda_0(c_{J,d})z^d,
\qquad
H_\pm(z)=\sum_{d\geq0}\lambda_\pm(c_{Q,d})z^d.
\tag{11}
\]

For a homogeneous state \(a\) of weight \(d\),

\[
o(T^j a)=(-1)^j(d)_j\,o(a).
\tag{12}
\]

Therefore taking the zero-mode traces of (8) sums the translation factor to
\((1+z)^{-d}\). Because \(2N\) is even, the exact result is

\[
\boxed{
H_J(z)=H_J(\phi(z)),
\qquad
H_+(z)=H_-(\phi(z)),
\qquad
\phi(z)=-\frac{z}{1+z}.}
\tag{13}
\]

This is the finite-coordinate counterpart of the inserted-family transformation in the dihedral calculation. No square-bracket factorial or division by two has entered (13).

## Integral normal form

Put

\[
w=\frac{z^2}{1+z}.
\tag{14}
\]

Then \(\phi(w)=w\) and \(\phi(z)=w-z\). For any characteristic-zero coefficient field, and also over any subring \(R\), the leading terms of \(w^a\) and \(zw^a\) are respectively \(z^{2a}\) and \(z^{2a+1}\), with coefficient one. Successive cancellation of these leading terms proves the unique decomposition

\[
R[[z]]=R[[w]]\oplus zR[[w]].
\tag{15}
\]

In particular, this change of coefficient coordinates and its inverse are integral. If \(A(w)+zB(w)\) is fixed by \(\phi\), then \((2z-w)B(w)=0\); over the domain \(R[[z]]\), this forces \(B=0\) without dividing by two. Hence (13) gives unique series

\[
\boxed{
\begin{aligned}
H_J(z)&=\mathcal J(w),\\
H_+(z)&=\mathcal A(w)+z\mathcal B(w),\\
H_-(z)&=\mathcal A(w)+(w-z)\mathcal B(w),
\end{aligned}}
\qquad
\begin{aligned}
\mathcal J(w)&=\sum_{a\geq0}j_a w^a,\\
\mathcal A(w)&=\sum_{a\geq0}a_a w^a,\\
\mathcal B(w)&=\sum_{a\geq0}b_a w^a.
\end{aligned}
\tag{16}
\]

The extra series has the exact interpretation

\[
\boxed{H_+(z)-H_-(z)=(2z-w)\mathcal B(w).}
\tag{17}
\]

Replacing \(H_+\) by an invariant series would erase this entire selected difference. Moreover,

\[
H_++H_-=2\mathcal A+w\mathcal B
\tag{18}
\]

does not recover \(\mathcal A\) integrally by an average at two.

The charged lowest-weight cutoff in (6) gives

\[
a_a=0\quad(2a<h),
\qquad
b_a=0\quad(2a+1<h),
\qquad
j_0=D\operatorname{Tr}_{B_N}r.
\tag{19}
\]

These are triangular coefficient consequences of actual state vanishing, not assumptions on arbitrary formal series.

The [actual four-top crossing](charged-four-top-crossing.md) refines the boundary:
\(c_{Q,h}=(-1)^h\mathbf1\otimes\kappa_+\), where
\(\kappa_+=\sum_i(u_i)_{h-1}\sigma v^i\).
For odd \(h\), symmetry of the full \(\beta\)-coevaluation and the charge-two gap make \(\kappa_+=0\). In that case \(b_{(h-1)/2}=0\) as well. This removes only the lowest allowed coefficient; it does not remove the additional series \(\mathcal B\).

## Original finite defect

Define the original coefficient functional

\[
\mathcal K_N(H)
=[z^{2N-1}](1+z)^{2N-1}H(z).
\tag{20}
\]

It extracts exactly the binomial state kernel in the complete return. Direct coefficient extraction gives

\[
\begin{aligned}
\mathcal K_N(w^a)&=\alpha_a
=\binom{2N-a-1}{a},\\
\mathcal K_N(zw^a)&=\beta_a
=\binom{2N-a-1}{a+1}
\qquad(0\leq a\leq N-1),
\end{aligned}
\tag{21}
\]

and both expressions vanish when \(a\geq N\). Consequently the original full defect has the exact form

\[
\boxed{
\frac{E_0}{m}
=\sum_{a=0}^{N-1}\alpha_a(j_a-a_a)
-\sum_{a=0}^{N-1}\beta_a b_a.}
\tag{22}
\]

This is a finite coefficient identity for the full selected contraction. It contains the vacuum term through \(j_0\), every neutral positive return through \(\mathcal J\), and every same-charge return through \(\mathcal A,\mathcal B\). These coefficient coordinates mix ordinary weights up to \(2a\) or \(2a+1\); a vanished coefficient in (21) is not a declaration that a stress or stress-square state has vanished.

For comparison, the other same-charge selector is

\[
\mathcal K_N(H_-)
=\sum_{a=0}^{N-1}\alpha_a a_a
-\sum_{a=0}^{N-1}
\binom{2N-a-2}{a}b_a.
\tag{23}
\]

Thus changing the charged selector changes a specific finite return, rather than just relabeling the same scalar trace.

## Ward endpoint and dyadic support

The zero-mode Ward coefficient functional is

\[
\mathcal L_N(H)
=[z^{2N-1}](1+z)^{N-1}H(z).
\tag{24}
\]

For \(a<N-1\), the degree needed in
\((1+z)^{N-1-a}\) exceeds its degree. At \(a=N-1\), the odd basis vector has exactly the required leading degree. Therefore

\[
\mathcal L_N(w^a)=0\quad\text{for all }a,
\qquad
\mathcal L_N(zw^a)=\delta_{a,N-1}.
\tag{25}
\]

It follows that

\[
\boxed{
\mathcal L_N(H_J)=0,\qquad
\mathcal L_N(H_+)=b_{N-1}.}
\tag{26}
\]

The literal finite-mode calculation in [the zero-mode Ward return](charged-zero-mode-ward-return.md) identifies the complete averaged Ward residual as

\[
\boxed{S_2-S_0=-b_{N-1},}
\tag{27}
\]

where \(S_0\) and \(S_2\) are the actual zero-mode return traces on \(B_N\) and \((P^2\otimes U)_N\). This explains why the neutral Ward subtraction is free but the full two-channel subtraction requires a correction. It is exactly the last coefficient of the additional series in (16).

For the dyadic coefficient calculation, use Fibonacci polynomials
\(F_0(x)=0,\ F_1(x)=1,\ F_{r+1}(x)=F_r(x)+xF_{r-1}(x)\).
Equation (21) gives

\[
\sum_{a=0}^{N-1}\alpha_a x^a=F_{2N}(x),
\qquad
\sum_{a=0}^{N-1}\beta_a x^a
=\frac{F_{2N+1}(x)-1}{x}.
\tag{28}
\]

Write \(N=2^\nu s\), with \(s\) odd. The integral identity
\(F_{2r}=F_r^2+2xF_rF_{r-1}\) gives

\[
\boxed{
F_{2N}(x)\equiv
F_s(x)^{\,2^{\nu+1}}\pmod2.}
\tag{29}
\]

Thus an \(\alpha_a\) can be odd only if \(2^{\nu+1}\mid a\). This recovers the parity support of [positive-level reciprocity](charged-positive-level-reciprocity.md) directly on the complete inserted series.

The \(\beta_a\) do not have the same support. The exact identity
\(F_{2N+1}=F_{N+1}^2+xF_N^2\) instead gives

\[
\frac{F_{2N+1}-1}{x}
\equiv
F_N^2+x\left(\frac{F_{N+1}-1}{x}\right)^2
\pmod2,
\qquad
\boxed{\beta_{N-1}=1.}
\tag{30}
\]

In particular, the complete Ward residual occurs in (22) with a unit coefficient. Neither (29) nor the lowest-weight cutoff (19) removes it: \(2N-1\geq h\).
At modulus four, even the first neutral coefficients
\(\alpha_1=2N-2\) and
\(\alpha_2=(N-2)(2N-3)\)
must be kept with their exact valuations. No secondary term from the selected square has been discarded.

## Conductor and remaining relation

Take the full actual magnetic model used in [the state-integrality statement](charged-average-state-return.md#conductor-and-selected-scope), over a DVR \(R\) above two. Let \(c=\pi^{\delta_{\mathrm{top}}}\), so \(cv^i\) lies in the opposite charged top lattice. Every state coefficient in (5) contains two dual insertions, and therefore

\[
c^2c_{J,d},\quad c^2c_{Q,d}
\quad\text{are integral for every }d.
\tag{31}
\]

The finite charge projectors are integral because \(m\) is a unit. The selected state actions and their traces in (9) are consequently integral after multiplying by \(c^2\). The coefficient transformation (15) adds no cost:

\[
\boxed{c^2j_a,\quad c^2a_a,\quad c^2b_a\in R
\quad\text{for every }a.}
\tag{32}
\]

Equations (22), (27), and (29) can therefore be reduced modulo \(2R\) or \(4R\) at the same conductor. In a ramified DVR this means the ideals \(2R\) and \(4R\), not merely their reduced residue field. Nothing here bounds \(\delta_{\mathrm{top}}\) uniformly in \(m\), or replaces an original clearing scalar by a smaller independently chosen one.

The full magnetic model supplies the integral actions in (31). The literal three-sector map premise used for \(T_{\mathrm{sel}}\) does not alone supply the charge-two action in (9); bounds for neutral composed return matrices supply still less. Under either weaker premise, the characteristic-zero identities above remain true, but (32) needs its own actual map justification.

There is a stronger selected statement for the single Ward endpoint, supplied by the full finite-mode calculation in [the Ward note](charged-zero-mode-ward-return.md). In the notation of [cross-grade singular return](charged-cross-grade-singular-return.md), it is

\[
\boxed{
b_{N-1}
=\sum_{b=0}^{N}\operatorname{Tr}_H
\left(\mathsf P(b)\mathcal R_{N-b}
-\mathcal T_b\mathsf Q(b)\right).}
\tag{33}
\]

Here \(\mathcal C_b=\mathsf P(b)+\mathcal T_b\) and
\(\mathsf Q(b)=\mathcal R_b-\mathcal R_{N-b}\).
The literal source traces are
\(S_0=\sum_b\operatorname{Tr}(\mathcal C_{N-b}\mathcal R_b)\) and
\(S_2=\sum_b\operatorname{Tr}(\mathcal T_b\mathcal R_b)\).
Their difference gives (33) with matrix order unchanged.
The charge-two support is \(b\leq h\), and
\(\mathsf Q(h)=0\) cancels its threshold term in (33), so only \(b<h\) remains in that second sum. The threshold \(\mathcal T_h\) is not removed from \(S_2\) or the complete defect.

Every \(\mathsf P(b),\mathsf Q(b),\mathcal T_b\) in (33) is an integral linear combination of original \(\mathcal C_{a,0},\mathcal R_{a,0}\), with grades at most \(3h\). Consequently a common neutral-composite bound
\(\pi^\delta\mathcal C_{a,0},\pi^\delta\mathcal R_{a,0}\in\operatorname{Mat}(R)\)
already implies

\[
\boxed{\pi^{2\delta}b_{N-1}\in R.}
\tag{34}
\]

This scalar endpoint bound uses neither a full magnetic state lattice nor an integral charge-two state action. It does not extend (32) to every coefficient under that weaker premise. Conversely the weight-\(h\) state boundary above has a one-dual conductor under the full model, as proved in the four-top note; that separate local gain does not lower the normalization of (22).

## Selected reflection commutator

The endpoint also has a precise placement in the whole integral norm calculation of [the exterior return](charged-exterior-norm-return.md). Use its actual one-dual operator, restricted to charged level zero:

\[
\begin{aligned}
W&=H\otimes\bigoplus_{a=0}^{N}U_a,\qquad
K^{(0)}(x)=\bigoplus_{a=0}^{N}x^aK_{a,0},\\
(K_{a,0})_{jk}
&=(-1)^h(v^j)_{N-a-1}(u_k)_{a-1}.
\end{aligned}
\tag{35}
\]

Its partial traces are the original \(\mathcal C_a\) and \(\mathcal R_a\). Let \(\iota_H\) interchange the two \(H\) factors, let \(\widetilde r=1_H\otimes r_0\), and use the integral necklace operator \(\mathscr B\) of that note, satisfying
\(d(\widetilde r)=\mathscr B+(\Lambda^2\widetilde r)\mathscr B(\Lambda^2\widetilde r)\).
Define the literal Ward coefficient of its two exterior terms:

\[
\begin{aligned}
\Psi_W
&=[x^N]\operatorname{Tr}_{\Lambda^2W}
\bigl(\mathscr B\,\iota_H\,\Lambda^2K^{(0)}(x)\bigr),\\
\operatorname{Ob}_W
&=[x^N]\operatorname{Tr}_{\Lambda^2W}
\left(\mathscr B\,\iota_H
\left(\Lambda^2(\widetilde rK^{(0)}(x)\widetilde r)
-\Lambda^2K^{(0)}(x)\right)\right).
\end{aligned}
\tag{36}
\]

The partial-trace square contributes only \(a=h\), because \(2a=N\). Thus, with

\[
M_h=(-1)^h\sum_i(v^i)_{h-1}(u_i)_{h-1}\big|_{U_h},
\qquad
P_W=\operatorname{Tr}_{U_h}(r_0M_h^2),
\tag{37}
\]

the exact same norm identity gives

\[
S_0=P_W+2\Psi_W+\operatorname{Ob}_W.
\tag{38}
\]

Combining it with the literal charge-two return in (33) proves the complete endpoint comparison

\[
\boxed{
b_{N-1}
=P_W+2\Psi_W+\operatorname{Ob}_W
-\sum_{b=0}^{h}
\operatorname{Tr}_H(\mathcal T_b\mathcal R_b).}
\tag{39}
\]

In particular, the selector-antisymmetric coefficient is not just the reflection commutator \(\operatorname{Ob}_W\). It retains the partial-trace square, the secondary exterior term, and the charge-two return. The threshold in the last sum cancels only after the rearrangement (33), where its coefficient is \(\mathsf Q(h)=0\).

Equations (35)–(39) use the literal three-sector map premise for \(K_{a,0}\) and the actual necklace reflection basis. They have the selected two-dual conductor from the exterior construction and require no neutral Gram inverse. This is stronger map input than the neutral-composite bound sufficient for the scalar statement (34), and weaker than a full magnetic state model. It does not divide a cleared Tate class or identify the Ward coefficient with the whole coefficient extractor defining \(E_0/m\).

Finally, [the inserted modular transform](charged-inserted-modular-transform.md) places the same endpoint in its original ordinary one-point carrier:
\(b_{N-1}=[q^0]\Phi_{1,Q}(\tau;0)\).
The selector-odd difference \(\Phi_{1,Q}(\tau;0)-\Phi_{-1,Q}(\tau;0)\) has coefficient \(2b_{N-1}\). Passing to that difference or its modular closure does not supply an integral division by two.

The new exact comparison is (22), with the Ward residual located at (27). To conclude divisibility one still needs an actual mixed-channel relation among \(\mathcal J-\mathcal A\) and \(\mathcal B\), or a sufficient arithmetic bound for their selected combination. When this is combined with the single-grade square, \(\Xi\), \(2\Omega\), and \(2e_2(T_{\mathrm{sel}})\) remain attached exactly as in [the selected identity](charged-single-grade-return.md#selected-two-block-alternative). The Möbius symmetry alone proves no cancellation of those terms or of the retained nonvacuum state return.
