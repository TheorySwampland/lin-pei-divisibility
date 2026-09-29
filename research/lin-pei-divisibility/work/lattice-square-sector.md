# Square sector in order four

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown style skill is applied. This note refines the [order-four theorem](lattice-order-four.md) and [characteristic-shift calculation](lattice-order-four-shift.md). It does not assert the missing odd-\(n\) divisibility result.

The later [square-parity theorem](lattice-square-parity.md) sharpens the actual defect bound, excluding the small square defects discussed below in this type-zero odd-\(n\) family, and reduces its remaining congruence to \(48\mid P_L(0)\). The independent shadow and Gaussian-shell results below remain valid; they are no longer needed to handle those excluded small-defect branches.

## Exact inserted trace

Let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order four and type zero on the positive-definite even unimodular lattice VOA \(V_L\), with \(\operatorname{rank}L=24n\) and \(h\) fixed by \(\nu\). Write \(r,t,s,s\) for the multiplicities of \(1,-1,i,-i\), and put \(K=L^\nu\). Write

\[
A_K=K^*/K\cong(\mathbb Z/2)^A\oplus(\mathbb Z/4)^{q_4}.
\]

The exact canonical square-sector insertion satisfies

\[
\boxed{T(2,1)\in 2^{(s-q_4)/2}\mathbb Z((q)).}
\tag{1}
\]

Its coefficients are differences of the two canonical integer-weight eigencomponents, not dimensions of the full integer-weight square twist. In the notation of the earlier note,

\[
T(2,1)=\operatorname{ch}X_{20}-\operatorname{ch}X_{22}.
\tag{2}
\]

Indeed the \(i\operatorname{ch}X_{21}\) and \(-i\operatorname{ch}X_{23}\) terms cancel by contragredience. [EMS, the modular covariance following Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5), fixes the phase: for \(\gamma=\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)\), one has \(T(2,1)=G_1|\gamma\), since \(c=24n\) and the type is zero.

Here is the finite Gauss calculation behind (1). Set \(z=\tau+1/2\). Splitting the theta sum modulo \(2K\), then applying Poisson summation, gives

\[
\theta_{K,h}(\gamma\tau)
=\frac{(-iz)^{r/2}}{\sqrt{\det K}}
\sum_{\lambda\in K^*}C_\lambda
 e^{\pi izB(\lambda-2h,\lambda-2h)},
\]

\[
C_\lambda=\sum_{\alpha\in K/2K}
(-1)^{B(\alpha,\alpha)/2+B(\lambda,\alpha)}.
\tag{3}
\]

The radical of \(B\bmod2\) has dimension \(A+q_4\), so its quadratic Gauss sums are zero or \(\pm2^{(r+A+q_4)/2}\). The eta transformation contributes the positive scalar \(2^{(s-r)/2}\), and division by \(\sqrt{\det K}=2^{(A+2q_4)/2}\) leaves the scalar in (1). All remaining coefficient factors are algebraic integers. The exact integer coefficients in (2) therefore give the asserted ordinary divisibility. The exponent is nonnegative because \(q_4\le s\), as proved in the earlier note; it is integral because \(r-(A+q_4)\) is even, \(A+2q_4\equiv t+s\pmod2\), and \(r+t\) is even.

## Explicit formula at full content four

Suppose \(B(K,K)\subset4\mathbb Z\), with \(r>0\). Then \(P=(K,C)\), where \(C=B/4\), is integral unimodular. Let \(w\in K\) be characteristic for \(P\). The actual order-four condition gives \(h\equiv w/8\pmod{K^*}\), including the case where this shift cancels an order-eight standard lift. Put

\[
t=r+x,\qquad s=r+y,
\qquad a=x/2,\qquad v=y/2.
\]

The preceding characteristic-shift note proves that \(x,y\) are nonnegative even integers and, for odd \(n\),

\[
a\equiv4\pmod8.
\tag{4}
\]

Define \(\phi(q)=\prod_{m\ge1}(1-q^m)\),

\[
t_p=\frac{C(p,p)+C(p,w)}2\in\mathbb Z,
\qquad
\lambda_0=\frac{C(w,w)+r+y}{8}\in\mathbb Z.
\]

The complete phase and Euler product are

