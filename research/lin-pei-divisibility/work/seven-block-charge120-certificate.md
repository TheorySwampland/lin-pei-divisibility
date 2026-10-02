# Six-form certificate at charge 120

The full [entry](../ENTRY.md), [problem](../input/problem.md), actual local module coordinates, and Markdown skill were read for this calculation. This note supplies an explicit finite polynomial identity and its integral-filtration consequence for the [seven-block charge-120 proof](seven-block-charge120.md). The certificate uses six local alternating forms of rank at most fourteen whose sum has rank at most ten. No assertion for more local forms or a larger rank bound is made.

## Polynomial identity

Work over $\mathbb F_2$ in the graded algebra

\[
\mathcal R=
\mathbb F_2[x_i,y_i,z_i:1\le i\le6]
\big/(x_i^2,y_i^2,z_i^2:1\le i\le6),
\qquad
\deg x_i=1,\ \deg y_i=2,\ \deg z_i=4.
\]

For $0\le a\le7$, write $a=a_0+2a_1+4a_2$ in binary and set

\[
e_a^{(i)}=x_i^{a_0}y_i^{a_1}z_i^{a_2},
\qquad e_0^{(i)}=1.
\]

Equivalently, the multiplication rule in each factor is

\[
e_a^{(i)}e_b^{(i)}=
\begin{cases}
\binom{a+b}{a}e_{a+b}^{(i)},&a+b\le7,\\
0,&a+b>7,
\end{cases}
\tag{1}
\]

with the binomial coefficient reduced modulo two. Lucas's parity rule makes the first coefficient one exactly when the binary expansions of $a$ and $b$ have disjoint nonzero bits. Thus (1) agrees exactly with the displayed square-zero quotient.

Define the homogeneous elements

\[
\Gamma_k=\sum_{a_1+\cdots+a_6=k}\prod_{i=1}^6e_{a_i}^{(i)},
\qquad 0\le a_i\le7,
\]

and the inhomogeneous local elements

\[
H_i=e_1^{(i)}+e_2^{(i)},\quad
W_i=e_5^{(i)}+e_6^{(i)},\quad
V_i=H_i+W_i.
\]

For a two-element subset $I\subset\{1,\ldots,6\}$, let $m(I)$ be the least index outside $I$. Put

\[
\begin{aligned}
\mathcal T&=
\left[\deg19\right]
\sum_{|I|=2}\prod_{i\in I}V_i\prod_{j\notin I}H_j,\\
\mathcal B&=
\left[\deg14\right]
\sum_{|I|=2}\prod_{i\in I}W_i
\prod_{j\notin I\cup\{m(I)\}}V_j.
\end{aligned}
\tag{2}
\]

The explicit identity is

\[
\boxed{\mathcal T+\Gamma_5\mathcal B
=\Gamma_6\mathcal R_{13}+\Gamma_8\mathcal S_{11}.}
\tag{3}
\]

The [certificate file](seven-block-charge120-certificate.json) gives $\mathcal R_{13}$ and $\mathcal S_{11}$ as 133 and 126 monomials, respectively. A tuple $(a_1,\ldots,a_6)$ denotes the monomial $\prod_i e_{a_i}^{(i)}$ with coefficient one. The JSON keys `6` and `8` identify the multiplier of $\Gamma_6$ and $\Gamma_8$. There are no duplicate tuples. Every tuple under `6` has total degree thirteen, and every tuple under `8` has total degree eleven.

The companion replay constructs both sides from (1)–(2) and checks equality coefficient by coefficient. In particular, it does not rely on an ideal-membership verdict or rerun an elimination algorithm. There are 90 terms in $\mathcal T$, 75 in $\mathcal B$, and 1,222 in the combined left side of (3). The frozen certificate has SHA-256

```text
165e8927079cdd8050d07bcd6679b1d8bc5998056a1856d9b19ccd1a198e7628
```

## Alternating-form consequence

For an alternating two-form $q$ in characteristic two, let $\gamma_k(q)$ be its Pfaffian divided power, an alternating $2k$-form. It can be defined by the Pfaffians of the $2k$-coordinate submatrices, so it requires no division inside $\mathbb F_2$. The integral exterior-algebra identities give

\[
\gamma_a(q)\gamma_b(q)=\binom{a+b}{a}\gamma_{a+b}(q),
\qquad
\gamma_k(q+q')=\sum_{a+b=k}\gamma_a(q)\gamma_b(q').
\tag{4}
\]

If $\operatorname{rank}q\le14$, its divided powers with index at least eight vanish. Thus every six-tuple of alternating forms $q_1,\ldots,q_6$ of ranks at most fourteen defines an evaluation of $\mathcal R$ by

\[
e_a^{(i)}\longmapsto\gamma_a(q_i).
\]

Under this evaluation, $\Gamma_k$ becomes $\gamma_k(q_1+\cdots+q_6)$. If the sum has rank at most ten, then $\Gamma_6=\Gamma_8=0$. Identity (3) therefore proves

\[
\boxed{\mathcal T(q_1,\ldots,q_6)
+\gamma_5(q_1+\cdots+q_6)\,
\mathcal B(q_1,\ldots,q_6)=0.}
\tag{5}
\]

