# Odd-parameter closure with zero complement glue

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. This note proves the remaining odd-parameter divisibility in the zero-glue branch when the fourth-twist defect is at least four. The decisive phase estimate uses the actual pointwise action of \(g^4\) on the pure fourth-root lattice.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\widehat\nu\) a standard lift, \(\nu\) of order eight, and \(h\) fixed by \(\nu\). Assume that

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

both have full bilinear pairing content eight. Write the eigenvalue multiplicities as \((r,r,s,s,u,u,u,u)\), so \(r=\operatorname{rk}K=\operatorname{rk}N\), and put

\[
Q=L^{\nu^4},\qquad F=L^{\nu^2},\qquad
e=\log_2|Q^*/Q|-4r,
\qquad U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)}.
\]

Write \(D_4\) for the scalar lattice multiplicity in the full \(g^4\)-twisted module. Then

\[
\boxed{
e=0,\quad D_4\ge4,\quad n\text{ odd}
\quad\Longrightarrow\quad
24\mid\dim U_n,\qquad12\mid\dim W_n.
}
\tag{1}
\]

Together with the [even-parameter theorem](order-eight-even-zero-glue.md), this proves Lin–Pei throughout the zero-glue branch with \(D_4\ge4\). The zero-glue case with odd \(n\) and \(D_4=1\) remains outside this theorem.

## Exact quadratic operator

