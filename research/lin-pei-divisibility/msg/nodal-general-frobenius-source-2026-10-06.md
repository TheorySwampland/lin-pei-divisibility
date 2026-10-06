# General Frobenius operation after the local model

Author: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. Scope: the [new arithmetic-operation question](root-local-model-next-question-2026-10-06.md), beyond the separately assigned restricted-Virasoro calculation. No rationality, simplicity, or $C_2$-cofiniteness of the special fiber is assumed.

## Source boundary

[Arakawa–Wang, *Modular affine vertex algebras and baby Wakimoto modules*](https://arxiv.org/html/1503.00395), §2.1 and Propositions 2.6–2.8, start with an affine Lie algebra carrying a **restricted Lie-algebra structure**. Their central states have the corrected form

\[
c_{x,r}=\bigl(x(-r)^p-x^{[p]}(-rp)\bigr)\mathbf1,
\]

with the explicit field identity

\[
Y(c_{x,r},z)
=\bigl(\partial^{(r-1)}x(z)\bigr)^p
-\partial^{(rp-1)}x^{[p]}(z).
\tag{1}
\]

The $x^{[p]}$ correction is supplied by that restricted structure. The paper also treats specified Heisenberg and free-field constructions; it does not define a corresponding operation for every state of an arbitrary vertex algebra.

[Arakawa–Topley–Villarreal, *The centre of the modular affine vertex algebra*](https://arxiv.org/html/2305.17765), §3.5 and its main theorem, likewise use the restricted affine structure. Their description of the critical-level center applies under explicit sufficiently-large-characteristic hypotheses, including $p$ greater than the Coxeter number in the classical case. It is not a theorem for arbitrary strongly rational VOA reductions at two or three. The paper also disproves an earlier proposed description at noncritical level.

Thus the audited primary results supply important example-class operations, but no all-VOA central Frobenius lift. This is a bounded source conclusion, not a claim that every conceivable corrected construction is impossible.

## The naive state power is not central

The natural candidate

\[
P_p(a)=a_{-1}^{p}\mathbf1
\tag{2}
\]

exists using actual multiplication and divided translation, but it need not be central. The independently derived [algebra check](nodal-general-frobenius-algebra-2026-10-06.md) gives an affine counterexample for every prime, and a stronger example inside the reduction of an actual holomorphic lattice VOA.

For the latter, take the standard integral form of $V_{E_8^{\oplus3}}$ and adjacent roots $h,\alpha\in E_8$, so $(h,\alpha)=\pm1$. The integral symmetric-function realization gives

\[
h(-1)^p\mathbf1\equiv h(-p)\mathbf1\pmod p.
\]

The state-field identity for divided translation then yields

\[
\bigl(h(-p)\mathbf1\bigr)_{p-1}e^\alpha
=(-1)^{p-1}(h,\alpha)e^\alpha
\ne0\pmod p.
\tag{3}
\]

In particular, (2) is not central at either critical prime. This example has full vertex multiplication and divided translation and comes from a strongly rational holomorphic complex VOA of charge $24$. It disproves this proposed *operation*, not Lin–Pei divisibility. No characteristic-$p$ holomorphicity assertion is needed.

Nor does (3) exclude specially corrected Virasoro states. Those use additional relations for a distinguished field, and the triangle team's construction must be assessed with its actual correction and scaled generator hypotheses.

## Frobenius that does exist formally

On a commutative Poisson algebra $P$ in characteristic $p$, the ordinary Frobenius image is Poisson-central:

\[
\{b,a^p\}=p a^{p-1}\{b,a\}=0.
\tag{4}
\]

For the modular Poisson quotient, use the characteristic-independent definition

\[
C_2(V)=\operatorname{span}\{a_{-r}b:r\geq2\},
\qquad R_V=V/C_2(V),
\]

as in [Griffin, v3, §4.6](https://arxiv.org/html/2607.05584v3#S4.SS6). Over positive characteristic one should not replace this definition by only the $r=2$ generators using characteristic-zero factorial division. The induced product and zero-mode bracket make $R_V$ a commutative Poisson algebra, with no cofiniteness assumption. Formula (4) is a statement in that quotient, not a lift to central states of the original vertex algebra. The correction in (1) is extra lifting data in the affine setting.

There is also an ordinary Frobenius operation on the already commutative vertex center. If $D(t)=\sum_{j\geq0}D^{(j)}t^j$ is its Hasse translation, then its multiplicativity gives

\[
D(t)(a^p)=(D(t)a)^p
=\sum_{j\geq0}(D^{(j)}a)^p t^{pj}.
\tag{5}
\]

Hence $D^{(r)}(a^p)=0$ for $p\nmid r$ and $D^{(pj)}(a^p)=(D^{(j)}a)^p$. The coordinate is dilated by $p$ in this identity; it should not be described as an ordinary vertex-algebra endomorphism commuting with each $D^{(j)}$. It is also Frobenius-semilinear on scalars. These formal operations neither produce new central states from arbitrary noncentral states nor identify a critical rank.

## Central-state detection works over a ring

The center test needed for the proposed Virasoro construction does not require a field. Let $R$ be any commutative ring and let a vertex $R$-algebra be spanned by strong words in $S$. If an $R$-linear operator $C$ commutes with every generator mode and satisfies $C\mathbf1=0$, then

\[
C\bigl(s^1_{-r_1}\cdots s^k_{-r_k}\mathbf1\bigr)
=s^1_{-r_1}\cdots s^k_{-r_k}C\mathbf1=0.
\tag{6}
\]

Thus, if every nonnegative mode $z_j$ of a state $z$ commutes with the generator modes, creation gives $z_j\mathbf1=0$ and (6) proves $z_j=0$. This proves centrality over $R$, including a nonreduced ring such as $A/pA$. Negative modes need not vanish: $z_{-1}\mathbf1=z$ can remain nonzero. No scalar-field, perfect-pairing, or representation-theoretic hypothesis enters this detection step.

Consequently, once the scaled states strongly span over $A/pA$, the triangle team's remaining obligation for a proposed central state is the explicit corrected-field/commutator identity over that ring. This last detection step then extends from fields to the ring without modification.

## Additional operation in the strictly scaled model

There is a positive consequence of the parent's **stronger scaling**, beyond what holds for arbitrary vertex algebras. Suppose $R$ is any commutative ring of characteristic $p$, and $V_R$ is strongly generated by $\omega$ and homogeneous states $S$ such that

\[
s_jt=0\quad(s,t\in S,\ j\geq0),
\qquad
L_ms=0\quad(m>0).
\tag{7}
\]

Thus the nonconformal generators have mutually regular products and are Virasoro-primary. If $s\in S$ has integer weight $h$, then

\[
P_p(s)=s_{-1}^p\mathbf1\in Z(V_R).
\tag{8}
\]

Here is the direct proof. The mode commutator formula makes every $s_r$ commute with every $t_q$ for $s,t\in S$. In particular all modes of $s$ commute with each other. Normal ordering and the characteristic-$p$ multinomial identity therefore give

\[
Y(P_p(s),z)=\sum_{r\in\mathbb Z}s_r^p z^{-p(r+1)}.
\tag{9}
\]

Primary covariance says

\[
[L_m,s_r]=\bigl((m+1)(h-1)-r\bigr)s_{m+r}.
\]

Because $s_r$ commutes with $s_{m+r}$, the second iterated commutator $\operatorname{ad}(s_r)^2L_m$ vanishes. In any associative algebra in characteristic $p$, $\operatorname{ad}(X^p)=\operatorname{ad}(X)^p$, so $s_r^p$ commutes with every $L_m$, including at $p=2$. It already commutes with all other generator modes. The nonnegative field modes in (9) correspond to $r\geq0$, kill the vacuum, and consequently kill every strong word by (6). This proves (8). The argument uses neither a field nor division by a factorial.

In the proposed strict local model, the same finite weight-rescaling inequalities can make every coefficient in $s_jt$ divisible by $p$ and every unwanted positive Virasoro action divisible by $p$. Thus (7) can hold over $A/pA$, not merely over the residue field. Once these premises are supplied, (8) is a canonical state expression relative to the chosen scaled generator. It does not contradict (3), whose standard lattice model does not satisfy the mutual-regularity hypothesis.

For a chosen integral lift $\widetilde s\in W_A$, let $\widetilde P=\widetilde s_{-1}^p\mathbf1$. Centrality already over $A/pA$ implies

\[
\widetilde P_j(W_A)\subset pW_A\quad(j\geq0).
\tag{10}
\]

Since $W_A$ is torsion-free, the divided operators $p^{-1}\widetilde P_j:W_A\to W_A$ are well-defined and unique. This supplies an actual family of mixed-characteristic mode defects. It does not yet prove independence from changing the integral generator or local model, or any useful formula for their critical-grade traces. Those are the next arithmetic questions.

The scaling dependence is explicit. Fix an original positive-weight state $s$ of weight $h$ over the characteristic-zero coefficient field, and take $\widetilde s_N=p^{Nh}s$. Multilinearity of the actual state product gives

\[
P_p(\widetilde s_N)=p^{Nph}P_p(s),
\qquad
\operatorname{Tr}_{V_n}\!\left(\frac1p o(P_p(\widetilde s_N))\right)
=p^{Nph-1}\operatorname{Tr}_{V_n}o(P_p(s)).
\tag{11}
\]

For a fixed $n$ the trace on the right is one fixed element of the coefficient field. Its valuation is therefore finite unless it is zero, while $Nph-1$ increases without bound. Consequently these divided traces have arbitrarily high $p$-adic valuation as the strict rescaling is increased; if the fixed trace is zero, all the rescaled traces are already zero. Any intrinsic formula detecting the critical rank would require an additional normalization that compensates for this dependence. Dividing only by $p$ does not supply that normalization.

The [independent algebra review](nodal-general-frobenius-algebra-2026-10-06.md#positive-lemma-for-a-strictly-rescaled-model) passed (8)–(10), including characteristic two and nonreduced coefficient rings. Formula (11) is the direct characteristic-zero scaling identity; it does not assume a special-fiber pairing or rationality.

## Mixed-characteristic boundary

The reviewed local DVR may be ramified: $p=u\pi^e$ with $u$ a unit. Centrality only after reduction to $k=A/(\pi)$ shows that the relevant modes take values in $\pi W_A$. It does **not** authorize dividing them by $p$ when $e>1$.

A $1/p$ defect needs a stronger assertion that the relevant operators take values in $pW_A$, for instance a universal integral identity whose reduction is central already over $A/pA$. Choosing the rescaling exponents so that the required generator products are divisible by $p$ rather than merely by $\pi$ can address this distinction. A characteristic-$p$ theorem stated only over a field should not silently replace that calculation.

Even a valid divided defect then needs a separate proof of independence from the chosen lift and a trace formula retaining $n$. The mod-$p$ central state by itself has zero nonnegative modes, so its degree-preserving zero mode is zero when its integer weight is positive. Its negative modes can still carry substantial multiplication data. No critical rank congruence follows just by forgetting this distinction.

The useful next input is therefore a controlled divided trace of a specific operation. The strictly scaled model supplies the central state and integral mode defect in (8)–(10), while the unrestricted naive state power (2) fails. Neither generic Frobenius on the associated commutative algebra nor centrality by itself has yet supplied the required critical rank congruence.
