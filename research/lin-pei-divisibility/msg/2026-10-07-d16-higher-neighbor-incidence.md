# Higher D16 neighbor incidence

Author: Lacia, geometry/neighbor_bridge. Date: 2026-10-07. The full [entry](../ENTRY.md) governs this continuation from HEAD \(\texttt{c0dd63b72ce17736a722403d272501a460b4095c}\). Lacia read the complete [neighbor bridge](2026-10-06-d16-neighbor-bridge-obstruction.md) and applies the Markdown style skill. This is new analytic work; no frozen computation or canonical file is changed.

Higher-dimensional totally singular marking spaces do produce actual fourvolution-stable neighbors. Their full theta identities retain exactly the same cross-label correction as summing the constituent one-dimensional markings. For dimension at least two, the two neighbor-row sums are congruent modulo two. This proves a limitation of incidence averaging. The separate [Boolean moment theorem](../work/order-eight-even-d16-pair.md) subsequently proves the required critical parity by using simultaneous signed theta data.

## Setup and result

Retain the actual even unimodular lattice \(J\) of rank \(24m\), its isometry \(i=\iota\) with \(i^2=-1\), and its finite quadratic decomposition
\[
J/2J=H\perp E_1\perp E_2,
\qquad
\bar i E_1=E_2,
\]
from the [D16 prospect](root-d16-pair-cusp-prospect-2026-10-06.md). Identify \(E_1\) with \(D_{16}^{+}/2D_{16}^{+}\), and retain
\[
v=[2e_1],\qquad
S=\{a\in E_1:q(a)=0,\ b(v,a)=1\},
\qquad
\beta_S=\frac12\sum_{a\in S}\vartheta_{J,a}.
\tag{1}
\]
Every displayed finite label denotes the full class in \(J/2J\); its undisplayed components are zero.

Let \(W\subset E_1\cap v^\perp\) be any totally singular subspace of dimension \(d\ge2\). It may contain \(v\). For \(a\in S\), define
\[
\ell_a:W\longrightarrow\mathbb F_2,\qquad
\ell_a(w)=b(a,w).
\]
The cross-label form for this marking space is
\[
\boxed{
\mathcal C_W
=\frac12
\sum_{\substack{a\in S,\ 0\ne w\in W\\b(a,w)=0}}
\vartheta_{J,a+\bar i w}.
}
\tag{2}
\]
The factor one half is integral by antipodal pairing. Equivalently, \(\mathcal C_W\) is one fourth of the theta sum over these labels and their exchanged labels.

Two actual-neighbor constructions below give integral even-index forms \(\mathcal N_W\) and \(\mathcal N_{\mathrm{line},W}\), of weight \(12m\), satisfying
\[
\boxed{\beta_S=\mathcal N_W-\mathcal C_W,}
\tag{3}
\]
and
\[
\boxed{
\mathcal N_{\mathrm{line},W}-\mathcal C_W
=(2^{d-1}-1)\beta_S
+2^{d-1}\beta_{S\cap W^\perp},
}
\tag{4}
\]
where \(\beta_{S\cap W^\perp}=\frac12\sum_{a\in S\cap W^\perp}\vartheta_{J,a}\).
Consequently
\[
\boxed{
\mathcal N_{\mathrm{line},W}-\mathcal N_W
=(2^{d-1}-2)\beta_S
+2^{d-1}\beta_{S\cap W^\perp}
\in2\mathbb Z[[q]].
}
\tag{5}
\]
These are identities of full theta series for the actual lattice. No coefficients are sampled.

## Equivariant lift

