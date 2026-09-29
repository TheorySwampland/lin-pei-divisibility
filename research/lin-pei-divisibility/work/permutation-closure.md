# Arbitrary permutation closure

Status: complete structural derivation; the final note, primary-source inputs, Jacobi transformation law, and signed integrality argument have passed independent review. The argument is arithmetic and uses an auxiliary integral Jacobi form; it neither constructs a VOA nor assumes that every VOA has a Jacobi refinement.

## Theorem

Let \(m,N\geq1\), \(f\in\mathbb Z[j]\), and \(H\leq S_N\). Define the ordinary permutation transform without discrete torsion by

\[
F_H(f)(\tau)=\frac1{|H|}\sum_{xy=yx}\prod_{\xi\in\operatorname{Orb}\langle x,y\rangle}
f\left(\frac{\mu_\xi\tau+\kappa_\xi}{\lambda_\xi}\right),
\]

with the orbit parameters defined in [the general permutation note](permutation-general.md). Then

\[
12\mid m\operatorname{CT}f
\quad\Longrightarrow\quad
12\mid mN\operatorname{CT}F_H(f).
\tag{1}
\]

No positivity, monicity, or relation between \(m\) and the pole order of \(f\) is needed for this arithmetic statement. In the VOA application, the usual label is \(c=24m\), and a holomorphic orbifold must separately be known to exist and to have the displayed character.

An equivalent presentation, independent of a chosen label, is

\[
\gcd(12,\operatorname{CT}f)\mid N\operatorname{CT}F_H(f).
\tag{2}
\]

Indeed, (2) implies (1); conversely apply (1) with \(m=12/\gcd(12,\operatorname{CT}f)\). This extends the previously established symmetric and regular cyclic closure to every finite permutation group. The stronger base-24 results for those two special families are not asserted for general \(H\).

## Integral Jacobi specialization

Let \(J^{!,\mathbb Z}_{0,m}\) be the space of weight-zero, integral-index \(m\), weakly holomorphic Jacobi forms with trivial character and integral Fourier coefficients. Thus

\[
\Phi(\tau,z)=\sum_{e\geq e_0,\ r\in\mathbb Z}c(e,r)q^e\zeta^r,
\qquad \zeta=e^{2\pi iz},\quad c(e,r)\in\mathbb Z,
\]

is holomorphic on \(\mathbb H\times\mathbb C\) and satisfies

\[
\Phi\left(\frac{a\tau+b}{c\tau+d},\frac z{c\tau+d}\right)
=\exp\left(\frac{2\pi i mcz^2}{c\tau+d}\right)\Phi(\tau,z),
\]

\[
\Phi(\tau,z+u\tau+v)
=\exp\bigl(-2\pi i m(u^2\tau+2uz)\bigr)\Phi(\tau,z)
\qquad(u,v\in\mathbb Z).
\]

The elliptic coefficient relation allows \(r\) to be reduced modulo \(2m\) to a representative \(r_0\) with \(|r_0|\leq m\), while preserving \(4me-r^2\). If \(c(e,r)\neq0\), the lower energy bound consequently gives \(r^2\leq4m(e-e_0)+m^2\). Thus, for fixed \(e\), only finitely many \(r\) occur. Specialization at \(z=0\) therefore gives an integral weakly holomorphic modular function, hence an element of \(\mathbb Z[j]\).

**Specialization lemma.** For every \(m\geq1\),

\[
\{\Phi(\tau,0):\Phi\in J^{!,\mathbb Z}_{0,m}\}
=\{f\in\mathbb Z[j]:12\mid m\operatorname{CT}f\}.
\tag{3}
\]

### Necessary condition

Put \(f(\tau)=\Phi(\tau,0)\), and define

\[
B(\tau)=\left.\frac1{(2\pi i)^2}\frac{\partial^2\Phi}{\partial z^2}\right|_{z=0}
=\sum_{e,r}r^2c(e,r)q^e.
\]

Differentiating the Jacobi modular law shows that

\[
B-\frac m6 E_2f
\tag{4}
\]

is a weight-two weakly holomorphic modular form for \(\mathrm{SL}_2(\mathbb Z)\), holomorphic away from the cusp. Its constant coefficient vanishes: multiplication by \(d\tau\) gives a meromorphic differential on the compact modular curve with no possible pole except the cusp, so its residue there is zero.

The transformation by \(-I\) gives \(\Phi(\tau,-z)=\Phi(\tau,z)\). Consequently \(c(0,r)=c(0,-r)\), and \(\operatorname{CT}B=\sum_r r^2c(0,r)\) is even. Writing \(f(q)=\sum_e b(e)q^e\) and using \(E_2=1-24\sum_{s\geq1}\sigma_1(s)q^s\), the constant term of (4) gives

