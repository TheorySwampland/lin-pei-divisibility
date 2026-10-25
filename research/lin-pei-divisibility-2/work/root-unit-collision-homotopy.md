# Root unit collision homotopy

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full for batch 35 from `0cfd4ca`. The root-correction kernel has an actual degree-three unit continuation. Its boundary is the free scalar multiple of the root correction minus a specified old two-field collision chain. Consequently the free scalar relation \(Q(d\mathbf1)\) has a genuine relative filler once that old collision generator is included. This derives the attachment from the actual scalar state product and every residue face; it does not adjoin a filler by its desired differential.

The companion [scalar state-bar calculation](scalar-state-bar-period.md) gives an associative target built from the actual nonunital scalar ideal. Its low-degree differential reproduces this relation. It also shows exactly what the old-source choice costs: the ordinary old-current source retains an order-\(d^2\) extension, whereas the fused old two-field cycle kills its \(d\)-multiple. The latter filling therefore does not preserve a prescribed nonzero connecting class merely by preserving the scalar period.

## The actual kernel and free state label

Use the actual global kernels

\[
H(x)=Z(x/t)-Z(x),
\qquad
K(x,y)=Z(x/y)-Z(x)+Z(y)-Z(t),
\]
\[
L(x,y)=K(x,y)-H(x).
\tag{1}
\]

Keep \(I_0=dR\mathbf1\), free dual labels \(U\), the main quotient \(M=U/C\), and the free auxiliary dual module. For an allowed scalar \(q\mathbf1\in I_0\), let \(Q_q(v)\) be the actual two-field root-correction chain with labels \((q\mathbf1,\epsilon v)\), vacuum coefficients and kernel \(L\). Its complete face formula is

\[
\boxed{bQ_q(v)=iE_q(\bar v),
\qquad E_q(\bar v)=[E_q;\epsilon\bar v],
\qquad E_q=q\mathbf1\,dz/z.}
\tag{2}
\]

The first auxiliary and diagonal faces are respectively \(+q\) and \(-q\) times the same old constant-kernel dual current. They cancel by the actual product \(q\mathbf1\cdot\epsilon v=q\epsilon v\). The second main face gives (2). All statements below are linear on the full free \(v\in U\).

Define the new actual three-field chain

\[
\boxed{
\mathscr R_{q,d}(v):
\quad\text{labels }(q\mathbf1,d\mathbf1,\epsilon v),
\quad\text{kernel }K(x,y)L(y,z).
}
\tag{3}
\]

Its coefficient is the difference

\[
K(x,y)K(y,z)-K(x,y)H(y).
\tag{4}
\]

Both terms are actual global configuration coefficients from the accepted Cauchy construction. The first is an old unit-path coefficient. The second is its stated two-field product with an old constant-kernel dual current in the third variable. Their node representatives and full forward sewing are retained. No arithmetic denominator or inverse sewing parameter is added.

Let the old two-field chain be

\[
\boxed{
T^{\rm old}_{q,d}(v)
=\mathcal T_{q\mathbf1,d\mathbf1}
   (K;\epsilon\bar v\otimes\mathbf1).
}
\tag{5}
\]

Its two integrated labels are ordinary allowed scalar states. Its coefficient has no auxiliary pole. It is an actual old collision chain, not automatically an old Chevalley or ordinary enveloping-bar chain.

## Every face of the three-field chain

Use the same ordered residue convention as the [colored ternary calculation](colored-ternary-unit-rotation.md). The two scalar labels have only their \((-1)\)-products. On vacuum coefficients the relevant faces of (3) are as follows.

| Face | Actual contribution |
| --- | --- |
| First main mark | \(+q\,Q_d(v)\) |
| Diagonal \(x=y\) | \(-q\,Q_d(v)\) |
| Middle main mark | \(0\) |
| Middle auxiliary mark | \(-d\,\mathcal T_{q\mathbf1,\epsilon v}(H(x);\mathfrak v)\) |
| Diagonal \(y=z\) | \(+d\,\mathcal T_{q\mathbf1,\epsilon v}(K(x,z);\mathfrak v)\) |
| Last main mark | \(-T^{\rm old}_{q,d}(v)\) |
| Other auxiliary and nonadjacent scalar faces | \(0\) |

Here \(\mathfrak v=\mathbf1\otimes\mathbf1\). The two first entries cancel literally, retaining their allowed scalar labels.

The middle main assertion follows from the actual local expansions

\[
K(x,1+s)=s^{-1}+O(1),
\qquad L(1+s,z)=O(s).
\tag{6}
\]

Their product has no negative power. Every nonnegative mode of the middle scalar state annihilates the vacuum.

At the middle auxiliary mark, \(L(y,z)\) has residue \(-1\) from \(-Z(y/t)\), while \(K(x,t)=H(x)\). This gives precisely the negative fourth entry of the table. The adjacent diagonal has residue \(+1\) and the fused state \(d\epsilon v\), giving the positive fifth entry. Their sum is

