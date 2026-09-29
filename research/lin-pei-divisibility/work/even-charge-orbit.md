# Even-charge orbit criterion

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(\nu\in O(L)\) have order four. Put

\[
F=L^{\nu^2},\qquad N=L\cap\ker(\nu+1),\qquad
H=N\cap2F^*.
\tag{1}
\]

The dual \(F^*\) in (1) is taken in the real span of \(F\). If there exist \(h,k\in H\) with \((h,k)\notin4\mathbb Z\), then

\[
\boxed{48\mid P_L(0),\qquad
\theta_L/\eta^{24n}=P_L(j).}
\tag{2}
\]

Consequently every actual type-zero order-four automorphism of the lattice VOA of this seed satisfies Lin–Pei, with the stronger divisor twelve when \(n\) is odd, by the [general seed criterion](lattice-even-kernel.md#general-sufficient-condition). The automorphism used for that consequence need not induce the particular \(\nu\) in (1). The seed theorem itself imposes no lift or type condition on \(\nu\).

The lattice \(H\) consists precisely of the minus-one currents with even charges on every pure \(F\) momentum. Its definition retains the full square-fixed lattice, even when the square phase is nontrivial. Replacing \(F\) by the phase kernel would incorrectly weaken the charge condition.

## Orbit proof

Write a momentum as \(\lambda=x+y\), with \(x\in F_{\mathbb R}\), \(y\in F_{\mathbb R}^{\perp}\). The action on the second space is a complex structure, while the action on the first is an involution. For \(h,k\in H\subset N\), the integral charge product

\[
(h,\lambda)(k,\lambda)=(h,x)(k,x)
\]

is invariant under both \(\nu\) and \(-1\). Consider their commuting group \(G=\langle\nu,-1\rangle\).

If \(x,y\ne0\), its orbit has size eight. No odd power of \(\nu\) acts as \(\pm1\) on a nonzero \(y\). The element \(\nu^2\) fixes \(x\) and negates \(y\); it cannot fix the momentum, and cannot equal its negative when \(x\ne0\). The remaining potential stabilizers are therefore excluded. This argument also shows directly that the eight signed powers are distinct on such a momentum.

If \(y=0\), then \(\lambda\in F\). The definition \(h,k\in2F^*\) makes both charges even. Each nonzero opposite pair therefore contributes a multiple of eight. If \(x=0\), the charge product is zero. The zero momentum also contributes zero. Thus

\[
\theta_{h,k}:=\sum_{\lambda\in L}
(h,\lambda)(k,\lambda)q^{\lambda^2/2}
\in8\mathbb Z[[q]].
\tag{3}
\]

Multiplication by the integral oscillator series gives \(\mathcal T_{h,k}=\theta_{h,k}/\eta^{24n}\in8\mathbb Z((q))\). The corrected current identity established in the [Gaussian orbit proof](gaussian-current-orbit.md#corrected-current-trace) is

\[
12\operatorname{CT}\mathcal T_{h,k}
=(h,k)\operatorname{CT}(E_2Z_L).
\tag{4}
\]

It follows that the right side is divisible by 96. If \((h,k)\) is odd or twice an odd integer, its two-adic valuation is at most one, so \(16\mid\operatorname{CT}(E_2Z_L)\). The [polynomial constant congruence](gaussian-current-orbit.md#polynomial-constant) modulo 720 gives \(16\mid P_L(0)\). Universal lattice divisibility \(24\mid P_L(0)\) then proves (2).

Equivalently, it is enough that the pairing content of \(H\) is not divisible by four. No separate lifts of the momentum permutations are required.

## Index-two square kernel

Apply this criterion to either remaining index-two case of the [content-one classification](lattice-kernel-one.md) or [content-two classification](lattice-even-kernel.md). Retain all their hypotheses: \(n\) is odd, the actual order-four lift has type zero, minus-one pairings are even, and the square has nontrivial phase \(\psi\) on \(F\). Those results give

\[
F_0=\ker\psi=\sqrt2J,\qquad
F=\sqrt2\bigl(J+\mathbb Z(u/2)\bigr),
\tag{5}
\]

where \(J\) is positive definite even unimodular, \(u\in J\setminus2J\), and \(u^2\in4\mathbb Z\). The form on \(J\) is denoted \(C\), so the original form on \(F_0\) is \(2C\). Let \(r,t\) be the fixed and minus-one ranks of \(\nu\).

The square phase is trivial on \(N\): its shift is fixed by \(\nu\), hence orthogonal to \(N\), and its lift phase there is \((-1)^{(v,\nu v)}=(-1)^{-v^2}=1\). Therefore

\[
N=\sqrt2J^-,\qquad J^-=J\cap\ker(\nu+1).
\]

Direct duality in (5) gives

\[
2F^*=\sqrt2J_u,\qquad
J_u=\{v\in J:C(u,v)\equiv0\pmod2\},
\qquad
H=\sqrt2(J^-\cap J_u).
\tag{6}
\]

In particular \([N:H]\le2\). The previously classified discriminant is

\[
A_N\cong(\mathbb Z/2)^{t-r+2}
\oplus(\mathbb Z/4)^{r-2}.
\tag{7}
\]

Thus, after dividing the form on \(N\) by two, the alternating bilinear form on \(\overline N=J^-/2J^-\) has rank \(b=t-r+2\). Both index-two families satisfy \(t\ge r\). In the content-one case, \(8\mid r,t\), and (7) gives \(t-r\ge-2\), so the assertion follows. In the content-two case, the local form \(K=2U\perp4T\), with \(U\) even unimodular of rank two and \(T\) even unimodular over \(\mathbb Z_2\), implies that \(r\) is even. Since \(J\) is even unimodular, \(8\mid r+t\). The only smaller possibility allowed by the even integer \(b\ge0\) would be \(t=r-2\), which would give \(r+t=2r-2\equiv2\pmod4\), a contradiction. Therefore \(b\ge2\) in both families.

Let \(\mu(v)=C(u,v)\bmod2\). The image of \(H/\sqrt2\) in \(\overline N\) is the kernel of \(\mu\), of codimension at most one. The radical of the alternating form has codimension \(b\ge2\). Hence this kernel cannot be contained in the radical. We can choose

\[
h\in H,\qquad k\in N,\qquad (h,k)\equiv2\pmod4.
\tag{8}
\]

The second current in (8) need not belong to \(H\). This asymmetry is essential to avoiding the possible vanishing of the pairing restricted to \(H\) itself.

## Asymmetric current pair

For the pair (8), the momentum sum is still divisible by eight on every shell.

Mixed momenta with both \(F\) and moving components nonzero have free signed \(\nu\)-orbits of size eight, as before. Pure moving momenta have zero charges. For pure \(F\) momenta, there are two cases.

* If \(\lambda\in F_0\), then \(h,k\in N\subset F_0=\sqrt2J\). Both charges are even, so each nonzero opposite pair contributes a multiple of eight.
* If \(\lambda\in F\setminus F_0\), a zero minus-one component makes both charges zero. Otherwise its fixed component is also nonzero: a pure minus-one momentum belongs to \(N\subset F_0\). Its orbit under \(\nu\) and \(-1\) therefore has size four. The first charge is even because \(h\in2F^*\), and the second is an integer because \(k,\lambda\in L\). The invariant charge product is even, and its four-element orbit contributes a multiple of eight.

No assumption that the fixed lattice \(K\) lies in \(F_0\) was used in the second case: a pure fixed vector has zero minus-current charges. Thus the argument applies to both the content-one and content-two square phases.

Equations (3)–(4) hold for this asymmetric pair. Since (8) has two-adic valuation one, they again give \(16\mid\operatorname{CT}(E_2Z_L)\), hence \(48\mid P_L(0)\). We have proved:

**Theorem.** Every actual seed in either classified index-two square-kernel family satisfies \(48\mid P_L(0)\). Every type-zero order-four automorphism of any such seed consequently satisfies Lin–Pei, with twelve-divisibility at odd \(n\).

The source of the additional factor is the four-element orbit outside the phase kernel. Requiring both currents to lie in \(H\) loses that information. For example, when \(r=t\), the divided pairing on \(N\) has rank two modulo two, and a nonzero \(\mu\) annihilating its radical leaves \(H\) with all pairings divisible by four. The asymmetric pair (8) still exists and completes the proof.

## Completion of the order-four lattice case

Let \(L\) be any positive definite even unimodular lattice of rank \(24n\), and let \(g\in\operatorname{Aut}(V_L)\) have actual order four and type zero, with its actual canonical holomorphic orbifold \(W\). Then

\[
\boxed{12\mid n\dim W_n.}
\tag{9}
\]

For odd \(n\), the stronger conclusion \(12\mid\dim W_n\) holds.

Here is the exhaustive reduction, retaining the original shift and square phase throughout. The [normal-form theorem](lattice-normal-form.md) writes \(g\), up to conjugacy, as a fixed shift times a standard lift of a lattice isometry \(\nu\) whose order divides four. For even \(n\), the [general order-four theorem](lattice-order-four.md) already gives six-divisibility and hence (9). It also gives twelve-divisibility when \(\nu\) has order at most two. Assume henceforth that \(n\) is odd and \(\nu\) has order four.

The [previous exhaustive reduction](lattice-even-kernel.md#general-sufficient-condition) covers surviving fixed-kernel content at most two by integral currents, and gives the required odd-sector multiplicity in every other branch. An odd pairing on the minus-one lattice is then covered by its projection theorem. It remains to take all minus-one pairings even.

* If \(K=L^\nu\) is zero, the [fixed-point-free theorem](gaussian-current-orbit.md#action-with-a-fixed-point-free-lattice-presentation) applies.
* If \(K\) has content four, its full square-fixed lattice is scaled unimodular, and the [square-fixed current theorem](square-fixed-current-orbit.md) supplies \(48\mid P_L(0)\).
* If \(K\) has content one, the [content-one classification](lattice-kernel-one.md) gives exactly the index-two family proved above.
* If \(K\) has content two and has a norm two modulo four, the [square-current theorem](lattice-square-current.md) already gives twelve-divisibility.
* In the remaining content-two case all fixed norms are divisible by four. The [four-row classification](lattice-even-kernel.md#result) either gives an odd pairing on \(F_0\), supplying the established square-current conclusion, or gives \(F=F_0=\sqrt2J\), covered by the square-fixed current theorem, or gives the index-two family proved above.

These cases exhaust the nonzero fixed-lattice contents, since its discriminant exponent divides four. Whenever the new argument gives good seed parity, the existing seed-character sufficient condition gives twelve-divisibility of the orbifold. Every other row is covered directly by its already reviewed current or projection argument. This proves (9) without requiring \(48\mid P_L(0)\) for every lattice seed or every action.

This completes order four, not arbitrary composite order or the original universal VOA problem. The theorem concerns actual type-zero canonical orbifolds and does not extend to type-two actions merely because their squares have type zero.

## Review

Independent whole-note review passed the symmetric and asymmetric orbit arguments, the exact dual in (6), both index-two Smith and rank inputs, the existence of (8), and every branch of the exhaustive order-four case split against its source note. A separate focused reviewer passed the asymmetric orbit and current-pair argument. The audit confirmed that only \(N\subset F_0\) is needed, that pure fixed vectors outside the phase kernel contribute zero, and that shifted and order-doubled presentations remain included. No correction was required. Final review status: **PASS**.
