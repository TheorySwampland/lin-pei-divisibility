# The actual evaluator in Gauss and Steinberg relations

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note computes elementary creator-and-annihilator relations in the actual [determinant-twist linking order](determinant-twist-relative-order.md). Every return retains the nonunit \(h=d!\det B_P\). The Gauss relation compares determinant units congruent to one modulo this evaluator, and its energy-weighted logarithmic character is integral in every nilpotent-jet order.

Two explicit Dennis–Stein calculations delimit possible secondary replacements. An evaluator-scaled dual-number self-symbol is already zero, even in the specified nilpotent-relative \(K_2\). Also, a uniformly divided return trace cannot be a \(K_2\) regulator: the relevant symbol with second argument one is zero, while an actual trace-one return would have nonintegral prescribed value. Neither statement asserts vanishing of the whole relative \(K_2\) group.

## The physical order and its elementary operation

Retain the actual two sectors, their common physical order \(C\), and the determinant-state evaluator

\[
P_0=P,\qquad P_1=P\otimes\bigwedge^dP,
\qquad
\mathcal A=\mathcal L_h(C)=
\begin{pmatrix}C&hC\\ C&C\end{pmatrix},
\qquad h=d!\det B_P\ne0.
\tag{1}
\]

These are the actual coupled sectors from the preceding note, including its product-image and circle-witness premises. The rank \(d\) is positive and even. Their energy normalizations are

\[
\nu_0=\nu=n/12,
\qquad \nu_1=(d+1)\nu.
\tag{2}
\]

The standing conformal-line channel gives \(h\in d!12^dR\); in particular \(h\in4R\) and \(hR\) is properly contained in \(2R\). No step below replaces \(h\) by a unit.

For \(a,b\in C\), define actual finite-sector automorphisms

\[
U(a)=\begin{pmatrix}I&ha\\0&I\end{pmatrix},
\qquad
V(b)=\begin{pmatrix}I&0\\b&I\end{pmatrix}.
\tag{3}
\]

Their inverses are \(U(-a)\) and \(V(-b)\). Every off-diagonal entry is an established creator or annihilator composed with a physical corner operator. These are automorphisms of the finite actual sector sum, not claimed automorphisms of the entire tensor VOA.

The elements

\[
u=I+hab,\qquad v=I+hba
\tag{4}
\]

are units of \(C\). Indeed, their determinants on \(P\) are units of the local ring \(R\), and Cayley–Hamilton expresses their inverses as integral polynomials in the same operators. No completeness assumption is needed.

## The exact Gauss relation

Direct multiplication, using

\[
bu^{-1}=v^{-1}b,
\qquad u^{-1}a=av^{-1},
\qquad v^{-1}=I-hbu^{-1}a,
\tag{5}
\]

gives

\[
\boxed{
U(a)V(b)
=V(bu^{-1})
\begin{pmatrix}u&0\\0&v^{-1}\end{pmatrix}
U(u^{-1}a).
}
\tag{6}
\]

Equivalently the actual diagonal return is the four-arrow word

\[
\begin{pmatrix}u&0\\0&v^{-1}\end{pmatrix}
=V(-bu^{-1})U(a)V(b)U(-u^{-1}a).
\tag{7}
\]

All coefficients remain in the physical order. The ordinary commutator is likewise explicit:

\[
[U(a),V(b)]
=\begin{pmatrix}
I+hab+h^2abab&-h^2aba\\
hbab&I-hba
\end{pmatrix}.
\tag{8}
\]

Thus even its first diagonal crossed term is \(h\) times the physical composition. The higher return paths carry further evaluator factors.

Sylvester's integral determinant identity gives

\[
\boxed{\det_P(I+hab)=\det_P(I+hba).}
\tag{9}
\]

Hence (7) has ordinary total determinant one. This is a genuine physical evaluator relation with the original free rank \(d\), not a regular-module determinant of rank \(d^2\).

## The complete nilpotent-jet normalization

Replace \(a\) by \(za\) over any finite truncation \(R[z]/(z^{N+1})\), or work coefficientwise in \(R[[z]]\). Put

\[
F(z)=\det_P(I+hzab)=\det_P(I+hzba).
\tag{10}
\]

The two diagonal units in (7) have determinants \(F(z)\) and \(F(z)^{-1}\). Their energy-weighted logarithmic expression is therefore

\[
\begin{aligned}
\nu_0\log F(z)-\nu_1\log F(z)
&=-\nu d\log F(z)\\
&=-\nu d\sum_{j\ge1}
\frac{(-1)^{j+1}h^jz^j}{j}
\operatorname{Tr}_P((ab)^j).
\end{aligned}
\tag{11}
\]

