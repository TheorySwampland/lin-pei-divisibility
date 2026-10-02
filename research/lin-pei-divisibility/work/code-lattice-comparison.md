# Code comparison with a common lattice

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. The [complete relative-family construction](framed-sign.md#complete-relative-family) already gives a quadratic fusion space for all modules of the code VOA of an actual holomorphic framed VOA. This note uses that established structure to construct a common fixed subalgebra with an actual lattice VOA and to identify small subspaces whose completion supplies an affine current. These are structural comparison results; they do not prove the remaining framed divisibility statement.

## Actual quadratic space

Fix an actual strongly rational holomorphic framed VOA

\[
V=\bigoplus_{\beta\in D}V^\beta,
\qquad C=D^\perp,\qquad r=48n,\qquad s=\dim D.
\]

Its code subVOA is $U=V_C$. Write $\lambda_\beta=[V^\beta]$ and

\[
\psi(\gamma+C)=[M_C(0,\gamma)],\qquad
S=\psi(\mathbb F_2^r/C),\qquad
L=\{\lambda_\beta:\beta\in D\}.
\]

All irreducible $U$-modules are self-dual simple currents. One source check is [Lam–Yamauchi, arXiv:math/0605176v3, Theorem 5.5, Proposition 4.11, and Corollary 4.18](https://arxiv.org/abs/math/0605176v3): for every $\beta\in D$, the code $C_\beta$ contains a doubly even self-dual subcode. This makes every module with that support a simple current, and the dual-module correction can be chosen zero. Equivalently, fuse any irreducible module of support $\beta$ with the actual simple current $V^\beta$; the result has support zero and is a code-coset module.

Consequently every irreducible module occurs uniquely as

\[
W_{\beta,\gamma}=V^\beta\boxtimes_U M_C(0,\gamma),
\qquad
A=L\oplus S\cong D\oplus(\mathbb F_2^r/C).
\tag{1}
\]

Here $\dim A=2s$, and addition is the actual fusion product. Define $q_A$ as twice the conformal weight modulo two. The coset-fusion weight shift, given in the printed Lemma 4.14 of the same source, yields

\[
q_A(\beta,\gamma)=\operatorname{wt}(\gamma)+\langle\beta,\gamma\rangle
=\langle\mathbf1+\beta,\gamma\rangle,
\tag{2}
\]

and hence

\[
b_A((\beta,\gamma),(\beta',\gamma'))
=\langle\beta,\gamma'\rangle+\langle\beta',\gamma\rangle.
\tag{3}
\]

The pairing between $D$ and $\mathbb F_2^r/C$ is perfect. Thus $A$ is nondegenerate, and the singular subspace $L$ of dimension $s$ makes it plus type. The subgroup $S$ is polar-isotropic, but $q_A|_S$ is the nonzero parity functional; $S$ is not totally singular.

The coordinate $\gamma$ in (1)--(3) measures fusion relative to the actual original sector $V^\beta$. Raw code-module labels $M_C(\beta,\gamma;\iota)$ can differ by a $\beta$-dependent offset. The original extension data have not been removed by this choice of coordinates.

Every nonvacuum module has positive conformal weight. Nonzero support contributes at least $|\beta|/16\ge1/2$; a nonzero support-zero coset contributes its positive minimum weight divided by two. The code VOA is strongly rational. Therefore [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/abs/1507.08142) realizes every maximal totally singular $K\subset A$ as an actual strongly rational holomorphic extension

\[
V(K)=\bigoplus_{a\in K}W_a.
\tag{4}
\]

All characters in (4) are fixed module characters of the same actual $U$. These comparisons retain its Ising frame but can have larger zero-support code $C'\supseteq C$ and smaller support code $D'\subseteq D$. Only the subspaces transverse to $S$ retain the original pair $(C,D)$.

## Canonical lattice comparison

Let

\[
P_0=\psi(\operatorname{Even}_r/C),\qquad
z=\lambda_{\mathbf1}.
\tag{5}
\]

Then $P_0$ is totally singular of dimension $s-1$, and $z$ is nonzero and singular. Equations (2)--(3) give

\[
z^\perp=L\oplus P_0,\qquad
L_{\mathrm{lat}}=P_0\oplus\langle z\rangle,
\qquad L\cap L_{\mathrm{lat}}=\langle z\rangle.
\tag{6}
\]

In particular, $L_{\mathrm{lat}}$ is maximal totally singular. The extension by $P_0$ is precisely the code VOA of $\operatorname{Even}_r$, since the union of its code cosets is that even-weight code. The [source-checked lattice endpoint](framed-orbifold.md#lattice-endpoint) identifies it with

\[
V_{\operatorname{Even}_r}\cong V_{D_{r/2}}=V_{D_{24n}}.
\]

This lattice VOA has vacuum, vector, and two spinor modules. The vector module has lowest conformal weight $1/2$, and the spinor modules have lowest conformal weight $3n$. A holomorphic extension must adjoin a spinor. Therefore every maximal singular extension containing $P_0$ is an actual lattice VOA

\[
V_{D_{24n}^{+}},\qquad 24\mid\dim V(K)_n.
\tag{7}
\]

There are exactly two such maximal singular subspaces, since $P_0^\perp/P_0$ is a hyperbolic plane. The corresponding spinor overlattices are isometric. This is an actual extension argument, with no claim that an arbitrary isometry of $A$ lifts to a VOA automorphism.

## Common fixed subalgebra

The original VOA contains the actual subextension

\[
B=U\oplus V^{\mathbf1}.
\tag{8}
\]

Let $W=V(L_{\mathrm{lat}})\cong V_{D_{24n}^{+}}$. Its subextension on $\langle z\rangle$ can be identified with this same $B$ over $U$. Indeed, after identifying the $z$-modules, their nonzero $z\times z\to0$ intertwining operators differ by one scalar. Rescaling the $z$-summand by a square root makes the multiplications agree. Thus this identification preserves the given algebra $B$, rather than only its character.

The grading automorphisms give a faithful group

\[
G=\operatorname{Hom}(L_{\mathrm{lat}}/\langle z\rangle,\{\pm1\})
\cong\mathbb F_2^{s-1}
\]

acting on the actual lattice VOA $W$, with

\[
\boxed{W^G=B.}
\tag{9}
\]

The fixed algebra consists exactly of the two labels $0,z$. For $s=1$, the group is trivial and the original VOA is already this lattice VOA.

The module statement in the proof of van Ekeren–Möller–Scheithauer, Theorem 4.2, identifies the irreducible $B$-modules with

\[
A_B=z^\perp/\langle z\rangle.
\tag{10}
\]

Their underlying $U$-modules are $W_a\oplus W_{a+z}$. The two subspaces

\[
L/\langle z\rangle,\qquad
L_{\mathrm{lat}}/\langle z\rangle
\]

are complementary maximal totally singular subspaces of this nondegenerate space of dimension $2(s-1)$. The first recovers the original $V$, with its actual summands $V^\beta\oplus V^{\beta+\mathbf1}$ and multiplication; the second recovers $W$.

Thus every holomorphic framed VOA has a common pointed fixed subalgebra with a $D_{24n}^{+}$ lattice VOA under a verified elementary abelian action. Equation (9) is stronger information than merely a sequence of reversible involutions. It does not assert a cyclic orbifold presentation or a new arithmetic transfer theorem.

## Small current comparison

For three distinct frame coordinates $i,j,k$, let

\[
Q_{ijk}=\operatorname{span}_{\mathbb F_2}
\{\psi(e_i+e_j),\psi(e_j+e_k)\}\subseteq P_0.
\tag{11}
\]

If a maximal singular space $K\subset A$ contains $Q_{ijk}$, then

\[
\boxed{12\mid\dim V(K)_n.}
\tag{12}
\]

To prove this, its actual zero-support algebra contains the code enlargement

\[
C+\langle e_i+e_j,e_j+e_k\rangle.
\]

It therefore contains the even-weight code VOA on those three coordinates, tensor the vacuum on the others. This is the even part of three free fermions. Its three weight-one pair products generate an affine $A_1$ at level two, with coroot pairing four. The [reviewed three-fermion current calculation](paired-fermion.md#triangle-current) and the integral current trace identity then prove (12).

No independence assumption on the displayed generators of $Q_{ijk}$ is needed for this conclusion. Its dimension can be zero, one, or two. A collapsed coset is already in $C$, and all three required pair words still occur in the enlarged code. If $Q_{ijk}=0$, every extension in (4), including the original $V$, already contains the current algebra.

## Full character input

The full module characters are explicit, with the original extension data retained. Let $a,b,c$ be the normalized Ising characters of highest weights $0,1/2,1/16$. For $\beta\in D$, put

\[
I=\operatorname{supp}\beta,\quad t=|I|,\quad
u=\operatorname{rank}(D\longrightarrow\mathbb F_2^I),\quad
R_\beta=\operatorname{proj}_{I^c}C.
\]

Choose the actual outside-label coset $\rho_\beta+R_\beta$ of $V^\beta$, as in the [framed character formula](framed-parity.md#fourier-expansion-of-an-actual-sector). Coset fusion gives

\[
\boxed{
\chi_{\beta,\gamma}
=2^{t/2-u}c^t
\sum_{v\in\rho_\beta+\gamma|_{I^c}+R_\beta}
a^{r-t-|v|}b^{|v|}.}
\tag{13}
\]

This is an integer character identity. A doubly even self-dual $H\subset C_\beta$ has dimension $t/2$, while $\dim C_\beta=t-u$. The induced module decomposition in Lam–Yamauchi, Theorem 4.3 and printed Corollary 4.8, gives multiplicity $[C_\beta:H]=2^{t/2-u}$ for each outside label. The fusion shift changes only its outside coset. For $\beta=0$, (13) is the ordinary coset enumerator. For $\beta=\mathbf1$, it is $2^{r/2-s}c^r$, independent of $\gamma$.

For every actual comparison (4), its critical dimension is exactly

\[
\dim V(K)_n=\operatorname{CT}\sum_{(\beta,\gamma)\in K}\chi_{\beta,\gamma}.
\tag{14}
\]

There is also a natural exact invariance. For $\beta\ne0$, define

\[
H_\beta=\psi\bigl(\{\eta\in\mathbb F_2^I:\operatorname{wt}\eta\text{ is even}\}\bigr).
\]

This is singular of dimension $u-1$. The function equal to $\chi_{\beta,\gamma}$ on support $\beta$ and zero on every other support is supported on $H_\beta^\perp$ and invariant under translation by $H_\beta$. Orthogonality follows from $\langle\beta,\eta\rangle=\operatorname{wt}\eta=0$ modulo two, and invariance follows directly from (13), since $\eta|_{I^c}=0$.

This invariance has an orientation limitation. The integer partial quotient operator using $H_\beta$ inserts a transverse dual subspace, whereas the current and lattice criteria (7) and (12) concern subspaces inside the ordinary-coset group $S$. Completing instead on $Q_{ijk}$ can supply the known current, but requires control of invariance under a transverse dual subspace. The [pointed character quotient](pointed-character-quotient.md) records the general operator requirement. Neither the complete pointed presentation nor (13) makes that arithmetic condition automatic.

## Character of the lattice action

The actual group in (9) has explicit individual twining characters. Identify $G$ with $D/\langle\mathbf1\rangle$ by the pairing with $P_0$. A class represented by $\beta$ acts on the $\psi(\gamma)$-summand of $W$ as $(-1)^{\langle\beta,\gamma\rangle}$ and fixes the label $z$. Put

\[
X=a+b,\qquad Y=a-b,\qquad Z=\sqrt2c.
\]

For a nonidentity $g\in G$, choose $\beta\notin\{0,\mathbf1\}$ representing it and put $t=|\beta|$. Then

\[
\boxed{
\operatorname{Tr}_W g\,q^{L_0-n}
=\frac12\left(X^{r-t}Y^t+Y^{r-t}X^t\right).}
\tag{15}
\]

Indeed, summing the ordinary-coset modules gives the signed even-weight enumerator

\[
\sum_{\substack{v\in\mathbb F_2^r\\|v|\text{ even}}}
(-1)^{\langle\beta,v\rangle}a^{r-|v|}b^{|v|},
\]

which is the right side of (15). All modules with support $\mathbf1$ have the same character by (13). Their inserted sum is zero because $\gamma\mapsto(-1)^{\langle\beta,\gamma\rangle}$ is a nontrivial character of $P_0$. Replacing $\beta$ by its complement interchanges the two displayed terms, so the formula is well-defined on $G$.

The Ising modular transformation $S$ fixes $X$ and exchanges $Y,Z$. The normalized twining-to-twisted transformation has scalar one, by [van Ekeren–Möller–Scheithauer, Proposition 5.5](https://arxiv.org/abs/1507.08142). Hence the entire uninserted $g$-twisted lattice-module character is

\[
\boxed{
\operatorname{ch}W(g)
=\frac12\left(X^{r-t}Z^t+Z^{r-t}X^t\right).}
\tag{16}
\]

Its lowest conformal weight is $\min(t,r-t)/16>0$. Both $t$ and $r-t$ are positive multiples of eight, so this weight lies in $\tfrac12\mathbb Z$ and the involution has type zero. These are full twisted-module characters. Recovering the original $V$ still requires its particular $B$-module choices, or equivalently the actual outside cosets in (13); equations (15)--(16) alone do not determine those selected characters or prove their required divisibility.

## Review

An independent reader checked the complete saved structural proof, including the primary module and extension inputs, exact quadratic coordinates, common fixed-algebra construction, current comparison in all three possible dimensions of $Q_{ijk}$, and the character and invariance statements. A second reader independently checked the character multiplicity and invariance. Two readers also checked the added lattice twining and twisted-character formulas, including the modular scalar and the deduction of type zero without assuming twisted positivity. The research lead read the complete final note and its character dependencies, reopened the primary module and extension theorems, and independently rederived the structural and character statements. All reviews passed. The result is structural and uses no finite enumeration or numerical certificate.
