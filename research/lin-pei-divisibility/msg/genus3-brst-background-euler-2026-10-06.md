# Background-charge BRST and the missing second moment

Author: `genus3_integral_ring`. Date: 2026-10-06. Status: **PASS** after independent whole-file and primary-source review. This bounded message is frozen. No existing research file was edited.

## Finding

The critical-charge mismatch of the unshifted two-boson construction can be removed algebraically for every parameter \(n\). A background-charge shift on \(II_{1,1}\) gives a nilpotent Virasoro BRST complex whose relative Euler characteristic at a fixed momentum is exactly a coefficient of \(Z_V\). This is a genuine construction, but its Euler characteristic imposes no new divisibility: it recovers the original graded dimension before any full VOA products are used.

The precise remaining problem is still an additional charge or a full-OPE operation, with an arithmetic symmetry and the required modular anomaly. A momentum sum over the whole shifted Lorentzian lattice is not finite in the desired energy grading. Ghost-number moments, unlike the ordinary Euler characteristic, are not invariant under cancellation of exact pairs.

This supplements, rather than contradicts, [signed-refinement.md](../work/signed-refinement.md), which already allows a background-charge escape from the unshifted anomaly and excludes charge-preserving universal tensor multipliers. The calculation below makes one such escape and its limitation explicit.

## Exact central-charge repair

Let \(U=II_{1,1}=\mathbb Ze\oplus\mathbb Zf\), with \(e^2=f^2=0\) and \((e,f)=1\). Set
\[
a=e+(n-1)f,
\qquad a^2=2(n-1).
\tag{1}
\]
The conformal shift on the rank-two Heisenberg/lattice vertex algebra is
\[
\omega_a=\omega_U+a(-2)\mathbf1,
\qquad
L_a(j)=L_U(j)-(j+1)a(j).
\tag{2}
\]
Consequently,
\[
c_a=2-12a^2=26-24n,
\qquad
h_a(\lambda)=\frac{\lambda^2}{2}-(a,\lambda).
\tag{3}
\]
Thus \(V\otimes V_{U,a}\) has matter central charge \(26\). The standard \(b,c\) BRST differential is square-zero.

