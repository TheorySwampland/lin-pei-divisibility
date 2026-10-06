# Bounded theta-congruence source check

The [resumption](resume-2026-10-06.md), [seed assignment](order-nine-seed-assignment-2026-10-06.md), and full entry govern this check. The frozen [shell criterion](../work/order-nine-balanced-shell.md) and the stated conclusion of the [cube-fixed companion](../work/order-nine-cube-companion.md) are reused. Retain their balanced hypotheses and assume $3\nmid n$. This is a bounded primary-source applicability audit, not a claim that no stronger theorem exists.

## Finding

No verified theorem in this check upgrades the given balanced order-nine action to the needed modulo-27 congruence. The closest explicit power-of-three result applies to an extremal modular form, which the balanced hypotheses do not supply. The directly relevant lattice-automorphism theorem gives only a congruence modulo the prime, even when the automorphism has prime-power order. Its elementary orbit argument is already strictly weaker than the frozen modulo-nine comparison with the cube-fixed lattice.

In particular, none of the checked results controls the integral divided difference

\[
H=\frac{\Theta_L-\Theta_{L_{\mathrm a}}}{9}
\]

modulo three. This is the place where an additional theorem is required.

## Exact source

### Koike

Masao Koike, *Congruences between extremal modular forms and theta series of special types modulo powers of 2 and 3*, Kyushu Journal of Mathematics **63** (2009), 123–132, [Theorem 1.3, p. 124](https://www.jstage.jst.go.jp/article/kyushujm/63/1/63_1_123/_pdf/-char/en#page=2).

For even $k>2$, write $k=12m+4\delta+6\epsilon$, with $m\ge0$, $\delta\in\{0,1,2\}$, and $\epsilon\in\{0,1\}$. Let $F_k$ be the unique level-one form of weight $k$ with constant coefficient one and coefficients of $q,\ldots,q^m$ zero. With $e=v_3(2k)$ and $3^{T-1}<m+1\le3^T$, the theorem states

\[
F_k(\tau)\equiv\psi_0(3^T\tau)^k\pmod{3^{e+2}},
\qquad
\psi_0(\tau)=\sum_{x,y\in\mathbb Z}q^{x^2+xy+y^2}.
\]

**Application check.** At $k=12n$ and $3\nmid n$, the modulus is $27$. But identifying $\Theta_L$ with $F_{12n}$ requires $N_1=\cdots=N_n=0$. Neither the balanced module type nor the companion comparison establishes this. If it were known, every shell in the frozen weighted criterion would already vanish. Thus this theorem gives no additional control in the unresolved case.

### Skoruppa

Nils-Peter Skoruppa, *Reduction mod $\ell$ of Theta Series of Level $\ell^n$*, [arXiv:0807.4694v2](https://arxiv.org/pdf/0807.4694v2).

The paper assumes $\ell\ge5$ throughout. Its **Main Theorem, p. 1**, says that for a positive even integral lattice whose level is an $\ell$-power, its theta series is congruent modulo $\ell$ to an integral level-one form of weight $e(L)/2$, where $e(L)$ is the sum of the Gram-matrix elementary divisors. This does not state a theorem at $\ell=3$, nor modulo $\ell^2$ or $\ell^3$.

**Theorem 1, p. 7**, states

\[
\Theta_M\equiv\Theta_{M^\sigma}\pmod\ell
\]

when $\sigma$ has $\ell$-power order. Its displayed orbit proof also works at three, but the conclusion still has modulus three. Taking an order-nine automorphism does not change the displayed modulus to nine or twenty-seven. The main theorem does not apply to a divided difference of two theta series and supplies no filtration bound for $H$.

## Actual orbit bound

The following is the existing elementary input, included to make the missing precision explicit. Put $F=L^{\nu^3}=B(3)$. A vector outside $F$ has a nine-element orbit, so

\[
\Theta_L-\Theta_F\in9\mathbb Z[[q]].
\]

If $3\nmid m$, the coefficient $N_m/9$ counts those orbits in the half-norm-$m$ shell. Divisibility of an orbit count by three does not follow from knowing that each orbit has nine elements. The frozen shell result requires only the weighted cancellation

\[
\sum_{b=0}^{\lfloor(n-1)/3\rfloor}
\frac{N_{n-3b}}9\,p_{8n}(b)=0\quad\text{in }\mathbb F_3,
\]

and does not assume the stronger assertion $27\mid N_m$ for every relevant shell.

The companion has the same embedded $F$. Subtracting the corresponding orbit identities gives $H\in\mathbb Z[[q]]$. These identities prove integrality of $H$ but do not establish the required vanishing modulo three.

## Precise possible upgrade

Here is an algebraic restatement of the missing theorem, derived from the companion conclusion rather than attributed to either source above. Since both lattices have rank $24n$, $H$ is an integral level-one cusp form of weight $12n$. The triangular basis gives

\[
H=\sum_{i=1}^{n}a_iE_4^{3(n-i)}\Delta^i,
\qquad a_i\in\mathbb Z.
\]

Indeed, successive subtraction of the basis elements, whose leading terms are $q^i$, determines integral coefficients; the usual dimension bound exhausts the cusp space. Dividing by $\Delta^n$ gives the exact identity

\[
\frac{P_L(j)-P_{L_{\mathrm a}}(j)}9
=\sum_{i=1}^{n}a_i j^{n-i}.
\]

Consequently the required constant-coefficient transfer is precisely

\[
27\mid P_L(0)-P_{L_{\mathrm a}}(0)
\quad\Longleftrightarrow\quad
3\mid a_n.
\]

As $E_4\equiv1\pmod3$,

\[
\overline H=\sum_{i=1}^{n}\overline{a_i}\,\overline\Delta^{\,i}.
\]

The powers of $\overline\Delta$ are linearly independent over $\mathbb F_3$, since their leading terms have distinct degrees. A theorem forcing this polynomial to have degree less than $n$ would therefore suffice. This formulation asks for control of the theta difference after division by nine; ordinary reduction of either theta series modulo three loses exactly that information. No such degree bound was verified in the present source check.

## Scope

The independent [source audit](bridge-theta-congruence-source-audit-2026-10-06.md) records exact additional checks of Schulze-Pillot, Serre, Böcherer–Nagaoka, Böcherer–Kikuta, and Hentschel–Nebe. Its separate derivation agrees with the coefficient criterion above. It includes a higher-power level-approximation theorem, but that theorem neither selects the companion as the approximating form nor supplies the missing degree bound. The author read that audit and the complete saved text of this note.

The search also located the bibliographic record of Dummigan–Tiep, *Congruences for Certain Theta Series*, J. Number Theory **71** (1998), 86–105, [DOI](https://doi.org/10.1006/jnth.1998.2234). The primary full text could not be retrieved during this bounded check. No theorem from that paper is invoked, and secondary quotations were not used to infer a higher-power result.

The check stops here as requested. No canonical summary, frozen proof, or predecessor certificate was changed or rerun.
