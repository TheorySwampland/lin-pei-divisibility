# Complex coset return

## Result and scope

The finite vacuum-return premise proposed in [joint current charge](joint-current-charge.md) does not follow from rationality, \(C_2\)-cofiniteness, or holomorphicity of the ambient VOA alone. An arbitrary complex Heisenberg subspace of a positive lattice VOA gives an exact obstruction: its vacuum-return quotient is finite precisely when that subspace is rational and real in the sense made precise below.

In particular, a rank-one complex current in the holomorphic VOA \(V_{E_8}\) can have a rank-two charge group and no nonzero vacuum return at all. Its commutant retains a Heisenberg tensor factor. This is a counterexample to the proposed unconditional coset-finiteness bridge, not to Lin–Pei divisibility or to the claim that an anomalous current cannot occur. The background anomaly is zero throughout this construction. No character divisibility or family scan is involved.

The stronger structural conclusion is useful for choosing the next bridge: in this lattice mechanism, all missing charge-torus directions are already implemented by complementary weight-one currents. Infinite coset return and failure to lift a torus derivation to a current are distinct issues.

## General lattice calculation

Let \(L\subset E\) be a positive-definite even lattice of full rank \(n\), put \(\mathfrak h=E\otimes_{\mathbb R}\mathbb C\), and give \(V_L\) its usual conformal vector. Let \(U\subset\mathfrak h\) be a complex subspace of dimension \(k\) on which the complex-bilinear lattice form is nondegenerate. Write \(M(U)\) for its Heisenberg VOA, and let \(p_U\) be the orthogonal projection onto \(U\).

Use the bilinear form to identify Heisenberg charges with vectors in \(U\), and set

\[
\begin{aligned}
\Gamma&=p_U(L),\\
L_0&=L\cap U^\perp,\\
L_U&=L\cap U,\\
W&=U^\perp\cap(L_0\otimes_{\mathbb Z}\mathbb C)^\perp.
\end{aligned}
\tag{1}
\]

The real positive-definite lattice \(L_0\) has a nondegenerate complex span, so

\[
\mathfrak h
=U\mathbin{\perp}W\mathbin{\perp}(L_0\otimes_{\mathbb Z}\mathbb C).
\tag{2}
\]

Here \(L_0\) need not have rank \(n-k\), and \(\Gamma\) need not have integer rank \(k\).

**Proposition.** With these conventions,

\[
C:=\operatorname{Com}(M(U),V_L)
\cong M(W)\otimes V_{L_0}.
\tag{3}
\]

There is a Heisenberg decomposition

\[
V_L=\bigoplus_{\lambda\in\Gamma}F^U_\lambda\otimes C_\lambda,
\qquad C_0=C.
\tag{4}
\]

For its vacuum-return subgroup

\[
N=\{\lambda\in\Gamma:C_\lambda\cong C\text{ as conformal }C\text{-modules}\},
\tag{5}
\]

one has

\[
\boxed{\quad
N=p_U(L_U)=L_U,\qquad
\Gamma/N\cong L/(L_U+L_0).
\quad}
\tag{6}
\]

The equality \(p_U(L_U)=L_U\) uses the vector-valued charge convention; with scalar charges it is replaced by the corresponding injective pairing map.

**Proof.** In the usual lattice decomposition, each momentum \(\gamma\in L\) contributes one Fock module for \(\mathfrak h\). A vector commuting with \(M(U)\) has no \(U\)-oscillator and has \(p_U\gamma=0\). Its momentum therefore belongs to \(L_0\). Splitting the remaining oscillators by (2) gives (3).

Fix \(\lambda\in\Gamma\), and choose \(\gamma\in L\) with \(p_U\gamma=\lambda\). All momenta with this charge form the coset \(\gamma+L_0\). Let

\[
w=p_W\gamma,\qquad
\delta=p_{L_0\otimes\mathbb C}\gamma.
\tag{7}
\]

For every \(\eta\in L_0\), one has \((\delta,\eta)=(\gamma,\eta)\in\mathbb Z\), so \(\delta\in L_0^*\). The sector is

\[
C_\lambda\cong F^W_w\otimes V_{L_0+\delta}.
\tag{8}
\]

Changing the chosen \(\gamma\) changes \(\delta\) by an element of \(L_0\), and leaves \(w\) unchanged. Thus the module is well-defined and simple. Its isomorphism to \(C\) is equivalent to

\[
w=0,\qquad \delta\in L_0.
\tag{9}
\]

Indeed, the \(W\)-zero modes first distinguish the Fock momentum, and the lattice module is then the vacuum exactly for the zero class in \(L_0^*/L_0\). Under (9), \(\gamma-\delta\in L\cap U=L_U\) and \(\lambda=p_U(\gamma-\delta)=\gamma-\delta\). Conversely, every element of \(L_U\) gives (9). Since the kernel of \(p_U:L\to\Gamma\) is \(L_0\), the quotient formula follows. This proves (6).

