# Unitarity and module-field energy bound for the inner orbifold

Author: Lacia, geometry. Date: 2026-10-07. Scope: the positive analytic statement below, with the remaining charged-field issue stated separately. The complete [entry](../ENTRY.md) was read. Author readback and the research lead's sole independent complete proof and primary-source review: **PASS**.

## Statement

Let \(L=D_{24n}^{+}\), \(n\geq1\), let \(B=V_L\) have its standard positive Hermitian form and PCT involution \(\theta\), and let \(H\) be a finite \(2\)-subgroup of the compact inner automorphism group of \(B\). Put \(W=B^H\). If the given action is conjugate into this compact group, first transport the unitary structure by that common conjugation.

**Proposition.** Every irreducible ordinary \(W\)-module \(M\) admits a positive invariant Hermitian form. For every \(v\in W\), there are constants \(C,r,t\geq0\), depending on \(v\) and \(M\), such that

\[
\|Y_M(v)_k\xi\|
\leq C(1+|k|)^r\|(1+L_0^M)^t\xi\|,
\qquad k\in\mathbb Z,\quad \xi\in M.
\tag{1}
\]

Here \(M\) denotes its algebraic finite-energy space. Thus \(W\) is strongly unitary and strongly energy-bounded in the ordinary module-field sense. No anomaly trivialization or full magnetic extension is assumed. Complete unitarity and the charged-intertwiner part of Condition II are not conclusions of this proposition.

## Shifted module

Every element of the compact connected inner group is conjugate, by a compact inner automorphism, to

\[
g_s=\exp(-2\pi i s_0),\qquad s\in L\otimes_{\mathbb Z}\mathbb R.
\]

If \(g_s\) has order \(d\), then \(d(s,\alpha)\in\mathbb Z\) for every \(\alpha\in L\); unimodularity gives \(ds\in L\). Use the convention

\[
\Delta(s,z)=z^{s_0}
\exp\!\left(\sum_{j\geq1}\frac{(-1)^{j+1}}{j}s_jz^{-j}\right),
\qquad
Y_s(v,z)=Y_B(\Delta(s,z)v,z).
\tag{2}
\]

This is the irreducible \(g_s\)-twisted module obtained by Li's construction. The sign convention is exactly the one in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1): their automorphism \(\exp(2\pi i\alpha_0)\) uses \(\Delta(-\alpha,z)\). There is only one irreducible \(g_s\)-twisted \(B\)-module, by [Dong–Li–Mason, Theorem 10.3](https://arxiv.org/html/q-alg/9703016#S10).

Identify its vector space with

\[
M_s=\bigoplus_{\alpha\in L}\mathcal F_{\alpha+s},
\qquad
L_0^s=N_{\mathrm{osc}}+\frac{|\alpha+s|^2}{2}.
\tag{3}
\]

Indeed, (2) gives \(L_0^s=L_0+s_0+|s|^2/2\). The charge-label map \(\mathcal F_\alpha\to\mathcal F_{\alpha+s}\), with identical oscillator monomials, identifies the underlying vector space in (2) with (3). It is an isometry for the Fock forms used below. The spectrum in (3) is nonnegative, bounded below, and has finite-dimensional eigenspaces. If \(g_s\ne1\), then \(s\notin L\), so its lowest weight is strictly positive.

## Adjoint verification

The following verifies unitarity independently of positivity of (3). Choose the usual bimultiplicative cocycle \(\epsilon:L\times L\to\{\pm1\}\) with

\[
\epsilon(\beta,\beta)=(-1)^{|\beta|^2/2},
\qquad
\frac{\epsilon(\beta,\gamma)}{\epsilon(\gamma,\beta)}
=(-1)^{(\beta,\gamma)}.
\tag{4}
\]

The standard PCT involution is \(\theta(a_{-1}\mathbf1)=-a_{-1}\mathbf1\) for real Heisenberg vectors \(a\), and \(\theta(e^\beta)=e^{-\beta}\). Make distinct charge vacua \(e^{\alpha+s}\) orthonormal, use the positive oscillator Fock form, and set

