# Zero-weight exclusion for the selected Li inner twists

Let \(V\) be a strongly rational holomorphic complex VOA of CFT type, let \(p=2\) or \(3\), and let \(h\in V_1\) be a primary toral current whose zero mode is semisimple with integral spectrum on \(V\). Write
\[
q(h)=\frac{\kappa(h,h)}2.
\]
The following argument excludes the equality case for the arithmetic candidate actions:
\[
\boxed{
q(h)\in p^2\mathbb Z,\qquad
g=\exp(-2\pi i h_0/p)\ne1
\quad\Longrightarrow\quad
\rho(V(g))>0.
}
\tag{1}
\]
Changing \(h\) to \(-h\) gives the convention with the opposite exponential sign. Thus the result also covers every nontrivial power of the selected prime-order action.

The proof constructs an actual Li simple current of \(V^g\), determines its order, establishes its evenness directly at the two relevant primes, and derives a contradiction from explicit degree-zero idempotents in its cyclic extension. It does not assume unitarity, a positive vacuum column for an arbitrary fixed-point algebra, or strict positivity of all modules. It is a new author derivation awaiting independent review, and it does not by itself establish the inverse current presentation needed for a two-way neighbor.

## Primary input and convention

Set
\[
u=h/p,\qquad Q=q(u)=q(h)/p^2\in\mathbb Z,
\qquad U=V^g.
\tag{2}
\]
Use Li's convention
\[
\Delta(u,z)
=z^{u_0}\exp\left(
\sum_{r\ge1}\frac{u_r}{-r}(-z)^{-r}
\right),
\qquad
Y^{(u)}(a,z)=Y(\Delta(u,z)a,z).
\tag{3}
\]
Then \(V^{(u)}\) is twisted for \(g=\exp(-2\pi i u_0)\), and
\[
L_n^{(u)}=L_n+u_n+Q\delta_{n,0},
\qquad
a_0^{(u)}=a_0+\kappa(u,a)
\quad(a\in V_1,\ [a,u]=0).
\tag{4}
\]

The precise source input is:

