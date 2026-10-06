# Independent review of the real partial Thom frame

Verdict: **PASS for the corrected candidate** in [the global phase proof](modular-global-phase-proof-candidate-2026-10-06.md), using the two already passed complex dependencies. The genuine partial zero section gives a canonically framed, nonzero character value at every holonomy pair. Matching the complete restricted Spin/String structure makes its complex calculations computations of the same Thom class. The only constant real-frame transitions are the stated permutation determinant and plane-reversal gauge.

The correction in [the normalization message](modular-zero-frame-normalization-correction-2026-10-06.md) is necessary. With its standard Spin factor, the phase is \(k(t+\beta,t+u)\) before frame gauges. The extra \(|\beta u|/4\) in the two original proposals must not be retained. It can violate row polarization, so the original formulas do not pass in this convention.

This review passes the new real Thom-frame and corrected local-to-global step. It does not independently repeat the full complex comparison, the coefficient-image theorem, or the actual-module realization theorem, and it makes no statement for arbitrary unframed VOAs. Promotion of a durable framed theorem remains with the lead.

## Input and scope

The entry and [resumption](resume-2026-10-06.md) were already read in full. This audit read the original [partial zero-section definition](modular-partial-zero-section-definition-2026-10-06.md), [intrinsic-frame proposal](modular-intrinsic-fixed-frame-2026-10-06.md), normalization correction, and corrected global candidate. It uses as established:

- The [matched complex restriction theorem](../work/sigma-overlap-complex-restriction.md), including matching the specified Spin splitting and the restriction of one specified String structure on each subgroup containing \(t\) of rank at most four.
- The spectral Thom-line recipe and exact complex identities in [the complex sigma/Clifford comparison](../work/complex-sigma-clifford-comparison.md).

The independent [finite-transition review](thom-frame-transition-independent-2026-10-06.md) separately checked the gauges, normalization correction, complete finite laws, and an explicit failure witness for the old correction. Its topology was conditional on the present audit. No frozen checker inventory was rerun.

Write \(\xi=\rho_D\), \(r=\operatorname{rank}_{\mathbb R}\xi=2N\), with \(16\mid r\). Fix the actual ordered real coordinate representation, its normalized Spin splitting, and a String structure \(\ell\). These data are held fixed when comparing descriptions.

## The partial pullback is a genuine class

For \(H=\langle g,h\rangle\), let
\[
\xi|_{BH}=F\oplus N_H,
\qquad
F=\xi^H,
\qquad
f=\dim_{\mathbb R}F.
\]
Here \(F\) is the coordinate subspace on which both holonomies are trivial, with the inherited original ordered coordinate frame. Its complement \(N_H\) is the other coordinate subspace.

The inclusion \(v\mapsto(v,0)\) induces a based Thom-space map
\[
i:BH^F\longrightarrow BH^{F\oplus N_H}.
\]
It can equivalently be defined by the disk/sphere models of these Thom spaces. The coordinate frame supplies
\[
j_F:\Sigma^f BH_+\xrightarrow{\cong}BH^F.
\]
Thus, with the suspension isomorphism made explicit, the class to which the character map is applied is
\[
a_{g,h}
=\operatorname{susp}^{-f}j_F^*i^*
  U_\sigma(\xi|_{BH},\ell|_{BH})
\in E^{r-f}(BH).
\tag{1}
\]
If \(L\) denotes the localized HKR coefficient ring, its character value lies in the graded line
\[
\Phi_{g,h}
\in E^{r-f}(\mathrm{pt})\otimes_{E^0}L.
\tag{2}
\]
This is the precise interpretation of the candidate's shorthand target \(E^{r-f}\). In the elliptic description this line is \(\omega^{-(N-f/2)}\). The real suspension removes \(f\) cohomological degrees, not \(2f\).

Neither (1) nor its definition uses an Euler-class inverse. When \(H=0\), all of \(\xi\) is framed fixed space and the construction gives the unit after desuspension. When \(F=0\), it is the usual full Euler pullback.

The maps in (1) commute with restricting a fixed bundle and its Thom class. In particular, if the calculation is made first on \(BK\), with \(H\le K\le D\), then restricted to the same pair, the actual subspaces \(F,N_H\), their coordinate frames, and their maps are unchanged. This supplies the required subgroup compatibility before any complex description is selected.

## Why every character value is nonzero

Choose a matched complex description on \(\langle t,g,h\rangle\); its rank is at most three, so the established restriction theorem applies. Each \(H\)-character subspace is a sum of its complex coordinate planes. At the selected character point, a plane in \(N_H\) has a nonzero two-torsion character point. A plane in \(F\) has point zero.

