# Intrinsic VOA route

## Scope and status

This note uses the exact class and normalization in [the problem](../input/problem.md): \(V\) is strongly rational and holomorphic over \(\mathbb C\), \(c=24n\), \(n\geq1\), and

\[
Z_V(\tau)=\sum_{m\geq0}d_mq^{m-n},\qquad d_m=\dim V_m.
\]

The target is equivalent to \(12\mid n d_n\). The general problem is not solved here. The main positive result is the affine-level criterion below, proved directly from Zhu's trace identity. In particular, it applies to every VOA in the stated class whose weight-one Lie algebra has a simple factor of level \(1\) or \(2\). The argument uses no unitarity, integral form, TMF lift, or classification assumption.

## Affine-level criterion

**Proposition.** Suppose a simple Lie algebra factor of \(V_1\) has affine level \(k\in\mathbb Z_{>0}\). Then

\[
24\mid k d_n.
\]

More generally, if the simple factors have levels \(k_1,\ldots,k_s\), and \(g=\gcd(24,k_1,\ldots,k_s)\), then

\[
\frac{24}{g}\mid d_n.
\]

Therefore the Lin–Pei conclusion follows whenever \(g\mid2n\). This includes the presence of a level-\(1\) or level-\(2\) simple factor, regardless of the other factors. If the semisimple part of \(V_1\) is zero, the criterion gives no information.

### Trace identity

Normalize the invariant bilinear form by \(u_1v=B(u,v)\mathbf1\) for \(u,v\in V_1\). Put

\[
S_n=\sum_{r=1}^{n}\sigma_1(r)d_{n-r}\in\mathbb Z.
\]

Then the exact identity is

\[
\operatorname{Tr}_{V_n}(u_0v_0)
=B(u,v)\left(\frac{d_n}{12}-2S_n\right).
\tag{1}
\]

