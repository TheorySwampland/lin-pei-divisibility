# Separating coordinate return and the wild normal jet

Twelfth-batch author derivation, 2026-10-28; awaiting independent review. The genuine coordinate coefficients \(A_2,A_3\) have complete sewing Ward identities in which their original interlayer adjoints cancel against adjacent sewing channels and the same-order negative descendants. The cancellation uses the original physical propagator, with all original graded channels retained.

On the accepted characteristic-three wild family, the second normal thickening is much smaller: modulo \(s^3\), only the ordinary \(L_2\) bridge can occur. The opposite terms accompanying \(A_2\) and \(A_3\) start at \(s^4\) and \(s^6\). The genuine elliptic-modulus displacement is represented by \(-s^2[\mathbf1\otimes\omega]\); its first elliptic jet is
\[
\boxed{\alpha z^2[\mathbf1\otimes L_{-2}^2\mathbf1].}
\tag{1}
\]
Its original evaluator is \(2na_n^2\alpha z^2\), the actual wild overlap coefficient. A specific \(3\)-torsion boundary, \([\omega/3]\), explains how the ordinary coordinate bridge can disappear in a mixed-dual reduction while its original primal current remains. This identifies an aggregate comparison that must be retained; it does not construct the missing scalar genus-two extension.

The [entry](../ENTRY.md) was read in full. Accepted inputs are the [full integral coordinate action](integral-coordinate-action.md), the [original coordinate/interlayer maps](jantzen-coordinate-interaction.md), the [literal separating source](genus-two-separating-source.md), the [actual wild family](global-genus-two-arithmetic.md), and the [fixed elliptic Ward lift](selected-supersingular-jet.md). No perfect physical seed, layerwise physical cap, or full smoothing theorem is assumed.

## Plumbing normalization

