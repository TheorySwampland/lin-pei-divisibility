# Critical divisor for the sixteen-dimensional Pauli extension

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this theorem. The Markdown style skill is applied. The actual action, anomaly, extension, and current algebra are supplied by the separately reviewed [physical construction](../msg/fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md). The new argument proves critical evenness for every positive even parameter and every coherent magnetic choice, without fixing a numerical reference phase for any twisted vacuum.

## Result

Let \(n>0\) be even. Let \(R=(\mathbb R^2)^{\otimes4}\) be the real sixteen-dimensional Pauli representation of \(G=2_+^{1+8}\), and take its \(3n\) copies on \(48n\) real fermions. Use the canonical Spin lift, defined by the positive Clifford volumes of the generators' negative eigenspaces, with central parity sent to positive volume. This induces the actual quotient action

\[
A=G/\langle t\rangle\cong\mathbb F_2^8
\quad\text{on}\quad V=V_{D_{24n}^+}.
\tag{1}
\]

Its full anomaly vanishes. After any coherent trivialization, every alternating bicharacter \(\gamma_c:A\times A\to\{\pm1\}\) gives an actual strongly rational holomorphic magnetic extension \(W_c\), with underlying fixed-point modules \(\bigoplus_vM_{(v,\gamma_c(v,-))}\). These are the \(2^{28}\) coherent choice classes of the physical construction; no distinctness of the resulting VOAs is assumed.

Then

\[
\boxed{6\mid\dim(W_c)_n\qquad(n>0\text{ even}),}
\tag{2}
\]

for every coherent choice. Since \(12/\gcd(12,n)\) divides six when \(n\) is even, this proves Lin–Pei for the entire actual family. At \(n=6\), the argument gives the stronger divisor forty-eight.

## Two integral coefficients

Put

\[
f(x)=\prod_{j\ge0}(1+x^{2j+1}),\qquad
D_n=[x^n]f(x)^{24n},\qquad
A_n=[x^{n/2}]f(x)^{12n}.
\tag{3}
\]

