# Independent feasibility gate for multiplicity signs

The full [entry](../ENTRY.md), the relevant actual-action and twisted-minimum constituents for [real sixteen](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md) and [real thirty-two](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md), and the entire frozen [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md) were read.

**The enlargement is feasible at every positive even parameter.** Its canonical full anomaly vanishes, its fixed seed current is zero, and it admits an actual holomorphic magnetic extension with zero current. For real thirty-two every coherent choice has zero current. For real sixteen the natural block-lattice choice restores currents, but an explicit cross discrete-torsion choice removes them. The known factor three transfers from the seed even after the final current is removed; parity remains unproved on $n\equiv2\pmod4$.

## Actual enlarged action

Let $d=16$ or $32$, put $m=d/2$ and $k=48n/d$, and use $R_d^{\oplus k}$. Thus $k=3n$ for $d=16$ and $k=3n/2$ for $d=32$; the latter requires $n$ even. Write $G_d$ for the extraspecial Pauli group, $A=G_d/\langle t\rangle$, and $s_0$ for its canonical block Spin lift. The proven orientation convention gives

\[
s_0(t)=\omega_{48n}.
\]

For the $j$th multiplicity block let $\Omega_j=\omega_{d,j}$. Each has square one; they commute with one another and with $s_0(G_d)$. Their product is $\omega_{48n}$. The orthogonal sign group $E=\mathbb F_2^k$ therefore acts through these actual Spin elements. Since positive total volume is trivial on the seed $V=V_{D_{24n}^+}$, the faithful quotient action is

\[
K=A\times E',\qquad E'=\mathbb F_2^k/\langle\mathbf1\rangle.
\tag{1}
\]

Faithfulness follows because a nonzero Pauli label is nonscalar on each block, while a nontrivial sign class is not a global scalar. Every other lift over the same orthogonal action is a scalar character $\ell\in K^*$, acting on the seed by multiplication with the quantum involution $\tau^{\ell(v,e)}$.

In particular, replacing $\Omega_j$ by $(-1)^{\eta_j}\Omega_j$ preserves the quotient (1) only when $\sum_j\eta_j=0$. With odd total parity, the all-ones element instead acts by $\tau$; that is a different group action, not another choice of (1).

## Exact shifted minimum

Let $N=24n=mk$, and represent $e\in E'$ by $\varepsilon\in\mathbb F_2^k$ of weight $r$. Its complement represents the same class. Let $q$ be the standard Pauli quadratic form on $A$.

For $q(v)=1$, the actual canonical lift in one block is the positive quarter product in $m$ oriented planes. Multiplication by $\Omega_j$ changes each quarter parameter from $1/4$ to $3/4$. Replacing all these parameters by $-1/4$ changes the Spin product by $(-1)^m=1$. Since $m=8$ or $16$ is even, reversing those $m$ signs is an allowed even Weyl sign change. Thus every sign pattern has exactly the same canonical quarter branch as the unsigned Pauli element. A scalar character changes only the familiar parity displacement by $\ell(v,e)e_1$. Its minimum is

\[
\rho_\ell(v,e)=\frac{3n+\ell(v,e)}4\qquad(q(v)=1).
\tag{2}
\]

For nonzero singular $v$, every block has $d/2$ positive and $d/2$ negative real eigenvalues. Multiplication by a block sign interchanges these spaces without changing their dimensions. There are therefore $N/2$ half-integral Cartan coordinates in either lattice coset. Reversing one half-coordinate repairs either lattice parity without increasing its norm, so both Spin signs give

\[
\rho_\ell(v,e)=\frac{3n}{2}\qquad(v\ne0,\ q(v)=0).
\tag{3}
\]

For a nonzero pure sign class, the half chart has $mr$ half-integral coordinates in one lattice coset and $m(k-r)$ in the other. Both counts are positive, and the same sign reversal repairs either parity. Hence

\[
\rho_\ell(0,e)=\frac{d}{16}\min(r,k-r)\qquad(e\ne0).
\tag{4}
\]

This formula is independent of the scalar Spin choice and of the representative of $e$. The identity has minimum zero.

## Full anomaly and scalar choice

The involution type is $4\rho\bmod2$. Equations (2)--(4) give the complete type function

\[
T_\ell(v,e)=(\bar n+\ell(v,e))q(v),\qquad \bar n=n\bmod2.
\tag{5}
\]

The full integral degree-four class of an elementary abelian two-group is detected by its line restrictions, as in the established Pauli detector. Thus (5) determines the full anomaly, including mixed cubic terms. In particular every nonzero coefficient of the sign part of $\ell$ produces terms $y_jx_i z_i$, where $y_j$ is a sign coordinate and $q=\sum_i x_i z_i$. Their coefficients cannot cancel against terms supported only on Pauli coordinates. After these coefficients vanish, the Pauli cubic terms force every coefficient of the Pauli part of $\ell$ to vanish, exactly as in the reviewed rank-eight and rank-ten detectors. The remaining quadratic term is $\bar n q$. Therefore

\[
[\omega_\ell]=0
\quad\Longleftrightarrow\quad n\text{ is even and }\ell=0.
\tag{6}
\]

For $d=32$, evenness was already required by the integer multiplicity. For $d=16$, multiplicity signs do not repair the odd-parameter obstruction. The coherent choices used below are changes of anomaly trivialization in $H^2(K,U(1))$; they are not changes of scalar Spin character.

At even $n$, all nonidentity minima in (2)--(4) are positive. The seed is a strongly rational holomorphic lattice VOA, and $K$ is finite solvable. The same reviewed fixed-point and positive simple-current extension arguments used in the Pauli constituents therefore apply to this actual action: every coherent trivialization gives an actual strongly rational holomorphic magnetic extension.

