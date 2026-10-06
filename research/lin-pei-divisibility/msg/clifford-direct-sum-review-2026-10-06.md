# Review of the direct-sum Clifford phase

Reviewer: `clifford_formula`. Date: 2026-10-06. Reviewed [the proposed direct-sum note](clifford-direct-sum-phase-2026-10-06.md) against formulas (14)–(16) of [the frozen theorem](../work/framed-clifford-phase.md). Verdict: **PASS**, within the algebraic scope explicitly stated there.

## Ordered sum

Each $E$ term has arguments of the form $d_i u$ or $d_i d_j$. Such words have weight divisible by four in each summand. The cross term in the concatenated-coordinate formula is therefore zero. All divided-weight terms use integer quantities that add before reduction modulo two. Thus $h_i$, $f_{d_i,d_j}$, and the fourth-intersection term each add, proving the formula for $T$ on every pair. No injectivity of the coordinate representation is used.

## Permutation

For one inversion of coordinates $i,j$, the change in $E(a,b)$ is $a_i b_j+a_j b_i$, the polarization of $a_i a_j$. Summing proves equation (2). The change of $h_i(u)$ is exactly

\[
q_\pi(d_i u)+\sum_jy_jq_\pi(d_i d_j).
\]

The change of the pair term is the polarization of $q_\pi$ on $d_i u,d_j u$. Thus summing the changed single and pair terms gives $q_\pi(\beta u)$ plus the displayed bilinear $B_\pi$. There is no change in the fourth-intersection term. Since $d_1=t$ has all coordinates one,

\[
(B_\pi)_{ii}=q_\pi(d_i)=(B_\pi)_{1i}.
\]

Consequently $B_\pi(v,v)=B_\pi(v,t)$ and the stated singularity condition follows. This calculation is valid with dependent basis images as well.

## Spin choice

At first argument $t$, the formula becomes $h_1(v)$, whose linear term vanishes. Its quadratic coefficient is $E(d_i,d_j)$. At second argument $t$, every $h_i(t)$ vanishes, the half-intersection in $f$ is even, and the triple-intersection term is even. This proves both expressions in equation (4).

On the image code, $E$ is symmetric because intersection weights are even and alternating because every codeword has weight divisible by eight. Hence the quadratic function in (4) polarizes to $E$. The ordered Clifford product has cocycle $E$ on this code (also with negative-square Clifford generators, since the extra intersection parity vanishes). The correction $(-1)^s$ therefore gives a group homomorphism. Its value on $t$ is the oriented volume element, since $s(t)=0$. This is a concrete normalized Spin splitting, rather than only a proof of the vanishing of $w_2$.

## Kernel

For two contiguous octads and abstract basis images $t=a+b$, $d_2=d_3=a$, the $E$ terms vanish and the only odd linear coefficients in (15) are $a_{22}=a_{33}=1$. All half-weight and fourth-intersection terms are even. Thus

\[
T(x,y)=x_2y_2+x_3y_3,
\]

exactly as claimed. The effective two-dimensional reference pulls back to $(x_2+x_3)(y_2+y_3)$; their difference is the alternating form $x_2y_3+x_3y_2$, with $t$ in its radical. This verifies both the example and its interpretation as ordinary discrete torsion.

No conclusion about virtual geometric trivializations, the String reference, or a sigma character follows from these identities alone. The note correctly retains those limits.
