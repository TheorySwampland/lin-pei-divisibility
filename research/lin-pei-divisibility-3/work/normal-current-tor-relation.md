# An actual normal relation in the original ideal-current source

Fourteenth-batch research, 2026-10-28. Applying the actual four-mark outgoing stress current to the selected divided stress gives an explicit relation for \(\alpha z^2\eta_A\) over the full two-variable Artin base. It has a genuine degree-one current primitive, without division by the normal parameter. Its remaining terms are a whole left-component orbit return, an antisymmetric orbit return, and a lower divided-stress term. The original \(L_e\) lift also has a specified vacuum contact.

The accepted split Tor edge lifts this relation to a degree-two chain in the original derived current cone. Thus the normal problem is reduced to a named aggregate return, rather than being decided from its boundary specialization. No vanishing of that return or its original trace is proved.

These are author derivations awaiting independent review. The [entry](../ENTRY.md) was read fully. Inputs are the actual vector field and four marked coordinates in [separating-current-jet.md](separating-current-jet.md), the original [current Tor edge and ideal-current criterion](current-image-tor.md), and the [Cartan chains](smoothing-cartan-homotopy.md). Their unchanged calculations are not re-audited. The companion [normal bar return](normal-bar-return.md) retains the full current-cube correction.

## The actual current and coefficient domain

Work first over
\[
\mathcal A=k[\alpha,z]/(\alpha^3,z^3),\qquad \operatorname{char}k=3.
\]
The algebraic formulas also hold over \(R/3R\) before residue-field reduction. Use the original family
\[
y^2=(x^3-x)(1+ts^2x-s^4x^2),
\qquad
t=\alpha,\qquad s^2=z^2(1-\alpha^2)
\tag{1}
\]
at this precision. The three left marks are \(x=0,1,-1\), with coordinate \(y\). The fourth mark is \(X=q\), with coordinate \(v\), where
\[
q^2-tq-1=0,\qquad q\equiv1,\qquad
r=t-q,\qquad d=1-tq,\qquad \Delta=1+t^2.
\tag{2}
\]
Here \(q\) denotes this branch root, not the separating parameter.

Let \(M=S^{\otimes4}\), retain the full conformal ideal \(I_{\rm Vir}\), and use
\[
L=M+\tfrac13I_{\rm Vir},\qquad E=L/M.
\tag{3}
\]
Every other insertion state and current channel remains available. Write
\[
m=\eta_{\omega_+}=[\omega_+/3],\qquad
\eta_{A_+}=[L_{-2}^{(+)2}v_{\rm vac}/3],
\tag{4}
\]
with vacua in the other slots. For a left mark \(i\), the notation \(\omega_i m\) means the actual tensor having \(\omega\) at \(i\), \(\omega/3\) at \(+\), and vacua elsewhere. It is an element of the single-dual-leg hull (3).

The accepted vertical field is
\[
V=\frac{s^2x-r}{y}D_F.
\tag{5}
\]
Choose the outgoing-current sign \(J_V\) so that its local insertion action is the Laurent coefficient of \(V\) against the original Virasoro modes. Thus its action on the four vacua has the accepted coefficients
\[
a_i=r+(rt-1)s^2i\quad(i=0,1,-1),\qquad
a_+=-\frac{s^2d^2}{q}.
\tag{6}
\]
If the opposite overall convention is used for outgoing stress currents, replace \(J_V\) by its negative. All formulas below fix the convention by (6).

## The complete local action on the selected leg

At the fourth mark the original local curve equation and field are
\[
v^2=X(1+tX-X^2),\qquad
V(v)=s^2\frac{(X-r)(1-tX)}{v}.
\tag{7}
\]
The full two-variable construction justifies this expression at this smooth marked chart; no cancellation at the node is inferred by setting \(s^4/X^2\) to zero there.

Put \(X=q+\delta\). Direct expansion gives
\[
v^2=d\delta+t\delta^2-\delta^3,\qquad
\delta=\frac{v^2}{d}-\frac{t v^4}{d^3}+O(v^6).
\tag{8}
\]
For \(f(X)=(X-r)(1-tX)\),
\[
f(q)=-d^2/q,\qquad f'(q)=\Delta,\qquad
f(q+\delta)=f(q)+\Delta\delta-t\delta^2.
\]
Consequently
\[
\boxed{
V(v)=\frac{a_+}{v}+b_+v+c_+v^3+O(v^5),
\quad
b_+=\frac{s^2\Delta}{d},
\quad
c_+=-\frac{s^2t(\Delta+d)}{d^3}.
}
\tag{9}
\]

