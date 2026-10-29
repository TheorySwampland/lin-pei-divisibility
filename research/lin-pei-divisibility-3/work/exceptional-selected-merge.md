# The exceptional selected merge tensor

Research date: 2026-10-28. This note accepts [the higher interaction construction](higher-merge-interaction.md) and studies only its exceptional lower-grade-four, upper-grade-six source. The unit [ENTRY.md](../ENTRY.md) was reread in full for the fifteenth batch. Original coevaluation labels, full Hasse relations, literal duals, and the physical factor two are retained. These are author derivations awaiting independent review.

## The retained tensor as an original-source operation

Write
\[
P=P^{(2)},\qquad Z=Z_2^{\mathrm{vac}},\qquad
x(v)=[Q(v,1;\varphi_0)]\in P\quad(v\in S_4),
\]
and let \(q:S_2^\vee\to Z\) be the original positive-mode quotient. Define the actual normal-product map and fixed state
\[
\mu:S_4\otimes S_2\to S_6,\quad\mu(v,c)=v_{-1}c,
\qquad b_a=a_{-1}T^{[2]}a\in S_6,\quad a\in S_2.
\tag{1}
\]
For the original \(\varphi\in S_6^\vee\), the exact exceptional coefficient is
\[
\boxed{
M_a(\varphi;v_1\wedge v_2)
=\varphi(b_a)\left(
x(v_1)\otimes q(\varphi\mu(v_2,-))
-x(v_2)\otimes q(\varphi\mu(v_1,-))
\right).}
\tag{2}
\]
This is the accepted \(M_*\), with \(\kappa=\varphi(b_a)\) unchanged. The same original functional occurs in both factors of the scalar/current coefficient, so the operation is quadratic in \(\varphi\). A canonical contraction must retain its complete original dual and primal labels; no basis-diagonal sum is substituted for that source.

The following calculation keeps that polarization and tests actual relations in the original module extension, rather than an arbitrary functional on a weight-four indecomposable quotient.

## The complete polarized carrier

Let \(V=S_6\), \(U=S_4\), and \(M=P\otimes Z\). The literal finite-free duality is
\[
\operatorname{Sym}^2(V)^\vee\cong\Gamma^2(V^\vee).
\]
In particular, pairing \(\gamma_2(\varphi)\) with \(b\odot c\) gives \(\varphi(b)\varphi(c)\), with no factor \(1/2\). Formula (2) therefore defines an integral linear map
\[
\boxed{\mathscr M_a:
\Gamma^2(S_6^\vee)\otimes\Lambda^2S_4\longrightarrow P\otimes Z.}
\tag{3}
\]
Its value on \(\gamma_2(\varphi)\otimes(v_1\wedge v_2)\) is (2). Its full mixed polarization is
\[
\begin{aligned}
\mathscr M_a(\varphi\psi\otimes(v_1\wedge v_2))
={}&x(v_1)\otimes q\left(
\varphi(b_a)\psi\mu(v_2,-)
+\psi(b_a)\varphi\mu(v_2,-)\right)\\
&-x(v_2)\otimes q\left(
\varphi(b_a)\psi\mu(v_1,-)
+\psi(b_a)\varphi\mu(v_1,-)\right).
\end{aligned}
\tag{4}
\]
The relation \(\varphi\varphi=2\gamma_2(\varphi)\) is retained on the original source. It is not replaced by a prime-field Frobenius rule or a diagonal-only contraction.

Let \(B_2:S\to S\otimes Z\) be the actual passive module map of the preceding note, determined by its original universal vacuum vector \(t_2\in S_2\otimes Z\). Then
\[
q(\varphi\mu(v,-))=(\varphi\otimes1)B_2(v),
\qquad B_2(v)=v_{-1}t_2.
\tag{5}
\]
This identifies the dual coefficient by the original coevaluation, not by a replacement of the original invariant form.