Let \(S=\bigoplus_{h\ge0}S_h\) be the actual integral seed over the arithmetic DVR \(R\), with fraction field \(K\), normalized invariant form \(B\), and \(L_m^\dagger=L_{-m}\). Write
\[
\mathsf C_h=\sum_i e_{h,i}\otimes e_{h,i}^{\vee}
\in (V_K)_h\otimes_K(V_K)_h,
\qquad B(e_{h,i},e_{h,j}^{\vee})=\delta_{ij}.
\tag{2}
\]
This is the original coevaluation. It belongs to the mixed lattice \(S_h\otimes S_h^\#\), but need not belong to \(S_h\otimes S_h\).

Use the actual node equation and finite unshifted propagator
\[
xy=q,\qquad
\Delta_N(q)=\sum_{h=0}^Nq^h\mathsf C_h
\pmod{q^{N+1}}.
\tag{3}
\]
The normalization is \(q^{L_0}\), as in the sewing definition in [Gui, *Convergence of Sewing Conformal Blocks*, introduction](https://binguimath.github.io/Files/2020_Sewing.pdf), with local coordinates whose product is \(q\). No negative vacuum power of the nilpotent parameter is introduced. Hodge-frame changes are tracked separately below.

For any actual operator \(T:(V_K)_{h+d}\to(V_K)_h\), physical adjunction gives
\[
\boxed{
(T\otimes1)\mathsf C_{h+d}
=(1\otimes T^\dagger)\mathsf C_h.
}
\tag{4}
\]
In particular,
\[
\boxed{
(L_m\otimes1-q^m1\otimes L_{-m})\Delta_N(q)=0
\quad(m>0).
}
\tag{5}
\]
This is also the geometric sign: \(x^{m+1}\partial_x\) becomes \(-q^m y^{1-m}\partial_y\) under \(xy=q\). Every identity is interpreted modulo \(q^{N+1}\). The weight shifts make all sums finite; no intermediate original graded channel is deleted by an independent cutoff.

The genuine left coordinate \(f_a(x)=x+ax^3\) has the following coupled change at fixed \(q\):
\[
\boxed{
x'=x(1+ax^2),\qquad
y'=\frac{y}{1+ax^2},\qquad x'y'=q.
}
\tag{6}
\]
This is an integral automorphism of the formal node ring. On the punctured right chart it is
\[
y'=\frac{y}{1+aq^2y^{-2}}
=y-aq^2y^{-1}+a^2q^4y^{-3}-a^3q^6y^{-5}+\cdots.
\tag{7}
\]
Keeping \(y\) fixed instead would give \(x'y=q(1+ax^2)\), which is not a change of the base smoothing parameter alone.

## The actual opposite operator

Put
\[
P=L_2,\qquad M=L_{-2},\qquad M_4=L_{-4},\qquad M_6=L_{-6}.
\]
The actual positive coefficients and their integral numerator adjoints are
\[
\begin{aligned}
A_2&=\frac{L_2^2-3L_4}{2},
&Z_2&=2A_2^\dagger=M^2-3M_4,\\
A_3&=\frac{L_2^3-9L_4L_2+30L_6}{6},
&Z_3&=6A_3^\dagger=M^3-9MM_4+30M_6.
\end{aligned}
\tag{8}
\]
Thus
\[
U(f_a)=1+aP+a^2A_2+a^3A_3+\cdots.
\]
Define its transfer across the physical propagator coefficientwise by
\[
\Theta_q(U(f_a))
=1+aq^2M+a^2q^4\frac{Z_2}{2}
+a^3q^6\frac{Z_3}{6}+\cdots.
\tag{9}
\]
This definition uses no inverse of the nilpotent \(q\). The notation \(q^{L_0}U(f_a)^\dagger q^{-L_0}\), when used in a generic Laurent ring, is only a mnemonic for (9).

The right Ward operator for (7) is
\[
V_a(q)=\Theta_q(U(f_a))^{-1}.
\tag{10}
\]
Its inverse exists as a finite \(q\)-nilpotent expression. Direct inversion, retaining operator order, gives
\[
\begin{aligned}
V_a(q)&=1-aq^2M+a^2q^4R_2+a^3q^6R_3+\cdots,\\
R_2&=\frac{M^2+3M_4}{2},\\
R_3&=-\frac{M^3+9MM_4+12M_6}{6}.
\end{aligned}
\tag{11}
\]
Here \([M,M_4]=2M_6\). Omitting that commutator changes the cubic contact. Equations (9)–(11) are statements in the generic physical state module; they do not assert that the negative divided coefficients preserve the original primal seed.

Physical adjunction (4) proves the exact aggregate identity
\[
\boxed{(U(f_a)\otimes V_a(q))\Delta_N(q)=\Delta_N(q).}
\tag{12}
\]
It contains the central charge through the original modes and form. No independent central scalar is added to this fixed-coordinate state identity.

## Complete quadratic and cubic return

The order-\(a^2\) and order-\(a^3\) parts of (12) are
\[
\boxed{
\left(A_2\otimes1-q^2P\otimes M+q^4\,1\otimes R_2\right)\Delta_N(q)=0,
}
\tag{13}
\]
and
\[
\boxed{
\left(A_3\otimes1-q^2A_2\otimes M
+q^4P\otimes R_2+q^6\,1\otimes R_3\right)\Delta_N(q)=0.
}
\tag{14}
\]
The original interlayer map is present literally:
\[
(A_p\otimes1)\mathsf C_{h+2p}
=\frac1{p!}(1\otimes Z_p)\mathsf C_h,
\qquad p=2,3.
\tag{15}
\]
It is not a diagonal action on one perfect Gram layer. The depth normalization of (15) is the original interlayer adjunction in [jantzen-coordinate-interaction.md](jantzen-coordinate-interaction.md#the-lowering-map-is-paired-with-an-actual-central-creation-map).

For a fixed normal degree \(H\), equation (13) says
\[
(A_2\otimes1)\mathsf C_H
-(P\otimes M)\mathsf C_{H-2}
+(1\otimes R_2)\mathsf C_{H-4}=0.
\tag{16}
\]
All three terms land in \((V_K)_{H-4}\otimes(V_K)_H\). The cubic equation analogously uses the four complete channels \(H,H-2,H-4,H-6\). Thus the cancellation is across original sewing channels, not an assertion about independent layer caps.

At the first nonzero normal degree, the full vacuum-contact equations are particularly explicit:
\[
\frac{Z_2\mathbf1}{2}-M^2\mathbf1+R_2\mathbf1=0,
\tag{17}
\]
and
\[
\frac{Z_3\mathbf1}{6}
-M\frac{Z_2\mathbf1}{2}
+R_2M\mathbf1+R_3\mathbf1=0.
\tag{18}
\]
In (18), the \(M_6\) contact is needed together with the noncommuting \(M,M_4\) products. These formulas follow from the full coevaluation even if the corresponding grades contain many non-Virasoro states: (4) performs their complete contraction before giving the displayed stress state.

For an explicit scalar cancellation, put \(x=c/2\) and contract (17) with the original primal functional \(B(L_{-2}^2\mathbf1,-)\). The three terms are
\[
\boxed{x(x-5)-2x(x+4)+x(x+13)=0.}
\tag{19}
\]
The first and last terms can have smaller ramified valuation than the middle term; their cancellation is retained. More generally, any two original component evaluators, wherever their generic physical contractions are defined, annihilate (16) and its cubic counterpart. This proves coordinate cancellation of the aggregate scalar. It does not prove integrality of its unchanged sewing coefficient.

Multiplication by \(p!\) clears the displayed negative-coordinate denominators. At a DVR above \(p\), their possible loss is \(v_\pi(p)\). A positive power of \(q\) does not clear a vertical denominator in the flat algebra \(R[q]/(q^{N+1})\). It can only make a term vanish when its normal degree exceeds \(N\).

## Normal order on the actual wild family

Now use the accepted characteristic-three family
\[
y^2=(x^3-x)(1+ts^2x-s^4x^2)
\]
and its actual node coordinates
\[
u=x/y,\qquad v=sy/x,\qquad uv=s,\qquad 1/x=u^2R,
\]
where
\[
R^3=(1-u^4R^2)(R^2+tv^2R-v^4),\qquad R(0,0)=1.
\tag{20}
\]
The overlap from the primed family to the old family is
\[
\begin{gathered}
C=1+ts^2-s^4,\qquad
s'=sC^{-1/4},\qquad t'=(t+s^2)C^{-1/2},\\
x_{\rm old}=x_{\rm new}+1,\qquad
y_{\rm old}=C^{1/2}y_{\rm new}.
\end{gathered}
\tag{21}
\]
The corresponding two node coordinates transform together:
\[
\boxed{
u_{\rm old}=C^{-1/2}u(1+u^2R),\qquad
v_{\rm old}=\frac{C^{3/4}v}{1+u^2R}.
}
\tag{22}
\]
Their product is \(s\), while \(uv=s'\) in the primed chart. Modulo \(s^3\), in characteristic three,
\[
s'=s,\qquad t'=t+(1+t^2)s^2.
\tag{23}
\]

At the left boundary, \(R_0=R(u,0)\) obeys \(R_0=1-u^4R_0^2\). Hence the actual boundary coordinate is
\[
f_0(u)=u(1+u^2R_0)=u+u^3-u^7+\cdots.
\tag{24}
\]
It is not exactly the polynomial coordinate \(u+u^3\) in all weights. On the state window relevant to \(s^3=0\), however, only its cubic jet acts nontrivially:
\[
U(f_0)|_{V_{\le2}}=1+L_2.
\tag{25}
\]
Every higher positive mode kills this window. The \(s^2\)-dependent scaling and positive-jet corrections in (22) kill the vacuum and multiply positive-weight sewing terms into order at least \(s^3\).

Accordingly the entire fixed-node bridge at normal degree two is
\[
\boxed{
(L_2\otimes1)\mathsf C_2-\mathbf1\otimes\omega=0.
}
\tag{26}
\]
The original weight-one channel remains in \(\Delta_2\); it contributes no term to (26), since \(L_2V_1=0\). No residual module channel is removed to obtain this identity.

The opposite factors associated to \(A_2\) and \(A_3\) have degrees \(s^4\) and \(s^6\). They vanish in this Artin jet. Even at normal degree six, the actual coordinate (24) would add its \(-L_6\) jet to the polynomial-coordinate cubic coefficient. Nothing in the calculation permits a higher normal term, a divided coefficient, or a change of state weight to lower its power of \(s\).

## Right elliptic mark and its coordinate contact

On the right punctured component set \(U=-s^2x\), \(V=v\). Modulo \(s^3\) its equation is exactly
\[
E_t:\quad V^2=U^3+tU^2-U.
\tag{27}
\]
The overlap (21) becomes
\[
\boxed{
U_{\rm old}=(1-ts^2)U-s^2,\qquad
V_{\rm old}=V+s^2V/U.
}
\tag{28}
\]
Equivalently, if \(R_t(v)=R(0,v)\), then
\[
R_t(v)=1+tv^2-(1+t^2)v^4+\cdots,
\qquad
v_{\rm old}=v-s^2\frac{R_t(v)}v.
\tag{29}
\]
The full Laurent vector in this mark is
\[
-\frac{R_t(v)}v=-v^{-1}-tv+(1+t^2)v^3+\cdots.
\tag{30}
\]
Thus its state operation includes \(-L_{-2}-tL_0+(1+t^2)L_2+\cdots\), not only the negative mode.

The node is the two-torsion point \((U,V)=(0,0)\). Translate it to the elliptic origin by
\[
x_{\rm ell}=-1/U,\qquad y_{\rm ell}=V/U^2.
\]
The accepted elliptic marked coordinate is
\[
\zeta=-x_{\rm ell}/y_{\rm ell}=U/V
=h_t(v)=-v/R_t(v)=-v+tv^3+\cdots.
\tag{31}
\]
This change must also be paired across the node. Its linear coefficient changes the tangent plumbing parameter from \(s\) to \(-s\); it sends the entire propagator to \(\Delta_N(-s)\), including the weight-one sign. Its nonlinear cubic coefficient contributes, at normal order two,
\[
-t(1\otimes L_2)\mathsf C_2=-t\,\omega\otimes\mathbf1.
\]
The opposite negative bridge contributes \(+t\,\omega\otimes\mathbf1\). Hence
\[
\boxed{-t\,\omega\otimes\mathbf1+t\,\omega\otimes\mathbf1=0.}
\tag{32}
\]
This cancellation occurs before evaluating either component. The original stress law confirms the vacuum contact:
\[
U(h_t)\omega=\omega-\frac c2t\mathbf1,
\qquad
U(h_t)\left(\frac\omega{12}\right)
=\frac\omega{12}-nt\mathbf1.
\tag{33}
\]
Thus a vacuum term on the original bounded dual is not discarded merely because the primal coefficient \(c/2\) is zero after reduction.

## The genuine elliptic-modulus column

Using (28) in (31) gives the exact first-normal-order marked-coordinate change
\[
\boxed{
\zeta_{\rm old}
=\zeta-s^2(x_{\rm ell}+t)\zeta
\pmod{s^3}.
}
\tag{34}
\]
Put \(\Delta(t)=1+t^2\). The accepted meromorphic lift of \(\partial_t\) has, in characteristic three,
\[
H(\zeta)=\frac{(x_{\rm ell}+t)\zeta}{\Delta(t)},
\qquad
N(t)=-\sum_m[\zeta^{m+1}]H(\zeta)L_m.
\tag{35}
\]
Therefore (34) is \(\zeta_{\rm old}=\zeta-s^2\Delta H(\zeta)\), and its right Ward operation is \(1+s^2\Delta N(t)\). This is the actual lift for the base displacement \(t'-t=\Delta s^2\), not an unrelated positive-coordinate ansatz.

For completeness, the local elliptic equation gives
\[
x_{\rm ell}
=\zeta^{-2}-t+\zeta^2+t\zeta^4+(t^2-1)\zeta^6+\cdots.
\]
Thus the same-order descendant terms are
\[
\boxed{
\Delta N(t)
=-L_{-2}-L_2-tL_4+(1-t^2)L_6+\cdots.
}
\tag{36}
\]
They agree with the [fixed elliptic lift](selected-supersingular-jet.md#a-fixed-meromorphic-ward-lift). On the vacuum, all displayed and omitted positive modes vanish. On every positive-weight channel of the propagator, the extra \(s^2\) puts their contribution in order at least \(s^3\). This accounts for the complete series at the present normal precision.

The scalar phase of the accepted Hodge gauge is zero modulo three. Consequently the actual modulus column on the two boundary vacua is
\[
\boxed{
s^2\Delta(1\otimes\delta_t)(\mathbf1\otimes\mathbf1)
=-s^2[\mathbf1\otimes\omega].
}
\tag{37}
\]
Here \(\delta_t\) is the actual elliptic Ward connection. The lower contact in (37) is retained even though its value at the supersingular fiber is zero.

There are two consistent ways to account for this column. As a Laurent coordinate compensation, its negative part is the right side of the paired identity (26). As a transport between the actual elliptic fibers \(t\) and \(t'\), it is the connection term (37). It must not be added once as a modulus term and then subtracted a second time as an independent coordinate term. The fixed-node Ward identity proves cancellation of the local coordinate change; it does not identify the scalar boundary values at the two different elliptic parameters.

After this distinction, the scalar base overlap is represented by the genuine modulus derivative. Its first elliptic jet is obtained from the actual source identity
\[
\delta_t\omega|_{t=0}=-A,\qquad A=L_{-2}^2\mathbf1.
\tag{38}
\]
Therefore the mixed term of (37) is \(+ts^2[\mathbf1\otimes A]\). This is an actual current column, not a derivative of a pointwise scalar zero.

In the accepted invariant Hodge frame and parameters,
\[
\rho=\Delta^{9n}\lambda^{12n},\qquad
\alpha=t/\sqrt\Delta,\qquad z=s/\Delta^{1/4},
\]
the overlap is \(\alpha'=\alpha+z^2\), \(z'=z\). On
\[
k[\alpha,z]/(\alpha^3,z^3)
\]
one has \(t=\alpha\) and \(ts^2=\alpha z^2\). The factor \(\Delta^{-9n}\) has zero ordinary derivative in characteristic three, and the Hodge transition \(C^{-9n}\) contributes no term of this normal order. Thus the current in (1) has exactly the original frame normalization.

The original elliptic evaluator gives
\[
\epsilon_0(\mathbf1)=a_n,\qquad
\epsilon_0(\omega)=0,\qquad
\epsilon_0(A)=-na_n.
\]
Its mixed value is consequently
\[
\boxed{
[\alpha z^2](gF-F)
=\epsilon_0\otimes\epsilon_0(\mathbf1\otimes A)
=-na_n^2=2na_n^2.
}
\tag{39}
\]
This matches the geometric boundary computation. Neither the coordinate identities (12)–(18) nor the vanishing of \(A_3\)'s opposite term modulo \(s^3\) makes (39) zero.

## The retained torsion channel of the ordinary bridge

There is a concrete arithmetic reason why (26) cannot be replaced by an equality of reduced primal operators before the original contraction. Use the accepted refinement \(\omega/12\in S_2^\#\). Then
\[
L_2S_2=B(\omega,S_2)\mathbf1\subset12R\mathbf1\subset3R\mathbf1,
\qquad
\omega/3\in S_2^\#.
\tag{40}
\]
Although the original generic contraction in (26) is \(\mathbf1\otimes\omega\), its image in \(S\otimes(S^\#/3S^\#)\) is zero, since \(\omega\in3S_2^\#\). The original primal class \(\bar\omega\in S_2/3S_2\) is a different object and is retained by the cofinite current source.

Write \(\mathfrak D_h=S_h^\#/S_h\). The exact integral sequence gives
\[
0\longrightarrow
\operatorname{Tor}_1^R(\mathfrak D_h,R/3R)
\longrightarrow S_h/3S_h
\longrightarrow S_h^\#/3S_h^\#.
\tag{41}
\]
Under the standard identification of this Tor with \(\mathfrak D_h[3]\), the actual bridge has representative
\[
\boxed{
[\omega/3]\in\mathfrak D_2[3]
\longmapsto\bar\omega\in S_2/3S_2.
}
\tag{42}
\]
For the active branch \(3\nmid n\), this class is nonzero: \(B(\omega,\omega)=12n\) is not divisible by \(9\), so \(\omega\) cannot belong to \(3S_2\) in an integral-pairing seed.

The fixed elliptic Ward lift preserves both the original primal lattice and its physical dual, since its actual mode adjoints are integral at three. It therefore acts on (41). Equation (38), with its integral lift, gives the precise derivative of (42):
\[
\boxed{
\delta_t[\omega/3]|_{t=0}=-[A/3]
\quad\text{in }\mathfrak D[3].
}
\tag{43}
\]
The boundary of \([A/3]\) is the original primal state \(\bar A\). This is the current carried by the mixed term (1), with the sign from (37). It is not recovered by discarding the Tor term in (41).

The ring in (41) is \(R/3R\), including when it is nonreduced. No replacement by one residue-field layer is made. At the scalar geometric stage one may then use the accepted residue-field evaluator and the fact that the original dimension is an integer; that is a separate comparison.

The calculation therefore gives an exact aggregate cancellation and an exact surviving comparison problem. The paired local coordinate Ward terms cancel with their original descendants and vacuum contacts. The wild family additionally moves the elliptic parameter, and its mixed current is \(\mathbf1\otimes A\), carried through the ordinary \(L_2\) bridge's torsion boundary. An integral scalar extension must account for that channel while retaining the original boundary evaluator. The higher divided coordinate coefficient \(A_3\) is absent from this finite normal jet and cannot be used to cancel it.
