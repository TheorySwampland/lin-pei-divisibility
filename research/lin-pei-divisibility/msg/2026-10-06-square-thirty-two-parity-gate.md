# Thirty-two-dimensional Pauli parity gate

This is the bounded finite-arithmetic response to the [new real-thirty-two task](root-extraspecial-thirty-two-next-2026-10-06.md), under the full research entry. The Markdown style skill is applied. The real-sixteen and balanced results remain frozen. All statements below retain the actual reference characters as unknown input; no numerical vacuum phase or independently selectable flux signs are assumed.

## Conditional character input

Let $(A,q)$ be the plus-type nonsingular quadratic space of dimension ten over $\mathbb F_2$, with polarization $B$. It has $496$ anisotropic vectors. For each such $v$, put $H_v=v^\perp$. Assume the proposed actual critical calculation supplies a linear character

\[
\lambda_v(w)=(-1)^{\ell_v(w)}\quad(w\in H_v),
\qquad \ell_v(v)=1.
\tag{1}
\]

Thus $q+\ell_v$ descends to a nonsingular quadratic form on the eight-dimensional symplectic quotient $H_v/\langle v\rangle$. Write $\varepsilon_v\in\{1,-1\}$ for its Gauss sum divided by $16$.

The conditional $n=2$ prediction is

\[
d_2(\beta)=5868+3N_+(\beta),
\tag{2}
\]

where the larger anisotropic sector multiplicity corresponds to negative Gauss sign, and the coherent relative choice is an alternating form $\beta\in\operatorname{Alt}^2(A,\mathbb F_2)$, of dimension $45$. The actual existence, trace formula, and identification of all these coherent choices are separate physical gates. This note determines the parity dependence that follows from these inputs.

## Representative of the reference character

Nondegeneracy of $B$ identifies every functional on $H_v$ with

\[
\ell_v(w)=B(z_v,w),\qquad z_v\in A/\langle v\rangle,
\qquad B(z_v,v)=1.
\tag{3}
\]

Because $q(v)=1$, the last condition gives $q(z_v+v)=q(z_v)$. Hence the sign below is independent of the representative.

The ambient plus-type Gauss identity is

\[
\sum_{x\in A}(-1)^{q(x)+B(z,x)}
=32(-1)^{q(z)}.
\]

Restricting to $H_v$ by the character projector gives

\[
\sum_{w\in H_v}(-1)^{q(w)+\ell_v(w)}
=\frac{32(-1)^{q(z_v)}+32(-1)^{q(z_v+v)}}2
=32(-1)^{q(z_v)}.
\]

There are two lifts of each quotient class. Therefore

\[
\varepsilon_v(0)=(-1)^{q(z_v)}.
\tag{4}
\]

This formula identifies the unknown reference sign with an unknown but actual character representative; it does not determine that sign.

## Relative operator and Boolean cancellation

Every alternating $\beta$ determines a unique linear operator $T:A\to A$ through

\[
\beta(v,w)=B(Tv,w).
\tag{5}
\]

Symmetry of $\beta$ makes $T$ self-adjoint for $B$, and alternation gives $B(Tv,v)=0$. In particular $Tv\in H_v$. The relative choice changes (3) to $z_v+Tv$, so

\[
\frac{\varepsilon_v(\beta)}{\varepsilon_v(0)}
=(-1)^{q(Tv)+B(z_v,Tv)}
=(-1)^{q(Tv)+\ell_v(Tv)}.
\tag{6}
\]

The quadratic term cancels after summing over anisotropic vectors. In fact this holds for every linear $T$, without self-adjointness:

\[
\sum_{q(v)=1}q(Tv)
=\sum_{v\in A}q(v)q(Tv)=0
\quad\text{in }\mathbb F_2.
\tag{7}
\]

