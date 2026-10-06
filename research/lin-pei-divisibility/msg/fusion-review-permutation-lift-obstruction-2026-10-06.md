# A finite obstruction to lifting a framed code action

**Result.** Preservation of the binary code does not suffice for a signed coordinate action on a chosen actual holomorphic framed extension. There is an explicit length-forty-eight example, realized by $V_{E_8}^{\otimes3}$ with a specified frame, in which an even coordinate permutation preserves the code but no signed correction lifts it. A separate two-sign involution preserves the same extension data but every lift of its specified code-VOA automorphism has order four. These are two distinct gates before any anomaly or trace calculation.

This note uses the proved module labels and fusion law in [the frozen Clifford theorem](../work/framed-clifford-phase.md). It does not re-audit that theorem or identify a new orbifold character.

## Exact permutation criterion

Let $D\subset\mathbb F_2^N$ be triply even, contain the all-one vector $t$, and put $C=D^\perp$. Write the actual holomorphic extension as

\[
V_L=\bigoplus_{\beta\in D}M_{\beta,t_\beta},
\]

where $L=\{(\beta,t_\beta):\beta\in D\}$ is its singular fusion section. All row values below use the ordered Clifford convention

\[
E(a,b)=\sum_{i>j}a_i b_j.
\]

For a coordinate permutation $\pi$ preserving $D$, let $\pi e_i=e_{\pi(i)}$ and define

\[
q_\pi(a)=\sum_{i<j,\ \pi(i)>\pi(j)}a_i a_j\pmod2.
\tag{1}
\]

Reordering the Clifford word gives

\[
e^a\longmapsto(-1)^{q_\pi(a)}e^{\pi a},
\qquad
\delta q_\pi(a,b)=E(a,b)+E(\pi a,\pi b).
\tag{2}
\]

Allow signs $e_i\mapsto(-1)^{\xi_i}e_{\pi(i)}$, with $\xi\in\mathbb F_2^N$. For the induced code-VOA automorphism $g_{\pi,\xi}$, the transported row is exactly

\[
t'_{\pi\beta}(\pi u)
=t_\beta(u)+q_\pi(\beta u)+\langle\xi,\beta u\rangle.
\tag{3}
\]

Indeed, the central Clifford word for a constituent of support $\beta$ is $e^{\beta u}$, while its outside constituent label transports from $\gamma$ to $\pi\gamma$ and satisfies $\langle\pi\gamma,\pi u\rangle=\langle\gamma,u\rangle$. Thus (2) applied to the frozen definition $t_\beta(u)=\kappa(\beta u)+\langle\gamma,u\rangle$ proves (3), including the coordinate-order correction.

Set

\[
\Delta_{\pi,L}(\beta,u)
=t_{\pi\beta}(\pi u)+t_\beta(u)+q_\pi(\beta u).
\tag{4}
\]

The necessary and sufficient criterion for the specified signed code automorphism to extend to $V_L$ is

\[
\boxed{\quad
\langle\xi,\beta u\rangle=\Delta_{\pi,L}(\beta,u)
\quad\text{for every }\beta,u\in D.
\quad}
\tag{5}
\]

