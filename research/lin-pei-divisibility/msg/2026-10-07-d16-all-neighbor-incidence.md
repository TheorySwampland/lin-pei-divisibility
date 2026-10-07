# D16 all-neighbor incidence

The full [entry](../ENTRY.md) governs this continuation. The complete [neighbor bridge note](2026-10-06-d16-neighbor-bridge-obstruction.md) is a read-only input. Lacia applies the Markdown style skill. This note proves an exact finite incidence theorem and its consequence for the full theta identity; it uses no shell computation and changes no frozen or canonical file.

The average over all \(12870\) split-neighbor markings has odd degree \(6435\) on \(S\). Each cross label occurs once, so the fourvolution-orbit normalization supplies integrality but no additional factor two by incidence alone. A fixed pair of markings \(w,w+v\) already gives a perfect matching of \(S\), using only two split neighbors. These conclusions do not exclude an additional critical-coefficient identity or an argument at higher two-adic precision.

## Coordinate and marking

Write

\[
D_{16}=\{x\in\mathbb Z^{16}:\textstyle\sum_i x_i\in2\mathbb Z\},
\qquad s=(1/2)^{16},
\qquad U=D_{16}\cup(s+D_{16}).
\]

Then \(2U=2D_{16}\cup(\mathbf1+2D_{16})\). Let

\[
v=[2e_1],\qquad S=\{a\in U/2U:q(a)=0,\ b(v,a)=1\}.
\]

For an even-cardinality subset \(T\subset\{1,\ldots,16\}\), put \(a_T=[s-\mathbf1_T]\). These are the classes of the norm-four half-spinors. Two such representatives are congruent modulo \(2U\) exactly when their sign sets coincide or are complementary. They give \(2^{14}\) distinct classes. All belong to \(S\), and \(|S|=2^{14}\): on the affine hyperplane \(b(v,a)=1\), translation by \(v\) interchanges the two values of \(q\). Thus the sign-set description exhausts \(S\).

For an eight-element subset \(I\), choose an integer vector \(r\) supported on \(I\), with all its nonzero entries in \(\{1,-1\}\). Write

\[
w(I,\epsilon)=[r],\qquad
\epsilon=\#\{i:r_i=-1\}\pmod2.
\tag{1}
\]

The class depends only on \(I\) and \(\epsilon\). Indeed two choices with the same sign parity differ by twice an element of \(D_{16}\), whereas changing sign parity changes the class by \(v\). Directly from \(2U\),

\[
w(I,\epsilon)=w(I^c,\epsilon),\qquad
w(I,\epsilon+1)=w(I,\epsilon)+v.
\tag{2}
\]

Consequently these markings form a set \(W\) of size

\[
|W|=2\cdot\frac12\binom{16}{8}=12870.
\tag{3}
\]

Every marking in \(W\) is singular, is orthogonal to \(v\), and gives a neighbor isometric to \(E_8^2\). To see the last assertion, use an even number of coordinate sign changes to make the nonzero entries positive; if necessary, include one zero coordinate among the sign changes. Then permute coordinates to reach \((1^8,0^8)\), the explicit split marking of the frozen note.

These are all split-neighbor markings. The frozen \(A_{15}\) argument excludes half-integral markings. For an integer singular marking, its parity support has cardinality divisible by four and is identified with its complement. Support sizes zero and four retain respectively \(D_{16}\) or \(D_4\perp D_{12}\) in the common root kernel, so cannot give \(E_8^2\). The zero marking is not a neighbor marking. The remaining possibility is size eight, giving exactly (1).

## Incidence theorem

The coordinate pairing has the exact formula

\[
b(a_T,w(I,\epsilon))=|T\cap I|+\epsilon\pmod2.
\tag{4}
\]

Indeed \((s-\mathbf1_T,r)=\frac12\sum_i r_i-\sum_{i\in T}r_i\), and its parity is the displayed expression. The formula is unchanged by replacing \(T\) or \(I\) by its complement.

For each unordered support partition \(\{I,I^c\}\), exactly one lift bit \(\epsilon\) is incident with a fixed \(a_T\). Equivalently, (2) and \(b(v,a)=1\) show that \(w\mapsto w+v\) reverses the incidence condition. Hence

