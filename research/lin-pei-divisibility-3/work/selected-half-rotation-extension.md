# The selected half-rotation extension and its residual Bockstein

Research date: 2026-10-28. On the residual dyadic branch, the actual bounded coefficient extension supplies an all-degree current homotopy from the half-rotation to the identity. Its marked critical value is the quadratic half-class. After a compatible modulo-four quotient, the correct scalar target retains that value in its degree-one two-torsion; replacing the target by its underived cokernel would delete the obstruction.

There is also an actual compatible quotient carrying the original selected quadratic function. The primal central lift at precision eight suffices for the selected module, whose denominator is only two. An explicit Weierstrass-current primitive identifies the half-norm curvature with the conformal central state modulo two, and identifies the selected homotopy with a central state plus the original stress state modulo four. This comparison retains the stress term.

The full [ENTRY.md](../ENTRY.md) was reread. The companion [dual/current Bockstein note](dual-half-rotation-bockstein.md) constructs the physical dual homotopy and the full two-input product homotopy. The new results below are author derivations awaiting independent review. They do not prove that the selected quadratic class vanishes.

## The actual selected extension

Let \(R\) be a dyadic DVR of the accepted arithmetic representative and put \(A=R[[q]]\). We work on the remaining branch
\[
n\ \text{odd},\qquad D=\dim V_n=2d.
\]
The integer \(d\) may be even or odd. No rational descent of the entire VOA or of its residue field is assumed.

Retain the original conformal seed, invariant form, and bounded module
\[
B(\omega,\omega)=12n,\qquad
e=\frac{\omega}{12},\qquad
L_e=S+U_{\mathrm{modes}}(S)e\subset S^\#\cap\frac1{12}S.
\]
The selected state and module are
\[
\tau=De,\qquad M_D=S+DL_e,\qquad
b=2\tau=\frac d3\omega\in S.
\tag{1}
\]
Since three is a unit in \(R\),
\[
\boxed{2M_D\subset S.}
\tag{2}
\]
Multiplication by two is therefore an actual module map
\[
\mu_2:M_D\longrightarrow S,
\]
and for the original inclusion \(i:S\to M_D\),
\[
i\mu_2=2,\qquad \mu_2i=2.
\tag{3}
\]
These are identities on the complete state modules, including their original modes and Hasse action.

Use the actual full current complexes and their homological cone
\[
\mathsf E_D=\operatorname{Cone}
\bigl(\mathsf C_A(S)\xrightarrow{i}\mathsf C_A(M_D)\bigr).
\tag{4}
\]
In degree \(k\), write an element as \((y,x)\), with \(y\in\mathsf C_k(M_D)\) and \(x\in\mathsf C_{k-1}(S)\), and use
\[
d(y,x)=(dy+ix,-dx).
\]
All current and derived terms are retained.

## An all-degree homotopy in the coefficient extension

