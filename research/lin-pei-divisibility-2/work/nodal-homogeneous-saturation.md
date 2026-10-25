# Nodal homogeneous saturation

Author derivation, 2026-10-25, continuing from commit 564cb86. The [entry](../ENTRY.md), the current next step, and the [full nodal character lift](full-nodal-character-lift.md) were read in full. The actual projected lattice supplies an arbitrary-depth saturation theorem for a homogeneous single-circle relation. More strongly, the positive output of the second stress coefficient determines its vacuum output modulo three on every homogeneous rational input. This proves source cancellation for actual triples obtained from either homogeneous stress-generator column, including rationally divided columns. Two companion statements control actual vacuum-crossing mode paths and coordinate-algebra pairs.

These are actual all-weight cancellation results, with membership hypotheses stated explicitly. They do not prove the full three-character criterion for arbitrary sums of relations. No family scan, numerical search, or independent review is undertaken.

## The actual row estimate

Retain the standing coefficient DVR above three, \(3\nmid n\), \(V_2=F\omega\), and

\[
\kappa=12n,\qquad \nu=n/12,\qquad
I=A\cap3U,\qquad C=L\cap3U,\qquad
\mathcal K=\pi(A+C)_{>0}.
\tag{1}
\]

Write \(\mathcal W\) for the vacuum Virasoro summand, and \(P,D,G\) for the three polynomial maps of the full character construction. The source is

\[
\alpha(v)=\nu\mathcal E(v)\pmod S.
\tag{2}
\]

Write \(\mathcal K[b]=\mathcal K\cap\mathcal W_b\) for a conformal grade, reserving \(\mathcal K_2\) for the secondary kernel of the full character criterion. The [bottom trace theorem](nodal-bottom-trace.md) gives \(V_1=\mathcal K[1]=0\), \(\mathcal E(\mathcal K)\subseteq S\), and, for homogeneous positive \(v\in\mathcal K[b]\),

\[
r(v):=(-1)^b\operatorname{pr}_0L_bv\in3S.
\tag{3}
\]

A useful stronger row form is

\[
\boxed{
v\in\mathcal K[d],\quad L_mv\in F\mathbf1
\quad\Longrightarrow\quad
L_mv\in3S\mathbf1.
}
\tag{4}
\]

Indeed, lift \(v\) to \(a+c\) with \(a\in A_d\), \(c\in C_d\). Every ordinary stress mode sends \(A\) into \(I\), since \(\omega\in I\), and preserves \(C\). The resulting vacuum values lie in \(I_0=C_0=3S\mathbf1\). Projection commutes with the mode and fixes the vacuum. The same argument permits any finite integral stress word ending in the vacuum.

The first projected lattices are

\[
\boxed{\mathcal K[2]=S\omega,\qquad
\mathcal K[3]=S\,T\omega,\qquad
L_1:\mathcal K[3]\xrightarrow{\sim}\mathcal K[2].}
\tag{5}
\]

The grade-two identity is the accepted conformal-line lattice. Since \(\mathcal W_3=F\,T\omega\) and \(\mathcal E(T\omega)=-4\) is a unit, trace integrality puts \(\mathcal K[3]\) inside \(S\,T\omega\); the reverse inclusion follows from \(T\omega\in A\). Finally \(L_1T\omega=4\omega\), proving the isomorphism. These assertions concern the projected lattice even when the full target has complementary states in grade three.

## Arbitrary-depth single-circle saturation

Put

\[
\mathsf A=L_{-3}+2L_{-2}+T.
\tag{6}
\]

**Single-circle theorem.** Let \(u\in\mathcal W_b\) be homogeneous and positive, and let \(e\ge0\). If

\[
v=3^{-e}\mathsf A u\in\mathcal K,
\tag{7}
\]

then \(\mathcal E(v)\in3S\). The input \(u\) itself need not belong to an actual lattice.

For \(b>2\), the exact stress trace identity is

\[
\mathcal E(\mathsf A u)=2r(u).
\tag{8}
\]

Also the Virasoro commutator gives, for \(m\ge1\),

\[
r(L_{-m}u)=(-1)^m(b+2m)r(u).
\tag{9}
\]

The three summands in (6) have distinct output grades \(b+3,b+2,b+1\). Since \(\mathcal K\) is graded and two is a unit, (7) puts each \(3^{-e}L_{-m}u\), \(m=1,2,3\), in \(\mathcal K\). Equations (3) and (9) imply

\[
(b+2)r(u),\ (b+4)r(u),\ (b+6)r(u)
\in3^{e+1}S.
\tag{10}
\]

