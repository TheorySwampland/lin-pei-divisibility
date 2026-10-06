# A fixed-frame obstruction for the real thirty-two-dimensional Pauli family

For every positive even integer $n$, the actual positive-GSO Pauli quotient action on $V_{D_{24n}^+}$ has no fixed member of a full Ising frame, and hence no pointwise fixed full frame. This conclusion holds for every Spin-character choice. It uses the frozen fermion trace identity, with the new irreducible ground representation of dimension thirty-two.

If an actual magnetic extension has no weight-two states beyond the fixed-point VOA, it is consequently unframed. The separately established bound $\rho\ge3n/4$ on all nonidentity twisted sectors proves this for every such actual extension at even $n\ge4$. This note does not establish extension existence; the framing of an actual $n=2$ extension remains unresolved by this criterion.

## Parameter and actual action

Put

\[
R=(\mathbb R^2)^{\otimes5},\qquad
G=2_+^{1+10},\qquad t=-I_{32},\qquad
A=G/\langle t\rangle\cong C_2^{10}.
\tag{1}
\]

Write $n\in2\mathbb Z_{>0}$ and $k=3n/2$. Then $k$ is a positive integer, $k\ge3$, and $32k=48n$. The seed and its even fermion subalgebra are

\[
V=V_{D_{24n}^+}=F^{\mathrm{even}}\oplus S^+,
\qquad F=\operatorname{Fer}(48n).
\tag{2}
\]

The prescribed real action on the fermions is $R^{\oplus k}$. Its positive-volume Spin lift can be checked directly on one block, independently of any anomaly calculation. Order an orthonormal basis $e_u$, $u\in\mathbb F_2^5$, by the integer $u_1+2u_2+4u_3+8u_4+16u_5$ and use the Clifford convention $e_u^2=-1$. Define

\[
\widehat Z_i=\prod_{u_i=1}^{\mathrm{increasing}}e_u,
\qquad
\widehat X_i=\prod_{u_i=0}^{\mathrm{increasing}}
\frac{e_u-e_{u+\epsilon_i}}{\sqrt2},
\qquad
\omega_{32}=e_0e_1\cdots e_{31},
\tag{3}
\]

where $\epsilon_i$ is the $i$th binary coordinate vector. These are the negative-eigenspace volumes of the actual Pauli involutions. Each has sixteen orthonormal factors, so its square is $(-1)^{16\cdot17/2}=1$. For distinct tensor positions the projected involutions commute and their common negative eigenspace has dimension eight, so the Spin commutator is $(-1)^8=1$.

At one tensor position, interleaving the sixteen negative eigenvectors with their partners introduces $\binom{16}{2}=120$ transpositions. Consequently

\[
\widehat X_i\widehat Z_i
=\prod_{u_i=0}^{\mathrm{increasing}}
\frac{1+e_ue_{u+\epsilon_i}}{\sqrt2}.
\tag{4}
\]

The sixteen paired coordinate planes have orientation sign $+1$: their order has $8(2^{i-1}-1)$ inversions, respectively $0,8,24,56,120$. Squaring (4) therefore gives $\omega_{32}$. Since both generator lifts square to one, their same-position commutator is exactly $\omega_{32}$. All extraspecial presentation relations hold, giving an actual homomorphism $s_R:G\to\operatorname{Spin}(32)$ with $s_R(t)=\omega_{32}$.

Taking the product of the even Clifford lifts in $k$ ordered orthogonal blocks gives $s_0:G\to\operatorname{Spin}(48n)$ and

\[
s_0(t)=\omega_{32}^{(1)}\cdots\omega_{32}^{(k)}
=\omega_{48n}.
\tag{5}
\]

