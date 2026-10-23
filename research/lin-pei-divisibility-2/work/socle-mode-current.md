# A socle detector produces an integral current

Research date: 2026-10-23. This note supplies a concrete sufficient hypothesis for the current lift left open in [the torus-lifting record](current-torus-lift.md). A weight-two state whose zero mode sends a square-zero weight-zero state to a unit forces a rational semisimple anomalous current, after a grading-preserving conformal deformation if needed. For the socle at the critical conformal structure, no additional conformal deformation is required. The proof uses two mode identities and finite-dimensional representation theory; it does not assume algebraicity of the current image or innerness of arbitrary derivations. The hypothesis is not established for a general holomorphic completion.

The later [general vacuum-algebra construction](general-vacuum-current.md) extends this mechanism: low-weight Zhu generation excludes radical-cube-zero vacuum algebras; freeness over a truncated-polynomial subalgebra supplies another integral-current normalization; and the associated graded algebra must satisfy a first-prolongation condition with nonzero trace. Those statements retain their explicit additional hypotheses and do not assert a universal current lift.

## Finite-dimensional lemma

**Lemma.** Let \(M\) be a finite-dimensional complex vector space and let \(E,F,K\in\operatorname{End}(M)\) satisfy

\[
[E,F]=K,\qquad [K,E]=2E.
\tag{1}
\]

Then \(K\) is semisimple with integral eigenvalues. The additional relation \([K,F]=-2F\) is unnecessary for this conclusion.

First, \([K,E^j]=2jE^j\), so \(\operatorname{Tr}(E^j)=0\) for every positive integer \(j\). Newton's identities imply that \(E\) is nilpotent. Choose, block by block in a Jordan basis of \(E\), an ordinary \(\mathfrak{sl}_2\)-triple \((E,K_0,F_0)\), so

\[
[E,F_0]=K_0,\qquad [K_0,E]=2E,
\tag{2}
\]

and \(K_0\) is semisimple with integral eigenvalues.

Set \(Z=K-K_0\). Then

\[
Z\in\ker(\operatorname{ad}E)\cap\operatorname{im}(\operatorname{ad}E).
\tag{3}
\]

Under the adjoint action of this \(\mathfrak{sl}_2\), the finite-dimensional space \(\operatorname{End}(M)\) is a direct sum of irreducible modules. In each nontrivial summand, \(\ker\operatorname{ad}E\) is its highest-weight line, of positive integral \(K_0\)-weight, and that line is contained in \(\operatorname{im}\operatorname{ad}E\). In a trivial summand the intersection in (3) is zero. Consequently

\[
Z\in\bigoplus_{j>0}
\{X:[E,X]=0,\ [K_0,X]=jX\}.
\tag{4}
\]

If \(Z_j\) is the lowest nonzero weight component, conjugating \(K_0+Z\) by \(\exp(Z_j/j)\) removes \(Z_j\) and changes only components of larger weight. The positive weights in \(\operatorname{End}(M)\) are bounded, so finitely many such conjugations turn \(K\) into \(K_0\). This proves the lemma. The conjugating operators commute with \(E\), though no compatibility of these conjugations between different VOA grades will be needed.

## Weight-two criterion

