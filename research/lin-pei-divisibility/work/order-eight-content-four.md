# Order-eight orbifold with content-four minus lattice

The [completion theorem](order-eight-content-four-completion.md) now proves the seed condition below for every permitted input, including indecomposable seeds. Thus this entire branch has \(12\mid\dim W_n\) for every \(n\). The present note retains the exact sector criterion used in that proof.

## Result and scope

Let \(L\) be positive definite even unimodular of rank \(24n\), and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in(L^\nu)\otimes\mathbb Q,
\]

have actual order eight and type zero, with \(\nu\) of order eight. Write

\[
K=L^\nu,\quad N=L\cap\ker(\nu+1),\quad
F=L^{\nu^2},\quad Q=L^{\nu^4},\quad
S=L\cap\ker(\nu^2+1),
\]

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)},\qquad
Z_L=P_L(j),\quad P_L\in\mathbb Z[j].
\]

Assume \(K\ne0\), the full fixed lattice \(K\) has bilinear pairing content eight, and \(N\) has pairing content four. Put

\[
C_L=\operatorname{CT}(E_2Z_L).
\]

Then, for every \(n\),

\[
\boxed{
48\mid C_L,\qquad48\mid P_L(0),\qquad
12\mid\dim U_n,\qquad6\mid\dim W_n.
}
\tag{1}
\]

Thus Lin–Pei holds when \(n\) is even. For every \(n\), the exact criterion for the stronger divisor twelve is

\[
\boxed{
12\mid\dim W_n
\Longleftrightarrow24\mid\dim U_n
\Longleftrightarrow96\mid C_L
\Longleftrightarrow96\mid P_L(0).
}
\tag{2}
\]

Equivalently, the remaining parity is \(P_L(0)/48\bmod2\). This note does not assert that it always vanishes. It does not cover content eight of \(N\). The shift and the possible cancellation of a standard lift of order sixteen are retained.

Every nontrivially orthogonally decomposable seed satisfies the right side of (2). Thus every action in this theorem's family on such a seed has \(24\mid\dim U_n\) and \(12\mid\dim W_n\), even if \(\nu\) mixes the orthogonal factors.

## Structural input and exact phase

