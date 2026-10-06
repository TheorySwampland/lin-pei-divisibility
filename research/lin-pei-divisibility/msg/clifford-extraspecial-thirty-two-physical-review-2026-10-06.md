# Thirty-two-dimensional Pauli physical review

**Verdict: PASS, with no correction requested.** Lacia read the entire saved [physical main proof](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md), including all thirty numbered displays and its final scope statement. This review covers the actual Spin signs, complete quotient anomaly, actual extension, centralizer normalization, current level, and divisor boundary for every positive even $n$.

The separately established [Spin and current constituent](clifford-extraspecial-thirty-two-spin-current-gate-2026-10-06.md), its [independent whole-file review](fermion-extraspecial-thirty-two-spin-current-review-2026-10-06.md), and the entire [rank-ten detector review](walsh-review-extraspecial-thirty-two-detector-2026-10-06.md) agree with the main proof. The existing exact checker was not rerun for this final review. The arguments below independently check the mathematical dependencies.

## Ordered Spin sign

The main proof uses most-significant-bit-first tensor labels. Its paired-basis inversion counts $120,56,24,8,0$ are the reverse of the constituent's $0,8,24,56,120$, exactly as required by their opposite tensor-position convention. All are even. Each generator has sixteen negative directions and square $(-1)^{136}=1$; distinct-position lifts commute because their common negative eigenspace has dimension eight. The same-position product is the positive sixteen-plane quarter word, with square $+\omega_{32}$. This verifies the extraspecial presentation with the required central element, before repetition.

The analytic argument for all anisotropic labels also passes. Ordered hyperplanes have affine four-variable parametrizations. Translations and transvections induce respectively eight and four transpositions, so every affine change preserves the blade orientation. The ambient five-variable transvections have eight transpositions. Clifford multiplication of the two base hyperplanes has exponent $120+8$, hence positive sign. Covariance and the equal-label square give $D_zD_{z'}=D_{z+z'}$ for every pair.

The negative-space Walsh change of basis is the four-variable Walsh matrix of positive determinant, so it identifies the specified $X$ and $Z$ lifts with their exact scalar signs. Consequently the actual word $C_xD_z$ is Spin-conjugate to the positive coordinate quarter word whenever $x\cdot z=1$. The scalar calculation $2^{-40}2^{32}=2^{-8}$ agrees with that branch. Reversal of tensor significance is an ambient linear permutation and preserves the ordered hyperplane orientations, so the two independently chosen conventions specify the same lifts after relabeling.

All repeated block lifts are even and commute. Their positive volumes multiply to $\omega_{48n}$ for $k=3n/2$ blocks, including odd $k$. The $1024$ character modifications kill the central commutator and preserve positive parity. The semispin kernel and nontrivial adjoint action of every nonscalar Pauli label then give the stated faithful actual quotient actions.

## Twisted minimum and complete anomaly

For an anisotropic label, the actual chart is the positive uniform quarter shift, with the character modification represented by $e_1$. In the two integer parity classes of the shifted lattice, an odd coordinate correction costs exactly $1/2$ in squared norm. This gives $\rho=(3n+\ell(v))/4$. A nonzero singular label has $24n$ negative real eigenvalues. Either Spin sign admits a half-coordinate chart; reversing a half-coordinate repairs either old-label parity without changing norm. Thus its minimum is $3n/2$ for both signs. These are actual lattice minima, and the inverse convention in Li's construction causes no change for the quotient involutions.

Since $n$ is even, the cyclic type is exactly $\ell q$. The $496$ anisotropic and $527$ nonzero singular labels sum to all $1023$ nonzero quotient elements.

The rank-ten integral detector is complete. Split integral Künneth gives elementary two-torsion $H_3$ of rank $10+45+120=175$; universal coefficients give the same rank for $H^4$. The square, pair, and triple-Bockstein classes restrict to the respective squarefree line functions of degrees one, two, and three. Values on supports of sizes one through three isolate their coefficients, proving independence and detection, including type III. This argument does not infer the full class merely from selected cyclic tests.

Boolean expansion of $\ell q$ is exactly the main formula (19). Each cubic support has one complete hyperbolic pair and one additional coordinate, so no two displayed coefficients cancel. For each coordinate of $\ell$, choosing any different hyperbolic pair detects that coefficient. Hence only the canonical character has zero anomaly, all $1024$ classes are distinct in the fixed quotient coordinates, and every noncanonical class has nonzero type III.