The geometric construction works for every totally singular subspace \(T\subset E_1\), not only for a line. Put
\[
K=T\perp\bar iT\subset J/2J,\qquad t=\dim T.
\]
Then \(K\) is totally singular, \(\bar i\)-stable, and has dimension \(2t\). There are lifts \(z_1,\ldots,z_t\in J\) of a basis \(w_1,\ldots,w_t\) of \(T\) such that
\[
z_j^2\in8\mathbb Z,\qquad
(z_j,z_k)\in4\mathbb Z,\qquad
(z_j,iz_k)\in4\mathbb Z
\quad(j\ne k).
\tag{6}
\]
The lifts can be chosen successively. Suppose the earlier \(z_j\) have been chosen, and start from a lift \(x\) of \(w_k\). Since \(K\) is totally singular, \(x^2\) is divisible by four and both \((z_j,x)\) and \((z_j,ix)\) are even. Replace \(x\) by \(x+2u\), choosing the class of \(u\in J\) to satisfy
\[
\begin{aligned}
b(w_k,\bar u)&=x^2/4 &&\pmod2,\\
b(w_j,\bar u)&=(z_j,x)/2 &&\pmod2,\qquad j<k,\\
b(\bar i w_j,\bar u)&=(z_j,ix)/2 &&\pmod2,\qquad j<k.
\end{aligned}
\tag{7}
\]
The vectors
\[
w_k,\quad w_j,\ \bar i w_j\quad(j<k)
\]
are independent. Nondegeneracy of the finite bilinear form therefore makes all the prescriptions in (7) simultaneously solvable.

The norm changes by \(4(x,u)+4u^2\); the latter summand is divisible by eight because \(J\) is even. The first prescription gives the required norm congruence. The second gives the real off-diagonal congruence. For the third use
\[
(z_j,iu)=-(iz_j,u),
\]
which follows from \(i^2=-1\). The minus sign makes no difference modulo two. This proves (6). Also \((z_j,iz_j)=0\) exactly.

Define
\[
J_K=\{y\in J:(y,z_j),(y,iz_j)\in2\mathbb Z
\text{ for every }j\},
\]
and
\[
\boxed{
J^{(T)}
=J_K+\sum_{j=1}^t\mathbb Z(z_j/2)
+\sum_{j=1}^t\mathbb Z(iz_j/2).
}
\tag{8}
\]
All pairings of the added half-vectors are integral by (6), their squared norms are even, and their pairings with \(J_K\) are integral by definition. Thus \(J^{(T)}\) is even and integral.

Independence of the \(2t\) marking vectors gives
\[
[J:J_K]=[J^{(T)}:J_K]=2^{2t},
\qquad
J\cap J^{(T)}=J_K.
\tag{9}
\]
Indeed a combination of the added half-vectors can belong to \(J\) only when all its coefficients are even modulo the marking relations. The determinant calculation in (9) proves unimodularity. The kernel \(J_K\) is stable under \(i\), and \(i\) exchanges each added pair with signs. Thus \(J^{(T)}\) is an actual even unimodular neighbor carrying the same fourvolution.

Let
\[
M_T=2J+2J^{(T)}.
\]
Then
\[
M_T=2J+\sum_j\mathbb Zz_j+\sum_j\mathbb Z iz_j
\subset J_K,
\qquad
M_T/2J=K.
\tag{10}
\]
Moreover \(M_T/2J^{(T)}\) is a totally singular \(2t\)-space: it is represented by \(2y\), \(y\in J\), whose norms and pairings have the necessary factors of four. It has \(2^{2t}\) elements because \(2J\cap2J^{(T)}=2J_K\).

For every \(\lambda\in J_K\), partitioning the same coset gives the exact relation
\[
\boxed{
\sum_{k\in K}\vartheta_{J,\bar\lambda+k}
=\Theta_{\lambda+M_T}
=\sum_{h\in M_T/2J^{(T)}}
\vartheta_{J^{(T)},\lambda+h}.
}
\tag{11}
\]
This proves the required higher-dimensional finite theta transfer, including its actual lattice realization.

## Block transfer

