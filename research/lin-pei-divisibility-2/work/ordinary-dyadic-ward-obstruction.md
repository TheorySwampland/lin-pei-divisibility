# Ordinary dyadic Ward obstruction

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. In the conformal-line branch with odd \(n\), the actual full ordinary global Ward class \(\beta_{I_4}\) is nonzero. An allowed current labelled by \(2u_2\) gives a finite boundary in the integral state lattice. Every permitted correction therefore pairs trivially with it, including arbitrary completed midpoint corrections, while its prescribed vacuum pairing is a nonzero half-value.

The witness has sewing degree four and uses state weights at most sixteen. It survives the critical sewing truncation for odd \(n\ge5\). This is an obstruction to ordinary global-current invariance itself, not to the stronger divided-eigenlift condition considered previously. It rules out the proposed full invariant lift in this branch; it does not refute Lin–Pei divisibility or settle the smaller critical selected relation.

The subsequent [selected characteristic calculation](selected-relative-characteristic.md) constructs an actual relative divided-coordinate operator that kills the vacuum and retains both critical dyadic rank bits through its first two exterior traces modulo two. This gives a selected target beyond the excluded full Ward lift; neither its vanishing nor a chain-level cancellation of the obstruction here is proved.

## The actual coefficient module

Work over a DVR \(R\) above two, with odd \(n\), \(V_2=K\omega\), and the accepted coordinate-stable lattices

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad \nu=n/12,
\qquad I_4=A\cap4U,
\qquad I_2=A\cap2U.
\tag{1}
\]

Retain the original torsion-vacuum carrier and its vacuum submodule:

\[
C_4=L\cap4U,
\qquad Q_4=U/C_4,
\qquad V_4=A/I_4\subseteq Q_4,
\qquad W_4=Q_4/V_4.
\tag{2}
\]

Its prescribed dual vacuum is \(v_\nu=\nu\mathbf1+A\). The full allowed correction module is

\[
H_4=\frac{\nu I_4+L}{A}\subseteq U/A,
\qquad (H_4)_0=0.
\tag{3}
\]

Let \(\mathfrak g_{I_4}\) be the actual global-current operator Lie algebra with labels in \(I_4\), and use \(\sigma(J)=-\rho(J)^\dagger\). The original invariant problem is

\[
c_4(J)=\sigma(J)v_\nu=\sigma(J)h,
\qquad h\in\widehat H_4[[Q]].
\tag{4}
\]

The completion is the algebraic product of conformal grades. In the argument below, every state paired with it has finite conformal support.