* [Dong–Li–Mason, arXiv:q-alg/9504008v2, Corollary 2.9, Proposition 2.12, and Proposition 2.14](https://arxiv.org/html/q-alg/9504008v2) constructs the invertible \(\Delta\)-twist, identifies it with fusion by the twisted vacuum module, and gives the weight-one construction.
* [Möller, arXiv:1803.03702v1, Theorem 1.4](https://arxiv.org/html/1803.03702v1#S1) gives \(\rho(V(g))\ge0\) and \(\dim V(g)_0=1\) in the equality case. Proposition 1.3 and its proof record strong rationality of the cyclic fixed-point algebra and occurrence of its simple modules in twisted sectors.
* [Carnahan, arXiv:1408.5215v3, Lemma 3.2.5, Proposition 3.2.7, and Theorem 3.2.12](https://arxiv.org/html/1408.5215v3#S3.SS2) supplies contragredient inverses, the symmetry criterion for evenness of a self-dual simple current, and the actual extension by a group of even simple currents.
* [Dong–Mason, *Local and semilocal vertex operator algebras*, Proposition 4.3](https://www.esi.ac.at/preprints/esi1628.pdf) puts every degree-zero idempotent of a lower-truncated VOA in its center under the stated truncation hypothesis. A nonnegatively graded VOA satisfies that hypothesis.

Only the indicated module and extension statements are used. In particular, the argument below does not require importing the broader author-derived positivity assertion in the earlier minimum-zero note.

Since \(V\) is strongly rational and \(g\) is cyclic, \(U\) is strongly rational and hence regular. Its electric eigenspaces
\[
E_j=\{v\in V:h_0v\equiv jv\pmod p\},
\qquad j\in\mathbb Z/p\mathbb Z,
\tag{5}
\]
are irreducible \(U\)-modules by [Dong–Mason's quantum Galois theorem](https://arxiv.org/abs/hep-th/9412037). Every nontrivial action has at least one nonzero \(E_j\), \(j\ne0\).

There is no ordinary-module assumption left implicit in using (3). The invertible Li construction sends each irreducible weak \(U\)-module \(E_j\) to another irreducible weak \(U\)-module. Regularity of \(U\) makes the result ordinary. The finite decomposition
\[
V^{(ku)}\!\downarrow_U
=\bigoplus_j E_j^{(ku)}
\]
therefore has finite-dimensional graded pieces and a lower bound. Thus the irreducible weak twisted module \(V^{(ku)}\) is an ordinary twisted module, to which Möller's theorem applies.

## The equality vector lies in a particular actual simple current

Suppose, for contradiction, that \(V^{(u)}\) has conformal weight zero. Möller's equality statement makes its zero-weight space one-dimensional. Because \(L_0\) and \(h_0\) commute and are semisimple, its generator \(v\) can be chosen with
\[
L_0v=mv,\qquad h_0v=\ell v,
\qquad m\in\mathbb Z_{\ge0},\quad\ell\in\mathbb Z.
\]
Equation (4) gives
\[
0=m+\ell/p+Q,
\qquad
\boxed{\ell=-p(m+Q).}
\tag{6}
\]
The integral norm condition is used here: it forces \(\ell\) to be divisible by \(p\). Hence \(v\) belongs to the underlying electric invariant space \(U=E_0\).

Since \(u_0\) has integral spectrum on \(U\), \(\Delta(u,z)\) defines an ordinary \(U\)-module
\[
J=U^{(u)}.
\tag{7}
\]
Its underlying vector space is exactly \(U\), with the displayed changed fields. It is a simple current by the Li tensor-product identification, and
\[
J\boxtimes_U M\simeq M^{(u)}
\tag{8}
\]
for each irreducible \(U\)-module \(M\). Composition of the \(\Delta\)-operators gives
\[
J^{\boxtimes k}\simeq U^{(ku)}.
\tag{9}
\]
The vector in (6) lies in \(J\), so
\[
\rho(J)=0,\qquad \dim J_0=1.
\tag{10}
\]

Every module in (9) is integrally graded:
\[
L_0^{(ku)}=L_0+ku_0+k^2Q
\quad\text{on the underlying }U.
\tag{11}
\]
It is also nonnegatively graded, because it occurs inside the actual \(g^k\)-twisted module \(V^{(ku)}\), whose lowest conformal weight is nonnegative by Möller. This proves the required nonnegativity for these specific powers, without assuming positivity of arbitrary \(U\)-modules.

## Exact order of the Li simple current

The period \(pu=h\) acts trivially as an automorphism of \(V\), since \(h_0\) has integral spectrum. Thus \(V^{(h)}\) is an irreducible ordinary \(V\)-module, and holomorphicity gives a \(V\)-module isomorphism
\[
\Phi:V\longrightarrow V^{(h)}.
\]
Let \(w=\Phi(\mathbf1)\). Intertwining the current \(h\) gives
\[
(h_0+\kappa(h,h))w=0,
\qquad h_0w=-2p^2Q\,w.
\tag{12}
\]
In particular \(w\in U\). More strongly,
\[
\Phi\,e^{-2\pi i h_0/p}
=e^{-2\pi i(h_0+\kappa(h,h))/p}\Phi
=e^{-2\pi i h_0/p}\Phi,
\tag{13}
\]
since \(\kappa(h,h)/p=2pQ\in\mathbb Z\). Hence \(\Phi\) restricts to an isomorphism \(U\simeq U^{(h)}\). Equations (9) and (13) prove
\[
J^{\boxtimes p}\simeq U.
\tag{14}
\]

The order is not one. Choose a nonzero \(E_j\) with \(j\ne0\). Its original conformal weights are integers, whereas all conformal weights of \(E_j^{(u)}\) lie in
\[
j/p+\mathbb Z,
\]
by (4), (5), and \(Q\in\mathbb Z\). If \(J\simeq U\), equation (8) would identify \(E_j^{(u)}\) with \(E_j\), contradicting their distinct conformal-weight congruences. Therefore
\[
\boxed{\operatorname{ord}(J)=p.}
\tag{15}
\]
This determination uses actual electric modules and their Li fields. It does not infer the order from the order of \(g\) alone.

## Evenness at two and three

To construct an ordinary VOA extension, integer conformal weights alone are not substituted for the evenness requirement.

For \(p=2\), equation (15) and contragredient inversion give \(J'\simeq J\). Its invariant contragredient form is nondegenerate on each weight space, in particular on the one-dimensional space \(J_0\). An antisymmetric form on that line is zero, so the form cannot be antisymmetric. Carnahan's Proposition 3.2.7 therefore makes \(J\) even. The group \(\{U,J\}\) is a group of even simple currents.

For \(p=3\), use the one-dimensional intertwining spaces among the integral-weight modules \(U,J,J^2\). Their diagonal commutativity scalars are signs, as in Carnahan's Lemma 2.3.3. The trace
\[
q_{\rm ab}(i)=\Omega(i,i)
\]
of the abelian intertwining cocycle is a quadratic function on the cyclic group; in particular
\[
q_{\rm ab}(kJ)=q_{\rm ab}(J)^{k^2}.
\]
Since \(3J=0\),
\[
q_{\rm ab}(J)^9=1.
\]
But \(q_{\rm ab}(J)\in\{1,-1\}\), so it is \(1\). The same quadratic identity makes \(J^2\) even. Thus the whole order-three group is even. This uses odd order and actual integral-weight intertwining operators, not a sign inferred from an analytic character ratio.

Carnahan's Theorem 3.2.12 now constructs
\[
\mathcal E=\bigoplus_{k=0}^{p-1}J^k
\tag{16}
\]
as a simple current extension of \(U\), with every prescribed multiplication channel nonzero. It is a simple regular VOA, and its conformal vector is the original one of \(U\). By (11), it is nonnegatively graded, with finite-dimensional graded pieces. One has not yet asserted that \(\mathcal E_0\) is one-dimensional.

## The actual top pairing forces incompatible idempotents

Contragredient inversion identifies \(J^{-1}\simeq J'\). Hence its lowest weight is also zero, and its zero-weight top is dual to \(J_0\). The adjoint-intertwiner construction in Carnahan's Lemma 3.2.5 gives a nonzero intertwining operator
\[
\mathcal Y:J\otimes J'\longrightarrow U((z))
\]
whose vacuum coefficient on zero-weight tops is the contragredient pairing.

For completeness, in the explicit adjoint formula set the test state of \(U\) equal to \(\mathbf1\). For \(a\in J_0\), \(b\in J'_0\), the \(L_1\)-exponentials act trivially because the modules have no negative weights, and the weight factors are \(1\). Therefore
\[
\langle\mathbf1,\mathcal Y(a,z)b\rangle_U
=\langle b,a\rangle_J.
\tag{17}
\]
This is a nonzero constant for suitable \(a,b\). Since the extension multiplication in this one-dimensional intertwining space is nonzero, rescaling \(b\) gives the actual degree-zero identity
\[
\boxed{a_{-1}b=\mathbf1\quad\text{in }\mathcal E.}
\tag{18}
\]

The \((-1)\)-product makes \(\mathcal E_0\) a finite-dimensional commutative associative algebra: all nonnegative products of two degree-zero vectors vanish by nonnegative grading, and the VOA iterate and skew identities then reduce to ordinary associativity and commutativity on degree zero. Equation (18) makes \(a\) a unit in this algebra.

The cyclic grading gives
\[
a^p=\lambda\mathbf1,\qquad \lambda\ne0,
\tag{19}
\]
where powers use the degree-zero \((-1)\)-product. Every \(a^r\), \(0\le r<p\), is nonzero because \(a\) is a unit, and these powers lie in the distinct summands \(J^r\). Choose \(\mu\in\mathbb C\) with \(\mu^p=\lambda\), put \(x=a/\mu\), and choose a primitive \(p\)-th root of unity \(\zeta\). Then
\[
e_j=\frac1p\sum_{r=0}^{p-1}\zeta^{-jr}x^r,
\qquad 0\le j<p,
\tag{20}
\]
are nonzero pairwise orthogonal idempotents in \(\mathcal E_0\), with sum \(\mathbf1\). Their nonzero property follows from the linear independence of the distinct cyclic homogeneous powers.

Dong–Mason's Proposition 4.3 puts these idempotents in the VOA center. They therefore split \(\mathcal E\) into at least \(p\) nonzero ideals, contradicting simplicity of the extension (16).

This contradiction excludes (10), and hence excludes the assumed zero conformal weight of \(V^{(u)}\). Combined with Möller's nonnegative bound, it proves (1).

## A finite equality slice from rational shifts

There is an additional constructive restriction, suggested by the parent branch. For every rational \(t\), the automorphism \(\exp(-2\pi i t h_0)\) has finite order. Its fixed-point VOA is regular. Applying the same finite electric-eigenspace and invertible-\(\Delta(th)\) argument used above shows that \(V^{(th)}\) is an ordinary twisted module. Thus Möller's nonnegative bound applies for every rational \(t\), without needing a separate lattice-branching argument for ordinary grading.

For every original joint eigenstate of energy \(m\) and \(h_0\)-charge \(\ell\), it follows that
\[
m+t\ell+t^2q(h)\ge0\qquad(t\in\mathbb Q).
\tag{R1}
\]
By density this quadratic is nonnegative on \(\mathbb R\). In particular \(q(h)\ge0\). If \(q(h)=0\), (R1) forces every charge \(\ell\) to vanish, so \(h_0=0\) and the selected action is trivial. Thus the nontrivial case has \(q(h)>0\), and
\[
\boxed{\ell^2\le4q(h)m.}
\tag{R2}
\]

If a state had zero weight in \(V^{(h/p)}\), its quadratic (R1) would vanish at \(t=1/p\). This must be its minimum. The linear and constant terms therefore give
\[
\boxed{
m=Q,\qquad \ell=-2pQ.
}
\tag{R3}
\]
Hence the hypothetical one-dimensional zero space is contained in the single finite original slice \(V_Q[h_0=-2pQ]\). This sharpens (6) before the extension contradiction is applied. In particular, its shifted \(h_0\)-charge is zero.

The same argument in a rational toral direction \(u+sk\), when \(k\) is another commuting integral-charge current, forces the shifted \(k_0\)-charge to vanish at a hypothetical zero vector. It supplies the Heisenberg-vacuum charge condition; it does not by itself prove annihilation by the full twisted translation operator.

## What the equality vector does and does not imply directly

The proof does not mistake a one-dimensional zero-energy top for a full module vacuum. The vector \(v\) in (6) has
\[
h_0^{(u)}v
=(\ell+\kappa(h,u))v
=p(Q-m)v.
\tag{21}
\]
Every positive current mode \(h_r\), \(r>0\), kills \(v\), since it lowers its twisted energy. The same reasoning and (4) give
\[
L_rv=0\qquad(r>0).
\]
Thus \(v\) is an original Virasoro-primary and Heisenberg-highest-weight vector. However,
\[
L_{-1}^{(u)}v=(T+u_{-1})v
\]
is not forced to be zero by the \(L_0^{(u)}\)-equality. Equation (R3) does make (21) zero, using all rational shifts in addition to the one-dimensional top statement. A direct appeal to a full vacuum-like vector criterion would still require the translation and remaining mode-annihilation statements.

The construction above instead obtains genuine central idempotents, and therefore actual vacuum-like summands, in a hypothetical simple extension. Their incompatibility with simplicity is the contradiction.

Nor does an ordinary conformal shift identify this Li module with a new VOA on the same vector space. The shifted conformal vector
\[
\widetilde\omega=\omega-Tu
\]
has
\[
\widetilde L_0=L_0+u_0,\qquad
\widetilde c=c-24Q,
\qquad
\widetilde L_{-1}=T.
\tag{22}
\]
Its grading differs from \(L_0^{(u)}\) by the constant \(Q\), and its translation operator differs from \(L_{-1}^{(u)}\). If the hypothetical equality vector existed with \(Q>0\), it would have shifted conformal weight \(-Q\), so that shift would not give a CFT-type rescue. Equation (22) is only a comparison of actual operators, not a replacement for the module proof.

## Consequence and boundary

For \(1\le k<p\), replace \(h\) by \(kh\). The automorphism remains nontrivial of order \(p\), and
\[
q(kh)=k^2q(h)\in p^2\mathbb Z.
\]
Thus every nontrivial sector of the selected cyclic action is strictly positive.

The Li weights lie in \(Q+\frac1p\mathbb Z=\frac1p\mathbb Z\), so the action is type zero. Together with the strict positivity just proved, this supplies the forward cyclic-orbifold realization hypotheses in the usual [van Ekeren–Möller–Scheithauer construction](https://arxiv.org/html/1507.08142v3#S5). Its forward holomorphic CFT-type endpoint is therefore available for the arithmetic candidate action.

This result does not identify the inverse dual automorphism as an inner current exponential on that endpoint, does not provide the inverse current's integral-charge or residual-norm condition, and does not by itself close the two-way residue-transfer argument. Those are separate construction data. The lattice/coset neighbor branch is addressing them.

The constructive exclusion here is confined to the actual inner prime-order twists with \(q(h)\in p^2\mathbb Z\). It provides the requested zero-weight mechanism without extending a conjectural positivity statement to an unspecified class of modules.
