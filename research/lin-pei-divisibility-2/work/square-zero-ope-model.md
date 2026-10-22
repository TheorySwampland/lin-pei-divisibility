# A square-zero OPE model with a nonzero phase

Status: explicit conformal vertex-algebra construction, including local integral models, showing that actual vertex products and a modular graded trace do not by themselves force the selected divisibility. It fails several required target hypotheses and is not a counterexample to Lin–Pei. Written 2026-10-22.

## Purpose

The [Virasoro annulus witness](net-relative-pairing.md#a-unitary-annulus-witness-with-nontrivial-phase) realizes the character \(j^n+1\) with a positive Virasoro representation, a unique invariant vacuum vector, and bounded annulus operations. That construction did not give vertex products creating the other states from the vacuum. The split extension below supplies such products and algebraic vacuum cyclicity. Its failure of nondegenerate sewing is explicit.

This is a limitation on possible universal proofs using only OPE identities, integral collision operations, and modularity of the trace. It is not a scan of target families. The [specified problem](../input/01-lin-pei-divisibility.md) continues to require strong rationality and holomorphy, which the constructed algebra does not have.

## Construction

Fix \(n\ge1\), set \(c=24n\), and let \(U=L(c,0)\) be the simple Virasoro vacuum vertex algebra. Write \(\mathcal E(q)=\prod_{m\ge1}(1-q^m)\). Define nonnegative integer multiplicities \(a_h\), for \(h\ge1\), by

\[
\begin{aligned}
\sum_{h\ge1}a_hq^h
&=q^n(j^n+1)\mathcal E(q)-(1-q)\\
&=E_4^{3n}\mathcal E(q)^{1-24n}
+q^n\mathcal E(q)-(1-q).
\end{aligned}
\tag{1}
\]

The positivity and the Virasoro character formulas are proved in the preceding annulus record. In brief, the first term on the second line has constant coefficient one and all positive coefficients at least one; the coefficients of \(\mathcal E\) belong to \(\{-1,0,1\}\). At \(c>1\), the irreducible positive-weight modules have character \(q^h/\mathcal E(q)\), and the vacuum module has character \((1-q)/\mathcal E(q)\). Put

\[
M=\bigoplus_{h\ge1}L(c,h)^{\oplus a_h},
\qquad B=U\oplus M.
\tag{2}
\]

Only finitely many summands contribute in each grade. Give \(B\) the vacuum \((\mathbf1,0)\), conformal vector \((\omega,0)\), and products

\[
Y_B((a,u),z)(b,v)
=\left(
Y_U(a,z)b,
Y_M(a,z)v+e^{zT}Y_M(b,-z)u
\right).
\tag{3}
\]

Here \(T=L_{-1}\) on the two summands. This is the zero-cocycle case of the square-zero extension formula in [Huang, *First and second cohomologies of grading-restricted vertex algebras*, §3, equation (3.2) and its converse](https://arxiv.org/html/1008.2351v2#S3). Consequently (3) satisfies the vertex-algebra Jacobi, creation, and translation identities. The conformal vector gives the original Virasoro actions on both summands, so \(B\) is a conformal vertex algebra of central charge \(24n\), with nonnegative integral grades, finite-dimensional homogeneous spaces, and \(B_0=\mathbb C\mathbf1\).

The ideal \(M\) is square-zero:

\[
Y_B(u,z)v=0\quad(u,v\in M),
\qquad
Y_B(u,z)\mathbf1=e^{zT}u.
\tag{4}
\]

In particular, the vacuum is cyclic for the full algebraic state-field action: \(u=u_{-1}\mathbf1\) for every \(u\in B\). This is stronger than cyclicity for the stress-tensor subalgebra, which still generates only \(U\).

Equations (1)–(2) give the exact shifted character

\[
\boxed{\operatorname{Tr}_B q^{L_0-n}=j^n+1.}
\tag{5}
\]

The underlying Virasoro representation is exactly the preceding unitary direct sum. Thus its positive Virasoro form, locally normal Virasoro-net representation, and bounded annulus representation remain available. These assertions concern the Virasoro action; they do not assert positivity or analytic boundedness for the new fields in (3).

## Integral model at the relevant prime

The construction can retain the integral hypotheses used in the collision complex. This does not require an integral self-dual form on \(B\).

Take the auxiliary lattice VOA \(W=V_{E_8^{\oplus3n}}\). Choose orthogonal equal-length nonzero rational vectors \(e,f\) in its Heisenberg space, and put \(a=e+if\). Then \((a,a)=0\). Over a number field \(K\) containing \(i\), the vectors

\[
v_h=(a_{-1})^h\mathbf1\in W_h
\tag{6}
\]

are nonzero Virasoro primary vectors. The preceding annulus construction proves this directly from the Heisenberg commutator. Their Virasoro spans \(M_{h,K}\) are copies of \(L(c,h)\) after extension to \(\mathbb C\).

For a DVR \(R\subset K\) above two or three, use the accepted [genus-zero coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) on the auxiliary lattice VOA. After the permitted finite field extension, it provides a graded mode-closed model \(W_R\) with finite free grades, vacuum grade \(R\mathbf1\), conformal vector, and divided translations. Let \(U_K\subset W_K\) be the Virasoro vacuum subalgebra, and define

\[
U_R=W_R\cap U_K,
\qquad
M_{h,R}=W_R\cap M_{h,K}.
\tag{7}
\]

These intersections are full lattices in every grade: intersecting a finite free lattice with a subspace defined over its fraction field gives a finitely generated torsion-free module of the required rank. Modes of \(U_R\) and all divided translations preserve them. For the modes, this follows from mode closure of \(W_R\) and stability of the \(U_K\)-submodule \(M_{h,K}\); for translation it follows from the same intersection argument.

Set

\[
M_R=\bigoplus_{h\ge1}M_{h,R}^{\oplus a_h},
\qquad B_R=U_R\oplus M_R.
\tag{8}
\]

Formula (3) is integral on (8). Indeed, \(Y_M(a,z)v\) has integral modes, and the coefficients of \(e^{zT}\) are the divided translations, already integral. Each coefficient of the second term is a finite sum by truncation. Thus \(B_R\) has finite free grades, integral modes, the original conformal vector, and divided translations at both relevant primes. The auxiliary lattice provides the modules in (7); it does not embed the square-zero algebra \(B\) into a lattice VOA.

In particular, the exact cyclic OPE and translation-Cartier operations constructed in this unit apply to \(B_R\). Their general identities alone cannot force the required coefficient congruence.

## The detected phase

The finite string eta construction uses only the integral modular character coefficients, so it applies to (5). The inherited character congruence \([q^0]j^n\in24\mathbb Z\) gives

\[
\dim B_n\equiv1\pmod{24},
\qquad
\chi_B(b_n)=\frac{n}{12}\pmod{\mathbb Z}.
\tag{9}
\]

This is nonzero when \(12\nmid n\). The actual OPE identities in (3), vacuum cyclicity, and the integral models in (8) coexist with the nonzero phase.

The collision map exhibits the missing rank information directly. For any \(m\in M\) and \(r\ge2\), its diagonal OPE image is

\[
\mu_r(m^{\otimes r})=0,
\tag{10}
\]

because the first product of two ideal states vanishes. On the other hand, for a homogeneous basis element of a free grade of \(M_R\), the diagonal tensor is a fixed rank-one summand of the cyclic permutation lattice and represents a class of exact order \(r\) in degree-zero Tate cohomology. Its divided Euler moment can therefore survive on the input while its OPE image is zero. A trace extracted only from the output of this generic collision map cannot be a universal recovery of graded rank without further hypotheses.

## Why this is outside the target class

The absent hypotheses are structural and visible.

*    **Simplicity fails.** The nonzero subspace \(M\) is a proper square-zero ideal, and \(B/M\cong U\).
*    **A nondegenerate invariant form fails.** For any invariant bilinear form, \(M\) lies in its radical. To see this, recover the pairing of \(m\in M\) with any state from the vacuum coefficient in the usual adjoint-state identity. Every mode of a conformal transform of \(m\) takes values in \(M\), and \(M_0=0\), so that vacuum coefficient vanishes. Hence \(B\) is not self-contragredient and has no positive invariant VOA form.
*    **\(C_2\)-cofiniteness fails.** The quotient map induces \(B/C_2(B)\twoheadrightarrow U/C_2(U)\). At \(c=24n>1\), the vacuum Virasoro algebra has the unrestricted PBW basis after imposing \(L_{-1}\mathbf1=0\); its \(C_2\)-quotient is \(\mathbb C[\bar\omega]\), which is infinite-dimensional.
*    **Rationality fails.** The regular-module sequence \(0\to M\to B\to U\to0\) does not split as a \(B\)-module sequence. A section must send the quotient vacuum to the unique lift of weight zero, namely \(\mathbf1\). Every \(m\in M\) acts trivially on the quotient but has \(m_{-1}\mathbf1=m\ne0\), a contradiction. All three terms are admissibly graded modules.
*    **Holomorphicity fails.** Every positive integral-weight irreducible \(U\)-module pulls back along \(B\twoheadrightarrow U\) to an irreducible \(B\)-module. These give infinitely many inequivalent modules.

The normalized invariant form obtained by pulling back the form of \(U\) has radical exactly \(M\). Quotienting this radical returns \(U\), whose character is \(q^{-n}(1-q)/\mathcal E(q)\), not (5). Thus this direct nondegeneracy repair discards the states responsible for the desired modular trace.

## Consequence for the continuation

Actual OPE products and algebraic vacuum cyclicity are now included among the data compatible with the wrong phase. A successful universal proof must use further content of the target hypotheses, such as nondegenerate sewing together with holomorphy or rational finiteness. The [collision-boundary residue target](collision-finite-trace.md) has the necessary order-four arithmetic, but its comparison with rank must account for precisely this distinction. Likewise a stress-tensor BRST resolution applies to the present algebra and cannot force the Pfaffian closing phase to vanish by nilpotence alone.

No counterexample satisfying the complete specified VOA hypotheses is supplied. The result isolates which missing structure must enter a proposed finite trace or Pfaffian comparison.
