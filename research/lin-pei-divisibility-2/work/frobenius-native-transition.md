# Frobenius deflation of the native transition

Author derivation, 2026-10-25, continuing from the clean checkpoint \(\mathtt{f44c147}\). The [entry](../ENTRY.md) was read in full. Frobenius deflation preserves the full negative-product quotient exactly and divides the level of every enlarged higher Zhu presentation by the same power of the characteristic. The higher Zhu products, transition maps and finite physical images agree under this identification.

Applied to the actual ternary radical quotient, this transfers full \(C_2\)-cofiniteness whenever a better integral model supplies it. It also identifies precisely why the deflated native transition cannot see the original critical rank: the critical level is between two multiples of three, and that entire transition becomes an identity. No special-fiber holomorphicity, perfect target model or arithmetic cancellation follows.

## The supplied deflation

Let \(k\) be a field of characteristic \(p>0\), and put \(q=p^a\), \(a\ge1\). Let \(\mathcal Q\) be a nonnegatively graded vertex algebra supported in degrees divisible by \(q\), with finite-dimensional graded pieces and its supplied divided translations. Assume its Frobenius deflation is the vertex algebra \(\mathcal W\) with

\[
\mathcal W_h=\mathcal Q_{qh},
\qquad
Y_{\mathcal Q}(v,z)=Y_{\mathcal W}(v,z^q).
\tag{1}
\]

The identification in (1) is the identity on the underlying vector space and vacuum. It gives the exact mode rules

\[
v_j^{\mathcal Q}=
\begin{cases}
v_\ell^{\mathcal W},&j=q(\ell+1)-1,\\
0,&q\nmid j+1,
\end{cases}
\qquad
T_{\mathcal Q}^{[j]}=
\begin{cases}
T_{\mathcal W}^{[j/q]},&q\mid j,\\
0,&q\nmid j.
\end{cases}
\tag{2}
\]

The second formula follows from vacuum creation, so no factorial division in \(k\) is used. For the application below, the [radical conformal theorem](primary-radical-filtration.md) already constructs (1) at \(q=3\), including the conformal vector and Hasse–Möbius structure of \(\mathcal W\). The present calculation does not assume that an arbitrary reduction of a complex VOA admits such a deflation.

## Full negative products are unchanged

Use the full negative-product convention

\[
C_2(X)=\operatorname{span}_k
\{u_{-j}v:u,v\in X,\ j\ge2\}.
\tag{3}
\]

A nonzero negative product of \(\mathcal Q\) in (3) must have \(j=qr+1\), \(r\ge1\). Formula (2) identifies it with \(u_{-r-1}^{\mathcal W}v\). Conversely every such product of \(\mathcal W\) occurs with \(j=qr+1\) in \(\mathcal Q\). Hence, as actual subspaces of the common state space,

\[
\boxed{
C_2(\mathcal Q)=C_2(\mathcal W),\qquad
\mathcal Q/C_2(\mathcal Q)
=\mathcal W/C_2(\mathcal W).
}
\tag{4}
\]

Their quotient products agree as well, since the mode \(-1\) corresponds to itself. Their gradings differ by the factor \(q\). In particular,

\[
\dim_k\mathcal Q/C_2(\mathcal Q)
=\dim_k\mathcal W/C_2(\mathcal W),
\tag{5}
\]

with equality also when the dimensions are infinite. If the first quotient vanishes in old weights greater than \(B\), the second vanishes in weights greater than \(\lfloor B/q\rfloor\).

The use of the full span (3) is essential. For example, every \((-2)\)-product of \(\mathcal Q\) is zero by (2). The span of those products alone therefore cannot replace \(C_2(\mathcal Q)\) in (4).

## Every enlarged circle descends to a specified circle