Choose original dual bases \(c_\ell,c^\ell\) of \(S_2\). The complete primal coefficient of (3) is the linear map
\[
\boxed{
\begin{aligned}
\mathcal U_a(v_1\wedge v_2)
=\sum_\ell\{&
(b_a\odot(v_2)_{-1}c_\ell)\otimes x(v_1)\otimes[c^\ell]\\
&-(b_a\odot(v_1)_{-1}c_\ell)\otimes x(v_2)\otimes[c^\ell]\}
\in\operatorname{Sym}^2S_6\otimes P\otimes Z.
\end{aligned}}
\tag{6}
\]
Both grade-six primal legs are retained. Formula (6) is basis independent by the original degree-two coevaluation and (5).

For original dual bases \(e_i,e^i\) of \(S_4\), its canonical exterior coevaluation tensor is
\[
\boxed{
\mathbf U_a=
\sum_{i<j}(e^i\wedge e^j)\otimes\mathcal U_a(e_i\wedge e_j)
\in(\Lambda^2S_4)^\vee\otimes\operatorname{Sym}^2S_6\otimes P\otimes Z.}
\tag{7}
\]
This is the universal polarized obstruction with its primal legs present. Contracting (7) against an actually supplied element of
\(\Gamma^2(S_6^\vee)\otimes\Lambda^2S_4\) gives exactly (3), including every mixed coefficient (4).

The algebraic coevaluation of \(\operatorname{Sym}^2S_6\) and \(\Gamma^2(S_6^\vee)\) is not identified here with the selected intermediate-grade-six coefficient. The original critical coevaluation can carry additional original modes and return coefficients into that slot. No such closing tensor has been derived in this branch. In particular, the unweighted sum of diagonal dual-basis evaluations is not substituted for it.

## An actual extension-current identity for the determinant

Retain the universal active extension cocycle \(\xi\) of degree \(-2\), with coefficient \(P=P^{(2)}\). Creation normalization gives \(\xi(v)_{-r-1}\mathbf1=0\), and
\(\xi(v)_1\mathbf1=\mathbf1\otimes x(v)\) for \(v\in S_4\). The full module commutator gives the exact state identity
\[
\boxed{
\xi(v_1)_1v_2
=v_2\otimes x(v_1)
+\xi((v_1)_0v_2)_0\mathbf1.}
\tag{8}
\]
Its source is the actual monomial two-current cell with kernel \(z_1/z_2\), currents \(v_1,v_2\), original grade-four test dual, and vacuum endpoint. The collision includes both \((v_1)_0v_2\) and \((v_1)_1v_2\). The latter creator and the dual creator endpoint are removed only by the proved creation normalization of this specific cocycle; the other endpoint supplies \(v_2\otimes x(v_1)\).

Subtract the reversed identity. Full state skew symmetry expresses
\((v_1)_0v_2+(v_2)_0v_1\) as a sum of original divided translates. Their cocycle mode zero vanishes by the full Hasse identity. The remaining double is killed by the actual Euler homotopy \(2P=0\), without dividing two. Consequently
\[
\boxed{
\xi(v_1)_1v_2-\xi(v_2)_1v_1
=v_2\otimes x(v_1)-v_1\otimes x(v_2).}
\tag{9}
\]
Apply the original module map \(B_2\) to the state factor. After the canonical reordering of coefficient factors, the determinant in (5) is therefore
\[
\boxed{
x(v_1)\otimes B_2(v_2)-x(v_2)\otimes B_2(v_1)
=(B_2\otimes1)\left(
\xi(v_1)_1v_2-\xi(v_2)_1v_1\right).}
\tag{10}
\]
This gives another exact original-module realization of (6). It retains a genuine coefficient-valued extension-current contact. It is not an ordinary trace of a commutator and does not prove its vanishing.

## The ordinary period has zero detector value

