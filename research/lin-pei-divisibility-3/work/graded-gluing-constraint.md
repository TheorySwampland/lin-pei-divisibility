# A graded OPE constraint on gluing symmetry

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the tenth batch. A genuine conformal factorization of the commutant supplies a sufficient negative-spinor character symmetry. The canonical interface between the two actual orbifold endpoints, however, sees only their common fixed-point module. The charged local zero-mode construction has a separate explicit Möbius obstruction. These statements identify which actual OPE information a successful reflection lift must add; no universal lift or divisibility theorem is claimed.

The work keeps the original charge lattice, commutant modules, intertwiner normalization, and quantum elliptic phase. It does not repeat the divided Virasoro or scalar permutation tests. New derivations below await independent review.

## Fixed actual source

Use the actual maximal-lattice decomposition

\[
V=\bigoplus_{x\in A}V_{L+x}\otimes C_x,
\qquad A=L^*/L,
\]

where \(C\) is the positive strongly rational Heisenberg commutant, \(C_1=0\), and its pointed module category is ribbon reversed from the lattice category. In the residual anisotropic branch, the [actual reflection construction](anisotropic-current-embedding.md#actual-anisotropic-reflection) gives eligible endpoints \(V_\sigma\) with

\[
D_\sigma\equiv\chi_3(\sigma)D\pmod3,
\qquad D=\dim V_n.
\tag{1}
\]

For \(L=\langle12\rangle\), label \(A=\mathbb Z/12\), and let \(r(x)=5x\). The fixed original commutant satisfies

\[
\operatorname{ch}V-\operatorname{ch}V_r
=2(\operatorname{ch}C_1-\operatorname{ch}C_5),
\qquad
D\equiv\operatorname{CT}(\operatorname{ch}C_1-\operatorname{ch}C_5)
\pmod3.
\tag{2}
\]

Here \(\chi_3(r)=-1\). A categorical label permutation alone is not identified with a map between the physical critical spaces in (2).

## A conformal factorization gives an actual stabilizer

Suppose an orthogonal discriminant splitting

\[
A=B\perp B^\perp
\]

is realized by an actual conformal tensor decomposition

\[
C\cong C^{B}\otimes C^{B^\perp},
\qquad
C_{(x,y)}\cong M_x\otimes N_y
\tag{3}
\]

with the specified module labels. This is a hypothesis about the actual state algebra and module actions, not only a Deligne decomposition of its modular tensor category.

Ordinary contragredience gives a nondegenerate graded pairing \(M_x\otimes M_{-x}\to\mathbb C\), so

\[
\operatorname{ch}M_x=\operatorname{ch}M_{-x}.
\]

Tensoring this pairing with the unchanged second factor proves

\[
\boxed{
\operatorname{ch}C_{(x,y)}
=\operatorname{ch}C_{(-x,y)}.
}
\tag{4}
\]

No automorphism of \(C^B\) implementing contragredience is required. If the partial negation \(\sigma=(-1)_B\oplus1_{B^\perp}\) belongs to the actual local reflection orbit and has \(\chi_3(\sigma)=-1\), then (4) gives \(\operatorname{ch}V_\sigma=\operatorname{ch}V\). Equation (1) proves \(3\mid D\).

For the lattice in (2), the sufficient instance is a genuine factorization along \(A_3\perp A_{3'}\). For anisotropic rank two, a factor realizing a negative-norm reflection line gives the same conclusion. The tensor factorization supplies a realized graded duality operation on the commutant modules. A categorical orthogonal splitting does not itself construct the conformal vectors, mutually commuting state subalgebras, or tensor decomposition in (3); none is assumed universally.

## What the actual orbifold interface does

Let \(g\) be the type-zero order-three automorphism producing the reflection endpoint, and put \(U=V^g\). The actual irreducible \(U\)-modules are labeled by \((i,j)\in\mathbb F_3^2\). The original and reflected extensions have decompositions

\[
V=U\oplus E\oplus E^*,
\qquad
V_r=U\oplus M\oplus M^*,
\tag{5}
\]

where the two nonzero electric labels and two nonzero magnetic labels are all distinct. This is the actual cyclic orbifold module theorem, [van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3, §5 and Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5).

Schur's lemma therefore gives the exact whole-module statement

\[
\boxed{\operatorname{Hom}_U(V,V_r)\cong\mathbb C.}
\tag{6}
\]

Its generator \(T\) is the projection onto \(U\), followed by the original inclusion of \(U\) in \(V_r\). It commutes with all \(U\)-modes and the conformal grading. Retaining the original invariant pairings on both endpoints, its opposite \(T^\dagger\) is the corresponding reverse projection. Their restrictions to the common \(U\) agree because the vacuum pairing is normalized to one.

At each physical grade, this gives the actual finite operator

\[
Q=
\begin{pmatrix}0&T^\dagger\\T&0\end{pmatrix},
\qquad
Q^3=Q.
\tag{7}
\]

Thus a genuine operation with integral spectrum exists: its eigenvalues are \(0,1,-1\). This does not assert preservation of the original integral seed; the common-sector projection is \((1+g+g^2)/3\). Its unpaired kernel is precisely the four nontrivial sectors in (5). With the original endpoint in even parity and the reflected endpoint in odd parity,

\[
\operatorname{str}(1-Q^2)
=D-D_r
=2\left(\dim E_n-\dim M_n\right).
\tag{8}
\]

The monic equation in (7) imposes no further divisibility on this index. It neither turns the four nontrivial modules into copies of the vacuum nor identifies \(E\) with \(M\). In particular, there is no different \(U\)-linear interface hidden in the categorical fusion lines: (6) classifies all such maps. A successful lift must change the \(U\)-action, or add a genuinely different graded operation.

One concrete sufficient alternative is an actual automorphism of \(U\) that exchanges the electric and magnetic isotropic subgroups. Transporting the actual cyclic extension along it gives a graded identification of the endpoints, using uniqueness of the cyclic simple-current extension. This would furnish the stabilizer required by (1). The abstract orthogonal permutation of the fusion labels does not supply that automorphism.

## A realized categorical reflection and its selector

The [child construction](graded-reflection-intertwiner.md#a-categorical-reflection-with-its-full-induced-object) gives more than an abstract orthogonal label permutation. Put \(J=C_4\). The subgroup \(\{C_0,C_4,C_8\}\) has twist \(\theta_{J^a}=\zeta_3^{a^2}\) and a nondegenerate bicharacter with that diagonal. The actual module category therefore contains the simple-current Azumaya algebra object

\[
\mathcal B=C_0\oplus C_4\oplus C_8.
\]

Its multiplication morphisms come from the original nonzero fusion lines. The Picard construction of [Davydov–Nikshych, Proposition 5.5 and Corollary 5.6](https://arxiv.org/html/1202.0061#S5.SS1) gives the opposite-braiding alpha-induction relation

\[
\alpha^+(C_x)\cong\alpha^-(C_{5x}).
\]

This is a genuine categorical realization of the negative-spinor reflection. It is not a bosonic VOA extension: the charged summands have nontrivial twist, and the multiplication is not braided commutative.

For \(x=1\), the two induced objects have the same underlying actual \(C\)-module

\[
\mathcal N=C_1\oplus C_5\oplus C_9.
\]

The isomorphism matches each identical \(C\)-module after reindexing the induction sum. It never gives a \(C\)-linear map \(C_1\to C_5\).

The obstacle to inserting the selected trace is an exact OPE relation. A \(C\)-linear endomorphism of \(\mathcal N\) acts by scalars \(a_1,a_5,a_9\) on its three simple constituents. Compatibility with \(\mathcal B\)-multiplication requires

\[
(a_{x+4}-a_x)\mathcal Y_{4,x}^{x+4}=0
\qquad(x=1,5,9),
\]

and the reverse equations with the original opposite intertwiners. Since these full fusion operators are nonzero, all three scalars must agree. Thus the selected operator

\[
Q_{\mathrm{sel}}=\operatorname{diag}(1,-1,0)
\]

is not a bimodule endomorphism. Its three forward defects are respectively

\[
-2\mathcal Y_{4,1}^{5},\qquad
\mathcal Y_{4,5}^{9},\qquad
\mathcal Y_{4,9}^{1}.
\]

Although \(C_9[n-1/24]=0\), because its weights are \(5/8+\mathbb Z\), it cannot be deleted from these multiplication identities. The two routes through \(C_9\) retain fractional shifts of the physical grade. The categorical reflection preserves the full induced object but does not permit its trace to be restricted to \(C_1-C_5\).

The separable Frobenius normalization is also retained:

\[
\Delta|_{J^c}=\frac13\sum_{a+b=c}m_{a,b}^{-1},
\qquad m\Delta=1.
\]

This is the dimension-three normalization of the algebra object, not an integral state coevaluation. A categorical associator gauge transports the original caps; it does not establish integral finite OPE matrices. The child records both the primary source and these normalization distinctions.

## The finite OPE algebra a graded lift must preserve

The missing grading can be localized in an actual algebra built from the full OPE. Set

\[
H_1=C_1[n-1/24],\qquad
H_5=C_5[n-1/24],
\qquad d_i=\dim H_i.
\tag{9}
\]

Choose \(N\) large enough that every nonzero space in (9) occurs among the first \(N+1\) admissible grades of its module. Rationality makes the higher Zhu algebra \(A_N(C)\) finite-dimensional and semisimple, and its simple modules include these exact homogeneous spaces. This uses [Dong–Li–Mason, arXiv:q-alg/9612010v1, Proposition 3.3 and Theorem 4.10](https://arxiv.org/html/q-alg/9612010v1#S4). Its product is the actual finite mode combination

\[
u*_Nv=\sum_{j=0}^{N}(-1)^j\binom{N+j}{N}
\operatorname{Res}_z
Y(u,z)\frac{(1+z)^{\mathrm{wt}(u)+N}}{z^{N+j+1}}v.
\tag{10}
\]

Consequently the two labeled simple blocks are

\[
\operatorname{End}(H_1)\cong\operatorname{Mat}_{d_1}(\mathbb C),
\qquad
\operatorname{End}(H_5)\cong\operatorname{Mat}_{d_5}(\mathbb C),
\tag{11}
\]

when nonzero. The central conformal element acts on both by the same physical weight \(n-1/24\). A grading-preserving automorphism lift of \(r\) must exchange these two blocks. That requires \(d_1=d_5\), as well as compatibility with (10) and the corresponding blocks in every other grade.

This is a finite actual OPE obligation, not merely equality of fusion dimensions. An equivalence of module categories can exchange simple objects through Morita equivalence without preserving the sizes of their matrix blocks. Even a proposed finite Morita correspondence therefore needs an additional ordinary-rank or trace comparison before it controls the residue \(d_1-d_5\pmod3\). No integral form, saturated primitive idempotent, or unit determinant for \(A_N(C)\) is inferred here.

## A local charged-mode obstruction

The focused [graded reflection calculation](graded-reflection-intertwiner.md) uses the actual fusion

\[
C_4\boxtimes C_1=C_5,\qquad
C_8\boxtimes C_5=C_1.
\]

Every homogeneous state of either charged module has weight \(d\equiv1/3\pmod1\). For a quasiprimary state \(u\), the grade-preserving intertwiner mode \(A=u_{d-1}\) satisfies

\[
[L_{-1},A]=(1-d)u_{d-2},
\qquad
[L_1,u_{d-2}]=dA.
\tag{12}
\]

Since \(d\ne0,1\), a nonzero such mode cannot commute with the Möbius action. The child extends this to every finite sum of charged local zero modes and their descendants by the adjoint Möbius Casimir: its eigenvalues \(d(d-1)\) are nonzero and distinct for positive \(d\equiv1/3\pmod1\). Thus no finite local screening of this stated kind provides a nonzero Möbius-linear reflection map.

This excludes the proposed finite local construction, not every nonlocal contour or iterated-intertwiner operation. The complete opposite fusion and its descendant contacts must be retained when testing those broader operations; categorical invertibility cannot be assigned to one selected zero mode.

### Lattice dressing does not create a weight-one screening

The actual global charge embedding rules out a possible local repair in the \(\langle12\rangle\) case. Let \(h\) generate its full rank-one Cartan lattice, so \(\kappa(h,h)=12\). If a weight-one root current \(x\) has \(h_0\)-charge \(r\ne0\), its rank-one coroot is \(H=2h/r\). Its affine level is therefore

\[
k=\frac{\kappa(H,H)}2=\frac{24}{r^2}.
\tag{12a}
\]

The actual current integrability theorem, [Dong–Mason, Theorem 3.1](https://arxiv.org/html/math/0601569v1#S3), requires \(k\) to be a positive integer. Hence only \(|r|=1\) or \(2\) can occur. This uses the fact that the full current rank is one; its reductive Lie algebra has at most one \(A_1\) factor.

If \(C_4\) had lowest weight \(1/3\), its original branch with lattice momentum \(h/3\), of energy \(2/3\), would give an actual weight-one state of charge \(4\) in \(V\). Equation (12a) would assign it level \(3/2\), a contradiction. Contragredience gives the same conclusion for \(C_8\). Thus

\[
\boxed{h(C_4)=h(C_8)\ge\frac43.}
\tag{12b}
\]

Dressing either charged intertwiner by the lattice state of momentum \(\pm h/3\) consequently has conformal weight at least two. It cannot supply a local weight-one screening. The exact theta cancellation in (2) therefore does not automatically lift to such a local differential in the actual holomorphic embedding.

This does not exclude a nonlocal completed operation. It is an additional realizability constraint from the actual current OPE, beyond the fractional weight class and the pointed modular data.

## The inverse quantum phase is retained

For the distinct isotropic IIb extension, retain the [actual quantum grading](inner-neighbor-realization.md#the-actual-outer-grading-and-its-elliptic-phase)

\[
g^*|_{C_J\otimes V_{L_J}}=\sigma_C^{-1}\otimes\sigma_L.
\]

With \(R=q(\delta)\), its twined charged traces obey

\[
\boxed{
\Phi_b(\tau,z+\tau)
=\zeta_3^{-b}q^{-R}y^{-2R}\Phi_b(\tau,z).
}
\tag{13}
\]

The surviving scalar is the original off-diagonal coefficient

\[
t=\operatorname{CT}\sum_{a\in J^\perp}
\operatorname{ch}C_a\operatorname{ch}V_{a+\delta+L},
\qquad D\equiv t\pmod3.
\tag{14}
\]

No part of the reflection or interface calculation drops the root of unity in (13), replaces the graded pairing by the total extension character, or assumes the IIb inverse to be inner.

## A limit of actual lattice-completion probes

There is a uniform restriction on replacing the original lattice by a different positive lattice while retaining the same commutant. It does not depend on a factorized \(E_8^3\) stabilization.

Let \(K\) be any positive-definite even lattice with the same labeled discriminant form as \(L=\langle12\rangle\), with \(\operatorname{rank}K=1+24s\). Gluing the actual \(C\) to \(V_K\) by the ribbon-reversing equivalence gives the usual positive simple-current holomorphic extension in its established scope. Its state algebra uses the actual \(C\)-intertwiners. Suppose \(K\) contains a current \(h\) of integral norm index \(m=q(h)\), with \(3\nmid m\).

The unresolved modular-character direction from the previous batch is

\[
v=e_1+e_{11}-e_5-e_7.
\]

It is fixed by the dual character representation. Pair it with the \(h\)-refined lattice character vector:

\[
\Psi_{K,h}(\tau,z)
=\eta(\tau)^{-\operatorname{rank}K}
\sum_{x\in A}v_x
\sum_{\lambda\in K+x}q^{q(\lambda)}
y^{(h,\lambda)}.
\tag{15}
\]

The discriminant representation of the lattice characters is unchanged when the rank increases by \(24s\). Thus (15) is an integral weakly holomorphic scalar Jacobi form of weight zero and index \(m\). Its coefficients may be signed, which is allowed by the [integral Jacobi specialization theorem](jacobi-extraction.md#exact-specialization-theorem). That theorem gives

\[
\boxed{
3\mid\operatorname{CT}\Psi_{K,h}(\tau,0).
}
\tag{16}
\]

Consequently the formal change of the commutant character vector by \(v\) changes the critical dimension of every such current-bearing lattice completion by a multiple of three. Their independently valid current trace divisors cannot distinguish the original residue direction. This statement covers nontrivial same-discriminant lattices as well as a tensor product choice; no list of lattices is needed.

This does not claim a VOA realizing the perturbed commutant. It identifies a limit of a genuinely available family of gluing constructions: to control (2), the new information must use the original graded commutant products, a graded symmetry such as (3), or a different complete source, rather than only the total current character of these completions.

## Status

The conformal factorization criterion (3) supplies an actual graded duality sufficient for the negative-spinor stabilizer. The categorical Azumaya reflection is realized, but its full multiplication forbids the residue selector. The canonical orbifold interface is realized and classified by (6), but its finite spectral index retains the residue. The higher Zhu blocks (11), the charged Ward obstruction (12), and the actual charge bound (12b) make the remaining graded OPE requirement precise.

No universal commutant factorization, automorphism lift, or complete nonlocal intertwiner cancellation has been obtained. The ternary assertion remains unresolved in the residual branch.
