# Symmetric cyclic sewing

Status: genuine symmetric state-product data now have a canonical coalgebra detector, an explicit conformal coevaluation, and an actual integral cyclic three-input realization in a square-zero vertex algebra. A local chiral residue homotopy compares an ordered product with its collision face. The single-dual-input cyclic normalization retains \(n d_n\) without averaging at three. The arithmetic obstruction is also explicit: the normalized cyclic correlator is integral on its entire allowed state domain exactly when \(\nu I\subseteq A\), which is stronger than the available \(\nu I\subseteq U\). Neither the symmetric detector's Ward descent nor a global cyclic sewing comparison has been established. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Retain

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I=A\cap\nu^{-1}U,
\qquad C=L\cap\nu^{-1}U,
\qquad Q_\nu=U/C.
\tag{1}
\]

The original-row premise is \(A_n\subseteq I\). The actual auxiliary current module is \(A_I^\circ=R\mathbf1\oplus I_{>0}\). All marked-coordinate operations use the accepted integral divided translations and divided \(L_1\)-operators. No generic holomorphicity, unitarity, or integral derived Shapiro theorem is added.

The preceding [relative calculation](derived-vacuum-relative-class.md) reduced the selected \(\Gamma_n\) cycle to unary translation-null currents. The present calculation concerns the genuine quadratic kernel

\[
K=\ker\left(
N=U(\mathfrak g_2)\otimes_{U(\mathfrak g_1)}S
\longrightarrow A_I^\circ\otimes S
\right),
\tag{2}
\]

where \(S\) is the separated-mark sewing ring. The unconditional comparison remains a surjection

\[
H_1\operatorname{Cone}(i)\twoheadrightarrow
(Q_\nu\otimes K)_{\mathfrak g_2},
\tag{3}
\]

with kernel supplied by the separate Shapiro comparison cone. Nothing below removes it.

## The symmetric class and its selected contraction

Write \(v=1\otimes1\in N\), and denote the state-evaluation map by \(p\). The enveloping Hopf coproduct descends to a cocommutative coalgebra on \(N\), because the inducing left ideal is a coideal. Consequently

\[
\Theta_K=(p\otimes p)\Delta_N|_K:
K\longrightarrow A_I^\circ\otimes A_I^\circ
\tag{4}
\]

is a genuine current-module map for the identical-coordinate diagonal action. For the actual quadratic relation

\[
r_{b,a}=(D_bD_a-D_{c_+}-c_0)v,
\qquad Y_ba=c_0\mathbf1+c_+,
\]

it gives

\[
\boxed{\Theta_K(r_{b,a})
=b\otimes a+a\otimes b+c_0\mathbf1\otimes\mathbf1.}
\tag{5}
\]

This construction needs no PBW basis and no division by two. It detects genuine symmetric product data beyond the scalar augmentation of \(K\).

Let \(s\omega\in I\), and choose invariant dual bases \(p_i\in A_n\), \(w_i\in U_n\). The element

\[
\zeta_n(s)=\sum_i\overline w_i\otimes r_{s\omega,p_i}
\in Q_\nu\otimes K
\tag{6}
\]

is basis independent. Composing (4) with the actual first product \(\mu_1(x,y)=x_1y\) gives the exact coevaluation

\[
\boxed{
\sum_iB(w_i,\mu_1\Theta_K(r_{s\omega,p_i}))
=s\left(2nd_n-2(n-1)d_{n-1}+(n-2)d_{n-2}\right).
}
\tag{7}
\]

The lower terms retain all nonprimary descendants. They follow from

\[
p_1\omega=\sum_{j\ge0}(-1)^jT^{(j)}L_jp,
\]
\[
\sum_{m\ge0}\operatorname{Tr}_{A_m}(T^{(j)}L_j)q^m
=(j+1)\left(\frac q{1-q}\right)^j
\sum_{m\ge0}m d_mq^m.
\tag{8}
\]

The [symmetric conformal detector](symmetric-conformal-detector.md) proves these formulas integrally and computes the exact Ward defect. In particular,

\[
\Phi(u\otimes k)=\nu B(u,\mu_1\Theta_K(k))\bmod R
\tag{9}
\]

is a well-defined functional on \(Q_\nu\otimes K\), but has not been proved to descend to its current coinvariants. The two auxiliary copies in (4) have the same local action. A scalar current has total action \(-r+r+r=r\), so this tensor is not automatically a geometric three-mark module. There is also a noncentral conformal Ward defect, recorded in that note.

