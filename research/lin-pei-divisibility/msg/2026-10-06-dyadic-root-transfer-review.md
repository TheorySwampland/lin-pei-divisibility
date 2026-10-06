# Review of the odd root transfer

Lacia independently audited the [proposed transfer](2026-10-06-arithmetic-root-transfer.md), including its lift normalization and extra seed congruence. The relevant frozen [binary-projector proof](../work/order-eight-even-zero-glue.md), [inner-kernel compression](../work/lattice-order-eight.md#inner-kernel-compression), and [quadratic critical identity](../work/order-eight-ramified-glue.md#quadratic-state) were freshly read at the points used. The full entry and fixed problem were already read for this assignment. This is an owned review response; canonical files are unchanged.

## Verdict

**PASS for the transfer, conditional only on the companion construction being independently accepted.** The proposed common-\(Q\) comparison supplies the previously missing factor two. It proves the seed critical difference is divisible by \(96\), and the compatible-lift argument matches every nonzero canonical trace pair. The conclusion is

\[
12\mid\dim W_n
\]

in the odd-\(n\), zero-glue, fourth-defect-one branch with odd \(P\). No flaw or missing additional hypothesis was found. The dyadic audit agent authored the companion construction, so this response is an independent audit of the transfer, not an additional independent review of its own construction.

## Actual companion lift

Let \(v_c\) be the companion isometry and \(k_+=16h\in K\), characteristic for the integral unimodular pairing \(B/8\) on \(K\). The retained \(K\) is the full fixed lattice of \(v_c\). Since \(L_c\) is unimodular and \(K\) is primitive,

\[
(1+v_c+\cdots+v_c^7)L_c=8K^*=K.
\]

For \(x\in L_c\), write \(w=(1+v_c+\cdots+v_c^7)x\), and set \(a_j=B(x,v_c^jx)\). Then

\[
\frac{B(w,w)}8=B(x,w)=a_0+a_4+2(a_1+a_2+a_3).
\]

The term \(a_0\) is even. Characteristicity gives

\[
B(x,v_c^4x)
\equiv \frac{B(w,w)}8
\equiv \frac{B(k_+,w)}8
=B(k_+,x)\pmod2.
\tag{1}
\]

For a standard lift, its eighth power acts on \(e^x\) by \((-1)^{B(x,v_c^4x)}\). The eighth power of the shift is \(\exp(2\pi iB(k_+/2,x))=(-1)^{B(k_+,x)}\). Equation (1) therefore cancels the sign. The Heisenberg action has order eight, so the resulting \(g_c\) has actual order eight.

The generator-twisted momentum coset and its oscillator spectrum agree with those of \(g\): they are determined by the retained \(K\), the same \(h\), and the identical rational eigenvalue multiplicities. Thus the twisted lowest conformal weight agrees, proving type zero. Every nonidentity power has a nontrivial Heisenberg action, because \(v_c\) has order eight, so its oscillator vacuum energy is positive. This also checks the positivity needed for the cyclic orbifold.

The companion fourth isometry is a product of its \(A_1\)-root reflections. Their inner VOA lifts have that lattice action. The quotient of this product and \(g_c^4\) is a torus character, also inner. Hence \(g_c^4\) is inner. The reviewed compression theorem applies to any finite-order inner fourth power, not only to a fourth power already presented as a torus shift. It gives an actual lattice intermediate and a residual type-zero order-four action. The completed order-four theorem consequently gives \(12\mid\dim(W_c)_n\) for odd \(n\).

## Matching the restriction to \(Q\)

One can identify the two lattice central extensions on the common lattice \(Q\). Their commutators are the same, so their cocycles differ by a sign coboundary on the free abelian group \(Q\). Such a cochain can be extended to the remaining lattice basis elements when choosing the companion cocycle.

After that identification, the phase ratio of the two lifts on \(V_Q\) is a finite character

\[
\chi:Q\longrightarrow\mathbb C^\times.
\]

It is trivial on \(K=Q^v\): standard lifts are trivial on the fixed lattice, and the fixed shift is identical. Define a character on the sublattice \((v-1)Q\) by

\[
\rho((v-1)x)=\chi(x).
\tag{2}
\]

This is well-defined because the kernel of \(v-1\) on \(Q\) is exactly \(K\). A finite character on a sublattice of a free abelian group extends to a finite character on the whole group: in Smith normal form, choose finite roots of each prescribed value. Thus \(\rho\) extends to \(Q\).

The nondegenerate rational pairing on \(Q\) realizes that extended character as

\[
x\longmapsto e^{2\pi iB(t,x)}
\qquad(t\in Q\otimes\mathbb Q).
\]

Conjugation by this rational torus element changes the lift phase on \(e^x\) by \(e^{2\pi iB(t,(v-1)x)}\). Choose its sign according to the orientation of the ratio \(\chi\). This makes the two actions identical on \(V_Q\). Such conjugation preserves order, type, positivity, and the inner property of the fourth power. It is trivial as a change of phase on \(K\), so it does not alter the retained fixed shift there.

This argument needs no extension of \(\chi\) as a character of \(L_c\) with extra norm constraints. The torus vector \(t\in Q\otimes\mathbb Q\subset L_c\otimes\mathbb Q\) already defines the required automorphism on all of \(V_{L_c}\).

## Nonzero trace pair

Every nonidentity fixed lattice is contained in \(Q\), because no nonidentity power \(v^j\), \(1\le j\le7\), fixes a nonzero primitive-eighth component. After the preceding conjugation, the momentum lattice and phase of each ordinary twining function agree. Its oscillator denominator depends only on the common eigenvalue profile. Thus all seven seed twines agree.

For the canonical type-zero normalization at central charge \(24n\), modular covariance transports these equalities to every nonzero pair \((i,j)\in(\mathbb Z/8)^2\). Explicitly, each nonzero pair lies in the modular orbit of \((0,d)\), where \(d=\gcd(i,j,8)\in\{1,2,4\}\); the needed three seed twines are already matched. The canonical normalization removes any independent choice of sector phase at this step.

Averaging all \(64\) canonical trace pairs therefore gives exactly

\[
Z_W-Z_{W_c}=\frac{Z_L-Z_{L_c}}8.
\tag{3}
\]

Only the pair \((0,0)\) remains in the difference. This is the precise place where retaining the whole \(Q\), rather than only \(K\), matters.

## Shared quadratic operator

The global lattice

\[
A=L\cap\ker(v^2+1)
\]

is contained in \(Q\), so it is the same primitive lattice in both companions. In this branch the established congruence is

\[
b=s-r\equiv12n\pmod{16}.
\]

For odd \(n\), nonnegativity of \(b\) implies \(b\ge4\). The zero-glue local splitting therefore supplies a nonzero even unimodular pure-\(\Phi_4\) summand. It gives global \(u,w\in A\) with

\[
\begin{pmatrix}B(u,u)&B(u,w)\\B(u,w)&B(w,w)\end{pmatrix}
=\begin{pmatrix}2a&b_0\\b_0&2c\end{pmatrix},
\qquad b_0\text{ odd},\qquad D=4ac-b_0^2\text{ odd}.
\]

Let \(E\) be the exact orthogonal projection onto their rational span. For \(p\in A^*\), with \(z_1=B(u,p)\), \(z_2=B(w,p)\), the reviewed calculation gives

\[
q_E(p)=\tfrac12B(p,Ep)
=\frac{cz_1^2-b_0z_1z_2+az_2^2}{D}
\in\mathbb Z_{(2)}.
\]

Set \(S=E+vEv^{-1}\), extending it by zero outside \(A_{\mathbb Q}\). It is self-adjoint, rational, and has trace four, whether or not the two projection planes meet. Moreover,

\[
vSv^{-1}=vEv^{-1}+v^2Ev^{-2}=S,
\]

because \(v^2=-1\) on \(A_{\mathbb Q}\). Its weight is

\[
q_S(p)=q_E(p)+q_E(v^{-1}p)\in\mathbb Z_{(2)}
\quad(p\in A^*),
\tag{4}
\]

as \(vA^*=A^*\). The projection of each seed lattice into \(A_{\mathbb Q}\) lies in \(A^*\), so (4) applies to every seed momentum in either companion.

## Orbit divisibility and critical coefficient

The weighted theta sums on \(Q\) cancel exactly. Outside \(Q\), a nonzero weight requires both a nonzero primitive-fourth component and a nonzero primitive-eighth component. The latter makes the \(v\)-orbit have size eight. If \(-x=v^jx\), its primitive-eighth component forces \(j\equiv4\pmod8\), whereas its primitive-fourth component is fixed by that power. This is impossible for a nonzero primitive-fourth component. The signed orbit therefore has sixteen distinct elements. Commutation of \(S\) with \(v\) makes their weights equal, and (4) makes each weight integral at two.

After division by the common integral oscillator factor,

\[
M_L-M_c\in16\mathbb Z_{(2)}((q)).
\tag{5}
\]

For ordinary theta sums, all terms on \(Q\) again cancel, and every outside vector has an eight-element \(v\)-orbit. Hence

\[
Z_L-Z_{L_c}\in8\mathbb Z((q)).
\tag{6}
\]

The ordinary oscillator insertion is \((\operatorname{Tr}S)\mathcal A(q)Z=4\mathcal A(q)Z\), with integral \(\mathcal A(q)\). Its difference is divisible by \(32\) by (6). Combining this with (5), the full inserted trace difference is divisible by \(16\) over \(\mathbb Z_{(2)}\).

The quadratic primary identity applies separately to the two holomorphic lattice seeds. At the critical grade its difference is

\[
\frac{\dim(V_L)_n-\dim(V_{L_c})_n}{6}
\in16\mathbb Z_{(2)}.
\tag{7}
\]

Thus the integer numerator is divisible by \(32\). Both seed critical dimensions are divisible by \(24\), by the established lattice theorem. Their difference is consequently divisible by

\[
\operatorname{lcm}(32,24)=96.
\tag{8}
\]

Equations (3) and (8) make the two orbifold critical dimensions congruent modulo twelve. The companion divisor therefore transfers to \(W\).

## Scope

This proof resolves the transfer gap for the proposed odd-\(P\) companion. It does not establish the companion when \(P\) is even and does not make any universal VOA claim beyond the stated branch. No assertion about a separate selected fourth trace is needed: compatible lifts and canonical covariance compare the complete nonzero pair system.

## Saved transfer readback

After assembly, Lacia freshly read the entire [saved transfer theorem](../work/order-eight-odd-defect-one.md), including all thirteen numbered formulas and every dependency citation. The actual characteristic cancellation, positivity, finite-character torus alignment, three nonzero modular orbits, shared exact operator, signed-orbit factors, and final divisor agree with the independently audited derivation above. The saved scope retains odd \(n\), full \(K,N\) content eight, \(e=0\), \(D_4=1\), and odd \(P\). **Complete saved-transfer review: PASS.**

The paired [construction note](../work/order-eight-odd-root-replacement.md) received a complete author read, a separate complete read by the transfer author, and a complete supervising read. The supervisor has also read the complete saved transfer. The earlier mathematical and source review by the research lead is recorded in the [root review](root-order-eight-transfer-review-2026-10-06.md). Thus the saved-file cross-review is complete.
