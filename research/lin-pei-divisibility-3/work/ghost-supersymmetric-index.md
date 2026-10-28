# Ghost supersymmetry preserving the critical index

Every target VOA admits an explicit algebraic \(N=1\) string completion whose relative BRST complex retains the original critical Euler index \(D=\dim V_n\). The completion works without a unitary structure on \(V\). Its added ghost quartet is contractible, including for the relative complex in a specified Neveu–Schwarz picture, and contributes no new eta multiplier. Thus it supplies genuine supersymmetry and an exact index comparison, but does not cancel the Lin–Pei phase.

A related construction gives an algebraic \(N=2\) algebra of central charge \(6n\), the central charge appropriate to Jacobi index \(n\). An integral weak Jacobi genus with value \(D\) would prove the target by a short modular argument. The actual ghost construction has two explicit obstacles to that inference: nonpositive commuting-ghost weights, and the zero-mode removal that distinguishes the relative Euler index from an ordinary elliptic genus.

Research date: 2026-10-28. [ENTRY.md](../ENTRY.md) was reread in full. The positive construction and relative maps are detailed in the accompanying [ghost supersymmetry map](ghost-supersymmetry-map.md). The conclusions below are author derivations and have not received an independent proof review.

## Critical matter and the original observable

Use the [shifted lattice construction](brst-denominator.md#critical-brst-construction-at-general-charge). For \(n\ge2\), let

\[
U=\mathbb Ze\oplus\mathbb Zf,\quad e^2=f^2=0,\quad e\cdot f=1,
\qquad Q=e+(n-1)f.
\]

The conformal vector of \(V_U\) is shifted by \(Q(-2)\mathbf1\). Its central charge and momentum ground-state weight are

\[
c_{U,Q}=26-24n,\qquad
h_Q(\alpha)=\frac{\alpha^2}{2}-(Q,\alpha).
\tag{1}
\]

Thus the matter algebra \(M=V\otimes V_{U,Q}\) has central charge 26. For \(n=1\), take \(Q=0\) instead. This is a conformal vertex algebra with additive lattice momentum; it is not a positive-energy VOA on the full sum over \(U\). Every fixed momentum sector is bounded below with finite-dimensional energy spaces.

Let \(C_{\mathrm{bos,rel}}(\alpha)\) be the bosonic BRST complex at total conformal weight zero and in \(\ker b_0\), using the standard spin-\((2,-1)\) ghosts. The sign convention is

\[
I_{\mathrm{bos}}(\alpha)
=\sum_g(-1)^{g+1}
\dim H^g(C_{\mathrm{bos,rel}}(\alpha)).
\]

The inherited oscillator calculation is

\[
\boxed{
I_{\mathrm{bos}}(\alpha)
=\dim V_{\,n-(\alpha-Q)^2/2},
\qquad I_{\mathrm{bos}}(Q)=D.
}
\tag{2}
\]

These are finite-complex Euler characteristics. Neither no-ghost positivity nor an infinite-dimensional regularized index is needed for (2).

## Actual \(N=1\) completion

Add anticommuting fields \((b_1,c_1)\) of weights \((3/2,-1/2)\), with \(b_1(z)c_1(w)\sim(z-w)^{-1}\). The Berkovits–Vafa fields are

\[
\begin{aligned}
T_1&=T_M-\frac32:b_1\partial c_1:
-\frac12:\partial b_1c_1:
+\frac12\partial^2(:c_1\partial c_1:),\\
G_1&=b_1+:c_1(T_M+\partial c_1b_1):
+\frac52\partial^2c_1.
\end{aligned}
\tag{3}
\]

They satisfy the \(N=1\) superconformal OPE at central charge 15. The construction is algebraic in \(T_M\), so it applies to the actual nonunitary shifted-lattice matter above. The original source is [Berkovits–Vafa, arXiv:hep-th/9310170v1, equations (1)–(2)](https://arxiv.org/pdf/hep-th/9310170v1).

The improvement in \(T_1\) does not change \(L_0\): if \(A=:c_1\partial c_1:\) has weight zero, the contribution of \(\partial^2 A\) to the mode \(L_m\) is proportional to \(m(m+1)A_m\). In particular its \(m=0\) contribution vanishes.

After adding reparametrization ghosts \((b,c)\) and commuting superghosts \((\beta,\gamma)\) of weights \((3/2,-1/2)\), the total central charge is zero. In the conventions of [Ishikawa–Kato, arXiv:hep-th/9311139v1, equations (8)–(12)](https://arxiv.org/pdf/hep-th/9311139v1), a ghost-only, weight-zero similarity satisfies

\[
e^R Q_1e^{-R}=Q_{\mathrm{bos}}+Q_{\mathrm{top}},
\qquad
Q_{\mathrm{top}}=-\frac12\operatorname{Res}:b_1\gamma:.
\tag{4}
\]

The full current \(R\), its mode conventions and the physical-field map are recorded in [ghost-supersymmetry-map.md](ghost-supersymmetry-map.md). Because \(R\) contains only ghost fields, it preserves every original lattice momentum. It also preserves total \(L_0\).

### Relative deformation retract

The relative condition is not simply dropped when applying (4). The accompanying calculation gives the explicit transformed antighost

\[
e^R b(z)e^{-R}=b(z)+B_{\mathrm{top}}(z),
\qquad
B_{\mathrm{top}}=3:\beta\partial c_1:+:\partial\beta c_1:,
\tag{5}
\]

with

\[
\{Q_{\mathrm{top}},B_{\mathrm{top},0}\}
=L_{0,\mathrm{top}}.
\tag{6}
\]

Use the Neveu–Schwarz picture \(-1\) Fock module for \(\beta\gamma\), and the matching quartet vacuum

\[
\Omega_{\mathrm{top}}
=c_{1,1/2}|0\rangle_{b_1c_1}\otimes|-1\rangle_{\beta\gamma}.
\tag{7}
\]

Its total quartet energy is zero; all creation modes in the corresponding quartet polarization have strictly positive energy. The zero-energy quartet space is one-dimensional.

Let \(i(x)=x\otimes\Omega_{\mathrm{top}}\) and let \(p\) project onto this quartet vacuum. On positive quartet energy set

\[
h=\frac{B_{\mathrm{top},0}}{L_{0,\mathrm{top}}},
\qquad h=0\text{ on the quartet vacuum}.
\tag{8}
\]

Equations (5)–(6) make \(h\) a contraction of the transformed relative complex
\(\ker(b_0+B_{\mathrm{top},0})\) at total \(L_0=0\). In particular it preserves the relative kernel; the antighost identities imply \(B_{\mathrm{top},0}^2=0\).

The maps

\[
\boxed{
\mathcal I=e^{-R}i,\qquad
\mathcal P=pe^R,\qquad
\mathcal H=e^{-R}he^R
}
\tag{9}
\]

give a relative deformation retract at each fixed momentum. The exponential is locally finite in the stated Fock domain: \(R\) raises the \(b_1c_1\) charge while preserving the finite-dimensional fixed-momentum, fixed-total-energy space.

Consequently the \(N=1\) relative Euler observable, with its quartet vacuum assigned even total cohomological parity, is exactly

\[
\boxed{
I_1(\alpha)=I_{\mathrm{bos}}(\alpha),
\qquad I_1(Q)=D.
}
\tag{10}
\]

This is a positive universal construction of the desired integer as a supersymmetric BRST observable. The parity and ghost-number normalization in (10) match the original bosonic relative index; the sign is not inferred from bare matter fermion parity.

## What happens to the determinant multiplier

The quartet contains a fermionic and a bosonic first-order system of the same spins. In the matched picture, their nonzero-mode factors cancel mode by mode:

\[
\prod_{r>0}(1-q^r)^2
\prod_{r>0}(1-q^r)^{-2}=1.
\tag{11}
\]

The chosen vacuum removes the remaining zero-mode ambiguity in the relative complex. More invariantly, (8) contracts every positive-energy quartet and leaves its one-dimensional vacuum. Therefore every momentum Euler coefficient is unchanged, not merely the coefficient \(D\).

It follows that feeding these retained coefficients into the scalar Borcherds product of [brst-denominator.md](brst-denominator.md#scalar-product) gives the same product. In particular its \(2n\)-th power retains the multiplier

\[
\boxed{\chi_\eta^{\,nD}.}
\tag{12}
\]

Thus this supersymmetric completion does not supply the inverse character required to cancel the phase. This statement concerns the specified index and its automorphic product; it does not identify arbitrary superstring amplitudes with that product.

The known higher-genus amplitude reduction gives a compatible global check of the normalization. [Ohmori–Tachikawa, arXiv:1303.7299v3, §4, equations (4.11)–(4.13)](https://arxiv.org/pdf/1303.7299v3), cancels the paired ghost zero-mode determinants and localizes the supermoduli integrand onto the reduced bosonic moduli space. With the bosonic-equivalence spin phases, the remaining spin sum is

\[
2^{-g}\bigl(
2^{g-1}(2^g+1)-2^{g-1}(2^g-1)
\bigr)=1.
\tag{13}
\]

Equation (13) restores the bosonic amplitude; it does not multiply the selected coefficient by a new divisor. The amplitude statement is used under its stated worldsheet and insertion hypotheses. It is not being promoted to a convergent path integral for the full indefinite lattice state space.

For the corresponding GSO choice, Berkovits–Vafa place the surviving physical classes in the NS sector and remove the Ramond physical classes; see their discussion after the genus-one spin sum. Hence (10) must not be called a Ramond Witten index of a unitary compact \(N=1\) theory. Other pictures need their own zero-mode domain. In particular, a Ramond \(\gamma_0\) polynomial sector has an infinite chain-level trace even when its algebraic quartet cohomology contracts.

## A hidden \(N=2\) algebra with the desired formal index

There is a second explicit positive construction. [Figueroa-O'Farrill, arXiv:hep-th/9507145v1, §§3–4](https://arxiv.org/pdf/hep-th/9507145v1), adds a contractible Koszul quartet to any critical bosonic BRST algebra and changes its currents to a twisted \(N=2\) algebra, preserving the BRST charge and cohomology. Denote the original reparametrization ghosts by \((\widetilde b,\widetilde c)\), and the new quartet by \((b,c;\beta,\gamma)\). Its conformal-weight parameter \(\lambda\) is arbitrary.

The resulting \(U(1)\) current is

\[
J=-:\widetilde b\widetilde c:
+(2-\lambda):bc:
+(\lambda-1):\beta\gamma:
+\partial(:\widetilde c c\beta:).
\tag{14}
\]

The derivative term has zero \(J_0\) contribution and no constant double contraction in \(J(z)J(w)\). A fermionic ghost-number current has level \(+1\), and the corresponding commuting current has level \(-1\). Hence

\[
J(z)J(w)\sim\frac{d}{(z-w)^2},
\qquad
d=1+(2-\lambda)^2-(\lambda-1)^2=4-2\lambda.
\tag{15}
\]

Untwisting gives central charge \(3d\). Choosing

\[
\boxed{\lambda=2-n}
\tag{16}
\]

therefore gives an actual algebraic \(N=2\) structure with central charge \(6n\), and formal Jacobi index \(n\). Its BRST cohomology still retains the original momentum-index information. No additional current in \(V_1\) is required.

This matching of the central charge does not furnish a weak Jacobi genus. The untwisted conformal operator is
\(L_0^{\mathrm{untw}}=L_0^{\mathrm{top}}+\frac12J_0\).
For the commuting quartet fields, (14) gives

\[
\boxed{
h_{\mathrm{untw}}(\beta)=\frac{3-n}{2},
\qquad
h_{\mathrm{untw}}(\gamma)=\frac{n-1}{2}.
}
\tag{17}
\]

At \(n=3\), the independent normal powers of \(\beta\) already give infinitely many states of weight zero. At \(n\ge4\), they have arbitrarily negative weights. This problem occurs inside one ghost factor before summing indefinite lattice momentum. At \(n=1\), the analogous zero-weight problem occurs for \(\gamma\). These statements concern the ordinary untwisted Fock character; a derived trace would require a separate construction and its modular/elliptic transformation law.

### The arithmetic that a weak Jacobi realization would supply

**Lemma.** Suppose an integral weak Jacobi form \(\phi(\tau,z)\) of weight zero and integral index \(n\) satisfies \(\phi(\tau,0)=D\). Then \(12\mid nD\).

**Proof.** Define

\[
M_2(\tau)
=\left.(2\pi i)^{-2}\partial_z^2\phi(\tau,z)\right|_{z=0}.
\]

The Jacobi transformation law shows that
\(M_2-(nD/6)E_2\) is a holomorphic modular form of weight two for \(SL_2(\mathbb Z)\). Weakness gives holomorphy at the cusp, so the form vanishes. Writing
\(\phi=\sum_{a\ge0,r\in\mathbb Z}c(a,r)q^ay^r\), one obtains

\[
\sum_r r^2c(0,r)=\frac{nD}{6}.
\tag{18}
\]

The transformation by \(-I\) gives \(c(0,r)=c(0,-r)\). The left side is therefore an even integer, proving the assertion. ∎

The lemma uses ordinary Jacobi modularity and integer Fourier coefficients, not TMF. The construction (14)–(16) identifies a specific algebra at the appropriate index, but (17) prevents treating its ordinary character as the required weak Jacobi form.

### Relative zero-mode extraction is an additional issue

The desired observable is relative BRST Euler characteristic. The absolute bosonic ghost space contains the exterior zero mode \(\widetilde c_0\), which has conformal weight zero and \(J_0\)-charge one. Thus the chain-level flavored Euler trace has a factor

\[
1-y,\qquad y=e^{2\pi iz}.
\tag{19}
\]

The unflavored absolute Euler trace is zero, whereas removing this zero mode is part of obtaining (2). In the cohomology-preserving \(N=2\) construction, the correction to \(J_0\) acts only in the contractible Koszul factor, so this distinction remains.

Even if a relevant absolute flavored trace \(\Phi\) were a Jacobi form, the relative normalization \(R=\Phi/(1-y)\) would obey

\[
R(\tau,z+\tau)
=q^{-n}y^{-2n}
\frac{1-y}{1-qy}\,R(\tau,z),
\tag{20}
\]

rather than the ordinary index-\(n\) elliptic law. Possible vacuum-charge prefactors should be retained as well; they do not remove the displayed ratio. Consequently the existence of the \(N=2\) algebra and its chiral ring does not identify the relative integer \(D\) with the value at \(z=0\) of a weak Jacobi genus.

## Result and remaining construction

The universal ghost completion is now concrete: formulas (3)–(9) produce \(N=1\) supersymmetry and a relative BRST deformation retract preserving the actual critical index, without a unitarity assumption. The quartet is momentum neutral and contractible, so it preserves both the original affine momentum obstruction and the automorphic multiplier (12).

The hidden \(N=2\) completion provides a further specific target at central charge \(6n\). A construction of a weak Jacobi trace satisfying the hypotheses of the lemma, while retaining the relative index rather than the vanishing absolute index, would prove Lin–Pei directly. Such a construction must resolve both the commuting-ghost energy problem and the transformation correction (20). Neither ordinary supersymmetry, the similarity equivalence, nor the known spin-structure cancellation currently supplies it.
