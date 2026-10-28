# Full-center construction and chiral realization

## Result

The canonical Lagrangian algebra in \(\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\), for \(\mathcal C=\operatorname{Rep}(U)\), does not by itself construct a holomorphic chiral VOA from \(U\). It constructs the categorical algebra and, using the original VOA on the right as an antichiral theory, a full field algebra. To obtain a chiral extension, one needs an actual VOA realization of the reversed factor, or an equivalent holomorphic-host construction supplying that realization.

This is an exact theorem-level boundary, rather than a negative search result. The recent Dong–Li–Ren–Wang paper, [*Reverse Module Categories of Vertex Operator Algebras*, arXiv:2610.26907v1](https://arxiv.org/html/2610.26907v1), still states reverse realization as Conjecture 2.1. Under its strict positivity condition on non-vacuum module weights, Theorem 3.1 equates reverse realization with a holomorphic VOA containing the two VOAs as mutual commutants. Its subsequent results preserve an existing realization through specified constructions.

The same issue remains in the larger class currently under investigation: strongly rational \(U\) with \(h_{\min}(U)=0\) and positive vacuum \(S\)-column. The CFT-type condition for a proposed diagonal chiral extension can be checked exactly from its matched lowest weights; see below. No negative-minimum argument is used here.

## Categorical object

The reverse ribbon category has inverse braiding and inverse twist. The object

\[
A_{\mathrm{can}}=\bigoplus_{i\in\operatorname{Irr}(\mathcal C)}X_i^*\boxtimes X_i
\]

is a connected étale algebra in \(\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\). For nondegenerate \(\mathcal C\), it is Lagrangian: its category of local modules is \(\mathrm{Vec}\). This construction is categorical; neither an underlying graded vector space for a new right-hand VOA nor its vertex operator has been supplied. See Davydov–Nikshych–Ostrik, [*On the structure of the Witt group of braided fusion categories*, arXiv:1109.5558v1](https://arxiv.org/html/1109.5558v1), §3.1, and Davydov–Müger–Nikshych–Ostrik, [*The Witt group of non-degenerate braided fusion categories*, arXiv:1009.2117v2](https://arxiv.org/html/1009.2117v2), §4.

The distinction is already visible in Huang–Kong's [*Full field algebras*, arXiv:math/0511328v2](https://arxiv.org/html/math/0511328v2), Theorem 3.8. Starting from one VOA, their diagonal construction gives a conformal full field algebra with left and right variables. Its state space is built from \(\bigoplus_i M_i\otimes M_i'\), and its partition function is of the form \(\sum_i\chi_i(\tau)\overline{\chi_i(\tau)}\). This is not the character of a new holomorphic chiral VOA.

## Chiral realization criterion

Suppose \(U\) and \(R\) are strongly rational and that there is a braid-reversing equivalence

\[
\tau:\operatorname{Rep}(U)\longrightarrow\operatorname{Rep}(R)
\]

which carries twists to inverse twists. Write \(M_i\) for the simple \(U\)-modules and \(N_i=\tau(M_i)\) for their partners. Transporting the canonical algebra gives

\[
A=\bigoplus_i M_i'\otimes N_i.
\]

Creutzig–Kanade–McRae, [*Gluing Vertex Algebras*, arXiv:1906.00119v2](https://arxiv.org/html/1906.00119v2), Theorem 5.10, makes this a simple conformal vertex algebra extension. Inverse twists give integral grading; allowing a minus sign in the twist relation only gives the more general half-integral grading treated in that theorem. Its converse recovers a braid-reversing equivalence from an appropriate already-existing extension. Neither direction constructs \(R\) from the abstract category alone.

Here is a precise sufficient version inside the class of interest. Assume both factors have nonnegative module weights, and put

\[
h_i=h(M_i),\qquad k_i=h(N_i).
\]

Twist cancellation gives \(h_i+k_i\in\mathbb Z\). If

\[
h_i+k_i>0\qquad(i\ne0),
\]

then \(A\) is of CFT type: its vacuum summand contributes one vector at weight zero, and all other summands begin in positive degree. The simple CFT-type diagonal extension is strongly rational by the gluing paper's Corollary 5.13. The canonical algebra is Lagrangian, so the local-module correspondence makes this VOA holomorphic. The extension/local-module correspondence is Huang–Kirillov–Lepowsky, [*Braided tensor categories and extensions of vertex operator algebras*, arXiv:1406.3420v1](https://arxiv.org/html/1406.3420v1), Theorems 3.2–3.5 and Remark 3.3.

More generally, before any theorem is used to deduce CFT type automatically, its exact graded-vector-space test is

\[
\dim A_0
=1+\sum_{\substack{i\ne0\\h_i=k_i=0}}
\dim(M_i)_{0}\,\dim(N_i)_{0}.
\]

Thus, for nonnegative-weight factors, CFT type is equivalent to the absence of a matched non-vacuum pair with both lowest weights zero. This formula does not claim that such a pair can occur together with all the categorical hypotheses; a stronger extension theorem could instead prove that those hypotheses forbid it. The original gluing theorem alone should not be reported as removing this check.

At the level of central charge, any resulting holomorphic VOA has

\[
c_A=c_U+c_R\in8\mathbb Z.
\]

For a holomorphic VOA, this follows immediately from its one-dimensional modular representation: positivity at \(\tau=i\) gives \(S=1\), while \((ST)^3=S^2\) and \(T=e^{-2\pi i c_A/24}\) give \(e^{-2\pi i c_A/8}=1\). Hence the reverse partner must supply \(c_R\equiv-c_U\pmod8\), in addition to \(k_i\equiv-h_i\pmod1\). These congruences do not specify the actual nonnegative lifts \(k_i\) or the characters of \(R\).

## Why the formal replacement fails

### Contragredient

The contragredient module has the same graded dimensions and lowest conformal weight as the original module. In particular \(U'\cong U\) under strong rationality. Substituting contragredient modules into a chiral tensor product does not change the sign of a twist. The object

\[
\bigoplus_i M_i'\otimes M_i
\quad\text{inside }\operatorname{Rep}(U\otimes U)
\]

has twist \(e^{4\pi i h_i}\) on its \(i\)-th summand. Thus it need not be a trivial-twist algebra in the actual chiral module category.

For a concrete obstruction, take the Ising VOA \(U=L(1/2,0)\). Its module of weight \(1/16\) gives a summand of weight \(1/8\), so the naive diagonal is not integrally graded. More strongly, \(U\otimes U\) has central charge \(1\), excluding any holomorphic bosonic conformal extension by the preceding modular relation. The Virasoro minimal-model formula giving these numbers is recorded in Dong–Mason, [*Rational Vertex Operator Algebras and the Effective Central Charge*, arXiv:math/0201318v1](https://arxiv.org/html/math/0201318v1), §4, example (e).

### Scalar conjugation

Scalar conjugation of the VOA preserves its rational central charge and conformal weights. It is not a general mechanism for supplying the inverse twists in the common chiral orientation. Ising has a real defining form, so its scalar conjugate is isomorphic to itself; the preceding central-charge and weight obstruction still applies. This one example suffices to disprove the proposed universal replacement of a reverse partner by a scalar conjugate.

One must distinguish conjugating categorical matrices, or reversing the geometric orientation, from taking a scalar-conjugate VOA and then forming its ordinary chiral module category with the original orientation convention.

### Braiding convention

Choosing the opposite global continuation path reverses a VOA module category's braiding. This observation does not turn \(\operatorname{Rep}(U\otimes U)\) into the mixed product \(\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\). In the VOA tensor product, the two factors follow the same geometric path. Reversing that path reverses both factors. The factorwise parallel-transport formula in the gluing paper's Theorem 5.2 makes this explicit.

### Grading

The antichiral diagonal has integral spin, using \(L_0^L-L_0^R\). That grading cannot serve as a VOA energy grading. Its vacuum sector already contains \(U\otimes U\). For every nonzero \(U_m\), the subspace \(U_0\otimes U_m\) has spin \(-m\), and \(U_m\otimes U_m\) has spin zero. A nontrivial strongly rational VOA has nonzero homogeneous spaces in arbitrarily large degrees. Thus the spin grading is unbounded below and its degree-zero space is infinite-dimensional. The positive sum grading avoids those defects but returns the uncanceled twists \(e^{4\pi i h_i}\).

## Tensor-power obstruction

Replacing the missing reverse partner by sufficiently many additional copies of \(U\) is also not a universal procedure. If \(U^{\otimes m}\otimes H\), with \(H\) holomorphic and \(m>0\), had a strongly rational holomorphic conformal extension, its module category would contain a Lagrangian algebra. Hence

\[
[\operatorname{Rep}(U)]^m=1
\]

in the Witt group. Infinite Witt order rules out every such tensor power, regardless of the central-charge adjustment supplied by \(H\).

There is an explicit example already within the positive, unitary class: \(U=L_{\mathfrak{sl}_2}(3,0)\). The class \([\mathcal C(\mathfrak{sl}_2,3)]\) has infinite Witt order by the torsion-free component described in Davydov–Nikshych–Ostrik, §5.5 and Theorem 5.21. Thus finite tensoring of this one seed, even with holomorphic factors, cannot substitute for a genuinely different reverse partner. This is a counterexample to a proposed general construction shortcut, not to Lin–Pei divisibility.

## Mirror theorem boundary

McRae's [*A general mirror equivalence theorem for coset vertex operator algebras*, arXiv:2107.06577](https://arxiv.org/html/2107.06577), Theorem 1.1, assumes an existing simple conformal algebra \(A\) containing a conformal pair \(U\otimes R\), with a prescribed decomposition and mutual-commutant condition. It derives the braid-reversing equivalence on the module support. Therefore invoking this theorem to obtain the reverse partner before constructing any host would omit an essential hypothesis.

For the present research objective, the categorical full center supplies the multiplication once the reverse chiral theory is available. It does not supply that theory's graded state spaces or its character. The precise unresolved input is a CFT-type chiral realization of the reversed category with appropriate lowest-weight lifts; in the strict-positive subclass, the recent reverse-category paper explicitly identifies it with the holomorphic-host problem. No holomorphic VOA violating the requested arithmetic condition is constructed by this route.
