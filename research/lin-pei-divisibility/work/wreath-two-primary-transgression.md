# Wreath two-primary transgression

Status: proof complete and frozen after complete author readback and the research lead's sole independent whole-proof review both passed. This is a conditional finite-group normalization result.

## Result

Let \(m=2^a\), \(a\geq1\), \(N\geq4\), and
\[
\Gamma=C_m\wr S_N=A\rtimes S_N,\qquad A=C_m^N.
\tag{1}
\]
A two-element means an element of two-power order, including the identity. Suppose \(\xi_g(h)\in U(1)\) is given for every commuting pair of two-elements and satisfies:

* Simultaneous conjugation by every element of \(\Gamma\) preserves \(\xi\).
* For every two-element \(g\) and every two-subgroup \(P\leq C_\Gamma(g)\), the restriction \(\xi_g|_P\) is a character.
* For commuting two-elements, \(\xi_g(h)\xi_h(g)=1\) and \(\xi_g(g)=1\).

Then there is one global class \([\beta]\in H^2(\Gamma;U(1))\) such that
\[
\xi_g(h)=\frac{\beta(h,g)}{\beta(g,h)}
\qquad(gh=hg,\ g,h\text{ two-elements}).
\tag{2}
\]
More precisely, there are exactly eight admissible families. They are the transgressions of the products of three explicit classes below. Thus every allowed phase is a sign.

This strengthens the odd-order vanishing argument in [wreath phase rigidity](wreath-phase-rigidity.md) to transgressibility at two. It assumes neither an anomaly-class comparison nor a physical realization of the phases.

## Three global classes

Write \(e_i\in A\) for the generator in coordinate \(i\). The first class is the central extension of \(\Gamma\) obtained as follows. Present \(\widehat A\) by
\[
z^2=1,\quad z\text{ central},\quad
x_i^m=1,\quad [x_i,x_j]=z\quad(i\ne j).
\tag{3}
\]
Every element has a unique normal form \(z^\epsilon x_1^{a_1}\cdots x_N^{a_N}\), with \(0\leq a_i<m\). One verifies this by the multiplication law whose central exponent is \(\sum_{i>j}a_i b_j\pmod2\). It is well defined because \(m\) is even, and bilinearity proves associativity. Permuting the \(x_i\)'s preserves all the relations and gives an honest \(S_N\)-action. Consequently \(\widehat A\rtimes S_N\to\Gamma\) is a central double cover. Push its kernel into \(U(1)\) and denote the resulting class by \([\beta_B]\). Its base-generator lifts anticommute.

For \(g=(a,\sigma)\), \(h=(b,\tau)\), let \(p(\sigma)\in\mathbb F_2\) be permutation parity and let \(q(b)=\sum_i b_i\pmod2\). The mixed class has the explicit cocycle
\[
\beta_M((a,\sigma),(b,\tau))
=(-1)^{p(\sigma)q(b)}.
\tag{4}
\]
Both \(p\) and \(q\) are homomorphisms on \(\Gamma\), so the cocycle equation follows by expanding the exponent. This cocycle has trivial restrictions to \(A\times A\) and to \(S_N\times S_N\).

For the third class, pull the double cover \(\operatorname{Pin}(N)\to O(N)\) back along the real permutation representation of \(S_N\), and then inflate along \(\Gamma\to S_N\). Denote the resulting \(U(1)\) class by \([\beta_P]\). This construction is explicit in the real Clifford algebra: a transposition \((ij)\), which is reflection in the hyperplane perpendicular to \(e_i-e_j\), lifts to the unit vector \((e_i-e_j)/\sqrt2\). Lifts of disjoint transpositions anticommute because those vectors are perpendicular. A set-theoretic section of each double cover gives a normalized sign-valued cocycle.

For these three classes, write \(\xi^X_g(h)=\beta_X(h,g)/\beta_X(g,h)\). The detector table is
\[
\begin{array}{c|ccc}
(g,h)&\xi^B&\xi^M&\xi^P\\ \hline
(e_1,e_2)&-1&1&1\\
(e_1,(23))&1&-1&1\\
((12),(34))&1&1&-1 .
\end{array}
\tag{5}
\]
For the base class, a permutation fixing coordinate \(1\) fixes \(x_1\), and the permutation subgroup splits. These facts verify its other two entries. The remaining entries follow directly from (4) and the Clifford relations.