The premise \(s\omega\in I\) must be retained. Choosing \(s\) with \(\nu s\in R\) always removes the normalized value of (7) modulo \(R\); cancelling such an \(s\) is invalid. Formula (7) is a concrete symmetric detector, not a proved nonzero class of (3).

## An actual cyclic three-input realization

There is a different construction in which cyclicity is genuine; its full derivation is in the [cotangent cyclic tensor](cotangent-cyclic-tensor.md). Form the integral square-zero vertex algebra

\[
W=A\oplus\epsilon U
\subseteq V_F\otimes_F F[\epsilon]/\epsilon^2,
\tag{10}
\]

with its actual inherited vertex products. The perfect hyperbolic invariant form is

\[
\langle a+\epsilon u,b+\epsilon v\rangle_W
=B(a,v)+B(b,u).
\tag{11}
\]

For finite homogeneous inputs define

\[
\mathcal C(x,y,z)=\langle z,Y_W(x,1)y\rangle_W.
\tag{12}
\]

Only finitely many modes contribute to the pairing. Set \(S_0=(-1)^{L_0}\), \(E=e^{-L_1}\), and

\[
\mathfrak r(x,y,z)=(S_0z,Ex,ES_0y).
\tag{13}
\]

Invariant-form covariance and skew symmetry give

\[
\boxed{\mathfrak r^3=1,\qquad\mathcal C\mathfrak r=\mathcal C.}
\tag{14}
\]

All operators in (13) are integral; the exponentials mean the supplied finite divided-\(L_1\) sums. Thus (14) is an actual cyclic vertex-correlator identity, rather than a Connes operator declared on the current Chevalley cone.

The submodule with exactly one \(\epsilon U\) input is the direct sum of its three color placements. The action (13) permutes those summands freely. Its norm map from cyclic coinvariants to cyclic invariants is therefore an integral isomorphism, even at residue characteristic three. Evaluation on a chosen representative defines the descended functional on coinvariants; no division by three is needed. Evaluation of the full orbit sum is three times that functional and is a different normalization.

The ordered selected tensor

\[
z_n=\sum_i\omega\otimes p_i\otimes\epsilon w_i
\tag{15}
\]

has the exact value

\[
\boxed{\mathcal C(z_n)=nd_n.}
\tag{16}
\]

Indeed, matched grading selects only \(\omega_1=L_0\). Unlike (7), this ordered cyclic tensor need not be symmetrized in its two ordinary inputs. It uses \(\omega\in A\), whereas representing it by (6) in the restricted \(I\)-current kernel additionally requires \(\omega\in I\), or a retained scalar \(s\).

The full \(W\)-coevaluation contains both \(A\otimes U\) and \(U\otimes A\) orientations and has selected conformal trace \(2nd_n\). The single ordered coevaluation is valid duality between the two colors; it is not the coevaluation of all of \(W\). Thus neither the orientation sum nor the symmetric coproduct (5) can be substituted while claiming to preserve the normalization in (16).

## The exact arithmetic domain of the cyclic pairing

There is a sharp integrality criterion for the normalized version of (12). Restrict to exactly one \(U\)-input, at least one other input in \(I\), and the remaining input in \(A\) or \(A_I^\circ\). Then

\[
\boxed{
\nu\mathcal C\text{ is integral on every such triple}
\quad\Longleftrightarrow\quad
\nu I\subseteq A.
}
\tag{17}
\]

