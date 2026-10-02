# Odd-symbol refinement at charge 168

The [ten-block reduction](ten-block-charge168-reduction.md) leaves an odd-dimensional support of dimension 59 for the $(n,M,N)=(7,1,10)$ presentation. The [even-boundary certificate](ten-block-charge168-certificate.md) already removes every fixed-coordinate correction whose support has dimension at least sixty. This note proves that the degree-58 even symbol also vanishes. The remaining odd residue is therefore only the degree-59 odd coefficient. Its vanishing is not established here.

The full exploration entry, fixed problem, actual residual coordinates, and Markdown skill were read for this continuation. Every statement concerns the actual $U_8$ and $U_{16}$ module functions; no orthogonal change of residual coordinates is assumed to lift to a VOA automorphism.

## Weight-29 form

Use the five-choice symmetrized numerator $A=A_T+A_W$ of the preceding reduction. Let $q_1,\ldots,q_9$ be the actual residual polar forms on its support, and write

\[
x_i=\gamma_1(q_i),\qquad y_i=\gamma_2(q_i),\qquad z_i=\gamma_4(q_i),\qquad
\Gamma_k=\gamma_k(q_1+\cdots+q_9).
\]

The local ranks are at most fourteen, and the sum has rank at most ten. Work first in the formal square-zero algebra with weights $(1,2,4)$ on $(x_i,y_i,z_i)$. Its local divided-power monomial $g_a(i)$ is specified by the three binary digits of $0\le a\le7$. For a sorted nine-tuple $\lambda$, let $O_\lambda$ be the sum of its distinct slot permutations, with coefficient one on each monomial.

The degree-58 even symbol of $A$ is the evaluation of the following weight-29 form:

\[
P_{29}=T_{29}+\Gamma_5\beta_{24},
\]

\[
\begin{aligned}
T_{29}&=O_{(2^6,5,6^2)}+O_{(1,2^5,6^3)},\\
\beta_{24}&=O_{(0,1^4,5^4)}.
\end{aligned}
\tag{1}
\]

Here superscripts inside orbit subscripts denote repeated entries. To derive (1), the transformed term has even symbol

\[
\prod_{i=1}^9(x_i+y_i)\bigl(e_2(z)+e_3(z)\bigr).
\]

Only $e_3(z)$ can contribute weight 29. Exactly one of the nine factors $x_i+y_i$ supplies $x_i$, while the other eight supply $y_i$. The distinguished $x$ position lies inside or outside the chosen three $z$ positions, producing the two orbits in $T_{29}$. Their sizes are $252$ and $504$.

The vacuum term has minimal weight $5+4\cdot5+4=29$. Thus every one of its eight active factors supplies its lowest even term, while the charge-eight factor supplies $\Gamma_5$. Its four $B$ positions have local exponent five, its other four active positions have exponent one, and the omitted position has exponent zero. This gives the single $630$-element orbit $\beta_{24}$.

## Certificate

The exact formal identity is

\[
\boxed{P_{29}=\Gamma_6R_{23}+\Gamma_8S_{21}+\Gamma_{16}U_{13},}
\tag{2}
\]

with

\[
R_{23}=O_{(2^4,3^5)},
\]

\[
\begin{aligned}
S_{21}={}&O_{(2^8,5)}+O_{(1,2^7,6)}
+O_{(1^3,3^6)}\\
&+O_{(1^4,3^4,5)}+O_{(1^5,3^3,7)},
\end{aligned}
\]

\[
U_{13}=O_{(1^7,3^2)}+O_{(1^8,5)}.
\]

The [eight-orbit certificate data](ten-block-charge168-odd-symbol.json) stores these sorted exponent tuples. The [independent replay](ten_block_charge168_odd_symbol_check.py) checks (2) on every one of the 454 weight-29 output orbits using the labeled-slot coefficient formula from the even-boundary certificate. For a fixed output exponent tuple $b$, a source tuple $a$ contributes exactly when $a_i$ is a binary submask of $b_i$ in every slot. Its complementary $\Gamma$ monomial is then unique. Counting these assignments with the prescribed source multiplicities proves each coefficient, without an orbit-size factor or a reused elimination matrix.

The discovery matrix had 454 rows, 668 columns, and rank 325, with multiplier weights 23, 21, and 13. The saved identity and direct replay are the proof evidence. Under the actual alternating-form evaluation, local rank fourteen validates the truncation and the rank-ten sum kills $\Gamma_6,\Gamma_8,\Gamma_{16}$. Hence

\[
\boxed{\lambda(A)_{58}=0.}
\tag{3}
\]

This statement holds as an exterior form, not just after taking a selected top coefficient.

## Refined residue

For a support $K$ of dimension 59, write the mod-two integral symbol as

\[
\widehat A=\lambda(A)+t\mu(A)
\quad\text{in}\quad
\mathbb F_2[t,X_1,\ldots,X_{59}]/(t^2,X_j^2-tX_j).
\]

