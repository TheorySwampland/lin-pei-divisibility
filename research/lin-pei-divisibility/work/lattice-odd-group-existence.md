# Existence for an odd lattice orbifold

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. The Markdown style skill is applied. This note applies established VOA extension machinery to a positive-definite lattice input, with an explicit proof for the magnetic algebra and its actual ribbon twist. It discharges the fixed-point rationality and extension-existence assumptions in the [odd-group Cartan theorem](lattice-odd-group-cartan.md), while retaining the full anomaly condition.

## Theorem

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\ge1\), and let \(G\leq\operatorname{Aut}(V_L)\) be finite of odd order. Suppose the full anomaly class

\[
[\omega]\in H^3(G,\mathbb C^\times)
\]

is zero. For each coherent trivialization of this class there is an actual strongly rational holomorphic conformal extension \(W\) of \(U=V_L^G\) with

\[
W\big|_U\cong\bigoplus_{[g]\subseteq G}M_{[g,1]},
\tag{1}
\]

where the natural untwisted-double labels are those of the chosen trivialization. It satisfies

\[
\boxed{8\mid\dim W_n.}
\tag{2}
\]

If \(3\nmid|G|\), then

\[
\boxed{24\mid\dim W_n.}
\tag{3}
\]

Consequently these orbifolds satisfy Lin–Pei whenever \(3\nmid|G|\) or \(3\mid n\). No common-Cartan assumption on \(G\), separate fixed-point rationality assumption, or separate existence assumption on \(W\) is required. The construction selects an algebra relative to the coherent trivialization; it does not claim that its underlying module determines a unique algebra or that different trivializations give isomorphic VOAs.

## Fixed-point category and positivity

