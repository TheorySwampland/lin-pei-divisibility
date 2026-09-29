# A minimal pole-one normalization at charge 24 with no current

Status: every strongly rational holomorphic VOA of central charge 24 with \(V_1=0\) admits a complex modular normalization with cusp pole one. Its only active grade has scalar contribution \(-4\), and an explicit four-term rank-one decomposition completes the mixed matrix criterion within the original three-state family. Pole one is minimal among all finite odd bracket-state families with the stated modular multipliers. The construction uses actual states and the invariant bilinear form, without unitarity or a uniqueness theorem for Moonshine. Independent review passed. The universal divisibility problem remains open.

Throughout, \(V\) is any actual VOA in [the fixed problem](../input/problem.md) with \(c=24\) and \(V_1=0\). Scalar character modularity gives \(Z_V=J=j-744\). Write \(\langle\ ,\ \rangle\) for its normalized nondegenerate invariant symmetric form. The proof uses the [mixed bracket criterion](mixed-bracket-moment.md), the [contraction calculation](contraction-span.md), and the [Virasoro decomposition and zero-mode formula](virasoro-arithmetic.md). No integral form of \(V\) is assumed.

## An actual bracket-weight-five state

The ordinary primary space \(P_2\) is the orthogonal complement of \(\omega\) in \(V_2\): the condition \(L(1)u=0\) is automatic from \(V_1=0\), while \(L(2)u=0\) is equivalent to \(\langle\omega,u\rangle=0\). Since \(\langle\omega,\omega\rangle=c/2=12\), this complement is nondegenerate. Its dimension is \(196883\), so choose \(u\in P_2\) with \(N=\langle u,u\rangle\ne0\). An ordinary primary is also bracket homogeneous of the same weight.

Set

\[
v_4=L[-2]^2\mathbf1,\qquad
v_6=L[-3]^2\mathbf1,\qquad
b_5=u[0]v_4,\qquad b_7=u[0]v_6.
\tag{1}
\]

These states have bracket weights \(4,6,5,7\), respectively. With \(U=o(u)\), the bracket zero-mode commutator identity gives

\[
Q_5=o(b_5)=[U,o(v_4)],\qquad
Q_7=o(b_7)=[U,o(v_6)].
\tag{2}
\]

