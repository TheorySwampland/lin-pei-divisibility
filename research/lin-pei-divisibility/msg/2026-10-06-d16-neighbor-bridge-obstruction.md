# D16 neighbor bridge obstruction

The full [entry](../ENTRY.md) governs this continuation of the [D16 pair prospect](root-d16-pair-cusp-prospect-2026-10-06.md). Lacia applies the Markdown style skill. The [rank-eight cusp theorem](../work/order-eight-even-rank-eight.md) and [exceptional-factor theorem](../work/order-eight-even-exceptional-factor.md) are read-only inputs. No frozen computation is rerun.

The actual rank-sixteen neighbors do supply an exact finite theta relation. It is a relation of pair sums on a fourteen-dimensional quotient, whose reduction modulo two loses the \(S\)-indicator. This loss persists when all neighbors isometric to \(E_8\perp E_8\) are used. Compatible fourvolution-stable neighbors of \(J\) exist, and the transfer includes the explicit cross-label correction below, whose critical parity is unresolved.

## Common neighbor

Put \(D_8=\{x\in\mathbb Z^8:\sum x_i\in2\mathbb Z\}\) and \(s=(1/2)^8\). In sixteen-dimensional Euclidean space define

\[
N=(D_8\perp D_8)\cup((s,s)+D_8\perp D_8),
\quad u=e_1+e_9,\quad t=(s,0).
\tag{1}
\]

Then

\[
U=D_{16}^{+}=N+\mathbb Zu,
\qquad V=E_8\perp E_8=N+\mathbb Zt.
\tag{2}
\]

Both extensions have index two, and \(u^2=t^2=2\), \((u,t)=1/2\). In particular \(N=U\cap V\). Define

\[
w_U=[2t]\in U/2U,\qquad w_V=[2u]\in V/2V.
\]

Both markings are nonzero singular. The common quotient is

\[
W=N/(2U+2V)
\cong w_U^\perp/\langle w_U\rangle
\cong w_V^\perp/\langle w_V\rangle.
\tag{3}
\]

Indeed \(N/2U=w_U^\perp\), and passing from \(2U\) to \(2U+2V=2U+\mathbb Z(2t)\) divides by \(w_U\). The other side is identical. Thus \(W\) is a plus fourteen-space.

For a lattice \(X\), let \(\theta^X_{[a]}\) denote the full theta series of \(a+2X\). For every \(\lambda\in N\),

\[
\boxed{
\theta^U_{[\lambda]}+\theta^U_{[\lambda+2t]}
=\theta^V_{[\lambda]}+\theta^V_{[\lambda+2u]}.
}
\tag{4}
\]

Both sides sum the four disjoint cosets of \(2N\) in \(\lambda+2U+2V\). This proves an identity of full theta series, without a truncation or scalar modular-form argument. It does not equate either pair of individual summands.

## Distinguished marking

Write

\[
v=[2e_1]\in U/2U,\qquad
S=\{a:q(a)=0,\ b(v,a)=1\}.
\tag{5}
\]

The marking \(v\) is different from the split-neighbor marking \(w_U=[(1^8,0^8)]\), and \(b(v,w_U)=0\).

The kernel of the character \(x\mapsto(-1)^{(2e_1,x)}\) on \(U\) is \(D_{16}\). The other even unimodular extension of this kernel is the opposite spinor extension \(D_{16}^{-}\), isometric to \(U\) by a sign change in one coordinate. Therefore the even neighbor marked by \(v\) does not replace \(U\) by \(E_8^2\).

More generally, every even neighbor of \(U\) that is isometric to \(E_8^2\) has a marking \(w\in v^\perp\). Here is a direct proof. Suppose instead that \(b(v,w)=1\), and choose a representative \(x\in U\) of \(w\). Then \(x\) is half-integral. Choose signs \(\epsilon_i\in\{1,-1\}\) so that \(x_i\equiv\epsilon_i/2\pmod{2\mathbb Z}\). The roots

\[
\epsilon_i e_i-\epsilon_j e_j\qquad(i\ne j)
\]

all pair evenly with \(x\). They form an \(A_{15}\) root subsystem in the common kernel \(U_w=\{z\in U:(x,z)\in2\mathbb Z\}\). Every neighbor through \(U_w\) retains these roots. An \(A_{15}\) root subsystem cannot occur in \(E_8\perp E_8\): its connected Dynkin diagram forces it into one orthogonal root component, of rank only eight. This proves the assertion.

## Common kernel of pair averaging

For any singular \(w\in U/2U\), define the finite pair-average map on functions with values in \(\mathbb F_2\) by