These three integer coefficients run through all residue classes modulo three. At least one is a unit, so \(r(u)\in3^{e+1}S\). Equation (8) proves the claim. For \(b=2\), the exact identity \(\mathcal E(\mathsf A u)=0\) proves it directly; grade one is absent.

Thus a homogeneous circle cannot acquire nonzero source merely by dividing it to any depth and finding that the result lies in the actual projected lattice. This is stronger than source vanishing on the unsaturated integral circle span. It does not apply separately to summands of an actual sum whose individual summands need not be actual.

## The positive-output completion

Use the second stress coefficient

\[
\mathsf P_2=4L_1+\sum_{m\ge3}(-1)^{m+1}L_m.
\tag{11}
\]

The sum is finite on every state. For a homogeneous input \(u\), write \((\mathsf P_2u)_+\) for its positive-weight part.

**Completion theorem.** For every homogeneous rational \(u\in\mathcal W_b\),

\[
\boxed{
(\mathsf P_2u)_+\in\mathcal K
\quad\Longrightarrow\quad
\operatorname{pr}_0\mathsf P_2u\in3S.
}
\tag{12}
\]

Again no integrality assumption is imposed on \(u\). For \(b=0,1,2\), the vacuum output of (11) is zero. Suppose \(b\ge3\). Grading and the unit coefficients in (11) show that

\[
L_1u\in\mathcal K,\qquad
L_mu\in\mathcal K\quad(3\le m\le b-2).
\tag{13}
\]

The missing \(L_2\)-term is the only exception among positive modes with positive output.

If \(b-2\) is a unit, use

\[
L_{b-1}L_1u=(b-2)L_bu.
\tag{14}
\]

The other commutator term is zero because \(L_{b-1}u\in V_1=0\). The left side has vacuum output from the actual state \(L_1u\), so (4) puts it in \(3S\mathbf1\). Hence \(L_bu\in3S\mathbf1\). In particular, at \(b=3\) this is \(L_2L_1u=L_3u\), and at \(b=4\) it is \(L_3L_1u=2L_4u\). Neither case requires the missing \(L_2u\) to be an actual input.

If \(b\equiv2\pmod3\) and \(b\ge8\), both \(L_3u\) and \(L_{b-3}u\) belong to \(\mathcal K\). Their two vacuum returns lie in \(3S\mathbf1\), and

\[
[L_3,L_{b-3}]u=(6-b)L_bu.
\tag{15}
\]

The coefficient \(6-b\) is a unit in this case. This again gives \(L_bu\in3S\mathbf1\).

The only remaining positive weight is \(b=5\). Now \(L_1u\in\mathcal K[4]\) and \(L_3u\in\mathcal K[2]\). Thus

\[
L_1L_2u=L_2L_1u-L_3u\in\mathcal K[2].
\tag{16}
\]

Since \(L_2u\in\mathcal W_3\), the isomorphism (5) forces \(L_2u\in\mathcal K[3]\). Applying (4) to \(L_2L_3u\) and \(L_3L_2u\), then using

\[
[L_2,L_3]u=-L_5u,
\tag{17}
\]

proves \(L_5u\in3S\mathbf1\). Finally the vacuum coefficient in (11) is \((-1)^{b+1}L_bu\), so all cases prove (12).

The homogeneous hypothesis matters: it separates the outputs in (13). For an inhomogeneous sum, different input grades can contribute to the same output grade, and actual membership of the total output does not put those contributions individually in \(\mathcal K\).

## The full stress-generator triple

Put

\[
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2}.
\tag{18}
\]

The full polynomial identities are

\[
\begin{aligned}
P\mathsf A&=0,&D\mathsf A&=-PL_1,&
G\mathsf A&=-DL_1-P(L_1+2\mathsf P_2),\\
P\mathsf B&=0,&D\mathsf B&=0,&
G\mathsf B&=-P\mathsf P_2.
\end{aligned}
\tag{19}
\]

The appearances of \(P\) on a state with a vacuum component mean its positive normalization \(\overline P\); equivalently take the positive part of that state first.

For a homogeneous rational \(u\), consider the two triples

\[
\begin{aligned}
v_A&=\mathsf A u,&
w_A&=L_1u,&
k_A&=(L_1u+2\mathsf P_2u)_+,\\
v_B&=\mathsf B u,&
w_B&=0,&
k_B&=(\mathsf P_2u)_+.
\end{aligned}
\tag{20}
\]

Whenever all three entries of one row belong to \(\mathcal K\), equation (19) gives exactly

\[
Pv=0,\qquad Pw=-Dv,\qquad Pk+Dw+Gv=0.
\tag{21}
\]

