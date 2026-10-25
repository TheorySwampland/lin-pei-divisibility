# Native completion and its retained torsion

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. This note supplies a finite reduction for the actual higher-Zhu presentation, conditional only on finiteness of its special fiber. Completion removes a canonical divisible torsion ideal and preserves the entire actual critical discriminant quotient. It does not preserve all derived reductions: the removed ideal has explicit finite-coefficient Tor. The companion [projective-rank theorem](native-projective-rank.md) then shows exactly what finite projective resolutions over the completed presentation can and cannot add to the physical trace. Neither result assumes a flat vacuum-only Zhu algebra or proves Lin–Pei.

## The actual presentation and the finiteness premise

Fix a target VOA, a prime-local coordinate model \(M\), and a cutoff \(N\). Pass by flat extension to a complete DVR \(R\), with uniformizer \(\pi\) and fraction field \(K\). Every state grade remains finite free. Let

\[
A_N=M/O_N^{\mathrm{pres}},\qquad
\tau_N=\operatorname{tors}_R A_N.
\tag{1}
\]

The accepted [physical-order theorem](higher-zhu-relative-trace.md#a-finite-order-without-saturation), strengthened by the [integral energy projector](selected-scalar-channel.md#the-physical-tower-splits-completely), gives

\[
0\longrightarrow\tau_N\longrightarrow A_N
\xrightarrow{\rho_N}B_N\longrightarrow0,
\qquad
B_N=\prod_{j=0}^{N}C_j,
\tag{2}
\]

where \(C_j\) is the actual state-zero-mode order on \(M_j\), and \(B_N\) is finite free over \(R\). The kernel identification in (2) is where characteristic-zero rationality and holomorphy enter. The order is not saturated to a full matrix order.

The additional premise for the finite reduction is simply

\[
\dim_{R/\pi R}(A_N/\pi A_N)<\infty.
\tag{3}
\]

It need only be imposed at the cutoffs used in a proposed comparison. It does not require \(A_N\) itself to be finite, torsion free, or semisimple over \(R\).

There is a useful sufficient source condition at residue characteristic three, within the accepted native-algebra scope. The explicit presentation commutes with reduction, so (3) is finiteness of the corresponding special-fiber higher Zhu algebra. [Griffin, arXiv:2607.05584v3, §4.6](https://arxiv.org/html/2607.05584v3#S4.SS6) proves that a \(C_2\)-cofinite vertex algebra over a field is quasi-finite, giving finite higher Zhu components. Thus \(C_2\)-cofiniteness of \(M/\pi M\) supplies (3). The paper separately notes that finite fibers do not by themselves give module finiteness over a general base; the complete-DVR argument below supplies the needed additional step in this setting.

The standing coordinate model has \(C_2\)-cofinite generic fiber, but its special fiber is not known to be \(C_2\)-cofinite. This distinction is retained. At residue two, the enlarged presentation is used as an \(R\)-module; every module statement below still holds under (3), while assertions about its native associative algebra retain the source qualification in the earlier higher-Zhu note.

## A finite-completion lemma

**Lemma.** Let \(A\) be an \(R\)-module with an exact sequence

\[
0\longrightarrow\tau\longrightarrow A\longrightarrow B\longrightarrow0,
\tag{4}
\]

where \(\tau\) is its torsion submodule and \(B\) is finite free. Suppose \(A/\pi A\) is finite-dimensional. Then there is a canonical submodule

\[
\mathscr D=\bigcap_{b\ge0}\pi^bA
=\bigcap_{b\ge0}\pi^b\tau
\tag{5}
\]

which is the maximal divisible submodule of \(\tau\). The quotient \(A/\mathscr D\) is finite over \(R\), and

\[
\boxed{
\widehat A:=\varprojlim_b A/\pi^bA
\cong A/\mathscr D,
\qquad
\operatorname{tors}_R\widehat A=\tau/\mathscr D,
\qquad
\widehat A/\operatorname{tors}_R\widehat A\cong B.
}
\tag{6}
\]

**Proof.** Since \(B\) is free, (4) splits as a sequence of \(R\)-modules. Hence \(\tau/\pi\tau\) is finite-dimensional. Choose finitely many elements of \(\tau\) spanning that quotient, and let \(F\) be their \(R\)-span. There is an integer \(a\ge0\) with

\[
\tau=F+\pi\tau,
\qquad \pi^aF=0.
\tag{7}
\]

Multiplying by \(\pi^a\) gives

\[
\pi^a\tau=\pi^{a+1}\tau.
\tag{8}
\]

Thus \(D:=\pi^a\tau\) satisfies \(D=\pi D\). Iterating (7) gives \(\tau=F+\pi^a\tau\), so \(\tau/D\) is a finite module killed by \(\pi^a\). Equation (8) gives \(\pi^b\tau=D\) for every \(b\ge a\), proving the second intersection in (5). Any divisible submodule of \(\tau\) is contained in \(\pi^a\tau=D\), so \(D\) is maximal and independent of the choices.

The image in \(B\) of an element of \(\bigcap_b\pi^bA\) is zero because \(B\) is separated. If an element of \(\tau\) equals \(\pi^ba\) for \(a\in A\), torsion freeness of \(B\) forces \(a\in\tau\). This proves the first equality in (5).

The quotient \(A/D\) is an extension of the finite module \(\tau/D\) by \(B\), hence finite. Since \(D\subseteq\pi^bA\) for every \(b\), its ordinary reductions are exactly those of \(A\). A finite module over the complete DVR is complete, yielding (6). Its torsion is precisely \(\tau/D\), because its remaining quotient \(B\) is torsion free. \(\square\)

If \(A\) is an associative \(R\)-algebra, (5) is a two-sided ideal, and (6) is an algebra isomorphism. Consequently this is an actual quotient construction, not an arbitrary finite algebra with the same generic fiber.

Applied to (2), it constructs a module-finite completed presentation \(\widehat A_N\) under (3), with the same physical order \(B_N\) and generic matrix blocks. Native associativity, where available, passes to the quotient. In particular the companion [finite projective calculation](native-projective-rank.md) applies to \(\widehat A_N\) without a separate assumption that the original presentation was module-finite.

## The critical torsion quotient survives exactly

Every bounded torsion module \(Q\), say \(\pi^bQ=0\), satisfies

\[
\operatorname{Hom}_R(\mathscr D,Q)=0.
\tag{9}
\]

Indeed, \(\mathscr D=\pi^b\mathscr D\), while \(\pi^b\) acts by zero on \(Q\). Thus every map from \(A\) to such a module factors uniquely through \(\widehat A\). This includes the actual action on a fixed finite discriminant grade, since its endomorphism module is bounded torsion.

More specifically, let \(f:\tau_N\to\tau_{N-1}\) be the actual transition and assume (3) at both cutoffs. Write \(\mathscr D_N,\mathscr D_{N-1}\) for (5). The [critical quotient theorem](critical-quotient-relation.md#the-full-state-quotient-is-exactly-missing-torsion) gives the finite module

\[
Q_N=\operatorname{coker}f
\cong C_N/T_N,
\qquad
T_N=M_N\otimes_R B(M_N,-).
\tag{10}
\]

The transition maps \(\mathscr D_N\) into \(\mathscr D_{N-1}\). Equation (9), applied to the cokernel map \(\tau_{N-1}\to Q_N\), shows that \(\mathscr D_{N-1}\subseteq\operatorname{im}f\). Therefore

\[
\boxed{
\operatorname{coker}\left(
\operatorname{tors}_R\widehat A_N
\longrightarrow
\operatorname{tors}_R\widehat A_{N-1}
\right)
\cong C_N/T_N.
}
\tag{11}
\]

The isomorphism is the original actual-field correspondence: no scalar multiple is introduced. It preserves the selected scalar class, its faithful action on \(M_N^\#/M_N\), and its normalized trace into \(K/R\). For the latter, the domain in (10) has bounded exponent, so the image of any \(R\)-linear trace functional also lies in a bounded subgroup of \(K/R\), despite the divisibility of the ambient target.

Thus passing to the finite completed presentation does not discard the very critical quotient that the earlier physical construction retained. It also does not force any value in that quotient to vanish.

## Derived reduction detects what completion removed

The preceding conclusion concerns bounded quotients and actual finite-grade actions. Derived base change has an additional term. For each \(b\ge1\),

\[
\mathscr D\otimes_R R/\pi^bR=0,
\qquad
\operatorname{Tor}_1^R(\mathscr D,R/\pi^bR)
=\mathscr D[\pi^b].
\tag{12}
\]

These follow by tensoring the free resolution \(R\xrightarrow{\pi^b}R\). Since \(R\) is a DVR, no higher \(R\)-Tor occurs. The exact sequence \(0\to\mathscr D\to\tau\to\tau/\mathscr D\to0\) consequently gives

\[
\boxed{
0\longrightarrow\mathscr D[\pi^b]
\longrightarrow\operatorname{Tor}_1^R(A,R/\pi^bR)
\longrightarrow\operatorname{Tor}_1^R(\widehat A,R/\pi^bR)
\longrightarrow0.
}
\tag{13}
\]

In particular, ordinary reductions agree at every coefficient order while their derived reductions can differ. A comparison of native collision, source-resolution, or linking complexes must account for (13); the finite-module replacement is not automatically a derived equivalence.

There is a sharp algebraic example showing why ordinary fiber data cannot exclude this term. Take the square-zero algebra

\[
A=R\ltimes(K/R),\qquad
(r,x)(s,y)=(rs,ry+sx).
\tag{14}
\]

Then \(A_K=K\), every ordinary quotient \(A/\pi^bA\) is \(R/\pi^bR\), and \(\widehat A=R\). Nevertheless \(\mathscr D=K/R\), and

\[
\operatorname{Tor}_1^R(A,R/\pi^bR)
\cong R/\pi^bR,
\qquad
\operatorname{Tor}_1^R(\widehat A,R/\pi^bR)=0.
\tag{15}
\]

This is a counterexample to an algebraic inference from finite fibers, not a proposed VOA realization. It proves that generic holomorphy and ordinary finite reduction data alone do not justify discarding the derived term.

## What the finite projective route now requires

Under the explicit special-fiber premise, (6) supplies a finite completed native algebra and (11) retains the exact actual critical discriminant quotient. The companion [projective-rank theorem](native-projective-rank.md) shows that the generic images of projective \(K_0\) for this finite algebra and its physical quotient agree. In particular, presentation torsion does not create a new generic relation between the vacuum and critical matrix blocks. The projective cover of the vacuum reduces a vacuum–critical derived comparison to a bounded torsion defect, whose ordinary physical perfect trace is zero.

There are therefore two distinct remaining inputs. First, finiteness of the special-fiber higher Zhu algebra, or a sufficient integral \(C_2\) statement, is not supplied by the target's characteristic-zero \(C_2\)-cofiniteness. Second, even after that input, a selected secondary trace must retain the torsion-cover and divisible-torsion terms and furnish an additional arithmetic relation. The completed finite algebra, an ordinary projective resolution, or its generic Euler rank does not provide that relation. This narrows the required use of holomorphic finiteness without weakening the universal Lin–Pei target.
