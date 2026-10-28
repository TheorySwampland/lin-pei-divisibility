# Screening bracket and its BRST homotopy

The charge mismatch can be repaired by actual operators. The [screening construction](brst-screening-repair.md) supplies an even, ghost-degree-zero map \(S\) of momentum \(-Q\) for every \(n\ge2\), where \(Q=e+(n-1)f\). This note constructs a finite homotopy Lie hierarchy whose binary operation is the screened bracket. Its homotopy differential is \(Sb_0\), and imposing that differential changes the original physical space and its character.

For even \(n\ge4\), the change is computed on a complete two-sector BRST complex. For odd \(n\), the available primary-space scalar is \(2n/45\), retaining its factors at two, three and five. The original eta multiplier is not canceled. No unitary structure is used; the new derivations await independent review.

## Screening input

Let \(d\) denote the ordinary BRST differential on \(V\otimes V_{U,Q}\otimes\mathcal F_{bc}\), with
\[
U=\mathbb Ze\oplus\mathbb Zf,\quad(e,f)=1,\quad Q=e+(n-1)f,\quad Q^2=2(n-1).
\]
The shifted momentum ground weight is \(h_Q(\alpha)=\alpha^2/2-(Q,\alpha)\).

The screening note proves these actual constructions.

* For even \(n\), \(S=S_1S_0^k\), where \(S_0=(e^{-f})_0\), \(S_1=(e^{-e+(n/2-1)f})_0\), and \(k=3n/2-2\).
* For odd \(n\), \(S=\sigma_0S_0^k\), where \(k=(3n-1)/2\) and \(\sigma\) is the normalized weight-one primary in equation (14) of that note.

