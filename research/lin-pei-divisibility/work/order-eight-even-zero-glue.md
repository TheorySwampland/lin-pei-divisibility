# Even-parameter closure for full content eight

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. This note closes the zero-glue case left outside the [complement-glue theorem](order-eight-complement-glue.md) when \(n\equiv2\pmod4\), including fourth-twist defect one. A quadratic state fixed by the square automorphism has integral spectrum at two on its selected fourth sector. An independent opposite-involution argument also strengthens the seed constant when the fourth defect is larger than one.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\widehat\nu\) a standard lift, \(\nu\) of order eight, and \(h\) fixed by \(\nu\). Assume that

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

both have full bilinear pairing content eight. Write the eigenvalue multiplicities as \((r,r,s,s,u,u,u,u)\), and put

\[
Q=L^{\nu^4},\qquad B_8=L\cap\ker(\nu^4+1),\qquad
e=\log_2|Q^*/Q|-4r.
\]

Assume

\[
e=0,\qquad n\equiv2\pmod4.
\tag{1}
\]

For \(Z_L=P_L(j)\), \(C_L=\operatorname{CT}(E_2Z_L)\), and the actual canonical orbifolds

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad W=V_L^{\operatorname{orb}(g)},
\]

one has

\[
\boxed{12\mid\dim U_n,\qquad6\mid\dim W_n.}
\tag{2}
\]

If also \(D_4\ge4\), then

\[
\boxed{48\mid C_L,\qquad48\mid P_L(0).}
\tag{3}
\]

Combining (2) with the existing nonzero-glue result and the general divisor three proves \(12\mid n\dim W_n\) for every even \(n\) under the full-content-eight hypotheses. The proof does not establish \(24\mid\dim U_n\) or the remaining Lin–Pei condition at odd \(n\).

## Local structure and type

