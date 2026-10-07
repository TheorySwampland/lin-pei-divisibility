# Background-charge BRST construction

Status: independent whole-note review **PASS**. The construction below realizes the critical space \(V_n\) in finite relative BRST cohomology for every \(n\), without unitarity or an integral VOA form. It does not force its dimension to satisfy Lin–Pei. The same construction works for graded Virasoro representations that fail the target arithmetic, and all polynomial momentum moments in its character-recovering slice miss the required modular anomaly.

This makes precise the background-charge possibility left open in [the signed-refinement note](signed-refinement.md). The VOA class and target remain exactly those in [the problem](../input/problem.md).

The later [full-operation calculation](background-charge-brst-product.md) goes beyond the Virasoro-only test: the centered Lian–Zuckerman product and bracket land in the original weight-one current summands and both vanish when \(V_1=0\). The centered relative pairing is symmetric. This uses the actual VOA multiplication but supplies no additional rank divisor; other momenta and higher operations remain separate.

## Convention and statement

Let \(V\) be strongly rational and holomorphic, of central charge \(24n\), with

\[
f(\tau)=Z_V(\tau)=\sum_{r\ge0}d_rq^{r-n},
\qquad d_r=\dim V_r,\qquad n\ge1.
\]

Put \(d_r=0\) when \(r<0\). In the BRST complex, use cohomological degree \(j=N_{\mathrm{gh}}-1\), so the ghost ground state \(c_1|0\rangle\) has degree zero. The ordinary physical ghost number of the resulting degree-zero cohomology is one.

Let \(U=\mathbb Ze\oplus\mathbb Zf_0\) be the hyperbolic lattice with \(e^2=f_0^2=0\) and \((e,f_0)=1\), and set

\[
a=e+(n-1)f_0,\qquad \mu=\lambda-a\quad(\lambda\in U).
\tag{1}
\]

The following statements hold.

* The background-charge modification of the two lattice bosons has central charge \(26-24n\). Tensoring with \(V\) therefore admits the standard nilpotent Virasoro BRST differential.
* At every fixed momentum \(\lambda\), the relative complex is finite-dimensional and has Euler characteristic \(d_{n-\mu^2/2}\).
* At \(\lambda=a\), its cohomology is concentrated in degree zero and is isomorphic as a vector space to \(V_n\).
* The slice \(\mu=re+f_0\), with external energy \(-r\), has Euler character \(Z_V\). For \(n\ge3\), it is an actual cohomology character concentrated in degree zero.
* No moment on this slice that is a fixed polynomial in its momentum can have the required nonzero \(E_2Z_V\) anomaly. For \(n\ge2\), the full Lorentzian momentum sum also fails the necessary finiteness condition.

The auxiliary lattice vertex algebra is used with its separate momentum grading. Its indefinite conformal grading is not bounded below globally, and it is not an additional strongly rational VOA.

## Central-charge compensation

Shift the lattice conformal vector by

\[
\omega_a=\omega_U+a(-2)\mathbf1.
\]

The Heisenberg commutation relations give

\[
L_m^a=L_m^U-(m+1)a(m),\qquad
c_a=2-12a^2=26-24n.
\tag{2}
\]

On the Fock ground state of momentum \(\lambda\),

\[
h_a(\lambda)=\frac{\lambda^2}{2}-(a,\lambda)
=\frac{\mu^2}{2}-(n-1).
\tag{3}
\]

