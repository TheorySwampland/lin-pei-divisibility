# Involution equivariant lift criterion

Status: proved and frozen. Complete saved-file author readback and the research lead's sole independent whole-proof review both passed. This note constructs no canonical VOA-to-TMF functor. It determines exactly what the proposed \(BC_2\)-valued lift would require.

The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the research objective. Write
\[
R=L_{K(2)}\mathrm{TMF}_{(2)},\qquad
A_n=2^{\max(0,\,2-v_2(n))},\qquad
\mathcal I_n=\Delta^{-2n}\bigl(A_n\mathbb Z_2+j\mathbb Z_2[[j]]\bigr).
\tag{1}
\]
The [frozen coefficient theorem](tmf-k2-character-obstruction.md#coefficient-image) identifies \(\mathcal I_n\) with the character image of \(\pi_{-48n}R\).

## Result

Let \(X\) be an actual strongly rational holomorphic VOA of central charge \(24n\), let \(g\) be an actual type-zero involution, and suppose its coherent magnetic orbifold \(Y\) is also an actual strongly rational holomorphic VOA. Use the magnetic normalization of the four twisted traces, so that
\[
T_{00}=Z_X,\qquad
\frac12\sum_{a,b\in\mathbb F_2}T_{ab}=Z_Y.
\tag{2}
\]
Suppose a particular class \(x_X\in\pi_{-48n}R\) with character \(\Delta^{-2n}Z_X\) has already been supplied.

There exists
\[
\Theta\in R^{48n}(BC_2),\qquad
\operatorname{res}_{1}^{C_2}\Theta=x_X,\qquad
\operatorname{ch}_{(g^a,g^b)}(\Theta)=\Delta^{-2n}T_{ab}
\tag{3}
\]
if and only if
\[
\boxed{A_n\mid\dim Y_n.}
\tag{4}
\]
The equality with \(x_X\) in (3) is an equality of homotopy classes, including any character-invisible component.

There is also an unconditional intermediate result: the four germs \(\Delta^{-2n}T_{ab}\) already form an integral Morava \(E\)-cohomology character of \(BC_2\), with the full level-two and elliptic descent covariance. Thus the Morava \(E\)-integrality part of (3) adds no hypothesis on this actual involution.

The existence assertion (3) is not an independent mechanism proving (4). It is equivalent to the remaining two-primary arithmetic for \(Y\).

## Local character algebra

Use the supersingular elliptic chart
\[
O=W(\mathbb F_4)[[a]],\qquad
C:\ y^2+axy+y=x^3,\qquad
\Delta_C=a^3-27.
\tag{5}
\]
The subscript distinguishes the discriminant evaluated in this chosen differential from the universal modular form. It is a unit in \(O\).

For the parameter \(d=x/y\), the two-torsion algebra and the algebra of a nonzero two-torsion point are
\[
\mathcal A=E^0(BC_2)
 =O[d]/\bigl(d(d^3-ad-2)\bigr),\qquad
\mathcal B=O[d]/(d^3-ad-2).
\tag{6}
\]
These equations follow directly from inversion on (5). They agree with [Rezk, §3, pp.5–6](https://arxiv.org/pdf/0812.1320#page=6). The sign is relevant: Rezk uses \(d=x/y\); the parameter \(z=-x/y\) in [Chua, §3.1](https://arxiv.org/html/2101.06841#S3.SS1) instead satisfies \(2z-az^2+z^4=0\).

There is an exact fiber-product description
\[
\boxed{\mathcal A\cong O\times_{O/2}\mathcal B,}
\qquad
O\longrightarrow O/2,\quad
\mathcal B\longrightarrow O/2:\ d\longmapsto0.
\tag{7}
\]
Indeed, in \(O[d]\), the ideals \((d)\) and \((d^3-ad-2)\) have intersection their product and sum \((d,2)\). This is an integral statement before the four points split.

Here is an explicit full-level interpretation, including the integral ring. Adjoin a second root by
\[
D=\mathcal B[e]/(e^2+de+d^2-a)
 \cong W(\mathbb F_4)[[d,e]]/(2+de(d+e)),
\qquad a=d^2+de+e^2,
\]
and use the four point coordinates \(0,d,e,-d-e\). The ring is finite free of rank six over \(O\), regular local of dimension two with maximal ideal \((d,e)\), and hence normal. After inverting two, the cubic discriminant \(4(a^3-27)\) is a unit, so this is the torsor of ordered distinct nonzero two-torsion points, equivalently full \(\mathrm{GL}_2(\mathbb F_2)\) level structures. The formal group law agrees with that labeling generically and therefore integrally, since \(D\) is two-torsion-free; the product of the four point divisors is exactly the two-series divisor. Thus \(D\) is also the integral Drinfeld level ring in this chart.

If \(H\) stabilizes the point \(d\), then
\[
D^{\mathrm{GL}_2(\mathbb F_2)}=O,\qquad D^H=\mathcal B.
\tag{8}
\]
For the second equality one can calculate directly: \(H\) sends \(e\) to \(-d-e\), and an invariant \(b_0+b_1e\) has \(2b_1=0\), hence \(b_1=0\). For the first equality, the generic torsor has fixed field \(\operatorname{Frac}(O)\), and \(O\) is integrally closed. These are integral invariant-ring identities; no averaging by the even group order is used.

Consequently an integral, semilinearly \(\mathrm{GL}_2(\mathbb F_2)\)-covariant four-tuple consists of \(f_0\in O\) and one element
\[
q=q_0+q_1d+q_2d^2\in\mathcal B
\]
giving its three nonzero values. Its exact character-integrality condition is
\[
f_0\equiv q_0\pmod2
\quad\Longleftrightarrow\quad
f_0+\operatorname{Tr}_{\mathcal B/O}(q)\in2O,
\qquad
\operatorname{Tr}_{\mathcal B/O}(q)=3q_0+2a q_2.
\tag{9}
\]
The trace identity uses the sums of the roots and their squares in the cubic of (6). This is a congruence in all of \(O/2\), not only at the closed supersingular point. Arbitrary integral values at four split points do not suffice without the covariance and gluing in (8)–(9).

All these statements apply to the degree \(-48n\) coefficient line by tensoring with that line. Writing \(\Delta^{-2n}\) as its frame in Morava \(E\) makes no assertion that \(\Delta^{-2n}\) itself lifts to \(R\).

## Actual trace integrality

The [integral two-cusp lemma](involution-route.md#integral-function-ring) applies to the actual twining function \(T_{01}\). In its notation,
\[
t(\tau)=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24},
\qquad u(\tau)=\frac{4096}{t(\tau)},
\qquad T_{01}\in\mathbb Z[t,u].
\tag{10}
\]
The inputs are literal trace integrality at both cusps. At infinity the coefficients are involution traces and hence integers; at the other cusp the canonical identity \(T_{01}(-1/\tau)=T_{10}(\tau)\) gives dimensions of the actual twisted module in powers of \(q^{1/2}\). The frozen proof derives the integral polynomial expression by successive removal of the two principal parts.

Both generators in (10) are integral in \(\mathcal B\). To see this with the normalization retained, [Rezk, §3, p.6](https://arxiv.org/pdf/0812.1320#page=6) gives the quotient isogeny
\[
\psi:C\longrightarrow C',\qquad
a'=a^2+3d-ad^2,\qquad
\Delta_{C'}=(a')^3-27,\qquad
\psi^*\omega'=-d\,\omega.
\tag{11}
\]
The last equality follows from his formal parameter formula \(u'=-du+O(u^2)\). Both discriminants are units in the complete supersingular ring \(\mathcal B\).

At the Tate cusp where the selected subgroup is \(\mu_2\), the isogeny is analytically \(z\mapsto2z\), with target modulus \(2\tau\). Comparing its differential factor \(2\) with (11), and using weight twelve for the discriminant, gives the exact identities
\[
t=\left(\frac2d\right)^{12}\frac{\Delta_C}{\Delta_{C'}}
  =(d^2-a)^{12}\frac{\Delta_C}{\Delta_{C'}},
\qquad
u=d^{12}\frac{\Delta_{C'}}{\Delta_C}.
\tag{12}
\]
There is no unspecified unit in (12). The equality \(2/d=d^2-a\) is precisely the cubic relation in \(\mathcal B\). Thus (10) defines an integral element of \(\mathcal B\). Its other two conjugates are the other two nonidentity twisted traces, by their actual modular transformation law. This provides the integral full-level-two tuple, and the elliptic automorphism and Galois covariance, without assuming a topological realization of the VOA.

Finally \(Z_X,Z_Y\in\mathbb Z[j]\), by the usual scalar character normalization. Equation (2) gives
\[
\sum_{a,b}\Delta^{-2n}T_{ab}
 =2\Delta^{-2n}Z_Y\in2O
\tag{13}
\]
in the chosen coefficient-line frame. Therefore (9) glues the identity value to the nonzero orbit. This proves the unconditional integral Morava \(E\)-tuple theorem. Only ordinary integrality of \(Z_Y\) is used in this step, not the divisibility in (4).

## Borel spectrum and quotient

Write \(\mathcal N=F(BC_{2+},R)\), whose \(\pi_{-48n}\) is \(R^{48n}(BC_2)\). The genuine equivariant calculation of [Chua, Theorems 1.1–1.2](https://arxiv.org/html/2101.06841#S1) has quotient
\[
\mathrm{TMF}^{\mathcal B C_2}/(1,\operatorname{tr})
 \simeq\mathrm{TMF}\otimes DL,\qquad
DL=S^{-8}\cup_\nu S^{-4}\cup_\eta S^{-2}\cup_2 S^{-1}.
\tag{14}
\]
Here \(1\) is constant pullback and \(\operatorname{tr}\) is transfer from the trivial subgroup. These particular two maps are part of the statement, not arbitrary summand identifications.

After height-two localization, this genuine fixed-point object agrees with the Borel object \(\mathcal N\). Here is the comparison being used. Genuine elliptic sections are sections on the elliptic two-torsion, whereas Borel sections use the formal-group two-torsion; this is the distinction recorded in Chua's introduction and §2. On a complete supersingular Morava \(E\) chart, the finite flat scheme \(C[2]\) has its entire special fiber supported at the identity. It is already complete along that support, so it equals the formal two-torsion in this chart. Thus the genuine-to-Borel map is an equivalence there. The comparison is natural under elliptic coordinate changes, and descent over the supersingular chart identifies the two \(R\)-module spectra. This is a deduction from the geometric descriptions, rather than an assertion that the genuine and Borel theories agree before localization.

In particular,
\[
\mathcal Q:=\operatorname{cofib}\bigl((1,\operatorname{tr}):R\oplus R\longrightarrow\mathcal N\bigr)
 \simeq R\otimes DL.
\tag{15}
\]

## Canonical scalar coordinate

Let \(\epsilon:\mathcal N\to R\) be restriction to the identity and let \(\tau:\mathcal N\to R\) be the \(K(2)\)-local finite-group trace. Transitivity of ambidextrous pushforward and the ordinary subgroup transfer give
\[
(\epsilon,\tau)\circ(1,\operatorname{tr})
 =\begin{pmatrix}1&2\\ c&1\end{pmatrix},
\qquad c=\tau(1)\in\pi_0R.
\tag{16}
\]
Indeed \(\epsilon\operatorname{tr}=2\), \(\epsilon1=1\), and \(\tau\operatorname{tr}=1\) because the composite \(1\to BC_2\to1\) is the identity. The determinant \(1-2c\) is a unit in the two-complete ring \(\pi_0R\). Hence (16) splits off exactly the two scalar coordinates \((\epsilon,\tau)\), and its common fiber identifies with \(\mathcal Q\).

On HKR characters, \(c\) has value two: there are four homomorphisms \(\mathbb Z_2^2\to C_2\), and the trace has denominator two. Thus for four character values \(f\),
\[
\operatorname{ch}(\epsilon)=f_{00},\qquad
\operatorname{ch}(\tau)=s:=\frac12\sum_{a,b}f_{ab}.
\tag{17}
\]
At the character level, their coordinates on \((1,\operatorname{tr})\) are \((2s-f_{00})/3\) and \((2f_{00}-s)/3\). The exact splitting (16) does not assume \(c=2\) in homotopy or injectivity of the coefficient character map.

## Quotient edge image

The remaining fact needed is that the quotient \(\mathcal Q\) has no filtration-zero obstruction in degrees divisible by eight. [Chua, Corollary 4.8 and footnote 7, p.20](https://arxiv.org/pdf/2101.06841v3#page=20) provide the two required parts of this assertion. The corollary identifies every zero-line class in \(8\mathbb Z\) as generated by \(x_{8,0},x_{16,0}\) under \(v_1^4\) and \(\Delta^{\pm1}\), and proves its \(d_3\) vanishes. These are exactly the zero lines of the two \(ko\)-like families in the displayed spectral sequence: their generators occur in degrees \(8+24\ell\) and \(16+24\ell\), and their towers have step eight. Thus every zero-line class under consideration belongs to those families; no additional zero-line generator in \(8\mathbb Z\) remains. Footnote 7 excludes later differentials from those families because their possible targets are not \(g\)-torsion, whereas these sources are \(g\)-torsion. The latter property of the zero line is also used explicitly before Lemma 4.6 on p.19. Consequently every integral invariant in these degrees is a permanent cycle.

We spell out the completion step. Chua first computes the two-completed periodic theory. The coefficient completion
\[
\pi_*L_{K(2)}\mathrm{TMF}\cong
(\pi_*\mathrm{TMF})^\wedge_{(2,c_4)}
\]
is [Behrens, Proposition 1.6.14](https://arxiv.org/pdf/1901.07990v2#page=31), also used in the frozen coefficient theorem. Its finite-module extension follows as follows. Before completion, take the permanent scalar ring
\[
P=\mathbb Z_{(2)}[c_4,\delta^{\pm1}],\qquad
\operatorname{ch}(\delta)=\Delta^8,\qquad I=(2,c_4).
\]
The standard \(192\)-periodic coefficient calculation makes \(\pi_*\mathrm{TMF}_{(2)}\) finite over this Noetherian ring; its finite pattern and \(c_4\)-towers are described in [Behrens, §1.4](https://arxiv.org/pdf/1901.07990v2#page=21). Homotopy groups of finite-cell modules are finite over \(P\) by the cell long exact sequences. Exactness of \(I\)-adic completion on finite modules, the base coefficient theorem, and finite-cell induction therefore prove the same completion formula for such modules. When using Chua's already two-completed version, use the two-adic completion of \(P\) and of these finite modules throughout. One must not replace that completed scalar ring silently by a polynomial ring with only its coefficients completed. Applied to the four-cell module in (14), this identifies the completed homotopy with \(\pi_*(R\otimes DL)\).

The target and the edge map commute with the same completion. In the atlas of [Chua, §2.3–3.1](https://arxiv.org/html/2101.06841#S2.SS3), put
\[
A=\mathbb Z_{(2)}[a_1,a_3,\Delta^{-1}],\qquad
\Gamma=\pi_*\bigl(\mathrm{TMF}_1(3)\otimes_{\mathrm{TMF}}\mathrm{TMF}_1(3)\bigr).
\]
Here \(\Gamma\) is free of rank eight over \(A\), and the quotient coefficient comodule is free of rank two over \(A\). Moreover \(A\) is finite over \(P\). Explicitly, \(\Delta\) is integral over \(P\); with \(w=a_1^3/a_3\) and \(j=c_4^3/\Delta\), one has the monic equation
\[
w(w-24)^3-j(w-27)=0.
\]
Its value at \(w=27\) is the two-adic unit \(729\), so \((w-27)^{-1}\) is polynomial in \(w\). Now \(a_3^4=\Delta/(w-27)\) and \(a_1^3=wa_3\), proving the claimed finiteness, including the inverses forced by \(\Delta^{-1}\).

Every term in any fixed cosimplicial degree of the atlas cobar resolution is consequently finite over \(P\). Exact completion commutes with its kernels and images, hence with its invariant zero line and with the natural edge calculation. The completed atlas is the supersingular atlas: modulo two, \(c_4=a_1^4\), so completion at \((2,c_4)\) is the same as completion at \((2,a_1)\). Chua's completed differential calculation has a finite-page horizontal vanishing line (Lemma 4.9 and the subsequent periodic calculation); thus this edge identification has no unbounded-filtration or inverse-limit ambiguity.

One can also track surjectivity directly: a homogeneous term \(2^i c_4^j z\) of degree \(8k\) has \(z\) in degree \(8(k-j)\), where the quotient edge is again surjective. Lift \(z\) and multiply by the actual permanent scalars \(2^i c_4^j\). The resulting successive approximations are Cauchy in the completed finite module just identified. This proves
\[
\pi_{8k}\mathcal Q\longrightarrow
\{\text{integral invariant degree-}8k
  \text{ coefficient sections of }\mathcal Q\}
\quad\text{is surjective.}
\tag{18}
\]
No assertion about all degrees of \(\mathcal Q\) is needed.

## Exact character criterion

Consider any integral Morava \(E\) four-tuple in degree \(-48n\), with both the full-level-two covariance and the elliptic descent covariance. The latter includes the stabilizer and residue-field Galois action defining \(R\). By (16)–(18), its exact \(R\)-character criterion is
\[
\boxed{
f\in\operatorname{im}\bigl(\operatorname{ch}:\pi_{-48n}\mathcal N\to\text{characters}\bigr)
\quad\Longleftrightarrow\quad
f_{00}\in\mathcal I_n
\qquad\text{and}\qquad
\frac12\sum_{a,b}f_{ab}\in\mathcal I_n.}
\tag{19}
\]
Necessity applies the actual maps \(\epsilon\) and \(\tau\). For sufficiency, project the integral invariant section to the quotient. Equation (18) lifts it, and the splitting (16) places this lift in the common fiber of \(\epsilon,\tau\). Choose coefficient lifts of the two prescribed scalar values, and add their preimage under (16). The resulting class has the entire specified four-tuple.

This also states the finite two-adic congruence explicitly. Write \(f_{ab}=\Delta^{-2n}F_{ab}\). Under integral full-level covariance, first impose the gluing condition \(\sum F_{ab}\in2O\). With elliptic covariance the two scalar germs lie in \(\mathbb Z_2[[j]]\), and the remaining tests are
\[
F_{00}(0)\equiv0\pmod{A_n},
\qquad
\left(\frac12\sum_{a,b}F_{ab}\right)(0)\equiv0\pmod{A_n}.
\tag{20}
\]
The argument \(0\) in (20) means the constant coefficient of the \(j\)-series, not an unsupported integral specialization of a Weierstrass coordinate.

For the actual VOA tuple, the Morava \(E\) conditions were proved in (10)–(13), the first scalar is \(Z_X\), and the second is \(Z_Y\). The supplied \(x_X\) removes the first test. In the sufficiency construction, select this particular class as the \(\epsilon\)-coordinate; hence the resulting restriction is exactly \(x_X\). The [frozen constant normalization](tmf-character-normalization.md#exact-image-criterion) gives
\[
[j^0]Z_Y\equiv\dim Y_n\pmod{24}.
\tag{21}
\]
Since \(A_n\mid4\), (19)–(21) prove (3)–(4).

Finally set \(e_n=\dim(X_n)^{g=-1}\). The [actual involution congruence](involution-route.md#result-and-scope) proves \(\dim Y_n\equiv2\dim X_n-3e_n\pmod{24}\), using the exact twined-to-twisted modular normalization. Existence of \(x_X\) already implies \(A_n\mid\dim X_n\). As three is a unit modulo \(A_n\),
\[
\Theta\text{ as in (3) exists}
\quad\Longleftrightarrow\quad A_n\mid e_n.
\tag{22}
\]
Thus the equivariant lift is equivalent to the previously isolated involution parity condition.

## Scope and review

This is an existence criterion for a class with specified characters and specified identity restriction. It provides neither a canonical class from the charged intertwining operators nor compatibility with subsequent orbifold steps. In degrees with \(4\mid n\), the criterion imposes no two-primary arithmetic condition; in the other degrees it exactly retains the unknown involution transfer condition.

The unconditional conclusion is the integral Morava \(E\)-tuple theorem. The promotion to \(R\) is equivalent to the target arithmetic, so it must not be used as an independent proof of that arithmetic.

Complete saved-file author readback and the research lead's sole independent whole-proof review both passed the entire argument and all twenty-two numbered displays. The review directly checked Chua's quotient and zero-line calculation, the genuine-to-Borel comparison, Rezk's literal coordinate and differential normalization, the explicit full-level ring, and the finite-module and cobar completion argument. It also checked the exact scalar splitting, including character-invisible homotopy and the specified restriction \(x_X\). Bounded source assistance supplied the local algebra and source checks; no additional whole-proof reviewer was commissioned. The proof is frozen. No other proof file or canonical index was changed.
