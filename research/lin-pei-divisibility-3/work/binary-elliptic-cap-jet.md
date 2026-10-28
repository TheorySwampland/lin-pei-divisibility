# The binary elliptic cap through node weight four

Thirteenth-batch construction, 2026-10-28. The original physical separating contraction for the binary elliptic boundary is integral through node weight four in the specified good marked coordinates. Its only nonzero positive node-weight coefficient in that range is the weight-three row. The left one-point covector has a literal half of \(T\omega\) as its physical representative, but the complete right stress-translation contact cancels that half in the contraction. The original Gram matrix is retained throughout.

The [entry](../ENTRY.md) was reread in full. The actual primal genus-one evaluator, its one-point modularity, and the original invariant pairing are accepted inputs. The calculation below is a new derivation, not an audit. It does not identify a node-weight-four coefficient with the separate second Hasse derivative in the elliptic family, or assume a scalar genus-two sewing evaluator.

## Original elliptic frame

Work over the retained characteristic-zero DVR \(R\) above two, with fraction field \(K\), and central charge \(c=24n\). Retain the original seed \(S\), invariant form \(B\), and physical dual \(S^\#\), normalized by

\[
B(\mathbf1,\mathbf1)=1,\qquad B(\omega,\omega)=12n.
\tag{1}
\]

Use the actual family

\[
E_b:\quad y^2+bxy+y=x^3,\qquad
q=-x/y,\qquad
\eta=\frac{dx}{2y+bx+1}.
\tag{2}
\]

The left component is \(E_0\). The parameter \(q\) is the original marked local coordinate, not a Fourier variable or a smoothing parameter. Let \(\sigma_b\) be the actual one-point map in this state frame and the Hodge frame \(\eta\), and put

\[
f_b=\sigma_b(\mathbf1)=f(E_b,\eta),\qquad
f=\Delta^nZ_V,
\qquad f_L=f_0=(-27)^n a,\quad a=P_V(0).
\tag{3}
\]

The actual Weierstrass invariants are

\[
b_2=b^2,\qquad
c_4=b^4-24b,\qquad
c_6=-b^6+36b^3-216,\qquad
\Delta=b^3-27.
\tag{4}
\]

The discriminant is a unit on \(R[[b]]\). No perfectness of any original Gram matrix is assumed.

## Exact differential in the marked parameter

Put \(w=-1/y\), so \(x=q/w\). The curve equation becomes

\[
\boxed{w(1-bq-w)=q^3.}
\tag{5}
\]

There is a unique solution with \(w\in q^3R[[q]]\). Differentiating (5) and substituting in \(dx/(2y+bx+1)\) gives the exact identity

\[
\boxed{\eta=\frac{dq}{1-bq-2w}.}
\tag{6}
\]

Consequently, writing \(\eta=e_b(q)dq\),

\[
e_b(q)=1+bq+b^2q^2+(b^3+2)q^3+O(q^4).
\tag{7}
\]

At the left component this specializes to

\[
w=\frac{1-\sqrt{1-4q^3}}2,\qquad
e_0(q)=(1-4q^3)^{-1/2}
=1+2q^3+6q^6+O(q^9).
\tag{8}
\]

For calculation over \(K\), the normalized formal Abel coordinate is therefore

\[
x_{\rm Ab}(q)=\int\eta=q+\frac12q^4+O(q^7).
\tag{9}
\]

The coefficient \(1/2\) is retained. This formal Abel coordinate is not declared integral over the dyadic base or substituted for the original good coordinate in the source.

## Complete left covector

For each node weight \(h\), let \(\Theta_h\in V_h\otimes K\) be the physical representing vector of the actual left functional:

\[
B(\Theta_h,v)=\sigma_0(v),\qquad v\in V_h.
\tag{10}
\]

After a harmless field extension containing a primitive cube root \(\zeta\), the actual automorphism \((x,y)\mapsto(\zeta x,y)\) of \(E_0\) sends \(q\mapsto\zeta q\) and \(\eta\mapsto\zeta\eta\). Its Hodge character is \(\zeta^{12n}=1\). Since its marked-coordinate action is exactly linear, it kills the entire homogeneous covector when \(3\nmid h\). This applies to descendants as well as primaries. Thus

\[
\boxed{\Theta_1=\Theta_2=\Theta_4=0.}
\tag{11}
\]

In particular, no primary projection, integral decomposition, or Gram denominator estimate is needed for these zero rows.

For weight three, use (9) only to compute the same original good-coordinate functional. In the Abel coordinate the elliptic involution is linear, \(x_{\rm Ab}\mapsto-x_{\rm Ab}\). Its Hodge character is again trivial, so the whole odd weight-three covector in that frame vanishes. Through weight three, the actual coordinate action from (9) is

\[
U(x_{\rm Ab}(q))=1+\frac12L_3.
\tag{12}
\]

It follows that, for every original grade-three state,

\[
\sigma_0(v)=\frac{f_L}{2}(L_3v)_{\rm vac}
=\frac{f_L}{2}B(T\omega,v).
\tag{13}
\]

Here \(T\omega=L_{-3}\mathbf1\), and the adjoint is the original \(L_3^\dagger=L_{-3}\). Thus the complete result is

\[
\boxed{
\Theta_0=f_L\mathbf1,\qquad
\Theta_1=\Theta_2=\Theta_4=0,
\qquad \Theta_3=\frac{f_L}{2}T\omega.
}
\tag{14}
\]

The half in (14) is a physical-dual coefficient, not a new primal state. The original norm is

\[
\boxed{B(T\omega,T\omega)=B(\omega,L_1T\omega)=48n.}
\tag{15}
\]

Equation (13) gives \(\sigma_0(T\omega)=24nf_L\), so the ratio to (15) is precisely \(f_L/2\). The formula retains the norm \(12n\) from (1) and its factor four under translation.

## Complete right stress-translation contact

The exact right formula follows from the full state-coordinate transformation, not from discarding a translation descendant. In the Abel coordinate write \(A_b\) for the position-independent stress value. The full stress field in the original \(q\) coordinate is

\[
\sigma_b(\omega;q)
=e_b(q)^2A_b+\frac c{12}S(x_{\rm Ab},q)f_b,
\tag{16}
\]

where
\(S(x_{\rm Ab},q)=e_b''/e_b-\tfrac32(e_b'/e_b)^2\).
From (7),

\[
e_b(0)=1,\quad e_b'(0)=b,\quad
e_b''(0)=2b^2,\quad e_b'''(0)=6(b^3+2),
\]

and hence

\[
S(0)=\frac{b^2}{2},\qquad
S'(0)=e_b'''(0)-4e_b'(0)e_b''(0)+3e_b'(0)^3
=b^3+12.
\tag{17}
\]

The actual translation identity \(Y(T\omega,q)=\partial_qY(\omega,q)\) differentiates the entire expression (16), including both state-frame and central terms. Therefore

\[
\sigma_b(\omega)=A_b+nb^2f_b,
\]

\[
\sigma_b(T\omega)=2bA_b+2n(b^3+12)f_b.
\]

Eliminating \(A_b\) proves the exact original-frame relation

\[
\boxed{\sigma_b(T\omega)=2b\,\sigma_b(\omega)+24n f_b.}
\tag{18}
\]

Equivalently, \(A_b=\mathscr Df(E_b)\) and
\(\sigma_b(\omega)=nb^2f_b+\mathscr Df(E_b)\). The derivative in (18) is the marked-position translation; it is not the parameter derivative \(\partial_b\). The term \(24nf_b\) survives at \(b=0\), and is indispensable for the original node cap.

There is an actual global-current version of this identity. The invariant translation field \(D=\eta^{-1}\) is defined over the original base by

\[
Dx=2y+bx+1,\qquad Dy=3x^2-by,
\qquad Dq=1-bq-2w.
\tag{18a}
\]

It preserves \(\eta\), so the translation introduces no Hodge scalar phase. Its marked Virasoro action is

\[
\mathsf J_D=\sum_m[q^{m+1}](1-bq-2w)L_m.
\tag{18b}
\]

The invariant differential supplies the translation projective connection. Its local central component is regular: \((c/12)S=2n e_b''/e_b-3n(e_b'/e_b)^2\) is integral even at two. Its pairing with the regular translation field has no marked residue. Thus (18b) is the full marked action of that global lift; no additional polar endpoint or central residue has been suppressed.

The higher positive modes vanish on \(\omega\), giving the literal outgoing-translation row

\[
\boxed{\mathsf J_D\omega=T\omega-2b\omega-24n\mathbf1.}
\tag{18c}
\]

Thus (18) retains the actual current relation behind its coordinate calculation. In the original bounded physical module \(L_e\), the input \(\omega/2=6e\), \(e=\omega/12\), is already available. The same integral operator gives

\[
\boxed{
\mathsf J_D\left(\frac\omega2\right)
=\frac{T\omega}{2}-b\omega-12n\mathbf1.
}
\tag{18d}
\]

This is the actual compensated half-translation row on the retained bounded-dual coefficient module. It does not adjoin \(\omega/2\) to the primal seed. The original global-current relation and the full vacuum endpoint explain why its one-point evaluation is zero.

## Original physical node coefficient

For the original basis and Gram matrix \(\Gamma_h\) of each seed grade, let

\[
\Omega_h=\sum_j v_j\otimes v^j,
\qquad v^j=\Gamma_h^{-1}v_j^\vee.
\]

Define the raw physical separating coefficient by

\[
C_h^{\rm node}(b)=(\sigma_0\otimes\sigma_b)(\Omega_h).
\tag{19}
\]

The original coevaluation identity makes this \(\sigma_b(\Theta_h)\). Applying (14) and (18) gives the full answer through node weight four:

\[
\boxed{
\begin{aligned}
C_0^{\rm node}&=f_Lf_b,\\
C_1^{\rm node}&=C_2^{\rm node}=C_4^{\rm node}=0,\\
C_3^{\rm node}
&=\frac{f_L}{2}\sigma_b(T\omega)
=f_L\bigl(b\,\sigma_b(\omega)+12n f_b\bigr).
\end{aligned}}
\tag{20}
\]

Both terms in the last line are actual integral primal one-point values. Thus \(C_3^{\rm node}\in R[[b]]\), despite the dual half in (14). This is an evaluated cancellation using the original physical Gram tensor. It does not imply that the other physical dual directions are primal or that \(\Gamma_3\) is perfect.

At the CM point itself,

\[
\boxed{C_3^{\rm node}(0)=12n f_L^2.}
\tag{21}
\]

The formal series labelled by plumbing of these two good coordinates therefore begins

\[
f_Lf_b+\epsilon^3 f_L\bigl(b\,\sigma_b(\omega)+12n f_b\bigr)
+O(\epsilon^5),
\tag{22}
\]

with the original opposite-node convention retained in its actual source. Formula (22) specifies the physical coefficients (19); it is not an identification with a scalar genus-two Hodge or Siegel expansion. The actual geometric plumbing and quaternionic lift belong to the geometry branch and are not reconstructed here.

## The separate family Hasse column

Use the accepted actual meromorphic Ward lift from [the dyadic family calculation](dyadic-separating-current-jet.md#the-integral-elliptic-chart-and-ward-lift):

\[
\nabla_b=\partial_b+N(b)+h(b),\qquad
K(b)=-\frac9\Delta,\qquad h(b)=\frac{12nb^2}{\Delta},
\]

\[
\nabla_b\mathbf1=K\omega+h\mathbf1,
\qquad
\partial_b f_b=K\sigma_b(\omega)+h f_b.
\tag{23}
\]

The scalar endpoint \(h\mathbf1\) is retained. The particular second family Hasse column is constructed in the original bounded module by

\[
\boxed{
\mathcal H_2(b)=\frac{\nabla_b^2\mathbf1}{2}
=K\nabla_b\left(\frac\omega2\right)
+(K'+hK)\frac\omega2
+\frac{h'+h^2}{2}\mathbf1\ \in L_e.
}
\tag{24}
\]

The last scalar is integral because \(h=12nb^2/\Delta\). This is a specified bounded vacuum column; it does not assert an ordinary second Hasse operation on every coefficient module.

The complete displacement column is

\[
\boxed{
\mathcal C_4^{\rm fam}(b)
=\Delta^2\mathcal H_2(b)+b^2\nabla_b\mathbf1.
}
\tag{25}
\]

Its original scalar value, after tensoring with the left vacuum, is

\[
\boxed{
(\sigma_0\otimes\sigma_b)
(\mathbf1\otimes\mathcal C_4^{\rm fam})
=f_L\left(\Delta^2D_b^{[2]}f_b+b^2\partial_b f_b\right),
\qquad D_b^{[2]}=\frac12\partial_b^2.
}
\tag{26}
\]

This is the second Hasse derivative in the elliptic base parameter, including the separate first-derivative displacement. It is not the node-weight-four contraction in (20). Its source is the left vacuum tensored with a family-dependent bounded-dual column of mixed state weights; the source of \(C_4^{\rm node}\) is the original grade-four coevaluation between two physical one-point functionals. Thus

\[
C_4^{\rm node}=0
\]

does not remove (25) or force (26) to vanish.

The raw weight-three cap also admits a useful first-family-derivative expression. Solving (23) for the same actual stress value gives

\[
\boxed{
C_3^{\rm node}
=f_L\left(-\frac{b\Delta}{9}\partial_b f_b
+\frac{4n}{3}(b^3+9)f_b\right).
}
\tag{27}
\]

Only the dyadic units three and nine were inverted. Equation (27) connects the already computed node row to the actual first family derivative; it does not turn it into the second Hasse column (24).

## Retained modulo-four precision

The distinction is visible at the original dyadic precision. The actual vacuum form is

\[
f_b=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i.
\]

Modulo four, (4) gives \(c_4=b^4\), \(c_6=-b^6\), and \(\Delta=1+b^3\). Hence

\[
f_b\equiv a(1+b^3)^n\pmod{(4,b^{12})},
\qquad f_L\equiv a\pmod4.
\tag{28}
\]

The exact geometric derivative of a nonterminal term in \(f\) is

\[
\mathscr D\bigl(c_4^{3k}\Delta^i\bigr)
=k c_6c_4^{3k-1}\Delta^i.
\]

Its lowest possible \(b\)-degree modulo four is fourteen. Therefore the original stress formula, and then (20), give

\[
\boxed{
C_3^{\rm node}
\equiv n a^2b^3+n^2a^2b^6
\pmod{(4,b^8)}.
}
\tag{29}
\]

This is an integral node coefficient. In particular, when \(n\equiv2\pmod4\), it is \(2a^2b^3\) on this finite base; no half-valued observation has been inferred from it.

For comparison, apply the actual Hasse operator to (28) before reducing its coefficients. Since
\(\binom32=3\), \(\binom62=15\), and \(\binom92=36\), equation (26) gives

\[
\boxed{
(\sigma_0\otimes\sigma_b)
(\mathbf1\otimes\mathcal C_4^{\rm fam})
\equiv a^2\left(
3n b+\left(n+3\binom n2\right)b^4+3n b^7
\right)
\pmod{(4,b^8)}.
}
\tag{30}
\]

For \(n\equiv2\pmod4\), its selected \(b^4\) coefficient reduces to
\(\binom n2a^2=(n/2)a^2\) modulo two, whereas the node-weight-four row is exactly zero. This is the original family observation; no division of the source by \(n\) or unproved pointwise sixth Hasse state is used.

Equations (29)–(30) are modulo-four calculations of the original characteristic-zero scalar source. They do not promote the characteristic-two quaternionic overlap to an action over \(R/4R\). That lift and its actual plumbing/frame comparison remain with the geometry branch.

## Source boundary

The half-state in (14) lies in the already retained bounded physical module:

\[
\frac{T\omega}{2}=T(6e)\in L_e\subset S^\#.
\]

Its particular right evaluation is integral by the actual current row (18d). This does not make the entire physical-dual module primal or remove its conductor. The bounded module still satisfies the original inclusion \(L_e\subset(1/12)S\), whose dyadic precision includes a factor four. The intrinsic coefficient quotient and any reduction kernel remain, even though this selected node row has no fractional residue.

Likewise, \(\mathcal C_4^{\rm fam}\) and any further actual division of it must retain the original \([S\to L_e]\) coefficient source and its higher Tor. Ordinary reduction modulo two before the physical evaluation can lose the order-four information relevant to the family column. Neither the exact zero \(\Theta_4\) nor the cancellation of the half in \(C_3^{\rm node}\) authorizes such a replacement.

The achieved result is the complete original-coordinate physical cap through node weight four, with a literal outgoing-translation explanation of its half cancellation and a precise distinction from the family Hasse source. Actual plumbing transport, the mixed-characteristic quaternionic action, the full Hodge/sewing normalization, and any scalar evaluator on the retained two-marked source remain separate required comparisons. No dyadic divisibility conclusion follows merely from the integrality of (20).