Retain the explicit [higher Zhu presentation](higher-zhu-relative-trace.md#the-integral-definition-matters). For a homogeneous state \(v\) of weight \(d\), its generators are

\[
C^X_{N,t}(v,w)
=\operatorname{Res}_z
\frac{(1+z)^{d+N}}{z^{2N+2+t}}
Y_X(v,z)w\,dz,
\qquad t\ge0,
\tag{6}
\]

and

\[
s_j^X(v)=T_X^{[j]}v-\binom{-d}{j}v,
\qquad j\ge0.
\tag{7}
\]

Write \(O_N^{\mathrm{pres}}(X)\) for their span and
\(A_N^{\mathrm{pres}}(X)=X/O_N^{\mathrm{pres}}(X)\).
The following calculation concerns these actual generators. At odd characteristic it also concerns the accepted native associative algebra. At two it is a module-presentation and state-product calculation, retaining the existing associativity qualification.

Write

\[
N=qs+r,\qquad 0\le r<q,
\tag{8}
\]

and take \(v\in\mathcal W_h=\mathcal Q_{qh}\). Frobenius gives

\[
(1+z)^{qh+N}=(1+z)^r(1+z^q)^{h+s}
\quad\text{in }k[z].
\tag{9}
\]

Let \(b\) be the least nonnegative residue of \(2r+1+t\) modulo \(q\). If \(b>r\), there is no contributing power from \((1+z)^r\), and the circle (6) is zero. If \(b\le r\), put

\[
\ell=\frac{2r+1+t-b}{q}.
\tag{10}
\]

Then \(\ell\ge1\), since the numerator is at least \(r+1+t>0\). Direct coefficient extraction in (6), using (1) and (9), gives

\[
\boxed{
C^{\mathcal Q}_{N,t}(v,w)
=
\begin{cases}
\binom rb\,C^{\mathcal W}_{s,\ell-1}(v,w),&b\le r,\\
0,&b>r.
\end{cases}
}
\tag{11}
\]

Indeed, a term \(z^{qj+b}\) in the numerator multiplying the mode
\(v_i^{\mathcal W}z^{-q(i+1)}\) contributes precisely when
\(i=j-2s-\ell-1\), the mode index in the circle on the right.

Every circle on the right is attained with coefficient one. For a specified \(\ell\ge1\), choose

\[
\boxed{t=q\ell-r-1\ge0.}
\tag{12}
\]

Then \(b=r\), so (11) gives exactly \(C^{\mathcal W}_{s,\ell-1}\). This proves equality of the two circle spans, rather than only one containment.

For the translation relation, the formal identity
\((1+x)^{-qh}=(1+x^q)^{-h}\) and (2) give

\[
\boxed{
s_j^{\mathcal Q}(v)=
\begin{cases}
s_{j/q}^{\mathcal W}(v),&q\mid j,\\
0,&q\nmid j.
\end{cases}
}
\tag{13}
\]

Together, (11)–(13) prove literal equality of the relation subspaces:

\[
\boxed{
O_N^{\mathrm{pres}}(\mathcal Q)
=O_{\lfloor N/q\rfloor}^{\mathrm{pres}}(\mathcal W).
}
\tag{14}
\]

At level zero, the first surviving circle has \(t=q-1\). The ordinary circle \(t=0\) vanishes when \(q>1\). Thus replacing the enlarged native presentation by its ordinary-circle subspace would lose the equality (14).

## The higher Zhu products agree

Use the actual integral product from the [divided transition calculation](divided-higher-zhu-source.md#an-actual-divided-transition):

\[
v*_N^X w
=\sum_{m=0}^{N}(-1)^m\binom{N+m}{N}
\operatorname{Res}_z
\frac{(1+z)^{\mathrm{wt}_X(v)+N}}{z^{N+m+1}}
Y_X(v,z)w\,dz.
\tag{15}
\]

Write \(m=qu+v_0\), \(0\le v_0<q\), retaining (8). If \(r+v_0\ge q\), blockwise Lucas reduction gives

\[
\binom{N+m}{N}
=\binom{s+u+1}{s}\binom{r+v_0-q}{r}=0
\quad\text{in }k.
\tag{16}
\]

The last binomial coefficient is zero already as an integer because its upper entry is less than \(r\). If \(r+v_0<q\), a residue in (15) would require a power \(z^b\), \(0\le b\le r\), from (9) with

\[
r+v_0-b\equiv0\pmod q.
\tag{17}
\]

Its left side lies between zero and \(q-1\). It can vanish only when \(v_0=0\) and \(b=r\). Thus all terms with \(q\nmid m\) vanish, either by (16) or by the residue condition.

For \(m=qu\), the remaining binomial and sign are

\[
\binom{N+qu}{N}=\binom{s+u}{s},
\qquad (-1)^{qu}=(-1)^u
\quad\text{in }k.
\tag{18}
\]

The sign equality holds for odd \(p\), and both signs are one for \(p=2\). The surviving residue is exactly the \(u\)-th residue in the level-\(s\) product for \(\mathcal W\). Consequently

\[
\boxed{
v*_N^{\mathcal Q}w
=v*_{\lfloor N/q\rfloor}^{\mathcal W}w
}
\tag{19}
\]

as actual states, before taking either quotient. Equations (14) and (19) give the canonical identification

\[
\boxed{
A_N^{\mathrm{pres}}(\mathcal Q)
\cong A_{\lfloor N/q\rfloor}^{\mathrm{pres}}(\mathcal W).
}
\tag{20}
\]

It is an algebra isomorphism wherever the native products are supplied as associative products. No flatness, saturation or cancellation of a vanishing factorial has entered the proof.

## Transition and physical image

All identifications in (20) are induced by the identity on states, so they commute with every level transition. In particular, for \(N\ge1\),

\[
\boxed{
\ker\bigl(A_N^{\mathrm{pres}}(\mathcal Q)
\longrightarrow A_{N-1}^{\mathrm{pres}}(\mathcal Q)\bigr)
\cong
\begin{cases}
0,&q\nmid N,\\
\ker(A_s^{\mathrm{pres}}(\mathcal W)
\longrightarrow A_{s-1}^{\mathrm{pres}}(\mathcal W)),
&N=qs.
\end{cases}
}
\tag{21}
\]

For \(q\nmid N\), the transition itself is the identity under (20), not just an isomorphism inferred from equal dimensions.

The same correspondence holds for the actual finite physical image. A homogeneous \(v\in\mathcal W_h\) has

\[
o_{\mathcal Q}(v)=v^{\mathcal Q}_{qh-1}
=v^{\mathcal W}_{h-1}=o_{\mathcal W}(v).
\tag{22}
\]

The sum of old grades through \(N\) is the same vector space as the sum of new grades through \(\lfloor N/q\rfloor\). Hence the images of (20) on those finite graded state spaces are identical associative operator algebras, including at two where the larger native associativity assertion is not used. Their traces agree on corresponding grades.

These are comparisons within characteristic \(p\). They do not assert that the transition kernel of an integral model commutes with reduction. The actual Tor terms in the [transition base-change sequence](higher-zhu-relative-trace.md#base-change-and-the-transition-kernel) still control that different operation.

## Application to the ternary radical quotient

Return to the standing integral model \(H\) of a target of central charge \(24n\), at a DVR above three. Under the hypothetical failure
\(3\nmid n\dim V_n\), the accepted [radical conformal construction](primary-radical-filtration.md) gives

\[
\mathcal Q=(H\otimes k)/\operatorname{rad}B,\qquad
\mathcal W_h=\mathcal Q_{3h},\qquad
\nu=-[L_{-2}^3\mathbf1/3]\in\mathcal W_2.
\tag{23}
\]

The form on \(\mathcal W\) is nondegenerate and normalized, and its central-charge parameter is \(8n\) in \(k\). This is an actual quotient and actual state, not a replacement residue algebra.

Suppose additionally that the chosen model has finite integral full \(C_2\), or merely that \((H\otimes k)/C_2(H\otimes k)\) is finite-dimensional. A quotient of vertex algebras maps its full negative-product span onto the corresponding span of the quotient. Therefore

\[
(H\otimes k)/C_2(H\otimes k)
\twoheadrightarrow\mathcal Q/C_2(\mathcal Q)
=\mathcal W/C_2(\mathcal W).
\tag{24}
\]

Thus \(\mathcal W\) is \(C_2\)-cofinite, with no further transfer hypothesis. Any finite weight bound for the first quotient divides by three as in (5). Finiteness of the integral quotient \(H/C_2(H)\) supplies the premise by the actual base-change presentation of its relations. The [primitive lattice construction](primitive-lattice-c2-model.md) and [cofinite extension construction](cofinite-base-extension.md) are sufficient sources of such model data in their stated scope.

The exact native comparison is now

\[
A_N^{\mathrm{pres}}(\mathcal Q)
\cong A_{\lfloor N/3\rfloor}^{\mathrm{pres}}(\mathcal W).
\tag{25}
\]

The accepted positive-characteristic finiteness theorem used in the [native completion note](native-completion-defect.md#the-actual-presentation-and-the-finiteness-premise) then makes these higher presentations finite under the premise (24). Their finiteness does not identify them with the vacuum algebra.

In particular \(3\nmid n\), so the original critical transition at \(N=n\) is zero on \(\mathcal Q\) by (21). The critical grade itself is zero there, whereas the original rank \(\dim V_n\) is nonzero and, under the hypothetical failure, a unit modulo three. The [pairing filtration](primary-radical-filtration.md#the-pairing-filtration) already places that rank in the higher pairing layers. Equations (21)–(25) show that the entire deflated native transition misses those layers, not merely one chosen conformal trace.

Consequently a good \(C_2\)-finite model closes the cofiniteness part of the residue-algebra question, but it does not by itself contradict the hypothetical failure. Neither rationality nor holomorphicity of \(\mathcal W\) follows from (24), and neither property has been shown to control the omitted higher pairing-layer rank. A universal better model is also not supplied here. The remaining arithmetic input must constrain those actual layers or relate their extension data to a trace that retains the original critical grade.

## Scope of the calculation

The new assertions are the exact equality of full \(C_2\)-quotients (4), equality of every enlarged circle and translation span (14), the state-product identity (19), and the resulting native and physical transition formulas. Each uses explicit coefficient extraction and Frobenius binomial identities. The conditional radical application uses the already constructed deflation and its invariant form; no unchanged construction was independently re-audited and no divisibility family was tested.
