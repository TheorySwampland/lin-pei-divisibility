# Cubic actual-action gate

Reviewer: `pfaffian_bridge`, with independent check by `lattice_lift_gate`. Date: 2026-10-06. **Result: PASS** for the group, chirality, and conjugacy assertions below. No twisted conformal weight, neighbor lattice, or trace assertion is included.

Let $P$ act on $\mathbb C^{24}$ by six disjoint coordinate three-cycles and six fixed coordinates. Put $t=-I_{24}$ and $K=\langle t\rangle\times\langle P\rangle$. Both matrices have complex determinant one, so $K\subset SU(24)\subset SO(48)$.

## Normalized Spin lift

The simply connected inclusion $SU(24)\to SO(48)$ has a unique lift to $\operatorname{Spin}(48)$. Relative to the complex orientation, the positive half-spin representation restricts to the even exterior algebra of $\mathbb C^{24}$, up to replacing it by the dual convention, which preserves parity. Therefore $t$ acts by $+1$ on $S^+$ and by $-1$ on $S^-$. This is the chirality of the lattice coset $s+D_{24}$ with $s=(1/2)^{24}$: its lowest weights have an even number of negative entries.

The lift of $t$ is the positively chosen Clifford volume element $\omega$. This can also be checked by the path with twelve complex phases $e^{iu}$ and twelve phases $e^{-iu}$, for $0\leq u\leq\pi$. It lies in $SU(24)$, and its Spin endpoint is $(-1)^{12}\omega=\omega$. Hence the normalized condition in equation (6) of [the semispin note](clifford-semispin-lift-obstruction-2026-10-06.md) holds. Its actual bosonic action on $V_{D_{24}^+}$ factors through $K/\langle t\rangle\cong C_3$.

## Conjugacy and exact order

Write $\zeta=e^{2\pi i/3}$. The complex spectrum of $P$ is

\[
1^{12},\quad\zeta^6,\quad\zeta^{-6}.
\]

Choose a unitary diagonalizer with the eigenvalues ordered as $\zeta,\zeta^{-1}$ six times, followed by twelve ones. Multiplying that diagonalizer by a scalar can make its determinant one without changing the conjugation. Thus there is a conjugator in $SU(24)$ identifying $P$ with the diagonal element having angle vector

\[
a=(1/3,-1/3)^6\oplus0^{12}.
\]

Since $\sum_i a_i=0$, the path $u\mapsto\operatorname{diag}(e^{2\pi iua_i})$ lies in $SU(24)$. Its integrated zero-mode action on the actual VOA is exactly

\[
A_a=\exp(2\pi i\,a(0)),
\]

with the canonical Spin lift along that path. There is no independently chosen central sign in this formula. The conjugator lifts to Spin and acts on the VOA by the already constructed current zero-mode action; it preserves chirality because it is complex linear and orientation preserving.

Now $3a\in D_{24}\subset D_{24}^+$, so unimodularity gives $A_a^3=1$ on the entire lattice VOA. Its action on the root exponential $e^{\varepsilon_1+\varepsilon_{13}}$ is multiplication by $\zeta$, proving that its order is exactly three and that its action on $V_{D_{24}}$ is nontrivial.

Finally, every other extension of that same actual $V_{D_{24}}$ action differs by the spinor-sign $\tau$. Since $\tau$ commutes with $A_a$,

\[
(\tau A_a)^3=\tau\neq1.
\]

That other extension has order six. Therefore $A_a$ is the unique order-three lift of the fixed current action, and the proposed $C_3$ action has no remaining semispin central ambiguity.
