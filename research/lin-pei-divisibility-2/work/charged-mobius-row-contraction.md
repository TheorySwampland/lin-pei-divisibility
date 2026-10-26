# Charged Möbius row contraction

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. The charged sewing operator has a closed reduction along **every** Möbius quasiprimary row of the actual base. Every coefficient before the row's Gram normalization is an integer. The remaining state operations are ordinary singular OPE returns and quadratic zero-mode contractions; no coordinate factorial remains as a separate coefficient denominator.

This covers the entire operator, including the earlier complementary contribution. It does not prove integrality of its trace: the actual quasiprimary coevaluations, their projection conductors, and the displayed derivative Gram factors remain. The vacuum OPE return in the first contraction sums to an integer scalar. The full second contraction and every nonvacuum return are retained.

## Actual row decomposition

Use the [charged sewing setup](charged-sewing-reduction.md):

\[
U=(V^{\otimes m})^{C_m},\qquad B=U\otimes U,\qquad
N=2nm,\qquad \mathcal M_N=V_n\otimes V_n,
\tag{1}
\]

where \(m>\max(2n,3)\) is prime. The charged module has no weights below \(N\). Its top has reflection interchange \(J\), with \(\operatorname{Tr}J=D=\dim V_n\). The physical base reflection is \(r=1\otimes r_0\). It is an isometric involution commuting with the Möbius operators.

All adjoints use the normalized invariant bilinear form, without a positive Hermitian form. Put

\[
Q_h=\ker L_1\cap B_h,\qquad h\ge1,\qquad
T^{[j]}=\frac{L_{-1}^j}{j!},
\qquad
t_h(s)=\binom{s+h-1}{2h-1}\quad(s\ge h).
\tag{2}
\]

The positive-weight Möbius decomposition is

\[
B_s=\bigoplus_{h=1}^{s}T^{[s-h]}Q_h,\qquad
(T^{[s-h]}a,T^{[s-h]}b)=t_h(s)(a,b).
\tag{3}
\]

One proves (3) by induction with \(L_1^\dagger=T\) and \([L_1,T]=2L_0\). A lowest vector of weight \(h>0\) has nonzero descendant norm factor \(\binom{2h+j-1}{j}\), so each descendant row is nondegenerate and its orthogonal complement is \(\ker L_1\). The vacuum contributes no positive derivative. This argument is characteristic zero and asserts no integral orthogonal splitting.

Let \(\Gamma_h\) be the actual form coevaluation on \(Q_h\), and write

\[
\mathsf C_h=(1\otimes r)\Gamma_h=\sum a\otimes b,\qquad
r_h=\sum(a,b)=\operatorname{Tr}_{Q_h}r\in\mathbb Z.
\tag{4}
\]

The tensor \(\mathsf C_h\) is symmetric because \(r\) is self-adjoint. Every sum below uses this same reflected tensor. Define the actual states and top-space operator

\[
W_{h,\ell}=\sum a_\ell b\quad(0\le\ell\le2h-1),
\qquad
Z_h=\sum o(a)o(b)\big|_{\mathcal M_N}.
\tag{5}
\]

Their weights are \(2h-\ell-1\), and

\[
W_{h,2h-1}=(-1)^h r_h\mathbf1.
\tag{6}
\]

The sign in (6) comes from the invariant form convention. No seed-primary decomposition or multiplicativity of the selected linear map \(\mu_{r_0}\) is assumed.

## Integral skew-product coefficient

Fix \(1\le h\le N\). For \(a\in Q_h\), define maps out of the charged top by

\[
q_j(a)x=a_{h-1-j}x,\qquad j\ge0.
\tag{7}
\]

The same expression vanishes for \(j<0\). Quasiprimary covariance gives

\[
L_1^{[u]}q_j(a)=\binom{h+j-1}{u}q_{j-u}(a),
\qquad
q_j(a)^\dagger=(-1)^h a_{h-1+j}.
\tag{8}
\]

The first identity is an identity on the top; the positive Möbius modes kill that top.

For \(b_N(a)=T^{[N-h]}a\), the actual skew product from the first charged contraction is

\[
\boxed{
S_a x=x_{-1}b_N(a)
=q_N(a)x+\sum_{j=0}^{h-1}c_jT^{[N-j]}q_j(a)x,
\qquad
c_j=(-1)^{h-j}\binom{N-1-j}{h-1-j}.
}
\tag{9}
\]

To derive (9), insert \(b_N(a)\) into the finite skew-symmetry sum \(\sum_{u=0}^N(-1)^uT^{[u]}(b_N(a))_{u-1}\). The term \(u=0\) is \(q_N\). The derivative-mode coefficient vanishes for \(1\le u\le N-h\). Substituting \(j=N-u\) in the remaining terms gives exactly \(c_j\). In particular, every coefficient in (9) is an integer.

