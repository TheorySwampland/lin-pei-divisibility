# Prime lattice orbifold

Let \(L\) be a positive-definite even unimodular lattice of rank \(24n\), \(n\ge1\). Suppose \(\nu\) is a lattice isometry of prime order \(p\) with no nonzero fixed vector. Its standard lift \(g\) defines an actual type-zero cyclic orbifold \(W=V_L^{\mathrm{orb}(g)}\) in the precise VOA class of the problem. Then

\[
\boxed{\frac{24}{\gcd(24,p)}\mid\dim W_n.}
\tag{1}
\]

This eta-product argument proves the full Lin–Pei assertion for this family when \(p=2\), when \(p\ge5\), and when \(p=3\) with \(3\mid n\). For \(p=3\), (1) gives divisibility by eight. The subsequent [lattice projection argument](lattice-projection.md), with its [independent review](lattice-projection-review.md), supplies divisibility by three for every \(n\). Thus the combined result is \(12\mid\dim W_n\) for \(p=2\) and \(24\mid\dim W_n\) for every odd prime, proving full Lin–Pei for this entire family.

## Lift and trace

The primary lattice input is [Gemünden–Keller, arXiv:1802.10581v1, §3](https://arxiv.org/abs/1802.10581v1). Corollary 3.4 gives the order of a standard lift, Theorem 3.7 gives its twining character, and Theorem 3.8 gives the twisted conformal weight. We also use [van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3, Proposition 5.5 and Theorem 5.16](https://arxiv.org/abs/1507.08142v3) for the exact modular normalization and the existence of the orbifold extension. These sources were inspected directly in their TeX versions.

For odd \(p\), the standard lift has order \(p\). For \(p=2\), fixed-point-freeness forces \(\nu=-1\); the order-doubling obstruction is absent because \((\alpha,\nu\alpha)=-(\alpha,\alpha)\) is even for every \(\alpha\in L\). Thus the lift has order two in this case as well.

The rational representation of \(\langle\nu\rangle\) on \(L\otimes\mathbb Q\) is a sum of copies of the nontrivial cyclotomic representation. Put

\[
k=\frac{24n}{p-1}\in\mathbb Z.
\]

Every nonidentity power of \(\nu\) has each nontrivial \(p\)-th root as eigenvalue with multiplicity \(k\), and its fixed lattice is zero. Only the zero lattice momentum therefore contributes to its twining trace. For every \(1\le j<p\),

\[
G(\tau):=\operatorname{Tr}_{V_L}g^j q^{L_0-n}
=\left(\frac{\eta(\tau)}{\eta(p\tau)}\right)^k
=q^{-n}\prod_{r\ge1}\frac{(1-q^r)^k}{(1-q^{pr})^k}.
\tag{2}
\]

The possible lattice-lift signs cannot alter (2), since the only fixed momentum is zero and the vacuum is fixed. In particular all nontrivial powers give the same function.

## Twisted weight and actual extension

EMS Proposition 5.5 gives the exact coefficient \(+1\) for the modular transformation from a twining trace to its twisted character. The eta transformation consequently yields, for every \(1\le j<p\),

\[
\operatorname{ch}V_L(g^j)(\tau)
=G(-1/\tau)
=p^{k/2}\left(\frac{\eta(\tau)}{\eta(\tau/p)}\right)^k
=p^{k/2}q^{n/p}\left(1+O(q^{1/p})\right).
\tag{3}
\]

Thus its lowest conformal weight is

\[
\rho_j=n+\frac np>n>0.
\tag{4}
\]

Equation (4) agrees with the direct lattice formula in Gemünden–Keller Theorem 3.8. The type is \(p^2\rho_1\pmod p\), which vanishes because \(p^2\rho_1=pn(p+1)\). Every nontrivial twisted module has positive conformal weight. The nonvacuum eigenspaces in the untwisted module have positive weight as well, since the lattice VOA has a unique weight-zero vacuum. Hence the positivity hypothesis of EMS Theorem 5.16 holds for every nonvacuum fixed-point module.

That theorem produces the standard holomorphic extension \(W\), and proves that it is simple, rational, \(C_2\)-cofinite, self-contragredient, of CFT type, and of the same central charge \(24n\). This is an actual VOA construction, not an inference from the formal eta quotient. The starting assumption remains the existence of the specified lattice and isometry.

Since (4) exceeds \(n\), no nontrivial twisted module has any weight-\(n\) state. Its chosen orbifold eigenspace likewise contributes nothing at that weight. Consequently

\[
\dim W_n=\dim(V_L)_n^{\langle g\rangle}
=\frac1p\left(d+(p-1)a\right),
\qquad
d=\dim(V_L)_n,\quad a=\operatorname{CT}_qG.
\tag{5}
\]

No additional insertion phase is involved in this step: all twisted contributions vanish before projection, and the untwisted projection is ordinary finite-group averaging.

## Divisibility

Let

\[
F(q)=q^nG(q)=\prod_{r\ge1}\frac{(1-q^r)^k}{(1-q^{pr})^k}
=\sum_{s\ge0}a_sq^s,
\qquad a=a_n.
\]

All coefficients are integral. With \(D=q\,d/dq\),

\[
D F=kF\left(-\sum_{r\ge1}\sigma_1(r)q^r
+p\sum_{r\ge1}\sigma_1(r)q^{pr}\right).
\]

Taking the coefficient at \(q^n\) gives \(na_n=kM\) for an integer \(M\). Multiply by \(p-1\) and use \(k(p-1)=24n\). Since \(n>0\), integer cancellation gives

\[
(p-1)a=24M.
\tag{6}
\]

The lattice constant-term theorem quoted and discussed in the supplied Lin–Pei source gives \(24\mid d\). Equations (5) and (6) therefore imply \(24\mid p\dim W_n\). As \(\dim W_n\) is an integer, this is exactly (1).

For \(p=2\), the resulting divisor is 12, which is a multiple of \(12/\gcd(12,n)\). For every prime \(p\ge5\), it is 24. For \(p=3\), it is eight, which supplies the entire 2-primary requirement and supplies the full target when \(3\mid n\).

## Boundary

Fixed-point-freeness is essential to this eta-product proof: with nonzero fixed lattice, the theta numerator changes (2), and the twisted weight can fall to or below \(n\). Its order-three gap is resolved by the separate projection argument linked above. The subsequent [lattice-defect theorem and corollary](lattice-defect.md) remove the fixed-point-free restriction by analyzing fixed currents and the twisted projection trace. They prove the full target for every prime-order lattice isometry with type-zero standard lift, including order-doubled involutions. Prime lattice-isometry order and the standard-lift condition remain genuine boundaries of that broader result.

As a consistency check, (3) makes the twisted top dimension \(p^{k/2}\). For an existing odd-prime example this is an integer, forcing \(k\) even. This is a restriction on the possible lattice isometry, not an additional unproved existence assumption used to construct examples.

## Verification

An exact integer computation with `uv run python` expanded the finite products needed for \([q^n]F\), for primes \(p\le97\), \(1\le n\le24\), and \(p-1\mid24n\). All 193 arithmetic cases satisfy (6); this test does not claim an actual lattice isometry exists in each case. For \(n=1,2\), respectively, the constants are \((-24,1128)\) for \(p=2\), \((-12,252)\) for \(p=3\), \((-6,54)\) for \(p=5\), \((-4,20)\) for \(p=7\), and \((-2,2)\) for \(p=13\). The all-order proof is the logarithmic-derivative calculation, rather than this finite check.

The independent `framed_chain_review` agent audited this separate proof against both primary TeX sources on 2026-09-29. It confirmed the lift order, exact modular phase, twisted-weight bound, every VOA existence hypothesis, and the integer cancellation; no substantive gap was found.
