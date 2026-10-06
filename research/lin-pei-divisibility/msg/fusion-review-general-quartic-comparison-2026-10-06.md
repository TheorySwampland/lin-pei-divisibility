# Review of the general quartic physical target and pointwise comparison

**Verdict: PASS.** The actual-target assertion for every $N=8m$, $m\ge1$, in [the quartic sigma candidate](modular-c4-sigma-candidate-2026-10-06.md) is correct. The Fourier expansion and exact phase comparison in [the pointwise note](modular-c4-pointwise-comparison-2026-10-06.md) also pass. This review independently derives the actual lattice, all relevant sector selections, and the pointwise equality from the candidate's spectral formulas (6)–(7). Their cubical carry derivation is assigned to the separate spectral reviewer.

The already reviewed $N=24$ construction remains frozen in [fusion-quartic-gso-orbifold-2026-10-06.md](fusion-quartic-gso-orbifold-2026-10-06.md). The calculations below generalize it without assuming the spectral comparison.

## Actual target for every rank

Write

\[
N=8m,
\quad v=\tfrac14(1^N),
\quad s=2v,
\quad D=D_N,
\quad L=D_N^+=D\cup(s+D),
\]

and put $D_\delta=D+\delta e_1$, $\beta_\delta=v+\delta e_1$. Because $N$ is divisible by eight, $L$ is even unimodular and the positive-chirality parity extension is $V_L$. The two actual quotient involutions are

\[
g_\delta=\exp(2\pi i\beta_\delta(0)),
\qquad \delta\in\{0,1\}.
\]

They have exact order two: $2\beta_\delta=s+2\delta e_1\in L$, and each acts nontrivially on the root $e_1+e_2$. As in the rank-twenty-four proof, the shift sign in Li's convention makes no difference to the sets because $2\beta_\delta\in L$.

The full shifted momentum set has the exact decomposition

\[
L+\beta_\delta
=(v+D_\delta)\cup(-v+D_\delta).
\tag{1}
\]

Here $s+v=3v=-v+(1^N)$ and $(1^N)\in D$. The nearest vector in $v+D_0$ is $v$, of squared norm $N/16=m/2$. Requiring odd coordinate sum forces one cheapest correction from $1/4$ to $-3/4$, increasing that squared norm by $1/2$. Thus

\[
\rho(g_\delta)=\frac{m+\delta}{4},
\qquad \operatorname{type}(g_\delta)=m+\delta\pmod2.
\tag{2}
\]

Put $K=\{z\in\mathbb Z^N:\sum z_i\equiv0\pmod4\}$. The fixed lattice is exactly

\[
L_0=K\cup(s+2\delta e_1+K).
\tag{3}
\]

For an integer vector $z\in D$, fixedness requires $\sum z_i\equiv0\pmod4$. For $s+z$, use $(\beta_\delta,s)=m+\delta/2$ to obtain $\sum z_i\equiv2\delta\pmod4$.

Let $r=\sum z_i$ with $z\in D_\delta$. Since $z^2\equiv r\pmod2$, the conformal energies of the two halves of (1) satisfy

\[
\frac{\|v+z\|^2}{2}\equiv\frac{3r+m}{4}\pmod1,
\qquad
\frac{\|-v+z\|^2}{2}\equiv\frac{r+m}{4}\pmod1.
\tag{4}
\]

The integral-weight pieces therefore require respectively $r\equiv m$ and $r\equiv-m\pmod4$. These congruences have the required parity $r\equiv\delta\pmod2$ exactly when

\[
\delta\equiv m\pmod2.
\tag{5}
\]

The other lift has no integral-weight vectors in its twisted module. For the matching lift, set $c=v+me_1$. The two selected momentum cosets are $c+K$ and $-c+K=3c+K$, while (3) is $K\cup(2c+K)$.

The stated lattice

\[
L_m=K+\mathbb Zc
\]

is indeed even unimodular: $K$ has determinant $16$, $c\in K^*$, $c^2=m(m+1)$ is even, and $c$ has order four modulo $K$ because $4c=(1^N)+4me_1\in K$. Thus $[L_m:K]=4$ and $\det L_m=1$.

