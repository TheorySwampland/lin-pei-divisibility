# Genus-two arithmetic

Status: a conditional divisibility theorem, an exact integral Fourier countertest, and an actual sewing-coordinate countertest. The Fourier-integrality premise is not universal: the subsequent [actual nonintegrality theorem](genus-two-nonintegrality.md) disproves it for the VOA class in the [fixed problem](../input/problem.md). The conditional theorem and the verified actual classes below remain valid. This continues the [geometry route](geometry-route.md) and the distinction between integral forms and normalized sewing in [geometric integrality](geometric-integrality.md).

## Conditional theorem

Put
\[
d(n)=\frac{12}{\gcd(12,n)},\qquad
f=\Delta^nP(j)\in M_{12n}(\mathrm{SL}_2(\mathbb Z)),
\qquad P\in\mathbb Z[j],\quad\deg P\leq n.
\]
Let \(W\) be the Witt restriction to a block-diagonal period matrix. Suppose there is a Siegel modular form
\[
F\in M_{12n}(\mathrm{Sp}_4(\mathbb Z))_{\mathbb Z},
\qquad W(F)=f\otimes f,
\tag{1}
\]
where the subscript means that **every Siegel Fourier coefficient is integral**. Then
\[
\boxed{d(n)\mid P(0)^2.}
\tag{2}
\]

