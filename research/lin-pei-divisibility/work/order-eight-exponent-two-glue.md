# Primitive-space reduction for exponent-two glue

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. This note treats the complement glue left outside the [ramified-coordinate theorem](order-eight-ramified-glue.md). It proves a local rank-six module decomposition and reduces the remaining odd-parameter question to a normalized weighted critical coefficient on the pure primitive-eighth lattice. That normalized coefficient is not proved even.

The subsequent [opposite-involution theorem](order-eight-opposite-involution.md#result) proves the required vanishing when \(b_0=s-r-e/2>0\), the number of unimodular Gaussian coordinates in the local complement. Thus the unresolved odd-parameter case within the exponent-two branch is now \(b_0=0\). The reduction below remains valid throughout its stated hypotheses.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\nu\) of order eight and \(h\) fixed by \(\nu\). Assume that \(K=L^\nu\ne0\) and \(N=L\cap\ker(\nu+1)\) both have full bilinear pairing content eight. Put

\[
r=\operatorname{rk}K=\operatorname{rk}N,\qquad
Q=L^{\nu^4},\qquad \mathcal D=Q^*/Q,
\]

\[
e=\dim_{\mathbb F_2}\mathcal D-4r,\qquad
b_1=\dim_{\mathbb F_2}\mathcal D+2r
-2\operatorname{rank}_{\mathbb F_2}(\nu-1\mid\mathcal D).
\]

Assume

\[
e>0,\qquad b_1=0.
\tag{1}
\]

Thus every nontrivial Gaussian Smith exponent in the local complement is two. Write

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)},\qquad
B_8=L\cap\ker(\nu^4+1).
\]

There is a rational endomorphism \(P\), integral at two and commuting with \(\nu\), such that \(\operatorname{Tr}P=2\). Define

\[
\Theta_{8,P}(q)=\sum_{\lambda\in B_8}
B(\lambda,P\lambda)q^{\lambda^2/2}.
\tag{2}
\]

Its coefficients lie in \(8\mathbb Z_2\). For \(4\nmid n\), the exact critical congruence is

\[
\boxed{
\frac{\dim U_n}{6}\equiv
\frac14\operatorname{CT}\bigl(\eta^{-24n}\Theta_{8,P}\bigr)
\pmod{4\mathbb Z_2}.
}
\tag{3}
\]

For odd \(n\), put \(\phi(q)=\prod_{j\ge1}(1-q^j)\). Then

\[
\boxed{
12\mid\dim W_n
\quad\Longleftrightarrow\quad
[q^n]\phi(q^8)^{-3n}\frac{\Theta_{8,P}(q)}8
\equiv0\pmod{2\mathbb Z_2}.
}
\tag{4}
\]

Only half-norm shells congruent to \(n\pmod8\) occur in (4). The normalized parity is independent of the permitted choice of \(P\), because (3) identifies it with \(\dim U_n/12\). Its vanishing remains open. The [complement-glue theorem](order-eight-complement-glue.md) already proves Lin–Pei under (1) when \(n\equiv2\pmod4\); the general divisor three covers \(4\mid n\).

## Local module

