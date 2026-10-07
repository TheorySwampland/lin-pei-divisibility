# Hyperbolic invariant source audit

The proved hyperbolic-equivalence theorem does not reduce an arbitrary current-free holomorphic VOA to a distinct lattice or framed seed. If $V_1=0$, its hyperbolic genus is a singleton. This holds at every central charge, including the unresolved range $c=24n\ge48$.

The [entry](../ENTRY.md), [fixed problem](../input/problem.md), and universal coverage boundary in [status](../work/status.md#open-research-question) were read. The target remains the stated divisibility for every strongly rational holomorphic complex VOA; no additional unitarity, framing, or generation hypothesis is imposed here.

## Primary source

The versions checked on 2026-10-07 are Moriwaki's [*Genus of vertex algebras and mass formula*, arXiv:2004.01441v2, March 5, 2021](https://arxiv.org/abs/2004.01441), published in *Mathematische Zeitschrift* 299 (2021), 1473–1505; Möller–Rayhaun's [*Equivalence Relations on Vertex Operator Algebras, I: Genus*, arXiv:2408.07117v1, August 13, 2024](https://arxiv.org/abs/2408.07117); and their [Part II, *Witt Equivalence and Orbifolds*, arXiv:2410.18166v2, January 9, 2025](https://arxiv.org/abs/2410.18166). These are the latest versions listed on the respective arXiv records.

## Definition and invariant

Put $U=II_{1,1}$. For strongly rational $V,W$, Part I, Definition 4.3 requires a conformal vertex-algebra isomorphism

\[
\Phi:V\otimes V_U\longrightarrow W\otimes V_U,
\qquad
\Phi(\mathfrak h_V\oplus\mathfrak h_U)
=\mathfrak h_W\oplus\mathfrak h_U,
\]

for Cartan subalgebras $\mathfrak h_V,\mathfrak h_W$. The preliminary Definition 4.1 drops the Cartan condition; identifying these definitions remains conditional on Conjecture 4.4 concerning Cartan conjugacy. The factor $V_U$ is a conformal vertex algebra, not a strongly rational VOA. [Part I, pp. 32–34](https://arxiv.org/pdf/2408.07117v1#page=33).

The Heisenberg commutant is $C_V=\operatorname{Com}_V(\mathfrak h_V)$; its double commutant is the associated lattice VOA $V_{L_V}$ (Definition 2.12). Theorem 4.7 characterizes hyperbolic equivalence by an isomorphism of commutants, a stabilized associated-lattice isomorphism, and compatible gluing. For **strongly rational holomorphic** $V,W$, Corollary 4.11 simplifies this to

\[
V\sim_{\mathrm{hyp}}W
\quad\Longleftrightarrow\quad
c(V)=c(W)\ \text{and}\ C_V\cong C_W.
\]

No VOA unitarity hypothesis is added. Example 4.12 explicitly states isomorphism rigidity when both weight-one spaces vanish. [Part I, §2.3.3 and §4.2–4.3; Corollary 4.11 and Example 4.12, p. 38](https://arxiv.org/pdf/2408.07117v1#page=38).

## Current-free consequence

Here is the deduction for an arbitrary candidate seed, rather than assuming both weight-one spaces vanish in advance. If $V_1=0$, then

\[
\mathfrak h_V=0,\qquad C_V=V,\qquad L_V=0.
\]

The Cartan condition on $\Phi$ forces $\dim\mathfrak h_W=0$. Since $W_1$ is reductive for strongly rational $W$, this gives $W_1=0$ and $C_W=W$. The commutant isomorphism therefore gives $W\cong V$.

Consequently, no positive-charge lattice VOA is a hyperbolic partner of such a $V$: its Heisenberg rank equals its positive lattice rank. A framed partner exists only if it is already isomorphic to $V$, in which case $V$ itself is framed. This supplies no new case beyond the proved framed family. Adding a positive-definite lattice tensor factor does not erase the obstruction: the Heisenberg commutant of $V\otimes V_M$ is still $V$.

## Original formulation

Moriwaki's unnumbered definition in §4, p. 19, uses **good VH pairs** and stabilization preserving their specified Heisenberg spaces. The conformal version in §5.1 additionally preserves the conformal vector and uses Assumption (A). Proposition 5.22 applies that framework to simple self-contragredient VOAs with $V_1=0$. Lemma 4.10 and Proposition 4.11 identify genus representatives through copies of $II_{1,1}$ in the stabilized maximal lattice. [Moriwaki, pp. 19, 22, 30](https://arxiv.org/pdf/2004.01441v2#page=22).

For $L_V=0$, the stabilized lattice is just $II_{1,1}$. Any embedded sublattice isometric to $II_{1,1}$ has index one, by unimodularity, so this description also gives a singleton. This is consistent with the modern commutant argument above.

Theorem 4.5 is a holomorphic-factor splitting and module-category equivalence theorem; it should not be cited as a universal seed-generation theorem. Theorem 4.16 is a mass formula for a good VH pair, assuming its maximal lattice is positive definite and the specified automorphism-group index is finite. It does not assert that every holomorphic VOA has the same genus as a lattice VOA. [Moriwaki, pp. 21, 24](https://arxiv.org/pdf/2004.01441v2#page=24).

## Orbifold crosscheck

The following requested statements were independently checked in Part II:

| Location | Hypothesis and consequence |
| --- | --- |
| Definition 3.15, p. 26 | Strong Witt equivalence requires isomorphic Heisenberg commutants and Witt-equivalent associated lattices. |
| Theorem 5.17, p. 45 | For strongly rational VOAs, strong Witt equivalence is equivalent to inner-orbifold equivalence; positivity and holomorphy are not extra hypotheses. |
| Corollary 5.19, p. 46 | Hyperbolic equivalence implies inner-orbifold equivalence. For holomorphic endpoints, an abelian-group orbifold, possibly with discrete torsion, suffices. |
| Conjecture 5.6, p. 43 | Positive strongly rational VOAs in the same ordinary Witt class are conjecturally orbifold equivalent. |

Primary locations: [Definition 3.15](https://arxiv.org/pdf/2410.18166v2#page=26), [Theorem 5.17 and Corollary 5.19](https://arxiv.org/pdf/2410.18166v2#page=45), and [Conjecture 5.6](https://arxiv.org/pdf/2410.18166v2#page=43).

Strong Witt equivalence retains the same rank-zero obstruction, so a current-free VOA also has singleton strong-Witt and inner-orbifold classes. Ordinary Witt equivalence is different: every holomorphic VOA of charge $24n$ has the same ordinary Witt class as $V_{E_8}^{\otimes3n}$. Positivity is automatic for holomorphic VOAs. Conjecture 5.6 would therefore provide a general orbifold connection to that seed; the cited theorems do not prove this connection.

## Research consequence

The covered-seed route still needs a generation theorem that can change the Heisenberg commutant, together with a justified divisibility transfer for its permitted operations. Hyperbolic equivalence and its proved inner-orbifold consequence cannot provide that generation theorem for an arbitrary $V_1=0$ target. This conclusion leaves general orbifold equivalence open; it does not assert that a current-free VOA cannot be an outer orbifold of a lattice VOA.

Two independent source checks agreed on the central-charge/commutant criterion, the current-free consequence, and the four Part II statements. Only this owned audit file was written. No assertion about prime-avoiding neighborhood connectivity or Part II Proposition 8.16 is used here.
