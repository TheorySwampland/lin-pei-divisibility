# Finite support of an actual zero mode

Status: proved; author readback and the root's independent complete review passed. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded result. It gives a precise obstruction to lifting a finite-grade projector from the [unmarked higher Zhu tower](../msg/2026-10-07-intrinsic-zhu-tower-gate.md) to one common actual state.

The result concerns finite support of the operator itself. It makes no assertion that higher-grade traces cannot cancel, and does not exclude every argument using inserted elliptic traces.

## Result and source

Let \(V\) belong to the fixed problem class, and extend the ordinary zero mode linearly to a finite, possibly inhomogeneous state \(v\in V\). Then
\[
\boxed{\quad \operatorname{rank}_{\mathbb C}o(v)<\infty
\quad\Longrightarrow\quad o(v)=0.\quad}
\tag{1}
\]
Because a zero mode preserves conformal grades and every grade is finite dimensional, finite rank is equivalent to vanishing on every sufficiently large grade.

This is a bounded refinement of standard zero-mode radical theory. [Dong–Li–Mason–Montague, Theorem 1](https://arxiv.org/html/q-alg/9608022), identifies the kernel \(J(V)=\{v:o(v)=0\}\) with \(J_1(V)+(L(0)+L(-1))V\); its Theorem 2.2 treats finite sums of quasiprimary states. [Dong–Mason, Theorem 3.4](https://arxiv.org/html/math/9904155), extends the radical calculation to admissible modules. Those statements concern zero action, rather than finite-rank action. The implication (1) is proved directly here; no claim of literature priority is made.

## Quasiprimary reduction

Put \(T=L(-1)\) and \(Q_h=\ker L(1)\cap V_h\). Self-contragredience and CFT type give \(L(1)V_1=0\). The standard Möbius decomposition, already proved in [the finite-grade realization note](higher-zhu-realization.md#transpose-and-odd-quasiprimary-representative), is
\[
V=\mathbb C\mathbf1\ \oplus\
\bigoplus_{h>0}\bigoplus_{r\ge0}T^rQ_h,
\qquad
o(T^rq)=(-1)^r(h)_r\,o(q)
\quad(q\in Q_h).
\tag{2}
\]
The sum is algebraically direct, and \(T\) is injective on every positive grade. Consequently
\[
A:=o(v)=\lambda I+\sum_{h=1}^{H}o(q_h),
\qquad q_h\in Q_h,
\tag{3}
\]
for finitely many \(q_h\), after absorbing the derivative coefficients into them. Assume \(A|_{V_m}=0\) for every \(m>N\).

For \(q_h\in Q_h\), the Virasoro commutator and vacuum creation give, for sufficiently large \(m\),
\[
o(q_h)L(-m)\mathbf1
=\frac{m(h-1)}{(m-h)!}\,T^{m-h}q_h+R_{h,m},
\qquad
R_{h,m}\in
\bigoplus_{1\le j<h}T^{m-j}Q_j.
\tag{4}
\]
Indeed, before applying the vacuum, the commutator is
\[
[o(q_h),L(-m)]
=m(h-1)(q_h)_{h-m-1}
-\sum_{j\ge1}\binom{1-m}{j+1}
(L(j)q_h)_{h-m-j-1}.
\tag{5}
\]
The first term gives the displayed leading translation string. Every remaining state has weight below \(h\), and decomposes into lower quasiprimary strings by (2). A vacuum term acts as zero here for \(m>0\). Also \(o(q_h)\mathbf1=0\), which justifies using the commutator. These are identities of actual state modes.

## Elimination of the tail

Suppose the largest nonzero \(q_H\) in (3) has \(H>2\). Apply \(A\) to \(L(-m)\mathbf1\) for all sufficiently large \(m>N\), and project to \(T^{m-H}Q_H\) using (2). Formula (4) leaves only its nonzero leading term. The scalar term does not contribute, because
\[
L(-m)\mathbf1
=\frac{T^{m-2}\omega}{(m-2)!}
\in T^{m-2}Q_2.
\tag{6}
\]
Injectivity of translation then forces \(q_H=0\), a contradiction. Descending on \(H\) eliminates every \(q_h\) of weight above two.

At weight two the scalar term and \(q_2\) occupy the same string. Their sum vanishes only if
\[
m q_2+\lambda\omega=0
\qquad\text{for every sufficiently large }m.
\tag{7}
\]
Taking two distinct such integers gives \(q_2=0\), and then \(\lambda=0\), since the conformal vector is nonzero.

It remains that \(A=o(q_1)\). A weight-one state in this VOA is Virasoro-primary, so its zero mode commutes with every Virasoro operator. Given \(x\in V_s\), \(s>0\), choose \(r\) with \(s+r>N\). Then
\[
T^rAx=AT^rx=0.
\tag{8}
\]
Translation is injective on positive grades, so \(Ax=0\). The vacuum is also killed. This proves (1). Rationality and holomorphy were not needed in this calculation beyond the stated CFT and Möbius properties.

## Exact limit of a higher Zhu projector

For a holomorphic rational VOA, the reviewed higher Zhu identification is
\[
A_N(V)\cong
\bigoplus_{\substack{0\le s\le N\\V_s\ne0}}
\operatorname{End}_{\mathbb C}(V_s).
\tag{9}
\]
Fix a grade \(n\) with \(V_n\ne0\). For each \(N\ge n\), let \(e_n^{(N)}\) be the identity on \(V_n\) and zero on every other block. Each individual \(e_n^{(N)}\) has an actual finite-state representative, by (9), and these classes are compatible under the quotient maps. Nevertheless, no single finite state represents all of them. Such a state would have the nonzero finite-rank zero mode equal to the projector onto \(V_n\), contradicting (1).

More generally, no nonzero operator on a finite collection of grades, extended by zero on every other grade, can come from one finite state. The completed matrix tower contains these operators, while the common actual state-to-mode map excludes them. This is a restriction on the marked map, not another construction of an unmarked formal tower.

## Consequence for the elliptic proposal

For a square-bracket homogeneous insertion \(u\) of weight \(k\), Zhu modularity at an elliptic fixed point \(\tau_*\) gives
\[
\bigl(1-(r\tau_*+s)^k\bigr)
\sum_{a\ge0}\operatorname{Tr}_{V_a}o(u)\,
q_*^{a-n}=0,
\qquad
\gamma=\begin{pmatrix}a_0&b_0\\r&s\end{pmatrix},
\quad\gamma\tau_*=\tau_*.
\tag{10}
\]
The scalar multiplier is trivial at central charge \(24n\). The sum is an analytic trace over every grade. Equations (9) and (10) cannot be joined by asserting that their compatible critical-grade projector is an actual finite insertion: (1) forbids that assertion.

The [holomorphic extension positivity theorem](holomorphic-extension-positivity.md) uses arbitrary insertions to prove commutation of the branching matrix with the modular representation, even when scalar module characters are dependent. That representation acts on module labels. Its positivity conclusion supplies neither an elliptic-stabilizer action on \(V_n\) nor a finite-state lift of the projector above.

This closes the proposed exact operator-isolation step. It does not rule out an argument that controls or cancels the higher-grade traces, uses products of zero modes that are not themselves a single zero mode, or proves an appropriate completed insertion and its analytic and arithmetic properties. No new mod-two or mod-three constraint on \(\dim V_n\) follows from this bounded test.

## Check

The author checked the full proof, including the \(H=2\) collision with the vacuum scalar, the weight-one case, and the distinction between finite operator support and trace cancellation. The two cited radical results were read in their primary sources; the higher Zhu and Möbius facts are reused from their existing reviewed proofs. No numerical computation is needed for these exact identities.

The root independently read the complete note, derived the sign and indices in (5), verified the leading-string projection and both remaining low-weight cases, and checked the cited primary radical theorems. The higher Zhu comparison and the elliptic consequence were reviewed with their stated restrictions. The complete review passed; no assertion about finite support of a trace sequence or a product of zero modes was added.