The local truncation at index seven and the rank-ten vanishing are separate hypotheses. The chosen omitted index $m(I)$ is part of the identity, not an implicit symmetry assumption.

## Integral-filtration consequence

Here is the bridge needed for the actual weighted sums. Let $\mathcal F$ be the integral Boolean filtration in the [uniform boundary proof](uniform-boundary-mixed.md). For an element with multilinear coefficients $c_I$, its even leading symbol is

\[
\sigma(f)=\sum_{|I|=2r}
\left(\frac{c_I}{2^r}\bmod2\right)X_I
\]

in the exterior algebra over $\mathbb F_2$. This symbol is multiplicative and commutes with binary-linear pullback. To see this, terms with overlapping variables gain valuation relative to their reduced Boolean degree, and a parity substitution of degree greater than one does the same. Odd-degree terms likewise cannot contribute to an even term at its minimal allowed valuation. Only products of even leading terms with disjoint variables remain.

On a space of even dimension $2r$, one has

\[
2^{-r}\sum_x f(x)\pmod2
=\text{the coefficient of the top exterior monomial in }\sigma(f).
\tag{6}
\]

Indeed every original monomial of degree less than $2r$ contributes an extra power of two after summation. Thus only the degree-$2r$ coefficient at valuation $r$ can survive. This also proves that the right side is independent of a chosen linear coordinate basis.

Use the actual residual coordinates $E/P\cong\mathbb F_2^{14}$ on a charge-sixteen block. Its quadratic function is $e_1+e_2$ in these coordinates, so the polar two-form has every off-diagonal coefficient one. Every $2k$-coordinate Pfaffian is the parity of $(2k-1)!!$, hence is one. Its divided powers are therefore the elementary squarefree polynomials of degrees $2k$. The full finite-difference coefficients of the local functions give

\[
\begin{aligned}
\sigma(2h)&=\gamma_1(q)+\gamma_2(q),\\
\sigma(2v)&=\gamma_1(q)+\gamma_2(q)+\gamma_5(q)+\gamma_6(q),\\
\sigma(32B)&=\gamma_5(q)+\gamma_6(q).
\end{aligned}
\tag{7}
\]

Here $q$ denotes the polar two-form, rather than the full quadratic function. The [companion replay](seven_block_charge120_certificate_check.py) verifies every finite-difference coefficient before extracting these symbols. On the ten-dimensional charge-eight module space,

\[
\sigma(32\delta_8)=\gamma_5(q_8),
\tag{8}
\]

because only its degree-ten term has the minimal valuation five. Formula (8) remains valid after any linear pullback, including one whose rank is less than ten.

Let $K$ be the actual linear support used in the seven-block proof: one charge-sixteen coordinate is zero and the other six lie in their respective $E_i$. It has dimension at least 38. Its six residual polar forms $q_i$ have ranks at most fourteen, and total singularity gives

\[
q_1+\cdots+q_6=q_8,
\qquad \operatorname{rank}q_8\le10.
\]

On $K$ define the integer functions

\[
\begin{aligned}
A_T&=\sum_{|I|=2}\prod_{i\in I}(2v_i)\prod_{j\notin I}(2h_j),\\
A_W&=(32\delta_8)
\sum_{|I|=2}\prod_{i\in I}(32B_i)
\prod_{j\notin I\cup\{m(I)\}}(2v_j).
\end{aligned}
\tag{9}
\]

Both belong to $\mathcal F$. If $\dim K\ge39$, their sums are divisible by $2^{20}$ directly. If $\dim K=38$, equations (5)–(8) say that the degree-38 leading symbol of $A_T-A_W$ vanishes. Equation (6) then gives the same divisor. Therefore

\[
\boxed{2^{20}\mid\sum_{x\in K}\bigl(A_T(x)-A_W(x)\bigr).}
\tag{10}
\]

The primary seven-block proof identifies the two remaining actual correction marginals, after the justified pointwise removal of one $v$, with $2^{-18}$ times this sum modulo four. Formula (10) supplies their coupled divisor. It does not assert that the two marginal sums vanish separately.

## Verification and review

The certificate was found by one bounded exact binary elimination in degree nineteen, of dimension 17,136, using multiples of $\Gamma_6$ and $\Gamma_8$. Discovery took under one second in the recorded run. The saved proof evidence is the explicit multiplier pair and direct multiplication replay; no numerical tolerance, sampling, or unverified rank output enters (3).

Run

```sh
uv run research/lin-pei-divisibility/work/seven_block_charge120_certificate_check.py
```

The `framed_arithmetic` agent independently checked the complete integral-filtration bridge, passed the final saved-note readback, and verified (3) with a separate [tuple-and-binomial implementation](seven_block_charge120_check.py) importing neither the discovery solver nor this note's replay. Its four checks passed the exact 1,222-term identity, all local leading symbols, the actual pattern and normalization calculations, and three exact twelve-variable Boolean/Pfaffian pullbacks including a rank drop. The research lead separately read the proof and certificate code and ran the replay successfully. The certificate author also inspected and ran the independent implementation, with all four checks passing. No correction was required.
