# Odd-prime lattice orbifold

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) have been read. This note removes the standard-lift restriction from the odd-prime part of [the lattice theorem](lattice-defect.md). The main new step treats a shifted order-three twist whose unshifted defect is only one or three. Together with the general lattice-automorphism normal form, this gives a theorem for every odd-prime-order automorphism of a lattice VOA.

## Result

Let \(L\) be a positive-definite even unimodular lattice of rank \(24n\), and let \(g\in\operatorname{Aut}(V_L)\) have odd prime order \(p\) and type zero. Then its standard cyclic orbifold \(W\) is an actual strongly rational holomorphic VOA of central charge \(24n\), and

\[
\boxed{12\mid n\dim W_n.}
\tag{1}
\]

For \(p\ge5\), the proof gives \(24\mid\dim W_n\). For \(p=3\), it gives divisibility by eight for every \(n\), and by 24 whenever \(3\nmid n\). The word “standard” in “standard cyclic orbifold” specifies the canonical type-zero extension; the automorphism itself is allowed to be a nonstandard, inner-shifted lift.

## Normal form and actual extension

[Höhn–Möller, Theorem 2.13 and Proposition 2.10](https://arxiv.org/html/2010.00849v3) apply to arbitrary positive-definite even lattices, including lattices with roots whose span has smaller rank. They put every finite-order automorphism, up to conjugacy, in the form

\[
g=\widehat\nu\,e^{2\pi i h_0},
\qquad h\in K\otimes\mathbb Q,
\qquad K=L^\nu,
\tag{2}
\]

where \(\widehat\nu\) is a standard lift and \(\nu\) lies in the stabilizer of a chosen set of simple roots. That stabilizer identifies with the quotient by the Weyl group. Hence \(|\nu|\) divides \(|g|\), so here \(\nu=1\) or \(|\nu|=p\). The source scope and the distinction between isometry order and lift order are audited in [the normal-form note](lattice-normal-form.md).

For odd \(p\), the standard lift has the same order as \(\nu\). The factors in (2) commute, so \(g^p=1\) and unimodularity imply

\[
ph\in L\cap(K\otimes\mathbb Q)=K.
\tag{3}
\]

The shifted twisted-module formula is recorded for general unimodular lattices in [Möller–Scheithauer, §2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). Its fixed momenta lie in \(K^*-h\), and its conformal weight is the positive moving-oscillator anomaly plus the minimum momentum energy. When \(\nu\ne1\), the same positive anomaly occurs for every nonidentity power, since \(p\) is prime. When \(\nu=1\), the order condition makes each nontrivial momentum coset \(L-ih\), \(1\le i<p\), exclude zero, so its minimum energy is positive. All nonvacuum untwisted eigenspaces are positive as well. Therefore the assumed type zero and [EMS, Theorem 5.16](https://arxiv.org/abs/1507.08142v3) supply the actual extension with every strong-rationality and holomorphicity property required in the problem.

## Surviving integral current

Define

\[
K_0=\{u\in K:B(u,h)\in\mathbb Z\}.
\tag{4}
\]

Equation (3) gives \([K:K_0]=p^k\) for \(k\in\{0,1\}\). The standard lift is trivial on lattice states in \(K\), and the shift is trivial on \(K_0\). Thus \(V_{K_0}\subset V_L^g\subset W\). Restriction to this rational lattice subVOA makes \(W\) an admissible module, whose irreducible summands have momenta in cosets of \(K_0^*/K_0\). In particular all currents from \(K_0\) have joint integral, semisimple zero-mode charges on \(W\).

For \(\nu\ne1\), unimodularity and primitivity give

\[
\pi_\nu L=K^*,\quad pK^*\subset K,
\quad\det K=\det M=p^a,
\quad M=L\cap K_{\mathbb Q}^{\perp}.
\tag{5}
\]

The elementary discriminant group has length \(a\le r=\operatorname{rank}K\). Consequently

\[
\det K_0=p^{a+2k}.
\tag{6}
\]

If \(K_0\ne0\), its pairing content \(b=\gcd B(K_0,K_0)\) is a power of \(p\), since any prime dividing all Gram entries divides its determinant. The [integral-current trace criterion](voa-route.md#integral-charge-torus-criterion) gives

\[
24\mid b\dim W_n.
\tag{7}
\]

For \(p\ge5\), (7) proves divisibility by 24. For \(p=3\), it proves divisibility by eight, and gives 24 unless \(B(K_0,K_0)\subset3\mathbb Z\). If \(K=0\), then \(h=0\), and the earlier fixed-point-free theorem gives divisibility by 24 for every odd prime. Thus it remains to study only the three-primary case with \(K\ne0\) and Gram matrix of \(K_0\) divisible by three.

The inner case \(\nu=1\) is already complete for every odd prime. In this case \(K=L\) and \([L:K_0]=p\), so \(\det K_0=p^2\). Its rank is \(24n>2\). If its pairing content were divisible by \(p\), its determinant would be divisible by \(p^{24n}\), a contradiction. Thus its content is one, and (7) gives divisibility by 24.

## Shifted order-three trace

Assume \(|\nu|=3\), and put

\[
\operatorname{rank}K=r,\quad\operatorname{rank}M=2m,
\quad r+2m=24n,\quad\det K=3^a,
\quad D=3^{(m-a)/2}.
\]

The unshifted standard lift, whether or not it has type zero, has twisted character

\[
D\frac{\theta_{K^*}(\tau)}{\eta(\tau)^{r-m}\eta(\tau/3)^m}.
\]

Its lowest theta coefficient is one, so \(D\) is its positive integral top dimension. Equivalently it is the defect of the lattice isometry. Hence

\[
D=3^t,\qquad t=(m-a)/2\in\mathbb Z_{\ge0}.
\tag{8}
\]

The defect is unchanged by the shift. Define

\[
\theta_{K,h}(\tau)=\sum_{\alpha\in K}
e^{2\pi iB(h,\alpha)}q^{B(\alpha,\alpha)/2}.
\]

The actual twining and twisted characters are

\[
G_h=\frac{\theta_{K,h}}{\eta(\tau)^{r-m}\eta(3\tau)^m},
\qquad
H_h=D\frac{\theta_{K^*-h}}{\eta(\tau)^{r-m}\eta(\tau/3)^m}.
\tag{9}
\]

Poisson summation gives the shifted theta numerator in \(G_h|_0S=H_h\); [EMS, Propositions 5.4–5.5](https://arxiv.org/html/1507.08142v3) give the exact modular coefficient \(+1\), independently of the inserted state. A shifted coset can have several shortest vectors. Thus the lowest coefficient of \(H_h\) need not equal \(D\); its integrality was established using the unshifted lift in (8), not inferred from that shifted coefficient.

If \(D\ge9\), the covolume argument in [the defect theorem](lattice-defect.md#projection-when-the-multiplicity-is-large) supplies a \(\nu\)-invariant rank-four rational subspace \(S\subset M\otimes\mathbb Q\) with integral Gram determinant prime to three. Its partial Heisenberg conformal vector \(e_S\) is fixed by the shift as well as by \(\widehat\nu\): the shift acts trivially on all Heisenberg oscillators. The untwisted invariant trace belongs to \(\mathbb Z_{(3)}\), by restricting its prime-to-three spectral denominator.

The partial shifted twisted trace is unchanged apart from the character factor:

\[
\operatorname{Tr}_{V_L(g)}L_S(0)q^{L_0-n}
=H_h\left(\frac29-2\sum_{j\ge1}\sigma_1(j)q^j
+\frac23\sum_{j\ge1}\sigma_1(j)q^{j/3}\right).
\tag{10}
\]

Indeed the twining ratio for the inserted state \(e_S-\mathbf1/6\) is still \((E_2(\tau)-3E_2(3\tau))/12\). Every fixed momentum, including the shift \(h\), lies in \(K_{\mathbb Q}\), which is orthogonal to \(S\). Thus no momentum term enters the partial energy. The same weight-two modular transformation as in the unshifted proof gives (10), with cancellation of the \(E_2\) anomaly terms.

The quotient \(H_h/D\) has integral coefficients, including when the eta exponent \(r-m\) is negative. Equation (10) therefore has coefficients in \((D/9)\mathbb Z\). The \(g^2\) twist has the same property; its shift is \(2h\), whose momentum coset is the negative of the first modulo \(K^*\), since \(3h\in K\). Type zero and prime order mean that each full integer-grade twisted space is exactly the corresponding canonical orbifold summand. There is no extra averaging denominator at grade \(n\).

For \(D\ge9\), both twisted traces are integral, and the untwisted trace is integral at three. The conformal trace identity consequently gives

\[
\frac{\dim W_n}{6}=\operatorname{Tr}_{W_n}L_S(0)
\in\mathbb Z_{(3)},
\qquad3\mid\dim W_n.
\tag{11}
\]

## Small-defect dichotomy

We may assume \(B(K_0,K_0)\subset3\mathbb Z\), as the other case was completed by (7). The subspace \(K_0/3K\) has codimension \(k\le1\) in \(K/3K\). Its pairing modulo three is zero. A bilinear matrix vanishing on a codimension-\(k\) subspace has rank at most \(2k\). The elementary discriminant group in (5) makes the rank of the Gram matrix modulo three exactly \(r-a\). Thus

\[
0\le b_0:=r-a\le2k\le2.
\tag{12}
\]

Using \(m=a+2t\), the total rank becomes

\[
24n=3a+b_0+4t,
\qquad b_0+t\equiv0\pmod3.
\tag{13}
\]

Only \(t=0\) and \(t=1\) remain after (11).

If \(t=0\), equations (12)–(13) force \(b_0=0\). Hence \(r=a=m=8n\), and the Gram matrix of \(K\) is divisible by three. Its determinant is \(3^r\), so \(B/3\) is an even unimodular form on \(K\), and \(K^*=(1/3)K\). Equation (3) then gives \(h\in K^*\). The momentum coset contains zero, so the actual shifted lowest weight is \(m/9\). Type zero requires it to lie in \((1/3)\mathbb Z\), forcing \(3\mid m=8n\), hence \(3\mid n\). In particular this branch cannot secretly have \([K:K_0]=3\).

If \(t=1\), the same equations force \(b_0=2\), hence \(k=1\), \(r=m=8n\), and \(a=r-2\). Equation (6) gives \(\det K_0=3^r\). The Gram matrix of \(K_0\) is divisible by three, so again \(B/3\) is an even unimodular form, this time on \(K_0\). Consequently

\[
K_0^*=(1/3)K_0,
\qquad \frac{B(x,x)}2\in\frac13\mathbb Z
\quad(x\in K_0^*).
\tag{14}
\]

By definition \(h\in K_0^*\), and \(K^*\subset K_0^*\). Every shifted momentum therefore satisfies (14). The actual lowest weight has the form

\[
\rho_g=\frac m9+\mu,
\qquad \mu\in\frac13\mathbb Z.
\]

Type zero again implies \(3\mid m=8n\), so \(3\mid n\).

Thus both small-defect branches occur only when the Lin–Pei target needs no factor three. Divisibility by eight, already proved by the fixed currents, supplies the complete target there. This proves (1) for all odd primes.

## Shifted example

Take \(L=E_8^6\), so \(n=2\). On the first factor use the fixed-point-free order-three isometry constructed and verified in [the earlier exact check](lattice_defect_check.py), and act identically on the other five factors. Put \(h=(2e_1)/3\) in the second factor, using the usual coordinate model of \(E_8\). Then \(3h\in E_8\), \(g\) has order three, and

\[
r=40,\quad m=4,\quad a=0,\quad D=9,
\qquad \rho_g=\frac49+\frac29=\frac23.
\]

Thus the shift changes a nonzero-type standard lift into an actual type-zero order-three automorphism. The minimum momentum energy \(2/9\) and the character coefficients below can be checked by enumerating the norm-zero, norm-two, and norm-four vectors of \(E_8\).

Let \(u=q^{1/3}\). The inserted and shifted theta series are

\[
\theta_{E_8,h}=1+6q-27q^2+O(q^3),
\qquad
\theta_{E_8-h}=q^{2/9}
\left(1+14u+65u^2+148u^3+344u^4+O(u^5)\right).
\]

Here \(Z_{V_L}=j^2\), while (9) has theta numerator \(\theta_{E_8,h}E_4^4\) in \(G_h\) and \(\theta_{E_8-h}E_4^4\) in \(H_h\). Exact expansion gives

\[
\operatorname{CT}Z_{V_L}=947304,\quad
\operatorname{CT}G_h=395451,\quad
\dim V_L(g)_2=183951.
\]

The other nontrivial twist has the same character. Therefore

\[
\dim W_2=\frac{947304+2(395451)}3+2(183951)
=947304=24\cdot39471.
\]

Both twisted sectors contribute. Run `uv run research/lin-pei-divisibility/work/lattice_shift_check.py` to reproduce the exact shell enumeration, phases, shifted energies, and character calculation. This example tests the shift normalization and the minimal large-defect value \(D=9\); the general proof does not depend on this example.

## Verification and boundary

The shift changes the fixed momentum coset and can change the type; it is not discarded as a harmless phase. The proof retains it in the surviving current lattice, Poisson transform, and the small-defect conformal-weight calculation. A preliminary independent audit checked every one of these steps. The completed written review is [the shift review](lattice-shift-review.md).

This theorem concerns a single odd-prime-order automorphism of a lattice VOA. The source normal form covers all such automorphisms, rather than only a chosen lattice isometry group. It does not assert that an arbitrary holomorphic VOA has lattice input, nor that successive orbifolds retain that input. The shifted involution case requires a separate two-primary argument, and arbitrary composite-order automorphisms remain outside this note.