The [regular splitting](order-eight-local-trace.md#local-splitting) gives

\[
L\otimes\mathbb Z_2=M\perp T,
\qquad M\cong\mathbb Z_2[C_8]^r,
\]

where \(T\) has only \(\Phi_4\) and \(\Phi_8\) rational constituents. Let \(A\) be its \(\Phi_4\)-lattice. With \(O=\mathbb Z_2[i]\), multiplication by \(i\) equal to \(\nu\), the [discriminant calculation](order-eight-complement-glue.md#local-discriminant) gives

\[
\pi_4T=A^*,\qquad (1+\nu^4)T=2A^*\subseteq A.
\tag{5}
\]

Under (1), the Gaussian Smith exponents are zero or two. First split off the unimodular Gaussian part of \(A\). For the Hermitian form associated to \(B\) and \(\nu\), each diagonal entry is even. A remaining unit Gram entry is therefore off diagonal and gives a unimodular rank-two Gaussian sublattice. It splits orthogonally in \(A\) and, by unimodularity, in \(T\). Repeating this step leaves

\[
A=2A^*.
\tag{6}
\]

The notation \(A,T\) in the next calculation refers to this remaining summand. Put

\[
m=\operatorname{rk}_O A,\qquad
f_6(X)=X^6+X^4+X^2+1,
\qquad R_6=\mathbb Z_2[X]/(f_6).
\]

The form \(C=B|_A/2\) is unimodular and even. To check evenness, write \(a=(1+\nu^4)x\), as permitted by (5)–(6). Since \(f_6(\nu)=0\) on \(T\),

\[
B(x,\nu^4x)=-B(x,x)-2B(x,\nu^2x),
\]

and hence

\[
C(a,a)=B(x,x)+B(x,\nu^4x)
=-2B(x,\nu^2x)\in2\mathbb Z_2.
\tag{7}
\]

Choose an \(O\)-basis \(a_1,\ldots,a_m\) of \(A\), and lifts \(x_i\in T\) with \((1+\nu^4)x_i=a_i\). Form the group Gram polynomial

\[
G_{ij}(X)=\sum_{k=0}^7B(x_i,\nu^kx_j)X^k.
\]

Both evaluations \(G_{ij}(1)\) and \(G_{ij}(-1)\) vanish, because \(T\) has neither a fixed nor a minus-one constituent. Thus

\[
G_{ij}(X)=(X^2-1)H_{ij}(X),\qquad \deg H_{ij}\le5.
\]

Coefficient comparison gives

\[
H_{ij}(1)\equiv
\frac12B(a_i,(1+\nu)a_j)
=C(a_i,(1+\nu)a_j)\pmod2.
\tag{8}
\]

For completeness, modulo two the sum of the even coefficients of \(H_{ij}\) is \(B(x_i,(1+\nu^4)x_j)\), and the sum of the odd coefficients is \(B(x_i,\nu(1+\nu^4)x_j)\). Their sum equals the right side of (8).

Reduce \(A\) modulo \(2A\), and let \(D=1+\nu\). Then \(D\) is self-adjoint for the alternating nondegenerate form \(C\), and

\[
D^2=0,\qquad \ker D=\operatorname{im}D,
\qquad \operatorname{rank}D=m.
\]

Consequently \(C(x,Dy)\) induces a nondegenerate form on \(A/(1+\nu)A\). It is alternating: \(C(x,x)\) is even, and \(C(x,\nu x)=0\). The classes of the \(a_i\) form a basis of this quotient. Therefore the matrix in (8) is nonsingular alternating. In particular, \(m\) is even, and \(H\) is invertible over the local ring \(R_6\), whose maximal ideal is \((2,X-1)\).

The coefficient pairing supplies the remaining integrality check. In \(\mathbb Z_2[X]/(X^8-1)\), let \(X^*=X^{-1}\) and define

\[
\beta(u,v)=\operatorname{coeff}_0\bigl((X^2-1)uv^*\bigr),
\qquad u,v\in R_6.
\]

It is well-defined because \((X^2-1)f_6=X^8-1\). On \(1,X,\ldots,X^5\),

\[
\beta(X^i,X^j)=-\delta_{ij}+\delta_{j,i+2},
\qquad \det\beta=1.
\tag{9}
\]

Thus \(\beta\) is perfect. Composing it with the invertible group Gram matrix \(H\) shows that the orbit vectors \(\nu^kx_i\), \(0\le k\le5\), generate a unimodular orthogonal summand isomorphic as a module to \(R_6^m\). It exhausts the \(\Phi_4\)-constituent of the remaining \(T\). Restoring the previously split part gives

\[
\boxed{
T=T_4^{\mathrm{unimod}}\perp M_6\perp T_8,
\qquad M_6\cong R_6^m,
\qquad m=b_2=e/2\in2\mathbb Z_{>0},
}
\tag{10}
\]

where \(b_2\) counts the exponent-two Gaussian coordinates, \(T_4^{\mathrm{unimod}}\) is purely \(\Phi_4\), and \(T_8\) purely \(\Phi_8\). This is a two-adic decomposition, not an asserted global lattice product.

## Quadratic operator

Let \(E\) project onto one free \(R_6\)-coordinate in (10), and vanish on all other local summands, including \(M\). It is integral and commutes with \(\nu\); it need not be self-adjoint. Define

\[
P_0=-\nu^2E,\qquad S_0=P_0+P_0^*.
\]

On one \(R_6\)-coordinate, the two \(\Phi_4\) eigenvalues contribute two to \(\operatorname{Tr}(-\nu^2)\), and the four \(\Phi_8\) eigenvalues contribute zero. Hence

\[
\operatorname{Tr}P_0=2,\qquad
\operatorname{Tr}S_0=4.
\tag{11}
\]

More precisely, \(S_0\) has trace zero separately on every primitive-eighth eigenspace of \(\nu\). The traces of \(E\) and \(E^*\) on each such eigenspace are both one, so their contribution is \(-\zeta^2-\zeta^{-2}=0\).

On the \(\Phi_4\)-space, \(P_0=E\). Since \(E\) preserves both \(A\) and \(A^*\), (6)–(7) give

\[
B(\lambda,P_0\lambda)\in2\mathbb Z_2\quad(\lambda\in Q),
\qquad
B(x,P_0x)\in\tfrac12\mathbb Z_2\quad(x\in Q^*).
\tag{12}
\]

For arbitrary \(\lambda\in L\), the weight is integral at two because \(P_0\) is integral.

As in the [rational replacement argument](order-eight-ramified-glue.md#quadratic-state), choose a rational endomorphism \(P\) satisfying

\[
[P,\nu]=0,\qquad P|_{F}=0,\qquad
\operatorname{Tr}P=2,\qquad P-P_0\in4\operatorname{End}_{\mathbb Z_2}(L\otimes\mathbb Z_2),
\tag{13}
\]

where \(F=L^{\nu^2}\), and require \(S=P+P^*\) to have trace zero on every global primitive-eighth eigenspace. These are rational linear conditions: the last trace conditions can be expressed as \(\operatorname{Tr}(S\nu^j\pi_8)=0\), \(0\le j\le7\), with \(\pi_8=(1-\nu^4)/2\). Their affine space has the two-adic point \(P_0\); rational Gaussian elimination and density supply (13). Commutation and \(P|_F=0\) restrict the support to the global \(\Phi_4\oplus\Phi_8\) space.

Both statements in (12) persist. For the second, \(2x\in Q\) and the error in (13) give

\[
B(x,(P-P_0)x)=\frac14B(2x,(P-P_0)(2x))\in\mathbb Z_2.
\]

The rational state \(a_S\) has momentum zero-mode value \(B(p,Pp)\), oscillator action induced by \(S\), and the [reviewed critical identity](order-eight-ramified-glue.md#quadratic-state)

\[
\operatorname{Tr}_{U_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim U_n
=\frac{\dim U_n}{6}.
\tag{14}
\]

The state is fixed by \(g\), so it is defined on every actual canonical sector used below.

## Untwisted invariant part

Separate momentum and oscillator terms in the actual \(g^2\)-invariant projection. Let \(\mathcal B_j\) denote the momentum part with insertion \(g^j\), for \(j=0,2,4,6\). The terms \(\mathcal B_2,\mathcal B_6\) vanish because their momenta lie in \(F\), which \(P\) kills.

For momenta in \(Q\), every nonzero weight requires a nonzero \(\Phi_4\)-component. Its signed \(\nu\)-orbit has at least four elements; (12) makes the weighted theta contribution divisible by eight. The actual fourth phase is \(\pm1\), invariant on these signed orbits. Replacing it by one changes the contribution by a multiple of sixteen. The fourth oscillator ratio is \(\vartheta_4(2\tau)^{4u}\equiv1\pmod8\), as in the [primitive-moment calculation](order-eight-primitive-moment.md#phase-and-oscillator). Thus the sum \(\mathcal B_0+\mathcal B_4\) receives zero modulo sixteen from \(Q\): it is congruent to twice its ordinary weighted theta sum times \(\eta^{-24n}\).

A momentum outside \(Q\) but not in \(B_8\) has a nonzero primitive-eighth component and another nonzero rational constituent. Negation of the primitive-eighth component requires exponent four modulo eight. That exponent fixes all other constituents. Its signed orbit therefore has sixteen elements, giving another contribution divisible by sixteen.

For a nonzero momentum in \(B_8\), the signed orbit has exactly eight elements because \(\nu^4\lambda=-\lambda\). Its integral weight proves \(\Theta_{8,P}\in8\mathbb Z_2[[q]]\), but supplies no further factor two. Consequently

\[
\mathcal B_0+\mathcal B_4
\equiv\eta^{-24n}\Theta_{8,P}\pmod{16\mathbb Z_2((q))}.
\tag{15}
\]

The oscillator contribution is four-divisible coefficientwise. On the \(\Phi_4\)-space, its trace is four, exactly as in the [ramified untwisted calculation](order-eight-ramified-glue.md#untwisted-invariant-part). The \(\Phi_8\)-contribution vanishes for every insertion: each corresponding \(\nu\)-eigenspace has zero \(S\)-trace. Thus the complete untwisted invariant trace is congruent to the right side of (15) divided by four, modulo four.

## Twisted sector

The [structural defect formula](order-eight-ramified-glue.md#intrinsic-coordinate-and-defect), together with (1), gives \(D_4\ge4\). For \(4\nmid n\), one also has \(D_2\ge16\) and a total odd-sector contribution divisible by sixteen.

In the two primitive \(g^2\)-twisted sectors, fixed momenta lie in \(F\), so the momentum term is zero. The \(\Phi_8\) oscillator and vacuum terms vanish separately on the two \(g^2\)-eigenspaces with eigenvalues \(\pm i\). The \(\Phi_4\) part therefore has the same insertion as the [ramified primitive calculation](order-eight-ramified-glue.md#primitive-square-sector): its vacuum coefficient is \(1/4\), and its remaining oscillator coefficients are even. The uniform defect \(D_2\) makes every coefficient four-divisible. The canonical primitive sectors are the entire integer-grade spaces; no further division is introduced.

For the selected fourth-twisted sector, the momenta are \(p\in Q^*-z\), with \(z\in K\otimes\mathbb Q\), and \(Pz=0\). Their weights lie in \(\tfrac12\mathbb Z_2\) by (12). A nonzero weight requires a nonzero \(\Phi_4\)-component. Its \(\nu^2\)-orbit has two elements, and the actual integer-grade projection retains one full momentum-block multiplicity \(D_4\). The \(\nu\)-image is a second distinct \(\nu^2\)-orbit of the same weight. Hence the selected contribution is in

\[
2D_4\cdot\tfrac12\mathbb Z_2
\subseteq4\mathbb Z_2.
\tag{16}
\]

This does not assert a uniform defect on arbitrary selected fixed-momentum spaces.

The \(\Phi_4\) oscillator term is four-divisible by the same symmetric-power trace argument as in the [ramified selected-sector proof](order-eight-ramified-glue.md#selected-fourth-sector). The \(\Phi_8\) oscillator term is zero even after the canonical projection: separate each mode into its \(\nu^2\)-eigenspaces. On each fixed multidegree, the selecting action is scalar on the symmetric-power factor, while its \(S\)-trace is zero. The vacuum contribution on this half-integrally moded space also vanishes because its total \(S\)-trace is zero. Thus all three nonidentity canonical sectors of \(U\) have four-divisible critical trace.

Combining this with (14)–(15) proves (3). At odd \(n\), the order-four theorem gives \(12\mid\dim U_n\). Dividing (3) by two yields

\[
\frac{\dim U_n}{12}
\equiv\frac18\operatorname{CT}\bigl(\eta^{-24n}\Theta_{8,P}\bigr)
\pmod2.
\]

The [canonical tower congruence](order-eight-content-eight.md#arithmetic-consequence) is \(2\dim W_n\equiv\dim U_n\pmod{24}\) here. Finally,

\[
\phi(q)^{-24n}\equiv\phi(q^8)^{-3n}\pmod2,
\]

which proves (4) after dividing the weighted theta series by eight.

## Limit of an unweighted shortcut

Even an actual type-zero pure-\(\Phi_8\) action does not force every odd-half-norm theta coefficient to be divisible by sixteen. The following lattice supplies a direct example.

Let \(O_{23}\) be the odd unimodular shorter Leech lattice, whose rank 23, determinant one, and minimum three are recorded in the [Nebe–Sloane catalogue](https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/P23.1.html). Put \(P_{24}=\mathbb Z\perp O_{23}\), choose a characteristic vector \(w\in P_{24}\), and write

\[
I=P_{24}^4,\qquad \kappa=(w,w,w,w),\qquad
J=I_{\mathrm{even}}\cup(\kappa/2+I_{\mathrm{even}}).
\tag{17}
\]

Characteristic norms of the odd unimodular rank-24 lattice \(P_{24}\) are positive multiples of eight. Thus \(\kappa/2\) has even norm, pairs integrally with \(I_{\mathrm{even}}\), and has double in that sublattice. The index-two extension in (17) is even unimodular of rank 96.

The negative four-cycle \((x_1,x_2,x_3,x_4)\mapsto(-x_4,x_1,x_2,x_3)\) preserves \(I_{\mathrm{even}}\). Its change to \(\kappa/2\) is \((-w,0,0,0)\), also in \(I_{\mathrm{even}}\), so it preserves \(J\) and satisfies \(\nu^4=-1\). Its standard lift has order eight because \(B(x,\nu^4x)=-x^2\) is even. The primitive-eighth multiplicity is 24, giving vacuum energy \(11\cdot24/64=33/8\); the lift is type zero.

Each vector in \(w/2+P_{24}\) has norm at least two, since its double is characteristic. Hence the added shadow part of (17) has minimum at least eight. The roots in \(I_{\mathrm{even}}\) come only from its four \(\mathbb Z\)-coordinates and form \(D_4\). Therefore

\[
\Theta_J(q)=1+24q+\cdots,
\qquad 24\not\equiv0\pmod{16}.
\]

This excludes the proposed unweighted coefficientwise shortcut. It neither violates Lin–Pei nor settles the weighted critical condition (4).

## Review

The local module proof and coefficient pairing received independent complete derivations. The author, main arithmetic reviewer, separate dyadic reviewer, two additional reviewers, and research lead freshly read and passed the complete saved note, including the mixed Gaussian split, rational replacement, canonical fourth-sector projection, oscillator cancellation, and shell filter. The rational-space notation for the fourth shift was corrected during review. The actual rank-96 example and its primary catalogue input were independently checked, and every local file and heading link was verified. No vanishing of (4) is claimed. Final review status: **PASS**.
