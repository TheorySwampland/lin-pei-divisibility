# Charged unsplit return comparison

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. The complete charged contraction admits a finite comparison on the original base grades, before any quasiprimary projection. Restoring the original coevaluations removes any separate conductor charge for derivative Gram factors and quasiprimary projections; the original base discriminants still remain. Those pairing defects can be compared across the two grades by the actual divided-translation map.

The main new object is a finite matrix congruence certificate. It permits the two complete contractions to have poles individually, while matching those poles through an actual state map makes their difference integral. The denominator of a rational return along this map is not charged again to the resulting trace. An explicit Smith-coordinate criterion makes the certificate decidable from finite mode and Gram data. No universal existence of the certificate is proved, and no integral sewing or perfect vertex lattice is assumed.

## Original integral kernel

Use the [charged sewing notation](charged-sewing-reduction.md):

\[
B=U\otimes U,\qquad N=2nm,\qquad
P=\mathcal M_N,\qquad r=1\otimes r_0.
\tag{1}
\]

The selected operator on \(P\), before taking its trace with \(J\), is

\[
\mathcal O=K_N-C_{2N},\qquad
E_0/m=\operatorname{Tr}_P(J\mathcal O).
\tag{2}
\]

Here the symbols on the right denote their actual actions on \(P\). All products, including the full shifted return, are retained.

Let \(R\) be a characteristic-zero DVR with fraction field \(F\) and uniformizer \(\pi\). Fix finite free base lattices \(L_N\subset B_N\), \(L_{2N}\subset B_{2N}\), and the finitely many intervening module lattices needed in the following mode words. Assume their actual forms are integral, \(r\) preserves the base lattices, \(J\) preserves the top lattice \(P_R\), and the displayed base modes and divided coordinate operations preserve the chosen lattices. These are explicit finite lattice hypotheses. They do not assert perfectness of any form or a universal integral sewing model.

Write \(T^{[j]}=L_{-1}^j/j!\) and \(L_1^{[j]}=L_1^j/j!\). For \(b\in B_N\), the actual maps are

\[
\begin{aligned}
S_b&=\sum_{j=0}^{N}(-1)^jT^{[j]}b_{j-1},\\
S_b^\dagger
&=\sum_{j,u=0}^{N}(-1)^j
(L_1^{[u]}b)_{2N-u-j-1}L_1^{[j]}.
\end{aligned}
\tag{3}
\]

Thus the two bilinear kernels

\[
\begin{aligned}
\mathscr A_N(b,c)&=S_b^\dagger S_{rc}\big|_P,\\
\mathscr A_{2N}(d,e)&=o(\tau(re))o(d)\big|_P,
\qquad \tau=e^{L_1}(-1)^{L_0},
\end{aligned}
\tag{4}
\]

take the integral base tensor lattices into
\(\mathcal A=\operatorname{End}_R(P_R)\).
The exponential in \(\tau\) is the finite sum of the divided \(L_1\) operations on each state. Formula (3) is exactly the full adjoint word, so no inverse form on a higher charged module is being hidden in (4).

Choose bases of the two original lattices, with symmetric Gram matrices \(G_s\), and let \(A_s\) be the matrix of the corresponding kernel in (4). Its entries lie in \(\mathcal A\). Define the endomorphism-valued base return

\[
\boxed{R_s=G_s^{-1}A_s
\in\operatorname{End}_F(B_s)\otimes_F\mathcal A_F,
\qquad s=N,2N.}
\tag{5}
\]

Under a base change \(C\), the matrices transform as
\(G_s\mapsto C^tG_sC\), \(A_s\mapsto C^tA_sC\), and
\(R_s\mapsto C^{-1}R_sC\). Thus (5) is intrinsic. If \(\operatorname{ptr}_s\) denotes the sum of its base diagonal entries, then

\[
\boxed{
\mathcal O=\operatorname{ptr}_N R_N
-\operatorname{ptr}_{2N}R_{2N}.}
\tag{6}
\]

Indeed, \(\operatorname{ptr}(G^{-1}A)=\sum_{i,j}(G^{-1})_{ij}A_{ji}\), and symmetry of \(G^{-1}\) identifies this with the actual coevaluation contraction. This calculation does not require symmetry of the endomorphism-valued kernel.

If

