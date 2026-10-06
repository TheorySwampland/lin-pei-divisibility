# Hamming frame switch on the actual sector

The candidate in [the question](framed-hamming-switch-question-2026-10-06.md) is valid, including the hyperplane conclusion after a specified coordinate identification. The required change is a change of Ising frame inside the given VOA. It does not require extending an automorphism of the code subalgebra to the whole VOA.

## Statement

Let $V$ be an actual strongly rational holomorphic framed VOA, with ordered frame $F=(e_1,\ldots,e_N)$ and structure codes $(C,D)$, where $C=D^\perp$. Suppose $\beta\in D$ has weight eight and multiplicity exponent zero. Put $I=\operatorname{supp}\beta$ and $J=I^c$.

There is another ordered frame $F'$ in the same $V$, differing from $F$ only on $I$, for which

\[
V^{0,F'}=V_C\oplus V^\beta.
\tag{1}
\]

The local coordinates can be ordered so that the original actual subalgebra $V_C$, when described using $F'$, still has code $C$. In those coordinates there is an even word $\delta\notin C$ such that

\[
C'=C+\langle\delta\rangle,
\qquad
D'=D\cap\delta^\perp,
\qquad
\langle\beta,\delta\rangle=1.
\tag{2}
\]

In particular, $\dim D'=\dim D-1$ and $\beta\notin D'$. The word $\delta+C$ is the actual ordinary code-module coset of $V^\beta$ in the new frame; it is not determined by the old support code alone.

## Primary local input

[Lam–Sakuma–Yamauchi, *Ising vectors and automorphism groups of commutant subalgebras related to root systems*, Proposition 3.5](https://www.ncts.ncku.edu.tw/math/files/paper/2007-01-03.pdf), gives the three frames of $V_{H_8}$ and their permutation by sigma involutions. Its Lemma 3.10 and proof identify the local criterion: a new Hamming Ising vector has trivial tau action on the ordinary local coset module $V_{H_8+a}$ exactly when $a$ is even. The proof invokes Miyamoto's Hamming-module theorem. Proposition 3.11 is not needed as a global black box here.

The actual module change is stated in [Miyamoto, *A new construction of the moonshine vertex operator algebra over the real number field*, Theorem 3.16 and Lemma 3.18, printed pages 557–558](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n2-p02.pdf). The full-support modules are $H(1/16,\chi)$, with $\chi\in\mathbb F_2^8/H_8$, and underlying old-frame module $L(1/2,1/16)^{\otimes8}$. A local frame-permuting automorphism cycles an ordinary odd coset module and two representatives of the full-support family. Old-frame sign automorphisms supply the remaining characters. Thus each full-support module becomes an ordinary odd coset module for one of the two other frames. These statements complexify and require no real or positive form on the ambient $V$.

For an explicit complex-module restatement, [Yamauchi's thesis, Proposition 7.3.13, printed page 104](https://www.math.twcu.ac.jp/~yamauchi/math/phd/myphd.pdf), says that for every $H(1/16,\chi)$ there is a local automorphism whose conjugate module is $V_{H_8+\gamma}$ with $\gamma$ odd. Theorem 7.3.15 also records the fusion rule $V_{H_8+a}\boxtimes H(1/16,\chi)=H(1/16,\chi+a)$.

## Actual local subalgebra

The passed supported-code calculation gives

\[
C_I=\beta D\cong H_8.
\tag{3}
\]

Here $C_I$ means codewords supported entirely on $I$, identified with their restriction to $I$. Thus the actual $V_C$ contains the actual local subalgebra

\[
B=V_{C_I}\cong V_{H_8},
\]

with conformal vector $\sum_{i\in I}e_i$. All its fields commute with the outside frame. Replacing its frame by any of the three local Hamming frames therefore produces an actual full Ising frame of $V$.

The assumption $\beta\in D=C^\perp$ gives

\[
\operatorname{wt}(c|_I)\equiv\langle c,\beta\rangle=0\pmod2
\qquad(c\in C).
\tag{4}
\]

As a module for $B$ and the unchanged outside tensor frame, $V_C$ decomposes into actual local ordinary coset modules $V_{H_8+a}$, with every $a$ even by (4). Therefore every vector of either alternative local Hamming frame is of sigma type on $V_C$.

This last argument uses the local coset criterion itself, not an application of the full statement of Lemma 3.10 outside its stated no-weight-two hypothesis. Its proof makes clear that the local criterion has no hypothesis on weight-two words elsewhere in $C$.

## One constituent determines the whole sector

Choose any actual outside tensor constituent $X$ of $V^\beta$. The multiplicity-one assumption says that its corresponding local $B$-module is one irreducible $H(1/16,\chi)$, so there is an actual summand

\[
H(1/16,\chi)\otimes X\subset V^\beta.
\tag{5}
\]

The primary local theorem supplies an alternative local frame for which the first factor in (5) is an ordinary odd coset module. The outside factor $X$ already has only $0$ and $1/2$ labels because the old support is exactly $I$. Consequently (5) contains a nonzero constituent with support zero for the resulting global frame $F'$.

Every constituent of $V_C$ has support zero for $F'$, by the preceding section. Ising fusion with such constituents preserves each $1/16$ support. Hence the sum of the new-support-zero constituents of $V^\beta$ is a nonzero $V_C$-submodule. The actual sector $V^\beta$ is irreducible over $V_C$, so this submodule is all of $V^\beta$.

This is the key step retaining every actual outside coset. It does not assume that the local module is the same for different outside labels, or replace the sector by a character-equivalent module. Even if the local characters vary across the old outside orbit, the actual $V_C$ action and irreducibility force the same zero-support conclusion throughout.

## Exact new zero-support algebra

For each new frame vector $f$, its global tau involution fixes $V_C$ pointwise. It consequently acts $V_C$-linearly on $V$. The old sectors $V^\alpha$ are mutually inequivalent irreducible $V_C$-modules, each occurring once, so this involution preserves every old sector and acts there by a scalar. Thus every old sector has one definite new support.

The outside coordinates were unchanged. An old sector can have new support zero only if its old support is contained in $I$. Since $D$ is triply even and $|I|=8$, the only such words are $0$ and $\beta$. Both sectors have just been proved to have new support zero. This proves (1), including equality rather than mere containment.

Equivalently, if $f:D\to D'$ sends an old sector to its new support, then $f$ is linear by the nonzero products of the actual $D$-graded extension, and

\[
\ker f=\langle\beta\rangle.
\tag{6}
\]

The map $f$ should not be confused with the inclusion of the new binary code in the old one constructed next. The former describes how the actual sectors change; the latter uses the new ordered coordinate presentation.

## Coordinate identification and hyperplane

The three local Hamming frames are permuted by sigma involutions of their Ising vectors. All these local vectors are sigma type on $V_C$, as proved above. Their sigma involutions therefore exist as automorphisms of the actual $V_C$, and restrict to the corresponding local Hamming automorphisms. They fix every outside frame vector. A suitable product gives

\[
\rho\in\operatorname{Aut}(V_C),
\qquad
\rho(F)=F',
\qquad
\rho(e_j)=e_j\quad(j\in J).
\tag{7}
\]

Order the new local coordinates using $f_i=\rho(e_i)$. The decomposition of $V_C$ with respect to $F'$ now has exactly the same binary code $C$ as its old decomposition: apply $\rho$ to each actual old-frame tensor summand.

By (1), the new code VOA consists of this $V_C$ and the irreducible ordinary code module $V^\beta$. Therefore that module has one coset $\delta+C$, and the code of the full zero-support algebra is $C'=C\cup(\delta+C)$. The ambient VOA is integrally graded, so $\delta$ is even.

The local module in (5), when expressed in $F'$, is an odd local coset. Thus one actual constituent of $V^\beta$ has odd $I$-restriction. All elements of $C$ have even $I$-restriction by (4), so

\[
\langle\beta,\delta\rangle=\operatorname{wt}(\delta|_I)\bmod2=1.
\]

Holomorphic code duality for the actual new frame gives

\[
D'=(C')^\perp=C^\perp\cap\delta^\perp=D\cap\delta^\perp.
\]

This proves all of (2). No step requires $\rho$ to extend to an automorphism of $V$. Its only role is to identify the binary code of the unchanged actual subalgebra $V_C$ in the new coordinates. The new frame itself is already inside $V$.

## Consequence and limit

Under this coordinate identification, the fourfold intersection tensor for $D'$ is literally the restriction of the old tensor to the hyperplane $D'\subset D$. Thus its contracted forms can be compared by restriction. Equation (2) is an explicit hyperplane description once the actual new coset $\delta+C$ is read from the chosen local module and an outside constituent.

Repeated application terminates because the support-code dimension drops at each step. Therefore a frame minimizing that dimension has no multiplicity-one support of weight eight. This does not remove multiplicity-one supports of larger weight. Any resulting arithmetic conclusion must still handle those supports and the new zero-support code count.

The positive conclusion here is a structural proof for the given VOA and its actual modules. It is not an orbifold replacement, does not assume a global triality symmetry, and does not identify actual extension data from a character polynomial.
