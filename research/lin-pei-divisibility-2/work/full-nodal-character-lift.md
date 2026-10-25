# Full nodal character lift

Author derivation, 2026-10-25, continuing from commit 4863939. The [entry](../ENTRY.md) was reread in full. The earlier polynomial-character construction fixed the constant correction to zero. Here the normalized universal Verma trace constructs every rational stress correction, including a nonzero constant correction, at every sewing order. Its coefficient maps also give an integral character construction on the actual projected lattice. Through the second sewing order, the precise condition tests a secondary submodule of the kernel used by the earlier two-character construction; no equality of those actual submodules is assumed.

The construction is actual when its stated lattice condition holds. It does not prove that condition for every target VOA, and it does not identify stress-labelled currents with all state-labelled currents. The inputs are the [two-generator stress presentation](simultaneous-virasoro-relation.md), [rational nodal polynomial quotient](stress-trace-two-jet.md#the-full-rational-nodal-freedom), [projected linking duality](stress-projection-glue.md), and [completed character extension](nodal-functional-extension.md). No independent review of those results or family divisibility scan is undertaken.

## The universal trace kernel

Let \(F\) be the characteristic-zero coefficient field, let \(c=24n>1\), and write \(\mathcal W=L(c,0)\) for the vacuum Virasoro summand. Introduce an indeterminate \(x\), and use the universal Verma module with highest weight \(x\). Its level \(j\) has the PBW basis indexed by partitions of \(j\). For an actual rational state \(a\in\mathcal W\), put

\[
T_j(a)(x)=\operatorname{Tr}_{M(c,x)_{x+j}}o(a),
\qquad
\mathcal T(a;x,Q)=\sum_{j\ge0}T_j(a)(x)Q^j.
\tag{1}
\]

Each \(T_j(a)\) is a polynomial in \(x\). Indeed, the Virasoro PBW action has polynomial matrix entries in the highest weight; the mode of a fixed vacuum state is obtained by finite normal-order calculations on a fixed level. Rational coefficients of the state itself are allowed. No inverse Gram matrix or division by a polynomial in \(x\) is used to define (1).

Let

\[
f(Q)=\prod_{r\ge1}(1-Q^r)^{-1},
\qquad
\mathcal R(a;x,Q)=f(Q)^{-1}\mathcal T(a;x,Q).
\tag{2}
\]

The scalar \(f\) is the Verma level character and is independent of \(x\). Thus \(\mathcal R(\mathbf1;x,Q)=1\). Define the polynomial kernel

\[
\boxed{
\mathcal L(a;x,Q)=\mathcal R(a;x,Q)-\mathcal R(a;0,Q)
=\sum_{j\ge0}L_j(a)(x)Q^j.
}
\tag{3}
\]

Every \(L_j(a)\) belongs to \(\mathscr P=xF[x]\), and \(L_j(\mathbf1)=0\).

The trace cyclicity calculation for an actual global stress current gives

\[
\mathcal T(R_g(Q)a;x,Q)=0.
\tag{4}
\]

Here the product is interpreted coefficientwise in \(Q\). The same finite mode calculation used in the [integral Ward identity](selected-trace-correction.md#an-integral-tate-kernel) applies to each Verma module: a fixed trace coefficient sees finite-dimensional levels and finitely many nonzero mode terms. The omitted scalar factor \(Q^x\) is common to every term and cancels. Alternatively, verify each resulting polynomial identity at all positive integer highest weights and use polynomial identity in characteristic zero. This is a universal module calculation, with no divisibility claim about a family of VOAs.

Multiplication by \(f^{-1}\), and then subtraction of the specialization at \(x=0\), preserve (4). Consequently

\[
\boxed{\mathcal L(R_g(Q)a;x,Q)=0.}
\tag{5}
\]

The ordinary zero mode of every divided-translation relation is zero on every module. Thus (5) also respects the complete supplied translation normalization. These statements apply to the actual stress-current coefficients; they do not require assigning an individual current action to the translation quotient.

## A particular normalized vacuum solution

Let

\[
Z_{\mathrm{vac}}(Q)=\operatorname{Tr}_{\mathcal W}Q^{L_0}
=(1-Q)f(Q),
\]
\[
\Psi_{\mathrm{vac}}(a;Q)
=Z_{\mathrm{vac}}(Q)^{-1}
\operatorname{Tr}_{\mathcal W}o(a)Q^{L_0}.
\tag{6}
\]

For the positive central charges under consideration the vacuum module has only the standard level-one Verma relation; this is the accepted [Virasoro decomposition input](unitarity-reduction.md#virasoro-positivity). The formal inverse in (6) exists because its constant term is one. Define

\[
\rho(a;Q)=\nu\bigl(\Psi_{\mathrm{vac}}(a;Q)-\mathcal P_0(a)\bigr)
=\sum_{j\ge0}\rho_j(a)Q^j,
\qquad \nu=n/12.
\tag{7}
\]

Each coefficient is a rational linear functional on the finite-state direct sum, and all of them vanish on the vacuum. In particular,

\[
\rho_0=\rho_1=0,
\qquad
\rho_2=\nu(\mathcal E-\mathcal P_0).
\tag{8}
\]

The functional \(\nu\Psi_{\mathrm{vac}}\) is a normalized global stress trace. Therefore \(-\rho\) is a particular rational correction to the prescribed vacuum functional \(\nu\mathcal P_0\).

## All rational corrections

Let \(\lambda_j:\mathscr P\to F\), \(j\ge0\), be arbitrary \(F\)-linear functionals. Set

\[
\boxed{
\ell_j(a)=\sum_{i=0}^{j}\lambda_i\bigl(L_{j-i}(a)\bigr)-\rho_j(a).
}
\tag{9}
\]

Each expression is finite on a finite input. Equations (5)–(7) show that \(\nu\mathcal P_0-\sum_jQ^j\ell_j\) satisfies every rational stress Ward equation and every divided-translation relation, and that \(\ell_j(\mathbf1)=0\).

Conversely, every rational normalized stress correction on \(\mathcal W\) has a unique expression (9). Subtract the particular correction \(-\rho\). Its leading coefficient is a nodal stress functional vanishing on the vacuum, and therefore factors uniquely through

\[
L_0(a)=P_a-P_a(0)
\]

by the established nodal coinvariant isomorphism with \(F[x]\). Subtract the full homogeneous solution \(\lambda_0\mathcal L\). The remainder begins at order \(Q\), and its next coefficient is again nodal. Continue coefficientwise. The process constructs and uniquely determines every \(\lambda_j\); it uses no convergence beyond formal \(Q\)-adic convergence.

Thus the constant correction is a genuine part of the full rational freedom. Setting \(\lambda_0=0\) imposes an additional restriction. The classification concerns rational functionals on the vacuum summand; it is not a classification of every torsion-valued functional on the original integral carrier.

## The first three coefficient maps

Write \(P=T_0\), \(\mathcal F=T_1\), and \(\mathcal G_2=T_2\). Since

\[
f(Q)^{-1}=1-Q-Q^2+O(Q^3),
\]

the first maps in (3) are

\[
\begin{aligned}
L_0(a)&=P_a-P_a(0),\\
L_1(a)&=(\mathcal F-P)(a)(x)-(\mathcal F-P)(a)(0),\\
L_2(a)&=(\mathcal G_2-\mathcal F-P)(a)(x)
 -(\mathcal G_2-\mathcal F-P)(a)(0).
\end{aligned}
\tag{10}
\]

Use the shorter names \(\overline P=L_0\), \(D=L_1\), and \(G=L_2\). On positive states \(\overline P=P\), and \(D\) is precisely the map of the earlier two-character construction. The Verma exact sequence at highest weight zero gives

\[
\mathcal F(a)(0)=P_a(1),
\qquad
\mathcal G_2(a)(0)=\mathcal E(a)+\mathcal F(a)(1).
\tag{11}
\]

Consequently, on positive states,

\[
G(a)=\mathcal G_2(a)-\mathcal F(a)-P_a
-\mathcal E(a)-\mathcal F(a)(1)+P_a(1).
\tag{12}
\]

In the notation \(\mathsf A,\mathsf B,\mathsf P_1,\mathsf P_2\) of the simultaneous stress presentation, the coefficients of (5) give the exact identities

\[
\begin{aligned}
\overline P\mathsf A=\overline P\mathsf B&=0,\\
D\mathsf A&=-\overline P\mathsf P_1,&D\mathsf B&=0,\\
G\mathsf A&=-D\mathsf P_1-\overline P(\mathsf P_1+2\mathsf P_2),
&G\mathsf B&=-\overline P\mathsf P_2.
\end{aligned}
\tag{13}
\]

The holomorphic multiples of \(H=T+L_0\) vanish by translation normalization. Unlike \(D\), the map \(G\) supplies the term needed when the constant correction is nonzero.

Two exact examples fix the normalization. For \(a=\omega\),

\[
P_a=x,\qquad \mathcal F(a)=x+1,\qquad
\mathcal G_2(a)=2x+4,
\qquad D(a)=G(a)=0.
\tag{14}
\]

For \(a=L_{-2}^2\mathbf1\), put \(\kappa=c/2\). The ordinary mode identity is

\[
o(a)=L_0^2+2L_0+2\sum_{r\ge1}L_{-r}L_r.
\]

On the level-two PBW basis \(L_{-2}|x\rangle,L_{-1}^2|x\rangle\), the two return traces are \(4x+2\) and \(4x+\kappa\). Hence

\[
\begin{aligned}
P_a&=x^2+2x,\\
\mathcal F(a)&=x^2+8x+3,\\
\mathcal G_2(a)&=2x^2+28x+20+2\kappa,\\
D(a)&=6x,\qquad G(a)=18x.
\end{aligned}
\tag{15}
\]

These are polynomial identities at every highest weight, including singular specializations; they do not use a nonsingular level-two Gram matrix.

## The actual three-character criterion

Return to the standing DVR \(S\) above three, with \(3\nmid n\) and the conformal-line branch. Keep the actual positive projected lattice

\[
\mathcal K=(\pi(A+C))_{>0}\subseteq\mathcal W_{>0},
\qquad M=P(\mathcal K)\subseteq\mathscr P,
\qquad \alpha=\nu\mathcal E\pmod S.
\tag{16}
\]

The [bottom-trace theorem](nodal-bottom-trace.md#the-integral-trace) proves that \(\alpha(\mathcal K)\) has exact additive order three. The projection \(\pi\) need not preserve the actual lattices.

Allow arbitrary \(S\)-linear characters \(\chi_0,\chi_1,\chi_2:\mathscr P\to F/S\). Define

\[
\boxed{
\begin{aligned}
\ell_0&=\chi_0P,\\
\ell_1&=\chi_0D+\chi_1P,\\
\ell_2&=\chi_0G+\chi_1D+\chi_2P-\alpha.
\end{aligned}}
\tag{17}
\]

Give each functional vacuum value zero. The identities (13) and the known equations for \(\mathcal E\) prove the complete rational-input stress system through \(Q^2\), now including the \(\ell_0\)-terms. When all three functionals annihilate \(\mathcal K\), projected linking duality supplies actual completed \(H_I\)-corrections and their pullback to every original input in \(U\).

Define

\[
\mathcal K_0=\{v\in\mathcal K:Pv=0\},
\qquad
\mathcal K_1=\{v\in\mathcal K_0:Dv\in M\},
\]
\[
\boxed{
\mathcal K_2=\left\{v\in\mathcal K_0:
\text{there is }w\in\mathcal K\text{ with }
Pw=-Dv,\quad Gv+Dw\in M\right\}.
}
\tag{18}
\]

**Three-character theorem.** A triple (17) descends to the actual projected linking carrier if and only if

\[
\boxed{\nu\mathcal E(\mathcal K_2)\subseteq S.}
\tag{19}
\]

For proof, use the single \(S\)-linear map

\[
\begin{aligned}
\mathfrak T:\mathcal K^3&\longrightarrow\mathscr P^3,\\
(k_0,k_1,k_2)&\longmapsto
\bigl(Pk_0+Dk_1+Gk_2,\ Pk_1+Dk_2,\ Pk_2\bigr).
\end{aligned}
\tag{20}
\]

The three descent equations are equivalent to

\[
(\chi_0,\chi_1,\chi_2)\mathfrak T(k_0,k_1,k_2)=\alpha(k_2).
\tag{21}
\]

The possible third components of \(\ker\mathfrak T\) are exactly \(\mathcal K_2\), by (18). Thus (19) is necessary and makes the right side a well-defined character on \(\operatorname{im}\mathfrak T\). Divisibility of \(F/S\), hence its injectivity over the DVR, extends that character to \(\mathscr P^3\). Its three components prove sufficiency. This argument permits completed moments and never assumes a common \(F\)-valued sequence of lifts.

The hierarchy is

\[
\mathcal K_2\subseteq\mathcal K_1\subseteq\mathcal K_0.
\tag{22}
\]

The previous tests on \(\mathcal K_0\) and \(\mathcal K_1\) correspond respectively to imposing \(\chi_0=\chi_1=0\) and \(\chi_0=0\). No equality of these submodules is asserted for the actual target. In particular, a failure of the previous two-character test is not a failure of (19).

There is a canonical way to express the added freedom. For \(v\in\mathcal K_1\), choose \(w\in\mathcal K\) with \(Pw=-Dv\), and set

\[
\boxed{
\theta(v)=[Gv+Dw]\in\mathscr P/(M+D\mathcal K_0).
}
\tag{23}
\]

Changing \(w\) changes its value by \(D\mathcal K_0\), so \(\theta\) is well defined and \(S\)-linear. Its kernel is exactly \(\mathcal K_2\). Equation (19) is therefore equivalent to the statement that the actual source \(\alpha|_{\mathcal K_1}\) factors through this specified secondary map. This adds a concrete comparison target beyond ordinary nodal saturation; it does not assert that the factorization exists.

The secondary expression also has a simple unnormalized trace interpretation. When \(Pv=0\) and \(Pw=-Dv\), equations (10)–(12) give

\[
Gv+Dw=T_2(v)+T_1(w)-\mathcal E(v).
\tag{23a}
\]

Thus \(v\in\mathcal K_2\) precisely when it can be completed by actual \(w,k_0\in\mathcal K\) so that the universal Verma trace of \(v+Qw+Q^2k_0\) has zero constant and first coefficients, and constant-in-\(x\) second coefficient \(\mathcal E(v)\). This keeps the actual lattice membership of all three states. It does not replace them by independently projected products.

The companion [full Mahler theorem](full-nodal-mahler-measure.md) computes \(G\sigma\) on every actual divided-coordinate state as a seven-term integral shift operator. It has norm at most one on continuous functions on \(\mathbb Z_3\). Together with the earlier corresponding statement for \(D\sigma\), this proves that every descending triple (17) is represented by three mass-zero bounded integral measures, after the fixed shift \(\chi_2\mapsto\chi_2-\nu\mathcal P_2\). Boundedness therefore imposes no extra hypothesis on the three-character theorem. The actual secondary source condition (19) is still necessary.

## Compatible extension through all sewing orders

The same construction works for every finite order, and its consistency criterion supplies compatible extensions rather than only unrelated truncated choices. Reduce each \(\rho_j\) modulo \(S\). For finite \(N\), define

\[
\begin{aligned}
\mathfrak T_N:\mathcal K^{N+1}&\longrightarrow\mathscr P^{N+1},\\
(\mathfrak T_N k)_i&=\sum_{j=i}^{N}L_{j-i}(k_j),
\qquad 0\le i\le N,\\
a_N(k)&=\sum_{j=0}^{N}\rho_j(k_j)\pmod S.
\end{aligned}
\tag{24}
\]

Then characters \(\chi_0,\ldots,\chi_N\) make every coefficient

\[
\ell_j=\sum_{i=0}^{j}\chi_iL_{j-i}-\rho_j
\tag{25}
\]

descend on \(\mathcal K\) if and only if

\[
\boxed{a_N|_{\ker\mathfrak T_N}=0.}
\tag{26}
\]

This is the same injective-extension argument as (20)–(21). The maps are compatible under appending zero inputs and zero target components. Hence they define

\[
\mathfrak T_\infty:\bigoplus_{j\ge0}\mathcal K
\longrightarrow\bigoplus_{i\ge0}\mathscr P,
\qquad
a_\infty:\bigoplus_{j\ge0}\mathcal K\longrightarrow F/S.
\tag{27}
\]

Every finite-support input uses one finite \(N\). Therefore (26) for every \(N\) is exactly \(a_\infty|_{\ker\mathfrak T_\infty}=0\). Extending the induced functional from \(\operatorname{im}\mathfrak T_\infty\) to the full direct sum supplies one sequence of characters \((\chi_i)_{i\ge0}\). It gives a compatible full formal stress correction by (25) and linking duality.

This conclusion is special to the common polynomial target and its injective coefficient module. It does not assume that arbitrary truncated Ward lifts in unrelated affine spaces are compatible. Nor does it show that (26) holds. A failed test at a finite order has finitely many actual projected-lattice inputs and a nonzero source, whereas satisfying every such test constructs the full formal correction in this ansatz.

## Remaining comparison

The constant term is no longer artificially fixed: (9) is the complete rational stress family on the vacuum Virasoro summand, and (19) is its three-character integral descent criterion at the first inhomogeneous sewing order. The previous continuous or finite-support moment exclusions do not exclude this larger space.

To obtain an unconditional correction, actual multiplication must still prove (19), or its higher-order analogues (26). A proof for this ansatz would suffice for the original stress subsystem on all actual inputs. A failure would still leave torsion functionals outside the polynomial construction, corrections with nonvacuum representatives, and the full state-current problem. No cancellation of the selected Lin–Pei phase is inferred from the existence of the universal rational formula.
