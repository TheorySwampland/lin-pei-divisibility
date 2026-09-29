# Quadratic character substitution

The [balanced charge-72 theorem](unrestricted-pair-count.md) now completes the coupled modulo-four cancellation for every actual \(U_8^3\otimes U_{16}^3\) extension. The reductions and limitations of the individual arguments below remain valid; they are inputs to that later quotient-comparison proof.

The [entry](../ENTRY.md), [problem](../input/problem.md), actual module-character formulas, and Markdown skill were read for this investigation. This note gives exact scalar character identities and reconstructs the balanced triple-$B_{16}$ marginal from three actual graded dimensions. It does not construct a conformal embedding or prove the remaining coupled ground-count cancellation.

## Character identity

Write $a,s,b$ for the ordinary characters of the vacuum, nonzero singular, and nonsingular $U_8=V_{\sqrt2E_8}^{+}$ modules. The eight actual $U_{16}=V_{\sqrt2D_{16}^{+}}^{+}$ orbit characters satisfy

| $U_{16}$ orbit | Character |
| --- | --- |
| Vacuum $Z$ | $a^2+s^2$ |
| Distinguished plane $P_\times$ | $2as$ |
| Integer coset $B_2$ | $b(a+s)$ |
| Integer coset $I_4$ | $(as+3s^2)/2$ |
| Integer coset $I_6$ | $2bs$ |
| Integer coset $I_8$ | $2s^2$ |
| Singular outside $P^\perp$ | $s^2+b^2$ |
| Nonsingular outside $P^\perp$ | $2bs$ |

There is also an exact quadratic relation

\[
\boxed{8b^2=as+7s^2.}
\tag{1}
\]

Consequently the eight $U_{16}$ characters span a space of dimension exactly five. A basis is $a^2,as,s^2,ab,bs$. After removing their common vacuum-energy shift, their lowest weights are respectively $0,1,2,1/2,3/2$, so they are linearly independent. The displayed table spans these five functions: $I_8$ supplies $s^2$, $P_\times$ supplies $as$, $Z$ supplies $a^2$, $I_6$ supplies $bs$, and $B_2$ then supplies $ab$.

In particular, writing $\chi_P,\chi_{I_4},\chi_{I_8},\chi_S$ for the indicated $U_{16}$ characters gives

\[
4\chi_{I_4}=\chi_P+3\chi_{I_8},\qquad
16\chi_S=\chi_P+15\chi_{I_8}.
\tag{2}
\]

The denominator in the $I_4$ formula and the relation (1) must be retained in arithmetic arguments. The substitution concerns scalar characters only. The [proved nonembedding](pair-replacement.md) still excludes a conformal copy of $U_8^{\otimes3}$ inside $U_8\otimes U_{16}$.

## Theta proof

