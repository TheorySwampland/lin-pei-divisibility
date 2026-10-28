# A quadratic cyclic operation on the complete trace source

Research date: 2026-10-28. This note constructs an integral \(C_4\)-Tate operation retaining the second dyadic bit of the complete trace source. On the remaining branch, its value is \(2\mathcal T_2\bmod4R\), whose division by four is the distinguished discriminant quadratic value. The operation has a natural comparison with a genuine fourfold cyclic tensor operation after restriction to an underlying \(\mathbb Z_2\)-lattice. Neither comparison forces vanishing. In fact, the bare quadratic coevaluation class always has exact order four, so an unconditional norm-nullity assertion for that entire source is impossible. These are author derivations, without an independent-review claim.

## Source and normalization

Use the arithmetic representative and conformal integral seed supplied by [arithmetic specialization](arithmetic-finite-presentation.md) and the [global seed theorem](conformal-dvr-seed.md). Work at a prime over two; let \(R\) be its DVR and \(K\) its fraction field. The [even replacement](discriminant-quadratic.md#an-even-grade-two-seed-can-be-arranged) has grade two

\[
M=R\omega+2S_2.
\tag{1}
\]

Here \(S\) denotes the seed before replacement. The stronger divisibility following from this same construction is useful:

\[
B(M,M)\subseteq2R,
\qquad B(x,x)\in4R\quad(x\in M).
\tag{2}
\]

Indeed, \(B(\omega,\omega)=12n\), \(B(\omega,2s)=2B(\omega,s)\), and \(B(2s,2t)=4B(s,t)\). For \(x=a\omega+2s\), the diagonal is \(12na^2+4aB(\omega,s)+4B(s,s)\). Thus

\[
\beta=B/2\colon M\otimes_R M\longrightarrow R
\tag{3}
\]

is an integral symmetric form with even diagonal. No perfectness is asserted.

Let \(P\) be the grade-\(n\) lattice of the replaced seed, \(E=P\otimes_RP^\#\), and \(c=\sum_i e_i\otimes e^i\in E\) its actual coevaluation. Retain the full descendant map

\[
\Phi(u\otimes v)=(-1)^n\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}L_1^{[j]}v.
\tag{4}
\]

The [complete trace calculation](discriminant-trace.md#scope-and-source) gives an integral mixed-source map \(\Phi\colon E\to M^\#\) and

\[
\Phi(c)=\tau=\frac D{12}\omega,
\qquad \mathcal T_2=B(\tau,\tau)=\frac{nD^2}{12}.
\tag{5}
\]

No product of two arbitrary dual-lattice states is used below.

Focus on the odd-\(n\) branch of the weaker integral trace condition, where \(D\) is even. It includes the potential failure \(v_2(D)=1\). On this branch

\[
x=2\tau=\frac D6\omega\in M.
\tag{6}
\]

Define a full finite free sublattice of the original mixed source by

\[
F=\{z\in E:2\Phi(z)\in M\},
\qquad \psi=2\Phi|_F\colon F\longrightarrow M.
\tag{7}
\]

It is full because \(M^\#/M\) is finite. Equation (6) gives \(c\in F\), and \(\psi(c)=x\). The definition restricts the source by a finite integrality condition; it does not replace \(c\) by a perfect coevaluation.

## The relative cyclic norm

For any finite free \(R\)-module \(A\), let \(\sigma\) exchange the factors of \(T=A\otimes_R A\), and let the generator \(g\) of \(C_4\) act by \(\sigma\). This action is inflated from \(C_4\twoheadrightarrow C_2\). Its norm is

\[
N_4=1+g+g^2+g^3=2(1+\sigma).
\tag{8}
\]

Set

\[
\mathfrak Q'_1(A)=\widehat H^0(C_4,T)
=T^\sigma/2(1+\sigma)T,
\qquad
\mathfrak Q_1(A)=\widehat H^0(C_2,T)
=T^\sigma/(1+\sigma)T.
\tag{9}
\]

For a basis \(a_1,\ldots,a_r\), the invariant lattice has basis \(d_i=a_i\otimes a_i\) and \(s_{ij}=a_i\otimes a_j+a_j\otimes a_i\), \(i<j\). Consequently

\[
\mathfrak Q'_1(A)\cong(R/4R)^r\oplus(R/2R)^{\binom r2},
\qquad
\mathfrak Q_1(A)\cong(R/2R)^r.
\tag{10}
\]

The natural reduction from the first group to the second loses the classes \(2d_i\) and all \(s_{ij}\). This is exactly the part capable of retaining the second bit.

There is a natural quadratic operation

\[
\delta_A\colon A/2A\longrightarrow\mathfrak Q'_1(A),
\qquad \bar a\longmapsto[a\otimes a].
\tag{11}
\]

Changing \(a\) to \(a+2b\) changes its tensor square by

\[
2(a\otimes b+b\otimes a)+4b\otimes b
=N_4(a\otimes b+b\otimes b),
\tag{12}
\]

so (11) is well defined, and its polarization is

\[
\delta_A(\bar a+\bar b)-\delta_A(\bar a)-\delta_A(\bar b)
=[a\otimes b+b\otimes a].
\tag{13}
\]

Equations (8)–(13) are direct integral calculations valid over the ramified DVR as well. The literature construction is Kaledin's \(Q'_1\), distinguished from his genuine fourfold \(Q_2\): see [Kaledin, *Witt vectors as a polynomial functor*, arXiv:1602.04254v3, equations (2.4)–(2.6)](https://arxiv.org/html/1602.04254v3#S2.SS1). The cited work treats Witt lifts of perfect residue fields, including Frobenius twists; the elementary formulas here do not import those additional hypotheses.

## Evaluation on the actual OPE source

The integral symmetric pairing on \(F\)

\[
b_F(z,w)=\beta(\psi z,\psi w)
\tag{14}
\]

sends \(N_4(z\otimes w)\) to \(4b_F(z,w)\). It therefore induces the actual-source evaluation

\[
\epsilon_\Phi\colon\mathfrak Q'_1(F)\longrightarrow R/4R.
\tag{15}
\]

Every occurrence of \(\psi\) in (14) retains all terms in (4). At the canonical source,

\[
\boxed{\epsilon_\Phi(\delta_F(c))
=\frac{B(2\tau,2\tau)}2
=2\mathcal T_2\pmod{4R}.}
\tag{16}
\]

Let \(t=\tau+M\in M^\#/M\), and let \(q(t)=B(\tau,\tau)/2\bmod R\). Under the canonical injection \(R/4R\to K/R\), \(a\bmod4R\mapsto a/4\bmod R\), equation (16) becomes

\[
\boxed{\epsilon_\Phi(\delta_F(c))/4=q(t).}
\tag{17}
\]

Multiplication by the specified \(n\) recovers the marked obstruction \(nq(t)\). For \(n\) odd and \(D\) even,

\[
\epsilon_\Phi(\delta_F(c))=0
\quad\Longleftrightarrow\quad
\mathcal T_2\in2R
\quad\Longleftrightarrow\quad 4\mid D.
\tag{18}
\]

The last equivalence is the usual rational-integer valuation calculation: \(v_2(\mathcal T_2)=2v_2(D)-2\), with \(n\) odd. Ramification multiplies its valuation by \(v_\pi(2)\) and does not change it.

Because (3) has even diagonal, the operation lands in \(2R/4R\). Its reduction modulo two is automatically zero. The ordinary \(C_2\) scalar evaluation therefore cannot see this obstruction. If \(v_2(D)=1\), the value in (16) is nonzero and (17) is the half-class. This is a construction of the missing bit, not a proof that the hypothetical branch occurs or is excluded.

## Comparison with a genuine fourfold cyclic tensor

The action in (8) has order two. It must not be described as the cyclic rotation of the four original alternating primal and dual legs: that rotation would interchange \(P\) and \(P^\#\), which need not be the same lattice.

There is nevertheless a canonical comparison at the level of Tate quotients. First take \(A\) finite free over \(\mathbb Z_2\), and put

\[
\mathfrak Q_2(A)=\widehat H^0(C_4,A^{\otimes4}),
\tag{19}
\]

where \(C_4\) now rotates the four tensor factors. In a basis, the only surviving orbits have lengths one and two: a length-four orbit sum is itself a norm. Thus the following assignments define an isomorphism:

\[
\begin{aligned}
\Theta_A\colon\mathfrak Q'_1(A)&\xrightarrow{\sim}\mathfrak Q_2(A),\\
[a_i\otimes a_i]&\longmapsto[a_i^{\otimes4}],\\
[a_i\otimes a_j+a_j\otimes a_i]
&\longmapsto[a_i\otimes a_j\otimes a_i\otimes a_j
+a_j\otimes a_i\otimes a_j\otimes a_i].
\end{aligned}
\tag{20}
\]

This is independent of the basis. To see naturality, expand \(a=\sum_i u_i a_i\). The diagonal coefficients of \(a^{\otimes2}\) and \(a^{\otimes4}\) agree modulo four because \(u_i^2\equiv u_i^4\pmod4\); the surviving mixed coefficients agree modulo two because \(u_iu_j\equiv u_i^2u_j^2\pmod2\). Hence \(\Theta_A(\delta_A(a))=[a^{\otimes4}]\). These diagonal classes generate the quadratic quotient, since (13) supplies every mixed generator. This proves the comparison in the required case. It is the length-two specialization of [Kaledin, Proposition 2.6 and Corollary 2.7](https://arxiv.org/html/1602.04254v3#S2.SS3); the trace-functor compatibility is his [Proposition 4.3](https://arxiv.org/html/1602.04254v3#S4.SS2).

For a general dyadic \(R\), (20) cannot simply be asserted \(R\)-linearly: the congruence \(u^2\equiv u^4\pmod4\) need not hold in \(R\). Complete \(R\), retain the finite free underlying \(\mathbb Z_2\)-lattice \(F_{\mathbb Z_2}\), and take all tensors in (19)–(20) over \(\mathbb Z_2\). The original \(R\)-valued pairing (14) remains a \(\mathbb Z_2\)-bilinear pairing, so it induces an \(R/4R\)-valued map on \(\mathfrak Q'_1(F_{\mathbb Z_2})\). Transport through \(\Theta\) gives

\[
\widetilde\epsilon_\Phi\colon
\widehat H^0(C_4,F_{\mathbb Z_2}^{\otimes4})\longrightarrow R/4R,
\qquad
\widetilde\epsilon_\Phi([c^{\otimes4}])=2\mathcal T_2\bmod4R.
\tag{21}
\]

Completion preserves the scalar integrality test. No field trace is taken, so a ramification or residue-degree factor does not erase the marked class. Formula (21) is a genuine fourfold cyclic source operation. Its comparison map exists on the Tate quotient; it is not an identification of a geometric twist intertwiner with an integral four-linear VOA contraction. Such an OPE comparison remains additional input.

There is also an exact comparison at the marked class with the ordinary cyclic matrix contraction on \(E\cong\operatorname{End}_R(P)\). That contraction sends \(c^{\otimes4}\) to \(\operatorname{Tr}_P(1)=D\bmod4R\). On the branch under consideration,

\[
2\mathcal T_2=\frac{nD^2}{6}\equiv D\pmod{4R}.
\tag{22}
\]

Write \(D=2d\). If \(d\) is even, both sides vanish modulo four. If \(d\) is odd, then \(n d^2/3\) is an odd dyadic integer, so both sides are two modulo four. Thus the complete-\(\Phi\) quadratic evaluation and the cyclic matrix trace agree on this canonical class. This does not identify them on the whole Tate module or supply holomorphic vanishing.

## The bare coevaluation cannot be a norm

The coevaluation \(c\) is primitive in \(E=P\otimes_RP^\#\cong\operatorname{End}_R(P)\), provided \(D>0\): under this identification it is the identity, and any diagonal matrix coefficient gives an integral functional \(\ell\colon E\to R\) with \(\ell(c)=1\). Its restriction to \(F\) still has this property. The induced map

\[
\mathfrak Q'_1(\ell)\colon\mathfrak Q'_1(F)\longrightarrow
\mathfrak Q'_1(R)=R/4R
\tag{23}
\]

sends \(\delta_F(c)\) to \(1\). Therefore

\[
\boxed{\operatorname{Ann}_R(\delta_F(c))=4R.}
\tag{24}
\]

In particular \(c\otimes c\notin N_4(F\otimes_R F)\), including when (18) is satisfied. The same exact-order statement holds for \([c^{\otimes4}]\) in (21), using a \(\mathbb Z_2\)-linear functional sending \(c\) to one. Thus a theorem that kills the entire canonical source by a bare norm cannot be the desired universal mechanism.

The selected OPE evaluation may vanish while this source remains nonzero. A viable holomorphic identity must therefore use an evaluation kernel, an actual VOA quotient, or explicit correction terms. The primitive-source calculation does not exclude those possibilities.

## Remaining relation

The operation in (16) supplies a finite, source-preserving target for the dyadic route. It incorporates the original mixed primal-dual coevaluation, every divided Möbius term of \(\Phi\), the integral bilinear pairing, and the second cyclic norm. Via (21), it can also be carried by a genuine fourfold cyclic tensor source.

What remains is a holomorphic VOA identity proving that this selected evaluation vanishes. Functoriality, the doubled cyclic norm, and Kaledin's comparison do not provide such an identity. The conformal line itself cannot be declared isotropic for the relevant integral quadratic form: \(B(\omega,\omega)/4=3n\) is odd when \(n\) is odd. The special coefficient supplied by the complete coevaluation is indispensable.
