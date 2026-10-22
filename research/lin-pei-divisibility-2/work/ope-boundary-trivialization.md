# OPE bundle and Pfaffian boundary trivialization

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full. The relative class \(y_n\), its boundary \(b_n\), and the finite eta character in [net-relative-pairing.md](net-relative-pairing.md) are retained as established inputs.

This continuation gives an actual bundle of vertex superalgebras realizing the finite twist, tests a differential that couples the VOA stress tensor to its auxiliary fields, and realizes the complete obstruction as the holonomy of a finite Pfaffian line over a circle. The mapping-torus construction preserves the string-bordism class integrally, and the Pfaffian parity vanishes, so neither the odd-primary nor the two-primary phase is lost. No vanishing theorem is obtained.

The later [BRST and BV descent](pfaffian-ope-descent.md) supplies a finite global nilpotent resolution beyond the failed weight-three candidate. Its parallel real retract recovers the original critical bundle, and Gaussian descent recovers the unsquared Pfaffian line. The family also has a real smoothing taming, while its eta connection can retain the obstruction. Thus the remaining requirement is a compatible residual volume and closing identification, not the existence of a resolution or taming.

The resulting circle is a parameter space for high-dimensional Dirac operators. It is not a replacement of the fiber by a two-dimensional worldsheet, and worldsheet sewing does not automatically supply a section of this line.

## Accepted input

Fix \(n\ge1\), a target VOA \(V\) of central charge \(24n\), and put

\[
d=48n-20,\qquad f=d-2=48n-22,\qquad N=3n-1.
\tag{1}
\]

Write \(Z_V=q^{-n}\sum_m(\dim V_m)q^m\), \(B_V=\Delta^{1-2n}Z_V\), and

\[
E_V(T)=[q^0]\bigl(B_V(q)\Theta(T;q)\bigr),\qquad
\Theta(T;q)=\prod_{\ell\ge1}\operatorname{Sym}_{q^\ell}
(T-\operatorname{rank}T).
\tag{2}
\]

The finite real twist is stable under adding trivial real bundles. Its half-index density in degree \(d\) has the established factorization

\[
A_V=\frac12[\widehat A\,\operatorname{ch}E_{V,\mathbb C}]_d
=\lambda Q_V,\qquad \lambda=p_1/2.
\tag{3}
\]

For a string \((d-1)\)-manifold, with compatible geometric refinement \(H\),

\[
\chi_V(M)=\frac12\xi(D_{M,E_V})-\int_M H Q_V
\pmod{\mathbb Z},\qquad
\chi_V(b_n)=\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\tag{4}
\]

The purpose below is to put additional operations around this already constructed invariant.

## Actual fiberwise OPE

Let \(T\) be a Euclidean real vector bundle of rank \(f\). The orthogonal group acts by conformal automorphisms on the rank-\(f\) Heisenberg VOA. Consequently the orthonormal frame bundle defines a genuine bundle of VOAs

\[
\mathcal H(T_{\mathbb C})
=\operatorname{Fr}_{O(f)}(T)\times_{O(f)}\mathcal H_f.
\tag{5}
\]

Every graded piece has finite rank. Its vertex operations are equivariant bundle maps, and the metric connection induces a connection preserving those operations.

Let \(\mathrm{SF}(1)\) be the symplectic-fermion vertex superalgebra with two odd weight-one generators \(\psi,\eta\). Normalize their modes by

\[
\{\psi_r,\eta_s\}=r\,\delta_{r+s,0},\qquad
\{\psi_r,\psi_s\}=\{\eta_r,\eta_s\}=0.
\tag{6}
\]

