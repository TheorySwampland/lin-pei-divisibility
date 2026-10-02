# Shifted order-nine permutation example

## Result

There is an actual type-zero order-nine lattice orbifold at central charge $96$ for which the fixed-current criterion and the integral commuting quadratic trace criterion both fail. Let $M=E_8$, choose a root $a\in M$, and set

$$
L=M^3\perp M^9,\qquad
\nu=(123)\times(1\,2\,\cdots\,9),\qquad
h=\frac{1}{9}(a,a,a;0,\ldots,0).
$$

On $V_L=V_M^{\otimes12}$, let $\widehat\nu$ be the ordinary tensor-factor permutation and put $g=\widehat\nu e^{2\pi i h_0}$. Then $g$ has actual order nine, its normal-form lattice part has actual order nine and nonzero fixed space, and the canonical orbifold $W=V_L^{\operatorname{orb}(g)}$ exists as a strongly rational holomorphic VOA. The following are exact:

$$
\begin{aligned}
\rho(V_L(g^i))&=35/9 &&(i=1,2,4,5,7,8),\\
\rho(V_L(g^i))&=3 &&(i=3,6),\\
W_1&\cong E_{7,3}\oplus E_{8,9}\oplus\mathbb C,\\
\dim W_1&=382,\\
\dim W_4&=226\,920\,745\,848=24\cdot9\,455\,031\,077.
\end{aligned}
$$

The notation on $W_1$ records the affine levels of its simple summands; the last summand is a one-dimensional abelian Lie algebra. Every integral endomorphism of $L$ commuting with $\nu$ has trace divisible by three. Among self-adjoint such endomorphisms, the ordinary trace image is exactly $6\mathbb Z$, and its localization at three is $3\mathbb Z_{(3)}$. Thus no integral commuting self-adjoint quadratic insertion can have a three-adic unit as its ordinary trace in this example.

This is an obstruction to that auxiliary method, not a counterexample to Lin–Pei divisibility. Here $n=4$, so the required divisor is $24/\gcd(24,2n)=24/\gcd(24,8)=3$; the computed dimension satisfies the stronger divisor $24$.

## Normal form

