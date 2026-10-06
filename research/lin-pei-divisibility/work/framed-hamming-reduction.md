# Hamming frame reduction

Every weight-eight support can be removed by changing the Ising frame inside the given holomorphic framed VOA. The new support code is a hyperplane of the old code after the coordinate identification specified below. At central charge $24n$, the existence of any such support consequently implies $6\mid\dim V_n$. The proof keeps the actual sector and every outside coset; it does not extend a code-subalgebra automorphism to the whole VOA.

Status: the full all-octad statement, exact hyperplane proof, and six-divisibility consequence passed a separate [complete saved-file review](../msg/framed-hamming-generalization-review-2026-10-06-u16.md) on 2026-10-06 without correction. The multiplicity-one precursor had already passed an [independent audit](../msg/framed-hamming-reduction-review-2026-10-06-u16.md) and [supervising review](../msg/framed-hamming-supervisor-review-2026-10-06.md). The general statement uses the previously reviewed [local Hamming completion](frame-rigidity.md#removing-every-octad); the initial source audit is recorded in [the structural reply](../msg/framed-hamming-switch-reply-2026-10-06-trace-review.md).

## Statement

Let $V$ be a strongly rational holomorphic framed VOA, with ordered frame $F=(e_1,\ldots,e_N)$ and structure codes $(C,D)$, where $C=D^\perp$. In the [problem](../input/problem.md), $N=48n$; the structural argument does not need that specialization. Suppose $\beta\in D$ has weight eight. Put $I=\operatorname{supp}\beta$ and $J=I^c$. No restriction on its constituent multiplicity is imposed.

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

The standard frame input is [Dong–Griess–Höhn, *Framed vertex operator algebras, codes and the moonshine module*, Proposition 2.5(1)–(2), Proposition 2.14 and Theorem 2.19](https://arxiv.org/html/q-alg/9707008): distinct support sectors are inequivalent irreducible modules over the zero-support algebra, their products respect addition of support, $D$ is triply even, and holomorphicity gives $C=D^\perp$.

[Lam–Sakuma–Yamauchi, *Ising vectors and automorphism groups of commutant subalgebras related to root systems*, Proposition 3.5, printed page 604](https://www.ncts.ncku.edu.tw/math/files/paper/2007-01-03.pdf), gives the three frames of $V_{H_8}$ and their permutation by sigma involutions. Its Lemma 3.10 and proof, printed page 606, identify the local criterion: a new Hamming Ising vector has trivial tau action on the ordinary local coset module $V_{H_8+a}$ exactly when $a$ is even. The proof invokes Miyamoto's Hamming-module theorem. Proposition 3.11 is not needed as a global black box here.

The actual module change is stated in [Miyamoto, *A new construction of the moonshine vertex operator algebra over the real number field*, Theorem 3.16 and Lemma 3.18, printed pages 557–558](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n2-p02.pdf). The full-support modules are $H(1/16,\chi)$, with $\chi\in\mathbb F_2^8/H_8$, and underlying old-frame module $L(1/2,1/16)^{\otimes8}$. A local frame-permuting automorphism cycles an ordinary odd coset module and two representatives of the full-support family. Old-frame sign automorphisms supply the remaining characters. Thus each full-support module becomes an ordinary odd coset module for one of the two other frames. These statements complexify and require no real or positive form on the ambient $V$.

For an explicit complex-module restatement, [Yamauchi's thesis, Proposition 7.3.13, printed page 104](https://www.math.twcu.ac.jp/~yamauchi/math/phd/myphd.pdf), says that for every $H(1/16,\chi)$ there is a local automorphism whose conjugate module is $V_{H_8+\gamma}$ with $\gamma$ odd. Theorem 7.3.15 also records the fusion rule $V_{H_8+a}\boxtimes H(1/16,\chi)=H(1/16,\chi+a)$.

## Actual local subalgebra

Binary duality gives $C_I=(D|_I)^\perp$ inside $\mathbb F_2^I$, where $C_I$ consists of codewords supported entirely on $I$, identified with their restriction to $I$. Since $D$ is triply even, every restriction $\alpha|_I$ has weight divisible by four:

\[
2\operatorname{wt}(\alpha|_I)
=\operatorname{wt}(\alpha)+\operatorname{wt}(\beta)
-\operatorname{wt}(\alpha+\beta)\in8\mathbb Z.
\]

Thus $D|_I$ is doubly even, and it contains $\mathbf1_I$ because $\beta\in D$. The Type II completion theorem, [Lam–Yamauchi, Theorem 5.3](https://arxiv.org/html/math/0605176), supplies a doubly even self-dual code $H$ containing $D|_I$. This is the completion already checked in [frame rigidity](frame-rigidity.md#removing-every-octad). The unique Type II code of length eight is the Hamming code. Taking orthogonal complements gives

\[
D|_I\subset H=H^\perp\subset(D|_I)^\perp=C_I,
\qquad H\cong H_8.
\tag{3}
\]

The code $C_I$ may be larger than $H$. The inclusion in (3) supplies the actual local subalgebra

\[
B=V_H\subset V_C,
\qquad B\cong V_{H_8},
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

Choose any actual outside tensor constituent $X$ of $V^\beta$ and consider its local multiplicity space as a $B$-module. Its restriction to the old local tensor frame is a positive finite number of copies of $L(1/2,1/16)^{\otimes8}$. Rationality of the Hamming code VOA decomposes this local space into irreducible $B$-modules. Each has full old local support and hence is one of the modules $H(1/16,\chi)$ classified above. Choosing one irreducible summand gives an actual inclusion

\[
H(1/16,\chi)\otimes X\subset V^\beta.
\tag{5}
\]

The primary local theorem supplies an alternative local frame for which the first factor in (5) is an ordinary odd coset module. The outside factor $X$ already has only $0$ and $1/2$ labels because the old support is exactly $I$. Consequently (5) contains a nonzero constituent with support zero for the resulting global frame $F'$.

Every constituent of $V_C$ has support zero for $F'$, by the preceding section. Ising fusion with such constituents preserves each $1/16$ support. Hence the sum of the new-support-zero constituents of $V^\beta$ is a nonzero $V_C$-submodule. The actual sector $V^\beta$ is irreducible over $V_C$, so this submodule is all of $V^\beta$.

This is the key step retaining every actual outside coset and every local multiplicity. It does not assume that the local module is the same for different outside labels or that its restriction to $B$ is multiplicity-free. Even if several local characters occur over an outside label, the actual $V_C$ action and irreducibility force the same zero-support conclusion throughout. No character-equivalent module is substituted for the actual sector.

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

The independently derived [integral-module coordinate proof](../msg/framed-hamming-code-inclusion-reply-2026-10-06-a.md#coordinate-permutation) corroborates this identification. It uses the fusion group of the eight integral Hamming modules and the coordinate action of $\operatorname{GL}(3,2)$ on $\operatorname{Even}_8/H_8$, rather than an automorphism of the ambient VOA.

## Critical arithmetic

Now specialize to central charge $24n$. If one actual frame has a weight-eight support, apply the reduction above. The same VOA with its new frame has support code $D'$, which is properly contained in the old triply even code $D$ of length $48n$.

The passed [proper-supercode parity theorem](code-nonmaximal-parity.md#result) therefore applies to this actual new presentation and gives

\[
\boxed{D\text{ contains a weight-eight word}
\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{8}
\]

The conformal vector and VOA have not changed, so the critical coefficient is the original $\dim V_n$. Only one lowering step is needed for this deduction. No bound on $\dim D$ or on the octad multiplicity is required. Six-divisibility supplies the full Lin–Pei target when $n$ is even. It does not by itself supply the additional factor of two needed when $n$ is odd.

## Consequence and limit

Under this coordinate identification, the fourfold intersection tensor for $D'$ is literally the restriction of the old tensor to the hyperplane $D'\subset D$. Thus its contracted forms can be compared by restriction. Equation (2) is an explicit hyperplane description once the actual new coset $\delta+C$ is read from the chosen local module and an outside constituent.

Repeated application terminates because the support-code dimension drops at each step. Therefore a frame minimizing that dimension has no weight-eight support at all. This does not remove multiplicity-one supports of larger weight. A universal critical-evenness proof still needs to handle VOAs for which the available support code is octad-free and has no proper triply even supercode; the odd-parameter target additionally needs divisibility by four.

The positive conclusion here is a structural proof for the given VOA and its actual modules. It is not an orbifold replacement, does not assume a global triality symmetry, and does not identify actual extension data from a character polynomial.
