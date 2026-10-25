# Physical permutation coherence and the marked lift

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The [physical Clifford construction](physical-clifford-channel-coherence.md) glues the quadratic rank-two channels with exact triangle relations. This note makes their permutation coherence physical and explicit. Balanced ordinary mode words implement the fermionic permutation action, including its signs. Every permutation relation closes, and the marked square is preserved.

There is a sharper distinction between that invariant square and a chosen lift of the marked operator. For a full even channel block of rank at least six, no coherent change of the central lift can make the marked lift itself fixed by every channel permutation. This is an orientation obstruction, stronger than the selected arithmetic requirement; it persists even when the marked square is trivial. A separate actual determinant-channel return through the conformal reference has coefficient one, but its energy-shift defect is exactly the retained phase. It does not replace the nonunit vacuum evaluator.

## Actual occupation permutation

Use the same unimodular normalized-pairing block \(W\subseteq P=A_n\) of rank \(r\), with \(n\ge3\) odd, \(V_2=K\omega\), and bases

\[
S(w_i,p_j)=\delta_{ij},\qquad S=\nu B,\qquad\nu=n/12.
\tag{1}
\]

On \(Q_i=R\omega\oplus Rp_i\), the existing actual mode words \(c_i,a_i\) have

\[
c_i^2=a_i^2=0,
\qquad a_ic_i+c_ia_i=I.
\tag{2}
\]

Write \(N_i=c_ia_i\), \(P_i^0=a_ic_i\), and \(Z_i=I-2N_i\). On the actual tensor sector \(\mathscr Q=\bigotimes_iQ_i\), define for adjacent positions

\[
\begin{aligned}
S_i&=P_i^0P_{i+1}^0+N_iN_{i+1}
+c_ia_{i+1}+a_ic_{i+1},\\
\boxed{F_i}&=\boxed{(I-2N_iN_{i+1})S_i
=P_i^0P_{i+1}^0-N_iN_{i+1}
+c_ia_{i+1}+a_ic_{i+1}.}
\end{aligned}
\tag{3}
\]

Here products on different tensor factors commute. Every term is an actual integral ordinary mode word. The two mixed terms have opposite energy shifts, so (3) preserves conformal energy. The established state compression can represent these balanced words by actual zero modes through the common finite cutoff.

Let \(|x\rangle\), \(x\in\{0,1\}^r\), denote the tensor with \(\omega\) in unoccupied positions and \(p_i\) in occupied positions. Formula (3) gives

\[
\boxed{F_i|x\rangle=(-1)^{x_ix_{i+1}}|s_i x\rangle,}
\tag{4}
\]

where \(s_i=(i,i+1)\). Thus \(F_i^2=I\), distant \(F_i\)'s commute, and the two braid words have the same sign on every occupation vector. They define a genuine representation \(\sigma\mapsto F_\sigma\) of \(S_r\), with

\[
\boxed{
F_\sigma|x\rangle
=(-1)^{h_\sigma(x)}|\sigma x\rangle,
\qquad
h_\sigma(x)=
\sum_{\substack{i<j\\\sigma(i)>\sigma(j)}}x_i x_j.
}
\tag{5}
\]

These are occupation swaps implemented by the actual channel maps. The vectors \(p_i\) need not be equal, so a bare permutation of the VOA tensor factors would not in general preserve \(\mathscr Q\). Formula (3) avoids that mistaken identification. For a nonadjacent transposition one uses its Coxeter word in the \(F_i\); a plain two-site controlled sign would omit the intervening parity factors.

## Coherent action on the quadratic channel extension

Let

\[
\Gamma_i=Z_1\cdots Z_{i-1}(c_i+a_i)
\tag{6}
\]

be the actual Clifford operators. Directly on the two adjacent occupations, (3) interchanges \(\Gamma_i\) and \(\Gamma_{i+1}\); it fixes the other generators. Hence

\[
\boxed{F_\sigma\Gamma_iF_\sigma^{-1}=\Gamma_{\sigma(i)}.}
\tag{7}
\]

For an even binary label \(x\), write \(U_x\) for the descending ordered product of the occupied \(\Gamma_i\)'s, and put \(z=-I\). The actual multiplication law is

\[
U_xU_y=z^{c_D(x,y)}U_{x+y},
\qquad c_D(x,y)=\sum_{i<j}x_i y_j.
\tag{8}
\]

Reordering (7) gives the exact conjugation law

\[
\boxed{F_\sigma U_xF_\sigma^{-1}
=z^{h_\sigma(x)}U_{\sigma x}.}
\tag{9}
\]

The functions in (5) are explicit additive-bar homotopies:

\[
\delta h_\sigma(x,y)
=c_D(\sigma x,\sigma y)+c_D(x,y).
\tag{10}
\]

