# A separating relative trace and its actual Ward transport

There is a trace-compatible transport on the actual cofinite elliptic boundary current source over the separating Artin base. It is constructed from the existing Ward connection, with every current relation retained. Its vacuum moves by a specified descendant whose evaluated mixed coefficient is the original separating obstruction.

The original bounded dual stress state supplies a further genuine source operation: it cancels that movement and produces an invariant cycle with the original nodal boundary. This does not yet produce an integral scalar evaluator. The available dual evaluation still retains the original relative coefficient and physical cap.

This twelfth-batch note records author derivations awaiting independent review. It uses the actual boundary/current and cap comparisons, rather than a scalar model, a quotient character, or separate perfect-layer propagators. The companion [finite cyclic trace calculation](separating-trace-equivariance.md) retains every lower-grade return and identifies which additional transport and relation rows a cyclic or pseudotrace extension would need.

## The actual separating base and boundary

Work over the residue field \(k\) of characteristic three. Put

\[
B=k[\alpha]/(\alpha^3),\qquad
A=B[z]/(z^3),\qquad
g(\alpha)=\alpha+z^2,\qquad g(z)=z.
\tag{1}
\]

These are the actual normalized coordinates of the separating genus-two family in [the geometric calculation](global-genus-two-arithmetic.md#the-actual-wild-overlap-and-invariant-frame). Its chosen Hodge frame is invariant. Write \(a=a_n\), with \(a\equiv D\pmod3\). The original separating boundary is

\[
F_0(\alpha)=a^2+na^2\alpha^2.
\tag{2}
\]

No Tate-to-supersingular substitution is used. Equation (2) comes from the original global elliptic Hodge evaluator and the actual geometric frame comparison.

Let \(\mathscr C_B\) be the external product of the two actual cofinite elliptic current complexes on this boundary. The first curve is the fixed supersingular elliptic curve, and the second is the family \(E_t\), expressed in \(\alpha\). Retain the original vacuum cycle \(v\) and evaluator

\[
\sigma:\mathscr C_B\longrightarrow B[0],
\qquad \sigma(v)=F_0.
\tag{3}
\]

The root-frame factor \(\Delta^{-9n}\) has zero ordinary derivative in characteristic three. The actual Ward connection therefore has

\[
\nabla_\alpha d=d\nabla_\alpha,\qquad
\nabla_\alpha(bc)=b'c+b\nabla_\alpha c,\qquad
\sigma\nabla_\alpha=\partial_\alpha\sigma.
\tag{4}
\]

These statements use the [own-current cofinite construction](cofinite-current-comparison.md) and the fixed family lift in [the selected supersingular jet](selected-supersingular-jet.md). The source is an external product of elliptic current complexes. It is not identified with a tensor-VOA current quotient or a genus-two current complex.

The connection descends through \(\alpha^3=0\) because \(\partial_\alpha(\alpha^3)=0\). No divided third derivative is being introduced.

There is an actual nodal mode-transition map into this boundary source. The coordinated [scalar separating construction](scalar-separating-evaluator.md) gives the balanced map

\[
\Psi:\mathfrak A(W)\longrightarrow W\otimes W,\qquad
x\otimes y\longmapsto x\mathbf1\otimes\theta(y)\mathbf1.
\]

Its balance uses the original vacuum character on \(A_0(W)\) and its invariance under the full opposite-coordinate involution \(\theta\). Composing the two original elliptic evaluators supplies the nodal boundary. This retains actual mode-transition returns; it does not identify the transported boundary complex with the smoothing source.

## Actual Taylor transport on the full current complex

Base-change to \(\mathscr C_A=A\otimes_B\mathscr C_B\), retaining the full complex. Extend \(\nabla_\alpha\) with \(\nabla_\alpha z=0\), and define

\[
\boxed{T=1+z^2\nabla_\alpha.}
\tag{5}
\]

This is an actual semilinear chain automorphism covering (1). Indeed,

\[
T(bc)=g(b)T(c)
\]

because the cross term has \(z^4=0\). Also

\[
(z^2\nabla_\alpha)^2=0,\qquad
T^{-1}=1-z^2\nabla_\alpha,\qquad
T^3=1
\tag{6}
\]

in characteristic three. Equation (4) proves

\[
\boxed{\sigma T=g\sigma.}
\tag{7}
\]

Thus source transport and the original evaluator are compatible before taking a scalar coefficient. All outgoing-current boundaries and all nonvacuum channels of the source remain present.

This construction has a finite degree-zero carrier. Cofiniteness gives a finite \(B\)-module \(H_0(\mathscr C_B)\); its base change is finite over the nine-dimensional algebra \(A\). A finite presentation can retain the vacuum, its first two Ward images, and any prescribed cap columns. Taking the three \(T\)-translates of its generator and relation witnesses makes the presentation equivariant. This is a presentation of the complete zeroth homology with actual witnesses, not a replacement of the full derived current complex or its higher correction terms.

## The transported vacuum has a fixed source defect

The vacuum is not fixed by (5):

\[
\boxed{Tv-v=z^2\nabla_\alpha v.}
\tag{8}
\]

Moreover \(T\) acts as the identity on \(z\mathscr C_A\). Therefore every boundary-preserving correction \(v+r\), with \(r\in z\mathscr C_A\), has exactly the same source defect:

\[
(T-1)(v+r)=z^2\nabla_\alpha v.
\tag{9}
\]

This is stronger than saying that normal scalar terms do not change a coefficient. It is an identity on the actual transported current complex.

Applying the original evaluator gives

\[
\boxed{
\sigma(Tv-v)=z^2F_0'(\alpha)=2na^2\alpha z^2.
}
\tag{10}
\]

The class is an explicit cyclic-group connecting class. On \(z\mathscr C_A\), the difference map is zero and the order-three norm is zero. The representative in (8) is closed because \(\nabla_\alpha\) commutes with the current differential. A current boundary or a correction from (9) cannot change its evaluated value.

The geometric boundary also has the actual order-three automorphism \(G_0\) of the fixed supersingular component, induced by \(x\mapsto x+1\). It fixes the vacuum and preserves the original elliptic evaluator. It commutes with the Ward derivative on the second factor. Consequently

\[
G=G_0T
\tag{11}
\]

is another strict order-three semilinear chain action, now retaining that boundary automorphism. Its vacuum defect is still (8). A normal correction may change its source representative by a \(G_0-1\) term; the original evaluator kills that term, so (10) is unchanged.

Neither (5) nor (11) is asserted to be the actual genus-two current transport away from the boundary. They are constructed transports on the specified external boundary source.

## The original divided contact is the same evaluated obstruction

The actual Ward calculation gives, at \(\alpha=0\),

\[
\mathcal O_{\mathrm{vac}}
=[\mathbf1\otimes A_{\mathrm{Vir}}],
\qquad
A_{\mathrm{Vir}}=L_{-2}^2\mathbf1,
\qquad
\sigma(\mathcal O_{\mathrm{vac}})=2na^2.
\tag{12}
\]

It is the original second vacuum Ward derivative, not a derivative of a scalar assumed to vanish at a point. Thus the mixed coefficient of (8) is represented by \(\alpha z^2\mathcal O_{\mathrm{vac}}\).

On the active branch \(3\nmid n\), the complete divided-current column supplies

\[
\mathcal O_{\mathrm{div}}
=\frac1n[\Phi\otimes\delta_t\omega],
\qquad
\sigma(\mathcal O_{\mathrm{div}})=2na^2.
\tag{13}
\]

For \(a\ne0\), the actual derivative of the specified global evaluator-kernel section gives

\[
\mathcal O_{\mathrm{div}}-\mathcal O_{\mathrm{vac}}
=\frac1{na}[(\delta_tK|_0)\otimes A_{\mathrm{Vir}}],
\qquad
\sigma(\delta_tK|_0)=0.
\tag{14}
\]

The [complete calculation](selected-supersingular-jet.md#the-geometric-mixed-jet-and-an-actual-kernel-correction) retains every endpoint and descendant term. Equation (14) identifies two actual representatives under the same evaluator; neither is declared a Ward boundary.

The normalization is the original one:

\[
2na^2
=2\,\iota_3\!\left(B(\tau_n,\tau_n)\bmod R\right),
\qquad
B(\tau_n,\tau_n)=\frac{nD^2}{12}.
\tag{15}
\]

Thus the Taylor source operation does not introduce an additional factor of three or replace the physical cap.

## A genuine correction in the original bounded dual source

There is a source correction beyond normal primal changes. Retain the original bounded physical-dual state

\[
e=\omega/12
\]

and its actual coefficient complex \(S\to L_e\), as in [the global selected cap construction](global-selected-cap-comparison.md). The stress kernel of this map after reduction remains part of the source.

For the chosen generator \(x\mapsto x+1\) on the supersingular component, the actual node coordinate has cubic coefficient one in characteristic three. The full stress coordinate law therefore gives

\[
\boxed{(G_0-1)e=n\mathbf1.}
\tag{16}
\]

With the inverse generator both signs reverse consistently. This is an action on the original bounded dual module; it is not division of a residual zero state by twelve.

Write the boundary vacuum as \(v=\mathbf1\otimes v_R\), and let the Ward connection act on the right factor. On the local-unit-\(n\) branch define

\[
\boxed{
w=\mathbf1\otimes v_R
-\frac{z^2}{n}\,e\otimes\nabla_\alpha v_R.
}
\tag{17}
\]

The coordinated [nodal construction](scalar-separating-evaluator.md) supplies (16) in the actual cofinite bounded-dual carrier. Equations (5), (11), and (16) give directly

\[
\boxed{Gw=w,\qquad w\bmod z=v.}
\tag{18}
\]

Indeed \(Gv-v=z^2\mathbf1\otimes\nabla_\alpha v_R\), while the correction acquires precisely its negative from \((G_0-1)e=n\mathbf1\); further Taylor terms contain \(z^4\). Both terms of (17) are closed actual insertion columns.

This is a positive partial lift of the original vacuum source. It avoids the unavailable strong identity through the primal vacuum transition. It also explains why a statement confined to inner conjugation misses the relevant correction: (16) is a genuine affine stress action on the bounded dual.

The coefficient has the original physical normalization. The actual family Ward formula gives \(\nabla_\alpha v_R=-\omega\) at \(\alpha=0\). Hence

\[
\boxed{
[z^2]w|_{\alpha=0}
=\frac1n e\otimes\omega
=\frac{\omega\otimes\omega}{12n}.
}
\tag{18a}
\]

The last expression denotes the original generic mixed tensor; the first expression is its retained bounded-dual column. No division by twelve is performed inside \(k\). It is exactly the physical conformal component of the mixed propagator.

Under the two independent original component zero-mode actions on \(P=S_n\), this column acts over \(K\) as

\[
\frac1n\,o(e)|_P\otimes o(\omega)|_P
=\frac n{12}I_{P\otimes P}.
\tag{18b}
\]

The two original critical trace operations therefore give

\[
\boxed{
\frac1n
\operatorname{Tr}_P o(e)\,
\operatorname{Tr}_P o(\omega)
=\frac1n\frac{nD}{12}\,nD
=\frac{nD^2}{12}.
}
\tag{18c}
\]

These are separate component traces, not a replacement by a single tensor-VOA zero mode. On the active ternary branch, the operator in (18b) is not integral on the original tensor lattice, irrespective of whether its total trace is integral. Thus an ordinary matrix trace or a regular-module pseudotrace cannot be justified by declaring this original correction an integral primal endomorphism.

The scalar problem remains separate. The available evaluator on this extended carrier is the original relative dual evaluator. It has not been shown to take the aggregate column (17) to an element of \(A\). An invariant cycle in that coefficient module is not an integral scalar Hodge section. The original mixed normalization and coefficient kernel must remain when evaluating it; [the weight-two contraction calculation](nodal-trace-contraction.md) shows why passing only to a reduced physical matrix image can lose that data.

## What a cyclic or pseudotrace package must still preserve

The [companion construction](separating-trace-equivariance.md) keeps the complete finite cyclic relation space. It allows all cyclic functionals, including pseudotraces, satisfying every original return equation. For an inner semilinear transport, its relative group-cochain obstruction is

\[
z^2\partial_\alpha\ell_0.
\tag{19}
\]

Its marked value is (10). Normal pseudotrace changes lie in the fixed ideal \((z)\), so their coboundaries cannot change that class. A genuine non-inner correction must also transport the actual deformed return rows. The source correction (17) provides an actual column of that kind, but not its missing integral scalar evaluation.

In particular, the cyclic side retains the complete column from each literal holomorphic witness \(\alpha_{\mathrm{hol}}\omega=\sum_i u_i\circ_0v_i\):

\[
b_q\mathsf c_{\alpha_{\mathrm{hol}}}
=\bar\alpha_{\mathrm{hol}}x_n
-\sum_{i,s}s q^s
\bigl(V_{i,-s}U_{i,s}-U_{i,-s}V_{i,s}\bigr)_{n-s}.
\tag{19a}
\]

Here \(q\) is the original cyclic grading parameter, distinct from the separating parameter \(z\), and \(\alpha_{\mathrm{hol}}\) is distinct from the geometric coordinate \(\alpha\). A comparison with the transported current source must carry the whole column (19a). Neither coefficient extension nor a pseudotrace choice permits cancellation of its clearing coefficient or removal of its lower returns. Such a comparison is not inferred merely from the existence of both source constructions.

There is an additional coefficient-level limitation on a crossed-product shortcut. If one replaces semilinear transport by a group unit \(u\) satisfying

\[
u\alpha u^{-1}=\alpha+z^2
\]

and demands an \(A\)-linear ordinary cyclic trace on that crossed algebra, cyclicity forces

\[
z^2\,\operatorname{tr}(1)=0.
\tag{20}
\]

This would exclude even the invariant constant scalar \(\operatorname{tr}(1)=1\). It is therefore not the correct scalar smoothing condition. The target coefficient action must remain in the equivariance equation

\[
\epsilon(Gc)=g(\epsilon(c)).
\]

An ordinary or Hattori–Stallings trace cannot delete that semilinear action by treating it as equality of \(A\)-valued conjugate traces.

The finite cyclic construction also retains the lower-grade returns. The accepted unit return \(496\bmod3\) rules out deleting them, and the powers of the cyclic Rees parameter return their values to the selected coefficient. None of those source rows is removed in (5)–(19). Nor is the Tate parameter identified with the separating parameter \(z\).

## The remaining scalar smoothing map

The actual genus-two source has an invariant vacuum and the original nodal boundary. To obtain the desired weaker scalar smoothing from the constructions here, one still needs an actual trace-compatible comparison with the transported bounded-dual source and an integral \(A\)-valued evaluator on the original aggregate column (17).

The Taylor operation supplies current-compatible semilinear transport. The affine stress correction supplies an invariant cycle. The original relative cap and the kernel comparison (14) keep their selected evaluated class fixed. What is not supplied is the scalar regularity and equivariance of that same physical evaluation. If such an evaluator exists, (10) must vanish, giving \(3\mid D\) on the active branch \(3\nmid n\). No such vanishing or genus-two scalar evaluator is established in this note.
