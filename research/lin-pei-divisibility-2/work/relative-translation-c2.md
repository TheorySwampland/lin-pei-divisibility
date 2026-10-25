# Relative translation C2

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full. For an integral module, adding all divided translations to its relative \(C_2\)-span gives the quotient relevant to a vertex algebra extension. It is a module over the base \(C_2\)-algebra, and its finite generation is equivalent to finite strong generation allowing divided translations. More strongly, a positive-coordinate-stable, Hasse-translation-stable module over a fully coordinate-stable base is already stable under every negative coordinate distribution. The proof first obtains a surjection on these relative quotients, then uses induction on weight to prove equality of the original module and its negative orbit.

These statements give a mechanism for finite extension quotients beyond the explicit lattice presentations in the [primitive lattice theorem](primitive-lattice-c2-model.md). They also weaken the ordinary relative-\(C_2\) hypothesis in the [cofinite extension theorem](cofinite-base-extension.md). Actual operator-product integrality remains a separate requirement. Finite generation of the corresponding graded-dual quotient is not inferred from finite generation on the original module.

## The module quotient

Let \(R\) be a characteristic-zero DVR. Let \(U\) be a nonnegatively graded integral conformal vertex algebra, with \(U_0=R\mathbf1\), and let \(M\) be a lower-bounded graded \(U\)-module. Assume that their graded pieces are finite free and that the conformal module translation has all integral divided powers

\[
T^{(r)}=\frac{L_{-1}^r}{r!}:M\longrightarrow M,
\qquad r\ge0.
\tag{1}
\]

All identities below use these supplied integral operators; no division in a quotient is performed. Define

\[
\begin{aligned}
C_2^U(M)
&=\operatorname{span}_R
\{u_{-j}m:u\in U,\ m\in M,\ j\ge2\},\\
\mathscr D_U(M)
&=C_2^U(M)+\sum_{r\ge1}T^{(r)}M,\\
Q_U^{\mathrm{tr}}(M)
&=M/\mathscr D_U(M),
\qquad
\mathcal R(U)=U/C_2(U).
\end{aligned}
\tag{2}
\]

Every \(C_2\)-span is the full span of all negative indices at most \(-2\).

The ordinary relative span \(C_2^U(M)\) is stable under \(u_{-1}\), by the integral commutator formula. Divided translation gives

\[
T^{(r)}(u_{-1}m)
=\sum_{a+b=r}u_{-1-a}T^{(b)}m.
\tag{3}
\]

Consequently

\[
u_{-1}T^{(r)}m
=T^{(r)}(u_{-1}m)
-\sum_{a=1}^{r}u_{-1-a}T^{(r-a)}m
\in\mathscr D_U(M)
\qquad(r\ge1).
\tag{4}
\]

Thus \(\mathscr D_U(M)\) is stable under all \((-1)\)-modes. The integral iterate identity makes \(C_2(U)\) act trivially and identifies \((u_{-1}v)_{-1}\) with \(u_{-1}v_{-1}\) modulo \(C_2^U(M)\); their commutator also lies in that span. Hence

\[
[u][m]=[u_{-1}m]
\quad\text{makes }Q_U^{\mathrm{tr}}(M)
\text{ a graded }\mathcal R(U)\text{-module}.
\tag{5}
\]

This is a quotient of the ordinary relative module \(M/C_2^U(M)\). The additional divided-translation relations are actual relations in any vertex algebra containing \(M\) as a subspace and retaining its vacuum and translation.

## The square-zero realization

There is a convenient exact realization of (2). Form the auxiliary vertex algebra

\[
E=U\ltimes M=U\oplus M
\tag{6}
\]

with vacuum \((\mathbf1,0)\), the given \(U\)-action on \(M\), zero products of two \(M\)-states, and

\[
Y_E(m,z)u=e^{zT}Y_M(u,-z)m,
\qquad
e^{zT}=\sum_{r\ge0}z^rT^{(r)}.
\tag{7}
\]

The module Jacobi identity and translation covariance give the vertex identities for (6)–(7). Its coefficients are integral by (1). This auxiliary multiplication records the module quotient; the multiplication of a later actual VOA extension is retained separately.

For \(j\ge2\), the terms of \(m_{-j}u\) obtained from (7) with positive translation degree lie in \(\sum_{r\ge1}T^{(r)}M\). Its translation-degree-zero term is a signed \(u_{-j}m\). Conversely,

\[
m_{-r-1}\mathbf1=T^{(r)}m
\qquad(r\ge1).
\tag{8}
\]

Products of two module states vanish. It follows that

\[
\boxed{
C_2(E)=C_2(U)\oplus\mathscr D_U(M),\qquad
\mathcal R(E)=\mathcal R(U)\ltimes Q_U^{\mathrm{tr}}(M).
}
\tag{9}
\]

