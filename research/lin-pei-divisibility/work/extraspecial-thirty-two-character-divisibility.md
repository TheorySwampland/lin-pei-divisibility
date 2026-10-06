# Critical divisor for the thirty-two-dimensional Pauli extension

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this theorem. The Markdown style skill is applied. The actual action, anomaly, extension, and current algebra are supplied by the reviewed [physical construction](../msg/fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md) and its [family theorem](extraspecial-thirty-two-unframed-orbifold.md). The remaining character argument uses actual coherent ground characters, the proved reciprocal identity, and an exact finite binary certificate.

## Result

Let \(n>0\) be even. Take \(3n/2\) copies of the real thirty-two-dimensional Pauli representation of \(G=2_+^{1+10}\) on \(48n\) real fermions, with the canonical positive-volume Spin lift. It induces the actual quotient action

\[
A=G/\langle t\rangle\cong\mathbb F_2^{10}
\quad\text{on}\quad V=V_{D_{24n}^+}.
\tag{1}
\]

Its full anomaly vanishes. Every one of the \(2^{45}\) coherent relative choices gives an actual strongly rational holomorphic magnetic extension \(W_c\) of central charge \(24n\). Then

\[
\boxed{6\mid\dim(W_c)_n\qquad(n>0\text{ even}).}
\tag{2}
\]

Since \(12/\gcd(12,n)\) divides six for even \(n\), every extension in this actual family satisfies Lin–Pei. The family is unframed for \(n\ge4\), as proved separately. The coherent-choice count is not asserted to count pairwise nonisomorphic VOAs.

## Integral coefficient and untwisted contribution

Put

\[
f(x)=\prod_{j\ge0}(1+x^{2j+1}),\qquad
D_m=[x^m]f(x)^{24m},\qquad
A_n=[x^{n/2}]f(x)^{12n}.
\tag{3}
\]

