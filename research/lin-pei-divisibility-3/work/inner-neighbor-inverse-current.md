# Inner neighbor and inverse current

For the actual prime orbifold considered below, an integral current implementing the inverse quantum symmetry exists exactly when

\[
\delta=h/p\notin L^*,
\]

where \(L\) is the maximal associated lattice of the original holomorphic VOA. In this case a concrete inverse current is \(k=pu\), with \(u\in L\) chosen so that \((u,h)\equiv1\pmod p\). Its integrality follows on every actual selected twisted sector.

When \(\delta\in L^*\setminus L\) and \(q(\delta)\in\mathbb Z\), no semisimple current exponential can implement the inverse quantum symmetry. This is precisely case IIb identified after Proposition 8.11 of Möller–Rayhaun. The obstruction is already visible in an actual zero-Heisenberg-charge subspace of a nontrivial twisted sector.

The maximal lattice and its Heisenberg commutant are strongly rational without an additional rationality conjecture. Positivity of every nonvacuum commutant module is a separate assertion and is not established here. The argument assumes that the orbifold endpoint is already an actual eligible holomorphic CFT-type VOA, as specified below.

## Hypothesis and source

Let \(W\) be a strongly rational holomorphic complex VOA of central charge \(24n\), with a chosen Cartan subalgebra \(\mathfrak h\subset W_1\). Identify the invariant current pairing with a bilinear form \((\, ,\,)\) on \(\mathfrak h\), and put \(q(x)=(x,x)/2\).

Let \(H=M_{\widehat{\mathfrak h}}(1,0)\) be the generated Heisenberg VOA. Its commutant is \(C=\operatorname{Com}_W(H)\), and its double commutant is \(V_L\), for a positive-definite even lattice \(L\subset\mathfrak h\).

The source chain for this statement and the regularity of \(C\) is specific to Heisenberg/lattice cosets:

* [Mason, arXiv:1110.0544v1, Theorem 1](https://arxiv.org/html/1110.0544v1) identifies the maximal extension of the Cartan Heisenberg VOA as \(V_L\).
* In the resulting lattice double-commutant situation, [Creutzig–Kanade–Linshaw–Ridout, arXiv:1611.00305v1, Section 4.3](https://arxiv.org/html/1611.00305v1) gives \(C_2\)-cofiniteness, simplicity, CFT type and self-contragredience in Lemmas 4.6–4.8, and complete reducibility in Theorem 4.12. Lemma 4.9 supplies the tensor-category hypothesis used in that proof; it is not left as an extra assumption in this application.
* [Creutzig–Genra–Nakatsuka, arXiv:2005.10713v2, Theorem 5.11](https://arxiv.org/html/2005.10713v2) restates the Heisenberg-coset regularity package using Mason and the preceding result.

Thus \(C\) is strongly rational and \(C_1=0\). This conclusion is stronger than what Mason's paper alone asserts about arbitrary cosets, and does not invoke a positive Hermitian form.

[Höhn–Möller, arXiv:2303.17190v2, Propositions 4.3 and 5.1](https://arxiv.org/pdf/2303.17190v2) give the corresponding simple-current gluing. Holomorphicity makes its support the entire discriminant group:

\[
W=\bigoplus_{\gamma+L\in L^*/L}
C^{\tau(\gamma+L)}\otimes V_{\gamma+L},
\tag{1}
\]

where \(\tau\) reverses the lattice ribbon category. In particular, the full Heisenberg momentum set is

\[
P=L^*,
\tag{2}
\]

and every momentum in \(L^*\) occurs with a nonzero coset factor. These general propositions do not require the later central-charge-24 classification in that paper.

Consequently the lattice of all integral Cartan currents is exactly

\[
\Lambda_{\mathrm{cur}}
=\{x\in\mathfrak h:(x,P)\subseteq\mathbb Z\}
=L.
\tag{3}
\]

Choose a primitive full-charge integral current \(h\). Equivalently, \(h\in L\) is primitive, since the values \((h,L^*)\) then generate \(\mathbb Z\). Fix \(p=2\) or \(3\), and assume

\[
q(h)\in p^2\mathbb Z,\qquad
\delta=h/p,\qquad
g=e^{2\pi i\delta_0}.
\tag{4}
\]

The argument actually works for any prime \(p\). Primitivity gives exact order \(p\). Equation (4) gives \(q(\delta)\in\mathbb Z\), which is stronger than the usual type-zero condition \(q(\delta)\in\frac1p\mathbb Z\).

Assume the actual type-zero construction has produced an eligible endpoint

\[
X=W^{\operatorname{orb}(g)}
=U\oplus\bigoplus_{i=1}^{p-1}X^{(i)},
\qquad U=W^g,
\qquad X^{(i)}=W(g^i)_{\mathbb Z}.
\tag{5}
\]

In particular, \(X\) is strongly rational, holomorphic and of CFT type. Establishing this endpoint's positivity is outside this note. The inverse quantum symmetry \(\widehat g\) is the actual automorphism acting by \(e^{2\pi i i/p}\) on \(X^{(i)}\), with \(X^{(0)}=U\). Its fixed-point VOA is \(U\), and the inverse orbifold reconstructs \(W\).

## Selected sector charge

Refining (1) into Heisenberg Fock modules gives

\[
W=\bigoplus_{\gamma\in P}
C^{\tau(\gamma+L)}\otimes F_\gamma.
\]

Li transport by \(i\delta\) leaves the coset module unchanged and shifts the Fock momentum:

\[
W(g^i)=
\bigoplus_{\gamma\in P}
C^{\tau(\gamma+L)}\otimes F_{\gamma+i\delta}.
\tag{6}
\]

This formula appears explicitly in [Möller–Rayhaun, arXiv:2410.18166v2, Section 8.3](https://arxiv.org/html/2410.18166v2), following equation (12). It is an actual twisted-module decomposition.

If a vector of \(W\) has momentum \(\gamma\), its conformal weight changes by

\[
i(\delta,\gamma)+i^2q(\delta)
=\frac{i(h,\gamma)}p+i^2q(\delta).
\tag{7}
\]

Its original weight is integral. Since \(q(\delta)\) is integral and \(p\) is prime, for \(i\ne0\) the new weight is integral exactly when \((h,\gamma)\in p\mathbb Z\). Define

\[
P_0=\{\gamma\in L^*:(h,\gamma)\in p\mathbb Z\}.
\tag{8}
\]

Then all the selected sectors, including the untwisted fixed sector, have the uniform decomposition

\[
X^{(i)}=
\bigoplus_{\gamma\in P_0}
C^{\tau(\gamma+L)}\otimes F_{\gamma+i\delta},
\qquad 0\le i<p.
\tag{9}
\]

In particular, a current \(k\in\mathfrak h\) has the actual zero-mode eigenvalue

\[
(k,\gamma+i\delta)
\tag{10}
\]

on that Fock summand. Oscillator descendants do not alter it.

The current \(\delta=h/p\) itself is integral on all of \(X\), because

\[
(\delta,\gamma+i\delta)
=\frac{(h,\gamma)}p+2i q(\delta)\in\mathbb Z.
\tag{11}
\]

This does not make \(\delta\) an inverse current: its charge in (11) depends on the original momentum within the sector, so its exponential need not act as the required scalar on \(X^{(i)}\).

## Explicit inverse when \(\delta\notin L^*\)

The condition \(\delta\notin L^*\) is equivalent to the existence of \(u\in L\) with

\[
(u,h)\not\equiv0\pmod p.
\]

Multiplying \(u\) by a suitable integer lets us arrange

\[
(u,h)\equiv1\pmod p.
\tag{12}
\]

Set

\[
k=pu\in\mathfrak h\subset U_1\subset X_1.
\tag{13}
\]

For every summand in (9),

\[
(k,\gamma+i\delta)
=p(u,\gamma)+i(u,h).
\tag{14}
\]

Since \(u\in L\) and \(\gamma\in L^*\), this is an integer, congruent to \(i\) modulo \(p\). Therefore

\[
\boxed{\widehat g=e^{2\pi i k_0/p}},
\qquad
\boxed{q(k)=p^2q(u)\in p^2\mathbb Z}.
\tag{15}
\]

This proves integrality on the actual endpoint, including the fractional-shift sectors, and identifies the exponential with the inverse symmetry rather than only with an automorphism of order \(p\).

Equivalently, the condition is

\[
p\nmid\operatorname{div}_L(h),
\qquad
\operatorname{div}_L(h)=\gcd\{(h,\ell):\ell\in L\}.
\]

Full-charge primitivity only says \((h,L^*)=\mathbb Z\); it does not say \(\operatorname{div}_L(h)=1\). A vector pairing to one in \(L^*\) cannot be substituted for \(u\in L\) in (14).

If \((u,h)=1\) can be arranged over the integers, \(k\) is primitive as an endpoint current: the shifted original vacuum in sector \(i=1\) has charge one. Without that stronger lattice divisibility condition, (15) still implements the exact inverse quantum generator and already has integral spectrum. It is enough for the current operation and for the inverse orbifold.

For completeness, any inherited-Cartan current \(k\) implementing the same quantum generator must satisfy

\[
k=pu+jh\quad(u\in L,\ j\in\mathbb Z),
\qquad
(u,h)\equiv1\pmod p.
\tag{16}
\]

Indeed, acting trivially on the untwisted charge lattice \(P_0\) means \(k/p\in P_0^*=L+\mathbb Z\delta\). Its action on the shifted sector then yields (12), since \(2q(h)/p\in p\mathbb Z\). Thus (12) is the exact inherited-Cartan criterion.

## Obstruction when \(\delta\in L^*\)

Now suppose

\[
\delta\in L^*\setminus L,\qquad q(\delta)\in\mathbb Z.
\tag{17}
\]

The discriminant class \(\delta+L\) is a nonzero isotropic class of order \(p\). For \(1\le i<p\), take the actual original momentum

\[
\gamma=-i\delta\in L^*.
\]

It belongs to \(P_0\), since

\[
(h,-i\delta)=-2ip\,q(\delta)\in p\mathbb Z.
\]

Its contribution to (9) is the nonzero subspace

\[
C^{\tau(-i\delta+L)}\otimes F_0\subset X^{(i)}.
\tag{18}
\]

In particular, every nonzero vector in

\[
C^{\tau(-i\delta+L)}\otimes\mathbf1_{F_0}
\]

has zero charge for every inherited Cartan current. The inverse symmetry \(\widehat g\) acts on it by the nontrivial scalar \(e^{2\pi i i/p}\). No exponential of an inherited Cartan current can therefore equal \(\widehat g\).

This excludes a current exponential from any part of \(X_1\), not merely from the inherited Cartan. Suppose for contradiction that

\[
\widehat g=e^{2\pi i k_0/p}
\]

for an endpoint current \(k\in X_1\) with semisimple zero mode. Since \(k_0k=0\), the current is fixed by \(\widehat g\), so \(k\in U_1\). The Lie algebra \(U_1\) is reductive and the inherited \(\mathfrak h\) is a Cartan subalgebra of \(U_1\). The restriction of \(k_0\) to \(U_1\) is semisimple. Finite-dimensional reductive Lie theory therefore conjugates \(k\) into \(\mathfrak h\) by a product of exponentials of adjoint actions from \(U_1\).

The same product lifts to automorphisms of \(X\), using exponentials of the corresponding zero modes. Every one of these automorphisms commutes with \(\widehat g\), since \(U=X^{\widehat g}\). Hence the conjugation leaves \(\widehat g\) unchanged and expresses it as an exponential of a current in \(\mathfrak h\), contradicting (18).

Therefore

\[
\boxed{
\delta\in L^*\setminus L,\ q(\delta)\in\mathbb Z
\ \Longrightarrow\
\widehat g\text{ has no semisimple current-exponential presentation}.
}
\tag{19}
\]

The proof does not assume that the inherited Cartan remains maximal in \(X_1\). It only uses that it is a Cartan of the actual fixed algebra \(U_1\), which holds because the original \(g\) fixes the chosen full Cartan of \(W_1\).

The zero-momentum terms also show directly that the commutant of the inherited Heisenberg algebra in \(X\) contains new nonvacuum \(C\)-modules. Thus preservation of the Heisenberg commutant cannot be silently assumed in this case.

## Exact neighborhood scope

[Möller–Rayhaun, arXiv:2410.18166v2, Proposition 8.6](https://arxiv.org/html/2410.18166v2) characterizes inner neighborhood using toral presentations of both corresponding automorphisms. Its premise is not merely that the automorphism on the first endpoint is inner. In Section 8.4, the formula for the associated lattice of the new endpoint explicitly uses preservation of the Heisenberg commutant.

Proposition 8.11 permits, for inner/inner prime neighbors, case I (\(\delta\notin L^*\)) and case IIa (\(\delta\in L^*\), but \(q(\delta)\notin\mathbb Z\)). The paragraph immediately following it identifies (17) as case IIb and states that its inverse automorphism is non-inner. Formula (19) gives the required direct proof at the level of actual current exponentials, without relying on the broader question of when every finite-order element of the inner group admits a single toral exponential.

The same paper's Section 8.2 discusses additional assumptions for that broader inner-group assertion. None is required for the explicit formula (15) or the current obstruction (19).

## Consequence for the residual current lattice

Suppose the residual situation is

\[
q(L)\subseteq p\mathbb Z.
\tag{20}
\]

Polarization gives \((L,L)\subseteq p\mathbb Z\). Every \(h\in L\) then satisfies \(h/p\in L^*\). A primitive \(h\) with \(q(h)\in p^2\mathbb Z\) therefore falls automatically into (17), and every eligible endpoint from this construction has the obstruction (19).

Thus the proposed inverse-current step cannot be used in precisely this residual class. This is independent of the separate problem of proving the endpoint's positivity. The arithmetic effect of the new zero-charge coset extension is delegated to the accompanying construction branch and is not inferred from an assumed inverse current.