There is no constant or quadratic term in this branch coordinate. On the actual divided stress,
\[
L_{-2}(\omega/3)=A/3,\qquad
L_0(\omega/3)=2\omega/3,\qquad
L_2(\omega/3)=4n\mathbf1.
\tag{10}
\]
Every higher positive mode kills it. At the other marks, only the simple-pole coefficient acts on the vacuum. Hence the full relative coefficient is
\[
\boxed{
\rho(J_V)m
=\sum_{i=0,1,-1}a_i\,\omega_i m
-\frac{s^2d^2}{q}\eta_{A_+}
+\frac{2s^2\Delta}{d}\,m
\quad\text{in }E.
}
\tag{11}
\]
This is the current acting on \(m\), not the vacuum current row multiplied by an assumed coinvariant-algebra product.

Its actual lift to \(L/3L\) has the additional scalar
\[
4n c_+\mathbf1^{\otimes4}.
\tag{12}
\]
This term is absent from (11) because \(E\) quotients the primal module, not because the scalar is zero.

## An explicit primitive for the normal difference

Use the actual absolute-bar convention
\[
d([J]x)=-\rho(J)x
\tag{13}
\]
for an outgoing current of zero augmentation. Keep coefficients in the leftmost coefficient factor of that resolution; they are not silently moved into a bar slot.

Set
\[
u=d^2/q\in\mathcal A^\times,\qquad
\lambda=\alpha/u,\qquad h=s^2u,\qquad b=b_+,\qquad
x_i=\omega_i m.
\tag{14}
\]
The coefficient balancing in the absolute bar must be explicit. For a scalar \(a\in\mathcal A\), regarded as a scalar element of the actual envelope,
\[
d([a]x)=a[]x-[]ax.
\tag{14a}
\]
Define the actual degree-one chain
\[
\boxed{
\mathcal H
=\lambda[J_V]m-\sum_i\lambda[a_i]x_i
+\lambda[h]\eta_{A_+}-2\lambda[b]m.
}
\tag{14b}
\]
The first term acts with module coefficients in (11). The remaining scalar-bar terms move those coefficients to the leftmost factor using (14a); they are retained coefficient homotopies, not extra outgoing-current equations. Directly applying the bar differential gives
\[
d\mathcal H
=\alpha s^2\eta_{A_+}
-\frac{\alpha}{u}\sum_i a_i\omega_i m
-\frac{2\alpha s^2\Delta}{ud}\,m.
\tag{15}
\]
Only the unit \(u\) has been inverted.

The finite coefficients simplify exactly:
\[
q=1-\alpha-\alpha^2,\quad
r=-1-\alpha+\alpha^2,\quad
d=1-\alpha+\alpha^2,\quad
u=1-\alpha.
\tag{16}
\]
Let
\[
\Omega=\omega_0+\omega_1+\omega_{-1},
\qquad
\Xi=\omega_1-\omega_{-1},
\qquad
c(\alpha)=-\alpha+\alpha^2.
\]
Then the three coefficients in (15) satisfy
\[
\frac{\alpha r}{u}=c(\alpha),\qquad
\frac{\alpha(rt-1)s^2}{u}=c(\alpha)z^2,\qquad
\frac{2\alpha s^2\Delta}{ud}=c(\alpha)z^2.
\tag{17}
\]
Also \(\alpha s^2=\alpha z^2\). Thus the exact chain relation is
\[
\boxed{
d\mathcal H
=\alpha z^2\eta_{A_+}-\mathcal R_{\rm norm},
\qquad
\mathcal R_{\rm norm}
=c(\alpha)\bigl(\Omega m+z^2\Xi m+z^2m\bigr).
}
\tag{18}
\]

This constructs a genuine normal primitive for the **difference**. It does not construct a primitive for \(\alpha z^2\eta_{A_+}\) alone. The term \(\Omega m\) is a whole orbit return, with no factor \(z^2\). Its vanishing after setting \(z=0\) in a boundary observation is insufficient to remove it in (18).

The relation also has a direct representative in the original integral free current resolution used by the Tor-edge theorem. Choose its degree-one generator for the actual integral lift of \(J_V\), with differential \(-J_V\), and put \(\mathcal H_{\rm orig}=[J_V](\lambda m)\). Its degree-zero coefficient module is the original \(E\), so its endpoint is exactly (18) with the displayed coefficients acting on those states. Equations (14a)–(14b) give the required balancing when that endpoint is written in the absolute bar model. This use of an actual current lift does not declare an ordinary reduced-envelope comparison to be an equivalence.

