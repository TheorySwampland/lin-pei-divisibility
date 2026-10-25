# Charged current trace

Research date: 2026-10-25. The entry and current next step were read in full. This note evaluates the complete contribution of the single-current derivative row to the specific charged higher-Zhu class. An actual trace-parity identity removes its apparent extra dyadic denominator after multiplication by $n$, with only the current pairing conductor retained. The complementary charged operator is not discarded.

## Selected class and current row

Retain the actual construction in [charged sewing reduction](charged-sewing-reduction.md) and [charged higher-Zhu operator](charged-higher-zhu-operator.md):

\[
U=(V^{\otimes m})^{C_m},\qquad B=U\otimes U,
\qquad N=2nm,
\]

where $V$ is eligible of charge $24n$ and $m>\max(2n,3)$ is prime. The charged lowest space is

\[
\mathcal M_N=V_n\otimes V_n,
\]

with reflection interchange $J$. The specific class is

\[
\Omega_{m,n}=\Phi_{m,n}\mu_{r_0}(K_N-C_{2N}),
\qquad
E_0=m\operatorname{Tr}_{V_n}\Omega_{m,n}.
\tag{1}
\]

All operators below are the actual zero-mode actions, and all Gram tensors use the invariant bilinear form normalized by $(\mathbf1,\mathbf1)=1$.

Put $\mathfrak g=V_1$, $d=\dim\mathfrak g$, and let

\[
\kappa(a,b)\mathbf1=a_1b.
\tag{2}
\]

This nondegenerate current form equals $-(a,b)$ with the stated invariant-form normalization. For a basis $a_\alpha$ and its actual $\kappa$-dual $a^\alpha$, define the quadratic current operator on the seed by

\[
\mathsf C=\sum_\alpha (a_\alpha)_0(a^\alpha)_0.
\tag{3}
\]

No positive form or integral inverse current Gram is assumed.

The current algebra of $U$ is the diagonal copy of $\mathfrak g$, with form $m\kappa$. The physical reflection $r_0$ fixes it pointwise. On the twisted lowest space identified with $V_n$, its zero mode is the seed current zero mode: the actual BDM formula is $m\Delta_m(1)a=a$ for a current $a$. Thus the two copies of $B_1$ act on $\mathcal M_N$ as

\[
a_0\otimes1,\qquad1\otimes a_0,
\]

and their combined current operator is

\[
\mathsf C_B=\frac1m(\mathsf C\otimes1+1\otimes\mathsf C).
\tag{4}
\]

For any $r\ge1$, the derivative row

\[
\mathcal J_r=\{b_r(a)=a_{-r}\mathbf1:a\in B_1\}
\subseteq B_r
\tag{5}
\]

contains one derivative of every current and does not comprise the full affine current sector. All orthogonal complementary contributions remain retained. The row is nondegenerate, with

\[
(b_r(a),b_r(b))=-r\kappa_B(a,b).
\tag{6}
\]

Hence the actual coevaluation at $B_r$ splits along $\mathcal J_r$ and its orthogonal complement. We perform this split at both $r=N$ and $r=2N$.

## Evaluation of the first row

Every current positive mode kills the charged lowest space. For $x\in\mathcal M_N$, the actual current commutator gives

\[
Y(x,z)a_{-N}\mathbf1
=a_{-N}e^{zL_{-1}}x
-z^{-N}e^{zL_{-1}}a_0x.
\]

Taking the coefficient of $z^0$ gives the skew-product operator used in $K_N$:

\[
S_{b_N(a)}x=x_{-1}b_N(a)
=a_{-N}x-\frac{L_{-1}^N}{N!}a_0x.
\tag{7}
\]

Let

\[
q_N=\binom{3N-1}{N}.
\tag{8}
\]

The adjoints are $a_r^\dagger=-a_{-r}$ and $L_{-1}^\dagger=L_1$. The charged top has conformal weight $N$, so

\[
\frac{L_1^NL_{-1}^N}{(N!)^2}=q_N
\quad\text{on }\mathcal M_N.
\tag{9}
\]

