# Review of the partial zero section and real gluing

**PASS with the corrected invariant-differential convention.** Lacia independently checked [the actual partial zero-section definition](modular-partial-zero-section-definition-2026-10-06.md), the frame transport, and the [degree-dependent normalization correction](modular-zero-frame-normalization-correction-2026-10-06.md). With that correction, the intrinsic phase is the local cubical $k$ and has **no additional $|\beta u|/4$ term**. The earlier version with that extra term must not be used together with the standard Spin Euler normalization.

## The actual map

For $H=\langle g,h\rangle$, the coordinate representation splits as $F\oplus N$, where $F$ is the holonomy-fixed coordinate subspace. The linear inclusion $F\hookrightarrow F\oplus N$ is proper on each fibre and extends to the actual Thom-space map

\[
i:BH^F\longrightarrow BH^{F\oplus N}.
\]

This construction requires no String structure on the two summands separately. Restrict the one given String Thom class of their sum and pull it back along $i$. The ordered real basis of $F$ gives the suspension identification $BH^F\cong\Sigma^f BH_+$, so the result has degree $r-f$, as claimed. Taking the HKR character of this class is therefore a direct topological definition.

The resulting character is a unit in its coefficient line. To prove this, an auxiliary complex pairing on the restricted representation is enough. All four real holonomy-character multiplicities are divisible by four, so such a pairing exists. The Thom isomorphism for any complex orientation identifies the map induced by $i$ with multiplication by the Euler factors of $N$. After the HKR character base change, every character of $N$ is a nonzero torsion point. Since two is inverted in the character ring, those torsion sections are disjoint from zero and their ideal inclusions are isomorphisms. The sigma Thom class is a generator, so its image is nonzero. This argument proves invertibility; it does not choose the value or divide by a vanishing Euler factor.

For two complex descriptions of the same fixed real Spin/String bundle, naturality identifies their Thom classes before the pullback. Both are then pulled back along the same map into the same framed real Thom space. Hence their values agree, with no remaining comparison of arbitrary Euler-zero scalars. The actual map and its real suspension frame supply the missing canonical datum.

## Normalization including the fixed subspace

Use the invariant coordinate $y=e^{2\pi iz}$ and the derivative-normalized factor

\[
f(z)=(y^{1/2}-y^{-1/2})\prod_{m>0}
\frac{(1-q^my)(1-q^my^{-1})}{(1-q^m)^2}
=i\,\theta_1(z)/\eta^3.
\]

