# Closure from the opposite involution

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. This note strengthens the [exponent-two glue reduction](order-eight-exponent-two-glue.md). An actual shifted involution with fixed space equal to the primitive-eighth space supplies the missing factor two when the local complement also contains a nonzero unimodular Gaussian summand.

## Result

Use the hypotheses of the exponent-two reduction: \(L\) is positive definite even unimodular of rank \(24n\), \(g=\widehat\nu e^{2\pi i h_0}\) has actual order eight and type zero, and the fixed and minus lattices have full bilinear pairing content eight. Write the eigenvalue multiplicities as \((r,r,s,s,u,u,u,u)\), and put

\[
Q=L^{\nu^4},\qquad B_8=L\cap\ker(\nu^4+1),
\qquad \mathcal D=Q^*/Q,\qquad e=\dim_{\mathbb F_2}\mathcal D-4r.
\]

Assume that \(e>0\) and every nontrivial Gaussian Smith exponent in the local complement is two. Define

\[
m=e/2,\qquad b_0=s-r-m.
\tag{1}
\]

The [local module theorem](order-eight-exponent-two-glue.md#local-module) identifies \(m\) with the number of exponent-two Gaussian coordinates and \(b_0\) with the number of unimodular Gaussian coordinates. Both are even, and \(m>0\). Write

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)}.
\]

Then

\[
\boxed{
b_0>0\quad\Longrightarrow\quad12\mid n\dim W_n
\qquad\text{for every }n.
}
\tag{2}
\]

More precisely,

\[
\boxed{
b_0>0,\quad4\nmid n
\quad\Longrightarrow\quad
24\mid\dim U_n,\qquad12\mid\dim W_n.
}
\tag{3}
\]

The exponent-two case with \(b_0=0\) remains outside this closure. The construction below still gives an exact opposite-involution formulation of its critical parity, but the new involution then has defect one.

## Controlled lift

Let

\[
N_+=1+\nu+\cdots+\nu^7,\qquad
N_-=1-\nu+\cdots-\nu^7,
\qquad N_4=1+\nu+\nu^2+\nu^3.
\]

The full-content hypotheses give

\[
N_+L=K=L^\nu,\qquad
N_-L=N=L\cap\ker(\nu+1),
\tag{4}
\]