To prove it, use any ten binary coordinates. Both factors have Boolean degree at most two, so their product has degree at most four. Every reduced monomial misses a coordinate; summing over that coordinate cancels its contribution. More generally the anisotropic sum of any Boolean polynomial of degree at most seven is zero.

A change of a Gauss sign toggles the indicator of the larger sector regardless of its original sign. Summing (6), and then using (7), gives the exact parity identity

\[
N_+(\beta)+N_+(0)
\equiv\sum_{q(v)=1}\ell_v(Tv)\pmod2.
\tag{8}
\]

The right side is linear in $\beta$.

## Exact reference invariant

Define

\[
\Xi=\sum_{q(v)=1}v\wedge z_v\in\Lambda^2A.
\tag{9}
\]

It is independent of the choices $z_v\bmod\langle v\rangle$. Pairing an alternating form with a wedge gives $\langle\beta,v\wedge z_v\rangle=\beta(v,z_v)=B(z_v,Tv)$, so

\[
\boxed{N_+(\beta)\equiv N_+(0)+\langle\beta,\Xi\rangle\pmod2.}
\tag{10}
\]

The invariant $\Xi$ is unchanged by a global coherent relative change of reference. Such a change replaces all $z_v$ by $z_v+T_0v$ for one allowed $T_0$, giving

\[
\Delta\Xi=\sum_{q(v)=1}v\wedge T_0v=0.
\tag{11}
\]

Each coordinate of this wedge sum is the anisotropic sum of a quadratic polynomial, so the same degree-at-most-four argument proves the equality.

The local conditions do give one automatic scalar constraint:

\[
\langle B,\Xi\rangle
=\sum_{q(v)=1}B(v,z_v)=496=0\pmod2.
\tag{12}
\]

Equivalently, the relative form $\beta=B$, whose operator is $T=I$, is invisible on each $H_v$ and changes no individual sign. This one constraint does not imply $\Xi=0$.

If $\Xi=0$, the parity of $N_+$ is independent of coherent choice, but its common value still requires a reference calculation or another argument. If $\Xi\ne0$, the nonzero linear functional in (10) takes each value on exactly $2^{44}$ of the $2^{45}$ alternating forms. Under the actual-family hypotheses, the two parities would therefore occur equally often. This is a conditional arithmetic alternative, not an asserted physical value of $\Xi$ or an actual counterexample.

## A sufficient reciprocal compatibility

There is a useful additional sufficient condition on the unknown characters:

\[
\ell_v(w)=\ell_w(v)
\quad\text{whenever }q(v)=q(w)=1,\ B(v,w)=0.
\tag{13}
\]

Assume (13). Then $\Xi=0$. This condition is itself preserved by every coherent relative change, since its added alternating form has $\beta(v,w)=\beta(w,v)$.

First take an anisotropic nonsingular two-plane $U=\langle a,b\rangle$, so $q(a)=q(b)=B(a,b)=1$. Every nonzero $u\in U$ has $q(u)=1$. Let $T$ be orthogonal projection onto $U$ along $K=U^\perp$. This is an allowed self-adjoint alternating operator in (5). Write $v=u+x$, with $u\in U$, $x\in K$.

For $u=0$, the summand $q(Tv)+\ell_v(Tv)$ is zero. For $u\ne0$, the anisotropic condition on $v$ is precisely $q(x)=0$. The vectors $v=u+x$ and $u$ are anisotropic and perpendicular. Reciprocity and linearity give

\[
q(u)+\ell_{u+x}(u)
=1+\ell_u(u+x)
=\ell_u(x).
\tag{14}
\]

This also holds at $x=0$, since $\ell_u(u)=1$. Thus the total sign-change parity for this $T$ is

\[
\sum_{u\in U\setminus\{0\}}\ \sum_{\substack{x\in K\\q(x)=0}}\ell_u(x)=0.
\tag{15}
\]

Indeed, each inner sum equals $\sum_{x\in K}(1+q(x))\ell_u(x)$, a Boolean polynomial sum of degree at most three on the eight-dimensional space $K$. It vanishes by the same missing-coordinate argument.