Both coefficients belong to \(24\mathbb Z\). Indeed, for any \(k>0\), the series \(xf'(x)/f(x)\) is integral, since \(f\) is an integral unit. Differentiation gives

\[
k[x^k]f^{24k}
=24k[x^k](xf'/f)f^{24k},
\qquad
[x^k]f^{24k}\in24\mathbb Z.
\tag{4}
\]

Apply this with \(k=n\) and \(k=n/2\), respectively. These are exact formal-series identities and require no numerical truncation or modular congruence.

## Untwisted parity

The seed spinor summand starts at weight \(3n>n\). Its untwisted invariant space at the critical weight is therefore exactly the \(G\)-invariant part of the full Neveu–Schwarz exterior Fock space. The central element already imposes even fermion parity.

The [external complex-structure argument](../msg/root-extraspecial-sixteen-untwisted-parity-2026-10-06.md) supplies an actual involution on this invariant space. Write the real fermion space as \(R\otimes M\), \(\dim M=3n\). Choose an orthogonal complex structure \(J\) on the even-dimensional multiplicity space \(M\), and set \(T=I_R\otimes J\). It commutes with \(G\) and has square equal to central fermion parity. Thus its natural exterior action squares to one on the invariants, and their dimension has the same parity as its trace.

The operators \(T\rho(g)\) have eigenvalues \(i,-i\), each with multiplicity \(24n\), for \(g=1,t\) and the 270 noncentral singular lifts. For the 240 anisotropic lifts, their eigenvalues are \(1,-1\), each with that multiplicity. Consequently, with \(H_\pm(x)=\prod_{j\ge0}(1\pm x^{2j+1})^{24n}\), the invariant trace is

\[
\operatorname{Tr}(T\mid\operatorname{Fer}^{G}_n)
=\frac1{512}[x^n](272H_++240H_-)
=D_n,
\qquad d_n^{\mathrm{untw}}\equiv D_n\equiv0\pmod2.
\tag{5}
\]

Here \(H_-(x)=H_+(-x)\), and \(n\) is even. The argument only uses \(T\) on the actual Neveu–Schwarz space. It requires neither a lift of \(T\) to the seed spinor extension nor an action of \(T\) on \(W_c\).

## Actual anisotropic ground character

Let \(q:A\to\mathbb F_2\) be the plus-type Pauli quadratic form, with nondegenerate polarization \(B\). There are 120 anisotropic labels and 135 nonzero singular labels. The actual cyclic minima are \(3n/4\) and \(3n/2\), respectively. The singular modules therefore contribute nothing at weight \(n\).

Fix \(q(v)=1\), and put \(N=24n\), \(a=(1/4)^N\), \(s=(1/2)^N\). The actual positive quarter-angle twisted module has charge set

\[
(D_N+a)\cup(s+D_N+a),
\qquad \Omega_+:a,\quad\Omega_-:-a,
\qquad \rho=\frac{N}{32}=\frac{3n}{4}.
\tag{6}
\]

The two displayed ground charges are the unique minima in their respective lattice cosets: each coordinate has magnitude at least one quarter, and equality fixes all coordinates in either coset. Each ground line is one-dimensional, with no oscillator at the minimum.

Put \(H=v^\perp\), an order-128 subgroup. The real Pauli lift of \(v\) is an orthogonal complex structure. Its associated current \(J_0\) gives the two ground states total charges \(\pm N/4=\pm6n\). Lifts of \(H\) commute with this complex structure and preserve each ground line. Lifts of labels outside \(H\) reverse \(J_0\) and exchange the two lines.

The coherent zero-anomaly trivialization supplies actual ordinary linear centralizer operators \(T_v(w)\) on the whole \(M_v\), implementing the actual action and satisfying \(T_v(v)=e^{2\pi iL_0}\). Their commutativity, together with the exchange of the ground lines by any \(w_0\notin H\), forces the two ground characters on \(H\) to agree. Hence

\[
\lambda_v\in\widehat H,
\qquad
T_v(w)\Omega_\pm=\lambda_v(w)\Omega_\pm,
\qquad
\lambda_v(v)=(-1)^{n/2}.
\tag{7}
\]

No numerical value for \(\lambda_v\) away from \(v\) is chosen. In particular the canonical Spin lift of the untwisted action is not identified with a numerical coherent twisted reference.

## Critical Fock representation

Each branch in (6) is an irreducible shifted module for \(V_{D_N}\). Bosonization identifies it with an even quarter-twisted complex-fermion Fock space. In one branch, creation modes at energies \(j+1/4\) carry an \(N\)-dimensional representation \(S\) of \(C_G(v)\), and modes at energies \(j+3/4\) carry \(S^*\), for \(j\ge0\). The other branch interchanges \(S,S^*\).

This also determines the actual insertion, up to its ground scalar. Exterior second quantization of a commuting lift implements its action on all even bilinear fermion currents. These generate \(V_{D_N}\). Irreducibility of the shifted branch therefore identifies the actual intertwiner with this exterior action multiplied by \(\lambda_v(w)\). Central parity acts trivially on even creation tensors, so the excitation representation descends to \(H\).

Measured in quarter-units, the excess energy from \(3n/4\) to \(n\) is \(n\). All creation degrees are odd. Since \(n\) is even, every occupation contributing to that coefficient already has even creation number; no extra division by two is made. Thus the dimension in either branch is \(D_n\).

For \(w\in H\setminus\{0,v\}\), both its real Pauli trace and the trace of its product with the lift of \(v\) vanish. The complex trace on \(S\) is consequently zero. With \(\sigma=(-1)^{q(w)}\), its square is \(\sigma\), and its eigenvalues are equally \(\pm1\) or equally \(\pm i\). Their multiplicities are \(N/2=12n\). Both \(S\) and \(S^*\) therefore have exterior determinant \((1-\sigma u^2)^{12n}\). The complete oscillator trace at the critical excess is

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal F_n}(w)
&=[t^n]\prod_{j\ge0}(1-\sigma t^{2(2j+1)})^{12n}\\
&=(-\sigma)^{n/2}A_n.
\end{aligned}
\tag{8}
\]

