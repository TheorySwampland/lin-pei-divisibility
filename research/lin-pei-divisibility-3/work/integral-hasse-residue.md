# Integral Hasse current and residue

The Laurent-polynomial current quotient of an integral vertex algebra is an alternating Lie ring at two and three when **all Hasse translation relations** are retained. No division by two and no additional square quotient are needed for this polynomial source. Formal Laurent series require a separate completion convention; the polynomial theorem is not silently extended to them.

The proof below is a new author derivation awaiting independent review. It supplies the local algebraic source for the [elliptic residue complex](integral-elliptic-duality.md), without identifying the algebraic state dual with a perfect physical pairing.

## Affinization and full translation relation

Let \(S\) be a vertex algebra over a commutative ring \(R\), equipped with its canonical iterative Hasse translations \(T^{[a]}\). On

\[
W_{\mathrm{pol}}=S\otimes_RR[z,z^{-1}],
\]

the tensor-product vertex algebra has products

\[
(u\otimes f)_r(v\otimes g)
=\sum_{j\geq0}(u_{r+j}v)\otimes
\partial_z^{[j]}(f)g,
\tag{1}
\]

where \(\partial_z^{[j]}z^m=\binom mjz^{m-j}\). Its full Hasse translation is

\[
\mathcal D^{[a]}=
\sum_{i=0}^{a}T^{[i]}\otimes\partial_z^{[a-i]}.
\tag{2}
\]

Let

\[
J_{\mathrm{pol}}
=\sum_{a\geq1}\operatorname{im}\mathcal D^{[a]},
\qquad
\mathfrak g_{\mathrm{pol}}(S)
=W_{\mathrm{pol}}/J_{\mathrm{pol}},
\tag{3}
\]

where the sum is algebraic. Write \(u[m]\) for the class of \(u\otimes z^m\).

The Hasse relations give the integral integration-by-parts identity

\[
(T^{[a]}u)[r]
=(-1)^a\binom ra u[r-a].
\tag{4}
\]

It follows by induction from (2), using the binomial convolution; no factorial is inverted. The zero-mode bracket is

\[
[u[m],v[r]]
=\sum_{j\geq0}\binom mj(u_jv)[m+r-j].
\tag{5}
\]

The image sum is a two-sided ideal for this bracket. Indeed, \((\mathcal D^{[a]}x)_0y=0\) for \(a>0\), because the divided-translation mode identity has coefficient \(\binom0a=0\). The Hasse product identity also gives

\[
x_0\mathcal D^{[a]}y
=\mathcal D^{[a]}(x_0y).
\]

The vertex commutator identity supplies the left Leibniz identity, and skew symmetry gives

\[
[x,y]+[y,x]=0
\quad\text{mod }J_{\mathrm{pol}}.
\tag{6}
\]

Alternation still requires proof at two; it is established next.

## Alternation without dividing by two

By bilinearity and (6), it suffices to prove

\[
[u[m],u[m]]=0
\tag{7}
\]

for one state \(u\) and one integer \(m\).

For every \(k\geq0\), apply the actual mode commutator \([u_{-k-1},u_{-k-1}]=0\) to the vacuum. The resulting state identity is

\[
\sum_{j\geq0}(-1)^j
\binom{k+j}{j}
T^{[2k+j+1]}(u_ju)=0.
\tag{8}
\]

All sums are finite by truncation. If \(m=-k-1<0\), relation (4) at current index \(-1\) identifies (8) with the square in (7), proving its vanishing.

Now let \(m\geq0\). Apply (8) at current index \(2m+2k+1\), and use (4). After cancelling a common minus sign, this gives

\[
\sum_{j=0}^{2m}
A_j(k)(u_ju)[2m-j]=0
\qquad(k\geq0),
\tag{9}
\]

where

\[
A_j(k)=
\binom{k+j}{j}
\binom{2m+2k+1}{2m-j}.
\tag{10}
\]

For each \(j\), this is an integer-valued polynomial in \(k\) of degree at most \(2m\). Integer Newton interpolation expresses its value at any negative integer as an integer linear combination of its values at \(k=0,\ldots,2m\):

\[
A_j(x)=
\sum_{a=0}^{2m}\binom xa\,\Delta^aA_j(0).
\tag{11}
\]

Equation (11), evaluated at an integer \(x\), is an identity between integers, so it remains valid over every \(R\), including rings with two-torsion. Consequently (9) also holds at \(k=-m-1\). At that value,

\[
A_j(-m-1)
=\binom{j-m-1}{j}\binom{-1}{2m-j}
=\binom mj.
\tag{12}
\]

Equation (9) is then exactly (7), using (5). This proves alternation. Together with the Leibniz identity, it proves that (3) is a Lie ring over every commutative coefficient ring.

The proof preserves the actual state identities (8). It is not a formal declaration that skew-symmetric brackets are alternating in characteristic two.

## Actual module action

For any vertex \(S\)-module \(P\), the current \(u[m]\) acts by the actual mode \(u_m\). Every full Hasse relation acts as zero, because

\[
\operatorname{Res}_z
Y_P\!\left(\mathcal D^{[a]}(u\otimes f),z\right)\,dz
=
\operatorname{Res}_z
\partial_z^{[a]}\bigl(Y_P(u,z)f(z)\bigr)\,dz
=0
\tag{13}
\]