\[
(I_w h)([a])=h(a)+h(a+w),
\qquad a\in w^\perp,
\tag{6}
\]

where the target is the function space on \(w^\perp/\langle w\rangle\). Let \(h_S=\mathbf1_S\). If \(b(v,w)=0\), then for \(a\in w^\perp\),

\[
q(a+w)=q(a),\qquad b(v,a+w)=b(v,a).
\]

Consequently

\[
\boxed{I_w h_S=0.}
\tag{7}
\]

By the preceding section, (7) holds for every marking giving an \(E_8^2\) neighbor. Thus even the collection of all natural split-neighbor pair-average maps over \(\mathbb F_2\) is blind to the same nonzero vector \(h_S\). No assertion about an arbitrary vector-valued modular deformation is needed: this is an exact kernel in the finite maps themselves. Over the integers a pair average of \(h_S\) can equal two. The kernel argument does not exclude a future use of the exact identities at higher two-adic precision, followed by a justified division.

For the explicit \(w_U\) in (3), \(v,w_U\) span a totally singular plane. Each half of \(S\), cut out by \(b(w_U,a)=0\) or \(b(w_U,a)=1\), has \(8192\) elements. One can see this in hyperbolic coordinates containing that plane: after fixing \(b(v,a)=1\) and the value of \(b(w_U,a)\), the equation \(q(a)=0\) determines one remaining binary coordinate. The \(8192\) elements of \(S\cap w_U^\perp\) form \(4096\) pairs under \(a\mapsto a+w_U\). The other half lies outside the domain of the common-neighbor identity (4).

## Matching and the other theta vector

The common-kernel observation concerns information lost from the \(U\)-theta vector under pair averaging over \(\mathbb F_2\). It does not obstruct recovering a contraction from pair averages of the \(J\)-theta vector. In fact \(h_S\) also lies in the combined row span of three split-neighbor pair-average maps.

In \(U/2U\), take

\[
\omega_1=[(1^8,0^8)],\qquad
\omega_2=[(1^4,0^4,1^4,0^4)],\qquad
\omega_3=\omega_1+\omega_2.
\tag{7a}
\]

They are the three nonzero vectors of a totally singular plane orthogonal to \(v\). Every \(\omega_j\) marks an \(E_8^2\) neighbor. The first two are coordinate permutations of the explicit split marking. The third is congruent modulo \(2U\) to \((0^4,1^8,0^4)\): subtract twice the integral vector supported on the first four coordinates.

For \(a\in S\), write \((\alpha,\beta)=(b(a,\omega_1),b(a,\omega_2))\). Pair the strata \(00\) and \(01\) by adding \(\omega_1\), the stratum \(10\) by adding \(\omega_2\), and the stratum \(11\) by adding \(\omega_3\). In every case the chosen marking \(w\) obeys \(b(a,w)=0\). Adding \(w\) preserves the stratum because the plane is totally singular, and preserves \(S\) because \(b(v,w)=0\). This defines a perfect matching of \(S\).

Each edge \(\{a,a+w\}\) is a row of the map \(I_w\). Summing these rows gives \(h_S\), proving the row-span assertion. There is no contradiction with (7): the standard pairing on a function space over \(\mathbb F_2\) allows a subspace to meet its orthogonal complement.

## Local theta discrepancy

