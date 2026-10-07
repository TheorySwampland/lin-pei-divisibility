# Conformal pairing ideal gate

Date: 2026-10-07. This bounded assessment tests the weaker model condition from the [weight-two obstruction](weight-two-perfect-model-obstruction-2026-10-07.md). It proves a limitation of uniform dual enlargement and gives an actual example where every graded first trace is integral but the proposed state cannot belong to any mode-closed model. It proves neither a universal normalized model nor an optimal-order theorem.

Subsequent result on the same date: the independently reviewed [one-dimensional weight-two construction](../work/one-dimensional-weight-two-voa.md) gives an actual target VOA for which every conformal model has \(I_\omega=12nA\). Thus universal realization of \(n\in I_\omega\), left open by this bounded assessment, is now false. The derivations and limitations below remain valid.

## Setup and numerical boundary

Let \(V\) satisfy the [fixed problem](../input/problem.md), with \(c=24n\), \(d=\dim V_n\), and normalized invariant form \(B\). Fix a DVR \(A\) with uniformizer \(\pi\) and fraction field \(K\), and a full graded conformal model \(M\) closed under every mode, with finite free grades and \(B(M,M)\subset A\). Define
\[
I_\omega=B(\omega,M_2)=\pi^sA,
\qquad \alpha=d/12.
\tag{1}
\]
This is a nonzero ideal because \(B(\omega,\omega)=12n\). The reviewed trace identity gives
\[
12nA\subseteq I_\omega\subseteq A,
\qquad \alpha I_\omega\subseteq A.
\tag{2}
\]

Write \(a=v_A(12)\), \(b=v_A(n)\), and \(t=v_A(d)\), with \(t=\infty\) if \(d=0\). Then
\[
\max(0,a-t)\le s\le a+b.
\tag{3}
\]
The proposed sufficient condition \(n\in I_\omega\) is \(s\le b\). At the level of these numerical ideal inequalities alone, an ideal satisfying this extra condition exists exactly when \(a\le b+t\), which is the local Lin–Pei conclusion. This is not an equivalence between Lin–Pei and existence of an actual model with that ideal: the latter still needs a construction respecting all products.

The existing [local model](../work/local-conformal-model.md) can always be chosen with
\[
I_\omega=12nA.
\tag{4}
\]
Indeed, its weight-two strong-word span has finitely many generators. Apart from \(\omega\), each such word contains a rescaled nonconformal generator. Increasing the rescaling makes every pairing of these words with \(\omega\) lie in \(12nA\), while the pairing with \(\omega\) itself is exactly \(12n\). The established mode-closure argument is unchanged. Thus local-model existence, retained rank, and locality do not by themselves give the desired improvement of (3).

## Conformal ray and uniform dual enlargement

Every mode-closed full graded model satisfies
\[
M_2\cap K\omega=A\omega.
\tag{5}
\]
For if \(u\omega\in M_2\), its zero mode is \(uL(0)\). The nonzero spaces \(V_2,V_3\) make \(2u,3u\in A\), hence \(u\in A\). Here \(V_3\ne0\) follows from \(L(1)L(-3)\mathbf1=4\omega\). The same argument applies to every containing mode-closed model, without assuming its pairing is integral. In particular, \(\omega\) is primitive in \(M_2\).

Let
\[
M_2^\vee=\{y\in(V_K)_2:B(y,M_2)\subset A\}.
\]
Primitive \(\omega\) and dual-basis linear algebra give
\[
B(\omega,M_2^\vee)=A,
\qquad \pi^{-s}\omega\in M_2^\vee.
\tag{6}
\]
Consider a uniform dual enlargement in degree two,
\[
N_2(r)=M_2+\pi^rM_2^\vee,\qquad r\ge0.
\tag{7}
\]
If \(r<s\), it contains \(\pi^{r-s}\omega\), so (5) excludes **every** mode-closed model containing it. If \(r\ge s\), then
\[
B(\omega,N_2(r))=I_\omega+\pi^rA=I_\omega.
\tag{8}
\]
Consequently a model whose degree-two lattice is exactly (7) cannot improve \(I_\omega\). In particular, replacing a whole model by its dual, or by a uniformly rescaled dual module that is itself mode-closed, does not supply the proposed normalization.

