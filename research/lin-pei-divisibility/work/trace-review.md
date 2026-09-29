# Trace identity review

This independent review checks the current-algebra route against the precise VOA class in [the problem](../input/problem.md). The proposed coefficient formula is correct. Self-contragredience strengthens its immediate consequence from \(12\mid k\dim V_n\) to \(24\mid k\dim V_n\). This remains a conditional route to the full conjecture: the existence and levels of simple current factors matter.

## Source

* Dong–Mason, [Rational Vertex Operator Algebras and the Effective Central Charge](https://arxiv.org/html/math/0201318), equation (3.7), gives the Zhu two-point recursion used below. Section 2, especially equations (2.4)–(2.6), supplies the symmetric invariant form and its restriction to each ordinary weight space. Proposition 3.1 gives insertion-independent modular transformation matrices.
* Dong–Mason, [Integrability of \(C_2\)-Cofinite Vertex Operator Algebras](https://arxiv.org/html/math/0601569), Theorem 3.1, gives a positive integral affine level for every simple Lie subalgebra of \(V_1\). Its hypotheses are simplicity, \(C_2\)-cofiniteness, and strong CFT type. Self-contragredience and CFT type in this problem imply strong CFT type. Corollary 4.3 identifies the reductive decomposition under the additional rationality hypothesis.

The arguments and arithmetic below are supplied explicitly rather than inferred from the cited papers' conclusions about central charge 24.

## Coefficient identity

Let \(d_m=\dim V_m\), \(Z(\tau)=\sum_{m\geq0}d_mq^{m-n}\), and define the current form \(B(u,v)\mathbf1=u_1v\) for \(u,v\in V_1\). Set

\[
S_n=\sum_{r=1}^n\sigma_1(r)d_{n-r}\in\mathbb Z.
\]

Then

\[
\boxed{\operatorname{Tr}_{V_n}(u_0v_0)
=B(u,v)\left(\frac{d_n}{12}-2S_n\right).}
\tag{1}
\]

Here is a derivation that fixes the sign and normalization. Write

\[
E_2^{\rm Zhu}=-\frac1{12}+2\sum_{r\geq1}\sigma_1(r)q^r
=-\frac1{12}E_2^{\rm std}.
\]

Zhu recursion specializes to

\[
\operatorname{Tr}_{V}(u_0v_0q^{L_0-n})
=Z(u[-1]v,\tau)-B(u,v)E_2^{\rm Zhu}(\tau)Z(\tau).
\tag{2}
\]

Indeed \(u[1]v=B(u,v)\mathbf1\), and \(u[2r-1]v=0\) for \(r\geq2\), by the ordinary weights of the corresponding modes. Self-contragredience gives \(L(1)V_1=0\), so \(u,v\) have square-bracket weight 1, and \(u[-1]v\) has square-bracket weight 2.

Holomorphicity leaves a one-dimensional Zhu modular representation. The normalized character has integral powers of \(q\), so its \(T\)-multiplier is 1. In dimension one, the relation \(S^2=(ST)^3\) then forces the \(S\)-multiplier to be 1. The same representation governs all insertions. Consequently \(F=Z(u[-1]v,\tau)\) is a scalar weakly holomorphic modular form of weight 2 for the full modular group.

Every such \(F\) has zero constant coefficient. To see this, \(F(\tau)d\tau\) descends to a meromorphic differential on \(X(1)\), holomorphic away from its unique cusp. Its residue at that cusp is \([q^0]F/(2\pi i)\), and the residue theorem makes this zero. The elliptic points do not supply poles: invariance of the differential and holomorphicity upstairs force the vanishing needed to descend there.

Taking constant coefficients in (2) now proves (1). In particular it is the corrected expression \(\operatorname{Tr}(u_0v_0q^{L_0-n})-B(u,v)E_2^{\rm std}Z/12\) that is modular of weight 2; the uncorrected trace is generally quasimodular.

## Orthogonal representation argument

Let \(\mathfrak g\subseteq V_1\) be a simple Lie subalgebra, with affine level \(k\in\mathbb Z_{>0}\). Normalize its invariant form \((\ ,\ )\) so long roots have squared length 2; then \(B=k(\ ,\ )\). A long-root coroot \(h\) belongs to a standard \(\mathfrak{sl}_2\) subalgebra and satisfies \(B(h,h)=2k\).

The zero modes of this \(\mathfrak{sl}_2\) preserve each finite-dimensional \(V_m\). The nondegenerate symmetric invariant VOA form restricts nondegenerately to \(V_m\), and current zero modes are skew adjoint:

\[
\langle x_0a,b\rangle=-\langle a,x_0b\rangle.
\]

Thus \(V_m\) is an orthogonal finite-dimensional \(\mathfrak{sl}_2\)-module. Decompose it into irreducibles \(W_\ell\) of highest weight \(\ell\in\mathbb Z_{\geq0}\). The \(h\)-weights of \(W_\ell\) are \(\ell,\ell-2,\ldots,-\ell\), so

\[
\operatorname{Tr}_{W_\ell}h^2
=\frac{\ell(\ell+1)(\ell+2)}3
=2\binom{\ell+2}{3}.
\]

If \(\ell\) is even, every weight is even and this trace is divisible by 4. If \(\ell\) is odd, \(W_\ell\) has an alternating invariant form; its multiplicity space in an orthogonal representation must also have a nondegenerate alternating form, hence has even dimension. The trace on \(W_\ell\) is even, so its total contribution is again divisible by 4. Therefore

\[
\operatorname{Tr}_{V_m}h_0^2\in4\mathbb Z
\quad\text{for every }m.
\tag{3}
\]

Without using the symmetric form, Weyl symmetry alone only proves membership in \(2\mathbb Z\), which would give the original weaker divisibility by 12.

Substitution of \(u=v=h\) in (1) gives

\[
\operatorname{Tr}_{V_n}h_0^2
=\frac{k d_n}{6}-4kS_n.
\]

Both the left side and the second term on the right are in \(4\mathbb Z\). Hence

\[
\boxed{24\mid k d_n.}
\tag{4}
\]

No assumption that \(V_1\) generates \(V\), no equality between affine and VOA conformal vectors, and no equality between Lie rank and central charge was used. Integrality of the \(h_0\)-weights on each \(V_m\) also follows from ordinary finite-dimensional \(\mathfrak{sl}_2\) representation theory; it need not be inferred by matching two potentially different energy gradings.

## Consequence and limitation

If \(V_1\) has simple factors of levels \(k_1,\ldots,k_s\), with \(s\geq1\), put \(g=\gcd(24,k_1,\ldots,k_s)\). Equation (4) and Bézout's identity imply

\[
\frac{24}{g}\mid d_n.
\]

This proves the requested \(24/\gcd(24,2n)\mid d_n\) whenever \(g\mid2n\). In particular a level 1 or level 2 factor is sufficient for every \(n\). More generally any collection of levels whose common gcd with 24 is 1 or 2 is sufficient for every \(n\).

The argument supplies no conclusion if \(V_1=0\), and does not supply an integral level automatically for an arbitrary abelian current. Nor does it prove \(g\mid2n\). Indeed this numerical condition is not necessary: a genuine central-charge-24 VOA with \(V_1=A_{1,4}^{12}\) has \(d_1=36\), satisfies the conjecture, and has \(g=4\nmid2\). Such VOAs are covered by the construction and uniqueness discussion in Kawasetsu–Lam–Lin, [arXiv:1611.07655](https://arxiv.org/abs/1611.07655). The same example disproves any attempted upgrade from (4) to \(24\mid d_n\) without retaining the level.

## Integral current extension

The mixed-current extension proposed during review is also valid. Suppose \(h,h'\in V_1\) have commuting semisimple zero modes, every simultaneous eigenvalue on \(V\) lies in \(\mathbb Z^2\), and \(t=B(h,h')\in\mathbb Z\). On each \(V_m\), skew adjointness makes the simultaneous eigenspaces with weights \((a,b)\) and \((-a,-b)\) perfectly paired by the symmetric form. When \((a,b)\neq(0,0)\), their combined contribution to \(\operatorname{Tr}(h_0h'_0)\) is \(2ab\) times their common dimension; the \((0,0)\) eigenspace contributes zero. Hence

\[
\operatorname{Tr}_{V_n}(h_0h'_0)\in2\mathbb Z.
\]

Equation (1) gives

\[
\frac{t d_n}{12}
=\operatorname{Tr}_{V_n}(h_0h'_0)+2tS_n\in2\mathbb Z,
\qquad
\boxed{24\mid t d_n.}
\tag{5}
\]

For a positive-definite even unimodular lattice \(L\) of rank \(24n\), take currents \(h,h'\in L\subset L\otimes_{\mathbb Z}\mathbb C\subset(V_L)_1\). All their charges are integral, since the momentum of every state lies in \(L\), and \(B(h,h')=(h,h')_L\). Choose a primitive \(h\in L\); unimodularity supplies \(h'\in L\) with \((h,h')_L=1\). Thus

\[
\boxed{24\mid\dim(V_L)_n.}
\]

This establishes the conjecture, with stronger divisibility, for every lattice VOA in the stated class. Roots and semisimple current factors are unnecessary for this extension. Its general use still requires the explicitly stated charge and pairing hypotheses; they cannot be assumed for arbitrary abelian currents.

## Example check

Use \(V_{E_8}\), whose graded dimensions begin \(1,248,4124\). For a long coroot, its traces on the first two nontrivial grades are 120 and 3120. These can be checked independently from the lattice insertion \((D E_4)/(2\eta^8)\), where \(D=q\,d/dq\).

| VOA | \(n\) | \(d_1\) | \(d_n\) | \(S_n\) | Trace from (1) | Independent tensor trace |
|---|---:|---:|---:|---:|---:|---:|
| \(V_{E_8}^{\otimes3}\) | 1 | 744 | 744 | 1 | 120 | 120 |
| \(V_{E_8}^{\otimes6}\) | 2 | 1488 | 947304 | 1491 | 151920 | \(3120+5\cdot248\cdot120=151920\) |

The factor \(2\sigma_1(r)\) and the minus sign in (1) both survive these independent central-charge-24 and central-charge-48 checks. Arithmetic was evaluated with `uv run python`; the closed trace formula and the orthogonal parity claim were also checked for highest weights 0 through 30. The proof of (3), rather than this finite check, establishes the statement for all highest weights.

## Tensoring obstruction

Tensoring an arbitrary \(V\) with \(V_{E_8}^{\otimes3r}\), \(r\geq1\), inserts a level 1 factor and yields

\[
24\mid[q^0]Z_V j^r.
\]

These conditions do not force the desired constant coefficient of \(Z_V\). Every normalized holomorphic character at central charge \(24n\) is an integral polynomial \(P(j)\), by successive cancellation of its integral principal part. Moreover

\[
[q^0]j^a\equiv0\pmod{24}\qquad(a\geq1).
\]

For a direct proof, \(E_4\equiv1\pmod{24}\), so \([q^0]j^a\equiv[q^a]\prod_{r\geq1}(1-q^r)^{-24a}\pmod{24}\). Write the latter product as \(\sum b_mq^m\). Its logarithmic derivative gives \(a b_a=24a\sum_{r=1}^a\sigma_1(r)b_{a-r}\), whence \(24\mid b_a\). Therefore every integral polynomial \(P(j)\), including formal characters that fail the target congruence, automatically satisfies all these tensor-derived conditions.
