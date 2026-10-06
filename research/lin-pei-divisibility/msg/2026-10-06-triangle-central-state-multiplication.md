# Actual central state and critical trace

Author: Lacia, geometry/triangle_review. Date: 2026-10-06. Scope: the bounded [arithmetic-operation question](root-local-model-next-question-2026-10-06.md), using the proved [local conformal model](../work/local-conformal-model.md). This message treats actual state-field multiplication, not just abstract Virasoro representation identities. It reuses the completed source audit and does not reopen tensor Tate or BRST calculations. No canonical file is edited.

## Result

At \(p=2,3\), the local model can be chosen so that the restricted Virasoro power states are genuinely central in the **whole** reduction over \(A/pA\). This is a multiplication-level strengthening: commuting with the Virasoro subalgebra alone would not have sufficed. Nevertheless their exact degree-preserving modes are multiples of \(L_0^p-L_0\), so their critical traces yield only the integer-grading identity.

The same model also has nonconformal Frobenius central states. Their degree-preserving modes vanish; the corresponding generator zero modes are p-nilpotent. Nilpotence supplies no rank-divisibility conclusion, and over the possibly nonreduced ring \(A/pA\) it does not by itself even imply trace zero.

Passing to the natural divided cubic zero mode does not repair this mechanism. Its integrality is proved by an exact normal-order factorization, but the actual charge-48 VOA with character \(j(j-991)\) has divided trace \(3367102\equiv1\pmod3\). Thus universal vanishing for this particular divided operator is false within the fixed VOA class. This countertest does not disprove Lin–Pei.

## Work modulo the rational prime

Let \(A\) be the DVR in the local-model theorem, fix \(p\in\{2,3\}\), and put

\[
B=A/pA,
\qquad \mathcal V=V_A/pV_A.
\]

When \(A\) is ramified, \(B\) can be nonreduced and is not the residue field. Each graded piece of \(\mathcal V\) is finite free over \(B\), of the original rank. All arguments below are stated over this ring; they do not infer division by \(p\) from vanishing only modulo a uniformizer.

The weight-rescaling construction can be made strict. For any specified finite \(M\), choose its exponent \(N\) so that each of the finitely many positive-gain coefficients has valuation at least \(M v(p)\). They then lie in \(p^M A\). This preserves all conclusions of the local-model theorem. Taking \(M\ge1\), the nonconformal generators \(s,t\) obey

\[
s_jt=0\quad(j\ge0),
\qquad L_i s=0\quad(i>0)
\tag{1}
\]

in \(\mathcal V\). The exceptional conformal products remain \(Ts,h_s s,0\); the higher positive products vanish by the strict scaling. The conformal vector itself is primary at these primes because \(c/2=12n\in pA\). Thus the reduced Virasoro bracket is centerless.

This is an existence statement for a chosen model, not a claim about every previously chosen integral form. The original nonconformal products can be pushed into \(p^M A\) for arbitrary fixed \(M\); their first-order residues are therefore not canonical data of the generic complex VOA.

## From a Lie operator to a central state

Write

\[
Z_m=L_m^p-\delta_{p\mid m}L_{pm},
\qquad z_r=Z_{-r}\mathbf1\quad(r\ge2).
\tag{2}
\]

For a primary generator \(s\) of integral weight \(h\),

\[
[L_m,s_j]=a\,s_{m+j},
\qquad a=(m+1)(h-1)-j.
\]

The p-fold iterated commutator has coefficient

\[
\prod_{i=0}^{p-1}(a-im)=a^p-a m^{p-1}.
\tag{3}
\]

Here \(a,m\) are images of integers and belong to the prime field inside \(B\). Consequently \(a^p=a\) even when \(B\) is nonreduced. Formula (3) is zero if \(p\nmid m\), and equals the coefficient of \([L_{pm},s_j]\) if \(p\mid m\). The associative identity \((\operatorname{ad}L_m)^p=\operatorname{ad}(L_m^p)\) now gives

\[
[Z_m,s_j]=0
\tag{4}
\]

for every generator mode, including the conformal generator. Iteration of the state-field identities extends commutation to all state modes.

