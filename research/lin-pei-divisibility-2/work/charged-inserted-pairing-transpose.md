# Charged inserted pairing transpose

Author derivation, 2026-10-27, batch 45, continuing from `3e3b2d6`. The [entry](../ENTRY.md) was reread in full, together with the current Next step. This note constrains the actual ground kernels of [the ground-return reduction](charged-inserted-ground-kernel.md). All matrix transposes use the original reflected pairing. No orthogonal basis or perfect integral Gram matrix is introduced.

The second-factor kernels are entrywise Möbius invariant and self-adjoint for that pairing. The first-factor polynomial has at most two undetermined self-adjoint matrices after its low-weight trace constraints are imposed. In the complete ground Ward extraction, its invariant part cancels exactly, leaving an integral Möbius coefficient that starts at \(w^\ell\). The remaining dyadic contraction is a specified diagonal moment; transpose symmetry alone does not remove it.

## Original pairing and kernel

Keep \(h=nm\), \(H=(M_1)_h\), and the original primary bases

\[
u_i\in H,\qquad v^k\in(M_{-1})_h,
\qquad B(u_i,v^k)=\delta_{ik}.
\tag{1}
\]

The actual reflection defines the nondegenerate symmetric form

\[
G_R(u,v)=B(u,Rv),\qquad
G=(G_R(u_i,u_j))_{ij},\qquad
w^k=Rv^k.
\tag{2}
\]

Thus \(w^k\) is precisely the \(G_R\)-dual basis of \(u_i\). For an endomorphism matrix use

\[
X^\dagger=G^{-1}X^{\mathsf t}G.
\tag{3}
\]

Let \(f_R(a)=\operatorname{Tr}_{F_R}o_R(a)\), where \(F_R\) is the actual one-dimensional ground of \(A(R)\). Let \(f_j(a)=\operatorname{Tr}_{E_j}o_{\gamma^{-j}}(a)\), with the actual electric ground \(E_j\) from the preceding note. The matrix entries can be written without altering their duals as

\[
\begin{aligned}
(A_{j,s})_{ki}
&=(-1)^h f_j\bigl((u_i)_{2h-s-1}Rw^k\bigr),\\
(B_{Q,s})_{ki}
&=(-1)^h f_R\bigl((u_i)_{2h-s-1}w^k\bigr),\\
(B_{J,s})_{ki}
&=(-1)^h f_R\bigl((Ru_i)_{2h-s-1}w^k\bigr).
\end{aligned}
\tag{4}
\]

Every series below includes all \(s\geq0\), including regular OPE products. Define

\[
\iota(z)=-\frac z{1+z},\qquad
w=\frac{z^2}{1+z}.
\tag{5}
\]

Then \(\iota^2(z)=z\), \(w(\iota(z))=w(z)\), and \(\iota(z)=w-z\).

## Contragredient and skew relation

For a twisted module, the contragredient vertex operator is defined by

