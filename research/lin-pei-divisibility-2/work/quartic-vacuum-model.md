# Quartic vacuum model

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The [dyadic radical descent](dyadic-radical-descent.md) and the [ternary model construction](frobenius-holomorphic-descent.md) are accepted inputs. This note proves that the dyadic fourth-power quotient can likewise be arranged for every target by choosing an allowed model. Its existence, including its unit-norm weight-eight state for odd \(n\), is therefore not a contradiction to generic strong rationality.

Continuation: the [quartic Frobenius conformal quotient](quartic-frobenius-conformal.md) now identifies every reindexed mode of \(v_4\) with a descended coordinate generator. The [integral scalar-root construction](quartic-scalar-root.md) supplies central charge \(6n\), retaining the half-central parameter \(3n\) in characteristic two. This completes conformal reconstruction of the residue quotient \(\mathcal Q(L)\); the original characteristic-four quotient and its selected quarter-phase remain a separate lifting problem.

## Saturation of the vacuum conformal line

Let \(M\) be an accepted integral coordinate model over a DVR \(R\) above two. Its generic VOA has central charge \(24n\). Let \(Z\subseteq M\) be the smallest vertex subalgebra containing the vacuum and preserved by all supplied coordinate distributions. The negative-coordinate vacuum action supplies \(\omega\), and every resulting state is in the generic vacuum Virasoro algebra. In particular,

\[
Z_K\subseteq\operatorname{Vir}_K,\qquad
(Z_K)_2=K\omega.
\tag{1}
\]

Each grade is finite free because it is a submodule of \(M_h\). Write \(Z_2=Ra\omega\). Containment of \(\omega\) implies \(a^{-1}\in R\). The zero mode of \(a\omega\) is \(aL_0\), so preservation of the nonzero grade-two lattice implies \(2a\in R\).

Grade three is also nonzero: \(T\omega=L_{-3}\mathbf1\) belongs to \(Z_3\), and \(L_1L_{-3}\mathbf1=4\omega\ne0\) in characteristic zero. Preservation of its finite free lattice by the same scalar operator gives \(3a\in R\). Hence \(a=3a-2a\in R\), and

\[
\boxed{Z_2=R\omega.}
\tag{2}
\]

The argument works over a ramified DVR and does not use a residue-characteristic restriction. It uses both actual nonzero grades, so the fact that two is not a unit here causes no gap.

## An allowed model with a fourth-power quotient

For \(s\ge1\), put

\[
M\langle s\rangle=Z+4^sM.
\tag{3}
\]

This is a mode-closed, full-coordinate-stable lattice of the original generic VOA. Products of two elements of its second summand lie in \(4^{2s}M\), and mixed products lie in \(4^sM\). Each grade is finite free, the vacuum is normalized, and the original form remains integral. Since \(4^sM\subseteq M\langle s\rangle\subseteq M\), its generic fiber and every generic graded rank are unchanged.

