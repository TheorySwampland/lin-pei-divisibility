# Cyclic current locality

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `4863939`. This note proves that the current Lie algebras of sufficiently long actual cyclic pairing endpoints repeat a fixed finite pattern, including the affine levels. The input is the bounded interval decomposition and compatible actual open-chain extensions established in [cyclic endpoint current transport](cyclic-endpoint-current-transport.md). The conclusion is about the weight-one algebra and its normalized invariant form, not a tensor decomposition of the full endpoint VOA.

## The local input

Let \(U\) be the actual paired base in the [spectral construction](paired-character-spectral-integrality.md), with \(s=|\operatorname{Irr}\mathcal C|\), and let \(W_k\) be the actual cyclic pairing endpoint over \(U^{\otimes k}\). Write

\[
\mathfrak g_k=(W_k)_1,
\qquad
\kappa(a,b)\mathbf1=a_1b.
\tag{1}
\]

For \(k>s\), the companion note supplies a direct sum

\[
\mathfrak g_k
=\bigoplus_{\substack{I\text{ cyclic interval}\\1\le |I|\le s}}E_I,
\qquad \dim E_I=d_{|I|},
\qquad D=\sum_{r=1}^s d_r,
\qquad \dim\mathfrak g_k=kD.
\tag{2}
\]

The summands have the following actual properties.

* \(E_I\) consists of currents with exact support \(I\). It is nondegenerate for \(\kappa\), and distinct exact supports are orthogonal.
* Currents on disjoint supports commute. The current spaces supported inside a proper interval \(J\) form the weight-one Lie algebra \(\mathfrak b_J\) of the actual open-chain extension on \(J\).
* The forms, products and nested embeddings of these interval algebras are independent of the ambient cycle length whenever the interval is proper. Translation of the cyclic pairing construction transports them by one site.
* Every \(\mathfrak g_k\) and \(\mathfrak b_J\) is reductive. Its simple ideals have positive integral affine levels.

For clarity, the bounded range is a consequence of actual CFT type. Every nontrivial closed label walk has positive integral total lowest weight. A weight-one walk can therefore have only one nontrivial simple excursion through the vacuum label, plus vacuum loops, once \(k>s\). Its length is at most \(s\). The orthogonality and local embeddings come from the actual \(U^{\otimes k}\)-summands and the unit maps of the canonical pairing algebras. The companion note gives this construction rather than assuming a locality structure on arbitrary formal characters.

If \(D=0\), then \(\mathfrak g_k=0\) for every \(k>s\), and all conclusions below are immediate. Assume \(D>0\), and put

\[
B=(2s-1)D,
\qquad r_* =\left\lfloor\frac B2\right\rfloor,
\qquad d_* =\max\{248,\,2r_*^2+r_*\},
\tag{3}
\]

\[
L=s d_*+2(s-1),
\qquad K=2L+2s.
\tag{4}
\]

These bounds are intentionally generous. No optimization is needed for the argument.

## A bound on the simple factor

For a basis vector \(a\in E_I\) with \(|I|=\ell\le s\), its adjoint action vanishes on every \(E_J\) disjoint from \(I\). When \(k>2s\), there are exactly \(\ell+r-1\) cyclic intervals of length \(r\le s\) meeting \(I\). Thus

\[
\operatorname{rank}(\operatorname{ad}a)
\le\sum_{r=1}^s(\ell+r-1)d_r
\le B.
\tag{5}
\]

We use the elementary simple-Lie-algebra bound

\[
0\ne x\in\mathfrak s\text{ simple}
\quad\Longrightarrow\quad
\operatorname{rank}(\operatorname{ad}_{\mathfrak s}x)
\ge2\operatorname{rank}\mathfrak s.
\tag{6}
\]