Let \(A_4=L\cap\ker(\nu^2+1)\). The [local structure and type calculation](order-eight-even-zero-glue.md#local-structure-and-type) gives, at \(e=0\), a nonzero even unimodular pure \(\Phi_4\)-summand in \(A_4\otimes\mathbb Z_2\): its Gaussian rank \(b=s-r\) satisfies \(b\equiv12n\pmod{16}\), so \(b\ge4\).

Use the [exact binary projector](order-eight-even-zero-glue.md#integral-quadratic-weight) \(E\) onto the rational span of two actual vectors of \(A_4\) with odd pairing. It is self-adjoint, has trace two, and satisfies

\[
q_E(p):=\tfrac12B(p,Ep)\in\mathbb Z_{(2)}
\qquad(p\in A_4^*).
\]

Define the rational quadratic operator

\[
S=E+\nu E\nu^{-1}.
\tag{2}
\]

It is self-adjoint, supported on the global \(\Phi_4\)-space, and has trace four. Since \(\nu^2=-1\) on that support, conjugation by \(\nu\) has square one on \(E\); hence \(S\nu=\nu S\). Moreover

\[
\boxed{
q_S(p):=\tfrac12B(p,Sp)
=q_E(p)+q_E(\nu^{-1}p)\in\mathbb Z_{(2)}
\qquad(p\in A_4^*).
}
\tag{3}
\]

The dual lattice is \(\nu\)-stable, which justifies the second term. No idempotence of \(S\) is asserted or needed. For any momentum in the full space, \(q_S\) depends only on its \(\Phi_4\)-projection.

The associated quadratic Heisenberg state \(a_S\) is fixed by \(g\). Its [critical trace identity](order-eight-ramified-glue.md#quadratic-state) is

\[
\operatorname{Tr}_{U_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim U_n
=\frac{\dim U_n}{6}.
\tag{4}
\]

The [existing seed theorem](order-eight-content-eight.md#arithmetic-consequence) gives \(48\mid C_L\), where \(C_L=\operatorname{CT}(E_2Z_L)\), at odd \(n\) under the stated defect hypothesis. This input uses the already established order-four divisor twelve, independently of the stronger conclusion in (1).

## Untwisted momentum

Let \(M_j\) be the momentum contribution to the seed trace with insertion \(g^j o(a_S)\), for \(j=0,2,4,6\). Since \(S\) kills \(F\),

\[
M_2=M_6=0.
\]

Put \(O_0=\eta^{-24n}\), and let \(M_Q\) be the ordinary weighted sum restricted to \(Q\), including the factor \(O_0\). All weights are integral at two by (3), because projection of \(L\) to the pure \(\Phi_4\)-space is \(A_4^*\). The [ordinary moment identity](order-eight-complement-glue.md#seed-constant) gives

\[
\operatorname{CT}M_0=\frac{\operatorname{Tr}S}{24}C_L
=\frac{C_L}{6}\in8\mathbb Z_{(2)}.
\tag{5}
\]

A nonzero weighted momentum outside \(Q\) has both a nonzero \(\Phi_4\)-component and a nonzero \(\Phi_8\)-component. Negating the first requires an exponent congruent to two modulo four; negating the second requires four modulo eight. Its signed \(\nu\)-orbit therefore has sixteen elements. Consequently

\[
M_0-M_Q\in16\mathbb Z_{(2)}((q)).
\tag{6}
\]

On \(Q\), a nonzero weight requires a nonzero \(\Phi_4\)-component, so its \(\nu\)-orbit has length four. Thus the weighted theta sum on \(Q\) is four-divisible.

Let \(\psi_4:Q\to\{1,-1\}\) be the actual fourth-power phase. It is invariant under \(\nu\) and negation. The [pointwise fixed-lattice argument](order-eight-even-zero-glue.md#actual-fourth-sector-charge) proves that \(g^4\) fixes \(V_{A_4}\) pointwise. Hence a momentum with \(\psi_4=-1\) cannot lie in the pure \(\Phi_4\)-space.

If such a momentum has nonzero weight, its \(F\)-component is nonzero as well. Negation of its \(\Phi_4\)-component requires exponent two modulo four, which fixes its entire \(F\)-component. Negation is therefore outside its four-element \(\nu\)-orbit. The signed orbit has eight elements, and replacing its phase \(-1\) by \(+1\) changes the weighted contribution by a multiple of sixteen.

The fourth and ordinary oscillator factors satisfy the [established congruence](order-eight-primitive-moment.md#phase-and-oscillator)

\[
\frac{O_4}{O_0}=\vartheta_4(2\tau)^{4u}\equiv1\pmod8.
\]

Multiplying its error by the four-divisible weighted \(Q\)-sum costs a multiple of thirty-two. Together with (6), the phase estimate proves

\[
M_4\equiv M_Q\equiv M_0\pmod{16\mathbb Z_{(2)}((q))}.
\tag{7}
\]

Equations (5) and (7) give

\[
\operatorname{CT}\frac{M_0+M_2+M_4+M_6}{4}
\in4\mathbb Z_{(2)}.
\tag{8}
\]

This is the momentum trace on the actual untwisted \(g^2\)-invariant sector.

## Untwisted oscillator

Write \(Z_j=\operatorname{Tr}_{V_L}(g^j q^{L_0-n})\), and put

\[
\mathcal A(q)=\sum_{m\ge1}\frac{m q^m}{1-q^m},\qquad
\mathcal H(q)=\sum_{m\ge1}\frac{m q^m}{1+q^m}.
\]

On the support of \(S\), the powers \(g^0,g^4\) act as \(+1\), and \(g^2,g^6\) as \(-1\). Since \(\operatorname{Tr}S=4\) and \(Z_2=Z_6\), the projected oscillator insertion is

\[
\mathcal A(Z_0+Z_4)-2\mathcal H Z_2.
\tag{9}
\]

The [untwisted oscillator calculation](order-eight-ramified-glue.md#untwisted-invariant-part) applies unchanged: antipodal momentum pairing, the actual signs, and the oscillator determinant modulo two give

\[
Z_0+Z_4\equiv2O_0\pmod4,\qquad
Z_2\equiv O_0\pmod2.
\]

As \(\mathcal H\equiv\mathcal A\pmod2\), equation (9) is four-divisible coefficientwise. Combining this with (8) proves the required four-divisibility of the entire untwisted invariant trace.

## Primitive square sector

Use the canonical order-four labels for \(\sigma=g^2\):

\[
U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30}.
\]

In either primitive \(\sigma\)-twisted module, the fixed momentum space is the \(F\)-space, which \(S\) kills. The support of \(S\) has half-integer oscillator modes. With \(H\) the full twisted character, its inserted trace is

\[
H\left(\frac14+2\mathcal A(q^{1/2})-4\mathcal A(q)\right).
\tag{10}
\]

The vacuum coefficient is \(\operatorname{Tr}S/16=1/4\). The [structural bound](order-eight-even-fixed-form.md#defect-one-example) gives \(D_2\ge16\), and every coefficient of \(H\) has uniform multiplicity \(D_2\). Thus (10) is four-divisible coefficientwise. The canonical sectors \(Y_{10}\) and \(Y_{30}\) are the whole respective integer-weight parts, so each critical trace lies in \(4\mathbb Z_{(2)}\).

## Selected fourth sector

The full integer part of the \(g^4\)-twisted module is \(Y_{20}\oplus Y_{22}\). The canonical \(\sigma\)-action has square one there, and \(Y_{20}\) is its \(+1\)-eigenspace. Since \(g^4\) fixes \(V_{A_4}\) pointwise, every \(\Phi_4\)-momentum lies in \(A_4^*\). Equation (3) therefore makes the momentum insertion integral at two, including the actual shifted sectors.

A nonzero momentum weight requires a nonzero \(\Phi_4\)-component. Its \(\nu^2\)-orbit has two elements. At integer grade, the canonical \(\sigma\)-action interchanges their momentum blocks and has square one, so selecting its \(+1\)-eigenspace retains the dimension of one whole block, including its factor \(D_4\).

The momentum \(\nu p\) lies in a second distinct \(\nu^2\)-orbit, because multiplication by \(i\) cannot equal \(+1\) or \(-1\) on a nonzero \(\Phi_4\)-component. The action implementing \(g\) preserves the canonical selected space and its momentum weight. Its square is proportional to the canonical \(\sigma\)-action, so these two actions commute. The paired contribution therefore belongs to

\[
2D_4\mathbb Z_{(2)}\subseteq8\mathbb Z_{(2)}.
\tag{11}
\]

For the oscillator term, the whole \(\Phi_4\)-space \(V_4=A_4\otimes\mathbb C\) has integer modes and zero vacuum contribution. On any symmetric power, the induced derivation satisfies

\[
\operatorname{Tr}\bigl(d\rho(S)\mid\operatorname{Sym}^k V_4\bigr)
=\binom{\dim V_4+k-1}{k-1}\operatorname{Tr}S
\in4\mathbb Z
\qquad(k\ge1).
\tag{12}
\]

At each oscillator multidegree the canonical \(\sigma\)-action on this factor is scalar, namely \((-1)^{\sum_m k_m}\). The actual projection therefore tensors its trace with the integer dimension of one eigenspace in the complementary block. Equation (12) remains four-divisible after selection. Together with (11), this proves

\[
\operatorname{Tr}_{(Y_{20})_n}o(a_S)\in4\mathbb Z_{(2)}.
\tag{13}
\]

This uses the actual momentum-block multiplicity and the selected oscillator factor, without replacing a selected trace by half the full twisted trace.

## Divisibility

The four canonical contributions just proved, summed in (4), give

\[
\frac{\dim U_n}{6}\in4\mathbb Z_{(2)}.
\]

Thus \(8\mid\dim U_n\). The established order-four divisor three yields \(24\mid\dim U_n\). Finally the [canonical tower](lattice-order-eight-defect.md#exact-intermediate-obstruction) gives

\[
2\dim W_n\equiv\dim U_n+3E\pmod{24},\qquad16\mid E,
\]

so \(12\mid\dim W_n\), proving (1). The use of \(D_4\ge4\) in the selected momentum estimate is essential to the stated proof; no closure of the odd defect-one case is claimed.

## Review

The author, supervising arithmetic reviewer, research lead, and outside geometric reviewer freshly read and passed the complete saved note. Their reviews checked the exact symmetrized operator, intrinsic fourth-sector charge lattice, noncircular seed input, negative-phase orbit estimate, oscillator normalization, all four canonical trace contributions, and final tower congruence. Every local file and heading reference resolves; the equation labels and whitespace check pass. The odd defect-one limitation remains explicit. Final review status: **PASS**.