The [quadratic coordinate state](dyadic-square-deformation.md#a-nonzero-ladder-and-the-divided-square) supplies

\[
a=u_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1\in I_2,
\qquad
B(a,a)=18n(4n+1).
\tag{5}
\]

Its norm is twice a unit. These are accepted integral state and pairing statements; the displayed fraction is not used to infer integrality.

## One allowed current and one actual input

Set

\[
p=2a\in I_4,
\qquad w=a/2\in U_4,
\qquad x=\iota_4(w).
\tag{6}
\]

The opposite-branch insertion is the accepted finite positive-coordinate transform \(\iota_h=(-1)^he^{L_1}\) on a homogeneous weight-\(h\) input. In particular,

\[
2x=e^{L_1}a\in A.
\tag{7}
\]

There is also an explicit expression. The integral identities \(L_1a=-L_{-3}\mathbf1\), \(L_1^{(2)}a=-2\omega\), and \(L_1^{(j)}a=0\) for \(j\ge3\) give

\[
x=\frac a2-\frac{L_{-3}\mathbf1}{2}-\omega,
\qquad
2x=a-L_{-3}\mathbf1-2\omega.
\tag{8}
\]

All terms in \(x\) lie in \(U\), by its positive-coordinate stability.

Use the actual periodized current \(J_4(p)\). At the retained point \(z=1+u\), its expression through sewing degree four is

\[
\boxed{
J_4(p)=
\left(\frac{(1+u)^8}{u^9}
+Q^4(1+u)^{-1}\right)p\,du
\pmod{Q^5}.
}
\tag{9}
\]

The accepted [periodized-current construction](ward-linking-comparison.md) applies to every homogeneous state, including nonprimary states. Its opposite-branch divided \(L_1\) transformation is exactly the insertion in (6). Thus no primarity assumption on \(u_2\) is being added.

The current is linear in its label. Since \(J_4(a)\) is an actual integral \(A\)-labelled current, equations (6)–(7) prove coefficientwise, before taking any torsion quotient,

\[
\boxed{
\rho(J_4(p))x
=\rho(J_4(a))(2x)
=\rho(J_4(a))e^{L_1}a
\in A[[Q]].
}
\tag{10}
\]

This is the decisive integrality statement. It does not assert that \(J_4(a)\) itself has its label in \(I_4\); only \(J_4(p)\) must be in the allowed current algebra.

## The full boundary has a nonzero prescribed vacuum value

Let \(z=[J_4(p);x+C_4]\) be the actual current-presentation chain in \(Q_4\), and put \(\eta=dz\). Equation (10) says

\[
\eta\in V_4[[Q]]\subseteq Q_4[[Q]].
\tag{11}
\]

Consequently its projection to \(W_4\) is zero: the projected chain is a genuine relative cycle, with its entire boundary retained in the original vacuum-generated submodule.

The accepted first-smoothing formula gives

\[
\eta=S-Q^4\bigl(B(w,p)\mathbf1+G^+\bigr)
\pmod{Q^5},
\tag{12}
\]

where \(S\) has positive conformal weights at most \(16\), and \(G^+\) has positive conformal weights at most \(7\). These bounds follow from the original weight-four label and the divided \(L_1\) components of its input; no cutoff is imposed on a correction.

For clarity, the vacuum coefficient in (12) can be checked directly from the actual adjoint creation identity:

\[
[Q^4]\rho(J_4(p))^\dagger\mathbf1
=-e^{-T}e^{-L_1}p.
\]

Move \(\iota_4\) across the pairing, using \(\iota_4^\dagger=e^T\), and retain the weight-four part. This gives

\[
[Q^4]\operatorname{pr}_0\eta
=-B(w,p)\mathbf1
=-B(a,a)\mathbf1.
\tag{13}
\]

The prescribed vacuum functional \(\varepsilon_\nu(y)=B(y,v_\nu)\bmod R\) therefore has the value

\[
\boxed{
[Q^4]\varepsilon_\nu(\eta)
=-\nu B(a,a)
=-\frac{3n^2(4n+1)}2\pmod R
\ne0.
}
\tag{14}
\]

Its annihilator is exactly \(2R\). In particular, \(\eta\) is not zero in the actual carrier \(V_4\).

Every correction \(h\in\widehat H_4[[Q]]\) pairs integrally with \(A\), by (3). Hence (10), with its finite coefficient and weight bounds, gives

\[
[Q^4]B(\eta,h)=0\pmod R
\quad\text{for every such }h.
\tag{15}
\]

If (4) held, its invariant functional would annihilate the actual Ward boundary, requiring \([Q^4]B(\eta,v_\nu-h)=0\). Equations (14)–(15) contradict this. Thus

\[
\boxed{
\beta_{I_4}\ne0,
\qquad
\text{there is no ordinary global Ward-invariant lift }
v_\nu-h\text{ with }h\in\widehat H_4[[Q]].
}
\tag{16}
\]

The same argument permits even all completed corrections in \(U/A\): their pairings with (10) are still integral. In particular, neither the midpoint contribution nor an unbounded conformal tail can remove this obstruction.

For a sewing cutoff \(Q^{N+1}=0\), the witness is present whenever \(N\ge4\). At the original critical cutoff \(N=n\), it lies within both sewing and state bounds for odd \(n\ge5\), since \(16\le4n\). For \(n=1,3\), the full formal obstruction remains, but this witness is outside the critical sewing truncation. No statement about a different finite witness in those cuts is inferred.

## The doubling obstruction is now an actual source

There is an equivalent formulation in the full doubling sequence from [selected dyadic lifting](dyadic-selected-lifting.md):

\[
0\longrightarrow K_2\longrightarrow H_4
\xrightarrow{\ 2\ }H_2
\xrightarrow{\ \Theta\ }C\longrightarrow0,
\qquad J=I_2/(I_4+2A)\hookrightarrow C.
\tag{17}
\]

Because \(H_4\) is an \(A\)-module, the ordinary current \(J_4(a)\) preserves it even though its label is not in \(I_4\). Therefore every prospective correction satisfies

\[
\sigma(J_4(2a))h
=2\sigma(J_4(a))h\in2\widehat H_4.
\tag{18}
\]

But the actual quarter-vacuum source is

\[
[Q^4]c_4(J_4(2a))
=2\nu e^{-T}e^{-L_1}a.
\tag{19}
\]

Its image under \(\Theta\) is the class of \(e^{-T}e^{-L_1}a\) in the completed middle module. The finite extractor \(\operatorname{pr}_4e^T\) sends it to \([a]\in J_4\), which is nonzero by its unit \(B/2\)-norm. Thus (19) does not belong to \(2\widehat H_4\), contradicting (18) if the Ward equation is imposed.

This uses the quarter-source itself on the new allowed current \(J_4(2a)\). It does not contradict the earlier fact that the doubled source \(2c_4(J_n(p))\) has zero image in the doubling cokernel. Indeed, (19) is killed by two. The weaker half-vacuum equation for this current has zero source; its quarter-source carries the obstruction.

## The ordinary boundary retains the doubled quartic state

The [square-conformal structure](dyadic-square-deformation.md) makes the nonvacuum terms in (12) explicit. Write \(\mathcal N_4=A/I_4\), let \(D_m=Q_{m,2}\) be its reindexed conformal modes, and put \(T'^{(j)}=T^{(2j)}\).

On \(\mathcal N_4\), the state \(a=u_2\) is killed by two and its original field contains only even coordinate powers. Coefficient extraction consequently gives the exact operator equality

\[
\rho_{\mathcal N_4}(J_4(a;Q))
=\rho_{\mathcal V}(J_2(a;q)),
\qquad q=Q^2,
\tag{20}
\]

where \(\mathcal V\) is the square-reindexed vertex algebra. One can verify it directly at the retained coordinate. Modulo two, the principal part \((1+u)^8u^{-9}\) has Cartier coefficient \((1+v)^4v^{-5}\), with \(v=u^2\). Odd sewing powers have even coordinate exponents and contribute no residue. At sewing power \(Q^{2s}\), Lucas reduction gives

\[
\binom{2s+4}{8}\equiv\binom{s+2}{4},
\qquad
\binom{2s+3}{8}\equiv\binom{s+1}{4}\pmod2,
\]

which are exactly the two new weight-two periodization coefficients. Since the field of \(a\) is killed by two, these coefficient comparisons prove (20) over the actual characteristic-four module.

Also \(e^{L_1}a=a\) in \(\mathcal N_4\). The integral boundary (10), now viewed in \(\mathcal N_4\), is therefore

\[
\eta=(D_{-6}+D_{-2})a
-Q^4(6n\mathbf1-T'a)
\pmod{Q^5}.
\tag{21}
\]

Use the actual divided-square identity \(D_{-2}a=2v_4+T'^{(2)}a\). This gives the literal ordinary Ward boundary

\[
\boxed{
\eta=D_{-6}a+2v_4+T'^{(2)}a
-Q^4(6n\mathbf1-T'a)
\pmod{Q^5}.
}
\tag{22}
\]

Both the doubled quartic state and the positive endpoint remain present. Formula (22) is obtained after canceling the scalar factors in (10); it does not assert that the \(I_4\)-labelled current acts nontrivially on \(\mathcal N_4\) itself. Its original input lies in \(Q_4\), and its boundary lands in the submodule \(\mathcal N_4\).

The same boundary detects a component of the actual half-divided defect \(\mathcal K\) from the preceding batch. That operator satisfies

\[
\mathcal K\mathbf1=18n(2n-1)\mathbf1,
\qquad
B(a,a)-18n(2n-1)=36n(n+1).
\tag{23}
\]

Multiplication of the difference by \(\nu\) is integral. Hence (14) is also

\[
-\nu\,\mathcal K|_{A_0}\pmod R.
\tag{24}
\]

This is a genuine ordinary Ward transgression detecting the defect's vacuum half-value. It is not an identification of that vacuum value with its critical trace \(\nu\operatorname{Tr}_{A_n}\mathcal K=-\nu d_n\pmod R\), and supplies no vanishing of that trace.

## The general lattice obstruction

The argument has a useful denominator-independent form. Let \(\nu=u\pi^{-e}\), with \(u\in R^\times\), \(e\ge1\), and define

\[
I_k=A\cap\pi^kU.
\]

Suppose the same actual current construction and integral correction pairing are available. Choose \(0<s<e\), a positive conformal grade \(h\), and

\[
a\in(I_{e-s})_h,
\qquad b\in(I_s)_h.
\]

Then \(p=\pi^sa\in(I_e)_h\), \(w=\pi^{-s}b\in U_h\), and the original coordinates give

\[
\boxed{
\rho(J_h(p))\iota_h(w)
=\rho(J_h(a))\iota_h(b)\in A[[Q]].
}
\tag{25}
\]

Its prescribed vacuum value at sewing degree \(h\) is \(-\nu B(b,a)\). Every correction pairing integrally with \(A\) vanishes on this boundary. Thus an ordinary Ward-invariant lift necessarily satisfies

\[
\boxed{
B\bigl((I_{e-s})_h,(I_s)_h\bigr)
\subseteq\pi^eR
\quad(0<s<e).
}
\tag{26}
\]

At a sewing cutoff, the condition applies to each positive \(h\) included in that cutoff, with a state bound \(4h\).

The content of (26) can be read exactly from the integral Gram matrix. Choose two Smith bases of \(A_h\), one for each pairing argument, with

\[
B(a_i,b_j)=\delta_{ij}\pi^{t_i},
\qquad t_i\ge0.
\]

The pairing ideal in (26) is generated by the powers

\[
\pi^{\,t_i+\max(e-s-t_i,0)+\max(s-t_i,0)}.
\tag{27}
\]

If \(t_i=0\) or \(t_i\ge e\), its exponent is at least \(e\). If \(0<t_i<e\), choosing \(s=t_i\) gives exponent \(\max(t_i,e-t_i)<e\), so an actual boundary (25) has nonzero prescribed vacuum pairing. Consequently absence of this family of obstructions is equivalent to the absence of intermediate elementary-divisor valuations:

\[
\boxed{
t_i\in\{0\}\cup[e,\infty)
\quad\text{for every }i.
}
\tag{28}
\]

Equivalently, \((A/I_e)_h\) must be free over \(R/\pi^eR\): a Smith value \(t_i<e\) contributes \(R/\pi^{e-t_i}R\), which is free over \(R/\pi^eR\) exactly when \(t_i=0\). This is a necessary condition for the full invariant lift, not a sufficient condition for solving all Ward equations. For denominator valuation one there is no intermediate exponent and this particular obstruction is absent.

In the dyadic setting above, \(e=2v_\pi(2)\), whereas the norm of \(u_2\) has valuation \(v_\pi(2)\). Its pairing with all of \(A\) is divisible by two, so the integral projection using \(B(-,u_2)/B(u_2,u_2)\) splits its Gram line. It is precisely an intermediate elementary divisor, and (26) is violated by the explicit pair \(a=b=u_2\).

## Consequence for the selected arithmetic problem

The full global invariant-lift route is now excluded in the odd-\(n\) conformal-line branch. Its obstruction is an actual one-current finite connecting value and survives all allowed completions; no divided-eigenvector condition or normalization of a hypothetical lift is used.

The current has label weight four, independently of the critical weight \(n\). Therefore the result does not identify the critical \(J_n(A_n)\) coevaluation with this relative cycle, nor prove that the smaller selected finite complex has the same nonzero class. In particular, it does not contradict Lin–Pei divisibility, whose scalar depends on \(d_n\), while (14) is nonzero independently of that rank. A continuation toward the arithmetic target must use a genuinely relative or selected relation that does not require the impossible full Ward-invariant vacuum lift.