Here is a source-backed proof that covers nonnilpotent \(x\). The projective rank locus \(\{[y]:\operatorname{rank}(\operatorname{ad}y)\le\operatorname{rank}(\operatorname{ad}x)\}\) is closed and invariant. The closure of the projective adjoint orbit of \([x]\) contains the highest-root line: a Borel fixed point in this complete orbit closure is the unique highest-weight line of the irreducible adjoint representation. Hence the rank at \(x\) is at least the rank at a highest-root vector. The latter is the minimal nilpotent orbit dimension \(2h^\vee-2\), by [Wang, Theorem 1](https://arxiv.org/html/math/9907141). Finally, the coroot of the highest long root has positive integral coefficients on every simple coroot, whose sum is \(h^\vee-1\). Thus \(h^\vee\ge\operatorname{rank}\mathfrak s+1\), proving (6).

Let \(\mathfrak s\) be a simple ideal of \(\mathfrak g_k\). Some local basis vector \(a\) has nonzero projection \(a_{\mathfrak s}\) onto it. The adjoint action on the reductive direct sum is block diagonal, so (5)–(6) imply

\[
\operatorname{rank}\mathfrak s\le r_*.
\tag{7}
\]

For the classical simple Lie algebras of rank \(r\), the dimension is at most \(2r^2+r\); every exceptional simple Lie algebra has dimension at most \(248\). Consequently

\[
\boxed{\dim\mathfrak s\le d_*.}
\tag{8}
\]

This is a bound on the actual simple ideals, obtained before identifying their types or levels.

## A simple ideal has bounded support

Let \(\pi_{\mathfrak s}:\mathfrak g_k\to\mathfrak s\) be the ideal projection. Choose a local basis vector \(a_1\) with \(\pi_{\mathfrak s}(a_1)\ne0\), and let \(H\) be the Lie subalgebra generated by the projections chosen so far.

If \(0\ne H\ne\mathfrak s\), there is a further local basis vector \(a\) whose projection lies outside \(H\) and does not centralize \(H\). Otherwise every projected basis vector belongs to \(H\) or its centralizer, and therefore

\[
[H,\mathfrak s]\subseteq H,
\]

contradicting the simplicity of \(\mathfrak s\). The new projection fails to commute with at least one previous projected generator. The corresponding original local basis vectors consequently have overlapping supports, because disjoint currents commute.

Adjoining such a generator strictly increases \(\dim H\). After at most \(\dim\mathfrak s\le d_*\) choices, the projections generate all of \(\mathfrak s\). Their supports have connected union \(J_0\), of length at most

\[
|J_0|\le s\dim\mathfrak s\le s d_*.
\tag{9}
\]

For \(k>K\), this is a proper cyclic interval. Every local basis vector whose support is disjoint from \(J_0\) commutes with all the chosen original generators. Its projection therefore centralizes \(\mathfrak s\), and must vanish.

Let \(J\) be \(J_0\) enlarged by \(s-1\) sites at each end. Every interval of length at most \(s\) that meets \(J_0\) is contained in \(J\). It follows that

\[
\pi_{\mathfrak s}(E_I)=0\qquad(I\not\subseteq J).
\tag{10}
\]

Distinct simple ideals and the center are orthogonal for any invariant form on a reductive Lie algebra. Hence, for \(x\in\mathfrak s\) and \(b\in E_I\) as in (10),

\[
\kappa(x,b)=\kappa(x,\pi_{\mathfrak s}b)=0.
\]

The nondegenerate exact-support decomposition (2) then implies

\[
\boxed{\mathfrak s\subseteq\mathfrak b_J,
\qquad |J|\le L.}
\tag{11}
\]

The projection itself was not assumed local. Equation (11) proves locality from the invariant form and the bounded set of generators. No positive-definite form or compatible compact real form has been assumed.

## The local ideal test

Consider the fixed integer intervals

\[
I_0=[0,L-1],
\qquad J_0=[-(s-1),L+s-2].
\tag{12}
\]

Inside the one fixed reductive algebra \(\mathfrak b_{J_0}\), take the simple ideals \(\mathfrak s\) satisfying

\[
\mathfrak s\subseteq\mathfrak b_{I_0},
\qquad
\min\operatorname{supp}(\mathfrak s)=0.
\tag{13}
\]

Here the support of a subspace is the union of the exact intervals on which its coordinate projections in (2) are nonzero. This is a finite set of actual simple ideals, with fixed affine levels.

Every ideal in (13) becomes a simple ideal of \(\mathfrak g_k\) whenever \(k>K\). Indeed, every current whose interval meets \(I_0\) is contained in \(J_0\), and currents disjoint from \(I_0\) commute with it. Thus the ideal condition is tested entirely inside \(\mathfrak b_{J_0}\).

Conversely, by (11), every simple ideal of \(\mathfrak g_k\) is supported in a cyclic interval of length at most \(L<k/2\). Its complement has a unique gap longer than half the cycle, so its support has a canonical starting site. Translate that site to zero. The ideal is now contained in \(\mathfrak b_{I_0}\); since it is an ideal of the full algebra, it is a simple ideal of \(\mathfrak b_{J_0}\), and satisfies (13).

No nonidentity cyclic translation can preserve such a simple ideal. If it did, its nonempty support would be invariant under a nontrivial rotation. An orbit of that rotation cannot fit inside an arc shorter than half the cycle. Consequently every translation orbit of simple ideals has length exactly \(k\), and meets (13) exactly once.

This proves that the list of simple types and levels per translation orbit is independent of \(k\) once \(k>K\). It is determined inside a fixed finite open-chain extension; there is no limiting or asymptotic argument.

## The eventual current pattern

Let \(a_t\) count the ideals in (13) with simple type and level \(t=(\mathfrak s_t,\ell_t)\). Put

\[
z_*=D-\sum_t a_t\dim\mathfrak s_t.
\tag{14}
\]

The actual reductive decomposition shows \(z_*\in\mathbb Z_{\ge0}\). Define a finite reductive metric Lie algebra

\[
\mathfrak g_*=
\mathbb C^{z_*}\oplus
\bigoplus_t\mathfrak s_t^{\oplus a_t},
\tag{15}
\]

with the recorded affine levels on the simple factors and any fixed nondegenerate symmetric form on its center. Then

\[
\boxed{
(\mathfrak g_k,\kappa)
\cong(\mathfrak g_*,\kappa_*)^{\oplus k}
\qquad(k>K).
}
\tag{16}
\]

The center assertion uses only that nondegenerate symmetric forms over \(\mathbb C\) are classified by dimension. Its decomposition need not be canonical, and no integral charge lattice on the center is identified. Equation (16) is not a claim that \(W_k\) is the \(k\)-fold tensor power of a VOA, or that \(\mathfrak g_*\) is itself the current algebra of an eligible holomorphic VOA.

For every current sewing invariant in [the finite-genus construction](current-sewing-elliptic-divisor.md), the direct-sum formula now gives the exact simultaneous transport

\[
\boxed{I_{\boldsymbol\ell}(W_k)=kI_{\boldsymbol\ell}(\mathfrak g_*)
\qquad(k>K).}
\tag{17}
\]

This holds for all tuples \(\boldsymbol\ell\) at once, rather than for a fixed genus followed by an increasing cycle-length threshold. In particular, if \(e_*\) is the multiplicity of \((E_8,1)\) in (15), then

\[
\boxed{e(W_k)=ke_*\qquad(k>K).}
\tag{18}
\]

The companion transport note applies (18) to the elliptic character divisor. A level-one \(E_8\) factor in one sufficiently long cyclic endpoint then occurs in every sufficiently long endpoint. Their character values at \(j=0\) all vanish, which forces the paired character matrix at \(\rho\) to be nilpotent and transfers the vanishing to the one-copy endpoint.

The remaining premise is substantive: the theorem does not force \(e_*>0\), and it does not determine the current algebra of a short cyclic endpoint from the eventual pattern. Nontrivial closed label cycles with no vacuum cut can contribute at those short lengths. Universal Lin–Pei divisibility remains unresolved.