Put $A=\theta_3(2\tau)$, $B=\theta_2(2\tau)$, $C=\theta_4(2\tau)$, and $\eta=\eta(\tau)$. The actual lattice and twisted modules are those of [Lam–Shimakura, Section 3, Lemmas 3.3 and 3.5, and Table 3](https://arxiv.org/html/1010.5303). The full lattice and inversion traces give

\[
a+s=\frac{A^8+B^8+C^8}{2\eta^8},\qquad
a-s=\frac{C^8}{\eta^8}.
\tag{3}
\]

For clarity, the nonsingular character can also be obtained from an actual untwisted coset. In the coordinate realization in the proof of Lemma 3.5, take $\lambda=(\alpha_1+\alpha_2)/2$, where $(\alpha_i,\alpha_j)=2\delta_{ij}$. This is a norm-one dual-lattice vector. The two branches of its coset theta series are $A^6B^2/2$ and $A^2B^6/2$: the parity-weighted half-integer theta sum vanishes by pairing $m$ with $-m-1$. The inversion trace on this nonzero coset is zero, so each sign module has character

\[
b=\frac{A^6B^2+A^2B^6}{4\eta^8}.
\tag{4}
\]

Let $x=A^4$, $y=B^4$. Jacobi's identity gives $C^4=x-y$, and (3)–(4) become

\[
a=\frac{x^2+y^2-3xy/2}{\eta^8},\qquad
s=\frac{xy}{2\eta^8},\qquad
b=\frac{A^2B^2(x+y)}{4\eta^8}.
\tag{5}
\]

Squaring the last expression proves (1). The rank-sixteen lattice and inversion traces prove the first two table rows. Its integer-coset character of binary weight $w$ is

\[
\frac{A^{16-w}B^w+A^wB^{16-w}}{4\eta^{16}}.
\tag{6}
\]

Substitution of $w=2,4,6,8$ gives the next four rows. For example, the $B_2$ row follows from $(x+y)(x^2-xy+y^2)=x^3+y^3$. Finally, the rank-sixteen twisted even and odd oscillator characters are the even and odd products of their rank-eight counterparts, giving $s^2+b^2$ and $2bs$. The actual orbit identifications extend these formulas to every label in the listed orbits.

There is also a useful exact scalar normalization. The theta product identities $ABC=2\eta(2\tau)^3$ and $C=\eta(\tau)^2/\eta(2\tau)$ give

\[
s=8\left(\frac{\eta(2\tau)}{\eta(\tau)}\right)^{16},\qquad
a-s=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^8,
\qquad \boxed{s(a-s)^2=8.}
\tag{7}
\]

The actual $E_8$ extension of $U_8$ has character $a+31s=E_4(\tau)/\eta(\tau)^8$, so $(a+31s)^3=j$. At $\rho=(-1+\sqrt{-3})/2$, this recovers $a=-31s$, $s^3=1/128$, and $b^2=-3s^2$. With the standard character phases, $b/s=u=\sqrt{-3}$ with positive imaginary part. The $U_{16}$ table, divided by $2s^2$, becomes

\[
(481,-31,-15u,-7,u,1,-1,u).
\tag{8}
\]

For a balanced extension with $M=N=n$, evaluating its actual label enumerator in the $U_8$ values $(-31,1,u)$ and the values (8) therefore gives $2^{6n}Z_V(\rho)$. At $n=3$, the remaining four-divisibility question is equivalently divisibility of this enumerator value by $2^{20}$. This reproduces the [mixed elliptic-character normalization](mixed-block-filtration.md); it supplies no new valuation bound.

## Triple marginal reconstruction

Now let $L\subset A_8^3\perp A_{16}^3$ specify any actual holomorphic mixed extension. Let $W_B$ be the direct sum of its original tensor-module summands whose three $U_{16}$ coordinates all have type $B_{16}$. This is a graded subspace; no VOA or full modular-invariance property is asserted for it. Set

\[
d_j^B=\dim(W_B\cap V_j),\qquad N_B=\#\{v\in L:\text{all three }U_{16}\text{ labels have type }B_{16}\}.
\]

Total singularity forces an odd number of nonsingular $U_8$ labels. The possible profiles are therefore three $B_8$ labels, counted by $C_{033}$, or one $B_8$ and $r$ nonzero singular $U_8$ labels, counted by $A_r$ for $r=0,1,2$. All other $U_8$ labels are vacuum. Counts include all positions, and every tensor summand occurs once. Thus

\[
N_B=C_{033}+A_0+A_1+A_2.
\tag{9}
\]

The full sector character is exactly

\[
\operatorname{ch}W_B
=b^4(a+s)^3\bigl(C_{033}b^2+A_0a^2+A_1as+A_2s^2\bigr).
\tag{10}
\]

Relation (1) reduces the parenthesis to

\[
A_0a^2+(A_1+C_{033}/8)as+(A_2+7C_{033}/8)s^2.
\]

The single profile-character relation has coefficient vector $(8,0,-1,-7)$ in the order $(C_{033},A_0,A_1,A_2)$. Its entries sum to zero. Hence the complete sector character retains the marginal $N_B$, even though it does not distinguish all four profile counts.

The needed normalized local expansions, with vacuum-energy shifts removed, are

\[
\begin{aligned}
\widetilde a&=1+156q^2+O(q^3),&
\widetilde s&=8q+128q^2+O(q^3),\\
\widetilde b&=q^{1/2}(1+36q+394q^2+O(q^3)),&
\widetilde\chi_{16,B}&=q^{1/2}(1+44q+966q^2+O(q^3)).
\end{aligned}
\]

Their products give the exact coefficients

\[
\begin{aligned}
d_2^B&=A_0,\\
d_3^B&=C_{033}+168A_0+8A_1,\\
d_4^B&=240C_{033}+14164A_0+1472A_1+64A_2.
\end{aligned}
\tag{11}
\]

For instance, the $A_0$ contribution at grade four is $394+3\cdot966+3\cdot44^2+36\cdot3\cdot44+2\cdot156=14164$. The two singular $U_8$ ground spaces make the $A_2$ contribution $8^2=64$, rather than one. Eliminating the profile counts gives

\[
\boxed{64N_B=d_4^B-176d_3^B+15468d_2^B.}
\tag{12}
\]

If $e$ is the sum of the original three $U_8$ conformal vectors, the same expansion gives

\[
\operatorname{Tr}_{W_B\cap V_3}(2e_1)
=3C_{033}+240A_0+24A_1.
\tag{13}
\]

The $A_0$ term is $3\cdot36+3\cdot44=240$: a $B_8$ descendant raises the doubled $U_8$ energy from one to three, whereas a $B_{16}$ descendant does not. The whole-VOA conformal trace identity cannot be applied separately to this projected sector. In particular, the grade-three dimension and trace do not see $A_2$.

The scalar other-cusp relation also supplies no additional condition by itself. Each of the four profile characters in (10) is a $T$-even homogeneous polynomial of degree nine in $a,s,b$. Their common order-three $T$ multiplier cancels, and the resulting degree-nine [modular representation](module-orbit-fourier.md) factors through $\mathrm{SL}_2(\mathbb F_2)$. Hence each profile is a weight-zero modular function for $\Gamma_0(2)$. More precisely, its original $U_8$ factor has degree three and its triple-$B_{16}$ factor has degree six. Each factor is trivial under $\Gamma(2)$ and odd under $T$, so they transform by the same sign character of $\Gamma_0(2)$. Differentiating only the first factor therefore preserves modular covariance, with weight increased by two. Put $D=q\,d/dq$, with $D_8$ acting only on the original three $U_8$ character factors, and define the weight-two insertion

\[
G=\left(2D_8-\frac23D\right)\operatorname{ch}W_B.
\]

It is holomorphic in the upper half-plane. The two cusp widths are one and two, so the residue theorem gives

\[
\operatorname{CT}_{\infty}G+2\operatorname{CT}_{\infty}(G|_2S)=0.
\]

By (11)–(13), these two constants are respectively

\[
C_{033}-96A_0+8A_1,\qquad -C_{033}/2+48A_0-4A_1.
\]

The identity holds for each profile separately and therefore for arbitrary formal profile coefficients. The $A_2$ profile contributes zero at both cusps. This particular residue argument cannot constrain $N_B$ or introduce $C_{122}$ without an additional relation from the actual extension. It does not rule out other modular or branching arguments.

Combining (12) with the reviewed [balanced dual-count theorem](balanced-dual-count.md) shows that its right side is divisible by $1024$. The remaining charge-72 target is equivalently

\[
d_4^B-176d_3^B+15468d_2^B+512C_{122}\equiv0\pmod{2048}.
\tag{14}
\]

This is an exact reformulation, not a proof of (14).

## Check

The [companion program](quadratic_character_substitution_check.py) checks the theta polynomial identities exactly, independently expands the actual lattice and twisted-oscillator formulas through $q^8$, verifies all eight character identities, (1), and (7), and checks every profile's grade-two–four coefficients, doubled conformal trace, and both cusp constants. Run

```sh
uv run research/lin-pei-divisibility/work/quadratic_character_substitution_check.py
```

The `macwilliams_relation` agent independently verified the lattice representative from the primary source, the complete character table, relation (1), the five-dimensional span, and reconstruction (12). It separately expanded the actual theta and oscillator formulas and reproduced every row of (11). Its final saved-file readback also passed the eta identity, elliptic normalization, the two-cusp argument and its scope, and the script's shifted conformal derivatives. The route lead independently reviewed the table and reconstruction and ran the exact check successfully.
