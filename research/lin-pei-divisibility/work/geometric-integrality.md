# Integral refinement audit

Status: new necessary distinctions and conditional lemmas; no universal VOA divisibility proof. This note follows the completed [Jacobi specialization theorem](permutation-closure.md) and does not reopen permutation closure or the finite-genus obstruction in [the earlier geometry note](geometry-route.md). The target remains \(12\mid n\dim V_n\) for the exact VOA class at central charge \(24n\).

## A positive Jacobi refinement already fails for an actual VOA

The specialization theorem permits signed Fourier coefficients. That permission is essential if its index is the VOA parameter \(n\).

**Proposition.** Let \(\Phi\) be a weight-zero, index-\(n\) weakly holomorphic Jacobi form with nonnegative integral Fourier coefficients, where \(n\geq1\). If

\[
\Phi(\tau,0)=q^{-n}+O(q^{-n+1}),
\]

then

\[
[q^0]\Phi(\tau,0)\geq2.
\tag{1}
\]

**Proof.** Write \(\Phi=\sum c(e,r)q^e y^r\). Nonnegativity and the specialization imply that no coefficient occurs below energy \(-n\), and that \(\sum_r c(-n,r)=1\). The \(-I\) Jacobi transformation gives \(c(e,r)=c(e,-r)\). Hence

\[
c(-n,0)=1,\qquad c(-n,r)=0\quad(r\neq0).
\]

The elliptic coefficient relation is

\[
c(e,r)=c(e+tr+nt^2,r+2nt)\qquad(t\in\mathbb Z).
\]

Apply it with \((e,r)=(-n,0)\) and \(t=\pm1\). This gives \(c(0,2n)=c(0,-2n)=1\), proving (1). More generally, the same vacuum orbit forces \(c(n(t^2-1),2nt)=1\) for every integer \(t\). ∎

The actual Moonshine VOA has \(n=1\) and character \(J=j-744=q^{-1}+0+196884q+\cdots\). Consequently **its character has no nonnegative index-one Jacobi lift**. In particular, a universal refinement at index \(n\) cannot always be an ordinary trace over an additional grading of the original VOA. This is an obstruction based on an actual VOA, not a formal violating character.

This statement does not exclude signed auxiliary complexes, nor lifts of a larger index. For example, an index congruent to \(n\) modulo 12 would still be sufficient for the arithmetic target, while the vacuum orbit would then reach a different energy. Constructing such a refinement remains additional work.

The signed lift in the specialization proof illustrates the cancellation explicitly. For a root \(v\in E_8\), put

\[
A_1=\frac{E_4^2\Theta_v}{\Delta},\qquad
\Phi_J=A_1-62\phi_{0,1}.
\]

Here \(A_1(\tau,0)=j\) and \(\phi_{0,1}(\tau,0)=12\), so \(\Phi_J(\tau,0)=J\). Its first terms are

\[
\Phi_J=q^{-1}
+\bigl(y^2+y^{-2}-6y-6y^{-1}+10\bigr)+O(q).
\tag{2}
\]

To check (2), the 240 roots of \(E_8\) have inner products \(-2,-1,0,1,2\) with \(v\) with multiplicities \(1,56,126,56,1\). The neutral coefficient of \(A_1\) at energy zero is \(126+480+24=630\), whereas \(\phi_{0,1}=y+10+y^{-1}+O(q)\). Thus the charged vacuum descendants required by elliptic translation remain, and negative coefficients cancel their specialization. The root count was also enumerated directly using the 112 integral and 128 half-integral roots.

## The conformal grading is not the missing charge

An integral form by itself supplies the energy grading, not the independent elliptic charge. The substitution \(Q=aL_0+b\) cannot turn a nonzero character into a positive-index Jacobi form.

