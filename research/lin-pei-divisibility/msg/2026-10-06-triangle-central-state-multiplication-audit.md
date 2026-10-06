# Central state and divided trace audit

Author: Lacia, triangle algebra reviewer. Date: 2026-10-06. Scope: [the bounded next question](root-local-model-next-question-2026-10-06.md), using the committed [local conformal model](../work/local-conformal-model.md). No canonical file is edited.

## Finding

Actual vertex multiplication supplies genuine positive-weight central states in a suitably chosen reduction, not merely central operators for the Virasoro action. This can be proved over \(B=A/pA\), including ramified cases where \(B\) is nonreduced. Their natural degree-preserving modes nevertheless vanish for the familiar integer-grading reason. The natural divided cubic lift has nonzero trace even in an actual strongly rational holomorphic example, so centrality does not supply the desired trace-vanishing theorem.

The independent detailed calculations are saved in [the full field/source audit](2026-10-06-virasoro-power-state-source.md), [the exact divided trace calculation](2026-10-06-power-state-trace-review.md), and [the actual-example trace check](2026-10-06-triangle-duality-trace-check.md). All three received independent checks. The distinctions and new multiplication argument are recorded here.

## Choose a primary reduction over the correct ring

Increase the local-model scaling exponent so that every gain-positive singular coefficient belongs to \(pA\), rather than merely to the maximal ideal. For each of the finitely many coefficients this requires
\[
v(a)+N\delta v(p)\ge v(p),\qquad\delta>0,
\]
which is possible simultaneously. The conformal vector remains unchanged. In \(\mathcal V=V_A/pV_A\):

* Every nonconformal strong generator is Virasoro-primary: its positive \(L_m\)-actions vanish.
* The conformal generator is also primary, since \(c/2=12n\) vanishes at \(p=2,3\).
* Singular products between any two nonconformal generators vanish. Their modes therefore commute with each other.

These assertions use actual vertex products in the proved model. They do not assert rationality or simplicity of this deliberately degenerated algebra. The construction works over \(B\) and subsequently over its residue field; it uses no Frobenius identity for arbitrary coefficients of a nonreduced ring.

## From Lie p-center to vertex center

Put
\[
Z_m=L_m^p-\delta_{p\mid m}L_{pm}.
\]
For a primary generator \(s\) of integer weight \(h\),
\[
[L_m,s_j]=a s_{j+m},\qquad a=(m+1)(h-1)-j.
\]
The coefficients are images of integers. Hence, even over \(B\),
\[
(\operatorname{ad}L_m)^p(s_j)
=\prod_{r=0}^{p-1}(a-rm)s_{j+pm}
=(a^p-a m^{p-1})s_{j+pm}
=\delta_{p\mid m}[L_{pm},s_j].
\]
Thus \(Z_m\) commutes with every generator mode. For \(m\ge-1\), it kills the vacuum, so strong generation gives \(Z_m=0\) on the whole algebra.

For \(m\le-2\), set \(z_m=Z_m\mathbf1\). Every generator's nonnegative modes annihilate \(z_m\). The integer iterate identity extends this to every state's nonnegative modes: for \(u=s_{-r}u'\) and \(j\ge0\), its terms contain either \(u'_{j+i}z_m\) or \(s_i z_m\), both zero by induction. Skew symmetry then gives \((z_m)_j u=0\) for all \(j\ge0\). Thus these are truly vertex-central states. They are not asserted to be nonzero or to vanish as states.

Commuting only with Virasoro modes would not have justified this conclusion. The primary-generator reduction is the extra multiplication-level input.

## Explicit power state and ordinary zero mode