Write \(L=M\langle s\rangle\), \(N=L^\#\). Graded orthogonality, (2), and \(B(\omega,\omega)=12n\) give

\[
B(\omega,L)\subseteq12nR+4^sR\subseteq4R,
\qquad \omega/4\in N.
\tag{4}
\]

The actual opposite-field action of the dual module therefore yields

\[
\boxed{L_mL\subseteq L\cap4N\qquad(m\in\mathbb Z).}
\tag{5}
\]

This is the rational-prime inclusion used in the dyadic descent, now without a hypothesis on \(D=\dim V_n\).

Let \(\pi\) be the uniformizer and put

\[
\mathcal Q(L)=(L/\pi L)/\operatorname{rad}\overline B_L.
\]

The inclusion \(Z\subseteq L\) induces a canonical vertex-algebra isomorphism

\[
\mathcal Q(L)\simeq\mathcal Q(Z).
\tag{6}
\]

Indeed, \(4^sM\) pairs into \(\pi R\) with all of \(L\), so every class is represented by an element of \(Z\). Such an element is in the form radical of \(L\) exactly when it pairs into \(\pi R\) with \(Z\). This proves both surjectivity and the kernel assertion. The supplied coordinate distributions also respect this identification by their integral adjoints.

Every ordinary Virasoro mode is zero on (6). The actual state

\[
u_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1
\]

belongs to \(L\cap2N\) by (5), and hence is zero in \(\mathcal Q(L)\). The already established zero-mode and first-mode identities for \(u_2\) now apply. They imply

\[
\mathcal Q(L)_h=0\quad(4\nmid h),\qquad
T^{(j)}=L_1^{(j)}=0\quad(4\nmid j).
\tag{7}
\]

Thus \(\mathcal W_h=\mathcal Q(L)_{4h}\), with modes \(a'_r=a_{4r+3}\), is the same fourth-power Hasse-Möbius deflation constructed previously. It has a normalized nondegenerate invariant form and satisfies \(Y_{\mathcal Q}(a,z)=Y_{\mathcal W}(a,z^4)\). This model argument alone did not identify a conformal vector; the continuation cited above proves that it is \(\bar v_4\).

## The second coordinate coefficient vanishes in every mode

There is a useful strengthening of the state calculation. For the coordinate curve \(f(z)=z+t z^{m+1}\), use the accepted sign convention whose first operator coefficient is \(-L_m\). Its second coefficient is

\[
Q_{m,2}=\frac{L_m^2+(m+1)L_{2m}}2.
\tag{8}
\]

This is an integral coordinate operator, for negative as well as positive indices in the supplied action. It is not defined by division in the residue quotient.

Normal ordering gives

\[
(u_2)_{2m+3}-Q_{m,2}
\in\operatorname{span}_R\{\text{nonempty ordinary Virasoro words}\}.
\tag{9}
\]

The span here permits sums that are locally finite on each grade. To prove (9), write \(Y(\omega,z)=A(z)+B_+(z)\), with indices at most \(-2\) in \(A\) and at least \(-1\) in \(B_+\). Then

\[
Y(u_2,z)=\tfrac12(A^2+2AB_++B_+^2)
-\tfrac12\partial^{(2)}Y(\omega,z).
\tag{10}
\]

In the required coefficient, paired indices have sum \(2m\). Their off-diagonal symmetrizations become integral ordered products: the commutator coefficient divided by two is integral because the two indices have the same parity. Within either block no nonzero central commutator occurs. The diagonal term is \(L_m^2/2\), whereas the derivative term contributes

\[
-\frac{(m+1)(2m+3)}2L_{2m}.
\]

Subtracting (8) leaves the integral linear coefficient \(-(m+1)(m+2)L_{2m}\), in addition to the integral off-diagonal words. This proves (9).

The state \(u_2\) is zero in the vertex quotient and all ordinary modes are zero there. Consequently

\[
\boxed{Q_{m,2}=0\text{ on }\mathcal Q(L)\qquad(m\in\mathbb Z).}
\tag{11}
\]

More precisely, \(Q_{m,2}L\subseteq L\cap2N\): the opposite field of \(u_2/2\in N\) gives this bound for every mode of \(u_2\), and the ordinary words in (9) map \(L\) into \(4N\). The coordinate operator also preserves \(N\) by its integral adjoint.

Equation (11) controls a second layer of the actual coordinate action. It does not alone identify the fourth coefficients with modes of a conformal vector, or establish descent of a full projective coordinate-group action through a fourth Frobenius map.

## Fixed-mode torsion and the remaining scope

The previously computed integral coordinate state

\[
v_4=\left(\frac{L_{-2}^4}{24}
-\frac{L_{-4}L_{-2}^2}{4}
+\frac{L_{-4}^2}{8}-\frac{L_{-8}}4\right)\mathbf1
\tag{12}
\]

lies in \(Z_8\). Its norm is \(3n(4n+1)(6n+7)(12n+1)\), and all positive divided adjoints vanish after passage to (6). Hence it gives a unit-norm quasiprimary of new weight two when \(n\) is odd, independently of \(D\).

For positive odd \(t\), put \(a_t=T^{(16t)}v_4\). The earlier argument now applies to every model (3): in the literal fixed-mode quotient by \(C^{(-2)}(L)=\operatorname{span}_R\{a_{-2}b\}\),

\[
16R\subseteq\operatorname{Ann}_R[a_t]\subseteq4R,
\qquad \deg a_t=16t+8.
\tag{13}
\]

Each indicated grade surjects onto \(R/4R\) by the normalized pairing with \(a_t\). No exact annihilator or splitting is asserted. In particular this fixed-mode quotient is infinite over \(R\) for odd \(n\), even when the original target satisfies Lin–Pei divisibility.

There is also a limitation on choosing a different model. In the structural branch \(V_2=K\omega\), the same grade-two and grade-three scalar argument proves \(L_2=R\omega\) for every admissible model. Then (4)–(7) hold for every such model without changing it. If \(n\) is odd, (13) therefore excludes finite fixed-mode quotient for every admissible model in that branch. This is a conditional structural statement; no new odd-\(n\) example of that branch is claimed.

The result changes the role of the dyadic degeneration. Its existence and its infinite fixed-mode torsion cannot themselves contradict generic strong rationality. A proof of the selected divisor must retain nonvacuum extension and trace information, or establish a more selective relation. The fourth coefficient (12) now supplies the conformal vector of the residue quotient by the subsequent coordinate-covariance argument. The full modulus-four critical conclusion remains unproved.

## The earlier fourth-coefficient calculation

The earlier direct approach to conformal reconstruction sought the actual field identities

\[
(v_4)_3=T^{(4)},\qquad
(v_4)_7=\binom{L_0}{4},\qquad
(v_4)_{11}=L_1^{(4)}
\quad\text{on }\mathcal Q(L).
\tag{14}
\]

The middle operator is the new grading, since \(\binom{4h}{4}\equiv h\pmod2\). These identities, and the corresponding identities for every mode index, are now proved in the [all-mode coordinate comparison](quartic-frobenius-conformal.md#the-quartic-state-supplies-every-coordinate-mode). The following unrestricted reduction preserves the earlier direct PBW approach; no completion of that separate coefficient calculation is claimed here.

The length-four part of the normal-ordered field has coefficient \(1/\prod_i m_i!\) on a sorted PBW word with multiplicities \(m_i\). This follows by counting permutations in \((A+B_+)^4\) with the already fixed negative-positive ordering; commutators reduce PBW length. Except for a pure fourth power, the only length-four type with coefficient outside \(\tfrac12R\) is \(L_i^2L_j^2/4\), \(i\ne j\). The identity (8) gives

\[
\begin{aligned}
\frac{L_i^2L_j^2}{4}
={}&Q_{i,2}Q_{j,2}
-\frac{j+1}{2}Q_{i,2}L_{2j}
-\frac{i+1}{2}L_{2i}Q_{j,2}\\
&+\frac{(i+1)(j+1)}4L_{2i}L_{2j}.
\end{aligned}
\tag{15}
\]

The first three terms map \(L\) into \(2N\), using (5), the stronger bound after (11), and preservation of both lattices by the coordinate operators. Thus only the last quadratic term needs to be combined with lower-length commutators and derivative corrections from the field (12).

The direct coefficient lemma sought in that approach was concrete: for total Virasoro indices \(-4,0,4\), these lower-length terms would combine, after the repeated-pair rewrite, into operators mapping \(L\) into \(2N\), leaving respectively \(T^4/24\), \((H^4-6H^3+11H^2-6H)/24\), and \(L_1^4/24\). Each fixed PBW coefficient is a finite calculation. The two index blocks are Lie subalgebras, and at most four initial modes occur; the initial indices contributing to a final word lie between its smallest index and its largest index plus three. This finite bound for a specified word does not itself prove the statement for all words.

The pure grading polynomial itself can be determined without an index cutoff. On a Virasoro highest-weight vector of weight \(h\), the four terms in (12) have zero-mode scalars

\[
\begin{aligned}
o(v_4)={}&\frac{h(h+2)(h+4)(h+6)}{24}
-\frac{(3h+4)h(h+2)}4\\
&+\frac{3h(3h+4)}8-\frac{7h}4
=\binom h4.
\end{aligned}
\tag{16}
\]

For example, repeated negative modes give these four scalars by the ordinary highest-weight zero-mode relation: applying \(L_{-r}\) to a vacuum-Virasoro state of weight \(k\) multiplies its Zhu polynomial by \((-1)^r((r-1)h+k)\). It follows directly from the vacuum derivative relation and the Zhu product with \(\omega\). Equivalently, only the positive normal-order block can contribute a pure \(H\)-word; its at most four leaves have indices at least \(-1\) and sum zero, so each is at most three. Thus this part is an exact finite coefficient calculation for every \(h\). It fixes the middle normalization in (14), but does not remove the mixed-mode terms on a general state.

Vanishing of the first and second coordinate coefficients suggested a fourth-Frobenius description of the coordinate action. The full negative-coordinate action also required its central scalar correction and an actual state-field comparison. These steps are now supplied by the [integral fourth root](quartic-scalar-root.md) and the [conformal reconstruction](quartic-frobenius-conformal.md); neither follows from coefficient vanishing alone. Their conclusion concerns the residue quotient in characteristic two. The original characteristic-four quotient retains an additional coordinate layer and the selected quarter-phase remains unresolved.