Nonnegative modes kill the vacuum. In particular, the central modes \(\psi_0,\eta_0\) act as zero on the entire vacuum superalgebra. Its central charge is \(-2\), and its underlying graded super-vector space is the exterior algebra on the negative modes of its two generators. These are the standard construction and normalization, up to the sign of the symplectic pairing, in [Abe, arXiv:math/0503472v2, §3](https://arxiv.org/html/math/0503472v2).

There is therefore an actual complex bundle of vertex superalgebras

\[
\boxed{\quad
\mathcal W_V(T)
=\underline V\otimes\mathcal H(T_{\mathbb C})
\otimes\underline{\mathrm{SF}(1)}.
\quad}
\tag{7}
\]

Its total central charge is

\[
24n+f-2=72n-24=24N.
\tag{8}
\]

In graded complex \(K\)-theory, its supercharacter is

\[
\begin{aligned}
\sum_{r\ge0}[\mathcal W_V(T)_r]_{\mathrm s}q^{r-N}
&=q^{-N}\left(\sum_{m\ge0}[V_m]q^m\right)
\prod_{\ell\ge1}\operatorname{Sym}_{q^\ell}(T_{\mathbb C})
\prod_{\ell\ge1}(1-q^\ell)^2\\
&=B_V(q)\Theta(T;q)_{\mathbb C}.
\end{aligned}
\tag{9}
\]

Here \([\,\cdot\,]_{\mathrm s}\) means even bundle minus odd bundle, and \([V_m]\) means a constant bundle of that dimension. The exponent two follows from

\[
24-48n+\operatorname{rank}T=2.
\tag{10}
\]

Thus the finite twist is realized by the critical weight of this OPE bundle:

\[
\boxed{\quad
[E_V(T)_{\mathbb C}]=[\mathcal W_V(T)_N]_{\mathrm s}.
\quad}
\tag{11}
\]

This identifies the actual associated bundles and their induced connections, after choosing constant identifications for the coefficient spaces \(V_m\). It supplies the full fiberwise multiplication inherited from \(V\), rather than only a scalar character.

For a rank-\(d\) bulk tangent bundle, the corresponding formula uses \(\mathrm{SF}(2)\), with four odd weight-one generators and central charge \(-4\). Its total central charge is again \(24N\). The rank-\(f\) version (7) is more economical for the Pfaffian family below.

Two qualifications are essential. First, (7) is a fiberwise associated bundle; it is not a sheaf of chiral differential operators on the base. Its zero modes act pointwise and commute with multiplication by base functions. A base Dirac operator instead satisfies \([D,g]=c(dg)\), so it cannot be obtained from these pointwise zero modes alone. Second, (11) is an identity after complexification. The real virtual twist in (2) exists without a real form of \(V\); compatibility of a chosen real structure with all VOA operations is additional data and is not asserted for an arbitrary complex VOA.

## Coupled differential test

The integer grading of (7) contains no weight-\(3/2\) state, so its given conformal structure cannot contain an ordinary Neveu–Schwarz supercurrent. Its odd weight-one space comes entirely from \(\mathrm{SF}(1)\), and the corresponding zero modes vanish. Those observations do not exclude higher-weight coupled zero modes.

Here is a direct test of the first universal stress-tensor coupling. Let \(L_m\) be the Virasoro modes of \(V\), choose the generator \(\psi\), and set

\[
J=:\!\psi T_V\!:\ ,\qquad
\mathsf Q=o(J)=\sum_{m\in\mathbb Z}\psi_{-m}L_m.
\tag{12}
\]

The state \(J\) has weight three. Its physical zero mode preserves total conformal weight, and the sum is locally finite on each finite-energy vector. It uses the VOA stress tensor and is not a differential acting only on the auxiliary factor.

The Virasoro commutator gives

\[
\mathsf Q^2
=\frac12\sum_{r,s}(r-s)\psi_{-r}\psi_{-s}L_{r+s}
+\frac{24n}{24}\sum_r(r^3-r)\psi_{-r}\psi_r.
\tag{13}
\]

For an integer \(k\ge3\), apply this to

\[
w_k=\mathbf1_V\otimes\mathbf1_{\mathcal H}
\otimes\eta_{-1}\eta_{-(k-1)}\mathbf1_{\mathrm{SF}}.
\tag{14}
\]

Projection onto the auxiliary vacuum and VOA weight \(k\) gives

\[
\boxed{\quad
\operatorname{pr}_{V_k\otimes\mathbf1_{\rm aux}}
\mathsf Q^2w_k
=-(k-1)(k-2)L_{-k}\mathbf1_V.
\quad}
\tag{15}
\]

Indeed, only \(r=-1,s=-(k-1)\) and the exchanged pair contribute. The two contractions in (6) give the factor \(-(k-1)\), and the Witt bracket gives \(k-2\). Moreover

\[
L_kL_{-k}\mathbf1_V
=\frac{24n}{12}(k^3-k)\mathbf1_V\ne0,
\tag{16}
\]

so the vector on the right of (15) is nonzero.

This defect cannot be removed by an odd auxiliary correction of the same conformal weight.

**Proposition.** Let
\[
R\in\bigl(\mathcal H_f\otimes\mathrm{SF}(1)\bigr)^{\rm odd}_3,
\qquad \mathsf Q_R=\mathsf Q+o(R).
\tag{17}
\]
Then (15) holds with \(\mathsf Q_R\) in place of \(\mathsf Q\). In particular \(\mathsf Q_R\) is not square-zero on the critical weight \(N=3n-1\) for \(n\ge2\).

**Proof.** The term \(o(R)^2\) acts trivially on the \(V\)-factor and therefore has no projection to the positive VOA weight \(k\) in (15). In each cross term, \(\mathsf Q\) leaves the Heisenberg vacuum unchanged. Any positive-weight Heisenberg factor of \(R\) has zero vacuum matrix coefficient, so only the pure symplectic-fermion component of \(R\) can contribute.

The odd weight-three subspace of \(\mathrm{SF}(1)\) is spanned by \(\psi_{-3}\mathbf1\) and \(\eta_{-3}\mathbf1\). Three weight-one creation operators would have a repeated odd generator and vanish. The two surviving states are proportional to \(\partial^2\psi,\partial^2\eta\), and their physical zero modes are proportional to \(\psi_0,\eta_0\), hence zero. Both cross terms therefore have zero projection. For \(n\ge2\), \(N\ge5\), so (15) applies at the required weight. ∎

For \(n=1\), the uncorrected coupling already fails on critical weight two:

\[
\mathsf Q^2
(\mathbf1_V\otimes\mathbf1_{\mathcal H}
\otimes\eta_{-2}\mathbf1_{\mathrm{SF}})
=24\,\mathbf1_V\otimes\mathbf1_{\mathcal H}
\otimes\psi_{-2}\mathbf1_{\mathrm{SF}}.
\tag{18}
\]

The proposition rules out a corrected differential on all weights for this case as well, by taking \(k=3\), but does not exhaust possible corrections that are required to work only at critical weight two. Nor does it rule out additional \(V\)-dependent fields, higher-weight couplings, nonlocal operations, or a different conformal structure. It identifies an explicit failure of the simplest mixed OPE construction.

## Exact mapping-torus realization

**Proposition.** Every class \(b\in\Omega_{48n-21}^{\mathrm{String}}\) has a representative \(T_\phi\) that is a mapping torus of a closed, \(7\)-connected, string-nullbordant manifold \(F^{48n-22}\).

**Proof.** String surgery below the middle dimension replaces a representative of \(b\) by a \(7\)-connected string manifold \(M\). One precise reference is [Botvinnik–Labbi, arXiv:1201.1849v2, Lemma 3.2(1)](https://arxiv.org/html/1201.1849v2#S3), with \(\ell=8\), \(k=1\), and dimension greater than fourteen.

Write \(\dim M=2m+1\), so \(m=24n-11\ge13\). Lawson's construction gives a twisted double

\[
M\cong W\cup_\phi(-W),\qquad F=\partial W.
\tag{19}
\]

We use the proof of [Kastenholz–Reinhold, Theorem 2.2 and the proof of Theorem A](https://doi.org/10.1112/topo.12286): the lower and upper handle halves are identified after adding cancelling middle handles, and their twisted double is bordant to the mapping torus. The inclusions \(W\hookrightarrow M\) and \(F\hookrightarrow W\) in this construction are \(m\)-connected. Hence \(W\) and \(F\) are \(7\)-connected. They inherit string structures, unique after their unique spin structures are fixed; \(\phi\) preserves this structure on \(F\).

The explicit oriented bordism from the twisted double to \(T_\phi\) is

\[
P=[0,1]\times T_\phi
\ \cup_{\{1\}\times F\times[-1/2,1/2]}
W\times[-1/2,1/2].
\tag{20}
\]

It has homotopy type \(T_\phi\cup_F W\). Since \(F\to W\) is \(m\)-connected, so is \(T_\phi\to P\). The mapping-torus fibration and the \(7\)-connectedness of \(F\) therefore imply

\[
H_1(P;\mathbb Z)=\mathbb Z,\qquad
H_i(P;\mathbb Z)=0\quad(2\le i\le7).
\tag{21}
\]

In particular

\[
H^2(P;\mathbb Z/2)=H^3(P;\mathbb Z)
=H^4(P;\mathbb Z)=0.
\tag{22}
\]

The obstruction \(w_2(P)\) vanishes, so the orientation lifts to a spin structure. The obstruction \(\lambda(P)\) then vanishes, so it lifts to a string structure. Its restriction to \(M\) is the original one, since \(M\) is \(7\)-connected. There are two choices of spin structure on \(P\); the string structure is unique after fixing either choice. Thus (20) is a string bordism and

\[
[T_\phi]=[M]=b
\quad\text{in }\Omega_{48n-21}^{\mathrm{String}}.
\tag{23}
\]

Finally, \(F=\partial W\) with its inherited string structure, so \(F\) is string-nullbordant. ∎

Applying this to \(b_n\) preserves the detector exactly:

\[
\chi_V(T_\phi)=\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\tag{24}
\]

If desired, attach (20) to the accepted spin filling of \(b_n\); this gives the same relative spin/string bordism class with mapping-torus boundary. No multiple of \(b_n\) is introduced.

## Flat Pfaffian line with full phase

Consider a smooth family \(\pi:X\to S\) of closed geometric string manifolds of dimension \(f=48n-22\), carrying the finite real twist \(E_V(T_\pi)\). The mapping torus above supplies such a family over \(S^1\), including a vertical spin lift of its monodromy. Its vertical string structure is global: subtract the chosen spin/string structure of \(TS^1\) from the string structure on \(TT_\phi=T_\pi\oplus\mathbb R\). Merely choosing a string structure on each separate fiber would not give this conclusion.

Because \(f\equiv2\pmod8\), the chiral Dirac family has a canonical Pfaffian line \(\mathcal P_V\). With the convention \(\xi=(\eta+\dim\ker)/2\), [Freed, *On determinant line bundles*, Theorem 3.1, equations (3.2)–(3.3)](https://people.math.harvard.edu/~dafr/detsur.pdf) gives

\[
\operatorname{curv}(\mathcal P_V)=2\pi i\,\pi_*A_V,
\qquad
\operatorname{hol}_{\mathcal P_V}(\gamma)
=\lim_{\epsilon\to0}\exp\bigl(-\pi i\,\xi(D_{T_\gamma,\epsilon})\bigr).
\tag{25}
\]

Here the base circle uses its bounding spin structure in the total-space convention, and the metric is the adiabatic metric. For a virtual real twist the line is the tensor quotient of the lines for its positive and negative summands.

Let \(H\) be the geometric string three-form for the vertical stable tangent bundle and define the one-form

\[
\alpha_V=\pi_*(H Q_V)
\quad\text{on }S.
\tag{26}
\]

Since the fibers are closed and of even dimension,

\[
d\alpha_V=\pi_*(\lambda Q_V)=\pi_*A_V.
\tag{27}
\]

Consequently the corrected inverse Pfaffian line

\[
\boxed{\quad
\mathcal L_V=\mathcal P_V^{-1},\qquad
\nabla^{\mathrm{corr}}
=\nabla^{\mathcal P_V^{-1}}+2\pi i\,\alpha_V
\quad}
\tag{28}
\]

is flat. Parallel transport for a connection \(d+\omega\) contributes \(\exp(-\int\omega)\), so (25)–(28) yield

\[
\operatorname{hol}_{\mathcal L_V}(\gamma)
=\exp\left(2\pi i\left[
\frac12\xi(D_{T_\gamma,E_V})
-\int_{T_\gamma}H Q_V\right]\right)
=\exp\bigl(2\pi i\,\chi_V(T_\gamma)\bigr).
\tag{29}
\]

The topological invariance of the corrected expression permits its evaluation in the adiabatic limit. More explicitly, put \(\nabla^{\rm split}=\nabla^{T_\pi}\oplus d\), and use

\[
H_\epsilon
=H+\operatorname{CS}_\lambda
(\nabla^{\rm split},\nabla^{LC}_\epsilon)
\tag{29a}
\]

for the Levi-Civita connection of the adiabatic total metric. After the usual vertical-horizontal rescaling, the latter tends to the split connection, and the Chern–Simons correction tends to zero. The finite functor \(E_V\) preserves this convergence of twisting connections; the APS variation formula makes their exponentiated half-eta discrepancy tend to one. Thus the limiting counterterm is precisely \(\int_{T_\gamma}H Q_V\), and the invariant in (29) is the accepted \(\chi_V\).

The spin-circle sign can be eliminated in this particular construction, rather than suppressed. In general the sign relating the nonbounding base-spin convention to ordinary Pfaffian holonomy is

\[
(-1)^{\kappa_V(F)},\qquad
\kappa_V(F)=\operatorname{ind}_{KO}
(D_{F,E_V(TF)})\in KO_f\cong\mathbb Z/2.
\tag{30}
\]

See [Jenquin, arXiv:math/0504524v2, Theorem 3.6, equation (3.9) and the paragraph following it](https://arxiv.org/abs/math/0504524v2) for the spin-circle convention and its extension to dimensions \(2\bmod8\). In our family \(F=\partial W\), and

\[
E_V(TW)|_F=E_V(TF\oplus\mathbb R)=E_V(TF).
\tag{31}
\]

The twisted real index is therefore a spin bordism boundary and

\[
\kappa_V(F)=0.
\tag{32}
\]

The Pfaffian line is even, and no graded-trace sign survives. Both base-spin conventions consequently give the same phase for this family. In particular the unsquared identity is

\[
\boxed{\qquad
\operatorname{hol}_{\mathcal L_V}(\gamma_n)
=\exp\left(2\pi i\,\frac{n\dim V_n}{12}\right).
\qquad}
\tag{33}
\]

## Canonical filling state

The filling \(W\) of the fiber also gives an actual unit vector in the line. The real Dai–Freed construction and its unsquared gluing law are recorded in [Jenquin, §2.2, Proposition 2.4 and Proposition 2.9](https://arxiv.org/html/math/0504524v2#S2); the dimension-\(8k+3\) formulation is also discussed in [Freed–Witten, arXiv:hep-th/9907189v2, §3](https://arxiv.org/pdf/hep-th/9907189v2).

With product geometry near \(F=\partial W\), define

\[
\boxed{\quad
s_V(W)=
\tau^{1/2}(W,E_V)
\exp\left(-2\pi i\int_W H Q_V\right)
\in\mathcal L_V(F).
\quad}
\tag{34}
\]

It is nonzero and has norm one. The Dai–Freed variation formula and fiberwise Stokes give

\[
\nabla^{\mathrm{corr}}s_V(W)=0
\tag{35}
\]

on any family whose filling extends as a family of string manifolds. Thus parallel boundary vectors exist analytically on an interval of parameters.

The real gluing law contracts the vectors associated to two boundary identifications to the exponentiated corrected half-eta invariant of the glued closed manifold. Applied to the twisted double (19), that contraction retains the full phase of \(b_n\); changing the glued orientation inverts the phase. Equation (33) fixes the positive mapping-torus convention independently of this orientation choice. No squaring or determinant replacement is necessary.

## Required sewing operation

The precise remaining target is a vacuum/sewing map

\[
\mathbb C\mathbf1_V\longrightarrow\mathcal L_V(F)
\tag{36}
\]

whose nonzero image agrees with a parallel filling state (34) and is compatible with the closing monodromy \(\phi\). The OPE vacuum line is canonically trivial, whereas closing the Pfaffian state multiplies it by (33). Thus the missing assertion is compatibility at the closing identification; the existence of a state on an interval is already supplied by (34).

A merely nonzero section of the underlying topological complex line does not suffice: every complex line over a circle is topologically trivial, including lines with nontrivial flat holonomy. The required map must preserve the corrected connection (28).

The bundle (7) now provides actual local field data on each high-dimensional fiber. What is absent is an operation relating its multiplication to the finite Dirac family and its Pfaffian transport. The failure (15)–(18) excludes one concrete coupled candidate, including every auxiliary correction of the same weight in the stated range.

There is a closely related analytic boundary term in the physical sigma-model route. [Yonekura, arXiv:2207.13858v2, §4.3, equations (4.33)–(4.36)](https://arxiv.org/html/2207.13858v2#S4.SS3) expresses the antiholomorphic derivative of a noncompact partition function through a boundary supercharge one-point function; its spectral asymmetry gives an eta invariant. Tensoring a constant internal \(V\) leaves that source multiplied by \(Z_V\). Thus discarding the boundary source is precisely the cancellation that still needs proof. That construction assumes suitable ultraviolet completions in footnote 19 and is not a conformal-net theorem.

Similarly, the frame BRST construction of [Cheung, arXiv:1205.7089v2, §7, equations (7.5), (7.8), Proposition 7.8](https://arxiv.org/html/1205.7089v2#S7) has ordinary smooth spinor sections at its lowest weight. If the frame action on \(V\) is trivial, its differential is \(Q_{\mathrm{frame}}\otimes1\), so the VOA factor remains a spectator. This supplies global chiral algebraic data but not the mixed differential or Pfaffian trivialization required here.

The obstruction has therefore been reduced to an exact one-parameter holonomy problem with a concrete OPE bundle. Universal cancellation remains open.
