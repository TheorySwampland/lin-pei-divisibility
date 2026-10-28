# The retained regular three-current return

The regular row \(\mathcal W/4\) has a concrete primal stress observation. With the original critical coevaluations, its unpermuted return is \(n^3D^3/4\), and its single-cyclic return is \(n^3D/4\). Both reduce to \(nD/4\) modulo three. The full \(U_{3n}\) unpermuted source has an additional explicit orbit sum. These integral values are not identified with each other.

The full regular stress current is \(T+L_0\). It commutes with every regular current, including a non-Virasoro input; the raising terms cancel in that commutator before taking traces. For a nonconstant current coefficient, the same calculation retains its exact derivative contact. These facts evaluate the regular row and some of its endpoint compatibility; they do not prove that its marked observation vanishes.

The [entry](../ENTRY.md) was read in full. The actual row is [global-chiral-cyclotomic-relation.md, equations (19)–(21)](global-chiral-cyclotomic-relation.md#ternary-tree-and-its-retained-regular-term), with its original state labels and endpoint module. These are author derivations, without an independent-review claim.

## The actual regular current

Let \(a\in S_h\) be homogeneous of positive weight. In the retained coordinate \(s=x-1\), the current with regular global coefficient one acts by
\[
\boxed{
J(a)=\operatorname{Res}_{s=0}(1+s)^{h-1}Y(a,s)\,ds
=\sum_{j=0}^{h-1}\binom{h-1}{j}a_j.
}
\tag{1}
\]
Equivalently, writing the ordinary conformal degree shift as \(d=h-1-j\),
\[
J(a)=\sum_{d=0}^{h-1}J_d(a),
\qquad
J_d(a)=\binom{h-1}{d}a_{h-1-d}.
\tag{2}
\]
Every shift is nonnegative, and \(J_0(a)=o(a)\). In particular
\[
\boxed{J(\omega)=T+L_0.}
\tag{3}
\]
For the vacuum state, the corresponding regular current action is zero. The expressions below retain (1); its positive-degree terms are not deleted from the current source.

There is an exact regular-current Ward cancellation. The standard mode relations give
\[
[T+L_0,a_j]=-j\,a_{j-1}+(h-1-j)a_j.
\tag{4}
\]
The coefficient of \(a_j\) in the commutator with (1) is
\[
(h-1-j)\binom{h-1}{j}
-(j+1)\binom{h-1}{j+1}=0.
\]
Hence
\[
\boxed{[J(\omega),J(a)]=0}
\tag{5}
\]
on the entire original coefficient module, before trace or grade selection.

For an actual scalar coefficient \(F(x)\), keep
\[
J_F(a)=\operatorname{Res}_{s=0}
F(1+s)(1+s)^{h-1}Y(a,s)\,ds.
\tag{6}
\]
Integration by parts in the literal residue, using
\([T+L_0,Y(a,s)]=(1+s)\partial_sY(a,s)+hY(a,s)\), gives
\[
\boxed{
[T+L_0,J_F(a)]=-J_{x\partial_xF}(a).
}
\tag{7}
\]
Thus (5) is restricted precisely to the regular constant coefficient. The \(X\)-kernel of a holomorphic circle row retains the term \(-J_{DX}(a)\). Equation (7) is integral for the retained coefficients and uses no inverse to a factorial.

The general regular-current bracket also retains the full OPE:
\[
\boxed{
[J(a),J(b)]
=\sum_{\ell=0}^{h-1}\binom{h-1}{\ell}J(a_\ell b).
}
\tag{8}
\]
It follows by expanding the mode commutator and applying the binomial convolution to each singular OPE state. The special case (5) uses
\[
J(Tb)=-(\operatorname{wt}b)J(b),
\tag{9}
\]
so the \(Tb\) and \(L_0b\) terms cancel exactly. Replacing (3) by \(L_0\) before this step would destroy that cancellation.

## Original coevaluation and return

Let \(P_m=S_m\), \(d_m=\operatorname{rank}P_m\), and \(D=d_n\). Use the literal dual coevaluation
\[
c_m=\sum_i\varphi_{m,i}\otimes u_{m,i}
\in P_m^*\otimes_RP_m.
\tag{10}
\]
Its identification with a physical-dual tensor uses the original invariant form and lands in \(S^\#\), with no perfectness assumption.

Put \(U=S^{\otimes3}\), \(H=L_0^{(1)}+L_0^{(2)}+L_0^{(3)}\), and let \(\sigma\) be the right cyclic permutation of the three factors. For the three separate-sheet currents define the ordered action return
\[
\mathscr R_\epsilon(a_1,a_2,a_3;q)
=\frac14\operatorname{Tr}_U
\left(\epsilon J(a_1)^{(1)}J(a_2)^{(2)}J(a_3)^{(3)}
q^{H-3n}\right),
\qquad \epsilon=1,\sigma.
\tag{11}
\]
This is the concrete endpoint action observation of the regular row. It is not an assertion that this functional already extends to a cocycle on the full derived comparison carrier.

Because all shifts in (2) are nonnegative and \(\epsilon\) preserves \(H\), every closed term in (11) has \(d_1+d_2+d_3=0\), hence \(d_1=d_2=d_3=0\). Therefore
\[
\boxed{
\mathscr R_1
=\frac14q^{-3n}\prod_{i=1}^3
\left(\sum_{m\ge0}q^m\operatorname{Tr}_{P_m}o(a_i)\right),
}
\tag{12}
\]
and literal cyclic contraction of the functional-dual slots gives
\[
\boxed{
\mathscr R_\sigma
=\frac14\sum_{m\ge0}q^{3m-3n}
\operatorname{Tr}_{P_m}\bigl(o(a_3)o(a_2)o(a_1)\bigr).
}
\tag{13}
\]
The disappearance of the raising terms is a consequence of closed-loop grading. It does not remove them from the endpoint differential or from a product involving polar currents.

## Fixed critical source and full critical source

On the fixed tensor \(c_n^{\otimes3}\), including its propagator weight \(q^{3n}\) and physical return \(q^{-3n}\), equations (12)–(13) give
\[
\boxed{
\mathscr R_1^{\,P_n^3}
=\frac14\prod_{i=1}^3\operatorname{Tr}_{P_n}o(a_i),
\qquad
\mathscr R_\sigma^{\,P_n^3}
=\frac14\operatorname{Tr}_{P_n}(o(a_3)o(a_2)o(a_1)).
}
\tag{14}
\]

The full coevaluation of \(U_{3n}\), however, contains every
\[
c_r\otimes c_s\otimes c_t,\qquad r+s+t=3n.
\tag{15}
\]
Its unpermuted return is
\[
\boxed{
\operatorname{CT}\mathscr R_1
=\frac14\sum_{r+s+t=3n}
\operatorname{Tr}_{P_r}o(a_1)
\operatorname{Tr}_{P_s}o(a_2)
\operatorname{Tr}_{P_t}o(a_3).
}
\tag{16}
\]
Its single-cyclic return is still the second expression of (14): the zero-degree operators preserve the three individual grades, so a cyclic trace can contribute only when all three grades equal \(n\).

For the primary choice \(a_1=a_2=a_3=\omega\), the values are
\[
\boxed{
\mathscr R_1^{\,P_n^3}=\frac{n^3D^3}{4},
\qquad
\mathscr R_\sigma^{\,P_n^3}
=\operatorname{CT}\mathscr R_\sigma
=\frac{n^3D}{4}.
}
\tag{17}
\]
The full unpermuted critical value has the exact finite decomposition
\[
\boxed{
\operatorname{CT}\mathscr R_1
=\frac{n^3D^3}{4}
+\frac34
\sum_{\substack{[(r,s,t)]_{C_3}\\r+s+t=3n,\ (r,s,t)\ne(n,n,n)}}
rst\,d_rd_sd_t.
}
\tag{18}
\]
Each nonconstant grade orbit has length three; the sum chooses one representative and retains its actual grade-return coefficient. No averaging by three is used.

Since \(n,D\) are rational integers and four is a unit at three,
\[
\boxed{
\mathscr R_1^{\,P_n^3}
\equiv \mathscr R_\sigma^{\,P_n^3}
\equiv \operatorname{CT}\mathscr R_1
\equiv \frac{nD}{4}\pmod{3R}.
}
\tag{19}
\]
Thus a source-compatible proof that this primal regular row has zero ternary observation would imply \(3\mid nD\). Equations (17)–(19) evaluate the row; they do not establish that source vanishing. The off-critical orbit sum in (18) and the difference \(n^3(D^3-D)/4\) remain explicit before reduction.

## Dual rescaling is a different source

For \(a_i=\kappa_i\omega\), the generic-fiber values in (14) are
\[
\mathscr R_1^{\,P_n^3}
=\frac{\kappa_1\kappa_2\kappa_3\,n^3D^3}{4},
\qquad
\mathscr R_\sigma^{\,P_n^3}
=\frac{\kappa_1\kappa_2\kappa_3\,n^3D}{4}.
\tag{20}
\]
In particular:

| Three identical state inputs | Unpermuted \(P_n^3\) return | Single-cyclic \(P_n^3\) return |
| --- | --- | --- |
| \(\omega\) | \(n^3D^3/4\) | \(n^3D/4\) |
| \(e=\omega/12\) | \(n^3D^3/(4\cdot12^3)\) | \(n^3D/(4\cdot12^3)\) |
| \(\tau_n=(D/12)\omega\) | \(n^3D^6/(4\cdot12^3)\) | \(n^3D^4/(4\cdot12^3)\) |

Only the first row is the primal stress source in (19). The last two are generic-fiber rescalings; membership in \(S_2^\#\) does not make the three current inputs integral primal states. In particular the cyclic \(e^3\) value has three-adic valuation
\[
3v_3(n)+v_3(D)-3,
\tag{21}
\]
so its integrality can be stronger than the original ternary condition. The \(\tau_n^3\) row also changes the original critical-source normalization and is not substituted for \(\mathcal W\).

## All endpoint rows and the cyclic seam

Use the unweighted zero-chain convention of the [elliptic sphere contact](elliptic-sphere-contact.md). For a homogeneous mode \(A_d\) of degree \(d\), the literal two-endpoint boundary is
\[
d_q(A_d\otimes\Phi\otimes v)
=\Phi\otimes A_dv-q^d(\Phi\circ A_d)\otimes v.
\tag{22}
\]
For a full regular current, sum (22) over every term in (2). All powers \(q^d\) are nonnegative. The right endpoint is the ordinary functional transpose, supplied geometrically by the complete opposite-mode frame.

For three disjoint sheets and a regular product coefficient, all mutual singular OPE faces vanish. The three-current differential therefore retains the three ordered endpoint rows
\[
(J_2|J_3;\,d_qJ_1m)
-(J_1|J_3;\,d_qJ_2m)
+(J_1|J_2;\,d_qJ_3m),
\tag{23}
\]
with both terms of (22) in each row. Formula (23) describes these six endpoint contributions, not a replacement by zero-mode matrices. If the original scalar coefficients have poles, the complete singular OPE and additional mode terms must be restored.

The ordinary physical return
\[
\rho_1(\Phi\otimes v)=\Phi(q^{H-3n}v)
\tag{24}
\]
kills each paired term in (22). Individual raising terms need not vanish: when \(v\) has degree \(r\) and \(\Phi\) is supported in degree \(r+d\), both endpoint values are the same nonzero expression
\(q^{r+d-3n}\Phi(A_dv)\). Their closed bare-loop traces vanish for the separate grading reason used in (12).

The single-cyclic contraction instead has
\[
\rho_\sigma(\Phi\otimes v)=\Phi(\sigma q^{H-3n}v).
\]
Its exact defect on the original seam is
\[
\boxed{
\rho_\sigma d_q(A_d;\Phi;v)
=q^d\Phi\bigl([\sigma,A_d]q^{H-3n}v\bigr).
}
\tag{25}
\]
For a current on sheet \(i\), conjugation by \(\sigma\) moves its sheet label to \(i+1\). This is an actual endpoint/point-order contact. A genuinely \(\sigma\)-twisted seam cancels it by using
\[
d_{q,\sigma}(A_d;\Phi;v)
=\Phi\otimes A_dv
-q^d(\Phi\circ\sigma A_d\sigma^{-1})\otimes v.
\tag{26}
\]
Equations (22) and (26) belong to different gluing presentations. Their comparison must retain (25), as well as the point-permutation bar already present in the global source.

## The original vacuum return and cylinder contact

The literal creator cube has endpoints
\[
c_n^{\otimes3},
\qquad
D^3q^{3n}c_0^{\otimes3}.
\tag{27}
\]
The ordinary return sends both to \(D^3\). The single-cyclic contraction sends them to \(D\) and \(D^3\), respectively. Thus the cyclic return is not the same chain map used for the unpermuted creator cube; its endpoint mismatch is \(D-D^3\), with the original coefficient \(D^3\) retained.

For the primal stress row, change the current to its cylinder version
\[
J_{\mathrm{cyl}}(\omega)=T+L_0-n.
\tag{28}
\]
On the fixed critical tensor its closed product has return zero. On the second endpoint of (27) its return, after \(q^{-3n}\), is
\[
-\frac{n^3D^3}{4}.
\tag{29}
\]
For the ordinary return this moves the entire value \(n^3D^3/4\) to the vacuum endpoint. For the cyclic return, the original critical value is \(n^3D/4\), while (29) still has \(D^3\). Their difference is the explicit contact
\[
\boxed{\frac{n^3(D^3-D)}4.}
\tag{30}
\]
It vanishes modulo three for primal \(\omega\), but is part of the integral comparison before reduction. Neither changing the vacuum coefficient in (27) to \(D\) nor silently using the unpermuted chain map for the cyclic contraction is allowed.

Equations (28)–(30) are statements about the fixed critical source and its specified vacuum return. On the full \(U_{3n}\) unpermuted source, the cylinder product also has the contributions with coefficients \((r-n)(s-n)(t-n)\) from every retained grade triple. Those terms are not replaced by their fixed-\(P_n^3\) value.

## Non-Virasoro input and general coefficient

For positive-weight seed states \(a_1,a_2,a_3\), equations (14) and (16) remain the exact answers. The cyclic return contains the actual product of three zero-mode matrices. It is not generally determined by the character or by three individual one-point traces.

The two cyclic orientations differ by a full OPE commutator:
\[
\boxed{
\mathscr R_\sigma^{\,P_n^3}
-\mathscr R_{\sigma^2}^{\,P_n^3}
=\frac14\operatorname{Tr}_{P_n}
\bigl(o(a_1)[o(a_3),o(a_2)]\bigr),
}
\tag{31}
\]
where
\[
[o(a),o(b)]
=\sum_{j\ge0}\binom{\operatorname{wt}a-1}{j}o(a_jb).
\tag{32}
\]
No singular product in (32) is replaced by its Virasoro projection.

For a repeated state \(a\), the two critical observations reduce to the same cubic trace residue:
\[
\frac14\operatorname{Tr}_{P_n}(o(a)^3)
\equiv\frac14\bigl(\operatorname{Tr}_{P_n}o(a)\bigr)^3\pmod{3R}.
\tag{33}
\]
This follows by grouping the three matrix indices into cyclic orbits. It is only a reduction of the actual return already computed. For \(a\in S_2\) with \(B(\omega,a)=0\), the accepted complete trace identity makes its one-point critical trace zero, so the repeated non-Virasoro weight-two row has zero residue in (33). Mixed non-Virasoro rows retain (31)–(32).

Finally, a retained nonconstant coefficient can introduce negative degree shifts. If
\[
J_{F_i}(a_i)=\sum_d A_{i,d},
\]
the full cyclic return then contains every path
\[
\boxed{
\frac14\sum_{d_1+d_2+d_3=0}
q^{2d_1+d_2}
\sum_m q^{3m-3n}
\operatorname{Tr}_{P_m}(A_{3,d_3}A_{2,d_2}A_{1,d_1}),
}
\tag{34}
\]
with nonnegative actual cut grades \(m,m+d_1,m+d_1+d_2\). For coefficient rows independent of \(q\), the full \(U_{3n}\) condition is \(3m+2d_1+d_2=3n\), not simply \(m=n\). For an elliptic coefficient row of additional total \(q\)-degree \(\nu\), the physical constant-coefficient condition is instead \(3m+2d_1+d_2+\nu=3n\). On the fixed \(P_n^3\) source each \(d_i\) must be zero; its coefficient-row degree is still retained separately. Formula (34) is the required return expression for the polar pieces of the literal holomorphic row; their Ward derivative is (7).

The regular primal row therefore has a sharply identified ternary observation and a genuine regular-current Ward cancellation. Proving its vanishing still requires the source-compatible global relation, with (18), (22)–(30), and every polar return in (34) retained. No Lin–Pei proof is asserted.
