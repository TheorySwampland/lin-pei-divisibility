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

### Internal involution route

A concrete next source check is the claim that every holomorphic framed VOA can be reached from a holomorphic lattice VOA by a sequence of internal $\mathbb Z_2$ orbifold constructions. Lam–Shimakura state this in Remark 5.13 of [*71 holomorphic vertex operator algebras of central charge 24*](https://www.math.sinica.edu.tw/bulletins/20191/2019105.pdf), in their discussion of the general length-$16k$ construction. The directly inspected primary source [Lam–Yamauchi, arXiv:math/0605176, §5](https://arxiv.org/abs/math/0605176) proves the simple-current extension framework and the admissible-code existence theorem (Theorem 5.17 in the downloaded version). The remaining source task is to extract the exact reduction for an arbitrary given framed VOA, with each intermediate holomorphic extension and its involution specified. Existence of one VOA with a prescribed code alone is insufficient for this purpose. A chain of internal involutions must also not be silently replaced by a single elementary abelian group action; the involutions on different intermediate VOAs need not define such an action on the initial lattice VOA.

Even with that reduction established, the missing arithmetic statement is genuinely about **internal** orbifolds. At fixed central charge $24n$ with $3\nmid n$, prove that $3\mid\operatorname{CT}\chi_V$ implies $3\mid\operatorname{CT}\chi_{V^{\mathrm{orb}(g)}}$ for the particular type-zero involutions occurring in the reduction. For a normalized ordinary involution orbifold, writing $Z_{a,b}$ for its four twisted and twining traces, the required new congruence is

\[
\operatorname{CT}(Z_{0,1}+Z_{1,0}+Z_{1,1})\equiv0\pmod3
\]

whenever $\operatorname{CT}Z_{0,0}\equiv0\pmod3$. Division by the group order two is harmless modulo three, but it does not establish this numerator congruence. The permutation-orbifold closure theorem does not control these internal twisted traces. Neither this internal closure statement nor an arbitrary elementary abelian $2$-group version has been proved in this exploration.

For the $2$-primary part, the exact multiplicity $m_I=2^{\dim C_I-|I|/2}$ derived in the next section gives a more direct starting point: separate the support sectors whose multiplicity already supplies the required factor $2^{\max(0,2-v_2(n))}$, and analyze the remaining small-multiplicity sectors using the actual code-module characters and their extension compatibility. This is a precise next calculation, not a claimed divisibility theorem for all framed VOAs.

## Unsymmetrized obstruction

The specified code $C=\operatorname{Even}_{16}^{\oplus3}$ imposes a concrete extra condition that excludes $Q$. This statement specifies the code itself; it does not assume that its weight enumerator determines its equivalence class.

For a holomorphic framed VOA with $r$ Ising factors, let $m_h$ be its complete multiplicity vector, $C$ its binary code of constituents without $1/16$ entries, and $D=C^\perp$ its code of $1/16$ supports. For $I\in D$ set

\[
C_I=\{u\in C:\operatorname{supp}(u)\subseteq I\}.
\]

The proof in Dong–Griess–Höhn, Section 2, of the theorem $D=C^\perp$ establishes more than equality of supports. In their notation, the maps

\[
\pi(a)=e_0,\quad\pi(b)=e_0,\quad\pi(c)=\sqrt2e_1,
\qquad
\theta(a)=e_0,\quad\theta(b)=e_1,\quad\theta(c)=0
\]

satisfy $\pi S=H\theta$, where $H$ is the binary Hadamard matrix. Holomorphicity gives $S^{\otimes r}m=m$, while $\theta^{\otimes r}m=\chi_C$. Consequently,

\[
\pi^{\otimes r}m=H^{\otimes r}\chi_C=|C|\chi_{C^\perp},
\qquad
\sum_{\operatorname{supp}_{1/16}(h)=I}m_h
=\frac{|C|}{2^{|I|/2}}.
\]

Their earlier proposition on $V^I$ says that this sector is irreducible over the code VOA $V_C$. Ising simple-current fusion toggles the $0,1/2$ labels outside $I$ by the projection of $C$ to $I^c$ and fixes the $1/16$ labels. The constituents therefore form one orbit of cardinality $|C|/|C_I|$: the span generated from any constituent by all fields of $V_C$ is a nonzero submodule and must equal $V^I$. The same proposition gives equal multiplicities on this orbit. Its common multiplicity is thus

\[
\boxed{m_I=\frac{|C_I|}{2^{|I|/2}}
=2^{\dim C_I-|I|/2}.}
\]

For $C=\operatorname{Even}_{16}^{\oplus3}$, $D$ is spanned by the three disjoint full-block words. There are exactly three possible supports $I$ of size 16. Each has $\dim C_I=15$, hence $m_I=128$. A support contributes either 0 or 128 to the coefficient of $a^{32}c^{16}$, according to whether its orbit includes the all-zero labels outside $I$. Therefore any actual holomorphic framed extension with this particular code has

\[
[a^{32}c^{16}]P_V\in\{0,128,256,384\},
\]

whereas $[a^{32}c^{16}]Q=385$. This is an explicit code-module obstruction, using information that symmetrization discards.

In fact, the same formula excludes $Q$ for **every** code with weight enumerator $A^3$. That enumerator gives $\dim C=45$. For any 16-element support $I$, restricting the three parity checks defining $C$ to $I$ gives

\[
13\le\dim C_I\le15,
\]

where the upper bound uses that $C$ is even. Hence every nonzero multiplicity contributing to $a^{32}c^{16}$ is one of $32,64,128$, so the total coefficient is divisible by 32. Moreover MacWilliams duality gives

\[
W_{C^\perp}(s,t)=(s^{16}+t^{16})^3,
\]

so there are exactly three possible 16-element supports; the total coefficient is at most 384. Both constraints contradict 385.

Code uniqueness would have been an invalid shortcut. For example, partition the coordinates into blocks of sizes $8,8,8,24$, denoting the first three by $B_1,B_2,B_3$. The code

\[
D'=\langle\mathbf1,\mathbf1_{B_1\cup B_2},
\mathbf1_{B_1\cup B_3}\rangle
\]

has the same weight enumerator as the direct sum of three repetition codes of length 16. Its dual has enumerator $A^3$, but its weight-two graph has component sizes $8,8,8,24$, unlike $\operatorname{Even}_{16}^{\oplus3}$. The argument using dimensions of $C_I$ applies to both.

The independent verification agent checked the multiplicity formula directly against the DGH source, including the implication from irreducibility to a single code-fusion orbit, and independently supplied the divisibility-by-32 argument. This additional audit passed on 2026-09-29. Thus $Q$ is rigorously excluded as an actual framed-VOA decomposition polynomial, while remaining a counterexample to the weaker symmetrized-character conditions stated at the start of this note.