The second identity is exact: in a term of total degree \(n/2\) after substituting \(u=t^2\), the parity of the number of chosen factors equals that degree because every factor degree is odd. The trace is the same in the dual branch.

An insertion outside \(H\) has zero trace at the critical weight. There are at most \(n\) creation operators at excess \(n/4\); each changes total \(J_0(0)\)-charge by one in absolute value. The two branches have charge intervals contained in \([5n,7n]\) and \([-7n,-5n]\). An operator reversing that charge has no fixed charge block. This argument is valid for every positive \(n\) and every scalar normalization.

Finally the identity and self-insertion have trace \(2D_n\) on weight \(n\). Altogether,

\[
\operatorname{Tr}_{(M_v)_n}T_v(w)=
\begin{cases}
2D_n,&w=0\text{ or }v,\\
2A_n(-(-1)^{q(w)})^{n/2}\lambda_v(w),
&w\in H\setminus\{0,v\},\\
0,&w\notin H.
\end{cases}
\tag{9}
\]

## Every coherent projection

For the character \(\chi=\gamma_c(v,-)\) selected by an actual magnetic graph, \(\chi(v)=1\). Its critical multiplicity is

\[
d_v(c)=\frac1{256}\sum_{w\in A}\chi(w)^{-1}
\operatorname{Tr}_{(M_v)_n}T_v(w).
\tag{10}
\]

First suppose \(n\equiv2\pmod4\). Then \(\lambda_v(v)=-1\). Write \((-1)^{\ell(w)}=\lambda_v(w)\chi(w)^{-1}\) on \(H\). The corrected function \(q|_H+\ell\) vanishes on its radical \(\langle v\rangle\) and induces a nonsingular quadratic form on the six-dimensional quotient. Its sum is \(\pm8\): the square of the sum is 64 by translation and nondegeneracy of the polarization. Thus the sum on \(H\) is \(\pm16\), with both terms at \(0,v\) equal to one. Equations (9)–(10) give

\[
\boxed{d_v(c)=\frac{D_n+A_n}{64}\pm\frac{A_n}{8}
\qquad(n\equiv2\pmod4).}
\tag{11}
\]

Here \(q\) itself does not descend, because \(q(v)=1\); the ground character supplies exactly the required linear correction. Since \(A_n\in24\mathbb Z\), the term \(A_n/8\) is integral. The left side is an actual eigenspace dimension, so \((D_n+A_n)/64\) is integral too. The two alternatives differ by \(A_n/4\in6\mathbb Z\). Their parity is the same, independently of \(v\) and of every coherent choice.

Now suppose \(n\equiv0\pmod4\). The oscillator trace in (8) is \(A_n\), and \(\lambda_v(v)=1\). The character \(\lambda_v\chi^{-1}\) on \(H\) has sum 128 if it is trivial and zero otherwise; its terms at \(0,v\) are both one. Consequently

\[
\boxed{d_v(c)=\frac{D_n-A_n}{64}
+A_n\,\mathbf1_{\lambda_v=\chi|_H}
\qquad(n\equiv0\pmod4).}
\tag{12}
\]

The common first term is integral by actual integrality and \(A_n\in\mathbb Z\). The two possible values differ by \(A_n\), an even integer. Again every anisotropic flux has the same parity. Neither case asserts that all independently assigned signs or indicators can occur coherently.

There are 120 anisotropic fluxes. Their common parity therefore gives an even total in both cases. All singular fluxes are absent, so (5) yields

\[
\dim(W_c)_n
=d_n^{\mathrm{untw}}+\sum_{q(v)=1}d_v(c)
\equiv0\pmod2.
\tag{13}
\]

This argument is uniform in \(n\); it is not an extrapolation from a finite list of character coefficients.

## Factor three and the critical divisor