Both \(D_m\) and \(A_n\) belong to \(24\mathbb Z\). Indeed, the integral unit \(f\) has \(xf'/f\in\mathbb Z[[x]]\), and

\[
m[x^m]f^{24m}
=24m[x^m](xf'/f)f^{24m}.
\tag{4}
\]

Cancel \(m>0\), and apply this once with \(m=n/2\) to obtain the second assertion.

The seed spinor summand begins at weight \(3n>n\). The untwisted critical invariant space is therefore precisely the \(G\)-invariant part of the Neveu–Schwarz exterior Fock space. In half-energy units its degree is \(2n\). The identity and central parity have the same coefficient \(D_{2n}\), since that degree has even fermion parity. Each noncentral singular lift has equally many eigenvalues \(1,-1\), and each anisotropic lift has equally many \(i,-i\), all with multiplicity \(24n\). Their products are \(f(-x^2)^{24n}\) and \(f(x^2)^{24n}\), respectively. Since \(n\) is even, both critical coefficients are \(D_n\). Averaging over the \(2048\) elements gives

\[
d_n^{\mathrm{untw}}
=\frac{D_{2n}+1023D_n}{1024}
=D_n+\frac{D_{2n}-D_n}{1024}.
\tag{5}
\]

The proved [level-two replication identity](../msg/root-pauli-untwisted-replication-2026-10-06.md) implies

\[
D_{2n}-D_n\in4096\mathbb Z,
\qquad d_n^{\mathrm{untw}}\in4\mathbb Z
\quad(n>0\text{ even}).
\tag{6}
\]

For completeness, its divisibility estimate applies to both even residue classes. With \(t=\Delta(\tau)/\Delta(2\tau)\), \(C_m=\operatorname{CT}t^m=(-1)^mD_m\) for \(m>0\), \(C_0=1\), and negative-power constant coefficients zero, the exact identity is

\[
D_{2n}-D_n
=\frac12\sum_{l=1}^{n}c_{n,l}
\operatorname{CT}\left((-48-4096/t)^{2l}t^{n-l}\right),
\qquad
c_{n,l}=\frac{2n}{n+l}\binom{n+l}{2l}\in\mathbb Z,
\quad c_{n,1}=n^2.
\tag{7}
\]

For \(l\ge2\), every summand has a factor \(2^{8l-1}\), hence \(2^{15}\). For \(l=1\), the constant-in-\(1/t\) term is \((n^2/2)48^2C_{n-1}\). Its factors have valuations at least \(1,8,3\), because \(n\) is even and \(n-1>0\). Every term containing \(4096/t\) has still larger valuation even if its remaining constant coefficient is only integral. This proves (6) for all positive even \(n\), and uses neither an external complex structure nor a numerical truncation.

## Actual ground character and Fock trace

Write \(q(x,z)=x\cdot z\) on \(A\), with polarization \(B\). There are \(496\) anisotropic labels and \(527\) nonzero singular labels. The actual minima are \(3n/4\) and \(3n/2\), respectively, so singular fluxes do not contribute at weight \(n\).

Fix \(q(v)=1\), put \(N=24n\), and write \(u=(1/4)^N\), \(s=(1/2)^N\). The actual positive quarter-angle module has charge set

\[
(D_N+u)\cup(s+D_N+u),
\qquad \Omega_+:u,\quad\Omega_-:-u,
\qquad \rho=\frac N{32}=\frac{3n}{4}.
\tag{8}
\]

Each displayed ground line is one-dimensional and is the unique minimum in its coset. The real lift of \(v\) is a complex structure, with associated current giving ground charges \(\pm6n\). The subgroup \(H_v=v^\perp\), of order \(512\), preserves the two lines; every outside label reverses that current and exchanges them.

The physical construction supplies commuting ordinary linear operators \(T_v(w)\) on the actual module, implementing the action and normalized by \(T_v(v)=e^{2\pi iL_0}\). Commutativity with an outside operator forces the two ground characters on \(H_v\) to agree. Denote their common character by \(\lambda_v\). Then

\[
T_v(w)\Omega_\pm=\lambda_v(w)\Omega_\pm\quad(w\in H_v),
\qquad \lambda_v(v)=(-1)^{n/2}.
\tag{9}
\]

No numerical ground phase away from \(v\) is chosen.

Each branch in (8) is an irreducible shifted module for \(V_{D_N}\). Its even quarter-twisted fermion Fock model has creation spaces \(S\) at energies \(j+1/4\) and \(S^*\) at energies \(j+3/4\), with \(\dim S=N\); the other branch interchanges the two. Exterior second quantization implements each commuting Pauli lift on the bilinear currents generating \(V_{D_N}\). Irreducibility therefore identifies the actual insertion with this excitation action times its ground scalar. Even creation parity removes the sign of the chosen real lift.

The excess energy from \(\rho\) to \(n\) is \(n/4\), hence degree \(n\) in quarter-units. Every creation degree is odd; because \(n\) is even, every contributing occupation already has even creation number. The dimension in either branch is consequently \(D_n\), without another parity factor.

For \(w\in H_v\setminus\{0,v\}\), both its real Pauli trace and the trace of its product with the lift of \(v\) vanish. Its complex trace on \(S\) is zero. With \(\sigma=(-1)^{q(w)}\), its eigenvalues on both \(S\) and \(S^*\) are equally \(\pm1\) or equally \(\pm i\), of multiplicity \(12n\). The excitation trace is thus

\[
[x^n]\prod_{j\ge0}(1-\sigma x^{2(2j+1)})^{12n}
=(-\sigma)^{n/2}A_n.
\tag{10}
\]

An outside insertion has zero critical trace. At most \(n\) creation operators occur at this excess, and each changes the current charge by one in absolute value. The two branches have charges in \([5n,7n]\) and \([-7n,-5n]\). Reversing current charge has no fixed charge block. Finally, the identity and self-insertion have trace \(2D_n\), since the critical weight is integral. Hence

\[
\operatorname{Tr}_{(M_v)_n}T_v(w)=
\begin{cases}
2D_n,&w=0\text{ or }v,\\
2A_n(-(-1)^{q(w)})^{n/2}\lambda_v(w),
&w\in H_v\setminus\{0,v\},\\
0,&w\notin H_v.
\end{cases}
\tag{11}
\]

## Coherent projection and reciprocal sign

Fix any coherent magnetic extension. Relative to one coherent trivialization it selects \(\chi_v(w)=\gamma_c(v,w)\), where \(\gamma_c\) is an alternating bicharacter. In particular \(\chi_v(v)=1\). The actual eigenspace multiplicity is

\[
d_v(c)=\frac1{1024}\sum_{w\in A}\chi_v(w)^{-1}
\operatorname{Tr}_{(M_v)_n}T_v(w).
\tag{12}
\]

Suppose first \(n\equiv2\pmod4\), and write \(\lambda_v\chi_v^{-1}=(-1)^{\ell_v}\) on \(H_v\). Then \(\ell_v(v)=1\). The proved [actual reciprocal-character identity](../msg/modular-extraspecial-thirty-two-ground-reciprocity-review-2026-10-06.md) gives \(\lambda_v(w)=\lambda_w(v)\) for perpendicular anisotropic labels. The relative bicharacter is symmetric, so the corrected family satisfies the same identity. That source obtains equality by comparing the same nonzero lattice theta function under the actual normalized Zhu transformation; it does not compare leading coefficients at different cusps or posit a physical reference phase.

The [finite classification](extraspecial-thirty-two-finite-phase.md) now applies. With \(P(x,z)=(x,0)\), there is one alternating form \(\beta\), unique modulo \(B\), such that \(\ell_v(w)=B((P+T)v,w)\) on every \(H_v\), where \(\beta(v,w)=B(Tv,w)\). Its exact binary certificate and independent reconstruction prove that the reciprocal solution space and the alternating image both have dimension \(44\).

The corrected quadratic form \(q|_{H_v}+\ell_v\) descends to the nonsingular eight-dimensional quotient. Its Gauss sum on \(H_v\) is \(\pm32\), with terms one at both \(0,v\). If \(N_+(c)\) counts the negative sums, the finite theorem gives

\[
d_v(c)=\frac{D_n+A_n}{256}\pm\frac{A_n}{16},
\qquad
N_+(c)\equiv0\pmod2.
\tag{13}
\]

The larger multiplicity corresponds to the negative Gauss sum. The absolute parity follows because its indicator is \(q((P+T)v)\), whose anisotropic sum is the full sum of the degree-at-most-four Boolean polynomial \(q(v)q((P+T)v)\) on ten coordinates. Every reduced monomial omits a coordinate, so that sum vanishes.

Set \(d_{\mathrm{low}}=(D_n-15A_n)/256\). The two values in (13) differ by \(A_n/8\in3\mathbb Z\). At least one occurs as an actual eigenspace dimension, so both are integral, including \(d_{\mathrm{low}}\). Therefore

\[
\sum_{q(v)=1}d_v(c)
=496d_{\mathrm{low}}+\frac{A_n}{8}N_+(c)
\in2\mathbb Z
\qquad(n\equiv2\pmod4).
\tag{14}
\]

If instead \(4\mid n\), the excitation trace in (10) is \(A_n\) and the character \(\lambda_v\chi_v^{-1}\) has self-value one. Its sum on \(H_v\) is \(512\) when trivial and zero otherwise. Equations (11)–(12) give

\[
d_v(c)=\frac{D_n-A_n}{256}
+A_n\mathbf1_{\lambda_v=\chi_v|_{H_v}}.
\tag{15}
\]

The first term is integral because the left side and the second term are integral. All \(496\) sector dimensions have the same parity, because \(A_n\) is even. Their total is even. Combined with (6), the absence of singular fluxes, and (14), this proves \(2\mid\dim(W_c)_n\) for every positive even \(n\).

## Factor three and exact rank-forty-eight example

The physical current algebra is \(A_1\) at level \(64\) for \(n=2\), \(D_{3n/4}\) at level \(32\) for \(4\mid n\), and \(B_{(3n-2)/4}\) at level \(32\) for \(n\equiv2\pmod4\), \(n\ge6\). The [affine-level criterion](voa-route.md#affine-level-criterion) gives \(24\mid64\dim(W_c)_2\) or \(24\mid32\dim(W_c)_n\), respectively. Thus three divides every critical dimension. The proved evenness supplies the other factor in (2).

At \(n=2\), one has \(D_2=1128\), \(A_2=24\), \(D_4=3331176\), and \(d_2^{\mathrm{untw}}=4380\). Each anisotropic multiplicity is \(3\) or \(6\), so

\[
\dim(W_c)_2=5868+3N_+(c),
\qquad 0\le N_+(c)\le496,
\qquad N_+(c)\equiv0\pmod2.
\tag{16}
\]

This is an exact formula for every actual coherent choice. It does not claim arbitrary even counts are realizable, choose individual flux signs independently, or identify the algebraic origin \(P\) with a numerical physical trivialization.

## Review

The author read the complete physical construction and reciprocal-character proof, checked the actual modular normalization against its primary source, read both complete finite certificates and their reviews, and verified the level-two constant-coefficient argument. The [complete author review](../msg/2026-10-06-arithmetic-thirty-two-character-author-review.md), [independent whole-file review](../msg/2026-10-06-square-thirty-two-character-review.md), and [research-lead whole review](../msg/root-extraspecial-thirty-two-character-review-2026-10-06.md) pass all sixteen equations without correction, including both even residue classes, the actual Fock normalization, absolute sign parity, and integrality of the two candidate sector dimensions. The author read every saved review in full. Only this review-status paragraph changed after the completed mathematical gates. The theorem is frozen within its stated actual-family scope. No frozen real-sixteen or balanced result is modified.
