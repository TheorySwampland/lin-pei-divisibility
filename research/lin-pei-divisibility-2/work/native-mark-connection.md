# Native mark connection and selected normalization

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. This note identifies the connection already furnished by actual coordinate motion on the retained scalar-current carrier. It gives an exact obstruction for an unpaired moving coefficient of arbitrary prime-power order, and separates that obstruction from the cancellation obtained when the prescribed dual coefficient is retained. It does not assume a native Connes operator or extend the selected cyclic pairing through all colored collisions.

## The connection fixed by coordinate motion

Work over a coefficient DVR \(R\), at finite sewing order or coefficientwise over \(R[[Q]]\). The differential fixes \(Q\) and varies the marked point \(t\). Put

\[
S=R[t,t^{-1},(t-1)^{-1}],\qquad K_0=T+L_0.
\tag{1}
\]

The [moving-mark calculation](moving-mark-transgression.md#the-parameter-connection-on-every-displayed-face) supplies the actual connection

\[
\nabla^{\mathrm{nat}}_t=\partial_t+t^{-1}(K_0)_{\mathrm{aux}}.
\tag{2}
\]

It obeys \([\nabla^{\mathrm{nat}}_t,\rho(J)]=\rho(\partial_tJ)\), extends to the displayed current and collision differential, and preserves the old vacuum insertion. Formula (2) is a consequence of the local coordinate \(v=z/t-1\), module translation, grading, and residue integration by parts. It is therefore specified physical data on this presentation, rather than a freely chosen scalar connection.

Let \(I_0=dR\mathbf1\), \(M=U/C\), and retain the scalar current \(c=D_{d\mathbf1}\). For a constant coefficient \(v\in M\), write

\[
\mathfrak c(v)=[c;v\otimes\mathbf1].
\tag{3}
\]

In the simultaneous paired-action presentation, \(c\) has the constant two actions \((-d,+d)\). The main coordinate is fixed and \(K_0\mathbf1=0\), so

\[
\boxed{\nabla^{\mathrm{nat}}\mathfrak c(v)=0,
\qquad
\nabla^{\mathrm{nat}}\bigl(f\mathfrak c(v)\bigr)
=df\,\mathfrak c(v).}
\tag{4}
\]

The scalar-current coefficient carrier is faithful before homology: the integral divided vacuum action retracts onto its allowed scalar label. Thus (4) has not imposed an extra quotient on \(M\).

In the labelled global-current presentation one instead retains the exact derivative

\[
\partial_t c
=-t^{-1}\mathcal N_{1,d\mathbf1}
-\frac d t Z'(z,Q)\mathbf1\,dz.
\tag{5}
\]

The first term is the actual divided-translation null current; the second is old. Both have zero paired action, but their labelled chain homotopies remain part of a comparison. Accordingly, the strict horizontal assertion (4) belongs to the paired-action presentation. Nothing here silently removes (5) in the labelled complex.

## The scalar gauge does not identify this connection

For a geometric unit \(f\in S[[Q]]^\times\), the [Tate scalar construction](tate-deck-cyclic-lift.md#an-explicit-gauge-model-for-the-coefficient-connection) defines a genuine alternative cyclic model by

\[
B_f=M_fBM_f^{-1},\qquad
\nabla_f=d-d\log f\wedge-.
\tag{6}
\]

It makes \(fv\) horizontal. On the retained native carrier, however,

\[
\boxed{\nabla^{\mathrm{nat}}-\nabla_f=d\log f\wedge-.}
\tag{7}
\]

Thus an identification of the two scalar coefficient carriers which sends \(fv\) to the actual endpoint \(f\mathfrak c(v)\) cannot be connection preserving unless \((df)v=0\). Equation (6) is a valid gauge construction, but its identification with (2) does not follow from gauge equivalence.

The sign can also be checked by an ordinary change of frame. If the native constant frame is \(e\), then \(e'=fe\) satisfies

\[
\nabla^{\mathrm{nat}}(a e')=(da+a\,d\log f)e'.
\tag{8}
\]

The connection in the moving frame has the plus sign in (8). Declaring that moving frame horizontal instead changes the connection by the minus term in (6). This distinguishes a coordinate description of the existing connection from a different flat connection.

This is a strict coefficient-level statement. It does not exclude a derived comparison which retains (5), additional current terms, or additional coefficient factors and supplies their required homotopies. Nor does it identify the leading operator of an as-yet unconstructed full native mixed complex.

## Exact obstruction for the selected moving residue

Let \(v_0\) be a constant torsion coefficient in its established integral domain and put

\[
v_n=f_{2,n+1}(t,Q)v_0,\qquad n\ge2.
\tag{9}
\]

Suppose an absolute scalar negative cyclic construction, compatible with the native connection (4), has vertical logarithmic residue \(v_n\). Its leading Hochschild class is closed for that connection. Taking its vertical residue gives the necessary condition

\[
(\partial_t f_{2,n+1})v_0=0.
\tag{10}
\]

This implication is local at the marked divisor. It does not depend on treating the theta functions as algebraically independent, on a choice of deck correction, or on restricting the other poles to be simple. A vertical derivative of a rational Laurent series has zero logarithmic residue, so further scalar components cannot alter (10) without changing the prescribed residue or the coefficient connection.

The actual nodal coefficient is a geometric unit,

\[
f_{2,n+1}(t,0)=\frac{(-1)^nt^n}{(t-1)^{n+2}},
\qquad
\frac{\partial_t f_{2,n+1}(t,0)}{f_{2,n+1}(t,0)}
=-\frac{2t+n}{t(t-1)}.
\tag{11}
\]

Since \(t\) is an indeterminate and the localization is flat, the nodal necessary condition is exactly

\[
\boxed{2v_0=0\quad\text{and}\quad nv_0=0.}
\tag{12}
\]

For example, expand the equality \((2t+n)v_0=0\) in the Laurent-series module at \(t=0\); its coefficients of \(t^1\) and \(t^0\) give the two equalities. Conversely those equalities kill the nodal derivative.

For the full actual sewing series, (12) is also sufficient for (10). If \(n\) is odd, the two integer annihilators force \(v_0=0\). If \(n\) is even, only \(2v_0=0\) remains, and the binomial parity argument in [the Tate lift](tate-deck-cyclic-lift.md#the-selected-even-dyadic-coefficient-passes-this-test) proves

\[
\partial_t f_{2,n+1}\in2S[[Q]].
\tag{13}
\]

Equations (12)–(13) therefore characterize horizontality of the actual moving residue, for arbitrary constant torsion coefficients:

\[
\boxed{
(\partial_t f_{2,n+1})v_0=0
\quad\Longleftrightarrow\quad
2v_0=nv_0=0.
}
\tag{14}
\]

At three, every nonzero coefficient is excluded. At two, odd \(n\) excludes every nonzero coefficient, whereas even \(n\) permits precisely coefficients killed by two. In particular an endpoint coefficient of exact order four cannot have this unpaired fixed-connection scalar lift for any \(n\), even though the [actual prime-power Tate construction](tate-prime-power-cyclic-lift.md) supplies a constant quarter-torsion deck cycle. This is a moving-residue obstruction, not a new obstruction to that constant deck problem.

## Retaining the prescribed dual coefficient

The selected normalized pairing already contains another moving factor. Under the original annihilator condition of [the global face correction](global-face-correction-period.md#the-selected-correction-is-explicit), there is an actual \(h_0\in H_{I,n}\) with

\[
B(v_0,h_0)=\mu_b,
\qquad
h_t=f^{-1}h_0,
\qquad f=f_{2,n+1}.
\tag{15}
\]

This existence premise is retained: it is \(\operatorname{Ann}_R(v_0)\mu_b=0\), not an automatic consequence of choosing a formal inverse of \(f\).

The main-coordinate coefficient and its linking dual have the constant connection. Hence

\[
\nabla^{\mathrm{nat}}v_n=(d\log f)v_n,
\qquad
\nabla^{\mathrm{nat}}h_t=-(d\log f)h_t.
\tag{16}
\]

The actual pairing is connection compatible, giving the exact cancellation

\[
\boxed{
dB(v_n,h_t)=0,
\qquad
v_n\otimes_S h_t=v_0\otimes_Rh_0.
}
\tag{17}
\]

The second equality is literal scalar balancing, with no denominator at two or three: \(f\) is already a geometric unit. Thus the paired coefficient, unlike its first factor alone, is horizontal for the native connection. Applying the linking pairing gives the constant selected scalar \(\mu_b\).

There is consequently a precise scalar construction whenever a constant-coefficient deck cycle \(\Xi(v_0\otimes h_0)\) is available: use the constant module \(M_n\otimes_RH_{I,n}\) and its native tensor connection, then apply the linking map. This construction uses (17), and needs no artificial change from (2) to (6). It retains the selected period \(\mu_b\); it does not annihilate it.

The distinction from the existing native problem is substantive. The one-color current complex has a single coefficient in \(M\), with \(h_t\) initially an evaluating cochain. Replacing it by a two-factor tensor coefficient complex is an additional comparison. Evaluation by a nonhorizontal cochain is not automatically a map of absolute cyclic complexes: its derivative must be combined with the first term in (16). A valid native comparison must therefore keep both factors and the corresponding labelled old/null terms through the colored primitive, rather than erase the first-factor obstruction by a scalar gauge.

## Consequence for further construction

The actual connection now fixes the choices more sharply. The [constant prime-power theta/deck lift](tate-prime-power-cyclic-lift.md) advances the scalar geometry, but cannot by itself lift the moving endpoint (9) with its original single coefficient and connection. The latter obstruction is exactly (14), independently of the free-variable deck obstruction. Retaining the prescribed inverse dual factor instead gives the native horizontal selected tensor (17), under the original linking existence premise. What remains is a native mixed comparison on that paired carrier, with every old and color-moving face retained, and an arithmetic argument forcing its nonzero a priori residue to vanish.
