# Nodal old collision period

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 34 from `f44c147`. This note extends the [old scalar detector](nodal-old-scalar-period.md) through the actual two-field old state-product collision boundary. The integrated labels remain in the original ideal \(I\), the main coefficient remains \(\epsilon M=\epsilon(U/C)\), and the node faces are paired by the accepted full forward sewing. The extension uses the geometry of the two-node configuration complement, including its opposite-branch component. It is not a comparison with a complete derived chiral pushforward.

Together with the companion [diagonal residue calculation](nodal-collision-vacuum-residue.md), the result covers every degree-two collision generator in this specified old source, its ordinary unary generator, and its free \(C\)-resolution generator. The scalar old one-cycle still has exact constant-scalar annihilator \(dR\). This does not establish that its full Tate class is free of \(Q\)-torsion.

## Source and detector

Keep the original lattices and their degree-zero pieces:

\[
I\subseteq C\subseteq U,\qquad M=U/C,
\qquad I_0=C_0=dR\mathbf1,
\qquad M_0=(R/dR)\bar{\mathbf1}.
\tag{1}
\]

Let \(S_0\) denote the separated-mark base at \(Q=0\). The old normalization has its only allowed smooth pole at the main mark \(z=1\), and node branches \(z=0,\infty\). The retained scalar current is

\[
E_d=d\mathbf1\,\frac{dz}{z}.
\tag{2}
\]

For an actual old one-current chain, set

\[
\mathcal D_1([J;\epsilon\bar v])
=\pi_{\rm vac}(\epsilon\bar v)\,
\frac1d\operatorname{Res}_{z=0}
\operatorname{pr}_{\mathbf1}(J)
\quad\text{in }S_0/dS_0.
\tag{3}
\]

Division by \(d\) in (3) is the identification of the actual free scalar label line \(dS_0\mathbf1\) with \(S_0\). It does not add a scalar label to \(I\). On the ordinary module bar, (3) is the restriction of the previous detector \(\pi_{\rm vac}(m)\tau(a)\), where \(\tau\) is the linear coefficient of the enveloped node character.

The previous coefficient-action theorem gives

\[
\pi_{\rm vac}(J\cdot\epsilon M)=0
\qquad\text{for every allowed old current }J.
\tag{4}
\]

For a positive homogeneous label of weight \(k\), a node-regular old current has form \(a z^{k-1}f(z)\,dz\), where \(f\) is regular at both node branches and can have a pole only at \(1\). Its main-point modes have indices at most \(k-1\), and therefore cannot lower a positive coefficient weight to zero. An old current acts trivially on the vacuum quotient because all creation outputs lie in \(I\subseteq C\). These are the two parts of (4).

