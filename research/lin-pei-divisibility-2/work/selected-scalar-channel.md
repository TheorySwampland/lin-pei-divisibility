# Integral critical projector and selected scalar

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. A genus-zero coordinate-vacuum state realizes the critical energy projector through every finite cutoff. Consequently the entire physical state-order tower splits by energy, and every integral scalar multiple of the critical identity is an actual critical state operator. This settles the previously missing membership of \((g/\eta)I_{M_n}\) whenever \(g/\eta\in R\), in particular on the conformal-line branch used by the [full dyadic channel](full-dyadic-channel.md).

The selected torsion class and its annihilator can then be written explicitly. Its normalized trace remains \(n\dim V_n/12\). An actual old-level product relation lifts its idempotent defect, but that relation retains the selected value on both terms rather than proving it zero.

The subsequent [projector localization calculation](projector-holomorphic-relation.md) proves full truncated field-block control and realizes the entire normalized ambiguity by literal enlarged circle boundaries on the conformal-line branch for \(n\ge3\). An explicit elliptic kernel transports it to a grade-two mixed trace. The selected scalar cannot be nulled at the state level modulo the pairing ideal; the required cancellation must retain cyclic or trace information.

## A finite interpolation coordinate

Let \(M\) be an accepted coordinate-hull model over the DVR \(R\), at either prime, with fraction field \(K\). It has the given target VOA as generic fiber and a normalized integral invariant form \(B\). All state modes and the supplied coordinate distributions preserve the lattice. No condition on \(V_2\) is imposed in the projector construction.

Fix \(N\ge1\), put

\[
q_N=2N+2,\qquad
P_N(z)=\sum_{j=0}^{N}(-1)^j\binom{q_N}{j}z^j,
\]

and define

\[
\boxed{
\phi_N(z)=\frac{zP_N(z)}{(1-z)^{q_N}},
\qquad F_N(z)=z+t\phi_N(z)
}
\tag{1}
\]

over \(S_N=R[t]/(t^{N+1})\). The integer polynomial \(P_N\) is the degree-\(N\) truncation of \((1-z)^{q_N}\). Therefore

\[
\phi_N(z)=z+O(z^{N+2})\quad\text{at }0,
\qquad
\phi_N(z)=O(z^{-N-1})\quad\text{at }\infty.
\tag{2}
\]

In particular, \(F_N\) fixes zero and infinity, is congruent to the identity modulo the nilpotent parameter, and has its only finite pole at one.

Set

\[
g_N(x)=F_N(1+x)-1
=x+t\frac{(1+x)P_N(1+x)}{x^{2N+2}}.
\tag{3}
\]

Its correction has powers only \(x^{-j}\) with \(N+1\le j\le2N+2\), so it is a permitted finite negative coordinate. There is an exact uniformization identity

\[
F_N(1+g_N^{-1}(x))=1+x.
\tag{4}
\]

Let

\[
Z_N(t)=U(g_N)\mathbf1\in M\otimes_R S_N,
\qquad
f_N(x)=F_N(x),\qquad
h_N(x)=\frac1{F_N(1/x)}.
\tag{5}
\]

The vacuum state \(Z_N(t)\) is a finite sum of integral coordinate-distribution coefficients. Its two positive local coordinates satisfy

\[
\boxed{
f_N(x)=(1+t)x+O(x^{N+2}),
\qquad
h_N(x)=x+O(x^{N+3}).
}
\tag{6}
\]

All coefficients in this construction are integral. Only formal units, such as \(1+t\), are inverted.

## A state realizing every binomial energy value