In the intrinsic \(L/3L\) lift, (9) and (16) give
\[
c_+=z^2(\alpha+\alpha^2),\qquad
\frac{4n\alpha}{u}c_+=n\alpha^2z^2.
\tag{19}
\]
With the sign (13), a lift of (14b) retaining also the scalar-bar term \(-4n\lambda[c_+]\mathbf1^{\otimes4}\) has differential (18) plus \(-n\alpha^2z^2\mathbf1^{\otimes4}\). That added lift term is primal and maps to zero in the relative complex. The selected coefficient and every other coefficient of the finite Artin base remain distinct; the vacuum contact is recorded even though it lies one elliptic degree above \(\alpha z^2\).

## The original ideal-current and Tor images

The coefficient boundary \(\theta:E\to M/3M\) is current-linear and takes
\[
m\longmapsto\omega_+,\qquad
\eta_{A_+}\longmapsto A_+.
\]
Applying it to (18) gives an actual ideal-current relation with coefficients in \(I_{\rm Vir}\):
\[
\alpha z^2A_+
\equiv
c(\alpha)\bigl(\Omega\omega_+
+z^2\Xi\omega_+
+z^2\omega_+\bigr)
\pmod{\mathfrak l I_{\rm Vir}}.
\tag{20}
\]
It has not replaced \(\mathfrak l I_{\rm Vir}\) by \(\mathfrak l M\), nor used a finite vacuum-block test.

Let \(\jmath_{\rm Tor}:C_E[1]\to D/3D\) be the accepted original Tor-edge chain map, with the original cone differential. Since the shift changes the sign of the differential, (18) gives the explicit degree-two chain
\[
\boxed{
d_D(-\jmath_{\rm Tor}\mathcal H_{\rm orig})
=\jmath_{\rm Tor}(\alpha z^2\eta_{A_+})-\jmath_{\rm Tor}(\mathcal R_{\rm norm}).
}
\tag{21}
\]
This is a genuine relation in the original derived current cone. The split-edge theorem is used only to preserve its source, not to decide whether either side vanishes. Conormal and higher-current terms remain in that cone.

## The actual current-cube comparison

The companion fixes the inherited Ward-minus Cartan convention. Relative to the explicitly plus-residue \(J_V\) above,
\[
j=-\frac{d(\alpha)}{r(\alpha+z^2)}J_V.
\tag{22}
\]
This sign is retained from the actual Ward overlap, rather than being chosen from a vacuum zero row.

Put \(\varepsilon=z^2\), let \(v_{\rm vac}\) be the four-fold vacuum, and write
\[
P=\sum_{i=0,1,-1}L_{-2}^{(i)},\qquad
Q=L_{-2}^{(0)}-L_{-2}^{(-1)},\qquad
R_+=L_{-2}^{(+)},\qquad \Omega=P v_{\rm vac}.
\]
The complete original marked-mode expansion is
\[
\boxed{
j^2v_{\rm vac}
=(1+\alpha)P^2v_{\rm vac}
+\varepsilon\left[
(1+\alpha+\alpha^2)PQv_{\rm vac}
-(1-\alpha)PR_+v_{\rm vac}
+q\,\Omega\right].
}
\tag{23}
\]
The last term is the actual \(L_0\) return. The right-bearing term is \(-z^2(1-\alpha)\Omega m\) after taking its relative coefficient. Two right creations would cost \(z^4\), so there is no right \(A_+\) term in (23) at this normal order. In particular, (23) cannot be substituted for the unmultiplied orbit return in (18) by canceling a factor \(z^2\).

The same full calculation gives
\[
j^3v_{\rm vac}=-(C_0+C_1+C_{-1}),\qquad
C_i=(L_{-2}^{(i)})^3v_{\rm vac}.
\tag{24}
\]
All \(\alpha\)- and normal terms cancel, including those coming from \(L_0\). The current action on the actual relative coefficient consequently gives the genuine degree-one boundary
\[
\boxed{
d\bigl([j]\eta_{j^2v_{\rm vac}}\bigr)
=\eta_{C_0}+\eta_{C_1}+\eta_{C_{-1}}.
}
\tag{25}
\]
No cofinite quotient is used in this equality. It kills the displayed whole left orbit with its original vacuum coefficients; it does not kill an individual restricted state or the right \(\eta_{A_+}\).

The original degree-two bar bridge remains
\[
d([j|j^2]q_0)
=-[j^3]q_0+[j]\eta_{j^2v_{\rm vac}},
\qquad q_0=[v_{\rm vac}/3]\in(\tfrac13M)/M.
\tag{26}
\]
The second term is retained. The companion gives the scalar-slot homotopies required when (23) is inserted into (26); a coefficient in the insertion slot is not silently moved into the leftmost bar factor.

