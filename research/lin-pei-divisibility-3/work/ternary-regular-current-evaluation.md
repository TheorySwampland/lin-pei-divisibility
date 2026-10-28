# The regular ternary term and a higher-circle congruence

Research date: 2026-10-28. The regular three-current term in the global Fay relation evaluates to \(nD/4\bmod3R\) with the original critical coevaluations. Exact regular-current stress commutators vanish for every seed state, including non-Virasoro generators; polar coefficients retain their derivative current.

There is also a new OPE congruence modulo nine. For cubic invariant inputs, every level-two circle return whose energy shift is not divisible by three contributes \(9R\), while the remaining shifts retain the compressed coefficient. A collective divided \(X\)-kernel supplies an actual integral current comparison with explicit three-torsion pole contacts. Neither construction cancels the holomorphic clearing scalar or proves the marked residue zero.

The entry was reread in full. The full arithmetic seed, literal holomorphic state row and integral node evaluator are retained. These are author derivations without an independent-review claim.

## Regular row and endpoint

Let \(R\) be the arithmetic DVR above three, \(S\) the conformal seed, \(P_m=S_m\), \(d_m=\operatorname{rank}P_m\), \(D=d_n\), and \(U=S^{\otimes3}\). The [global chiral relation](global-chiral-cyclotomic-relation.md#ternary-tree-and-its-retained-regular-term) leaves the actual row \(\mathcal W/4\), with its original physical factor \(q^{-3n}\).

For homogeneous \(a\in S_h\), the regular current is

\[
J(a)=\sum_{j=0}^{h-1}\binom{h-1}{j}a_j,\qquad
J(\omega)=T+L_0.
\tag{1}
\]

The [complete regular-current calculation](ternary-regular-triple-source.md) proves

\[
[J(\omega),J(a)]=0,\qquad J(Ta)=-hJ(a).
\tag{2}
\]

These are identities on the full coefficient module, before taking a trace. They hold for every actual strong generator. For the polar current

\[
J_F(a)=\operatorname{Res}_{s=0}
F(1+s)(1+s)^{h-1}Y(a,s)\,ds,
\]

the retained identity is instead

\[
\boxed{
[T+L_0,J_F(a)]=-J_{DF}(a),\qquad D=x\partial_x.
}
\tag{3}
\]

Thus genuinely regular stress commutator rows cancel, while the holomorphic \(X\)-kernel row retains \(-J_{DX}(a)\). Equivalently,

\[
J_{DX}(a)=-J_X(Ta+ha).
\tag{4}
\]

The polar current in (4) is not zero. The creator \(u_{-1}\) is also outside the regular operator family (1), so (2) does not remove the critical-to-vacuum contact.

All energy shifts in (1) are nonnegative. After composing a closed return, only zero-shift terms remain. Consequently mixed inputs retain the actual moment

\[
\frac14\operatorname{Tr}_{P_n}
\bigl(o(a_3)o(a_2)o(a_1)\bigr).
\tag{5}
\]

No commutativity of these non-Virasoro zero modes is presumed. For three primal stress inputs, the exact values are

\[
\begin{array}{c|c}
\text{return}&\mathcal W/4\\ \hline
\text{ordinary, on }P_n^{\otimes3}&n^3D^3/4\\
\text{single cyclic, on }P_n^{\otimes3}&n^3D/4\\
\text{ordinary, on }U_{3n}
&\displaystyle\frac14\sum_{r+s+t=3n}rst\,d_rd_sd_t\\
\text{single cyclic, on }U_{3n}&n^3D/4.
\end{array}
\tag{6}
\]

The third row is \(n^3D^3/4\) plus \(3/4\) times the sum over nonconstant cyclic grade orbits. Hence all four evaluated rows have residue

\[
\boxed{\frac{nD}{4}\pmod{3R}.}
\tag{7}
\]

These are the specified mode-return evaluations; their extension to a cocycle on the complete marked comparison is not supplied here.

The original creator cube retains \(D^3q^{3n}c_0^{\otimes3}\). A cyclic contraction of its critical coevaluation gives \(D\), while that literal vacuum coefficient remains \(D^3\). The resulting \(D^3-D\) contact is retained in the child note and the actual cyclic seam comparison. Replacing the vacuum coefficient without changing the source would not be a chain map.

The primal normalization is essential. Three copies of \(e=\omega/12\) would give \(n^3D/(4\cdot12^3)\) in the cyclic row. Its three-adic integrality is stronger than \(3\mid nD\), so it is not the selected \(\mathcal W\).

## Literal holomorphic row

Keep the actual finite identity and its elliptic lift,

\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
W_\alpha(q)=\alpha\omega+\sum_{m\ge1}q^mw_m
=\sum_i\mathcal R_X(u_i,v_i;q),
\tag{8}
\]