In the second equality, the module summand is a square-zero ideal. In particular, the divided-translation term in (2) is forced by the full \(C_2\)-quotient of an extension.

## Finite differential strong generation

Call homogeneous states \(w_1,\ldots,w_s\) differential strong generators of \(M\) if \(M\) is spanned over \(R\) by words in the operators

\[
u_{-n}\quad(u\in U,\ n\ge1),
\qquad
T^{(r)}\quad(r\ge1),
\tag{10}
\]

applied to the \(w_a\). Only negative \(U\)-modes and supplied divided translations occur in this definition.

**Proposition.** The states \(w_a\) are differential strong generators if and only if their classes generate \(Q_U^{\mathrm{tr}}(M)\) over \(\mathcal R(U)\).

For the forward direction, consider a word in (10) modulo (2). Every operator \(u_{-n}\) with \(n\ge2\), and every positive divided translation, has image in \(\mathscr D_U(M)\). Every operator of (10) preserves this submodule: this is immediate for those two types and is (4) for \((-1)\)-modes. Thus only words of \((-1)\)-modes survive, and (5) identifies them with the \(\mathcal R(U)\)-span of the \([w_a]\).

Conversely, subtract from a homogeneous \(m\) a finite sum of states \(u_{-1}w_a\) representing its class in \(Q_U^{\mathrm{tr}}(M)\). The remainder is a sum of \(u_{-j}m'\), \(j\ge2\), and \(T^{(r)}m''\), \(r\ge1\). Every nonzero term uses \(m'\) or \(m''\) of strictly smaller weight, since \(U\) is nonnegatively graded. Induction terminates because \(M\) is lower bounded. This proves the proposition without a saturation or a weight-dependent denominator.

Suppose \(\mathcal R(U)\) is generated over \(R\) by \(d\) homogeneous elements of weights at most \(B\), and the differential strong generators have weights at most \(b\). Then

\[
\boxed{
\operatorname{gen}_R Q_U^{\mathrm{tr}}(M)\le ds,
\qquad
Q_U^{\mathrm{tr}}(M)_h=0\quad(h>B+b).
}
\tag{11}
\]

Thus, over a base with finite full \(C_2\), finite differential strong generation is equivalent to finiteness of (2). It is weaker than asking for finite ordinary relative \(C_2\); translation words are already zero in (2).

## Negative coordinate stability is automatic

Assume now that \(U\) is stable under all the positive and negative coordinate distributions used in the accepted coordinate-hull construction. Assume that \(M\) is positive-coordinate-stable and satisfies (1), with the compatible rational conformal coordinate action and the integral covariance hypotheses of that construction. Let

\[
N=\operatorname{span}_R
\{Dm:m\in M,\ D\in\operatorname{Dist}(G_-)\}.
\tag{12}
\]

The coefficientwise orbit-closure argument of the [negative-coordinate theorem](negative-coordinate-c2-character.md) applies to \(E=U\ltimes M\). Its proof uses coordinate covariance, integral skewsymmetry and the negative-mode index bound; it does not require a nondegenerate pairing or generic holomorphicity. Since the base is already negatively stable, the orbit algebra is

\[
\widetilde E=U\ltimes N.
\tag{13}
\]

In particular \(N\) is an integral \(U\)-module, is stable under the supplied coordinate operations, and has finite free graded pieces of the original ranks under the same hull hypotheses. Only finitely many homogeneous coordinate distributions can contribute to any fixed grade.

The established coordinate-character identity in \(\mathcal R(\widetilde E)\) gives

\[
[Dm]=[D\mathbf1][m]
=[(D\mathbf1)_{-1}m].
\tag{14}
\]

The essential point is that \(D\mathbf1\in U\), because this base is already fully coordinate-stable. Therefore \((D\mathbf1)_{-1}m\in M\). By (9), equation (14) is an identity in the module quotient \(Q_U^{\mathrm{tr}}(N)\). Every state of \(N\) is a sum of the states on its left, so inclusion induces a graded surjection

\[
\boxed{
Q_U^{\mathrm{tr}}(M)\twoheadrightarrow
Q_U^{\mathrm{tr}}(N).
}
\tag{15}
\]

The map is well defined because inclusion carries every relation in (2) into the corresponding relation for \(N\). This surjection actually forces equality of the two lattices.