All lifts of this fixed orthogonal action are $s_\ell(g)=(-1)^{\ell(\bar g)}s_0(g)$, with $\ell\in A^*$, giving $2^{10}=1024$ choices. Every such character kills $t=[G,G]$, so all have the same positive parity value (5). As in the frozen [positive-GSO construction](../work/extraspecial-sixteen-unframed-orbifold.md#representation-and-actual-spin-lift), positive volume acts trivially on $V$, and scalar Spin $-1$ acts as its quantum involution. Each lift therefore gives an actual quotient action of $A$ on (2).

On $F^{\mathrm{even}}$, all these actions restrict to the natural action of the real matrices $R(g)^{\oplus k}$. Scalar Spin $-1$ is trivial there. Thus every structural statement below uses the same even-fermion action, for all $1024$ Spin choices. No vanishing of an orbifold anomaly is assumed.

## Ground representation and the trace contradiction

The positive spinor coset of $D_{24n}^+$ starts at conformal weight $3n>2$. Hence

\[
V_2=(F^{\mathrm{even}})_2.
\tag{6}
\]

The odd space $F^{\mathrm{odd}}$ is a module over $F^{\mathrm{even}}$, whose ground space is

\[
H=F_{1/2}\cong R_{\mathbb C}^{\oplus k}.
\tag{7}
\]

Here $H$ is a genuine $G$-module and carries the induced zero-mode action. It is not being treated as a full VOA module or as an $A$-module, and the odd module need not extend over the spinor extension $V$.

The complex Pauli representation $R_{\mathbb C}$ is irreducible of dimension thirty-two. Indeed the $1024$ matrices

\[
P(x,z)=\prod_{i=1}^5X_i^{x_i}Z_i^{z_i},
\qquad (x,z)\in\mathbb F_2^5\oplus\mathbb F_2^5,
\tag{8}
\]

form a basis of $\operatorname{End}_{\mathbb C}(R_{\mathbb C})$. Each nonzero label has at least one traceless nonidentity $2\times2$ Pauli tensor factor, so its trace vanishes. Products of distinct matrices have a nonzero label, while $\operatorname{Tr}(P(x,z)^{-1}P(x,z))=32$. The trace pairing proves linear independence, and their number equals $32^2$. Their commutant is therefore the scalars; equivalently, the representation is irreducible. Every $G$-submodule of (7) consequently has dimension divisible by thirty-two.

The [frozen fermion trace identity, equation (10)](../work/extraspecial-sixteen-unframed-orbifold.md#trace-obstruction-to-a-frame) holds for every fermion rank, since its proof is a calculation on a basis of the full even weight-two space. In the present notation it states

\[
\operatorname{Tr}_H(u_1)\mathbf1=2\omega_3u,
\qquad u\in(F^{\mathrm{even}})_2.
\tag{9}
\]

On $\psi_i(-3/2)\psi_j(-1/2)\mathbf1$ both sides are $\delta_{ij}\mathbf1$; on each four-distinct-fermion monomial both vanish. These span the space, including its derivative part. Thus (9) makes no quasiprimary assumption.

Let $e$ be a member of a full Ising frame in $V$ whose conformal sum is $\omega$. By (6), $e\in(F^{\mathrm{even}})_2$. Commutation of the frame factors and the conformal sum give $\omega_3e=e_3e=\mathbf1/4$ and $L(1)e=\omega_2e=e_2e=0$. In particular,

\[
\operatorname{Tr}_H(e_1)=\frac12.
\tag{10}
\]

The actual simple Ising subVOA generated by $e$ acts admissibly on $F^{\mathrm{odd}}$, with nonnegative ambient grading shifted by $1/2$. The ambient degrees of states generated by $e$ agree with their Virasoro degrees, and $H$ is the degree-zero space. The frozen [Ising-module argument](modular-extraspecial-sixteen-fixed-frame-obstruction-2026-10-06.md#the-ising-spectrum-on-the-ground-space) therefore applies unchanged: the semisimple Zhu algebra of $L(1/2,0)$ forces $e_1$ on $H$ to be semisimple with possible eigenvalues $0,1/2,1/16$.

If $e$ is fixed by the actual $A$-action, then equivariance on the odd fermion module gives $ge_1g^{-1}=(ge)_1=e_1$ on $H$. Each eigenspace is thus a $G$-submodule of (7), and has dimension divisible by thirty-two. For nonnegative integers $a,b$, (10) would read

\[
\frac12=\frac12(32a)+\frac1{16}(32b)
=16a+2b\in2\mathbb Z,
\tag{11}
\]

a contradiction. Therefore **no member of any full seed Ising frame is fixed by $A$**, and $U=V^A$ has no full Ising frame with conformal vector $\omega$. This holds for all positive even $n$ and all Spin-character choices.

## Extension criterion and scope

Let $W$ be an actual conformal extension of $U$ such that $W_2=U_2$. A full frame of $W$ would then consist of states in $U_2\subset V_2$, with the same products and conformal sum in $V$. It would give the fixed seed frame ruled out above. Consequently

\[
\boxed{W_2=U_2\quad\Longrightarrow\quad W\text{ is unframed}.}
\tag{12}
\]

Consider an actual magnetic extension consisting of $U$ and constituents from nonidentity twisted sectors, with no additional nonvacuum electric constituent at zero flux. The separate [actual Spin and current gate, equations (11)–(12)](clifford-extraspecial-thirty-two-spin-current-gate-2026-10-06.md) proves canonical twisted minima $3n/4$ on anisotropic labels and $3n/2$ on nonzero singular labels. Thus every added constituent starts above weight two for even $n\ge4$, and $W_2=U_2$. Equation (12) proves **every such actual magnetic extension unframed for even $n\ge4$**, independently of its coherent multiplication phases. Those phases and the selected constituents cannot lower the underlying sector minima. Extension existence remains the separate physical gate. At $n=2$, the lower bound is $3/2$, so it does not exclude new weight-two states and cannot decide framing.

The argument makes no String or sigma claim and does not determine the compatible ground characters across different fluxes. In particular, it supplies no new critical-coefficient divisibility result by itself.

## Review

The author, supervising reader, and independent physical reader read the entire saved proof and returned **PASS**, including the actual lift, parameter restriction, irreducible ground representation, reuse of the frozen trace and Ising arguments, and extension criterion. The final minima-citation update also passed the physical reader's review. The [independent structural review](modular-extraspecial-thirty-two-fixed-frame-review-2026-10-06.md) reads the entire final proof and its entire Spin/current source, and returns **PASS** without correction, including the actual-extension conclusion for even $n\ge4$, every coherent phase choice, the exclusion of nonvacuum electric summands, and the unresolved $n=2$ boundary.