This is a formal identity over \(K\); its integrality is a separate arithmetic calculation. Since \(h\in2R\),

\[
\frac{h^j}{j}\in hR\qquad(j\ge1).
\tag{12}
\]

To prove (12), write \(j=2^rj_0\) with \(j_0\) odd. Then \(r\le j-1\), so the \(j-1\) remaining factors of \(h\) absorb \(2^r\); the odd part is a unit. This proof also covers ramified dyadic DVRs.

The actual evaluator satisfies \(h\nu d\in R\). Equations (11)–(12) therefore show that every coefficient of (11) lies in \(R\). In fact the stronger \(h\nu_i\in R\) makes each corner logarithm integral separately. Thus all finite jet orders of this particular weighted determinant relation have zero image in \(K/R\).

The characteristic coefficients show where the signal was scaled:

\[
F(z)=1+hz\operatorname{Tr}(ab)
+h^2z^2c_2(ab)+\cdots.
\tag{13}
\]

The actual evaluator has not supplied an unscaled first or second characteristic coefficient. Extracting one by dividing by \(h\) or \(h^2\) would be an additional secondary normalization, not a consequence of (6).

## The conductor restriction on cross-arrow words

Use entrywise reduction modulo \(hC\). Its kernel in \(\mathcal A\) is the conductor ideal

\[
\mathcal J=h\operatorname{Mat}_2(C)\subseteq\mathcal A,
\qquad
\mathcal A/\mathcal J\cong
\begin{pmatrix}C/hC&0\\C/hC&C/hC\end{pmatrix}.
\tag{14}
\]

This is not the quotient \(\mathcal A/h\mathcal A\), whose upper-right module would be different.

Under (14), \(U(a)\) is the identity and \(V(b)\) is lower unipotent. Consequently every word generated by these actual cross-arrow operations has both diagonal entries congruent to the identity. The same remains true after conjugating the generators by independent corner units. Thus any diagonal unit obtained by such a word must satisfy

\[
u_0\equiv u_1\equiv I\pmod{hC}.
\tag{15}
\]

In particular this construction cannot supply an unscaled marked jet \(I+zI\), or a diagonal sign \(-I\), because neither \(zI\) nor \(2I\) lies in \(hC\) in the stated coefficient rings. The scalar criterion follows from \(C\subseteq\operatorname{End}_R(P)\): a scalar \((2/h)I\) preserves \(P\) only when \(2/h\in R\).

This restriction is for the specified cross-arrow subgroup and its corner-unit conjugates. It is not a classification of all units or all elementary relations after arbitrary stabilization.

## A legitimate Steinberg relation over the actual order

Stable elementary matrices over \(\mathcal A\) act on finite direct sums of the already constructed sector sum. With external indices \(1,2,3\), put

\[
p=\begin{pmatrix}0&ha\\0&0\end{pmatrix},
\qquad
q=\begin{pmatrix}0&0\\b&0\end{pmatrix}.
\tag{16}
\]

The usual elementary relation is then the exact identity

\[
\boxed{[x_{12}(p),x_{23}(q)]=x_{13}(pq)
=x_{13}(hab\,e_0),}
\tag{17}
\]

and the reverse corner has \(hba\,e_1\). Here \(e_i\) is the actual corner idempotent. Every matrix entry in (17) is a composition of actual operators. This stable relation still retains \(h\); it does not divide the evaluator.

The standard two-by-two torus lift used in a Dennis–Stein formula involves a Weyl word with an invertible upper off-diagonal parameter. Such a word is not an allowed arrow between these two physical sectors when \(h\) is a nonunit. Formula (7) is the legitimate actual Gauss lift. Identifying it with the standard unit-Weyl lift without an explicit comparison would replace the evaluator by a unit.

For the calculations below, this issue is avoided by using genuine external stabilization over \(\mathcal A\) and commuting coefficient subrings. The Dennis–Stein convention is the one in [Weibel, *The K-book*, III.5.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=234): \(\langle r,s\rangle\) is defined for commuting \(r,s\) with \(1-rs\) invertible. We use its three displayed absolute symbol identities. The passage to the specific relative group is justified by the split quotient below, rather than by a relative-presentation assertion. No presentation theorem for noncommutative \(\mathcal A\) is assumed.

## The evaluator-scaled dual-number symbol is zero

Let \(S\) be a commutative ring and \(B=S[\epsilon]/(\epsilon^2)\). Here \(K_2(B,(\epsilon))\) means homotopy-relative algebraic \(K\)-theory, the second homotopy group of the fiber of \(K(B)\to K(S)\). The quotient has the constant section \(S\to B\), so \(K_3(B)\to K_3(S)\) is split surjective. Its long exact sequence therefore identifies

