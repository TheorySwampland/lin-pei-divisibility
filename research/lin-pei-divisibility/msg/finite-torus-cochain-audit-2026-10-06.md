# Finite torus cochain audit

Date: 2026-10-06.

This calculation fixes the convention explicitly. It concerns a finite abelian group \(K\), a skeletal categorical central extension with scalar automorphisms \(U(1)\), and a coherent splitting. Finiteness is unnecessary for the cochain identities.

## Convention

Let the associator \(a_{g,h,k}:((g\otimes h)\otimes k)\to g\otimes(h\otimes k)\) have scalar \(\omega(g,h,k)\). Let the splitting multiplication

\[
m_{g,h}:s(g)\otimes s(h)\longrightarrow s(gh)
\]

have scalar \(\beta(g,h)\). Assume normalized unit data. Its coherence equation is

\[
\beta(g,h)\beta(gh,k)
=\omega(g,h,k)\beta(h,k)\beta(g,hk).
\tag{1}
\]

Thus the notation \(d\beta=\omega\) means here

\[
(d\beta)(g,h,k)
:=\frac{\beta(g,h)\beta(gh,k)}{\beta(h,k)\beta(g,hk)}.
\tag{2}
\]

This is the inverse of the usual multiplicative inhomogeneous coboundary \(\delta\) in degree two. In particular, \(\delta\beta=\omega^{-1}\). If one instead insists on \(\delta\beta=\omega\), then the multiplication scalar for associator \(\omega\) is \(\beta^{-1}\). Omitting this distinction reverses later formulas. A coherent splitting exists only when \([\omega]=0\), although its representative \(\omega\) may be a nonconstant cochain.

## Torus orientation

Fix the torus bar cycle

\[
C(g,h)=[g\mid h]-[h\mid g].
\]

It is a cycle because \(gh=hg\). Evaluating the splitting on this oriented cycle gives

\[
b(g,h):=\beta(C(g,h))
=\frac{\beta(g,h)}{\beta(h,g)}.
\tag{3}
\]

This is the scalar coordinate of the induced torus trivialization with the stated orientation and tensorator convention. Reversing the torus orientation gives its inverse. A trivialization map and the section obtained by applying its inverse to \(1\) also have inverse scalar coordinates; that convention must be stated when comparing formulas from two constructions.

For a direct chain calculation define the insertion operator

\[
T_g[a_1\mid\cdots\mid a_n]
=\sum_{i=0}^{n}(-1)^i
[a_1\mid\cdots\mid a_i\mid g\mid a_{i+1}\mid\cdots\mid a_n].
\]

Since \(g\) is central, \(\partial T_g=-T_g\partial\), whereas \(\partial T_gT_h=T_gT_h\partial\). In particular \(T_gT_h[]=C(g,h)\). The centralizer cocycle obtained by the indicated degree-three insertion is

\[
\alpha_g(h,k)
=\frac{\omega(g,h,k)\omega(h,k,g)}{\omega(h,g,k)}.
\tag{4}
\]

Using (1), or the insertion anticommutation, gives

\[
\frac{b(g,h)b(g,k)}{b(g,hk)}=\alpha_g(h,k).
\tag{5}
\]

Equation (5) is the associator correction: \(b(g,-)\) is generally a projective character, not an ordinary character. Equivalently,

\[
b(g,hk)=b(g,h)b(g,k)
\frac{\omega(h,g,k)}{\omega(g,h,k)\omega(h,k,g)}.
\tag{6}
\]

There is no additional universal factor of \(\omega\) in the two-simplex expression (3). Such factors appear when one changes parenthesization or the chart used for a conjugation composite.

The oriented double-transgressed stabilizer character at the commuting pair is

\[
D_{g,h}\omega(k)
=\frac{\alpha_g(h,k)}{\alpha_g(k,h)}
=\frac{
\omega(g,h,k)\omega(h,k,g)\omega(k,g,h)}{
\omega(h,g,k)\omega(g,k,h)\omega(k,h,g)}.
\tag{7}
\]

It equals \(1\) pointwise when a splitting exists: \(\omega=\delta(\beta^{-1})\), two insertions commute with the differential, and the coboundary of a zero-cochain on the stabilizer of an abelian commuting pair is trivial. This does not imply that the chosen trivialization scalar \(b(g,h)\) is \(1\).

