# Odd-prime lattice orbifold review

The final derivation in [lattice-shift.md](lattice-shift.md) passes independent review. Let \(L\) be positive definite, even and unimodular of rank \(24n\), \(n\geq1\). For every odd-prime-order, type-zero automorphism \(g\in\operatorname{Aut}(V_L)\), the canonical cyclic orbifold \(W\) exists in the specified strongly rational holomorphic class and satisfies

\[
12\mid n\dim W_n.
\]

The stronger divisors stated in the draft also pass: \(24\mid\dim W_n\) for primes at least five; for order three, \(8\mid\dim W_n\) always and \(24\mid\dim W_n\) whenever \(3\nmid n\). The automorphism scope includes every automorphism of the indicated order, rather than only an initially chosen lift subgroup. This does not settle the conjecture for arbitrary holomorphic VOAs.

The full entry, fixed problem, final shift draft, normal-form note, and earlier defect derivation were inspected. The primary normal-form, shifted-module, and cyclic-orbifold sources were checked directly. This review records the independent derivation of the new shift-dependent steps; the earlier projection and current identities are also explained where they enter.

## Normal form and extension

[Höhn–Möller, Theorem 2.13 and Proposition 2.10](https://arxiv.org/html/2010.00849v3#S2.Thmthm13) apply to every positive-definite even lattice. Theorem 2.13 explicitly allows reductive weight one, including a root span of smaller rank than \(L\). It gives a conjugate representative

\[
g=\widehat\nu e^{2\pi i h_0},
\qquad h\in K_{\mathbb Q},
\qquad K=L^\nu.
\]

Only existence of this representative is used; possible redundancy among its shift orbits is irrelevant. The source's preceding semisimple auxiliary statement does not restrict this theorem. These assertions agree with [the normal-form audit](lattice-normal-form.md).

There is a particularly direct order check. On the standard Heisenberg Cartan, the shift acts trivially and \(\widehat\nu\) acts as \(\nu\). Thus \(g^p=1\) implies \(\nu^p=1\). Either \(\nu=1\), or \(\nu\) has order \(p\). For odd \(p\), its standard lift has the same order. The two factors commute, and the kernel of \(h\mapsto e^{2\pi i h_0}\) is \(L^*=L\). Therefore

\[
ph\in L\cap K_{\mathbb Q}=K.
\]

Conjugation preserves the conformal grading, twisted conformal weight, type, and orbifold character, so proving the assertion for this representative proves it for the original automorphism.

The general unimodular-lattice formula at the end of [Möller–Scheithauer, §2.2, printed page 7](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf) gives

\[
V_L(g)=M(1)[\nu]\otimes\mathbb C[K^*-h]\otimes\mathbb C^{D},
\]

with positive integral defect \(D\), unchanged by the shift. This passage returns explicitly to general \(L\), after the earlier Leech-specific conjugacy discussion. The lowest weight is the moving oscillator anomaly plus the minimum momentum energy.

For \(\nu\ne1\), each nonidentity power has positive anomaly, because prime order makes all its moving eigenvalues nontrivial. For \(\nu=1\), exact order \(p\) means \(ih\notin L\) for \(1\leq i<p\); each momentum coset therefore has strictly positive minimum energy. Nonvacuum untwisted eigenspaces are positive because the vacuum is unique. Consequently type zero supplies an actual strongly rational holomorphic extension via [EMS, Theorem 5.16](https://arxiv.org/html/1507.08142v3). No character-only existence assumption is being substituted here.

## Surviving current and large prime

The character \(u\mapsto B(u,h)\bmod\mathbb Z\) on \(K\) takes values in \((1/p)\mathbb Z/\mathbb Z\). Its kernel

\[
K_0=\{u\in K:B(u,h)\in\mathbb Z\}
\]

has index \(p^k\), \(k\in\{0,1\}\), and contains \(pK\). The standard lift fixes \(V_K\) pointwise, and the shift fixes \(V_{K_0}\), so \(V_{K_0}\subset W\).

The use of a partial lattice subVOA is valid even if its conformal vector differs from the total one. Its homogeneous states have the same weights in both gradings, so the total nonnegative integer grading of \(W\) makes the restriction an admissible \(V_{K_0}\)-module. Rationality of this lattice VOA decomposes the restriction into its ordinary irreducible modules. Their momenta lie in \(K_0^*\), so all currents from \(K_0\) have joint integral semisimple charges on \(W\).

For clarity, the [current trace criterion](trace-review.md) uses the symmetric invariant form of \(W\) to pair charge spaces \((a,b)\) and \((-a,-b)\). Their contribution to the mixed trace is \(2ab\) times an integer. Together with the weight-two constant-term identity this gives

\[
24\mid B(u,v)\dim W_n
\qquad(u,v\in K_0).
\]

Taking integer combinations of finitely many Gram entries gives \(24\mid b\dim W_n\), where \(b\) is the positive pairing content.

For \(\nu\ne1\), primitivity and unimodularity give \(\pi_\nu L=K^*\), \(pK^*\subset K\), and \(\det K=p^a\). Thus \(\det K_0=p^{a+2k}\). If \(K_0\ne0\), every prime dividing its pairing content divides its determinant, so \(b\) is a power of \(p\). It need not divide \(p\), and the shifted proof correctly does not make that stronger assertion. For \(p\geq5\), \(b\) is coprime to 24, proving \(24\mid\dim W_n\). For \(p=3\), it proves divisibility by eight, and proves divisibility by 24 if some Gram entry is a unit modulo three.

When \(K=0\), the fixed shift is zero. The already reviewed [fixed-point-free theorem](lattice-prime-orbifold.md), including its [order-three projection completion](lattice-projection.md), gives divisibility by 24 for every odd prime.

The inner case is also complete. Here \(K=L\), and exact order \(p\) makes \([L:K_0]=p\), so \(\det K_0=p^2\). A content divisible by \(p\) would force its rank-\(24n\) determinant to be divisible by \(p^{24n}\), impossible because \(24n>2\). Its content is therefore one, giving divisibility by 24.

## Shifted order-three trace

Put \(\operatorname{rank}K=r\), \(\operatorname{rank}M=2m\), and \(\det K=\det M=3^a\). Then

\[
r+2m=24n,\qquad D=3^{(m-a)/2}=3^t,\qquad t\in\mathbb Z_{\geq0}.
\]

The integrality of this \(D\) can be established from the unshifted standard-lift twisted character: its theta numerator has constant coefficient one, and its oscillator product has leading coefficient one, so \(D\) is its top dimension. This works even if that standard lift is not type zero. Equivalently, the actual twisted-module decomposition above identifies the same positive integral defect. A shifted theta series can have several shortest vectors, so its leading coefficient cannot replace this argument. The final draft explicitly preserves this distinction.

Poisson summation applied to the twining numerator

\[
\theta_{K,h}=\sum_{\alpha\in K}e^{2\pi iB(h,\alpha)}
q^{B(\alpha,\alpha)/2}
\]

gives the momentum coset \(K^*-h\) with no additional phase. The theta determinant contributes \(3^{-a/2}\), and the transformed eta product contributes \(3^{m/2}\). Hence the actual twisted character is

\[
H_h=D\frac{\theta_{K^*-h}(\tau)}
{\eta(\tau)^{r-m}\eta(\tau/3)^m}.
\]

The formal quotient \(H_h/D\) has integral coefficients. This assertion concerns multiplicities of rational powers of \(q\); it does not require its exponents to be integral. Negative \(r-m\) merely replaces some reciprocal Euler factors by integer powers of Euler factors.

For \(D>1\), the covolume proof in [the defect review](lattice-defect-review.md) gives a \(\nu\)-stable rational rank-four subspace \(S\subset M_{\mathbb Q}\) with integral Gram determinant prime to three. Indeed, with \(A=\nu-\nu^2\), the contrary inclusion \(AM\subset3M^*\) would imply

\[
3^m\geq3^{2m-a},\qquad a\geq m,
\]

contradicting \(D>1\). An orbit pair with \(B(u,Av)\) a unit modulo three has Gram determinant

\[
\bigl(3\alpha\beta-x^2-xy-y^2\bigr)^2
\equiv(x-y)^4\not\equiv0\pmod3.
\]

Its partial Heisenberg conformal vector \(e_S\) is fixed by \(\widehat\nu\) and by the shift, and has central charge four. Untwisted momentum energies have denominator dividing twice the Gram determinant. Restricting to \(g\)-invariants preserves that spectral property, so their trace lies in \(\mathbb Z_{(3)}\) without introducing an averaging denominator.

The two moving eigenpairs in \(S\) give the twining insertion ratio

\[
\frac{E_2(\tau)-3E_2(3\tau)}{12}
\]

for the bracket-weight-two state \(e_S-\mathbf1/6\). Fixed momenta lie in \(K_{\mathbb Q}\perp S\), so their phase weighting does not add an energy term. [EMS, Propositions 5.4–5.5](https://arxiv.org/html/1507.08142v3) give the same insertion-independent \(S\)-coefficient \(+1\) as for the character. The two \(E_2\) anomalies cancel. Adding back \(1/6\) gives exactly

\[
\operatorname{Tr}_{V_L(g)}L_S(0)q^{L_0-n}
=H_h\left(
\frac29-2\sum_{j\geq1}\sigma_1(j)q^j+
\frac23\sum_{j\geq1}\sigma_1(j)q^{j/3}
\right).
\]

The constant \(2/9\) agrees independently with the vacuum anomaly of a rank-four order-three moving Heisenberg space. Every coefficient of this trace is in \((D/9)\mathbb Z\), so it is integral when \(D\geq9\). The second twist has shift \(2h\); because \(3h\in K\), its momentum coset is the negative of the first modulo \(K^*\), giving the same integrality.

For type zero, the fixed-point modules \(W^{(i,j)}\) have weights \(ij/3\pmod1\), by EMS Theorem 5.13(ii). For \(i=1,2\), integer grade therefore occurs only in \(j=0\). Thus the entire integer-grade twisted trace is the canonical orbifold contribution. There is no further division by three.

The conformal-factor constant-term identity, already reviewed in [the framed trace note](framed-trace-review.md), now gives

\[
\operatorname{Tr}_{W_n}L_S(0)=\frac4{24}\dim W_n
=\frac{\dim W_n}{6}\in\mathbb Z_{(3)}.
\]

This proves the additional factor three whenever \(D\geq9\).

## Small defect

Assume all pairings on \(K_0\) are divisible by three. The subspace \(K_0/3K\) has codimension \(k\leq1\) in \(K/3K\). Choosing a basis adapted to it makes the Gram matrix modulo three have a zero upper-left block, and therefore rank at most \(2k\). The elementary discriminant group gives Smith entries only 1 and 3, so that rank is exactly \(r-a\). Consequently

\[
0\leq b_0:=r-a\leq2k\leq2,
\qquad
24n=3a+b_0+4t,
\qquad b_0+t\equiv0\pmod3.
\]

For \(t=0\), this forces \(b_0=0\) and \(r=a=m=8n\). Thus the Gram matrix of \(K\) is divisible by three and has determinant \(3^r\). Rescaling its form by \(1/3\) gives an even unimodular lattice: diagonal entries remain even because they were both even and divisible by three. Hence \(K^*=(1/3)K\). Since \(3h\in K\), the shift belongs to \(K^*\), its coset contains zero, and the lowest weight is \(m/9\). Type zero forces \(3\mid m\), equivalently \(3\mid n\). It also forces \(K_0=K\); an index-three subcase cannot occur here.

For \(t=1\), the congruence forces \(b_0=2\), \(k=1\), \(r=m=8n\), and \(a=r-2\). Now

\[
\det K_0=3^{a+2}=3^r.
\]

Dividing its Gram matrix by three again gives an even unimodular form. Thus \(K_0^*=(1/3)K_0\), and every vector in \(K_0^*\) has energy in \((1/3)\mathbb Z\). Both \(h\) and \(K^*\) lie in \(K_0^*\), so the minimum energy \(\mu\) of \(K^*-h\) has \(3\mu\in\mathbb Z\). The actual lowest weight is

\[
\rho_g=m/9+\mu.
\]

Type zero requires \(3\rho_g\in\mathbb Z\), hence \(3\mid m=8n\). Both remaining branches therefore have \(3\mid n\). The required divisor \(12/\gcd(12,n)\) then divides four, so the already established divisor eight suffices.

These cases exhaust \(t\geq0\). No lattice existence is assumed for an arbitrary numerical tuple, and no unproved relation between the shifted type and the unshifted anomaly is used.

## Actual shifted example

The subsequently added [exact example script](lattice_shift_check.py) also passes review and execution. For \(L=E_8^6\), use a fixed-point-free order-three isometry on the first factor and the identity on the remaining five, with \(h=(2e_1)/3\) in the second factor. Then \(r=40\), \(m=4\), \(a=0\), and \(D=9\). The standard anomaly is \(4/9\), and the shifted momentum minimum is \(2/9\), so the actual lowest weight is \(2/3\), verifying type zero.

The script's doubled-coordinate shell construction enumerates all 240 roots and all 2,160 norm-four vectors of \(E_8\). Its insertion phase depends on the first doubled coordinate modulo three, giving twined theta coefficients \(1,6,-27\). The shifted energy of a shell vector of energy \(e\) and first doubled coordinate \(x_1\) is \(2/9+(3e-x_1)/3\). Its theta series therefore begins

\[
q^{2/9}\bigl(1+14u+65u^2+148u^3+344u^4+\cdots\bigr),
\qquad u=q^{1/3}.
\]

No shell of energy at least three can contribute through \(u^4\): Cauchy's inequality gives \(3e-x_1\geq3e-\sqrt{8e}>4\). Thus this is a complete truncation, not merely a lower bound from selected vectors.

An independent low-degree convolution checks the character arithmetic. The four-color oscillator coefficients through degree four are \(1,4,14,40,105\). Convolving with the shifted theta gives degree-four coefficient \(2511\); the remaining fixed factors contribute \(996u^3\), giving

\[
[u^4]\bigl(u^4H_h/D\bigr)=2511+996\cdot18=20439.
\]

Hence each twisted grade-two space has dimension \(9\cdot20439=183951\). Independently,

\[
\operatorname{CT}G_h
=-27+354240+702+6\cdot960+6\cdot36+960\cdot36
=395451.
\]

The character powers and grade extraction are correctly normalized: \(G_h\) starts at \(q^{-2}\), while \(H_h\) starts at \(q^{-4/3}\), so the latter requires the coefficient of \(u^4\). Finally,

\[
\dim W_2
=\frac{947304+2\cdot395451}{3}+2\cdot183951
=947304=24\cdot39471.
\]

This checks a nonzero shift and nonzero twisted contribution. It is not used as evidence of a new isomorphism class or as a substitute for the general proof.

## Verification boundary

The review found no necessary correction to the final draft. All-prime scope here means all odd prime orders. Shifted involutions and arbitrary composite orders require additional arguments. Successive orbifolds also need not retain lattice input. The normal-form theorem enlarges the allowed automorphism class for one lattice orbifold; it does not enlarge the input class to every strongly rational holomorphic VOA.

Only this review file was created during the final audit. No earlier file was edited and no commit was made.
