# The next mixed CM residue

The resonant weight-five/dual-grade-two cap has a uniform actual-state formula. Its original physical Gram inverse contracts against an integral weight-two state, leaving the explicit scalar denominator \(6\). A true weight-five primary gives zero. A nonprimary descendant of a weight-two primary already produces a full \(1/3\) vacuum contact, so the higher mixed problem is not confined to the \(\beta\)-torsion layer found in weight four.

This tenth-batch note retains the original dual, all coordinate contacts, and the fixed cover normalization. The [entry](../ENTRY.md) was reread in full. The previous [integral sphere primitives](cm-mixed-period-saturation.md#an-actual-integral-primitive-for-the-current-descendant-slot) remain inputs; multiplication by a global polar kernel still requires its residue commutator. No unitarity, integral primary decomposition, or surjectivity of a primary modular-form map is used.

## Normalization and the first remaining slot

Use the accepted good model
\[
Y^2=X^3+\beta X^2-X,\qquad
\beta^2=-3,\qquad
\eta=\frac{dX}{2Y},\qquad z=-X/Y.
\]
The geometric invariant is \(c_6=-96\beta\), opposite in sign to the Fourier-normalized analytic \(E_6\). The original attachment coordinate remains \(q_{\mathrm{node}}=2u^3Y\), with \((2u^3)^2=-3\beta\).

Write \(\epsilon\) for the covering CM block in the fixed normalization in which \(\epsilon(\mathbf1)=a=P_V(0)\). Its relation to the Néron Hodge value uses the previously fixed unit \(16^n\), not a freely chosen rescaling.

The next resonant sphere slot is
\[
Q(g,2;\varphi),\qquad g\in S_5,\quad
\varphi\in S_2^\vee.
\tag{1}
\]
If \(\Gamma_2\) is the original Gram matrix on \(S_2\), let \(a_\varphi=\Gamma_2^{-1}\varphi\in S_2^\#\). No primal membership of this vector is assumed. Its original resonant output \(g_2a_\varphi\) has weight four.

## The complete weight-four CM functional

The actual deck map in the good coordinate is
\[
\sigma(z)=\zeta z+\zeta^2z^3+\beta\zeta^2z^5+O(z^7),
\qquad \zeta=\frac{-1+\beta}{2}.
\]
Through weight four its coordinate action is
\[
U_\sigma=\zeta^{L_0}
\exp\left(\zeta L_2-\frac{1-\zeta}{2}L_4+\cdots\right).
\]
The vacuum Hodge character is \(\zeta^{12n}=1\), so the actual normalized block is invariant. At weight two this gives
\[
\epsilon(w)=-\frac a\beta L_2w
=\frac{\beta a}{3}L_2w.
\]
At weight four the invariance equation is
\[
(1-\zeta)\epsilon(v)
=\epsilon(L_2v)
-\frac{1-\zeta}{2}aL_4v
+\frac{\zeta^2}{2}aL_2^2v.
\]
Using \(\beta/3+\zeta^2/2=-(1-\zeta)/6\) gives the complete actual functional
\[
\boxed{
\epsilon(v)
=-\frac a6(3L_4+L_2^2)v.
}
\tag{2}
\]
Here \((3L_4+L_2^2)v\) is identified with its vacuum scalar. This derivation uses the integral deck coordinate and its actual action. It agrees with the finite Abel-coordinate contact in the [actual descendant calculation](cm-primary-evaluation-ideal.md#good-coordinate-correction), but does not declare that Abel coordinate integral.

With
\[
\Xi=(3L_{-4}+L_{-2}^2)\mathbf1\in S_4,
\]
invariant adjunction rewrites (2) as
\[
\epsilon(v)=-\frac a6 B(v,\Xi).
\tag{3}
\]
This is a complete weight-four functional, not only its conformal projection.

## Original Gram contraction into an actual state

For \(g\in S_5\), define the finite actual state
\[
\boxed{
R_g=\sum_{j\ge0}
(L_1^{[j]}g)_{6-j}\,\Xi\in S_2.
}
\tag{4}
\]
Every summand has weight two. The divided positive operators and all modes in (4) preserve the retained seed, so (4) is integral without a Gram inverse.

The adjoint of \(g_2\) is
\[
g_2^\dagger
=-\sum_{j\ge0}(L_1^{[j]}g)_{6-j}.
\]
Combining it with (3) gives the source-compatible mixed evaluation
\[
\boxed{
\epsilon(g_2a_\varphi)
=\frac a6\,B(a_\varphi,R_g)
=\frac a6\,\varphi(R_g).
}
\tag{5}
\]
Thus the unknown elementary divisors of \(\Gamma_2\) cancel through the original evaluation pairing. The denominator \(3\) in (5) remains. The exact saturation condition for this particular mixed row is \(a\varphi(R_g)\in3R\), since two is a unit.

Formula (5) concerns the actual OPE output in the prescribed good coordinate. It does not identify an unframed two-point Laurent coefficient with that output, and does not remove further \(1/27\) kernel or original-node factors.

## A true primary gives zero

For a true primary \(g\in S_5\), the sum (4) is just \(g_6\Xi\). Commuting \(g_6\) through \(L_{-4}\) and \(L_{-2}^2\) leaves nonnegative modes of \(g\) on the vacuum. Hence
\[
R_g=0,\qquad
\boxed{\epsilon(g_2a_\varphi)=0
\quad\text{for all }\varphi\in S_2^\vee.}
\tag{6}
\]
This is an exact physical-dual cancellation.

There is a stronger framed-block statement. Over \(K\), decompose the dual grade-two vector into the conformal vector, translations of currents, and true weight-two primaries. No integral decomposition is required for the following zero statements.

* The stress component vanishes by the full Ward identity applied to the identically zero odd-weight one-point function of \(g\).
* Against a weight-two primary, every possible CM pole coefficient has weight at most six. The only weight-six term is the simple-pole zero-mode commutator, whose trace is zero. All lower positive weights vanish at CM, the unequal-primary vacuum term is zero, and the constant has odd weight seven. The whole two-point function is therefore zero.
* Against a current, the CM block is constant in position: all polar weights are at most five and vanish. A translated current therefore has zero position derivative. In the actual translated odd good frame and the original odd attachment frames, the quadratic coordinate coefficient is zero, so no lower-current coordinate contact is added.

Thus the full primary-five/dual-two block vanishes in those prescribed frames, before applying \(\Gamma_2^{-1}\). An arbitrary nonodd change of the dual frame can mix a translated current with the constant current block; that contact must be retained. Equation (6), derived directly from the original resonant output, does not rely on suppressing such a frame term.

## A nonprimary cap reaches the full ternary denominator

Let \(p\in V_2\) be a true primary, and take \(g=L_{-3}p\). For another weight-two primary \(q\), put \(b=B(p,q)\). The actual commutator calculation gives
\[
L_4(g_2q)=(-44+240n)b\,\mathbf1,
\qquad
L_2^2(g_2q)=(-44+144n)b\,\mathbf1.
\tag{7}
\]
For example, the first row uses
\[
[L_4,g_2]
=18g_6+10(L_1g)_5+10(L_2g)_4
\quad+5(L_3g)_3+(L_4g)_2
\]
and
\[
L_1g=4L_{-2}p,\quad L_2g=5Tp,\quad
L_3g=(12+48n)p,\quad L_4g=0.
\]
Their vacuum pairings with \(q\) are respectively
\(-8b,24b,-20b,(12+48n)b,0\).
For the second row, the complete operator acting on the primary \(q\) is
\[
\begin{aligned}
L_2^2g_2q={}&
\bigl(80g_6+48(L_1g)_5+14(L_2g)_4
+9(L_1^2g)_4\\
&\quad+3(L_2L_1g)_3+3(L_1L_2g)_3
+(L_2^2g)_2\bigr)q.
\end{aligned}
\]
The additional pairings are
\(-48b,(32+48n)b,20b,0\), respectively, giving \((-44+144n)b\).

Substitution into (2) yields the actual mixed cap
\[
\boxed{
\epsilon((L_{-3}p)_2q)
=\frac83(11-54n)\,a\,B(p,q).
}
\tag{8}
\]
Its coefficient after the single factor \(1/3\) is a unit above three. In particular, a physical-dual primary direction with \(B(p,q)=1\) exposes a literal \(a/3\) contact. No general saturation of that cap follows from the primal multipoint extension.

Equation (8) is a universal symbolic OPE calculation. It does not assert that every seed contains a primitive primary direction with the stated dual normalization, or that this individual face is the complete marked period. A full residue primitive can add endpoint and global-kernel terms, just as in the preceding weight-four/current calculation.

## An eligible counterexample to blanket mixed-cap integrality

The already accepted [Gemünden–Keller construction, arXiv:1909.09626v1, Theorem 1.1](https://arxiv.org/html/1909.09626v1) supplies a tame holomorphic VOA \(V\) of central charge \(72\), with
\[
V_1=0,\qquad \dim V_2=12,\qquad \dim V_3=200.
\]
Its construction is used as stated and is not reopened. In particular it lies in the original strongly rational holomorphic class. Since the positive powers of \(j\) have constant terms divisible by three, its actual CM vacuum coefficient satisfies
\[
a_V=P_V(0)\equiv200\equiv2\pmod3.
\tag{9}
\]

Take \(U=V\otimes V\). Its central charge is \(144=24\cdot6\), and its vacuum coefficient is \(a_U=a_V^2\), a unit above three. The actual state
\[
p=\omega_1-\omega_2
\]
is a weight-two primary for the total Virasoro algebra, and
\[
B_U(p,p)=72,\qquad q=\frac p{72},\qquad B_U(p,q)=1.
\tag{10}
\]

The physical-dual hypothesis can be realized by an explicit admissible order. Start with the accepted conformal seed \(S\subset V\), with \(B(S,S)\subset R\), and take the permitted refinement
\[
\widetilde S=(S\cap\operatorname{Vir}(\omega))+72S,
\qquad
\widetilde U=\widetilde S\otimes_R\widetilde S.
\tag{11}
\]
It is closed under the original modes, Hasse translations, and positive coordinate action. At weight two,
\(\widetilde S_2=R\omega+72S_2\).
Since \(V_1=0\), the tensor grade two is the direct sum of the two factor grade-two spaces. The pairings of \(q\) with \(\omega_1,\omega_2\) are \(1/2,-1/2\), and its pairings with \(72S_2\) in either factor are integral. Therefore
\[
q\in\widetilde U_2^\#,\qquad
\varphi=B_U(q,-)\in\widetilde U_2^\vee,\qquad
\varphi(p)=1.
\tag{12}
\]
This retains an actual physical dual in an actual order; it does not posit a rational test vector outside the source.

Now \(g=L_{-3}^{U}p\in\widetilde U_5\). Substituting \(n=6\) and (10) into (8) gives
\[
\boxed{
\epsilon_U(g_2q)
=-\frac{2504}{3}\,a_V^2\notin R.
}
\tag{13}
\]
The coefficient \(2504\) and \(a_V\) are units above three. This is an eligible actual counterexample to the assertion that every mixed physical-dual CM cap is integral.

It is not a counterexample to Lin–Pei: the ternary target for \(U\) already has the factor three in \(n=6\). Its role is to rule out a stronger proposed normalization premise. The remaining general mechanism must retain and cancel genuine nonintegral caps in the complete marked combination, rather than prove each cap integral separately.

## A weight-six primary and its original grade-three cap

The companion [weight-six mixed calculation](weight-six-mixed-cap.md) handles the next true-primary slot. For \(b\in S_6\) primary and \(u_\varphi=\Gamma_3^{-1}\varphi\), with the original \(\varphi\in S_3^\vee\), the complete translated-good block is
\[
\boxed{
\mathcal F_{\mathrm{CM}}(u_\varphi(P),b(O))
=Y(P)\,\mathcal R_b(u_\varphi),\qquad
\mathcal R_b(u)=\epsilon_z(b_2u).
}
\tag{14}
\]
The coefficient is an actual OPE observation. It is not a freely chosen modular-form coefficient.

Over \(K\), write the original state as
\[
u=tT\omega+Tp+L_{-2}x+T^{[2]}d+q,
\qquad p\in\mathcal P_2,\quad q\in\mathcal P_3,\quad x,d\in V_1.
\]
The actual component observations \(A=\epsilon(b)\), \(C=\epsilon_{\mathrm{flat}}(b_1p)\), \(J=\epsilon_{\mathrm{flat}}((L_{-2}x)_2b)\), and \(K=\epsilon_{\mathrm{flat}}(q_2b)\) give
\[
\mathcal R_b(u)=12tA+2C-J-K.
\tag{15}
\]
All physical pairings of \(p,q,x\) are retained in the companion decomposition.

There is a positive cancellation of a specific Gram denominator. The current-descendant matrix on \((L_{-2}x,T^{[2]}x)\) is
\[
\begin{pmatrix}12n+4&3\\3&3\end{pmatrix},
\qquad \det=3(12n+1).
\]
The entire row \(\mathcal R_b(T^{[2]}d)\) is zero. Consequently the surviving physical-current component is
\[
x=\frac1{12n+1}\Gamma_1^{-1}\lambda_\varphi,\qquad
\lambda_\varphi(y)=\varphi(L_{-2}y-T^{[2]}y).
\tag{16}
\]
The factor three cancels against an exact zero row; the original current Gram inverse \(\Gamma_1^{-1}\) remains.

The surviving current functional is a real transverse Ward value. With the actual one-point OPE functions \(Z_j=\Delta^n Z(a[j]b)\), its complete expression is
\[
\mathcal J_b(a)
=\left(\mathcal D_{12n+4}Z_2+
13\frac{c_4}{720}Z_4\right)_{\mathrm{CM}}
=(\mathcal D_{12n+4}Z_2)_{\mathrm{CM}}.
\tag{17}
\]
The coefficient \(13=-2+9+6\) retains all normal-order contacts. A function vanishing at CM has not been assigned zero transverse derivative. The remaining current contribution is the evaluation of the physical dual representing this actual functional, not an automatic integral cap.

The complete attachment-frame first jet is also computed. In the actual raw \(Y\) frame,
\[
\mathcal F_Y(u,b)=Y\mathcal J_Y(u,b)+O(Y^3),
\qquad
\boxed{\mathcal J_Y=(36-336n)tA+6C+J+K.}
\tag{18}
\]
The difference between (15) and (18) contains the current, translation, and stress-projective frame contacts. For the original moving grade-three state frame \(q_{\mathrm{node}}=a_{\mathrm{node}}Y\),
\[
\boxed{
[q_{\mathrm{node}}]\mathcal F_q
=a_{\mathrm{node}}^{-4}\mathcal J_Y
=-\frac1{27}\mathcal J_Y.
}
\tag{19}
\]
The separate \(1/27\) in a Tate marked-pole residue is not identified with this coordinate factor. Matching the original differential, opposite cap, and remaining state legs is still required.

## Remaining comparison

The weight-five formula (5) removes arbitrary physical Gram conductors from the selected mixed row and identifies its remaining fixed denominator. The primary row (6) is zero; the nonprimary row (8) carries a full \(R/3R\) contact, and (13) proves that such a cap can actually be nonintegral.

The weight-six calculation cancels one known Gram factor through an exact zero block, while retaining its remaining OPE observations, physical pairings, and the first-jet cost (19). The fixed marked obstruction is still open: the complete kernel, frame, opposite-cap, and node terms must cancel real fractions, including the zero jet that accompanies a first-jet orbit cancellation. A cofinite source quotient can bound the retained rows, but does not supply a missing physical-dual identification.
