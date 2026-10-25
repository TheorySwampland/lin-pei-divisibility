# Mixed stress completion

Author derivation, 2026-10-25, continuing from commit 2e9d65c. The [entry](../ENTRY.md) and the current next step were read in full. The homogeneous positive-output completion theorem fails for mixed rational inputs: an explicit input of weights two through seven has actual positive \(\mathsf P_2\)-output and a unit vacuum output. Its second-generator output, however, fails the actual lattice test already in weight four. No additional first-generator column can repair this example while keeping the first compensator actual.

This is a counterexample to the mixed extension of one completion lemma, not a nonzero-source element of the full \(\mathcal K_2\). The exact construction and its rejection are recorded by the [symbolic certificate](mixed-stress-completion.py). The calculation evaluates one universal candidate; it is not a family scan or an independent review.

## The rational coordinate

Work above three with \(3\nmid n\), \(c=24n\), \(\kappa=12n\), and \(V_2=F\omega\). Retain the vacuum Virasoro summand \(\mathcal W\) and the actual projected lattice

\[
\mathcal K=\pi(A+C)_{>0}.
\tag{1}
\]

Write \(\mathcal K[b]\) for its conformal grade. The accepted [row theorem](nodal-bottom-trace.md) gives \(\mathcal E(\mathcal K)\subseteq S\), and the [low-grade identities](nodal-homogeneous-saturation.md#the-actual-row-estimate) give

\[
\mathcal K[2]=S\omega,\qquad
\mathcal K[3]=S\,T\omega,\qquad L_1T\omega=4\omega.
\tag{2}
\]

Put \(z=1+u\), and use

\[
\mathsf A=L_{-3}+2L_{-2}+T,\qquad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\]
\[
\mathsf P_2=4L_1+\sum_{m\ge3}(-1)^{m+1}L_m.
\tag{3}
\]

The vector field of \(\mathsf P_2\) is

\[
p(u)=\frac{u^2(u+2)^2}{u+1}.
\tag{4}
\]

For \(g(u)=u+u^2/2\), write \(y=g(u)\). Since \(g'(u)=1+u\),

\[
g'(u)p(u)=4g(u)^2.
\tag{5}
\]

Let \(\mathscr C\) denote the rational positive-coordinate action with the convention

\[
\mathscr C L_f\mathscr C^{-1}
=L_{g'f\circ g^{-1}}
+\frac c{12}\operatorname{Res}_{u=0}\bigl(f(u)\operatorname{Sch}(g)(u)\bigr)
\operatorname{id}.
\tag{6}
\]

Here \(\operatorname{Sch}(g)=-3/[2(1+u)^2]\). Its product with (4) has zero residue. Consequently

\[
\boxed{\mathscr C\mathsf P_2\mathscr C^{-1}=4L_1.}
\tag{7}
\]

The calculation below uses \(\mathscr C\) only as a rational action on the finite-state space. It does not assume that this coordinate change preserves the arbitrary projected lattice \(\mathcal K\). Actuality of the positive output will follow directly from a specified divided coordinate state.

## The unit vacuum return

Take the actual state

\[
w_3=\frac{L_{-2}^3\mathbf1}{6}\in A\cap\mathcal W.
\tag{8}
\]

The exact vacuum coefficient under (6) is

\[
\boxed{
\lambda=\operatorname{pr}_0(\mathscr Cw_3)
=-\frac{\kappa(\kappa^2-15\kappa+74)}{384}
=-\frac{n(72n^2-90n+37)}{16}.
}
\tag{9}
\]

In particular \(\lambda\equiv-n\pmod{3S}\) is a unit.

Here is a finite derivation fixing the coordinate orientation. Through state weight six,

\[
\mathscr C=e^{L_1/2}e^{-L_2/4}e^{L_3/8}
e^{-3L_4/32}e^{L_5/16}e^{-3L_6/64}.
\tag{10}
\]

Equivalently, (6) gives, for \(R=\mathscr CL_{-2}\mathscr C^{-1}\),

\[
R=L_{-2}+\frac32T-\frac14L_0+\frac14L_1
-\frac5{16}L_2+\frac7{16}L_3-\frac{21}{32}L_4
-\frac\kappa4\operatorname{id}
+\sum_{m\ge5}a_mL_m.
\tag{11}
\]

Only the displayed terms contribute to \(\operatorname{pr}_0R^3\mathbf1\). The three successive vacuum coefficients are

\[
\operatorname{pr}_0R\mathbf1=-\frac\kappa4,\quad
\operatorname{pr}_0R^2\mathbf1=\frac{\kappa(\kappa-5)}{16},\quad
\operatorname{pr}_0R^3\mathbf1
=-\frac{\kappa(\kappa^2-15\kappa+74)}{64}.
\tag{12}
\]

Dividing the last identity by six proves (9).

## A finite mixed input

There is a finite rational \(q\in\mathcal W_{>0}\), supported in weights two through seven, with

\[
\boxed{\mathsf P_2q=w_3-\lambda\mathbf1.}
\tag{13}
\]

Thus \((\mathsf P_2q)_+=w_3\) is actual, whereas its vacuum coefficient is a unit. This proves that the [homogeneous completion theorem](nodal-homogeneous-saturation.md#the-positive-output-completion) cannot simply drop its homogeneous hypothesis.

The input \(q\) itself cannot lie in \(\mathcal K\): every ordinary stress mode has vacuum value in \(3S\) on that actual row, whereas (13) has vacuum value \(-\lambda\). Thus the example retains exactly the fractional input allowed in a saturation question.

For a constructive derivation, a right inverse to \(L_1\) on a homogeneous \(a\in\mathcal W_b\), \(b>0\), is

\[
\mathcal R_b(a)
=\sum_{j=0}^{b-2}
\frac{(-1)^jT^{j+1}L_1^ja}
{(j+1)!(2b)(2b-1)\cdots(2b-j)}.
\tag{14}
\]

The commutator \(L_1T^{j+1}\) gives \(L_1\mathcal R_b(a)=a\) by telescoping; the last remainder vanishes in weight one. Apply this right inverse grade by grade to \(\mathscr Cw_3-\lambda\mathbf1\), set

\[
q=\left(\frac14\mathscr C^{-1}\mathcal R(\mathscr Cw_3-\lambda\mathbf1)\right)_+,
\tag{15}
\]

and use (7). The maximum weight in (15) is seven. Removing the vacuum part does not change its \(\mathsf P_2\)-image.

For completeness, the nonzero homogeneous pieces of this explicit choice are

\[
\begin{aligned}
q_7={}&\frac1{240}L_{-5}\omega
-\frac1{160}L_{-4}L_{-3}\mathbf1
+\frac1{96}L_{-3}L_{-2}^{\,2}\mathbf1,\\
q_6={}&\frac1{84}L_{-6}\mathbf1+\frac1{48}L_{-4}\omega
+\frac1{96}L_{-3}^{\,2}\mathbf1-\frac1{48}L_{-2}^{\,3}\mathbf1,\\
q_5={}&\frac{c+7}{1920}L_{-5}\mathbf1
-\frac{5c+68}{3840}L_{-3}\omega,\\
q_4={}&-\frac{7c-271}{13440}L_{-4}\mathbf1
-\frac{5c+68}{1920}L_{-2}^{\,2}\mathbf1,\\
q_3={}&\frac{35c^2-2170c-8032}{215040}T\omega,\\
q_2={}&\frac{35c^2+294c+1720}{107520}\omega.
\end{aligned}
\tag{16}
\]

The certificate checks (13) directly by the Virasoro mode recurrence, so the finite identity does not rely only on an asserted coordinate factorization.

## The actual-column rejection

The rational states

\[
v=\mathsf Bq,\qquad w=0,\qquad k=w_3
\tag{17}
\]

satisfy the three polynomial equations

\[
Pv=0,\qquad Pw=-Dv,\qquad Pk+Dw+Gv=0,
\tag{18}
\]

Here \(G\) is the polynomial coefficient map of the full character criterion. Their source is

\[
\mathcal E(v)
=-\operatorname{pr}_0\mathsf P_2q=\lambda.
\tag{19}
\]

However \(v\notin\mathcal K\). Its lowest component is

\[
v_4=\frac{Q(n)}{13440}L_{-2}^{\,2}\mathbf1,\qquad
Q(n)=2520n^2+882n+215.
\tag{20}
\]

Since \(\mathcal E(L_{-2}^2\mathbf1)=8+24n\),

\[
\boxed{
\mathcal E(v_4)
=\frac{(3n+1)Q(n)}{1680}\notin S.
}
\tag{21}
\]

The numerator is \(2\pmod3\), while the denominator has exactly one factor of three. This violates the necessary actual trace integrality \(\mathcal E(\mathcal K[4])\subseteq S\). Higher-weight projected glue cannot repair this failed grade-four component.

The same candidate cannot be repaired by an arbitrary extra first-generator column with an actual first compensator. More precisely, there is no finite rational \(a\in\mathcal W\) for which both

\[
\mathsf A a+\mathsf Bq\in\mathcal K,\qquad L_1a\in\mathcal K.
\tag{22}
\]

To prove this, write \(a_0=t_0\mathbf1\), \(a_2=t_2\omega\). The weight-two component of the first expression is \(2t_0\omega\), so \(t_0\in S\). Its weight-three component is \((t_0+t_2)T\omega\), giving \(t_2\in S\) by (2). The weight-two component of \(L_1a\) is \(L_1a_3\); the unit isomorphism in (2) therefore gives \(a_3\in S\,T\omega\). It follows that

\[
(\mathsf A a)_4=2L_{-2}a_2+Ta_3\in\mathcal K[4].
\tag{23}
\]

Then the first condition in (22) would put \((\mathsf Bq)_4\) in \(\mathcal K[4]\), contradicting (21). No final compensator can remove this prior obstruction. Additional translation columns \(Ht\) are not included in (22), and no assertion about their possible repairs is made.

## The residual field

The same rational coordinate explains a difficulty in a direct commutator reduction. Write \(s=\sqrt{1+2y}\). The pushed vector fields of \(\mathsf A,\mathsf B\) are

\[
a(y)=\frac{s^3}{(s-1)^2},\qquad
b(y)=\frac{s^4}{(s-1)^4}.
\tag{24}
\]

Their Schwarzian residues in (6) are zero, and their Laurent coefficients belong to \(\mathbb Z[1/2]\). Modulo three,

\[
\boxed{
b(y)-\frac12a(y)
=y^2\frac{s^3}{(s^3-1)^2}.
}
\tag{25}
\]

The factor after \(y^2\) is a Laurent series in \(y^3\). Hence the nonzero field (25), whose leading term is \(y^{-4}\), lies in the kernel of

\[
\delta f=2yf-y^2f',
\tag{26}
\]

the commutator action of \(L_1\). Ordinary \(L_1\)-commutators therefore leave an explicit Frobenius direction undetected. This does not give an actual secondary-kernel witness, as the rejection above demonstrates for the concrete candidate.

The mixed positive-output implication is false, while the full actuality requirements reject this example even after the repairs (22). The general mixed \(\mathsf B\)-column and simultaneous three-output problem remains unresolved.