The product expression is the Spin normalization in [Berwick-Evans–Tripathy, equation (54)](https://arxiv.org/html/1908.02868#S6.SS2); its leading term is $2\pi iz$. The Jacobi product gives the displayed $i$ factor directly. A simultaneous opposite sign convention does not alter the calculation below because all relevant complex multiplicities are even.

Let $q_{ab}$ be the four complex holonomy-character multiplicities and $N=r/2$. The partial zero section retains the derivative frame on the $q_{00}$ trivial complex lines; its nontrivial factors contribute

\[
i^{N-q_{00}}\,i^{q_{01}}.
\]

Here the second factor is the usual odd-theta half-period factor. Since $8\mid N$, every $q_{ab}$ is even, and $q_{00}+q_{01}$ is a complex sign weight divisible by four,

\[
N-q_{00}+q_{01}
\equiv-2q_{00}\equiv0\pmod4.
\]

Thus the entire degree-dependent phase is one. The cubical exponential cancels the half-period exponential exactly as in the reviewed complex calculation. In a paired complex frame, the intrinsic partial-zero-section phase is consequently $(-1)^{k(g,h)}$ on **every** pair, including those with a zero full Euler class. The normalized derivative frame is essential to this assertion.

The theta expression is used for the same algebraic cubical section that computes the spectral Thom class. Therefore this calculation retains the already reviewed algebraic-to-character direction; it does not infer a spectral identity from an unrelated analytic Euler formula.

## Coordinate transport

Under a coordinate permutation, the partial-zero-section square commutes. The map on the suspension sphere of $F$ has degree equal to the determinant of the permutation restricted to its ordered coordinate subset. For $(g,h)=(t+\beta,t+u)$, that subset is precisely $\operatorname{supp}(\beta u)$. The exponent of this degree is

\[
q_\pi(\beta u).
\]

There is no additional action from $N$: its zero-section map is part of the commuting square. This proves the required Clifford gauge change at the Thom-class level, including when the full Euler class is zero.

An orientation correction or complex-plane reversal can be realized by a sign change on one real coordinate of each affected plane. It changes the suspension orientation exactly when that coordinate belongs to $F$, producing

\[
\eta_\gamma(\beta,u)=\gamma\cdot(\beta u).
\]

This form is bilinear and satisfies $\eta_\gamma(v,t+v)=0$. Changes between two descriptions that have already matched the fixed Spin lift are included in this same comparison of real frames. No additional scalar may be inserted, because both descriptions compute the same pulled-back Thom class.

## One vacuum correction

The raw intrinsic phase at $(t,u)$ is independent of local pairings; the permutation and reflection corrections vanish there. Restricting to $\langle t,u,v\rangle$ and using the complex law shows that this phase is a linear functional $\lambda(u)$ with $\lambda(t)=0$. Choose one alternating form $A$ on all of $D$ with $A(t,u)=\lambda(u)$.

The resulting String change acts on partial zero sections as well as Euler classes. This follows at the Thom level, not by cancellation of Euler values: [Ando–French, proof of Theorem 9.1](https://arxiv.org/pdf/math/0308068#page=16) explicitly multiplies the Thom class by the pullback of the unit associated with the $K(\mathbb Z,3)$ change. Pullback along $i$ is linear over the base cohomology ring. Its character therefore acquires the same alternating factor on every pair. The fixed-Spin realification argument already recorded in the topological note transfers this statement from $BU\langle6\rangle$ to String lifts.

After this single global change, each matched local complex calculation has $k(t,-)=k(-,t)=0$. Therefore its affine shift reduces to $k(\beta,u)$.

## Full Clifford identity

Define $T^\sigma_\beta(u)$ as the exponent of the intrinsic normalized partial-zero-section phase at $(t+\beta,t+u)$, with the convention above and with the one global vacuum correction already made. On any subgroup needed for an identity, choose the matched complex description from the reviewed rank-four lemma. In the original real order its expression is

\[
T^\sigma_\beta(u)
=k(\beta,u)+q_\pi(\beta u)+\eta_\gamma(\beta,u).
\tag{1}
\]

The local complex $k$ has row polarization $E_{\rm paired}(\beta u,\beta v)$ and is additive in $\beta$. Put

\[
P_\pi(a,b)=q_\pi(a+b)+q_\pi(a)+q_\pi(b),
\qquad E_{\rm original}=E_{\rm paired}+P_\pi.
\]

Polarizing (1) in $u$ gives exactly $E_{\rm original}(\beta u,\beta v)$. Taking the fusion difference in $\beta,\delta$ gives $P_\pi(\beta u,\delta u)$. In the paired order the two pieces of the overlap correction cancel, so in the original order this is exactly

\[
E_{\rm original}(\beta u,\delta u)+|\beta\delta u|/2.
\]

The bilinear $\eta_\gamma$ has neither of these polarizations. At $u=t+\beta$, both gauge terms vanish because $\beta(t+\beta)=0$, and the diagonal complex law gives the required integral weight. The vacuum row is zero by construction.

Each row or fusion identity uses at most $\langle t,\beta,\delta,u\rangle$, and the polarization identity uses at most $\langle t,\beta,u,v\rangle$. These have rank at most four. Since the intrinsic values were defined from the one global Thom class, their local calculations are restrictions of the same functions; no separately chosen local String normalization is being glued. Thus all three frozen Clifford identities hold globally, including at Euler-zero pairs.

This supplies the full coherent row system needed for the general framed reference comparison. The supervising author should assemble the corrected definition, grading convention, Thom-level torsion action, and the already reviewed relative-family transfer in one theorem before integration. This review does not address the original conjecture for non-framed VOAs.