All required positivity assertions hold for every $m\ge1$. In particular, the matching twisted minimum is $1/2$ when $m=1$ or $m=2$; it need not itself be integral. Its uniquely selected integral-weight eigenspace is still the one used above. The nonvacuum untwisted eigenspace has positive integral weight. The type-zero existence theorem therefore applies, and the same one-dimensional intertwiner and $H^2(C_2;\mathbb C^\times)=0$ argument identifies the actual cyclic orbifold with $V_{L_m}$ as an extension of $V_{L_0}$. The precise cyclic type, eigenspace labeling, and extension result are [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16 and the following type-zero discussion](https://arxiv.org/html/1507.08142#S5).

Finally, $N/4=2m$ disjoint Hadamard blocks of order four lie in $K$, because each row sum is divisible by four. They give $N$ orthogonal vectors of norm four and hence a full $2N$-vector Ising frame. The scope statement is correct for all $m$: this comparison does not enlarge the framed class.

## Spin and String check

The two complex representations in the candidate have the same oriented underlying real representation. Reversing two complex planes preserves its real orientation. Their canonical special-unitary lifts differ by the Spin kernel element at $h$ because the sums of the terminal complex plane weights are $N$ and $N-4$; the correction exponent changes from $N/4=2m$ to $(N-4)/4=2m-1$. Their squares agree and are the positive volume lift of parity.

The integral Chern calculations also hold in every rank. With $x\in H^2(BC_4;\mathbb Z)$,

\[
c_1(W_0)=Nx=0,
\quad c_2(W_0)=\frac{N(N-1)}2x^2=4m(8m-1)x^2=0,
\]

and

\[
c_1(W_1)=(N-4)x=0,
\quad c_2(W_1)=\frac{(N-4)^2-N}{2}x^2
=4(8m^2-9m+2)x^2=0.
\]

For these actual special-unitary lifts, $\lambda=-c_2$ integrally, so both String obstructions vanish. The $H^3(BC_4;\mathbb Z)=0$ uniqueness statement concerns equivalence classes, as in the completed rank-twenty-four gate.

## Physical centralizer normalization

In the fermion sector with momenta $p=z+jv$, let $S=\sum z_i$ and define

\[
\Phi_j(h)|_p=e^{2\pi i(c,p)}=i^{S+3mj}.
\tag{6}
\]

Its values are fourth roots of unity. The difference $c-v=me_1$ pairs integrally with the original fermion lattice, so (6) implements its original $h$ action. It respects multiplication because it is a momentum character. Its invariants have $S\equiv-3mj=mj\pmod4$ and hence form $jc+K$.

In the Ramond sector $j=2$, formula (6) is $(-1)^m i^S$. The canonical $SU$ lift acts there as $i^S$, since $(v,s)=m$. Thus (6) matches exactly the Spin lift $s_{m\bmod2}$.

There is also a direct check of the normalized action on the whole quotient-twisted module, including its odd-flux phases. Put $\delta=m\bmod2$, $\beta=\beta_\delta$, and write its momentum as $p=x-\beta$ with $x\in L$. Since $c-\beta=(m-\delta)e_1$ pairs integrally with $L$,

\[
\Phi_c(p)
=q_{\mathrm{bare}}(x)e^{-2\pi i(c,\beta)},
\qquad q_{\mathrm{bare}}(x)=e^{2\pi i(\beta,x)}.
\]

Moreover,

\[
(c,\beta)=\frac{3m+\delta}{4}+m\delta,
\qquad \frac{\beta^2}{2}=\frac{m+3\delta}{4},
\]

whose sum is the integer $m+\delta+m\delta$. Since $(\beta,x)\in\frac12\mathbb Z$, this proves

\[
\Phi_c(p)
=q_{\mathrm{bare}}(x)e^{2\pi i\beta^2/2}
=e^{2\pi iL_0^{\mathrm{tw}}}.
\tag{7}
\]

Thus its invariant part is exactly the canonical integral-weight twisted eigenspace. The physical phase in (6) is consistent with the supplied Spin choice and with the actual bosonic quotient orbifold; it is not an arbitrary phase hidden by averaging.

## Independent pointwise calculation

Assume the candidate's spectral formulas (6)–(7), which are subject to the separate cubical carry audit. Expand its stated theta-one series before summing over either holonomy. The factor $(-i)^N$ is one, the temporal contribution from $N/2=4m$ is trivial, and the Gaussian square completion gives exactly

\[
\eta^{2N}E_\delta(A,B)
=\frac1{\eta^N}\sum_{z\in\mathbb Z^N}
i^{(A+2)S+mAB+2\delta(A+B+AB)}
q^{\|z+(B+2)v\|^2/2}.
\tag{8}
\]

Set $j=B+2$ and $k=A+2$ modulo four. Reducing $j$ by four translates $z$ by $(1^N)$, whose sum $8m$ is divisible by four, so no residual phase appears. The actual physical trace defined by (6) has the identical summand with constant exponent $3m(A+2)(B+2)$. Their constant-exponent difference modulo four is

\[
mAB+2\delta(A+B+AB)-3m(A+2)(B+2)
\equiv2(\delta-m)(A+B+AB)\pmod4.
\tag{9}
\]

For (5), this difference vanishes for every pair. Therefore the pointwise identity, not only its average, holds. Under Li's sign convention the flux index $j$ denotes the $h^{-j}$-twisted sector. The simultaneous parity shifts and this sign convention are explicitly accounted for in the pointwise note.

For the theta-characteristic convention used there, the temporal factor already contributes $i^{Njk/4}=i^{2mjk}$. Converting (6) therefore gives the multiplier $i^{3mjk-2mjk}=i^{mjk}$, exactly as stated. At $m=3$ this is $i^{3jk}$, agreeing with the independently frozen physical construction.

Summing (8) over the first spectral holonomy also reproduces the candidate's residue condition and sign:

\[
S\equiv-mB-2\delta(1+B)\pmod4,
\qquad (-1)^{(m+\delta)B}.
\]

For the matching lift the sign is positive and this condition becomes $S\equiv mj\pmod4$. These are exactly the four cosets of $L_m$. The average and its normalization therefore agree with the independently constructed physical character.

The general-rank lattice/type/frame assertions also passed a bounded second read by the independent lattice reviewer. No new group or unframed construction is asserted by this review.

## Final saved-file verdict

**PASS; no correction required.** The complete assembled [quartic fermion sigma comparison](../work/quartic-fermion-sigma-comparison.md) was read after assembly. Its actual Spin choices, general-rank orbifold construction, explicit centralizer action, normalized quotient projection, pointwise Fourier identity, averaged projection, parity complement, and scope preserve the verified statements above.

The bounded second reader also read this saved review and checked equation (7) on the entire quotient-twisted module, both odd-flux halves, the holonomy reductions, and the theta-characteristic multiplier. All passed. The [independent spectral audit](modular-c4-spectral-audit-2026-10-06.md), including its complete assembled-file verdict, was read in full; its carry reconstruction agrees with the spectral formulas used by this physical review.

The assembled parity-complement calculation has the correct coefficient: adding the two $C_4$ traces leaves $\frac12$ times the sum over the four even pairs, exactly the $C_2$ trace. Direct half-period values then give the stated $D_N^+$ theta series. At rank twenty-four, the current dimensions $1128$ and $624$ give characters $j+384$ and $j-120$, so the other normalized trace is $504\Delta^{-2}$.

The quotient-anomaly explanation also has the correct integral direction: inflation from $BC_2$ to $BC_4$ sends a degree-two generator to twice a generator, and therefore kills its square. This explains how the anomalous first bosonic quotient can coexist with the supplied global String trivialization. It introduces no contradiction with the type-zero result for the other Spin choice.

No additional test is needed after these matching exact derivations. This completes the physical saved-file gate. The quartic lane and its descendants are frozen; the result concerns this explicit cyclic-four family and does not claim a general finite-two-group or unframed theorem.