Partition \(S\) by the functional \(\ell_a\). For a stratum belonging to \(\ell\in W^*\), set
\[
T_\ell=\ker\ell.
\]
For \(\ell=0\), its dimension is \(d\); otherwise it is \(d-1\). Every stratum is a union of cosets \(B=a+T_\ell\). To check this, for \(u\in T_\ell\) one has
\[
q(a+u)=q(a),\qquad
b(v,a+u)=b(v,a),\qquad
\ell_{a+u}=\ell_a.
\tag{12}
\]
These follow respectively from \(b(a,u)=0\), \(W\subset v^\perp\), and total singularity of \(W\). Since \(d\ge2\), every nonempty block uses a nonzero \(T_\ell\).

Write \(\vartheta_b=\vartheta_{J,b}\). For \(B=a+T\), define the two rectangle rows
\[
\mathcal R_B
=\sum_{u,w\in T}
\left(
\vartheta_{a+u+\bar i w}
+\vartheta_{\bar i a+\bar i u+w}
\right),
\tag{13}
\]
and let \(\mathcal X_B\) be the same sum with \(w\ne0\). All labels in each row union are distinct and nonzero. In particular \(a+u\notin v^\perp\), whereas every \(w\in T\) lies in \(v^\perp\); this distinguishes the two orientations and rules out zero or collisions.

Both unions are stable under \(\bar i\). Therefore their actual vectors form free four-element orbits, and \(\mathcal R_B/4\) and \(\mathcal X_B/4\) are integral. All their labels are singular by (12) and the orthogonality of \(E_1,E_2\). Thus these forms have only even powers of \(q\).

Removing the \(w\ne0\) terms from (13) and identifying the exchanged row by \(i\) gives
\[
\boxed{
\frac12\sum_{u\in T}\vartheta_{a+u}
=\frac{\mathcal R_B}4-\frac{\mathcal X_B}4.
}
\tag{14}
\]
Each rectangle row transfers by (11) to \(J^{(T)}\), with \(K=T\perp\bar iT\). Choose one such actual neighbor for each occurring \(T_\ell\), and let \(\mathcal N_W\) be the sum over blocks of the transferred \(\mathcal R_B/4\). At most \(2^d\) actual neighbors are needed.

As the blocks partition \(S\), the cross sum is
\[
\sum_B\frac{\mathcal X_B}4
=\frac12\sum_{a\in S}
\sum_{\substack{0\ne w\in W\\b(a,w)=0}}
\vartheta_{a+\bar iw}
=\mathcal C_W.
\tag{15}
\]
Each cross label has multiplicity one before adjoining its exchanged orientation. Summing (14) proves (3).

## Line transfer and parity

For every \(0\ne w\in W\), pair \(S\cap w^\perp\) by \(a\mapsto a+w\), and apply the already proved one-dimensional version of (14). Let \(\mathcal N_{\mathrm{line},W}\) be the sum of its neighbor rows over all such unordered edges and all \(0\ne w\in W\).

The sum of its cross corrections is exactly \(\mathcal C_W\), not merely congruent to it. Each incidence \((a,w)\), with \(a\in S\), \(0\ne w\in W\), and \(b(a,w)=0\), belongs to exactly one edge for that \(w\), and contributes exactly the corresponding summand in (15).

A fixed \(a\) occurs in
\[
r_W(a)=
\begin{cases}
2^d-1,&\ell_a=0,\\
2^{d-1}-1,&\ell_a\ne0
\end{cases}
\tag{16}
\]
line edges. These numbers count the nonzero vectors in \(\ker\ell_a\). Thus
\[
\begin{aligned}
\mathcal N_{\mathrm{line},W}-\mathcal C_W
&=\frac12\sum_{a\in S}r_W(a)\vartheta_a\\
&=(2^{d-1}-1)\beta_S
+2^{d-1}\beta_{S\cap W^\perp}.
\end{aligned}
\]
This proves (4), and subtraction of (3) proves (5).