The remaining products needed in (7) are

\[
\begin{aligned}
a_Nb_{-N}&=[a,b]_0+N\kappa_B(a,b),\\
\frac{a_NL_{-1}^N}{N!}&=a_0,\\
\frac{L_1^Nb_{-N}}{N!}&=b_0,
\end{aligned}
\]

on the top, with the rightmost current in the second formula allowed to act within that top. Therefore

\[
S_{b_N(a)}^\dagger S_{b_N(b)}
=-[a,b]_0-N\kappa_B(a,b)+(2-q_N)a_0b_0.
\tag{10}
\]

Contracting against the inverse Gram in (6) kills the antisymmetric commutator. Since $\dim B_1=2d$, the contribution of $\mathcal J_N$ to the actual $K_N$ action is

\[
\boxed{\quad
(K_N)_{\rm cur}=2d\,I+\frac{q_N-2}{N}\mathsf C_B.
\quad}
\tag{11}
\]

The factorials in (7) have been used in an exact characteristic-zero identity. Equation (11) does not declare the individual divided states integral.

## Evaluation of the second row

For a current derivative,

\[
o(b_r(a))=(-1)^{r-1}a_0.
\tag{12}
\]

At $r=2N$, this is $-a_0$, whereas its adjoint is $a_0$. The reflection fixes the row, and the top-space Zhu product equals the composition of these zero modes. Contracting against the Gram $-2N\kappa_B$ gives

\[
\boxed{\quad
(C_{2N})_{\rm cur}=\frac1{2N}\mathsf C_B.
\quad}
\tag{13}
\]

Each summand in (4) lies in one tensor factor, so applying the actual linear map $\mu_{r_0}$ gives the following specific contribution to (1):

\[
\boxed{\quad
\Omega_{\rm cur}
=2d\,I+\frac{2q_N-5}{Nm}\mathsf C\big|_{V_n}.
\quad}
\tag{14}
\]

No multiplicativity of $\mu_{r_0}$ on arbitrary tensor elements is used. The remainder is exactly the image of the two orthogonal-complement coevaluations:

\[
\Omega_{m,n}=\Omega_{\rm cur}+\Omega_{\rm cur}^{\perp}.
\tag{15}
\]

The current rows are orthogonal to the total stress lines used in [charged stress residue](charged-stress-residue.md), since

\[
(L_{-r}\mathbf1,a_{-r}\mathbf1)
=(\mathbf1,L_ra_{-r}\mathbf1)
=r(\mathbf1,a_0\mathbf1)=0.
\tag{16}
\]

Consequently the two decompositions can also be taken simultaneously.

## Exact current trace

Write $d_s=\dim V_s$, $D=d_n$, and define the integer

\[
A_n=\operatorname{CT}_q(E_2P(j))
=D-24\sum_{r=1}^{n}\sigma_1(r)d_{n-r}.
\tag{17}
\]

