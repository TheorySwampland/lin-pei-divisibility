# Framed character route

The full entry and problem were read on 2026-09-29. The proposed theorem concerns actual strongly rational holomorphic VOAs of central charge $24n$. This note proves an obstruction to a character-only approach; it does **not** construct a VOA counterexample or prove the conjecture for all framed VOAs.

## Result

There is a homogeneous degree-48 polynomial with nonnegative integral coefficients in the three Ising characters which is invariant under the Ising modular representation, has vacuum multiplicity one, has the same $c^0$ code weight enumerator as a frame of $V_{E_8}^{\otimes3}$, and evaluates to $j+1$. Its constant coefficient is $745\equiv1\pmod {12}$.

Thus modular invariance, integral nonnegative **symmetrized** Ising multiplicities, vacuum normalization, and even this particular valid code weight enumerator do not imply Lin–Pei divisibility. The full unsymmetrized module decomposition and extension constraints retain information absent from these conditions.

## Derivation

Write $a,b,c$ for the irreducible $c=1/2$ Virasoro characters of highest weights $0,1/2,1/16$, respectively; the letter $c$ in the polynomial is a variable, not the central charge. Their modular matrices are

\[
S=\begin{pmatrix}
\tfrac12&\tfrac12&\tfrac1{\sqrt2}\\
\tfrac12&\tfrac12&-\tfrac1{\sqrt2}\\
\tfrac1{\sqrt2}&-\tfrac1{\sqrt2}&0
\end{pmatrix},\qquad
T=e^{-2\pi i/48}\operatorname{diag}(1,-1,e^{2\pi i/16}).
\]

These matrices and the $E_8$ frame polynomial used below appear in the section on frames of $V_{E_8}$ in [Dong–Griess–Höhn, arXiv:q-alg/9707008](https://arxiv.org/abs/q-alg/9707008). The source was checked directly from the arXiv TeX download.

Set

\[
x=a+b,\qquad y=a-b,\qquad z=\sqrt2c,\qquad
D=c(a^2-b^2)=\frac{xyz}{\sqrt2}.
\]

Under $S$, $x$ is fixed and $y,z$ are interchanged, so $D$ is fixed. Under $T$, put $\kappa=e^{-\pi i/24}$ and $\zeta=e^{\pi i/8}$. Then

\[
(x,y,z)\longmapsto(\kappa y,\kappa x,\kappa\zeta z),\qquad
\kappa^3\zeta=1.
\]

Consequently $D$ is an integral cubic invariant. The standard theta descriptions of the Ising characters give

\[
x=\sqrt{\theta_3/\eta},\qquad
y=\sqrt{\theta_4/\eta},\qquad
z=\sqrt{\theta_2/\eta}.
\]

Jacobi's identity $\theta_2\theta_3\theta_4=2\eta^3$, with the signs fixed by the leading $q$-coefficients, now gives $D(a(\tau),b(\tau),c(\tau))=1$.

Define

\[
A=\frac{(a+b)^{16}+(a-b)^{16}}2,\qquad
P=A+128c^{16}=\frac{x^{16}+y^{16}+z^{16}}2.
\]

This is the polynomial of the $\Gamma$ frame of $V_{E_8}$ in Dong–Griess–Höhn. Directly, $S(P)=P$ and $T(P)=e^{-2\pi i/3}P$, so $P^3$ is invariant. Consider

\[
Q=P^3+D^{16}.
\]

Both summands have degree 48 and are invariant. Since $P$ evaluates to the $E_8$ lattice character $E_4/\eta^8$, the specialization is

\[
Q(a(\tau),b(\tau),c(\tau))=\frac{E_4^3}{\eta^{24}}+1=j(\tau)+1.
\]

It remains to check the possibly negative coefficients contributed by $D^{16}$. The only affected slice is $c^{16}$, where the polynomial is

\[
384A^2+(a^2-b^2)^{16}.
\]

The coefficient of $a^{32-2k}b^{2k}c^{16}$, for $0\le k\le16$, is

\[
u_k=192\binom{32}{2k}+193(-1)^k\binom{16}{k}.
\]

For even $k$ this is positive. For odd $k$, necessarily $1\le k\le15$, Vandermonde's identity gives

\[
\binom{32}{2k}\ge\binom{16}{k}^{\!2}\ge16\binom{16}{k},
\]

and hence $u_k>0$. All other coefficients come unchanged from $P^3$, so $Q$ has nonnegative integral coefficients. Its $a^{48}$ coefficient is one. Moreover

\[
Q(a,b,0)=A^3,\qquad Q(1,1,0)=2^{45}.
\]

Here $A^3$ is the weight enumerator of the direct sum of three length-16 even-weight binary codes. The character constant can also be checked without theta identities: only the $a^{46}b^2$ and $a^{32}c^{16}$ monomials contribute at conformal weight one. Their coefficients are $360$ and $385$, giving $745$. The vacuum Ising module has no degree-one state.

## Verification

An exact integer calculation with `uv run python` checked the affected coefficient slice:

```text
[385, 92144, 6927480, 173880784, 2019864860,
 12385507056, 43353770824, 90513427280, 115409918790,
 90513427280, 43353770824, 12385507056, 2019864860,
 173880784, 6927480, 92144, 385]
```

Every entry agrees with the displayed formula; the minimum is 385. The algebraic proof above does not depend on this finite computation.

The independent `verify_polynomial` agent rederived the modular transformations and theta specialization and expanded all 52 nonzero monomials. It verified positive integer coefficients, homogeneous degree 48, integral conformal weight $b/2+c/16$ for each monomial, vacuum coefficient one, and weight-one coefficient 745. Its audit passed on 2026-09-29.

## Scope of the topological source

[Ganter–Laures, *Codes, Vertex Operators and Topological Modular Forms*, arXiv:2103.13636](https://arxiv.org/abs/2103.13636), Theorem 5.4, concerns representation rings of particular Eisenstein lattice VOAs, with coefficients in $\mathbb Z[\zeta_p,1/p]$, and their partition functions as modular forms with level. The source's later corollary gives a lift for modules associated to self-dual ternary codes. Neither statement supplies a TMF class for an arbitrary framed VOA or an arbitrary strongly rational holomorphic VOA. In particular, the integral divisibility at the primes 2 and 3 cannot be inferred merely by invoking its representation-ring comparison.

## Remaining route

A framed-VOA proof must use additional structure, such as the individual Ising tensor factors, compatible binary structure codes, actual irreducible code-VOA modules and their multiplicities, and extension data. The formal polynomial $Q$ is a useful check: any proposed criterion that accepts $Q$ cannot alone prove the desired divisibility. Determining the image of actual framed VOA extensions in the character ring remains open in this route record.
