# Cyclic endpoint current transport

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `4863939`. This note constructs actual interval subextensions of the cyclic pairing endpoints and derives transport statements for their current products and higher sewing. A local level-one \(E_8\) factor propagates to every sufficiently long cycle. The resulting elliptic zeros then propagate back to every cycle by the finite spectral identity, without a loss from changing the central charge.

The theorem starts from a supplied paired conformal base. It does not produce such a base for every target, or prove the existence of the local \(E_8\) factor. The author completion theorem is used in its established scope; no independent re-examination of that theorem or formal-character positivity is included.

## Actual endpoint and interval algebra

Let \(U\) be the paired base of [the spectral construction](paired-character-spectral-integrality.md), with

\[
\operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}},
\quad c(U)=24n,
\quad s=|\operatorname{Irr}(\mathcal C)|.
\tag{1}
\]

The category labels include the vacuum \(0\). Write \(U_{ij}\) for the actual simple modules, \(h_{ij}\) for their lowest weights, and \(t_{ij}\) for their top dimensions. Then \(U_{00}=U\), \(h_{00}=0\), and \(t_{00}=1\). All \(h_{ij}\ge0\) by the [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem).

For a cycle of length \(k\), the actual holomorphic pairing extension has underlying module

\[
W_k=\bigoplus_{i_1,\ldots,i_k}
U_{i_1i_2}\otimes U_{i_2i_3}\otimes\cdots\otimes U_{i_ki_1},
\qquad
Z_{W_k}=P_k(j)=\operatorname{Tr}X^k.
\tag{2}
\]

Every \(W_k\) is of CFT type by the [completion theorem](holomorphic-completion-cft.md). These are actual extensions, including their products.

For an interval of \(\ell\) sites, define the open-chain extension, with the convention \(B_1=U\),

\[
B_\ell=
\bigoplus_{i_1,\ldots,i_{\ell-1}}
U_{0i_1}\otimes U_{i_1i_2}\otimes\cdots\otimes U_{i_{\ell-1}0}.
\tag{3}
\]

Its algebra object pairs the right categorical factor of each site with the left factor of the next site, using the canonical diagonal algebra, and leaves the two outer factors in their units. It is a tensor product of \(\ell-1\) connected étale algebras on disjoint categorical factor pairs. Thus (3) is an actual strongly rational CFT-type extension of \(U^{\otimes\ell}\), by the same completion theorem.

There are compatible inclusions

\[
\boxed{
B_\ell\otimes U^{\otimes(k-\ell)}\hookrightarrow W_k
\qquad(k\ge\ell),
}
\tag{4}
\]