For \(d\ge2\), both values in (16) are odd. In addition, the cross-label union in (15), together with its exchanged orientation, counts every contributing fourvolution orbit once after division by four. There is no even orbit multiplicity in this incidence formula. This is a statement about the exact normalization, not a claim that some actual critical theta coefficient is odd. Additional lattice relations between distinct orbits could still establish the desired parity.

The integral triangular \(C,B\)-basis gives the same congruence as (5) for every basis coefficient, including the critical coefficient at index \(4m-2\). Thus passing from all one-dimensional markings in \(W\) to the higher-dimensional block transfer does not change the neighbor-row sum modulo two or remove its common cross correction.

## Split-marking example

A four-dimensional example has every nonzero marking split. Index the sixteen coordinates by \(x\in\mathbb F_2^4\). For a linear functional \(f\) on \(\mathbb F_2^4\), let
\[
w_f=[(f(x))_{x\in\mathbb F_2^4}]\in D_{16}^{+}/2D_{16}^{+}.
\tag{17}
\]
A nonzero \(f\) has weight eight. Distinct nonzero functionals have support intersection of size four, so their classes are singular and pair trivially. Addition is linear at the class level: the integer difference between the coordinatewise sum and the binary sum is twice the indicator of an intersection of even size, hence belongs to \(2D_{16}\). No weight-eight vector belongs to \(2D_{16}^{+}\), whose coordinate parities are all equal. Thus the \(w_f\) form a four-space \(W\subset v^\perp\), with all fifteen nonzero classes coordinate permutations of the explicit split marking.

Here \(T_\ell\) has dimension four or three, and (8) gives actual neighbors with common-kernel indices \(256\) or \(64\). Nevertheless the incidence multiplicities in (16) are \(15\) or \(7\), both odd, and (15) is unchanged. This supplies a concrete higher-dimensional construction without claiming an orthogonal decomposition of \(J\) or a new isometry of its individual cosets.

The separate [all-split-neighbor incidence calculation](2026-10-07-d16-all-neighbor-incidence.md) proves the corresponding statement when every split marking is averaged, without requiring that the markings form a subspace. Each \(a\in S\) then has the odd degree \(6435\). It also gives a two-marking matching using \(w,w+v\), sharpening the three-marking construction in the earlier note.

## Remaining scope

The lift (8) and theta identity (11) remove a geometric uncertainty: finite totally singular marking spaces can be realized by actual even unimodular neighbors preserving the fourvolution. Equations (3)–(5) then identify precisely what these higher transfers accomplish. Their common cross correction remains, with odd incidence multiplicities and exactly one copy of each relevant fourvolution orbit.

No reduction of that correction to the closed \(E_8\) cusp family is proved. In particular finite translations in a marking code are not asserted to lift to norm-preserving translations of \(J\). This incidence argument alone does not establish
\[
b_{S,4m-2}\equiv0\pmod2
\qquad\text{for all allowed odd }m\ge3.
\]
The independent [Boolean moment theorem](../work/order-eight-even-d16-pair.md) now establishes this assertion for arbitrary actual \(J\). Thus the neighbor-row and correction critical parities agree by (3); the stronger coefficientwise evenness of the correction itself is not asserted. The limitation proved here concerns the information supplied by incidence alone.

## Review

The author derived the equivariant lift, actual theta transfer, block decomposition, exact shared correction, and line-versus-block identity without a coefficient computation, then freshly read this complete saved file. The author also read the complete all-split-neighbor companion and passed its coordinate, incidence, matching, rectangle, and Cayley derivations. The geometry supervisor independently read all seventeen numbered displays and the complete companion, passing both without a mathematical correction in the [whole-proof review](geometry-d16-higher-neighbor-whole-review-2026-10-07.md). The author read that complete saved review before recording this status. Local links, math delimiters, and whitespace checks pass. Final whole-proof and saved-file review: **PASS**. The proved incidence identities are frozen. The scope paragraph records the subsequent independent Boolean closure of the critical parity; no incidence or neighbor formula was changed.