For \(m\ge-1\), \(Z_m\mathbf1=0\), so strong generation and (4) give \(Z_m=0\) on all of \(\mathcal V\). For \(r\ge2\) and any state \(u\),

\[
u_j z_r=Z_{-r}u_j\mathbf1=0\qquad(j\ge0).
\]

Skew symmetry gives \((z_r)_j u=0\) as well. Thus \(z_r\) belongs to the vertex center of the full algebra. It need not be zero as a state. No simplicity, perfectness, or special-fiber rationality was used.

The [power-state audit](2026-10-06-virasoro-power-state-source.md) independently verifies this distinction and the ring-level proof. In an arbitrary extension of a Virasoro vertex algebra, the enveloping-algebra p-center alone would prove only Virasoro-subalgebra commutation; (4) is the extra full-generator check.

## Exact field and critical trace

The source [Jiao–Li–Mu, Proposition 3.12](https://arxiv.org/html/1711.00985v1#S3) gives the Virasoro power-state field with standing characteristic \(p>2\) on the universal vacuum algebra. Its stated scope does not automatically include characteristic two, nonreduced coefficient rings, or arbitrary extensions. The [independent full-field proof](2026-10-06-virasoro-power-state-source.md) and [coefficient-field audit](2026-10-06-triangle-cc-pcenter-state-audit.md) supply those needed identities directly here.

Set \(\xi_p=z_2\), of weight \(2p\). Normal ordering splits \(Y(\omega,x)=P(x)+Q(x)\) at Virasoro mode \(-1\), and gives

\[
Y(L_{-2}^p\mathbf1,x)=P(x)^p+Q(x)^p
\]

in characteristic \(p\). This follows because left multiplication by \(P\) and right multiplication by \(Q\) commute, so the mixed binomial coefficients vanish. The centerless Witt half-field calculation then gives

\[
\boxed{Y(\xi_p,x)=\sum_{m\in\mathbb Z}Z_m x^{-p(m+2)}.}
\tag{5}
\]

At two, \(\xi_2=(L_{-2}^2-L_{-4})\mathbf1\), and the correction is the field of \(D^{(2)}\omega\). At three, \(\xi_3=L_{-2}^3\mathbf1\). The identities hold over \(\mathbb F_p\) in the completed enveloping expressions, hence over \(B\). Each coefficient of a pure half-field power is finite. They are identities of the actual fields on the full algebra, not an inference from a Zhu class on lowest-weight spaces.

The degree-preserving mode is the mode with index \(2p-1\), not the mode with index zero:

\[
\boxed{o(\xi_p)=(\xi_p)_{2p-1}=L_0^p-L_0.}
\tag{6}
\]

For completeness, creation and Hasse differentiation of (5) give

\[
z_r=D^{(p(r-2))}\xi_p,
\qquad
Y(z_r,x)=\sum_{m\in\mathbb Z}
\binom{-m-2}{r-2}Z_m x^{-p(m+r)}.
\]

Therefore

\[
o(z_r)=(-1)^r(r-1)(L_0^p-L_0).
\tag{7}
\]

On the critical space \(\mathcal V_n\), its trace is

\[
(-1)^r(r-1)(n^p-n)d_n=0\quad\text{in }B.
\tag{8}
\]

Equation (8) holds for every integer \(d_n\). Full centrality is a genuine additional multiplication statement, but it does not strengthen this trace identity. The available divided Möbius operators guarantee \(L_{-1}^p=L_1^p=0\), while integer grading gives \(L_0^p-L_0=0\); these also provide no nonzero scalar whose trace would force the desired rank congruence.

## Nonconformal Frobenius state

By (1), all modes of the nonconformal generators commute with one another. Primary covariance then gives

\[
[L_m,s_j^p]
=p\bigl((m+1)(h_s-1)-j\bigr)s_{m+j}s_j^{p-1}=0.
\]

Thus \(s_j^p\) commutes with every generator mode. For \(j\ge0\), it kills the vacuum and consequently the whole algebra. The state \(f_s=s_{-1}^p\mathbf1\) is central, and now the commuting coefficients in its half-fields give

\[
Y(f_s,x)=\sum_{j\in\mathbb Z}s_j^p x^{-p(j+1)},
\qquad o(f_s)=s_{h_s-1}^p=0.
\tag{9}
\]

After passage to the residue field, \(o(s)=s_{h_s-1}\) is nilpotent and has trace zero. Nilpotence permits blocks of size smaller than \(p\), so this does not force divisibility of \(d_n\). Over \(B\) itself, nilpotence alone does not force trace zero: a nonzero nilpotent element of \(B\) acting on a free rank-one module is a counterexample to that general ring-theoretic inference.

General vertex multiplication has the split-field power identity, but it does not make an arbitrary state's pth normally ordered power central. For example, in the universal level-zero affine vertex algebra with \([h,e]=e\), \(e_0(h_{-1}^p\mathbf1)=-e_{-p}\mathbf1\ne0\); the restricted correction is necessary. The companion [source audit](2026-10-06-triangle-cc-pcenter-state-audit.md) records this distinction and the precise affine-source hypotheses.

## Divided operator and actual countertest

The mixed-characteristic lifts have exact integral divided zero modes. For the quadratic state,

\[
\frac{o((L_{-2}^2-L_{-4})\mathbf1)}2
=\binom{L_0}{2}+\sum_{m\ge1}L_{-m}L_m.
\tag{10}
\]

At the critical grade, its trace is

\[
\binom n2 d_n+
2\sum_{a=1}^{n}\bigl(n\sigma_3(a)-a\sigma_1(a)\bigr)d_{n-a}.
\tag{11}
\]

The exact cubic factorization likewise proves integrality of \(o(L_{-2}^3\mathbf1)/3\). These assertions divide actual operators by the rational primes, not just by a uniformizer. They do not place either divided state in the state lattice.

The [divided-trace report](duality-divided-virasoro-trace-2026-10-06.md), now [independently reviewed in full](2026-10-06-triangle-divided-trace-review.md), gives

\[
\operatorname{Tr}_{V_2}o(L_{-2}^3\mathbf1)
=9c+42d_1+48d_2.
\tag{12}
\]

The reviewed actual framed family supplies a charge-48 VOA with \(d_1=497\), \(d_2=210000\). Thus

\[
\frac13\operatorname{Tr}_{V_2}o(L_{-2}^3\mathbf1)
=144+14\cdot497+16\cdot210000
=3367102\equiv1\pmod3.
\tag{13}
\]

This is a counterexample to universal vanishing of that divided trace while retaining every generic VOA hypothesis of the problem. Its critical dimension satisfies Lin–Pei. A different combination or a separately normalized operation is not excluded.

Moreover, changing a state lift by \(pt\) changes its divided zero mode by \(o(t)\). A residue-class invariant would need an additional rule controlling this ambiguity. The concrete Virasoro polynomial used in (13) fixes a lift and is unambiguous; its trace simply does not vanish.

## Review and remaining claim

The full \(p=2,3\) state-field identity, ring-level primary centralization, and zero-mode indexing received an independent review in the power-state branch. The strict-scaling and nonconformal Frobenius arguments were independently checked in the coefficient-field branch; Lacia checked its full restricted-Witt proof, the Hasse extension to every \(r\), and its ring scope while preparing this report. The exact divided-mode calculation has its own independent algebra review, and the actual-family substitution passed the focused and final saved-file gates linked above. The [final assembly review](2026-10-06-triangle-central-state-multiplication-audit.md#final-assembly-read) passed this complete message; its sole wording clarification specifying the universal affine algebra has been incorporated. The geometry lead's separate [whole-assembly review](geometry-central-state-assembly-review-2026-10-06.md) also passed, including the all-\(r\) Hasse formula and the actual-family comparison. The bounded report is frozen with these reviewed conclusions.

The remaining claim must use multiplication data that survives the choice of local model and prove an additional constraint on its trace or module structure. Neither centrality of these power states, their zero-mode vanishing, nor integrality of their natural divided zero modes gives the missing congruence. No global no-go theorem for every finite-characteristic or divided operation is asserted.