These are the full three-character kernel relations, with an actual compensator, rather than only the old two-character test.

**Homogeneous-column cancellation.** Every actual triple (20) has \(\alpha(v)=0\).

For the second row, (12) applies directly to \(k_B\), and the exact source identity

\[
\mathcal E(\mathsf B u)
=-\operatorname{pr}_0\mathsf P_2u
\tag{22}
\]

proves the assertion. For the first row, \((k_A-w_A)/2=(\mathsf P_2u)_+\) belongs to \(\mathcal K\), so (12) and

\[
\mathcal E(\mathsf A u)
=-2\operatorname{pr}_0\mathsf P_2u
\tag{23}
\]

give the same conclusion. Alternatively the first row follows from the single-circle theorem.

Explicitly the two source values are \(-2\nu\operatorname{pr}_0\mathsf P_2u\) and \(-\nu\operatorname{pr}_0\mathsf P_2u\) modulo \(S\). Replacing \(u\) by \(3^{-e}u\) multiplies these expressions and all three entries of the corresponding row by \(3^{-e}\); the completion theorem applies to that rescaled homogeneous input itself. This proves cancellation at every division depth for which the displayed triple is actual. In particular the congruence branch \(b\equiv2\pmod3\), where the endpoint \(r\)-rows of \(\mathsf B\) alone lose a factor of three, does not produce a witness when the canonical positive \(\mathsf P_2\)-compensator is actual.

This argument does not treat a different compensator having the same polynomial image, or a sum of rational stress columns whose total outputs are actual while individual columns are not. Those cases remain part of the full \(\mathcal K_2\) problem.

## The actual vacuum-crossing path

There is a complementary statement involving arbitrary state labels. Take a finite homogeneous mode word from \(\omega\) back to the grade-two line, with all labels in \(A\), or with one label in \(C\) and all others in \(A\). If an intermediate state has grade zero, the resulting scalar on \(F\omega\) belongs to \(3S\).

Before a possible \(C\)-label, the path remains in \(I\), since it starts at \(\omega\in I\). The action of the \(C\)-label on an \(A\)-state takes values in \(C\), by skew symmetry and the actual \(A\)-module structure of \(C\). Subsequent \(A\)-modes preserve \(C\). Hence a vacuum value along the path belongs to \(I_0\) or \(C_0\), both \(3S\mathbf1\). The remaining path ends in \(3A_2\) or \(3C_2=3S\omega\).

This proof is uniform in word length and in every intermediate conformal grade. Its bound is attained: \(L_{-2}L_2\omega=\kappa\omega\), with \(\kappa\in3S\setminus9S\). It does not assume closure under products of two \(C\)-labels. A rational normal-order presentation is insufficient to apply the lemma unless its coefficients and its individual paths meet the actual hypotheses.

## The coordinate pair

Let \(\mathcal B_c\subseteq A\cap\mathcal W\) be the actual coordinate-generated Virasoro algebra. The [Cartier support theorem](ternary-trace-cartier-support.md#the-all-state-trace-formula) gives

\[
\phi_1(a),\phi_2(a)\in3S
\qquad(a\in(\mathcal B_c)_{>0}),
\tag{24}
\]

for the first two normalized tensor-cube Heisenberg trace coefficients. Let \(r_{\rm H}\) denote the dimension of its grade-one space. If actual \(v,w\in(\mathcal B_c)_{>0}\) satisfy

\[
Pv=0,\qquad Pw=-Dv,
\tag{25}
\]

the exact two-jet formula gives

\[
\phi_2(v)=\mathcal E(v)+r_{\rm H}\mathcal F_1(v),\qquad
\phi_1(w)=r_{\rm H}P_w(1).
\tag{26}
\]

Here \(Pv=0\) implies \(Dv=\mathcal F(v)\), so \(P_w(1)=-\mathcal F_1(v)\). Therefore

\[
\boxed{\mathcal E(v)=\phi_2(v)+\phi_1(w)\in3S.}
\tag{27}
\]

Thus every full \(\mathcal K_2\) triple whose first two states \(v,w\) lie in the coordinate algebra has zero source, regardless of how its final compensator is chosen. This strengthens the earlier coordinate exclusion that required \(P(v)=D(v)=0\). It does not assert that general projected states or their compensators belong to \(\mathcal B_c\).

The source now vanishes on rationally divided homogeneous stress columns with actual outputs, on the stated actual vacuum-crossing paths, and on all coordinate-algebra pairs (25). A proof for an arbitrary actual triple still requires an integral decomposition or another relation that survives the mixing of different input weights and independent projected states.