The added two-field generators are actual global sections on the old configuration complement, with poles only at either main incidence or at the actual diagonal. Their local node coefficients must be regular on the complement of the diagonal in the two-node product. A generic rational function of two normalization parameters is not automatically such a section. The [elliptic product construction](elliptic-product-kernel.md#the-two-variable-node-diagonal) supplies explicit examples of this geometric condition and the retained sewing convention.

## A scalar node contraction is bounded at both branches

The needed geometric fact is local and integral. In the special fiber, take the positive branch of the first point and the negative branch of the second. Write their parameters as \(x,y\). This component of the normalized two-node product is

\[
B=S_0[[x,y]].
\tag{5}
\]

The diagonal meets this opposite-branch component only at \(x=y=0\). Thus the restriction of an admissible collision coefficient is regular on

\[
D(x)\cup D(y)\subset\operatorname{Spec}B.
\tag{6}
\]

The elementary Laurent-series intersection is

\[
\boxed{
B[x^{-1}]\cap B[y^{-1}]=B
\quad\text{inside }B[(xy)^{-1}].
}
\tag{7}
\]

Indeed, the first expansion has no negative powers of \(y\), and the second has no negative powers of \(x\). Their common expansion has neither. The statement is coefficientwise and introduces no division in \(S_0\). It also applies to a finite state-frame component of a section; the accepted completed version is obtained coefficientwise in the sewing truncation.

Consequently the restriction in (6) extends over the origin. Its value on the axis \(y=0\) is regular at \(x=0\). The state gluing identifies this axis with the restriction obtained by placing the second point at its positive node branch. Interchanging the branch choices proves the same statement at the other node branch of the first point.

Now suppose the second integrated label is scalar. The scalar subline is fixed by the full node transition \(\gamma=e^{L_1}(-1)^{L_0}\). For a local term

\[
T=F(z_1,z_2)
\left(a z_1^{k-1}dz_1\right)
\otimes\left(cd\mathbf1\,\frac{dz_2}{z_2}\right),
\tag{8}
\]

define its scalar node contraction by

\[
\mathsf n_2(T)
=\frac1d\operatorname{Res}_{z_2=0}
\operatorname{pr}^{(2)}_{\mathbf1}(T)
=ca z_1^{k-1}F(z_1,0)\,dz_1.
\tag{9}
\]

Equations (5)–(7), applied in the actual state frames, prove that this is regular at both node branches. Away from the node it can have only the original main pole. It remains labelled in \(I\). Hence every positive-weight component satisfies

\[
\boxed{
\mathsf n_2(T)=\sum_k a_k z^{k-1}f_k(z)\,dz,
\quad f_k\text{ regular at }0,\infty,
\quad\text{its only possible smooth pole is }1.
}
\tag{10}
\]

The same holds for \(\mathsf n_1\). State components of a general section are treated linearly. This does not assert that the contracted section has matching node values or descends to a global old current. The simultaneous node-diagonal has been deleted, so there is no gluing condition at that corner forcing its two limiting values to agree. For example, the genuine old kernel \(Z(z_1/z_2)-Z(z_1)+Z(z_2)\) contracts at \(Q=0\) to \(1-Z(z_1)\), with branch values \(1,0\). Both are regular, as required by (10).

The direct main-mode bound preceding (4) uses exactly (10), rather than equality of branch values. Therefore every positive-weight component of the contraction has main indices at most \(k-1\). Its action cannot lower a positive coefficient weight to zero. A scalar component acts by the identity and also preserves weight.

This is the relevant restriction beyond the one-variable calculation. For example, the local expression \(1/(z_1-z_2)\), considered only on the same positive branch, would give \(1/z_1\) after setting \(z_2=0\). Such a restriction cannot satisfy (7) on the opposite-branch component, so it is not by itself an admissible global old collision coefficient.

## The marked face has zero detected period

Consider a two-field chain with main coefficient \(\epsilon\bar v\), with \(v\) of positive weight. A marked face can contribute to (3) only if its surviving current is scalar and the field acting at the main mark lowers \(v\) to the vacuum. The other possibility leaves a positive surviving current, which (3) kills.

In the potentially contributing case, take the scalar node residue of the surviving field. The main point and this node branch are disjoint, so their Laurent coefficient operations commute. The result is exactly the main action of (9). Therefore

\[
\mathcal D_1(\text{that marked face})
=\pi_{\rm vac}\bigl(\mathsf n_2(T)\cdot\epsilon\bar v\bigr)
=0
\tag{11}
\]

by the mode bound from (10). This vanishing is computed on the normalization and does not require the contraction to descend to the old global current algebra. The interchanged marked face is identical with the indices reversed. This argument retains every actual main mode, including all higher-pole modes; it does not discard a nonvacuum output by a scalar normalization.

If the root coefficient has weight zero, an \(I\)-field's marked action is already zero in \(M\): creation outputs lie in \(I\subseteq C\), nonnegative products kill the vacuum, and a scalar label acts by a multiple of \(d\). Thus all marked faces are again killed by (3).

## The fused face has zero detected period

The diagonal face leaves the main coefficient unchanged. It can therefore contribute only for a vacuum root coefficient and a scalar fused state. If both integrated labels have positive weights \(k,l\), the scalar product index is

\[
j=k+l-1.
\tag{12}
\]

The companion [residue calculation](nodal-collision-vacuum-residue.md) proves its zero node residue directly. On the same positive branch, write an admissible scalar coefficient as

\[
F(z_1,z_2)=\frac{H(z_1,z_2)}{(z_1-z_2)^N},
\qquad H\in S_0[[z_1,z_2]].
\tag{13}
\]

The scalar node residue after fusion selects only a numerator monomial \(z_1^a z_2^b\) with \(a+b=N\). With \(z_1=z_2(1+u)\), its diagonal coefficient at (12) is

\[
[u^{k+l-1}](1+u)^{a+k-1}u^{-N}
=\binom{a+k-1}{N+k+l-1}=0,
\tag{14}
\]

since \(0\le a\le N\) and \(l>0\). This is an exact integral zero. Terms of negative common node degree, which can exist on the bare nodal fiber, do not contribute to this residue and need not be excluded to prove (14).

The opposite branch has the same conclusion after the actual \(\gamma\)-transport. That transport preserves the positive-weight subspace: for a positive-weight state \(a\), its possible vacuum component is a multiple of \(L_1^{\mathrm{wt}(a)}a\), and invariance pairs this with \(T^{\mathrm{wt}(a)}\mathbf1=0\). Thus it cannot introduce a scalar label into this case.

If exactly one integrated label is scalar, every nonzero product is a scalar multiple of the other positive label or one of its creation descendants, according to the ordering. All these states still have positive weight. If both labels are scalar, their sole nonzero product lies in \(d^2S_0\mathbf1\). After the division by \(d\) in (3), the remaining factor \(d\) is zero in the target. These cases also give zero.

It follows that every fused face is killed by (3). This includes the \((-1)\)-product face of a genuine state-product collision, as well as the nonnegative products that occur in the ordinary Lie-current bracket.

## Node, unary and free coefficient face

The node faces in a normalization calculation are paired using the actual opposite-coordinate action and the full \(Q\)-weighted coevaluation. They cancel by the accepted regular-current sewing relation before applying the detector or specializing to \(Q=0\). They are not separately set to zero. Equations (7) and (14) concern the remaining marked and diagonal terms of that global collision boundary. A source in which node branches are left independent would require a different statement.

The ordinary raw unary cells cause no additional obstruction. Their degree-one differential is the actual connection-image current. Its scalar component is an exact differential, so its node residue is zero; its positive state components are ignored by (3). This is exactly the unary calculation already established for the old source.

The free coefficient resolution is also retained literally:

\[
C\hookrightarrow U\longrightarrow M,
\qquad C_0=dR\mathbf1\longrightarrow U_0=R\mathbf1.
\tag{15}
\]

A degree-two free \(C\)-generator maps to a degree-one chain whose vacuum coefficient is a multiple of \(d\). It is killed by (3). The scalar integrated label is still the free \(I_0\)-generator, and no integrated or auxiliary free \(\epsilon U\)-label has been identified with the main quotient.

Equations (11) and (14), together with these node, unary and free coefficient statements, give

\[
\boxed{\mathcal D_1\,b_2=0}
\tag{16}
\]

on the specified old source enlarged by all actual globally admissible two-field collision generators. No conformal-state restriction, pole-order bound, or choice of a finite family of kernels occurs in the argument.

## Consequence for the old period and root

The detector still has value

\[
\mathcal D_1([E_d;\epsilon\bar{\mathbf1}])=1\pmod d.
\tag{17}
\]

The coefficient kills this cycle by \(d\) already on chains. Thus its annihilator in the nodal base is exactly \(dS_0\). Specializing the actual full Tate source and then applying (3) gives

\[
\boxed{
\operatorname{Ann}_{R}[E_d;\epsilon\bar{\mathbf1}]=dR
}
\tag{18}
\]

also after adding the stated full Tate old collision cells. In particular, an unscaled old two-field filler cannot erase this scalar connecting period when \(d\) is a nonunit. The result includes nonconformal \(I\)-labels. Positive powers of \(Q\) are invisible to this detector, so no claim about its full \(R[[Q]]\)-annihilator follows.

The [actual scalar root chain](nodal-old-scalar-period.md#the-actual-root-cycle-and-its-source-relation) has

\[
bQ(\mathbf1)=i[E_d;\epsilon\bar{\mathbf1}],
\qquad
\mathcal R_1=(Q(\mathbf1),-[E_d;\epsilon\bar{\mathbf1}]),
\tag{19}
\]
\[
d\mathcal R_1=(Q(d\mathbf1),0).
\tag{20}
\]

The old connecting class remains nonzero for the enlarged old source of this note, so the corresponding relative root cycle remains nonzero whenever that inclusion is defined. There is no contradiction with (19): the chain \(Q(\mathbf1)\) has an integrated free \(\epsilon U\)-label and belongs to the new source. Such a label was not added to the old source in (1).

Equation (20) still requires an actual degree-three lift-period filler if the scalar unary Moore source is to map to this root. The present detector strengthens the old-source obstruction but neither supplies that filler nor identifies the relative root with a prescribed Hochschild kernel component. The completed source comparison and positive-sewing relation remain separate problems.