The [regular splitting and discriminant calculation](order-eight-complement-glue.md#local-discriminant), with \(e=0\), give

\[
L\otimes\mathbb Z_2=M\perp A\perp T_8,
\qquad M\cong\mathbb Z_2[C_8]^r.
\tag{4}
\]

Here \(A\) and \(T_8\) are even unimodular, purely \(\Phi_4\) and purely \(\Phi_8\), respectively. Set

\[
b=s-r=\tfrac12\operatorname{rk}A,\qquad
\gamma=u-r=\tfrac14\operatorname{rk}T_8.
\]

The [actual type arithmetic](order-eight-even-fixed-form.md#actual-type-arithmetic) and [defect formula](order-eight-even-fixed-form.md#defect-one-example) give

\[
\gamma\in2\mathbb Z_{\ge0},\qquad
4r+b+2\gamma=12n,\qquad
22r+6b+11\gamma\equiv0\pmod8,
\qquad D_4=2^{2\gamma}.
\tag{5}
\]

The type congruence retains the characteristic shift: its characteristic norm is congruent to \(r\pmod8\). Write \(b=4a\), \(\gamma=2d\), as permitted by (5). Then \(r+a+d=3n\) and \(r+d\equiv0\pmod4\), so

\[
\boxed{b\equiv12n\pmod{16}.}
\tag{6}
\]

Under (1), this gives \(b\ge8\). More generally \(4\nmid n\) gives \(b\ge4\).

## Integral quadratic weight

Let \(A_4=L\cap\ker(\nu^2+1)\). Its two-adic completion contains the nonzero even unimodular summand \(A\) in (4), so it has an odd pairing. Density supplies actual vectors \(u,v\in A_4\) whose Gram matrix is

\[
G_C=\begin{pmatrix}2a_C&b_C\\b_C&2c_C\end{pmatrix},
\qquad b_C\text{ odd},\qquad
D_C=4a_Cc_C-b_C^2\text{ odd}.
\tag{7}
\]

Let \(S\) be the exact rational orthogonal projection onto \(C=\operatorname{span}_{\mathbb Q}(u,v)\). It is self-adjoint, has trace two, and is supported on the global \(\Phi_4\)-space. Since \(\nu^2=-1\) on this space, \(S\) commutes with \(\nu^2\); no commutation with \(\nu\) is required.

For \(p\in A_4^*\), put \(q_1=B(u,p)\) and \(q_2=B(v,p)\). These charges are integers. The partial momentum energy is

\[
\boxed{
q_S(p):=\tfrac12B(p,Sp)
=\frac{c_Cq_1^2-b_Cq_1q_2+a_Cq_2^2}{D_C}
\in\mathbb Z_{(2)}.
}
\tag{8}
\]

Here \(\mathbb Z_{(2)}\) denotes the rationals with odd denominator. This exact global projector needs no approximation of a local operator.

## Actual fourth-sector charge

The actual automorphism \(g^4\) fixes \(V_{A_4}\) pointwise. Indeed \(\nu_A:=\nu|_{A_4}\) satisfies \(\nu_A^2=-1\). The fourth power of its standard lift acts on \(e^a\) by \((-1)^{B(a,\nu_A^2a)}=(-1)^{-a^2}=1\). Changing the lift by any character \(\chi\) contributes

\[
\chi\bigl((1+\nu_A+\nu_A^2+\nu_A^3)a\bigr)=\chi(0)=1.
\]

The restriction of \(g\) to \(V_{A_4}\) is such a lift, and the fixed shift is perpendicular to \(A_4\). The Heisenberg action of its fourth power is also the identity.

The \(g^4\)-twisted module therefore restricts to an untwisted weak \(V_{A_4}\)-module. Regularity of the positive-definite lattice VOA decomposes it into ordinary lattice modules, so its \(\Phi_4\)-momenta lie in \(A_4^*\) and its oscillator modes are integral. This supplies the charge statement intrinsically, including any original affine shift. The untwisted seed also has integral \(A_4\)-charges, since \(A_4\subset L\).

Put \(\sigma=g^2\). The quadratic Heisenberg state \(a_S\) is \(\sigma\)-fixed and belongs to \(U\). It is the partial conformal vector for the two-dimensional space \(C\). In both the untwisted seed and the \(g^4\)-twisted module, its momentum contribution is in \(\mathbb Z_{(2)}\) by (8), and its two Heisenberg directions have integer oscillator modes and zero vacuum insertion. Every eigenvalue of \(o(a_S)\) is therefore an element of \(\mathbb Z_{(2)}\).

The canonical \(\sigma\)-actions commute with \(o(a_S)\). Restricting to the actual untwisted invariant space or the actual selected fourth-twisted space preserves this spectrum. Their inserted traces consequently lie in \(\mathbb Z_{(2)}\). This argument introduces no division by the group order and requires no lower bound on \(D_4\).

## Primitive square sector

The [established defect bound](order-eight-even-fixed-form.md#defect-one-example) gives \(D_2\ge16\) when \(4\nmid n\). In either primitive \(\sigma\)-twisted sector, the fixed momentum space has no \(\Phi_4\)-component. The insertion has half-integer oscillator modes on the support of \(S\), and vacuum term \(\operatorname{Tr}S/16=1/8\). With

\[
\mathcal A(q)=\sum_{m\ge1}\frac{m q^m}{1-q^m},
\]

its full trace is

\[
H\left(\frac18+\mathcal A(q^{1/2})-2\mathcal A(q)\right),
\tag{9}
\]

where \(H\) is the complete primitive twisted character. All its coefficients have uniform scalar multiplicity \(D_2\), so every coefficient of (9) is integral at two. The canonical primitive sector is the whole integer-weight part; no further projection denominator occurs.

Summing over the four actual canonical sectors of \(U\), the [quadratic critical identity](order-eight-ramified-glue.md#quadratic-state) gives

\[
\operatorname{Tr}_{U_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim U_n
=\frac{\dim U_n}{12}.
\tag{10}
\]

The left side belongs to \(\mathbb Z_{(2)}\) by the preceding two sections, so \(4\mid\dim U_n\). The existing order-four divisor three yields \(12\mid\dim U_n\).

## Even-parameter consequence

The [exact canonical tower](lattice-order-eight-defect.md#exact-intermediate-obstruction) and [odd-sector bound](lattice-order-eight-defect.md#small-multiplicity) give

\[
2\dim W_n\equiv\dim U_n+3E\pmod{24},\qquad
16\mid E\quad(4\nmid n),
\tag{11}
\]

where \(E\) is the total critical dimension of the four odd twisted sectors. These facts do not require \(D_4\ge4\). Thus \(12\mid\dim U_n\) implies \(6\mid\dim W_n\), proving (2), including \(D_4=1\).

For nonzero complement glue, the existing [even-parameter theorem](order-eight-complement-glue.md#result) proves Lin–Pei when \(n\equiv2\pmod4\). Its fourth-defect hypothesis is automatic there: the structural inequality \(e\le2\gamma\) gives \(D_4=2^{2\gamma-e/2}>1\), and defect two is excluded in this full-content family. Together with (2), this covers every \(n\equiv2\pmod4\). If \(4\mid n\), the general divisor three suffices.

The argument of (7)–(10) applies whenever the local pure \(\Phi_4\)-lattice contains such an even unimodular plane and \(D_2\ge8\). At odd \(n\), it yields the already known divisor twelve on \(\dim U_n\), without the extra factor two needed for the remaining odd-parameter problem.

## Auxiliary opposite involution

Assume \(D_4\ge4\) for the rest of this comparison. Then (5) gives \(\gamma>0\). The controlled construction in the [opposite-involution theorem](order-eight-opposite-involution.md#controlled-lift) uses only the full-content hypotheses and \(b\equiv0\pmod4\), so it applies to (4). The details needed here are included to retain the actual shift and type.

Put

\[
N_+=\sum_{j=0}^7\nu^j,\qquad N_-=\sum_{j=0}^7(-\nu)^j,
\qquad N_4=1+\nu+\nu^2+\nu^3.
\]

The norm maps satisfy \(N_+L=K\) and \(N_-L=N\). The forms \(B/8\) on \(K,N\) are integral unimodular, and the fixed-shift normal form is

\[
16h=k_+\in K,
\]

with \(k_+\) characteristic for \((K,B/8)\). Choose \(y\in L\) with \(N_+y=k_+\), and define

\[
\lambda=N_4y,\qquad
p=(\lambda-k_+/2)/2\in B_8\otimes\mathbb Q.
\tag{12}
\]

The integral fiber of \(N_+\) is dense in its two-adic fiber. Choose \(y\) congruent modulo eight to a preimage lying in \(M\). Its complementary component then lies in \(8(A\perp T_8)\), and

\[
p_{T_8}\in4T_8,\qquad 4p\in B_8,\qquad 2p\in B_8^*.
\tag{13}
\]

Let \(\xi=-\nu^4\). It fixes \(B_8\) and negates \(Q\). Its standard-lift square is the same sign character as \(\widehat\nu^8\), because \(B(x,\xi x)\equiv B(x,\nu^4x)\pmod2\). Since \(g^8=1\) and \(2p-8h=\lambda-k_+\in L\),

\[
\tau=\widehat\xi e^{2\pi i p_0}
\tag{14}
\]

has actual order two.

For completeness, put \(k_-=N_-y\). Characteristic transfer gives

\[
k_+^2/8\equiv k_-^2/8\equiv r\pmod8.
\]

Writing \(a_j=B(y,\nu^jy)\), their difference is \(4(a_1+a_3)\), so \(a_1+a_3\) is even. Also \(a_4\equiv r\pmod2\), while \(a_0\) is even. Equation (12) consequently gives

\[
2p^2=a_0+a_1-a_3-a_4\equiv r\pmod2.
\]

Thus the twisted ground weight satisfies

\[
4\rho_\tau\equiv\frac{\operatorname{rk}Q}{4}+2p^2
=r+\frac b2+2p^2\equiv0\pmod2.
\tag{15}
\]

This is type zero. The moving space \(Q\ne0\) supplies positivity. The canonical holomorphic orbifold \(\Sigma=V_L^{\operatorname{orb}(\tau)}\) is therefore available. Since \(Q\) and \(B_8\) have the same discriminant order \(2^{4r}\), the full twisted character has uniform defect

\[
D_\tau=2^{(\operatorname{rk}Q-4r)/2}=2^b\ge16.
\tag{16}
\]

## Integral fixed current

Define the charge lattice

\[
J=\{v\in B_8:B(v,p)\in\mathbb Z\}.
\tag{17}
\]

Every \(v\in J\) is a fixed Heisenberg current. Its charges on the untwisted sector are integral because \(v\in L\). The twisted momentum coset is \(B_8^*-p\), so (17) makes its charges integral on that sector as well, including the canonical integer-weight part.

By (13), \([B_8:J]\) is at most two. Both \(\det B_8\) and \(\det J\) are powers of two. On the other hand, the local completion of \(J\) contains the unimodular \(T_8\), because \(p_{T_8}\in4T_8\). This summand is nonzero since \(\gamma>0\), and therefore supplies an odd pairing. Density gives actual vectors of \(J\) with odd pairing. It follows that the full bilinear pairing content of \(J\) is one: no odd prime can divide every pairing because \(\det J\) is a power of two, and two does not divide every pairing either.

The [integral-current theorem](trace-review.md#integral-current-extension) gives \(24\mid B(v,w)\dim\Sigma_n\) for every \(v,w\in J\). Taking an integer combination of pairings equal to one yields

\[
\boxed{24\mid d_\Sigma:=\dim\Sigma_n.}
\tag{18}
\]

## Scalar seed comparison

Write

\[
G_\tau=\operatorname{Tr}_{V_L}(\tau q^{L_0-n}),\qquad
H_\tau=\operatorname{ch}V_L(\tau),\qquad
G_0=\operatorname{CT}G_\tau,\qquad t=\operatorname{CT}H_\tau,
\]

Writing \(q=e^{2\pi iz}\), put

\[
\mathcal H(q)=\sum_{m\ge1}\frac{m q^m}{1+q^m},\qquad
F_2(z)=2E_2(2z)-E_2(z)=1+24\mathcal H(q).
\]

Type zero and central charge \(24n\) make \(G_\tau\) a weight-zero function on \(\Gamma_0(2)\), with exact transform \(G_\tau|_0S=H_\tau\). Also

\[
F_2|_2S=-\tfrac12F_2(z/2).
\]

The two cusp widths are one and two. The residue identity for the weight-two form \(F_2G_\tau\) therefore gives

\[
G_0+24\operatorname{CT}(\mathcal H(q)G_\tau)
=t+24\operatorname{CT}(\mathcal H(q^{1/2})H_\tau).
\tag{19}
\]

The scalar orbifold identity is \(2d_\Sigma=d_L+G_0+2t\), where \(d_L=\dim(V_L)_n\). Combining it with (19) yields

\[
d_L-24\operatorname{CT}(\mathcal H(q)G_\tau)
=2d_\Sigma-3t
-24\operatorname{CT}(\mathcal H(q^{1/2})H_\tau).
\tag{20}
\]

The right side is divisible by 48: equation (18) controls \(2d_\Sigma\), while every coefficient of \(H_\tau\) is divisible by \(D_\tau\ge16\), controlling the other two terms.

An actual involution has \(G_\tau\equiv Z_L\pmod2\) coefficientwise. Also \(\mathcal H\equiv\mathcal A\pmod2\), with \(\mathcal A=(1-E_2)/24\). Consequently the left side of (20) is congruent modulo 48 to

\[
d_L-24\operatorname{CT}(\mathcal A Z_L)
=\operatorname{CT}(E_2Z_L)=C_L.
\]

Thus \(48\mid C_L\). The [polynomial normalization](order-eight-content-eight.md#arithmetic-consequence) gives \(C_L\equiv P_L(0)\pmod{48}\), proving (3).

This opposite-involution argument also applies at odd \(n\), because (6) still gives \(D_\tau\ge16\). It then recovers the known seed divisibility without fixing the remaining combined seed and fourth-current parity.

## Review

The author, supervising arithmetic reviewer, research lead, and independent selected-sector reviewer freshly read and passed the complete saved note. The reviews checked the exact binary projector, weak-module restriction and lattice regularity, canonical selected-sector spectrum without a fourth-defect assumption, primitive vacuum normalization, actual opposite lift and type, integral-charge current lattice, and both cusp factors in the scalar seed comparison. Every local file and heading reference resolves, and the equation labels and whitespace check pass. The odd-parameter limitation remains explicit. Final review status: **PASS**.
