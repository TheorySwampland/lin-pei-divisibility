# Proposed transfer after retaining the fourth fixed lattice

This is a new proposed closure for independent review. It combines the [dyadic root replacement](2026-10-06-dyadic-equivariant-discriminant-gate.md) with the exact quadratic operator from the reviewed zero-glue theorem. Unlike the \(A_7\) companion, this replacement retains the entire lattice \(Q\).

## Hypothesis and companion

Assume \(n\) is odd, \(e=0\), \(D_4=1\), full \(K,N\) content eight, and \(P=K/\sqrt8\) odd. The dyadic note constructs

\[
L_c\supset Q\perp A_1^{4r}
\]

by transporting the original equivariant discriminant graph, retaining \(Q\), its action, and the full eigenvalue profile. Its fourth isometry power is a product of reflections in the displayed roots.

The author of that note and this arithmetic reviewer have checked its Hermitian argument. The reviewer freshly opened Yu, Theorem 2.14 and the determinant convention; a further independent consequential review is still needed.

Use the same characteristic fixed shift \(h=k_+/16\) to construct \(g_c\). The full fixed lattice is still \(K\). The characteristic norm-map identity gives

\[
B(x,\nu_c^4x)\equiv B(k_+,x)\pmod2,
\]

so the standard-lift eighth sign cancels the shift. Thus \(g_c\) has actual order eight. Its primitive twisted momentum coset \(K^*-h\) and oscillator profile equal those of \(g\), giving the same type zero and positivity. Its fourth power is inner, so the reviewed inner-kernel compression and order-four theorem give Lin–Pei for \(W_c\); since \(n\) is odd,

\[
12\mid\dim(W_c)_n.
\]

## Compatible lifts

Identify the two lattice central extensions over \(Q\), using a finite sign cochain if necessary. The two lifts restricted to \(V_Q\) differ by a finite character of \(Q\). Their phases agree on \(K\), since both standard lifts are trivial there and the fixed shift is the same. Hence the ratio character factors through \((\nu-1)Q\). Extend it to a finite character on \(Q\) and realize that character by a rational torus vector. Conjugating \(g_c\) by that torus element makes the actions agree on \(V_Q\).

Conjugation retains actual order, type, and the inner nature of the fourth power. Every nonidentity fixed lattice is contained in \(Q\). Consequently all seven ordinary seed twining functions agree, since their fixed momenta, phases, and oscillator eigenvalues agree. Canonical type-zero modular covariance then matches every nonzero pair \((i,j)\in(\mathbb Z/8)^2\). Therefore

\[
Z_W-Z_{W_c}=\frac{Z_L-Z_{L_c}}8.
\tag{1}
\]

## Extra seed congruence

Set \(A=L\cap\ker(\nu^2+1)\). It is the same global lattice inside both companions because it lies in \(Q\). Reuse the exact binary projector \(E\) in the reviewed even-zero-glue theorem and put

\[
S=E+\nu E\nu^{-1}.
\]

Then \(S\) is a common rational self-adjoint operator of trace four, commuting with both actions, supported on \(A_{\mathbb Q}\), and satisfying

\[
q_S(p)=\tfrac12B(p,Sp)\in\mathbb Z_{(2)}
\qquad(p\in A^*).
\]

The required local unimodular plane exists because \(b=s-r\ge4\). Projection of either lattice into \(A_{\mathbb Q}\) is \(A^*\), so all seed momentum weights are integral at two.

Let \(M_L,M_c\) be the ordinary momentum-inserted theta series divided by the common \(\eta^{24n}\). Their terms on \(Q\) agree exactly. Outside \(Q\), a nonzero weight requires both a primitive-fourth and a primitive-eighth component. Its signed \(\nu\)-orbit has sixteen elements, preserving norm and weight. Hence

\[
M_L-M_c\in16\mathbb Z_{(2)}((q)).
\tag{2}
\]

Likewise the ordinary theta terms on \(Q\) cancel, and every vector outside \(Q\) has an eight-element \(\nu\)-orbit. Thus

\[
Z_L-Z_{L_c}\in8\mathbb Z((q)).
\tag{3}
\]

The ordinary quadratic insertion has oscillator contribution \(4\mathcal A(q)Z\), with \(\mathcal A(q)=\sum_{m\ge1}mq^m/(1-q^m)\). Equations (2) and (3) give

\[
\operatorname{Tr}_{V_L}o(a_S)q^{L_0-n}
-\operatorname{Tr}_{V_{L_c}}o(a_S)q^{L_0-n}
\in16\mathbb Z_{(2)}((q)).
\tag{4}
\]

At the critical grade, the reviewed quadratic identity identifies the left constant with

\[
\frac{\dim(V_L)_n-\dim(V_{L_c})_n}{6}.
\]

Therefore the seed dimension difference is divisible by 32. Both lattice dimensions are divisible by 24, so

\[
96\mid\dim(V_L)_n-\dim(V_{L_c})_n.
\tag{5}
\]

Equations (1) and (5) transfer the companion divisor twelve to \(W\).

## Proposed scope

If the construction, compatible lift, and seed comparison above pass independent review, this proves the remaining odd zero-glue defect-one branch with odd \(P\). The even-\(P\) case is not covered by the \(A_1\) root replacement and is not claimed here. The proof does not assert separate evenness of either selected fourth trace; it matches every nonzero canonical pair through an actual companion.