Define formal contracted Gram operators

\[
G_j=\sum q_j(a)^\dagger q_j(b).
\tag{10}
\]

On the charged top,

\[
\boxed{
G_0=(-1)^hZ_h,\qquad
G_j=(-1)^h\sum_{\ell=0}^{2h-1}
\binom{h-1+j}{\ell}o(W_{h,\ell})\quad(j\ge1).
}
\tag{11}
\]

For \(j>0\), move \(a_{h-1+j}\) to the right. It kills the lowest space there, and its commutator gives (11). All its state returns are retained. Equation (6) contributes \(t_h(N)r_hI\) to \(G_N\), and contributes zero to \(G_j\) for \(1\le j<h\).

## Divided Möbius Gram identity

For \(0\le j,k\le N\), the exact bilinear contraction is

\[
\boxed{
\begin{aligned}
&\sum
\bigl(T^{[N-j]}q_j(a)\bigr)^\dagger
\bigl(T^{[N-k]}q_k(b)\bigr)\\
&\quad=
\sum_{\ell=\max(0,j+k-N)}^{\min(j,k)}
\binom{h+j-1}{j-\ell}
\binom{h+k-1}{k-\ell}
\binom{3N+\ell-1}{N-j-k+\ell}G_\ell.
\end{aligned}
}
\tag{12}
\]

Here \(q_N\) is allowed in either argument. There are no coefficient denominators in (12).

For a direct proof, use the divided \(\mathfrak{sl}_2\) identity

\[
L_1^{[u]}T^{[v]}
=\sum_i T^{[v-i]}
\binom{2L_0+u+v-i-1}{i}
L_1^{[u-i]}.
\tag{13}
\]

Set \(u=N-j\), \(v=N-k\). After applying (8), the remaining field is \(q_\ell\), with \(\ell=j+k-N+i\), and the middle binomial is \(\binom{3N+\ell-1}{N-j-k+\ell}\). Commuting the outer mode \(a_{h-1+j}\) through \(T^{[j-\ell]}\) supplies \(\binom{h+j-1}{j-\ell}\). Every other commutator term has a remaining outer translation of a state below weight \(N\), and therefore vanishes in the charged module. The last factor in (12) is the coefficient from (8). The permissible range of \(i\) gives the stated range of \(\ell\).

Extend the convention \(\binom ab=0\) when \(b<0\) or \(b>a\), for nonnegative upper argument. For \(0\le\ell<h\), put

\[
\begin{aligned}
w_{h,\ell}(N)
={}&2c_\ell\binom{h+N-1}{N-\ell}\\
&+\sum_{j,k=\ell}^{h-1}
c_jc_k
\binom{h+j-1}{j-\ell}
\binom{h+k-1}{k-\ell}
\binom{3N+\ell-1}{N-j-k+\ell}.
\end{aligned}
\tag{14}
\]

These are integers. Applying (12) to (9), with symmetry of the reflected tensor for the two cross terms, proves

\[
\boxed{\sum S_a^\dagger S_b
=G_N+\sum_{\ell=0}^{h-1}w_{h,\ell}(N)G_\ell.}
\tag{15}
\]

The actual row coevaluation at weight \(N\) is obtained from (4) by translating both factors and dividing by \(t_h(N)\). Thus this is the only additional row Gram factor in the first contraction.

## Complete charged formula

For \(0\le\ell\le2h-2\), define the integer

\[
A_{h,\ell}(N)=
\binom{h+N-1}{\ell}
+\sum_{j=1}^{h-1}w_{h,j}(N)\binom{h+j-1}{\ell}.
\tag{16}
\]

Equations (6), (11), and (15) give the complete first-row action

\[
\boxed{
\mathsf K_h
=r_hI+\frac{(-1)^h}{t_h(N)}
\left(
w_{h,0}(N)Z_h+
\sum_{\ell=0}^{2h-2}A_{h,\ell}(N)o(W_{h,\ell})
\right).
}
\tag{17}
\]

This holds for all \(h\le N\). The states in the sum have positive weight; their actual zero-mode action has not been replaced by a scalar.

The second contraction uses rows at weight \(2N\), with \(1\le h\le2N\). Its derivative zero mode is

\[
o(T^{[2N-h]}a)
=(-1)^{2N-h}\binom{2N-1}{h-1}o(a).
\tag{18}
\]

The adjoint of \(o(a)\) is \((-1)^ho(a)\). Symmetry of (4) therefore gives the entire second-row action

