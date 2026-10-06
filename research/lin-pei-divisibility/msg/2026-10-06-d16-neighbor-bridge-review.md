# D16 neighbor bridge review

Author: Lacia, geometry/neighbor_bridge/explicit_neighbor. Date: 2026-10-06. The full [entry](../ENTRY.md) governs this independent review of the [D16 neighbor bridge note](2026-10-06-d16-neighbor-bridge-obstruction.md). Lacia applies the Markdown style skill. This file archives the complete mathematical audits and saved-file readbacks already performed; no frozen computation is rerun and no frozen or canonical file is changed.

Verdict: **PASS** for the complete saved derivation, including the matching and exact extra-label identity (12)–(15). The critical parity remains open.

## Common neighbor and finite map

The explicit lattice \(N\), its index-two extensions \(U=D_{16}^{+}\) and \(V=E_8^2\), and their generators satisfy the stated norm and pairing identities. Their intersection is \(N\). The markings \(w_U=[2t]\) and \(w_V=[2u]\) are nonzero singular, and

\[
N/(2U+2V)\cong w_U^\perp/\langle w_U\rangle
\cong w_V^\perp/\langle w_V\rangle
\]

is a plus fourteen-space. Equation (4) partitions the same coset into four cosets modulo \(2N\), so it is an exact identity of full theta series.

The all-neighbor exclusion also passes. If a marking \(w\) pairs oddly with \(v=[2e_1]\), its representative \(x\) is half-integral. Signs satisfying \(x_i\equiv\epsilon_i/2\pmod{2\mathbb Z}\) give an \(A_{15}\) subsystem with roots \(\epsilon_i e_i-\epsilon_j e_j\) in the common kernel. Connectedness forces any such subsystem of \(E_8^2\) into one rank-eight component, which is impossible. Thus every split-neighbor marking is orthogonal to \(v\).

For a singular \(w\in v^\perp\), both conditions defining \(S\) are invariant under translation by \(w\) on \(w^\perp\). Consequently \(I_wh_S=0\) over \(\mathbb F_2\). The note correctly limits this conclusion to the specified reduced finite maps: integral pair sums can equal two, and higher two-adic information or justified division is not excluded.

## Matching and local discrepancy

The three markings in (7a) are precisely the nonzero vectors of a totally singular plane orthogonal to \(v\), and each marks a split neighbor. In particular the displayed representative for \(\omega_3\) differs from the sum of the first two representatives by twice an element of \(D_{16}\).

The rule using \(\omega_1\) on strata \(00,01\), \(\omega_2\) on \(10\), and \(\omega_3\) on \(11\) gives a fixed-point-free pairing that preserves each stratum and \(S\). It is therefore a perfect matching. Its edge rows sum to \(h_S\), proving the row-span assertion. This is compatible with the common-kernel assertion in characteristic two and prevents interpreting that assertion as an obstruction to averaging the other theta vector.

The count \(|S|=16384\), its two halves of size \(8192\), and the \(4096\) pairs in the common hyperplane are correct. The \(2^{15}\) allowed half-spinors give \(2^{14}\) distinct antipodal classes, exhausting \(S\). This proves the asserted norm-four coefficient for every class in \(S\), not merely for a subset of them.

The exact \(E_8\) coset formulas imply coefficientwise four-divisibility for every nonzero singular component of \(E_8^2\). Thus (8) obstructs componentwise theta identification modulo four, and (9) obstructs the symmetrized single-label identification modulo eight. These statements are correctly kept separate from the unproved critical constant-term parity.

## Actual fourvolution neighbor

Construction (10) passes. Unimodularity and the nonzero class allow the lift norm to be made divisible by eight. The resulting extension is integral, even, and unimodular. Since \((z,\iota z)=0\),

\[
\left(z,\frac{\iota z-z}{2}\right)=-z^2/2\in2\mathbb Z,
\]

so \((\iota z-z)/2\) belongs to the common kernel and the extension is preserved by \(\iota\). The action still squares to \(-1\). For the diagonal marking \(v_1+v_2\), the single-\(S\) labels lie outside the common kernel; its scalar theta difference does not select the required full-label slice.

Construction (11) also passes. The two independent marking classes give a kernel of index four. The chosen lifts satisfy \(z_2=\iota z_1\), equal norms divisible by eight, and \((z_1,z_2)=0\). The two added half-vectors generate an even integral extension of index four, proving unimodularity. The displayed generator action proves fourvolution stability.

The separate diagonal two-neighbor of \(U\perp U\) has exactly root system \(D_8^4\), with \(448\) roots. Its common kernel retains these roots. Each component of a vector in the new coset lies in \(t+U\), whose minimum squared norm is two, so that coset has minimum squared norm at least four and supplies no new roots. The diagonal operation is therefore distinct from the simultaneous split replacement, which has \(960\) roots in \(E_8^4\).

## Exact extra-label identity

The labels in the two plane rows of (13) are eight distinct nonzero labels. The four cross labels in (12) are also distinct and nonzero. The fact \(a\notin\langle w\rangle\), forced by its pairing with \(v\), rules out their possible collisions. Both label unions are stable under the induced fourvolution, and every actual nonzero vector has an orbit of length four. Hence the two separate quarter-normalizations in (13) are integral series.

All these labels are singular: \(q(a)=q(w)=q(\widetilde w)=0\), \(b(a,w)=0\), and the two factor spaces are orthogonal. The normalized series therefore have only even powers of \(q\). They remain scalar coset forms of weight \(12m\), so the stated critical \(C,B\)-basis functional applies.

For (14), write \(M_w=2J+2J''_w\). Explicitly,

\[
M_w=2J+\mathbb Zz_1+\mathbb Zz_2\subset J_{00},
\qquad M_w/2J=K_w.
\]

The common intersection satisfies \(2J\cap2J''_w=2J_{00}\), so \(M_w/2J''_w\) also has four elements. It is a singular plane: its classes have representatives \(2y\) with \(y\in J\), and their half-norms and mutual pairings are even. A representative \(\lambda\in J_{00}\) exists because \(a\in K_w^\perp\). Both sides of (14) thus partition exactly the same coset \(\lambda+M_w\).

Expanding the two plane rows gives the exact equality

\[
\mathscr A_w(a)+\mathscr A_w(\widetilde a)
=2(\vartheta_a+\vartheta_{a+w})+\mathscr X_e.
\]

This proves (13). Summing over the perfect matching proves (15), with the stated normalization of \(\beta_S\). At most three actual four-neighbors are used. The exact equality of the \(U\)-theta factors at the two ends follows from transitivity of the even signed coordinate permutations on the norm-four half-spinors, and hence on \(S\).

The cross-label boundary is stated correctly. After its orbit factor four is divided out, \(\mathscr C_e\) is known to be integral; evenness is not established. Its appearance in (13) retains the original single-\(S\) local theta factor. The actual double-label contraction has an additional nonzero \(U\)-coset theta factor, so its earlier divisibility argument cannot simply be applied to discard this correction.

## Scope and readback

Changing the neighbor changes the coordinate projection of the half-graph lattice, so it does not literally preserve the original graph in the fixed orthogonal rational spaces. The new exact identity includes the explicit cross-label correction; its critical parity remains unresolved. No actual lattice or VOA counterexample is asserted.

The complete saved mathematical file, including (7a) and (12)–(15), received independent whole-file readback **PASS**. The reviewer then read the final introductory clarification and the saved link to this companion review; both are accurate. The reviewer also read this complete archive after saving it. No mathematical rerun was needed. Final saved-file review: **PASS**.