The actual left interaction detector is induced by the full tensor-module extension with off-diagonal field
\[
\Xi(a\otimes b,z)=\xi(a,z)\otimes B_2Y(b,z).
\tag{11}
\]
Consider an original ordinary single-factor period
\[
\Theta_{r,\omega}
=\sum_i Q(\omega_{-1}e_i,1;e^i),
\qquad e_i\in S_r,\quad e^i\in S_r^\vee.
\]
On its left insertion \(\iota_L\), the passive endpoint is the original vacuum and its literal vacuum dual. The passive output in (11) is \(B_2(\mathbf1)=t_2\) of degree two, which that vacuum dual annihilates. Independently, the active cocycle output
\[
\xi(\omega_{-1}e_i)_1\mathbf1\in S_{r-2}\otimes P
\]
is annihilated by the original \(e^i\in S_r^\vee\); for \(r<2\), the output is zero. On the right insertion \(\iota_R\), the active current state is \(\mathbf1\), and \(\xi(\mathbf1,z)=0\).

Thus the exact values are
\[
\boxed{
D_L(\iota_L\Theta_{r,\omega})=0,
\qquad D_L(\iota_R\Theta_{r,\omega})=0,}
\tag{12}
\]
term by term, before passing to homology. The right detector has the same two zero values by flip. Every original finite weighted sum of these ordinary periods, including the canonical weighted period, therefore has zero value under either detector and under every subsequent scalar contraction of this coefficient module.

This calculation uses the actual extension grading and the full original dual contraction. It is not a Künneth assertion. The detector instead evaluates the crossed source with active global degree two and passive dual degree two: there the active vacuum coefficient \(x(v)\) and the passive pairing with \(t_2\) have matching grades. The exceptional coefficient-valued detector supplies no nonzero scalar character on the ordinary \(\Theta\) source.

## The exact packet criterion and its norm

For a genuine finite packet
\[
\mathfrak p\in\Gamma^2(S_6^\vee)\otimes\Lambda^2S_4
\]
with its original row labels and coefficients, define the left crossed-current source \(\mathscr R_{a,L}(\mathfrak p)\) by replacing \(x(v)\otimes q(\eta)\) in (3)–(4) with
\(Q(v^L,1;\varphi_0\otimes\eta)\). Every such term is an actual integral vacuum-right cycle. Put
\[
\mathscr R_{a,-}(\mathfrak p)=(1-\tau)\mathscr R_{a,L}(\mathfrak p).
\]
The accepted split interaction channel gives
\[
\boxed{
[\mathscr R_{a,-}(\mathfrak p)]
=J_-\bigl(\mathscr M_a(\mathfrak p)\bigr),\qquad
[\mathscr R_{a,-}(\mathfrak p)]=0
\iff\mathscr M_a(\mathfrak p)=0.}
\tag{13}
\]
This remains true for sums of packets with their actual current labels \(a\) retained. It does not choose or replace the missing selected closing tensor.

If an actual zero certificate supplies a two-chain \(W\) with
\(d_2W=\mathscr R_{a,L}(\mathfrak p)\), then
\[
\boxed{d_2((1-\tau)W)=\mathscr R_{a,-}(\mathfrak p),
\qquad N(1-\tau)W=0.}
\tag{14}
\]
Thus a genuine closing relation has strict norm compatibility and can be inserted into the accepted complete merge primitive. The original physical half-cap, its factor two, and the full selected coefficient \(\varphi(b_a)\) are unchanged.

The durable result is the universal polarized tensor (6)–(7), the exact module-current identity (8)–(10), the termwise zero value on ordinary \(\Theta\) in (12), and the packet criterion (13). No actual selected grade-six closing packet has been derived, and no vanishing of its contraction or of the exceptional tensor for a target seed has been proved. Those missing contractions remain distinct from both the canonical algebraic coevaluation and the ordinary scalar character. This completes the bounded fifteenth-batch work; no further source filling is asserted.
