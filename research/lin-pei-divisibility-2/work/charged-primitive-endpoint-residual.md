# Charged primitive endpoint residual

Author derivation, 2026-10-27, batch 45, from synchronized `3e3b2d6`. The [entry](../ENTRY.md) and current next step were read in full. The grouped primitive source \(\mathfrak S_h=F_h-X_h-Y_h\) now has a concrete canonical numerator in which the entire opposite-only quartic state is subtracted before any neutral Gram estimate. A fixed tensor reduction then gives an actual finite residual, with the original two top coevaluations retained.

There is also a literal bridge between the two physical endpoint descriptions. For a Fourier pair made from two single-slot seed labels, its ordinary endpoint circle differs from the corresponding lifted \(D_{n,r}\) or \(E_{n,r}\) state by an explicit integral physical higher-circle sum. This strengthens the previously available equality of their selected actions. Endpoint circles with a multiple-slot second label remain in the residual; their actual twisted modes are not compressed into single-slot labels.

This note concerns the primitive contraction \(F_h-X_h-Y_h\). It does not identify that contraction with the full defect \(E/m\), its complete-transfer state, or the physical selected square. The actual additional source comparison needed for any such identification remains separate.

## Grouped actual state

Work over the original characteristic-zero DVR \(R\), with uniformizer \(\pi\) and \(m\in R^\times\); adjoin the \(m\)-th roots of unity by the usual finite étale extension when using Fourier labels. Use the notation of the [primitive source](charged-primitive-state-source.md):
\[
h=nm,\qquad m>\max(2n,3),\qquad
H=P^+_h\cong V_n,
\qquad \epsilon=(-1)^h.
\]
The two original top coevaluations use \(u_i\in H\) and their actual opposite duals \(v^i\). The accepted [opposite reduction](charged-four-top-opposite-reduction.md#four-top-state) is the exact state identity
\[
Y_h^{\mathrm{opp}}=Y_h,
\qquad
\boxed{\mathfrak S_h=F_h-X_h-Y_h^{\mathrm{opp}}.}
\tag{1}
\]
Every regular opposite product, raised charged intermediate state and final neutral divided translation in that reduction is retained below.

There is an actual weight cancellation in the complete grouped source. For homogeneous inputs of weights \(A,B\geq0\), a full level-\(h\) circle is
\[
\mathsf C_{h,q}(a,b)
=\sum_{\ell=0}^{A+h}\binom{A+h}{\ell}
a_{\ell-2h-q-2}b.
\]
Its \(\ell\)-th summand has weight \(A+B+2h+q+1-\ell\geq B+h+q+1\). Every nonneutral right input in the supplied [associator witness](charged-higher-associator-source.md) has weight at least \(h\). The neutral [wrapped commutator](charged-higher-commutator-source.md) has right input \(v^i*_h u_j\), also of weight at least \(h\).

For the remaining neutral associator rows, first combine the two inner source coefficients of the same opposite Casimir \(\mathcal C_\nu=\sum_j(v^j)_\nu u_j\). The new [contracted kernel calculation](charged-contracted-fractional-carrier.md#grouped-weight-cancellation) proves their scalar triangular vanishing \(B_{q,\nu}=0\) when \(\nu\geq h+q\). If the right Casimir has weight \(B=2h-\nu-1<h\), a surviving coefficient therefore has \(q\geq h-B\). Literal left-circle transport only increases that index. Its final circle has minimal weight at least \(B+h+q+1\geq2h+1\). This includes the fully summed vacuum-right part; it does not require a weight-one Casimir to vanish. Consequently
\[
\boxed{
(\mathfrak S_h)_{[d]}=0\quad(d\leq2h),
\qquad
\mathfrak S_h\in\bigoplus_{d=2h+1}^{10h}U_d.
}
\tag{2}
\]
In particular, the marked weight-\(h\) Casimir and every component through weight \(2h\) of \(F_h-X_h\) cancel with the corresponding components of the actual \(Y_h\). The triangular coefficient identity is essential: before the two neutral associator contributions are combined, their right inputs can have weight below \(h\), including the vacuum. Their zero action on a deck bottom would not prove this state cancellation.

## Two neutral contractions of the quartic source

Let \(S\) be the supplied fully coordinate-stable seed order and \(L=(S^{\otimes m})^{C_m}\) its canonical neutral order, with the paired homogeneous bases of the [combined reconstruction](charged-neutral-source-reconstruction.md):
\[
B(e_{a,O},f_{a,P})=\pi^{D_{a,O}}\delta_{OP},
\qquad
e_a^O=\pi^{-D_{a,O}}f_{a,O}.
\tag{3}
\]
These are actual neutral Gram duals. Put
\[
\mathsf E=\sum_{j\geq0}L_1^{[j]},\qquad
R_a(e)=\rho(\mathsf Ee),\qquad
\rho(c)=o(c)|_H.
\tag{4}
\]
All positive translations in this note are the supplied divided coordinate operations. Use \(T^{[k]}w=w_{-k-1}\mathbf1\) for the actual neutral divided translation.

For \(a=2h-t-1\), the accepted opposite-top transpose gives
\[
\boxed{
(v^j)_t u_k
=\epsilon\sum_O\pi^{-D_{a,O}}
R_a(e_{a,O})_{jk}\,f_{a,O}.
}
\tag{5}
\]
It applies to regular as well as singular products. The full \(\mathsf E\) is essential for nonprimary neutral test states.

Use the explicit two-neutral-field return \(\mathcal L_{p,q}^{a,d}(b,w)\) from [the opposite reduction, equation (16)](charged-four-top-opposite-reduction.md#neutral-coefficient-of-a-nested-output). Its defining actual pairing is
\[
B\bigl(v_p(w_q u),b\bigr)
=B\bigl(v,\mathcal L_{p,q}^{a,d}(b,w)u\bigr),
\qquad d=2h+a-p-q-2.
\tag{6}
\]
The operator in (6) includes every raised intermediate charged grade and every nonprimary descendant; it is not a product of top-compressed matrices.

Fix \(b\in L_d\) and one internal pair \(e=e_{a,O},f=f_{a,O}\). Define two scalar functionals
\[
\boxed{
\begin{aligned}
\mathcal D_{a,O}^{p,q,k}(b)
&=\epsilon\operatorname{Tr}_H R_a(e)\,
\operatorname{Tr}_H
\mathcal L_{p,q}^{a,d-k}(L_1^{[k]}b,f),\\
\mathcal C_{a,O}^{p,q,k}(b)
&=\epsilon\operatorname{Tr}_H
\left(R_a(e)
\mathcal L_{p,q}^{a,d-k}(L_1^{[k]}b,f)\right).
\end{aligned}}
\tag{7}
\]
They are zero unless \(k\geq0\) and \(d-k=2h+a-p-q-2\). Terms with a zero translated test state are zero. The two identities behind (7) are
\[
\begin{aligned}
&B\left(\sum_{i,j}T^{[k]}(v^i)_p
\bigl(((v^j)_t u_j)_q u_i\bigr),b\right)
=\sum_O\pi^{-D_{a,O}}\mathcal D_{a,O}^{p,q,k}(b),\\
&B\left(\sum_{i,j}T^{[k]}(v^i)_p
\bigl(((v^j)_t u_i)_q u_j\bigr),b\right)
=\sum_O\pi^{-D_{a,O}}\mathcal C_{a,O}^{p,q,k}(b),
\end{aligned}
\tag{8}
\]
where \(a=2h-t-1\). Insert (5), move the final divided translation across the form, and use (6). The first index pattern gives a product of traces. The second gives \(\sum_{i,j}R_{ji}L_{ij}=\operatorname{Tr}(RL)\), with this order. Each pattern still contracts the original two top coevaluations.

Here is a finite coefficient recipe for the entire \(Y_h\). It makes its subtraction from the existing numerator explicit. For \(\mathcal Z=\mathcal D\) or \(\mathcal C\), put
\[
\begin{aligned}
\mathcal P^{\mathcal Z}_{a,O}(r,t,s;b)
={}&\mathbf1_{a=2h-t-1}
\sum_{k=0}^{a-s-1}\sum_{\ell=0}^k
(-1)^{s+k+1}\binom r\ell\,
\mathcal Z_{a,O}^{r-\ell,s+k,k-\ell}(b).
\end{aligned}
\tag{9}
\]
A negative upper bound gives an empty sum. Write \(\ell_a=2h-a-1\), and set
\[
\boxed{
\begin{aligned}
\mathcal W^{\mathcal D}_{a,O}(r,t,s;b)
&=\mathcal P^{\mathcal D}_{a,O}(r,t,s;b)
 +\mathbf1_{0\leq\ell_a<2h}\binom t{\ell_a}
 \mathcal C_{a,O}^{r,t+s-\ell_a,0}(b),\\
\mathcal W^{\mathcal C}_{a,O}(r,t,s;b)
&=\mathcal P^{\mathcal C}_{a,O}(r,t,s;b)
 +\mathbf1_{0\leq\ell_a<2h}\binom t{\ell_a}
 \mathcal D_{a,O}^{r,t+s-\ell_a,0}(b).
\end{aligned}}
\tag{10}
\]
The first line is the contracted coefficient of \(\mathcal W(v^i,v^j;u_i,u_j;r,t,s)\) in the opposite reduction. The second is the coefficient with the first two negative inputs interchanged. The interchange exchanges the disconnected and crossed index patterns; it does not discard either.

For clarity, retain the original finite higher-product coefficient
\[
\eta_h(A;p)=\sum_{\nu=0}^h(-1)^\nu
\binom{h+\nu}{\nu}\binom{A+h}{p+h+\nu+1}.
\tag{11}
\]
For \(b\in L_d\), define
\[
\boxed{
\begin{aligned}
\mathcal Y_{a,O;d}(b)
={}&\sum_{p,s=-2h-1}^{h-1}
\eta_h(h;p)\eta_h(h;s)
\sum_{q=-2h-1}^{2h-p-2}
\mathbf1_{d=4h-p-q-s-3}\eta_h(2h-p-1;q)\\
&\quad\cdot\Bigg[
\sum_{j=0}^{2h-s-q-2}(-1)^j\binom pj
\mathcal W^{\mathcal D}_{a,O}(p-j,q+j,s;b)\\
&\hspace{29mm}-(-1)^p
\sum_{j=0}^{2h-s-2}(-1)^j\binom pj
\mathcal W^{\mathcal C}_{a,O}(p+q-j,j,s;b)
\Bigg].
\end{aligned}}
\tag{12}
\]
Equations (8)–(10), substituted into the exact mode iterate of the opposite reduction, prove
\[
\boxed{
B\bigl((Y_h)_{[d]},b\bigr)
=\sum_{a=0}^{4h}\sum_O
\pi^{-D_{a,O}}\mathcal Y_{a,O;d}(b).
}
\tag{13}
\]
This is a coefficient of the actual state, not a chosen representative with the same top action. Internal weights below \(h\), including the vacuum and stress ranges, have been included. The upper bound \(4h\), all finite mode bounds and the charged intermediate bound \(7h\) are those of the accepted whole opposite reduction.

## Combined canonical numerator

Let \(\mathcal N_{a,O;d}\) be the explicit integral numerator for \(F_h-X_h\) in [equation (13) of the combined reconstruction](charged-neutral-source-reconstruction.md#complete-subtraction-before-reconstruction), extended by zero for \(a<h\). Define
\[
\mathcal G_{a,O;d}(b)
=\mathcal N_{a,O;d}(b)-\mathcal Y_{a,O;d}(b).
\tag{14}
\]
This subtraction is made before a valuation or an estimate of either contraction pattern. Choose the finite internal depth
\[
L_* =\max_{0\leq a\leq4h,O}D_{a,O},
\qquad
Z^{\mathrm{prim}}_{d,\Lambda}
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal G_{a,O;d}(e_{d,\Lambda}).
\tag{15}
\]
Only nonzero neutral grades enter the maximum. Under the canonical neutral-module and coordinate premises of the reconstruction, every numerator in (14) and (15) is integral. The literal state is
\[
\boxed{
\mathfrak S_h
=\sum_{d=2h+1}^{10h}\sum_\Lambda
\pi^{-L_*-D_{d,\Lambda}}
Z^{\mathrm{prim}}_{d,\Lambda}\,f_{d,\Lambda}.
}
\tag{16}
\]
For \(d\leq2h\), the complete sum in (15) is zero by (2); no termwise cancellation of the individual internal rows is asserted.

The exact raw canonical state cost is therefore
\[
\delta_{\mathrm{can}}(\mathfrak S_h)
=\max_{d,\Lambda}
\left(L_*+D_{d,\Lambda}
-v_\pi(Z^{\mathrm{prim}}_{d,\Lambda})\right)_+.
\tag{17}
\]
For the prescribed original top clearing \(c=\pi^\delta\), the assertion \(c^2\mathfrak S_h\in L\) is exactly the family of inequalities
\[
v_\pi(Z^{\mathrm{prim}}_{d,\Lambda})
\geq L_*+D_{d,\Lambda}-2\delta.
\tag{18}
\]
The three-sector state premise constructs \(c^2\mathfrak S_h\) in its supplied magnetic neutral order. It does not establish (18) for the canonical seed tensor order. Neither one internal nor one output neutral Gram has been declared integral or canceled. There is no charge-two Gram or new top coevaluation in (12)–(18).

## Literal single-slot endpoint bridge

This construction uses only the accepted physical circle identities. Let \(u,v\) be actual homogeneous seed labels, with their full coordinate transforms retained. Write
\[
B_r(u,v)=\mathsf B_{r,0}(U_r(u),V_{-r}(v)),
\qquad 1\leq r<m,
\tag{19}
\]
for the ordinary twisted circles of [the individual endpoint](permutation-higher-circle-return.md#individual-circle-endpoint). Let
\[
D^{(m)}_{n,k}(u,v)
=\sum_e D_{n,k}((D_mu)_e,D_mv),
\qquad
E^{(m)}_{n,k}(u,v)
=\sum_e E_{n,k}((D_mu)_e,D_mv),
\tag{20}
\]
be the actual seed states from [the relative state witness](circle-relative-state-witness.md). Here \(D_m=\Delta_m(1)\) is the full permutation coordinate, and \(\iota_m(a)=m^{-1}\mathsf S(D_m^{-1}a)\).

The next explicit finite higher-circle sum specifies their difference as states. Put \(G_m(w)=1+w+\cdots+w^{m-1}\). For \(0\leq q<2n\), decompose
\[
w^{1-m}G_m(w)^{q+2}
=\sum_{r=0}^{m-1}w^rP_{q,r}(w^m),
\qquad
Q_{q,r}(z)=(1+z)^{1-\delta_{r0}}P_{q,r}(1+z)
=\sum_j a_{q,r,j}z^j.
\tag{21}
\]
The accepted Fourier coefficient bound is \(\deg Q_{q,0}\leq q\) and \(\deg Q_{q,r}\leq q+1\) for \(r\ne0\). Write \(\mathsf C^n_{r,k}(u,v)\) for the physical higher circle at level \(n/m\) with these same Fourier labels. Define the following actual higher-circle combinations for \(k\geq0\):
\[
\mathcal J_r(k)=
\begin{cases}
\mathsf C^n_{r,k},&r=0\text{ or }n<r<m-n,\\[1mm]
\displaystyle\sum_{\ell=0}^{k-1}(-1)^{k-1-\ell}\mathsf C^n_{r,\ell},
&1\leq r\leq n,\\[3mm]
0,&m-n\leq r<m,\ k=0,\\
\mathsf C^n_{r,k-1},&m-n\leq r<m,\ k\geq1.
\end{cases}
\tag{22}
\]
The low-endpoint sum is zero at \(k=0\). Put \(d^0_0=2\), \(d^0_r=1\) for \(r\ne0\), and form
\[
\boxed{
\mathcal R_q(u,v)
=\sum_{r=0}^{m-1}\sum_{j=0}^{q+2-d^0_r}
a_{q,r,j}\,
\mathcal J_r(q+2-d^0_r-j).
}
\tag{23}
\]
It is a specified finite integer sum of actual physical higher circles.

Order \(2n\) columns by \((k,+),(k,-)\), \(1\leq k\leq n\), and set
\[
M_{q,(k,+)}=\binom{k}{q+1},\qquad
M_{q,(k,-)}=\binom{-k}{q+1},
\qquad 0\leq q<2n.
\tag{24}
\]
The already proved relative-family result says that \(M\) is unimodular. Thus \(N=M^{-1}\) is an integer matrix, not an inverse state pairing. The desired literal identities are
\[
\boxed{
\begin{aligned}
B_{m-k}(u,v)-m^2\iota_m(D^{(m)}_{n,k}(u,v))
&=-\sum_{q=0}^{2n-1}N_{(k,+),q}\mathcal R_q(u,v),\\
B_k(u,v)-m^2\iota_m(E^{(m)}_{n,k}(u,v))
&=-\sum_{q=0}^{2n-1}N_{(k,-),q}\mathcal R_q(u,v).
\end{aligned}}
\tag{25}
\]
In particular, each difference has a coefficient-one full physical higher-circle witness, preserving the original label conductor.

Here is the scalar derivation of the endpoint coefficients, so (25) does not rest on equality of endpoint operators. The actual recurrence for an ordinary circle is
\[
\mathsf B_{r,k}=
\begin{cases}
\mathcal J_r(k),&r=0\text{ or }n<r<m-n,\\
(-1)^kB_r+\mathcal J_r(k),&1\leq r\leq n,\\
\mathbf1_{k=0}B_r+\mathcal J_r(k),&m-n\leq r<m.
\end{cases}
\tag{26}
\]
For \(r=0\), \(\mathsf B\) denotes the invariant ordinary-circle normalization. Substitute (26) in the known level-zero Fourier formula for \(m\mathsf S([t^q]\mathcal H_{m,0}(u,v;t))\). At the low endpoint \(r=k\), its \(B_k\)-coefficient is
\[
(-1)^{q+1}Q_{q,k}(-1)
=(-1)^{q+1}[w^{k-1}]G_m(w)^{q+2}
=\binom{-k}{q+1}.
\tag{27}
\]
Here \(k<m\), so the indicated coefficient is that of \((1-w)^{-q-2}\). At the high endpoint \(r=m-k\), the coefficient is
\[
[z^{q+1}]Q_{q,m-k}(z)
=[w^{k-q-1}]G_m(w)^{q+2}
=\binom{k}{q+1}.
\tag{28}
\]
The first equality in the last coefficient calculation uses the palindromicity of \(G_m\). Both sides are zero when \(q+1>k\). Thus the literal Fourier state identity is
\[
\begin{aligned}
m\mathsf S([t^q]\mathcal H_{m,0})
={}&\sum_{k=1}^n
\left(M_{q,(k,+)}B_{m-k}
+M_{q,(k,-)}B_k\right)
+\mathcal R_q.
\end{aligned}
\tag{29}
\]
For \(q<2n\), the accepted relative state identity has no higher-circle remainder in the seed, since its coefficient \(t^{2n}(1+t)^{-n}\) starts in degree \(2n\). Its other expression for the left side of (29) is
\[
\sum_{k=1}^n
\left(M_{q,(k,+)}m\mathsf S(D_m^{-1}D^{(m)}_{n,k})
+M_{q,(k,-)}m\mathsf S(D_m^{-1}E^{(m)}_{n,k})\right).
\tag{30}
\]
Subtract (30) from (29) and multiply by the integer matrix \(N\). This proves (25), including its sign and its factor \(m^2\).

## Actual finite primitive residual

Fix the ordered pure-tensor presentations of the actual basis states in (16). Apply the [tensor normal form](permutation-tensor-normal-form.md) by rotating the least occupied slot to zero, separating the least other occupied slot, and using its equation (9) at every reduction step. Split each actual fused output into its supplied homogeneous seed-basis presentation and repeat in that order. This fixes a finite procedure before taking any bottom action. It gives
\[
f_{d,\Lambda}
=\iota_m(b_{d,\Lambda})
+\sum_\lambda A_{d,\Lambda;\lambda}
\mathsf B_{r_\lambda,0}(a_\lambda,b_\lambda),
\tag{31}
\]
where \(A_{d,\Lambda;\lambda}\in R\). Each first label is a single-slot Fourier state, while the second is the actual Fourier sum of a finite occupied-slot tensor. No weight exceeds \(d\) in this step. Fix the finite union of its displayed labels, and set
\[
\begin{aligned}
\xi_{d,\Lambda}
&=\pi^{-L_*-D_{d,\Lambda}}Z^{\mathrm{prim}}_{d,\Lambda},\\
b_0&=\sum_{d,\Lambda}\xi_{d,\Lambda}b_{d,\Lambda},\\
c_\lambda&=\sum_{d,\Lambda}
\xi_{d,\Lambda}A_{d,\Lambda;\lambda}.
\end{aligned}
\tag{32}
\]
The same complete numerator is combined before any estimate of these output coefficients.

Separate the endpoint labels \(r\in\{1,\ldots,n,m-n,\ldots,m-1\}\) according to whether their second tensor has one occupied slot or more. A slot-position root of unity is included in \(c_\lambda\) when reducing a one-slot label to the convention of (19). For a single-slot endpoint pair \((u_\lambda,v_\lambda)\), put
\[
J_\lambda=
\begin{cases}
E^{(m)}_{n,r_\lambda}(u_\lambda,v_\lambda),&r_\lambda\leq n,\\
D^{(m)}_{n,m-r_\lambda}(u_\lambda,v_\lambda),&r_\lambda\geq m-n,
\end{cases}
\tag{33}
\]
and let \(W_\lambda\) be the explicit higher-circle right side of (25). Define
\[
\boxed{
\begin{aligned}
b_{\mathrm{prim}}
&=b_0+m^2\sum_{\lambda\text{ single endpoint}}c_\lambda J_\lambda,\\
R_{\mathrm{prim}}
&=\sum_{\lambda\text{ multiple-slot endpoint}}
c_\lambda\mathsf B_{r_\lambda,0}(a_\lambda,b_\lambda),\\
H_{\mathrm{prim}}
&=\sum_{\lambda\text{ middle}}
c_\lambda\mathsf C^n_{r_\lambda,0}(a_\lambda,b_\lambda)
+\sum_{\lambda\text{ single endpoint}}c_\lambda W_\lambda.
\end{aligned}}
\tag{34}
\]
For the middle labels, the ordinary and higher circles are literally the same state. Equations (16), (25) and (31) therefore prove the concrete source difference
\[
\boxed{
\mathfrak S_h
-\iota_m(b_{\mathrm{prim}})-R_{\mathrm{prim}}
=H_{\mathrm{prim}}.
}
\tag{35}
\]
The right side is an explicit finite physical higher-circle expression. The residual pair \((b_{\mathrm{prim}},R_{\mathrm{prim}})\) is calculated from (7)–(16), the fixed finite tensor reduction and the integer coefficients (21)–(25). Thus (35) is an actual state/source comparison with every residual term retained. It is not an assertion that the residual vanishes or is itself a relation.

The endpoint part of \(R_{\mathrm{prim}}\) has only the \(2n\) possible charge labels, but it can contain many actual label pairs within each charge. On seed grade \(V_s\), \(0\leq s\leq n\), each low-endpoint pair of weights \(A,B\), with \(r=k\), has the actual return
\[
P_s b^g_{B-1-k/m}P_{s-k}a^g_{A-1+k/m}P_s.
\tag{36}
\]
For \(r=m-k\), its return is
\[
P_s a^g_{A-1-k/m}P_{s-k}b^g_{B-1+k/m}P_s.
\tag{37}
\]
Use zero when \(s<k\). These are the full twisted modes of the displayed tensor labels. In particular, a multiple-slot label may have raised paths inside its root-field expansion; (36)–(37) insert no extra projector there.

On \(V_n\), (35) and the original primitive top identity imply \(o(b_{\mathrm{prim}})=-o_g(R_{\mathrm{prim}})\). This is a consequence of the state identity, not its proof. On lower seed grades, the same state identity retains the actual \(\mathfrak S_h\)-action. The top equality alone proves neither a full physical relation nor a statement about the complete defect.

## Input cost and remaining comparison

The opposite construction of (1), including (12), requires the full indicated three-sector state maps: opposite-top outputs through neutral weight \(4h\), neutral actions with charged outputs through \(7h\), final opposite outputs through neutral weight \(10h\), and final neutral divided translations. These are the expanded premises in the opposite reduction. They are not inferred from a bound for traced matrices, or from whole-state integrality applied separately to charge-two labels.

The canonical coefficient reconstruction also uses actual neutral actions on the positive charged module at the raised grades in (6), the divided positive-coordinate operations, and the neutral Gram tensors in (3). Its extra index costs are exactly retained in (15)–(18). The original two top coevaluations remain the input normalization even when their indices have been written as one trace.

The fixed tensor reduction in (31) introduces only powers of the unit \(m\). The new endpoint bridge uses integer Fourier coefficients and the integer inverse \(N\); it introduces no factor of two, three, a factorial, or an inverse state pairing. Its \(D/E\) states and higher-circle witnesses can have weight up to the sum of the two seed-label weights plus \(2n\). Thus the final finite state construction (34) uses the canonical coordinate-stable seed operations through weight at most \(10h+2n\), even though the original primitive state ends at \(10h\). This enlargement is retained. An arithmetic bound for the actual endpoint operators additionally requires the displayed twisted-module maps, including their internal raised paths.

If a common scalar clears the complete canonical coefficients in (32), it clears every explicitly constructed state and source coefficient in (34)–(35) under these supplied integral maps. No such clearing at the prescribed original \(c^2\) is inferred without (18), or a weaker actual relation that avoids those raw canonical costs.

The new reduction leaves a precise finite question: control the combined seed state \(b_{\mathrm{prim}}\) and the multiple-slot endpoint source \(R_{\mathrm{prim}}\), with their correlated coefficients, in the full physical relation module. An additional source relation is required to join this primitive calculation to the complete selected scalar and its secondary corrections. The original physical square, regular companion, exterior term, positive partner and secondary normalization have not been replaced by (35).

The author readback checks the new two index contractions in (8), the two interchanged terms in (10)–(12), the scalar endpoint extraction (27)–(30), and the actual state difference and enlarged weight range in (35). The strengthened support (2) uses the new complete neutral-kernel cancellation, whose formal expansion and Bézout argument were derived in the contracted carrier calculation. The accepted opposite, Fourier, relative-family and tensor-reduction identities were used without rerunning their checks. No unchanged audit or VOA-family divisibility scan was added.