and the forms \(B/8\) on \(K\) and \(N\) are positive integral unimodular forms of rank \(r\). Indeed the norm-map image is eight times the corresponding dual lattice. The [characteristic-shift normal form](order-eight-content-eight.md#structural-input-and-exact-phase) writes

\[
16h=k_+\in K,
\]

where \(k_+\) is characteristic for \((K,B/8)\).

Choose \(y\in L\) with \(N_+y=k_+\), and set

\[
\lambda=N_4y,\qquad
p=\frac{\lambda-k_+/2}{2}.
\tag{5}
\]

Since \((1+\nu^4)\lambda=k_+\), one has \(p\in B_8\otimes\mathbb Q\) and \(4p\in B_8\).

We also impose a local congruence on \(y\). In the established splitting

\[
L\otimes\mathbb Z_2=M\perp T,
\qquad M\cong\mathbb Z_2[C_8]^r,
\]

choose a two-adic preimage of \(k_+\) lying entirely in \(M\). The exact integral fiber of \(N_+\) is dense in its two-adic fiber: (4) is surjective, and its kernel is a full integral lattice in the rational kernel. Therefore \(y\) may be chosen to agree with that preimage modulo \(8(L\otimes\mathbb Z_2)\). In particular,

\[
y_T\in8T,\qquad
p_T=\tfrac12N_4y_T\in4(T\cap\ker(\nu^4+1)).
\tag{6}
\]

Consider the opposite lattice involution

\[
\sigma=-\nu^4.
\]

It fixes \(B_8\) and negates \(Q\). Its standard lift \(\widehat\sigma\) may have order four. Its square is the same sign character as \(\widehat\nu^8\), since

\[
(-1)^{B(x,\sigma x)}=(-1)^{B(x,\nu^4x)}.
\]

Actual order eight of \(g\) gives \(\widehat\nu^8=e^{-2\pi i(8h)_0}\). Also \(2p-8h=\lambda-k_+\in L\). Hence

\[
\boxed{\tau=\widehat\sigma e^{2\pi i p_0}}
\tag{7}
\]

has actual order two. This explicitly cancels any standard-lift doubling; no unproved commutation of \(\widehat\sigma\) with \(g\) is used.

On the fixed lattice \(B_8\), the phase is

\[
\epsilon(x)=e^{2\pi iB(p,x)}\in\{1,-1\}.
\]

It is invariant under \(\nu\). Indeed \(2p=\pi_8\lambda\in B_8^*\), while

\[
\nu p-p=\frac{(\nu^4-1)y}{2}
=-\pi_8y\in B_8^*,\qquad
\pi_8=\frac{1-\nu^4}{2},
\tag{8}
\]

because unimodularity gives \(\pi_8L=B_8^*\). Equation (8) also proves that the twisted momentum coset \(B_8^*-p\) is \(\nu\)-stable.

## Type

The lift in (7) is type zero. This uses both full-content-eight lattices.

Put \(k_-=N_-y\). Since \(N_+\equiv N_-\pmod2\), the characteristic property of \(k_+\) transfers to \(k_-\) for the form \(B/8\) on \(N\). Explicitly, for every \(z\in L\),

\[
\frac{B(k_-,N_-z)}8
=B(y,N_-z)
\equiv B(y,N_+z)
\equiv B(z,N_+z)
\equiv\frac{B(N_-z,N_-z)}8\pmod2.
\]

Surjectivity in (4) proves the assertion for every vector of \(N\). The characteristic norm congruence therefore gives

\[
\frac{k_+^2}{8}\equiv\frac{k_-^2}{8}\equiv r\pmod8.
\tag{9}
\]

Write \(a_j=B(y,\nu^jy)\). Then \(a_0\) is even, \(a_{8-j}=a_j\), and

\[
\frac{k_+^2-k_-^2}{8}=4(a_1+a_3).
\]

Thus \(a_1+a_3\) is even. Equation (9) also gives \(a_4\equiv r\pmod2\). Expanding (5) yields

\[
2p^2
=\frac{\lambda^2}{2}-\frac{k_+^2}{8}
=a_0+a_1-a_3-a_4
\equiv r\pmod2.
\tag{10}
\]

Let \(b=s-r\) and \(\gamma=u-r\). The established actual-type calculation gives \(\gamma\) even, while the rank equation gives \(b+2\gamma=12n-4r\). Hence \(b\equiv0\pmod4\), so

\[
\frac{\operatorname{rk}Q}{4}
=\frac{r+s}{2}=r+\frac b2\equiv r\pmod2.
\]

The representative twisted energy for (7) is \(\operatorname{rk}Q/16+p^2/2\), modulo \(\tfrac12\mathbb Z\). Equations (10) and the last congruence show

\[
4\rho_\tau\equiv
\frac{\operatorname{rk}Q}{4}+2p^2
\equiv0\pmod2.
\tag{11}
\]

This is the order-two type-zero condition. The moving space \(Q\ne0\) supplies positive oscillator energy, so the canonical holomorphic orbifold

\[
\Sigma=V_L^{\operatorname{orb}(\tau)}
\]

is available.

## Opposite defect

The primitive complementary lattices \(Q\) and \(B_8\) have isomorphic discriminant groups. The scalar defect of the \(\tau\)-twisted lattice character is therefore

\[
D_\sigma
=2^{(\operatorname{rk}Q-\dim_{\mathbb F_2}\mathcal D)/2}
=2^{s-r-e/2}
=\boxed{2^{b_0}}.
\tag{12}
\]

This value is unchanged by the fixed shift \(p\). The Gaussian unimodular part splits in rank-two Gaussian blocks, so \(b_0\) is even. Consequently \(b_0>0\) gives \(D_\sigma\ge4\); when \(b_0=0\), the defect is exactly one.

## Traceless insertion

Use the local operator \(P_0=-\nu^2E\) from the [rank-six construction](order-eight-exponent-two-glue.md#quadratic-operator). Strengthen its permitted rational approximation to

\[
P-P_0\in16\operatorname{End}_{\mathbb Z_2}(L\otimes\mathbb Z_2),
\tag{13}
\]

retaining commutation with \(\nu\), vanishing on \(L^{\nu^2}\), trace two, and zero \(S=P+P^*\) trace on each primitive-eighth eigenspace. The same rational affine-density argument permits (13).

Let

\[
S_8=\pi_8S.
\]

It is rational, self-adjoint, supported on the fixed space of \(\sigma\), and has trace zero. Its quadratic Heisenberg state \(a_{S_8}\) is fixed by \(\tau\). The scalar critical trace identity gives

\[
\operatorname{Tr}_{(V_L)_n}o(a_{S_8})=0,
\qquad
\operatorname{Tr}_{\Sigma_n}o(a_{S_8})=0.
\tag{14}
\]

Define the critical twining and twisted traces

\[
A_\tau=\operatorname{CT}\operatorname{Tr}_{V_L}
\bigl(\tau\,o(a_{S_8})q^{L_0-n}\bigr),
\qquad
T_\tau=\operatorname{Tr}_{V_L(\tau)_{\mathbb Z,n}}o(a_{S_8}).
\]

The actual order-two decomposition \(\Sigma=V_L^\tau\oplus V_L(\tau)_{\mathbb Z}\), together with (14), gives the exact identity

\[
\boxed{A_\tau=-2T_\tau.}
\tag{15}
\]

## Twisted moment

The \(\tau\)-twisted momentum set is \(B_8^*-p\). For every \(v\) in this coset,

\[
B(v,Pv)\in\tfrac12\mathbb Z_2.
\tag{16}
\]

To check this, use the orthogonal local splitting from the exponent-two theorem. The operator \(P_0\) vanishes on the regular summand and all complementary summands except \(M_6\). On its primitive-eighth part, \(E\) preserves the projected dual lattice \(B_6^*\), where \(2B_6^*\subseteq B_6\). The bilinear form on \(B_6^*\) therefore has values in \(\tfrac12\mathbb Z_2\). By (6), the \(M_6\)-component of the shift belongs to \(4B_6\), so subtracting it preserves this bound. Finally \(4v\in B_8\subset L\), and (13) gives

\[
B(v,(P-P_0)v)
=\frac1{16}B(4v,(P-P_0)(4v))\in\mathbb Z_2.
\]

This proves (16) for the actual shifted coset, rather than an unshifted replacement.

The oscillator and vacuum contributions to the trace are zero. On fixed directions the oscillator trace is \(\operatorname{Tr}S_8=0\); on moving directions the operator is zero. Thus only the momentum term \(B(v,Pv)\) remains.

By (8), the momentum set is \(\nu\)-stable. Every nonzero vector has a \(\nu\)-orbit of length eight, because \(\nu\) is purely primitive-eighth on this space. Norms and weights are constant along these orbits, while zero momentum has weight zero. The complete twisted character has uniform defect \(D_\sigma\), giving

\[
\boxed{T_\tau\in4D_\sigma\mathbb Z_2.}
\tag{17}
\]

Here the canonical order-two twisted sector is the whole integer-grade space. Taking its grade-\(n\) coefficient introduces no projection denominator. The orbit argument only permutes the momentum labels; it assumes no centralizer lift of \(\nu\) on this twisted module.

## Comparison and closure

On a fixed momentum \(x\in B_8\), the insertion \(a_{S_8}\) has weight \(B(x,Px)\). Its oscillator contribution to the trace again vanishes. The sign \(\epsilon(x)\) from (8) is constant on each eight-element orbit. Replacing it by one changes the weighted theta series by a multiple of sixteen, since the weights on \(L\) are integral at two.

Writing \(q=e^{2\pi iz}\), the scalar oscillator factor \(O_\sigma\) satisfies

\[
\frac{O_\sigma}{\eta^{-24n}}
=\vartheta_4(2z)^{\operatorname{rk}Q}
\equiv1\pmod8,
\]

because \(\operatorname{rk}Q=2(r+s)\) is divisible by four. The weighted theta series itself is eight-divisible. Consequently

\[
\operatorname{CT}\bigl(\eta^{-24n}\Theta_{8,P}\bigr)
\equiv A_\tau=-2T_\tau
\pmod{16\mathbb Z_2}.
\tag{18}
\]

If \(b_0>0\), equations (12) and (17) make the right side divisible by sixteen. The [exponent-two critical congruence](order-eight-exponent-two-glue.md#result) therefore gives \(24\mid\dim U_n\) for every \(4\nmid n\). Its canonical tower then gives \(12\mid\dim W_n\), proving (3). For \(4\mid n\), the existing general divisor three proves (2).

When \(b_0=0\), this argument supplies only \(T_\tau\in4\mathbb Z_2\). At odd \(n\), it gives the exact alternative form

\[
\boxed{
\frac{\dim U_n}{12}\equiv-\frac{T_\tau}{4}\pmod2.
}
\tag{19}
\]

The defect-one parity in (19) is not proved zero. No conclusion for all exponent-two glue follows from the present estimate.

## Review

The author, main arithmetic reviewer, two independent reviewers, separate dyadic reviewer, and research lead freshly read and passed the complete saved note, including the lift cancellation, characteristic transfer, type calculation, controlled fiber approximation, shifted half-integrality, exact canonical factor, and final divisibility. Separate audits also passed the decisive type and projection steps. All local file and heading links were checked. The \(b_0=0\) parity remains explicitly open. Final review status: **PASS**.