To see the general principle, let \(A\subseteq B\) be lower-bounded graded \(U\)-modules preserved by all divided translations. If \(Q_U^{\mathrm{tr}}(A)\to Q_U^{\mathrm{tr}}(B)\) is onto, then a homogeneous \(b\in B_h\) differs from an element of \(A_h\) by a sum of terms \(u_{-j}b'\), \(j\ge2\), and \(T^{(r)}b''\), \(r\ge1\). Their module inputs have strictly smaller weights:

\[
\operatorname{wt}(b')
=h-\operatorname{wt}(u)-j+1<h,
\qquad
\operatorname{wt}(b'')=h-r<h.
\tag{16}
\]

Induction from the lower bound puts every \(b'\) and \(b''\) in \(A\), and stability of \(A\) then puts \(b\) in \(A\). No finite generation or saturation hypothesis is needed for this induction.

Apply this principle to (15). The negative coordinate distributions have nonnegative degree, so \(N\) and \(M\) have a common lower bound. It follows that

\[
\boxed{
N=M,\qquad
\operatorname{Dist}(G_-)M\subseteq M.
}
\tag{17}
\]

Thus no negative enlargement occurs. This automatic stability statement does not require finite \(\mathcal R(U)\) or finite \(Q_U^{\mathrm{tr}}(M)\). In particular, all original generators and bounds remain unchanged when those finite conditions are supplied.

The premises that \(U\) is already negatively stable, \(M\) is an integral \(U\)-module, and \(M\) is preserved by positive coordinates and divided translations are essential to the proof. They supply \(D\mathbf1\in U\), the integral auxiliary algebra (6), and the last induction step. Without negative stability of the base, \(D\mathbf1\) can introduce a new divided-power vacuum class, exactly the phenomenon retained in the [minimal-hull countermodel](minimal-coordinate-countermodel.md).

## Consequence for an actual extension

Let \(V_K\) be an actual conformal extension of \(U_K\), with a finite module decomposition and supplied integral lattices \(N_i\) in its nonvacuum summands. Suppose that the actual multiplication and coordinate operations preserve

\[
H=U\oplus\bigoplus_{i=1}^{s}\pi^{n_i}N_i.
\tag{18}
\]

Uniform rescaling as in the [cofinite extension theorem](cofinite-base-extension.md) is one way to establish this premise. The present statement also applies when integrality is obtained by a finite three-point certificate.

Because \(U\subseteq H\), every relative negative product in \(\pi^{n_i}C_2^U(N_i)\) lies in \(C_2(H)\). Equation (8), now using the actual vacuum of \(H\), puts every \(\pi^{n_i}T^{(r)}N_i\) there as well. Therefore

\[
\boxed{
\mathcal R(U)\oplus
\bigoplus_{i=1}^{s}Q_U^{\mathrm{tr}}(N_i)
\twoheadrightarrow H/C_2(H),
}
\tag{19}
\]

where each module summand is identified with its rescaled copy. Hence finite \(Q_U^{\mathrm{tr}}(N_i)\) suffices for finite full \(C_2(H)\); finite ordinary \(Q_U(N_i)\) is unnecessary for this step.

If \(N_i\) was constructed as the negative orbit of a positive, Hasse-translation-stable model \(M_i\), equation (17) identifies \(N_i=M_i\). No subsequent coordinate enlargement remains. The spanning bound in (19) is independent of every rescaling exponent in (18). For example, with \(d,B\) as in (11), and \(s_i\) differential strong generators of \(M_i\) of weights at most \(b_i\), one obtains

\[
\operatorname{gen}_R(H/C_2(H))
\le d\left(1+\sum_i s_i\right),
\qquad
(H/C_2(H))_h=0
\quad
\left(h>B+\max(0,b_1,\ldots,b_s)\right).
\tag{20}
\]

These are actual integral boundary statements. After reduction they supply the independent high-weight coordinate relations required by the earlier finiteness route.

## The remaining dual condition

This quotient mechanism does not by itself bound the actual operator products between different nonvacuum summands. A three-point reconstruction can use finite differential strong generation on both input lattices and on the graded dual of the target lattice. The proposition above translates those three requirements into finiteness of the three quotients \(Q_U^{\mathrm{tr}}\).

The target-dual finiteness requirement is separate from coordinate stability. Under the hypotheses proving (17), the negative hull equals the original lattice, so taking its graded dual introduces no new closure step. The contragredient coordinate operators preserve this dual because their transposes preserve \(M\). Nevertheless, finite \(Q_U^{\mathrm{tr}}(M)\) has not been shown to imply finite \(Q_U^{\mathrm{tr}}(M^\vee)\). Generic finite fusion dimension does not establish that missing finite generation.

The contribution here is precise: positive coordinate and Hasse-translation stability over a fully coordinate-stable base already gives full coordinate stability; the finite module quotient permitting Hasse translation then suffices for the full \(C_2\) of an actual integral extension. Constructing a suitable conformal base and compatible primal and dual module lattices for every target remains open. No divisibility-family verification or universal model-existence claim is made.