\[
a_m^\dagger=a_{-m}\quad(m\ne0),
\qquad a_0e^{\alpha+s}=(a,\alpha+s)e^{\alpha+s}.
\tag{5}
\]

The real zero-mode eigenvalues make (5) valid also for \(m=0\). Define

\[
U_\beta e^{\alpha+s}=\epsilon(\beta,\alpha)e^{\alpha+\beta+s}.
\]

Directly from (4) and orthonormality,

\[
U_\beta^\dagger=(-1)^{|\beta|^2/2}U_{-\beta},
\qquad
z^{\beta_0}U_{-\beta}
=z^{-|\beta|^2}U_{-\beta}z^{\beta_0}.
\tag{6}
\]

The shifted exponential field is

\[
Y_s(e^\beta,z)=
\exp\!\left(\sum_{m>0}\frac{\beta_{-m}}m z^m\right)
\exp\!\left(-\sum_{m>0}\frac{\beta_m}m z^{-m}\right)
U_\beta z^{\beta_0}.
\tag{7}
\]

Taking coefficientwise adjoints, treating \(z\) as a real formal variable, reverses the two exponentials. Equation (6) then gives

\[
Y_s(e^\beta,z)^\dagger
=(-1)^{|\beta|^2/2}z^{-|\beta|^2}
Y_s(e^{-\beta},z^{-1}).
\tag{8}
\]

The Heisenberg field similarly satisfies \(Y_s(a_{-1}\mathbf1,z)^\dagger=z^{-2}Y_s(a_{-1}\mathbf1,z^{-1})\). Both formulas agree with the invariant adjoint identity

\[
Y_s(v,z)^\dagger
=Y_s\!\left(e^{zL_1}(-z^{-2})^{L_0}\theta v,z^{-1}\right),
\tag{9}
\]