with the original possibly nonunit \(\alpha\). Its critical matrices are the complete balanced paths

\[
A_{i,n}=\sum_{s=1}^n s
(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s}),
\qquad
\sum_iA_{i,n}=\alpha nI.
\tag{9}
\]

Thus the regular cyclic moment has the full non-Virasoro source expression

\[
\boxed{
\frac{\alpha^3n^3D}{4}
=\frac14\sum_{i,j,k}
\operatorname{Tr}_{P_n}(A_{k,n}A_{j,n}A_{i,n}).
}
\tag{10}
\]

Every path is composed before tracing. The elliptic \(w_m\), mixed-state and mixed-mode returns, and the Ward correction remain as specified in [the node calculation](ternary-node-frobenius.md#the-holomorphic-row-and-its-norm-contribution). Equation (10) supplies no cancellation of \(\alpha\).

For a weight-two input, the complete critical trace identity gives \(\operatorname{Tr}_{P_n}o(a)=B(\tau_n,a)\). Thus pure cubic diagonal residues orthogonal to the conformal column vanish modulo three. Mixed moments (5) and higher-weight witness fields are not set to zero.

## Finite differential image

The regular cyclic stress series is

\[
\frac14Q^{-n}\Theta^3P(Q),\qquad
Q=q^3,\quad \Theta=Q\partial_Q.
\tag{11}
\]

In the [finite differential carrier](cofinite-logarithmic-operator.md), this is the raw evaluation of \(\nabla_{\rm raw}^3\mathbf1/4\). Modulo three put \(\psi=\delta^3-\delta\). The selected two-sided relation is \(G(\delta)=\delta\psi=0\), so

\[
r=\psi[\mathbf1],\qquad \delta r=0.
\]

The Ore relation gives \(G(\delta)q-qG(\delta)=q\psi\), hence \(qr=0\). Thus

\[
\delta^3[\mathbf1]=\delta[\mathbf1]+r
\tag{12}
\]

differs by a cusp-supported source class with zero scalar evaluation. The polynomial \(G\) is an evaluation relation, not a Ward boundary. Equation (12) explains (7) without annihilating the original mark \(nD\bmod3R\).

## Collective divided kernel

On the same Tate curve define

\[
\boxed{
\Delta_3X(x,q)=\frac{X(x^3,q^3)-X(x,q)^3}{3}.
}
\tag{13}
\]

This is integral in the collective localization allowing the full \(x^3=1\) divisor and its Tate translates. To make the assertion constructive, write

\[
X(x,q)=\sum_{m\ge0}q^mX_m(x),\qquad
X_0=\frac{x}{(x-1)^2},\quad
X_m=\sum_{r\mid m}r(x^r+x^{-r}-2)\ (m>0).
\]

At each \(q\)-degree, group the nonconstant triples in \(X^3\) into cyclic orbits. The coefficient is the negative of their integral orbit sum, plus, when \(3\mid m\),

\[
\frac{X_{m/3}(x^3)-X_{m/3}(x)^3}{3}.
\tag{14}
\]

For \(m/3>0\), (14) is an integral Laurent polynomial: its diagonal coefficients are the integer Fermat quotients \((c-c^3)/3\), and its mixed terms are integral orbit sums. The remaining nodal coefficient is explicitly

\[
\boxed{
\Delta_3X(x,0)=
-\frac{x^4(2x^2-x+2)}
{(x-1)^6(x^2+x+1)^2}.
}
\tag{15}
\]

Thus (13) is an actual integral collective current coefficient. It does not have integral coefficients in each separated torsion-point disc.

Put \(S_3(q)=\sum_{r\ge1}r^3q^r/(1-q^r)\). At the identity \(t=x-1\), its complete principal part is

\[
\boxed{
\Delta_3X(x,q)\,d\log x=
\left(
-\frac1{3t^6}-\frac2{3t^5}-\frac1{3t^4}
+\frac{1/27-S_3(q)}{t^2}+O(1)
\right)dt.
}
\tag{16}
\]

At either other cubic root \(\zeta\), with \(s=x/\zeta-1\), it is

\[
\boxed{
\Delta_3X(x,q)\,d\log x
=\left(\frac1{27s^2}+O(1)\right)ds.
}
\tag{17}
\]

There is no simple-residue term at any of the three sections. For (16), use

\[
X(1+t,q)=t^{-2}+t^{-1}+S_3(q)t^2-S_3(q)t^3+O(t^4).
\]

The additional principal term of \(X^3d\log x\) is exactly \(3S_3(q)t^{-2}dt\). The covering \(X\)-term has only its unchanged double-pole principal part.

For a regular state-valued test \(G(t)=\sum G_jt^j\), the identity-disc residue is therefore exactly

\[
-\frac{G_5+2G_4+G_3}{3}
+\left(\frac1{27}-S_3(q)\right)G_1,
\tag{18}
\]

while each other disc contributes \(G_1/27\). For singular OPE inputs, use the full coefficient extraction

\[
\sum_{j}
[s^j]\!\left(
\Delta_3X(\zeta(1+s),q)(1+s)^{h-1}
\right)a_jv
\tag{19}
\]

in the original local state frame, including its unit scale \(\zeta^h\) when expressed in the unscaled global label. Fixed states make this sum finite. No separate cap is identified with the others or evaluated as an integral section after the torsion points collide.

Equations (13)–(19) retain the exact additional \(\mu_3\) residues of the cover/cube comparison. The pole bound is six, independently of the jet order. Collective integrality is not a permission to divide their individual vacuum or physical-dual contacts by twenty-seven.

## Complete higher-circle trace congruence

At the node the cubed \(X\)-kernel is the actual level-two circle

\[
u\circ_2v=
\operatorname{Res}_z
\frac{(1+z)^{\operatorname{wt}u+2}}{z^6}Y(u,z)v.
\tag{20}
\]

Its exact balanced-mode identity is

\[
\boxed{
o(u\circ_2v)=
\sum_{s\ge3}\binom{s+2}{5}
(U_sV_{-s}-V_sU_{-s}).
}
\tag{21}
\]

Indeed the first ordering in the iterate identity has generating coefficient

\[
\sum_i\binom{h+2}{i}x^{h+5-i}(1-x)^{i-6}
=\frac{x^3}{(1-x)^6}.
\]

The second ordering has the negative of the same coefficient. All sums are finite on a retained grade, and no integer has been inverted.

Take \(u=a^{\otimes3}\), \(v=b^{\otimes3}\) in \(U=S^{\otimes3}\), for arbitrary homogeneous seed states \(a,b\). Every mode in (21) commutes with the cyclic sheet action. If \(3\nmid s\), the lower grade \(U_{3n-s}\) has only length-three basis orbits. The trace of every integral equivariant endomorphism on it belongs to \(3R\). Rectangular cyclicity transports the complete balanced return there.

Also

\[
\binom{s+2}{5}\in3\mathbb Z\quad(3\nmid s),
\tag{22}
\]

by the binomial coefficient congruence modulo three. Therefore every such complete term of (21) belongs to \(9R\).

For the remaining shifts there is the stronger exact identity

\[
\binom{3t+2}{5}-t
=\frac{9t(t^2-1)(9t^2+4)}{40}
\in27\mathbb Z.
\tag{23}
\]

The denominator is prime to three and \(t(t^2-1)\) is divisible by three. Consequently

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{U_{3n}}o(u\circ_2v)
\equiv
\sum_{t=1}^n t\,
\operatorname{Tr}_{U_{3(n-t)}}\!
(V_{-3t}U_{3t}-U_{-3t}V_{3t})
\pmod{9R}.
\end{aligned}}
\tag{24}
\]

