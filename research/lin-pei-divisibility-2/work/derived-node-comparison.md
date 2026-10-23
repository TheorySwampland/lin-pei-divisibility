# Derived node comparison

Status: the finite node-jet resolution now maps through degree one to an actual regular-current complex with typed input \(A\) and output \(U\). Its degree-two obstruction consists of explicit Taylor-tail current cycles. Regular Virasoro chains annihilate the cycle indexed by \(s\) by \(2(h-s-1)\), giving actual primitives for every nonresonant index at three. The remaining resonant cycles, and the scalar Ward correction needed to retain the selected linking, are not shown to vanish. Written 2026-10-23.

## Scope and target complex

The [entry](../ENTRY.md) was reread in full. The [two-smoothing coefficient calculation](node-jet-algebra.md) and [actual two-node relation](bubble-current-descent.md) are accepted. Use the actual integral vertex algebra \(A\), its invariant dual module \(U=A^\#\), the coefficient DVR \(R\), and

\[
B=R[[a,b]],\qquad x=1+v,
\qquad \mathscr O_{\rm reg}=B[ax,b/x]\subset B[x,x^{-1}].
\tag{1}
\]

Completed regular coefficients can be added coefficientwise; the finite Laurent polynomials below already contain every displayed chain.

For a homogeneous label \(\alpha\in A_h\), put

\[
P_\alpha(f)=\sum_jf_j\alpha_j
\quad\text{if }f(x)=\sum_jf_jx^j.
\tag{2}
\]

Each current is the actual pair of mode operators on \(A\) and \(U\). Let \(\mathfrak g_{\rm reg}\) be their \(B\)-Lie algebra when

\[
f\in x^{h-1}\mathscr O_{\rm reg}.
\tag{3}
\]

It is closed under the actual mode commutator. Indeed, for weights \(h,k\), the \(j\)-th product label has weight \(h+k-j-1\), while the coefficient \(g\,\partial^{(j)}f\) has the corresponding factor \(x^{h+k-j-2}\). Its remaining scalar is an integral combination of products and Euler derivatives of elements of \(\mathscr O_{\rm reg}\). That scalar ring is closed under both. This is an operator Lie algebra, not an unsaturated abstract current quotient.

The coefficient module consists of the actual right fields

\[
\mathscr R_w(z)b=e^{zT}Y_U(b,-z)w,
\qquad w\in U,\quad b\in A,
\tag{4}
\]

viewed at \(z=1\) in the product of output grades. Paired operators act by

\[
X\cdot F=X^UF-FX^A.
\tag{5}
\]

The span of (4) is stable: the actual Jacobi identity expresses (5) as another right field. It is enough to use this span, or its explicitly required finite output range, rather than every linear map \(A\to\widehat U\).

Write \(\mathscr C_\bullet\) for the resulting regular-current Chevalley complex. Its first maps are

\[
d_1[X;F]=X\cdot F,
\]
\[
d_2[X,Y;F]=[X;Y\cdot F]-[Y;X\cdot F]-[[X,Y];F].
\tag{6}
\]

All identities below therefore preserve the actual two node actions. The same construction can be reduced modulo the coordinate-stable submodule \(C_\nu\subseteq U\); it then has output \(Q_\nu=U/C_\nu\). No midpoint premise is needed for this reduction.

## The actual insertion map on finite jets

Fix \(\alpha\in A_h\), \(w\in U_n\), and \(D=n+h-1\). For a scalar Laurent polynomial \(f\), define

\[
\mathcal W_{\alpha,w}(f)
=\mathscr R_{\sum_{j=0}^D [v^j]\bigl(x^{h-1}f(x)\bigr)\alpha_jw}(1).
\tag{7}
\]

The Hasse coefficient in (7) is integral. The upper bound is exact because \(\alpha_jw\) has negative weight for \(j>D\). The module Jacobi identity gives

\[
d_1[P_\alpha(x^{h-1}f);\mathscr R_w(1)]
=\mathcal W_{\alpha,w}(f).
\tag{8}
\]

Thus the origin insertion depends only on the jet modulo \(v^{D+1}\), although its two node current chain remembers the full Laurent polynomial.

Use the free resolution from the node coefficient calculation,

\[
0\longrightarrow P_2\xrightarrow{\partial_2}
P_1\xrightarrow{\partial_1}P_0
\longrightarrow\mathcal Q_D\longrightarrow0,
\]
\[
P_0=B\langle v,\ldots,v^D\rangle,\qquad
P_1=B\langle e_j^+,e_j^-:1\le j\le D\rangle,
\qquad P_2=B\langle z_s:0\le s<D\rangle.
\tag{9}
\]

The constant jet has already been divided out. The first relations are

\[
\partial_1e_j^+=a^j(x^j-1),\qquad
\partial_1e_j^-=b^j(x^{-j}-1)
\quad\bmod v^{D+1}.
\tag{10}
\]

Define actual maps

\[
\Phi_0(v^\ell)=\mathcal W_{\alpha,w}(v^\ell),
\tag{11}
\]
\[
\begin{aligned}
\Phi_1(e_j^+)&=
[P_\alpha(a^jx^{h-1}(x^j-1));\mathscr R_w(1)],\\
\Phi_1(e_j^-)&=
[P_\alpha(b^jx^{h-1}(x^{-j}-1));\mathscr R_w(1)].
\end{aligned}
\tag{12}
\]

Both currents are regular by (3). Formula (8), including the vanishing of the omitted Taylor tail, proves the strict identity

\[
\boxed{d_1\Phi_1=\Phi_0\partial_1.}
\tag{13}
\]

This is an actual field-level chain map from the two-term presentation \([P_1\to P_0]\) into \(\mathscr C_\bullet\). In particular it induces

\[
\mathcal Q_D\longrightarrow H_0(\mathscr C_\bullet).
\tag{14}
\]

It does not yet give a map from the full resolution (9): the missing degree-two map is calculated next.

## The next differential is an explicit current cycle

Put

\[
r=D-s,\qquad S=s+1,\qquad
c_s=a^rb^S,
\]
\[
F_s=c_sx^{-s-1}(x-1)^{D+1}.
\tag{15}
\]

The \(s\)-th coefficient syzygy expands \(F_s\) in the relations (10). Explicitly the coefficient of \(x^{k-s-1}\) is

\[
(-1)^{D+1-k}\binom{D+1}{k}c_s,
\qquad 0\le k\le D+1.
\]

For a positive exponent \(j\), divide its coefficient by \(a^j\) and use \(e_j^+\); for a negative exponent \(-j\), divide by \(b^j\) and use \(e_j^-\). These divisions are integral because \(r,S\) bound the Laurent window. The constant terms cancel on evaluating at \(x=1\).

Applying (12) gives

\[
\boxed{
\Phi_1\partial_2(z_s)=\tau_s,
\qquad
\tau_s=
[P_\alpha(c_sx^{h-s-2}(x-1)^{D+1});\mathscr R_w(1)].
}
\tag{16}
\]

These are actual regular currents, because dividing by the weight frame \(x^{h-1}\) leaves exactly \(F_s\), whose Laurent exponents lie in \([-S,r]\). They satisfy

\[
d_1\tau_s=0
\tag{17}
\]

by (7). The zero action does not make the current chain a boundary.

Equation (16) identifies the next differential in a computable form. Let \(\bar\tau:P_2\to H_1(\mathscr C_\bullet)\) take \(z_s\) to \([\tau_s]\). A change of \(\Phi_1\) by a cycle-valued map changes \(\bar\tau\) by a map of the form \(Z\partial_2\). Thus the obstruction to extending (13), allowing these chain-lift changes, is

\[
\boxed{
\mathfrak o_{\alpha,w}
=[\bar\tau]\in
\operatorname{Ext}_B^2
(\mathcal Q_D,H_1(\mathscr C_\bullet)).
}
\tag{18}
\]

Here the Ext group is computed by (9). This criterion is exact for the specified target complex. If (18) vanishes, subtract a cycle-valued map from \(\Phi_1\) so every resulting \(\tau_s\) is a boundary, then choose degree-two primitives on the free basis of \(P_2\). This constructs \(\Phi_2\) with \(d_2\Phi_2=\Phi_1\partial_2\). Conversely any such extension makes the class (18) zero. Since the source resolution has length two, there is no further source differential to check. The assertion is not an identification of this target with complete derived chiral sewing.

## A regular homotopy removes nonresonant indices

The [Taylor-tail calculation](taylor-tail-current.md) supplies actual degree-two chains for (16), including its weight frame. Let

\[
t=h-s-1,\qquad y=x-1,\qquad
H=L_0-L_{-1},\qquad
X_s=P_\alpha(a^rb^s x^t y^D).
\tag{19}
\]

The unscaled \(H\) need not be regular, but \(bH\) is regular. The second current is regular as well: its scalar coefficient after division by \(x^{h-1}\) is \(a^rb^s x^{-s}y^D\), with Laurent window \([-s,r]\).

The actual Euler identity and (6) give

\[
\mathfrak B_s=[bH,X_s;\mathscr R_w(1)],\qquad
d_2\mathfrak B_s=E_s+t\tau_s,
\]
\[
E_s=[c_sH;\mathscr R_{\alpha_Dw}(1)].
\tag{20}
\]

The state \(\alpha_Dw\) is a scalar multiple of the vacuum. If \(\alpha_Dw=\lambda\mathbf1\), then its right field is \(\lambda\iota_{A,U}\), an invariant coefficient for the paired mode action. With \(T=L_{-1}\), \(J=L_1\), the explicit regular chain

\[
\mathfrak V_s=\lambda\left(
[bT,a^rb^sJ;\iota_{A,U}]
+2[L_0,c_sT;\iota_{A,U}]
\right)
\tag{21}
\]

satisfies \(d_2\mathfrak V_s=2E_s\). Only the center-free brackets \([T,J]=-2L_0\) and \([L_0,T]=T\) occur. Every scalar coefficient meets the regular-node window because \(r,S\ge1\).

Consequently

\[
\boxed{
d_2(2\mathfrak B_s-\mathfrak V_s)
=2(h-s-1)\tau_s.
}
\tag{22}
\]

At residue characteristic three, the indices \(s\not\equiv h-1\pmod3\) therefore have actual integral primitives. They can be filled in \(\Phi_2\) by dividing (22) by the unit \(2(h-s-1)\). Only the resonant indices enter the remaining obstruction (18). At two, an odd \(h-s-1\) gives order dividing two for the corresponding class; it does not yet provide a primitive. For a general nonzero index, (22) gives its explicit prime-power upper bound. No equality of orders is asserted.

The index \(s=h-1\) is always present, since \(n,h>0\). It has

\[
t=0,\qquad c_s=a^n b^h,
\qquad
\tau_{h-1}
=[P_\alpha(a^n b^h x^{-1}(x-1)^{n+h});\mathscr R_w(1)].
\tag{23}
\]

Equation (20) fills its vacuum correction \(E_s\), but does not fill (23). Thus the free Laurent-residue index survives this particular homotopy even before reduction modulo a prime. The other resonant indices are not declared nonzero; non-Virasoro or higher-current relations can still act on them.

## The Čech comparison and selected normalization

Let

\[
\check K^\bullet(B):
B\longrightarrow B[a^{-1}]\oplus B[b^{-1}]
\longrightarrow B[(ab)^{-1}]
\tag{24}
\]

be the ordered local-cohomology Čech complex. Localizations are flat, so tensoring the actual map (13) with (24) gives a strict map of bicomplexes

\[
\check K^\bullet(B)\otimes_B[P_1\to P_0]
\longrightarrow
\check K^\bullet(B)\otimes_B\mathscr C_\bullet.
\tag{25}
\]

The vertical differential is the actual two-node Ward differential, including both typed endpoints. The horizontal differential is restriction between the smoothing charts. Equation (13) verifies their compatibility on every generator. Extending (25) to the full coefficient resolution has exactly the tail obstruction (18); the nonresonant part is now filled by (22).

The highest-jet generator has

\[
\Phi_0(v^D)=\mathscr R_{\alpha_Dw}(1),
\tag{26}
\]

because \(x^{h-1}v^D\equiv v^D\pmod{v^{D+1}}\). For canonical dual bases \(p_i\in A_n\), \(w_i\in U_n\), apply the construction to \(\alpha=L_1^{(k)}p_i\), with the sign \((-1)^n\), and sum. The accepted annihilator identity yields

\[
\boxed{\sum_{i,k}(-1)^n\Phi_0(v^{n+(n-k)-1})
=d_n\iota_{A,U}.}
\tag{27}
\]

After reduction to \(Q_\nu\), evaluation on the input vacuum followed by output-weight-zero projection sends (27) to \(d_n\varepsilon\). The normalized coefficient dual from the preceding batch has ordered double-residue representative \(\varphi_D/(ab)\), with \(\varphi_D(v^D)=1\). Thus (26)–(27) connect its coefficient-one normalization to actual right-field insertions; the selected value is

\[
d_n\varepsilon\longmapsto\nu d_n\bmod R.
\tag{28}
\]

This evaluation is a degree-zero functional on the actual insertion carrier, not an asserted Ward cocycle. Its nonzero Ward coboundary is precisely why (27), or a construction of \(\Phi_2\), would not by itself prove the arithmetic vanishing. The [original-row invariant construction](original-row-invariant.md) supplies the relevant vacuum-functional connecting problem without imposing a midpoint condition.

One may retain the selected scalar as a genuine relative chain target: put the kernel of the input-vacuum/output-vacuum evaluation only in degree zero and quotient \(\mathscr C_\bullet\) by that subcomplex. Then its first differential is the evaluated actual Ward action, and \(d_1d_2=0\) still holds. The maps and homotopies above descend to this relative target; they do not turn its degree-zero evaluation into a cocycle automatically.

## Opposite Euler and the surviving residue

The opposite centered operator \(H_+=L_1-L_0\) gives a further regular comparison. Its action on the right field is

\[
H_+\cdot\mathscr R_w(1)
=n\mathscr R_w(1)+\mathscr R_{L_1w}(1).
\tag{29}
\]

The [full regular calculation](taylor-tail-current.md#opposite-euler-transport-of-the-residue) retains this nonprimary term and the accompanying \(L_1\alpha\) term. At three, after filling its explicit vacuum current, the exact residue cycles

\[
\rho_{m,h}(\alpha,w)
=[P_\alpha(a^mb^hx^{-1}v^{m+h});\mathscr R_w(1)]
\tag{30}
\]

satisfy, for \(m\ge2\),

\[
(m-h)\rho_{m,h}(\alpha,w)
\equiv a\rho_{m-1,h}(\alpha,L_1w)
+b\rho_{m,h-1}(L_1\alpha,w)
\quad\bmod\operatorname{im}d_2.
\tag{31}
\]

The actual current formula also covers the endpoints where a lower-state symbol is outside its chosen resolution; the displayed shorthand uses only indices in range. Every lower-state term preserves the original resonance \(h-s-1\). Opposite Euler therefore transports the unfilled class rather than moving it to a nonresonant index.

For canonical coevaluation, define

\[
\mathcal R_{n,k}
=\sum_i\rho_{n,n-k}(L_1^{(k)}p_i,w_i),
\qquad 0\le k<n.
\tag{32}
\]

The signed sum has finite generating current

\[
(-1)^n a^nb^nx^{-1}v^{2n}
\exp((bv)^{-1}L_1)p_i
\tag{33}
\]

for each dual pair. All apparent inverse powers clear, since \(L_1^np_i=0\). Formula (33) is an actual polynomial current with the supplied divided-coordinate labels. Its polynomial separation powers do not identify it with the previous polar periodized Ward chain.

The canonical duality identity and the divided commutator with \(T\) give, for \(n\ge3\),

\[
k\mathcal R_{n,k}
\equiv a(2n-k-1)\mathcal R_{n-1,k-1}
-ab(2n-k-2)\mathcal R_{n-1,k}
+b(k+1)\mathcal R_{n,k+1}.
\tag{34}
\]

The derivation in the supporting note uses the actual translation relation and fills its nonresonant remainder by (22). Multiplying (34) by \(b^k\) and summing makes both sides telescope identically. It produces no factor of \(n\) multiplying the selected class. At \(n=2\), the translation reduction reaches an extra endpoint with zero first smoothing exponent; its regular primitive is not supplied, so the reduced telescope is not asserted there.

The individual node endpoint of the canonical residue has a further explicit normalization. Write

\[
A_{n,\ell}=\operatorname{Tr}_{A_n}
\left(T^{(\ell)}L_1^{(\ell)}\right)\in R,
\qquad A_{n,0}=d_n.
\tag{35}
\]

For the \(k\)-th label, put
\(\lambda_{ik}=(L_1^{(k)}p_i)_{2n-k-1}w_i\in R\mathbf1\), identifying its scalar coefficient with \(\lambda_{ik}\). Invariance and the divided creation formula give

\[
\sum_i\lambda_{ik}
=(-1)^{n-k}\sum_{\ell\ge k}
\binom\ell k A_{n,\ell}.
\tag{36}
\]

Indeed, the adjoint of that annihilation mode on the vacuum is
\((-1)^{n-k}\sum_{\ell\ge k}\binom\ell k
T^{(\ell)}L_1^{(\ell)}p_i\). Pairing with the dual basis gives (36). The sum is finite, with \(\ell<n\).

For the current in (30), the input-vacuum evaluation of its right-node term is \(a^mb^h\alpha_{m+h-1}w\). To see this directly, its only negative mode on the input vacuum is the \(x^{-1}\) coefficient, giving \((-1)^{m+h}a^mb^h\alpha\); the weight-zero part of \(\mathscr R_w(1)\alpha\) has the same sign. The left-node term has the same value because the full current differential is zero.

Consequently each of the two node endpoints of \((-1)^n\sum_k\mathcal R_{n,k}\), after input-vacuum and output-vacuum evaluation, is

\[
\boxed{
a^n\Lambda_n(b),\qquad
\Lambda_n(b)=
\sum_{\ell=0}^{n-1}
b^{n-\ell}(b-1)^\ell A_{n,\ell}.
}
\tag{37}
\]

This follows by summing \(\sum_{k\le\ell}(-1)^k\binom\ell k b^{n-k}\). In particular the finite polynomial identity \(\Lambda_n(1)=d_n\) recovers the earlier coefficient-one normalization. This is a specialization of a finite polynomial, not an asserted specialization of arbitrary \(b\)-adic series or a geometric base change. After output reduction to \(Q_\nu\), the linking of either endpoint is the explicit polynomial \(\nu a^n\Lambda_n(b)\bmod R[[a,b]]\).

Thus the resonant cycle has an actual nonvacuum operator carrier and explicitly normalized equal node endpoints. Their difference is zero in the Ward differential. These formulas do not identify its homology class with the original-row invariant cocycle; that would require a further chain comparison.

## Remaining resonant comparison

The new comparison uses actual regular-node currents, not only a coefficient resolution. Its next obstruction is the explicit finite family (16), and (22) removes all indices away from the residue class \(s\equiv h-1\pmod3\) at three. At two it retains a specific possible vacuum-current contribution.

A divided Euler operation alone cannot be assumed to fill the remaining cycles. The centered dilation used in (19) does not preserve the two nodes before multiplication by the smoothing parameter, and the residue index (23) has Euler eigenvalue zero. The opposite Euler calculation now retains the nonprimary terms and preserves resonance; its canonical sum supplies the identity (34), not a vanishing. An integral divided-coordinate homotopy must therefore retain its boundary correction or use further field operations. The next concrete task is to calculate those resonant cycles, together with the vacuum-functional correction in (28), in the actual derived sewing target. No holomorphic cancellation of either is established here.