because the Heisenberg generators and the \(e^\beta\) are quasi-primary of weights \(1\) and \(|\beta|^2/2\). They generate \(B\). The generator criterion for an ordinary twisted module, [Dong–Lin, Proposition 2.12](https://arxiv.org/pdf/1308.2361v1#page=8), extends (9) to every \(v\in B\). Hence \(M_s\) is a positive unitary twisted module. The calculation works for every real \(s\); finite order is used for the ordinary finite-order twisted-module framework. No assertion that Dong–Lin's theorem for ordinary lattice cosets already covers these arbitrary shifted cosets is needed.

## Finite expansion and operator bound

Every fixed \(v\in B\) has a finite expansion

\[
\Delta(s,z)v=\sum_{j=1}^{J}z^{a_j}v_j,
\qquad a_j\in\mathbb Q,\quad v_j\in B.
\tag{10}
\]

Indeed, put \(v\in B_{\leq N}\). Each positive mode \(s_m\) lowers ordinary conformal weight by \(m\). A monomial in positive modes whose total weighted degree exceeds \(N\) therefore kills \(v\), leaving only finitely many terms in the exponential. The semisimple operator \(s_0\) commutes with these positive modes and preserves each finite-dimensional weight space. Decomposing into its finitely many eigenvectors proves (10). Its eigenvalues are rational because \(ds\in L\). For an \(s_0\)-eigenvector of eigenvalue \(q\), the exponents are \(q-r\) with integers \(0\leq r\leq N\).

On the common Fock basis let

\[
H_0=N_{\mathrm{osc}}+\frac{|\alpha|^2}{2},
\qquad H_s=N_{\mathrm{osc}}+\frac{|\alpha+s|^2}{2}.
\]

The scalar inequalities \(|\alpha|^2\leq2|\alpha+s|^2+2|s|^2\) and its reverse yield

\[
1+H_0\leq c_s(1+H_s),\qquad
1+H_s\leq c_s(1+H_0),\qquad c_s=2+|s|^2.
\tag{11}
\]

These are inequalities of simultaneously diagonal operators. Consequently, for every \(t\geq0\) and every finite-energy \(\xi\),

\[
\|(1+H_0)^t\xi\|
\leq c_s^t\|(1+H_s)^t\xi\|.
\tag{12}
\]

Ordinary lattice fields have polynomial energy bounds; for example, this follows from the lattice case of [Gui, Example 6.19(b)](https://arxiv.org/html/2505.03235v3#S6.SS3), with the energy-bound convention in Definition 4.7. Apply this only to the finitely many states \(v_j\) in the vacuum lattice module:

\[
\|(v_j)_k\xi\|
\leq C_j(1+|k|)^{r_j}\|(1+H_0)^{t_j}\xi\|.
\tag{13}
\]

Equation (10) gives, for each possibly fractional mode index \(\nu\),

\[
Y_s(v)_\nu=\sum_{j=1}^{J}(v_j)_{\nu+a_j},
\tag{14}
\]

where an ordinary lattice mode is zero when its index is not integral. Use \(1+|\nu+a_j|\leq(1+|a_j|)(1+|\nu|)\), (12), and the maximum of the finitely many exponents in (13). This proves

\[
\|Y_s(v)_\nu\xi\|
\leq C_{v,s}(1+|\nu|)^r\|(1+L_0^s)^t\xi\|.
\tag{15}
\]

Thus the finite Li expansion controls every state \(v\), not only current generators.

## Conjugation and exhaustion

For \(g=xg_sx^{-1}\), where \(x\) is compact inner, use \(Y_g(v,z)=Y_s(x^{-1}v,z)\). The automorphism \(x\) is unitary, commutes with \(\theta\), and fixes \(\omega\). Equations (9) and (15) therefore give a unitary structure and energy bounds on the unique twisted module \(B(g)\), with its actual conformal operator. This argument conjugates each element separately; it does not require simultaneous diagonalization of \(H\).

Because a finite \(2\)-group is solvable, [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v3#S5.SS5) makes \(W\) simple, regular and self-contragredient. It is of CFT type and therefore rational and \(C_2\)-cofinite. Their Corollary 5.26 also supplies twisted regularity of \(B\). The required orbifold exhaustion is [Dong–Ren–Xu, Theorem 3.3 and Remark 3.4](https://arxiv.org/html/1507.03306#S3): every irreducible \(W\)-module is isomorphic to a \(W\)-submodule of some \(B(g)\). The positive-weight hypothesis used elsewhere in that paper is not needed for this exhaustion theorem; it also holds here, by (3), for every nonidentity twist.

Since \(H\) is unitary, \(\theta(W)=W\). Restrict the positive form of \(B(g)\) to the chosen irreducible \(W\)-submodule. Equation (9) restricts to the invariant adjoint identity for \(W\), so this is a unitary module form. The inclusion intertwines \(L_0\), and restricting (15) gives (1), with integer indices because every \(v\in W\) is fixed by \(g\). Transport the form along the module isomorphism. This proves the proposition.

**Scope corollary.** The same conclusion holds for every finite solvable subgroup of the compact inner group: the only use of the two-group hypothesis was solvability in the regularity step. For an arbitrary finite compact-inner subgroup, the conclusion holds if its fixed algebra is assumed strongly rational. All other steps concern individual finite-order elements and the stated exhaustion theorem.

## Remaining boundary

Equation (1) concerns fields \(Y_M(v,z)\) with \(v\in W\). It supplies no estimate for a charged intertwiner with charge in a nonvacuum \(W\)-module. In particular, it does not bound the actual noncommuting twisted three-point operators from \(B(g)\otimes B(h)\) to \(B(gh)\), nor establish strong commutation of their smeared closures with disjointly supported \(W\)-fields. A full magnetic extension provides algebraic multiplication but does not by itself supply those analytic estimates. Thus the charged-field requirement of [Gui, Definition 4.15, Condition II(3)](https://arxiv.org/html/2505.03235v3#S4.SS2), and the positivity required for complete unitarity, remain open in the present argument.

## Review

Root read the complete saved proof and checked all fifteen numbered displays. The review verified the actual PCT convention, cocycle adjoints and charge shift, the finite Li expansion and mode indices, the simultaneous energy comparison, compact conjugation, and exhaustion of irreducible fixed-point modules. The cited generator criterion, lattice energy bound, regularity corollaries, and exhaustion theorem and remark were checked directly in the primary sources. No correction was required. No estimate for a nonvacuum charged intertwiner is inferred from the ordinary module-field bound.