To check the normalization, Zhu recursion, as recorded in [Dong–Mason, equation (3.7)](https://arxiv.org/abs/math/0201318), is

\[
\operatorname{Tr}_V o(u)o(v)q^{L_0-c/24}
=Z_V(u[-1]v,\tau)-\sum_{j\geq1}E^{\mathrm Z}_{2j}(\tau)Z_V(u[2j-1]v,\tau),
\]

where \(E^{\mathrm Z}_2=-1/12+2\sum_{r\geq1}\sigma_1(r)q^r\). For weight-one \(u,v\), only \(j=1\) remains and \(u[1]v=B(u,v)\mathbf1\).

Self-contragredience implies \(L_1V_1=0\), so \(u,v\) have square-bracket weight \(1\), and \(u[-1]v\) has square-bracket weight \(2\). Zhu modularity therefore makes \(F(\tau)=Z_V(u[-1]v,\tau)\) a weakly holomorphic modular form of weight \(2\). Its multiplier is trivial: holomorphicity makes the modular representation one-dimensional, while \(c=24n\) makes \(T\) act as \(1\); the relations of \(SL_2(\mathbb Z)\) then make \(S\) act as \(1\).

The differential \(F(\tau)d\tau\) descends to \(X(1)\). It has no poles away from the unique cusp; regularity at the elliptic point follows from its weight-two transformation law. The residue theorem therefore gives \(\operatorname{CT}F=0\), even when the pole order at infinity exceeds one. Taking constant coefficients in Zhu recursion proves (1).

### Orthogonal representation argument

Let \(H\) be the coroot of a long root in the chosen simple factor, with invariant Lie form normalized by \((H,H)=2\). Integral affine-level theory gives \(B(H,H)=2k\); the relevant VOA result is [Dong–Mason, Theorem 3.1](https://arxiv.org/abs/math/0601569).

The invariant form on \(V_n\) is nondegenerate and symmetric, and every \(u_0\), \(u\in V_1\), is skew-adjoint for it. Thus \(V_n\), restricted to the long-root \(\mathfrak{sl}_2\), is an orthogonal representation. The following elementary parity fact is stronger than merely having integral Dynkin index:

\[
\operatorname{Tr}_{V_n}H_0^2\in4\mathbb Z.
\tag{2}
\]

For completeness, an irreducible \(\mathfrak{sl}_2\)-representation of highest weight \(\ell\) has weights \(\ell,\ell-2,\ldots,-\ell\), hence index

\[
I_\ell=\frac12\operatorname{Tr}H^2
=\binom{\ell+2}{3}.
\]

If \(\ell\) is even, \(I_\ell\) is divisible by \(4\). If \(\ell\) is odd, the irreducible invariant form is alternating, so its multiplicity in an orthogonal representation is even. The index of the whole representation is therefore even, proving (2). No positive-definite Hermitian form is needed.

Equation (1) with \(u=v=H\) now gives

\[
\frac{k d_n}{12}
=\frac12\operatorname{Tr}_{V_n}H_0^2+2kS_n\in2\mathbb Z,
\]

which proves \(24\mid k d_n\). Bézout's identity proves the assertion with \(g\). If \(g\mid2n\), then \(24\mid g d_n\mid 2n d_n\), exactly the desired conclusion.

This derivation was independently checked by the `trace_audit` subagent, including the coefficient and sign of \(E^{\mathrm Z}_2\), the residue argument for arbitrary \(n\), and the strengthening from an integral to an even Dynkin index.

## Integral-charge torus criterion

The same trace identity also applies when there is no simple factor in \(V_1\). Suppose \(h,h'\in V_1\) commute, their zero modes act semisimply with joint integral eigenvalues, and \(t=B(h,h')\in\mathbb Z\). Then

\[
24\mid t d_n.
\tag{4}
\]

Indeed, the skew-adjointness of the zero modes means that the invariant form pairs the joint eigenspace of eigenvalue \((a,b)\) nondegenerately with the eigenspace of eigenvalue \((-a,-b)\). These have equal dimension. Every nonzero paired orbit therefore contributes an even integer \(2ab\) times its multiplicity to \(\operatorname{Tr}_{V_n}(h_0h'_0)\), while the zero orbit contributes zero. Thus the trace is even, and (1) gives

\[
\frac{t d_n}{12}
=\operatorname{Tr}_{V_n}(h_0h'_0)+2tS_n\in2\mathbb Z.
\]

In particular, this proves the stronger \(24\mid d_n\) for every lattice VOA of an even unimodular positive-definite lattice of rank \(24n\), including a rootless lattice. Identify the Heisenberg subspace of \(V_1\) with \(L\otimes\mathbb C\). A primitive \(h\in L\) has a lattice vector \(h'\in L\) with \((h,h')=1\), by unimodularity. Their zero-mode eigenvalues on the momentum sector indexed by \(\alpha\in L\) are the integers \((h,\alpha)\) and \((h',\alpha)\), and their current pairing is \(1\). Equation (4) applies.

This extension was proposed by the root agent and checked against the weight pairing and exact trace formula. For a general VOA, existence of an integral-charge pair with pairing \(1\), or of pairings whose gcd divides \(2n\), remains an additional hypothesis.

## Central-charge-24 case

The case \(n=1\) holds for the full requested VOA class. For \(V_1=0\) it is immediate. Otherwise [van Ekeren–Lam–Möller–Shimakura, Theorem 6.3](https://arxiv.org/abs/2005.12248) places \(V_1\) on Schellekens' list. The resulting dimensions are

\[
\begin{gathered}
24,36,48,60,72,84,96,108,120,132,144,156,168,192,216,\\
240,264,288,300,312,336,360,384,408,456,552,624,744,1128,
\end{gathered}
\]

all multiples of \(12\). This theorem does not require uniqueness of the VOA with \(V_1=0\). It supplies an unconditional VOA statement rather than a physical assumption about all holomorphic CFTs.

## Limitation of the quadratic trace relation

At \(c=24\), equation (1) specializes on \(V_1\) to the familiar relation

\[
\frac{h_i^\vee}{k_i}=\frac{d_1-24}{24}.
\tag{3}
\]

Even with positive integral levels, reductivity, and rank at most \(24\), relation (3) does not by itself imply \(12\mid d_1\). For example, the numerical affine candidate \(D_{4,36}\) has

\[
\dim D_4=28,\qquad h^\vee=6,\qquad
\frac6{36}=\frac{28-24}{24},\qquad
c_{D_{4,36}}=\frac{36\cdot28}{36+6}=24.
\]

It satisfies the level criterion \(24\mid36\cdot28\), but \(12\nmid28\). The affine VOA at this level is **not holomorphic**; this numerical candidate is not a counterexample to the problem. Higher trace or extension constraints must exclude it. The cited classification paper records precisely this distinction: \(221\) affine structures satisfy (3), while the full constraints reduce them to the \(69\) semisimple entries of Schellekens' list.

For general \(n\), the missing cases include \(V_1=0\), an abelian \(V_1\) without a suitable integral-charge pairing, and semisimple levels with \(g\nmid2n\) not otherwise covered by the torus criterion. The obstruction to the affine-level criterion is real already among existing \(c=24\) structures: for \(A_{1,4}^{12}\), \(g=4\nmid2\), so that criterion yields only \(6\mid d_1\), while the actual value \(d_1=36\) also has the missing factor \(2\).

## Limitation of bare duality and permutation integrality

The invariant form on every \(V_m\) is symmetric, independently of \(m\). Thus self-contragredience alone supplies no even-dimensionality argument. The orthogonal representation used above is extra structure supplied by a nonzero simple Lie algebra factor.

The prime cyclic permutation construction does not remove this limitation. If \(f=Z_V\) and the standard type-zero cyclic permutation orbifold of \(V^{\otimes p}\) is used, its constant term is

\[
\frac{\operatorname{CT}(f^p)+(p^2-1)d_n}{p}.
\]

For every integral Laurent series \(f\), Frobenius modulo \(p\) gives \(\operatorname{CT}(f^p)\equiv d_n^p\equiv d_n\pmod p\). Hence the displayed integrality is automatic, including for \(p=2,3\). This calculation alone cannot prove the target. The general permutation formula is in [Bantay](https://arxiv.org/abs/hep-th/9708120); the twisted grading is derived in [Barron–Dong–Mason, Section 3](https://arxiv.org/abs/math/9803118). See the independently maintained [permutation route](permutation-route.md) for further analysis.

## Next question

A universal proof needs arithmetic input that still operates when \(V_1=0\). A concrete intermediate target is to replace the affine level \(k\) in the proved divisibility \(24\mid k d_n\) by the universal integer \(2n\). No construction of such a current algebra or canonical orthogonal representation with the required index has been established here. At \(n>1\), the product \(a_0b\) does not close on \(V_n\): it lands in \(V_{2n-1}\). Replacing it by the degree-preserving mode \(a_{n-1}b\) does not supply the ordinary Lie bracket and representation theory used in this proof.