\[
d\,\mathcal T_{q\mathbf1,\epsilon v}(K-H)
=dQ_q(v).
\tag{7}
\]

For the final main face, write the last variable as \(z=1+s\). The kernel \(L(y,1+s)\) has a single simple pole with coefficient \(+1\), from \(Z(1+s)\), and no double pole. After multiplying by the actual weight frame \((1+s)^{\mathrm{wt}(v)-1}\), its coefficient at \(s^{-1}\) is still one. Therefore the only creation term on the vacuum is \(\epsilon v\); there is no \(Tv\) term in this relation.

The last auxiliary face is regular because \(L(y,t)=0\). The first variable is regular at its auxiliary mark. The nonadjacent \(x=z\) coefficient has no diagonal pole; its nonnegative scalar products vanish. The full paired node faces are the ones inherited from (4).

Consequently the complete boundary is

\[
\boxed{
b\mathscr R_{q,d}(v)
=dQ_q(v)-iT^{\rm old}_{q,d}(v).
}
\tag{8}
\]

This is an actual collision identity with the fused and auxiliary terms present. It is not inferred from the action of a zero-mode operator.

## The old chain has its prescribed differential

The complete binary boundary of (5) is

\[
\boxed{
b_OT^{\rm old}_{q,d}(v)
=E_{qd}(\bar v)=dE_q(\bar v).
}
\tag{9}
\]

The first main, second main and diagonal faces contribute respectively \(qE_d\), \(dE_q\), and \(-E_{qd}\). Their sum is \(E_{qd}\). This uses the actual product of the two allowed scalar labels.

Equations (2), (8), and (9) satisfy \(b^2=0\) before imposing any torsion relation. If \(d\bar v=0\), then (5) is a genuine old two-cycle. In particular this holds for the scalar free label \(v=\mathbf1\), since \(M_0=R/dR\).

This old chain must be included explicitly when it is used as a source relation. Ordinary current antisymmetrization with two copies of the central current \(E_d\) does not produce (5): its moving-diagonal kernel and state-product face are additional data.

## A genuine relative scalar Moore attachment

Use the cone convention

\[
\partial(y,o)=(by+io,-b_Oo).
\]

The actual root cycle is

\[
\mathcal R_v^{\,q}=(Q_q(v),-E_q(\bar v)).
\]

With the old two-field generator (5) retained, (8)–(9) give the explicit homotopy

\[
\boxed{
\partial\bigl(\mathscr R_{q,d}(v),+T^{\rm old}_{q,d}(v)\bigr)
=d\,\mathcal R_v^{\,q}.
}
\tag{10}
\]

The plus sign on the old component is essential for this cone convention.

For \(q=d\) and \(v=\mathbf1\), the equality becomes

\[
\boxed{
\partial\bigl(\mathscr R_{d,d}(\mathbf1),
              +T^{\rm old}_{d,d}(\mathbf1)\bigr)
=(Q_d(d\mathbf1),0).
}
\tag{11}
\]

Thus the scalar Moore source \(Ru_2\leftarrow Rc_3\), with \(\partial c_3=du_2\), has the actual chain attachment

\[
u_2\longmapsto\mathcal R_{\mathbf1}^{\,d},
\qquad
c_3\longmapsto
\bigl(\mathscr R_{d,d}(\mathbf1),T^{\rm old}_{d,d}(\mathbf1)\bigr).
\tag{12}
\]