\[
\boxed{
T(2,1)=2^{y/2}(-1)^{\lambda_0}q^{\lambda_0-n}
\left(\sum_{p\in P}(-1)^{t_p}q^{t_p}\right)
\frac{\phi(q)^{r+x+y}\phi(q^4)^{r+y}}
{\phi(q^2)^{x+3r+2y}}.
}
\tag{5}
\]

For the phase, type zero gives \(2r+y\equiv0\pmod8\); the characteristic-vector norm congruence \(C(w,w)\equiv r\pmod8\) then makes \(\lambda_0\) integral. The [eta transformation formula](https://dlmf.nist.gov/27.14#E14) gives, before Euler-product expansion,

\[
T(2,1)=2^{y/2}e^{-\pi i(2r+x)/12}
\theta_{P+w/2}(\tau+1/2)
\frac{\eta(\tau)^x\eta(2\tau)^{y-x}}
{\eta(\tau+1/2)^{r+y}}.
\tag{6}
\]

When \(P\) is odd, the involution \(p\mapsto-p-w\) preserves \(t_p\) and has no fixed point: a fixed point would imply \(w\in2P\), making \(P\) even. Consequently (5) has the additional coefficient factor two in the odd case. The prefactor is \(2^{y/2}\); the bound on the full twisted multiplicity \(D=2^{(x+y)/2}\) does not replace it.

There is also a useful constant-coefficient congruence which needs no assumption on the minus-one lattice. Since

\[
G_1=\theta_P(4\tau+1)
\theta_4(2\tau)^a
\frac{\eta(2\tau)^{y-a}}{\eta(4\tau)^{r+y}},
\]

and \(\theta_4(2\tau)^a\equiv1\pmod8\) by (4), the remaining product is \(q^{-n}\) times an integral series in \(q^2\). Thus

\[
\boxed{n\text{ odd}\quad\Longrightarrow\quad8\mid\operatorname{CT}G_1.}
\tag{7}
\]

## Glue when the minus-one pairing is even

Continue to assume full content four, and suppose every pairing on \(N=L\cap\ker(\nu+1)\) is even. Put \(F=L^{\nu^2}\), of rank \(R=r+t\). Then

\[
\boxed{F=(J,2C_J),\quad J\text{ integral unimodular},
\quad C_J(u,\nu u)\in2\mathbb Z\ (u\in J).}
\tag{8}
\]

The form \(C_J(\ ,\nu\ )\) is even unimodular of signature \((r,t)\). The positive-definite form \(C_J\) itself need not be even.

To prove (8), let \(\Gamma\subset A_K\oplus A_N\) be the graph glue defining \(F\) over \(K\perp N\). Its two projections are injective. Since \(\nu\) restricts to an involution on \(F\), its projection \(\Gamma_K\) lies in \(A_K[2]\). Here \(A_K=(\mathbb Z/4)^r\). If \(\Gamma_K\) were proper, there would be an element \(\alpha\in A_K\) of order four orthogonal to \(\Gamma_K\). The class \((\alpha,0)\) would lie in \(\Gamma^\perp\), while \((2\alpha,0)\notin\Gamma\) by injectivity of the projection onto \(A_N\). It would therefore have order four in \(A_F=\Gamma^\perp/\Gamma\), contrary to the elementary two-primary discriminant of the involution-fixed lattice \(F\). Hence \(\Gamma_K=A_K[2]\).

Both projections of \(\Gamma^\perp\) are surjective, by nondegeneracy of the two discriminant pairings. The inclusion \(2\Gamma^\perp\subset\Gamma\) and surjectivity onto \(A_K\) now show \(\Gamma_N=2A_N\). The exponent of \(A_N\) divides four, and even pairing means all its Smith invariants are two or four. Consequently

\[
A_N\cong(\mathbb Z/2)^{t-r}\oplus(\mathbb Z/4)^r,
\quad |\Gamma|=2^r,
\quad \det F=2^{r+t}.
\]

As \(A_F\) has exponent two and rank \(r+t\), every Smith invariant of its Gram matrix is two. Thus its Gram matrix is twice an integral unimodular matrix.

Let \(M=L\cap F_{\mathbb Q}^{\perp}\). The unimodular glue anti-isometry \(A_F\to A_M\) is \(\nu\)-equivariant. For \(z\in F^*\), choose a matching \(z'\in M^*\). Since \(\nu^2=-1\) on \(M\), its orthogonality gives \(B(z',\nu z')=0\). Discriminant bilinearity yields \(B(z,\nu z)\in\mathbb Z\). Taking \(z=u/2\), using \(F^*=F/2\), proves \(C_J(u,\nu u)\in2\mathbb Z\), completing (8).

The discriminant rank of \(F\) is at most \(\operatorname{rank}M=2s\). Hence

\[
r+t\le2s,
\qquad x\le2y.
\tag{9}
\]

For odd \(n\), (4) implies \(x\ge8\), so \(y\ge4\). If \(P\) is even, \(8\mid r\), and the rank and type congruences give \(8\mid y\), hence \(y\ge8\). Combining this with (5) gives

\[
\boxed{8\mid T(2,1)\text{ coefficientwise}.}
\tag{10}
\]

In the even-\(P\) case its coefficients are in fact divisible by sixteen.

## Full square character

The vector \(w\) above is characteristic for \(J\) as well as for \(P\). Indeed \((1+\nu)F=K\): the projection of \(F\) onto \(K\) is \(K/2\). For \(u\in F\), put \(k=(1+\nu)u\). Then

\[
C_P(k,k)=C_J(u,u)+C_J(u,\nu u)
\equiv C_J(u,u)\pmod2,
\qquad C_P(w,k)=C_J(w,u).
\]

Thus the characteristic equation for \(P\) gives the one for \(J\).

On \(V_F\), the restriction of \(\widehat\nu\) is a standard lift of its involution, whose square is the identity because \(B_F(u,\nu u)\) is even. Therefore the square automorphism has fixed shift \(w/4\pmod{F^*}\). Its momentum coset is

\[
F^*-w/4=\tfrac12(J-w/2).
\]

Let \(S_J=J+w/2\) be the shadow coset. Set

\[
d=s-R/2=y-x/2\ge0.
\]

The exact square twining and full twisted character are

\[
G_2=\theta_J(2\tau+1)
\frac{\eta(\tau)^{2d}}{\eta(2\tau)^{R+2d}},
\qquad
H_2=2^d\theta_{S_J}(\tau/2)
\frac{\eta(\tau)^{2d}}{\eta(\tau/2)^{R+2d}}.
\tag{11}
\]

Here \(d\) is even, and

\[
R+d=12n.
\tag{12}
\]

For odd \(n\), these formulas give coefficientwise divisibility of \(H_2\) by sixteen if \(d\ge4\). If \(d=2\), (12) makes \(J\) odd; its shadow has no zero vector, so pairing opposite momenta gives a further factor two and \(8\mid H_2\) coefficientwise. The remaining case is

\[
d=0,\quad R=12n\equiv4\pmod8,
\qquad
H_2=\frac{\theta_{S_J}(\tau/2)}{\eta(\tau/2)^R}.
\tag{13}
\]

The coefficientwise shadow divisibility by eight is false for general odd unimodular lattices of rank \(4\pmod8\). The needed constant coefficient does satisfy divisibility by eight, as proved next.

## Shadow constant

For any positive-definite integral unimodular lattice \(J'\) of rank \(12n\), with \(n\) odd, write

\[
Z_{J'}=\theta_{J'}/\eta^{12n},
\qquad Z_{S_{J'}}=\theta_{S_{J'}}/\eta^{12n}.
\]

Then

\[
\boxed{8\mid\operatorname{CT}Z_{J'},\quad
8\mid\operatorname{CT}Z_{S_{J'}},\quad
\operatorname{CT}(Z_{J'}+Z_{S_{J'}})\equiv0\pmod{24}.}
\tag{14}
\]

The rank is \(4\pmod8\), so \(J'\) is odd. Its even sublattice \(J'_0\) has determinant four and discriminant form the anisotropic Klein four group. For its three nonzero cosets, let \(C_i=\theta_{J'_0+\mu_i}/\eta^{12n}\), and put \(A_i=\operatorname{CT}C_i\). Their differences \(C_i-C_j\) are scalar modular functions for the full modular group: the three nonzero discriminant classes have quadratic value \(1/2\), and a difference of their theta components has the same \(S,T\) multipliers as \(\eta^{12n}\).

The same statement holds with a lattice Jacobi variable. For \(u,v\in J'_0\), the mixed-current correction

\[
\operatorname{Tr}_{i-j}(u_0v_0q^{L_0-n/2})
-\frac{B(u,v)}{12}E_2(C_i-C_j)
\]

is a scalar weakly holomorphic modular form of weight two and has zero constant coefficient. Charges are integral, and opposite momenta in each self-inverse coset pair the mixed traces into even integers. The [mixed-current argument](trace-review.md#integral-current-extension) therefore gives \(24\mid B(u,v)(A_i-A_j)\). The pairing content of \(J'_0\) is one: otherwise a prime dividing every Gram entry would have its twelfth power dividing its determinant four. Taking a Bézout combination of pairings proves

\[
A_i\equiv A_j\pmod{24}.
\tag{15}
\]

For the remaining congruence, set \(f=(\theta_3/\eta)^{12}\) and \(X=(\theta_2/\eta)^{12}\). The integral unimodular theta expansion, recorded in [Harada, equations (1)–(2), printed page 3](https://www.math.is.tohoku.ac.jp/~mharada/Paper/long-shadow.pdf), gives a finite Laurent polynomial

\[
Z_{J'}=\sum_r a_r f^{n-r},\qquad
Z_{S_{J'}}=\sum_r(-1)^r a_r X^{n-r},
\qquad a_r\in\mathbb Z.
\tag{16}
\]

Indeed \(\theta_{J'}=\sum_r a_r\theta_3^{12n-8r}\Delta_8^r\), with integral coefficients obtained successively from the leading term \(\Delta_8=q^{1/2}+\cdots\), and \(\Delta_8/\theta_3^8=1/f\). With \(t=q^{1/2}\),

\[
f=t^{-1}\prod_{m\text{ odd}}(1+t^m)^{24},
\qquad X=4096q\prod_{m\ge1}(1+q^m)^{24}.
\]

For \(k>0\), logarithmic differentiation of the product in \(f^k\), followed by cancellation of \(k\) in the exact coefficient recurrence, proves \(24\mid\operatorname{CT}f^k\). Thus \(\operatorname{CT}Z_{J'}\equiv a_n\pmod{24}\). The positive powers of \(X\) have zero constant coefficient. For its negative powers use

\[
T=q^{-1}\prod_{m\ge1}(1+q^m)^{-24}.
\]

The shadow character's integral principal part forces the coefficients of its finite negative-power contribution, rewritten as a polynomial in \(T\), to be integers, by descending leading-term cancellation. The same logarithmic-derivative recurrence proves \(24\mid\operatorname{CT}T^k\) for \(k>0\). Since \(n\) is odd, this gives \(\operatorname{CT}Z_{S_{J'}}\equiv-a_n\pmod{24}\).

Finally \(\operatorname{CT}Z_{J'}=A_1\): the even sublattice character has only half-integral powers of \(q\). The shadow constant is \(A_2+A_3\). Hence (15) and the preceding sum congruence yield \(3A_i\equiv0\pmod{24}\), proving (14).

Apply this with \(J'=J\perp\mathbb Z^d\), of rank \(12n\) by (12). The theta identities \(\theta_4(2\tau)=\eta(\tau)^2/\eta(2\tau)\) and \(\theta_2(\tau/2)=2\eta(\tau)^2/\eta(\tau/2)\) rewrite (11) as

\[
G_2=-Z_{J'}(2\tau+1),\qquad
H_2=Z_{S_{J'}}(\tau/2).
\]

Consequently the complete full-content-four, even-minus-pairing branch has

\[
\boxed{8\mid\operatorname{CT}G_2,\qquad
8\mid\operatorname{CT}H_2.}
\tag{17}
\]

The shadow lemma and its virtual mixed-current proof passed an independent review. A second verification uses [Borcherds, Theorem 11.2](https://math.berkeley.edu/~reb/papers/aut/aut.pdf). Coefficientwise divisibility is genuinely stronger and false: [Harada's actual rank-36 example](https://www.math.is.tohoku.ac.jp/~mharada/Paper/dim36.pdf) has shadow \(2t+840t^3+\cdots\), with \(t=e^{\pi i\tau}\), but the relevant constant is \(840+36\cdot2=912\), divisible by eight.

There is a compatible zero-fixed-rank boundary. If \(K=0\) and the minus-one lattice has even pairing, then \(F=N\) is already elementary two-primary, and its even pairing gives \(F=\sqrt2J\) with \(J\) unimodular. The same equivariant glue argument gives evenness of \(J\), since \(\nu=-1\) on \(F\). Thus \(8\mid R=t\). The shift is zero, and (11) holds with \(w=0\), while \(d=s-t/2\ge0\) and \(R+d=12n\). For odd \(n\), \(d\equiv4\pmod8\). The reduction to \(J\perp\mathbb Z^d\) and (17) therefore still holds. Type zero gives \(8\mid s\), so the inserted trace has at least a factor sixteen by (1), and the proof of (7) applies with \(r=0\). The same final parity below remains unresolved; this boundary does not eliminate it.

## Remaining parity and review

Write \(z=\operatorname{CT}Z\), \(a_1=\operatorname{CT}G_1\), \(b=\operatorname{CT}G_2\), \(c=\operatorname{CT}H_2\), and \(t_{21}=\operatorname{CT}T(2,1)\). The canonical components are exactly

\[
\dim(X_{00})_n=\frac{z+2a_1+b}{4},
\qquad
\dim(X_{20})_n=\frac{c+t_{21}}2.
\tag{18}
\]

In this full-content-four branch the odd twisted multiplicity is divisible by sixteen. Equations (7) and (10) therefore reduce the remaining target to

\[
z+b+2c\equiv0\pmod{16}.
\tag{19}
\]

Equivalently the intermediate involution orbifold must have distinguished-grade dimension divisible by twenty-four. By (17), this is

\[
\boxed{z+b\equiv0\pmod{16}.}
\tag{20}
\]

In particular \(8\mid b\), \(8\mid c\), and \(24\mid z\) do not separately imply (20). The exact identity \(d_U=(z+b)/2+c\) retains the missing parity between \(z/8\) and \(b/8\). Another useful form, with \(E=\dim(X_{10})_n=\dim(X_{30})_n\), is

\[
d_W=\frac{d_U+a_1+t_{21}}2+2E.
\]

Here \(a_1,t_{21}\) are divisible by eight and \(E\) by sixteen, so the same unresolved requirement is \(8\mid d_U\). None of the established constant-coefficient congruences supplies it automatically.

The Gauss calculation, its eta phases, and (5) passed a focused independent review. Formula (5) reproduces the recorded rank-120 example's constant coefficient \(-12160\). A separate fresh review passed the gluing argument, characteristic-vector transfer, standard-lift square, and square-shadow formulas. The supervising arithmetic reviewer independently read back the assembled proof and the zero-fixed-rank boundary. No universal order-four or unrestricted Lin–Pei conclusion is claimed.

## Gaussian shell obstruction

At \(d=0\), the complementary lattice is also \(\sqrt2J''\), where \(J''\) is integral unimodular of rank \(12n\) and carries a complex structure. That extra symmetry does not force its odd-norm shell counts to be divisible by eight.

For an explicit rank-36 counterexample to that auxiliary assertion, let \(B_{17}\) be the odd unimodular lattice with root system \(A_{11}E_6\) in [Elkies, Lattices and codes with long shadows, the table on printed page 3](https://arxiv.org/pdf/math/9906086). It also has this direct construction. Extend \(A_{11}\perp E_6\) by the class \((\lambda_2,\mu)\), where \(\lambda_2^2=5/3\), \(\mu^2=4/3\), and their orders in the discriminant groups are six and three. The extension has index six, determinant \(36/6^2=1\), and integral generator norm three. Its five nontrivial glue cosets have minima \(3,4,3,4,3\), so it has no norm-one vector.

Now set \(A=\mathbb Z\perp B_{17}\) and \(J''=A\perp A\). The isometry \(I(x,y)=(-y,x)\) satisfies \(I^2=-1\), yet \(J''\) has exactly four norm-one vectors. Thus Gaussian symmetry alone gives no factor eight for odd-norm shells. This example does not establish that this \(J''\) admits all the additional gluing needed in the order-four problem; it identifies a failure of the proposed standalone shell-count implication.
