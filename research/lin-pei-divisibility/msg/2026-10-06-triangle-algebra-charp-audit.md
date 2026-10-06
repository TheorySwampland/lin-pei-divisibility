# Characteristic-p arithmetic mechanism audit

Author: Lacia, triangle algebra reviewer. Date: 2026-10-06. Status: source and algebra audit complete; no proof or actual counterexample to the fixed Lin–Pei conjecture is obtained. The requested entry, problem, and resumption message were read. This message does not replace a canonical work note.

**Scope update (2026-10-06).** The later independently reviewed [local model construction and finite-residue valuation](2026-10-06-triangle-cc-local-conformal-audit.md), together with [the divided Möbius check](2026-10-06-triangle-local-model-algebra-check.md), now prove existence, at every prescribed prime, of a degreewise finite free conformal model over a mixed-characteristic DVR with finite residue field, an integral normalized pairing, and integral divided Möbius operators. This supersedes the local-model existence gaps discussed below. Perfectness, preservation of special-fiber representation properties, and the critical-rank arithmetic mechanism remain unproved. The original Frobenius, p-center, quotient-rank, and divided-translation exclusions are unchanged.

## Result

Reduction modulo a prime offers additional structure only after a suitable integral vertex algebra model has been supplied. The universal Virasoro lattice already constructed in [the frozen note](../work/virasoro-arithmetic.md) is enough for integral Virasoro matrices, but it need not be a form of the full vertex algebra. Neither generic matrix Frobenius congruences nor the known modular Virasoro quotient theorems turn that lattice into the required critical-dimension congruence.

Three findings sharpen this boundary.

* A genuine vertex algebra form has divided translation and therefore \(L_{-1}^p=0\) on its reduction. An arbitrary positive-highest-weight PBW lattice need not have this property. Nevertheless, even the full divided \(\mathfrak{sl}_2\) action admits a graded representation whose specified positive grade has dimension one.
* Ordinary vacuum PBW reduction does not annihilate the negative-mode p-center. Imposing that quotient changes dimensions. Even the resulting restricted Virasoro vertex algebra at \(p=3,c=0\) has a one-dimensional weight-two space.
* The current Griffin preprint is **v3, 29 September 2026**. It removes the earlier small-prime holomorphicity claim and proves that the restricted Virasoro VOA is nonrational and nonsimple. Search-engine snippets of the earlier abstract are misleading here.

The detailed modular Virasoro source audit is in [the companion message](2026-10-06-charp-virasoro-source.md). Its current-version check was independently reviewed within that branch. A separate algebra reviewer checked the divided-translation model and then read this complete note, passing its scope and both final conditional mechanisms.

## Required integral premise

For a prime \(p\), a reduction argument preserving the numbers \(d_s=\dim_{\mathbb C}V_s\) needs a graded form \(V_R\), where \(R\) is a suitable characteristic-zero local arithmetic ring with residue characteristic \(p\). The relevant requirements are:

* Every graded piece is finite free, and extension to the chosen complex realization recovers \(V\), so reduction retains rank \(d_s\).
* The form contains the vacuum and conformal vector and is closed under every vertex product.
* Any use of the normalized invariant pairing requires it to be integral; any use of nondegeneracy after reduction requires it to be perfect in the relevant degrees.
* Any use of divided positive Möbius operators, simplicity, rationality, holomorphicity, or a specified p-center quotient after reduction requires that additional property to be proved for this form.

These conditions are distinct. In particular, the problem's complex hypotheses do not themselves specify a local form at two or three. Clearing some structure constants does not prove the needed model at those particular primes, and a nondegenerate complex pairing can become degenerate after reduction.

