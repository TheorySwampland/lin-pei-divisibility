# Critical parity of a fixed code

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note combines the actual [triangle generators](code-triangle-character-difference.md), [individual Ising traces](framed-arithmetic.md#ising-trace), and [type-zero involution congruence](involution-route.md) to remove the code-dimension restriction from relative parity transfer. It also identifies the precise remaining obstruction modulo four.

## Result

Let $V,V'$ be actual strongly rational holomorphic framed VOAs of central charge $24n$ with the same structure codes $(C,D)$, with their code algebras identified. Then

\[
\boxed{\dim V_n\equiv\dim V'_n\pmod6.}
\tag{1}
\]

There is no bound on $s=\dim D$. The factor three is already known separately for every framed VOA; the new statement is invariance of parity throughout the actual fixed-code family.

Consequently, one member with even critical dimension proves six-divisibility for every member of its fixed-code family. For $n\equiv2\pmod4$, this transfers the full Lin–Pei target from any known member. For odd $n$, the remaining factor of two is not proved here. No member with even critical dimension is asserted to exist for an arbitrary code.

## Odd coset as an actual orbifold

Start with the actual pointed module space

\[
A=L\oplus S,\qquad
L=\{\lambda_\beta:\beta\in D\},\qquad
S=\{\psi_\gamma:\gamma\in\mathbb F_2^{48n}/C\},
\]

with

\[
q(\lambda_\beta+\psi_\gamma)
=\langle\mathbf1+\beta,\gamma\rangle.
\tag{2}
\]

Take any odd word $\gamma$, and write $J=\psi_\gamma$ for its nonsingular ordinary-coset module. Set

\[
g=\tau_\gamma,\qquad
g|_{V^\beta}=(-1)^{\langle\beta,\gamma\rangle}.
\]

The all-one support belongs to $D$ and pairs oddly with $\gamma$, so $g$ is a nontrivial involution. The actual induction theorem, [Lam–Yamauchi, Corollary 5.8](https://arxiv.org/abs/math/0605176), gives its irreducible twisted module as

\[
V(g)=\bigoplus_{\beta\in D}J\boxtimes_{V_C}V^\beta.
\tag{3}
\]

The monodromy character is $(-1)^{\langle\beta,\gamma\rangle}$; the parity of $\gamma$ does not change that character. Equation (2) shows that the summand in (3) has integer weights precisely when $\langle\beta,\gamma\rangle=1$. All its other summands have half-integer weights. Every summand has positive lowest weight: nonzero support contributes at least $1/2$, while the support-zero summand is the nontrivial odd code coset $J$, whose lowest weight is also at least $1/2$.

Thus this is a positive type-zero involution orbifold. Its standard holomorphic extension is

\[
\begin{aligned}
V^{\operatorname{orb}(g)}
&=\bigoplus_{\langle\beta,\gamma\rangle=0}V^\beta
\ \oplus\!\bigoplus_{\langle\beta,\gamma\rangle=1}
J\boxtimes_{V_C}V^\beta\\
&=V(t_JL),
\end{aligned}
\tag{4}
\]

because the orthogonal transvection is $t_J(x)=x+b(x,J)J$. The established actual extension theorem supplies strong rationality and holomorphicity. Equation (4) also identifies the standard orbifold summand, so its character is the one to which the involution congruence applies. It retains $(C,D)$ because the transvection fixes $S$ and the support projection.

## Unrestricted parity transfer

Put

\[
d=\dim V_n,\qquad d'=\dim V(t_JL)_n,
\qquad e_\gamma=\dim(V_n)^{g=-1}.
\]

The reviewed two-cusp calculation applies to the actual orbifold (4), giving

\[
d'\equiv2d-3e_\gamma\pmod{24}.
\tag{5}
\]

For a frame coordinate $i$, let $a_i$ be the dimension at grade $n$ of the sectors with a $1/16$ label at that coordinate. The individual Ising trace gives

\[
3a_i\equiv d\pmod{24},\qquad 3\mid d.
\tag{6}
\]

On simultaneous eigenspaces, the indicator of an odd number of negative signs is the sum of their indicators modulo two. Hence

\[
e_\gamma\equiv\sum_i\gamma_i a_i
\equiv\operatorname{wt}(\gamma)\,d/3
\equiv d\pmod2,
\tag{7}
\]

using odd weight in the last step. Combining (5) and (7) gives $d'\equiv d\pmod2$.

In particular, parity is preserved by every three-coordinate transvection. The [triangle generation theorem](code-triangle-character-difference.md#triangle-generation) realizes the entire fixed-code character family by these moves and character-ineffective singleton transvections. Repeating the parity congruence proves (1).

This argument uses the full critical eigenspace of $g$. The [actual odd-sector example](code-triangle-sector-counterexample.md) shows why it cannot be replaced by separate parity assertions for its individual support sectors.

## Exact obstruction modulo four

For distinct frame coordinates, define

\[
a_{ij}=\sum_{\substack{\beta\in D\\\beta_i=\beta_j=1}}
\dim(V^\beta)_n,
\qquad
a_{ijk}=\sum_{\substack{\beta\in D\\\beta_i=\beta_j=\beta_k=1}}
\dim(V^\beta)_n.
\]

For a triangle $T=\{i,j,k\}$, inclusion–exclusion gives the exact negative-eigenspace dimension

\[
e_T=a_i+a_j+a_k-2(a_{ij}+a_{ik}+a_{jk})+4a_{ijk}.
\]

Substitution in (5), followed by (6), yields

\[
\boxed{
d'\equiv-d+6(a_{ij}+a_{ik}+a_{jk})-12a_{ijk}
\pmod{24}.}
\tag{8}
\]

In particular,

\[
\boxed{
d-d'\equiv2\bigl(d-a_{ij}-a_{ik}-a_{jk}\bigr)\pmod4.}
\tag{9}
\]

There is an intrinsic bilinear form encoding these residues. On $S=D^*$, define

\[
B_{V,n}(\delta,\epsilon)
=\sum_{\beta\in D}
\dim(V^\beta)_n\,
\langle\beta,\delta\rangle
\langle\beta,\epsilon\rangle
\quad\text{in }\mathbb F_2.
\tag{10}
\]

This is a symmetric bilinear form determined by the actual critical representation. It is well-defined on code cosets. Equation (7), without its odd-weight specialization, gives

\[
B_{V,n}(\delta,\delta)=d\,\operatorname{parity}(\delta).
\]

Consequently its restriction to the ordinary singular subspace

\[
P_0=\operatorname{Even}_{48n}/C
\]

is alternating. Let $p_i=e_i+C$. Since $B_{V,n}(p_i,p_j)=a_{ij}\bmod2$ and $B_{V,n}(p_i,p_i)=d\bmod2$, equation (9) is equivalently

\[
\boxed{
\frac{d-d'}2
\equiv B_{V,n}(p_i+p_j,p_i+p_k)\pmod2.}
\tag{11}
\]

The division by two is justified by the already proved parity transfer.

Choose independent frame columns $p_1,\ldots,p_s$. Then $p_1+p_i$, for $2\le i\le s$, form a basis of $P_0$. The generating triangles through the first coordinate test every off-diagonal entry of the alternating form. Therefore all these single generating moves from a specified $V$ preserve its critical dimension modulo four exactly when

\[
B_{V,n}|_{P_0}=0.
\tag{12}
\]

The entire fixed-code family has constant critical residue modulo four exactly when (12) holds for every member of that family. Vanishing at one member alone has not been shown to propagate. Neither triply evenness nor the individual Ising trace establishes (12); the form retains the coupled actual sector dimensions.

## Review

An independent reader checked the odd-coset orbifold identification, positivity and type, unrestricted parity argument, and exact three-coordinate congruence before this write-up. The reader then checked the complete saved proof, including the bilinear reformulation and the every-member condition for family-wide invariance modulo four. Both reviews passed. No finite sample is used to infer (1) or the equivalences (11)–(12).