\[
\boxed{
\mathsf D_h=
\frac{(-1)^h\binom{2N-1}{h-1}^2}{t_h(2N)}Z_h.
}
\tag{19}
\]

There is no extra assumption of a symmetric zero-mode product: symmetry of the contracted tensor permits reversing its two summation factors.

Combining the actual orthogonal coevaluations (3) at the two base weights proves the exact selected formula

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}_{\mathcal M_N}
\left[
J\left(
\sum_{h=1}^{N}\mathsf K_h
-\sum_{h=1}^{2N}\mathsf D_h
\right)
\right].
}
\tag{20}
\]

Every quasiprimary row occurs. In particular the right side has no unnamed complementary coevaluation. Its terms still require the actual form and multiplication data of those rows.

Since the reflection commutes with translation, (3) also gives

\[
\sum_{h=1}^{N}r_h=\operatorname{Tr}_{B_N}r\in\mathbb Z.
\tag{21}
\]

Thus the pure vacuum OPE return in the **first** contraction contributes precisely

\[
D\,\operatorname{Tr}_{B_N}r\in\mathbb Z
\tag{22}
\]

to \(E_0/m\). All other terms in (20), including the entire second contraction, remain. Some positive-weight returns can themselves have scalar action, so (22) is not an evaluation of all scalar terms of the selected operator.

One can next apply the existing actual linear map \(\mu_{r_0}\), followed by the permutation higher-Zhu representation, to each term of (17) and (19). Equation (20) already computes the same selected trace and does not require \(\mu_{r_0}\) to preserve multiplication.

## Independent coefficient certificate

The [exact script](charged-mobius-row-contraction.py) compares (14) with a different rational calculation. Decompose each \(q_j\) into quasiprimary vectors \(v_\ell\) of weights \(N+\ell\):

\[
q_j=\sum_{\ell=0}^{j}d_{j,\ell}T^{[j-\ell]}v_\ell,
\qquad
d_{j,\ell}=
\frac{(h+\ell)_{j-\ell}}{(2N+2\ell)_{j-\ell}},
\tag{23}
\]

where \((x)_a\) is the rising factorial. Formula (23) follows by applying (8) and the Möbius norm formula successively. With \(H_\ell=\sum v_\ell(a)^\dagger v_\ell(b)\), orthogonality gives the triangular recursion

\[
H_\ell=G_\ell-
\sum_{i<\ell}d_{\ell,i}^2
\binom{2N+\ell+i-1}{\ell-i}H_i.
\tag{24}
\]

Set

\[
e_\ell=\sum_{j=\ell}^{h-1}
c_jd_{j,\ell}\binom{N-\ell}{N-j}.
\tag{25}
\]

In this basis the correction to \(G_N\) in (15) is independently

\[
\sum_{\ell=0}^{h-1}
\left[
2e_\ell\binom{h+N-1}{N-\ell}
+e_\ell^2\binom{3N+\ell-1}{N-\ell}
\right]H_\ell.
\tag{26}
\]

The script expands (26) using (24) and compares its exact rational coefficients with the integers (14), for \(1\le h\le6\), \(h\le N\le h+6\). All 42 comparisons pass. It also recovers the two already derived row coefficients:

\[
\begin{aligned}
h=1:\quad&w_{1,0}=\binom{3N-1}{N}-2,\\
h=2:\quad&w_{2,1}=\binom{3N}{N-1}-N(N+1),\\
&w_{2,0}=\binom{3N-1}{N}(N-2)^2
-\frac2N\binom{3N}{N-1}+2(N^2-1).
\end{aligned}
\tag{27}
\]

The calculation tests the new coefficient formula, not families of eligible VOAs. Equations (9)–(20) give the all-weight derivation. No unchanged certificate was rerun.

## Arithmetic boundary

The reduction replaces the coordinate-factorial expressions in the earlier full operator by the integers (14), (16), and the explicit derivative Gram factors \(t_h(N)\), \(t_h(2N)\). It does not remove the denominators of \(\Gamma_h\). Even an integral full base form need not give integral orthogonal projectors to \(Q_h\) or its descendant rows. Any arithmetic estimate must retain these actual projection and pairing conductors.

The next finite target is therefore the selected trace of the positive-weight returns in (17), together with the quadratic terms in (17) and (19), summed with their actual coevaluations. The [current](charged-current-trace.md) and [weight-two primary](charged-primary-two-trace.md) estimates remain useful partial evaluations of this expression. A termwise integrality claim for the entire sum, or a cancellation of the stress quarter-residue, has not been proved. The full Lin–Pei proposition remains unresolved.