\[
\gamma_s=\min\{c\geq0:\pi^cL_s^\#\subseteq L_s\},
\tag{7}
\]

then \(\pi^{\gamma_s}R_s\) is integral. In particular, the complete row sum has no extra conductor beyond the original inverse Gram matrix at that grade. The \(t_h(s)\) factors and quasiprimary projector conductors in the [row formula](charged-mobius-row-contraction.md) are absorbed into that original matrix in (5), rather than paid for separately. Prime factors which belong to the original discriminant may still occur in \(\gamma_s\); the assertion is not numerical cancellation of every such factor. The recombination is an operator identity, not only a cancellation after taking \(\operatorname{Tr}_P J\).

Equation (7) alone gives only the upper bound \(\max(\gamma_N,\gamma_{2N})\). The next comparison can remove common pole parts without multiplying by that bound.

## Actual map between the two grades

The divided translation is an integral state map

\[
D=T^{[N]}:L_N\longrightarrow L_{2N}.
\tag{8}
\]

It is injective over \(F\). On a positive-weight quasiprimary row,

\[
T^{[N]}T^{[N-h]}a
=\binom{2N-h}{N}T^{[2N-h]}a,
\qquad 1\leq h\leq N,
\tag{9}
\]

and every displayed coefficient is nonzero. This is used only to prove injectivity. Neither the row decomposition nor its projectors are used to define the lattice map (8).

For an arbitrary rational return

\[
H\in\operatorname{Hom}_F(B_{2N},B_N)\otimes_F\mathcal A_F,
\tag{10}
\]

the two compositions have identical partial trace:

\[
\boxed{\operatorname{ptr}_N(HD)
=\operatorname{ptr}_{2N}(DH).}
\tag{11}
\]

To verify (11), write \(D\) as a rectangular scalar matrix. Both sides are \(\sum_{i,j}H_{ij}D_{ji}\). The entries of \(H\) need not commute with one another. No division or integrality hypothesis is used in this cancellation.

**Finite return certificate.** Fix \(a\geq0\). If there is an \(H\) in (10) such that

\[
\boxed{
R_N-HD\in\pi^a\operatorname{End}_R(L_N)\otimes_R\mathcal A,
\qquad
R_{2N}-DH\in\pi^a\operatorname{End}_R(L_{2N})\otimes_R\mathcal A,
}
\tag{12}
\]

then

\[
\boxed{
\mathcal O\in\pi^a\mathcal A,
\qquad E_0/m\in\pi^aR.}
\tag{13}
\]

This follows by subtracting (11) from (6). The return \(H\) is allowed to be nonintegral. Its poles are removed between the two contractions by (11), so clearing its denominator is neither necessary nor desirable.

The same criterion may be applied after multiplying both returns by any specified arithmetic scalar, such as \(n\). It then certifies the corresponding arithmetic ideal for that scalar multiple of the full selected trace.

There is also a weaker scalar version. Replace every entry \(X\) of \(A_s\) by \(\operatorname{Tr}_{P_R}(JX)\), and take \(\mathcal A=R\) throughout (5), (10), and (12). It still proves \(E_0/m\in\pi^aR\). This version requires matrix congruences on the original base spaces, not integrality of the full operator on \(P\). Neither version merely asks for a congruence of the final trace.

## Exact Smith criterion

The existence of the certificate (12) has a finite test which does not involve computing that trace. Put

\[
r_N=\operatorname{rank}L_N,\qquad
r_{2N}=\operatorname{rank}L_{2N}.
\]

Choose Smith bases for the actual integral map (8), and absorb its unit factors into those bases. Then

\[
D=\begin{pmatrix}\Delta\\0\end{pmatrix},
\qquad
\Delta=\operatorname{diag}(\pi^{b_1},\ldots,\pi^{b_{r_N}}),
\qquad b_i\geq0.
\tag{14}
\]

Transform the endomorphisms (5) into these same bases, and write

\[
R_N=A,\qquad
R_{2N}=\begin{pmatrix}B_{11}&B_{12}\\B_{21}&B_{22}\end{pmatrix}.
\tag{15}
\]

**Proposition.** A return (10) satisfying (12) exists if and only if

\[
\boxed{
B_{21},B_{22}\in\pi^a\operatorname{Mat}(\mathcal A),
\qquad
\pi^{b_i}A_{ij}-\pi^{b_j}(B_{11})_{ij}
\in\pi^{a+\min(b_i,b_j)}\mathcal A
\quad\text{for every }i,j.
}
\tag{16}
\]

There is no condition on \(B_{12}\).

**Proof.** Write \(H=(H_1\ H_2)\). Then

\[
HD=H_1\Delta,\qquad
DH=\begin{pmatrix}\Delta H_1&\Delta H_2\\0&0\end{pmatrix}.
\tag{17}
\]

The bottom blocks in (12) give the first requirement of (16), and \(H_2=\Delta^{-1}B_{12}\) removes the upper-right block exactly. For each pair \(i,j\), the remaining two conditions are

\[
A_{ij}-\pi^{b_j}X\in\pi^a\mathcal A,
\qquad
(B_{11})_{ij}-\pi^{b_i}X\in\pi^a\mathcal A.
\tag{18}
\]

They have a common solution precisely when the difference in (16) belongs to
\(\pi^a(\pi^{b_i}\mathcal A+\pi^{b_j}\mathcal A)\).
Since \(\mathcal A\) is finite free over a DVR, this is the displayed ideal.
More explicitly, when \(b_i\geq b_j\), choose \(X=\pi^{-b_j}A_{ij}\); when \(b_i<b_j\), choose \(X=\pi^{-b_i}(B_{11})_{ij}\). The corresponding condition in (16) makes the other remainder integral to the required order. This constructs \(H\) entry by entry. \(\square\)

For \(i=j\), the matching condition is simply

\[
\boxed{A_{ii}-(B_{11})_{ii}\in\pi^a\mathcal A.}
\tag{19}
\]

It has **no cost from \(b_i\)**. An arbitrarily nonprimitive divided-translation image can therefore carry exact cancellation of a common pole. Paying the denominator of a rational inverse of (8) would destroy this information. The off-diagonal tests in (16) record the precise cost when the two elementary divisors differ.

The criterion is stronger than the desired trace statement. It requires all the bottom-block entries and all the paired matrix entries in (16), rather than only one sum of diagonal entries. It is correspondingly only sufficient for the arithmetic conclusion. A failure of (16) does not prove that the selected trace is nonintegral.

## Finite obstruction module

The test can also be written without choosing Smith bases. First take scalar coefficients and define

\[
\begin{aligned}
W_R&=\operatorname{End}_R(L_N)\oplus\operatorname{End}_R(L_{2N}),\\
\Psi_D:\operatorname{Hom}_R(L_{2N},L_N)&\longrightarrow W_R,
\qquad H\longmapsto(HD,DH),\\
Q_D&=\operatorname{coker}\Psi_D,\qquad
\overline Q_D=Q_D/\operatorname{tors}_R Q_D.
\end{aligned}
\tag{20}
\]

Let \(q\) denote the induced rational quotient map. The certificate exists exactly when

\[
\boxed{q(R_N,R_{2N})\in\pi^a\overline Q_D.}
\tag{21}
\]

Indeed, membership means that subtracting an integral pair leaves an element of \(\operatorname{im}(\Psi_D\otimes F)\), which is precisely (12). Tensoring this finite presentation with the free coefficient module \(\mathcal A\) gives the operator version.

With \(\gamma=\max(\gamma_N,\gamma_{2N})\), the numerator \(\pi^\gamma(R_N,R_{2N})\) is integral, and (21) is the finite divisibility test

\[
q\bigl(\pi^\gamma R_N,\pi^\gamma R_{2N}\bigr)
\in\pi^{\gamma+a}\overline Q_D\otimes_R\mathcal A.
\tag{22}
\]

Thus one finite Smith calculation on an actual map and one finite kernel calculation test the entire charged operator. No collection of rowwise denominator bounds is needed.

Other actual integral maps \(D_\nu:L_N\to L_{2N}\) can be added if their mode action is useful. Replace \(\Psi_D\) by

\[
(H_\nu)_\nu\longmapsto
\left(\sum_\nu H_\nu D_\nu,
\sum_\nu D_\nu H_\nu\right).
\tag{23}
\]

The same cancellation proof and finite quotient criterion apply. This permits genuine nonconformal modes to repair a failed divided-translation comparison. It does not assert that arbitrary matrix maps are integrally realized by those modes.

## Unsplit tensor factorization of the shifted return

There is a further direct recombination at the second contraction. Let \(\rho_+\) be the actual Zhu representation of \(U\) on the selected seed space, and for actual Gram-dual bases of \(U_a\) put

\[
\begin{aligned}
\mathcal C_a&=\sum_i\rho_+(\tau u^i)\rho_+(u_i),\\
\mathcal R_a&=\sum_i\rho_+(\tau u^i)\rho_+(r_0u_i).
\end{aligned}
\tag{24}
\]

Include the vacuum convention \(\mathcal C_0=\mathcal R_0=I\). The actual tensor-product coevaluation of
\(B_{2N}=\bigoplus_{a+b=2N}U_a\otimes U_b\) and the selected interchange trace give

\[
\boxed{
\operatorname{Tr}_P(JC_{2N})
=\sum_{a+b=2N}\operatorname{Tr}_{V_n}
(\mathcal C_a\mathcal R_b).}
\tag{25}
\]

To check the order, a basis tensor \(u_i\otimes v_j\) contributes
\(\tau u^i*u_i\) in the first factor and
\(\tau(r_0v^j)*v_j\) in the second. The actual selected multiplication map applies \(r_0\) to that second factor, giving \(\tau v^j*r_0v_j\), exactly (24). No multiplicativity of that linear selection map is used.

This factorization has no quasiprimary projection or derivative normalization. It retains every base tensor summand, including the vacuum factors. It can be combined with (12) or (21); by itself it supplies no relation between the two original grades or any integrality of the operators in (24).

## Arithmetic boundary

The new comparison retains the full first contraction, every nonvacuum return, and the full second contraction. Its positive mechanism is cancellation of a common rational return along an actual integral state map, with an exact finite criterion before the final trace. The criterion can succeed without either original contraction being integral and without a primitive translation image.

What remains is to prove (16), (21), or an enlarged version using actual nonconformal maps for the particular kernels (4), at the arithmetic strength required by the selected argument. No such universal verification is presently supplied. The known obstruction to a universal perfect vertex lattice is untouched: (12) asks for a relative cancellation, not elimination of either original discriminant. The full Lin–Pei proposition remains unresolved.
