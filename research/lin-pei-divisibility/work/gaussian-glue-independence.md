# Gaussian glue independence

## Result and scope

Keep the equality case of the [Gaussian glue model](gaussian-glue-model.md): \(M\) is a positive definite even lattice of rank \(48\), with an orthogonal \(\iota^2=-1\), and \(\pi M^*=M\) for \(\pi=1-\iota\). Its discriminant quadratic space is identified with that of \(\sqrt2\Lambda\), where \(\Lambda\) is Leech. In particular \(\det M=2^{24}\), the discriminant group has exponent two, and every dual norm is integral.

For this fixed Gaussian complement, the parity of the polynomial constant of every Leech gluing is the same:

\[
\boxed{P_{L_f}(0)\equiv P_{L_{f'}}(0)\pmod{48}.}
\tag{1}
\]

Here \(f,f'\) are arbitrary discriminant anti-isometries; each gives an actual positive definite even unimodular rank-72 lattice with the displayed type-zero order-four action. The argument in this note proves equality of the residues. The stronger [current-orbit theorem](gaussian-current-orbit.md) proves that their common residue is zero, for every actual Gaussian complement in this model.

The invariant-weighted harmonic theta calculation below remains a separate coefficient-divisibility result. It does not use uniform eight-divisibility of Gaussian coset shells, which is false.

## Normalization

Write \(V=M^*/M\) and use \(q_V(v)=v^2\pmod{2\mathbb Z}\), regarded as an \(\mathbb F_2\)-valued form. The associated bilinear form is \(b(v,w)=2(v,w)\pmod2\). Let

\[
B_a(\tau)=\sum_{x\in a+M}q^{x^2/2}
=\delta_{a,0}+4\sum_{s>0}\beta_a(s)q^{s/2},
\qquad q=e^{2\pi i\tau}.
\tag{2}
\]

The coefficients \(\beta_a(s)\) are integers. Indeed \(\iota\) fixes every discriminant class, and its cyclic group of order four acts freely on every positive shell. Under multiplication by \(\pi\), these are exactly the coefficients \(g_a(s)/4\) of the earlier glue model.

The Weil matrices in this rank and normalization are

\[
\rho(T)_{a,a}=(-1)^{q_V(a)},\qquad
\rho(S)_{a,b}=2^{-12}(-1)^{b(a,b)}.
\tag{3}
\]

They are real orthogonal. The signature factors are one because the relevant ranks are divisible by eight. The representation has finite image; in fact it factors through \(\mathrm{SL}_2(\mathbb F_2)\). By an integral invariant, mean a vector \(u\in\mathbb Z^V\) fixed by both matrices in (3).

## Invariant pairing theorem

For every integral invariant \(u\),

\[
\boxed{6\mid\sum_{a\in V}u_a\beta_a(4).}
\tag{4}
\]

Put

\[
c_m=\sum_a u_a\#\{x\in a+M:x^2=2m\},\qquad
T_m=\sum_a u_a\sum_{\substack{x\in a+M\\x^2=2m}}x\otimes x.
\tag{5}
\]

The pairing \(\sum_a u_a B_a\) is a scalar modular form of weight \(24\). Since \(u\) is \(T\)-invariant, it vanishes on anisotropic labels, so its exponents are integers.

For any homogeneous harmonic polynomial \(p\) of degree two on \(M_{\mathbb R}\), the similarly paired weighted theta series is a scalar cusp form of weight \(26\). The harmonic theta transformation law has the same Weil representation as (3); see [Müller, Theorem 1.6.2, printed page 37](https://mkhmueller.de/thesis_mmueller.pdf#page=37). Its constant term is zero, including at every cusp, because \(p(0)=0\) and the pairing is scalar for the full modular group.

The ring \(M_*(\mathrm{SL}_2(\mathbb Z))=\mathbb C[E_4,E_6]\) gives

\[
S_{26}=\mathbb C\Delta E_{14},\qquad
E_{14}=E_4^2E_6=1-24q+O(q^2),\qquad
\Delta E_{14}=q-48q^2+O(q^3).
\]

Consequently the traceless parts of the tensors in (5) satisfy

\[
T_2-\frac{c_2}{12}I
=-48\left(T_1-\frac{c_1}{24}I\right),
\]

or

\[
T_2+48T_1=\left(\frac{c_2}{12}+2c_1\right)I.
\tag{6}
\]

For \(h,k\in M\), every \( (h,x)(k,x)\) in \(T_m(h,k)\) is integral. Opposite vectors remain in the same discriminant coset and have the same weight \(u_a\). Thus \(T_m(h,k)\in2\mathbb Z\). Evaluating (6) yields

\[
\frac{c_2}{12}(h,k)\in2\mathbb Z.
\tag{7}
\]

The pairing content of \(M\) is one. If its content were an integer \(d>1\), every Gram entry would be divisible by \(d\), so \(d^{48}\mid\det M=2^{24}\), impossible. A finite integer linear combination of pairings \((h,k)\) therefore equals one. Applying that combination to (7) proves \(24\mid c_2\). Finally, (2) gives \(c_2=4\sum_a u_a\beta_a(4)\), proving (4).

This proof permits signed weights \(u_a\); positivity of the scalar combination is not assumed.

## Leech theta difference

Transport the coset theta vector of \(N=\sqrt2\Lambda\) to \(V\) using a discriminant gluing \(f\), and call the result \(A^f\). The anti-isometry causes no change of the real matrices (3). Each \(A^f\) has weight twelve and expansion

\[
A^f_a=\delta_{a,0}+2\sum_{r>0}\alpha^f_a(r)q^{r/2}.
\]

Since Leech has no roots, \(\alpha^f(1)=0\) for every \(f\). Therefore

\[
U=\frac{A^{f'}-A^f}{2\Delta}
\tag{8}
\]

is a weight-zero vector-valued modular form, holomorphic at infinity. Its Fourier coefficients are integral: the numerator has even coefficients and starts at \(q\), while \(q/\Delta\) is an integral power series with constant one. Full vector modularity gives holomorphy at every cusp.

After passing to the finite-index kernel of \(\rho\), each component of \(U\) is a holomorphic modular function on a compact modular curve, hence constant. Thus \(U=u\) for an integral invariant vector, and its constant term gives

\[
\alpha^{f'}(2)-\alpha^f(2)=u.
\tag{9}
\]

The [Leech parity reduction](leech-glue-parity.md) states

\[
48\mid P_{L_f}(0)
\quad\Longleftrightarrow\quad
\frac{a_3(M)}8+\sum_a\alpha^f_a(2)\beta_a(4)\equiv0\pmod2.
\tag{10}
\]

Equations (4) and (9) show that the right side of (10) is unchanged when \(f\) changes. Every lattice seed has \(24\mid P_L(0)\), so equality of this parity is precisely (1).

The same argument applies to two transported rank-24 even unimodular theta vectors with identical root-class coefficient functions, even if their underlying lattices differ, once the corresponding three-term parity formula is used. The conclusion recorded here is the Leech statement (1); absolute vanishing for these graph glues follows from the separately reviewed current-orbit theorem.

## Review status

The gaussian_model_whole_review agent independently passed the harmonic normalization, determinant-content argument, and the actual-gluing conclusion; its separate cusp reviewer passed holomorphy of (8) at every cusp. The independent integration_framed_check agent and its harmonic-theta reviewer passed the assembled note, including the primary-source transformation law and all normalization factors. The supervising arithmetic route independently derived and checked the argument. Final review status: **PASS**.
