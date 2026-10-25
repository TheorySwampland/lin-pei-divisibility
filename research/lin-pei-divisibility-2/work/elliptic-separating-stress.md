# Elliptic separating stress coefficient

Research date: 2026-10-25. Status: exact selected coefficient identity and both-prime equivalence, with a limitation of stress-only sewing. No arithmetic bound for the selected coefficient is proved, and no VOA counterexample is constructed.

Let \(V\) satisfy the [specified hypotheses](../input/01-lin-pei-divisibility.md), with \(c=24n\) and character \(Z(\tau)=P(j(\tau))\), where \(P\in\mathbb Z[X]\) is monic of degree \(n\). The first allowed nonconstant separating sewing coefficient at \((i,i)\), after projection onto the vacuum Virasoro subalgebra and division by \(E_4(i)^2\), is

\[
\boxed{K_4(V)=\frac{\bigl(nP(1728)+51840P'(1728)\bigr)^2}{17280n(60n+11)}.}
\tag{1}
\]

Consequently, the Lin–Pei assertion for \(V\) is equivalent to \(cK_4(V)\) being integral at both \(2\) and \(3\). The projection is a canonical complex orthogonal projection; its integrality is not asserted. The full weight-four sewing coefficient also contains a nonvacuum contraction that is not determined by this calculation.

## Sewing convention

Use Zhu square-bracket modes \(L[m]\), with conformal vector \(\widetilde\omega=\omega-c\mathbf1/24\), and normalize the square-bracket invariant bilinear form by \(\langle\mathbf1,\mathbf1\rangle=1\). Put

\[
F_u(\tau)=\operatorname{Tr}_V\!\left(o(u)q^{L(0)-c/24}\right),
\qquad D=q\frac{d}{dq}.
\]

The separating sewing convention is

\[
Z_V^{(2)}(\tau_1,\tau_2,\epsilon)
=\sum_{k\ge0}\epsilon^k
\sum_{u\in\mathcal B_k}F_u(\tau_1)F_{u^\vee}(\tau_2),
\tag{2}
\]

where \(\mathcal B_k\) is a basis of \(V[k]\), and \(u^\vee\) denotes its dual for the square-bracket form. This is the formal definition in [Mason–Tuite, equation (155)](https://library.slmath.org/books/Book57/files/40mason.pdf). No convergence or integral inverse Gram matrix is needed to extract one coefficient.

The standard Eisenstein series in this note have constant term one. The Eisenstein series used in the cited Zhu recursion are instead

\[
E_2^{\mathrm{Zhu}}=-\frac{E_2}{12},
\qquad E_4^{\mathrm{Zhu}}=\frac{E_4}{720}.
\tag{3}
\]

These factors follow from the Bernoulli normalization in [Gilroy–Tuite, Definition 2.1](https://arxiv.org/html/1511.07664#S2.SS1).

## Elliptic selection

For \(u\in V[k]\), holomorphic Zhu modularity makes \(F_u\) a scalar weakly holomorphic modular form of weight \(k\) with trivial multiplier. At the two elliptic points,

\[
F_u(i)=i^kF_u(i),
\qquad
F_u(\rho)=(\rho+1)^kF_u(\rho),
\qquad \rho=e^{2\pi i/3}.
\tag{4}
\]

Thus the formal series (2) satisfies

\[
\begin{aligned}
Z_V^{(2)}(i,i,\epsilon)&\in\mathbb C[[\epsilon^4]],\\
Z_V^{(2)}(\rho,\rho,\epsilon)&\in\mathbb C[[\epsilon^6]],\\
Z_V^{(2)}(i,\rho,\epsilon)&\in\mathbb C[[\epsilon^{12}]].
\end{aligned}
\tag{5}
\]

The corresponding constant terms are \(P(1728)^2\), \(P(0)^2\), and \(P(1728)P(0)\). Stabilizer covariance over \(\mathbb C\) places no divisibility condition on those constants. Any arithmetic consequence needs an additional integral structure or a selected denominator statement.

## Weight-four projection

The weight-four subspace \(U[4]\) of the vacuum Virasoro subalgebra \(U=L(c,0)\) is spanned by

\[
b=L[-4]\mathbf1,
\qquad d=L[-2]^2\mathbf1.
\]

Virasoro commutators give

\[
\langle b,b\rangle=5c,
\qquad \langle b,d\rangle=3c,
\qquad \langle d,d\rangle=\frac{c(c+8)}2.
\tag{6}
\]

Therefore

\[
a_4=d-\frac35b,
\qquad \langle a_4,b\rangle=0,
\qquad N_4:=\langle a_4,a_4\rangle=\frac{c(5c+22)}{10}.
\tag{7}
\]

Both norms in the orthogonal basis \((b,a_4)\) are nonzero for \(c=24n\). Moreover \(b=\tfrac12L[-1]^2\widetilde\omega\), so its torus one-point function vanishes. The second Zhu recursion gives

\[
F_{a_4}=F_d
=\left(D^2-\frac16E_2D+\frac{c}{1440}E_4\right)Z.
\tag{8}
\]

For the exact recursion before the normalization (3), see [Mason–Tuite, equations (201)–(202) and the displayed calculation immediately following (202)](https://library.slmath.org/books/Book57/files/40mason.pdf). It uses \(F_{\widetilde\omega}=DZ\), \(L[0]\widetilde\omega=2\widetilde\omega\), and \(L[2]\widetilde\omega=(c/2)\mathbf1\).

The standard differential identities imply

\[
Dj=-\frac{E_4^2E_6}{\Delta},
\qquad E_6(i)=0,
\qquad DE_6(i)=-\frac12E_4(i)^2,
\]

and hence

\[
Dj(i)=0,
\qquad D^2j(i)=\frac{E_4(i)^4}{2\Delta(i)}=864E_4(i).
\tag{9}
\]

Substituting \(Z=P(j)\) and \(c=24n\) into (8) now gives

\[
\frac{F_{a_4}(i)}{E_4(i)}
=864P'(1728)+\frac n{60}P(1728)
=\frac{nP(1728)+51840P'(1728)}{60}.
\tag{10}
\]

Since the \(b\)-trace vanishes, the entire \(U[4]\) contribution to the coefficient of \(\epsilon^4\) in (2) is \(F_{a_4}(i)^2/N_4\). Dividing by \(E_4(i)^2\) proves (1). This is a bilinear square, not an absolute square, and the derivation assumes no unitary structure.

## Arithmetic equivalence

Set \(A=nP(1728)+51840P'(1728)\in\mathbb Z\). Equation (1) gives

\[
\boxed{cK_4(V)=\frac{A^2}{720(60n+11)}.}
\tag{11}
\]

The factor \(60n+11\) is coprime to \(6\), while

\[
v_2(720)=4,
\qquad v_3(720)=2,
\qquad A\equiv nP(1728)\pmod{12}.
\]

It follows, including the case \(A=0\), that

\[
\begin{aligned}
cK_4(V)\in\mathbb Z_{(2)}
&\Longleftrightarrow 4\mid nP(1728),\\
cK_4(V)\in\mathbb Z_{(3)}
&\Longleftrightarrow 3\mid nP(1728).
\end{aligned}
\tag{12}
\]

Here \(\mathbb Z_{(p)}\) consists of rational numbers whose denominator is not divisible by \(p\). Since \(1728\equiv0\pmod{24}\), and the established [constant-term lemma](../../lin-pei-divisibility/work/modular-route.md#constant-term-lemma) gives \(\dim V_n\equiv P(0)\pmod{24}\), equation (12) proves the exact equivalence

\[
\boxed{
\frac{12}{\gcd(12,n)}\mid\dim V_n
\quad\Longleftrightarrow\quad
cK_4(V)\in\mathbb Z_{(2)}\cap\mathbb Z_{(3)}.
}
\tag{13}
\]

Equivalently, the selected coefficient would have to satisfy

\[
v_2(K_4(V))\ge-3-v_2(n),
\qquad
v_3(K_4(V))\ge-1-v_3(n).
\tag{14}
\]

No restriction at primes dividing \(5(60n+11)\) is part of this statement. Thus (13) neither asks for global rational integrality nor follows from a generic complex sewing identity. It identifies exactly the arithmetic statement still to be proved.

## Full coefficient and Ward limitation

Because (6) is nondegenerate, there is a canonical orthogonal decomposition

\[
V[4]=U[4]\perp R_4,
\qquad R_4=U[4]^\perp.
\]

With a basis \(r_\alpha\) of \(R_4\) and inverse Gram matrix \(G_R^{-1}\), the actual full coefficient obeys

\[
\frac{[\epsilon^4]Z_V^{(2)}(i,i,\epsilon)}{E_4(i)^2}
=K_4(V)+\frac1{E_4(i)^2}
\sum_{\alpha,\beta}(G_R^{-1})_{\alpha\beta}
F_{r_\alpha}(i)F_{r_\beta}(i).
\tag{15}
\]

The complement includes descendants of nonvacuum primary vectors, not just weight-four primaries. Neither the inverse Gram matrix nor the orthogonal projection is assumed integral. The extra contraction is not fixed by the stress recursion applied to the character; even an arithmetic bound on the full coefficient would not isolate (14) without further information about this term. This calculation makes no rationality assertion for the extra contraction of an arbitrary complex VOA.

There is also a precise scope limit on all vacuum-Virasoro Ward arguments. Suppose a formal character \(Z=P(j)\) has a nonnegative integral primary expansion

\[
Z(q)=\frac{q^{-n}}{\prod_{m\ge1}(1-q^m)}
\left(1-q+\sum_{h\ge1}m_hq^h\right),
\qquad m_h\in\mathbb Z_{\ge0}.
\tag{16}
\]

At \(c=24n>1\), the positive-weight Verma modules \(M(c,h)\), \(h>0\), are irreducible, and the quotient of the vacuum Verma module by \(L_{-1}\mathbf1\) is \(L(c,0)\). The Kac-determinant argument, including \(c=24\), is recorded in the [Virasoro positivity lemma](unitarity-reduction.md#virasoro-positivity). In particular, there are no omitted positive-weight singular-vector corrections in (16).

The graded direct sum

\[
\mathcal M_Z=L(c,0)\oplus\bigoplus_{h\ge1}M(c,h)^{\oplus m_h}
\tag{17}
\]

is therefore an honest positive-energy module for the Virasoro VOA \(U=L(c,0)\), finite-dimensional in every degree, with character \(Z\). Traces of all vacuum-Virasoro states on \(\mathcal M_Z\) are defined coefficientwise and satisfy the genus-one stress Ward recursions. They also define the formal vacuum-Virasoro sewing series

\[
\mathcal S_Z^{\mathrm{Vir}}(\tau_1,\tau_2,\epsilon)
=\sum_{k\ge0}\epsilon^k
\sum_{u\in\mathcal B_k^U}
\operatorname{Tr}_{\mathcal M_Z}\!\left(o(u)q_1^{L(0)-c/24}\right)
\operatorname{Tr}_{\mathcal M_Z}\!\left(o(u^\vee)q_2^{L(0)-c/24}\right).
\tag{18}
\]

This uses only the nondegenerate invariant form on \(U\). It is the sewing construction for the Virasoro VOA with the handle traces taken over its modules. The formal Ward recursion remains valid with module traces; see [Gilroy–Tuite, Remarks 3.4 and 4.4, and Proposition 6.3](https://arxiv.org/html/1511.07664). Its weight-four coefficient at \((i,i)\), divided by \(E_4(i)^2\), is exactly (1). This argument constructs the direct sum explicitly, so it does not assume complete reducibility of an arbitrary positive-energy module.

Consequently, a formal character passing (16) already supports this entire restricted stress calculation. The established [positive formal characters](../../lin-pei-divisibility/work/modular-route.md#all-order-formal-obstruction) include violations of (13), so stress Ward identities and vacuum-Virasoro sewing alone cannot force the selected arithmetic bound. Equation (18) supplies neither vertex products among the nonvacuum primary states nor a full \(V\)-sewing amplitude satisfying all mapping-class and factorization constraints. A successful use of (13) must add actual nonvacuum multiplication or an arithmetic structure controlling the selected contraction.

## Spectral deformation application

For the one-copy endpoint in the [positive spectral deformation](positive-spectral-deformation.md), write \(\widetilde P(X)=X^MP(X)+s\) and \(N=n+M\), so the formal central charge is \(\widetilde c=24N\). For every \(M\ge1\), the numerator in (11) becomes

\[
\widetilde A
=Ns+1728^M\bigl((N+30M)P(1728)+51840P'(1728)\bigr),
\tag{19}
\]

using \(51840=30\cdot1728\). Thus

\[
\widetilde cK_4(\widetilde P)\in\mathbb Z_{(2)}\cap\mathbb Z_{(3)}
\quad\Longleftrightarrow\quad12\mid Ns.
\tag{20}
\]

This is exactly the formal critical residue condition. More precisely, if \(4\nmid Ns\), then \(v_2(\widetilde cK_4)=2v_2(Ns)-4\); if \(3\nmid Ns\), then \(v_3(\widetilde cK_4)=-2\). Under the positivity hypotheses in the linked construction, (17)–(18) still supply its restricted stress sewing. Hence this selected coefficient detects the deformation's arithmetic failure but its stress Ward identities do not exclude the deformation.