Each transgression satisfies every hypothesis. For a commuting pair it is the commutator, or its inverse, of lifts in a central extension; commutators with a fixed lift multiply on its centralizer because they are central. Simultaneous conjugation, alternation, and the diagonal condition follow from the same construction. The classes have order at most two, and (5) makes their three classes and their eight transgression families independent.

## Stable row extension

The hypotheses initially give characters only on two-subgroups. Fix a two-element \(g\), put \(C=C_\Gamma(g)\), and choose a Sylow two-subgroup \(R\leq C\). The row values have two-power order, since their restriction to every cyclic two-subgroup is a character. Write \(f=\xi_g|_R\in H^1(R;\mu_{2^\infty})\). Conjugation invariance makes \(f\) stable under fusion in \(C\).

Let \(d=[C:R]\), which is odd. In additive cohomology notation define
\[
\widehat\xi_g=d^{-1}\operatorname{cor}_R^C(f)
\in H^1(C;\mu_{2^\infty})
=\operatorname{Hom}(C,\mu_{2^\infty}).
\tag{6}
\]
Multiplication by \(d\) is invertible on the coefficient group. Mackey's formula, stability, and the projection formula give
\[
\begin{aligned}
\operatorname{res}_R^C\operatorname{cor}_R^C(f)
&=\sum_{x\in R\backslash C/R}
\operatorname{cor}_{R\cap xRx^{-1}}^R
\operatorname{res}_{R\cap xRx^{-1}}^R(f)\\
&=\sum_{x\in R\backslash C/R}
[R:R\cap xRx^{-1}]f=df.
\end{aligned}
\tag{7}
\]
Thus (6) extends the given row. Every two-element of \(C\) is conjugate into \(R\), so the extension agrees with the original data on all such elements. It is unique, since restriction is injective on two-primary \(H^1(C;U(1))\) by transfer. Uniqueness also gives ambient conjugation naturality of the extensions.

For the proof below use these full-centralizer row characters, still only with two-elements as first arguments. Every use of alternation will be between elements in the original domain. No alternation on arbitrary mixed-order pairs is assumed.

## Base normalization

On \(A\times A\), the family is an alternating bicharacter. Permuting coordinates makes \(\xi_{e_i}(e_j)\) independent of the ordered distinct pair \(i,j\). Swapping those coordinates and applying alternation makes this value equal to its inverse. It is therefore a sign. The diagonal values are one, and the restriction to \(A\times A\) is determined by this single sign.

Multiply \(\xi\) by the appropriate power of \(\xi^B\) to make
\[
\xi_a(b)=1\qquad(a,b\in A).
\tag{8}
\]
All the hypotheses remain true. Henceforth use \(\xi\) for this normalized family.

Fix \(t=(ij)\). Its commuting base subgroup consists of vectors \(b\) with \(b_i=b_j\). Put \(b_0=e_i+e_j\) and \(r=e_i t\), so \(r^2=b_0\). These are two-elements. Diagonal triviality gives \(\xi_r(b_0)=\xi_r(r)^2=1\), and alternation gives \(\xi_{b_0}(r)=1\). Since \(\xi_{b_0}\) kills the whole base by (8), its character law on \(C_\Gamma(b_0)\) yields \(\xi_{b_0}(t)=1\). Therefore
\[
\xi_t(e_i+e_j)=1.
\tag{9}
\]

The row \(\xi_t\) is constant on the individual outside base generators by conjugation with permutations fixing \(i,j\). Let its value be \(\eta\). It is a sign, since alternation identifies it with a row evaluated at the involution \(t\). Equation (9) now gives
\[
\xi_t(b)=\eta^{\sum_{k\notin\{i,j\}}b_k}
\qquad(b_i=b_j).
\tag{10}
\]
Conjugation by the whole symmetric group makes \(\eta\) independent of \(t\). The mixed family \(\xi^M\) has exactly (10), because \(b_i+b_j\) is even. Multiplying by \(\xi^M\) if necessary makes \(\xi_t(b)=1\) for every such pair.