The lattice is positive definite, even and unimodular of rank $96$. The isometry $\nu$ preserves the union of chosen simple-root systems on the twelve $E_8$ components. Its image in $O(L)/W(E_8)^{12}$ is the permutation with cycle lengths three and nine, of order nine. Consequently its genuine outer order cannot be reduced to three by an inner VOA conjugation. This is within the normal-form scope of [Höhn–Möller, Proposition 2.10 and Theorem 2.13](https://arxiv.org/html/2010.00849v3), which allows rooted lattices; see also [lattice-normal-form.md](lattice-normal-form.md).

The chosen tensor permutation is a standard lift of order nine. Since $h$ is $\nu$-fixed and $9h\in L$, one has $g^9=1$. The permutation component of $g^3$ is still nontrivial, so $g$ has exact order nine. On the first three factors the product of the three torus automorphisms around the cycle is $e^{2\pi i(a/3)_0}$.

The characteristic polynomial and fixed lattice are

$$
\det(X-\nu)=\Phi_1^{16}\Phi_3^{16}\Phi_9^8,
\qquad K=L^\nu=M(3)\perp M(9).
$$

Write a fixed vector as $(x,x,x;y,\ldots,y)$. Its pairing with $h$ is $(a,x)/3$. Hence

$$
K_0=\{(x,x,x;y,\ldots,y):(a,x)\equiv0\pmod3\}.
$$

Every pairing in $K_0$ is divisible by three. Adjacent roots in the $E_7$ subsystem perpendicular to $a$ give pairing $-3$, so the bilinear content is exactly three. The unit-pairing hypothesis of [order-nine-fixed-kernel.md](order-nine-fixed-kernel.md) therefore fails.

## Twisted minimum

Use $Q(x)=(x,x)/2$. The oscillator contribution of a permutation cycle of length $m$ on $V_{E_8}^{\otimes m}$ is $(m-m^{-1})/3$. The general formula in [Höhn–Möller, §3.4](https://arxiv.org/html/2010.00849v3#S3.SS4) adds the minimum over the shifted projected lattice $\pi_\nu(L)-h=(L^\nu)^*-h$; the sign here reflects the opposite convention for the torus exponential. That statement applies at arbitrary rank. See also [Gemünden–Keller, Theorem 3.8](https://arxiv.org/html/1802.10581v1).

For a primitive power $g^i$, the oscillator contribution is

$$
\frac89+\frac{80}{27}=\frac{104}{27}.
$$

The fixed momentum contribution is

$$
\frac13 Q(x-ia/3)+\frac19 Q(y),\qquad x,y\in M.
$$

For $i$ prime to nine, translation by $M$ and sign identify the first coset with $M-a/3$. Its unique minimum occurs at $x=0$ and has $Q(a/3)=1/9$. Indeed, for nonzero $x$ with $Q(x)=m\ge1$, Cauchy–Schwarz gives

$$
Q(x-a/3)\ge(\sqrt m-1/3)^2\ge4/9.
$$

Equality in the final bound occurs only at $x=a$. The second coset has its unique minimum at $y=0$. Thus the actual primitive conformal weight, not merely its residue class, is

$$
\rho_g=\frac{104}{27}+\frac1{27}=\frac{35}{9}.
$$

In particular $9^2\rho_g=315\equiv0\pmod9$, so $g$ has type zero. All six primitive sectors have this minimum and a one-dimensional lowest space.

For $g^3$, the first three lattice factors are individually shifted by $a/3$, while the last nine factors form three cycles of length three. Therefore

$$
\rho_{g^3}=3\cdot\frac19+3\cdot\frac89=3.
$$

Each contributing coset has a unique minimum, so this ground space is also one-dimensional. Replacing the shift by $2a/3$ gives the same result for $g^6$.

All nonidentity twisted modules are positive. Nontrivial eigenspaces of the untwisted module are positive as well because its vacuum is invariant. The type-zero sector labeling and the actual holomorphic extension now follow from [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3). Write $X_{ij}$ for the canonical $g$-eigenspace with eigenvalue $e^{2\pi i j/9}$ in $V_L(g^i)$. Then

$$
\operatorname{wt}(X_{ij})\equiv ij/9\pmod1,
\qquad W=\bigoplus_{i\bmod9}X_{i0}.
$$

## Trace obstruction

There is a direct integral proof. In a factor basis, the diagonal blocks of a commuting endomorphism are equal along each permutation cycle. Its trace is therefore $3\operatorname{tr}(A)+9\operatorname{tr}(B)$ for integral $8\times8$ matrices $A,B$; blocks between distinct factors do not contribute to the trace. This proves divisibility by three, without any self-adjointness assumption.

The modular Jordan proof gives the same obstruction in a form applicable to other lattices. Over $\mathbb F_3$ the module $L/3L$ has eight Jordan blocks of size three and eight of size nine for $N=\nu-1$. A commuting matrix has diagonal blocks commuting with the corresponding single Jordan blocks. Each such diagonal block is a polynomial in its nilpotent Jordan matrix and has constant diagonal. Its trace is its size times that constant, hence zero in $\mathbb F_3$. Off-diagonal blocks contribute nothing. In particular every integral commuting endomorphism has trace zero modulo three.

Self-adjoint integral endomorphisms have even trace on any even unimodular lattice. To see this, let $G$ be an integral Gram matrix and write $C=GS$. Self-adjointness means $C=C^T$, while even unimodularity means that $G^{-1}$ is integral with even diagonal. Thus

$$
\operatorname{tr}S=\operatorname{tr}(G^{-1}C)
=\sum_i(G^{-1})_{ii}C_{ii}+2\sum_{i<j}(G^{-1})_{ij}C_{ij}\in2\mathbb Z.
$$

The trace image is exactly $6\mathbb Z$: for a root $u\in M$, the self-adjoint integral map $T_u(x)=(u,x)u$ has trace two. Apply this same map to each of the first three factors and zero to the last nine. The resulting map commutes with $\nu$ and has trace six. The same proof after localization gives image $3\mathbb Z_{(3)}$.

This blocks the unit-trace hypothesis used in [lattice-order-nine-quadratic.md](lattice-order-nine-quadratic.md) once fixed space and rational shifts are admitted. It does not rule out other inserted traces or other proofs of the desired congruence.

## Weight one

The twisted minima exceed one, so $W_1=(V_L^g)_1$. On the first cycle, a fixed weight-one vector is determined by an element of $E_8$ fixed by $e^{2\pi i(a/3)_0}$. For an $E_8$ root $b$, the possible pairings $(a,b)$ are $-2,-1,0,1,2$, and only zero is divisible by three. The surviving roots form $E_7$, with $126$ roots; all eight Cartan directions survive. Thus this block contributes $E_7\oplus\mathbb C$, of dimension $134$. The diagonal embedding across three factors gives the simple summand level three.

The second cycle gives diagonal $E_8$ at level nine, of dimension $248$. This proves the displayed structure and $\dim W_1=382$.

## Primitive critical sector

For $i=1$ the gap from the primitive minimum to weight four is $1/9$. There are precisely three contributions:

* Keep the minimal momentum and excite the lowest oscillator of the nine-cycle: eight states.
* Keep the first momentum minimal and take a root in the second $E_8$ momentum lattice: $240$ states.
* Replace $x=0$ by $x=a$ in the first momentum coset, which raises its contribution from $1/27$ to $4/27$: one state.

The bound in the minimum proof excludes another first-momentum contribution at this energy. Hence the full weight-four space has dimension $249$. The same count applies to all six primitive powers. Since $i$ is invertible modulo nine, the canonical weight congruence forces every integral-weight vector to have second label zero. Consequently

$$
\dim(X_{i0})_4=249\qquad((i,9)=1).
$$

## Character coefficient

Write $Z_{ij}(\tau)=\operatorname{tr}_{V_L(g^i)}\phi_i(g)^j q^{L_0-4}$ in the canonical normalization. Let $\zeta=e^{2\pi i/3}$ and define the seed functions

$$
B(\tau)=\frac{\theta_M(\tau)}{\eta(\tau)^8},\qquad
A(\tau)=\frac{\sum_{x\in M}\zeta^{(a,x)}q^{Q(x)}}{\eta(\tau)^8},\qquad
T(\tau)=\frac{\theta_{M+a/3}(\tau)}{\eta(\tau)^8}.
$$

The exact lattice counts according to $Q(x)=m$ and $(a,x)\bmod3$ are:

| $m$ | Charge $0$ | Charge $1$ | Charge $2$ |
| --- | ---: | ---: | ---: |
| 0 | 1 | 0 | 0 |
| 1 | 126 | 57 | 57 |
| 2 | 756 | 702 | 702 |
| 3 | 2184 | 2268 | 2268 |
| 4 | 5310 | 6105 | 6105 |

It follows that

$$
\begin{aligned}
B(\tau)&=q^{-1/3}(1+248q+4124q^2+34752q^3+213126q^4+O(q^5)),\\
A(\tau)&=q^{-1/3}(1+77q+650q^2+3576q^3+14883q^4+O(q^5)),\\
T(\tau)&=q^{-2/9}(1+q^{1/3}+56q^{2/3}+134q+O(q^{4/3})).
\end{aligned}
$$

For the last expansion, the shifted theta coefficients through relative degree one are $1,1,56,126$ at degrees $0,1/3,2/3,1$. The oscillator factor adds eight at degree one.

The untwisted insertion functions, including all vacuum powers, are

$$
Z_{00}=B(\tau)^{12},\qquad
Z_{03}=Z_{06}=A(\tau)^3B(3\tau)^3,\qquad
Z_{0j}=A(3\tau)B(9\tau)\quad((j,9)=1).
$$

The primitive insertions have exponents congruent to $-4$ modulo three and therefore have no constant coefficient. The other constants and the invariant projection are

$$
\begin{aligned}
[q^0]Z_{00}&=2\,042\,124\,031\,080,\\
[q^0]Z_{03}&=14\,697\,675,\\
\dim(X_{00})_4
&=\frac{2\,042\,124\,031\,080+2\cdot14\,697\,675}{9}\\
&=226\,905\,936\,270.
\end{aligned}
$$

Applying $S$ to the insertion functions gives the full twisted characters

$$
Z_{10}=T(\tau/3)B(\tau/9),\qquad
Z_{30}=T(\tau)^3B(\tau/3)^3.
$$

The first identity also verifies directly that the primitive ground multiplicity is one and the primitive critical dimension is $1+248=249$.

Putting $x=q^{1/3}$ gives

$$
T(\tau)B(\tau/3)
=q^{-1/3}(1+249x+4428x^2+52898x^3+O(x^4)).
$$

Thus the full cube-twisted weight-four dimension is

$$
D=[x^3](1+249x+4428x^2+52898x^3)^3
=22\,212\,375.
$$

This full dimension must still be canonically projected; dividing it by three without the inserted trace would be incorrect.

## Canonical cube phase

Use the type-zero normalization of [van Ekeren–Möller–Scheithauer, Theorem 5.13](https://arxiv.org/html/1507.08142v3). Since $c=96\in24\mathbb Z$, the scalar vacuum multiplier is trivial, and

$$
Z_{ij}(\gamma\tau)=Z_{(i,j)\gamma}(\tau).
$$

For $\gamma=\left(\begin{smallmatrix}1&0\\3&1\end{smallmatrix}\right)$, the row $(0,1)$ maps to $(3,1)$. The seed transformations are

$$
A(\tau+1)=\zeta^{-1}A(\tau),\quad A(-1/\tau)=T(\tau),\quad
B(-1/\tau)=B(\tau),\quad B(\tau+3)=B(\tau).
$$

The $S$-identities follow directly from Poisson summation on the self-dual lattice, with the insertion becoming the shifted coset. Since

$$
3\gamma\tau=1-\frac1{3\tau+1},\qquad
9\gamma\tau=3-\frac1{\tau+1/3},
$$

one obtains the exact canonical trace

$$
Z_{31}(\tau)
=Z_{01}(\gamma\tau)
=\zeta^{-1}T(3\tau+1)B(\tau+1/3).
$$

Its ground term is $\zeta q^{-1}$. At degree zero the two possible contributions have coefficients one and $248$, and the phases from the two seed exponents cancel before the outside factor. Consequently

$$
[q^0]Z_{31}=249\zeta^{-1}.
$$

On the weight-four subspace of the cube-twisted module, the sector rule allows only $g$-eigenvalues $1,\zeta,\zeta^2$. Hence the trace of $g^2$ is the complex conjugate, and the canonical invariant dimension is

$$
\dim(X_{30})_4
=\frac{D+249\zeta+249\zeta^2}{3}
=\frac{22\,212\,375-249}{3}
=7\,404\,042.
$$

Duality gives the same dimension for $X_{60}$. This phase computation also shows that the one-dimensional cube-twisted ground space is not selected into $X_{30}$; treating its $g$-eigenvalue as one would use the wrong normalization.

Combining the nine selected sectors finally yields

$$
\dim W_4
=226\,905\,936\,270+6\cdot249+2\cdot7\,404\,042
=226\,920\,745\,848.
$$

## Verification

[order-nine-shifted-permutation.py](order-nine-shifted-permutation.py) enumerates the standard coordinate realization

$$
E_8=\{x\in\mathbb Z^8:\textstyle\sum x_i\in2\mathbb Z\}
\cup\{x\in(\mathbb Z+\tfrac12)^8:\textstyle\sum x_i\in2\mathbb Z\}
$$

through norm eight, with $a=(1,-1,0,\ldots,0)$. It reproduces the charge table and all finite coefficient arithmetic using integer operations. The shifted coefficients needed here require only zero and the roots: $3Q(x)+(a,x)\ge3Q(x)-2\sqrt{Q(x)}>3$ for $Q(x)\ge2$. Run from the repository root with:

```sh
uv run research/lin-pei-divisibility/work/order-nine-shifted-permutation.py
```

The script checks coefficients, not the VOA extension theorem or canonical phase; those are established above. The author ran it successfully. The supervisor independently computed all coefficients before reading the certificate, then reviewed the full saved note and script and reran the script successfully. The focused reviewer independently checked the actual minima, trace image, weight-one algebra, modular phase and coefficients, then passed the full saved files and primary-source scope and independently ran the script successfully. Review corrected the statement of the task divisor to $24/\gcd(24,2n)$ and made the shifted fixed-lattice minimum citation explicit. No mathematical issue remains in this example; no claim of universal Lin–Pei divisibility follows from it.
