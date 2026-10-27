# Charged inserted Eisenstein obstruction

Author derivation, 2026-10-27, batch 43. This note constructs a formal modular vector in the exact carrier of [the inserted cusp lattice](charged-inserted-cusp-lattice.md), with integral Fourier coefficients at every cusp and a selected constant that is a unit at both two and three. It is a limitation on a purely modular deduction, not a VOA counterexample. The actual insertion conditions that remain unverified are listed explicitly below.

## Exact carrier

Keep \(N=2nm\), \(k=2N-1=4nm-1\), and take an auxiliary prime

\[
m>\max(2n,3),\qquad m\equiv11\pmod{12}.
\tag{1}
\]

There are arbitrarily large primes in this progression. Set

\[
L=2m,\qquad \eta=e^{2\pi i/L},\qquad e=k-1.
\tag{2}
\]

Thus \(k>2\) is odd and \(e>0\) is even. Let \(\mathcal P_L\) be the primitive row vectors in \((\mathbb Z/L)^2\). The required carrier consists of functions satisfying

\[
G_v|_k M=G_{vM},\qquad G_{-v}=-G_v
\quad(v\in\mathcal P_L).
\tag{3}
\]

Its original selected constant is the constant at

\[
v_0=(m+1,m).
\tag{4}
\]

The construction below has source scaling factor one. Consequently a modular inference of an extra factor of two or three from this carrier and all-cusp Fourier integrality alone is false.

## Integral Eisenstein family

For \(v=(a,b)\in\mathcal P_L\), define the absolutely convergent Eisenstein series

\[
E_{a,b}(\tau)=
\frac{L^k(k-1)!}{(-2\pi i)^k}
\sum_{\substack{(r,s)\in\mathbb Z^2\\(r,s)\equiv(a,b)\ (L)}}
(r\tau+s)^{-k}.
\tag{5}
\]

The zero pair never occurs because \((a,b)\) is primitive. Changing the summation row by right multiplication gives

\[
E_v|_k M=E_{vM},\qquad E_{-v}=-E_v.
\tag{6}
\]

Let

\[
\operatorname{Li}_{-e}(x)
=\left(x\frac{d}{dx}\right)^e\frac{x}{1-x}.
\tag{7}
\]

This is a rational function with integral numerator and denominator dividing \((1-x)^{e+1}\). The exact Fourier expansion is

\[
\begin{aligned}
E_{a,b}(\tau)
={}&\mathbf1_{a=0}\operatorname{Li}_{-e}(\eta^b)\\
&+\sum_{\substack{r>0\\r\equiv a\ (L)}}\sum_{t\geq1}
t^e\eta^{bt}q^{rt/L}\\
&-\sum_{\substack{r>0\\r\equiv-a\ (L)}}\sum_{t\geq1}
t^e\eta^{-bt}q^{rt/L}.
\end{aligned}
\tag{8}
\]

The first term in (8) is omitted when \(a\ne0\). For completeness, the needed Lipschitz identity is

\[
\sum_{s\in\mathbb Z}(z+s)^{-k}
=\frac{(-2\pi i)^k}{(k-1)!}
\sum_{t\geq1}t^{k-1}e^{2\pi itz},
\qquad\operatorname{Im}z>0.
\tag{9}
\]