Indeed, such a trace is supported on an affine line \(r=ae+b'\) in the energy-charge plane. The elliptic orbit of any nonzero coefficient at \((e,r)\) contains

\[
(e+tr+mt^2,r+2mt)\qquad(t\in\mathbb Z),
\]

where \(m>0\) is the Jacobi index. If all these points lie on the same affine line, then

\[
r+2mt=a(e+tr+mt^2)+b'
\]

for every integer \(t\). The quadratic coefficient forces \(a=0\), after which the linear coefficient forces \(m=0\), a contradiction. Thus a universal Jacobi construction must supply additional states or additional structure beyond relabeling conformal weight.

## What the modular functor remembers

Damiolini–Woike, [arXiv:2507.05845v1](https://arxiv.org/html/2507.05845v1), Theorems 4.2.2, 5.3.1, and 5.5.1, construct the modular functor from strongly rational VOA conformal blocks, obtain a modular fusion category, and compare with its associated Reshetikhin–Turaev type modular functor. These hypotheses apply to the problem. This is a theorem about the complex modular functor; it does not construct an integral graded state space over primes 2 and 3.

For a holomorphic VOA the only simple object is the tensor unit \(V\), and its module category is equivalent to finite-dimensional vector spaces. Vacuum factorization therefore gives one-dimensional conformal-block fibers at every genus. The categorical dimension of \(V\) is 1. The anomaly line can retain the central charge; the earlier geometry note identifies the covacuum line with \(\lambda^{12n}\). None of these assertions identifies its rank with \(\dim V_n\).

There is a precise type mismatch in a proposed categorical trace of the character. The operator \(q^{L_0}\) is not a \(V\)-module endomorphism: for example,

\[
[L_0,L_{-2}]=2L_{-2}\neq0.
\]

Likewise, a single nonzero finite-dimensional graded piece \(V_n\) is not an object of the holomorphic module category with its inherited VOA action. Hence the ordinary trace defining \(Z_V\) cannot simply be replaced by the categorical trace of an endomorphism of the tensor unit. The tensor category and its integral fusion multiplicities do not supply the desired integer-valued trace formula. This does not rule out a refinement retaining the graded realization and its vacuum section.

## Ordinary index loses the section

The known characteristic-class formula has the same limitation. Damiolini–Gibney–Tarasca, [arXiv:1901.06981v3](https://arxiv.org/html/1901.06981v3), Corollary 8.1, gives for the **coinvariant bundle** \(\mathbb V\) on the smooth moduli stack

\[
\operatorname{ch}(\mathbb V)
=\operatorname{rank}(\mathbb V)
\exp\left(\frac c2\lambda+\sum_i a_i\psi_i\right).
\]

For holomorphic vacuum insertions, the rank is 1 and every \(a_i\) is zero. Thus this expression depends on the central charge, not on individual character coefficients.

Even passing to the zero locus of the partition section does not fix the problem for an ordinary \(K\)-theoretic index. If \(F\) is a nonzero regular section of a line bundle \(L\) and defines an effective Cartier divisor \(D\), then

\[
0\longrightarrow L^{-1}\xrightarrow{F}\mathcal O
\longrightarrow\mathcal O_D\longrightarrow0,
\qquad
[\mathcal O_D]=[\mathcal O]-[L^{-1}].
\tag{3}
\]

Consequently any additive index of this class is independent of the choice of section. The same identity holds after an integral model has been supplied. For \(L=\lambda^{12n}\), this route cannot recover the varying number \(\dim V_n\) without extra coefficient-sensitive data. A derived, filtered, or equivariant construction could contain more information, but its existence and its index formula would be new input, not a consequence of (3).

## Integral action does not mean divisible rank

A finite-order curve automorphism may act on a conformal-block lattice, if such a lattice has been constructed. Merely having an integral action cannot force its rank to be a multiple of the group order: the rank-one trivial representation exists over every ring.

For a finite free \(\mathbb Z_{(p)}\)-module \(M\) with an action of a cyclic \(p\)-group \(C_{p^a}\), a sufficient stronger property is that \(M/pM\) be projective over \(\mathbb F_p[C_{p^a}]\). This group algebra is local, so finite projective modules are free, and then \(p^a\mid\operatorname{rank}M\). Applied to an independently constructed object of rank \(n\dim V_n\), projectivity for \(C_3\) at 3 and \(C_4\) at 2 would prove the target. No such object or projectivity statement follows from the rank-one conformal-block construction. In particular, invariance of a section and integrality of a representation are weaker than the required condition.

## Exact local requirement for integral sewing

Let \(R=\mathbb Z_{(p)}\), and suppose a graded vertex algebra form \(V_R\) has finite free graded pieces \(M_k\), contains the vacuum and conformal vector, and is equipped with the normalized invariant bilinear form taking values in \(R\). Assume its pairing becomes nondegenerate over the fraction field, as it does for a form of a VOA in the problem.

**Coevaluation lemma.** The canonical degree-\(k\) sewing tensor lies in \(M_k\otimes_R M_k\) if and only if the invariant pairing on \(M_k\) is unimodular.

**Proof.** In an \(R\)-basis with Gram matrix \(G\), the sewing tensor is

\[
C_k=\sum_{i,j}(G^{-1})_{ij}e_i\otimes e_j.
\]

It is integral exactly when \(G^{-1}\) has entries in \(R\). Since \(G\) already has entries in \(R\), this is equivalent to \(\det G\in R^\times\). ∎

If these hypotheses hold in every degree with perfect pairings, the coefficients of the *formal sewing expression written using integral vertex products and formal puncture coordinates* are integral in its iterated Laurent expansion: every summand is obtained from integral vertex products, integral coevaluations, and the vacuum functional. This assertion concerns that specified formal expression before arbitrary coordinate changes, global Hodge trivialization, or Heisenberg normalization. It does not establish integral descent to the moduli stack, integral changes of sewing coordinate, or a Jacobi refinement.

This lemma separates three frequently conflated notions: a vertex algebra lattice closed under products, a lattice on which the invariant form is integral, and a self-dual lattice. Only the third makes the canonical coevaluation integral without denominators.

Carnahan's [*Four self-dual integral forms of the moonshine module*, arXiv:1710.00737v3](https://arxiv.org/html/1710.00737v3), Theorems 2.3.6 and 2.4.2, proves the existence of self-dual integral forms for Moonshine with Monster symmetry. Its Definition 1.2.5 uses finite projective graded pieces and includes the conformal vector; Lemma 1.4.2 gives the standard self-dual lattice-VOA form. Remark 1.2.7 distinguishes an even stronger integral Virasoro action. These are concrete constructions, not a theorem asserting such a form for every strongly rational holomorphic complex VOA.

## A conditional obstruction from degree two

The self-duality requirement is mathematically restrictive even before global geometry.

**Proposition.** A complex VOA with \(c=24n\), \(n\geq1\), and \(\dim V_2=1\) cannot have a graded vertex operator algebra form over \(\mathbb Z_{(3)}\) which contains its conformal vector and has a perfect normalized invariant pairing in degree two.

**Proof.** Let \(e\) generate its rank-one degree-two lattice, and write \(\omega=\alpha e\) with \(0\neq\alpha\in\mathbb Z_{(3)}\). The conformal identity \(\omega_1\omega=2\omega\) gives

\[
e_1e=\frac2\alpha e.
\]

Closure under vertex products requires \(2/\alpha\in\mathbb Z_{(3)}\). Since 2 is a unit, \(\alpha\) must be a unit. Perfection of the rank-one pairing requires \((e,e)\) to be a unit as well. It follows that \((\omega,\omega)=\alpha^2(e,e)\) is a unit. But the normalized Virasoro pairing gives

\[
(\omega,\omega)=c/2=12n\in3\mathbb Z_{(3)},
\]

a contradiction. ∎

In particular, every hypothetical extremal holomorphic VOA of charge \(24n\) with \(n\geq2\) would fail this integral self-duality condition, since its degree-two space consists only of \(\omega\). This does **not** prove that those VOAs do not exist: integral self-duality at 3 is not among the problem's hypotheses. It does show that simply postulating a universal self-dual integral form would be a strong extra assumption with consequences beyond the current geometric construction.

## Remaining mechanism

The reviewed closure theorem makes an integral Jacobi lift at index \(n\) equivalent to the target arithmetic. The present audit adds two sharp requirements on any intrinsic construction: a universal lift at that index must allow cancellation already for Moonshine, and local integral sewing needs self-dual pairings rather than ordinary integral vertex products. An additional global construction would then have to preserve the primes 2 and 3 and produce the elliptic variable or an equally strong coefficient-sensitive index.

No cited modular-functor, characteristic-class, or integral-form theorem supplies that complete chain for the specified VOA class. The degree-two proposition and the positive-Jacobi obstruction are new verified constraints on proposed mechanisms, not substitutions for the universal divisibility theorem.

The subsequent [signed-refinement audit](signed-refinement.md) excludes a universal auxiliary tensor factor at an index not divisible by 12, even with signed coefficients and an initially meromorphic factor. It also isolates a weaker sufficient condition: an intrinsic signed second moment with even integral constant term and the precise \(E_2\) anomaly. The normalized balanced nonzero-mode product \(R^{2m}\) fails that identity. This narrows the construction required without assuming a full Jacobi lift.

## Review

An independent review on 2026-09-29 checked the Jacobi coefficient orbit, separately enumerated the 240 roots used in (2), verified the coevaluation and degree-two arguments, and checked the cited theorem and lemma numbers in the primary sources. It requested explicit generic nondegeneracy, a narrower coordinate statement for formal sewing, and identification of the Chern-character bundle as coinvariants; all three qualifications are included above. No unresolved mathematical error was reported.