for every chosen interval in the cycle. On the algebra objects, use the identity on the retained internal pairings and the unit map on every omitted pairing. This is a map of actual algebra objects. The extension correspondence carries it to a VOA inclusion, with the indicated partial conformal vectors. The relevant reconstruction is [Huang–Kirillov–Lepowsky, Theorem 3.2](https://arxiv.org/html/1406.3420); the canonical diagonal algebra is constructed in [Creutzig–Kanade–McRae, §3.3](https://arxiv.org/html/1906.00119v2).

The maps are compatible with nested intervals and with the cyclic rotation of tensor sites. More explicitly, the cyclic matching algebra is the tensor product of identical canonical algebras on its disjoint categorical edge pairs. Rotation permutes these factors, with its \(k\)-fold composite equal to the identity by tensor coherence. Reconstruction therefore gives a genuine cyclic rotation of \(W_k\), preserving its normalized form. No assertion that \(U\) factors into two VOAs is used here.

## Weight-one support is uniformly short

For a closed label walk \(\gamma=(i_1,\ldots,i_r,i_1)\), put

\[
h(\gamma)=\sum_{a=1}^r h_{i_ai_{a+1}}.
\tag{5}
\]

The corresponding summand occurs in \(W_r\). Its twist is one, and the actual endpoint is of CFT type. Consequently

\[
h(\gamma)\in\mathbb Z_{\ge0},
\qquad
\gamma\text{ not entirely vacuum}\Longrightarrow h(\gamma)\ge1.
\tag{6}
\]

This integer lower bound for closed walks is stronger for the present purpose than a lower bound on individual \(h_{ij}\). It allows individual nonvacuum modules to have weight zero.

Consider a summand of (2) contributing to \((W_k)_1\). If its label walk is nontrivial, then its lowest weight is exactly one, and all its tensor factors are in their top spaces. A repeated nonzero label splits the walk into two nontrivial closed walks. Each would have weight at least one by (6), which is impossible. Likewise two separate excursions from the vacuum label would have total weight at least two.

Therefore, when \(k>s\), the walk consists of precisely one segment

\[
0,i_1,\ldots,i_{r-1},0,
\qquad
2\le r\le s,
\tag{7}
\]

with distinct nonzero interior labels, together with vacuum loops. Its nonvacuum module factors occupy exactly \(r\) consecutive tensor sites. The all-vacuum summand instead contributes the ordinary base currents, one tensor site at a time. In particular, the current space is spanned by currents belonging to actual interval extensions of length at most \(s\).

Define

\[
\begin{aligned}
d_1&=\dim U_1,\\
d_r&=\sum_{\substack{i_1,\ldots,i_{r-1}\ne0\ \text{distinct}\\
h_{0i_1}+h_{i_1i_2}+\cdots+h_{i_{r-1}0}=1}}
t_{0i_1}t_{i_1i_2}\cdots t_{i_{r-1}0}
\quad(2\le r\le s),\\
D&=\sum_{r=1}^s d_r.
\end{aligned}
\tag{8}
\]

Each cyclic placement of (7) is distinct, since its first nonzero label has a unique preceding vacuum boundary. Thus

\[
\boxed{\dim(W_k)_1=kD\qquad(k>s).}
\tag{9}
\]

For the open interval one similarly obtains

\[
\dim(B_\ell)_1
=\sum_{r=1}^{\min(s,\ell)}(\ell-r+1)d_r.
\tag{10}
\]

These formulas describe all current states, not merely a subspace of inherited base currents.

## The local current decomposition

For a cyclic interval \(I\) of length \(r\le s\), let \(E_I\) be the direct sum of the top spaces in (7) with exact support \(I\); for a singleton use its copy of \(U_1\). Then

\[
\mathfrak g_k:=(W_k)_1=\bigoplus_{|I|\le s}E_I,
\qquad \dim E_I=d_{|I|}.
\tag{11}
\]

This is a direct sum of vector spaces, not an assertion that the summands are Lie ideals. Let \(\kappa(a,b)\mathbf1=a_1b\). The invariant pairing can pair two simple \(U^{\otimes k}\)-summands only when they are contragredient. Contragredience preserves their exact interval support. Hence

\[
\boxed{\kappa(E_I,E_J)=0\ (I\ne J),
\qquad \kappa|_{E_I}\text{ is nondegenerate}.}
\tag{12}
\]

The second assertion follows by taking the direct sum of all contragredient sectors with that support. For singleton intervals it is the nondegenerate current pairing of \(U\). Distinct singleton factors are orthogonal in the tensor-product vacuum summand.

The actual interval inclusions (4) give

\[
\boxed{[E_I,E_J]=0\qquad(I\cap J=\varnothing).}
\tag{13}
\]

Indeed, disjoint interval algebras embed as commuting tensor factors by the same algebra-unit construction. On every fixed interval, all products and pairings in (11)–(13) agree with those in the corresponding \(B_\ell\), independently of the total cycle length. This is the actual multiplication input that an ordinary branching character identity does not contain.

One immediate quantitative consequence is useful for the Lie-locality theorem. For \(a\in E_I\), \(|I|\le s\), and \(k>2s\),

\[
\operatorname{rank}(\operatorname{ad}a)
\le\sum_{r=1}^s(|I|+r-1)d_r
\le(2s-1)D.
\tag{14}
\]

Only the intervals meeting \(I\) can contribute to the image; there are \(|I|+r-1\) such intervals of length \(r\).

## Connected sewing transport

For a nonempty tuple \(\boldsymbol\ell\), let \(I_{\boldsymbol\ell}\) be the current sewing invariant of [the finite-genus determination theorem](current-sewing-elliptic-divisor.md#the-current-sewing-invariant), and put \(m=\sum_i\ell_i\). The empty tuple is already handled by (9). There is a rational number \(\alpha_{\boldsymbol\ell}\), depending on the actual open-chain products, such that

\[
\boxed{
I_{\boldsymbol\ell}(W_k)=k\alpha_{\boldsymbol\ell}
\qquad(k>3sm).
}
\tag{15}
\]

To prove this, expand its current zero-mode traces using the cubic tensor
\(f(a,b,c)=\kappa([a,b],c)\) and inverse \(\kappa\)-edges. There are \(2m\) cubic vertices and \(3m\) edges, and the contraction graph is connected. Choose bases in the blocks (11). By (12), every inverse-form edge pairs states with the same interval support.

If the three interval supports at a cubic vertex had a disconnected intersection graph, one interval would be disjoint from the other two. Invariance of \(\kappa\) and (13) would make that cubic coefficient zero. Thus a nonzero assignment has connected interval-intersection graph, globally as well as at each vertex. Its union is a connected arc of at most \(3ms\) sites.

When \(k>3ms\), this arc leaves a nonempty gap. Cut at that gap and translate its first site to zero. The resulting finite interval pattern, its cubic coefficients, and its inverse Gram entries are all computed in a fixed open-chain extension by (4). Every such pattern has exactly \(k\) distinct translations in the cycle. Summing their identical contributions proves (15). Rationality follows, for example, from \(\alpha_{\boldsymbol\ell}=I_{\boldsymbol\ell}(W_k)/k\) and the positive-integral-level current decomposition of the actual endpoint.

Consequently

\[
m' I_{\boldsymbol\ell}(W_k)
=k I_{\boldsymbol\ell}(W_{m'})
\quad\text{if }k,m'>3s\sum_i\ell_i.
\tag{16}
\]

The inverse forms here are used over \(\mathbb C\), with the same fixed normalization on all endpoints. Neither \(\alpha_{\boldsymbol\ell}\) nor the individual contractions are claimed to be integral at two or three.

The companion [cyclic current locality theorem](cyclic-current-locality.md) strengthens (15) to a single threshold for all moments simultaneously. From (11)–(14), it bounds the rank of each simple current ideal, then localizes that ideal in a bounded interval using the nondegenerate support pairing. Its ideal property can be checked in one fixed larger open interval. Consequently there are an explicit integer \(K\) and a fixed reductive metric Lie algebra \(\mathfrak g_*\) such that

\[
(W_k)_1\cong\mathfrak g_*^{\oplus k},
\qquad
I_{\boldsymbol\ell}(W_k)=kI_{\boldsymbol\ell}(\mathfrak g_*)
\qquad(k>K),
\tag{16a}
\]

with every simple affine level preserved. For \(D>0\), one possible threshold is

\[
B=(2s-1)D,\quad
r_*=\lfloor B/2\rfloor,\quad
d_* =\max\{248,2r_*^2+r_*\},\quad
L=sd_*+2(s-1),\quad K=2L+2s.
\tag{16b}
\]

If \(D=0\), take \(K=s\); all the long-cycle current spaces are zero. These statements concern current algebras and their forms; they do not assert a tensor-power decomposition of the full endpoint VOA.

## Local holomorphic factor and downward transfer

**Theorem.** Suppose some actual open-chain extension \(B_\ell\) contains a simple \(E_8\) current subalgebra at level one. Then

\[
\boxed{
X(\rho)\text{ is nilpotent},
\qquad P_k(0)=0\quad\text{for every }k\ge1.
}
\tag{17}
\]

Every cyclic and permutation pairing endpoint then has critical coefficient divisible by \(24\).

**Proof.** The current subalgebra generates the regular holomorphic VOA \(V_{E_8}\). By (4), it embeds at the same level in every \(W_k\) for \(k\ge\ell\). Holomorphic-factor decomposition, as proved in [the elliptic divisor note](current-sewing-elliptic-divisor.md#actual-multiplication-forces-an-elliptic-divisor), gives

\[
W_k\cong V_{E_8}\otimes C_k.
\tag{18}
\]

Its character vanishes at \(\rho\), since \(Z_{V_{E_8}}=E_4/\eta^8\) does and \(Z_{C_k}\) is holomorphic there. Hence

\[
\operatorname{Tr}X(\rho)^k=P_k(0)=0
\qquad(k\ge\ell).
\tag{19}
\]

Let \(\lambda_1,\ldots,\lambda_r\) be the distinct nonzero eigenvalues of \(X(\rho)\), with positive integer multiplicities \(a_1,\ldots,a_r\). The \(r\) consecutive equations in (19), starting at any \(K\ge\ell\), give

\[
\sum_{j=1}^r a_j\lambda_j^K\lambda_j^v=0,
\qquad 0\le v<r.
\tag{20}
\]

The Vandermonde matrix is invertible. Thus every \(a_j\lambda_j^K=0\), impossible unless \(r=0\). All eigenvalues vanish, so \(X(\rho)\) is nilpotent and all of its positive power traces vanish. This proves (17).

For a pairing permutation \(\pi\), its character value is the product of the \(P_{|c|}(0)\) over its cycles, and hence is also zero. The integral constant-term congruence modulo \(24\) completes the proof. \(\square\)

This is an actual downward transfer from arbitrarily long cycles to the original cyclic endpoint. It uses eventual exact vanishing, rather than a divisibility statement weakened by the larger central charge. A finite block of \(s\) consecutive vanishing power traces already suffices in (20).

The converse is not asserted: spectral nilpotence need not furnish any \(E_8\) factor. The contrapositive is useful. If \(X(\rho)\) has a nonzero eigenvalue, then no finite open-chain extension (3) can contain a level-one \(E_8\) current subalgebra. Any such factor in a short cyclic endpoint would have to use its closure around the cycle rather than occur in an interval extension.

The locality theorem makes the local premise finitely detectable. If \(e_*\) is the multiplicity of \((E_8,1)\) in \(\mathfrak g_*\), then \(e(W_k)=ke_*\) for \(k>K\). The following are equivalent:

* Some finite \(B_\ell\) has a level-one \(E_8\) current subalgebra.
* \(e_*>0\).
* One cyclic endpoint \(W_k\) with \(k>K\) has a level-one \(E_8\) factor.
* Every cyclic endpoint with \(k>K\) has such a factor.

Indeed, (4) gives positivity for arbitrarily large \(k\) from the first condition; (16a) then gives \(e_*>0\) and identifies the last three conditions. The bounded-support part of the locality theorem places any simple factor of a long cycle in a finite open-chain algebra, proving the remaining implication. Its finite local ideal test computes \(e_*\) inside one fixed open-chain current algebra. Thus a single sufficiently long endpoint with this factor already supplies the downward conclusion (17). No assertion that such a factor must occur is made.

## Scope of endpoint control

The construction transports genuine state products through (4), connected current sewing through (15), and a local holomorphic-factor zero through (17). It is independent of a modular-matrix integral lattice or a proposed arithmetic model of the whole sewing theory.

The unresolved premise is a local factor or another local multiplication property with a comparably strong elliptic consequence. Nothing here forces that premise for every paired base, identifies the original holomorphic host with a chosen pairing endpoint, or constructs a paired base for every target. The universal Lin–Pei proposition therefore remains open.
