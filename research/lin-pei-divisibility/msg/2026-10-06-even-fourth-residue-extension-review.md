# Even fourth-sector residue review

Lacia independently audited the [proposed ordinary-lattice residue](2026-10-06-arithmetic-even-fourth-residue.md), and delegated a separate review of the selected fourth sector and its oscillator quotient. The proposed congruence is correct:

\[
\boxed{2\dim U_n\equiv C_L+C_J\pmod{48}.}
\tag{1}
\]

The proof below retains the actual selected sectors. It does not assert that \(C_L+C_J\) is divisible by 48.

## Lattice and fixed phase

Use the proposal's notation \(A=L\cap\ker(\nu^2+1)\), \(F=L^{\nu^2}\), and \(Q=L^{\nu^4}\). At zero glue and fourth defect one, the second graph has

\[
A_A\cong(\mathbb Z/4)^{2r},\qquad
H_A=2A_A,\qquad \pi_FQ=F/2.
\]

The inverse image of \(H_A\) in \(A^*\) is exactly \(J=A+2A^*\), so \(\pi_AQ=J\). Because \(F=2P_F\) with \(P_F\) even unimodular, all vectors in \(F/2\) have even norm. The anti-isometry in the graph makes \(H_A\) isotropic for the discriminant quadratic form. Hence \(J\) is even. Its index over \(A\) is \(2^{2r}\), which cancels \(\det A=2^{4r}\), so \(J\) is unimodular. Dualizing the projection identity gives

\[
Q^*\cap A_{\mathbb Q}=(\pi_AQ)^*=J.
\tag{2}
\]

Even unimodularity of \(P\) implies \(8\mid r\). The defect-one equation gives \(s=12n-3r\), so \(\operatorname{rank}J=2s=24m\), where \(m=n-r/4\) is odd. The established bound \(s\ge r>0\) makes \(m\) positive. The lattice \(J\) is stable under \(\nu\), with \(\nu^2=-1\) on it.