\[
\boxed{\#\{w\in W:b(a,w)=0\}=6435\qquad(a\in S).}
\tag{5}
\]

For fixed \(w\), the conditions \(b(v,a)=1\) and \(b(w,a)=0\) define an affine space of size \(2^{14}\). The vectors \(v,w\) are independent and orthogonal; translation by \(v\) preserves these two conditions and reverses \(q(a)\). Thus

\[
|S\cap w^\perp|=8192.
\tag{6}
\]

Translation by \(w\) preserves this set and has no fixed points, so it gives \(4096\) unordered edges \(e=\{a,a+w\}\). Let

\[
\mathcal I=\{(a,w)\in S\times W:b(a,w)=0\},
\qquad
\mathcal E=\{(w,\{a,a+w\}):(a,w)\in\mathcal I\}.
\]

The marking is retained in the definition of an edge. The counts are

\[
|\mathcal I|=105431040,\qquad |\mathcal E|=52715520.
\tag{7}
\]

## Full theta average

Retain the actual \(J\), its fourvolution \(\iota\), and the exchanged spaces \(E_1,E_2\) of the frozen note. Transport \(a,w\) into \(E_1\), and write \(\widetilde a=\bar\iota a\), \(\widetilde w=\bar\iota w\). All labels below have zero \(H\)-component. Write \(\vartheta_b=\vartheta_{J,b}\) and \(\beta_S=\frac12\sum_{a\in S}\vartheta_a\).

For \(e=(w,\{a,a+w\})\), use the exact forms \(\mathscr N_e,\mathscr C_e\) from equations (12)–(14) of the frozen note. In particular,

\[
\mathscr C_e=\frac14\left(
\vartheta_{a+\widetilde w}
+\vartheta_{a+w+\widetilde w}
+\vartheta_{\widetilde a+w}
+\vartheta_{\widetilde a+\widetilde w+w}
\right).
\tag{8}
\]

The edge identity and (5) give

\[
\boxed{6435\,\beta_S
=\sum_{e\in\mathcal E}(\mathscr N_e-\mathscr C_e).}
\tag{9}
\]

This is an identity of full integral coset forms. Each single \(S\)-label in \(E_1\) occurs in precisely \(6435\) edge rows; its exchanged label has the same multiplicity before the exchange equality is used.

Each cross label \(a+\widetilde w\), for \((a,w)\in\mathcal I\), occurs exactly once in the numerator sum \(\sum_e4\mathscr C_e\). The marking and endpoint are recovered uniquely from its two components. The exchanged labels also occur exactly once, and the two orientations are disjoint because \(S\cap W=\varnothing\). Therefore

\[
\boxed{
\begin{aligned}
\sum_{e\in\mathcal E}\mathscr C_e
&=\frac14\sum_{(a,w)\in\mathcal I}
\left(\vartheta_{a+\widetilde w}
+\vartheta_{\widetilde a+w}\right)\\
&=\sum_{(a,w)\in\mathcal I}
\frac{\vartheta_{a+\widetilde w}}2.
\end{aligned}
}
\tag{10}
\]

The last equality uses the actual fourvolution. Its orbit on a nonzero vector with label \(a+\widetilde w\) has two vectors in that coset and two in the exchanged coset. Consequently each term on the last line counts those actual four-element orbits, with multiplicity one. No orbit receives an additional even incidence multiplicity.

Thus incidence proves integrality of (10), but supplies no further factor two. This is a statement about the orbit-counting coefficients, not an assertion that an odd coefficient occurs for a particular actual lattice. Additional geometric or modular constraints on \(J\) could still force cancellation.

If the sum is indexed instead by every ordered endpoint \((a,w)\), each unordered edge occurs twice. Both sides of (9) double, and every cross label has multiplicity two. The left side is then \(12870\,\beta_S\), so reducing this doubled identity modulo two loses the target information. Dividing the duplicated identity by two recovers exactly (9), with its odd degree and its surviving correction.

## Two-neighbor matching

Fix \(w\in W\), and put \(w'=w+v\in W\). Partition \(S\) into \(b(a,w)=0\) and \(b(a,w)=1\). On the first part pair by \(a\mapsto a+w\); on the second part pair by \(a\mapsto a+w'\). The latter marking is orthogonal to \(a\), since \(b(a,w')=b(a,w)+1=0\).

Each translation preserves its own part and \(S\). Neither has a fixed point. Therefore the combined rule is a perfect matching of \(S\), using only the two split markings \(w,w+v\). Applying the frozen edge identity to this matching gives

\[
\boxed{\beta_S=\sum_{e\in\mathcal E_{\{w,w+v\}}}
(\mathscr N_e-\mathscr C_e),}
\tag{11}
\]

with at most two actual four-neighbors of \(J\). The set \(W\) is partitioned into \(6435\) such marking pairs, so (9) is the sum of these \(6435\) exact matching identities.

## Fixed-marking rectangle

For the explicit marking \(w=[(1^8,0^8)]\), use the common lattice \(N\) and the neighbor \(V=E_8\perp E_8\) from the frozen note. In each \(E_8/2E_8\), let \(r=[2e_1]\), with the coordinate understood within that factor, and define

\[
\mathcal R_r=\{x:q(x)=1,\ b(r,x)=1\},
\qquad
\mathcal T_r=\{x:q(x)=0,\ b(r,x)=1\}.
\tag{12}
\]

The \(128\) half-integral roots of \(E_8\) give \(64\) antipodal classes. They exhaust \(\mathcal R_r\): the affine hyperplane \(b(r,x)=1\) has \(128\) elements, and translation by \(r\) interchanges its two quadratic values. Hence

\[
|\mathcal R_r|=|\mathcal T_r|=64,\qquad
\mathcal T_r=\mathcal R_r+r.
\]

The condition \(a_T\in S\cap w^\perp\) says that the number of negative signs in the first block of eight coordinates is even. The second block also has even sign parity. Each block is therefore a half-integral \(E_8\) root. Its \(V/2V\)-label lies in

\[
\mathcal R_r\times\mathcal R_r.
\tag{13}
\]

Passing from an \(S\)-label to its \(w\)-partner reverses the signs of one block, modulo \(2U\). The two partners have the same \(V/2V\)-label. Conversely the independent antipodal identifications in the two \(E_8\) factors identify exactly those two \(U\)-classes, after the global antipodal identification in \(U\). Thus the \(4096\) edges for fixed \(w\) are in bijection with the \(64\times64\) rectangle (13).

The other label in the neighbor pair is obtained by adding \(w_V=(r,r)\), and lies in \(\mathcal T_r\times\mathcal T_r\). Therefore the full pair identity has the form

\[
\theta^U_a+\theta^U_{a+w}
=\theta^V_{(x,y)}
+\theta^V_{(x+r,y+r)},
\qquad (x,y)\in\mathcal R_r^2.
\tag{14}
\]

The two \(U\)-series are equal by signed-coordinate transitivity on \(S\). In the notation \(B,C,\mathcal A=CB\) of the [frozen rank-eight formulas](../work/order-eight-even-rank-eight.md#full-coset-theta-series), (14) consequently gives

\[
2\theta^U_a=(2\mathcal A)^2+(16B^2)^2
=4\mathcal A^2+256B^4.
\tag{15}
\]

The same description holds for every split marking after an isometry of \(U\). In particular, the finite rectangle consists of products of \(64\)-element affine anisotropic subsets, rather than the complete \(120\)-element anisotropic set in a plus eight-space. The identification (14) is exact; it does not itself establish the critical divisibility required of the associated \(J\)-coset rows.

## Cayley description

There is also a direct description of the endpoint graph. Let

\[
A=\{T\subset\{1,\ldots,16\}:|T|\text{ even}\}
/\langle\{1,\ldots,16\}\rangle,
\]

with addition given by symmetric difference. The map \([T]\mapsto a_T\) makes \(S\) a torsor for the elementary abelian group \(A\), of order \(2^{14}\). This is a group action through sign changes; it is not the restriction of vector addition in \(U/2U\) to \(S\).

For an eight-element support \(I\), the incident lift bit is \(\epsilon=|T\cap I|\pmod2\). The difference of the half-spinors with sign sets \(T\) and \(T\mathbin{\triangle}I\) represents exactly \(w(I,\epsilon)\). Thus the all-marking endpoint graph is the Cayley graph on \(A\) with connection set

\[
G=\{[I]:|I|=8\},\qquad |G|=6435.
\]

Write \(L_g\) for translation by \(g\) on functions on \(A\), and \(\mathsf A=\sum_{g\in G}L_g\) for the adjacency operator. The translations commute and each has square the identity. Over \(\mathbb F_2\), all off-diagonal terms in the square cancel in pairs, giving

\[
\boxed{\mathsf A^2=|G|\,1=1\quad\text{over }\mathbb F_2.}
\tag{16}
\]

This is another precise limit of the finite averaging argument: the adjacency average does not annihilate arbitrary parity data on \(S\).

## Scope and review

The all-marking sum, the two-marking matching, and the affine rectangle are exact finite and full-theta statements. They leave a correction whose actual fourvolution orbits have incidence multiplicity one. The argument establishes no extra factor two from incidence alone. The separate [Boolean moment theorem](../work/order-eight-even-d16-pair.md) subsequently proves the critical singular parity for arbitrary actual \(J\), using additional relations among the simultaneous signed theta series. This leaves the exact incidence statements unchanged and does not assert coefficientwise evenness of the correction itself.

The separate incidence child independently verified (5)–(10), including both total counts, the multiplicity-one cross labels, and the ordered-versus-unordered normalization. The author derived the coordinate description, two-marking matching, rectangle, and Cayley identity analytically, then read the complete saved file and the final clarification of notation. Author saved-file readback: **PASS**. The neighbor-bridge parent independently read and passed the complete saved proof, including all coordinate, normalization, rectangle, and Cayley claims. The geometry supervisor then independently read all sixteen numbered displays and the complete higher-neighbor companion, passing both without a mathematical correction in the [whole-proof review](geometry-d16-higher-neighbor-whole-review-2026-10-07.md). The neighbor-bridge parent read that complete saved review before recording this status. Final whole-proof and saved-file review: **PASS**. The proved incidence identities are frozen. The scope paragraph records the subsequent independent Boolean closure of the critical parity; no incidence or neighbor formula was changed.