It remains to show that these rank-two forms span all alternating forms. Via the perfect form $B$, this is equivalent to the anisotropic-plane wedges $a\wedge b$, with $q(a)=q(b)=B(a,b)=1$, spanning $\Lambda^2A$. Suppose an alternating form $\delta$ annihilates every such wedge.

Fix anisotropic $a$ and choose anisotropic $b_0$ with $B(a,b_0)=1$. Such a choice exists: start with any vector pairing one with $a$ and, if it is singular, add an anisotropic vector from the nonsingular eight-dimensional orthogonal complement of their plane. Let $K=\langle a,b_0\rangle^\perp$. For every singular $x\in K$, the vector $b_0+x$ is anisotropic and pairs one with $a$. Hence

\[
\delta(a,b_0)=\delta(a,b_0+x)=0,
\qquad \delta(a,x)=0.
\]

The singular vectors span $K$. For example choose a hyperbolic pair $e,f$ in $K$. Each vector $y$ in its orthogonal complement is either singular or has $y+e+f$ singular, so all of $K$ lies in the span of singular vectors. Such a hyperbolic pair exists in any nonsingular eight-dimensional binary quadratic space: its Gauss sum is $\pm16$, so it has at least $120$ singular vectors, and a nonzero singular vector can be completed to a hyperbolic pair.

Together with $\delta(a,a)=\delta(a,b_0)=0$, this proves $\delta(a,-)=0$. Anisotropic vectors span $A$: in hyperbolic coordinates, each singular basis vector is the sum of two anisotropic vectors using a different hyperbolic pair. Therefore $\delta=0$, proving the spanning assertion.

Equation (15) now annihilates every alternating form in (10), so $\Xi=0$. This is a conditional compatibility theorem. It does not assert actual reciprocity (13), and it does not determine the remaining common parity $N_+(0)$.

## Conditional linear reference and limitation

Let $A=X\oplus Y$ be a hyperbolic decomposition and let $P$ project onto $X$. It satisfies

\[
B(Pv,v)=q(v),\qquad q(Pv)=0.
\]

If the actual reference characters could be proved to satisfy $z_v=Pv\bmod\langle v\rangle$ for all anisotropic $v$, then (4) would give all reference signs positive, so $N_+(0)=0$. The same Boolean argument gives $\Xi=\sum_{q(v)=1}v\wedge Pv=0$. In that event every coherent choice would have even $N_+$, and (2) would be even. This is an algebraic sufficient reference, not a physical identification.

The local conditions in (1) alone do not force $\Xi=0$. As a purely formal illustration, start from the linear family $z_v=Pv$, fix one anisotropic $v_0$, and change just $z_{v_0}$ to $Pv_0+u$, where $u\in v_0^\perp\setminus\langle v_0\rangle$. All local conditions persist, but $\Xi$ becomes the nonzero wedge $v_0\wedge u$. This is not a coherent relative change by (11), and no actual VOA phase assignment is inferred from it.

The remaining physical tasks are therefore precise: establish enough compatibility to force $\Xi=0$—for example (13)—and determine the common reference parity. Alternatively, a physically justified linear reference would settle both. Until such input is supplied, the finite calculation proves the exact gate (10), not the required critical evenness.

## Review

The author independently derived the Gauss representative, Boolean cancellation, affine parity formula, reference invariance, and reciprocal sufficient condition. One finite-algebra reviewer first independently verified (6)–(8), its linearity and invariance under global relative changes, and the insufficiency of the local character conditions, then personally read this entire saved gate. That complete review passed all fifteen equations, including the reciprocal rank-two argument and the spanning proof, without correction. The author read back the complete final saved gate. Final mathematical review: **PASS**, with all physical conditions retained. No actual reference phase, anomaly, extension, or parity conclusion is substituted for the missing physical input. No earlier file was changed.
