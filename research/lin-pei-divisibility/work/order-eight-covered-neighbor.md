# Covered neighbor of the remaining exponent-two branch

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. In the remaining \(b_0=0\) case of the [opposite-involution theorem](order-eight-opposite-involution.md), an actual equivariant two-neighbor reaches the [ramified-coordinate theorem](order-eight-ramified-glue.md). Compatible lifts give an exact character transfer. The resulting divisibility by 48 remains open.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\nu\) of order eight and \(h\) fixed by \(\nu\). Retain the full bilinear content-eight hypotheses on

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1),
\]

and the nontrivial exponent-two complement-glue hypothesis. Assume \(b_0=b_1=0\), where \(b_j\) counts Gaussian Smith exponents \(j\) in the local complement. There is a positive definite even unimodular two-neighbor \(L'\), preserved by \(\nu\), with

\[
(L')^\nu=K,\qquad L'\cap\ker(\nu+1)=N,\qquad
(L')^{\nu^2}=F:=L^{\nu^2},
\]

and local Gaussian multiplicities

\[
\boxed{(b_0',b_1',b_2')=(0,2,b_2-2).}
\tag{1}
\]

There is an actual order-eight type-zero lift \(g'\) on \(V_{L'}\) agreeing with \(g\) on the common lattice subalgebra. Set

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
U'=V_{L'}^{\operatorname{orb}((g')^2)},\qquad
\Omega=V_L^{\operatorname{orb}(g^4)},\qquad
\Omega'=V_{L'}^{\operatorname{orb}((g')^4)}.
\]

Then, with characters normalized by \(q^{L_0-n}\),

\[
\boxed{2(\operatorname{ch}U'-\operatorname{ch}U)
=\operatorname{ch}\Omega'-\operatorname{ch}\Omega.}
\tag{2}
\]

The ramified-coordinate theorem gives \(24\mid\dim U'_n\) when \(4\nmid n\). For odd \(n\), the original \(W=V_L^{\operatorname{orb}(g)}\) therefore satisfies

\[
\boxed{12\mid\dim W_n
\quad\Longleftrightarrow\quad
48\mid\bigl(\dim\Omega'_n-\dim\Omega_n\bigr).}
\tag{3}
\]

The right side of (3) is not established here. The original even-\(n\) cases are already covered by the [complement-glue theorem](order-eight-complement-glue.md) and the general divisor three.

## Neighbor construction

Use the [rank-six local decomposition](order-eight-exponent-two-glue.md#local-module)

\[
L_2:=L\otimes\mathbb Z_2=M\perp T,\qquad
M\cong\mathbb Z_2[C_8]^r,\qquad
T=M_6\perp T_8,\qquad M_6\cong R_6^m,
\]

\[
R_6=\mathbb Z_2[X]/(f_6),\qquad
f_6=X^6+X^4+X^2+1,\qquad m=b_2>0.
\]

Here \(T_8\) is purely primitive-eighth. The \(\Phi_4\)-lattice \(A=T\cap\ker(\nu^2+1)\) satisfies \(A=2A^*\), and \(C=B|_A/2\) is even unimodular. With \(O=\mathbb Z_2[i]\), \(i=\nu\), choose a free \(R_6\)-coordinate generator \(x_i\) so that \(a_i=(1+\nu^4)x_i\) belongs to an \(O\)-basis of \(A\). In particular, \(m\) is even and at least two.

Choose a global vector \(x\in L\cap(F\otimes\mathbb Q)^\perp\) whose two-adic image is congruent to \(x_i\) modulo four in that moving lattice. Such a choice exists by density of the integral lattice in its two-adic completion. Put

\[
c(X)=(X^2+1)(X-1)^3,\qquad
d(X)=1+X-2X^2+2X^3,\qquad
v=c(\nu)x,\qquad z=d(\nu)x.
\tag{4}
\]

Since \(f_6(\nu)x=0\) and \(c\) vanishes on the \(\Phi_4\)-space, \(v\) lies in the global pure \(\Phi_8\)-space. Modulo two, \(R_6\cong\mathbb F_2[\varepsilon]/(\varepsilon^6)\) with \(\varepsilon=X-1\), and \(c=\varepsilon^5\). Thus \(v\notin2L\).

Writing \(a_j=B(x,\nu^jx)\), direct reduction modulo \(f_6\) gives

\[
v^2=8(5a_0+5a_2+7a_3),\qquad
w:=\frac{\nu v-v}{2}
=(-2\nu^5+3\nu^4-4\nu^3+3\nu^2-2\nu)x\in L.
\tag{5}
\]

Norm invariance gives \(B(v,w)=-w^2\in2\mathbb Z\). Hence

\[
L_0=\{\lambda\in L:B(v,\lambda)\in2\mathbb Z\},\qquad
L'=L_0\cup(v/2+L_0)
\tag{6}
\]

defines an even unimodular two-neighbor: \([L:L_0]=2\), \((v/2)^2\in2\mathbb Z\), and \(v/2\) pairs integrally with \(L_0\). Moreover \(\nu v\equiv v\pmod{2L}\) preserves \(L_0\), and \(w\in L_0\) preserves the added coset. Thus \(\nu L'=L'\).

## Changed Gaussian coordinate

The identity

\[
(1-X^4)d(X)=c(X)\pmod{f_6(X)}
\]

shows that

\[
\pi_8z=v/2,\qquad
\pi_4z=(3-i)a/2,\qquad a=(1+\nu^4)x,
\tag{7}
\]

where \(\pi_4,\pi_8\) denote the two rational projections on the moving space. Since \(B(v,z)=v^2/2\) is even, \(z\in L_0\). Consequently \(v/2-z\) supplies a new pure \(\Phi_4\)-vector in \(L'\).

The regular component of \(x\) is divisible by four, so the regular component of \(v/2\) is integral. Locally the neighbor therefore keeps the same orthogonal regular summand \(M\). Write \(a_T\) for the \(T\)-component of \(a\). It is \(O\)-primitive because \(a_T\equiv a_i\pmod{4A}\). With \(\pi=1+i\), equation (7) and \((3-i)/2=(2+i)/\pi\) give exactly

\[
A'=A+Oa_T/\pi.
\tag{8}
\]

Indeed \(Q=L^{\nu^4}\) lies in \(L_0\), and (7) produces a nontrivial new coset in \((L')^{\nu^4}/Q\), whose order is two.

Extend \(a_T\) to an \(O\)-basis of \(A\), and let \(H_C\) be the Hermitian Gram matrix of \(C\). It is unimodular with even diagonal. In the basis obtained by dividing the first coordinate by \(\pi\), the Hermitian matrix \(H'\) of \(B|_{A'}\) has every entry divisible by \(\pi\). Its first diagonal entry is even, and

\[
(H'/\pi)\bmod\pi=
\begin{pmatrix}0&u\\u^{\mathsf T}&0\end{pmatrix},\qquad u\ne0.
\]

The nonzero row follows from unimodularity of \(H_C\) and its even diagonal. This matrix has rank two. Also

\[
v_\pi(\det H')=v_\pi(2^{m-1}\det H_C)=2m-2.
\]

Exactly two Smith valuations are therefore one, and the remaining \(m-2\) are two. This proves (1).

Finally, \(F\subset L_0\), because \(v\perp F\). The added coset cannot meet the rational \(F\)-space: its \(T\)-projection differs from an element of \(T\) by \(v_T/2\notin T\). Hence \((L')^{\nu^2}=F\), and its fixed and minus-one intersections are exactly \(K,N\).

## Compatible actual lift

Choose a standard lift \(\widehat\nu'\) to \(V_{L'}\), and first set \(g'_0=\widehat\nu'e^{2\pi i h_0}\). Its eighth power is trivial. To see this, the standard-lift eighth-power sign on a lattice vector \(\lambda\) is \((-1)^{B(\lambda,\nu^4\lambda)}\). For \(\lambda=x_0+v/2\), \(x_0\in L_0\), one has

\[
B(\lambda,\nu^4\lambda)
=B(x_0,\nu^4x_0)-B(v,x_0)-v^2/4
\equiv B(x_0,\nu^4x_0)\pmod2.
\tag{9}
\]

Also \(B(h,v)=0\). The sign and shift factor thus equal those for \(x_0\in L\), where \(g^8=1\). The lattice isometry still has order eight, so \(g'_0\) has actual order eight. Its twisted ground weight is unchanged: the moving eigenvalues, fixed lattice \(K\), and fixed shift \(h\) are the same. Thus it is type zero.

Choose the standard lifts in sign-valued central extensions of the two lattices. Their restricted cocycles on the common free abelian lattice \(L_0\) have the same commutator, so a \(\{\pm1\}\)-valued cochain identifies them. In this identification the two lift functions remain sign-valued. Their ratio is therefore a finite character \(\delta:L_0\to\{\pm1\}\). Both standard lifts fix the lattice vectors in \(K=(L_0)^\nu\), so \(\delta|_K=1\). It therefore defines a character of \((\nu-1)L_0\). A Smith basis extends this finite character to the rational Heisenberg torus, yielding \(t\in L\otimes\mathbb Q\) with

\[
\delta(\lambda)=e^{2\pi i B(t,(\nu-1)\lambda)}
\qquad(\lambda\in L_0).
\]

Set \(T_t=e^{2\pi i t_0}\) and \(g'=T_tg'_0T_t^{-1}\), choosing \(\delta\) as the old-to-new lift ratio. Then \(g'|_{V_{L_0}}=g|_{V_{L_0}}\). Conjugation preserves order and type, proving the asserted compatible actual lift. Every nonidentity power has nontrivial moving oscillator space, so the usual positivity condition for these cyclic orbifolds holds.

## Exact character transfer

Put \(\sigma=g^2\), \(\sigma'=(g')^2\), and use their canonical order-four trace functions \(T_{i,j}\), \(T'_{i,j}\), for \(i,j\in\mathbb Z/4\mathbb Z\). The ordinary square-twining functions agree:

\[
T'_{0,1}=T_{0,1}.
\tag{10}
\]

Indeed their fixed momentum lattice is the same \(F\subset L_0\), the actions agree on the corresponding lattice vectors, and the Heisenberg actions are identical. Type zero and central charge \(24n\) give exact canonical \(SL_2(\mathbb Z)\)-covariance. Its orbit of \((0,1)\) consists of all twelve primitive pairs modulo four, so

\[
T'_{i,j}=T_{i,j}\qquad\text{if }\gcd(i,j,4)=1.
\tag{11}
\]

The other four pairs are \((0,0),(0,2),(2,0),(2,2)\). Their sum is \(2\operatorname{ch}\Omega\), and the corresponding primed sum is \(2\operatorname{ch}\Omega'\). In particular, \(T_{2,0}\) is the full \(g^4\)-twisted character, and \(T_{2,2}\) is its canonical involution insertion: their sum is twice its whole integer-weight part. This follows directly from the canonical order-four weights \(ij/4\pmod1\), so there is no additional normalization phase.

The cyclic orbifold character formula now reads

\[
\operatorname{ch}U
=\frac14\sum_{\gcd(i,j,4)=1}T_{i,j}
+\frac12\operatorname{ch}\Omega.
\tag{12}
\]

Subtracting its primed version and using (11) proves (2) coefficientwise. This argument uses only the two actual cyclic orbifolds and their compatible untwisted actions.

For odd \(n\), the [existing canonical tower congruence](order-eight-content-eight.md#arithmetic-consequence) gives \(12\mid\dim W_n\) if and only if \(24\mid\dim U_n\). Equation (1) places \(U'\) under the ramified-coordinate theorem, so \(24\mid\dim U'_n\). Taking the critical coefficient of (2) proves (3). Neither a two-neighbor relation alone nor (2) supplies the remaining factor 48.

## Review

The author, supervising arithmetic reviewer, separate dyadic reviewer, and independent cyclotomic reviewer freshly read and passed the complete saved note. The reviews checked global approximation, the unchanged fixed lattice, Gaussian Smith valuations, actual lift order and type, rational torus matching, and both factors in the canonical character transfer. Every local file and heading reference resolves. No vanishing of the residual difference in (3) is claimed. Final review status: **PASS**.