The missing relation chain from [the scalar lift calculation](native-root-scalar-lift.md#the-free-scalar-relation-is-a-collision-lift-period) is therefore supplied in this explicitly enlarged old-relative collision diagram. Formula (12) uses genuine kernels and states for both generators.

The [old collision-period detector](nodal-old-collision-period.md) applies to the stated old two-field residue generators and keeps \(E_d(\bar{\mathbf1})\) nonzero of constant scalar order \(d\). Hence the connecting map still detects \(\mathcal R_{\mathbf1}^{\,d}\), while (11) kills its \(d\)-multiple. In this diagram its annihilator among constant scalars is exactly \(dR\).

No exact order \(d^2\) for the native class before this source enlargement is inferred. Its previously known nonzero connecting period did not prove that stronger order. Conversely, including the old collision chain in (10) is now a specified mathematical operation, not an implicit replacement of the ordinary old source.

## The genuine scalar multiplication gives a finite algebraic comparison

The actual nonunital scalar state ideal is

\[
J_{\rm sc}=dR\mathbf1\oplus\epsilon R\mathbf1.
\]

Its unitization has generators \(e=d\mathbf1\) and \(v=\epsilon\mathbf1\), distinct from the newly adjoined external unit, with true state products

\[
\boxed{e^2=de,\qquad ev=ve=dv,\qquad v^2=0.}
\tag{13}
\]

These are actual cotangent vertex products on this scalar sector. Unlike the full ordinary normal product on arbitrary VOA states, they are associative.

The [scalar state-bar calculation](scalar-state-bar-period.md) keeps the main scalar module \(R\oplus\epsilon(R/d)\), the free auxiliary scalar module, and the free inclusion \(dR\to R\). For its closed-loop coefficient bar, both algebra actions use the main state product. With \(n\) the vacuum coefficient and \(m\) its main dual scalar, put

\[
V_1=n[v|e],\qquad M_2=m[e|e],
\qquad W_1=n[v|e|e].
\]

The actual products (13) give

\[
\boxed{bV_1=m[e],\qquad bW_1=M_2-dV_1.}
\tag{14}
\]

In the first equation the internal fused face is \(-dn[v]\), and the final scalar action is \(+dn[v]\). These are precisely the cancelling scalar/dual faces of (2). The correspondence

\[
Q_d(\mathbf1)\longleftrightarrow V_1,\qquad
T^{\rm old}_{d,d}(\mathbf1)\longleftrightarrow M_2,\qquad
\mathscr R_{d,d}(\mathbf1)\longleftrightarrow-W_1
\tag{15}
\]

matches the displayed boundary identities, including the sign in (10). It supplies a finite state-product realization of those actual faces. It is not yet a comparison of every global current or configuration kernel.

The source choice is decisive even in this small target. With the unchanged ordinary scalar-current source \(U(RE_d)\), the relative scalar sector has an order-\(d^2\) class \(\Gamma\) with \(d\Gamma=[M_2]\ne0\). With the fused old scalar state bar, \(M_2\) is itself a closed old two-chain. Its inclusion gives the exact boundary

\[
b(-W_1,+M_2)=d\Gamma.
\tag{16}
\]

The companion note proves these orders in the stated algebraic model. They are not transplanted to the full native complex by equality of scalar values.

Thus (13) repairs the missing scalar fusion at the level of a genuine associative state algebra, but (16) also explains why closing the old source under that fusion can erase the prescribed connecting class. One cannot simultaneously invoke the new old collision generator to fill \(Q(d\mathbf1)\) and claim that a nonzero original class represented by that same \(d\)-multiple was automatically preserved.

## Cyclic and marked faces remain additional conditions

The finite target distinguishes a closed old loop from an open Cauchy path. A symmetric closed-loop coefficient bar has \(bn[v]=0\), matching the holomorphic dual current \(K_{\mathbf1}=\epsilon\mathbf1\,dz/z\). A two-sided open bar, with main and auxiliary endpoint actions, instead has the genuine color-transfer boundary of \(D_{\epsilon\mathbf1}\). Identifying these two entries would violate their actual degree-one differentials.

There is also a nonzero alternating scalar class in the loop model,

\[
L_{\rm alt}=n[e|v]-n[v|e].
\tag{17}
\]

The companion calculation detects it with exact order \(d\). The genuine square-zero cyclic completion of the coefficient bar has its explicit first Connes test; it does not automatically turn the retained relative \(\Gamma\) into a negative-cyclic cycle. No Connes operator on the geometric collision complex is declared by (15).

The actual marked derivative supplies another constraint. Directly differentiating the kernels gives

\[
D_tL(x,y)=P(t)-P(x/t),
\]
\[
\boxed{
D_t\!\left(K(x,y)L(y,z)\right)
=P(t)L(y,z)+K(x,y)\bigl(P(t)-P(y/t)\bigr).
}
\tag{18}
\]

These are genuine geometric derivative faces. The first derivative is the ordinary current external product already described in [the scalar lift note](native-root-scalar-lift.md#the-marked-derivative-is-an-actual-current-product). The derivative of the old kernel in (5) is \(D_tK=P(t)\); that term is retained when differentiating (8)–(10). In particular the state labels and their product alone do not specify the marked connection or the second scalar de Rham period.

All kernels in (18) use the existing full Tate functions and node extensions. A choice of constant state-bar connection cannot be called their comparison without accounting for these terms. The established scalar Tate cyclic completion is not reopened here; it also does not supply the missing state-labelled connection and root comparison by itself.

## Source and remaining scope

The construction is linear in the actual free \(v\), and therefore commutes with \(C\hookrightarrow U\). For a root Tor representative \((dv,-v)\), the corresponding pairs of chains in (2), (3), and (5) satisfy the same literal coefficient identity before taking the main quotient. Neither a free integrated \(C\)-label nor the scalar basis \(d\mathbf1\) is discarded.

The exact progress is the geometric identity (8), its source-compatible homotopy (10), and the finite state-product realization (13)–(15). It provides a genuine scalar Moore attachment in the old-relative diagram containing the specified old collision chain. It does not supply a period-preserving attachment of an original source requiring \(Z=-a\Gamma=[a\eta]\ne0\) when that connecting class is the multiple killed by (10).

A positive-sewing old scalar relation, if supplied with all of its faces, can be inserted into the absolute form of (8). Its remaining old degree-two term must still be filled or retained; it is not removed by knowing only an old degree-one scalar period. The new target and the actual residue homotopy therefore sharpen the comparison problem while retaining its original arithmetic limitation.
