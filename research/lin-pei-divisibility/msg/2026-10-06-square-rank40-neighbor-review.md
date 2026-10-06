# Rank-forty neighbor review

Lacia independently reviewed the complete [candidate cancellation](2026-10-06-arithmetic-rank40-neighbor-cancellation.md), its [actual finite coupling](2026-10-06-even-fourth-finite-coupling.md), the [dual-theta gate](2026-10-06-arithmetic-even-dual-theta-gate.md), the [rank-sixteen exchange classification](2026-10-06-rank16-swap-review.md), and the frozen [Niemeier coset theorem](../work/niemeier-coset-parity.md). The full entry and fixed problem were read, and the Markdown style skill is applied. No lattice inventory or shell enumeration was run.

**Mathematical review: PASS.** The argument proves the required dual-shell congruence in the actual \(n=3,r=8,m=1\) branch. In particular, the auxiliary lattice is an actual even unimodular lattice, and the division by eight in the final Fourier calculation is termwise integral.

## Actual lattice

Write \(V=J/2J=H\perp E_1\perp E_2\), as in the candidate. The operator \(1+\iota\) on the rank-twenty-four lattice \(J\) has determinant \(2^{12}\). Since \((1+\iota)(1-\iota)=2\), its Smith factors are one or two. There are twelve of each, so \(N=1+\bar\iota\) has rank twelve on \(V\).

The actual rank-sixteen exchange makes the rank of \(N\) on \(E_1\perp E_2\) equal to eight. Thus its rank on \(H\) is four. Moreover,

\[
q(Nv)=q(v)+q(\bar\iota v)+b(v,\bar\iota v)=0.
\]

The last term vanishes because \(B(y,\iota y)=0\) over the lattice. Hence \(\Lambda=NH\) is totally singular of dimension four. The equality \(N^2=0\) makes it pointwise fixed by \(\bar\iota\).

The code \(\operatorname{graph}(f)\perp\Lambda\) is therefore totally singular of dimension twenty in \((P\perp J)/2(P\perp J)\). Its inverse image has index \(2^{20}\). Scaling that inverse image by \(1/\sqrt2\) yields a rank-forty lattice of determinant one; its norms are even because the code is totally singular. This is precisely the candidate's lattice \(T\).

The established dual formula gives

\[
\sqrt2Q^*
=\left\{(x,y)/\sqrt2:\bar y=f(\bar x)\right\}.
\]

Thus \(R=\sqrt2Q^*\) is exactly the \(h=0\) sublattice of \(T\). Every vector of \(T\setminus R\) has a uniquely determined \(h\in\Lambda\setminus\{0\}\). No extension of an arbitrary finite isometry is being inferred.

## Critical coefficient

At \(m=1\), the two theta series in the dual gate have the same constant term. Since \(\eta^{-24}=q^{-1}(1+24q+\cdots)\) has integral exponents, their critical difference is

\[
\operatorname{CT}\bigl(\eta^{-24}(\Theta_{Q^*}-\Theta_J)\bigr)
=\#R_4-|J_2|.
\]

The scaling is correct: norm two in \(Q^*\) becomes norm four in \(R=\sqrt2Q^*\). Possible half-integral exponents of \(\Theta_{Q^*}\) cannot contribute to this constant coefficient.

Every even unimodular rank-forty theta series lies in the two-dimensional space spanned by \(E_4^5\) and \(E_4^2\Delta\). Its coefficient of the second basis vector is \(|T_2|-1200\), an even integer. The norm-four coefficient is consequently

\[
586800+456(|T_2|-1200)\equiv0\pmod{16}.
\]

Here \(586800=5\cdot2160+10\cdot240^2\), and \(456=480-24\), so the numerical coefficients can be checked directly from \(E_4\) and \(\Delta\).

## Pure contribution

For \(x=0\), the relevant vectors have \(y^2=8\) and residue \(0\ne h\in\Lambda\). The frozen coset identity applies to all fifteen such nonzero singular classes:

\[
j_h(4)=R_h+48-24j_h(2).
\]

Antipodal pairing makes each \(j_h(2)\) even, so the last term is divisible by sixteen. The constant contribution \(15\cdot48=720\) is also divisible by sixteen. For every root, its character sum over \(\Lambda\setminus\{0\}\) is either fifteen or minus one, both minus one modulo sixteen. Hence the pure contribution is \(-|J_2|\) modulo sixteen.

## Mixed contribution

The low \(E_8\) counts used in the candidate are consistent with \(\Theta_{E_8}=E_4\). Each of the 120 anisotropic classes is a root class and has two roots; root transitivity then gives \(6720/120=56\) norm-six vectors in each. The norm-four geometry gives sixteen vectors in each represented nonzero singular class, and \(2160/16=135\) accounts for all 135 such classes. The zero class has minimum squared norm eight. Multiplying the two factor theta series gives exactly the candidate's coefficients \(2,16,4,56,32\).

For \(x^2=y^2=4\), the terms with coefficient sixteen vanish immediately modulo sixteen. The coefficient-four terms have both \(E\)-projections anisotropic. Their permitted \(y\)-set is \(\iota\)-stable, including its requirement \(h\ne0\), and every nonzero \(y\) has a four-element \(\iota\)-orbit. These terms also vanish modulo sixteen.

