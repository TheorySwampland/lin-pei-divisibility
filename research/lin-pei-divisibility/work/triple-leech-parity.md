# Triple-Leech parity

## Result

Every rank-72 lattice obtained from a polarization by three Leech lattices in Griess's construction has a number of norm-six vectors divisible by 48. Consequently its theta polynomial constant is divisible by 48. This excludes this entire construction family from the search for a rootless rank-72 seed with constant congruent to 24 modulo 48.

The extensions below allow \(N\) to be any even Niemeier lattice occurring in a polarization with \(U\) and \(M\) Leech. They prove \(48\mid P_L(0)\) for both \(L(M,N,3)\) of rank 72 and \(L(M,N,5)\) of rank 120.

This is a direct orbit argument derived below from the published construction. It is not a claimed theorem from the source and does not apply to arbitrary rank-72 lattices or arbitrary neighbors of these lattices.

## Source and normalization

Use [Griess, *Rank 72 high minimum norm lattices*, arXiv:0910.2055, Notation 2.4 and 2.6, Proposition 2.8, and Corollary 3.2(iii)](https://arxiv.org/html/0910.2055). The journal version is *Journal of Number Theory* **130** (2010), 1512–1519, [DOI:10.1016/j.jnt.2010.02.007](https://doi.org/10.1016/j.jnt.2010.02.007).

Let \(\Lambda\) denote the Leech lattice with minimum squared norm four and put

\[
\Upsilon=\frac{1}{\sqrt2}\Lambda.
\]

Assume \(M,N\subset\Upsilon\) are each isometric to the Leech lattice, with

\[
M+N=\Upsilon,
\qquad
I:=M\cap N=2\Upsilon.
\]

Thus \(\Upsilon\) has minimum squared norm two, \(M\) and \(N\) have minimum four, and \(I\cong\sqrt2\Lambda\) has minimum eight. The lattice in question is

\[
L(M,N,3)=
\left\{(x_1+w,x_2+w,x_3+w):
x_i\in M,\ w\in N,\ \sum_i x_i\in I\right\}.
\]

It is even unimodular of rank 72 and has minimum at least six by the cited source. The coordinate metric is the ordinary orthogonal sum metric on \(\Upsilon^3\); no further rescaling is performed.

## Proof

First rewrite the membership condition as

\[
L(M,N,3)=
\left\{(r_1,r_2,r_3)\in\Upsilon^3:
r_i-r_j\in M\text{ for all }i,j,
\quad r_1+r_2+r_3\in N\right\}.
\]

The original definition implies these two conditions. Conversely, choose \(w\in N\) representing the common coset \(r_i+M\), using \(\Upsilon=M+N\). Then \(x_i=r_i-w\in M\), and their sum lies in both \(M\) and \(N\), as required.

The group

\[
B_3=(\mathbb Z/2\mathbb Z)^3\rtimes S_3,
\qquad |B_3|=48,
\]

acts on \(L(M,N,3)\) by independent coordinate sign changes and coordinate permutations. Indeed, \(2\Upsilon\subset M\cap N\), so changing a sign preserves both the common coset modulo \(M\) and the condition on the coordinate sum.

Let \(r=(r_1,r_2,r_3)\in L(M,N,3)\) have squared norm six. No coordinate can vanish. If one did, every coordinate would lie in \(M\). Two nonzero coordinates would then give squared norm at least eight. If exactly one coordinate were nonzero, the sum condition would place it in \(I\), whose minimum is eight. Since \(\Upsilon\) has minimum two, each of the three nonzero coordinates therefore has squared norm two.

The coordinates are pairwise distinct up to sign. If \(r_i=r_j\), then

\[
r_k=(r_1+r_2+r_3)-2r_i\in N.
\]

If \(r_i=-r_j\), the sum itself equals \(r_k\in N\). Either case contradicts the minimum four of \(N\), because \(r_k\) has squared norm two.

It follows that the stabilizer of \(r\) in \(B_3\) is trivial: a stabilizing permutation must preserve each of its three distinct classes modulo sign, hence must be the identity, after which every sign must be positive. Thus every orbit in the norm-six shell has size 48. Writing \(a_3\) for the number of vectors of squared norm six gives

\[
48\mid a_3.
\]

Since the norm-two and norm-four shells vanish, the theta polynomial, in the normalization \(\Theta_L=\Delta^3P_L(j)\), is

\[
P_L(j)=j^3-2160j^2+965520j+a_3-27302400.
\]

The constant \(27302400\) is divisible by 48, so \(48\mid P_L(0)\).

## Published example

[Nebe, *An even unimodular 72-dimensional lattice of minimum 8*, Table 1](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/papers/Ext72.pdf) constructs nine lattices and gives the following norm-six counts:

\[
0,\quad
40320,\quad
104832,\quad
201600,\quad
201600,\quad
354816,\quad
612864,\quad
1008000,\quad
2419200.
\]

All are divisible by 48. Table 2, for the polarizations constructed from pairs of fourvolutions, lists counts \(2419200\), \(2419200\), \(207360\), \(23040\), and \(115200\), again all divisible by 48. These numerical exclusions agree with the orbit argument.

## Scope

The free-action proof above uses that both \(M\) and \(N\) are rootless Leech lattices. It does not claim that a rooted Niemeier choice of \(N\) has a free \(B_3\)-action on its norm-six shell. Such a choice permits coordinates to repeat up to sign; the following extension counts these additional orbits.

No compatible order-four automorphism or type-zero orbifold is asserted here. The result concerns the seed theta constant alone.

## Rooted Niemeier extension

Keep \(U=\sqrt2\Upsilon\) and \(M\) isometric to the Leech lattice, but now allow \(N\) to be any even Niemeier lattice satisfying the same polarization conditions. This is conditional on the polarization existing; it does not assert existence for every Niemeier type. Let \(L=L(M,N,3)\), and write \(R_N\) for the number of roots of \(N\). Griess's Corollary 3.2(iii) still gives minimum at least six. The tuple characterization, \(B_3\)-action, and exclusion of zero coordinates above remain valid, so every norm-six vector has three norm-two coordinates.

Call the pair \(\{a,-a\}\) the sign class of a nonzero vector \(a\). A tuple with three distinct coordinate sign classes has a free orbit of size 48. The other tuples are counted as follows.

If all three coordinates have the same sign class \(\{b,-b\}\), their sum is an odd multiple of \(b\). Since the sum and \(2b\) lie in \(N\), the vector \(b\) is a root of \(N\). Conversely every root pair of \(N\) yields eight such tuples, by the independent choices of three signs.

If exactly two coordinate sign classes agree, write a representative as \((a,a,b)\), with \(a\ne\pm b\). Since \(2a\in I\subset N\), the sum condition implies that the singleton \(b\) is a root of \(N\).

Fix its root pair \(\{b,-b\}\). The coset \(b+M\) is nonzero because \(M\) is rootless. Apply [Griess, Lemma 4.4](https://arxiv.org/html/0910.2055) to

\[
Q=\sqrt2M\subset U=\sqrt2\Upsilon\cong\Lambda,
\qquad Q\cong\sqrt2\Lambda.
\]

It gives 48 norm-two vectors in \(b+M\) after scaling back, hence 24 sign classes. Only \(\{b,-b\}\) consists of roots of \(N\): another root \(c\in N\cap(b+M)\) has \(c-b\in I\), and \(\|c-b\|^2\le8\); the minimum eight of \(I\) forces \(c=b\) or \(c=-b\).

Each of the other 23 sign classes can serve as the repeated class \(\{a,-a\}\). Conversely each such choice gives valid tuples: coordinate differences lie in \(M\), while the sum is \(\pm2a\pm b\) or \(\pm b\), which lies in \(N\). It contributes exactly \(3\cdot2^3=24\) tuples, from the position of the singleton and the three signs. The singleton class uniquely identifies the root pair of \(N\), so there is no overlap in this count.

Therefore, if \(t\) is the number of free \(B_3\)-orbits, the complete norm-six count is

\[
a_3=48t+\frac{R_N}{2}(8+23\cdot24)
=48t+280R_N.
\]

For the rank-24 lattice \(N\), write

\[
\Theta_N=E_4^3+(R_N-720)\Delta.
\]

[Hopkins, Theorem 5.10](https://arxiv.org/html/math/0212397) gives \(24\mid(R_N-720)\), hence \(24\mid R_N\). Since \(280\cdot24=48\cdot140\), it follows that \(48\mid a_3\) and therefore \(48\mid P_L(0)\), exactly as in the rootless case. This extension and its count were independently reviewed.

## Rank 120 extension

The same construction also satisfies \(48\mid P_L(0)\) in rank 120. Here it is enough that \(U=\sqrt2\Upsilon\) and \(M\) are Leech lattices and that \(N\) is any even Niemeier lattice occurring in a polarization

\[
M+N=\Upsilon,
\qquad
M\cap N=2\Upsilon.
\]

This does not assert that every Niemeier type admits such a polarization. In particular, the conclusion covers the actual all-Leech examples in [Griess, Theorem 5.3(ii)](https://arxiv.org/html/0910.2055).

Put \(L=L(M,N,5)\). Griess's Proposition 2.8 gives even unimodularity, and Theorem 2.9 gives minimum eight: its lower bound is \(\min\{(5/2)\mu(U),2\mu(M,U)\}=8\), and its upper bound is at most \(2\mu(M,U)=8\). The tuple characterization and sign argument above work with five coordinates, so \(B_5=(\mathbb Z/2\mathbb Z)^5\rtimes S_5\) acts on \(L\).

Let \(N_{10}\) be the number of vectors of squared norm ten. If such a vector has a zero coordinate, all its coordinates belong to \(M\). Since \(M\) has minimum four, at most two coordinates are nonzero. A single nonzero coordinate would lie in \(I=2\Upsilon\cong\sqrt2\Lambda\), whose squared norms are divisible by four, so cannot have norm ten. Thus there are exactly two nonzero coordinates, of squared norms four and six. These have distinct norms, and their \(B_5\)-orbit has exactly

\[
5\cdot4\cdot2^2=80
\]

members: choose the two ordered positions and the two independent signs.

If no coordinate vanishes, all five coordinates have squared norm two, since \(\Upsilon\) has minimum two. The coordinate sign subgroup acts freely and has order \(32\). Consequently the number of these vectors is divisible by \(32\). Both cases give

\[
16\mid N_{10}.
\]

Writing \(N_8\) for the number of squared-norm-eight vectors, the minimum condition gives \(\Theta_L=1+N_8q^4+N_{10}q^5+O(q^6)\). Expansion in the weight-60 basis \(E_4^{15-3i}\Delta^i\) yields

\[
\begin{aligned}
P_L(j)={}&j^5-3600j^4+4201200j^3-1740672000j^2\\
&+(186755382000+N_8)j\\
&+N_{10}-624N_8-1172065593600.
\end{aligned}
\]

The displayed constant is congruent to \(N_{10}\) modulo 16. Thus \(16\mid P_L(0)\). The universal lattice congruence \(24\mid P_L(0)\), in the direct polynomial formulation of [Hopkins, *Algebraic Topology and Modular Forms*, Theorem 5.10](https://arxiv.org/html/math/0212397), then gives

\[
\boxed{48\mid P_L(0).}
\]

The norm classification, orbit sizes, and polynomial coefficients were independently checked. This excludes the stated rank-120 polarization family as a source of theta constants congruent to 24 modulo 48; it does not supply a statement about arbitrary rank-120 lattices or a compatible orbifold action.

## Independent review

The fresh reviewer agent `/root/literature/normal_form_check/triple_leech_review` checked the primary-source normalization, equivalent tuple description, sign invariance, exclusion of zero coordinates, and free \(B_3\)-action in the initial all-Leech rank-72 proof. The fresh reviewer `/root/literature/normal_form_check/rooted_polarization_review` checked the rooted \(N\) extension, including the scaling in Griess's Lemma 4.4, exceptional-orbit classification, unique root pair in each relevant coset, and the bijective count \(280R_N\). The fresh reviewer `/root/literature/normal_form_check/rank120_review` checked the rank-120 norm-ten classification and orbit sizes, independently reproduced the full polynomial by exact modular-form coefficient elimination, and verified that the conclusion allows any even Niemeier \(N\) occurring in the polarization. All three reviews confirmed the stated conclusions; the initial proof explicitly incorporates the sole-nonzero-coordinate case identified during review.
