# Actual current-free Pauli code extension gate

The full [entry](../ENTRY.md) governs this bounded feasibility check. The existing [real-sixteen physical construction](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md), [real-thirty-two physical construction](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md), their critical-character sources, and the entire [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md) were read. No canonical source is modified.

**There is a positive gate.** For every positive $n$ divisible by four, the canonical real-thirty-two Pauli action enlarged by the even-weight multiplicity sign code gives actual strongly rational holomorphic extensions of central charge $24n$ that have no weight-one states, are unframed, and satisfy the full Lin–Pei divisor. These statements hold for every coherent magnetic choice. A separate length-nine code at $n=6$ gives actual current-free unframed extensions, but this note leaves their critical parity open. No Pauli block of dimension at least sixty-four, String class, or sigma comparison is used.

## Actual combined action

Let $d=16$ or $32$, and use the already established real Pauli block $R_d$ and its canonical positive-volume lift. Write

\[
d=2^m,\quad m\in\{4,5\},\qquad
dk=48n,\qquad n>0\text{ even},
\qquad C\le\mathbb F_2^k,\quad\mathbf1\in C.
\tag{1}
\]

Let $t=-I_d$ be the Pauli center, $A=G/\langle t\rangle\cong\mathbb F_2^{2m}$, and $q(x,z)=x\cdot z$. For each ordered real block let $\Omega_j=\omega_d^{(j)}$. These block volumes have square one, commute with one another and with the diagonal Pauli Spin image, and project to sign reversal of the corresponding real block. Their full product is the positive total volume, equal to $s_0(t)$.

The map $(g,e)\mapsto s_0(g)\prod_j\Omega_j^{e_j}$ therefore descends from $G\times C$ through $(t,\mathbf1)$, whose image is one. The remaining global real sign lifts to positive total volume and acts trivially on the positive GSO seed $V=V_{D_{24n}^+}$. The resulting actual faithful bosonic group is

\[
K=A\times\overline C,
\qquad\overline C=C/\langle\mathbf1\rangle,
\qquad r:=\dim K=2m+\dim C-1.
\tag{2}
\]

Faithfulness follows directly from the orthogonal image: a Pauli word that becomes scalar after multiplication by block signs must already be central, and the remaining sign pattern must be constant. These are precisely the two quotients just taken. Thus (2) is an actual action on the full seed, not solely an action on its currents.

All scalar Spin modifications preserving this action's orthogonal representation and positive global parity are given by $\ell\in K^*$. The Pauli commutator forces a character to kill $t$, and the relation $(t,\mathbf1)$ forces its code part to kill $\mathbf1$.

## Exact flux minimum and complete anomaly

For a pure code class $\bar e\ne0$, put $h=\operatorname{wt}(e)$ and $\delta(\bar e)=\min(h,k-h)$. This is independent of the representative. The real negative subspace has dimension $dh$; its inner Cartan parameter has $dh/2$ entries $1/2$ and all other entries zero. In the integer lattice coset the minimum weight is $dh/16$, and in the spinor coset it is $d(k-h)/16$. Required integer parity can be repaired by reversing a half-coordinate sign without changing its norm. The same observation handles either scalar Spin sign.

For a nonzero singular Pauli label, changing block signs does not change the equal positive and negative multiplicities in each block. Its minimum remains $3n/2$, for either scalar Spin sign.

For an anisotropic Pauli label, use the established oriented positive quarter chart in each block. Multiplication by its block volume satisfies

\[
\prod_{j=1}^{d/2}\frac{1+B_j}{\sqrt2}
\prod_{j=1}^{d/2}B_j
=(-1)^{d/2}\prod_{j=1}^{d/2}\frac{1-B_j}{\sqrt2}
=\prod_{j=1}^{d/2}\frac{1-B_j}{\sqrt2},
\qquad B_j^2=-1.
\tag{3}
\]

Thus a block sign changes $d/2=8$ or $16$ positive quarter angles to negative ones with no scalar sign. Their number is even, so an oriented Weyl sign change conjugates the result back to the all-positive quarter chart. The canonical lift remains exactly the positive branch. A scalar Spin change shifts one lattice coordinate by an odd integer and raises the minimum by $1/4$, as in the frozen Pauli calculation. Hence the exact minima are

\[
\rho_\ell(v,\bar e)=
\begin{cases}
\bigl(3n+\ell(v,\bar e)\bigr)/4,&q(v)=1,\\
3n/2,&v\ne0,\ q(v)=0,\\
(d/16)\delta(\bar e),&v=0,\ \bar e\ne0.
\end{cases}
\tag{4}
\]

