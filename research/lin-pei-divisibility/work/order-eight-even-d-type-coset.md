# Even order-eight residue with a D-type fourvolution lattice

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation of the [paired D16 cusp gate](../msg/geometry-d16-pair-cusp-gate-2026-10-06.md). Lacia applies the Markdown style skill. The completed fixed-rank-eight, exceptional-factor, and component-degree results are read-only inputs. The new argument is an exact all-rank coset calculation, with no coefficient sampling.

## Result

Retain all actual hypotheses of the [ordinary even order-eight residue theorem](order-eight-even-fourth-residue.md), and the additional exchanged-factor isometry

\[
(P_F,\sigma)\cong(D_{16}^{+}\perp D_{16}^{+},\mathrm{swap}).
\tag{1}
\]

In particular the original lattice has rank \(24n\), the actual automorphism has order eight and type zero, its fixed lattice is nonzero with the stated full pairing content, and the ordinary scalar fourth-twisted defect is one. The fourvolution lattice \(J=A+2A^*\) is positive definite even unimodular of rank \(24m\), where \(m=n-4\) is odd and at least three. Its actual finite coupling has two exchanged orthogonal copies of \(D_{16}^{+}/2D_{16}^{+}\), as in the frozen cusp gate.

Suppose that \(J\) has an actual orthogonal decomposition into lattices

\[
J\cong\mathop{\perp}_{i=1}^{\ell}D_{8k_i}^{+},
\qquad k_i\ge1,\qquad \sum_i k_i=3m.
\tag{2}
\]

Then

\[
\boxed{12\mid\dim\bigl(V_L^{\operatorname{orb}(g)}\bigr)_n.}
\tag{3}
\]

Neither the coupling nor the fourvolution has to preserve the displayed decomposition. The case \(J=D_{24m}^{+}\) is included; the former sufficient inequality \(16+d_{\max}<24m\) does not cover this case. A more general mixed-component consequence is given below.

## Integral label

Let \(d=8k\), and write

\[
D_d=\{x\in\mathbb Z^d:\textstyle\sum_i x_i\in2\mathbb Z\},
\qquad X=D_d^{+}=D_d\cup(s+D_d),\qquad s=(1/2)^d.
\]

Thus \(2X=2D_d\cup(\mathbf1+2D_d)\). For a nonzero class \(a\in X/2X\), set
\(\beta_a=\theta^X_a/2\), with the same theta normalization \(q^{x^2/2}\) as in the frozen cusp gate. Antipodal pairing makes \(\beta_a\) integral.

For a representative \(a\in D_d\), let \(t\) be the number of its odd coordinates. This number is even; replacing \(a\) by a representative in the other parity pattern replaces \(t\) by \(d-t\). Put

\[
A=\sum_{r\in\mathbb Z}q^{2r^2},\qquad
T=\sum_{r\in\mathbb Z}q^{(2r+1)^2/2},\qquad
H=\sum_{r\in\mathbb Z}(-1)^r q^{2r^2}.
\tag{4}
\]

When \(0<t<d\), the parity condition defining each coset of \(2D_d\) cuts the unrestricted coordinate sum in half: its signed counterpart vanishes, because a coordinate with odd value pairs with its negative with opposite insertion sign. The two parity patterns in \(a+2X\) therefore give the exact identity

\[
\theta^X_a=
\frac{A^{d-t}T^t+A^tT^{d-t}}2.
\tag{5}
\]

Since \(A\equiv1\pmod2\) and \(T/2\) is integral in \(q^{1/2}\), division of (5) by two proves that \(\beta_a\) is zero modulo two unless \(t=2\) or \(t=d-2\). These are distinct cases because \(d\ge8\). In either exceptional case

\[
\beta_a\equiv (T/2)^2
\equiv\sum_{r\ge0}q^{(2r+1)^2}
\equiv B\pmod2.
\tag{6}
\]

The last equality follows directly from \(B=\vartheta_2(2\tau)^4/16\) by Frobenius in characteristic two. All formal power series here have exponents in \(\tfrac18\mathbb Z\), so each displayed Frobenius operation is legitimate before the final integral-exponent restriction.