For a pure base element \(b\), its centralizer is
\[
C_\Gamma(b)=A\rtimes
\prod_{c\in C_m}S_{\{i:b_i=c\}}.
\tag{11}
\]
Its row kills \(A\) by (8) and all transpositions in the displayed factors by (10) and alternation. It therefore vanishes on the entire centralizer. Applying alternation back in the original domain shows that every two-element row kills every commuting base element.

## Transposition normalization

Fix a pure transposition \(t=(ij)\). Its centralizer is generated by the base vectors constant on \(\{i,j\}\), by \(t\), and by the wreath group on the complementary coordinates. Its row kills the base by the preceding step and kills \(t\) by the diagonal condition. On the outside wreath group it therefore factors through \(S_{N-2}\), whose abelianization is generated by the class of a transposition and has order two. Thus the entire row is determined by
\[
\zeta=\xi_{(12)}((34))\in\{1,-1\}.
\tag{12}
\]
Conjugation makes this the same sign for every pair of disjoint transpositions. Dividing by the appropriate permutation family \(\xi^P\) kills all pure transposition rows. The permutation family is one whenever one argument is a pure base element, so the preceding base normalization is preserved.

We have reduced to a family for which every base row and every pure transposition row is trivial on its full centralizer.

## Colored cycle conclusion