They have coherent composition, without an additional undetermined scalar:

\[
\boxed{h_{\sigma\tau}(x)
=h_\tau(x)+h_\sigma(\tau x).}
\tag{11}
\]

For each unordered pair of occupied positions, its orientation is reversed by the composite exactly when it is reversed in an odd number of the two steps. This proves (11); it also follows from the actual representation (5). Thus the local quadratic extension admits explicit physical permutation coherence, in addition to its triangle coherence.

The same cochain formula extends algebraically to all matrix labels by replacing \(x_ix_j\) in (5) with the principal minor \(x_{ii}x_{jj}+x_{ij}x_{ji}\). Its coboundary is the change of the full quadratic cocycle under permutation conjugation. The actual Clifford realization in this note is only asserted on the binary diagonal channel; this polynomial extension is not a native collision comparison for all matrix labels.

## The marked square is preserved

Suppose \(r\) is even. The block mark is

\[
\Omega_W=U_{\mathbf1}=\Gamma_r\cdots\Gamma_1,
\qquad\Omega_W^2=z^{r/2}.
\tag{12}
\]

Its image under (9) is

\[
\boxed{F_\sigma\Omega_WF_\sigma^{-1}
=z^{\epsilon(\sigma)}\Omega_W,}
\tag{13}
\]

where \(\epsilon(\sigma)\) is permutation parity. Its square is unchanged. With the prescribed central normalization \(z\mapsto2\nu\), that square still has value \(\nu r\pmod R\). For \(W=P\), this is the original selected value \(\nu d\).

When \(r\equiv2\pmod4\), an odd permutation sends the order-four lift \(\Omega_W\) to its inverse. It does not kill the Bockstein or change the selected square. When \(r\equiv0\pmod4\), it exchanges two lifts of an order-two mark even though the selected square is already trivial. Thus requiring one lift to be fixed is a strictly stronger condition than retaining the arithmetic phase.

The total energy is \(H=2rI+(n-2)\sum_iN_i\). Each \(F_\sigma\) commutes with it. In contrast, \(\Omega_W\) reflects energy as recorded in the Clifford note. This separates the actual energy-preserving coherence operation from the energy-changing marked lift.

## A sharp obstruction to a fixed equivariant lift

There is a precise limit on modifying (9). Work first with the binary even-parity label space

\[
V_r=\{x\in\mathbb F_2^r:\textstyle\sum_i x_i=0\}.
\tag{14}
\]

An automorphism of its quadratic central extension covering \(\sigma\) and fixing the normalized center has correction cochain \(h_\sigma+\ell_\sigma\), where \(\ell_\sigma:V_r\to k\) is additive. Indeed, the difference of two correction cochains has zero bar coboundary. Coherent composition requires the family \(\ell_\sigma\) to be a permutation-group one-cocycle with values in

\[
M=\operatorname{Hom}_{\mathbb F_2}(V_r,k)
\cong k^r/k\mathbf1.
\tag{15}
\]

Because \(r\) is even, evaluation at the full block label \(\mathbf1\) is well defined on this quotient: it is the sum of the coordinates. Fixing the chosen lift in (12) would require

\[
\boxed{\ell_\sigma(\mathbf1)=\epsilon(\sigma).}
\tag{16}
\]

**Proposition.** For even \(r\ge6\), no coherent family satisfies (16).

Here is an elementary proof valid over the general characteristic-two coefficient ring \(k\). Represent the one-cocycle value of a transposition \(s=(1,2)\) by a vector \(a_s\in k^r\), modulo constant vectors. The relation \(s^2=1\) says that \((1+s)a_s\) is constant. Its support lies in positions \(1,2\); since \(r>2\), the constant is zero. Thus the first two coordinates of \(a_s\) agree.

For any disjoint transposition \(t=(j,k)\), commutation gives

\[
(1+t)a_s=(1+s)a_t\quad\text{modulo }k\mathbf1.
\tag{17}
\]

The difference is supported on at most four positions. Since \(r\ge6\), its constant representative is again zero. The two sides have disjoint support, so each is zero. Therefore all coordinates of \(a_s\) outside positions \(1,2\) agree with one another. Its coordinate sum has the form

\[
2a+(r-2)b=0.
\tag{18}
\]

Thus \(\ell_s(\mathbf1)=0\), contrary to (16) for a transposition. This proves the proposition without a classification of group extensions.

The proposition concerns every ordinary coherent action on this central extension covering the channel permutations and fixing its normalized center, not only corrections chosen by a linear evaluator on the physical order. It applies to a fixed lift of the full block mark. For a proper block, it is not automatically an obstruction to fixing the original full critical mark by corrections using the complementary sector.

