# Global Euler lift for a four-point Ward quotient

Status: an explicit proper stable four-point family, an integral logarithmic connection preserving its global regular-current Ward relations, and compatibility with forward sewing. No flatness of coinvariants or perfect invariant form is required. Extension to a different plumbing graph and the cyclic norm comparison remain separate. Written 2026-10-23.

## The proper family

Let \(R\) be one of the accepted DVR bases, put \(A=R[[q]]\), and use the integral VOA model \(M\) and its graded dual \(N\). All module lattices below have integral translation and grading operators; they may be \(M\) or \(N\). Write \(T=L_{-1}\).

Start with \(\mathbb P^1_z\times\operatorname{Spec}A\), with labelled sections

\[
p_0=0,\qquad p_q=q,\qquad p_1=1,\qquad p_\infty=\infty.
\tag{1}
\]

Blow up the ideal \((z,q)\) near \(z=0\). The resulting proper flat curve \(\mathscr C\) is a stable four-pointed genus-zero family. Its central fibre has a bubble carrying \(p_0,p_q\), and an outer component carrying \(p_1,p_\infty\), each with one node.

Two relevant charts are

\[
z=qx,\qquad zw=q.
\tag{2}
\]

The bubble marks are \(x=0,1\), and its node is \(x=\infty\), with coordinate \(w=x^{-1}\). The outer node has coordinate \(z\). The stable external coordinates are

\[
\xi_0=x,\qquad
\xi_q=x-1,\qquad
\xi_1=z-1,\qquad
\xi_\infty=z^{-1}.
\tag{3}
\]

Since \(1-q\) is a unit, the other marked sections remain disjoint over the formal base.

Put \(D=q\partial_q\). The derivation holding \(z\) fixed preserves the ideal \((z,q)\), so it lifts to the whole blowup. In the charts (2), its lift is

\[
\widetilde D=D-x\partial_x,
\qquad
\widetilde D=w\partial_w\quad(zw=q).
\tag{4}
\]

It is regular and logarithmic over the central fibre. It is not tangent to the moving marked section. The translation term derived below is exactly the correction for that movement.

## The moving-point connection

First invert \(q\) and use the external coordinates \(z,z-q,z-1,z^{-1}\). Let

\[
X=E_0\otimes_RE_q\otimes_RE_1\otimes_RE_\infty
\]

be the external tensor module, with the \(q\)-adic completion of its algebraic direct sum grading. For a global current represented on the affine \(z\)-chart by \(a f(z,q)\,dz\), let \(\rho\) be its sum of residue actions at the four marks. The current coefficient is regular away from those marks. Connection images have zero residue action; throughout, Ward relations use the actual operator image and its closed span.

At the moving point, the operator is

\[
J_q(a,f)
=\operatorname{Res}_{\xi=0}
f(q+\xi,q)\,Y_{E_q}(a,\xi)\,d\xi.
\tag{5}
\]

Differentiating its coefficients gives

\[
[D,J_q(a,f)]
=J_q(a,D_zf)+
q\operatorname{Res}_{\xi=0}
(\partial_zf)(q+\xi,q)Y(a,\xi)\,d\xi,
\tag{6}
\]

where \(D_z\) means \(q\partial_q\) with \(z\) fixed. Translation covariance and formal integration by parts give

\[
[qT_q,J_q(a,f)]
=-q\operatorname{Res}_{\xi=0}
(\partial_zf)(q+\xi,q)Y(a,\xi)\,d\xi.
\tag{7}
\]

The remaining coordinates are independent of \(q\); the opposite-coordinate transformation at infinity is independent of \(q\) as well. Therefore

\[
\boxed{
\nabla_{\mathrm{sm}}=D+qT_q,
\qquad
[\nabla_{\mathrm{sm}},\rho(a f\,dz)]
=\rho(aD_zf\,dz).
}
\tag{8}
\]