Use the normalized colored-cycle description proved in [wreath phase rigidity](wreath-phase-rigidity.md#colored-cycle-centralizer). A single decorated cycle \(r\) of length \(\ell\) and color \(s\) has, on its support, centralizer
\[
K_{\ell,s}
=\langle r,b\mid[r,b]=1,\ b^m=1,\ r^\ell=b^s\rangle,
\tag{13}
\]
where \(b\) is the constant base generator on that support. The whole centralizer of a normalized element is generated by the individual \(r_j,b_j\) and the positionwise block transpositions between cycles of the same length and color. A base conjugation gives this normal form by putting each total cycle color at one specified position.

If the element has two-power order, every cycle length is a power of two. Each \(r_j\) and \(b_j\) is then a two-element by (13), and every block transposition is an involution.

First, the row of a single decorated two-power cycle \(r\) is trivial on the outside wreath group. It kills the outside base. It consequently factors there through a symmetric group, and it kills every outside transposition by alternation with the already trivial transposition rows. Thus, for a normalized two-element \(g=r_jg_{\mathrm{out}}\),
\[
\xi_{r_j}(g)=
\xi_{r_j}(r_j)\xi_{r_j}(g_{\mathrm{out}})=1,
\qquad \xi_g(r_j)=1.
\tag{14}
\]
The row also kills every \(b_j\) by base normalization.

It remains to kill a block swap \(s\) between two identical decorated cycles \(r_1,r_2\). They have been normalized so that \(sr_1s^{-1}=r_2\). Put \(u=r_1s\). Then
\[
u^2=r_1r_2.
\tag{15}
\]
The element \(u\) is a single decorated cycle of twice the length, hence a two-element. Diagonal triviality and alternation give \(\xi_{r_1r_2}(u)=1\). Equation (14), applied to \(r_1r_2\), gives \(\xi_{r_1r_2}(r_1)=1\), so the character law gives \(\xi_{r_1r_2}(s)=1\).

Write \(g=r_1r_2g_{\mathrm{out}}\). The swap \(s\) is a product of disjoint ordinary transpositions on its support. Each lies outside the support of \(g_{\mathrm{out}}\), and its row is trivial. The character law in the row of \(g_{\mathrm{out}}\), followed by alternation, gives \(\xi_s(g_{\mathrm{out}})=1\). Hence
\[
\xi_s(g)=\xi_s(r_1r_2)\xi_s(g_{\mathrm{out}})=1,
\qquad \xi_g(s)=1.
\tag{16}
\]
All alternation steps here involve two-elements. The row of \(g\) is now trivial on every centralizer generator. This proves that the normalized family is identically one on the requested domain.

Undoing the three normalizations proves (2). The detector table (5) proves that the eight products give distinct families, and every admissible family is one of them. This argument does not need a calculation of the entire Schur multiplier. If \(m=1\), the same proof with the base steps omitted leaves exactly the two permutation families.

## Unitary Spin-cover corollary

Let \(\widetilde\Gamma\) be the actual inverse image of the monomial subgroup \(\Gamma\subset U(N)\) under \(\operatorname{Spin}(2N)\to SO(2N)\). The same restricted two-element hypotheses on \(\widetilde\Gamma\) imply that its phase family is the pullback of one of the eight families just proved. In particular it is the transgression of the pullback of a single class in \(H^2(\Gamma;U(1))\).

The cover has the concrete model
\[
\widetilde\Gamma
=\{(\gamma,u)\in\Gamma\times U(1):u^2=\det_{\mathbb C}\gamma\},
\qquad z=(1,-1).
\tag{17}
\]
Indeed \(\pi_1U(N)\cong\mathbb Z\) is generated by a full rotation in one complex coordinate. Its image in \(\pi_1SO(2N)\cong C_2\) is nontrivial, and its determinant has winding one. The pullback of the Spin cover and the determinant-square-root cover therefore have the same subgroup \(2\mathbb Z\) of the fundamental group, proving (17). The multiplication in (17) is componentwise. Consequently two elements upstairs commute if and only if their images commute downstairs. In particular,
\[
C_{\widetilde\Gamma}(\widetilde g)
=\pi^{-1}(C_\Gamma(g)).
\tag{18}
\]

Lift each base generator and each adjacent transposition \(t_j\) by
\[
b_i=(e_i,e^{\pi i/m}),\qquad
\tau_j=(t_j,i).
\qquad b_i^m=z,\quad \tau_j^2=z.
\tag{19}
\]
All these lifts are two-elements. They generate \(\widetilde\Gamma\): their images generate \(\Gamma\), and their generated subgroup contains the kernel by (19). This includes \(m=2\), where both kinds of lift have order four.

Apply the stable row extension argument to the central element \(z\). It gives one character \(\widehat\xi_z:\widetilde\Gamma\to\mu_{2^\infty}\) extending its row on two-elements. Diagonal triviality and alternation give
\[
\widehat\xi_z(b_i)
=\xi_{b_i}(b_i^m)^{-1}=1,\qquad
\widehat\xi_z(\tau_j)
=\xi_{\tau_j}(\tau_j^2)^{-1}=1.
\tag{20}
\]
Hence this character is trivial on all of \(\widetilde\Gamma\). Alternation shows that every two-element row kills \(z\).

The phase is therefore independent of both choices of lift. For example, if \(g,h\) are commuting two-elements upstairs, the character law on the two-group \(\langle z,g\rangle\leq C_{\widetilde\Gamma}(h)\) gives
\(\xi_{zg}(h)=\xi_h(zg)^{-1}=\xi_h(g)^{-1}=\xi_g(h)\).
The same argument applies to the second variable. Every lift of a downstairs two-element is a two-element, and (18) guarantees that every commuting pair downstairs has commuting lifts.

Define the downstairs family using any such lifts. Ambient conjugation naturality descends by lifting conjugating elements. For a two-subgroup \(P\leq C_\Gamma(g)\), its full preimage is a two-group contained in \(C_{\widetilde\Gamma}(\widetilde g)\) by (18). The upstairs character on that preimage kills \(z\), so descends to a character on \(P\). Alternation and the diagonal condition also descend. The ordinary theorem now supplies \([\beta]\), and \(\pi^*[\beta]\) realizes the original upstairs family.

The three detecting pairs have commuting two-element lifts, so their pulled-back families remain distinct. The argument uses the determinant model (17), not an arbitrary central double cover. The Pin extension used earlier to construct \([\beta_P]\) is a normalizing cocycle; it is not a replacement for this actual Spin preimage.

## Scope

The Spin corollary concerns the actual unitary monomial cover (17). A general central double cover need not have commuting lifts or a trivial central-kernel row. Neither the ordinary theorem nor that corollary constructs a natural logarithm, a VOA insertion gauge, or an invariant complex polarization for a real representation.

The hypotheses are conditions on one ambient-natural family of actual operator phases. They do not follow merely from equality of anomaly classes, and this theorem does not assert a two-primary anomaly formula or an absolute spectral character comparison. Its conclusion is the existence of one global ordinary \(H^2\) normalization.

## Review

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof, including all twenty numbered displays, the three explicit central extensions and detector table, the stable row extension, the three normalizations, the colored-cycle conclusion, and the actual unitary Spin-cover descent. No correction was required. The independent supporting calculation supplied the three explicit global classes; it was not a whole-proof review. This note is frozen.