Use the coordinate convention \(R(h)=U(h)^{-1}\) from the [genus-zero hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md). The same three-point comparison as in [the full descendant construction](full-dyadic-channel.md#the-exact-vector-comparison) gives, for homogeneous input \(u\) and test state \(v\),

\[
B\bigl(v,Y(Z_N(t),1)u\bigr)
=B\bigl(R(h_N)v,R(f_N)u\bigr).
\tag{7}
\]

The local correction at the insertion at one is the identity by (4). The possible scalar is exactly one: on the two external vacua, the original side is the vacuum component of \(U(g_N)\mathbf1\), equal to one, and both transformed positive-coordinate vacua are fixed. This uses the accepted characteristic-zero block covariance; integrality is obtained from the explicit lattice operations, without assuming an integral perfect pairing.

Suppose \(u,v\in M_m\) with \(m\le N\). In (6), the nonscaling incoming correction begins with \(L_{N+1}\), which kills every such input. The outgoing correction begins with \(L_{N+2}\) and likewise kills the test state. Thus

\[
R(f_N)u=(1+t)^m u,
\qquad R(h_N)v=v.
\tag{8}
\]

Pairing equal grades in (7) extracts the ordinary zero mode of each homogeneous component of \(Z_N\). Generic nondegeneracy of \(B\) then proves

\[
\boxed{
o(Z_N(t))|_{M_m}=(1+t)^m I_{M_m}
\qquad(0\le m\le N).
}
\tag{9}
\]

Both sides preserve the finite free \(R\)-lattices, so their characteristic-zero equality is integral. No completed outgoing vector is required for this matrix-entry argument.

For \(0\le k\le N\), put

\[
E_{N,k}=[t^k]Z_N(t)\in M.
\tag{10}
\]

Equations (9)–(10) give the exact physical state formula

\[
\boxed{o(E_{N,k})|_{M_m}=\binom mk I_{M_m}
\qquad(m\le N).}
\tag{11}
\]

In particular, the actual state

\[
\boxed{E_N=E_{N,N}}
\tag{12}
\]

acts as the identity on \(M_N\) and by zero on every preceding grade. It is a finite state depending on the cutoff \(N\); no assertion is made about its action on higher grades. This is consistent with the earlier exclusion of a single finite zero-mode expression having globally finite nonzero trace support.

Every nonconstant coordinate coefficient of \(U(g_N)\mathbf1\) has weight at least \(N+2\), because the negative coordinate in (3) starts with modes \(L_{-j}\) for \(j\ge N+2\). Thus every homogeneous component of \(E_N\) has weight strictly greater than \(N\).

## The physical tower splits completely

Write

\[
B_N=\operatorname{im}\left(M\longrightarrow
\bigoplus_{m=0}^{N}\operatorname{End}_R(M_m)\right),
\qquad
I_N=\ker(B_N\longrightarrow B_{N-1}).
\tag{13}
\]

These are the actual associative physical state orders, not unsaturated presentations. Let \(e_N\in B_N\) be the action of \(E_N\). By (11),

\[
e_N=(0,\ldots,0,I_{M_N}).
\tag{14}
\]

It is a central idempotent, belongs to \(I_N\), and is the identity of that ideal. Therefore

\[
\boxed{B_N\cong B_{N-1}\times I_N.}
\tag{15}
\]

The splitting is intrinsic in the physical image. Given an old operator \(a\in B_{N-1}\), choose any state lift \(b\in B_N\) and set \(s_N(a)=(1-e_N)b\). Two lifts differ by an element of \(I_N\), which \(1-e_N\) kills. Hence \(s_N\) is well defined and multiplicative; its identity is \(1-e_N\) in the first factor of (15). The original transition is projection to that factor.

More generally, integer binomial inversion gives states

\[
E_{m\mid N}=
\sum_{k=m}^{N}(-1)^{k-m}\binom{k}{m}E_{N,k}
\tag{16}
\]

whose physical actions are the individual grade-\(m\) projectors on grades through \(N\). Indeed, at an integer \(r\le N\),

\[
\sum_{k=m}^{N}(-1)^{k-m}\binom{k}{m}\binom rk
=\binom rm(1-1)^{r-m}
=\delta_{r,m},
\tag{17}
\]

with the usual zero interpretation for \(r<m\). These physical projectors are compatible with truncation, even though the state representatives can change with \(N\).

If \(C_m\) denotes the actual state-zero-mode order on \(M_m\), then

\[
\boxed{B_N\cong\prod_{m=0}^{N}C_m,
\qquad C_0=R.}
\tag{18}
\]

There is no assertion that \(C_m=\operatorname{End}_R(M_m)\) or that \(M_m\) is projective over \(C_m\). The construction separates energy factors; it does not saturate their matrix orders.

One homological consequence is nevertheless immediate: the vacuum augmentation module \(R\) is the direct summand \(B_Ne_{0\mid N}\), so it is projective over \(B_N\), and

\[
\operatorname{Tor}_j^{B_N}(R,R)=0\qquad(j>0).
\tag{19}
\]

This does not change the earlier [infinite projective-dimension calculation](critical-order-descent.md#the-complete-augmentation-tor-calculation) for the smaller pairing suborder \(R\oplus\mathcal T_N\), which lacks these idempotents when the pairing is nonperfect. Nor does (19) identify a native presentation or imply vanishing of derived chiral sewing homology.

## A canonical torsion identity

Put \(P=M_N\), assume \(P\ne0\), and let

\[
\mathcal T_N=P\otimes_R B(P,-),\qquad
D_N=P^\#/P,\qquad
\delta_NR=\operatorname{Ann}_R D_N.
\tag{20}
\]

The accepted [exact transition theorem](critical-quotient-relation.md) gives

\[
I_N/\mathcal T_N
\cong\operatorname{coker}(\tau_N\longrightarrow\tau_{N-1}),
\tag{21}
\]

with faithful action on \(D_N\). The old presentation class of \(E_N\) lies in \(\tau_{N-1}\), because it has zero old physical action. Its image \(\epsilon_N\) in (21) is independent of the chosen state representative of the physical projector. It acts as the identity on \(D_N\), so

\[
\boxed{
\operatorname{Ann}_R\epsilon_N=\delta_NR,
\qquad
R/\delta_NR\ \hookrightarrow\ I_N/\mathcal T_N,
\quad\bar a\longmapsto a\epsilon_N.
}
\tag{22}
\]

Equivalently, \(ae_N\in\mathcal T_N\) exactly when \(a\) annihilates the discriminant. In the actual quotient ring \(I_N/\mathcal T_N\), the class \(\epsilon_N\) is its central identity. If \(D_N=0\), both the scalar submodule in (22) and this quotient are zero.

The construction also gives a literal state relation for this identity. Let \(*_{N-1}\) denote the usual integral level-\((N-1)\) Zhu residue product, applied as a state formula. Since every homogeneous component \(a\) of \(E_N\) has weight \(>N\), its critical vacuum-creation vector is

\[
p_a=a_{\operatorname{wt}(a)-N-1}\mathbf1=0.
\tag{23}
\]

Apply the mode-Jacobi composition calculation one grade beyond its usual cutoff \(N-1\). The only additional first-ordering term factors through a critical vacuum annihilator followed by \(p_a\); the reversed ordering likewise factors through the corresponding creation vector of the second state. Both vanish for components of \(E_N\), by (23). Consequently

\[
o(E_N*_{N-1}E_N)|_{\bigoplus_{m\le N}M_m}
=e_N^2=e_N.
\]

Thus the explicit idempotent defect satisfies

\[
\boxed{[E_N*_{N-1}E_N-E_N]_N\in\tau_N.}
\tag{24}
\]

No pairing-state correction is needed in (24). At two this remains a statement about the displayed state expression and its presentation class; it does not assert associativity of an unsaturated native algebra.

## Membership of the selected scalar is settled

Since \(e_N\in I_N\), the exact scalar membership condition is now

\[
\boxed{ae_N\in I_N\quad\Longleftrightarrow\quad a\in R
\qquad(a\in K,\ P\ne0).}
\tag{25}
\]

Sufficiency follows by multiplying the integral state \(E_N\). Necessity follows because a scalar endomorphism preserves the nonzero finite free lattice \(P\) only when its scalar lies in \(R\). This replaces the earlier unresolved test for scalar membership in the larger state order; it does not change the discriminant criterion for membership in its smaller pairing ideal.

Return to the critical cutoff \(N=n\), put \(d=\operatorname{rank}P\), and write \(B(P,P)=gR\). At a relevant prime let \(\eta=12/n\in R\) be a nonunit. Whenever

\[
r=\frac g\eta=\frac{gn}{12}\in R,
\tag{26}
\]

the selected scalar has the actual state representative \(rE_n\). In particular, (26) holds on the conformal-line branch, where the full channel proved \(B(P,P)\subseteq12R\).

Its actual torsion-transition class is now definite:

\[
\boxed{\sigma_n=r\epsilon_n\in I_n/\mathcal T_n.}
\tag{27}
\]

Because \(\delta_n/g\in R\), its annihilator is

\[
\boxed{
\operatorname{Ann}_R\sigma_n
=\frac{\eta\delta_n}{g}R.
}
\tag{28}
\]

This is the precise extra order contributed by the spread of the Gram elementary divisors. It concerns the actual selected class, not an arbitrary lift in a smaller discriminant quotient.

The normalized trace extension is

\[
\ell_g:I_n/\mathcal T_n\longrightarrow K/R,
\qquad [X]\longmapsto\frac{\operatorname{Tr}_P(X)}g\bmod R.
\tag{29}
\]

On the canonical cyclic scalar submodule (22), it is explicitly

\[
\ell_g(a\epsilon_n)=\frac{ad}{g}\pmod R.
\tag{30}
\]

In particular,

\[
\boxed{\ell_g(\sigma_n)=\frac d\eta
=\frac{nd}{12}\pmod R.}
\tag{31}
\]

Thus the desired arithmetic vanishing is now attached to an unconditional physical scalar class whenever (26) is integral. The former membership obstruction has been removed.

## What the actual relation retains

The new idempotent relation (24) has zero physical trace, but its two terms both have critical trace \(d\). After multiplication by \(r\) and normalization by \(g\), they both retain \(d/\eta\); their difference being zero does not make either term vanish modulo \(R\). Likewise the projective vacuum module in (19) is supplied by energy splitting and yields no factor \(\eta\) in the critical rank.

On the conformal-line branch, the previously constructed ideal \(\eta^{-1}\mathcal T_n\) still maps under \(\ell_g\) onto \(\eta^{-1}R/R\). Quotienting by it loses the whole value (31), exactly as before. The present construction instead fixes the original scalar \(\sigma_n\) inside the actual torsion transition and does not use that quotient to choose a trace-zero replacement.

The remaining problem is therefore the selected equality \(\ell_g(\sigma_n)=0\), not existence of \(\sigma_n\), not finite physical energy splitting, and not an integral representative of its scalar. No actual OPE relation annihilating (31) is proved here. The full universal proposition remains unresolved.