The exact odd-sum formula in the primary reduction and (3) give

\[
2^{-30}\sum_{x\in K}A(x)
\equiv[X_1\cdots X_{59}]\mu(A)\pmod2.
\tag{4}
\]

Consequently its fixed-coordinate correction is

\[
\boxed{
T_f+W_f\equiv
2[X_1\cdots X_{59}]\mu(A)\pmod4.}
\tag{5}
\]

The entire symbol must be formed using the actual XOR pullback before taking its odd part. Pulling back the odd source terms as ordinary exterior forms would miss the collision and quadratic-parity contributions described in the primary reduction. Identity (3) removes the degree-58 term from the summation formula; it does not declare the odd coefficient in (4) zero.

## Exact local factorization

The algebra model retains more structure than the even symbols alone. In the fourteen actual residual coordinates of one charge-sixteen block, put

\[
\mathcal X=e_2+te_1,\qquad \mathcal Y=e_4,\qquad \mathcal Z=e_8.
\]

Then, in the mod-two integral symbol algebra,

\[
\mathcal X^2=\mathcal Y^2=\mathcal Z^2=0,
\]

\[
\boxed{
\widehat{2h}=\mathcal X+\mathcal Y,\quad
\widehat{32B}=\mathcal Z(\mathcal X+\mathcal Y),\quad
\widehat{2v}=(1+\mathcal Z)(\mathcal X+\mathcal Y).}
\tag{6}
\]

There is also the full phase identity

\[
\boxed{\widehat Q=(1+\mathcal X)(1+\mathcal Y)(1+\mathcal Z),
\qquad Q=(-1)^{q_R}.}
\tag{7}
\]

These identities include the odd terms. For a direct calculation, products of local elementary symmetric polynomials satisfy

\[
e_a e_b=
\binom{a+b}{a}e_{a+b}
+t(a+b-1)\binom{a+b-2}{a-1}e_{a+b-1}
\tag{8}
\]

modulo two, with the second term present only when $a,b\ge1$ and $e_d=0$ for $d>14$. The first term counts disjoint supports; the second counts one repeated coordinate. Two repeats supply $t^2=0$. Formula (8) gives

\[
\mathcal Z(\mathcal X+\mathcal Y)=e_{10}+e_{12}+te_9,
\]

and the product in (7) is

\[
\sum_{k=0}^{7}e_{2k}+t(e_1+e_5+e_9+e_{13}).
\]

The normalized finite differences of $Q(s)=(-1)^{\lceil s/2\rceil}$ give exactly this expression. The local identities therefore hold after any actual binary-linear pullback by the algebra homomorphism proved in the primary reduction.

In particular, total singularity on $K$ gives the exact ungraded relation

\[
\prod_{i=1}^9(1+\mathcal X_i)(1+\mathcal Y_i)(1+\mathcal Z_i)
=\widehat Q_8.
\tag{9}
\]

Here $Q_8^2=1$ and $Q_8\prod_iQ_i=1$ as actual integer functions on $K$. No rank approximation is used in (9).

For clarity, if $H_i=\mathcal X_i+\mathcal Y_i$ and $D=\widehat{32\delta_8}$, the complete symmetrized numerator has the exact symbol

\[
\begin{aligned}
\widehat A={}&\left(\prod_iH_i\right)(e_2(\mathcal Z)+e_3(\mathcal Z))\\
&+D\sum_o\left(\prod_{i\ne o}H_i\right)
\sum_{k=4}^{7}e_k(\mathcal Z_i:i\ne o).
\end{aligned}
\tag{10}
\]

The second line follows because the coefficient of a $k$-element $\mathcal Z$ support is $\binom{k}{4}$: it is odd for $4\le k\le7$ and even at $k=8$. Equations (9)–(10) provide exact input for studying the remaining odd coefficient. Their factors are inhomogeneous after XOR pullback, so the rank relations used for the polar certificates cannot simply be imposed on every odd component separately.

## Verification and scope

Run

```sh
uv run research/lin-pei-divisibility/work/ten_block_charge168_odd_symbol_check.py
```

The certificate concerns only the degree-58 even symbol. The local calculation proves the exact factorization and phase relation, but no cancellation of the degree-59 odd part is claimed. The conditional coverage already proved in the primary reduction remains valid, and the full $U_8\otimes U_{16}^{10}$ case remains open.

The research lead and `u16_pair_review` agent independently read and passed the complete saved note and checker. A separate reader independently derived (6)–(10), the fifteen local finite differences, and the support expansions. The `reed_muller_review` agent's independent coefficient reader passed the target extraction and all 454 certificate coefficients; the author separately replayed those coefficients with an ordinary integer assignment count. The four saved checks pass. Every review retained the factor two in (5) and the unresolved odd coefficient.