The exact \(E_8\) coset formulas in the [rank-eight theorem](../work/order-eight-even-rank-eight.md#full-coset-theta-series) imply that every nonzero singular component of \(V=E_8^2\) is divisible by four. The possibilities are a nonzero singular component in one factor, giving a factor sixteen, or two anisotropic components, giving a factor four; these exhaust the singular cases.

By contrast, every \(a\in S\) has exactly two norm-four vectors in its \(U\)-coset. Indeed a norm-four half-integral vector has all sixteen coordinates equal to \(\pm1/2\). Two such vectors are congruent modulo \(2U\) only when they coincide or are antipodes. There are \(2^{15}\) such vectors in \(U\), with an even number of negative coordinates, so they give \(2^{14}\) distinct antipodal classes. All lie in \(S\), exhausting its already established cardinality. Thus

\[
[q^2]\theta^U_a=2\quad(a\in S),
\qquad
4\mid\theta^V_c\quad(c\ne0,\ q(c)=0).
\tag{8}
\]

This is a finite exact obstruction to a proposed identity, not a shell test offered as proof of the all-\(m\) parity. In particular no quadratic isometry \(U/2U\to V/2V\) can identify their full theta vectors modulo four.

In the two swapped factors, the symmetrized single-label weight is \(2\theta^U_a\theta^U_0\). For every quadratic isometry \(\phi:U/2U\to V/2V\),

\[
[q^2](2\theta^U_a\theta^U_0)=4\pmod8,
\qquad
2\theta^V_{\phi(a)}\theta^V_0\equiv0\pmod8
\quad(a\in S).
\tag{9}
\]

The antipodal factor two in the corresponding \(J\)-coset sum leaves a possible multiple of eight rather than sixteen. This is exactly the precision at which the residual critical parity occurs. The pair sum (4) adds two terms of size \(2q^2\), and therefore loses the distinction in (8) modulo four.

## Actual neighbor of the fourvolution lattice

The preceding obstruction does not mean that compatible neighbors of \(J\) fail to exist. Suppose \(c\in J/2J\) is nonzero singular and fixed by \(\bar\iota\). Choose a lift \(z\in J\) with \(z^2\equiv0\pmod8\). Such a lift exists: starting from \(z^2\equiv0\pmod4\), replace \(z\) by \(z+2a\), and use unimodularity to prescribe \((z,a)\bmod2\). Put

\[
J_0=\{y\in J:(z,y)\in2\mathbb Z\},
\qquad
J'=J_0+\mathbb Z(z/2).
\tag{10}
\]

This is an actual even unimodular two-neighbor. Since \(\bar\iota c=c\), one has \((\iota z-z)/2\in J\), and

\[
\left(z,\frac{\iota z-z}{2}\right)=-z^2/2\in2\mathbb Z.
\]

Thus \(J_0\) and \(J'\) are \(\iota\)-stable, and the restricted action still squares to \(-1\).

In particular (10) applies to \(c=v_1+v_2\), where the actual fourvolution exchanges the two copies of \(v\). However every residual single-\(S\) label \(a\in E_1\) satisfies \(b(c,a)=1\), so its momenta lie outside \(J_0\). The scalar difference \(\Theta_J-\Theta_{J'}\) includes all excluded classes and the new half-integral coset. It does not isolate the simultaneous conditions that the \(H\) and \(E_2\) projections vanish and the \(E_1\) projection lies in \(S\).

A simultaneous split replacement uses instead the isotropic plane spanned by the images \(w_1,w_2\) of \(w_U\). Choose \(z_1\in J\) lifting \(w_1\), with \(z_1^2\equiv0\pmod8\), and put \(z_2=\iota z_1\). Then \((z_1,z_2)=0\), and

\[
J_{00}=\{y\in J:(z_1,y),(z_2,y)\in2\mathbb Z\},
\qquad
J''=J_{00}+\mathbb Z(z_1/2)+\mathbb Z(z_2/2)
\tag{11}
\]

is an even unimodular four-neighbor stable under \(\iota\). The common kernel has index four, the displayed integral isotropic extension also has index four, and \(\iota\) maps the two generators to the second generator and the negative of the first. This proves all claims in (11).

Replacing \(U\perp U\) only along the diagonal marking \(w_1+w_2\) is a different operation from replacing both factors. For the explicit marking \(w_U=(1^8,0^8)\), the diagonal two-neighbor has root system \(D_8^4\), hence \(448\) roots: the kernel retains these roots, and the new coset has squared norm at least four because each shifted \(U\)-factor has minimum squared norm two. It therefore is not \(E_8^4\), which has \(960\) roots.

## Exact extra-label term

The matching gives a precise full-theta identity, but passing to a fourvolution-stable neighbor creates an extra term. Write \(\vartheta_b=\vartheta_{J,b}\), and transport a matching edge \(e=\{a,a+w\}\) into \(E_1\). Put \(\widetilde a=\bar\iota a\), \(\widetilde w=\bar\iota w\), and \(K_w=\langle w,\widetilde w\rangle\). Define the plane average

\[
\mathscr A_w(a)=\sum_{k\in K_w}\vartheta_{a+k},
\]

and the explicit cross-label sum

\[
\begin{aligned}
\mathscr X_e={}&
\vartheta_{a+\widetilde w}
+\vartheta_{a+w+\widetilde w}\\
&+\vartheta_{\widetilde a+w}
+\vartheta_{\widetilde a+\widetilde w+w}.
\end{aligned}
\tag{12}
\]

Expansion of the two four-term plane averages, followed by the exact equality of exchanged coset theta series under \(\iota\), gives

\[
\boxed{
\frac{\vartheta_a+\vartheta_{a+w}}2
=\frac{\mathscr A_w(a)+\mathscr A_w(\widetilde a)}4
-\frac{\mathscr X_e}4.
}
\tag{13}
\]

Both numerators on the right are separately four-divisible as series. Their label sets are stable under \(\bar\iota\), contain no zero label, and are unions of distinct full \(J\)-cosets. The actual vectors therefore have free four-element \(\iota\)-orbits. In the cross-label sum, distinctness follows also from \(a\notin\langle w\rangle\), since \(b(v,a)=1\) and \(b(v,w)=0\).

The plane average transfers exactly to the actual four-neighbor \(J''_w\) of (11). Put \(M_w=2J+2J''_w\), and choose \(\lambda\in J_{00}\) representing \(a\). Then

\[
\mathscr A_w(a)
=\Theta_{\lambda+M_w}
=\sum_{d\in M_w/2J''_w}\vartheta_{J''_w,\lambda+d}.
\tag{14}
\]

Here \(M_w/2J\) is \(K_w\), and \(M_w/2J''_w\) is a singular plane in \(J''_w/2J''_w\). Both quotients have four elements. Thus (14) is an equality of full series obtained by partitioning exactly the same coset. The exchanged row transfers in the same way, since \(J''_w\) is \(\iota\)-stable.

Let \(\mathscr N_e\) be one fourth of the sum of the two transferred rows on the right of (14), and put \(\mathscr C_e=\mathscr X_e/4\). Both are integral even-index coset forms of weight \(12m\). Summing (13) over the matching proves the exact identity

\[
\boxed{\beta_S=\sum_e(\mathscr N_e-\mathscr C_e).}
\tag{15}
\]

At most three actual four-neighbors of \(J\) enter this formula, one for each marking in (7a). In particular the critical \(C,B\)-basis functional can be applied to (15) without a finite-shell truncation. It replaces the target by the sum of critical coefficients of the explicitly described neighbor rows and cross-label forms; it does not yet prove their combined parity.

The \(U\)-coset factors for the two ends of every matching edge are exactly equal. The signed coordinate permutations preserving \(D_{16}^{+}\) act transitively on its norm-four half-spinor vectors, and hence on \(S\). Thus their contribution to the original contraction is a common full series times \(\vartheta_a+\vartheta_{a+w}\), so using the matching here loses no \(U\)-theta information.

However \(\mathscr C_e\) is only known to be integral, not even. Its four-element orbit normalization has already used the available factor four. Although its labels have two nonzero components, it cannot be discarded by the original double-label argument: in (13) it carries the single-\(S\) local theta factor introduced while replacing the single-label row by a plane average. The actual double-label contraction instead carries an additional nonzero \(U\)-coset theta factor. This is the exact extra-label term left by the simultaneous neighbor construction.

## Remaining gate

The exact dual graph fixes the projection of \(Q^*\) onto each \(U\)-space to be \(U/2\). Replacing \(U\) by a distinct neighbor changes this projection. Thus the original half-graph lattice is not literally the half-graph lattice of the replaced factors in these fixed orthogonal rational spaces. The existence of (10) or (11) supplies no theta equality between these two different graphs.

A successful transfer could still prove a congruence for their critical constant terms. Equation (15) gives one exact version of its remaining gate: the neighbor-row and cross-label critical coefficients must have cancelling parity. No direct componentwise transfer follows from scalar equality of rank-sixteen theta series or from (4). A possible use of higher two-adic precision in the exact pair-sum identities remains unproved. The separate [root cusp proof](duality-d16-finite-fourier-cusp-2026-10-06.md) has removed the root contribution from the prospect's combined parity, so the unproved assertion remains

\[
b_{S,4m-2}\equiv0\pmod2
\qquad\text{for every odd }m\ge3.
\]

No counterexample to this assertion, to an actual lattice residue, or to the VOA conjecture is claimed.

## Review

A separate child independently derived (1)–(4), the count of the two halves of \(S\), and the local theta discrepancy (8)–(9). The child also independently audited the extension to all split-neighbor markings. The parent read the initial saved mathematical derivation and passed it. The author repaired the inline math delimiters, added the exhausting half-spinor count, and explicitly limited the common-kernel obstruction to pair averaging over \(\mathbb F_2\); that complete corrected file received independent saved-file PASS. The child then supplied the matching (7a), and the author derived the exact extra-label gate (12)–(15). The author freshly reread the complete expanded file, and the child independently read and passed it in full, including the actual-neighbor quotient, the distinct singular label sets, both quarter-normalizations, and the scope of the remaining parity. The complete audit is archived in the [independent saved-file review](2026-10-06-d16-neighbor-bridge-review.md). Local links, math delimiters, and whitespace checks pass. Final saved-file review: **PASS**.
