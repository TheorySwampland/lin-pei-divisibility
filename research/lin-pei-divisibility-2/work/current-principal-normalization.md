# Current normalization along a stable principal ideal

Research date: 2026-10-23. The entry was reread for the continuation from `5238d08`. This note removes the freeness hypothesis from the preceding [free-direction construction](general-vacuum-current.md#a-free-module-direction): a detected element only needs its principal ideal to be preserved by its associated current. A finite-dimensional eigenvector in the vacuum algebra supplies a logarithmic change of basis on every VOA grade, so the scalar-level correction previously needed is unnecessary. The result is an actual semisimple integral current, followed by an explicit conformal deformation making its anomaly scalar. A cyclic torus weight space is a sufficient condition. The normalization proof here takes principal stability as its input; it does not prove low-weight Zhu generation. The deductions are author work, without a separate review claim.

The later [maximal-torus detector theorem](maximal-torus-detector.md) constructs a principal direction from every weight-two detector, in arbitrary embedding dimension. It uses the logarithmic normalization developed here. Thus principal stability is no longer a missing hypothesis for this route; only the general existence of a weight-two detector, or replacement of the order-two argument for a higher first detector, remains open.

## Setup

Let \(H=\bigoplus_{n\geq0}H_n\) be a simple, rational, self-contragredient, \(C_2\)-cofinite holomorphic VOA. Write

\[
B=H_0,\qquad \mathfrak m=\operatorname{rad}B,
\qquad \varepsilon:B\longrightarrow\mathbb C.
\tag{1}
\]

The finite-dimensional algebra \(B\) is local Frobenius. For \(f\in H_2\) and \(a\in B\), put

\[
h=a_0f\in H_1,\qquad D=h_0,\qquad F=f_1|_B.
\tag{2}
\]

All modes of weight-zero states commute. The zero mode \(D\) is a derivation of the VOA and of \(B\). When \(a_1f=1\), the mode identities give

\[
[a_{-1},f_1]=D-\operatorname{id},
\qquad
F(a^n)=n a^{n-1}-\binom n2(Da)a^{n-2}.
\tag{3}
\]

Only the restriction of \(a_{-1}\) to \(B\) is ordinary algebra multiplication. The proof below does not assume that \(a\mapsto a_{-1}\) is an associative algebra representation on higher grades.

## Principal-ideal theorem

**Theorem.** Suppose that \(0\ne a\in\mathfrak m\), \(f\in H_2\), and

\[
a_1f=1,\qquad D(a)\in aB.
\tag{4}
\]

Then an actual current \(h'\in H_1\) has semisimple integral zero mode \(D'=h'_0\). If \(a\) has nilpotency index \(r+1\), then

\[
\operatorname{Tr}_{H_n}D'=r\dim H_n
\qquad(n\geq0).
\tag{5}
\]

After a conformal deformation preserving \(L_0\), the same current satisfies \(\widetilde L_1h'=-2r1\). Hence \(-h'/(2r)\) is a scalar-anomalous current with rational real spectrum, contradicting the [holomorphic real-spectrum obstruction](background-current-jacobi.md#nonscalar-level-extension).

Write \(Da=av\), with \(v\in B\). Since \(a^r\ne0\) and \(a^{r+1}=0\), equation (3) at \(n=r+1\) yields

\[
a^r\left(v-\frac2r\right)=0.
\tag{6}
\]

If \(\varepsilon(v)-2/r\) were nonzero, the parenthesized element would be a unit, contradicting \(a^r\ne0\). Consequently \(v\) is a unit with residue \(2/r\). Set

\[
c=2v^{-1},\qquad \varepsilon(c)=r,
\qquad f'=c_{-1}f,\qquad h'=a_0f'=c_{-1}h,
\qquad D'=h'_0.
\tag{7}
\]

There is no derivative correction to \(f'\). Directly from commuting weight-zero modes and the anchor action of \(c_{-1}h\) on \(B\),

\[
a_1f'=c,\qquad D'a=cDa=2a.
\tag{8}
\]

Thus the grade-preserving operators

\[
E=a_{-1},\qquad F'=f'_1,\qquad K=D'-c_{-1}
\tag{9}
\]

satisfy

\[
[E,F']=K,\qquad [K,E]=2E.
\tag{10}
\]

The [two-relation lemma](socle-mode-current.md#finite-dimensional-lemma) makes \(K\) semisimple with integral eigenvalues on each finite-dimensional \(H_n\). It remains to transfer that conclusion from the first-order operator \(K\) to the actual current derivation \(D'\).

## Logarithmic change of basis

On \(B\), both \(D'\) and multiplication by \(c\) preserve \(\mathfrak m\). Thus \(K\) preserves \(\mathfrak m\), and its action on \(B/\mathfrak m\) is the scalar \(-r\). Since \(K|_B\) is semisimple, projecting \(1\) to its \(-r\)-eigenspace gives an element \(g\in B\) such that

\[
\varepsilon(g)=1,\qquad Kg=-rg,
\qquad D'g=(c-r)g.
\tag{11}
\]

The element \(g\) is a unit. Its finite logarithm in the ordinary algebra \(B\),

\[
w=\log g\in\mathfrak m,
\tag{12}
\]

satisfies

\[
D'w=g^{-1}D'g=c-r.
\tag{13}
\]

Now return to the entire VOA. The derivation identity and commuting weight-zero modes imply

\[
[w_{-1},D']=-(c-r)_{-1},
\qquad [w_{-1},(c-r)_{-1}]=0.
\tag{14}
\]

On each finite-dimensional grade, the matrix exponential is therefore well defined and its conjugation series terminates after the first commutator:

\[
\boxed{\quad
e^{w_{-1}}D'e^{-w_{-1}}
=D'-(c-r)_{-1}
=K+r\operatorname{id}.
\quad}
\tag{15}
\]

This is a change of basis, not a claimed VOA automorphism. It proves that \(D'\) is semisimple integral on every grade. Taking traces in (10) and (15) proves (5). The use of \(e^{w_{-1}}\), instead of multiplying by \(g_{-1}\), is essential: ordinary associativity of the \((-1)\)-products was used only inside \(B\).

More generally, this argument proves a useful transfer lemma. If a grade-preserving VOA derivation \(D\), a state \(c\in B\), and \(K=D-c_{-1}\) satisfy that \(K|_B\) is semisimple and \(\mathfrak m\)-stable, then there is \(w\in\mathfrak m\) with

\[
e^{w_{-1}}De^{-w_{-1}}=K+\varepsilon(c)\operatorname{id}.
\tag{16}
\]

Any semisimplicity or spectrum information about \(K\) on the other grades transfers accordingly.

## Scalar anomaly

Put \(\ell=L_1h'\in B\). The actual current identity is

\[
D'\omega=-\frac12T^2\ell.
\tag{17}
\]

Since \(D'\) is semisimple and commutes with translation, its zero-eigencomponent in (17) gives \(T^2\ell_0=0\). For a simple VOA of nonnegative grading, \(\ker(T^2|_B)=\mathbb C1\), so \(\ell_0=\beta1\). The nonzero-eigenpart lies in \(\mathfrak m\). Define

\[
q=\frac12(D')^{-1}\ell_{\ne0}\in\mathfrak m,
\qquad \widetilde\omega=\omega+T^2q.
\tag{18}
\]

The established [conformal-deformation calculation](socle-mode-current.md#arbitrary-square-zero-state) gives the same \(T,L_0\) and central charge, preserves the standing rationality and self-duality hypotheses, and yields

\[
\widetilde L_1h'=\ell-2D'q=\beta1.
\tag{19}
\]

Relative to the resulting nondegenerate invariant form, \((D')^\dagger=-D'-\beta\operatorname{id}\). Equation (5), even restricted to \(B\), therefore forces

\[
\beta=-2r.
\tag{20}
\]

This establishes the scalar anomaly required by the real-spectrum theorem; a nonzero residue of \(L_1h'\) alone was not substituted for that hypothesis.

## Cyclic torus weight space

**Corollary.** Let \(T\) be an actual algebraic torus of grading-preserving vertex-algebra automorphisms of \(H\). Preservation of the original conformal vector is unnecessary. Put \(R=B^T\). Suppose a weight space is cyclic over \(R\):

\[
B_\alpha=Ra,
\qquad 0\ne a\in\mathfrak m,
\tag{21}
\]

and \(a_1H_2\) contains a unit. Then the preceding theorem applies.

Take the \(-\alpha\)-weight component of a detector. Its product with \(a\) is a unit of \(R\), because the residue functional is \(T\)-invariant and the original product has nonzero residue. Multiplying that state by the inverse unit in \(R\) normalizes it to

\[
f\in H_{2,-\alpha},\qquad a_1f=1.
\tag{22}
\]

Then \(h=a_0f\) is \(T\)-fixed, so \(D=h_0\) preserves \(B_\alpha\). Equation (21) gives \(Da=av\) for some \(v\in R\). This is precisely (4). There is no requirement that \(R=\mathbb C1\).

In particular, a detected one-dimensional torus weight space suffices even in the presence of invariant radical states. This removes both the condition \(B^T=\mathbb C1\) and the requirement that the torus preserve the original conformal vector from the earlier [weight-line criterion](general-vacuum-current.md#an-actual-torus-weight-line), at the cost of allowing the conformal adjustment (18). Thus the actual torus obtained from an additive group of current charges can be used; it need not first be lifted from an abstract torus of \(B\).

The cyclicity condition is not automatic, even for a local complete intersection with nonzero socle character. For example,

\[
B=\mathbb C[x,y,z]/(x^2,y^2,z^2),
\qquad \operatorname{wt}(x)=\operatorname{wt}(y)=1,
\quad \operatorname{wt}(z)=-1
\tag{23}
\]

has \(R=\operatorname{span}\{1,xz,yz\}\), while the socle-character weight space is \(B_1=\operatorname{span}\{x,y,xyz\}\). The quotient \(B_1/(\operatorname{rad}R)B_1\) has dimension two, so \(B_1\) is not cyclic over \(R\). This finite algebra example only blocks that inference; it is not a VOA example or a counterexample to the broader current construction.

There is an exact measure of this particular obstruction. If the socle character is \(\sigma\), choose a Frobenius functional supported on \(B_\sigma\); its nonzero value on the socle makes the product pairing nondegenerate. It induces an \(R\)-module isomorphism

\[
B_\sigma\cong\operatorname{Hom}_{\mathbb C}(R,\mathbb C).
\tag{24}
\]

Consequently the minimal number of \(R\)-generators of \(B_\sigma\) equals \(\dim_{\mathbb C}\operatorname{Soc}(R)\). The socle-character weight space is cyclic exactly when \(R\) is Gorenstein. The one-dimensionality of the socle line alone does not imply this condition.

## Remaining issue

The stable-principal-ideal condition \(Da\in aB\) is weaker than the former free-module condition \(\operatorname{Ann}_B(a^r)=aB\). Indeed, derivation of \(a^{r+1}=0\) gives \(a^rDa=0\), so that annihilator condition implies principal stability. The present proof requires neither \(c-r\in aB\) nor a scalar value of \(a_1f'\).

The selection step left by this normalization was to choose a detected pair \((a,f)\) for which \((a_0f)_0a\) belongs to \(aB\). The subsequent [maximal-torus construction](maximal-torus-detector.md) supplies that pair from an arbitrary weight-two detector. A higher-weight first detector remains a separate unresolved issue. The original universal divisibility question remains open in this route.