In particular, (25) has the vacuum at the fourth mark. Replacing that coefficient by \(Te\), or applying a partial physical cap, requires an actual coefficient/current map. A boundary for (25) is not automatically a boundary for the complete divided branch return observed elsewhere.

## The actual marked and canonical normal comparison

The state \(A_+\) in (18) is in the original fourth marked coordinate \(v\). The [actual two-point mark isomorphism](normal-horizontal-current-comparison.md#actual-transport-of-the-selected-right-mark) sends the normalization node label to the fourth-mark column
\[
\eta_{\widehat A}=d^4\eta_{A_+}-d^2(q+t)m,
\tag{27}
\]
with its primal vacuum corrections retained in the unquotiented cone. Combining this marked extension with (18), without canceling the normal parameter, gives
\[
\boxed{
\alpha z^2\eta_{\widehat A}
=-(\alpha+\alpha^2)
\bigl(\Omega m+z^2\Xi m-z^2m\bigr)
}
\tag{28}
\]
in the original relative current \(H_0\).

There is now a further actual coefficient comparison with the canonical horizontal column. Use the fixed [two-variable Ward lift \(H_\alpha\)](separating-current-jet.md#an-actual-two-variable-ward-lift), with its original phase and marked coordinates, and the raw \(\delta^2v_{\rm vac}\) representative of \(h_2\). The [new fixed-\(H_\alpha\) coefficient table and raw calculation](normal-horizontal-current-comparison.md#the-canonical-horizontal-column-with-every-mark-retained) retain every left-mark, cross-mark, and lower-weight term. Define the left return
\[
\boxed{
L_{\rm ret}
=\eta_{A_1}+\eta_{A_{-1}}
+\eta_{\omega_1\omega_{-1}}
-\eta_{\omega_1}+\eta_{\omega_{-1}}.
}
\tag{29}
\]
Here \(\eta_{\omega_1\omega_{-1}}\) is the actual tensor coefficient divided once by three, with vacua in the other slots; it is not a product imposed on current homology. The symbol \(L_{\rm ret}\) denotes the return called \(L\) in the supplied canonical formula, and is distinct from the bounded lattice \(L\) in (3). All \(\eta\)-classes lie in the original orbit-sum module \(E\).

With \(\Xi m=(\omega_1-\omega_{-1})m\), that raw marked computation gives
\[
\boxed{
\eta_{h_2}
=(1+\alpha)L_{\rm ret}
-(1-\alpha^2)\Xi m
+q\,\eta_{A_+}-d\,m
\pmod{\text{positive normal order}}.
}
\tag{30}
\]
This is a coefficient/current comparison using the fixed actual Ward lift, not an equality inferred from evaluated traces. Its original Ward homotopies and any primal vacuum contacts remain in the unquotiented current cone.

Multiplication by \(\alpha z^2\) removes the omitted positive-normal terms because \(z^3=0\). Using the same \(q,d\) as (16) and the actual mark map (27), the comparison becomes
\[
\boxed{
\alpha z^2\eta_{h_2}
=\alpha z^2\eta_{\widehat A}
+(\alpha+\alpha^2)z^2L_{\rm ret}
-\alpha z^2\Xi m-\alpha^2z^2m.
}
\tag{31}
\]
Thus the local identification of the canonical normal column has now been supplied with all of its returns. Substituting the genuine current relation (28) yields
\[
\boxed{
\begin{aligned}
\alpha z^2\eta_{h_2}
={}&-(\alpha+\alpha^2)\Omega m\\
&+(\alpha-\alpha^2)z^2\Xi m\\
&+(\alpha+\alpha^2)z^2L_{\rm ret}
+\alpha z^2m
\end{aligned}
}
\tag{32}
\]
in the original relative current \(H_0\). No \(z^2\), conductor, orbit term, or lower-state term has been canceled.

The remaining selected step is annihilation of the original trace of the **whole right side of (32)**, through the actual current and physical comparison. Setting the orbit row to zero only on the normalization boundary, evaluating just the fourth-mark term, or dropping \(L_{\rm ret}\) would change the canonical source. The full holomorphic witness must act on the complete return with its conductor and period correction retained.

The lifted current-cube correction \([j]\eta_{j^2v}\), the divided horizontal connecting cycle, scalar-slot homotopies, and conormal/higher-Tor fibers remain. Neither (30) nor (32) declares those chains zero. The companion retains their different chain degrees and the original coefficient domain.

No primitive for the complete canonical normal class, zero original trace of the full right side of (32), or scalar genus-two extension has been established here.