The actual current two-point identity, in the normalization of [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318#S3), is

\[
\operatorname{Tr}_V a_0b_0q^{L_0-n}
=F_{a[-1]b}+\frac{\kappa(a,b)}{12}E_2P(j).
\tag{18}
\]

The first term is a weakly holomorphic modular form of weight two for the full modular group. It has zero Fourier constant: it is $(Dj)R(j)$ for a polynomial $R$, hence a derivative of a polynomial. Taking the critical coefficient of (18), then contracting with the actual current dual, proves

\[
\boxed{\quad
\operatorname{Tr}_{V_n}\mathsf C=\frac{d}{12}A_n.
\quad}
\tag{19}
\]

Thus the selected contribution has been evaluated, rather than replaced by an unspecified matrix trace:

\[
\boxed{\quad
\operatorname{Tr}_{V_n}\Omega_{\rm cur}
=2dD+\frac{(2q_N-5)d}{12Nm}A_n.
\quad}
\tag{20}
\]

This identity remains meaningful when $\mathfrak g=0$, in which case the entire contribution is zero. It gives no evaluation of the complementary operator in (15).

## Arithmetic gain from actual current action

Supply a DVR $R$ of residue characteristic two or three, a current lattice $J\subseteq\mathfrak g$, and a finite free lattice $M\subseteq V_n$ preserved by every current zero mode from $J$. Let $\pi$ be a uniformizer, and retain the current coevaluation conductor

\[
\delta_{\rm cur}
=\min\{s\ge0:\pi^s\operatorname{coev}_{\kappa,J}
\in J\otimes_RJ\}.
\tag{21}
\]

This is an actual pairing condition. It does not assume a perfect form on $M$ or on the VOA.

Choose a basis of $J$, with zero-mode matrices $A_\alpha$ on $M$. Every $A_\alpha$ has trace zero over the fraction field because it is skew-adjoint for the nondegenerate invariant form on $V_n$. The matrix of $\pi^{\delta_{\rm cur}}\operatorname{coev}_{\kappa,J}$ is integral and symmetric. In residue characteristic two,

\[
\operatorname{Tr}(A_\alpha^2)
=(\operatorname{Tr}A_\alpha)^2
-2\sum_{i<j}
\left((A_\alpha)_{ii}(A_\alpha)_{jj}
-(A_\alpha)_{ij}(A_\alpha)_{ji}\right)
\in2R.
\tag{22}
\]

The off-diagonal terms of a symmetric contraction occur twice. Therefore the actual current action proves

\[
\boxed{\quad
\pi^{\delta_{\rm cur}}\operatorname{Tr}_{V_n}\mathsf C
\in2R\quad(p=2),\qquad
\pi^{\delta_{\rm cur}}\operatorname{Tr}_{V_n}\mathsf C
\in R\quad(p=3).
\quad}
\tag{23}
\]

This gain uses both the current adjoint and the integral action. A generic rational matrix realization supplies neither premise.

Since $N=2nm$,

\[
n\operatorname{Tr}_{V_n}\Omega_{\rm cur}
=2ndD+\frac{2q_N-5}{2m^2}
\operatorname{Tr}_{V_n}\mathsf C.
\tag{24}
\]

The prime $m$ is a unit at both arithmetic primes. Equation (23) consequently gives the uniform selected bound

\[
\boxed{\quad
\pi^{\delta_{\rm cur}}\,
 n\operatorname{Tr}_{V_n}\Omega_{\rm cur}\in R
\qquad(p=2,3).
\quad}
\tag{25}
\]

At two, the trace-parity factor cancels the displayed extra half in (24). This is an arithmetic improvement on the specific current contribution, not an assumption that its Gram inverse is integral. If a supplied uniform pairing conductor clears (21), the same conductor works in (25), independently of $m$ and $N$.

In any supplied base lattice containing the derivative states from $J\oplus J$, the derivative-row coevaluation in (6) has the elementary upper conductor bound $\delta_{\rm cur}+v_\pi(r)$; the diagonal current form contributes the unit factor $m$. Actual state contents can improve that bound. The complementary coevaluation is the full coevaluation minus this row, so no integral complementary projection follows from (25).

## Retained complementary input

Let $\delta_N$ denote the scalar stress contribution computed in [charged stress residue](charged-stress-residue.md). Orthogonality (16) yields the exact combined decomposition

\[
\Omega_{m,n}=\delta_NI+\Omega_{\rm cur}+\Omega_{\rm rem},
\tag{26}
\]

where $\Omega_{\rm rem}$ uses the orthogonal complement of both the current row and stress line at each of the two base weights. Therefore

\[
\frac{nE_0}{m}
=n\delta_ND+n\operatorname{Tr}\Omega_{\rm cur}
+n\operatorname{Tr}\Omega_{\rm rem}.
\tag{27}
\]

The middle term is controlled by (25). The stress term and the remaining actual coevaluation contributions are not identified with each other. In particular, an integral current pairing would make the current term integral but would not prove an integral total charged trace or eliminate the quarter-valued stress residue. The unresolved arithmetic input is now confined more precisely to the retained stress/complement combination, with its original base Gram conductors.