It follows by differentiating the partial-fraction expansion of \(\pi\cot(\pi z)\), or from [Henrik Bachmann, *Multiple zeta values*, Proposition 6.1](https://www.henrikbachmann.com/uploads/7/7/6/3/77634444/mzv_2025_lecture_notes_v23.pdf). Apply (9) to \(z=(r\tau+b)/L\) for \(r>0\). For \(r<0\), negate both coordinates and use oddness of \(k\), producing the minus sign in (8). The \(r=0\) term is the boundary value of the same identity and gives (7) at \(\eta^b\).

If \(a=0\), primitivity says that \(b\) is a unit modulo \(L\). Each \(1-\eta^b\) is a cyclotomic unit, because

\[
\operatorname{Norm}_{\mathbb Q(\eta)/\mathbb Q}(1-\eta)
=\Phi_{2m}(1)=\Phi_m(-1)=1.
\tag{10}
\]

Thus every coefficient in (8), including its constant, lies in \(\mathbb Z[\eta]\). There are no negative powers. Equation (6) proves the same assertions at every cusp, with the usual cusp local parameter. This proves all-cusp Fourier integrality directly; no claim about an integral extension across the interior of a modular stack is needed or made.

## Symplectic transform

Define

\[
\boxed{G_v=\sum_{w\in\mathcal P_L}
\eta^{\det(v,w)}E_w.}
\tag{11}
\]

This finite transform commutes with \(\operatorname{SL}_2(\mathbb Z)\). Indeed, after setting \(w'=wM\),

\[
\det(v,w'M^{-1})=\det(vM,w').
\tag{12}
\]

Equations (6), (11) and (12) prove exactly (3). Replacing \(w\) by \(-w\) proves \(G_{-v}=-G_v\). Every coefficient at every cusp is still an algebraic integer, and every component is holomorphic there.

Only the summands \(w=(0,b)\), with \(b\) a unit modulo \(L\), contribute to the selected constant. Hence

\[
\begin{aligned}
K:=[q^0]G_{v_0}
&=\sum_{b\in(\mathbb Z/L)^\times}
\eta^{(m+1)b}\operatorname{Li}_{-e}(\eta^b)\\
&=-\sum_{\substack{x^m=-1\\x\ne-1}}
x\operatorname{Li}_{-e}(x).
\end{aligned}
\tag{13}
\]

For the second equality, \(b\) is odd and
\(\eta^{(m+1)b}=-\eta^b\). The roots in the last sum are precisely the primitive \(2m\)-th roots. Their set is Galois-stable. Therefore \(K\) is rational; by the integrality already proved, it is an integer.

## Dyadic residue

Modulo a prime above two, \(t^e\equiv t\) for every integer \(t\), so the rational-function identity obtained from the generating series is

\[
\operatorname{Li}_{-e}(x)
\equiv\frac{x}{(1-x)^2}\pmod2.
\tag{14}
\]

All denominators are units by (10). The roots in (13) reduce bijectively to \(\mu_m\setminus\{1\}\); the odd integer \(m\) keeps them distinct. Consequently,

\[
\begin{aligned}
K&\equiv\sum_{\substack{x^m=1\\x\ne1}}
\frac{x^2}{(1-x)^2}\\
&=\left(\sum_{\substack{x^m=1\\x\ne1}}
\frac{x}{1-x}\right)^2
\equiv\frac{m-1}{2}\pmod2.
\end{aligned}
\tag{15}
\]

The exact pairing identity

\[
\frac{x}{1-x}+\frac{x^{-1}}{1-x^{-1}}=-1
\tag{16}
\]

gives the last congruence. Since \(m\equiv3\pmod4\),

\[
\boxed{K\equiv1\pmod2.}
\tag{17}
\]

## Ternary residue

Because \(e>0\) is even,

\[
\operatorname{Li}_{-e}(x)
\equiv\operatorname{Li}_{-2}(x)
=\frac{x(1+x)}{(1-x)^3}\pmod3.
\tag{18}
\]

The same rational identity also follows from \(t^e\equiv t^2\pmod3\). To evaluate the sum without any residue-field choice, introduce

\[
\Lambda_e(T)=\sum_{\ell\geq1}(m\ell-1)^eT^\ell.
\tag{19}
\]

It is a rational function with integral numerator and denominator dividing \((1-T)^{e+1}\). Root filtering gives the rational identity

\[
\sum_{x^m=T}x\operatorname{Li}_{-e}(x)=m\Lambda_e(T).
\tag{20}
\]

Indeed, the coefficient with power \(r\) in the polylogarithm survives the root sum exactly when \(m\mid r+1\), leaving \(r=m\ell-1\). Since \(e\) is positive and even, \(\operatorname{Li}_{-e}(-1)=0\): the inversion relation
\(\operatorname{Li}_{-e}(x^{-1})=-\operatorname{Li}_{-e}(x)\)
proves this directly. Adding the missing root \(-1\) to (13) therefore gives

\[
K=-m\Lambda_e(-1).
\tag{21}
\]

The denominator at \(T=-1\) is a power of two, so reduction modulo three is legitimate. If \(m\equiv2\pmod3\), then

\[
\Lambda_e(T)\equiv
\sum_{\ell\geq1}(\ell+1)^2T^\ell
=\operatorname{Li}_{-2}(T)
+2\operatorname{Li}_{-1}(T)+\operatorname{Li}_0(T)
\pmod3.
\tag{22}
\]

At \(T=-1\), the three terms have values \(0\), \(-1/4\) and \(-1/2\), respectively. The right side of (22) is therefore \(-1\). It follows that

\[
\boxed{K\equiv m\equiv2\pmod3.}
\tag{23}
\]

For comparison, \(m\equiv1\pmod3\) instead gives the series with \((\ell-1)^2\) and residue zero. The progression in (1) is exactly what makes both (17) and (23) units. This is one symbolic construction for all admissible weights, not a scan of VOA or orbifold families.

## Original trace coordinate

Use the Chinese remainder labeling of the cusp-lattice note to write \(G_{\mathrm A},G_{\mathrm B},G_{\mathrm C}\). Define their three values at the omitted first index \((a,j)=(0,0)\) to be zero. Recover the original trace coordinates by

\[
\begin{aligned}
x_{a,b}&=\frac1m\sum_j\zeta_m^{-jb}G_{\mathrm A}(a,j),\\
y_{a,b}&=\frac1m\sum_j\zeta_m^{-jb}
\bigl(G_{\mathrm B}(a,j)+G_{\mathrm C}(a,j)\bigr),\\
z_{a,b}&=\frac1m\sum_j\zeta_m^{-jb}
\bigl(G_{\mathrm B}(a,j)-G_{\mathrm C}(a,j)\bigr).
\end{aligned}
\tag{24}
\]

These functions satisfy exactly the tensor-product inserted \(S,T\) matrices, the charge antisymmetry and the four-component reflection relation \((x,-x,y,z)\). They are coefficientwise integral at primes above two and three because \(m\) is a unit there.

More strongly, their raw reflection coordinates

\[
(2x,y+z,y-z)
\tag{25}
\]

lie in the strongest stable lattice \(2\mathcal O^3\), after or before the tame Fourier transform. This retains the dyadic index issue and satisfies more than mere integrality of \(x,y,z\). It does not exploit the stable enlargement to divide the original coordinate by two.

For \(G_{\mathrm A}(1,j)\), the first coordinate of the primitive vector is always \(m+1\), so its constant in (13) is \(K\), independently of \(j\). Fourier inversion now gives

\[
\boxed{[q^0]x_{1,0}=K\in\mathbb Z,
\qquad K\equiv1\pmod2,
\qquad K\equiv2\pmod3.}
\tag{26}
\]

Thus the original component itself is a unit; a doubled selector or a permutation-invariant sum has not been substituted for it. The \(T\)-phases also imply \([q^0]z_{a,b}=0\), and (25) then makes all surviving \([q^0]y_{a,b}\) even at two, exactly as required by the strongest constant-term criterion in the companion note.

## Scope of the obstruction

The construction verifies the complete homogeneous \(t=0\) modular carrier, the original target coordinate, its charge and reflection symmetries, the universal \(T\)-support, holomorphy and Fourier integrality at every cusp, and the strongest stable reflection lattice at two. Holomorphy is stronger than the baseline allowance of finitely many poles; in particular it satisfies the actual no-negative-power bound for the original \(x_{a,0}\) with \(a\ne0\).

The following actual insertion constraints are **not** verified:

* A realization as \(w=\mathcal C_{Q,0}+r\mathcal C_{Q,0}\) for an actual VOA and the prescribed top coevaluation, including its original Gram conductor.
* A realization of the individual components as traces on the particular \(U_{a,b}\), \(A^R\), and \(A(R)^\pm\) modules of a given seed VOA, with all of their actual low-energy spectral gaps and multiplicity constraints. The \(T\)-phases alone record only fractional support.
* An extension to the complete integer-valued polynomial \(\mathcal C_Q(t)\), its coupled neutral family \(\mathcal C_J(t)\), their factorial conversion, the original endpoint relation, and all retained regular and singular state-product identities.
* The actual twisted-mode relations linking the Casimir to the regular return and fractional modes, or any stronger coevaluation and OPE relation that would exclude this formal Eisenstein component.
* An integral geometric extension through the interior or bad fiber of a moduli problem, if such a structure is supplied by an actual VOA. All-cusp Fourier integrality by itself is the property proved here.

Therefore (26) is not a counterexample to Lin–Pei divisibility and does not settle the actual Ward remainder. It proves that exact modular covariance, elliptic equations, ordinary all-cusp Fourier integrality and the retained reflection lattice do not alone force its missing factors. A positive argument needs an additional actual insertion constraint from the list above or another demonstrably stronger arithmetic structure. The finite cusp criterion remains useful for normalization, but it is not that missing constraint by itself.
