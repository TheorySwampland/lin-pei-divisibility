# Eventual primary support and Virasoro lattice

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. Every target VOA has a nonzero Virasoro-primary space in every sufficiently large integer weight. This gives an arithmetic restriction on every actual integral vertex lattice of the target: the ordinary Virasoro Zhu polynomial of each state in its **intersection** with the vacuum Virasoro algebra is integer-valued. No integral primary projection or primitive primary line is required.

Consequently, changing a coordinate representative by any rational negative-product relation inside the Virasoro algebra cannot make that representative divisible by a uniformizer in an actual vertex lattice. This strengthens the [high ternary norm obstruction](coordinate-digit-overorder.md#the-actual-ternary-digit-representative) to all coordinate indices and all residue primes, for these Virasoro-only changes of representative. Negative products with nonconformal inputs remain outside the result, including those whose total output or projection lies in the vacuum Virasoro summand.

## Eventual primary support

Let \(V\) be any target VOA, with central charge \(c=24n\), \(n\ge1\). Write

\[
\phi(q)=\prod_{r\ge1}(1-q^r),
\qquad
Z_V(q)=P(j(q)),
\qquad
P(X)=\sum_{k=0}^n a_kX^k,
\quad a_n=1.
\tag{1}
\]

The monic integral character polynomial is the accepted modular character reduction. The [Virasoro decomposition](unitarity-reduction.md#virasoro-positivity), which does not assume VOA unitarity, gives

\[
V\cong L(c,0)\oplus\bigoplus_{h\ge1}P_h\otimes M(c,h),
\qquad b_h=\dim P_h.
\tag{2}
\]

Here the positive-weight Verma modules are irreducible, and the vacuum character is \((1-q)/\phi(q)\). Therefore

\[
\sum_{h\ge1}b_hq^h
=q^n\phi(q)P(j(q))-(1-q).
\tag{3}
\]

We prove coefficientwise positivity for all sufficiently large indices, rather than only infinitely many positive coefficients.

For a positive integer \(s\), let

\[
p_s(M)=[q^M]\phi(q)^{-s},
\qquad p(M)=p_1(M),
\qquad C=\pi\sqrt{2/3}.
\tag{4}
\]

The original Hardy–Ramanujan paper, [*Asymptotic formulæ in combinatory analysis*, §3.1, equation (3.12)](https://ramanujan.sirinudi.org/Volumes/published/ram36.html), proves \(\log p(M)\sim C\sqrt M\). The following elementary convolution argument gives precisely the colored-partition estimate needed here:

\[
\boxed{\log p_s(M)=C\sqrt{sM}+o(\sqrt M)\qquad(M\to\infty).}
\tag{5}
\]

For the lower bound, choose nonnegative integers \(M_1,\ldots,M_s\), each differing from \(M/s\) by at most one, with sum \(M\). Their convolution term gives

\[
p_s(M)\ge\prod_{i=1}^sp(M_i),
\qquad
\sum_i\log p(M_i)=C\sqrt{sM}+o(\sqrt M).
\tag{6}
\]

For the upper bound, for each \(\epsilon>0\) there is \(D_\epsilon\) such that \(p(t)\le D_\epsilon\exp((C+\epsilon)\sqrt t)\) for every \(t\ge0\). Cauchy–Schwarz gives \(\sum_i\sqrt{M_i}\le\sqrt{sM}\). There are at most \((M+1)^{s-1}\) ordered decompositions of \(M\), so

\[
p_s(M)
\le (M+1)^{s-1}D_\epsilon^s
\exp((C+\epsilon)\sqrt{sM}).
\tag{7}
\]

Taking logarithms, then the limit superior and \(\epsilon\downarrow0\), proves (5).

For \(k\ge1\), put

\[
B_k(M)=[q^M]\frac{E_4(q)^{3k}}{\phi(q)^{24k-1}},
\qquad
\beta_k=C\sqrt{24k-1}.
\tag{8}
\]

All coefficients in (8) are nonnegative. Since \(E_4=1+240\sum_{t\ge1}\sigma_3(t)q^t\) and \(\sigma_3(t)\le\zeta(3)t^3\), the sum of the coefficients of \(E_4\) through degree \(M\) is \(O((M+1)^4)\). The corresponding sum for \(E_4^{3k}\) is at most \(D_k(M+1)^{12k}\), for a constant \(D_k\). The sequence \(p_s(M)\) is nondecreasing, by adjoining a part of size one in the first color. Thus

\[
p_{24k-1}(M)
\le B_k(M)
\le D_k(M+1)^{12k}p_{24k-1}(M).
\tag{9}
\]

Equations (5) and (9) imply

\[
\log B_k(M)=\beta_k\sqrt M+o(\sqrt M).
\tag{10}
\]

Now \(j=q^{-1}E_4^3/\phi^{24}\), so the first term on the right of (3) is

\[
q^n\phi P(j)
=\frac{E_4^{3n}}{\phi^{24n-1}}
+\sum_{k=1}^{n-1}a_kq^{n-k}
\frac{E_4^{3k}}{\phi^{24k-1}}
+a_0q^n\phi.
\tag{11}
\]

The rate \(\beta_k\) is strictly increasing with \(k\). Every summand with \(1\le k<n\) therefore has coefficient \(o(B_n(h))\) in weight \(h\), including its fixed shift \(n-k\). Also

\[
\left|[q^M]\phi(q)\right|\le p(M),
\tag{12}
\]

because the expansion of \(\phi\) is a signed sum over partitions into distinct parts. Its exponential rate is at most \(C<\beta_n\), so the last term in (11) is also \(o(B_n(h))\). The finite correction \(1-q\) is irrelevant for large \(h\). It follows that

\[
\boxed{
\frac{b_h}{B_n(h)}\longrightarrow1,
\qquad
\log b_h=\pi\sqrt{\frac{2(24n-1)h}{3}}+o(\sqrt h),
\qquad
b_h>0\text{ for every sufficiently large }h.
}
\tag{13}
\]

The logarithm in (13) is asserted after the eventual positivity has been established. This proof supplies an eventual threshold depending on the character polynomial; no uniform explicit threshold in \(n\) is claimed.

## Integral eigenvalue without primary projection

Let \(R\) be the supplied characteristic-zero DVR, with uniformizer \(\varpi\) and fraction field \(F\), and let \(V_F\) be the actual generic target form. Let \(A\subset V_F\) be any graded, mode-closed vertex \(R\)-lattice with full finite free grades. In particular, \(A\) may be the selected coordinate hull \(H\) or an actual normalized coordinate-stable vertex overorder of it. Let

\[
\mathcal W=U(\mathrm{Vir})\mathbf1\subset V_F,
\qquad
J_A=A\cap\mathcal W.
\tag{14}
\]

The intersection \(J_A\) is a graded vertex lattice in \(\mathcal W\), and it is saturated in \(A\):

\[
J_A\cap\varpi A=\varpi J_A.
\tag{15}
\]

Let

\[
P_{(-)}:\mathcal W\longrightarrow F[X]
\tag{16}
\]

be the ordinary **Virasoro** Zhu polynomial map, before passing to the Zhu algebra of the full target. For homogeneous \(a\in\mathcal W\), its zero mode acts on every Virasoro-primary space of weight \(h\) as \(P_a(h)\) times the identity. This is the usual top-space action of the universal Virasoro Zhu algebra \(F[X]\).

The primary space over \(F\) is the kernel of the finite family of maps \(L_r:(V_F)_h\to(V_F)_{h-r}\), \(1\le r\le h\). Its dimension is unchanged by scalar extension from the actual form. Consequently (13) supplies a nonzero such space for every integer \(h\ge h_0\), for some \(h_0\).

Take homogeneous \(a\in J_A\). Mode closure gives

\[
o(a)=a_{\mathrm{wt}(a)-1}\in\operatorname{End}_R(A_h).
\tag{17}
\]

Its characteristic polynomial is monic over \(R\). Since \(P_a(h)\in F\) is an eigenvalue on the nonzero primary subspace, this scalar is integral over \(R\). A DVR is integrally closed in its fraction field, hence

\[
P_a(h)\in R\qquad(h\ge h_0).
\tag{18}
\]

No integral decomposition of \(A_h\), primary projector, or primitive primary vector was used. The argument takes the characteristic polynomial on the entire actual grade \(A_h\).

For \(d=\deg P_a\), Newton interpolation at the consecutive integer arguments beginning with \(h_0\) gives

\[
P_a(X)=\sum_{r=0}^d\Delta^rP_a(h_0)\binom{X-h_0}{r}.
\tag{19}
\]

All finite differences in (19) lie in \(R\). Integer translation preserves the binomial lattice, since

\[
\binom{X-h_0}{r}
=\sum_{j=0}^r\binom{-h_0}{r-j}\binom Xj,
\qquad \binom{-h_0}{r-j}\in\mathbb Z.
\tag{20}
\]

Thus, extending linearly across grades,

\[
\boxed{
P(J_A)\subseteq\operatorname{Bin}_R(X)
:=\bigoplus_{r\ge0}R\binom Xr.
}
\tag{21}
\]

Suppose now that \(A\) contains the coordinate hull of the ordinary Virasoro vacuum lattice, as every coordinate-stable overorder of \(H\) does. The signed actual coordinate states are

\[
q_m=(-1)^m[t^m]U(z+t/z)\mathbf1\in(J_A)_{2m}.
\tag{22}
\]

The [coordinate binomial theorem](coordinate-binomial-zhu.md#the-all-weight-coordinate-calculation) gives \(P_{q_m}(X)=\binom Xm\). Therefore (21) is an equality:

\[
\boxed{P(J_A)=\operatorname{Bin}_R(X).}
\tag{23}
\]

## Divided-power detector on the intersection

For \(a\in\mathcal W_{2m}\), let \(\ell_m(a)\) be the coefficient of \(L_{-2}^m\mathbf1\) in the Virasoro PBW expansion. Every PBW word of weight \(2m\) has at most \(m\) factors, and this is the unique word with exactly \(m\) factors. The generic Zhu reduction

\[
P_{L_{-r}v}(X)
=(-1)^r\bigl((r-1)X+\mathrm{wt}(v)\bigr)P_v(X)
\tag{24}
\]

therefore gives

\[
\deg P_a\le m,
\qquad [X^m]P_a=\ell_m(a).
\tag{25}
\]

Define the rational functional

\[
\lambda_m=m!\ell_m:\mathcal W_{2m}\longrightarrow F.
\tag{26}
\]

Equation (21), together with \(\deg P_a\le m\), proves that its restriction to \((J_A)_{2m}\) is integral:

\[
\boxed{\lambda_m((J_A)_{2m})\subseteq R.}
\tag{27}
\]

This uses the leading coefficient of an integer-valued polynomial; no state or quotient relation is divided by \(m!\).

The PBW-length filtration satisfies

\[
\operatorname{length}(a_{-j}b)
\le\operatorname{length}(a)+\operatorname{length}(b)
\qquad(j\ge1).
\tag{28}
\]

Indeed, normal ordering and derivatives preserve or add the number of Virasoro factors, while contractions reduce it. If \(j\ge2\) and \(\mathrm{wt}(a_{-j}b)=2m\), then

\[
\operatorname{length}(a)+\operatorname{length}(b)
\le\left\lfloor\frac{\mathrm{wt}(a)}2\right\rfloor
+\left\lfloor\frac{\mathrm{wt}(b)}2\right\rfloor
\le m-1.
\tag{29}
\]

This applies to arbitrary rational inputs in \(\mathcal W\). Consequently

\[
\boxed{
\lambda_m\bigl(C_2(\mathcal W)_{2m}\bigr)=0,
\qquad \lambda_m(q_m)=1.
}
\tag{30}
\]

Here \(C_2\) denotes the full span of negative products \(a_{-j}b\) with \(j\ge2\), as in the existing coordinate construction.

There is also a compatible algebra map. Send an even-weight state \(a\in(J_A)_{2m}\) to \(\lambda_m(a)x^{[m]}\), and an odd-weight state to zero. It descends to

\[
\lambda_A:J_A/C_2(J_A)\longrightarrow\Gamma_R(x).
\tag{31}
\]

For two even-weight inputs, the highest PBW coefficients multiply under the \((-1)\)-product, and the factorial factors in (26) give
\(x^{[i]}x^{[j]}=\binom{i+j}{i}x^{[i+j]}\). For two odd-weight inputs, (28) is strictly below half the total weight, so the image of their product is zero. The remaining parity case is immediate. Thus (31) is a unital graded algebra map.

The coordinate map from the actual Virasoro coordinate hull into \(J_A/C_2(J_A)\) sends \(x^{[m]}\) to \([q_m]\). Equation (30) says that (31) is its left inverse. Therefore, whenever the coordinate containment used in (22) holds,

\[
\boxed{
\Gamma_R(x)\hookrightarrow J_A/C_2(J_A)
\twoheadrightarrow\Gamma_R(x)
\quad\text{is split}.
}
\tag{32}
\]

The splitting survives arbitrary scalar extension, in particular reduction modulo \(\varpi\). The full divided-power tower survives in the reduced quotient of this intersection for **every** target, not only the lattice target in the earlier [minimal-hull countermodel](minimal-coordinate-countermodel.md#a-detector-for-every-coordinate-c2-class).

## Exclusion of a Virasoro-only representative change

Fix \(m\ge0\) and any rational homogeneous state

\[
c\in C_2(\mathcal W)_{2m},
\qquad x=q_m+c.
\tag{33}
\]

If \(x/\varpi\) belonged to an actual graded vertex lattice \(A\), it would belong to \(J_A\), because it lies in \(\mathcal W\). But (27) and (30) would then give the contradiction

\[
\lambda_m(x/\varpi)=\varpi^{-1}\notin R.
\tag{34}
\]

Hence

\[
\boxed{
\frac{q_m+c}{\varpi}\notin A
\quad\text{for every }c\in C_2(\mathcal W)_{2m}
\text{ and every actual graded vertex lattice }A.
}
\tag{35}
\]

Equivalently, a representative of this rational Virasoro \(C_2\)-class cannot be made divisible by \(\varpi\) in any allowed vertex overorder. The statement does not require an integral invariant form, so cancellation of the representative's norm does not evade it.

At residue characteristic three, the actual flow representative

\[
v_m=\frac{L_{-2}^m\mathbf1}{m!}
\tag{36}
\]

has \(\lambda_m(v_m)=1\) and has the same rational Virasoro \(C_2\)-class as \(q_m\). Thus (35) also applies with \(q_m\) replaced by \(v_m\). In particular it covers every height \(m=3^r\), including those below the unit-norm threshold of the earlier calculation, and every rational Virasoro-only correction of those states.

## Exact scope of the boundary

The integral carrier in (21), (27), and (32) is the **actual intersection** \(J_A=A\cap\mathcal W\). For the selected model it is \(H\cap\mathcal W\). It is not the intersection \(U\cap\mathcal W\) for a dual module \(U=H^\#\): elements of that dual module are not automatically states whose zero modes preserve \(H_h\) or \(U_h\). The characteristic-polynomial step (17) is then unavailable. It is also not a projected lattice such as the stress carrier \(\mathcal K=\rho(A+C)_{>0}\), where \(\rho\) is the rational vacuum-Virasoro projection. A projected state need not itself belong to an actual vertex lattice, and projection is not a vertex-algebra map. The [projection-glue condition](stress-projection-glue.md#the-vacuum-projection) remains separate.

Likewise,

\[
C_2(A)\cap\mathcal W
\quad\text{need not be contained in}\quad
C_2(\mathcal W).
\tag{37}
\]

Products with nonconformal inputs may have a component, or a total output, in \(\mathcal W\) with nonzero \(\lambda_m\). Thus (32) is a statement about \(J_A/C_2(J_A)\), not about \(A/C_2(A)\). A relation

\[
q_m\in C_2(A)+\varpi A
\tag{38}
\]

can still arise from such inputs. The theorem neither rules out (38) nor supplies a detector annihilating its projected nonconformal relation space. For the same reason, (35) does not exclude a divided representative \((q_m+c)/\varpi\) with arbitrary \(c\in C_2(A)\); that state may leave \(\mathcal W\), and even a Virasoro-valued mixed output need not belong to the kernel in (30).

Finally, eventual Virasoro-primary support does not produce residual modules of the full \(H\) with unbounded absolute bottom weight. A Virasoro-primary vector is killed by positive Virasoro modes; it need not be killed by every lowering mode of \(H\). The [finite-bottom hypothesis](bounded-bottom-overorder.md#exact-residual-hypothesis) and finiteness of the full target's coordinate span therefore remain open. The new restriction shows that a successful improvement of the full quotient must use its nonconformal multiplication data.