For \(t=0\) or \(t=d\), the only two classes are zero and \(v=[2e_1]\). The nonzero one has

\[
\beta_v=\frac{A^d-H^d+T^d}{4}\equiv0\pmod2.
\tag{7}
\]

Indeed \((A-H)/4\) is integral, and \((A^d-H^d)/(A-H)\equiv d\equiv0\pmod2\); also \(T^d/4\) is even. This retains the exceptional zero-parity pattern rather than applying (5) outside its domain.

In the surviving cases in (6), the class is anisotropic: for an integral vector, \(a^2/2\equiv t/2\pmod2\). Consequently every nonzero singular integral class has even \(\beta_a\).

## Half-integral label

For \(a\in s+D_d\), write

\[
a_i=\epsilon_i/2+2u_i,\qquad \epsilon_i\in\{1,-1\},\quad u_i\in\mathbb Z.
\]

The number of negative \(\epsilon_i\) is even. Changing those coordinate signs preserves \(X\) and takes the coset of \(2D_d\) to one of the two sets

\[
\left\{(1/2)^d+2r:r\in\mathbb Z^d,
\ \sum_i r_i\equiv\delta\pmod2\right\},
\qquad
\delta=\sum_i u_i\equiv q_X(a)+k\pmod2.
\tag{8}
\]

Here \(q_X(a)=a^2/2\pmod2\), since
\(a^2/2=k+\sum_i\epsilon_i u_i+2\sum_i u_i^2\).
Negation exchanges the two \(2D_d\)-cosets comprising \(a+2X\): the coordinate vector \((-2a-\mathbf1)/2\) has even coordinate sum. Hence \(\beta_a\) is exactly the theta series of the set in (8), without a further factor one half.

Swap the first \(d/2\) coordinates with the last \(d/2\). This involution preserves norm and the parity condition in (8). Its fixed vectors have repeated halves, so their coordinate sum \(\sum_i r_i\) is even. Thus the \(\delta=1\) series is even coefficientwise. For \(\delta=0\), the fixed vectors give the entire reduction modulo two. With

\[
P(q)=\sum_{r\in\mathbb Z}q^{(2r+1/2)^2/2},
\]

their series is \(P(q^2)^{d/2}\equiv P(q)^d\pmod2\). Moreover

\[
P(q)^8\equiv\sum_{r\in\mathbb Z}q^{(4r+1)^2}
=\sum_{j\ge0}q^{(2j+1)^2}\equiv B\pmod2.
\tag{9}
\]

The middle equality is exact: among an odd positive integer and its negative, exactly one is one modulo four. Therefore

\[
\boxed{
\beta_a\equiv
\begin{cases}
B^k,&q_X(a)\equiv k\pmod2,\\
0,&q_X(a)\not\equiv k\pmod2
\end{cases}
\pmod2
\qquad(a\text{ half integral}).}
\tag{10}
\]

This is a whole-series identity; it is not inferred from the lowest vector norm or a finite theta expansion.

## Homogeneous consequence

