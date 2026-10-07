# An odd critical dimension from an iterated super permutation

Status: proved, independently reviewed, and frozen on 2026-10-07. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this note. The Markdown style skill is applied. The construction uses three signed transpositions, ordinary simple-current extension theorems, and actual bosonic neighbours. It does not assume a general super-orbifold extension theorem or an orbifold theorem for \(S_8\).

## Result

There is an actual strongly rational holomorphic complex VOA \(W\) of central charge 96 such that

\[
\dim W_4\text{ is odd},\qquad 3\mid\dim W_4.
\tag{1}
\]

In particular, \(W\) satisfies the fixed Lin–Pei target at \(n=4\), whose required divisor is three. This supplies a satisfying seed whose character constant is a unit at two. It is not a counterexample to Lin–Pei and does not establish coverage of arbitrary VOAs by a known satisfying class.

The construction first produces nice self-dual \(N=1\) SVOAs \(S_k\), for \(0\leq k\leq3\), with

\[
c(S_k)=12\cdot2^k,
\qquad I_k\ne0,
\qquad v_2(I_k)=3-k.
\tag{2}
\]

Here \(I_k\) is the constant Ramond supertrace; its sign depends on the choice of Ramond parity. The proof does not identify the choices needed for the exact numerical recurrence \(I\mapsto I(I+3)/2\). Instead, it proves the valuation in (2) for every extension choice used below. At \(c=96\), the two actual bosonic neighbours have critical dimensions differing by the odd integer \(I_3\), so exactly one has odd critical dimension. A separate pointed-extension comparison proves the factor three for both neighbours.

## Convention and source

A nice ordinary VOA in this note is strongly rational in the fixed problem's convention and has strictly positive lowest conformal weight in every nonvacuum irreducible module. For a self-dual SVOA we also require its even part to be nice and its Ramond sector to have positive lowest weight. All SVOAs have correct statistics: even weights are integral and odd weights lie in \(1/2+\mathbb Z\).

