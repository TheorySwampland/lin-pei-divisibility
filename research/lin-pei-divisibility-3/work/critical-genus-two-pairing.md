# The critical genus-two pairing and the logarithmic Ward trace

Eighth-batch research record. The actual logarithmic Ward operator now gives an integral finite-rank chain endomorphism of the full current source whose first compressed Ward trace is \(nD^2\). Its passage to the selected coefficient pairing produces an explicit two-dimensional Ward quotient and its exact adjoint contact. A finite differential refinement is compatible with that coefficient adjoint.

These constructions supply a new source presentation of the selected quadratic scalar

\[
\mathcal T_2=\frac{nD^2}{12}.
\]

They do not prove its integrality. The division by twelve is still the selected physical linking problem. The earlier genus-two Fourier counterexample is accepted and is not re-examined. The new deductions below are author derivations awaiting independent review.

## Retained two-torus source

Work over the arithmetic DVR \(R\), with fraction field \(K\), the actual full-coordinate seed \(S\), and \(P(q)=\sum_{m\ge0}d_mq^m\), where \(P(0)=1\) and \(D=d_n\). The [two-torus source](genus-two-separating-source.md) uses the original mixed coevaluation and the full current relative evaluator. Its selected physical trace state is

\[
\tau_n=\frac D{12}\omega,
\qquad
B(\tau_n,\tau_n)=\frac{nD^2}{12}.
\]

The actual coefficient Bockstein is

\[
0\longrightarrow Ru\longrightarrow
\frac{Ru\oplus Rz}{(12z-nD^2u)}
\longrightarrow R/12R\longrightarrow0.
\tag{1}
\]

Here \(u\) is the scalar coefficient-pushout basis. The original vacuum has selected value \(Du\); it is not identified with \(u\).

In the elliptic Gram complex the two trace marks remain in \(H^0\) and \(H^1\), respectively. Their cross-degree linking gives \(\mathcal T_2\bmod R\). The new Ward construction below retains these degree positions; it does not replace their linking by an odd cup-square.

## An actual finite-rank Ward trace

Fix \(N\ge n\), write \(A_N=R[q]/(q^{N+1})\), and let

\[
C_N=\mathsf C_N(S),\qquad
Z_N:C_N\longrightarrow A_N
\]