The [integral coset basis and saturation theorem](order-eight-even-component-degree.md#integral-coset-polynomial) places \(\beta_a\) in the integral homogeneous basis \(C^{2k-j}B^j\), of weight \(4k\), with \(C\equiv1\pmod2\). Consequently (6) and (10) lift uniquely to the homogeneous polynomial reductions \(C^{2k-1}B\) and \(C^kB^k\), respectively. The zero reduction is also a zero polynomial reduction by saturation. In particular

\[
\boxed{\deg_B(\theta^X_a/2\bmod2)\le k=d/8
\quad(a\ne0),}
\qquad
\boxed{k\text{ odd},\ q_X(a)=0,\ a\ne0
\ \Longrightarrow\ 4\mid\theta^X_a.}
\tag{11}
\]

The zero coset has the separate homogeneous reduction
\(\theta^X_0\equiv C^{2k}\pmod2\), as in the same saturation theorem. Neither assertion in (11) uses a fourvolution.

## Critical coefficient and actual return

For the actual finite \(D_{16}^{+}\) coupling, let \(S\) be its half-integral singular class set in the first factor, and write

\[
\beta_S=\frac12\sum_{a\in S}\vartheta_{J,f(a,0)}
=\sum_{j\text{ even}}b_{S,j}C^{6m-j}B^j.
\]

All labels in this sum are nonzero and singular. For an orthogonal decomposition (2), a label with \(s\) nonzero component labels satisfies the exact identity

\[
\frac{\vartheta_{J,b}}2
=2^{s-1}
\prod_{b_i\ne0}\frac{\theta^{D_{8k_i}^{+}}_{b_i}}2
\prod_{b_i=0}\theta^{D_{8k_i}^{+}}_0.
\tag{12}
\]

All terms with \(s\ge2\) vanish modulo two, also in the fixed homogeneous basis. For \(s=1\), (11) bounds the \(B\)-degree by \(k_i\le3m\); the zero components contribute only powers of \(C\). Since \(m\ge3\), one has \(3m<4m-2\). Hence

\[
b_{S,4m-2}\equiv0\pmod2.
\tag{13}
\]

For the particular indecomposable case \(J=D_{24m}^{+}\), \(k=3m\) is odd, and the second assertion in (11) gives the stronger whole-series statement \(\beta_S\equiv0\pmod2\) for every finite coupling.

The frozen [root cusp closure and critical reduction](../msg/geometry-d16-pair-cusp-gate-2026-10-06.md#root-closure-and-the-singular-gate) give
\(\mathcal D/8\equiv b_{S,4m-2}\pmod2\); thus (13) proves \(16\mid\mathcal D\). The same actual completed-companion and dual-theta return used in the [component theorem](order-eight-even-component-degree.md#return-to-the-actual-orbifold) gives \(48\mid C_{L_c}+C_J\), then twelve-divisibility for the actual companion orbifold, and equality with the original critical dimension modulo twelve. This proves (3). No replacement of the original graph lattice by a neighboring graph is needed in this argument.

## Mixed component and remaining scope

The same proof applies when some components of \(J\) are arbitrary positive definite even unimodular lattices, provided that each such component has rank at most \(24m-16\); the remaining components may be any \(D_{8k}^{+}\). Indeed a surviving single nonzero component label is singular. For an arbitrary rank-\(8k\) component, the sharper even-parity estimate in the [universal cusp proof](order-eight-even-component-degree.md#universal-cusp-degree-bound) is

\[
\deg_B(\theta_a/2\bmod2)
\le2\left\lfloor\frac{2k}{3}\right\rfloor
\le4m-4
\qquad(k\le3m-2,\ q(a)=0,\ a\ne0).
\tag{14}
\]

This is again below the target \(4m-2\). The D-type component bound is unchanged. Therefore the new criterion closes every such actual mixed decomposition, including the rank-complement-sixteen boundary omitted by the simpler strict inequality in the previous theorem.

An arbitrary indecomposable \(J\) is not assumed to be D-type, and no decomposition theorem is asserted. This coset calculation does not establish the unrestricted singular parity or control the general neighbor cross-label correction. The subsequently completed [Boolean moment theorem](order-eight-even-d16-pair.md) closes the unrestricted paired D16 branch by a separate argument. The present result retains an independent actual-lattice mechanism and a family outside the former component bound.

## Review

The complete [author read](../msg/geometry-d-type-coset-author-review-2026-10-07.md) and [independent whole-file proof and review](../msg/triangle-d-type-coset-parity-review-2026-10-07.md) pass all fourteen numbered displays, the mixed-component boundary, and the entire actual-return chain without a mathematical correction. The separate [half-integral coset proof](../msg/2026-10-07-ddplus-half-integral-coset-parity-review.md) also passes its full independent read. The author read every saved review in full. Only review status and the scope link to the subsequent Boolean closure changed after the independent gate; no coset or divisibility formula changed. Final saved-file review: **PASS**.
