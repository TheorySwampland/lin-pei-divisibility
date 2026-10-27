# Charged multiple-slot endpoint

Author derivation, bounded batch 46, from local `ccba9f2`. The [entry](../ENTRY.md) and current next step were reread. The literal single-slot endpoint bridge extends to a second Fourier label with several occupied slots. Its additional terms are explicit singular collisions at the other occupied slots. Keeping those terms gives a finite recursion that replaces every multiple-slot endpoint in the primitive residual by a computed single-slot seed lift and an actual physical higher-circle witness.

The recursion preserves any supplied canonical coefficient clearing and the original two top coevaluations. It can raise the required seed-state weight bound from \(10h+2n\) to \(12h-2n\). It does not establish the missing canonical clearing, make the returned seed state a relation, or identify the primitive source with the complete defect.

## Actual label and kernel

Work over the supplied characteristic-zero DVR \(R\), with \(m\in R^\times\), \(m>\max(2n,3)\), and the finite étale extension containing \(\zeta=\zeta_m\). Let \(S\subset\mathbb Z/m\) contain zero, and let
\[
v_S=\bigotimes_{j\in S}v_j^{(j)},
\qquad k=|S|\geq1,
\qquad \operatorname{wt}u=A,
\qquad \operatorname{wt}v_j=B_j>0.
\tag{1}
\]
Vacuum slots are omitted. Put \(W=A+\sum_{j\in S}B_j\). Use the actual Fourier labels
\[
U_r(u)=\sum_a\zeta^{-ar}u^{(a)},
\qquad
V_{-r}(v_S)=\sum_b\zeta^{br}g^bv_S,
\tag{2}
\]
and write \(B_r(u;v_S)\) for their ordinary nonfixed circle \(\mathsf B_{r,0}\). All tensor and seed states below are actual states, with their homogeneous components retained.