The physical construction proves \((W_c)_1=D_{3n/2}\) at normalized level sixteen for every positive even \(n\), including \(D_3=A_3\) at \(n=2\). The established [affine-level criterion](voa-route.md#affine-level-criterion) gives

\[
24\mid16\dim(W_c)_n,
\qquad 3\mid\dim(W_c)_n.
\tag{14}
\]

Combining (13) and (14) proves (2). This does not use a conformal frame, a sigma-orientation comparison, or an action of the external operator \(T\) on the final extension.

## Exact strengthening at six

The separately checked [weight-six computation](../msg/geometry-extraspecial-sixteen-critical-character-2026-10-06.md) gives

\[
D_6=11213572800,\qquad A_6=59712,\qquad
d_6^{\mathrm{untw}}=48\cdot44633720488583708.
\tag{15}
\]

Thus (11) gives \(175205544\) or \(175220472\), each twenty-four times an odd integer, in every anisotropic flux. Their number is even. More precisely, if \(N_+(c)\) counts the larger values,

\[
\dim(W_c)_6
=2142418604476683264+14928N_+(c),
\qquad 0\le N_+(c)\le120,
\qquad 48\mid\dim(W_c)_6.
\tag{16}
\]

No numerical reference ground character or realizability of an arbitrary count \(N_+\) is asserted. The exact computation is retained as a stronger example; the all-parameter theorem is the independent symbolic argument above.

## Distinct actual characters at six

The independently reviewed [relative-choice calculation](../msg/2026-10-06-square-coherent-character-variation.md) also gives at least two different critical dimensions, and hence two different characters, among the actual coherent extensions at \(n=6\). To see this, fix one anisotropic \(v\) and average over the \(2^{28}\) alternating bicharacters relative to any coherent reference. The restrictions \(\gamma_c(v,-)|_H\) run uniformly over all characters of \(H/\langle v\rangle\). Indeed, any such linear character extends to a linear functional \(\psi\) on \(A\) with \(\psi(v)=0\); choosing \(e\in A^*\) with \(e(v)=1\), the alternating form \(e\otimes\psi+\psi\otimes e\) has contraction \(\psi\) at \(v\). This proves surjectivity, and equal fibers follow from linearity.

Thus the corrected quadratic form in (11) runs uniformly over all 64 quadratic refinements of the fixed nondegenerate six-dimensional polarization. Their Gauss sums are \(\pm8\). Summing those Gauss sums over all linear perturbations gives 64, since every nonzero vector has zero character sum. Hence 36 refinements have sum \(+8\) and 28 have sum \(-8\). The larger sector dimension obtained from (11) and (15) corresponds to the negative sum. Linearity of expectation gives

\[
\mathbb E_c N_+(c)=120\cdot\frac{28}{64}=\frac{105}{2}.
\tag{17}
\]

Every actual count \(N_+(c)\) is an integer, so this nonintegral mean rules out a constant count. Equation (16) then gives at least two distinct actual weight-six dimensions and therefore distinct VOA characters. This does not assert that the \(2^{28}\) choices give pairwise distinct VOAs, determine the attainable counts, or assume independent choices at different fluxes.

## Review

The actual Spin and physical-extension sources, including their explicit coherent centralizer and self-insertion normalization, were read in full. The [complete author review](../msg/geometry-extraspecial-sixteen-character-author-review-2026-10-06.md), [independent full symbolic review](../msg/triangle-extraspecial-sixteen-all-even-parity-review-2026-10-06.md), [independent actual Fock review](../msg/nodal-extraspecial-sixteen-all-even-fock-2026-10-06.md), and [research-lead review](../msg/root-extraspecial-sixteen-character-review-2026-10-06.md) pass all seventeen formulas and the complete theorem, including both parameter classes and the distinct-character corollary. The separate untwisted, bounded weight-six, finite-arithmetic, and coherent-choice sources also have complete saved-file gates. The author read every saved review in full. The only requested correction was the local reference identifying the larger weight-six value; it was made and checked without changing any mathematics. Only status and source-link prose changed after the completed gates. This theorem is frozen within its stated actual-family scope.