All three even bracket zero modes \(U,o(v_4),o(v_6)\) are symmetric for the invariant form, so their commutators are globally skew. Let \(P_\omega\) be the orthogonal projector onto \(\mathbb C\omega\). The [Virasoro zero-mode formula](virasoro-arithmetic.md#nonvanishing-in-every-required-weight) gives on \(V_2\)

\[
o(v_4)=cP_\omega+\lambda I,\qquad
o(v_6)=-4cP_\omega+\mu I
\tag{3}
\]

for scalars \(\lambda,\mu\). Indeed, \(A_m=L(-m)L(m)\) vanishes on \(V_2\) unless \(m=2\), because \(V_1=0\), and \(A_2=(c/2)P_\omega\). The coefficients of \(A_2\) in \(o(v_4)\) and \(o(v_6)\) are \(2\) and \(-8\).

The weight-two primary identity gives \(U\omega=2u\). Since \(U\) is symmetric, equations (2)–(3) give, for \(x\in V_2\),

\[
Q_5x=4\bigl(\langle\omega,x\rangle u-\langle u,x\rangle\omega\bigr),
\qquad Q_7|_{V_2}=-4Q_5|_{V_2}.
\]

Thus \(Q_5\omega=2cu\), \(Q_5u=-4N\omega\), and \(Q_5\) vanishes on \(\{\omega,u\}^{\perp}\). Its rank is two, and

\[
t_5:=\operatorname{Tr}_{V_2}Q_5^2=-16cN=-384N\ne0,
\qquad t_7:=\operatorname{Tr}_{V_2}Q_7^2=16t_5\ne0.
\tag{4}
\]

This establishes nonzero traces on the full actual grade using only the bilinear form. No positivity or characteristic-polynomial integrality is assumed.

For the concrete finite decomposition below, scale \(u\) once so that \(N=1/192\), which is possible over \(\mathbb C\). With \(W=\operatorname{span}\{\omega,u\}\), the resulting operators satisfy

\[
Q_5^2|_W=-I_W,\qquad Q_5|_{W^\perp}=0,
\qquad t_5=-2,\qquad t_7=-32.
\tag{4a}
\]

In particular, on \(V_2\) the characteristic polynomial of \(Q_5\) is \(X^{196882}(X^2+1)\).

## Its contraction and low-grade trace

Write

\[
T_5=\operatorname{Tr}_VQ_5^2q^{L_0-1},\qquad
A_5=Z(b_5[1]b_5),\qquad
\alpha_5=[q^{-1}]A_5.
\]

Zhu recursion and bracket homogeneity give

\[
T_5-\frac1{12}E_2A_5\in M_{10}^!,
\qquad A_5\in M_8^!.
\tag{5}
\]

Every one-point trace has pole at most one, and \(V_1=0\) gives \([q^0]A_5=0\). Since \(M_{20}\) has basis \(E_4^5,E_4^2E_6^2\), multiplying by \(\Delta\) shows that a weight-eight form with pole at most one is \(E_4^2(\alpha j+\gamma)\). The coefficient \([q^0](E_4^2j)=744+480=1224\) therefore yields

\[
\boxed{A_5=\alpha_5 E_4^2(j-1224).}
\tag{6}
\]

There is also an exact relation between \(\alpha_5\) and the actual trace (4). Multiply (5) by \(E_4/\Delta\), of weight \(-8\) and pole one. Skewness kills the vacuum and \(V_1=0\), so \(T_5=t_5q+O(q^2)\). Thus the constant coefficient of \((E_4/\Delta)T_5\) is \(t_5\). The weight-two residue identity gives, with \(F=j(j-1224)\),

\[
\begin{aligned}
t_5
&=\frac{\alpha_5}{12}\operatorname{CT}(E_2F)\\
&=\frac{\alpha_5}{12}(911520-1224\cdot720)
=2520\alpha_5.
\end{aligned}
\tag{7}
\]

Here \(\operatorname{CT}(E_2j)=720\) and \(\operatorname{CT}(E_2j^2)=911520\). In particular, (4) proves

\[
\alpha_5=-\frac{16}{105}N=-\frac1{1260}\ne0.
\]

This nonvanishing follows from an actual VOA state and the invariant form, not a formal choice of an anomaly section.

## Explicit pole-one normalization

First construct a weight-seven contraction pair in this actual \(V\). The [algebraic Virasoro decomposition](virasoro-arithmetic.md#a-global-virasoro-lattice) gives nondegenerate primary spaces \(P_h\), without a unitarity hypothesis. In particular, \(V_7=P_7\oplus D_7\), where \(D_7=\sum_{m\ge1}L(-m)V_{7-m}\). Invariance gives \(P_7=D_7^\perp\), so this direct sum implies nondegeneracy of the restricted pairing on \(P_7\). The decomposition follows from nonsingularity of positive-integral-weight Virasoro Verma forms at \(c=24\), splitting each nondegenerate highest-weight summand off inductively.

The character \(J\) and the same Virasoro decomposition give

\[
\begin{aligned}
\dim P_7
&=[q^7]\left(qJ\prod_{m\ge1}(1-q^m)-(1-q)\right)
=3,898,575,000,125,\\
\dim\mathfrak{so}(V_2)&=196884\cdot196883/2
=19,381,556,286.
\end{aligned}
\]

Therefore the kernel of \(P_7\to\mathfrak{so}(V_2)\), \(a\mapsto o(a)|_{V_2}\), has dimension greater than \(\dim P_7/2\). A totally isotropic subspace of a nondegenerate symmetric space has dimension at most half the total dimension. Hence that kernel contains an actual ordinary primary \(a_0\) with \(\langle a_0,a_0\rangle\ne0\). Put \(Q_0=o(a_0)\), so \(Q_0|_{V_2}=0\). Its leading contraction coefficient is \(\alpha_0=-\langle a_0,a_0\rangle/12012\ne0\).

Set \(a_7=b_7\). This second state is bracket homogeneous, and need not be ordinary primary. For \(i=0,7\), the [weight-seven contraction formula extended to odd bracket states](mixed-bracket-moment.md#quadratic-recursion-for-the-enlarged-class) gives

\[
A_i=Z(a_i[1]a_i)=\Delta(\alpha_iH+12t_i),
\qquad H=j^2-1464j+142560,
\qquad \alpha_0\ne0,\quad t_0=0,\quad t_7=-32.
\tag{8}
\]

The elementary polynomial identity

\[
\boxed{\frac{F-H}{120}-300=2(j-744)=2J}
\tag{9}
\]

provides the normalization. On the three states \((a_0,b_7,b_5)\), take a diagonal symmetric matrix with entries

\[
\boxed{
\begin{aligned}
C_{55}&=\frac{E_4}{120\alpha_5\Delta}=-\frac{21E_4}{2\Delta},\\
C_{00}&=\frac{-1/120+25\alpha_7/t_7}{\alpha_0\Delta}=\frac{d_0}{\Delta},\\
C_{77}&=-\frac{25}{t_7\Delta}=\frac{25}{32\Delta}.
\end{aligned}}
\tag{10}
\]

Here \(d_0=(-1/120-25\alpha_7/32)/\alpha_0\). The labels \(0,7,5\) name the three states, whose bracket weights are respectively \(7,7,5\). The displayed multiplier weights are therefore exactly \(2-k_i-k_i\). Every entry is holomorphic on the upper half-plane and has cusp pole at most one. Equations (6), (8), and (9) give

\[
\sum_{i,j}C_{ij}A_{ij}
=\frac F{120}-\frac H{120}-300
=2J.
\tag{11}
\]

Equivalently, the two weight-seven entries have aggregate coefficients \(P_\alpha=-1/120\) and \(P_t=-25\), where \(C_i=P_i/\Delta\). These complex coefficients need not have integral Fourier expansions.

## The full moment and its only active grade

Let

\[
B=\sum_{i,j}C_{ij}T_{ij},\qquad
T_{ij}=\operatorname{Tr}_V o(a_i)o(a_j)q^{L_0-1},
\]

where \(a_5=b_5\). The mixed recursion and (11) give \(B-E_2J/6\in M_2^!\). Each quadratic trace starts at \(q\), while every multiplier has pole at most one, so \(B\) is holomorphic at the cusp. Therefore \(B-E_2J/6\) has pole at most one and leading coefficient \(-1/6\). Since that weight-two modular space is \(\mathbb C D_qj\), with \(D_qj=-q^{-1}+O(q)\),

\[
\boxed{B=\frac{E_2J+D_qj}{6}.}
\tag{12}
\]

Only grades \(0\le s\le2\) enter the constant term. Define

\[
\beta_s=\sum_{i,j}[q^{1-s}]C_{ij}\,
\operatorname{Tr}_{V_s}(Q_iQ_j).
\]

The vacuum and missing grade give \(\beta_0=\beta_1=0\). Equation (7) and the leading coefficients in (10) give directly

\[
\boxed{
\beta_2=\frac{t_5}{120\alpha_5}-25
=21-25=-4.}
\tag{13}
\]

This also equals the constant coefficient of (12), since \(\operatorname{CT}(E_2J)=-24\) and \(\operatorname{CT}(D_qj)=0\). The separate bracket-five and bracket-seven contributions are both odd; the criterion uses the even scalar of the entire coefficient matrix, rather than requiring each diagonal contribution to be even.

## An explicit finite matrix decomposition

Use the parameter basis \((e_0,e_7,e_5)\) corresponding to \((a_0,b_7,b_5)\), and put

\[
D=C^{(2)}=[q^{-1}]C
=\operatorname{diag}\left(d_0,\frac{25}{32},-\frac{21}{2}\right),
\qquad x=e_5,\qquad k=e_7+4e_5.
\]

On \(V_2\), the operator map \(\mathcal Q_2(v)=\sum_i v_iQ_i|_{V_2}\) satisfies

\[
\mathcal Q_2(e_0)=0,\qquad
\mathcal Q_2(k)=0,\qquad
\mathcal Q_2(x)=Q_5.
\]

For a vector \(v\), write \(v^2=vv^{\mathsf T}\), with no complex conjugation. The exact identity

\[
\boxed{
D=(\sqrt{d_0}\,e_0)^2+x^2
+\left(x-\frac{25}{8}k\right)^2
+\left(\frac{5i\sqrt{23}}8k\right)^2}
\tag{14}
\]

is a decomposition with four integer coefficients, all equal to one. Its operator images are \(0,Q_5,Q_5,0\), respectively. By (4a), these have integral characteristic polynomials on all of \(V_2\). Expanding the last three terms gives \(2x^2-(25/8)(xk^{\mathsf T}+kx^{\mathsf T})+(25/32)k^2\), which verifies (14) in the displayed parameter basis.

At grades zero and one all the skew zero modes vanish. Any complex symmetric coefficient matrix has a finite rank-one square decomposition, absorbing its complex scalars into square roots, and its combined operators there are zero. Thus the required decompositions also hold for \(C^{(0)}\) and \(C^{(1)}\).

**Theorem.** Every strongly rational holomorphic VOA of central charge 24 with \(V_1=0\) admits a three-state family of bracket weights \(7,7,5\) and a complex modular multiplier matrix satisfying the normalization and every integral-characteristic-polynomial decomposition in the mixed bracket criterion with pole bound one.

The only grade requiring a nonzero arithmetic operator is \(V_2\), where the four explicit summands in (14) suffice. No additional states, higher Zhu enlargement, or square-span existence theorem are needed. Characteristic-polynomial integrality is used at precisely the grades required by the criterion; no global arithmetic statement about these three zero modes is asserted.

## Minimality and scope

Pole zero is impossible for any finite odd bracket-state family in this criterion. Indeed, a nonzero entry \(C_{ij}\in M_{2-k_i-k_j}\), holomorphic also at the cusp, requires \(2-k_i-k_j\ge0\). The positive odd bracket weights then force \(k_i=k_j=1\), with a constant multiplier. But \(V_{[1]}=V_1=0\), so every such normalization is zero. It cannot equal \(2J\). The pole-one construction is therefore minimal in the full mixed class considered here.

The earlier pole-two lower bound concerned the all-weight-seven normalization family. Equation (10) shows that it does not persist when bracket weight five is admitted. Pole two can still support the nontrivial two-grade redistribution in the [mixed weight-seven and weight-nine construction](mixed-redistribution.md); this pole-one normalization has only one active grade.

This proves the weaker matrix criterion for every actual VOA in the stated current-free charge-24 class, with its finite arithmetic established directly. It uses the character \(J\), not identification of \(V\) with Moonshine. It neither proves multiplier existence at higher central charge nor adds a new divisibility family: the charge-24 divisibility target is immediate when \(V_1=0\). Its new content is the smaller, provably minimal multiplier pole and the explicit arithmetic decomposition after the odd contributions \(21\) and \(-25\) cancel to an even total.

## Review

A focused independent VOA and application review passed the nondegeneracy of \(P_2\) and \(P_7\), the actual-state kernel argument, the rank-two commutator and its signs, the contraction formula for the nonprimary bracket-seven state, the weight-eight calculation, the residue normalization, the full moment, and pole minimality. It also independently expanded (14) and checked the integral characteristic polynomials on the complete grade \(V_2\). No unitarity, higher Zhu surjectivity, or arithmetic square-span assumption enters this proof.

An exact SymPy check verified the polynomial identity, \(t_5/\alpha_5=2520\), the coefficient-matrix decomposition, its four operator images, and the quadratic characteristic polynomial on \(W\). Using the existing Fourier builder, it also checked (12) through \(q^{10}\), including \(B=-4+65616q+O(q^2)\). These finite checks supplement the modular and VOA arguments above.
