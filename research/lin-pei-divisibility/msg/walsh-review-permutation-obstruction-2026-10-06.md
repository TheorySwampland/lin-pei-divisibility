# Review of the octad permutation obstruction

**Verdict: PASS, with the coordinate order specified.** The matching section is an actual singular section, the block transposition does not lift to an automorphism preserving its chosen frame, and adjoining a third paired octad component preserves the obstruction. The resulting VOAs are $V_{E_8}^{\otimes2}$ and $V_{E_8}^{\otimes3}$, respectively. This is an obstruction to lifting a code permutation for a specified framed extension, not a divisibility counterexample.

## Ordered block model

Take four **consecutive** disjoint octads $b_1,\ldots,b_4$ in length thirty-two, ordered by block and then within each block. Put

\[
D=\langle b_1,b_2,b_3,b_4\rangle,
\qquad t=b_1+b_2+b_3+b_4.
\]

All codewords have weight divisible by eight, and $t$ has weight thirty-two. In the ordered Clifford cocycle, $E(b_i,b_i)=\binom82=28\equiv0$, and the cross-block value is either zero or $8\cdot8\equiv0$. Bilinearity therefore gives $E(v,w)=0$ for all $v,w\in D$. Every coordinate product of codewords is again a union of octads, so $|\beta\delta u|/2$ is divisible by four. The row polarization and fusion correction of the frozen Clifford theorem both vanish.

The word “consecutive” is a necessary gauge specification for these literal formulas: arbitrary interleaving of disjoint octads can give nonzero ordered cross-block $E$ values. One can always reorder to the stated model, but the row gauge must then be transported too.

## Actual singular section

In block coordinates, set $t_\beta(u)=\beta^{\mathsf T}Tu$, where

\[
T=\begin{pmatrix}
0&1&0&0\\
1&0&0&0\\
0&0&0&1\\
0&0&1&0
\end{pmatrix}.
\]

The rows are linear and depend linearly on $\beta$, hence define a fusion section. Since $T$ is symmetric with zero diagonal and $Tt=t$,

\[
q_2(\beta,t_\beta)
=\frac{|\beta|}{8}+\beta^{\mathsf T}T(t+\beta)
=\sum_i\beta_i+\sum_i\beta_i+0=0.
\]

Thus the section is singular. Its support map is an isomorphism onto $D$, so it is maximal singular and defines an actual holomorphic framed extension by the already established existence theorem. No new realization assumption is being inserted.

## Obstruction on a disjoint pair

Let $\pi$ swap whole blocks two and three while preserving the position inside each block. It preserves $D$, $C=D^\perp$, and $t$. At

\[
\beta=b_1,\qquad u=b_2,
\]

the supports are disjoint and

\[
t_\beta(u)=T_{12}=1,
\qquad
t_{\pi\beta}(\pi u)=T_{13}=0.
\tag{1}
\]

The actual coordinate-transport correction is $q_\pi(\beta u)=q_\pi(0)=0$. For the indicated block permutation it in fact vanishes on every union of whole octads, since each inverted block pair contributes sixty-four coordinate inversions. The single disjoint-pair calculation already suffices.

There is no missing pointwise-frame correction that can repair (1). Let an automorphism fix every Ising vector. It fixes their tensor-product VOA pointwise. In the code VOA $V_C$, each codeword summand is a distinct irreducible module for that tensor product, with multiplicity one. Schur's lemma makes the automorphism scalar on each summand, and the nonzero code multiplication forces those scalars to form a character $\chi:C\to\{\pm1\}$. Extend this character to the coordinate space, writing $\chi(c)=(-1)^{\eta(c)}$ for a linear coordinate functional $\eta$.

On the central Clifford word associated to $\beta u$, this changes the row by $\eta(\beta u)$. It therefore changes neither side of the comparison on the chosen disjoint pair. Any frame-preserving automorphism inducing $\pi$ restricts on $V_C$ to the canonical permutation lift followed by such a character: compare the two restrictions to obtain an automorphism fixing the frame pointwise. Consequently it cannot preserve the module section, because (1) remains unequal. Hence no automorphism of this chosen extension inducing that frame permutation exists.

This argument concerns transport of the chosen section. Replacing its rows by a different singular bilinear form would change the extension data relative to the frame; such a replacement is not an additional gauge available to an automorphism of the chosen framed VOA.

## Identification of the paired component

Here $C$ is the direct sum of four even-weight length-eight codes. Each code VOA factor is the even part of eight real free fermions, equivalently $V_{D_4}$, with four simple modules $0,v,s,c$. The ordinary odd coset is $v$; the two full-octad supports are $s,c$. The free-fermion/lattice identification and the diagonal $D_4\oplus D_4$ construction of $V_{E_8}$ are given in [Duncan–Mack-Crane, Section 11, equations (11.7)–(11.13)](https://d-nb.info/1109928866/34).

For one matched pair, label the two spinors so that row value zero on its own octad means $s$. The four extension summands are

\[
(0,0),\qquad(s,v),\qquad(v,s),\qquad(c,c).
\]

Triality on the second $D_4$ factor swapping $v$ and $s$ converts this glue into the diagonal glue $(0,0),(v,v),(s,s),(c,c)$. One can check the needed transposition directly, without relying on a naming convention for triality. In the usual model $D_4=\{x\in\mathbb Z^4:\sum x_i\text{ even}\}$, the orthogonal matrix

\[
\frac12\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}
\]

preserves $D_4$, exchanges the cosets of $(1,0,0,0)$ and $(1/2,1/2,1/2,1/2)$, and preserves the third nonzero coset. The diagonal glue is the usual $E_8$ lattice: its integer part has even total coordinate sum, and its half-integer part has the corresponding even total sum. Thus each matched pair gives $V_{E_8}$.

The two matching components are independent, so their lattice glue and extension factor as $E_8\oplus E_8$. This identification does not imply that the triality used to describe the lattice preserves the original Ising frame; the obstruction above refers to that original frame.

## Stabilization and check

Adjoin consecutive octads $b_5,b_6$ with the additional matching edge $56$. Then $D$ has dimension six, length forty-eight, and all-one word $t=\sum_{i=1}^6b_i$. The same computation proves singularity, and the extension is $V_{E_8}^{\otimes3}$. Extend $\pi$ by the identity on the last two blocks. Equation (1) is unchanged, so the permutation still has no lift preserving the selected frame.

A focused `uv run` calculation checked all sixteen twist values and all 256 fusion pairs for the four-block matrix, and all sixty-four twist values and all 4096 fusion pairs after stabilization. Both checks passed, with the obstruction values one and zero. No frozen checker or unrelated script was rerun.