\[
K_2(B,(\epsilon))\hookrightarrow K_2(B)
\quad\text{with image}\quad
\ker\bigl(K_2(B)\to K_2(S)\bigr).
\]

The symbols with both entries divisible by \(\epsilon\) reduce to zero and thus have unique relative lifts under this injection. We use the same notation for these lifts. The absolute Dennis–Stein identities then imply the corresponding relative equalities, including

\[
\langle\epsilon a,\epsilon b\rangle
=\langle\epsilon ab,\epsilon\rangle
=\langle\epsilon b,\epsilon a\rangle.
\tag{18}
\]

For the first equality use the product relation with \((r,s,t)=(\epsilon a,\epsilon,b)\); its other term has first entry zero. Additivity in each argument holds because every cubic correction in the addition relation vanishes. Antisymmetry then combines with (18) to give

\[
\boxed{2\langle\epsilon a,\epsilon b\rangle=0.}
\tag{19}
\]

If \(h=2h_0\), additivity and (19) yield

\[
\boxed{\langle h\epsilon a,\epsilon b\rangle=0
\quad\text{in }K_2(B,(\epsilon)).}
\tag{20}
\]

All these identities hold in the specified homotopy-relative group by the explicitly proved injection. The split quotient is essential to this justification; no injection for a general nonsplit quotient is inferred.

For any commuting actual operators, apply (20) in their commutative coefficient subring and then use functoriality into \(\mathcal A[\epsilon]/(\epsilon^2)\). The latter quotient onto \(\mathcal A\) also has a constant section, so the same homotopy-relative injection applies despite \(\mathcal A\) being noncommutative. In particular the actual corner idempotents give

\[
\boxed{
\langle h\epsilon e_i,\epsilon e_i\rangle=0
\quad\text{in }K_2(\mathcal A[\epsilon]/(\epsilon^2),(\epsilon)).
}
\tag{21}
\]

Thus this natural evaluator-scaled self-symbol cannot serve as a carrier of a nonzero selected marked Bockstein. Its zero value comes from the actual even evaluator and the symbol identities, not from an assertion that all relative \(K_2\) vanishes. Other symbols, noncommuting coefficient constructions, and comparisons retaining additional source data are not settled by (21).

## The uniformly divided return regulator is excluded

There is a separate exact constraint on a proposed regulator. For any \(r\) with \(1-r\) invertible, the Dennis–Stein product relation with both remaining arguments equal to one gives

\[
\langle r,1\rangle
=\langle r,1\rangle+\langle r,1\rangle,
\qquad\text{hence}\qquad
\boxed{\langle r,1\rangle=0.}
\tag{22}
\]

To apply this without a noncommutative hypothesis, take the commutative subring generated by \(r\) and \((1-r)^{-1}\), establish (22) there, and map its \(K_2\) to that of the actual linking order.

Choose \(r=\epsilon h a e_i\) in the dual-number extension, so the inverse is a finite polynomial. A homomorphism with the proposed uniformly divided evaluator rule

\[
\mathcal R_i\bigl(\langle\epsilon h a e_i,1_{\mathcal A}\rangle\bigr)
=\nu_i\operatorname{Tr}_P(a)\pmod R
\tag{23}
\]

cannot exist for all actual \(a\in C\). The circle witness supplies an actual rank-one product \(a=xy\) with trace one, while \(\nu_i\notin R\) for odd \(n\) and even \(d\). The left side of (23) is zero by (22), and its prescribed right side is nonzero.

This excludes precisely the uniform divided-return formula (23). It does not exclude every \(K_2\) regulator, nor prove the selected identity has zero phase. Restricting (23) only to \(a=I\) would already demand the desired equality \(\nu_i d=0\pmod R\); the actual trace-one relation explains why that selected demand cannot be replaced by an unrestricted evaluator axiom.

## The remaining secondary relation

The actual Gauss word (7), stable elementary relation (17), and nilpotent-relative calculation (21) are available with all physical evaluator factors retained. The energy shift from \(\nu\) to \(\nu_1\) is explicit in (11). Their ordinary weighted determinant data are integral, and the evident evaluator-scaled self-symbol is zero.

Therefore a successful secondary comparison must specify more than a torus factorization or a divided trace of a Dennis–Stein return. It must retain the original marked Bockstein and crossed trace through an additional relative source or determinant-functor coherence, without replacing the nonunit evaluator or imposing the false uniform rule (23). These calculations provide concrete relations for that task; they do not produce a new scalar carrier or prove Lin–Pei divisibility.