The module-theoretic inputs are [Barron–Vander Werf, Theorem 6.4 and equation (5.12)](https://arxiv.org/html/1310.3812v2#S6), [Dong–Ren–Yang, Theorems 5.6, 6.3, 7.4 and Lemma 7.2](https://arxiv.org/html/2104.03533v2), and the cyclic fixed-point regularity theorem of [Carnahan–Miyamoto](https://arxiv.org/abs/1603.05645). The extension inputs are [Creutzig–Kanade–McRae, Theorem 4.2](https://arxiv.org/html/1705.05017v2#S4.Thmrema2), which restates the order-two simple-current theorem of Creutzig–Kanade–Linshaw, and [Creutzig–McRae–Shimizu–Yadav, Theorems 4.10 and 4.21](https://arxiv.org/pdf/2409.14618v2#page=47). The exact two-step extension argument and convention check are recorded in the [source gate](../msg/literature-super-extension-neighbor-source-2026-10-07.md).

The later bosonic-neighbour construction uses [Höhn–Möller, Proposition 3.5](https://arxiv.org/html/2303.17190v2#S3.SS3). This proposition is a general theorem for nice self-dual SVOAs of charge in \(8\mathbb Z_{\geq0}\); it is not restricted to the paper's classification at charge at most 24.

## Initial superalgebra

Let \(S_0\) be Duncan's \(N=1\) supermoonshine SVOA of charge 12. Its underlying SVOA is the odd unimodular lattice SVOA \(V_{D_{12}^{+}}\). See [Duncan, Proposition 4.1 and its proof](https://arxiv.org/html/math/0502267v3#S4), which identify the lattice and establish the nice self-dual construction, together with the superconformal-vector construction in the same section.

Write the four \(V_{D_{12}}\)-modules as \(A,V,S,C\), denoting the vacuum, vector, and two spinor classes. Their lowest weights are \(0,1/2,3/2,3/2\). Choose the spinor label so that

\[
(S_0)_{\overline0}=A,
\qquad (S_0)_{\overline1}=S,
\qquad R_0=V\oplus C.
\tag{3}
\]

These decompositions are also given explicitly in [Albert–Kaidi–Lin, §3.1](https://arxiv.org/html/2210.14923v2#S3.SS1). The vector ground space has dimension 24 and the other Ramond summand starts at weight \(3/2\). Thus

\[
\rho(R_0)=\frac12=\frac{c(S_0)}{24},
\qquad I_0=\pm24.
\tag{4}
\]

The sign \(-24\) is obtained by declaring the vector ground space odd. Lattice-module positivity gives all required niceness assumptions. The \(N=1\) Ramond zero mode satisfies \(G_0^2=L_0-c/24\), so its parity pairing cancels the supertrace at every other weight. In particular, the index in (4) is a genuine constant supertrace, not only a ground-space count.

## Doubling hypothesis

Suppose \(S\) is a nice self-dual \(N=1\) SVOA with charge \(c\in12\mathbb Z_{>0}\), and that its unique irreducible Ramond supermodule \(R\) satisfies

\[
\rho(R)=h=\frac c{24},
\qquad
I=\operatorname{str}_R q^{L_0-c/24}\ne0,
\qquad 2\mid I.
\tag{5}
\]

The weights of \(R\) lie in \(h+\mathbb Z_{\geq0}\). Nonzero index excludes a Ramond supermodule of Q type: such a module has an invertible odd endomorphism commuting with \(L_0\), so its supertrace vanishes. Equivalently, use [Dong–Ren–Yang, Lemma 6.1](https://arxiv.org/html/2104.03533v2#S6). Thus \(R\) is one ordinary irreducible, parity-stable twisted module, rather than a sum of two ordinary irreducibles exchanged by parity.

Put \(T=S\otimes S\), using the super tensor product. Let \(p\) be total parity, \(p_1\) parity on the first tensor factor, and let \(g\) be the signed transposition. Then

\[
p^2=g^2=1,
\qquad pg=gp,
\qquad p_1gp_1=pg,
\qquad G=\langle p,g\rangle\cong C_2^2.
\tag{6}
\]

Set \(B=T^G=(T_{\overline0})^g\). The tensor product and its even part are strongly rational; the latter is the finite extension of \(S_{\overline0}^{\otimes2}\) already present in \(T\). Applying cyclic fixed-point regularity to \(T_{\overline0}\) makes \(B\) strongly rational. No lift of \(g\) to a bosonic neighbour is asserted or needed.

## Twisted sector and positivity

There is one ordinary irreducible module in each of the four \(G\)-twisted sectors. The identity sector is \(T\), the \(p\)-twisted sector is \(R\otimes R\), the \(g\)-twisted sector is the Barron–Vander Werf module \(T_g(R)\), and the \(pg\)-twisted sector is its transport by \(p_1\). The parity-stable type-M tensor product gives the assertion for \(p\); the even-cycle equivalence gives it for \(g\); (6) gives it for \(pg\).

On \(T_g(R)\), the conformal operator is

\[
L_0^{(g)}=\frac12L_0^{(R)}+\frac c{16}.
\tag{7}
\]

Consequently every nonidentity twisted sector has the same strictly positive minimum:

\[
\rho(T(p))=2h=\frac c{12},
\qquad
\rho(T(g))=\rho(T(pg))=\frac h2+\frac c{16}=\frac c{12}.
\tag{8}
\]

This calculation checks positivity before any quantum-dimension or extension argument. The irreducible \(B\)-modules are precisely the constituents of these sectors and the identity sector, by the super-orbifold classification. All constituents in (8) are positive. In the identity sector the vacuum occurs only in \(B\), while every other joint eigenspace has positive weight. Hence every nonvacuum irreducible \(B\)-module has positive weight: \(B\) is nice.

We must also trivialize the projective stabilizer actions; uniqueness of a twisted module alone would not suffice. Write \(P_R\) for its parity operator. In the \(p\)-twisted sector use \(P_R\otimes P_R\) for \(p\) and the signed tensor flip for \(g\). These are commuting involutions. In the \(g\)-twisted sector define

\[
D=\exp\!\left(2\pi i(L_0^{(g)}-c/12)\right)
 =\exp\!\left(\pi i(L_0^{(R)}-h)\right).
\tag{9}
\]

Conformal rotation implements \(pg\), so compatible lifts are

\[
\phi_g(p)=P_R,
\qquad \phi_g(g)=P_RD.
\tag{10}
\]

They commute and square to one because \(L_0^{(R)}-h\) is integral. Transport by \(p_1\) yields the particularly useful normalization

\[
\phi_{pg}(p)=P_R,
\qquad \phi_{pg}(g)=D.
\tag{11}
\]

The identity sector already has its genuine \(G\)-action. Thus all four projective stabilizer cocycles are trivial. The super-orbifold decomposition has four one-dimensional character labels in each sector. Dong–Ren–Yang's quantum- and global-dimension formulas give quantum dimension one for all sixteen \(B\)-modules. Therefore the canonical ribbon category is a standard pointed metric category

\[
\operatorname{Rep}(B)\simeq\mathcal C(\mathcal D,q),
\qquad |\mathcal D|=16,
\qquad q(x)=\rho(B_x)\pmod1.
\tag{12}
\]

Positivity ensures that these are categorical dimensions \(+1\), with the conformal twist as the metric quadratic form. No VOA unitarity theorem is being substituted for this sign check.

## Finite quadratic argument

Let \(E\cong G^*\cong C_2^2\) be the electric subgroup arising from the identity sector. Let \(e\) have \(p\)-character \(+1\) and \(g\)-character \(-1\), and let \(f\) have \(p\)-character \(-1\) and \(g\)-character \(+1\). Then

\[
q(e)=0,
\qquad q(f)=q(e+f)=\frac12,
\qquad b|_{E\times E}=0,
\qquad T^g=B\oplus B_f,
\tag{13}
\]

where \(b(x,y)=q(x+y)-q(x)-q(y)\). Dong–Ren–Yang's monodromy formula identifies the sector map \(\mathcal D\to G\) with the pairing against \(E\), and its kernel is \(E=E^\perp\).

Choose any irreducible \(B\)-constituent \(B_t\) containing a nonzero ground vector of the \(g\)-twisted sector. Its weight \(c/12\) is integral. Consequently

\[
q(t)=0,
\qquad b(t,e)=\frac12,
\qquad b(t,f)=0,
\qquad 2t\in E.
\tag{14}
\]

The order of \(t\) is the important point. Homogeneity of the metric form gives \(q(2t)=4q(t)=0\); by (13), \(2t\) is either \(0\) or \(e\). The second case would imply

\[
\frac12=b(t,e)=b(t,2t)=2b(t,t)=4q(t)=0\pmod1,
\tag{15}
\]

a contradiction. Thus \(2t=0\). Since \(t\notin E\), the subgroup

\[
H=\langle t,f\rangle
\quad\text{satisfies}\quad
|H|=4,
\quad H=H^\perp,
\quad q(0)=q(t)=0,
\quad q(f)=q(f+t)=\frac12.
\tag{16}
\]

In particular, integral twisted weight has been supplemented by an actual order-two proof; it is not being treated as sufficient by itself.

## Actual superextension

First extend \(B\) by the order-two bosonic current \(B_t\). Then extend the result by the induced order-two fermionic current \(B_f\oplus B_{f+t}\). The two cases of CKM Theorem 4.2 apply because the respective twists are \(+1,-1\) and the categorical dimensions are \(+1\). This gives

\[
S'=B\oplus B_t\oplus B_f\oplus B_{f+t},
\quad
S'_{\overline0}=B\oplus B_t,
\quad
S'_{\overline1}=B_f\oplus B_{f+t}.
\tag{17}
\]

All added summands have positive weight, so there is precisely one vacuum. In each extension the nonzero simple-current product with the inverse degree implies simplicity. CMSY Theorems 4.10 and 4.21 then give strong rationality, including self-contragredience; their nonnegative-grading convention is supplemented here by the separately checked unique-vacuum condition.

For completeness, the intermediate even part has metric group \(t^\perp/\langle t\rangle\), of order four. The image of \(f\) has norm \(1/2\), order two, and orthogonal complement equal to its own order-two subgroup. The local-module equivalence of [CKM Theorem 3.65](https://arxiv.org/html/1705.05017v2#S3.Thmrema65) therefore leaves only the vacuum induction orbit for untwisted \(S'\)-modules. Thus \(S'\) is self-dual. All nonvacuum modules of its even part restrict to positive-weight \(B\)-modules, so it remains nice.

The subextension on \(B\oplus B_f\) is isomorphic to the already existing \(T^g\), with the isomorphism fixed on \(B\). This follows also from uniqueness of the order-two simple-current multiplication up to rescaling its nonvacuum summand. Therefore the invariant superconformal vector \(G^{(1)}+G^{(2)}\in T^g\) supplies an \(N=1\) structure on \(S'\), with charge \(2c\). Its Ramond zero mode again satisfies \(G_0^2=L_0-(2c)/24\).

## Ramond sector and index valuation

The \(B\)-labels of the Ramond sector of \(S'\) satisfy

\[
b(t,x)=0,
\qquad b(f,x)=\frac12.
\tag{18}
\]

The second condition places them in the \(p\)- or \(pg\)-twisted sector of \(T\). There are exactly four such labels. For a suitable \(r\) in the \(p\)-sector they are

\[
r,\ r+f\quad\text{in the }p\text{-sector},
\qquad
r+t,\ r+f+t\quad\text{in the }pg\text{-sector}.
\tag{19}
\]

To see both the count and the decomposition, (18) is a coset of \(H^\perp=H\). Addition of \(f\) preserves the sector and addition of \(t\) changes \(p\leftrightarrow pg\). The induction orbit under \(H\) is free, so it gives one ordinary irreducible Ramond module with the four distinct \(B\)-summands in (19). By (8), its minimum is at least

\[
\rho(R')\geq\frac c{12}=\frac{c(S')}{24}.
\tag{20}
\]

Let \(K=R_h\) be the input Ramond ground superspace. Then \(\operatorname{sdim}K=I\). Fusion with the electric current \(f\), whose character is \((p,g)=(-1,+1)\), changes parity and preserves the \(g\)-eigenvalue. This character rule follows directly from covariance of the twisted vertex operator for a vector in \(T_f\). Therefore each pair in (19) is a fixed \(g\)-eigenspace with opposite parity components. The parity of the new Ramond module may differ from the displayed old parity by an overall sign on either pair; retain those signs instead of assuming a physical phase convention.

In the \(p\)-sector the critical ground is \(K\otimes K\), with \(g\) the signed flip. Its ordinary superdimension is \(I^2\), and the supertrace of the signed flip is \(I\): only equal basis vectors contribute, with their original parity sign. Projection to either \(g\)-eigenvalue thus contributes

\[
\epsilon_0\frac{I^2+\epsilon_1 I}{2},
\qquad \epsilon_0,\epsilon_1\in\{1,-1\},
\tag{21}
\]

to the new Ramond ground superdimension. In the \(pg\)-sector (11) gives \(g=D\), and (9) gives \(D=1\) on the critical ground \(K\). Projection therefore selects all or none of \(K\), contributing \(0\) or \(\pm I\).

The \(N=1\) pairing makes the full new Ramond supertrace equal to this critical ground superdimension. Hence

\[
I'=\epsilon\frac{I(I+a)}2,
\qquad
\epsilon\in\{1,-1\},
\qquad a\in\{-3,-1,1,3\}.
\tag{22}
\]

This is an allowed-value statement; it does not claim that every displayed choice is realized. Since \(I\ne0\) is even and \(a\) is odd, \(I+a\ne0\) and is odd. It follows that

\[
I'\ne0,
\qquad v_2(I')=v_2(I)-1.
\tag{23}
\]

Moreover, the nonzero ground superdimension forces equality in (20). Thus the Ramond minimum and positivity assumptions propagate to the next step, without a separate assertion that an arbitrary simple-current extension preserves VOA unitarity.

Apply the construction three times to (4). At the first two outputs the index is still even, so the next application satisfies (5). At the third output it is odd and nonzero. This proves (2), with an actual nice self-dual \(N=1\) SVOA \(S_3\) of charge 96.

For comparison, [Albert–Kaidi–Lin, §3.3 and Appendix A](https://arxiv.org/html/2210.14923v2) give the physical symmetric-orbifold index formula and vanishing permutation anomaly when \(c\in12\mathbb Z\). The construction above does not use that physical anomaly statement as its extension theorem. Equations (14)–(17) and (21)–(23) replace the extension and phase assumptions by algebraic arguments.

## Bosonic neighbour

For any of the constructed \(S_k\) with \(k\geq1\), its charge is in \(24\mathbb Z\), hence in \(8\mathbb Z\). Write \(A_k=(S_k)_{\overline0}\). Its four irreducible modules have hyperbolic metric labels

\[
A_k, F_k, R_{k,+}, R_{k,-},
\qquad q=0,\ \frac12,\ 0,\ 0,
\tag{24}
\]

and its Ramond module is \(R_{k,+}\oplus R_{k,-}\), with the two summands of opposite parity. Höhn–Möller Proposition 3.5 constructs actual nice self-dual ordinary VOAs

\[
W_{k,+}=A_k\oplus R_{k,+},
\qquad
W_{k,-}=A_k\oplus R_{k,-}.
\tag{25}
\]

Their characters satisfy the exact identity

\[
Z_{W_{k,+}}-Z_{W_{k,-}}
=\operatorname{str}_{R_k}q^{L_0-c(S_k)/24}=I_k,
\tag{26}
\]

after orienting the Ramond parity accordingly. Thus

\[
\dim(W_{3,+})_4-\dim(W_{3,-})_4=I_3\text{ is odd}.
\tag{27}
\]

This constructs a definite pair of actual strongly rational holomorphic bosonic VOAs, one and only one of which has odd critical dimension. Selecting that member defines \(W\) in (1). The argument is existential between two specified extension objects; it does not supply the full character or assert an exact critical dimension for either member.

## Initial lattice endpoint

We now establish the factor three in (1), independently of the index signs. For \(T_0=S_0\otimes S_0\), equation (3) gives its even part \(AA\oplus SS\), where juxtaposition denotes tensor product. Its two bosonic neighbours are the lattice extensions with glue

\[
AA\oplus SS\oplus VV\oplus CC,
\qquad
AA\oplus SS\oplus VC\oplus CV.
\tag{28}
\]

Both displayed supports are isotropic subgroups of order four in the discriminant group of \(D_{12}\oplus D_{12}\), so their lattices are even unimodular of rank 24. In the first, the vector-vector class supplies the cross roots and the root lattice becomes \(D_{24}\); the lattice is \(D_{24}^{+}\). In the second, the added vector-spinor classes have minimum weight two and the spinor-spinor class has minimum weight three, so the root system remains \(D_{12}^{2}\). It is the Niemeier lattice with that root system. Thus their weight-one dimensions are

\[
24+2\cdot24\cdot23=1128,
\qquad
24+2(2\cdot12\cdot11)=552.
\tag{29}
\]

In particular both are divisible by three. This is an explicit lattice starting point, not an appeal to a complete charge-24 classification.

## Transfer of the factor three

Use the frozen [pointed common-subalgebra theorem](pointed-extension-prime-transfer.md#result). For two actual holomorphic extensions of a common standard pointed ribbon category, its three-primary conclusion applies whenever their support overlap index is prime to three. Every common base below has sixteen simple modules of categorical dimension one, and each holomorphic support has order four. Therefore every overlap index is one, two, or four.

First consider any one doubling \(S\mapsto S'\), with \(T=S\otimes S\) and \(B=T^{\langle p,g\rangle}\) as above. Each bosonic neighbour of \(T\) and each bosonic neighbour of \(S'\) is an actual holomorphic extension of \(B\). The original even part of \(T\) restricts as \(B\oplus B_e\); its two Ramond parity modules are \(g\)-stable because the signed flip commutes with total parity, so each restricts into two of the simple currents in (12). A neighbour consequently has a multiplicity-one isotropic support of order four. The same statement for a neighbour of \(S'\) follows from (17), (19), and (25). Since the endpoints are holomorphic, these supports are Lagrangian. It follows that three-divisibility transfers from either bosonic neighbour of \(T\) to both bosonic neighbours of \(S'\).

At the first doubling, (28)–(29) thus prove three-divisibility for both \(W_{1,+}\) and \(W_{1,-}\).

For the subsequent doubling, let \(S=S_k\) with \(k\in\{1,2\}\), and choose either bosonic neighbour \(W_k\) of \(S_k\). The common base

\[
C_k=(S_k)_{\overline0}\otimes(S_k)_{\overline0}
\tag{30}
\]

has the tensor product of the two four-element hyperbolic metric groups, hence sixteen simple currents. Both \(W_k\otimes W_k\) and either bosonic neighbour of \(S_k\otimes S_k\) are actual holomorphic extensions with multiplicity-one Lagrangian supports of order four. For the latter, the even part consists of the vacuum-vacuum and fermion-fermion classes; a selected Ramond parity adds two of the four products of Ramond classes. The common-subalgebra theorem again transfers three-divisibility between these endpoints.

The tensor product retains three-divisibility of its critical dimension. Indeed, the frozen [constant-term lemma](modular-route.md#constant-term-lemma) gives, for an actual charge-\(24n\) character \(Z_{W_k}=P_k(j)\),

\[
\operatorname{CT} Z_{W_k\otimes W_k}
\equiv P_k(0)^2
\equiv\bigl(\operatorname{CT}Z_{W_k}\bigr)^2
\pmod3.
\tag{31}
\]

Thus the first comparison via \(C_k\) gives the factor three for both neighbours of \(S_k\otimes S_k\), and the second comparison via \(B\) gives it for both neighbours of \(S_{k+1}\). Induction from (29) reaches both \(W_{3,+}\) and \(W_{3,-}\). Combined with (27), this proves (1).

## Scope and review

The proof supplies an actual satisfying bosonic seed with odd critical dimension at charge 96. All extension, positivity, parity, and overlap hypotheses used in the construction are stated above. Neither an exact phase-dependent numerical index nor an \(S_8\) orbifold is needed.

The missing global issue remains coverage: this construction does not place an arbitrary VOA, or its tensor product with this seed, into a previously proved family. It also makes no claim that the seed is a new isomorphism type.

The author completed a whole-file readback of all 31 equations. The [sole independent whole-proof and primary-source review](../msg/literature-iterated-super-permutation-review-2026-10-07.md) passed without correction, checking actual extension and positivity, the projective stabilizer lifts, the order-two argument, the Ramond induction and parity calculation, the initial lattice endpoints, and both three-primary comparisons. The root separately read all equations and checked scope. The note is frozen. No canonical result or status file is changed by this note.