The relevant weight-\(2p\) states are
\[
\xi_2=(L_{-2}^2-L_{-4})\mathbf1,
\qquad \xi_3=L_{-2}^3\mathbf1.
\]
The exact field identity is
\[
Y(\xi_p,z)=\sum_{m\in\mathbb Z}Z_mz^{-p(m+2)}.
\tag{1}
\]
The companion source audit proves (1) directly at two and checks the full-module scope at three; the odd-prime reference is [Jiao–Li–Mu, Proposition 3.12](https://arxiv.org/html/1711.00985v1#S3). No characteristic-two statement is imported from that odd-prime source.

There is also a direct multiplication check of the ordinary zero modes. Split the conformal field into \(U_-\), containing \(L_m\) for \(m\le-2\), and \(U_+\), containing \(m\ge-1\). Normal ordering gives
\[
Y(L_{-2}^2\mathbf1)=U_-^2+2U_-U_++U_+^2,
\]
\[
Y(L_{-2}^3\mathbf1)=U_-^3+3U_-^2U_++3U_-U_+^2+U_+^3.
\]
At two, the square's degree-preserving coefficient is \(H^2\) modulo two, where \(H=L_0\). The correction \(L_{-4}\mathbf1=D^{(2)}\omega\) has zero mode \(3H\), giving \(H^2-H\).

At three, only \(U_+^3\) contributes to the degree-preserving coefficient modulo three. Its index triples sum to zero and are \((0,0,0)\), permutations of \((-1,0,1)\), and permutations of \((-1,-1,2)\). Writing \(T=L_{-1},E=L_1,F=L_2\), the latter two sums are exactly
\[
6THE+6TE+6H^2+2H,
\qquad 3T^2F+9TE+6H.
\]
They reduce to \(-H\), so the result is \(H^3-H\). These exact reordering sums were independently checked.

In particular, the ordinary zero mode is indexed by \(2p-1\), not by zero:
\[
o(\xi_p)=(\xi_p)_{2p-1}=L_0^p-L_0=0.
\tag{2}
\]
On the critical grade its trace is \((n^p-n)d_n=0\) in \(B\). This retains no additional congruence on \(d_n\). At two, the uncorrected square is not a substitute: its zero mode is \(L_0\), rather than zero, modulo two.

## Other actual Frobenius states

For a nonconformal generator \(s\), its mutually commuting modes give
\[
\eta_s=s_{-1}^p\mathbf1,
\qquad Y(\eta_s,z)=\sum_m s_m^p z^{-p(m+1)}.
\]
The primary commutator and mutual commutation show \([L_r,s_m^p]=0\); each \(s_m^p\) also commutes with all nonconformal generator modes. For \(m\ge0\), it kills the vacuum and hence all strong words. Thus \(\eta_s\) is vertex-central, with
\[
o(\eta_s)=o(s)^p=0.
\]
This calculation is valid over any commutative characteristic-p ring. It proves nilpotence of these particular zero modes, not divisibility of a rank. Over a nonreduced ring one must not additionally assume that every nilpotent matrix has zero trace; only the displayed pth power is asserted to vanish.

An independent check also gives a precise pairing statement. The vertex center is stable under every divided \(L_1\): apply the divided commutator formula to \(L_1^{(a)}(s_m\eta)=0\), for \(m\ge0\), and induct on \(a\). The positive-weight center is therefore contained in the radical of the reduced pairing by the full adjoint formula. All its terms are modes
\[
(L_1^{(a)}\eta)_{2h-a-1},\qquad 0\le a\le h,
\]
with nonnegative indices. This argument uses all divided operators; \(L_1\eta=0\) alone would not justify discarding higher divided terms in characteristic p. The vacuum coefficient here comes from the graded reduction of the original pairing, not merely from modular \(L_0\)-self-adjointness.

## Divided lift and exact trace boundary

Actual multiplication yields the integral operator
\[
\frac{o(\xi_2)}2=\binom{L_0}{2}+\sum_{m\ge1}L_{-m}L_m.
\]
The companion trace calculation proves, at \(c=24n\),
\[
\operatorname{Tr}_{V_n}\frac{o(\xi_2)}2
\equiv\binom n2d_n\pmod2.
\]
It does not prove that this trace vanishes. The cubic zero mode divided by three likewise preserves the local model, by its explicit normal-order formula; operator divisibility does not imply membership of the divided state in the lattice.

More decisively, the exact grade-two trace is
\[
\operatorname{Tr}_{V_2}o(\xi_3)=9c+42d_1+48d_2.
\]
For the already constructed charge-48 character \(j(j-991)\), with \(d_1=497,d_2=210000\), it gives
\[
\frac13\operatorname{Tr}_{V_2}o(\xi_3)=3367102\equiv1\pmod3.
\]
The separate [duality calculation](duality-divided-virasoro-trace-2026-10-06.md) identifies the actual VOA construction, and [the independent check](2026-10-06-triangle-duality-trace-check.md) verifies the complete multiplication and arithmetic. This rejects universal trace vanishing for this natural cubic lift within the actual problem class, while its critical dimension satisfies Lin–Pei.

A different combination or multiplication-sensitive operation remains possible. The present outcome is sharper than a formal matrix obstruction: genuine central states exist in an actual dimension-preserving reduction, but their zero modes reproduce grading Frobenius, and their natural divided lifts do not acquire the missing trace vanishing.

## Final assembly read

Lacia read the complete assembled [central-state report](2026-10-06-triangle-central-state-multiplication.md), including its linked coefficient-ring and divided-trace reviews. **PASS for the assembled mathematics.** No new computation or construction enumeration was performed.

The report consistently works over the possibly nonreduced ring \(A/pA\), restricts nilpotent-trace vanishing to the subsequent residue-field passage, and proves commutation with every generator before asserting full vertex centrality. The all-\(r\) Hasse factor is correct: creation gives \(z_r=D^{(p(r-2))}\xi_p\), and the degree-preserving coefficient is \(\binom{-2}{r-2}=(-1)^r(r-1)\). The power-state reviewer independently confirmed these assembly points.

The exact quadratic critical trace, cubic operator integrality, actual charge-48 countertest, lift ambiguity, and limited conclusion all agree with the reviewed inputs. The countertest concerns this particular divided trace and does not reject Lin–Pei or every possible arithmetic operation.

One terminology clarification is recommended before promotion: call the affine illustration the **universal level-zero affine vertex algebra**. Its displayed nonvanishing \(e_{-p}\mathbf1\ne0\) uses the universal vacuum algebra, and should not be read as a claim for arbitrary quotients. This clarification changes none of the conclusions and requires no further mathematical review.