Consequently, if \(P(j)\) is the character of the specified VOA of charge \(24n\), (1) implies the full target whenever \(n\) is even. For odd \(n\), it implies
\[
\frac{d(n)}2\mid\dim V_n.
\tag{3}
\]
Here the [constant-term lemma](modular-route.md#constant-term-lemma) gives \(\dim V_n\equiv P(0)\pmod{24}\). For even \(n\), \(d(n)\in\{1,2,3,6\}\) is squarefree; for odd \(n\), \(d(n)\in\{4,12\}\).

**Proof.** Igusa's integral ring theorem gives fourteen homogeneous generators
\[
X_4,X_6,X_{10},X_{12},Y_{12},X_{16},X_{18},X_{24},
X_{28},X_{30},X_{36},X_{40},X_{42},X_{48}.
\]
The explicit definitions and integral generation are stated in [Kikuta, Section 2.4 and Theorem 2.2](https://arxiv.org/pdf/1903.12036#page=6). Use the primitive normalization
\[
Y_{12}=\frac{X_4^3-X_6^2}{1728}+144X_{12},
\qquad W(X_{12})=12\Delta\otimes\Delta.
\]
The second identity and the Witt images of the basic generators are recorded in [Kikuta–Takemori, Section 4.3, equations (4.3)–(4.4)](https://arxiv.org/html/1508.01610#S4.SS3).

Apply \(W\), then set \(e_4=0\) in both elliptic factors, using the graded elliptic relation
\[
e_4^3-e_6^2=1728\Delta.
\]
Write
\[
z=\Delta\otimes\Delta,\qquad s=e_6\otimes e_6,
\qquad s^2=1728^2z.
\]
Perform this graded-ring specialization over \(\mathbb Q\), where \(z^n\ne0\). Integrality enters through the integer coefficients in the Igusa-generator expression. Direct substitution in the generator definitions gives:

| Generator | Specialized Witt image |
| --- | --- |
| \(X_6\) | \(s\) |
| \(X_{12},X_{24},X_{36},X_{48}\) | \(12z,6z^2,4z^3,3z^4\) |
| \(X_{18},X_{30},X_{42}\) | \(sz,sz^2,sz^3\) |
| \(X_4,X_{10},Y_{12},X_{16},X_{28},X_{40}\) | \(0\) |

For example, the definitions give \(W(X_{24})=(12z)^2/24=6z^2\), \(W(X_{36})=(12z)(6z^2)/18=4z^3\), and \(W(X_{48})=((12z)(4z^3)-(6z^2)^2)/4=3z^4\).

Express \(F\) as an integral polynomial homogeneous of weight \(12n\) in these generators. In every surviving monomial, the number of factors involving \(s\) is even, since their weights are \(6\pmod{12}\). If that number is positive, \(s^2=1728^2z\) makes its coefficient divisible by 12 and hence by \(d(n)\).

Otherwise the monomial is a product of terms \(d(t)z^t\), with \(1\leq t\leq4\) and the sum of their indices equal to \(n\). For \(C=\prod_a d(t_a)\), every \(t_aC\) is divisible by 12. Thus \(12\mid nC\), equivalently \(d(n)\mid C\). The specialized image of \(F\) is therefore a multiple of \(d(n)z^n\).

On the other hand, write \(P(j)=\sum_{r=0}^n p_rj^r\). Then
\[
f=\sum_{r=0}^n p_r e_4^{3r}\Delta^{n-r}
\longmapsto P(0)\Delta^n.
\]
Equation (1) specializes to \(P(0)^2z^n\), proving (2). ∎

## Sharp charge-24 countertest

In the same primitive normalization, put
\[
\Psi_{12}=\frac{X_4^3-X_6^2}{1728}=Y_{12}-144X_{12}.
\]
Thus \(\Psi_{12}\) is integral. For \(d\in\mathbb Z\), define
\[
F_d=X_4^3+(d-744)\Psi_{12}
+\frac{(d-744)(d+984)}{12}X_{12}.
\tag{4}
\]
This is the charge-24 family from the [geometry route](geometry-route.md), with its cusp-form normalization made integral and primitive. If
\[
f_d=e_4^3+(d-744)\Delta,
\]
then
\[
\Phi(F_d)=f_d,\qquad W(F_d)=f_d\otimes f_d.
\tag{5}
\]
Here \(\Phi\) is the Siegel operator. These are the nonseparating leading degeneration and the separating restriction, respectively; (5) does not assert that all sewing coefficients are realized by a VOA.

To check the second equality, write \(A=e_4^3\) and \(t=d-744\). Then
\[
W(\Psi_{12})=A\otimes\Delta+\Delta\otimes A
-1728\Delta\otimes\Delta.
\]
The \(\Delta\otimes\Delta\) coefficient in (4) becomes
\(-1728t+t(t+1728)=t^2\), as required.

The primitive coefficient \(a_{X_{12}}(1,1,1)=1\), specified in [Kikuta, equation (2.2) and the following normalization](https://arxiv.org/pdf/1903.12036#page=6), shows that
\[
\begin{aligned}
F_d\text{ has integral Fourier coefficients}
&\iff \frac{(d-744)(d+984)}{12}\in\mathbb Z\\
&\iff12\mid d^2\\
&\iff6\mid d.
\end{aligned}
\tag{6}
\]
The forward implication subtracts the first two integral terms of (4), then examines that primitive coefficient. Thus (6) is a statement about the entire Fourier series, not a finite truncation.

In particular,
\[
F_6=X_4^3-738\Psi_{12}-60885X_{12}
=X_4^3-738Y_{12}+45387X_{12}
\tag{7}
\]
is integral and satisfies (5), with character
\[
f_6/\Delta=j-738=J+6.
\]
Its critical coefficient is 6, violating the required divisibility by 12. This is a counterexample to the implication from integral genus-two Fourier coefficients and the two boundary restrictions. It is not an actual VOA counterexample, nor a compatible all-genus construction.

## Actual sewing-coordinate countertest

Let \(L=E_8^{\oplus3}\) and take its lattice VOA. This is an actual charge-24 holomorphic example; it has a self-dual integral form by [Carnahan, Lemma 1.4.2](https://arxiv.org/html/1710.00737v3#S1.SS4). Nevertheless, its Heisenberg-normalized genus-two partition function is not coefficientwise integral in Mason–Tuite's standard \(\epsilon\) sewing coordinates.

Precisely, their normalized lattice function is \(\Theta_L^{(2)}(\Omega(\tau_1,\tau_2,\epsilon))\). Their Eisenstein normalization is \(\mathcal E_2(q)=-1/12+2q+\cdots\), and their period expansion gives
\[
2\pi i(\Omega_{11}-\tau_1)
=\mathcal E_2(\tau_2)\epsilon^2
+\mathcal E_2(\tau_1)\mathcal E_2(\tau_2)^2\epsilon^4
+O(\epsilon^6).
\tag{8}
\]
These facts appear in [Mason–Tuite, the normalized-function definition in the introduction, equation (6), and the expansion preceding Lemma 7.2](https://arxiv.org/html/1111.2264).

In the theta sum, the coefficient of \(q_2^0\) has second lattice vector zero: all period corrections have nonnegative \(q_2\) powers. To obtain \(q_1^1\), the first vector must be a root. There are 720 roots in \(E_8^{\oplus3}\). The constant term in both \(q_a\) of the shift in (8) is
\[
\delta=-\frac{\epsilon^2}{12}-\frac{\epsilon^4}{1728}
+O(\epsilon^6),
\qquad
e^\delta=1-\frac{\epsilon^2}{12}
+\frac{5\epsilon^4}{1728}+O(\epsilon^6).
\]
The zero lattice vector contributes the constant 1 without any period correction; vectors of larger norm cannot contribute to \(q_1^1\). Consequently
\[
\boxed{
[q_1q_2^0\epsilon^4]\,
\Theta_{E_8^{\oplus3}}^{(2)}(\Omega(\tau_1,\tau_2,\epsilon))
=720\frac5{1728}=\frac{25}{12}.}
\tag{9}
\]
The same theta function has integral coefficients in its Siegel Fourier expansion. Thus a perfect integral VOA form does not make this standard normalized analytic sewing expansion integral. Equation (9) does not obstruct an integral construction in other specified coordinates.

## Actual class satisfying the hypothesis

The Fourier-integrality premise is established for the following actual classes.

* For a positive-definite even unimodular lattice \(L\) of rank \(24n\), the normalized genus-two function is \(\Theta_L^{(2)}\), by [Mason–Tuite I, Theorem 7.7](https://arxiv.org/html/0912.0117). Its Fourier coefficients count ordered pairs of lattice vectors, so they are integers. This proves (1) directly for every such lattice VOA.
* For every VOA in the specified class of charge 24, the normalized genus-two form is \(F_d\), where \(d=\dim V_1\). Indeed, the complex weight-12 space has basis \(X_4^3,\Psi_{12},X_{12}\), and their displayed Witt images are linearly independent. Separating factorization therefore determines the form uniquely. Its existence and normalization are those in the [geometry route](geometry-route.md). The established charge-24 theorem gives \(12\mid d\): see [van Ekeren–Lam–Möller–Shimakura, Theorem 6.3 and Table 2](https://arxiv.org/html/2005.12248v2#S6.Thmthm3), with the complete dimension check in the [literature audit](literature-audit.md). Equation (6) now proves Fourier integrality. This argument includes \(V_1=0\) without requiring uniqueness of the Moonshine VOA.
* Normalized partition functions multiply under tensor product. Consequently, tensor products of the preceding examples also satisfy (1).

For the charge-24 class, this use of its already established divisibility proves the integrality premise; it is not an independent proof of charge-24 divisibility from (2).

## Remaining datum

The arithmetic input to (2) is exactly membership of the normalized genus-two form in \(M_{12n}(\mathrm{Sp}_4(\mathbb Z))_{\mathbb Z}\). Complex modularity and boundary factorization do not supply that membership. Integral state-space products and perfect pairings establish integrality only for compatible formal sewing operations; (9) shows why the coordinate and normalization comparison is a separate step. It does not refute a possible implication from a self-dual integral VOA form to Siegel Fourier integrality.

The subsequent [actual nonintegrality theorem](genus-two-nonintegrality.md) shows that this Fourier-integrality premise is false in general, with unbounded denominators at two and three. Its charge-216 example has the Siegel Fourier coefficient \(2169/2\); this is distinct from the sewing-coordinate coefficient in (9). Even within the Fourier-integral class, (2) leaves a factor of two unresolved for odd \(n\), as the full charge-24 family (6) demonstrates. A universal proof therefore needs weaker arithmetic or a different refinement.

## Review

Independent review passed the complete generator proof, the primitive normalization and equivalence (6), the actual coefficient (9), and their distinct scopes. A separate review passed the actual-class paragraph, including the charge-24 existence and uniqueness argument without a unitarity assumption. The integral-generator theorem, primitive coefficient, Witt images, normalized lattice-theta identity, Eisenstein constant, and period expansion were checked directly in the cited primary sources. An exact rational calculation additionally checked all fourteen specialized generator images, (6) for 481 consecutive integer values of \(d\), and the value \(25/12\); these finite checks supplement the proofs. Local links passed verification. No canonical file was changed.