The actual fourth shift also matters. Write \(h=w/16\), with \(w=2k\in2K\). The [reviewed projection and phase](../work/order-eight-even-fixed-form.md#projection-and-exact-phase) gives \(B(K,Q)\subset2\mathbb Z\) and fourth fixed phase \(e^{2\pi iB(w/4,q)}\). Thus \(z=w/4=k/2\in Q^*\), and the full fourth-twisted momentum set is

\[
Q^*-z=Q^*.
\tag{3}
\]

Its pure \(A\)-slice is precisely \(J\), not a shifted coset of \(J\). In particular this full momentum set is stable under \(\nu\) and negation.

## Quadratic insertion

Use the exact binary projector and its symmetrization from the [odd zero-glue theorem](../work/order-eight-odd-zero-glue.md#exact-quadratic-operator):

\[
S=E+\nu E\nu^{-1},\qquad
\operatorname{Tr}S=4,\qquad S\nu=\nu S,
\qquad q_S(p)=\tfrac12B(p,Sp)\in\mathbb Z_{(2)}
\quad(p\in A^*).
\]

These facts do not require fourth defect at least four. The nonzero unimodular local fourth-root summand needed for \(E\) follows from \(s-r\equiv12n\pmod{16}\). Put \(\sigma=g^2\), and write the actual order-four orbifold as

\[
U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30}.
\]

The critical trace identity is \(\operatorname{Tr}_{U_n}o(a_S)=\dim U_n/6\). Write \(M_X\) for the ordinary momentum insertion of \(q_S\) in the character of an even unimodular lattice \(X\), using the restriction of the same operator when \(X=J\). The [ordinary moment identity](../work/order-eight-complement-glue.md#seed-constant) gives

\[
\operatorname{CT}M_L=C_L/6,
\qquad \operatorname{CT}M_J=C_J/6.
\tag{4}
\]

## Untwisted and primitive contribution

For the seed twines with insertions \(g^j\), let \(M_j\) denote their momentum contributions. Since \(S\) kills \(F\), \(M_2=M_6=0\). A nonzero weighted momentum outside \(Q\) has nonzero fourth- and eighth-root components, hence a signed \(\nu\)-orbit of size sixteen. On \(Q\), the actual fourth phase is one, and each nonzero weighted \(\nu\)-orbit has size four. The quotient of fourth and ordinary oscillator factors is congruent to one modulo eight. These are the same [reviewed momentum estimates](../work/order-eight-odd-zero-glue.md#untwisted-momentum), without requiring \(48\mid C_L\). They give \(M_4\equiv M_0\pmod{16}\), and therefore

\[
\operatorname{CT}\frac{M_0+M_2+M_4+M_6}{4}
\equiv C_L/12\pmod{4\mathbb Z_{(2)}}.
\]

The [untwisted oscillator average](../work/order-eight-odd-zero-glue.md#untwisted-oscillator) is four-divisible coefficientwise. Thus

\[
\operatorname{Tr}_{(Y_{00})_n}o(a_S)
\equiv C_L/12\pmod{4\mathbb Z_{(2)}}.
\tag{5}
\]

In each primitive \(\sigma\)-twisted module the momentum contribution vanishes, and the full insertion is

\[
H\bigl(\tfrac14+2\mathcal A(q^{1/2})-4\mathcal A(q)\bigr),
\qquad \mathcal A(q)=\sum_{k\ge1}\frac{kq^k}{1-q^k}.
\]

The defect \(D_2\ge16\) makes this four-divisible. The primitive canonical sector is its whole integer-weight part. Therefore \(Y_{10}\) and \(Y_{30}\) contribute zero modulo four.

This clarifies one sentence in the proposal: the defect bound applies to the primitive \(g^2\)- and \(g^6\)-twisted sectors. It does not supply a multiplicity bound for the untwisted twines with those insertions; their momentum terms vanish and their oscillator terms enter (5).

## Selected fourth momentum

Work at the integer critical grade \(n\). For \(p\in Q^*\), the dimension of its full fourth-twisted momentum block is

\[
d(p)=D_4\,a\bigl(n-\rho_4-p^2/2\bigr),
\]

where \(a\) is the common oscillator multiplicity and \(D_4=1\). In particular \(d(p)\) depends only on the norm of \(p\).

If \(p_A\ne0\), the canonical \(\sigma\)-action exchanges the two momentum blocks at \(p\) and \(\nu^2p\). Its square is one on the integer-weight part. Its selected \(+1\)-eigenspace on this pair therefore has exactly dimension \(d(p)\), independently of the intertwiner phases. The momentum insertion is the common scalar \(q_S(p)\).

If also \(p_F\ne0\), the signed \(\nu\)-orbit has eight elements. Indeed its \(\nu\)-orbit has length four, and negating its nonzero \(A\)-component requires an exponent congruent to two modulo four, which leaves the nonzero \(F\)-component fixed. Negation is consequently outside that orbit. The eight elements split into four exchanged \(\sigma\)-pairs, all with the same norm and quadratic weight. Their selected momentum contribution is

\[
4d(p)q_S(p)\in4\mathbb Z_{(2)}.
\tag{6}
\]

This argument needs no antipodal lift or bilinear-form normalization on the selected module. Individual \(A\)-momentum blocks are not subspaces of \(Y_{20}\); the exchanged pairs are the appropriate spaces to project.

The remaining nonzero weighted momenta have \(p_F=0\), hence lie in \(J\) by (2)–(3). Here \(\nu^2p=-p\), so the same exchanged-pair calculation makes the selected momentum insertion exactly one half of the full pure-\(J\) insertion at grade \(n\). The zero momentum has quadratic weight zero. The half-projection assertion concerns integer grades; it is not asserted for every coefficient of the full fractional character.

## Fourth oscillator and constant term

The \(A\)-oscillators have integer modes and zero vacuum contribution. At each oscillator multidegree, \(\sigma\) acts on them by the scalar \((-1)^{\sum k_j}\). The trace of the derivation induced by \(S\) on any nonconstant symmetric power is an integer multiple of \(\operatorname{Tr}S=4\). The selected trace tensors this with the dimension of an actual complementary eigenspace. Hence the complete selected oscillator insertion is four-divisible, including the zero-momentum sector.

The full fourth oscillator factor relative to the ordinary \(J\) oscillator factor is exactly

\[
\frac{O_{\mathrm{tw}}}{\eta(\tau)^{-2s}}
=\frac{\eta(\tau)^{2r}}{\eta(\tau/2)^{4r}}
=\theta_4(\tau)^{-2r}
\equiv1\pmod{32\mathbb Z[[q^{1/2}]]}.
\tag{7}
\]

Here \(8\mid r\); raising a series of the form \(1+2f\) to an exponent divisible by sixteen gives the stated congruence, also for the negative exponent. The leading power agrees exactly: \(\rho_4-n=r/4-n=-m\). Consequently the pure-\(J\) contribution at the critical grade is

\[
\tfrac12\operatorname{CT}\bigl(M_J\theta_4^{-2r}\bigr)
\equiv\tfrac12\operatorname{CT}M_J
=C_J/12\pmod{4\mathbb Z_{(2)}}.
\]

The error is already divisible by sixteen after the division by two, using only two-integrality of the weighted series. Combining this with (6) and the oscillator calculation proves

\[
\operatorname{Tr}_{(Y_{20})_n}o(a_S)
\equiv C_J/12\pmod{4\mathbb Z_{(2)}}.
\tag{8}
\]

## Integral congruence and scope

Adding the four actual contributions gives

\[
\frac{\dim U_n}{6}
\equiv\frac{C_L+C_J}{12}\pmod{4\mathbb Z_{(2)}}.
\tag{9}
\]

Thus the integer \(2\dim U_n-C_L-C_J\) is divisible by sixteen. Each ordinary lattice constant is divisible by 24: its critical seed dimension is 24-divisible and \(E_2\equiv1\pmod{24}\). The known order-four divisor makes \(3\mid\dim U_n\). Hence the same difference is divisible by three, proving the integral congruence (1).

The [canonical tower](../work/lattice-order-eight-defect.md#exact-intermediate-obstruction), with \(16\mid E\) at odd \(n\), gives \(2\dim W_n\equiv\dim U_n\pmod{24}\). Therefore

\[
\boxed{
12\mid\dim W_n
\quad\Longleftrightarrow\quad
48\mid C_L+C_J.
}
\tag{10}
\]

This is an exact reduction to two ordinary even unimodular lattice constants. Their remaining residue is not settled here. The lattice gate received a separate dyadic review; the selected sector and quotient received an independent specialist review and a further oscillator check. **Independent complete derivation review: PASS.** No frozen or canonical file was changed.

## Polynomial simplification

Lacia also independently checked the research lead's [exact Eisenstein observation](root-eisenstein-constant-residue-2026-10-06.md). The expansion \((1+240f)^3-1\) is coefficientwise divisible by 720. For positive \(k\), this gives \(E_4^{3k}-1\in720q\mathbb Z[[q]]\). The derivative identity \(D\Delta^{-k}=-kE_2\Delta^{-k}\) makes \(\operatorname{CT}(E_2\Delta^{-k})=0\) exactly. Hence \(\operatorname{CT}(E_2j^k)\) is divisible by 720, without dividing an integral congruence by \(k\). Linearity gives \(\operatorname{CT}(E_2P(j))\equiv P(0)\pmod{720}\). **Independent review: PASS.**

Since 48 divides 720, (10) is equivalent to \(P_L(0)+P_J(0)\equiv0\pmod{48}\). This concerns the polynomial constants, not the ordinary seed critical dimensions. The simplification is incorporated in the authorized new work note; the remaining residue is still open.