The scope matters. For \(r\ge s\), a subsequently generated mode-closure hull could contain additional degree-two states; (8) makes no claim about their pairings. Proving that such a hull has integral pairing and finite free grades, and that it supplies a new pairing value, would be new input. A selectively chosen dual submodule is also outside (7).

The distinction between a module and a vertex algebra explains the difficulty. If the original model has the divided Möbius stability supplied by the local-model theorem, its full graded dual is an \(M\)-module: the invariant adjoint formula expresses the transpose of each \(a_j\), \(a\in M\), using modes of the integral states \(L(1)^ka/k!\). This proves \(a_jM^\vee\subseteq M^\vee\). It does not prove closure under modes of states from \(M^\vee\) itself. Equations (5)–(6) explicitly prevent that closure when \(I_\omega\) is proper.

## All-grade trace and determinant restriction

For every \(x\in M_2\) and every \(m\ge0\), mode closure requires
\[
\operatorname{Tr}_{V_m}x_1\in A,
\qquad \det(TI-x_1|_{V_m})\in A[T].
\tag{9}
\]
It also makes traces of powers and products of these endomorphisms integral. These are necessary conditions on actual candidate states, not an existence theorem for a common model.

There is an exact form of the first-trace condition. Put \(D=q\,d/dq\) and \(Z=Z_V\). The primary/derivative decomposition in the reviewed weight-two argument gives
\[
\operatorname{Tr}_Vx_1q^{L(0)-n}
=\frac{B(\omega,x)}{12n}(D+n)Z+D Q_x(j),
\qquad \deg Q_x\le n-1,
\tag{10}
\]
where the constant in \(Q_x\) is immaterial. To justify the last term, the weight-two primary trace has pole order at most \(n-1\), because its vacuum coefficient vanishes. A weakly holomorphic full-group weight-two form is the derivative of a polynomial in \(j\): its invariant differential has no poles except the cusp, has zero residue there, and is exact on the genus-zero modular curve. The pole order bounds the degree. Fourier coefficients lie in \(K\), so \(Q_x\) can be chosen in \(K[j]\).

Thus all first traces impose coefficientwise integrality of (10); at the constant coefficient they recover exactly \(\alpha B(\omega,x)\in A\). The polynomial \(Q_x\) depends on the actual state. Its existence in characteristic zero does not construct a state with prescribed pairing or integral action.

For the conformal ray, determinants already supply the stronger obstruction (5). If \(u\omega\) has integral characteristic polynomial on \(V_m\ne0\), then its eigenvalue \(mu\) is integral over \(A\), hence belongs to \(A\) because a DVR is integrally closed. Grades two and three again give \(u\in A\), even without assuming a common invariant lattice.

## Actual integral-trace witness