The derivative \(D_z\) preserves the ring of global rational functions regular away from \(0,q,1,\infty\), and it commutes with \(T+\partial_z\) on state-valued current representatives. Thus (8) already proves preservation of the full global Ward relation submodule on the smooth family. This is not a consequence inferred from its rank.

The general characteristic-zero mechanism, in which a Virasoro action together with a base derivation preserves the global current image and its action submodule, appears in [Damiolini–Gibney–Tarasca, §6.3, equations (26), (30), Lemmas 6.3–6.4](https://www.angelagibney.org/wp-content/uploads/2019/01/conVA_arXiv.pdf). Equations (6)–(8) give the integral computation needed here.

## The stable external correction

At the two bubble marks, the old coordinates are \(q\xi_0\) and \(q\xi_q\). Hence the map from stable-coordinate inputs to old-coordinate inputs is

\[
g=q^{H_0+H_q},
\qquad H_i=L_0^{(i)}.
\tag{9}
\]

On the punctured base,

\[
g^{-1}\nabla_{\mathrm{sm}}g
=D+H_0+H_q+T_q.
\]

This yields the integral operator

\[
\boxed{
\nabla_{\mathrm{st}}=D+A_{\mathrm{bub}},
\qquad
A_{\mathrm{bub}}=H_0+H_q+T_q.
}
\tag{10}
\]

Its coefficients are regular at \(q=0\). The gauge \(g^{-1}\) is used only to derive the formula after inverting \(q\); the operator in (10) is defined directly on the stable integral tensor lattice.

## Preservation at the node

Regularity of (10) alone would not establish preservation of the integral Ward submodule. The current derivative must preserve actual global regular sections, including the node lattice. This can be checked on the proper family.

On the main chart its action on current coefficients is \(D_z\). On the bubble chart, a homogeneous state \(a\) of weight \(h\) transforms a current by

\[
a f_z(z,q)\,dz
\longmapsto
a f_x(x,q)\,dx,
\qquad
f_x=q^{1-h}f_z(qx,q).
\tag{11}
\]

The induced current derivative is

\[
\mathcal D_{\mathrm{cur}}(a f_x\,dx)
=a\left(Df_x-x\partial_xf_x+(h-1)f_x\right)\,dx.
\tag{12}
\]

Indeed, substitution into (11) gives

\[
(D-x\partial_x+h-1)f_x
=q^{1-h}(D_zf_z)(qx,q).
\tag{13}
\]

Thus the two chart descriptions agree. On state sections and current sections respectively, the operators are

\[
\mathcal D_{\mathrm{state}}=D-x\partial_x+L_0,
\qquad
\mathcal D_{\mathrm{cur}}=D-x\partial_x+L_0-1.
\tag{14}
\]

They satisfy

\[
\mathcal D_{\mathrm{cur}}(T+\partial_x)
=(T+\partial_x)\mathcal D_{\mathrm{state}}.
\tag{15}
\]

The \(-1\) in the current operator accounts for the differential \(dx\).

Near the node, use the integral logarithmic extension established in [nodal current transport](nodal-current-transport.md). Its constant transition and relative connection are

\[
\gamma=e^{L_1}(-1)^{L_0},
\qquad
\lambda=\frac{dz}{z}=-\frac{dw}{w},
\qquad
\nabla_{\mathrm{rel}}
=(\delta+T+L_0)\lambda,
\qquad
\delta=z\partial_z-w\partial_w.
\tag{16}
\]

In the weighted node frame \(z^{L_0}\), the induced lift is simply \(w\partial_w\) on coefficients, with state vector fixed. It preserves the regular ring \(A[[z,w]]/(zw-q)\), and

\[
[w\partial_w,\delta+T+L_0]=0.
\tag{17}
\]

This preserves both the regular current lattice and the connection image.

For an explicit check, a regular node generator has branch states

\[
\left(
q^jz^{h+i-j}a,\
(-1)^hq^i\sum_{k\geq0}w^{h-k+j-i}E^{(k)}a
\right).
\tag{18}
\]

On the ordinary \(w\)-coordinate state frame the same lift is \(D+w\partial_w-L_0\). It multiplies the \(k\)-th summand in (18) by

\[
i+(h-k+j-i)-(h-k)=j,
\]

exactly the multiplier on the \(z\)-branch. Thus the weighted-frame statement includes every divided-\(L_1\) correction.

These compatible chart operators send global regular current sections to global regular current sections. On the punctured base, their residue action obeys (8) after the gauge (9). Both sides extend integrally to the stable ambient tensor module, so their equality holds at \(q=0\) as well. Only the ambient module, which is \(q\)-torsion-free, is used for this extension; no torsion-freeness or flatness of the Ward quotient is assumed.

Consequently, for every global regular current \(J\),

\[
[\nabla_{\mathrm{st}},\rho(J)]
=\rho(\mathcal D_{\mathrm{cur}}J).
\tag{19}
\]

For a Ward generator \(\rho(J)v\),

\[
\nabla_{\mathrm{st}}(\rho(J)v)
=\rho(\mathcal D_{\mathrm{cur}}J)v
+\rho(J)\nabla_{\mathrm{st}}v,
\tag{20}
\]

which lies in the Ward relation submodule before taking the quotient. Equations (19)–(20) establish the desired global descent.

No central-charge denominator occurs in these formulas. The external corrections use \(L_{-1}\) and \(L_0\); the relevant coordinate changes are Möbius changes, for which the Schwarzian correction vanishes.

## The normalized comparison and sewing

The central normalization consists of two constant three-pointed spheres over \(A\):

* The outer sphere has coordinate \(z\), external marks \(1,\infty\), and node \(z=0\).
* The bubble has coordinate \(x\), external marks \(0,1\), and node \(x=\infty\), with \(w=x^{-1}\).

Put the canonical node pair \(M_z\otimes_RN_w\) at those two node branches. Let

\[
C(q)=\sum_{h\geq0}q^h c_h
\in\widehat{M_z\otimes_RN_w}
\tag{21}
\]

be its sewing tensor. The forward global sewing map established by the regular-node cancellation is

\[
\mathsf S:[v]\longmapsto[v\otimes C(q)].
\tag{22}
\]

Here the source is the stable-family external regular-current quotient, and the target is the comparison-family global regular-current quotient, completed over \(A\). The node restriction calculation proves that (22) respects the source relations; no factorization isomorphism is invoked.

The global bubble vector field \(x\partial_x\) supplies an actual Ward relation in the target. Its three local expressions are

\[
x\partial_x=\xi_0\partial_{\xi_0}
=(\xi_q+1)\partial_{\xi_q}
=-w\partial_w.
\]

Accordingly its total residue operator is, up to the common sign convention for vector fields,

\[
A_{\mathrm{bub}}-L_0^{N_w}.
\tag{23}
\]

Thus this operator acts by zero in the comparison quotient. This is where the external correction is identified with the node energy, without an additional factor two.

The comparison curve and its coordinates are constant, so \(D\) preserves its global Ward relations. Since

\[
DC(q)=L_0^{N_w}C(q),
\tag{24}
\]

one obtains the actual global intertwining identity

\[
\boxed{
D\,\mathsf S([v])
=\mathsf S\bigl(\nabla_{\mathrm{st}}[v]\bigr).
}
\tag{25}
\]

Indeed, differentiate \(v\otimes C(q)\), use (24), and replace the node \(L_0\) by \(A_{\mathrm{bub}}\) using (23). The argument takes place in the global target quotient and does not assume that \(\mathsf S\) is injective, surjective, or an isomorphism.

On the evaluation-side local quotient, the same node term is the correction \(D+L_0\) obtained in [nodal current transport](nodal-current-transport.md). The present calculation supplies its proper four-point global origin and the missing external-coordinate terms.

## Integral divided connection

For this specific family, the connection has an integral formal multiplicative transport. Introduce \(u=1+\epsilon\), and let \(U_u\) substitute \(q\mapsto uq\) in coefficients. Define

\[
\mathcal P_u
=e^{\epsilon T_q}\,u^{H_0+H_q}U_u.
\tag{26}
\]

This is interpreted \(\epsilon\)-adically. Its coefficient of any fixed power of \(\epsilon\) uses only finitely many divided translations, so it acts on algebraic states without requiring the invalid operator \(e^{T_q}\) at a unit translation parameter.

The corresponding transport of global currents has the following compatible descriptions:

\[
\begin{array}{c|c}
\text{chart}&\text{transport}\\ \hline
\text{main}&
a f(z,q)\,dz\longmapsto a f(z,uq)\,dz\\
\text{bubble},\ \mathrm{wt}(a)=h&
a f(x,q)\,dx\longmapsto
u^{h-1}a f(u^{-1}x,uq)\,dx\\
\text{weighted node frame}&
F(z,w,q)a\lambda\longmapsto
F(z,uw,uq)a\lambda .
\end{array}
\tag{27}
\]

The node substitution preserves \(zw=q\), and the bubble formula agrees with the main formula by (11). These transformations preserve the relative connection image as well. At a moving external mark, a translated pole is expanded formally in \(\epsilon\); for example,

\[
\frac1{z-uq}
=\sum_{j\geq0}
\frac{\epsilon^jq^j}{(z-q)^{j+1}}.
\tag{28}
\]

Each coefficient is again a regular current away from the same marked divisor. No assertion of an automorphism of the four-pointed family at a numerical value \(u\ne1\) is being made.

Write this current transport as \(\mathcal T_u\). The exact covariance identity is

\[
\mathcal P_u\,\rho(J)\,\mathcal P_u^{-1}
=\rho(\mathcal T_uJ).
\tag{29}
\]

On the smooth trivialization it is the formal translation identity for
\(e^{\epsilon qT_q}U_u\): substitution first moves \(q+\xi\) to \(uq+\xi\), while conjugation of the vertex operator translates \(\xi\) by \(\epsilon q\), returning the coefficient to \(f(q+\xi,uq)\). The gauge (9) gives (26). All Taylor coefficients are integral, and the chart formulas (27) extend (29) to the node. Thus every coefficient of \(\mathcal P_u\) preserves the global Ward relation submodule.

For \(v\) homogeneous of bubble external weights \(h_0,h_q\),

\[
[\epsilon^r]\mathcal P_{1+\epsilon}(q^kv)
=q^k\sum_{j=0}^r
\binom{k+h_0+h_q}{r-j}T_q^{(j)}v.
\tag{30}
\]

Over the fraction field this coefficient equals \(\binom{\nabla_{\mathrm{st}}}{r}\); formula (30) defines it integrally. Its Ward compatibility follows from (29), rather than from division of the first-order relation (20) by \(r!\). In particular, the order-three and order-four divided operators exist on this global Ward quotient.

There is a distinction for the target of sewing. Equation (25) proves first-order intertwining on the ordinary comparison coinvariants. It does not, by itself, justify cancelling \(r!\) in that possibly torsion module to obtain divided intertwining. If the comparison is subsequently evaluated by a \(D\)-compatible scalar map to a torsion-free \(R[[q]]\)-module, then divided intertwining after that evaluation does follow: multiply by \(r!\), use (25) repeatedly, and cancel \(r!\) in the scalar target. No such cancellation in a torsion coinvariant module is assumed.

## Scope

This proper family gives an explicit global Euler lift, a connection on the actual integral regular-current Ward quotient, and compatibility with forward sewing. Its proof uses coordinate covariance and the canonical graded dual pair, without integral higher-genus factorization or a perfect invariant form.

The connection and its divided operators concern this labelled four-point plumbing with parameter \(q\). An application to another graph must specify its base map, external coordinates, node parameters, and group action, and show that the corresponding lift and sewing map agree. In particular, the formula does not itself produce a compatible lift for the simultaneous active-edge plumbing of a \(K_4\) graph. It also does not identify a selected trace with the original cyclic boundary class or prove a cyclic norm cancellation.