In the passed spectral recipe, the actual Thom class is a nowhere-zero section of the appropriate tensor product of ideal lines. The partial zero section applies the ideal inclusions only for the planes in \(N_H\). At every such point the inclusion is an isomorphism. For the planes in \(F\), it retains \(J_0=\omega\), subsequently identified by the framed suspension. Therefore the value in (2) is a generator of its character line, hence nonzero. After any compatible periodic local trivialization it is a unit.

This is stronger than checking that a meromorphic expression has a removable zero. No zero fibre map is inverted or cancelled.

It is essential that the local complex lift realifies to the *specified* restriction of \(\ell\), through the identified underlying Spin bundle. Under this hypothesis, the complex spectral recipe is a description of \(U_\sigma(\xi|_{BK},\ell|_{BK})\) itself. Thom-class naturality then compares its partial pullbacks. Equality of scalar full Euler values would not suffice, but is not the argument used in the corrected candidate.

## The suspension normalization

The rigid Thom-frame calculation must retain the invariant differential. AHS explicitly writes its rigid section using the derivative at zero times the invariant differential, rather than treating the zero fibre as a scalar zero; see [AHS, §2.7, printed p.626](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/musix2.pdf#page=32). The product normalization in [Berwick-Evans–Tripathy, equation (54)](https://arxiv.org/html/1908.02868#S6.SS2) gives, for \(y=e^{2\pi iz}\),
\[
f_\sigma(z)
=(y^{1/2}-y^{-1/2})
\prod_{m>0}\frac{(1-q^my)(1-q^my^{-1})}{(1-q^m)^2}
=i\frac{\theta_1(z)}{\eta^3}.
\tag{3}
\]
Its linear term is \(2\pi iz\); thus it is derivative-normalized in the multiplicative invariant-differential coordinate. The product formula fixes the constant here.

Let \(q_{ab}\) be the complex multiplicity of pair character \(ab\). Then \(f=2q_{00}\), each \(q_{ab}\) is even, and
\[
8\mid N,\qquad
4\mid q_{00}+q_{01}.
\tag{4}
\]
The second condition is the complex negative weight of \(\beta=t+g\). The three nonzero half-period theta values have phases
\[
\theta_1(1/2):1,\qquad
\theta_1(\tau/2):i,\qquad
\theta_1((1+\tau)/2):1,
\]
with the usual \(q^{-1/8}\) factors for the last two. The passed cubical exponential cancels those \(q\)-factors, also for a partial zero section: the fixed block contributes to neither exponent.

Only \(N-q_{00}\) Euler factors from (3) remain. Their constant together with the theta half-period constant is
\[
i^{N-q_{00}}i^{q_{01}}
=1.
\tag{5}
\]
Indeed, \(q_{00}\equiv-q_{01}\pmod4\), and \(2q_{01}\equiv0\pmod4\). The derivative frame in the fixed block is already the suspension unit; it must not be assigned an additional bare-theta phase. The candidate's magnitude, interpreted in the same graded differential line, consequently leaves the sign \((-1)^{k(g,h)}\).

Changing the common sign convention for the differential changes each normal factor by \(-1\), but \(N-q_{00}\) is even, so it does not alter this result.

Thus the corrected definition is
\[
T_\beta(u)=P(t+\beta,t+u),
\tag{6}
\]
with no intersection correction. The old addition has polarization
\[
\frac{|\beta(u+v)|-|\beta u|-|\beta v|}{4}
=\frac{|\beta uv|}{2}\pmod2,
\]
which need not vanish. The independent finite review exhibits this failure in the twofold repetition of \(\operatorname{RM}(1,3)\). Hence this is a required correction, not a cosmetic convention change after (3) has been fixed.

## No hidden constant in a real frame change

The relevant real frame change is constant over \(BH\). A constant \(A\in GL_f(\mathbb R)\) acts on \(S^f\) by degree \(\operatorname{sgn}\det A\). Its induced action on the suspension isomorphism in every cohomology theory is multiplication by that sign. There is no further unit or choice of square root in this operation.

For a pairing permutation \(\pi\), take \(\pi(i)\) to be the new position of old coordinate \(i\), and define
\[
q_\pi(z)=
\sum_{\substack{i<j\\\pi(i)>\pi(j)}}z_i z_j\pmod2.
\]
At the affine pair, \(F\) has support \(z=\beta u\). Its frame transition is exactly
\[
(-1)^{q_\pi(\beta u)}.
\tag{7}
\]
The partial zero-section map on the complementary normal coordinates is the same natural map; it is not separately trivialized by a newly chosen Euler frame.

Reversing the complex structure of a coordinate plane changes its induced real frame by determinant \(-1\). It changes the fixed-space suspension precisely when that plane is in \(F\). For its character \(p\), the indicator is
\[
(1+p(g))(1+p(h))=p(\beta)p(u),
\]
because \(p(t)=1\). A set of reversed planes therefore contributes
\[
\eta_\gamma(\beta,u)
=\sum_{\text{reversed planes }p}p(\beta)p(u)
=\gamma\cdot(\beta u),
\tag{8}
\]
where \(\gamma\) selects one real coordinate in each such plane. This is symmetric bilinear and \(\eta_\gamma(v,t+v)=0\) termwise. It vanishes on disjoint pairs.

One must distinguish the frame change from a change of the specified geometric lift. If an intermediate complex cube presentation has another String lift, its torsion correction belongs in \(k_K\) before applying (7)–(8). The corrected candidate explicitly includes that correction. It does not use Thom naturality to identify unrelated String classes.

Consequently, in the original ordered frame, a matched local description gives exactly
\[
T_\beta(u)
=k_K(t+\beta,t+u)+q_\pi(\beta u)+\eta_\gamma(\beta,u).
\tag{9}
\]
Pairing permutations and plane reversals must be recorded once relative to the chosen oriented pairing, as in the independent finite review; counting the same orientation reversal both ways would be an error. A fresh Clifford reference-section algorithm after reordering is also a different operation from transport of these fixed data, so its extra reference bilinear form is not a missing determinant in (9).

## String changes act before the partial section

The required change-of-lift statement is valid for Thom classes, not merely for their nonzero full Euler evaluations. In the proof of [Ando–French, Theorem 9.1](https://arxiv.org/html/math/0308068#S9), multiplicativity of the sigma orientation gives the Thom-class identity
\[
U_{\ell+\delta}=U_\ell\cdot \pi^*\delta^*w.
\tag{10}
\]
Their subsequent character evaluation identifies the factor with the discrete-torsion bicharacter. Thus applying any partial zero-section pullback and suspension to (10) retains the same factor, including at pairs where the full Euler class is zero. The realification comparison for the fixed Spin bundle is one of the established inputs; the degree-minus-one effect does not change these signs.

This addresses a possible hidden gap in the vacuum-normalization step. It does not deduce the ratio of Thom classes by dividing full Euler classes.

## Coherent row conclusion

Set \(\lambda(u)=T_0(u)\). Formula (9) has no frame correction when \(\beta=0\). On \(\langle t,u,v\rangle\), the passed complex identities make \(\lambda\) linear and give \(\lambda(t)=0\). Because (1) restricts naturally, these local tests refer to one global function, rather than independent local reference functions.

Choose one global alternating bilinear \(A\) with \(A(t,u)=\lambda(u)\). Such an \(A\) exists by extending \(t\) to a basis. Use its global torsion class once. Equation (10) changes the affine phase by
\[
A(t+\beta,t+u)
=A(\beta,u)+\lambda(\beta)+\lambda(u).
\]
It removes both the vacuum functional and the unnormalized row constants simultaneously. In every matched local description of the new fixed global structure,
\[
k_K(t,x)=k_K(x,t)=0,\qquad
k_K(t+\beta,t+u)=k_K(\beta,u).
\tag{11}
\]

For row polarization choose \(K=\langle t,\beta,u,v\rangle\). For fusion choose \(K=\langle t,\beta,\delta,u\rangle\). Each has rank at most four, so the established matched description is available. The permutation identity
\[
q_\pi(a+b)+q_\pi(a)+q_\pi(b)
=E_{\mathrm{orig}}(a,b)+E_{\mathrm{pair}}(a,b)
\]
transports the paired complex laws to the original ordered Clifford laws. The bilinear gauge (8) changes neither polarization nor fusion. The result is
\[
\begin{aligned}
T_\beta(0)&=0,&T_0(u)&=0,\\
T_\beta(u+v)+T_\beta(u)+T_\beta(v)
&=E_{\mathrm{orig}}(\beta u,\beta v),\\
T_{\beta+\delta}(u)+T_\beta(u)+T_\delta(u)
&=E_{\mathrm{orig}}(\beta u,\delta u)+|\beta\delta u|/2,\\
|\beta|/8+T_\beta(t+\beta)&=0.
\end{aligned}
\tag{12}
\]
For the last identity, both frame corrections vanish since \(\beta(t+\beta)=0\). These are the complete finite laws used by the established actual-module theorem.

The local-to-global argument therefore requires no agreement of the chosen complex structures on intersections. Their calculations agree there because they compute the restriction of (1), with its fixed real coordinate frame, and their lifts are matched to the same specified global structure.

## Review boundary

The topological construction, grading, zero handling, Thom-level lift dependence, normalization, and frame transition above pass. The separate finite reviewer passed (5), (7)–(9), and the finite coherence argument, while correctly leaving the topology to this review. The original intersection-term proposals fail under the standard normalization and are superseded by the corrected global candidate.

No remaining additional Thom-frame scalar or unchosen subgroup lift was found in that corrected candidate. The result assumes the passed spectral complex comparison and matched-restriction theorem exactly as stated; replacing either with an equality of nonzero scalar Euler values would reopen the gap. No canonical or work file was modified, and no commit was made.
