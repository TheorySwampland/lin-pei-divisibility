# Spin obstruction of the critical framed representation

Status: the bilinear form controlling the [relative critical residue modulo four](code-relative-parity.md) is exactly the commutator pairing of a pulled-back Spin extension. It is only the polarization of the full obstruction. An actual framed VOA example shows that a critical orthogonal action need not lift to Spin, but the example lies outside the even Miyamoto subgroup of its displayed frame. No universal vanishing of the required bilinear form is proved or disproved here. Independent source and whole-note review passed.

## Critical representation

Fix an actual strongly rational holomorphic framed VOA of charge \(24n\), with structure codes \(C=D^\perp\), frame length \(r=48n\), and decomposition
\[
V=\bigoplus_{\beta\in D}V^\beta.
\]
Write
\[
S=\mathbb F_2^r/C=D^*,\qquad
P_0=\operatorname{Even}_r/C,\qquad
W=V_n,\qquad d=\dim W,\qquad m_\beta=\dim(V^\beta)_n.
\]
The actual Miyamoto action on \((V^\beta)_n\) is the sign character \((-1)^{\langle\beta,\delta\rangle}\). Its negative-eigenspace dimension is
\[
e_\delta=\sum_{\langle\beta,\delta\rangle=1}m_\beta.
\]
The individual Ising trace congruence gives
\[
e_\delta\equiv d\,\operatorname{parity}(\delta)\pmod2.
\tag{1}
\]
Thus \(P_0\) acts through \(\operatorname{SO}(W)\). The invariant VOA bilinear form restricts to a nondegenerate symmetric form on \(W\), and its character spaces are mutually orthogonal and nondegenerate. This argument uses the complex bilinear form, without assuming a Hermitian structure or an integral VOA form.

For the Spin and \(w_2\) discussion, replace \(W\), when necessary, by its orthogonal direct sum with a trivial representation so that its dimension is at least three. This gives the standard Spin double cover even when \(W=0\), and changes none of \(e_\delta\), \(q_{\mathrm{sp}}\), \(B\), or \(w_2\).

Define
\[
q_{\mathrm{sp}}(\delta)=e_\delta/2\pmod2
\qquad(\delta\in P_0),
\]
and retain the bilinear form from the relative-parity theorem:
\[
B(\delta,\epsilon)=
\sum_{\beta\in D}m_\beta
\langle\beta,\delta\rangle\langle\beta,\epsilon\rangle
\pmod2.
\tag{2}
\]
The division defining \(q_{\mathrm{sp}}\) is valid by (1).

## Clifford calculation

Choose an orthonormal basis of each character space over \(\mathbb C\). A Clifford product of the basis vectors negated by \(\delta\) lifts its action to \(\operatorname{Spin}(W)\), because \(e_\delta\) is even. For any choices of such lifts,
\[
\boxed{
\widetilde\delta^{\,2}=(-1)^{q_{\mathrm{sp}}(\delta)},
\qquad
[\widetilde\delta,\widetilde\epsilon]=(-1)^{B(\delta,\epsilon)}.
}
\tag{3}
\]
Indeed, the square of a product of \(e\) orthogonal unit vectors is \((-1)^{e(e-1)/2}=(-1)^{e/2}\) for even \(e\). Moving two such products past each other contributes \((-1)^{e_\delta e_\epsilon-t}\), where \(t\) counts their common negative coordinates. Since both dimensions are even, this is \((-1)^t\), proving the commutator formula. Equivalently,
\[
e_{\delta+\epsilon}=e_\delta+e_\epsilon-2t
\quad\Longrightarrow\quad
q_{\mathrm{sp}}(\delta+\epsilon)+q_{\mathrm{sp}}(\delta)+q_{\mathrm{sp}}(\epsilon)
=B(\delta,\epsilon).
\tag{4}
\]