be the actual derived current complex and raw integral evaluator. The [logarithmic Ward construction](cofinite-selected-evaluation.md#an-integral-logarithmic-ward-operator) supplies a chain operator \(\nabla\), with

\[
Z_N\nabla=\Theta Z_N,\qquad
\Theta=q\partial_q,\qquad
\nabla\mathbf1=\omega.
\tag{2}
\]

The full current commutator and opposite-node terms are part of (2). It is not merely an identity after taking one trace.

Let \(v:R\to C_N\) be the actual vacuum column and put

\[
\epsilon_n=[q^n]Z_N:C_N\longrightarrow R.
\]

Choose the actual Ore resolution carrying the Ward lift and a degree-zero representative of its vacuum column. In chain formulas below, the conformal column is the specified lift \(\nabla v(1)\); its image in the insertion module is the original state \(\omega\). Thus no independent choice of a lift of \(\omega\) is silently equated with it.

These are \(R\)-linear chain maps. Their exact relations are

\[
\epsilon_n v=D,\qquad
\epsilon_n\nabla=n\epsilon_n.
\tag{3}
\]

Define the integral finite-rank chain endomorphism

\[
\boxed{\mathbb T=v\epsilon_n:C_N\longrightarrow C_N.}
\tag{4}
\]

Its trace below is the trace of the displayed factorization through the free rank-one module \(R\): \(\operatorname{tr}_{\rm fin}(ab)=\operatorname{tr}_R(ba)\). Thus no perfectness or finite rank of the entire current complex is assumed.

**Ward trace identity.** For every \(r\ge0\),

\[
\mathbb T^2=D\mathbb T,\qquad
\mathbb T\nabla^r\mathbb T=n^rD\,\mathbb T,\qquad
\boxed{\operatorname{tr}_{\rm fin}(\mathbb T\nabla^r\mathbb T)=n^rD^2.}
\tag{5}
\]

Indeed, the middle composite in its factorization is
\(\epsilon_n\nabla^rv=n^rD\). For \(r=1\), equation (5) represents \(12\mathcal T_2\) by an integral operation on the actual source, including its complete current channels.

The exact commutator is

\[
\boxed{
[\nabla,\mathbb T]
=(\omega-n\mathbf1)\epsilon_n=:\mathbb J,
\qquad
\mathbb J^2=0,\quad
\mathbb T\mathbb J=0,\quad
\mathbb J\mathbb T=D\mathbb J.
}
\tag{6}
\]

The square-zero statement uses
\(\epsilon_n(\omega-n\mathbf1)=nD-nD=0\). It does not make
\(\omega-n\mathbf1\) a Ward boundary: its full raw evaluation is
\(\Theta P-nP\), whose constant term is \(-n\). In particular, when \(n\) is a unit the full current evaluator detects this column even though the selected coefficient does not.

The construction descends as an \(R/12R\)-linear selected operation to the [finite differential carrier](cofinite-logarithmic-operator.md), because the selected row kills its explicit evaluation relations. It is not asserted to be \(A_N\)-linear or to lie in the logarithmic Ore algebra. For example, its coefficient realization sends \(q^n\) to the unit and therefore lowers \(q\)-adic order, whereas ordinary logarithmic differential operators preserve that order.

## The actual coefficient adjoint and its two-dimensional quotient

At the minimal cutoff \(A_n\), use the normalized evaluator
\(\pi=Z/P\) and the actual selected functional

\[
\Lambda(f)=[q^n](P(q)f),\qquad
B_\Lambda(f,g)=\Lambda(fg).
\tag{7}
\]

The [coefficient duality construction](selected-extension-duality.md) proves that \(B_\Lambda\) is a perfect symmetric Frobenius pairing. Put

\[
H=\frac{\Theta P}{P},\qquad L=\Theta+H.
\]

The raw Ward action transported through \(\pi\) is \(L\), not \(\Theta\). Integration by parts gives

\[
\Lambda L=n\Lambda,\qquad
L^\dagger=n-\Theta.
\tag{8}
\]

The coefficient image of (4) is

\[
T(f)=\Lambda(f)\mathbf1.
\tag{9}
\]

It is self-adjoint for \(B_\Lambda\), satisfies \(T^2=DT\), and has
\(\operatorname{Tr}(TLT)=nD^2\). This is an actual pushforward of the source operation, with the vacuum factor \(P\) retained.

The one-\(P\) form (7) is the Frobenius pairing associated with the selected coefficient map. Transporting both raw torus trace legs instead retains two character factors, which become \(P^2\) after identifying their coefficient variables. These are different pairings; (7) is not declared to be the physical two-torus pairing.

There is an explicit finite quotient retaining both coefficient retractions. Put \(j=q^n\) and

\[
C=R\mathbf1\oplus Rj,\qquad
G_C=
\begin{pmatrix}D&1\\1&0\end{pmatrix}.
\tag{10}
\]

Since \(\det G_C=-1\), its orthogonal projection from \(A_n\) is integral:

\[
p_C(f)=\epsilon_0(f)\mathbf1+
\bigl(\Lambda(f)-D\epsilon_0(f)\bigr)j,
\tag{11}
\]

where \(\epsilon_0\) is constant coefficient. Equations (8), together with
\(\epsilon_0L=0\), prove \(p_CL=p_CLp_C\). Thus \(\ker p_C\) is \(L\)-stable, giving an actual \(R\)-linear Ward quotient. Its dual is the \(L^\dagger\)-stable submodule \(C\). No \(A_n\)-linear quotient or physical Gram self-duality is inferred.

In the ordered basis \((\mathbf1,j)\),

\[
\boxed{
L_C=
\begin{pmatrix}0&0\\nD&n\end{pmatrix},
\qquad
L_C^\dagger=
\begin{pmatrix}n&0\\0&0\end{pmatrix}.
}
\tag{12}
\]

If \(N_C=j\epsilon_0\), then \(N_C^2=0\), and

\[
\boxed{L_C+L_C^\dagger-nI=nD\,N_C.}
\tag{13}
\]

The marked contact has become an explicit nilpotent entry. Its ordinary trace vanishes, but
\(B_\Lambda(\mathbf1,N_C\mathbf1)=1\). Evaluating the other vacuum leg supplies the second factor \(D\), precisely as in (5). Neither nilpotence nor determinant one removes the selected value.

The source vacuum is the vector \(\mathbf1\) in (10), with norm \(D\). The section of the scalar coefficient map is \(j\), because \(\Lambda(j)=1\). The scalar basis \(u\) in (1) is represented by that section under the coefficient retraction, and is not assigned the vacuum norm.

## The critical symmetric map has weight twice the critical degree

There is a genuine integral symmetric morphism obtained from the full selected row:

\[
\mathbb S=\epsilon_n^\vee\epsilon_n:
C_N\longrightarrow D_R(C_N).
\tag{14}
\]

It is the derived-dual composite through the perfect scalar module \(R\); it requires no self-duality of \(C_N\). On the two entries,

\[
\mathbb S(x,y)=\epsilon_n(x)\epsilon_n(y),
\qquad
\mathbb S(\nabla x,y)+\mathbb S(x,\nabla y)
=2n\,\mathbb S(x,y).
\tag{15}
\]

Thus the correct critical reflection center for two raw degree-\(n\) legs is \(2n\). After forgetting the \(q\)-action at the coefficient pushout, (14) intertwines \(\nabla\) with the twisted dual action \(2n-\nabla^\vee\). It is a symmetric map, not a nondegenerate chiral duality.

This also fixes a possible false ternary argument. If the two raw series variables are collapsed, their selected product lies in degree \(2n\), and integration by parts uses the adjoint \(2n-\Theta\). Two degree-\(n\) eigenvectors can pair nontrivially. Using the one-leg reflection \(n-\Theta\) would discard one critical degree and could incorrectly force their pairing to vanish when \(3\nmid n\).

On the physical weight-two source, (14) restricts to the integral rank-one form
\(\alpha_n\otimes\alpha_n\), where
\(\alpha_n(a)=\operatorname{Tr}_{V_n}o(a)\). Its contraction through the original physical Gram inverse is exactly \(B(\tau_n,\tau_n)\). The symmetric source map therefore does not remove the inverse-Gram interface; identifying it with a suitable nondegenerate relative chiral pairing is still additional.

## A finite carrier compatible with the coefficient adjoint

The [companion Ward-duality note](genus-two-ward-duality.md) treats the actual one-\(P\) coefficient adjoint of the logarithmic Ore algebra. It identifies a ternary defect in the original degree-four quotient and constructs a positive replacement without first discarding its torsion.

With \(G(t)=t(t-1)(t-2)(t-3)\), set

\[
H_n(t)=G(t)G(n-t).
\tag{16}
\]

Then \(H_n(n-t)=H_n(t)\). The two-sided quotient by
\(12,H_n(\delta)\) is stable under the transported coefficient adjoint and maps to the old \(12,G(\delta)\) quotient. Its actual derived current carrier has at most \(8s\) generators over \(A/12A\), of state weight at most \(B_0+14\), using the preceding differential finiteness theorem. The one-prime refinement at three can use degree five.

This constructs coefficient-adjoint compatibility on a finite differential source. It does not supply a physical self-duality of that source, a pairing between the two distinct elliptic Gram marks, or a splitting of (1).

The available polynomial evaluation relations have a precise limitation on the new Ward trace. For any polynomial \(f\),

\[
\boxed{
\operatorname{tr}_{\rm fin}(\mathbb T f(\nabla)\mathbb T)
=f(n)D^2.
}
\tag{17}
\]

Sandwiching the existing \(G\)-relation therefore yields \(G(n)D^2\), already divisible by twelve for every integer \(D\). The adjoint-compatible \(H_n\)-relation and the coefficient \(p\)-curvature relations have the same limitation. This statement concerns those explicit polynomial evaluation rows; it makes no claim that every actual holomorphic state relation has been exhausted.

## Remaining holomorphic constraint

There is also a concrete global target for such a comparison. Let
\(f=\Delta^nZ_V\), and let \(\nu\in H^1(\overline{\mathcal M}_{1,1,R},\lambda^2)\) be the order-twelve Hodge–de Rham class from [the stress obstruction](stress-atiah-cohomology.md). Its established relations \(c_4\nu=c_6\nu=0\) and
\(\operatorname{Ann}_R(\Delta^{2n}\nu)=12R\) imply

\[
\boxed{
nf^2\nu=nP_V(0)^2\Delta^{2n}\nu,
\qquad
nf^2\nu=0\ \Longleftrightarrow\ \mathcal T_2\in R.
}
\tag{18}
\]

Indeed, every term of \(f^2\) except its last triangular-basis term contains \(c_4\), and \(P_V(0)\equiv D\pmod{24R}\).

Equivalently, for the actual stress bundle \(\mathcal E_n\) with extension class \(n\nu\), the required global object is an integral map

\[
\mathcal E_n\longrightarrow\lambda^{24n}
\]

whose vacuum component is the actual square \(f^2\). The integral product of the two primal maps supplies that vacuum component, but it does not yet supply the divided-stress component. This squared evaluated class is weaker than the original \(nf\nu\) at the dyadic prime. It is not obtained by identifying the external scalar basis with the vacuum or by changing the two-leg Ward center.

The new source operation, symmetric map and Ward quotient retain the desired scalar without a perfect physical cap:

* The actual chain operator (4) gives the numerator \(nD^2\).
* The coefficient adjoint gives the exact nilpotent contact (13).
* The symmetric source map has the correct two-leg weight (15).
* The derived carrier (16) can retain coefficient duality and arithmetic torsion together.

None divides the Ward trace in (5) by twelve integrally. A successful holomorphic construction must compare this actual source trace with the physical cross-degree linking, or provide a relative duality/homotopy making the selected Bockstein (1) split. The full state row, physical pairing, opposite-node contact and scalar coefficient retraction must be preserved. Differential finiteness and coefficient self-adjointness alone do not prove \(\mathcal T_2\in R\).