Write the eigenvalue multiplicities of \(\nu\) as \(r,t,s,s,u,u,u,u\), the last four belonging to the primitive eighth roots. The [fixed-lattice calculation](order-eight-fixed-lattice.md#setup-and-result) gives

\[
A_N\cong(\mathbb Z/8)^r\oplus(\mathbb Z/4)^a,
\qquad a>0,\qquad t=r+a.
\]

In its notation \(b=0\). With \(R=r+t=2r+a\), one has

\[
F=(J,4C),\qquad J\text{ integral unimodular},\qquad
A_F\cong(\mathbb Z/4)^R.
\tag{3}
\]

The mandatory glue for \(F\perp S\subset Q\) contains \(2A_F\). Since \(2A_F=A_F[2]\), its projection is exactly \(A_F[2]\), so

\[
\pi_FQ=F/2.
\tag{4}
\]

This holds for every fourth-twist defect, not just defect one.

Write \(K=(P,8C_K)\), and choose a characteristic vector \(\kappa\in P\) so that \(h=\kappa/16\) exactly. The [actual power phases](order-eight-fixed-lattice.md#exact-square-and-fourth-power-phase) are

\[
\psi_2(f)=e^{2\pi iB(\kappa/8,f)}\quad(f\in F),
\qquad
\psi_4(q)=e^{2\pi iB(z,q)}\quad(q\in Q),
\qquad z=\kappa/4.
\tag{5}
\]

Both characters take values in \(\{\pm1\}\), are invariant under \(\nu\), and are unchanged by negating their argument. Also \(\psi_6|_F=\psi_2\). No evenness of \(P\) or \(J\) is assumed.

The fourth-twist defect \(D_4\) is a power of two. The [defect-one collapse](order-eight-fixed-lattice.md#defect-one-boundary) would force \(a=0\), so here

\[
D_4\text{ is even}.
\tag{6}
\]

## Untwisted trace

Fix currents \(v,w\in N\), and set

\[
\mathcal A_j(\tau)
=\operatorname{Tr}_{V_L}g^jv_0w_0q^{L_0-n}
\qquad(j=0,2,4,6).
\]

The following divisibilities hold coefficientwise:

\[
\mathcal A_0\in16\mathbb Z((q)),\qquad
\mathcal A_2,\mathcal A_4,\mathcal A_6\in32\mathbb Z((q)).
\tag{7}
\]

For the identity trace, consider the weighted lattice theta series. A momentum \(\lambda\notin Q_{\mathbb R}\) with a nonzero \(N\)-component has a free orbit of size sixteen under \(\langle\nu,-1\rangle\). A nontrivial stabilizer under an even power, or negation times an even power, would either remove its primitive-eighth component or force its \(N\)-component to vanish. An odd power can fix such a momentum only if its \(N\)-component vanishes, and can negate it only if the momentum lies in \(N_{\mathbb R}\). The charge product and norm are constant on the orbit.

A lattice momentum in \(Q_{\mathbb R}\) belongs to \(Q\). By (3)–(4), both its \(N\)-charges are even. If it has a nonzero \(S\)-component and a nonzero \(N\)-charge product, its signed \(\nu\)-orbit has size eight, giving a contribution divisible by thirty-two. Finally, a momentum in \(F\) has both charges divisible by four; pairing it with its negative again gives thirty-two. These statements prove the first assertion of (7), after multiplying by the integral ordinary oscillator series.

The \(g^2\) and \(g^6\) insertions restrict momentum to \(F\). Both charges there are divisible by four, and the phase in (5) is unchanged under negation. Opposite momenta therefore make their weighted theta coefficients divisible by thirty-two. The \(g^4\) insertion restricts momentum to \(Q\); its phase is constant on every signed \(\nu\)-orbit, so the preceding \(Q\)-momentum argument again gives thirty-two.

All inserted oscillator series have integer coefficients. Explicitly, their denominators are

\[
\eta(\tau)^{R-2s}\eta(2\tau)^{2s-2u}\eta(4\tau)^{2u}
\quad\text{for }g^2,g^6,
\]

\[
\eta(\tau)^{R+2s-4u}\eta(2\tau)^{4u}
\quad\text{for }g^4.
\]

Negative exponents do not affect integrality of the resulting formal products. This proves the remaining assertions of (7) with the actual oscillator insertions.

Use the canonical order-four labels

\[
Y_{ab}=X_{2a,b}\oplus X_{2a,b+4}
\]

inside the order-eight theory. Since \(Y_{00}=(V_L)^{g^2}\), exact averaging gives

\[
\boxed{
\operatorname{Tr}_{Y_{00}}v_0w_0q^{L_0-n}
\equiv\frac{\mathcal A_0}{4}\pmod{8\mathbb Z((q))}.
}
\tag{8}
\]

In particular this trace is divisible by four. Equation (8) identifies the parity that is not removed by the untwisted projection.

## Primitive square-twist pair

The defect in each primitive \(g^2\)-twisted character is

\[
D_2=D_6=2^{s+u-R}.
\tag{9}
\]

Every charge-refined coefficient retains this factor. The selected sectors \(Y_{10}\) and \(Y_{30}\) are the entire integer-weight parts of the \(g^2\) and \(g^6\) modules. On each, the canonical action of \(g\) reverses both integral \(N\)-charges, giving a further factor two. Contragredience makes the traces on the two sectors equal. Hence

\[
\operatorname{Tr}_{Y_{10}\oplus Y_{30}}v_0w_0q^{L_0-n}
\in4D_2\mathbb Z((q)).
\tag{10}
\]

The stronger [even-form and module bounds](order-eight-even-fixed-form.md#module-bound-and-defect) give \(8\mid a\) and, for every \(n\),

\[
D_2\ge2^a\ge256,\qquad
D_4\ge2^{a/2}\ge16,\qquad
D\ge2^{3a/2}\ge4096,
\]

where \(D\) is the common odd-sector defect. These are powers of two, so the bounds are also divisibility statements. In particular (10) is divisible by eight for every \(n\). This all-\(n\) input strengthens the earlier odd-\(n\) bound obtained by applying the full-content-four order-four theorem to \(g^2\).

## Selected fourth-twist trace

Both fourth-twist integer sectors separately satisfy

\[
\boxed{
\operatorname{Tr}_{Y_{20}}v_0w_0q^{L_0-n},
\quad
\operatorname{Tr}_{Y_{22}}v_0w_0q^{L_0-n}
\in8\mathbb Z((q)).
}
\tag{11}
\]

First, (4) gives even \(N\)-charges on every momentum \(p\in(Q^*-z)\cap F_{\mathbb R}\). Indeed, choose \(q_v\in Q\) with \(\pi_Fq_v=v/2\). Its \(K\)-component is zero, so \(B(q_v,z)=0\), and

\[
B(v,p)=2B(q_v,p+z)\in2\mathbb Z.
\tag{12}
\]

To keep the projections exact, work in the actual holomorphic extension \(\Omega=V_L^{\operatorname{orb}(g^4)}\). Its automorphism \(a|_{X_{ij}}=\zeta_8^j\) acts on \(Q\)-momenta as \(\nu\). On the full integer-weight twisted part, \(a^2\) is an involution, and its two eigenspaces are \(Y_{20}\) and \(Y_{22}\).

At a fixed integer grade, let \(E_p\) be the full momentum space for \(p\). If \(p\notin F_{\mathbb R}\), the involution \(a^2\) exchanges \(E_p\) and \(E_{\nu^2p}\). Each of its two eigenspaces on their sum is a graph of the map \(a^2:E_p\to E_{\nu^2p}\); each therefore has dimension

\[
\dim E_p=D_4\,b_p,\qquad b_p\in\mathbb Z.
\]

This retains the full defect, rather than dividing it by two.

For nonzero \(N\)-charge product, the four signed \(\nu^2\)-orbit blocks \(\mathcal O,\nu\mathcal O,-\mathcal O,-\nu\mathcal O\) are distinct. The action of \(a\) identifies the first two. The invariant form pairs opposite blocks perfectly after either projection: the projectors \((1\pm a^2)/2\) are self-adjoint. Consequently each projected contribution from these four blocks is divisible by \(4D_4\), hence by eight using (6).

For \(p\in F_{\mathbb R}\), both charges are even by (12). The same projected bilinear pairing identifies the multiplicities at \(p\) and \(-p\), giving a contribution divisible by eight. Zero charge product contributes nothing. These two cases prove (11), with no assumption about the inserted action on an individual defect space.

## Critical-grade reduction

The canonical decomposition is \(U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30}\). Equations (8), (10), and (11) show coefficientwise four-divisibility of its current trace for every \(n\). Since the pairing ideal of \(N\) is \(4\mathbb Z\), the corrected current identity and Bézout's identity give \(12\mid d_U\), where \(d_U=\dim U_n\).

Similarly, (7) and the lattice current identity

\[
\operatorname{CT}\mathcal A_0=\frac{B(v,w)}{12}C_L
\]

give \(48\mid C_L\).

Choose \(v,w\in N\) with \(B(v,w)=4m\), \(m\) odd. For every \(n\), the primitive contribution in (10) and the selected fourth-twist contribution in (11) are divisible by eight. Equations (8) and the current identities for \(U\) and \(V_L\) therefore give

\[
4m\,\frac{d_U}{12}
\equiv\operatorname{Tr}_{U_n}v_0w_0
\equiv\frac14\operatorname{CT}\mathcal A_0
=4m\,\frac{C_L}{48}\pmod8.
\]

The omitted Eisenstein correction on \(U\) is divisible by eight. All displayed quotients are integers by the preceding divisibilities. Cancelling \(4m\) modulo eight proves

\[
\boxed{\frac{d_U}{12}\equiv\frac{C_L}{48}\pmod2.}
\tag{13}
\]

The [canonical tower](lattice-order-eight-defect.md#exact-intermediate-obstruction) gives

\[
2d_W\equiv d_U+3E\pmod{24},
\qquad E=\sum_{i\ {\rm odd}}\dim(X_{i0})_n.
\]

Full content eight gives \(4D\mid E\), hence \(4\mid E\) for every \(n\). Since \(12\mid d_U\), this proves \(6\mid d_W\), and hence Lin–Pei for even \(n\). The stronger defect bound above also gives \(8\mid E\) for every \(n\), so \(12\mid d_W\) is equivalent to \(24\mid d_U\) for every \(n\). Equation (13) gives the middle equivalence of (2).

## Polynomial correction

For every integral polynomial \(P\),

\[
\boxed{
\operatorname{CT}(E_2P(j))
\equiv P(0)+48[j]P\pmod{96}.
}
\tag{14}
\]

For a positive integer \(k\), the derivative identity \(j=E_4^3/\Delta\) gives

\[
\operatorname{CT}(E_2j^k)
=\operatorname{CT}\left(3\frac{\mathcal D E_4}{E_4}j^k\right),
\qquad \mathcal D=q\frac{d}{dq}.
\]

Now \(3\mathcal D E_4/E_4=720(\mathcal D E_4/240)/E_4\). Modulo two, \(\mathcal D E_4/240=\sum_{m\ge1}m\sigma_3(m)q^m\) is the sum over positive odd squares, which equals \(\Delta\bmod2\) by the Jacobi product identity for \(\eta^3\). Since \(E_4\equiv1\pmod2\), it follows that

\[
3\frac{\mathcal D E_4}{E_4}\equiv48\Delta\pmod{96}.
\]

Also \(\Delta j=E_4^3\equiv1\pmod2\). Thus

\[
\operatorname{CT}(E_2j^k)
\equiv48\operatorname{CT}(j^{k-1})\pmod{96}.
\]

Every positive power of \(j\) has even constant term: modulo two, \(j=q^{-1}f(q^8)\), so an odd power has no constant term, and Frobenius reduces the even-power case to the odd-power case. Therefore only \(k=1\) contributes forty-eight. The constant monomial contributes one, proving (14).

The [modulo-720 identity](gaussian-current-orbit.md#polynomial-constant), together with \(48\mid C_L\), gives \(48\mid P_L(0)\). For an actual even unimodular lattice of rank \(24n\), one also has

\[
\boxed{P_L(x)\equiv x^n\pmod2.}
\tag{15}
\]

Indeed opposite nonzero vectors give \(\Theta_L\equiv1\pmod2\), while \(E_4\equiv1\pmod2\). Thus

\[
P_L(j)=\frac{\Theta_L}{\Delta^n}
\equiv\Delta^{-n}\equiv j^n\pmod2.
\]

Substitution of \(j=q^{-1}+\cdots\) is injective on polynomials over \(\mathbb F_2\), since distinct degrees have distinct leading poles. This proves (15). In particular \([j]P_L\) is even unless \(n=1\).

The present family excludes \(n=1\): its reviewed structural bounds give \(a\ge8\), \(s,u\ge r+a\), and

\[
24n=2r+a+2s+4u\ge8r+7a\ge64.
\]

Therefore \(48[j]P_L\) vanishes modulo ninety-six here. Equation (14) reduces to \(C_L\equiv P_L(0)\pmod{96}\), proving the final equivalence in (2). The correction term in (14) remains necessary for general integral polynomials and for rank-24 lattice characters.

## Decomposable seed

Every nontrivial orthogonal decomposition \(L=L_1\perp\cdots\perp L_m\), with \(m\ge2\) and all factors nonzero, gives

\[
\boxed{96\mid P_L(0).}
\tag{16}
\]

Each factor is even unimodular because its positive integral determinant divides \(\det L=1\). The [reviewed factor-character argument](lattice-square-parity.md#decomposable-seed) writes

\[
Z_{L_i}=A^{\epsilon_i}P_i(j),\qquad
A=E_4/\eta^8,\quad A^3=j,\quad
\epsilon_i\in\{0,1,2\},\quad
\epsilon_i\equiv\operatorname{rank}(L_i)/8\pmod3.
\]

If some factor rank is not divisible by twenty-four, then \(\sum_i\epsilon_i\) is a positive multiple of three. The product character has a positive factor of \(j\), so \(P_L(0)=0\).

Otherwise every factor has rank divisible by twenty-four. The lattice constant-coefficient theorem gives \(24\mid P_i(0)\) for each factor, and therefore

\[
P_L(0)=\prod_iP_i(0)\in24^m\mathbb Z
\subset24^2\mathbb Z\subset96\mathbb Z.
\]

This proves (16) for every decomposable even unimodular seed of rank \(24n\). Applying (2) proves the stated orbifold corollary under the full-fixed-content-eight and minus-content-four hypotheses. The decomposition need not be preserved by the isometry.

## Review

The exact [polynomial check](order_eight_polynomial_check.py), run with `uv run python research/lin-pei-divisibility/work/order_eight_polynomial_check.py`, passes the constant-term congruence through degree 32 and the lattice-polynomial identities on 93 actual seed samples. The independent order_four_extension agent audited the code and imported lattice constructions and reran it successfully. The samples test these polynomial identities; no order-eight action on them is inferred.

The square_fixed_orbit_review agent independently passed the primitive-defect bound, the charge-refined primitive-pair factor, and the corrected polynomial congruence. The order_eight_square_current agent independently passed the selected fourth-twist eigenspace argument, then freshly reviewed and passed the whole note: signed orbits, exact phases and oscillator insertions, canonical projections, current factors, and polynomial correction. After the stronger structural note received its final independent pass, the same reviewer reread both notes and passed the extension of every equivalence in (2) to all \(n\). It separately passed the lattice-polynomial parity simplification (15), the exclusion of \(n=1\), and the decomposable-seed corollary (16). Source and local-link checks passed. The note is stable within its stated content-eight/content-four scope.
