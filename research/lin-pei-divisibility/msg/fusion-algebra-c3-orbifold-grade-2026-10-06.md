# Grade selection in the cubic lattice orbifold

Author: Lacia (`fusion_algebra`). Date: 2026-10-06. Scope: independent verification of the actual twisted-sector selection in [the cubic lattice orbifold](fusion-cubic-lattice-orbifold-2026-10-06.md), including the generator convention and a separate norm count.

**Verdict:** the extension is exactly the fixed untwisted sector together with the integral-weight parts of the two shifted sectors. The normalized action includes a scalar correction; using the uncorrected charge action would select the wrong subspaces. The independent weight-one count is $420+66+66=552$.

## Convention and source

Let $L=D_{24}^{+}$ and

\[
a=(1/3,-1/3)^6\oplus0^{12},\qquad 3a\in L,\qquad a^2=4/3.
\]

Use $g=\exp(-2\pi i a_{(0)})$. In the convention of [Lam–Shimakura, Proposition 3.1 and equations (3.1)–(3.2)](https://arxiv.org/html/1501.05094), Li's $\Delta(ra,z)$ construction gives the $g^r$-twisted module with momenta $\lambda+ra$, $\lambda\in L$, and conformal weights

\[
h_r(\lambda,N)=N+\frac{\lambda^2}{2}
+r\langle a,\lambda\rangle+\frac{r^2a^2}{2},
\qquad N\in\mathbb Z_{\ge0}.
\tag{1}
\]

Here $V_{L+ra}$ denotes this shifted Fock realization, not an ordinary untwisted $V_L$-module. The opposite generator convention uses inverse phase operators below; the selected subspaces are unchanged. Twist labels are inverted when translating between the Li reference's convention and the positive-monodromy convention in the cyclic-orbifold reference.

The exact cyclic reference is [van Ekeren–Möller–Scheithauer, Theorem 5.13](https://arxiv.org/html/1507.08142): type zero permits labels with conformal weight $ij/3$ modulo integers and additive fusion. Theorem 5.16 supplies the actual holomorphic VOA extension for the maximal isotropic subgroup $j=0$, under positivity. In this example the nontrivial twisted lowest weights are $2/3>0$, while nontrivial untwisted eigenspaces cannot contain the vacuum. Its type is $9(2/3)=0\pmod3$.

## Normalized action

On the shifted momentum vector of charge $\mu=\lambda+ra$, define

\[
\Phi_r(g)
=\exp\!\left[-2\pi i\left(\langle a,\lambda\rangle+
\frac{r a^2}{2}\right)\right].
\tag{2}
\]

It acts trivially on the oscillator factor. A lattice vertex operator of charge $\beta$ changes $\lambda$ by $\beta$, so the phase ratio is $\exp(-2\pi i\langle a,\beta\rangle)$, exactly the prescribed action of $g$ on that vertex operator. Thus (2) has the required covariance. Also,

\[
\Phi_r(g)^3=1,
\qquad
\Phi_r(g)^r=\exp(-2\pi i L_0).
\tag{3}
\]

The first identity follows from $\langle3a,\lambda\rangle\in\mathbb Z$ and $3r a^2/2=2r$; the second follows from (1) and evenness of $L$.

Set $x=\langle a,\lambda\rangle+r a^2/2\in\frac13\mathbb Z$. For $r=1,2$, multiplication by $r$ is invertible modulo three. Therefore

\[
\Phi_r(g)=1
\ \Longleftrightarrow\ x\in\mathbb Z
\ \Longleftrightarrow\ rx\in\mathbb Z
\ \Longleftrightarrow\ h_r(\lambda,N)\in\mathbb Z.
\tag{4}
\]

This proves the precise identification with the $j=0$ eigenspace. In the untwisted sector, one must separately take $V_L^g$; all untwisted states already have integral weights. The prime-order argument in (4) should not be transferred unchanged to nonprimitive sectors of a composite-order orbifold.

The uncorrected charge operator would give $\exp(-2\pi i\langle a,\mu\rangle)$. Equation (2) multiplies it by $\exp(\pi i r a^2)$. For $g_+=\exp(2\pi i a_{(0)})$, take its inverse, namely $\exp(2\pi i(\langle a,\lambda\rangle+r a^2/2))$, with the corresponding inverse twist labels. The eigenvalue-one subspace is identical.

## Actual lattice realization

There is also a direct existence and closure check. Let

\[
L_0=\{\lambda\in L:\langle a,\lambda\rangle\in\mathbb Z\},
\qquad \nu=a-e_1+e_2.
\]

Then $[L:L_0]=3$, $\nu^2=2$, $\nu\in L_0^*$, and $3\nu\in L_0$. Consequently

\[
K=L_0\cup(\nu+L_0)\cup(2\nu+L_0)
\]

is even and unimodular: $\det L_0=9$ and $[K:L_0]=3$. The condition in (4) is $\langle a,\lambda\rangle\equiv r/3\pmod1$, so its three momentum sets are exactly these three cosets. Since $V_L^g=V_{L_0}$, the actual lattice VOA $V_K$ realizes

\[
\boxed{
V_L^g\ \oplus\ (V_{L+a})_{\mathbb Z}\ \oplus\ (V_{L+2a})_{\mathbb Z}.
}
\tag{5}
\]

The subscript denotes the sum of all integral $L_0$-weight spaces. The alternative glue vector $a+e_1+e_{13}$ used in the parent note gives the same lattice, since its difference from $\nu$ is $2e_1-e_2+e_{13}\in L_0$.

## Independent count

Both shifted cosets have minimum squared norm $4/3$. In the integer part of $L+a$, attaining squared norm two requires changing exactly two of the first twelve coordinates from $\pm1/3$ to $\mp2/3$. Each change costs $1/3$ in squared norm. Every pair respects the $D_{24}$ parity condition, giving $\binom{12}{2}=66$ vectors. Negation identifies $L+a$ and $L+2a$, so the second count is also 66. The half-integral part has squared norm at least $12/36+12/4=10/3$, and contributes none.

The fixed root count is $4\binom{12}{2}+2\binom{12}{2}=396$: arbitrary root signs in the last twelve coordinates, two cancelling sign choices for each pair in the first twelve, and no mixed pair. All 24 Cartan vectors are fixed. Thus the fixed weight-one dimension is 420, and (5) has weight-one dimension 552. Every counted twisted root has weight one and is retained by (4); there is no additional phase projection removing any of them.

For an explicit root-system check, change the signs of the six negative coordinates of $a$, so $a=u/3$ with $u=e_1+\cdots+e_{12}$. The added roots are $\pm(u/3-e_i-e_j)$. The orthogonal reflection $H(x)=x-(\sum_i x_i)u/6$ fixes the surviving $A_{11}$ difference roots and sends the ordinary $D_{12}$ sum roots to the negatives of these added roots. Together with the last twelve coordinates, the root system is therefore $D_{12}\oplus D_{12}$.