This is a complete OPE trace congruence for arbitrary cube inputs, including non-Virasoro generators. The retained \(3t\)-return sector is not declared zero.

Finally, applying the actual Cartier comparison to (8) yields an exact finite state row

\[
\sum_i
(u_i^{\otimes3})\circ_2(v_i^{\otimes3})
=\alpha^3\omega^{\otimes3}+N\Xi_\alpha.
\tag{25}
\]

The integral primitive \(\Xi_\alpha\) retains every nonconstant mode orbit, the diagonal coefficient differences divisible by three, and the mixed terms of the original state equality. Its trace contributes three times its full value. Equation (24) does not make this divided norm trace zero modulo three and does not cancel \(\alpha^3\).

## Remaining constraint

The regular Fay term is now evaluated, and its genuinely regular stress commutators cancel for all seed fields. The additional congruence (24) removes the non-Cartier energy-shift sector modulo nine. The remaining source still contains the \(DX\) endpoint, the original non-Virasoro witness and norm primitive, the collective three-torsion residues (16)–(19), and the physical node/point-permutation contact.

No additional relation annihilating \(nD\bmod3R\) has been established. A successful continuation must evaluate these retained rows in the same full holomorphic source, without cancelling the nonunit clearing scalar, replacing the physical dual, or promoting an evaluation polynomial to a Ward boundary.