There is also an explicit higher description of the obstruction. Choose a functional \(\lambda\in M\) with \(\lambda(\mathbf1)=1\), for example the first diagonal coordinate, and modify each individual lift by \(\epsilon(\sigma)\lambda\). Every modified individual lift fixes the mark. Its composition defect is the additive functional

\[
\boxed{k(\sigma,\tau)(x)
=\epsilon(\sigma)\bigl(\lambda(\tau x)+\lambda(x)\bigr).}
\tag{19}
\]

It vanishes on \(\mathbf1\) and is a group two-cocycle in the kernel \(M_0\) of evaluation at \(\mathbf1\). It is the connecting image of the sign character for

\[
0\longrightarrow M_0\longrightarrow M
\xrightarrow{\operatorname{ev}_{\mathbf1}}k\longrightarrow0.
\tag{20}
\]

The proposition proves this particular class is nonzero for even \(r\ge6\). Thus strictifying those individually marked lifts requires retaining a definite higher correction. This class is not the selected Lin–Pei phase: the obstruction exists also when \(4\mid r\). The phase-preserving action (9) already exists and remains the appropriate weaker datum.

## An actual determinant return through the conformal reference

The same channel operators give a useful additional comparison, with a different reference from the vacuum evaluator. Let

\[
L_\omega=R\omega^{\otimes r},\qquad
L_{\det}=R\ell,\qquad
\ell=\sum_{\pi\in S_r}\operatorname{sgn}(\pi)
p_{\pi(1)}\otimes\cdots\otimes p_{\pi(r)}.
\tag{21}
\]

Use common-cutoff grade projectors in every factor, and let \(c_p\) and \(a_w\) denote the actual operators with
\(c_p\omega=p\) and \(a_wp=S(w,p)\omega\).
The finite actual maps

\[
\mathcal C=
\sum_{\pi\in S_r}\operatorname{sgn}(\pi)
c_{p_{\pi(1)}}\otimes\cdots\otimes c_{p_{\pi(r)}},
\qquad
\mathcal A=a_{w_1}\otimes\cdots\otimes a_{w_r}
\tag{22}
\]

satisfy

\[
\boxed{\mathcal C\omega^{\otimes r}=\ell,
\qquad \mathcal A\ell=\omega^{\otimes r},
\qquad
\mathcal A\mathcal C=I_{L_\omega},\quad
\mathcal C\mathcal A=I_{L_{\det}}.}
\tag{23}
\]

For the second equality only the identity permutation survives, because of (1). No factorial is divided. The input projectors make \(\mathcal C\) vanish on the determinant sector and \(\mathcal A\) vanish on the conformal reference sector, so the two-line direct sum is preserved without an omitted higher-grade excursion. Through the total cutoff \(nr\), the two products are actual rank-one projections on their indicated grades.

This unit return does not replace the old determinant evaluator \(h=r!\det B_W\). That evaluator starts from the VOA vacuum and uses the opposite of the determinant state. Formula (23) starts from \(\omega^{\otimes r}\) and uses the separately normalized conformal annihilation words. The vacuum-to-conformal comparison still has nonunit return \(B(\omega,\omega)^r=(12n)^r\). In particular the original same-state opposite norm remains exactly \(h\); no dual-vacuum identification or inversion of \(h\) has occurred.

The two reference energies are \(2r\) and \(nr\). The actual commutator therefore has the once-weighted trace

\[
\boxed{
\frac1{12}\operatorname{Tr}
\bigl(H[\mathcal C,\mathcal A]\bigr)
=\frac{r(n-2)}{12}
=\nu r\pmod R
\quad(r\text{ even}).
}
\tag{24}
\]

Its ordinary trace is zero. The last equality uses \(r/6\in R\) for even \(r\). Thus the conformal-reference unit return retains exactly the energy-shift phase; cyclicity of an unweighted trace does not annihilate it. For \(W=P\), (24) is the selected value \(\nu d\). For a rank-two subblock it is a concrete nonzero half-value even when the full critical rank satisfies divisibility.

The actual relation (23) therefore supplies coherent transport with unit coefficient on a new reference, but any argument setting its weighted commutator trace to zero would discard the explicit correction (24). It is not an arithmetic cancellation.

## The remaining native coherence

The rank-two channels now have actual triangle, permutation and higher composition coherence on the binary diagonal subsystem. The scalar corrections and their behavior on the marked lift are explicit. No associativity or permutation coherence forces the marked square to vanish: the construction preserves it, and the conformal-reference return (23) has precisely its energy defect.

A full native collision comparison still has to cover general state labels and compare the original current source, energy normalization and reference object. It cannot replace that work by choosing a fixed equivariant lift, by treating the conformal reference as the vacuum, or by discarding the weighted commutator (24). These results supply physical coherence and a precise additional orientation obstruction; they do not establish either critical divisibility bit universally.
