# A fixed permutation–lattice probe loses the seed residue

## Result

There is an actual order-three orbifold of

\[
V^{\otimes3}\otimes V_{E_8^3}
\]

that retains an integral-spectrum current of norm two, for every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), \(n\ge1\). Its critical dimension is therefore divisible by twelve. This does not recover the desired ternary residue of \(\dim V_n\): the identical character construction gives the same divisibility for **every** formal input \(f\in\mathbb Z[j]\).

The reason is exact. The coupled character operation takes arbitrary integral modular functions to integral weakly holomorphic Jacobi forms of weight zero and index one. Their constant coefficient at elliptic variable zero is always divisible by twelve. Thus the new current supplies a constraint already forced by the formal operation, even for inputs whose proposed seed residue violates Lin–Pei.

This is a construction boundary, not an actual counterexample or a realization claim for arbitrary \(f\). The derivation below awaits independent review. The companion [lattice-current note](permutation-lattice-current.md) supplies the actual sector and charge calculation.

## Actual construction

Use the usual even unimodular \(E_8\) lattice, and choose orthogonal roots

\[
\alpha=(1,-1,0,0,0,0,0,0),
\qquad \beta=(0,0,1,-1,0,0,0,0).
\]

Set

\[
L=E_8^3,
\quad a=(\alpha,\alpha,\alpha),
\quad h=(\beta,0,0),
\quad s=\exp(2\pi i a_0/3).
\]

Then \(a^2=6\), \(h^2=2\), and \((a,h)=0\). Let \(\pi=(123)\) permute the three copies of \(V\), and put \(g=\pi\otimes s\). The original central charge and the orbifold central charge are both

\[
24N,
\qquad N=3n+1.
\]