The accepted logarithmic Ward operator \(\nabla=\nabla_{\mathrm{raw}}\) is natural for the two module maps in (3) and commutes with the full current differential. The previous [half-rotation construction](physical-half-rotation-duality.md#exact-source-transport) gives
\[
\mathcal R=1+2\nabla\pmod4.
\]
Define
\[
\boxed{\mathcal H(y,x)=(0,\nabla\mu_2y).}
\tag{5}
\]
This raises chain degree by one. A direct cone calculation gives
\[
\boxed{d\mathcal H+\mathcal Hd=2\nabla=\mathcal R-1.}
\tag{6}
\]
For example the first component is \(i\nabla\mu_2y=2\nabla y\); the two \(d\nabla\mu_2y\) terms in the second component cancel, leaving \(2\nabla x\). Thus (6) is a homotopy on the entire current extension, not only a representative-level primitive.

The homotopy is \(R\)-linear. Its precise coefficient-linearity defect is
\[
\mathcal H(a(y,x))-a\mathcal H(y,x)
=(0,\Theta(a)\mu_2y),\qquad \Theta=q\partial_q.
\tag{7}
\]
This term is part of the comparison. Equation (6) does not identify the original and negative \(q\)-families by an \(A\)-linear map.

There is a finite marked map from
\[
K_2=[R\xrightarrow{2}R],
\]
in degrees one and zero, to (4):
\[
f_0(1)=\tau,\qquad f_1(1)=b.
\tag{8}
\]
Its differential is correct because \(b=2\tau\). Restricting (5) to this map gives the actual integral state
\[
\boxed{h=\nabla b=\frac d3\nabla\omega.}
\tag{9}
\]
The two homotopy equations are \(ih=2\nabla\tau\) and \(2h=2\nabla b\).

Let \(P(q)=\mathsf Z(\mathbf1)=\sum d_mq^m\), with \(d_n=D\). The original raw trace intertwines \(\nabla\) with \(\Theta\). Therefore
\[
s:=[q^n]\mathsf Z(\tau)=\frac{nd^2}{3}\in R,
\]
\[
[q^n]\mathsf Z(b)=2s,\qquad
\boxed{[q^n]\mathsf Z(h)=2ns=\frac{2n^2d^2}{3}.}
\tag{10}
\]
Consequently the marked quarter-Bockstein is
\[
\boxed{
\frac14[q^n]\mathsf Z(h)
=\frac{n^2D^2}{24}\pmod R.
}
\tag{11}
\]
The numerator comes from the specified full current homotopy and the actual coefficient module; it is not assigned to a new scalar generator.

## A compatible cofinite quotient retains a degree-one target

The following statement separates the available source construction from the extra hypothesis needed for a modulo-four cofinite model.

Suppose \(I\subset S_A\) is an actual state ideal satisfying
\[
4S_A\subset I,\qquad
\nabla I\subset I,\qquad
\mathsf Z(I)\subset4A,
\tag{12}
\]
with the full coordinate/current stability required for the chosen model. Define its actual generated submodule on \(M_D\) by
\[
J=I\cdot M_{D,A}
=\left\langle a_r m:\ a\in I,\ m\in M_{D,A},\ r\in\mathbb Z\right\rangle.
\tag{13}
\]
Use the full mode/Hasse closure if that is part of the ideal convention. No finite-state truncation of \(M_D\) is made.

The crucial inclusions are
\[
\boxed{I\subset J,\qquad \mu_2J\subset I.}
\tag{14}
\]
The first uses \(a=a_{-1}\mathbf1\). For the second, \(2m\in S_A\) gives
\[
2a_rm=a_r(2m)\in I.
\]
The ideal and module properties retain every commutator and Hasse relation. In particular \(4M_{D,A}\subset J\).

There are therefore induced actual module maps
\[
S_A/I\ \underset{\bar\mu_2}{\stackrel{\bar i}{\rightleftarrows}}\ M_{D,A}/J,
\qquad \bar i\bar\mu_2=2,\quad \bar\mu_2\bar i=2.
\tag{15}
\]
The map \(\bar i\) need not be injective. Its kernel and all derived current terms are retained by taking the cone. Under (12), the Ward operator and (5) descend to that cone, giving exactly the same all-degree homotopy.

The current algebra is still the original one acting on these quotient modules. Replacing it by the quotient vertex algebra's current algebra would require a separate derived comparison; no higher homology from the kernel current algebra is discarded here.

This construction does not require a central lift on \(M_D/4M_D\). Centrality on the primal quotient alone can supply (12); multiplication by two then determines the correct precision of the dual evaluator. Indeed
\[
\mathsf Z(M_D)\subset\tfrac12A,\qquad
2\mathsf Z(J)=\mathsf Z(\mu_2J)\subset4A,
\]
so
\[
\boxed{\mathsf Z(J)\subset2A.}
\tag{16}
\]
The natural scalar target is consequently the actual two-term complex
\[
\boxed{
\mathsf T_4=
\left[A/4A\xrightarrow{\mathrm{inclusion}}
\bigl(\tfrac12A\bigr)/2A\right],
}
\tag{17}
\]
in degrees one and zero. The inclusion in (17) is the induced map of these quotients. It is not injective.

Both original module evaluators define a chain map from the full quotient cone to (17). Multiplication by two maps its degree-zero module back to the degree-one coefficient lattice, compatibly with (15). Its cohomology is
\[
\boxed{
H_1(\mathsf T_4)=2A/4A,\qquad
H_0(\mathsf T_4)=\bigl(\tfrac12A\bigr)/A.
}
\tag{18}
\]
Thus the degree-one two-torsion persists even if the state/current presentation has become cofinite. Keeping only the underived scalar cokernel would lose it.

Conditions (12) are substantive, and an actual example is now supplied by [the lifted conformal quotient](lifted-conformal-quotient.md#a-cofinite-evaluated-quotient-at-the-required-precision). Its original ideal \(J_{2,2,M}\), generated modulo four by a central full-coordinate primary, has exactly the stated evaluator and coordinate stability. The sharper state \(\widetilde C=C_{-1}C+2T^{[4]}C\) gives cutoff \(8M\) and full-\(C_2\) relation \([\omega]^{4M}=0\). Thus the primal quotient is actually \(C_2\)-cofinite. An arbitrary integral \(C_2\) quotient would not supply these properties.

The same cofinite-model seed can be chosen once with even grade-two pairing: increasing its finite scaling integer puts every nonconformal grade-two word in \(12S_{\mathrm{old},2}\), while the unscaled grade-two word is \(\omega\). This preserves its nonconformal nilpotence witnesses and gives \(B(S_2,S_2)\subset12R\). No subsequent intersection refinement or change of physical form is used.

The quotient module \(M_D/J\) is an actual module over this cofinite algebra. Finiteness of its binary module coinvariants or higher current homology is not assumed; the full cone retains those terms.

## The selected half-class is the residual degree-one element

Apply the original critical coefficient \([q^n]\) to (17). This operation is \(R\)-linear, not \(A\)-linear. The selected map (8) has coefficient entries
\[
f_0(1)=s\bmod2R,\qquad f_1(1)=2s\bmod4R,
\qquad s=\frac{nd^2}{3}\in R.
\tag{19}
\]
The fractional degree-zero target is still \((\tfrac12R)/2R\).

At odd critical degree, the half-period substitution is multiplication by \(-1\). It fixes both entries in (19): \(2s=0\) in the degree-zero target, and \(4s=0\) in the degree-one target. Thus the two compared selected coefficient maps agree.

Their specified homotopy nevertheless has value
\[
\boxed{\eta_{\mathrm{sel}}=2ns\bmod4R
\in H_1(\mathsf T_4|_{q^n})=2R/4R.}
\tag{20}
\]
Under the canonical injection
\[
2R/4R\longrightarrow K/R,\qquad x\bmod4R\longmapsto x/4\bmod R,
\tag{21}
\]
equation (20) becomes exactly (11).

This is the new residual obstruction: the selected half-rotation can agree with the identity at both coefficient endpoints while its actual extension homotopy carries a nonzero degree-one class. No physical anti-isometry or averaging projection has been used. A holomorphic comparison must constrain (20), rather than merely identify the two endpoint maps or prove cofiniteness of the quotient.

## A compatible quotient carrying the original selected quadratic function

The primal precision can be increased while retaining the same coefficient target. Let
\[
J_8=J_{2,3,M}\subset S
\]
be the actual precision-eight ideal from the uniform central lift. Its supplied properties are
\[
\mathsf Z(J_8)\subset8A,\qquad
B(J_8,S)\subset8R,
\tag{34}
\]
together with full coordinate/current stability. Its uniform central generator has weight \(64M\) and full-\(C_2\) class \([\omega]^{32M}\).

Use the same source throughout and set
\[
I=4S+J_8,\qquad J=I\cdot M_D.
\tag{35}
\]
Then (12)–(20) apply. The actual inclusion \(M_D\subset\tfrac12S\) gives
\[
\boxed{J\subset4M_D+\tfrac12J_8.}
\tag{36}
\]
Indeed \(4S\cdot M_D=4M_D\), and
\(a_rm=\tfrac12a_r(2m)\in\tfrac12J_8\) for \(a\in J_8\).

The selected module is integral for the original physical form:
\[
B(M_D,M_D)\subset R.
\]
This follows from \(B(S,L_e)\subset R\), \(12B(L_e,L_e)\subset R\), and \(D^2/12=d^2/3\in R\). Combining (34)–(36) yields
\[
\boxed{
B(J,M_D)
\subset4R+\tfrac14B(J_8,S)
\subset2R.
}
\tag{37}
\]
Thus the original, physically normalized function
\[
\boxed{
q_{\mathrm{rel}}([x])
=\frac n2B(x,x)\pmod R,\qquad [x]\in M_D/J,
}
\tag{38}
\]
is well-defined. If \(x\) is changed by \(j\in J\), the difference is
\(nB(x,j)+nB(j,j)/2\in R\), by (37).
The equivalent residual diagonal is
\[
\bar q_{\mathrm{rel}}([x])=nB(x,x)\pmod{2R}.
\]
It is additive and Frobenius-semilinear over \(R/2R\); no Frobenius identity is asserted for arbitrary scalars.

This proves simultaneous descent of the original selected quadratic function and of the actual maps \(\bar i,\bar\mu_2\), the full cone homotopy, and its trace target. No perfection, self-duality, or chosen isotropic submodule is involved. The state quotient can preserve every prescribed finite range by increasing \(M\).

There is a structural comparison between its selected value and the trace homotopy. The complete trace-state identity, applied to the actual grade-two state \(\tau\), is
\[
\operatorname{Tr}_{V_n}o(\tau)=B(\tau,\tau).
\]
Together with \(h=\nabla(2\tau)\) and the raw Ward identity, it gives
\[
\boxed{
[q^n]\mathsf Z(h)=2nB(\tau,\tau).
}
\tag{39}
\]
Consequently the canonical map
\[
H_1(\mathsf T_4|_{q^n})=2R/4R
\longrightarrow R/2R,\qquad x\longmapsto x/2,
\]
sends \(\eta_{\mathrm{sel}}\) to
\[
\bar q_{\mathrm{rel}}([\tau])=nB(\tau,\tau)\pmod{2R}.
\tag{40}
\]
Equation (39) uses the actual trace adjoint and current homotopy; it is not a comparison of unrelated scalar quadratic models.

Precision eight suffices here because each selected argument lies in \(\tfrac12S\). A half-cap on the entire unpowered \(L_e\subset\tfrac14S\) would require the stronger bound \(B(J_{\mathrm{deep}},S)\subset32R\) by this denominator argument. That stronger construction is not substituted for (35).

The remaining limitation is exact: (38) is a function on the actual coefficient module quotient, not an uncorrected operation on the cone or on all sphere coinvariants. Even the primal vacuum has \(q_{\mathrm{rel}}(\mathbf1)=n/2\bmod R\), so passage through \(S\to M_D\) must retain the primal quadratic boundary contribution. The trace-cone comparison and the collision comparison identify the same selected class, but do not annihilate it.

## An integral global Ward primitive for the translation correction

There is a useful explicit bridge from this homotopy to the conformal central state. Use the original multiplicative Tate coordinate \(x\), put \(z=x-1\), and write
\[
N=T+L_0,\qquad U=L_{-2}^{\,2}\mathbf1,\qquad
C=U-T^{[2]}\omega.
\tag{22}
\]
The global invariant-vector stress current acts on an input \(v\) by \(Nv\). Let \(\gamma_0(v)\) denote its actual degree-one current generator. Then
\[
d\gamma_0(\omega)=T\omega+2\omega.
\tag{23}
\]

Use the integral Tate Weierstrass function \(Y\), with nodal principal term
\[
Y(x,q)=\frac{x^2}{(1-x)^3}
+\text{a series regular at }x=1.
\]
Thus
\[
xY(x,q)=-z^{-3}-3z^{-2}-3z^{-1}
+\text{a regular series}.
\tag{24}
\]
The integral normalization is the one in [Silverman, Appendix C, §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf). It is important to use \(Y\) itself; deriving it by dividing \(D_xX-X\) by two would conceal the integral source.

Let \(\gamma_Y(\mathbf1)\) denote the actual global stress current \(Y(x,q)x\partial_x\) acting on the vacuum. Its regular terms annihilate the vacuum, so (24) gives
\[
\boxed{
d\gamma_Y(\mathbf1)
=-T^{[2]}\omega-3T\omega-3\omega.
}
\tag{25}
\]
This is a literal finite current action. The original current residue is
\(\operatorname{Res}_z f(1+z)(1+z)Y(\omega,z)v\,dz\), with all node residues retained.

Put
\[
K=T^{[2]}\omega-3\omega,\qquad
\gamma_K=-\gamma_Y(\mathbf1)-3\gamma_0(\omega).
\]
Then
\[
\boxed{d\gamma_K=K.}
\tag{26}
\]
The apparent two-torsion translation class is therefore already a full global Ward boundary. This is stronger than a relation in the \(C_2\) quotient and requires no division by two.

For comparison, the smaller complex using only \(N\) has
\[
2K=N(T\omega-3\omega).
\]
Its apparent order-two class is killed when the actual \(Y\)-current is included. A linking construction on that smaller translation complex would miss this boundary.

The physical dual explains why its partial linking cannot simply be extended. Since \(B(e,K)=-3n\), the bounded dual functional \(B(e,-)\) evaluates the global boundary (26) to a unit modulo two. Thus this functional is not a cocycle on the full global current source. For the selected state \(De\), the value is \(-3nD\); dividing that selected functional by two leaves \(-3nd\). This is an actual dual/current extension contact, not a contradiction with a linking pairing.

## The selected homotopy and the central lift

Write \(S_j(q)=\sum_{r\geq1}\sigma_j(r)q^r\). The full Ward formula gives
\[
\nabla\omega
=U+2T\omega+(2-4S_1)\omega
-4n(S_3-S_1)\mathbf1.
\tag{27}
\]
Using (23) and (26), one obtains the actual current-homology identity
\[
\boxed{
[\nabla\omega]
=[C]+(1-4S_1)[\omega]
-4n(S_3-S_1)[\mathbf1].
}
\tag{28}
\]
More precisely, subtracting the right-side state from (27) gives
\[
K+2N\omega
=d\bigl(\gamma_K+2\gamma_0(\omega)\bigr).
\]
Thus every term in (28) has a specified integral witness.

The selected homotopy (9) consequently satisfies
\[
\boxed{[h]\equiv\frac d3([C]+[\omega])\pmod4.}
\tag{29}
\]
This is a source relation, before applying the selected coefficient. It supplies the promised bridge to the conformal central lift while retaining the stress term.

The earlier half-norm curvature is
\[
\mathcal Q_n=\nabla^2-n\nabla+\frac{n^2-1}{4}.
\]
The same primitive gives
\[
\boxed{
[\mathcal Q_n\mathbf1]
=[C]+(1-n-4S_1)[\omega]
+\left(\frac{n^2-1}{4}-4n(S_3-S_1)\right)[\mathbf1].
}
\tag{30}
\]
Since \(n\) is odd, every displayed scalar correction in (30) is even. Hence
\[
[\mathcal Q_n\mathbf1]=[C]\pmod2
\]
in the full current quotient. This does not force either class to vanish.

In particular, replacing \(C\) by a central square modulo four does not automatically delete the surviving \(\omega\) term in (29). The actual quotient and its evaluator must be carried through (17)–(20).

## The physical two-input secondary class

The companion uses the literal resolution \([L_e\xrightarrow{12}L_e]\) for the bounded two-input target. The actual vertex product gives a chain map from \([S\to L_e]^{\otimes2}\). On the selected pair, its zero-degree component is \(12Y(\tau,z)\tau\), and both first-degree components are \(2Y(\tau,z)\tau\).

Because \(D\) is even, the full product \(Y(M_D,z)M_D\) lands in \(L_e((z))\). The product map is therefore null-homotopic on the selected pair by the actual field
\[
\mathcal K(z)=Y(\tau,z)\tau.
\tag{31}
\]
No singular term is dropped. Its fourth-pole coefficient is
\[
\boxed{\mathcal K_3=B(\tau,\tau)\mathbf1
=\frac{nd^2}{3}\mathbf1=s\mathbf1.}
\tag{32}
\]

The original skew-symmetry formula makes this fourth-pole component exactly fixed by exchange of the two grade-two inputs: every potential higher translation correction has negative output grade and vanishes. Hence
\[
n\mathcal K_3\bmod2R
\in\widehat H^0(C_2,R)=R/2R
\tag{33}
\]
is the norm obstruction of this specified physical collision homotopy. Its image under \(a\mapsto a/2\) is the same value (11). The bilinear product can therefore have an integral nullhomotopy while the weighted quadratic half of its physical cap is still nonzero.

On the existing even grade-two seed, changing \(\tau\) by a primal \(s_0\) changes its weighted cap by
\[
n\bigl(2B(\tau,s_0)+B(s_0,s_0)\bigr)\in2R.
\]
This proves invariance under those actual lift changes. It does not establish an operation on every one-marked Ward row. In fact uncorrected full mixed-sphere scalar invariance is false: the [actual two-creator boundary witness](mixed-characteristic-ward-relation.md#the-physical-gram-factor-and-the-literal-dual-boundary) has \(e_2(R_0)=-3\), while \(\operatorname{Tr}(CR_0)\) is even, with the original critical dual legs retained. A coherent selected or derived correction must carry this nonzero quadratic boundary value; setting every such value to zero is not an available next lemma.

## Physical normalization and remaining comparison

The original primal/bounded-dual inclusion, its transpose, and both opposite-point stress currents remain part of the construction. The companion records the literal adjoint of (5); it does not replace the physical form by scalar coefficient duality. Both raw torus legs retain
\[
P(q)P(-q),
\]
and the true two-critical-leg source retains reflection center \(2n\). The Gram differential is still \(12n\). None of these data is changed by the coefficient target (17).

The trace-cone descent in (12)–(18) is distinct from physical half-cap descent. The [residual two-marked extension](residual-two-marked-extension.md) retains the original relative cap using a deeper regular/primary tail: at the stated dyadic precision, only polar modes on \(L_e\) become divisible by four; negative creation modes generate a tail that is kept in the quotient construction. Opposite adjunction then makes its cap integral. An integral cap change can still be odd, so that result alone does not make the weighted half-cap integral. The quadratic comparison requires the additional factor two, with the same quotient and the same maps (15).

The scalar integers \(n,D,d\) permit ordinary integer parity calculations. General row coefficients need not lie in \(\mathbb F_2\), and no residue-field Frobenius is replaced by the identity. The [new refined primal theorem](mixed-characteristic-ward-relation.md#a-quadratic-law-on-the-finite-primal-carrier) controls all primal state-current rows, their cross terms, and the added \(G\)-rows on its specified simultaneous refinement, including ramification. It does not include the literal-dual creator boundary above. Its primal quadratic law and the present physical dual/module function are not identified across an order change without carrying the original dual conductor and source maps.

The remaining task is now more specific. A suitable holomorphic selected or derived quadratic comparison must control the actual residual class (20) while retaining the nonzero mixed-boundary correction just described, the primal norm contribution, and every dual and endpoint contact. It must not impose the disproved uncorrected scalar invariance on the full mixed sphere source. Cofinite reduction, equality of the selected endpoint maps, and the existence of the bilinear nullhomotopy do not by themselves supply that coherent correction. The construction identifies the precise degree-one class that it must control.
