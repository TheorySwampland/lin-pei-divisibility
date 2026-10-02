# Divisibility from a lattice subalgebra

Status: the relative quadratic-current argument gives a divisor determined by the pairing content of a preserved lattice subalgebra. Odd content gives eight-divisibility; content two gives four-divisibility. A separate three-primary argument applies when the group order is prime to three. The complete content formulation passed author readback, two independent whole-note and primary-source reviews, and the root whole-note and source gate. This note is frozen. The full [entry](../ENTRY.md) was read before this investigation.

## Theorem

Let \(V\) be strongly rational and holomorphic, with central charge \(24n\), \(n\ge1\). Suppose \(V\) contains a positive-definite even lattice vertex algebra \(V_M\) of positive rank, compatibly graded, with
\[
\omega_V=\omega_M+\omega_C,\qquad
\omega_C\in C:=\operatorname{Com}_V(V_M).
\tag{1}
\]
Thus the lattice and coset Virasoro actions commute. No rationality, holomorphicity, or nonzero current of \(C\) is assumed.

Let the positive pairing content be
\[
t=\gcd\{B(u,v):u,v\in M\}.
\tag{2}
\]
Equivalently, \(t\) is the positive greatest common divisor of the entries of any Gram matrix of \(M\).

Let \(G\le\operatorname{Aut}(V)\) have odd order and preserve both \(V_M\) and its lattice Heisenberg algebra. Its restriction to \(V_M\) therefore acts on currents by lattice isometries \(\nu_g\in O(M)\), with arbitrary compatible momentum phases; this restriction need not be faithful.