## Actual extension

The source hypotheses are satisfied. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) applies to the lattice seed and its solvable quotient action. [Gannon–Riesen, Theorem 3.1 and the following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) supply the actual twisted category, its center, and the multiplicities under restriction. After coherent trivialization, every character is one-dimensional and occurs once in its twisted sector.

The positivity table checks all $1048576$ simple fixed-point modules: $1+1023+507904+539648=1048576$. Nonvacuum electric summands exclude the unique seed vacuum. Every nonidentity flux has the positive lower bound calculated above. Thus the positivity hypothesis needed in [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) holds before any extension is used. Its self-braiding calculation identifies the actual conformal twist with the double's $\chi(v)$. The same source's Theorem 4.2 then gives the claimed actual strongly rational holomorphic extension for every isotropic self-orthogonal magnetic graph.

The coherent-choice count is also correct: $H^2(A,U(1))$ consists of the alternating commutators and has rank $\binom{10}{2}=45$. Each graph $H_b$ has order $1024$, self-twist one, and trivial mutual pairing. Nondegeneracy gives $H_b^\perp=H_b$. The result counts coherent classes, as stated; it does not assert $2^{45}$ distinct VOA isomorphism classes.

## Actual centralizer normalization

The cochain calculation in (22) passes with its stated convention. Namely, for $\omega=\delta\mu$,

$$
\begin{aligned}
\theta_v(h,j)
&=\frac{\mu(v,h+j)\mu(j,v)\mu(h,v)}
{\mu(v,h)\mu(h+j,v)\mu(v,j)}\\
&=\frac{r_v(h)r_v(j)}{r_v(h+j)},\qquad
r_v(h)=\frac{\mu(h,v)}{\mu(v,h)}.
\end{aligned}
$$

This is the multiplier in Gannon–Riesen's equation (3.1), so rescaling the coherently chosen actual projective intertwiners by $r_v(h)^{-1}$ makes their multiplication genuine and preserves covariance with the actual seed action. In the corresponding center coordinates their eigenspaces have labels $\chi$.

The self-insertion conclusion uses both that coherent labeling and the positive conformal-twist result. On every actual simple summand, $e^{2\pi iL_0}$ is the scalar $\chi(v)$, because its weights lie in one integer coset. It therefore equals $\phi_v(v)$ on the full twisted module. The equality with $e^{2\pi i(L_0-n)}$ follows from integral $n$. This does not require choosing a numerical ground character on the other insertions.

Replacing $\mu$ by $\mu b$ multiplies $r_v(h)$ by $b(h,v)/b(v,h)$, so the actual normalized operator changes by $\gamma_b(v,h)$. Alternation gives $\gamma_b(v,v)=1$, preserving self-insertion. The changed invariant sector is precisely the graph in (26); inversion does not change its binary character values. Thus the relative phase, graph, and self-normalization claims are mutually consistent.

## Current and boundary

The commuting Pauli endomorphisms are scalar, giving the exact fixed algebra $I_{32}\otimes\mathfrak{so}(k)$. The seed spinor begins at weight $3n$, so it adds no currents. Restriction of the ambient basic form is $32\cdot\tfrac12\operatorname{Tr}_k$. This gives level $32$ for $k\ge6$; at $k=3$, the $A_1$ basic form is $\tfrac14\operatorname{Tr}_3$, giving level $64$. The types and dimension in (27) are correct, including $D_3=A_3$ at $n=4$.

Every magnetic graph has only the vacuum electric summand. Its other modules start at least at $3n/4\ge3/2$, so no added current is possible and the extension preserves the current level. For even $n\ge4$, this bound is at least three, proving $(W_b)_2=U_2$. It proves no such equality at $n=2$.

The established affine-level criterion applies to these actual holomorphic extensions and yields $24\mid Kd_n$. Both $K=32$ and $64$ have gcd eight with $24$, so it gives precisely $3\mid d_n$. For even $n$, the required divisor $12/\gcd(12,n)$ divides three exactly on the branch $4\mid n$. The unresolved factor two when $n\equiv2\pmod4$ is correctly distinguished from a counterexample; in particular the current dimension three at $n=2$ is not the coefficient $d_2$.

No String, sigma, framing, numerical ground-phase, or character claim is needed for this PASS. No source correction, additional checker run, or new research branch was required.