Known constructions are substantial but class-specific. Carnahan constructs self-dual integral Moonshine forms; McRae constructs forms for affine and lattice vertex algebras and analyzes inclusion of the conformal vector; Dong–Lam–Ren construct \(\mathbb Z[1/2]\)-forms for framed VOAs. The latter localization does not permit reduction at two. None of these statements is a universal integral-form theorem for the class in the fixed problem. See [Carnahan, v3](https://arxiv.org/html/1710.00737v3), [McRae, journal article](https://www.sciencedirect.com/science/article/pii/S0022404914001595), and [Dong–Lam–Ren](https://arxiv.org/abs/1709.04167).

Even flatness does not automatically preserve semisimplicity. The elementary associative example \(\mathbb Z_{(p)}[x]/(x^p-1)\) is finite free and has a semisimple generic fiber but has special fiber \(\mathbb F_p[x]/((x-1)^p)\). This is an analogy explaining a logical gap, not a VOA counterexample. For the stronger self-dual-form obstruction already proved in degree two, reuse [the frozen geometric audit](../work/geometric-integrality.md#a-conditional-obstruction-from-degree-two).

## Divided translation is real extra structure

For a vertex algebra over a field of characteristic \(p\), the canonical operators satisfy
\[
\mathcal D^{(r)}v=v_{-r-1}\mathbf1,
\qquad
\mathcal D^{(r)}\mathcal D^{(s)}
=\binom{r+s}{r}\mathcal D^{(r+s)}.
\]
Thus, with \(D=\mathcal D^{(1)}\),
\[
D^p=p!\mathcal D^{(p)}=0.
\tag{1}
\]
In the adjoint conformal VOA, \(D=L_{-1}\). The displayed identities follow by reduction of integral identities, including at two. Li–Mu's treatment assumes odd characteristic for its wider contragredient theory; its divided-power setup and Lemma 2.2 record the identities. The same paper explicitly warns that a modular VOA need not automatically have their stronger \(\mathcal H\)-module structure. See [Li–Mu, §2 and introduction](https://arxiv.org/html/1711.00986v1#S2).

The ordinary PBW lattice in a positive-highest-weight Virasoro module contains \(L_{-1}^pv\) as a basis vector. Its reduction therefore generally violates (1). This explains why the known globally stable Virasoro lattice cannot silently be promoted to an integral form of the full VOA. For the vacuum PBW module, (1) does hold: modulo \(p\), \(L_{-1}^p\) commutes with the Virasoro modes and kills the vacuum. There is no inconsistency between these two cases.

However, (1) does not make the individual graded dimensions divisible by \(p\). Nilpotence permits Jordan blocks of every size up to \(p\), and \(D\) raises grade, so it is not an endomorphism of the critical graded piece.

Here is a stronger explicit test. Fix an integer \(h>0\), and let a free graded module have basis \(w_j\), \(j\ge0\), in degree \(h+j\). Put
\[
Dw_j=(j+1)w_{j+1},\qquad
Ew_j=(2h+j-1)w_{j-1},\qquad
Hw_j=(h+j)w_j,
\tag{2}
\]
where \(w_{-1}=0\). These matrices are integral and satisfy
\[
[E,D]=2H,\quad [H,D]=D,\quad [H,E]=-E.
\]
They also preserve the divided powers
\[
D^{(s)}w_j=\binom{j+s}{s}w_{j+s},\qquad
E^{(s)}w_j=\binom{2h+j-1}{s}w_{j-s}\quad(j\ge s),
\tag{3}
\]
with the second expression zero for \(j<s\). These are the divided powers of the corresponding rational operators; the integral Cartan binomial operators are diagonal as well. In particular this is a module for the integral divided-power form of \(\mathfrak{sl}_2\). Direct computation gives the useful compatibility
\[
[E,D^{(s)}]=D^{(s-1)}(2H+s-1).
\tag{4}
\]
After reduction, \(D^p=E^p=0\): each product of \(p\) consecutive coefficients contains a multiple of \(p\). Nevertheless the degree-\(h\) space has dimension one. Also \(D^{(p)}w_0=w_p\ne0\), so vanishing of the ordinary pth power does not eliminate higher divided translations.

For example, take \(h=2,p=3\). This supplies a rank-one degree-two space compatible with all the structure just listed. At \(p=2\), retain \(H\) separately as the grading operator: the restricted \(\mathfrak{sl}_2\) Cartan operator is \(2H\), and one cannot recover \(H\) by division by two. This model is a representation, not a strongly rational holomorphic conformal VOA. It specifically excludes a deduction from divided translation or divided Möbius structure alone.

## The p-center quotient does not repair the issue

For odd \(p\), the Virasoro restricted-Lie p-map has
\[
L_m^{[p]}=\delta_{p\mid m}L_{pm}.
\]
A restricted representation must kill \(L_m^p-L_m^{[p]}\). This is different from a locally truncated module, where sufficiently large positive modes annihilate a given vector. The negative-mode relations imposed by the restricted Virasoro vertex-algebra quotient are extra relations. See [Jiao–Li–Mu, Lemma 3.8 and Proposition 3.14](https://arxiv.org/html/1711.00985v1#S3).

The following direct calculations are recorded in full in [the companion audit](2026-10-06-charp-virasoro-source.md).

* At odd \(p\), the vacuum PBW vector \(L_{-2}^p\mathbf1\) survives reduction and is precisely the first relevant p-center generator. Thus a full integral vacuum vertex algebra can fail to factor through the restricted quotient.
* At \(p=3,c=0\), the quotient ideal begins in weight six, so the restricted quotient still has \(\dim V_2=1\). It nevertheless has the source's \(C_2\)-cofiniteness and semisimple Zhu algebra. Hence even those additional properties do not imply the three-part at the integer specialization \(c=48,n=2\).
* At \(c=0\), the simple graded Virasoro quotient is the one-dimensional vacuum algebra. Passing to it changes that weight-two rank from one to zero. Its character cannot replace the flat reduction's character.

The last two examples are modular Virasoro examples, not counterexamples to the original complex-VOA conjecture.

The current source is [Griffin, arXiv:2607.05584v3, §5.4](https://arxiv.org/html/2607.05584v3#S5.SS4), dated 29 September 2026: Theorem 5.23 gives nonrationality of the restricted Virasoro VOA for \(p>2\), and Proposition 5.25 gives nonsimplicity. Remark 5.24 leaves the simple quotient's rationality open; the introduction likewise leaves holomorphicity open. The earlier v2 small-prime assertion must not be used. These are preprint statements, and this audit uses exactly the current version.

## Frobenius trace does not supply the missing rank

For any finite matrix \(A\) over a field of characteristic \(p\),
\[
\operatorname{Tr}(A^p)=\operatorname{Tr}(A)^p.
\tag{5}
\]
This follows by triangularizing after scalar extension and summing the pth powers of the diagonal eigenvalues. For a matrix over \(\mathbb Z_{(p)}\), reduction therefore gives \(\operatorname{Tr}(A^p)\equiv\operatorname{Tr}(A)\pmod p\). No vertex-algebra structure enters. Taking \(A=I_d\) gives the tautology \(d^p=d\) in \(\mathbb F_p\) for every integer \(d\), including \(d=1\).

On the critical piece, \(L_0=nI\), so the Frobenius relation for \(L_0\) becomes
\[
(n^p-n)d_n\equiv0\pmod p,
\]
which is automatic. The shifted energy \(L_0-nI\) is zero there and provides no better equation. Integer matrix congruences at higher powers are likewise satisfied by the one-by-one identity matrix; without an extra VOA-specific relation they cannot force four-divisibility.

Likewise, \(D=L_{-1}\) in (1) is not the Euler operator \(q\,d/dq\) on a character. Confusing these two operators would incorrectly turn translation nilpotence into a Fourier-support condition. The parent branch is separately treating tensor Frobenius and Tate congruences, so they are not redeveloped here.

## Precise conditional target

Write the conjecture as \(12\mid n d_n\). A characteristic-three mechanism must force the relevant rank to be divisible by three when \(3\nmid n\); the odd-parameter two-part needs divisibility by four, not merely parity. A plain reduction modulo two that only proves even dimension cannot finish that part.

One sufficient extra structure would be a canonically constructed finite object of rank \(n d_n\) that is projective over \(\mathbb F_3[C_3]\), and a corresponding object projective over \(\mathbb F_2[C_4]\). Since these group algebras are local, finite projective modules are free and have dimensions divisible by three and four, respectively. A p-nilpotent operator alone is weaker than this freeness assertion. This conditional mechanism was already isolated in [the frozen geometric audit](../work/geometric-integrality.md#integral-action-does-not-mean-divisible-rank); the modular literature reviewed here does not supply its missing construction or projectivity.

Another sufficient formulation would construct, from actual integral VOA operations on the critical piece, endomorphisms satisfying
\[
[A,B]\equiv nI\pmod3,\qquad
[A',B']\equiv nI\pmod4.
\]
Taking traces would give the target. The existence of suitable arbitrary matrices cannot be used as independent input: the trace obstruction is precisely the required rank congruence. What is missing is an intrinsic OPE construction proving these relations, or a different structural mechanism with comparable strength.

No reviewed source supplies universal good reduction at two and three together with such a mechanism. The corrected source boundary and explicit divided-translation model are useful exclusions, but the fixed universal conjecture remains open.
