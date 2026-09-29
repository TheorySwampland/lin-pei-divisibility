# Current reduction for a content-eight minus lattice

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. The Markdown skill is applied. This note treats actual shifted lattice actions and their specified canonical sectors; no lattice realization is inferred from a feasible multiplicity tuple.

## Result and scope

Let \(L\) be positive definite even unimodular of rank \(24n\). Let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\nu\) of order eight and \(h\) fixed by \(\nu\). Put

\[
K=L^\nu,\quad N=L\cap\ker(\nu+1),\quad
F=L^{\nu^2},\quad Q=L^{\nu^4},\quad
S=L\cap\ker(\nu^2+1),
\]

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)}.
\]

Assume \(K\ne0\) and both \(K\) and \(N\) have bilinear pairing content eight. Write \(D_4\) for the scalar defect in the fourth-twisted lattice character. In this branch \(D_4\) is either one or at least four, by the [even fixed-form calculation](order-eight-even-fixed-form.md). Assume here that

\[
D_4\ge4,\qquad 4\nmid n.
\tag{1}
\]

Choose \(v,w\in N\) with \(B(v,w)=8m\), where \(m\) is odd. Such a pair exists by the content hypothesis. Define

\[
C_L=\operatorname{CT}(E_2Z_L),\qquad Z_L=P_L(j),\qquad
A_4=\operatorname{CT}\operatorname{Tr}_{V_L}
\bigl(g^4v_0w_0q^{L_0-n}\bigr).
\tag{2}
\]

Then \(A_4\in32\mathbb Z\). If \(n\equiv2\pmod4\), the exact condition is

\[
\boxed{
12\mid n\dim W_n
\quad\Longleftrightarrow\quad
48\mid P_L(0).
}
\tag{3}
\]

If \(n\) is odd, the hypotheses already imply \(48\mid P_L(0)\), and

\[
\boxed{
12\mid\dim W_n
\quad\Longleftrightarrow\quad
\frac{P_L(0)}{48}+\frac{A_4}{32}\equiv0\pmod2.
}
\tag{4}
\]

The parity in (4) is independent of the permitted current pair because each choice is equivalent to the same dimension condition. Its vanishing is not proved here. The actual defect-one examples remain outside (1); this note does not solve the full content-eight branch.

## Structural input and exact phase

Use eigenvalue multiplicities \((r,t,s,s,u,u,u,u)\). The [fixed-lattice theorem](order-eight-fixed-lattice.md) gives \(t=r\) and

\[
F=(P_F,4C_F),\qquad P_F\text{ integral unimodular},\qquad
\pi_F Q=F/2.
\tag{5}
\]

The last equality holds for every \(D_4\) in this branch: the second graph projects onto \(2A_F=A_F[2]\). The actual phases are

\[
h=\kappa/16,\qquad
\psi_2(f)=e^{2\pi iB(\kappa/8,f)},\qquad
\psi_4(q)=e^{2\pi iB(\kappa/4,q)},
\tag{6}
\]

where \(\kappa\) is characteristic for the integral unimodular form underlying \(K\). Both phase characters take values in \(\{1,-1\}\). These equations include shifts cancelling an order-sixteen standard lift. Put \(z=\kappa/4\); the fourth-twisted momenta are \(Q^*-z\).

For every \(v\in N\), (5) supplies \(q_v\in Q\) with \(\pi_Fq_v=v/2\). Its \(K\)-component is zero, so \(B(q_v,z)=0\). Consequently

\[
B(v,p)=2B(q_v,p+z)\in2\mathbb Z
\qquad\bigl(p\in(Q^*-z)\cap F_{\mathbb R}\bigr).
\tag{7}
\]

All \(N\)-charges on all relevant sectors are integral because every even power of \(g\) fixes \(V_N\) pointwise. The primitive square defect satisfies \(D_2=D^2\), where \(D\) is the odd defect. The [full-content-eight bound](lattice-order-eight-defect.md) therefore gives

\[
4\nmid n\quad\Longrightarrow\quad D_2\ge16,
\qquad 16\mid E,
\tag{8}
\]

where \(E\) is the total grade-\(n\) contribution of the four odd canonical sectors.

## Selected fourth sector

Retain the [canonical labels](order-eight-square-current.md#canonical-sector)

\[
U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30},\qquad
V_L(g^4)_{\mathbb Z}=Y_{20}\oplus Y_{22}.
\tag{9}
\]

