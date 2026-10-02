# Symmetric certificate for the charge-168 even boundary

The symmetric polar target in [the ten-block reduction, equation (21)](ten-block-charge168-reduction.md#even-boundary-form) vanishes whenever the nine residual alternating forms have rank at most fourteen and their sum has rank at most ten. The explicit identity below proves that each fixed-coordinate correction $T_f+W_f$ is divisible by four when its support dimension is $r=60$. Together with the existing filtration estimate for $r\ge61$, this leaves the odd boundary $r=59$ in that reduction.

## Formal algebra

Work in the weighted algebra

\[
\mathcal A=\mathbb F_2[x_i,y_i,z_i:1\le i\le9]/(x_i^2,y_i^2,z_i^2:1\le i\le9),
\qquad \operatorname{wt}(x_i,y_i,z_i)=(1,2,4).
\]

For $0\le a\le7$, write its binary digits as $a=a_0+2a_1+4a_2$ and put $g_a(i)=x_i^{a_0}y_i^{a_1}z_i^{a_2}$. In particular, $g_0(i)=1$. Define

\[
\Gamma_k=\sum_{a_1+\cdots+a_9=k}\prod_{i=1}^9g_{a_i}(i),
\qquad 0\le a_i\le7.
\]

For a sorted nine-tuple $\lambda$, let $O_\lambda$ be the sum of the distinct monomials obtained by permuting its entries among the nine slots. Repetition notation such as $1^4$ inside a subscript means four entries equal to one; it is not a power of an orbit sum. Each monomial in an orbit has coefficient one.

The target is

\[
P=T+\Gamma_5\beta_{\rm sym},
\qquad
T=\left(\prod_{i=1}^9y_i\right)e_3(z_1,\ldots,z_9)
=O_{(2^6,6^3)},
\]

where

\[
\begin{aligned}
\beta_{\rm sym}
&=\sum_{|I|=4}\sum_{o\notin I}
\left(\prod_{i\in I}z_i\right)
\sum_{j\ne o}y_j\prod_{k\notin\{o,j\}}x_k\\
&=O_{(0,1^4,5^3,6)}+O_{(0,1^3,2,5^4)}.
\end{aligned}
\]

The two beta orbits correspond to $j\in I$ and $j\notin I$, respectively. Every resulting monomial uniquely determines its four-element $z$ support $I$, vacant slot $o$, and single $y$ slot $j$. Thus all $\binom94\cdot5\cdot8=5040$ summands occur with coefficient one, split into two orbits of size $2520$. The orbit $T$ has size $\binom93=84$.

The symmetric choice is valid for the actual correction: each summand of $W_f$ has five removable $v$ factors, each omission gives the same residue modulo four, and $5\equiv1\pmod4$. This is the symmetrization already established in equation (21) of the primary reduction.

## Certificate

The following identity holds in $\mathcal A$:

\[
\boxed{P=\Gamma_6R_{24}+\Gamma_8S_{22}+\Gamma_{16}U_{14}.}
\tag{1}
\]

Its sixteen multiplier orbits are

\[
R_{24}=O_{(1^2,3^6,4)}+O_{(0,3^8)},
\]

\[
\begin{aligned}
S_{22}={}&O_{(2^8,6)}
+O_{(1^3,3^5,4)}
+O_{(1^3,2,3^4,5)}\\
&+O_{(1^4,3^3,4,5)}
+O_{(1^4,2,3^3,7)}
+O_{(1^5,3^2,4,7)}\\
&+O_{(1^5,2,5^3)}
+O_{(0,1,3^7)}
+O_{(0,1^2,3^5,5)}
+O_{(0,1^3,3^4,7)},
\end{aligned}
\]

\[
U_{14}=O_{(1^7,3,4)}
+O_{(0,1^5,3^3)}
+O_{(0,1^6,3,5)}
+O_{(0,1^7,7)}.
\]

The [certificate data](ten-block-charge168-certificate.json) stores just these sorted exponent tuples, grouped by the factors $\Gamma_6$, $\Gamma_8$, and $\Gamma_{16}$.

## Coefficient proof and replay

Here is a finite coefficient criterion for checking (1). Let $m_a$ count the entries equal to $a$ in a source orbit, and let $n_b$ count the entries equal to $b$ in an output orbit. Suppose their weights differ by $k$. The coefficient of any fixed output monomial in $\Gamma_kO_m$ is

\[
[t_0^{m_0}\cdots t_7^{m_7}]
\prod_{b=0}^7
\left(\sum_{a\subseteq_{\rm bit}b}t_a\right)^{n_b}
\quad\text{in }\mathbb F_2.
\tag{2}
\]

Indeed, a source exponent $a$ can occupy a slot with output exponent $b$ exactly when every binary digit of $a$ occurs in $b$. The complementary exponent in the $\Gamma_k$ factor is then uniquely $b\mathbin{\mathrm{xor}}a$. The assumed weight difference forces the complementary exponents to sum to $k$. Consequently (2) counts precisely the decompositions of that fixed monomial, without an orbit-size factor.

For discovery, write $n_b=\sum_s\epsilon_{bs}2^s$ and use the characteristic-two identity

\[
\left(\sum_{a\subseteq_{\rm bit}b}t_a\right)^{n_b}
=\prod_{s:\epsilon_{bs}=1}
\left(\sum_{a\subseteq_{\rm bit}b}t_a^{2^s}\right).
\tag{3}
\]

This Lucas-parity calculation gives the multiplication matrix in the symmetric orbit basis. There are $93$, $297$, $354$, $379$, and $464$ orbits in weights $14$, $22$, $24$, $25$, and $30$, respectively. The degree-thirty membership matrix has $464$ rows and $354+297+93=744$ columns, with rank $354$. Binary elimination produces (1). The target has twelve supported orbits: eleven from $\Gamma_5\beta_{\rm sym}$ and the distinct orbit $T$.

The [replay program](ten_block_charge168_certificate_check.py) verifies the saved sixteen terms independently of that discovery matrix. It enumerates the $464$ sorted output tuples and expands (2) one labeled slot at a time, retaining the parity of each partial source multiplicity and discarding counts that exceed the required source orbit. It compares both sides on every output orbit. Symmetry then proves equality on every monomial of weight thirty. The program also checks the orbit counts, all source weights, the $5040$ beta summands, and the sizes of the two beta orbits. It uses neither the Lucas grouping nor Gaussian elimination.

Run from the repository root:

```sh
uv run research/lin-pei-divisibility/work/ten_block_charge168_certificate_check.py
```

An independent reviewer first checked every degree-thirty coefficient using this labeled-slot method and separately expanded the defining beta sum. The saved replay retains that independent verification method; its successful run has zero residual on all $464$ output orbits.

## Consequence for the correction

Let $q_1,\ldots,q_9$ be alternating two-forms with $\operatorname{rank}(q_i)\le14$ and $\operatorname{rank}(q_1+\cdots+q_9)\le10$. Substitute

\[
x_i=\gamma_1(q_i),\qquad
y_i=\gamma_2(q_i),\qquad
z_i=\gamma_4(q_i).
\]

The divided-power multiplication rule identifies $g_a(i)$ with $\gamma_a(q_i)$ for $0\le a\le7$. Local rank fourteen makes the higher local divided powers vanish, so the divided-power addition formula identifies $\Gamma_k$ with $\gamma_k(q_1+\cdots+q_9)$. The rank-ten condition gives

\[
\Gamma_6=\Gamma_8=\Gamma_{16}=0.
\]

Identity (1) therefore proves $P=0$. Weight thirty is exterior degree sixty, so this kills the even top coefficient in equation (17) of the primary reduction when $r=60$.

More explicitly, use the symmetrized numerator $A$ in that reduction. At $r=60$, its normalized sum $2^{-30}\sum_K A$ is even by the vanishing just proved. Hence $\sum_K A$ is divisible by $2^{31}$, and the relation

\[
T_f+W_f\equiv-2^{-29}\sum_K A\pmod4
\]

gives $T_f+W_f\equiv0\pmod4$ for each fixed $f$ with $r=60$. At $r\ge61$, the existing filtration bound $2^{\lceil r/2\rceil}\mid\sum_K A$ gives the same conclusion. The lower bound in the reduction is $r\ge59$, so its remaining boundary is $r=59$, where the required functional includes both degree-fifty-eight and degree-fifty-nine symbols. The result established here is the four-divisibility of the fixed-coordinate correction for $r\ge60$; the full charge-168 VOA divisibility claim still depends on resolving that odd boundary.