\[
m\operatorname{CT}f
=6\operatorname{CT}B
+24m\sum_{s\geq1}\sigma_1(s)b(-s).
\tag{5}
\]

The sum is finite. Both terms on the right are divisible by 12, proving necessity.

### Sufficient condition

Set \(d(m)=12/\gcd(12,m)\). The arithmetic identity

\[
\operatorname{CT}P(j)\equiv P(0)\pmod{24}
\]

from [the construction note](construction-route.md) implies that \(12\mid m\operatorname{CT}P(j)\) is equivalent to \(d(m)\mid P(0)\).

Two integral Jacobi forms supply an explicit lift of every such polynomial.

First, [Gritsenko–Wang, *Graded rings of integral Jacobi forms*, Theorem 3.1(a)](https://arxiv.org/pdf/1810.09392v2) gives a weak Jacobi form \(\psi_{0,m}^{(1)}\in J^{w,\mathbb Z}_{0,m}\) with zero-energy term

\[
[\psi_{0,m}^{(1)}]_{q^0}
=\frac{m\zeta+(12-2m)+m\zeta^{-1}}{\gcd(12,m)}.
\]

At \(z=0\), a weak weight-zero Jacobi form becomes a weight-zero modular form holomorphic at the cusp, hence a constant. The displayed term therefore proves

\[
\psi_{0,m}^{(1)}(\tau,0)=d(m).
\tag{6}
\]

Second, choose \(v\in E_8\) with \((v,v)=2m\). Such a vector exists for every \(m\geq1\): the even unimodular lattice theta series of \(E_8\) is \(E_4\), whose coefficient at \(q^m\) is \(240\sigma_3(m)>0\). Its restricted Jacobi theta series

\[
\Theta_v(\tau,z)=\sum_{u\in E_8}q^{(u,u)/2}\zeta^{(u,v)}
\]

has weight 4, index \(m\), trivial character, and integral coefficients. These statements follow directly from lattice integrality and Poisson summation. Its specialization is \(E_4\). Thus

\[
A_m(\tau,z)=\frac{E_4(\tau)^2\Theta_v(\tau,z)}{\Delta(\tau)}
\in J^{!,\mathbb Z}_{0,m},
\qquad A_m(\tau,0)=j(\tau).
\tag{7}
\]

The theta identity and the existence of all the norms used here are also explained in [Zagier, *Elliptic modular forms and their applications*, the lattice discussion on page 34](https://people.mpim-bonn.mpg.de/zagier/files-restricted/doi/10.1007/978-3-540-74119-0/fulltext.pdf).

Now write \(P(j)=a_0+jQ(j)\). Because \(a_0/d(m)\in\mathbb Z\), the form

\[
\Phi(\tau,z)=Q(j(\tau))A_m(\tau,z)
+\frac{a_0}{d(m)}\psi_{0,m}^{(1)}(\tau,z)
\tag{8}
\]

belongs to \(J^{!,\mathbb Z}_{0,m}\) and specializes exactly to \(P(j)\). This proves sufficiency and the specialization lemma. Signed Fourier coefficients cause no difficulty.

## Permutation transform of the lift

For \(\Phi\in J^{!,\mathbb Z}_{0,m}\), define

\[
\mathcal F_H(\Phi)(\tau,z)
=\frac1{|H|}\sum_{xy=yx}\prod_\xi
\Phi\left(\frac{\mu_\xi\tau+\kappa_\xi}{\lambda_\xi},\mu_\xi z\right).
\tag{9}
\]

We prove

\[
\mathcal F_H(\Phi)\in J^{!,\mathbb Z}_{0,mN}.
\tag{10}
\]

### Integral coefficient

Choose bigraded finite-dimensional super vector spaces \(W_{e,r}\) with superdimension \(c(e,r)\). For a fixed \(x\in H\), tensor one copy of \(W=\bigoplus_{e,r}W_{e,r}\) for each \(x\)-cycle of length \(\lambda\), assigning degree \(e/\lambda\) and charge \(r\) to its copy of \(W_{e,r}\). Give cycle rotation eigenvalue \(\exp(2\pi i e/\lambda)\), and let permutations of cycles of equal length act with Koszul signs. This is a genuine action of the full permutation centralizer, restricted to \(C_H(x)\).

For a \(y\)-orbit containing \(\mu\) cycles of length \(\lambda\), with net rotation \(\kappa\), its graded supertrace is

\[
\sum_{e,r}c(e,r)q^{\mu e/\lambda}
\exp(2\pi i\kappa e/\lambda)\zeta^{\mu r}
=\Phi\left(\frac{\mu\tau+\kappa}{\lambda},\mu z\right).
\]

For a repeated odd basis vector the Koszul sign and the supertrace sign combine to one minus sign, independent of \(\mu\), exactly as in the signed proof in [the general permutation note](permutation-general.md). Averaging over \(C_H(x)\) computes the integral superdimension of its invariant subspace at each degree and charge. Summing over conjugacy classes of \(x\) gives (9).

The element \(x\) acts by \(\exp(2\pi i\,\text{degree})\), so invariant degrees are integers. Charges are integers by construction. Homogeneous components are finite-dimensional because the seed degrees are bounded below, there are finitely many tensor factors, and only finitely many charges occur at each seed degree. This proves integral \(q,\zeta\)-coefficients and a finite lower bound on the \(q\)-degree.

### Jacobi law

Each orbit has degree \(\delta=\lambda\mu\). For its factor, translation \(z\mapsto z+1\) is trivial because \(\mu\) is integral. Write \(\tau'=(\mu\tau+\kappa)/\lambda\). Under \(z\mapsto z+\tau\), the second argument changes by \(\mu\tau=\lambda\tau'-\kappa\); the seed elliptic law gives

\[
\exp\bigl(-2\pi im(\lambda^2\tau'+2\lambda\mu z)\bigr)
=\exp\bigl(-2\pi im\delta(\tau+2z)\bigr),
\]

since the remaining factor \(\exp(-2\pi im\lambda\kappa)\) is one. Multiplication over the components gives index \(m\sum_\xi\delta_\xi=mN\).

For modular transformations, use the determinant-\(\delta\) Jacobi slash operation. For \(\alpha=\begin{pmatrix}a&b\\c&d\end{pmatrix}\) with positive determinant \(\delta\), set

\[
(\Phi|_m\alpha)(\tau,z)
=\exp\left(-\frac{2\pi im\delta c z^2}{c\tau+d}\right)
\Phi\left(\frac{a\tau+b}{c\tau+d},\frac{\delta z}{c\tau+d}\right).
\]

It satisfies the composition law

\[
(\Phi|_m\alpha)|_{m\det\alpha}\beta=\Phi|_m(\alpha\beta).
\]

For \(\alpha=\begin{pmatrix}\mu&\kappa\\0&\lambda\end{pmatrix}\), this is exactly the orbit factor in (9). A modular change of basis on the base torus permutes the commuting pairs. On each connected cover it factors \(\alpha\gamma=\gamma'\alpha'\), where \(\gamma'\in\mathrm{SL}_2(\mathbb Z)\) changes the cover basis and \(\alpha'\) has the same determinant. The seed Jacobi law removes \(\gamma'\), while the common modular factor has index \(m\delta\). Products therefore have index \(mN\), and summing proves the required modular law.

Every summand is holomorphic on \(\mathbb H\times\mathbb C\). Combined with the coefficient and cusp bounds above, this proves (10).

## Conclusion of the proof

Assume the left side of (1). The specialization lemma supplies a lift \(\Phi\in J^{!,\mathbb Z}_{0,m}\) of \(f\). Its permutation transform lies in \(J^{!,\mathbb Z}_{0,mN}\), and setting \(z=0\) in (9) gives exactly \(F_H(f)\). Applying the necessary part of the specialization lemma at index \(mN\) proves

\[
12\mid mN\operatorname{CT}F_H(f),
\]

as required.

The proof does not use the stronger comparison with \(O_H(P(0))\), which was disproved in [the comparison note](permutation-congruence.md). It uses the seed condition exactly once, to make the coefficient \(a_0/d(m)\) in (8) integral. Without that hypothesis the chosen Jacobi lift need not have integral coefficients, and the argument cannot be applied.

## Scope

This closes the formal arbitrary-permutation preservation question. It enlarges the family of conditional VOA constructions known to preserve the target, provided the actual holomorphic extension has the ordinary permutation character used here. It does not prove that every strongly rational holomorphic VOA can be obtained from already established seeds by these operations.

The auxiliary Jacobi index \(m\) is chosen for the arithmetic proof. It is not asserted to arise from a current in an arbitrary seed VOA, and the Jacobi form in (8) need not have nonnegative coefficients or represent a physical refined character. Consequently (3) is an equivalent arithmetic reformulation of the divisibility, not an independent universal mechanism forcing it for every VOA.