For \(0\leq q<2n\), use the level-zero kernel and its known Fourier pieces
\[
w=(1+z)^{1/m},\qquad
K_q(w)=\frac{w^{1-m}}{m(w-1)^{q+2}},
\qquad
\sum_{r=0}^{m-1}\zeta^{-ir}K_{q,r}(w)
=K_q(\zeta^{-i}w).
\tag{3}
\]
The polynomials \(a_{q,r,j}\), the ordinary-circle index \(q+2-d_r^0-j\), the integer matrix \(M\), its integer inverse \(N=M^{-1}\), and the higher-circle remainder \(\mathcal R_q\) are exactly those in [the single-slot bridge, equations (21)–(24)](charged-primitive-endpoint-residual.md#literal-single-slot-endpoint-bridge). Here the second input in every circle of \(\mathcal R_q(u;v_S)\) is the full label (2). The scalar coefficients are unchanged because they depend only on the kernels.

## Singular collision at another occupied slot

For \(i\ne0\), put \(\xi_i=\zeta^{-i}\) and define the finite seed state
\[
\boxed{
\begin{aligned}
Z_{q,i}(u,v_i)
&=\sum_{a=0}^{A+B_i-1}z_{q,i,a}(A)\,u_a v_i,\\
z_{q,i,a}(A)
&=[z^a]\,
(1+z)^A
\frac{(\xi_i(1+z)^{1/m})^{1-m}}
{(\xi_i(1+z)^{1/m}-1)^{q+2}}.
\end{aligned}}
\tag{4}
\]
The denominator has unit constant term \(\xi_i-1\). The coordinate series has integral coefficients over \(R\), so every coefficient in (4) is integral. Only the displayed finite Taylor coefficients are used. Every actual singular output \(u_a v_i\), including its vacuum and nonprimary components, remains.

Let \(\mathsf S_g=\sum_{b=0}^{m-1}g^b\), and form
\[
\boxed{
\mathcal Z_q(u;v_S)
=\sum_{i\in S\setminus\{0\}}
\mathsf S_g\left(
Z_{q,i}(u,v_i)^{(i)}
\bigotimes_{j\in S\setminus\{i\}}v_j^{(j)}
\right).
}
\tag{5}
\]
It has at most \(k\) occupied slots and weight at most \(W-1\).

For a seed state \(a\), use the placement map
\[
\mathsf T_S(a)
=\mathsf S_g\left(a^{(0)}
\bigotimes_{j\in S\setminus\{0\}}v_j^{(j)}\right).
\tag{6}
\]
The extension of the full Fourier identity is the literal equality
\[
\boxed{
\sum_{r,j}a_{q,r,j}
\mathsf C^{g,0}_{r,\,q+2-d_r^0-j}(u;v_S)
=m\mathsf T_S([t^q]\mathcal H_{m,0}(u,v_0;t))
+\mathcal Z_q(u;v_S).
}
\tag{7}
\]
Here \(d_0^0=2\), \(d_r^0=1\) for \(r\ne0\), and the sum has \(0\leq j\leq q+2-d_r^0\).

To prove (7), expand the actual Fourier fields. With the relative position \(i=a-b\), their phase is \(\zeta^{-ir}\), so (3) gives the kernel \(K_q(\zeta^{-i}w)\). The collision at \(i=0\) gives the full \(\mathcal H_{m,0}(u,v_0;t)\) in that slot and leaves the other tensor labels in place. At an unoccupied \(i\ne0\), both the kernel and the creation field are regular, so their residue is zero. At an occupied \(i\ne0\), the kernel is regular but the field can be singular. Its residue is \(m^{-1}Z_{q,i}\). The original Fourier formula has normalization \(m^{-1}\sum a_{q,r,j}\mathsf C^{g,0}_{r,*}\); multiplying by \(m\) gives exactly (7). Thus the extra occupied slots contribute (5), rather than disappearing in a regular-kernel argument.

## Endpoint identity with fewer slots

Retain the actual seed states
\(D^{(m)}_{n,l}(u,v_0)\) and \(E^{(m)}_{n,l}(u,v_0)\) of the [relative state witness](circle-relative-state-witness.md), including every component of \(D_mu\) and \(D_mv_0\). For \(1\leq l\leq n\), put
\[
J_{l,+}=D^{(m)}_{n,l}(u,v_0),
\qquad J_{l,-}=E^{(m)}_{n,l}(u,v_0),
\qquad r_{l,+}=m-l,quad r_{l,-}=l.
\tag{8}
\]
Define two finite actual tensors
\[
\boxed{
\begin{aligned}
\Theta_{l,\pm}(u;v_S)
&=m\mathsf T_S(D_m^{-1}J_{l,\pm})
+\sum_{q=0}^{2n-1}N_{(l,\pm),q}\mathcal Z_q(u;v_S),\\
\Xi_{l,\pm}(u;v_S)
&=-\sum_{q=0}^{2n-1}N_{(l,\pm),q}\mathcal R_q(u;v_S).
\end{aligned}}
\tag{9}
\]
The second is a displayed finite sum of physical higher circles at level \(n/m\). The new endpoint identity is
\[
\boxed{
B_{r_{l,\pm}}(u;v_S)
=\Theta_{l,\pm}(u;v_S)+\Xi_{l,\pm}(u;v_S).
}
\tag{10}
\]
Every term of \(\Theta\) has at most \(k\) occupied slots, and its weight is at most \(W+2n\).

For the proof, apply the accepted literal endpoint recurrence to the left side of (7). It becomes
\[
\sum_{l=1}^n
\left(M_{q,(l,+)}B_{m-l}(u;v_S)
+M_{q,(l,-)}B_l(u;v_S)\right)
+\mathcal R_q(u;v_S).
\tag{11}
\]
For \(q<2n\), the full relative seed identity gives
\[
[t^q]\mathcal H_{m,0}(u,v_0;t)
=\sum_{l=1}^n
\left(M_{q,(l,+)}D_m^{-1}J_{l,+}
+M_{q,(l,-)}D_m^{-1}J_{l,-}\right).
\tag{12}
\]
Its higher seed-circle series starts at \(t^{2n}\), so no state remainder has been omitted in (12). Insert (11)–(12) into (7) and multiply by \(N\). This proves (9)–(10), including the sign of \(\Xi\) and the factor \(m\). When \(S=\{0\}\), \(\mathcal Z_q=0\) and \(m\mathsf T_S(D_m^{-1}J)=m^2\iota_m(J)\), recovering the old single-slot normalization.

## Finite recursive return

Fix the same ordered tensor presentations and occupied-slot reduction used in [the primitive residual](charged-primitive-endpoint-residual.md#actual-finite-primitive-residual). Apply that actual reduction to \(\Theta\) in (10). It gives a single-slot state and ordinary circles whose second labels have at most \(k-1\) occupied slots: the initial tensor has at most \(k\) slots, and each circle separates one of them as its first single-slot input. Later stages have still fewer slots. Middle-charge circles are already physical higher circles; apply (10) recursively to every endpoint circle.

The second-label occupancy strictly decreases along every recursive endpoint branch. At occupancy one, (10) already has a single-slot main term. Hence the procedure terminates and explicitly constructs a seed state \(b(u;v_S;r)\) and a finite labelled physical higher-circle sum \(Q(u;v_S;r)\) such that
\[
\boxed{
B_r(u;v_S)
=\iota_m\bigl(b(u;v_S;r)\bigr)
+Q(u;v_S;r)
}
\tag{13}
\]
for either endpoint range. No claim of independence from the fixed reduction choices is needed.

There are at most \(k\) endpoint steps along a branch. Each step increases the weight bound by at most \(2n\), while occupied-slot reduction never increases it. Induction therefore gives the finite bound
\[
\boxed{\text{all returned states and circle outputs have weight at most }W+2nk.}
\tag{14}
\]
For example, after the first step, every new endpoint has total input weight at most \(W+2n\) and second occupancy at most \(k-1\), giving \((W+2n)+2n(k-1)=W+2nk\). This proves (14) without discarding a raised term.

## Primitive source and cost

The previous literal primitive difference is
\[
\mathfrak S_h
=\iota_m(b_{\mathrm{prim}})
+\sum_{\lambda\text{ multiple-slot endpoint}}c_\lambda B_\lambda
+H_{\mathrm{prim}}.
\tag{15}
\]
Apply the fixed construction (13) separately to its displayed labels and combine with their original correlated coefficients. It gives the actual seed state and source
\[
\begin{aligned}
b_{\mathrm{prim}}^{\mathrm{fin}}
&=b_{\mathrm{prim}}+\sum_\lambda c_\lambda b_\lambda,\\
H_{\mathrm{prim}}^{\mathrm{fin}}
&=H_{\mathrm{prim}}+\sum_\lambda c_\lambda Q_\lambda,
\end{aligned}
\]
with the literal identity
\[
\boxed{
\mathfrak S_h-\iota_m(b_{\mathrm{prim}}^{\mathrm{fin}})
=H_{\mathrm{prim}}^{\mathrm{fin}}.
}
\tag{16}
\]
The right side has a fully specified physical higher-circle witness. The remaining primitive residual is the one computed seed state \(b_{\mathrm{prim}}^{\mathrm{fin}}\); (16) does not say that it is a seed relation.

Each endpoint in (15) has \(W\leq10h\) and \(k\leq m-1\). Since \(h=nm\), the required final state range is
\[
\boxed{W+2nk\leq10h+2n(m-1)=12h-2n.}
\tag{17}
\]
The previously returned \(b_{\mathrm{prim}}\), of weight at most \(10h+2n\), lies in this range as well. The original source still has its proved ordinary-weight support \(2h+1,\ldots,10h\); that gap is not asserted for the seed representative after adding circle terms.

Every new coefficient in (4), (9) and the recursion is integral over the stated canonical order. The only new inverses are powers of the units \(m\) and \(\zeta^i-1\), together with the already integral matrix \(N\). The full coordinate operations, singular products, \(D/E\) representatives and tensor reduction must be supplied through the enlarged range (17). No inverse pairing, additional top dual, factorial clearing, or charge-two lattice is introduced.

Consequently any common clearing of the complete canonical input coefficients in (15) clears the new returned state and its labelled witness under those actual integral maps. The original two-dual normalization and the neutral Gram costs in the [grouped numerator](charged-primitive-endpoint-residual.md#combined-canonical-numerator) remain. This construction does not prove their missing divisibility at the prescribed original clearing.

All products above are full state operations. In particular, the other occupied slots remain present during (7) and (12), and their singular collision states (4) are retained during every recursion step. Evaluating the resulting states on a module uses the full twisted fields and their raised internal paths; no projector is inserted inside a tensor label. The proof of (16) uses these literal state identities throughout, rather than equality only on \(V_n\).

The author check covers the relative-position phase \(\zeta^{-i}\), the factor \(m\) in (7), the sign and normalization in (9), and the strict occupancy decrease and weight estimate (14). The accepted single-slot, Fourier and tensor-reduction results were used without rerunning their checks. No family scan or unchanged audit was added.