Every factor is an even zero-mode derivation commuting with \(d,L_0,b_0\). The factors within each product commute. Their total momentum is \(-Q\). Their number, with multiplicity, is
\[
R=
\begin{cases}
3n/2-1,&n\text{ even},\\
(3n+1)/2,&n\text{ odd}.
\end{cases}
\tag{1}
\]
Commutation with \(b_0\) holds because the screeners act on the matter system. Derivation of vertex products is the zero-mode identity, [Lian–Zuckerman, Lemma 1.3](https://arxiv.org/html/hep-th/9211072v1).

For even \(n\), \(S\) is an isomorphism of the entire Fock and BRST sectors
\[
\alpha_+=e+2(n-1)f
\quad\longrightarrow\quad
\alpha_-=(n-1)f=\alpha_+-Q.
\tag{2}
\]
Both centered momenta are isotropic, so their relative indices are \(D=\dim V_n\). The odd map is nonzero and acts on genuine Virasoro primaries in \(V_n\) by \(2n/45\); its full descendant action remains undetermined.

## Finite homotopy Lie repair

Absolute BRST cohomology \(A=H^\bullet_{\mathrm{BRST}}\) has its graded-commutative dot product and Lian–Zuckerman BV operator \(\Delta=b_0\). The latter has ghost degree \(-1\), square zero, and differential-operator order at most two. It generates the Gerstenhaber bracket by [Lian–Zuckerman, Lemma 2.1 and §2.3](https://arxiv.org/html/hep-th/9211072v1).

Set
\[
\boxed{\nu=S\Delta.}
\tag{3}
\]
Since \(S\Delta=\Delta S\),
\[
\nu^2=0,\quad \nu(1)=0,\quad
\deg_{\mathrm{gh}}\nu=-1,\quad
\deg_{\mathrm{mom}}\nu=-Q.
\tag{4}
\]
The composition of \(R\) derivations has order at most \(R\), so \(\nu\) has order at most \(R+2\).

For homogeneous \(a_i\), define
\[
\Phi_\nu^r(a_1,\ldots,a_r)
=
\sum_{\substack{I\sqcup J=\{1,\ldots,r\}\\I\ne\varnothing}}
(-1)^{r-|I|}\epsilon(I,J)\,
\nu\!\left(\prod_{i\in I}a_i\right)
\prod_{j\in J}a_j.
\tag{5}
\]
Products use increasing index order and \(\epsilon(I,J)\) is the shuffle Koszul sign. These brackets satisfy all higher Jacobi identities and vanish for \(r>R+2\). This is the square-zero higher-bracket theorem of [Manetti–Ricciardi, *Universal Lie formulas for higher antibrackets*, equations (2.1), (5.2) and its subsequent consequence](https://arxiv.org/html/1509.09032v2). Thus they give an actual finite homotopy Lie hierarchy. Each operation lowers total ghost number by one; after the usual suspension, this is the homological degree \(r-2\).

For \(\Delta a=\Delta b=0\),
\[
\boxed{(-1)^{|a|}\Phi_\nu^2(a,b)
=S\{a,b\}_{\mathrm{LZ}}.}
\tag{6}
\]
The binary operation is exactly the proposed screened bracket. In centered momenta \(\beta_i=\alpha_i-Q\), it is additive. The full hierarchy has the explicit charge
\[
\boxed{\beta_{\mathrm{out}}
=\sum_{i=1}^{r}\beta_i+(r-2)Q.}
\tag{7}
\]
Higher arity has not silently been assigned degree zero.

The ternary identity supplies a Jacobi homotopy for \(\nu=Sb_0\). It does not supply a homotopy for the original \(d\), which already acts as zero on \(A\). A strict centered Jacobi identity on unchanged physical cohomology therefore remains an additional condition.

Taking the new homology also changes the algebra: for \(\nu a=\nu b=0\),
\[
\Phi_\nu^2(a,b)=\nu(ab).
\tag{8}
\]
Its binary bracket is zero on \(H(A,\nu)\). Homotopy coherence alone does not give a nontrivial Lie algebra on the original physical multiplicities.

## Why original Jacobi is additional

The distinction is visible in the ordinary BV algebra
\[
A_0=\mathbb C[x,y]\otimes\Lambda(\theta_x,\theta_y),\qquad
\Delta_0=\partial_x\partial_{\theta_x}+
\partial_y\partial_{\theta_y},\qquad S_0=\partial_x.
\]
The locally nilpotent derivation \(S_0\) commutes with \(\Delta_0\). Hamiltonian vector fields are \(\Delta_0\)-closed. On their Hamiltonians the post-composed bracket is
\[
B(f,g)=\partial_x(f_xg_y-f_yg_x).
\]
For \(f=x^2,g=y^2,h=x^2y\), its three cyclic Jacobi terms are \(-8y,16y,-24y\); their sum \(-16y\) gives a nonzero Hamiltonian vector field. Thus the properties in (3) do not imply strict Jacobi. This example concerns only that algebraic inference, not VOA realizability.

## Deformed BRST complex

There is a genuine chain-level construction on total weight zero:
\[
\boxed{d_t=d+tSb_0,\qquad d_t^2=0.}
\tag{9}
\]
Indeed,
\[
\{d,Sb_0\}=S\{d,b_0\}=SL_0=0,\qquad(Sb_0)^2=0.
\]
Giving \(t\) ghost degree two makes \(d_t\) degree one; giving it momentum \(Q\) preserves combined momentum. One may instead set \(t=1\), retaining ghost parity and momentum modulo \(\mathbb ZQ\).

This is generally a complex rather than a differential vertex algebra: \(Sb_0\) need not be a derivation of vertex products. At nonzero \(t\), its cohomology need not equal ordinary BRST cohomology.

## Exact two-sector change

Let \(n\ge4\) be even and use (2). Write
\[
\alpha_\ell=\alpha_++\ell Q,\qquad
\frac{(\alpha_\ell-Q)^2}{2}=\ell(\ell+1)(n-1).
\tag{10}
\]
Only \(\ell=0,-1\) support total-weight-zero complexes. At every other integer \(\ell\), the matter ground weight is at least \(n-1>1\); the smallest ghost energy is \(-1\).

The algebraic quartet contraction gives
\[
H^1_{\mathrm{rel}}(\alpha_\pm)\simeq V_n,\qquad
H^g_{\mathrm{rel}}(\alpha_\pm)=0\quad(g\ne1).
\tag{11}
\]
For \(\alpha_+\), use the light-cone component equal to one; for \(\alpha_-\), use the opposite component equal to \(n-1\). The longitudinal coefficients are \(-mQ^\pm\ne0\) for all \(m\ne0\), so the finite-level contraction in the screening note applies.

The absolute-relative exact sequence then gives
\[
H^1_{\mathrm{abs}}(\alpha_\pm)\simeq V_n,\qquad
H^2_{\mathrm{abs}}(\alpha_\pm)\simeq V_n,\qquad
b_0:H^2_{\mathrm{abs}}(\alpha_\pm)
\xrightarrow{\sim}H^1_{\mathrm{abs}}(\alpha_\pm).
\tag{12}
\]
The connecting map has ghost degree two and vanishes by (11). No canonical \(c_0\)-splitting is required.

Since \(S\) is an isomorphism commuting with \(b_0\),
\[
\boxed{Sb_0:H^2_{\mathrm{abs}}(\alpha_+)
\xrightarrow{\sim}H^1_{\mathrm{abs}}(\alpha_-).}
\tag{13}
\]
There is no third momentum sector for a further differential. At nonzero \(t\), the two surviving associated-graded pieces of (9) on this string are therefore
\[
H^1_{\mathrm{abs}}(\alpha_+)\simeq V_n,\qquad
H^2_{\mathrm{abs}}(\alpha_-)\simeq V_n.
\tag{14}
\]
The same two spaces are the literal survivors for the differential \(\nu\) on absolute BRST cohomology. The original physical \(H^1_{\mathrm{abs}}(\alpha_-)\) has been canceled. Their shifted Euler signs \((-1)^{g+1}\) are \(+D,-D\), whereas the original relative isotropic multiplicities were \(+D,+D\). This is an exact observable change.

For \(n=2\), additional endpoint sectors support physical ground states, so (10)–(14) are not asserted there.

## Odd primary normalization

For odd \(n\), the actual coefficient on critical primaries is
\[
\lambda_n=\frac{2n}{45},\qquad
\boxed{v_p(\lambda_n)
=v_p(2n)-2\mathbf1_{p=3}-\mathbf1_{p=5}.}
\tag{15}
\]
At two, odd \(n\) gives valuation one. If a supplied integral model identifies the two primary lattices and realizes this normalization, the scalar cone retains \(R/2R\) per primary basis vector. At three the normalized map generally has denominator \(3^2\); at five it has denominator five.

Multiplying the screening by 45 changes its cone to that of \(2n\). This does not prove integrality of the original normalization. The assertion concerns the primary subspace; neither its dimension nor its trace is substituted for the full \(D\).

## Global inversion loses cohomology

For every fixed momentum,
\[
h_Q(\alpha-rQ)
=h_Q(\alpha)-r(\alpha,Q)+r(r+2)(n-1).
\tag{16}
\]
For \(n\ge2\), this tends to \(+\infty\). Hence the total-weight-zero complex at \(\alpha-rQ\) vanishes for sufficiently large \(r\). Every momentum-\(-Q\) chain map is locally nilpotent on cohomology.

Consequently direct-limit localization making \(S\) invertible has zero cohomology. The local isomorphism (2) is compatible with this: it joins adjacent nonzero sectors, but it does not provide a global invertible charge-changing unit.

## Determinant repair with retained phase

A determinant construction does not need a Lie bracket. Reindex the finite relative complexes by \(\beta=\alpha-Q\); their shifted Euler dimensions are \(c(-\beta^2/2)\). For \(\beta=re-sf\), these are \(c(rs)\). Completed exterior and symmetric powers, with cohomological signs, give
\[
\mathcal D_V(p,q)
=\prod_{(r,s)>0}(1-p^rq^s)^{c(rs)}.
\tag{17}
\]
The positive set is \(r>0\), with all allowed \(s\), together with \(r=0,s>0\). Since \(c(k)=0\) for \(k<-n\), the product is defined in the usual chamber completion. Each factor is a determinant of a finite complex, giving integral coefficients.

This constructs the unshifted multiplicity product from actual BRST complexes. Its automorphic completion retains the Weyl-vacuum prefactor. Each isotropic ray has index \(D\), so restoring the vacuum powers to
\[
\prod_{r\ge1}(1-p^r)^D\prod_{s\ge1}(1-q^s)^D
\]
gives \(\eta(z_1)^D\eta(z_2)^D\). Thus the completed scalar lift to the \(2n\)-th power retains precisely
\[
\boxed{\chi_\eta^{\,nD},}
\tag{18}
\]
as proved in [the scalar-product note](brst-denominator.md). Integrality of (17) does not remove its vacuum phase.

Using \(d_t\)-cohomology instead changes the exponents, already explicitly in (14). A proof must retain the original relative multiplicities and supply a trivialization of (18), or recover every discarded physical contribution with its phase.

## Current conclusion

The actual screeners and (3)–(9) give an all-parity charge repair with finite homotopy coherence. The even two-sector calculation shows exactly how the simplest coherent differential changes the physical index. The original BRST Jacobiator, the odd full-sector map, and an integral phase comparison remain concrete outstanding tasks.