For comparison, with the *standard* convention \(\delta\beta=\omega\), the same bar evaluation satisfies \(\delta b_g=\alpha_g^{-1}\), and the centralizer primitive satisfying \(\delta r_g=\alpha_g\) is \(r_g(h)=\beta(h,g)/\beta(g,h)\). The degree-dependent transgression sign in [Willerton, Section 1.3.3 and the formulas at the end of Section 1.4](https://msp.org/agt/2008/8-3/agt-v8-n3-p08-s.pdf) gives exactly this inverse ratio for a two-cocycle. This is a convention check, not a discrepancy.

## Categorical conjugation

The splitting supplies two inverse commutation maps. The map

\[
s(g)\otimes s(h)
\xrightarrow{m_{g,h}}s(gh)=s(hg)
\xrightarrow{m_{h,g}^{-1}}s(h)\otimes s(g)
\]

has scalar \(b(g,h)\). With the right half-braiding convention \(c_{g,h}:s(g)\otimes s(h)\to s(h)\otimes s(g)\), its hexagon is exactly (5).

The left-conjugation crossing

\[
s(h)\otimes s(g)
\xrightarrow{m_{h,g}}s(hg)=s(gh)
\xrightarrow{m_{g,h}^{-1}}s(g)\otimes s(h)
\]

instead has scalar

\[
r_g(h)=\frac{\beta(h,g)}{\beta(g,h)}=b(g,h)^{-1},
\qquad
\delta r_g=\alpha_g^{-1}.
\tag{8}
\]

This is the crossing used to cancel the conjugating object in \((s(h)\otimes s(g))\otimes s(h)^*\to s(g)\). To expose the apparent extra associator factor, choose \(s(h)^*=s(h^{-1})\) and evaluation scalar \(e_h=\beta(h,h^{-1})\). The raw left-associated multiplication composite has scalar

\[
u_h(g)=\beta(h,g)\beta(hg,h^{-1})
=e_h\,\omega(g,h,h^{-1})\,r_g(h).
\tag{9}
\]

The right-hand expression follows by applying the crossing (8), then the associator, then evaluation. Dividing only by \(e_h\) leaves the factor \(\omega(g,h,h^{-1})\). Dividing by the full cancellation chart \(e_h\omega(g,h,h^{-1})\) gives (8). A bare scalar assigned to a three-object conjugation composite therefore cannot be compared with (3) before fixing its bracketing and duality chart.

Consequently, the statement “the \(h\)-action in the \(g\)-sector is \(\beta(g,h)/\beta(h,g)\)” is correct if the action is represented by the first crossing (and the torus uses the stated orientation). It is inverted for the second crossing. A physical trace convention must decide which crossing, torus orientation, and line/dual-line convention it uses.

## Gauge

Three changes must be distinguished.

* Rephase the chosen objects by a normalized one-cochain \(\lambda\). The multiplication changes by a one-cochain coboundary, whose value on \((g,h)\) is symmetric for abelian \(K\). Hence \(b(g,h)\) is unchanged.
* Change the splitting with the same associator by \(\beta\mapsto\beta\eta\), where \(\eta\in Z^2(K,U(1))\). Then \(b(g,h)\mapsto b(g,h)\eta(g,h)/\eta(h,g)\). The extra factor is an alternating bicharacter. A nontrivial class of \(\eta\) is a different splitting/discrete-torsion choice, not merely a rephasing.
* Change skeletal representative by an identity-on-objects monoidal equivalence with tensorator scalar \(\kappa(g,h)\). With the direction used here, \(\omega' =\omega d\kappa\) and the transported multiplication is \(\beta'=\beta\kappa\). Its torus scalar is \(b'=b\kappa(g,h)/\kappa(h,g)\). This is the expected coordinate change under the induced equivalence of transgressed lines; one must transport the line chart as well as the scalar.

## Physical trace requirement

A \(U(1)\)-preserving monoidal equivalence **over \(K\)** identifies the categorical extension, its canonical conjugation construction, and its transgression. Given the transported splitting and the same crossing/orientation convention, it identifies the canonical scalars above. Such an equivalence also induces an equivalence of Drinfeld centers, so an independently supplied crossed braiding is not necessary merely to construct the canonical transgression.

It does **not**, by itself, identify that scalar with an independently defined physical twisted-sector action or trace. A sector of degree \(g\) needs a specified centralizer equivariant structure (equivalently, the relevant half-braiding/realization data), and the comparison must preserve it. Once one scalar solution of a given projectivity equation is fixed, all other scalar solutions differ by an ordinary character of \(K\). The monoidal associator fixes the projectivity equation, not that character.

For example, in the strict monoidal category \(\operatorname{Vec}_{C_2}\), with \(\omega=1\) and \(\beta=1\), the same nontrivial degree \(g\) has two central lifts, with half-braiding at \(g\) equal to \(+1\) or \(-1\). They have identical underlying monoidal data and different scalar traces of the centralizer generator. Equivalently, the trivial and super braidings have the same underlying monoidal category. Thus an identification of physical trace data needs either a compatible equivariant/crossed-braided comparison or a separate theorem that the physical construction realizes the splitting-induced categorical conjugation with the chosen normalization. Mere preservation of the central \(U(1)\) does not establish that theorem.