Use the actual orbifold hypotheses and coherent natural labels of the [finite-group elliptic theorem](finite-group-elliptic-congruence.md#result): \(U=V^G\) is strongly rational, the full anomaly is trivial with a chosen coherent trivialization, and an actual strongly rational holomorphic conformal extension \(W\) has
\[
W\big|_U\cong\bigoplus_{[g]\subseteq G}M_{[g,1]}.
\tag{3}
\]
Then
\[
\boxed{8\mid t\dim W_n,
\qquad\frac8{\gcd(8,t)}\mid\dim W_n.}
\tag{4}
\]

In particular, odd \(t\) gives \(8\mid\dim W_n\), and \(t\equiv2\pmod4\) gives \(4\mid\dim W_n\). An odd lattice determinant implies odd content, but no determinant restriction is needed. If \(3\nmid|G|\), the three-primary corollary below strengthens the divisor to \(24/\gcd(24,t)\). Taking \(G=1\) applies these conclusions directly to \(V\). A nontrivial coset is allowed throughout.

## Restriction and multiplicity

A positive lattice VOA is regular by [Dong–Li–Mason, *Regularity of rational vertex operator algebras*](https://arxiv.org/abs/q-alg/9508018). More strongly, [Carnahan–Miyamoto, version 3, Corollary 5.26](https://arxiv.org/html/1603.05645v3#S5.SS5) says that every weak module twisted by a finite-order automorphism of such a VOA is a direct sum of ordinary irreducible twisted modules. This applies after restricting an ordinary twisted \(V\)-module to \(V_M\); ordinary grading for the smaller conformal vector is not an extra hypothesis.

In the untwisted case the resulting decomposition is
\[
V\cong\bigoplus_{\delta\in M^*/M}
V_{M+\delta}\otimes C_\delta,
\qquad C_\delta=\operatorname{Hom}_{V_M}(V_{M+\delta},V).
\tag{5}
\]
These are multiplicity spaces with commuting coset action, and may be zero. They are not assumed simple or rational coset modules. The operator \(L_0^V-L_0^M\) acts on the multiplicity factor. It is diagonalizable because the two commuting zero modes are diagonalizable; at a fixed total weight only finitely many joint eigenspaces can contribute, since that total grade is finite-dimensional.

Equivalently, as a module for the Heisenberg algebra,
\[
V\cong\bigoplus_{\lambda\in M^*}\mathcal F_\lambda\otimes\Omega_\lambda,
\tag{6}
\]
with total grading retained. The same restriction theorem gives, for every \(g\), a direct sum of irreducible \(g|_{V_M}\)-twisted lattice modules tensored with multiplicity spaces. A quadratic Heisenberg zero mode acts only on the lattice factor. Thus multiplicities repeat its eigenvalues and do not alter their arithmetic.

## Quadratic state

Write \(R=\mathbb Z_{(2)}\), and let \(\overline R\) be its integral closure in \(\mathbb C\). Fix arbitrary \(u,v\in M\), put \(b=B(u,v)\), \(u_x=\nu_xu\), \(v_x=\nu_xv\), and define
\[
a=\frac1{|G|}\sum_{x\in G}u_x(-1)v_x(-1)\mathbf1,
\qquad A=o(a),
\tag{7}
\]
\[
Sz=\frac1{|G|}\sum_{x\in G}
\bigl(u_xB(v_x,z)+v_xB(u_x,z)\bigr).
\tag{8}
\]
Then \(a\in U_2\), \(S\) is real self-adjoint, \(S\nu_g=\nu_gS\), \(S(M\otimes R)\subseteq M\otimes R\), and \(\operatorname{Tr}S=2b\). There is no division by \(b\), which may be even, divisible by three, or zero.

Equation (1) gives \(L_1^Va=0\), \(L_2^Va=b\mathbf1\), and \(L_j^Va=0\) for \(j>2\). Consequently \(a-b\omega_V/(12n)\) is primary of weight two in the actual extension \(W\). Its scalar weakly holomorphic one-point form has zero Fourier constant. The [critical primary-trace calculation](lattice-order-nine-quadratic.md#quadratic-state-and-critical-trace) gives
\[
\operatorname{Tr}_{W_n}A=\frac{b\dim W_n}{12}.
\tag{9}
\]

## Twisted spectrum

Fix \(g\in G\), let \(r=|g|\), \(\nu=\nu_g\), and \(m=|\nu|\). A torus conjugation on \(V_M\) removes the moving shift of this one automorphism, giving
\[
g|_{V_M}\sim\widehat\nu\exp(2\pi i h_0),
\qquad h\in(M\otimes\mathbb Q)^\nu,
\qquad rh\in M^*.
\tag{10}
\]
Indeed, \(\nu-1\) is invertible on its moving space. The standard lift has odd order \(m\mid r\), and its remaining fixed torus factor commutes with it. Its \(r\)-th power is the identity precisely when \(B(rh,M)\subseteq\mathbb Z\). Torus conjugation fixes \(a\), so it preserves the operator under consideration; no simultaneous conjugation of \(G\) is needed.

Set \(\pi=m^{-1}\sum_{k=0}^{m-1}\nu^k\). [Bakalov–Kac, Theorem 4.2 and Remark 4.4](https://arxiv.org/html/math/0402315v3#S4.SS6) describe the unshifted irreducible twisted lattice module as a twisted oscillator Fock space, a momentum coset \(\pi(\xi+M)\) with \(\xi\in M^*\), and a finite defect factor. After (10), all momenta lie in
\[
\lambda\in\pi M^*-h.
\tag{11}
\]
For the usual shift convention, this is the same minus sign as in [the shifted lattice calculation](lattice-order-nine-shift-quadratic.md#twisted-energy-and-denominator); the arithmetic does not depend on that sign.

For every \(y\in M\) and \(\lambda=\pi\xi-h\) as in (11),
\[
B(y,\lambda)=B(\pi y,\xi)-B(y,h)\in R,
\tag{12}
\]
because \(\pi y\in M\otimes\mathbb Z[1/m]\), \(\xi\in M^*\), and \(rh\in M^*\). This is the decisive denominator statement. It remains true when \(\det M\) is even and \(\lambda\notin M\otimes R\).

Let \(P_j\) project to the \(e^{2\pi ij/m}\)-eigenspace of \(\nu\). The [quadratic twisted spectrum formula](lattice-odd-group-eight.md#each-twisted-spectrum) gives the eigenvalues of \(A\) as
\[
\frac12 B(\lambda,S\lambda)
+\sum_{\ell>0}\ell\,\mu_\ell+\Delta_g(S),
\qquad
\Delta_g(S)=\frac14\sum_{j=1}^{m-1}\frac{j(m-j)}{m^2}\operatorname{Tr}(SP_j).
\tag{13}
\]
Here the frequencies lie in \(m^{-1}\mathbb Z_{>0}\), and each \(\mu_\ell\) is a sum of eigenvalues of \(S\) with nonnegative integral multiplicities. The defect and coset factors carry no quadratic Heisenberg energy.

All terms in (13) belong to \(\overline R\). For the momentum term, (12) gives
\[
\frac12B(\lambda,S\lambda)
=\frac1{|G|}\sum_xB(u_x,\lambda)B(v_x,\lambda)\in R.
\tag{14}
\]
The eigenvalues of \(S\) are integral over \(R\), since \(S\) preserves \(M\otimes R\). For the vacuum term, pairing \(j\) with \(m-j\) gives
\[
\Delta_g(S)=\frac1{2|G|m^2}
\sum_{x\in G}\sum_{j=1}^{m-1}
j(m-j)B(v_x,P_ju_x)\in\overline R.
\tag{15}
\]
The integer \(j(m-j)\) is even, while \(|G|\) and \(m\) are odd. Projector entries have only the odd denominator \(m\), besides cyclotomic integers. The paired sum in (15) does not assume that every \(\nu_x\) commutes with \(P_j\).

The exact vacuum normalization is the mixed-current contraction checked in [the cyclic proof](lattice-odd-order-eight.md#twisted-eigenvalue-integrality). Restriction to an \(A\)-stable subspace of a finite total grade retains integral eigenvalues. Therefore
\[
\operatorname{Tr}_{(M_{[g,1]})_n}A\in\overline R
\tag{16}
\]
for each selected sector, independently of the arithmetic of its multiplicity or centralizer representation.

## Untwisted parity

On \(E=V_n\), put \(t_g=\operatorname{Tr}_E(gA)\). The untwisted instance of the spectrum calculation gives integral eigenvalues of \(A\). Since \(A\) commutes with the finite-order operator \(g\), decompose \(E\) into \(g\)-eigenspaces. Each contributes a root of unity times a trace integral over \(R\), so
\[
t_g\in\overline R.
\tag{17}
\]
No integral form for the group or coset action is required.

The complex invariant form on the ambient VOA is nondegenerate on \(E\), and yields \(A^*=A\), \(g^*=g^{-1}\). Hence \(t_g=t_{g^{-1}}\).

For \(t_1\), consider an individual unnormalized summand in (7). Its zero mode is
\[
u_x(0)v_x(0)+\sum_{k>0}
\bigl(u_x(-k)v_x(k)+v_x(-k)u_x(k)\bigr).
\tag{18}
\]
The zero-mode term on momentum \(\lambda\in M^*\) is the integer \(B(u_x,\lambda)B(v_x,\lambda)\). Invariance pairs the finite total-grade momentum spaces \(\lambda\) and \(-\lambda\) nondegenerately, since current zero modes are skew-adjoint. Their dimensions agree, their displayed eigenvalues agree, and the zero-momentum contribution vanishes. Their trace is therefore even.

Each oscillator composite in (18) has integer trace. To see this without any integral coset structure, use (6): on each fixed oscillator degree it has an integral matrix in Fock monomials over a lattice basis, tensored with the identity on a finite-dimensional multiplicity space of the required total weight. Its trace is an integer multiplied by that multiplicity dimension. There are finitely many contributing blocks at total weight \(n\).

The two composites are adjoints on the same finite-dimensional space \(E\), because \(y(k)^*=-y(-k)\) for these weight-one currents. Thus their integer traces agree and sum to an even integer. This uses grade-preserving composites; it does not move a trace between different grades. Summing and dividing by the odd integer \(|G|\) proves
\[
t_1\in2R.
\tag{19}
\]
Pairing the nonidentity elements \(g,g^{-1}\) of the odd group now yields
\[
\operatorname{Tr}_{U_n}A
=\frac1{|G|}\sum_{g\in G}t_g\in2\overline R.
\tag{20}
\]

## Sector pairing

The coherent natural labels in (3) give
\[
(M_{[g,1]})^*\cong M_{[g^{-1},1]}.
\tag{21}
\]
In an odd group no nonidentity element is conjugate to its inverse: conjugating repeatedly by a putative conjugator of odd order would force \(g=g^{-1}\). Since \(a\) is quasiprimary of even weight, its zero modes on (21) are transposes and have equal weight-\(n\) traces. Equations (16) and (20) therefore imply
\[
\operatorname{Tr}_{W_n}A\in2\overline R.
\]
Together with (9), this gives
\[
\frac{b\dim W_n}{24}\in\overline R\cap\mathbb Q=\mathbb Z_{(2)},
\]
so \(8\mid b\dim W_n\) for every pair \(u,v\in M\). Taking an integer Bezout combination of the finitely many Gram-matrix entries gives \(8\mid t\dim W_n\), proving (4).

## Three-primary corollary

Suppose in addition that \(3\nmid|G|\). Then
\[
\boxed{24\mid t\dim W_n,
\qquad\frac{24}{\gcd(24,t)}\mid\dim W_n.}
\tag{22}
\]

For the three-part, repeat (7)–(16) over \(R_3=\mathbb Z_{(3)}\), still using an arbitrary pair of pairing \(b\). The averaged matrix preserves \(M\otimes R_3\), and (12) gives \(R_3\)-integral charges because every \(r\) and \(m\) divides the order of \(G\). The original vacuum expression in (13) is integral over \(R_3\): its denominator \(4m^2\), the projector denominator \(m\), and the averaging denominator \(|G|\) are all units there. Every selected sector trace is therefore integral over \(R_3\), without needing the parity or inverse-class argument. The critical identity (9) gives \(b\dim W_n/12\in\overline{R_3}\cap\mathbb Q=R_3\), so \(3\mid b\dim W_n\). Taking the same Bezout combination gives \(3\mid t\dim W_n\). Combine this with (4).

## Scope

The theorem supplies the full two-primary part of Lin–Pei whenever \(4\nmid t\): then its divisor is at least four. If also \(3\mid n\), this already proves Lin–Pei. When \(3\nmid|G|\) and \(\gcd(t,12)\) divides two, (22) supplies at least twelve and proves Lin–Pei for every \(n\). Pairing content prime to six gives the stronger divisor twenty-four in (22). The displayed formulas retain the exact available divisor for other contents; they make no additional assertion for the missing prime components.

The group must preserve the chosen lattice Heisenberg algebra. Preservation of a rooted lattice VOA alone does not imply that condition for the chosen Cartan. The proof also requires the actual extension and coherent sector selection in (3); it does not construct the orbifold from a formal sum.

The pairing content can be checked on a Gram matrix. For the input alone, an odd pairing also produces a rank-two odd-determinant sublattice \(\mathbb Zu+\mathbb Zv\), since its determinant is an even product minus the odd square \(B(u,v)^2\). The group-stable lattice used for averaging may have any determinant. Even pairing content is allowed, with the loss recorded in (4) and (22). The result does not address an input with \(V_1=0\).