Use the [critical conformal structure](holomorphic-vacuum-regularity.md#the-socle-current-and-its-missing-limit) on a putative non-CFT holomorphic completion \(H=\bigoplus_{n\geq0}H_n\). Thus \(B=H_0\) is a nontrivial local commutative Frobenius algebra with socle \(\mathbb Cb\), and its invariant functional satisfies

\[
b^2=0,\qquad \lambda(b)=1,\qquad\lambda(1)=0.
\tag{5}
\]

**Proposition.** If some \(f\in H_2\) satisfies \(b_1f\in B^\times\), then there is a current \(u\in H_1\) such that

\[
L_1u=1,\qquad u_0\text{ is semisimple},\qquad
\operatorname{Spec}(u_0)\subseteq\tfrac12\mathbb Z.
\tag{6}
\]

In particular, this weight-two detector cannot exist under the holomorphic hypotheses of the [spectral-flow obstruction](background-current-spectral-flow.md).

All modes of weight-zero states commute: their nonnegative products vanish by the nonnegative grading. Put \(a=b_1f\). Replacing \(f\) by \((a^{-1})_{-1}f\) gives

\[
b_1f=1,
\tag{7}
\]

because \(b_1\) commutes with \((a^{-1})_{-1}\) and the product on \(B\) is its ordinary algebra product. Define

\[
h=b_0f\in H_1.
\tag{8}
\]

The normal-product identity for the zero state \(b_{-1}b=0\), applied at mode 1 to \(f\), reads

\[
0=(b_{-1}b)_1f=b_0^2f+2b_{-1}b_1f=b_0h+2b.
\tag{9}
\]

Every omitted term vanishes because \(b_jf=0\) for \(j\geq2\). Skew symmetry gives \(h_0b=-b_0h\), since \(b_jh=0\) for \(j\geq1\). Therefore

\[
h_0b=2b.
\tag{10}
\]

Now consider the degree-preserving operators

\[
E=b_{-1},\qquad F=f_1,\qquad K=h_0-\operatorname{id}.
\tag{11}
\]

The commutator formula and (7) give, as operators on the entire VOA,

\[
[E,F]=(b_0f)_0-(b_1f)_{-1}=K.
\tag{12}
\]

Equation (10) gives

\[
[K,E]=(h_0b)_{-1}=2E.
\tag{13}
\]

Applying the finite-dimensional lemma to every \(H_n\) proves that \(K\), and hence \(h_0\), is semisimple on \(H\), with

\[
\operatorname{Spec}(h_0)\subseteq\mathbb Z.
\tag{14}
\]

It remains to identify the conformal anomaly. Since \(b\) is primary of weight zero,

\[
L_1h=L_1b_0f=-2b_1f+b_0L_1f=-2\,1+\nu b
\tag{15}
\]

for some \(\nu\in\mathbb C\). Indeed \(L_1f\in H_1\), and \(b_0L_1f=-(L_1f)_0b\) lies in the socle because a derivation of the finite-dimensional local algebra \(B\) preserves its socle. Invariance gives \(\lambda(L_1H_1)=0\); equations (5) and (15) therefore imply \(\nu=0\). Thus \(L_1h=-2\,1\), so \(h_0\) preserves the conformal vector. Taking

\[
u=-\tfrac12h
\tag{16}
\]

proves (6). Its zero mode acts on \(b\) as \(-1\), consistently with the socle normalization.

Because \(u_0\) is semisimple on \(H_0\) and \(H_1\), the already-proved translation correction \(u\mapsto u+Tf\) makes \(u_1u\) scalar without changing \(u_0\) or \(L_1u\). The conditional spectral-flow theorem then applies and gives the contradiction.

## Arbitrary square-zero state

The socle assumption is needed only to avoid another conformal deformation. Suppose instead that \(e\in B\) is nonzero, \(e^2=0\), and \(e_1f\) is a unit for some \(f\in H_2\). Normalize \(e_1f=1\), set \(h=e_0f\), and repeat (9)–(14) with \(e\) in place of \(b\). This proves

\[
D=h_0\text{ is semisimple},\qquad
\operatorname{Spec}(D)\subseteq\mathbb Z,\qquad
\operatorname{Tr}_{H_n}D=\dim H_n.
\tag{17}
\]

The trace identity follows directly from \(D-\operatorname{id}=[e_{-1},f_1]\). The current may not yet be conformal. Write \(\ell=L_1h\in B\), so

\[
D\omega=-\tfrac12T^2\ell.
\tag{18}
\]

Decompose \(\ell=\ell_0+\ell_{\ne0}\) into its zero and nonzero \(D\)-eigencomponents. Since \(D\) commutes with translation and is semisimple, taking the zero-eigencomponent of (18) gives \(T^2\ell_0=0\). Thus \(\ell_0=a1\) for a scalar \(a\). Put

\[
c=\tfrac12D^{-1}\ell_{\ne0}\in B,
\qquad \widetilde\omega=\omega+T^2c.
\tag{19}
\]

The element \(c\) belongs to the radical of \(B\), because every derivation acts trivially on the residue field and hence every nonzero eigenvector lies in that radical. The previously established conformal-deformation formula gives a VOA with the same \(T,L_0\) and central charge, retaining rationality, holomorphicity and self-contragredience. Its invariant functional is \(\widetilde\lambda(x)=\lambda(e^{-2c}x)\). Equations (18)–(19) give

\[
D\widetilde\omega=0,\qquad
\widetilde L_1h=\ell-2Dc=a1.
\tag{20}
\]

With respect to the new nondegenerate invariant form, \(D^\dagger=-D-a\operatorname{id}\). Taking the trace on the nonzero finite-dimensional space \(B\) and using (17) forces \(a=-2\). Consequently \(u=-h/2\) has scalar anomaly one and semisimple half-integral zero mode for \(\widetilde\omega\). Scalar-level normalization and spectral flow again give a contradiction.

Thus the general necessary condition on a hypothetical non-CFT holomorphic completion is

\[
e^2=0\quad\Longrightarrow\quad e_1H_2\cap B^\times=\varnothing.
\tag{21}
\]

This condition refers to every square-zero element, not only the socle generator.

## Intrinsic form of the detector

Let \(\varepsilon:B\to\mathbb C\) be the residue homomorphism. Since \(b\) is a normalized socle generator,

\[
\varepsilon(a)=\lambda(ab),\qquad a\in B.
\tag{22}
\]

Adjointness for a primary weight-zero state says \(b_j^\dagger=b_{-j-2}\). Hence

\[
\varepsilon(b_1f)
=\langle b_1f,b\rangle
=\langle f,b_{-3}b\rangle.
\tag{23}
\]

The invariant form on \(H_2\) is nondegenerate, and \(b_1f\) is a unit precisely when its residue is nonzero. Therefore the weight-two detector condition is equivalent to

\[
b_{-3}b\neq0.
\tag{24}
\]

The proposition consequently yields the intrinsic necessary condition

\[
\boxed{\quad b_{-3}b=0\quad}
\tag{25}
\]

for any hypothetical non-CFT holomorphic completion satisfying the standing hypotheses. Since \(b_{-1}b=0\) and \(b_{-2}b=\tfrac12T(b_{-1}b)=0\), a nonzero self-OPE must begin strictly later than its first potentially nonzero quadratic term.

This is stronger than a scalar trace test on a hypothetical top-space matrix: the crucial identity (9) is an actual VOA normal-product relation, and (12) holds on every grade. Neither identity is provided by an arbitrary matrix realization of the Zhu algebra.

## Monogenic normalization

The weight-zero detector need not be square-zero when the vacuum algebra is monogenic. Assume

\[
B=\mathbb C[e]/(e^{r+1}),\qquad r\geq1,
\qquad e_1f=\kappa1,\quad f\in H_2,\quad\kappa\ne0.
\tag{26}
\]

A unit value of \(e_1f\) can first be normalized as before. Set \(h=e_0f\), \(D=h_0\), and \(p=D(e)\in B\). Restricted to \(B\), the commutator \([e_{-1},f_1]=D-\kappa\operatorname{id}\) gives

\[
f_1(e^n)=n\kappa e^{n-1}-\binom n2p e^{n-2}.
\tag{27}
\]

Since \(D\) is a derivation of \(B\), write \(p=ev\). Substituting \(n=r+1\) into (27), and comparing the coefficient of \(e^r\), yields

\[
\varepsilon(v)=\frac{2\kappa}{r}.
\tag{28}
\]

In particular \(v\) is a unit. Choose

\[
c=2v^{-1},\qquad c_0=\varepsilon(c)=\frac r\kappa,
\qquad q=\kappa(c-c_0).
\tag{29}
\]

Since \((p)=(e)\) and \(q\in(e)\), choose \(k\in B\) with \(kp=q\). Define

\[
v^{\mathrm{cur}}=k_{-1}h,\qquad
f'=c_{-1}f+T v^{\mathrm{cur}},\qquad h'=e_0f'.
\tag{30}
\]

The anchor of \(k_{-1}h\) on \(B\) is \(kD\). Weight-zero modes commute, and \([e_1,T]=e_0\). Hence

\[
e_1f'=\kappa c-(v^{\mathrm{cur}})_0e
=\kappa c-kp=r1,
\qquad
h'=c_{-1}h-Tq.
\tag{31}
\]

Thus \(D'=h'_0=(c_{-1}h)_0\) satisfies \(D'e=cp=2e\). On every grade, the operators

\[
E=e_{-1},\qquad F=f'_1,\qquad K=D'-r\operatorname{id}
\tag{32}
\]

therefore obey (1). The finite-dimensional lemma proves

\[
\operatorname{Spec}(D')\subseteq\mathbb Z,\qquad
D'\text{ semisimple},\qquad
\operatorname{Tr}_{H_n}D'=r\dim H_n.
\tag{33}
\]

The conformal projection in (18)–(20), applied to \(h'\), makes \(D'\) conformal without changing \(L_0\). The trace identity now forces its scalar anomaly to be \(-2r\). Thus \(u=-h'/(2r)\) has anomaly one and semisimple spectrum in \((2r)^{-1}\mathbb Z\), and scalar-level normalization followed by spectral flow again gives a contradiction.

Consequently a nontrivial monogenic vacuum algebra is impossible whenever its generator has a weight-two unit detector. The [Zhu-top criterion](weight-two-socle-detector.md#a-monogenic-vacuum-algebra) proves that this detector exists if the image of the Zhu algebra on \(B\) is generated by zero modes of \(H_0\oplus H_1\oplus H_2\). In particular, under that low-weight generation condition, a holomorphic completion with monogenic \(H_0\) must be of CFT type. This is a structural sufficient condition; neither monogenicity nor that Zhu-generation condition is asserted for all completions.

## Relation to hidden Lie structure

[Yamskulna, arXiv:2609.22780v1, Section 5.1.1](https://arxiv.org/html/2609.22780v1#S5.SS1.SSS1), constructs hidden \(\mathfrak{sl}_2\)-actions from modes and makes the higher-product obstruction explicit. The present criterion does not require assuming that the chosen lowering state has the opposite current charge. The finite-dimensional lemma extracts semisimplicity and integrality from the two available commutator identities alone.

The unresolved case is when the first nonzero self-product is \(b_{-2s-1}b\) with \(s>1\). Pairing then supplies a unit detector in weight \(2s\), but \([b_{-1},f_{2s-1}]\) contains zero modes of states of weights greater than one. It is no longer a current zero mode plus a scalar, so the argument above does not automatically extend. Simplicity ensures a nonzero self-OPE, but does not in itself bound its first order by two.