## Fixed current and the real thirty-two case

The Pauli-fixed seed current is $I_d\otimes\mathfrak{so}(k)$. A sign vector acts on its off-diagonal generator indexed by $i\ne j$ through $(-1)^{\varepsilon_i+\varepsilon_j}$. This is a nontrivial character of $E'$ for every such pair. There is no diagonal skew generator, so

\[
(V^K)_1=0.
\tag{7}
\]

For $d=32$, every nonzero pure sign flux has minimum at least two. At even $n\ge2$, mixed anisotropic fluxes have minimum at least $3/2$ and singular fluxes at least three. Consequently no nonvacuum magnetic summand contributes a current, independently of coherent choice:

\[
(W_b)_1=0\qquad(d=32).
\tag{8}
\]

## Real sixteen current and its removal

For $d=16$, a singleton sign flux has minimum one. In a natural coherent reference its ground is the positive half-spin representation $S_{16}^+$ of dimension $128$. The canonical Pauli $A$-character is

\[
\operatorname{Tr}_{S_{16}^+}(v)=
\begin{cases}
128,&v=0,\\
16,&q(v)=1,\\
0,&v\ne0,\ q(v)=0.
\end{cases}
\tag{9}
\]

The anisotropic value follows from the two half-spin products: $\tfrac12((\sqrt2)^8+(i\sqrt2)^8)=16$. For a nonzero singular word, both products vanish because there are both zero and half-turn angles. Identify $A^*$ with $A$ using the polar form $B$. The quadratic Walsh sum then gives the multiplicities

\[
\operatorname{mult}_{S_{16}^+}(\chi_b)=
\begin{cases}
8,&b=0,\\
0,&b\ne0,\ q(b)=0,\\
1,&q(b)=1.
\end{cases}
\tag{10}
\]

This reference has an actual construction. The $E'$-fixed lattice is $D_8^{\oplus k}\cup((s,\ldots,s)+D_8^{\oplus k})$. Its extension by all block spinor cosets is $(D_8^+)^{\oplus k}=E_8^{\oplus k}$. The canonical Pauli action extends blockwise to its lattice VOA. Its anomaly is the sum of $k$ copies of the block anomaly $q$, hence zero because $k=3n$ is even. Gauging this remaining $A$ gives a joint magnetic graph: over the common fixed VOA, the first extension supplies an isotropic graph over $E'$, the remaining orthogonal quotient is the $A$ double, and the final Lagrangian projects bijectively to $A\times E'$ with no pure electric intersection. Choosing this graph as the coherent zero graph realizes the natural singleton ground action in (9).

In that reference each singleton restores eight currents, for a total $8k=24n$. They commute: their bracket lies in the Pauli-fixed $\mathfrak{so}(16)$, which is zero. Thus removing the fixed seed current alone would not suffice.

To remove these currents, choose a fixed nonzero singular character $\xi\in A^*$, so its multiplicity in (10) is zero. Since $k$ is even, the sign parity $p(e)=\operatorname{wt}(\varepsilon)\bmod2$ descends to $E'$. Use the explicit two-cocycle

\[
b((v,e),(w,f))=(-1)^{\xi(v)p(f)}.
\tag{11}
\]

Its commutator is the alternating bicharacter $(-1)^{\xi(v)p(f)+\xi(w)p(e)}$. On every singleton flux, it shifts the selected Pauli character to $\xi$. Hence no singleton ground vector survives. The singleton complements are the same flux classes; every other pure sign class has minimum at least two. Equations (2)--(3) exclude all other weight-one contributions. The resulting actual coherent extension therefore satisfies

\[
(W_b)_1=0\qquad(d=16,\ n>0\text{ even}).
\tag{12}
\]

## Arithmetic boundary

Removing the final currents removes the final-VOA affine-level argument, but does **not** lose the known factor three. The fully reviewed [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md#result) applies directly to the seed and the actual joint magnetic extension, using its chosen coherent labeling. Since $K$ is a two-group,

\[
|K|\dim(W_b)_n\equiv\dim V_n\pmod3.
\tag{13}
\]

The seed has a simple affine current algebra at normalized level one, so the established affine-level criterion gives $3\mid\dim V_n$. As $|K|$ is a unit modulo three, (13) gives $3\mid\dim(W_b)_n$ for every coherent choice, including (11).

For even $n$, this covers the full target divisor precisely when $4\mid n$. The factor two on $n\equiv2\pmod4$ remains unproved. The full sign group has low pure fluxes: minimum $\min(r,k-r)$ in real sixteen and $2\min(r,k-r)$ in real thirty-two. They can contribute at weight $n$. Removing their weight-one ground does not show that their weight-$n$ contribution vanishes. Consequently no old critical-coefficient formula may simply omit these new sectors.

For a restricted sign code $C\le\mathbb F_2^k$ containing $\mathbf1$, the same action, minimum, and anomaly calculations restrict to $C/\langle\mathbf1\rangle$. Killing the seed current requires distinct coordinate characters on $C$, equivalently no word of weight two in $C^\perp$. Excluding pure sign contributions through weight $n$ requires $(d/16)\min(\operatorname{wt}c,k-\operatorname{wt}c)>n$ for every nontrivial quotient class. These are separate code conditions; no code search or new coefficient calculation is undertaken here.

The note concerns only multiplicity signs on the two specified Pauli ranks. It proves neither critical parity nor the full Lin--Pei conjecture and makes no String or sigma claim.

## Review

The author read the entire saved derivation. The [independent whole-file review](modular-pauli-multiplicity-sign-review-2026-10-07.md) passes all thirteen displays and the complete scope without correction, including the actual real-sixteen reference, its magnetic transversality, and the cross-cocycle removal of its singleton currents. The full direct code gate has also received complete independent review.
