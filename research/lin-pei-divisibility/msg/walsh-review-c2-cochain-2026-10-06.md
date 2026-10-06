# Integral Chern cochain review

**Verdict: PASS.** Lacia independently checked the algebra in [the cochain note](clifford-c2-cochain-2026-10-06.md), read [its companion](clifford_c2_cochain_probe_2026_10_06.py), and ran the companion with `uv run`. The coboundary signs, integral primitive, averaging primitive, bicharacter ambiguity, and rank-four certificate are correct. This review concerns that algebraic model; it does not identify its bare commutator with the sigma Euler phase. No source or frozen file was modified.

## Coboundary calculation

The normalized inhomogeneous convention is

\[
(\delta f)(g,h,k,l)=f(h,k,l)-f(g+h,k,l)+f(g,h+k,l)-f(g,h,k+l)+f(g,h,k)
\]

for a three-cochain. The identity $x_i(g+h)=x_i(g)+x_i(h)-2x_i(g)x_i(h)$ gives $\delta x_i=2\alpha_i$, and hence $\delta\alpha_i=0$. Likewise the definition of $z_p$ gives

\[
\delta z_p=A_p-\alpha_p.
\]

Expanding the displayed $S_{ij}$ using the same binary identity gives precisely

\[
(\delta S_{ij})(g,h,k,l)
=x_j(g)x_j(h)x_i(k)x_i(l)
-x_i(g)x_i(h)x_j(k)x_j(l).
\]

Thus its sign is $\alpha_j\smile\alpha_i-\alpha_i\smile\alpha_j$, as claimed. This sign also passes a quick asymmetric test: at $(g,h,k,l)=(e_i,e_i,e_j,e_j)$, $i\ne j$, the coboundary is $-1$.

The diagonal term in $\delta H_0$ is $M_{ii}\alpha_i\smile\alpha_i$. For $i<j$, the two terms combine to

\[
(M_{ij}+M_{ji})\alpha_i\smile\alpha_j
+M_{ji}(\alpha_j\smile\alpha_i-\alpha_i\smile\alpha_j)
=M_{ij}\alpha_i\smile\alpha_j+M_{ji}\alpha_j\smile\alpha_i.
\]

Therefore $\delta H_0=\sum_{p<q}A_p\smile A_q$. Integrality follows exactly from $N_i\equiv0\pmod4$ and $N_{ij}\equiv0\pmod2$: $M_{ii}=\binom{N_i}{2}$ and $M_{ij}+M_{ji}=N_iN_j-N_{ij}$ are even. These formulas count ordered positions in the list of lines, so repeated characters cause no problem.

The degree-sensitive Leibniz rule gives

\[
\delta P_0=\sum_{p<q}\bigl(
\delta z_p\smile A_q+A_p\smile\delta z_q-\delta z_p\smile\delta z_q
\bigr)
=\sum_{p<q}(A_p\smile A_q-\alpha_p\smile\alpha_q).
\]

Consequently $\delta(H_0-P_0)=C_W$. All these cochains are normalized. Trivial characters contribute zero, and no additional assumption on distinctness or the order of the character list is needed.

## Averaging and change of primitive

Since $\delta p=2\alpha_p$, the real cochain $R_W=\frac12\sum_{p<q}p\smile\alpha_q$ satisfies $\delta R_W=C_W$. Thus $D_W=H_W-R_W$ is closed.

For any closed real three-cochain $D$, average the equation $\delta D(a,g,h,k)=0$ over $a$. Translation invariance of the finite sum gives

\[
0=D(g,h,k)-b(h,k)+b(g+h,k)-b(g,h+k)+b(g,h),
\]

where $b(g,h)=|K|^{-1}\sum_aD(a,g,h)$. Hence $\delta b=D$, with the positive sign stated in the note. It follows that

\[
\delta\exp(2\pi i b_W)=\exp(-2\pi iR_W),
\]

because $H_W$ is integral.

If $H_W$ is replaced by $H_W+Z$ for an integral closed three-cochain $Z$, write $v(g,h)=|K|^{-1}\sum_a Z(a,g,h)$. Then $\delta v=Z$, so $T=\exp(2\pi iv)$ is a normalized two-cocycle. On the abelian group $K$, its commutator $T(g,h)/T(h,g)$ is an alternating bicharacter. This proves precisely the claimed change of $Q_W$; it does not assert that the original $Q_W$ is a bicharacter. For elementary abelian $K$, every such correction takes values in $\{\pm1\}$.

## Independent certificate calculation

The eight masks in the note all have value one on $t=e_0$. Their underlying real multiplicities are two, so the rank is sixteen. Every sign weight is $0$, $8$, or $16$, and every pair intersection is divisible by four. No character is trivial on both $t$ and $h$, for any $h$.

The three reported values can also be recovered without relying on the companion's printed residues. Put $L_p(g)=\sum_i p_i x_i(g)$ and $\Delta(g,h)=b_W(g,h)-b_W(h,g)$. In the average defining $\Delta$, the contribution of $R_W$ is symmetric in $g,h$. The diagonal and $x_i\smile\alpha_j$ terms of $H_0$ are symmetric as well. Averaging its remaining terms gives

\[
\Delta(g,h)=\frac14\sum_{i<j}M_{ji}\bigl(x_i(h)x_j(g)-x_i(g)x_j(h)\bigr)
-\frac12\sum_{p<q}\bigl(L_p(g)z_q(h)-L_p(h)z_q(g)\bigr).
\tag{1}
\]

Here the first coefficient follows from $\mathbb E_a[x_i(a+g)x_j(a)]=1/4$ for $i\ne j$, and the second from $\mathbb E_a A_p(a,g)=L_p(g)/2$.

For the specified ordering, $(M_{10},M_{20},M_{30})=(12,10,6)$. Also $L_p(t)=1$ and $z_p(t)=0$ for every line. Thus (1) gives

\[
\Delta(t,e_2)=-\frac52,\qquad
\Delta(t,e_3)=-\frac32,\qquad
\Delta(t,e_2+e_3)=-\frac{21}2.
\]

For the last value, the first term is $-4$, and $z_q(e_2+e_3)=1$ only for masks $13$ and $15$; their numbers of predecessors are six and seven, giving the additional term $-13/2$. Exponentiating proves all three values are $-1$.

Their product relation fails: $Q_W(t,e_2)Q_W(t,e_3)=+1\ne Q_W(t,e_2+e_3)$. Multiplication by any bicharacter preserves this failure in the fixed-$t$ row, so it cannot make that row identically one. This validates the stated gauge diagnostic and its limited conclusion.

## Companion check

The command `uv run research/lin-pei-divisibility/msg/clifford_c2_cochain_probe_2026_10_06.py` exited successfully. It checked $\delta H_W=C_W$ on all $4^4=256$ four-tuples of the rank-two example and all $16^4=65536$ four-tuples of the rank-four example. Its `eps` variable is $2\Delta$, so residues modulo two correctly encode $Q_W=\exp(\pi i\,\mathrm{eps})$.

The rank-four printed row has residue one at masks $4$, $8$, and $12$, agreeing with the independent calculation. Both examples have only residues zero and one on nonzero Euler pairs. The rank-four output also has half-integer residues on some other pairs, which is consistent with the note's restriction of its sign assertion to nonzero Euler pairs.

A minor testing distinction: the program asserts the integral-cochain identity, while the certificate values and the absence of nonintegral phases on nonzero pairs are printed rather than asserted. The inspected output establishes those finite claims in this run, and the exact calculation above independently proves the three-value certificate. No correction to the mathematical note is required.