The primitive pair contributes a current trace in \(4D_2\mathbb Z((q))\): each complete integer-weight twisted space has uniform multiplicity \(D_2\) and pairs opposite \(N\)-charges; contragredience pairs the two primitive sectors. It is therefore zero modulo sixteen under (8).

For the selected fourth sector, first take the momentum stratum with nonzero \(S\)-component and nonzero charge product. The \(\nu^2\)-orbit of a momentum has length two. At integer grade the canonical square action has square one, so each of its two eigenspaces on that orbit block has dimension equal to one momentum block, retaining its factor \(D_4\). The four orbit blocks represented by \(p,\nu p,-p,-\nu p\) are distinct: the nonzero \(S\)-component excludes the identifications inside a \(\nu^2\)-orbit, and the nonzero \(N\)-component excludes the remaining identifications. Their charge products agree. Thus this stratum contributes in \(4D_4\mathbb Z((q))\subset16\mathbb Z((q))\).

The pure-\(F\) stratum requires a different argument; projecting its defect multiplicity without analysis would be invalid. On the full integer fourth-twisted space, (7), opposite-charge pairing and the uniform multiplicity give its current trace in \(8D_4\mathbb Z((q))\subset16\mathbb Z((q))\).

On the complementary sector \(Y_{22}\), use the actual orbifold

\[
\Omega=V_L^{\operatorname{orb}(g^4)},\qquad
a|_{X_{ij}}=\zeta_8^j.
\]