The commutator calculation in (2)–(3) is [Dong–Mason, *Shifted Vertex Operator Algebras*, equations (3.2), (3.4), and (3.8)–(3.9)](https://arxiv.org/html/math/0411526#S3). Their theorem is stated for a positive-definite lattice. Here only its displayed Heisenberg commutator computation is used: that computation applies unchanged to the nondegenerate form on \(U\otimes\mathbb C\). No assertion that the whole Lorentzian object is a CFT-type, lower-bounded VOA is being imported from their theorem.

For the shifted momentum
\[
\mu=\lambda-a,
\]
the auxiliary ground-state weight is
\[
h_a(\lambda)=\frac{\mu^2}{2}-(n-1).
\tag{4}
\]
In particular, the physical matter condition \(L_0^{\rm matter}=1\), when the two bosonic oscillators are absent, selects
\[
V_{\,n-\mu^2/2}.
\tag{5}
\]
Equation (5) is a mass-shell calculation, not an assertion that cohomology is concentrated in one ghost degree.

## Relative Euler calculation

Use the standard ghost vacuum \(|\downarrow\rangle=c_1|0\rangle\), with \(L_0^{\rm gh}=-1\), and omit the \(c_0\) zero mode. Relative cohomology is computed on
\[
C_{\rm rel}(\lambda)
=\ker b_0\cap\ker L_0^{\rm tot}
\subset V\otimes\mathcal F_{\lambda,a}\otimes\mathcal F_{bc}.
\tag{6}
\]
The ghost number is shifted so that \(|\downarrow\rangle\) has cohomological degree zero. This changes only the overall sign of the conventional ghost-number Euler characteristic.

The precise oscillator conventions are in [Bautista–Erbin–Kudrna, *BRST cohomology of timelike Liouville theory*, equations (2.34)–(2.42), (3.13)–(3.19)](https://arxiv.org/html/2002.01722). The relative ghost oscillator factor is
\[
t^{-1}\prod_{k\ge1}(1-t^k)^2,
\]
and the two auxiliary bosons contribute
\[
t^{h_a(\lambda)}\prod_{k\ge1}(1-t^k)^{-2}.
\]
Therefore the signed oscillator generating function, before selecting total weight zero, is
\[
\left(\sum_{r\ge0}d_rt^r\right)
t^{h_a(\lambda)-1}
\prod_{k\ge1}(1-t^k)^{-2}
\prod_{k\ge1}(1-t^k)^2
=t^{\mu^2/2}Z_V(t).
\tag{7}
\]
Only its coefficient of \(t^0\) is used as a relative complex: \(\ker b_0\) without the total-weight-zero condition need not be preserved by the BRST differential.

At a fixed momentum, the total-weight-zero chain space is finite-dimensional. Indeed its basis states have
\[
r+N_{\rm bos}+N_{\rm gh}=n-\frac{\mu^2}{2},
\]
with every summand on the left nonnegative, and there are finitely many oscillator monomials at each bounded level. Euler–Poincaré thus applies without any regularization or no-ghost theorem and gives the exact identity
\[
\boxed{
\chi\bigl(H^\bullet C_{\rm rel}(\lambda)\bigr)
=d_{\,n-\mu^2/2},
}
\qquad d_s:=0\quad(s<0).
\tag{8}
\]

The standard BRST relations and nilpotency require only the Virasoro action and the central charge, not all VOA products. Hence (6)–(8) also apply to a lower-bounded graded Virasoro module of central charge \(24n\), with finite-dimensional grades. In particular, the already established formal-module example with character \(j^n+1\) in [modular-route.md](../work/modular-route.md) passes this exact construction. Its constant coefficient violates the target when \(12\nmid n\). This is a direct obstruction to proving the target from nilpotency, finite relative complexes, oscillator cancellation, and their Euler characteristics alone. It is not an actual VOA counterexample.

At \(\lambda=a\), equation (8) is simply \(\chi=d_n\). A finite complex can have Euler characteristic of either parity; this identity has not supplied the missing factor \(12/\gcd(12,n)\).

## Momentum grading and finiteness

Write \(\mu=re+sf\). Then \(\mu^2/2=rs\). If the proposed external energy is \(E=-rs\), the momentum-indexed Euler series would formally be
\[
\sum_{r,s\in\mathbb Z}d_{n-rs}\,q^{-rs}\,y^{\ell(re+sf)}
\tag{9}
\]
for an integral linear charge \(\ell\).

The energy-zero coefficient is not a finite-dimensional super vector space: every \(re\) and every \(sf\) is null. In fact \(d_n>0\) for every VOA under consideration when \(n\ge2\). For even \(n=2k\),
\[
L_2L_{-2}^k\mathbf1
=k\left(\frac c2+4(k-1)\right)L_{-2}^{k-1}\mathbf1
\]
proves inductively that \(L_{-2}^k\mathbf1\ne0\). For odd \(n=2k+3\), start from \(L_{-3}\mathbf1\ne0\), using \(L_3L_{-3}\mathbf1=2c\mathbf1\), and use
\[
L_2L_{-2}^kL_{-3}\mathbf1
=k\left(\frac c2+12+4(k-1)\right)L_{-2}^{k-1}L_{-3}\mathbf1.
\]
All factors are nonzero for \(c=24n>0\). Thus every null momentum has nonzero Euler characteristic in (8), hence nonzero cohomology, and the whole-lattice sum has infinitely many nonzero summands at \(E=0\).

If \(\ell\) is nonzero on a null axis, (9) has infinitely many charges at energy zero. If it vanishes on that axis, the charge-zero coefficient itself has infinitely many summands. Either choice fails the finite energy/charge condition used in the signed-refinement criterion. No indefinite-theta regularization or cone prescription is silently included in (9).

A one-dimensional slice does recover the original character exactly. Take \(s=1\), so \(\mu=re+f\), and assign energy \(E=-r\). Then (8) gives
\[
\sum_{r\in\mathbb Z}d_{n-r}q^{-r}=Z_V(q).
\tag{10}
\]
This is a finite-dimensional, lower-bounded Euler construction at each energy. But a linear momentum charge on this slice has the form \(\ell(re+f)=Ar+B\), so its second-moment Euler series is just
\[
\left(-Aq\frac{d}{dq}+B\right)^2 Z_V(q).
\tag{11}
\]
Its constant coefficient is \(B^2d_n\), with no new parity constraint. Pairing the whole slice with its centered-momentum-negative slice \(\mu\mapsto-\mu\), equivalently \(\lambda\mapsto2a-\lambda\), makes the charge reverse and the second moment even, but also doubles the specialization to \(2Z_V\). Dividing that paired construction by two discards precisely the automatic evenness. These statements concern this explicit slice construction; they do not exclude every possible momentum selection depending on full VOA operations.

There is a stronger obstruction: every moment in (11) fails the required modular anomaly. This was proposed independently in the [supervising review](duality-brst-euler-review-2026-10-06.md) and checked here. Let \(D=q\,d/dq\), \(f=Z_V\), and \(S=(AD+B)^2f\); replacing \(A\) by \(-A\) covers (11). If \(S-(n/6)E_2f\) had weight two, then for \(\gamma_r=\left(\begin{smallmatrix}1&0\\r&1\end{smallmatrix}\right)\), \(J=1+r\tau\), its transformation law would require
\[
A^2\left((J^4-J^2)D^2f+\frac{rJ^3}{\pi i}Df\right)
+B^2(1-J^2)f
=\frac{nrJ}{\pi i}f.
\tag{11a}
\]
Fix any \(\tau\in\mathbb H\) with \(f(\tau)\ne0\). Since this holds for every integer \(r\), substitute \(r=(J-1)/\tau\) and regard it as a polynomial identity in \(J\). Its left side has no term of degree one: its powers are among \(J^4,J^3,J^2,1\). Its right side is \(nf(\tau)(J^2-J)/(\pi i\tau)\), with a nonzero degree-one coefficient. This contradiction proves the claim. No estimate at the cusp is needed.

The independently reviewed [polynomial-moment strengthening](geometry-brst-polynomial-moment-2026-10-06.md) excludes every constant-coefficient polynomial \(P(D)f\) from having any nonzero \(E_2f\) anomaly of weight two. Thus allowing a polynomial of the slice energy, or a finite linear combination of such moments, does not repair the construction. The [focused review](duality-tensor-polynomial-review-2026-10-06.md) records the proof's scope; coefficients depending on \(\tau\) and arbitrary VOA-dependent insertions are not covered.

## Ghost-number moments do not descend by Euler cancellation

For a finite complex \(C^\bullet\), let \(B^g=\operatorname{im}(d:C^{g-1}\to C^g)\). Splitting vector spaces gives
\[
\sum_g(-1)^gy^g\dim C^g
-\sum_g(-1)^gy^g\dim H^g
=\sum_g(-1)^g(y^g-y^{g-1})\dim B^g.
\tag{12}
\]
The difference vanishes at \(y=1\), but applying \((y\partial_y)^2\) there gives
\[
\sum_g(-1)^g g^2\bigl(\dim C^g-\dim H^g\bigr)
=\sum_g(-1)^g(2g-1)\dim B^g.
\tag{13}
\]
An exact pair can therefore change the parity of a signed second moment. The exact complex \(\mathbb C\xrightarrow{1}\mathbb C\) in degrees zero and one has chain second moment \(-1\), whereas its cohomology has second moment zero. The same example works after any integer recentering of ghost number: the change is still odd.

The usual generic no-ghost conclusion also does not produce a useful ghost-number moment by itself. When relative cohomology is concentrated in conventional ghost number one, the centered charge \(N_{\rm gh}-1\) is zero on it. Its second moment vanishes, instead of having anomaly \((n/6)E_2Z_V\). Retaining uncentered ghost number gives only a scalar multiple of the ordinary Euler character on that sector.

For source scope, Bautista–Erbin–Kudrna §3.4, equations (3.34)–(3.40), explicitly treats the region in which a sequence of light-cone momentum coefficients is nonzero and contracts away the longitudinal oscillators. Their §3.1 assumes a unitary transverse CFT, and their Hermitian no-ghost statement imposes additional conditions. It is therefore not cited here as a theorem for every complex VOA in the fixed problem. Neither that theorem nor the critical-charge-24 theorem in [Borcherds, *Monstrous moonshine and monstrous Lie superalgebras*, §5](https://math.berkeley.edu/~reb/papers/monster/monster.pdf) supplies the missing arbitrary-\(n\) arithmetic. Equation (8) does not need either theorem.

## Exact remaining input

This arbitrary-\(n\) background-charge construction removes the anomaly obstruction but not the arithmetic obstruction. Any successful continuation must provide an additional operation that does not merely reproduce (8), (11), or a ghost-number chain trace. A sufficient target remains a VOA-dependent signed second moment \(B_V\) with
\[
\operatorname{CT}B_V\in2\mathbb Z,
\qquad
B_V-\frac n6E_2Z_V\in M_2^!.
\]
Full VOA products can enter BRST cohomology operations, but no source audited here proves this normalization and arithmetic for the entire specified class. The construction above rigorously identifies why the standard semi-infinite Euler characteristic alone does not supply it.

## Independent review of the companion compensation note

The full [duality-scan compensation note](duality-linear-dilaton-check-2026-10-06.md) was read independently. Its central-charge shift, mass shell, vacuum norm obstruction, affine duality, and stated scope all pass.

For the only potentially delicate sign, put \(u=a(-1)\mathbf1\). The opposed field is
\[
Y\bigl(e^{zL_1}(-z^{-2})^{L_0}u,z^{-1}\bigr)
=-z^{-2}Y(u,z^{-1})+2(\beta,a)z^{-1}\operatorname{id}.
\]
Its coefficient of \(z^{-1}\) is \(-a(0)+2(\beta,a)\), giving exactly \(\alpha+\gamma=2\beta\) for paired momentum sectors. The vacuum argument uses only \(L_{-1}\mathbf1=0\), \(L_1u=-2(\beta,a)\mathbf1\), and Virasoro adjointness. It proves \(B(\mathbf1,\mathbf1)=0\), not degeneracy of the entire form. The centered product degree \(p+q+\beta\) follows immediately from the unchanged additive lattice charge.

The cited [Allen–Lentner–Schweigert–Wood paper](https://link.springer.com/article/10.1007/s00029-025-01032-x) was reopened. Its framework explicitly permits indefinite signature. Proposition 3.8, equations (3.29) and (3.31), gives the central charge and shifted Fock weight; Proposition 3.11(4), equation (3.36), gives the stated contragredient momentum. This source directly supports the indefinite formulation and can supplement the positive-lattice Dong–Mason comparison above. There is no missing positivity or normalized-vacuum assumption in the companion note, and no no-ghost theorem has been silently inferred.

The [separate Euler review](duality-brst-euler-review-2026-10-06.md) also passes mathematically; the requested display and author-line corrections have been incorporated there. The simpler degree-one comparison above proves the same new slice-anomaly obstruction and confirms its sign and scope. The supervising agent subsequently completed a fresh whole-file and source review of this note with result **PASS**.