The pulled-back central extension represents the second Stiefel–Whitney class \(w_2(W)\). In a basis \(u_1,\ldots,u_t\) of \(P_0\), with dual degree-one cohomology variables \(x_i\), it is
\[
w_2(W)=
\sum_iq_{\mathrm{sp}}(u_i)x_i^2
+\sum_{i<j}B(u_i,u_j)x_ix_j
\in H^2(P_0,\mathbb F_2).
\tag{5}
\]
The cyclic restriction agrees with the sign-representation formula \(w_2(e\,\mathrm{sgn})=\binom e2x^2\); see [Ganguly–Joshi, Lemma 4](https://arxiv.org/pdf/2003.06636).

Consequently \(B|_{P_0}=0\) says precisely that this central extension is abelian. Its square function can still be a nonzero linear functional. A homomorphic lift \(P_0\to\operatorname{Spin}(W)\) exists if and only if \(q_{\mathrm{sp}}=0\), equivalently \(w_2(W)=0\). For example, two copies of a nontrivial sign character have vanishing \(B\) and nonzero \(q_{\mathrm{sp}}\); their pulled-back extension is \(C_4\).

The weaker condition \(B=0\) does permit linearization of the projective spinor action by arbitrary complex scalar phases: commuting lifts of a basis can each be multiplied by \(1\) or \(\mathrm i\) to make their squares one. These scalar-adjusted operators need not lie in Spin. Thus the condition needed for the relative character congruence is commutativity of lifts, not a full Spin lift.

## Actual limitation

Let \(U\) be the actual charge-24 VOA with \(U_1=A_{1,4}^{12}\), obtained as the standard inversion orbifold of the \(A_2^{12}\) Niemeier lattice VOA. Its construction is source-checked in the [nonintegrality note](genus-two-nonintegrality.md). It is framed: [Lam–Shimakura, introduction, Case (i)](https://arxiv.org/html/1209.4677) explicitly includes every Niemeier lattice VOA and its inversion orbifold. Its character is \(J+36\), so
\[
\dim U_1=36,\qquad \dim U_2=196884.
\]
Set \(V=U\otimes U\), of charge 48, and let \(\sigma\) swap its factors. At the critical grade,
\[
(V_2)^{\sigma=-1}\cong U_2\oplus\Lambda^2U_1,
\qquad
e_\sigma=196884+\binom{36}{2}=197514\equiv2\pmod4.
\tag{6}
\]
Hence \(\sigma\in\operatorname{SO}(V_2)\), but its two Spin lifts both have order four. On \(\langle\sigma\rangle\), the commutator pairing vanishes while \(q_{\mathrm{sp}}(\sigma)=1\). This is also an actual type-zero automorphism: its twisted ground weight is \(24/16=3/2\), by [Barron–Dong–Mason, Theorem 3.9](https://arxiv.org/html/math/9803118), and \(4(3/2)\equiv0\pmod2\).

The scope distinction is essential. The swap permutes the tensor frame, whereas every Miyamoto element associated to that frame fixes it pointwise. Thus \(\sigma\) is outside its \(S\), and in particular outside its \(P_0\). Membership in the even Miyamoto subgroup of some other frame has not been established. Equation (6) refutes a blanket Spin-lifting assertion for critical representations of actual framed VOAs, not the special \(P_0\) condition in (2).

## Even neighbor interpretation

Let \(L=\{[V^\beta]:\beta\in D\}\) be the maximal totally singular module-label space defining \(V\) over \(V_C\), in the actual quadratic fusion space of the [relative-parity note](code-relative-parity.md). For nonzero \(\delta\in P_0\), the ordinary coset module \(J_\delta=\psi_\delta\) is singular. The same induction argument produces a positive type-zero \(\tau_\delta\)-twisted module. Its integral part consists of \(J_\delta\boxtimes V^\beta\) with \(\langle\beta,\delta\rangle=0\). The actual orbifold is the framed extension associated to
\[
L_\delta=(L\cap\delta^\perp)\oplus\langle J_\delta\rangle.
\]
Unlike an odd-coset transvection, this operation can enlarge the zero-support code. Let its critical dimension be \(d_\delta\). The established involution congruence gives
\[
d_\delta\equiv2d-3e_\delta\pmod{24},
\qquad
\boxed{d_\delta\equiv2\bigl(d+q_{\mathrm{sp}}(\delta)\bigr)\pmod4.}
\tag{7}
\]
Thus the square obstruction itself measures a critical residue of an actual even neighbor. At \(n=1\), the known divisibility by twelve for both \(V\) and its neighbor forces \(4\mid e_\delta\), so \(q_{\mathrm{sp}}=B=0\) on \(P_0\). At arbitrary odd \(n\), Lin–Pei for \(V\) and all these neighbors would likewise imply \(q_{\mathrm{sp}}=0\). Using that implication as an independent proof of Lin–Pei would reverse the required logic.

For general actual framed VOAs, the available Ising trace proves (1), which removes the determinant obstruction and makes \(B|_{P_0}\) alternating. The Clifford calculation identifies the remaining obstruction but supplies no reason for it to vanish. No actual counterexample with nonzero \(B|_{P_0}\), and no universal theorem forcing its vanishing, has been established here.

## Twined current trace

There is a precise identity for the proposed two-fermion comparison, but its residue alone supplies no further arithmetic. Choose independent frame columns at \(i,j,k\), and put \(u=e_i+e_j\), \(v=e_i+e_k\). The actual even neighbor \(U=V_u\) has zero-support code \(C+\langle u\rangle\) and contains the two-fermion Heisenberg current \(h\). Its physical Miyamoto involution \(g=\tau_v\) fixes this code algebra, hence fixes \(h\). Its standard orbifold \(R=U^{\operatorname{orb}(g)}\) has extension-label space
\[
(L\cap u^\perp\cap v^\perp)\oplus\langle u,v\rangle.
\]
In particular, \(R\) contains the three-fermion affine current of level two. These are actual extensions with the same conformal vector.

Write \(t\mathbf1=h_1h\). The vector
\[
w_h=h(-1)^2\mathbf1-\frac{t}{12n}\omega
\tag{8}
\]
is an ordinary primary vector of weight two, since \(L_2h(-1)^2\mathbf1=t\mathbf1\) and \(L_2\omega=12n\mathbf1\). It belongs to \(U^g\), so it defines the same primary vector in \(R\). With standard type-zero normalization, set
\[
F_{01}=\operatorname{Tr}_U\bigl(g\,o(w_h)q^{L_0-n}\bigr),
\qquad
F_{10}=\operatorname{Tr}_{U(g)}\bigl(o(w_h)q^{L_0-n}\bigr).
\]
Twisted modularity makes \(F_{01}\) a weakly holomorphic weight-two form for \(\Gamma_0(2)\), whose other cusp expansion is \(F_{10}\). The cusp widths are one and two. The residue theorem therefore gives
\[
\operatorname{CT}F_{01}+2\operatorname{CT}F_{10}=0.
\tag{9}
\]
This is the inserted version of the same two-cusp calculation used in the [involution congruence](involution-route.md).

At integral critical weight, the whole twisted grade \(U(g)_n\) belongs to the selected orbifold summand. Thus the left side of (9) is exactly
\[
2\operatorname{Tr}_{R_n}o(w_h)-\operatorname{Tr}_{U_n}o(w_h).
\tag{10}
\]
Both traces vanish separately: each is the constant term of the scalar weight-two primary trace on an actual holomorphic VOA. Hence (9) restates their ordinary primary trace identities. The known two-fermion and three-fermion current divisors, together with the involution congruence, also imply \(4\mid\dim(U_n)^{g=-1}\), but no implication from this to \(B_{V,n}(u,v)=0\) has been derived. Additional arithmetic of the contracted eigenspaces would be needed to make this comparison prove the desired vanishing.