The actual permutation-twisted module is provided by Barron–Dong–Mason, [arXiv:math/9803118](https://arxiv.org/abs/math/9803118); the ordinary-module correspondence applies to the ordinary seed module. Its energy is \(L_0/3+8n/3\). The lattice shifts are \(L+a/3\) and \(L-a/3\), each of lowest weight \(1/3\). These are actual ordinary lattice modules with shifted action, as in the inner-twist construction recalled by Krauel–Mason, [arXiv:1103.0994v1, Section 4](https://arxiv.org/html/1103.0994v1).

Consequently both nontrivial twisted sectors of the coupled action have lowest conformal weight

\[
\rho_g=\rho_{g^2}=\frac{8n+1}{3}>0.
\]

The action has type zero because \(9\rho_g\equiv0\pmod3\). Its nontrivial untwisted eigenspaces also start at positive weight. The usual cyclic-orbifold theorem therefore gives an actual strongly rational holomorphic CFT-type endpoint \(X\); the extension is the integer-weight projection of the actual twisted modules. See van Ekeren–Möller–Scheithauer, [arXiv:1507.08142v3, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3). No unitarity of \(V\) is needed.

The current \(h\) survives the fixed-point algebra. On a lattice state of momentum \(\lambda+i a/3\), its charge is

\[
(h,\lambda+i a/3)=(h,\lambda)\in\mathbb Z.
\]

Thus its spectrum is integral before and after the twisted projection. Its norm index is \(h^2/2=1\), so the [finite integral current theorem](ternary-fusion-integrality.md#a-finite-integral-current-operation) gives

\[
12\mid\dim X_N.
\tag{1}
\]

Since \(N\equiv1\pmod3\), this would be a useful probe if the output ternary residue retained the seed residue. The next calculation shows why it does not.

## Symbolic operation

Let \(\zeta=e^{2\pi i/3}\), \(q=e^{2\pi i\tau}\), and \(y=e^{2\pi iz}\). For \(i,b\in\mathbb Z/3\mathbb Z\), define the lattice twisted trace

\[
B_{i,b}(\tau,z)
=\frac1{\eta(\tau)^{24}}
\sum_{\lambda\in L}
\zeta^{b((a,\lambda)+i)}
q^{(\lambda+i a/3)^2/2}
y^{(h,\lambda)}.
\tag{2}
\]

The phase is the type-zero normalization of the actual lattice action. It satisfies

\[
B_{i,b}(\tau+1,z)=B_{i,b+i}(\tau,z),
\]

\[
B_{i,b}(-1/\tau,z/\tau)
=e^{2\pi iz^2/\tau}B_{b,-i}(\tau,z).
\tag{3}
\]

Poisson summation proves the second identity. The centered characteristic in (2) cancels the constant phase. Since \(h\in L\), \(h^2=2\), and \((h,a)=0\), every sector also obeys the same elliptic law

\[
B_{i,b}(\tau,z+r\tau+t)
=q^{-r^2}y^{-2r}B_{i,b}(\tau,z),
\qquad r,t\in\mathbb Z.
\tag{4}
\]

For an arbitrary \(f\in\mathbb Z[j]\), put

\[
A_{0,0}=f(\tau)^3,
\qquad A_{0,b}=f(3\tau)\quad(b\ne0),
\]

\[
A_{i,b}=f\!\left(\frac{\tau+i^{-1}b}{3}\right)
\quad(i\ne0).
\tag{5}
\]

The expressions (5) have the same phase-free permutation covariance as (3), without the Jacobi exponential. This follows directly from \(SL_2(\mathbb Z)\)-invariance of \(f\). Define

\[
\mathcal J_f(\tau,z)
=\frac13\sum_{i,b\bmod3}A_{i,b}(\tau)B_{i,b}(\tau,z).
\tag{6}
\]

For the actual character \(f=Z_V\), this is the refined character of the actual orbifold \(X\). For a general polynomial \(f\), it is only a formal analytic test of the operation. Equations (3)–(5) make (6) a scalar weakly holomorphic Jacobi form of weight zero and index one.

### Integral coefficient

Integrality is retained for every \(f\), including polynomials not known to be VOA characters. The untwisted part of (6) is

\[
\frac{f(\tau)^3-f(3\tau)}3B_{0,0}
+f(3\tau)\frac{B_{0,0}+B_{0,1}+B_{0,2}}3.
\tag{7}
\]

The first quotient has integral Laurent coefficients by the Frobenius congruence. The second quotient is the actual fixed-lattice trace and has integral coefficients in \(q\) and \(y\).

For \(i\ne0\), expand \(f(\tau)=\sum_k c_kq^k\). Averaging over \(b\) keeps exactly the terms with

\[
i^{-1}k+(a,\lambda)+i\equiv0\pmod3.
\tag{8}
\]

Multiplication by \(i\) shows that (8) is precisely the integrality condition for the total exponent

\[
\frac{k+i(a,\lambda)+i^2}{3}
+\frac{\lambda^2}{2}-1+\text{oscillator degree}.
\]

Every retained term has integral coefficient and integral \(h\)-charge. The positive-definite lattice and the finite pole of \(f\) ensure a finite principal part. Thus

\[
\mathcal J_f=\sum_{k,r\in\mathbb Z}c_f(k,r)q^ky^r,
\qquad c_f(k,r)\in\mathbb Z,
\tag{9}
\]

with finite support in \(r\) at each \(k\).

## Universal constant-term identity

Write

\[
Z_f(\tau)=\mathcal J_f(\tau,0)=\sum_k d_kq^k,
\qquad
A_f(\tau)=\left.(y\partial_y)^2\mathcal J_f\right|_{y=1}.
\]

The Jacobi transformation law gives the weakly holomorphic modular form of weight two

\[
A_f-\frac16E_2Z_f.
\tag{10}
\]

It is holomorphic on the upper half-plane, so its constant coefficient vanishes. One can see this as the residue theorem for the corresponding differential on \(X(1)\). Hence

\[
\sum_r r^2c_f(0,r)
=\frac{d_0}{6}
-4\sum_{s>0}\sigma_1(s)d_{-s}.
\tag{11}
\]

Weight zero gives \(\mathcal J_f(\tau,-z)=\mathcal J_f(\tau,z)\), so \(\sum_r r c_f(0,r)=0\). Combining (9) and (11) gives

\[
\boxed{
\frac{d_0}{12}
=\sum_r\binom r2c_f(0,r)
+2\sum_{s>0}\sigma_1(s)d_{-s}
\in\mathbb Z.
}
\tag{12}
\]

Equation (12) proves the output current divisor for every formal \(f\in\mathbb Z[j]\), without any seed VOA, associativity, or seed arithmetic assumption.

### Exact scalar residue transfer

Let

\[
H(\tau)=B_{0,1}(\tau,0)=B_{0,2}(\tau,0),
\]

and put

\[
D_H=\operatorname{CT}(f(\tau)^3j(\tau)),
\qquad A=\operatorname{CT}(f(3\tau)H(\tau)).
\]

Here \(Z_{V_L}=j\). The two-cusp argument of the [order-three transfer note](order-three-residue-transfer.md) applies to \(f(3\tau)H\): its expansion at infinity is integral, and its other cusp is \(f(\tau/3)B_{1,0}(\tau,0)\), also integral in \(q^{1/3}\). If \(t\) is the critical coefficient in the latter series, then

\[
t\equiv A\pmod{12},
\qquad
d_0=\frac{D_H+2A}{3}+2t.
\]

Consequently the exact residue is

\[
\boxed{
d_0\equiv\frac{D_H+8A}{3}\pmod{24}.
}
\tag{13}
\]

The numerator is divisible by three, as already follows from (7). Equations (12) and (13) imply the purely formal congruence

\[
\boxed{
\operatorname{CT}\!\left(f(\tau)^3j(\tau)
+8f(3\tau)H(\tau)\right)
\equiv0\pmod{36}
\quad\text{for every }f\in\mathbb Z[j].
}
\tag{14}
\]

Thus the numerator needed to compute the output residue already has the required divisibility identically as a character operation.

## Charge boundary

The integral-current assertion is stronger than invariance of a Cartan vector. For this actual construction, a general lattice current \(x\) is integral on the full orbifold if and only if

\[
x\in L,
\qquad (x,a)\in3\mathbb Z.
\tag{15}
\]

The sufficiency is immediate from the shifted momenta. For necessity, a regular orbit of the seed permutation supplies every eigencharacter, so every untwisted lattice momentum occurs in an invariant tensor. In the twisted sector, the seed has \(V_m\ne0\) for every \(m\ge2\): indeed

\[
L_mL_{-m}\mathbf1
=\frac{24n}{12}(m^3-m)\mathbf1\ne0.
\]

Every lattice twisted state can therefore be paired with a seed state in the required residue class to survive the integer-weight projection. Integrality on the actual endpoint forces integrality on every shifted lattice momentum, which gives (15). The companion note records this argument in full.

For example, the invariant current \(x=(\alpha,0,0)\) has norm two but \((x,a)=2\), so it fails (15); twisted states carry fractional charge. The chosen \(h\) avoids this defect. Once the defect is avoided, however, the entire Jacobi construction is integral for arbitrary \(f\), and its current divisor cannot test the seed residue.

Taking the purely formal input \(f=j^n+1\) makes the failure of detection explicit. Its proposed seed critical dimension is \(1\pmod{24}\), while (12) still makes the probe output divisible by twelve. This formal input is not asserted to be a VOA. It proves that the output congruence alone cannot imply \(3\mid n\dim V_n\) when \(3\nmid n\).

No further lattice family or counterexample claim is needed: one actual probe with complete sector control already gives this exact boundary on the current theorem's reach.