For sufficiency, the vertex ideal property puts every relevant product coefficient in \(I\). If \(\nu I\subseteq A\), its pairing against \(U=A^\#\) is integral. Cyclicity treats the other placements.

For necessity, use the allowed vacuum in the remaining ordinary slot:

\[
\mathcal C(\mathbf1,a,\epsilon u)=B(u,a),
\qquad a\in I,\ u\in U.
\tag{18}
\]

Integrality of \(\nu B(u,a)\) for every \(u\in U\) is exactly \(\nu a\in U^\#=A\), grade by grade. The vacuum already detects the full criterion; higher products cannot weaken it.

The available condition is only \(\nu I\subseteq U\). In particular, if \(\nu\notin R\), \(A_n\ne0\), and \(A_n\subseteq I\), a dual pair \(p_i,w_i\) gives

\[
\nu\mathcal C(\mathbf1,p_i,\epsilon w_i)=\nu\notin R.
\tag{19}
\]

Thus a normalized integral cyclic cochain on this entire full-dual state domain is impossible in the nontrivial arithmetic case. This is a concrete row-integrality obstruction, not merely the absence of a cyclic structure.

There is nevertheless a well-defined torsion-valued cyclic functional. If the unique \(U\)-input changes by \(c\in C\), then for any relevant product coefficient \(a'\in I\subseteq A\),

\[
\nu B(c,a')=B(\nu c,a')\in R.
\tag{20}
\]

Consequently \(\nu\mathcal C\bmod R\) descends to the corresponding colored module with its unique dual input in \(Q_\nu\), and remains invariant under (13). Its selected value on (15) is \(\nu n d_n\). The functional's existence does not make its selected cyclic class a boundary.

This last normalization must not be confused with the original selected value \(\nu d_n\). If \(\nu=n/12\), the conformal tensor (15) must instead be paired with \(\mathcal C/12\) to give the target \(nd_n/12\). The same descent proof then requires \(C/12\subseteq U\). It follows from \(\nu C\subseteq U\) when \(n\) is a unit in \(R\), but is additional when \(n\) is not a unit. In particular, cancelling the conformal factor \(n\) is not justified in the dyadic case \(v_2(n)=1\). More generally, criterion (17) holds with any scalar \(\xi\) in place of \(\nu\); the normalization \(\xi=1/12\) requires \(I/12\subseteq A\) for integrality on the whole state domain.

## What the local collision homotopy supplies

The [cotangent calculation](cotangent-cyclic-tensor.md) constructs an actual local chiral comparison. For a finite Laurent polynomial \(G(s)\) with at most a simple pole, put

\[
F(z_1,z_2,z_3)=\frac{G(z_1-z_2)}{z_2-z_3},
\qquad
c=\operatorname{Res}_sG(s)Y(b,s)a\,ds.
\tag{21}
\]

In the genuine three-input residue differential applied to \((b,a,\mathbf1;F)\), the \(23\) face is the ordered product chain, the \(13\) face vanishes by creation, and the \(12\) face is the collision state. With the displayed face order,

\[
\boxed{
d_2(b,a,\mathbf1;F)
=[b;a;G]-[c;\mathbf1;1/s].
}
\tag{22}
\]

All coefficients and residues in this identity are integral. At nodal sewing order, the Möbius coordinate \(s=(z-t)/(z-1)\) turns the conformal Cauchy current into the finite coefficient

\[
G_\omega(s)=\frac{(t-s)^2(1-s)^2}{(t-1)^2s}.
\tag{23}
\]

The conformal field has no Schwarzian contribution for this Möbius map. The other state labels must still be transported by their actual marked-coordinate operators. In particular, (23) cannot be paired with unchanged dual bases and called the original selected scalar.

Equation (22) is an actual product/collision homotopy. It preserves the ordered product value by moving it to the state \(c\); it does not make that value zero. It also does not yet identify all its main-point faces and coordinate transformations with the separated-mark cone class (6), or extend to the Tate sewing completion and the specified native gluing bimodule.

The complementary [conformal product pairing](conformal-product-pairing.md) computes the missing coordinate issue directly at nodal order. The untransported contraction retains \(s n d_n/(t-1)^2\) but has an explicit Ward defect. The genuine fusion transport removes that defect, and the resulting scalar evaluation of every Cauchy-product cone relation is zero. Thus correcting the coordinates cannot by itself promote the untransported selected value to a new invariant of \(K\).

## Remaining comparison

There are now three distinct, explicit pieces: the canonical symmetric detector (4), the ordered integral cyclic correlator (12), and the local product/collision homotopy (22). The first has a computed Ward defect and a leading factor two. The second retains \(nd_n\) with an honest cyclic normalization, but its fully integral fractional normalization has the exact obstruction (17). The third supplies actual higher vertex-product geometry while retaining the collision endpoint.

The unresolved step is a global chain comparison that respects the chosen colors, carries the actual symmetric kernel class through native sewing, and supplies the required integral or torsion-valued pairing on that chain comparison. It must account for the main-point coordinate transport, the identical-coordinate mismatch in (4), and the still-present Shapiro defect in (3). No cyclic operator on the current cone, no integral cyclic enhancement of the full native gluing bimodule, and no holomorphic vanishing of the selected class are inferred from these local constructions.

The subsequent [global cotangent comparison](global-cotangent-comparison.md) closes the selected `/12` denominator issue, including even dyadic \(n\): on the actual grade-\(n\) conformal cyclic carrier, the factor \(n\) makes the original condition \(\nu C\subseteq U\) sufficient, and primitivity of \(\omega\) prevents an additional tensor kernel. That note also supplies the genuine global collision relation with all main-point corrections. Extending the pairing to off-grade collision faces retains an explicit finite annihilator criterion; the scalar-current endpoint, compatibility on the full global relation carrier, and the Shapiro/native sewing comparison remain unresolved.