By [Feit–Thompson, Chapter I, §1, opening theorem](https://msp.org/pjm/1963/13-3/pjm-v13-n3-p01-p.pdf), every finite group of odd order is solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/pdf/1603.05645), PDF p. 34, gives simplicity, regularity, nonnegative grading and self-contragredience of \(U\). With \(U_0=(V_L)_0=\mathbb C\mathbf1\), this gives strong rationality; the strong-rationality formulation of this solvable orbifold result is also stated in [Gannon–Riesen, §2.2](https://arxiv.org/html/2410.00809v1#S2.SS2). Thus the actual module category of \(U\) has its vertex tensor category and ribbon structures.

[Gannon–Riesen, Theorems 2.2 and 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) give the natural braided equivalence with the center of the twisted graded category. The chosen coherent anomaly trivialization identifies this as

\[
\operatorname{Rep}(U)\simeq\mathcal Z(\operatorname{Vec}_G).
\tag{4}
\]

Under this equivalence the simple modules are \(M_{[g,\chi]}\), where \(\chi\) is an ordinary irreducible character of \(C_G(g)\). Their occurrence in the unique irreducible \(g\)-twisted \(V_L\)-module is

\[
V_L(g)\big|_U
\cong\bigoplus_{\chi\in\operatorname{Irr}(C_G(g))}
(\dim\chi)M_{[g,\chi]}.
\tag{5}
\]

These are the sector labels and restriction formula immediately after Gannon–Riesen Theorem 3.1. In particular, every irreducible \(U\)-module occurs in a twisted sector, and every electric module \(M_{[1,\rho]}\) occurs in the untwisted VOA \(V_L\).

We check positivity for all these modules. The arbitrary finite-order normal form in [Höhn–Möller, Theorem 2.13](https://arxiv.org/html/2010.00849v3#S2.Thmthm13), audited in the [normal-form note](lattice-normal-form.md), conjugates each individual \(g\) to

\[
\widehat\nu\exp(2\pi i h(0)),
\qquad h\in(L^\nu)\otimes\mathbb Q.
\tag{6}
\]

Here \(\widehat\nu\) is a standard lattice lift. The general shifted twisted-module formula in [Möller–Scheithauer, §2.2, final paragraphs](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf), PDF p. 7, gives

\[
\rho(V_L(g))
=\rho_\nu+\min_{\alpha\in-h+\pi_\nu(L)}\frac{(\alpha,\alpha)}2,
\qquad
\rho_\nu=\frac1{4m^2}\sum_{j=1}^{m-1}j(m-j)\dim\mathfrak h_j.
\tag{7}
\]

Here \(m=|\nu|\), \(\mathfrak h_j\) is the \(e^{2\pi i j/m}\)-eigenspace in \(L\otimes\mathbb C\), and \(\pi_\nu\) is orthogonal projection to the fixed subspace. The displayed oscillator expression is the eigenvalue form of the vacuum energy in that source. If \(\nu\ne1\), some summand is positive. If \(\nu=1\) and \(g\ne1\), then \(h\notin L'=L\), so the lattice coset \(-h+L\) excludes zero and has positive minimum norm. Hence every nonidentity twisted sector has strictly positive lowest weight. In the untwisted sector, the only weight-zero vector is the vacuum, and it belongs to \(M_{[1,1]}=U\). By (5), every other irreducible \(U\)-module has positive conformal weight. This proof uses an individual normal form for each element and needs no simultaneous lattice lift for \(G\).

## Actual ribbon twist

The equivalence (4) is used initially only as a braided equivalence. We now identify the transported VOA ribbon twist, rather than assuming a ribbon convention. Write \(\theta\) for the actual twist and \(\theta_0\) for the standard twist on the double. On simple objects,

\[
\theta_0([g,\chi])=\frac{\chi(g)}{\chi(1)}.
\tag{8}
\]

Dividing the balancing identities shows that \(t=\theta\theta_0^{-1}\) is a monoidal natural automorphism of the identity. It is scalar on a simple object. If \(Z\) is a simple constituent of \(X\otimes Y\), naturality gives \(t_Z=t_Xt_Y\). Ribbon duality gives \(t_{X^*}=t_X\). In particular, all electric simples have \(t_{[1,\rho]}=1\): they occur in the integer-graded VOA \(V_L\) by (5), and both twists are therefore one there.

Put \(\varepsilon(g)=t_{[g,1]}\). The standard description of \(\mathcal Z(\operatorname{Vec}_G)\) is by finite-dimensional \(G\)-graded spaces with a \(G\)-action conjugating their degrees. The object \([g,1]\) has a basis indexed by the conjugacy class of \(g\), and its action permutes that basis. In \([g,1]\otimes[h,1]\), the degree-\(gh\) fiber is the permutation representation of \(C_G(gh)\) on

\[
\{(x,y):x\sim g,\ y\sim h,\ xy=gh\}.
\tag{9}
\]

This set contains \((g,h)\), so its permutation representation contains the trivial representation. Consequently \([gh,1]\) is a constituent of the tensor product, and

\[
\varepsilon(gh)=\varepsilon(g)\varepsilon(h).
\tag{10}
\]

Since \([g,1]^*=[g^{-1},1]\), ribbon duality gives \(\varepsilon(g^{-1})=\varepsilon(g)\), whereas (10) gives \(\varepsilon(g^{-1})=\varepsilon(g)^{-1}\). Thus \(\varepsilon(g)^2=1\). The group has odd order, so this homomorphism \(G\to\{\pm1\}\) is trivial.

Finally, the degree-\(g\) fiber of \([1,\rho]\otimes[g,1]\) is \(\rho|_{C_G(g)}\). Every irreducible character \(\chi\) of \(C_G(g)\) occurs in one such restriction: restrict the regular representation of \(G\), which becomes \([G:C_G(g)]\) copies of the regular representation of \(C_G(g)\), and decompose it into irreducibles. Thus every \([g,\chi]\) occurs in an electric–magnetic product on which \(t\) is one. We have proved

\[
\theta=\theta_0
\quad\text{on all of }\mathcal Z(\operatorname{Vec}_G).
\tag{11}
\]

The argument uses the actual grading of \(V_L\), but it does not assume the existence of the desired extension \(W\).

## Magnetic algebra

In the graded-space model let

\[
A=\mathbb C[G]=\bigoplus_{g\in G}\mathbb C e_g,
\qquad |e_g|=g,
\qquad x\cdot e_g=e_{xgx^{-1}}.
\tag{12}
\]

Give it multiplication \(e_ge_h=e_{gh}\) and unit \(e_1\). These maps preserve the grading and the \(G\)-action, so they are morphisms in the center. Associativity and the unit identity hold directly. The braiding on homogeneous vectors is \(c(v_g\otimes w)=g\cdot w\otimes v_g\). Therefore

\[
m\,c(e_g\otimes e_h)
=m(e_{ghg^{-1}}\otimes e_g)=e_{gh},
\tag{13}
\]

so the algebra is commutative in this braided category. Its degree-one invariant subspace is \(\mathbb C e_1\); hence it is haploid. Each conjugacy-class subspace is \([g,1]\), giving

\[
A\cong\bigoplus_{[g]}[g,1].
\tag{14}
\]

Its standard twist is the identity, because \(g\cdot e_g=e_g\). By (11), its actual VOA twist is also the identity.

For completeness, the algebra is separable: a bimodule section of multiplication is

\[
s(e_g)=\frac1{|G|}\sum_{x\in G}e_x\otimes e_{x^{-1}g}.
\tag{15}
\]

Every tensor in this sum has degree \(g\); conjugation permutes the summands; and reindexing proves left and right \(A\)-linearity. Also \(ms=\mathrm{id}_A\). It is simple as an algebra object: every nonzero graded ideal contains some nonzero multiple of \(e_g\), and multiplication by \(e_{g^{-1}}\) then puts \(e_1\), hence all of \(A\), in the ideal. These properties transport through (4), including its chosen algebra structure.

## Extension and holomorphicity

Apply [Huang–Kirillov–Lepowsky, Theorem 3.2](https://arxiv.org/pdf/1406.3420), PDF pp. 10–11, to the transported algebra. Its hypotheses are now explicit: \(U\) is simple, every \(U\)-module is completely reducible, its module category has the natural vertex tensor category structure, its irreducible conformal weights are nonnegative with weight zero only in \(U\), and \(U_0\) is one-dimensional. The algebra is haploid, associative, commutative and has identity actual twist. The theorem gives a conformal VOA extension \(W\supset U\) with \(W_0=\mathbb C\mathbf1\). Equations (11) and (14), together with positivity, give nonnegative integral grading and (1).

The extension is simple. An ideal of \(W\) is a \(U\)-submodule closed under the extension multiplication, so it corresponds to an ideal of the transported algebra and must be zero or all of \(W\). This correspondence is also stated explicitly in [Creutzig–McRae–Shimizu–Yadav, Setup 4.4](https://arxiv.org/pdf/2409.14618v2), PDF p. 45, in terms of simplicity of the regular local module. Their Theorem 4.10, PDF p. 47, then makes \(W\) strongly rational: it requires a strongly rational base and a simple nonnegatively graded VOA extension. It supplies, in particular, self-contragredience and \(C_2\)-cofiniteness.

We compute all local \(A\)-modules explicitly. For a left \(A\)-module \(M\) in the center, multiplication gives inverse linear isomorphisms

\[
M_1\longrightarrow M_h,\quad v\longmapsto e_hv,
\qquad
M_h\longrightarrow M_1,\quad w\longmapsto e_{h^{-1}}w.
\tag{16}
\]

Write \(R(x)\) for the \(G\)-action on \(M_1\). Equivariance forces

\[
x\cdot(e_hv)=e_{xhx^{-1}}R(x)v.
\tag{17}
\]

Conversely, every finite-dimensional representation \(R\) determines such an \(A\)-module. The local-module condition is \(\mu c_{M,A}c_{A,M}=\mu\), where \(\mu\) is the module action. Using the braiding above and (17) gives

\[
\mu c_{M,A}c_{A,M}(e_g\otimes e_hv)
=e_{gh}R(g)v,
\qquad
\mu(e_g\otimes e_hv)=e_{gh}v.
\tag{18}
\]

Thus locality is exactly the assertion that \(R\) is trivial. Morphisms are precisely linear maps on \(M_1\), and every local module is a direct sum of the regular module \(A\). The local module category is therefore equivalent to \(\operatorname{Vec}\), with unique simple object \(A\).

[Huang–Kirillov–Lepowsky, Theorem 3.4](https://arxiv.org/pdf/1406.3420), PDF p. 16, identifies extension modules with local algebra modules. All grading-restricted generalized \(W\)-modules are included: restriction along the conformal inclusion makes each one a grading-restricted generalized \(U\)-module. It follows that

\[
\operatorname{Rep}(W)\simeq\operatorname{Vec}.
\tag{19}
\]

Hence \(W\) is holomorphic. Its conformal vector is that of \(U\), and its central charge remains \(24n\). This constructs an actual VOA with the required properties, rather than only its putative character or fusion data.

## Arithmetic consequence and scope

We have now verified every hypothesis of the frozen [odd-group Cartan theorem](lattice-odd-group-cartan.md) for \(W\): fixed-point strong rationality, full anomaly trivialization and an actual strongly rational holomorphic extension with (1). That theorem proves (2) and (3). Its character projection and subgroup restriction use the same coherent trivialization used here. Since

\[
\frac{24}{\gcd(24,2n)}=\frac{12}{\gcd(12,n)},
\]

divisibility by eight is already sufficient when \(3\mid n\); when \(3\nmid|G|\), divisibility by 24 proves the target for every \(n\).

The statement holds for each coherent trivialization, and therefore for the transported magnetic algebra associated with each such choice. It does not infer the vanishing of the full anomaly from its restrictions to cyclic subgroups. The argument leaves open the missing three-primary divisibility when \(3\mid|G|\) and \(3\nmid n\). It also makes no claim that arbitrary strongly rational holomorphic VOAs admit a lattice orbifold presentation.

## Review

The complete saved note passed author readback, independent whole-file review and supervisor whole-file review. These checks included all nineteen numbered equations, the exact primary source locations and hypotheses, lattice positivity, the nonabelian odd ribbon argument, magnetic algebra and separability, VOA simplicity and strong rationality, the explicit local-module calculation, and the arithmetic scope. Review corrected the notation for the minimum in (7) and made complete reducibility of the base module category explicit; no mathematical correction was required. The saved review update was read back, and the note is frozen. Final research-lead review also passed the complete proof, with direct verification of the HKL extension theorem and the CMSY strong-rationality theorem against their primary texts. No earlier frozen note was modified. Work on this branch stops after this review in accordance with Owner's pause instruction.