The automorphism \(a\) negates \(N\)-currents and has square minus one on \(Y_{22}\). The pure-\(F\) stratum is the simultaneous zero-charge space for the \(S\)-Heisenberg currents. It is stable under \(a\), and the invariant form restricts nondegenerately to it, since the form pairs opposite Heisenberg charges. The projectors \((1\pm a^2)/2\) are self-adjoint, so the two projected pure-\(F\) spaces remain nondegenerate. The [alternating-form argument](order-eight-square-current.md#alternating-form-in-the-opposite-sector) therefore applies within this stratum: every simultaneous \(N\)-charge space has even dimension. Both charges are even by (7). Their product supplies four, pairing opposite nonzero charge products supplies two, and the even dimension supplies another two. Its current trace is in \(16\mathbb Z((q))\).

Subtracting this complementary trace from the full pure-\(F\) trace controls its selected part. Together with the moving stratum, this proves

\[
\boxed{
\operatorname{Tr}_{Y_{20}}v_0w_0q^{L_0-n}
\in16\mathbb Z((q))\qquad(D_4\ge4).
}
\tag{10}
\]

In particular this proof retains the actual canonical projection. It does not replace the selected trace by half the full twisted trace.

## Untwisted trace

Define \(\mathcal A_j=\operatorname{Tr}_{V_L}(g^jv_0w_0q^{L_0-n})\), with \(\mathcal A_0\) the ordinary current insertion. Then

\[
\mathcal A_0\in16\mathbb Z((q)),\qquad
\mathcal A_2=\mathcal A_6\in32\mathbb Z((q)),\qquad
\mathcal A_4\in32\mathbb Z((q)).
\tag{11}
\]

Here are the momentum and phase details. On the full seed, a momentum with nonzero primitive-eighth component and nonzero \(N\)-charge has a free orbit of size sixteen under \(\langle\nu,-1\rangle\). Its charge product is invariant. A momentum in \(Q\) has even \(N\)-charges by (5). If its \(S\)-component is nonzero and its charge product is nonzero, the corresponding signed orbit has size eight and contributes a multiple of thirty-two. A momentum in \(F\) has both charges divisible by four, and its antipodal pair again contributes a multiple of thirty-two. Zero charge product contributes nothing. This proves the first inclusion.

For insertion \(g^2\) or \(g^6\), only momenta in \(F\) contribute. Their charges are divisible by four and the phase in (6) is unchanged under negation. Antipodal pairing supplies thirty-two. The inverse oscillator actions have identical integral determinant products, and the two phase characters agree because \(\psi_2^3=\psi_2\); this also proves \(\mathcal A_2=\mathcal A_6\).

For insertion \(g^4\), only momenta in \(Q\) contribute. The same signed-orbit argument on \(Q\) supplies thirty-two, and \(\psi_4\) is invariant under both \(\nu\) and negation. Its inserted oscillator factor has integral coefficients. Each oscillator assertion follows directly from the integral eta-product determinant of the rational finite-order lattice action; no integrality of an arbitrary complex insertion is presumed.

The actual invariant projection and (9)–(11) now give, coefficientwise,

\[
\boxed{
\operatorname{Tr}_{U}v_0w_0q^{L_0-n}
\equiv\frac{\mathcal A_0+\mathcal A_4}{4}\pmod{16}.
}
\tag{12}
\]

The division on the right is integral by (11). The term \(2\mathcal A_2/4\) vanishes modulo sixteen, as do the three nonidentity twisted contributions.

## Arithmetic consequence

The corrected seed-current identity and the corresponding identity on \(U\) are

\[
\operatorname{CT}\mathcal A_0=\frac{2m}{3}C_L,
\qquad
\operatorname{Tr}_{U_n}v_0w_0
=\frac{2m}{3}\bigl(d_U-24S_U\bigr),
\tag{13}
\]

\[
d_U=\dim U_n,\qquad
S_U=\sum_{j=1}^n\sigma_1(j)\dim U_{n-j}.
\]

The seed always has \(24\mid C_L\), by the lattice divisibility theorem and the polynomial constant lemma. The order-four theorem gives \(6\mid d_U\) for every \(n\) and \(12\mid d_U\) when \(n\) is odd. Cancelling the odd factor \(m\) in (12) gives the useful integral form

\[
\boxed{\frac{d_U}{6}\equiv
\frac{C_L}{24}+2\frac{A_4}{32}\pmod4.}
\tag{13a}
\]

Reducing (12) modulo eight shows

\[
12\mid d_U\quad\Longleftrightarrow\quad48\mid C_L.
\tag{14}
\]

Indeed (13) makes the left side equivalent to an eight-divisible current trace, while \(A_4\) is divisible by thirty-two and \(m\) is odd. At odd \(n\), the already proved left side implies \(48\mid C_L\), hence \(48\mid P_L(0)\).

When \(48\mid C_L\), reduction modulo sixteen instead gives

\[
24\mid d_U
\quad\Longleftrightarrow\quad
\frac{C_L}{48}+\frac{A_4}{32}\equiv0\pmod2.
\tag{15}
\]

The necessary polynomial normalization is

\[
C_L\equiv P_L(0)+48P_L'(0)\pmod{96}.
\tag{16}
\]

Its proof is recorded in the [content-four note](order-eight-content-four.md): \(DE_4/240\equiv\Delta\pmod2\), together with the constant-term identity for \(D(j^k)\), gives \(\operatorname{CT}(E_2j^k)\equiv48\delta_{k,1}\pmod{96}\) for positive \(k\). For a general polynomial, replacing \(C_L\) by \(P_L(0)\) modulo ninety-six would lose an essential term.

For the actual lattice seeds here that extra term vanishes. Antipodal pairing gives \(\Theta_L\equiv1\pmod2\), while \(E_4\equiv1\pmod2\). Hence \(P_L(j)\equiv j^n\pmod2\). Substitution of \(j\) into a polynomial over \(\mathbb F_2\) is injective, since its highest degree gives a unique leading pole. Consequently \(P_L(X)\equiv X^n\pmod2\). The [actual type arithmetic](order-eight-even-fixed-form.md#actual-type-arithmetic) excludes \(n=1\) from this higher-content minus branch. Thus \(P_L'(0)\) is even here, and (16) reduces to \(C_L\equiv P_L(0)\pmod{96}\).

Finally the exact order-eight tower says

\[
2d_W\equiv d_U+3E\equiv d_U\pmod{24}
\tag{17}
\]

under (8). Thus Lin–Pei is equivalent to \(24\mid n d_U\). Equations (14)–(16) give (3)–(4).

The only remaining quantities in (4) are the actual seed polynomial and one actual untwisted fourth-power current insertion. This is a reduction of the missing arithmetic, not an assertion that the parity vanishes.

## Review

The exact [polynomial check](order_eight_polynomial_check.py), run with `uv run python research/lin-pei-divisibility/work/order_eight_polynomial_check.py`, passes the constant-term congruence through degree 32 and the lattice-polynomial identities on 93 actual seed samples. The linear monomial has constant term 720, explicitly testing the correction before its actual-family cancellation. The samples are not asserted to admit the order-eight actions considered here.

The order_four_extension agent independently derived the selected-sector alternating-form refinement, passed the complete saved note, and separately checked the phases, arithmetic factors and exclusion of defect two. Its finite arithmetic diagnostic passed 1,024 consistent residue cases; the conclusions above use the written identities, not that finite check. It then freshly audited the lattice-polynomial parity and the exclusion of \(n=1\), passing the simplification in (4). The structural note has its own independent whole-proof and module reviews. Final review status: **PASS**.