In particular, the order-two type of the canonical action is zero on every line. More generally it is $\ell(v,\bar e)q(v)$ at the present even parameters.

The elementary-two all-line detector used in both frozen Pauli constructions applies in arbitrary rank: the [integral Künneth and Bockstein proof](walsh-review-extraspecial-thirty-two-detector-2026-10-06.md#integral-detector) gives $H^4(BK;\mathbb Z)$ elementary-two rank $r+\binom r2+\binom r3$, with restrictions given by the squarefree coordinate monomials of degrees one, two, and three. Evaluation on vectors supported on one, two, and three coordinates isolates all coefficients. Thus the full canonical anomaly vanishes, including its type-III component. This is stronger than testing a selected set of generators.

The canonical scalar choice is also unique. A nonzero code coefficient of $\ell$ occurs uniquely in a cubic monomial $e_a x_i z_i$ of $\ell q$. A Pauli coefficient occurs in $x_i x_jz_j$ or $z_i x_jz_j$ with $j\ne i$, as in the frozen proof. These coefficients force every component of $\ell$ to vanish. For real sixteen and odd $n$, the extra quadratic term $q$ would remain after the same cubic argument, so scalar changes cannot repair that odd-parameter anomaly. This observation is an anomaly statement only.

## Actual magnetic extension

Finite solvable fixed-point regularity makes $U=V^K$ strongly rational. The now-vanishing full anomaly identifies its actual module category with the untwisted double of $K$. Every nonvacuum simple has positive weight: nontrivial electric summands exclude the unique seed vacuum, while (4) bounds every nonzero flux below by a positive number. The same positive simple-current extension theorem used in the two frozen physical constructions therefore gives actual strongly rational holomorphic extensions

\[
W_c\big|_U=\bigoplus_{x\in K}M_{(x,\gamma_c(x,-))},
\qquad c\in H^2(K,U(1))\cong\mathbb F_2^{\binom r2}.
\tag{5}
\]

The graph is isotropic and self-orthogonal, because $\gamma_c$ is alternating and the actual conformal twist is character evaluation. The coherent-choice count in (5) is not a count of nonisomorphic VOAs. This direct simultaneous construction does not require an unproved lifting of a residual code action onto a previously chosen Pauli extension.

## Current and frame criterion

Pauli invariance leaves $I_d\otimes\mathfrak{so}(k)$ in the seed current algebra. The skew matrix supported on coordinates $i,j$ transforms under $e\in C$ by $(-1)^{e_i+e_j}$. Therefore it survives precisely when the two coordinate functionals agree on $C$. Equivalently,

\[
U_1=0
\quad\Longleftrightarrow\quad
C^\perp\text{ contains no word of weight two}.
\tag{6}
\]

For real thirty-two, every pure nonzero code sector starts at least at weight two. Since the other minima in (4) are greater than one, condition (6) implies $(W_c)_1=0$ for every coherent choice. For real sixteen, a code of minimum distance at least two has the same consequence. A singleton word instead permits new weight-one states; eliminating fixed currents alone is insufficient in that case.

For even $n\ge4$, if all nonzero pure code classes also start above weight two, then (4) gives $(W_c)_2=U_2$. The frozen [real-sixteen](modular-extraspecial-sixteen-fixed-frame-obstruction-2026-10-06.md) and [real-thirty-two](modular-extraspecial-thirty-two-fixed-frame-obstruction-2026-10-06.md) Pauli frame obstructions still apply: a frame in $U$ would in particular be fixed by the Pauli subgroup, and the trace $1/2$ on the odd fermion ground space is incompatible with eigenspace dimensions divisible by $d$. Consequently

\[
\begin{gathered}
n\ge4,\qquad (d/16)\delta(\bar e)>2\text{ for every }\bar e\ne0\\
\Longrightarrow\quad (W_c)_2=U_2
\quad\Longrightarrow\quad W_c\text{ is unframed}.
\end{gathered}
\tag{7}
\]

This preserves the actual full-module versus ground-space distinction in the frozen Ising argument. For a nontrivial code containing $\mathbf1$, its minimum nonzero distance bounds every $\delta(\bar e)$ below.

## Three-primary transfer

The entire frozen [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md) applies directly from the lattice seed to each actual extension (5). For a chosen coherent graph one uses the correspondingly changed coherent labeling, in which that graph is magnetic. Since $|K|$ is a power of two,

\[
|K|\dim(W_c)_n\equiv\dim V_n\pmod3.
\tag{8}
\]

The seed has an affine current factor at level one, so the already proved affine-level criterion gives $24\mid\dim V_n$. Thus (8) proves $3\mid\dim(W_c)_n$ for every coherent choice, even when $(W_c)_1=0$. No current of the final extension is needed. The general missing component on the branch $n\equiv2\pmod4$ is parity, not the factor three.

## Positive all-parameter family

Take real thirty-two, $4\mid n$, $k=3n/2$, and the even-weight code

\[
C=\operatorname{Even}_k
=\{e\in\mathbb F_2^k:\operatorname{wt}(e)\equiv0\pmod2\}.
\tag{9}
\]

Then $k$ is even and at least six. This code contains $\mathbf1$, has dimension $k-1$ and minimum distance two, and its dual is $\langle\mathbf1\rangle$ of distance $k$. Hence (6) kills every fixed current. Each nonzero pure code class has minimum at least four by (4); the anisotropic and singular minima are at least three and six. No added sector contributes in weight one or two. Equations (5)–(8) prove

\[
\boxed{
\begin{gathered}
c(W_c)=24n,\qquad (W_c)_1=0,\qquad W_c\text{ unframed},\\
\frac{12}{\gcd(12,n)}\mid\dim(W_c)_n
\qquad(4\mid n),
\end{gathered}}
\tag{10}
\]

for every coherent choice. Here $\dim K=10+k-2=k+8$ and the target divisor is either one or three. This establishes a family of actual current-free examples with the full required critical divisor; it does not rely on a formal trace average.

## A small two-primary witness

For real thirty-two at $n=6$, put $k=9$ and evaluate all affine binary functions on

\[
S=\{0,e_1,e_2,e_3,e_4,
e_1+e_2,e_2+e_3,e_3+e_4,e_4+e_1\}
\subset\mathbb F_2^4.
\tag{11}
\]

The resulting code has dimension five, since $0$ and the four coordinate vectors are present. For the linear function with coefficient vector $a$, its weight on $S$ is $\operatorname{wt}(a)$ plus the number of cut edges of the four-cycle. The sixteen linear functions have weight distribution $1+4z^3+5z^4+4z^5+2z^6$. Adding their complements gives

\[
W_C(z)=1+6z^3+9z^4+9z^5+6z^6+z^9,
\qquad C=[9,5,3],\qquad C^\perp=[9,4,4].
\tag{12}
\]

For the dual distance, the all-one word excludes odd weights, distinct evaluation columns exclude weight two, and the four columns indexed by $0,e_1,e_2,e_1+e_2$ give a relation of weight four. A separate exact enumeration of the thirty-two codewords and sixteen dual words confirms (12); the dual weight enumerator is $1+9z^4+6z^6$.

Now $\dim\overline C=4$ and $\dim K=14$. The six complementary pairs of weights three and six give pure-sector minimum six; the nine pairs of weights four and five give minimum eight. The full nonzero flux inventory is

\[
\begin{array}{c|r|c}
\text{Flux}&\text{Number}&\text{Minimum}\\ \hline
\text{Pure code, first type}&6&6\\
\text{Pure code, second type}&9&8\\
\text{Anisotropic Pauli with any code class}&496\cdot16=7936&9/2\\
\text{Nonzero singular Pauli with any code class}&527\cdot16=8432&9.
\end{array}
\tag{13}
\]

These counts sum to $2^{14}-1$. All nonzero sectors start above two. Thus every one of the $2^{91}$ coherent choices gives an actual current-free unframed holomorphic extension of central charge $144$. Equation (8) proves three-divisibility, but the required Lin–Pei divisor at $n=6$ is two, so it does not finish that case. This is a concrete remaining parity test, not a counterexample.

## Arithmetic boundary and review

A code with $(d/16)\delta(\bar e)>n$ removes pure code fluxes at the critical weight. Even then, the old Pauli character formula cannot simply be reused. In an anisotropic flux, an insertion with zero Pauli label and a codeword of weight $h$ has complex multiplicities $(d/2)(k-h)$ and $(d/2)h$, which need not be equal. The previous reduction of every nonidentity nonself insertion to one balanced trace therefore fails. New code-weight terms and actual ground characters enter the projection. The nine-coordinate example also has six pure sectors beginning exactly at the critical weight.

The anomaly, actual extension, current, and framing gate above has been derived independently and read back in full. The [independent whole-file review](modular-current-free-code-review-2026-10-07.md) passes all thirteen displays, the complete physical and arithmetic scope, and both code enumerators. Its one precision correction concerning possibly balanced code insertions was made and checked. The supervising modular reader also read the entire proof and returned **PASS**. No lengthy character computation or arbitrary assignment of coherent ground phases has been undertaken, and no parity conclusion outside (10) is asserted.