These are integral weights because \(a,\lambda\in U\). The formulas agree with [Allen–Lentner–Schweigert–Wood, Proposition 3.8, equations (3.29) and (3.31)](https://link.springer.com/article/10.1007/s00029-025-01032-x), whose framework allows an indefinite Heisenberg form.

The matter system \(V\otimes V_{U,a}\) has central charge 26, so adjoining the \(b,c\) ghosts of central charge \(-26\) gives a square-zero BRST operator \(Q\), with

\[
\{Q,b_0\}=L_0^{\mathrm{tot}},\qquad
[Q,L_0^{\mathrm{tot}}]=0.
\tag{4}
\]

These identities are algebraic consequences of the Virasoro and ghost relations. They do not require a positive-definite Hermitian form.

## Finite relative Euler characteristic

At a fixed momentum, define

\[
C_{\mathrm{rel}}(\lambda)
=\ker b_0\cap\ker L_0^{\mathrm{tot}}
\subset V\otimes\mathcal F_{\lambda,a}\otimes\mathcal F_{bc}.
\tag{5}
\]

Equation (4) makes this a subcomplex. The relative ghost space omits the \(c_0\) mode and has signed oscillator character

\[
t^{-1}\prod_{k\ge1}(1-t^k)^2.
\]

The two bosons contribute \(t^{h_a(\lambda)}\prod_{k\ge1}(1-t^k)^{-2}\). Thus their oscillator factors cancel, and the signed generating function before taking total weight zero is

\[
\left(\sum_{r\ge0}d_rt^r\right)t^{h_a(\lambda)-1}
=t^{\mu^2/2}Z_V(t).
\tag{6}
\]

The ghost conventions and relative differential are recorded in [Bautista–Erbin–Kudrna, equations (2.34)–(2.42) and (3.13)–(3.21)](https://arxiv.org/html/2002.01722).

Every chain vector in (5) satisfies

\[
r+N_{\mathrm{bos}}+N_{\mathrm{gh}}^{\mathrm{osc}}
=n-\frac{\mu^2}{2}.
\tag{7}
\]

Here \(N_{\mathrm{bos}}\) and \(N_{\mathrm{gh}}^{\mathrm{osc}}\) are oscillator levels above their respective ground states; the latter is distinct from the signed ghost number \(N_{\mathrm{gh}}\). All three quantities on the left are nonnegative integers. Each matter grade is finite-dimensional, and only finitely many oscillator monomials have bounded level. Hence the entire fixed-momentum relative complex is finite-dimensional. Euler–Poincaré applies without regularization and gives

\[
\boxed{\displaystyle
\sum_j(-1)^j\dim H^j_{\mathrm{rel}}(\lambda)
=d_{\,n-\mu^2/2}.}
\tag{8}
\]

Only the total-weight-zero coefficient in (6) is used as a complex. The larger space \(\ker b_0\) by itself need not be preserved by \(Q\).

## Algebraic quartet concentration

Write \(\lambda=\lambda_e e+\lambda_f f_0\). For \(m\ne0\), the linear oscillator part of \(L_m^a\) is

\[
\bigl(\lambda_e-(m+1)\bigr)e_m
+\bigl(\lambda_f-(m+1)(n-1)\bigr)(f_0)_m.
\tag{9}
\]

If either coefficient sequence is nonzero for every nonzero integer \(m\), then

\[
H^j_{\mathrm{rel}}(\lambda)=0\quad(j\ne0),
\qquad
H^0_{\mathrm{rel}}(\lambda)\cong V_{\,n-\mu^2/2}.
\tag{10}
\]

To prove this, suppose the coefficient \(P_m\) of \((f_0)_m\) never vanishes; interchange the two light-cone directions for the other case. Give the oscillator operators auxiliary degrees

\[
\deg e_m=\deg c_m=1,\qquad
\deg(f_0)_m=\deg b_m=-1,\qquad
\deg V=0.
\]

The relative differential decomposes as \(\widehat Q=Q_0+Q_1+Q_2\) by this degree, with

\[
Q_0=\sum_{m\ne0}P_mc_{-m}(f_0)_m.
\]

The matter Virasoro, quadratic-boson, and cubic-ghost terms have degree one; the other linear-boson term has degree two. For each \(m>0\),

\[
[Q_0,e_{-m}]=mP_mc_{-m},
\qquad
\{Q_0,b_{-m}\}=P_{-m}(f_0)_{-m},
\qquad
Q_0c_{-m}=Q_0(f_0)_{-m}=0.
\tag{11}
\]

On \(\mathbb C[e_{-m},(f_0)_{-m}]\otimes\Lambda(c_{-m},b_{-m})\), this is the tensor product of a polynomial de Rham complex and a one-variable Koszul complex. Both coefficients are nonzero, so their cohomology is only the constant oscillator vacuum. Their contractions preserve oscillator level, making the calculation valid inside each fixed total-weight subspace.

The relative complex is finite by (7), so the auxiliary filtration is bounded. Its first spectral-sequence page is \(V_{n-\mu^2/2}\) tensored with the ghost vacuum, in a single cohomological degree. All higher differentials therefore vanish, proving (10). This is a vector-space identification, not a claimed preservation of all vertex products or a canonical choice of representatives.

At \(\lambda=a\), the first coefficient in (9) is \(-m\), so (10) realizes \(V_n\) for every \(n\). On \(\lambda=a+re+f_0\), the second coefficient is \(1-m(n-1)\), which never vanishes when \(n\ge3\). This proves concentration on that entire slice. No assertion about the exceptional \(n=2\) slice is needed.

The method agrees with the oscillator reduction in [Bautista–Erbin–Kudrna, equations (3.30)–(3.40)](https://arxiv.org/html/2002.01722). Their physical setup assumes a unitary transverse theory. The finite-filtration argument above supplies the algebraic statement used here independently of that assumption; it does not assert positivity of the resulting space.

## Affine duality and vacuum normalization

For any Heisenberg vector \(u\), the shifted conformal structure gives

\[
L_1^a u(-1)\mathbf1=-2(a,u)\mathbf1.
\]

An invariant bilinear form \(B\) consequently satisfies

\[
0=B(L_{-1}^a\mathbf1,u(-1)\mathbf1)
=-2(a,u)B(\mathbf1,\mathbf1).
\]

Since the chosen \(a\ne0\), it follows that \(B(\mathbf1,\mathbf1)=0\). A pairing normalized by vacuum norm one cannot be retained under this shift. This does not say that every invariant form is degenerate, and it does not obstruct the algebraic BRST construction above.

The opposed zero mode is \(u(0)^{\mathrm{opp}}=-u(0)+2(a,u)\), so paired momentum sectors satisfy

\[
\lambda+\gamma=2a.
\tag{12}
\]

This agrees with [Allen–Lentner–Schweigert–Wood, Proposition 3.11(4), equation (3.36)](https://link.springer.com/article/10.1007/s00029-025-01032-x). The reflection \(\lambda\mapsto2a-\lambda\) is affine and sends momentum zero to \(2a\); it cannot be a vacuum-preserving vertex algebra automorphism. Centering at \(\mu=\lambda-a\) changes it to \(\mu\mapsto-\mu\), but products of centered degrees \(\mu,\nu\) have degree \(\mu+\nu+a\). Thus ordinary additive root grading and centered duality cannot both be transferred unchanged from the unshifted construction.

Because \(2a\in U\), the full lattice module can nevertheless be isomorphic to its contragredient after forgetting individual momentum labels. The conclusions above concern vacuum normalization and the momentum grading, not an assertion of non-self-contragredience of that full module. At \(n=1\), the usual alternative \(a=0\) also cancels the central charge; the uniform nonzero choice (1) is used here to obtain the stated centered quartet realization.

## Momentum trace

Writing \(\mu=re+sf_0\) gives \(\mu^2/2=rs\). Summing the fixed-momentum Euler characteristics with external energy \(E=-rs\) would give

\[
\sum_{r,s\in\mathbb Z}d_{n-rs}q^{-rs}y^{\ell(re+sf_0)}
\tag{13}
\]

for an integral linear charge \(\ell\). For \(n\ge2\), its energy-zero part contains infinitely many nonzero contributions from the null axes.

Indeed, \(d_n>0\): even grades contain nonzero \(L_{-2}^k\mathbf1\), and odd grades at least three contain nonzero \(L_{-2}^kL_{-3}\mathbf1\). This follows from \(L_3L_{-3}\mathbf1=2c\mathbf1\) and

\[
L_2L_{-2}^kv
=k\left(\frac c2+4h+4(k-1)\right)L_{-2}^{k-1}v
\]

for \(L_2v=0\), \(L_0v=hv\), applied to the vacuum or \(v=L_{-3}\mathbf1\). All induction factors are nonzero at \(c=24n>0\). Equation (8) then ensures nonzero cohomology at every null momentum. If \(\ell\) is nonzero on a null axis, there are infinitely many charges at energy zero; if it vanishes there, one charge coefficient has infinitely many summands. Either possibility fails the finite energy/charge requirement. No cone prescription or indefinite-theta regularization is part of (13).

The slice \(s=1\) does repair finiteness:

\[
\sum_{r\in\mathbb Z}d_{n-r}q^{-r}=Z_V(q).
\tag{14}
\]

A linear charge \(Ar+B\) gives the second moment \((-AD+B)^2Z_V\), where \(D=q\,d/dq\). More generally, any fixed polynomial charge and any fixed polynomial moment of it gives \(P(D)Z_V\), with coefficients independent of \(\tau\). The next proposition excludes every such moment.

## Polynomial anomaly obstruction

**Proposition.** Let \(f\ne0\) be a weight-zero modular function for \(\mathrm{SL}_2(\mathbb Z)\), and let \(P\in\mathbb C[X]\) have constant coefficients. For \(\kappa\ne0\), the function

\[
P(D)f-\kappa E_2f
\tag{15}
\]

does not transform with weight two. The coefficients of \(P\) may depend on \(f\) or \(n\), but not on \(\tau\).

**Proof.** Put \(\gamma_r=\left(\begin{smallmatrix}1&0\\r&1\end{smallmatrix}\right)\), \(J=1+r\tau\), and \(F_k(\tau)=(D^kf)(\gamma_r\tau)\). The chain rule gives

\[
F_0=f,\qquad F_{k+1}=J^2DF_k,\qquad F_1=J^2Df.
\]

For \(k\ge1\), induction expresses \(F_k\) as a polynomial in \(J,r\), with coefficients involving derivatives of \(f\), divisible by \(J^{k+1}\). Differentiating with \(r\) fixed lowers a power of \(J\) by at most one, and the factor \(J^2\) increases the resulting minimum power by one.

Fix a point where \(f(\tau)\) is finite and nonzero. Substitute \(r=(J-1)/\tau\). Every \(F_k-J^2D^kf\), \(k\ge1\), has no term of degree one in \(J\); the \(k=0\) term \((1-J^2)f\) has none either. Therefore

\[
(P(D)f)(\gamma_r\tau)-J^2P(D)f(\tau)
\]

has zero coefficient at \(J^1\). If (15) had weight two, the \(E_2\) transformation would require this difference to equal

\[
\frac{6\kappa rJ}{\pi i}f(\tau)
=\frac{6\kappa f(\tau)}{\pi i\tau}(J^2-J),
\]

whose coefficient at \(J^1\) is nonzero. The modular identity would hold for every integer \(r\), hence as a polynomial identity, a contradiction. ∎

Taking \(\kappa=n/6\) excludes the anomaly required by the signed-refinement criterion for every polynomial momentum moment in (14). The centered ghost-number charge also vanishes on the concentrated cohomology, while uncentered ghost number only multiplies its character by a scalar. Neither supplies that anomaly.

Away from concentration, a ghost-number moment cannot be computed by ordinary Euler cancellation. If \(B^j=\operatorname{im}(d:C^{j-1}\to C^j)\), then

\[
\sum_j(-1)^jy^j\bigl(\dim C^j-\dim H^j\bigr)
=\sum_j(-1)^j(y^j-y^{j-1})\dim B^j.
\tag{16}
\]

Applying \((y\partial_y)^2\) at \(y=1\) shows that the second moment differs by \(\sum_j(-1)^j(2j-1)\dim B^j\), which need not be even. Thus the cohomological differential cannot be ignored in a ghost-number refinement.

## Scope

All differential, finiteness, and quartet arguments above use only a lower-bounded graded Virasoro representation of central charge \(24n\), with finite-dimensional nonnegative integer grades. They do not use the full multiplication of \(V\). The [formal Virasoro-module construction](modular-route.md) with character \(j^n+1\) therefore admits exactly the same relative complexes and centered concentration, although its constant coefficient violates Lin–Pei whenever \(12\nmid n\). It is not an actual VOA counterexample; it proves that the structures used here cannot by themselves establish the conjecture.

The full VOA still provides additional operations on BRST cohomology. No argument here excludes a construction using them, a different finite momentum selection, or a charge not polynomial in this slice momentum. What remains missing is a coefficient-sensitive operation with proved even integral constant term and the exact \((n/6)E_2Z_V\) anomaly. The present construction establishes the relative cohomology realization and the stated restrictions, not that missing arithmetic input.

## Review

The compensation, affine duality, finite Euler calculation, and quartet argument were independently reviewed in [the compensation message](../msg/duality-linear-dilaton-check-2026-10-06.md), [the Euler review](../msg/duality-brst-euler-review-2026-10-06.md), and [the quartet note](../msg/genus3-brst-quartet-2026-10-06.md). The polynomial proposition was independently checked in [the polynomial review](../msg/duality-tensor-polynomial-review-2026-10-06.md). Those reviews included the primary-source normalizations, level-preserving contractions, bounded filtration, and the absence of a unitarity assumption.

A separate reviewer then read this complete note, requested a distinct symbol for ghost oscillator level, and reread the corrected whole note. The [final whole-note review](../msg/review-redistribution-background-brst-2026-10-06.md) passed the construction, scope, and polynomial obstruction. Local links, mathematical delimiters, and whitespace were checked. Final review status: **PASS**.

The lead's [saved-file scope review](../msg/root-brst-scope-correction-2026-10-06.md) subsequently aligned the summary's full-momentum finiteness statement with its proved range \(n\ge2\). The centered realization and polynomial-anomaly statements retain their original ranges.