The input lattice facts are the Fock construction, the classification of simple lattice modules by \(L_0^*/L_0\), and rationality of positive lattice VOAs; the latter classification and regularity are stated in [Dong–Li–Mason, Section 2 and Theorem 3.16](https://arxiv.org/pdf/q-alg/9508018). Positive lattice \(C_2\)-cofiniteness and the fusion rule \(V_{L+\alpha}\boxtimes V_{L+\beta}\cong V_{L+\alpha+\beta}\) are also recorded in [Nguyen](https://arxiv.org/abs/1903.04665).

At the level of fusion products among the displayed simple sectors, their labels add: the Fock momentum adds and the lattice coset adds. For complex Fock momenta, the coefficient calculation and existence of the relevant fusion product follow from steps (1)–(4) of the proof of [Creutzig–Kanade–Linshaw–Ridout, Theorem 2.3](https://arxiv.org/pdf/1611.00305); its later assertion of a vertex tensor category imposes an additional real-weight restriction. No finite tensor-category assertion is needed for (6).

## Exact finiteness criterion

The groups in (6) are finitely generated. Therefore torsion vacuum return and finite-index vacuum return are equivalent here. More explicitly,

\[
\begin{aligned}
\operatorname{rank}_{\mathbb Z}\Gamma
&=n-\operatorname{rank}L_0,\\
\operatorname{rank}_{\mathbb Z}(\Gamma/N)
&=n-\operatorname{rank}L_U-\operatorname{rank}L_0.
\end{aligned}
\tag{10}
\]

Since \(L_U\otimes\mathbb C\subset U\) and \(L_0\otimes\mathbb C\subset U^\perp\), their ranks are at most \(k\) and \(n-k\), respectively. The rank in the second line of (10) vanishes only if both bounds are attained. Conversely, if \(U=L_U\otimes\mathbb C\), the rationality of the lattice form makes \(U^\perp\) a rational real subspace too, so both bounds are attained. Thus

\[
\boxed{\quad
[\Gamma:N]<\infty
\iff \Gamma/N\text{ is torsion}
\iff U=(L\cap U)\otimes_{\mathbb Z}\mathbb C.
\quad}
\tag{11}
\]

The last condition says that \(U\) is the complexification of a real subspace spanned by lattice vectors. Both reality and rationality matter. Even a real Heisenberg line of irrational slope may fail (11).

The double commutant has an equally direct description. Put

\[
Z=U\cap(L_U\otimes\mathbb C)^\perp.
\tag{12}
\]

Since \(C\) contains the full Heisenberg VOA \(M(U^\perp)\), commuting with \(C\) permits only \(U\)-oscillators and lattice momenta in \(L_U\). These states also commute with the lattice fields of \(V_{L_0}\). Hence

\[
\operatorname{Com}(C,V_L)\cong M(Z)\otimes V_{L_U}.
\tag{13}
\]

A nonzero Heisenberg tensor factor has infinitely many distinct simple ordinary Fock modules and an infinite-dimensional \(C_2\)-quotient. Equations (3), (11), and (13) therefore give the equivalences

\[
\begin{gathered}
[\Gamma:N]<\infty
\iff W=0
\iff Z=0\\
\iff C\text{ is rational}
\iff C\text{ is }C_2\text{-cofinite}\\
\iff\operatorname{Com}(C,V_L)\text{ is rational}
\iff\operatorname{Com}(C,V_L)\text{ is }C_2\text{-cofinite}.
\end{gathered}
\tag{14}
\]

In this mechanism, the hypothesis that the double commutant is a rational lattice VOA carries exactly the missing content. The ambient rationality hypothesis cannot replace it. This explains the role of that extra hypothesis in the rational-coset implication stated by [Creutzig–Kanade–Linshaw–Ridout](https://arxiv.org/abs/1611.00305).

## A holomorphic complex example

Take the standard positive-definite even unimodular lattice \(L=E_8\subset\mathbb R^8\). Choose the orthogonal roots

\[
\alpha=e_1-e_2,\qquad
\beta=e_3-e_4,\qquad
(\alpha,\alpha)=(\beta,\beta)=2.
\tag{15}
\]

The VOA \(H=V_{E_8}\) is simple, rational, \(C_2\)-cofinite, and holomorphic; the module classification above gives holomorphicity from unimodularity. Put

\[
u=\alpha+2i\beta,\qquad
v=-2i\alpha+\beta.
\tag{16}
\]

Then

\[
(u,u)=(v,v)=-6,\qquad (u,v)=0.
\tag{17}
\]

For \(\gamma\in E_8\), set \(A=(\alpha,\gamma)\) and \(B=(\beta,\gamma)\). Both are integers, and the scalar zero-mode charges are

\[
\lambda=(u,\gamma)=A+2iB,\qquad
\mu=(v,\gamma)=B-2iA.
\tag{18}
\]

The lattice vectors \(e_1+e_5\) and \(e_3+e_5\) realize \((A,B)=(1,0)\) and \((0,1)\). Consequently

\[
\Gamma=\mathbb Z+2i\mathbb Z.
\tag{19}
\]

For \(U=\mathbb Cu\), a real lattice vector has zero \(u\)-charge precisely when \(A=B=0\). Thus

\[
L_0=E_8\cap\alpha^\perp\cap\beta^\perp,
\qquad \operatorname{rank}L_0=6,
\qquad W=\mathbb Cv,
\tag{20}
\]

and the commutant is

\[
C=M(\mathbb Cv)\otimes V_{L_0}.
\tag{21}
\]

On the other hand \(\mathbb Cu\cap\mathbb R^8=0\), so \(L_U=0\). Formula (6) gives

\[
N=0,\qquad \Gamma/N\cong\mathbb Z^2,
\qquad \operatorname{Com}(C,H)=M(\mathbb Cu).
\tag{22}
\]

There is also a direct module-theoretic witness: the \(v_0\)-eigenvalue of \(C_\lambda\) is the scalar \(\mu\) in (18), and \(\mu=0\) implies \(A=B=0\). Distinct \(\lambda\)'s give distinct \(\mu\)'s. Thus every nonzero charge has a nonvacuum coset sector, and no nonzero multiple returns.

The standard conformal vector makes every Heisenberg current primary, so

\[
L_1u=0,\qquad a=0,
\qquad u_1u=-6\,1.
\tag{23}
\]

The example therefore satisfies the scalar current normalization used in the proposed bridge, with nonzero level and semisimple zero mode, but it has no background anomaly.

The positivity of the total conformal grading causes no contradiction. For the momentum decomposition \(\gamma=-\lambda u/6-\mu v/6+\delta\), one has

\[
\frac{(\gamma,\gamma)}2
=-\frac{\lambda^2}{12}-\frac{\mu^2}{12}
+\frac{(\delta,\delta)}2
=\frac{A^2+B^2}{4}+\frac{(\delta,\delta)}2.
\tag{24}
\]

The possibly complex Heisenberg and coset conformal weights cancel to give the actual nonnegative integral lattice weight. Vacuum return would remove the compensating coset term; equations (21)–(22) show exactly why that removal is unavailable.

## Available complementary current

There is a useful general distinction between the two gaps isolated in [joint current charge](joint-current-charge.md). In the lattice setting, define

\[
U_{\mathrm{rat}}=(L_0\otimes\mathbb C)^\perp.
\tag{25}
\]

This is the smallest rational real complex subspace containing \(U\). To see minimality, if a rational real complex subspace \(R\) contains \(U\), then \(R^\perp\) is spanned by its lattice intersection, which lies in \(L_0\); taking orthogonal complements gives \(U_{\mathrm{rat}}\subset R\). Equation (2) gives

\[
U_{\mathrm{rat}}=U\mathbin{\perp}W,
\qquad
\dim_{\mathbb C}U_{\mathrm{rat}}
=\operatorname{rank}_{\mathbb Z}\Gamma.
\tag{26}
\]

Pairing with lattice momenta identifies

\[
U_{\mathrm{rat}}
\xrightarrow{\ \sim\ }
\operatorname{Hom}_{\mathbb Z}(L/L_0,\mathbb C)
\cong\operatorname{Lie}\operatorname{Hom}(\Gamma,\mathbb C^*).
\tag{27}
\]

Every element of the left side is an actual weight-one current in \(V_L\), and its zero mode implements the corresponding charge derivation. Thus the full canonical charge torus already has current lifts in this construction, including the \(\dim W\) directions omitted by the original choice of \(U\).

The genuinely complex part can be separated from any further irrationality. Complex conjugation refers to the positive real form \(E\). The conjugation-stable space \(U+\overline U\) is nondegenerate, and

\[
B_U=(U+\overline U)\cap U^\perp\subset W,
\qquad
\dim_{\mathbb C}B_U
=\dim_{\mathbb C}(U+\overline U)-\dim_{\mathbb C}U.
\tag{28}
\]

For the inclusion, a real vector in \(L_0\) is orthogonal to both \(U\) and \(\overline U\). Nondegeneracy gives \(U+\overline U=U\mathbin{\perp}B_U\), proving the dimension formula. In (16), this complementary direction is exactly \(\mathbb Cv\), and \(U_{\mathrm{rat}}=\mathbb C\alpha\oplus\mathbb C\beta\).

Accordingly, the lattice obstruction does not realize the anomalous outer derivation forced by the previous trace argument. It proves that a general coset-return route needs an additional premise, such as a rational lattice double commutant, an anomaly-sensitive argument, or a justified enlargement to a rational real current space. Ambient \(C_2\)-cofiniteness and holomorphicity alone do not supply that premise for an arbitrarily selected complex current.