\[
\langle Y_{M'}(a,z)f,v\rangle
=\langle f,Y_M(e^{zL_1}(-z^{-2})^{L_0}a,z^{-1})v\rangle.
\tag{6}
\]

It is twisted by the inverse automorphism; see [Dong–Li–Mason, *Twisted representations of vertex operator algebras*, (3.18) and Lemma 3.7](https://arxiv.org/html/q-alg/9509005v1#S3). On a finite ground space, (6) gives the trace relation with \(\Theta=e^{L_1}(-1)^{L_0}\). The actual unique \(R\)-twisted module is self-contragredient, while the contragredient of \(A(\gamma^{-j})\) is \(A(\gamma^j)\). Reflection also transports these two magnetic columns. Consequently

\[
f_R(a)=f_R(\Theta a)=f_R(Ra),
\qquad
f_{m-j}(a)=f_j(\Theta a)=f_j(Ra).
\tag{7}
\]

The identities concern traces on the actual complex grounds. They impose no integral normalization on their contragredient forms.

For two weight-\(h\) primary states \(u,v\), put \(a_s=u_{2h-s-1}v\). The primary commutator gives

\[
L_1a_s=(s-1)a_{s-1}.
\tag{8}
\]

Thus, for \(s\geq1\),

\[
f(\Theta a_s)
=(-1)^s\sum_{r=0}^{s-1}\binom{s-1}{r}f(a_{s-r}).
\tag{9}
\]

The generating-series operation in (9) is exactly substitution \(z\mapsto\iota(z)\); the weight-zero coefficient is unchanged. This proves the entrywise identities

\[
\boxed{
B_P(\iota(z))=B_P(z)\quad(P=Q,J),
\qquad
A_{m-j}(z)=A_j(\iota(z)).}
\tag{10}
\]

Skew symmetry supplies the pairing transpose. If \(a\) has weight \(s\), then \(f(e^{zT}a)=(1+z)^{-s}f(a)\), because \(o(Ta)=-s\,o(a)\). Applying this to \(Y(u,z)v=e^{zT}Y(v,-z)u\), and using the reflection identities in (7), gives

\[
B_P(z)^\dagger=B_P(\iota(z)),
\qquad
A_j(z)^\dagger=A_{m-j}(\iota(z)).
\tag{11}
\]

Combining (10)–(11),

\[
\boxed{
A_j(z)^\dagger=A_j(z),\qquad
B_Q(z)^\dagger=B_Q(z),\qquad
B_J(z)^\dagger=B_J(z).}
\tag{12}
\]

These are self-adjointness statements for \(G_R\), not ordinary matrix symmetry in an arbitrarily chosen basis.

## Finite first-factor constraint

Retain

\[
A_j(z)=(1+z)^{\beta_j}Q_j(z),\qquad
\beta_j=1-\ell-\frac jm+\nu_{m-j},
\qquad
d_j=2\ell+\chi_j-1\leq4,
\tag{13}
\]

where \(\deg Q_j\leq d_j\), \(Q_j(0)=d_\ell I_H\), and \(d_\ell=\dim V_\ell\). Write \(Q_j(z)=\sum_rQ_{j,r}z^r\). Since \(\beta_j+\beta_{m-j}=-d_j\), (10) becomes the finite polynomial relation

\[
\boxed{
Q_{m-j}(z)=(1+z)^{d_j}Q_j(\iota(z)),
\qquad
Q_{m-j,r}
=\sum_{a=0}^r(-1)^a\binom{d_j-a}{r-a}Q_{j,a}.}
\tag{14}
\]

All coefficients in this change are integers. Every \(Q_{j,r}\) is \(G_R\)-self-adjoint by (12).

The low-weight traces impose more than (14). Reflection is the identity on \(U_1=(V_1)_{\mathrm{diag}}\). Equations (7)–(9), or the weight-one zero-mode adjoint, therefore give

\[
\boxed{A_{j,1}=0,\qquad Q_{j,1}=-\beta_jd_\ell I_H.}
\tag{15}
\]

If \(V_1=0\), the spaces \(U_2,U_3\) are also diagonal seed spaces, because two positive-weight tensor factors have total weight at least four. Reflection fixes them pointwise. Hence \(A_{m-j,s}=A_{j,s}\) for \(s\leq3\). Comparing with (10) gives

\[
\boxed{A_{j,3}=-A_{j,2}\qquad(V_1=0).}
\tag{16}
\]

Equivalently, in the case \(\ell=2\),

\[
\boxed{
Q_{j,3}
=d_2\left(\beta_j\binom{\beta_j+1}{2}
-\binom{\beta_j+1}{3}\right)I_H
-(\beta_j+1)Q_{j,2}.}
\tag{17}
\]

The displayed scalar equals \(\beta_j(\beta_j+1)(2\beta_j+1)/6\), but its binomial expression keeps its integrality at two and three visible. Thus, apart from the prescribed scalars, there is at most one unknown matrix \(Q_{j,2}\) when \(\ell=1\), and at most two, \(Q_{j,2},Q_{j,4}\), when \(\ell=2\). A coefficient above \(d_j\) is zero. The opposite column is then obtained by (14). All these remaining matrices are self-adjoint for the original pairing.

## Integral Möbius coefficient

For any coefficient ring, the triangular leading terms of \(w^r\) and \(zw^r\) give the unique formal decomposition

\[
F(z)=a(w)+z\,b(w).
\tag{18}
\]

It uses no division: the leading terms are respectively \(z^{2r}\) and \(z^{2r+1}\), each with coefficient one. For matrices, perform the same operation entrywise. In characteristic zero, (10) therefore implies

\[
B_P(z)=\mathcal B_P(w),
\qquad
A_j(z)=a_j(w)+z\,b_j(w).
\tag{19}
\]

Every coefficient of \(a_j,b_j,\mathcal B_P\) is \(G_R\)-self-adjoint. Moreover

\[
\boxed{
b_{m-j}(w)=-b_j(w),\qquad
a_{m-j}(w)=a_j(w)+w\,b_j(w),
\qquad
b_j(w)\in w^\ell\operatorname{End}(H)[[w]].}
\tag{20}
\]

For the support assertion, \(b_{j,0}=A_{j,1}=0\). The next coefficient is \(b_{j,1}=A_{j,2}+A_{j,3}\), which is zero when \(\ell=2\) by (16). The charged second-factor gap also gives

\[
\mathcal B_Q(w)\in w^{\lceil h/2\rceil}\operatorname{End}(H)[[w]].
\tag{21}
\]

There is an explicit finite formula for every coefficient of the first-factor part:

\[
\boxed{
b_{j,k}:=[w^k]b_j(w)
=\sum_{r=0}^{d_j}
\binom{\beta_j+k}{2k+1-r}Q_{j,r},}
\tag{22}
\]

where a binomial coefficient with negative lower index is zero. Indeed the coefficient of \(b\) in (18) is

\[
[w^k]b(w)=[z^{2k+1}](1+z)^kF(z).
\tag{23}
\]

This follows either from the triangular decomposition or from the residue change used below. Substituting \(F(z)=z^r(1+z)^{\beta_j}\) proves (22). Since \(\beta_j\) is integral at two and three, its binomial coefficients are integral there. Thus (22), (15), and (17) introduce no additional scalar conductor beyond that of the stated original first-ground matrices.

## Ground Ward extraction

The original tensor coevaluation gives

\[
\mathcal H_{Q,j}(z)
=\operatorname{Tr}_H(A_j(z)B_Q(z)).
\tag{24}
\]

Its ground Ward value is the original extraction

\[
L_{Q,j}(0)
=[z^{4h-1}](1+z)^{2h-1}\mathcal H_{Q,j}(z).
\tag{25}
\]

Using (19), the complete reduction is

\[
\boxed{
L_{Q,j}(0)
=[w^{2h-1}]\operatorname{Tr}_H
\bigl(b_j(w)\mathcal B_Q(w)\bigr).}
\tag{26}
\]

**Proof.** The residue form of (25) is

\[
\operatorname{Res}_z
w^{-2h}\operatorname{Tr}_H(A_j(z)\mathcal B_Q(w))
\frac{dz}{1+z}.
\tag{27}
\]

Under \(\iota\), the differential \(dz/(1+z)\) changes sign. The invariant part \(a_j(w)\) therefore has zero residue. For the remaining part,

\[
A_j(z)-A_j(\iota(z))=(2z-w)b_j(w),
\qquad
(2z-w)\frac{dz}{1+z}=dw.
\tag{28}
\]

Taking half the difference in (27) gives half the \(z\)-residue of \(w^{-2h}\operatorname{Tr}(b_j\mathcal B_Q)dw\). Since \(w\) has order two at \(z=0\), this residue is twice the corresponding \(w\)-residue. The two factors cancel exactly, proving (26). The integral construction (18), or (23), shows that no half is spent on the coefficients. \(\square\)

Equations (20)–(22) give the finite contraction

\[
\boxed{
L_{Q,j}(0)
=\sum_{k=\ell}^{\,2h-1-\lceil h/2\rceil}
\sum_{r=0}^{d_j}
\binom{\beta_j+k}{2k+1-r}
\operatorname{Tr}_H\left(
Q_{j,r}\,\mathcal B_{Q,\,2h-1-k}\right).}
\tag{29}
\]

Here \(\mathcal B_{Q,a}=[w^a]\mathcal B_Q(w)\), and (15), (17) leave at most the two unknown first-factor matrices specified above. The second-factor coefficients required in (29) have index at most \(2h-1-\ell\). Their construction needs only the original ordinary coefficients of \(B_Q(z)\) through degree \(4h-2-2\ell\).

The paired column satisfies \(L_{Q,m-j}(0)=-L_{Q,j}(0)\). In the original Fourier transport its multiplier becomes \(\zeta_m^j-\zeta_m^{-j}\), which is a unit at two and three because \(m>3\) is prime. Thus the opposite-column sign does not itself supply a factor of either prime. The value in (26) is still the transformed ground coefficient from the preceding note, not the original constant \(b_{N-1}\). The complete original-component moment remains necessary to address that constant.

## Dyadic diagonal residual

The transpose constraint has a precise effect on the actual contraction. Put

\[
\mathcal C_j(w)=G\,b_j(w),\qquad
\mathcal D_Q(w)=G\,\mathcal B_Q(w).
\tag{30}
\]

By (12), both are symmetric covariant matrices. Their entries have a direct source meaning: replacing the \(G_R\)-dual second input in (4) by an original vector removes that one inverse Gram matrix. The exact contraction is

\[
\operatorname{Tr}(b_j\mathcal B_Q)
=\operatorname{Tr}(G^{-1}\mathcal C_jG^{-1}\mathcal D_Q).
\tag{31}
\]

For any symmetric matrices \(D,S,T\) over a characteristic-zero coefficient field, the four-index trace expansion has the exact form

\[
\boxed{
\operatorname{Tr}(DSDT)
=\sum_{a,b}D_{ab}^{\,2}S_{aa}T_{bb}
+2\mathscr O(D,S,T).}
\tag{32}
\]

Here \(\mathscr O\) is the sum of one term from each two-element orbit of
\((i,j,k,l)\mapsto(l,k,j,i)\) in the expansion
\(\sum D_{ij}S_{jk}D_{kl}T_{li}\).
The fixed terms have \(i=l,j=k\), and give exactly the displayed diagonal sum. Thus \(\mathscr O\) is an integral polynomial in these same entries, not a new divided trace.

For example, retain an original one-top clearing scalar \(c_H\) with \(D_H=c_HG^{-1}\) integral. If specified scalars \(c_A,c_B\) clear the finitely many actual covariant ground coefficients needed in (29), put \(S_j=c_A\mathcal C_j\), \(T_Q=c_B\mathcal D_Q\). Then (26), (31), and (32) give

\[
\boxed{
c_H^2c_Ac_B L_{Q,j}(0)
\equiv
[w^{2h-1}]\sum_{a,b}(D_H)_{ab}^{\,2}
(S_j)_{aa}(w)(T_Q)_{bb}(w)
\pmod{2}.}
\tag{33}
\]

This displays the two original top-dual factors. It is not a replacement of a sharper previously supplied joint conductor by \(c_H^2\). The exact identity (32) may instead be multiplied by that original joint scalar whenever it clears the displayed individual source terms. A bound for the total trace alone does not imply such termwise clearing.

Consequently transpose symmetry removes the paired off-diagonal terms modulo two, while the actual diagonal moment on the right of (33) survives. No diagonal basis for \(G\) has been chosen, and its squared inverse entries remain present. Vanishing of that specified moment at the original clearing would prove parity for this ground contraction; self-adjointness does not make it vanish automatically.

Only finite second-factor coefficients occur in (29) and (33). No uniform integral order for every regular coefficient of \(B_Q\) or \(B_J\) is assumed. In particular a nonzero constant in a half-power branch of the complete ordinary kernel need not survive (26): \(b_j\) has zero constant and, when \(V_1=0\), also zero linear coefficient. These source constraints do not establish full cancellation of the surviving finite diagonal moment or divisibility of the original \(b_{N-1}\).