Use the frozen [Gemünden–Keller polynomial](../work/metacyclic-character-transfer.md#tensor-family), with \(J=j-744\):
\[
Z=P(J),\qquad P(J)=J^3-590640J-64481080.
\tag{11}
\]
Its charge is 72, \(V_1=0\), \(\dim V_2=12\), and \(\dim V_3=200\). These published seed data are reused; no construction or character verification is repeated.

For the actual state \(x=\omega/3\),
\[
\begin{aligned}
\operatorname{Tr}_Vx_1q^{L(0)-3}
&=\tfrac13(D+3)Z\\
&=Z+(J^2-196880)DJ\in\mathbb Z((q)).
\end{aligned}
\tag{12}
\]
Every graded first trace is therefore integral. Nevertheless, on \(V_2\), this state acts as \((2/3)I\), with characteristic polynomial
\[
(T-2/3)^{12}.
\tag{13}
\]
Its constant coefficient has negative valuation at three. Thus \(x\) cannot belong to any mode-closed model above three. In fact, the reviewed trace identity gives \(I_\omega\subseteq3A\) for every integral conformal model of this seed, so \(x\in M_2^\vee\) for all of them. This is a concrete distinction between dual-lattice membership, all-grade first-trace integrality, and integral mode action.

## Maximality boundary

Maximal integral mode-closed extensions of a fixed model exist in the following limited sense. Order by inclusion the graded conformal mode-closed models \(N\supseteq M\) with integral normalized pairing. Every grade obeys
\[
M_h\subseteq N_h\subseteq M_h^\vee.
\tag{14}
\]
The union of a chain is still mode-closed and has integral pairing. In each grade it is a submodule of the finite free \(M_h^\vee\), so it remains finite free and full. Zorn's lemma therefore supplies a maximal model. This says neither that it is finitely strongly generated over \(A\) nor that its pairing ideal has a specified valuation.

Maximality for this class is weaker than maximality among bilinear integral lattices: an otherwise permissible lattice enlargement can introduce the forbidden conformal vectors in (5). For a simple illustration using actual local fields, the Virasoro vacuum VOA \(L(24n,0)\) has a one-dimensional weight-two space. Every integral conformal model consequently has \(M_2=A\omega\) and \(I_\omega=12nA\), including any maximal model. This VOA is outside the target class; the illustration excludes a proof from locality and integral-order maximality alone, not a proof using the target's full holomorphy and finiteness hypotheses.

At the time of this bounded assessment, a selective enlargement using genuine state-to-mode information remained a possible bridge. The subsequent actual counterexample stated at the start now rules out universal realization of the required ideal, including by that operation. Neither the inequalities, all-grade first traces, a uniform dual operation, nor abstract maximality supplies the missing arithmetic.

## All-mode contraction ideal

A further bounded test shows that arbitrary intermediate grades do not strengthen this particular normalization. Assume the divided Möbius stability supplied by the local-model theorem, and let \(\mathcal U(M)\) be the \(A\)-algebra generated by all modes of all homogeneous states of \(M\). The invariant adjoint formula makes \(\mathcal U(M)\) stable under transpose with respect to \(B\): the adjoint of a state mode is a finite sum of modes of \(L(1)^ka/k!\), with integral signs. An adjoint reverses degree and the order of a product.

For any \(P\in\mathcal U(M)\) of degree \(-2\), write \(P\omega=\lambda\mathbf1\). Then
\[
\lambda=B(P\omega,\mathbf1)
=B(\omega,P^*\mathbf1)\in I_\omega,
\qquad P^*\mathbf1\in M_2.
\tag{15}
\]
Conversely, for \(x\in M_2\), the raising mode \(R=x_{-1}\) belongs to \(\mathcal U(M)\) and satisfies \(R\mathbf1=x\). Its adjoint therefore gives \(R^*\omega=B(\omega,x)\mathbf1\). Hence
\[
\{\lambda\in A:P\omega=\lambda\mathbf1
\text{ for some }P\in\mathcal U(M)_{-2}\}=I_\omega.
\tag{16}
\]
This allows arbitrary finite mode words and intermediate weights, while retaining the actual common state-to-mode map. For the constructed conformal-line VOA the ideal is exactly \(12nA\). Saturation of this vacuum–weight-two contraction is thus a reformulation of the already false pairing premise. The conclusion concerns this corner, not all possible invariants of the marked mode algebra.

## Review

The author checked the blockwise lattice arguments and read the exact frozen Gemünden–Keller polynomial before deriving (12). The research lead independently read all fourteen equations and the complete argument: (4) was checked against the actual rescaled strong-word construction, (10) against the weight-two residue and pole bound, (12)–(13) by direct differentiation and valuation, and (14) against the finite-grade dual-lattice bounds. The whole-note verdict is PASS. No numerical checker or additional source audit was needed, and the existing perfect-model proof was not changed.

The subsequent all-mode corollary was derived independently by the intrinsic reviewer and checked directly by root using invariant adjointness and vacuum creation. Both inclusions in (16) pass. It required no new numerical test or separate review file.