For \(x^2=6,y^2=2\), the coefficient-thirty-two terms vanish. Each coefficient-fifty-six term is multiplied by an even root count in its exponent-two coset; \(56\cdot2=112\) is divisible by sixteen.

For \(x^2=2,y^2=6\), \(\iota\) exchanges the two single-anisotropic projections. The contribution is \(4G\), with exactly the candidate's sum over \(a\in E_1\) anisotropic and \(0\ne h\in\Lambda\). Every \(h+a\) is anisotropic, so the frozen norm-six identity applies.

The final Fourier division can be written without any ambiguous rational reduction. Let

\[
A(v)=\sum_{a\in E_1,\ q(a)=1}(-1)^{b(a,v)},
\qquad
B(w)=\sum_{0\ne h\in\Lambda}(-1)^{b(h,w)}.
\]

The exact finite formulas are

\[
\frac{A(v)}8=-(-1)^{q(v)}+16\,\mathbf1_{v=0},
\qquad
B(w)=-1+16\,\mathbf1_{w\in\Lambda^\perp}.
\]

Thus \(A(v)/8\) is an integer for every root projection separately, and

\[
\frac{A(v)}8B(w)\equiv(-1)^{q(v)}\pmod4.
\]

The other terms in the norm-six identity, \(2\cdot120\cdot15\) and a multiple of four, vanish modulo four. Therefore

\[
G\equiv\sum_{\rho\in J_2}(-1)^{q_{E_1}(\bar\rho)}
=|J_2|-2\#\{\rho\in J_2:q_{E_1}(\bar\rho)=1\}
\equiv0\pmod4.
\]

The root number \(|J_2|=24h_J\) is divisible by four, and the selected root set is antipodally paired. No stronger root moment or incidence assertion is needed here. Hence \(4G\) is divisible by sixteen.

The remaining possibility \(x^2=8,y=0\) forces \(h=0\) by the orthogonal decomposition and is absent from \(T\setminus R\).

## Conclusion and scope

The reviewed calculations give

\[
\#(T\setminus R)_4\equiv-|J_2|\pmod{16},
\qquad
\#T_4\equiv0\pmod{16}.
\]

Consequently \(\#R_4\equiv|J_2|\pmod{16}\), which is precisely the dual-theta condition for the stated actual branch. The prior residue and transfer theorems then apply with their original hypotheses. This review does not claim a general higher-rank neighbor identity.

For clarity, the separate pure-\(A\) norm-six calculation discussed before this neighbor argument gives \(\#A_6\equiv24h_J\equiv8h_J\pmod{16}\), after its anisotropic-root correction is shown to vanish. It is that correction, not necessarily \(\#A_6\) itself, which is zero modulo sixteen.

## Saved-file readback

Lacia freshly read the complete assembled [rank-seventy-two theorem](../work/order-eight-even-rank72.md), including its result, compressed rank-sixteen classification, new modular derivation of the \(E_8\) coset counts, and final passage through the companion and residue theorem. **Final saved-file mathematical review: PASS.**

The result retains all hypotheses of the ordinary-lattice residue theorem, including a nonzero fixed lattice and the specified actual shifted lift. Its reduction of parameters is valid: \(s=12n-3r\ge r>0\) gives \(0<r\le3n\), while evenness gives \(8\mid r\). At \(n=3\), this forces \(r=8\) and \(m=1\). The stronger branch conclusion \(12\mid\dim W_3\) is exactly what the established residue criterion supplies.

The compressed rank-sixteen argument retains its essential steps. The rank-eight fixed lattice has no root. An involutive signed permutation of the \(D_{16}\) coordinates either has a two-cycle, which fixes a root, or has eight positive coordinates, which again fix a root. On an \(E_8\) factor, the generic vector must be chosen in the negative eigenspace, as the saved proof does; negating the involution then fixes a regular vector and hence its chamber. The absence of an \(E_8\) diagram symmetry forces that involution to be \(-1\). Preserving both factors would give fixed rank zero, so the ordinary exchange follows. The linked complete classification supplies the coordinate-axis reconstruction and final conjugacy.

The new low-coset derivation is also exact. Rank-eight coset theta functions have weight four for \(\Gamma_0(4)\), whose relevant basis is \(C^2,CB,B^2\). Their norm parity selects the odd basis element \(CB\) for an anisotropic class. For a nonzero singular class, the even basis element \(C^2\) is excluded by the zero constant coefficient, leaving \(B^2\). The opposite-cusp Poisson constant is \(2^{-8}\). The stated transformations of \(C\) and \(B\) give constants \(2^{-9}\) for \(CB\) and \(2^{-12}\) for \(B^2\). The resulting multipliers are exactly two and sixteen. Therefore the norm-six anisotropic count is \(2(4+24)=56\), and the zero class \(2E_8\) has no nonzero vector of squared norm two, four or six.

The saved proof retains the correct rank-forty coefficient, all four disjoint norm allocations, the termwise integral Fourier division, and the final sign in the dual-theta gate. Its modulo-sixteen conclusion combines with the already established factor three to give the needed modulo-forty-eight ordinary residue. No additional lattice decomposition, unproved extension, or enumeration has entered during assembly.

The beta_modular agent independently passed the complete saved proof and specifically rederived the opposite-cusp normalization. The glue_review agent independently passed the complete saved proof, its result scope, and the compressed rank-sixteen classification. Neither found an assembly correction.