for \(a>0\). In the middle expression, the notation on the left means the sum (2) inserted by (1). The last equality is integral: the coefficient that could contribute to the residue is \(\binom{a-1}{a}=0\).

Thus (3) is an actual current source, rather than a quotient imposed only to make an abstract bracket work.

## Residue dual and every adjoint equation

Let \(S^\vee\) denote the algebraic graded dual, with the perfect grade-by-grade evaluation pairing. For coefficient series with well-defined residue, put

\[
\langle u(z),\phi(z)\rangle_{\mathrm{res}}
=\operatorname{Res}_z\langle u(z),\phi(z)\rangle\,dz.
\tag{14}
\]

This construction does not use \(B^{-1}\). Hasse integration by parts gives the exact adjoint

\[
\boxed{
(\mathcal D^{[a]})^\vee
=\sum_{i=0}^{a}
(-1)^{a-i}(T^{[i]})^{\mathsf t}
\partial_z^{[a-i]}.
}
\tag{15}
\]

Therefore a residue functional annihilates all Hasse boundaries precisely when it obeys all equations

\[
(\mathcal D^{[a]})^\vee\phi=0
\qquad(a\geq1).
\tag{16}
\]

The first equation is \((T^{\mathsf t}-\partial_z)\phi=0\). It is insufficient to replace the entire family by that equation over \(R\): passing from its iterates to (15) would divide by factorials.

## Coordinate transport of the relation module

Assume the full integral formal-coordinate action from [the coordinate theorem](integral-coordinate-action.md). Let \(w=f(z)\), and write

\[
A(z)=U(f_z),\qquad f_z(t)=f(z+t)-f(z).
\]

For a current density and its residue dual, use

\[
\begin{aligned}
P_f(u(z)\,dz)
&=\frac{A(z)u(z)}{f'(z)}\,dw,\\
Q_f\phi(w)
&=A(z)^{-\mathsf t}\phi(z),
\qquad z=f^{-1}(w).
\end{aligned}
\tag{17}
\]

Their residue pairing is unchanged. Define the finite coefficients

\[
C_{ab}(z)
=[t^a]\bigl(f(z+t)-f(z)\bigr)^b,
\qquad 1\leq b\leq a.
\tag{18}
\]

Using the integral translation covariance

\[
U(f_z)e^{tT}
=e^{(f(z+t)-f(z))T}U(f_{z+t}),
\tag{19}
\]

and Hasse residue adjunction, one obtains

\[
\boxed{
P_f\mathcal D_z^{[a]}u
=\sum_{b=1}^{a}(-1)^{a+b}
\mathcal D_w^{[b]}
\left(C_{ab}(z(w))\,P_fu\right).
}
\tag{20}
\]

For scalar coefficients, this is the Hasse change-of-variable formula and its adjoint; (19) adds the state-coordinate transport. Every coefficient in (18) and (20) is integral. Thus the full Hasse image is coordinate-compatible in a Laurent-series ambient module wherever the indicated operations are defined.

A nonlinear coordinate need not preserve Laurent polynomials. Equation (20) is consequently a transport statement into the series ambient object, not an assertion that the polynomial ring itself is invariant under every formal coordinate.

## Series and completion boundary

For the series ambient module, use

\[
W_{\mathrm{ser}}=S\otimes_RR((z))
\]

as an **algebraic tensor product**: each element has finite state support, although its scalar Laurent coefficients may be infinite. The products (1), the Hasse operators, the skew Leibniz quotient, and transport (20) are defined there. Every actual vertex-module action is still locally finite: the residue sum \(\sum_mf_mu_m v\) terminates on a fixed state \(v\).

The alternating proof above applies directly to Laurent polynomials. It does not justify summing infinitely many monomial square certificates in \(W_{\mathrm{ser}}\). If one uses a canonical additional alternating quotient for a larger series source, that is an additional construction; its equality with a desired completion of (3) must be proved. Actual operator representations factor through such an alternating quotient, because operator commutators have zero squares.

Even the vacuum illustrates the need for a topology choice. Over \(\mathbb F_p\), the regular series

\[
h(z)=\sum_{k\geq1}z^{p^k-1}
\]

does not lie in any finite sum of images of scalar Hasse derivatives: for a bounded set of derivative orders \(a>0\), Lucas' congruence makes the coefficients at \(z^{p^k-1}\) vanish for all sufficiently large \(k\). Nevertheless, each individual monomial belongs to a Hasse image.

One must not remedy this by taking the plain \(z\)-adic closure of all state-valued boundaries. Such a closure permits unbounded state directions \(T^{[j]}u\) in formal antiderivatives and can kill regular currents whose brackets with polar currents survive. The bracket is not uniformly continuous in that unrestricted topology.

For a finite principal-part or selected trace coefficient, keep the finite state and pole bounds and the actual finitely many Hasse relations used. Regular terms are removed by the geometric Čech comparison, not by an unproved global closure of the current source. This convention preserves the finite residue theorem and leaves the genuinely global Ward/coinvariant comparison as a separate task.