Necessity is preservation of the actual simple-module set $L$. For sufficiency, transport the extension product by $g_{\pi,\xi}$. If the module set is preserved, the transported associative commutative product and the original one differ by a symmetric scalar two-cocycle on $L$. It is a coboundary, so rescaling the module identifications produces an automorphism of the actual VOA. This is also the module-set lifting criterion at the end of [Lam–Yamauchi, Section 6](https://arxiv.org/html/math/0605176v3#S6).

Equation (5) is a finite linear system in the $N$ signs. Each $\beta u$ belongs to $C$, so $\xi$ is needed only modulo $D$. Moreover, (4) compares two singular fusion sections after transport; their difference is a bilinear form by the frozen fusion law. Thus basis pairs in $D\times D$ suffice to specify the system. Keeping all pairs is an equivalent finite check.

The criterion also covers every automorphism inducing the frame permutation $\pi$, not just a preselected list of fermion signs. An automorphism of $V_C$ fixing the Ising frame pointwise is scalar on each multiplicity-one codeword summand. Nonzero multiplication forces these scalars to be a character of $C$, and every such character is $c\mapsto(-1)^{\langle\xi,c\rangle}$ for some coordinate vector $\xi$. Comparing an arbitrary frame-permuting restriction with the preferred lift of $\pi$ therefore gives precisely the correction in (5).

In particular, the disjoint-pair obstruction

\[
\beta u=0,
\qquad t_{\pi\beta}(\pi u)\ne t_\beta(u)
\tag{6}
\]

cannot be removed by any signed correction. Here both $q_\pi(\beta u)$ and $\langle\xi,\beta u\rangle$ vanish.

## Length-forty-eight realization

Take six consecutive octads $B_1,\ldots,B_6$ in the stated coordinate order, write $b_i$ for their indicator vectors, and put

\[
D=\langle b_1,\ldots,b_6\rangle,
\qquad t=\sum_{i=1}^6b_i.
\]

All weights are multiples of eight. The code $C$ consists of words with even parity in each octad. In this coordinate order, $E$ vanishes on all unions of full octads: its within-octad contribution is $\binom82=28$ and its nonzero cross-octad contribution is $8\cdot8=64$. The frozen row polarization and fusion correction therefore vanish.

In block coordinates $x,y\in\mathbb F_2^6$, use

\[
t_\beta(u)=x^{\mathsf T}Ty,
\qquad
T=\operatorname{diag}\left(
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\right).
\tag{7}
\]

These rows are a fusion section. They are singular because $T$ is symmetric with zero diagonal, $Tt=t$, and

\[
q_2(\beta,t_\beta)
=\frac{|\beta|}{8}+t_\beta(t+\beta)
=\sum_i x_i+x^{\mathsf T}Tt+x^{\mathsf T}Tx=0.
\tag{8}
\]

The frozen existence theorem therefore supplies the actual holomorphic framed extension. It is concretely $V_{E_8}^{\otimes3}$. Each octad-even code VOA is $V_{D_4}$. For a matched pair its four extension summands are

\[
(0,0),\quad(s,v),\quad(v,s),\quad(c,c),
\]

using the vector and two spinor labels $v,s,c$ for $D_4$. A triality of the second $D_4$ exchanges $v$ and $s$ and converts this into the diagonal glue for $E_8$. This identification is independently detailed in [the octad review](walsh-review-permutation-obstruction-2026-10-06.md), including an explicit triality matrix and a primary-source reference. It describes the VOA; the following obstruction concerns its original specified Ising frame.

Let $\pi$ exchange $B_2$ and $B_3$, preserving position inside each block and fixing the other blocks. It is an even permutation, preserves $D$ and $C$, and its Clifford correction is zero on unions of octads, since every inverted block pair contributes sixty-four inversions. Yet for the disjoint pair $\beta=b_1$, $u=b_2$,

\[
t_{b_1}(b_2)=1,
\qquad
t_{\pi b_1}(\pi b_2)=t_{b_1}(b_3)=0.
\tag{9}
\]

Consequently (5) has no solution. There is **no automorphism of this chosen framed extension inducing this frame permutation**, even after arbitrary pointwise-frame character corrections. The same construction already works with four octads and $V_{E_8}^{\otimes2}$; the third matched pair puts it in the requested fermion dimension forty-eight.

## An involution whose actual lift has order four

The next obstruction occurs even when the module-set gate passes. Keep the same octad code and let

\[
\xi=e_1+e_2,
\]

where coordinates one and two lie in $B_1$. The orthogonal transformation reversing those two fermions has order two and determinant one. Its restriction to $V_C$ is the nontrivial involution $\sigma_\xi$. It preserves every row because $\langle\xi,\beta u\rangle=0$ for every union of octads $\beta u$.

For $\alpha=\sum_i x_i b_i$, one has

\[
\alpha\xi=x_1\xi\in C,
\qquad
\frac{|\alpha\xi|}{2}=x_1\pmod2.
\tag{10}
\]

Thus a VOA lift exists, but every such lift has order four: [Lam–Yamauchi, Theorem 6.7](https://arxiv.org/html/math/0605176v3#S6) gives the lifting condition $\alpha\xi\in C$ and says that a lift is an involution exactly when all these weights are divisible by four. Here $|b_1\xi|=2$.

The exact square is visible directly. The lift $e_1e_2$ in the first block's $\operatorname{Spin}(8)$ satisfies $(e_1e_2)^2=-1$. This central element acts positively on the first-block Neveu–Schwarz sectors and negatively on its Ramond sectors. Therefore the induced VOA automorphism $\theta$ satisfies

\[
\theta^2=\kappa_1,
\qquad
\kappa_1\big|_{V^{\sum_i x_i b_i}}=(-1)^{x_1}.
\tag{11}
\]

Here $\kappa_1=\tau_{e_1}$ in coordinate Miyamoto notation; it is not $\tau_{b_1}$, which is trivial. Every other lift of this same code automorphism differs from $\theta$ by a grading character in $D^*$. These characters have order two and commute with $\theta$, because $\theta$ preserves each support. All lifts consequently have the same nontrivial square (11).

The preimage of $\langle\sigma_\xi\rangle$ in the frame stabilizer is a nonsplit extension by $D^*$. Its subgroup generated by one lift is $C_4$, and the full preimage here is $C_4\times C_2^5$. Already the two-octad $E_8$ component gives $C_4\times C_2$. This obstruction is relative to the specified code-VOA action: changing that action itself is not a repair of its lifting problem. A direct lattice realization and the distinction from standard-lift conventions are recorded in [the order review](fusion-algebra-permutation-lift-order-2026-10-06.md).

## Consequence for a proposed finite fermion orbifold

For a proposed signed permutation group, first solve (5) for the actual extension and then compute the group law of chosen VOA lifts. Even if every individual element extends, their multiplication can differ from the proposed multiplication by a $D^*$-valued two-cocycle. A semidirect product requires a splitting of that extension. The examples above show that neither preservation of $D$ nor preservation of $L$ supplies the splitting automatically.

The kernel $D^*$ here consists of bosonic extension-grading automorphisms. Its element $\kappa_1$ must not be silently identified with a single universal fermion-parity element: (11) specifies its action sector by sector. No claim about the String anomaly, the sigma Euler trace, or the physical trace follows from these finite lifting calculations.

## Check

The independent octad review checked every twist and every fusion pair for four and six blocks, including all sixty-four twists and 4096 fusion pairs in length forty-eight. The obstruction itself is the single exact comparison (9). The order-four assertion is verified both by the primary-source criterion and the explicit Spin square. No frozen checker or unrelated inventory was rerun.
