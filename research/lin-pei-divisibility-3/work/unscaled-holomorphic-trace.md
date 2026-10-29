# The unscaled trace and the vacuum-mark seam

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. The [entry](../ENTRY.md) was reread in full. The intrinsic one-\(L_e\) witness chain, its complete period and cross-action corrections, and the same-sign branch observation are accepted inputs. This note does not repeat their \(\gamma\)-weighted boundary calculation.

There is a new unscaled relation on the actual marked source. The simple-pole part of the right-star rearrangement has a global current lift on the original four-mark elliptic curve. Its residue at the previously vacuum mark \(P_0\) is a unit. After inserting \(L_0u/12\), this gives an explicit coefficient-domain connecting row whose original rational trace is zero. It does not say that the separate vacuum-mark return is integral, or that its current class vanishes.

The companion [marked conductor Bockstein](marked-conductor-bockstein.md) supplies the precise trace-only certificate at the original clearing scalar. No such certificate for the complete holomorphic return has been obtained. This is the final bounded deliverable at Owner's quota stop.

## The original source and observation

Work over the original DVR \(R\) above three. In particular two and four are units. Retain
\[
e=\omega/12,\qquad I=I_\omega,\qquad L_e=S+I/12.
\]
Every occurrence of a divided state is in its stated original fractional lattice. The full holomorphic equality is
\[
\sum_su_s\circ v_s=\gamma\omega,\qquad 0\ne\gamma\in R.
\tag{1}
\]
Geometric \(\alpha_{\rm geom}\) is unrelated to \(\gamma\).

At the node \(O\) and branch marks \(P_0,P_+,P_-\), put
\[
M=S_O\otimes S_{P_0}\otimes S_{P_+}\otimes S_{P_-},\qquad
I_{\rm tot}=\sum_p S^{\otimes(p-1)}\otimes I\otimes S^{\otimes(4-p)},
\]
\[
L^{(1)}=M+I_{\rm tot}/12,\qquad
F=M/12,\qquad Q^{(1)}=F/L^{(1)}
 \simeq M/(12M+I_{\rm tot}).
\tag{2}
\]
Here \(M/12\) means the fractional module \((1/12)M\), not a coefficient quotient. The module \(L^{(1)}\) is the actual sum of all single-\(L_e\) insertion modules. It is larger than the source with the selected leg constrained to the node.

Use the original outgoing full-Hasse current algebra \(\mathfrak l\), its envelope \(U\), and a free right \(U\)-resolution \(P_\bullet\to R\). Write \(C(N)=P_\bullet\otimes_U N\). The exact coefficient sequence
\[
0\longrightarrow L^{(1)}\longrightarrow F\longrightarrow Q^{(1)}
\longrightarrow0
\tag{3}
\]
is termwise exact after applying this resolution. No \(R\)-flatness of \(U\), PBW theorem, or disappearance of higher current Tor is asserted.

The original multipoint trace, with its physical caps, coordinate factors, other elliptic vacuum and actual coefficient extraction, gives a rational functional
\[
\epsilon_K:H_0C(F)\longrightarrow K.
\]
At the retained one-selected-leg precision its restriction to \(L^{(1)}\) has values in \(3^{-1}R\); its restriction to \(M\) is integral. The original numerator is
\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad [a/3]\longmapsto a\bmod3R.
\tag{4}
\]
It is not multiplication by three inside \(K/R\).

## The right-star row has a unit simple pole

For homogeneous \(u,v\) of weights \(h,k\), let
\[
C(u,v)=u\circ v,\qquad
N(u,v)=u\star^-v
=\operatorname{Res}_z\frac{(1+z)^{h-1}}zY(u,z)v.
\]
The new finite calculation in [translated-witness-primitive.md](translated-witness-primitive.md) gives the literal inhomogeneous state identity
\[
(h+k+1-L_0)C(u,v)=hN(u,v).
\tag{5}
\]
The proof is \(j\binom hj=h\binom{h-1}{j-1}\), with every output-weight row retained. Thus this reindexing has not removed the original clearing scalar.

The relevant selected label is intrinsic:
\[
H_u=\frac{L_0u}{12}=\frac{h u}{12}\in L_e.
\tag{6}
\]
The corresponding mode calculation supplies an actual original-cut cyclic homotopy for the right-star/ordinary-star difference. Its remaining term is the branch OPE contact \([B_t,H_{u,0}]V_{-t}\). That contact can place the selected state at the branch rather than at the node; the exact module sum and quotient are retained in [holomorphic-return-certificate.md](holomorphic-return-certificate.md).

There is also a geometric realization of the simple-pole seam which makes the extra vacuum-mark return explicit.

## An explicit current on the original four-mark curve

On
\[
E_0:y^2=x^3-x,\qquad z=-x/y,\qquad \eta=\frac{dx}{2y},
\]
take
\[
\boxed{\theta_0=\frac{\eta}{z}=-\frac{dx}{2x}.}
\tag{7}
\]
Its only poles are the node \(O\) and \(P_0=(0,0)\), with
\[
\operatorname{Res}_O\theta_0=1,\qquad
\operatorname{Res}_{P_0}\theta_0=-1.
\tag{8}
\]
Indeed \(x\) has a double pole at \(O\) and a double zero at \(P_0\). This calculation is integral above three. At \(P_a=(a,0)\), \(a=\pm1\), in the actual branch coordinate \(w=y\),
\[
\theta_0=-\frac{w}{2a}\,dw+O(w^3)\,dw.
\tag{9}
\]
Thus the same differential is regular, and vanishes to order one, at the occupied branch marks.

Use the accepted integral elliptic translation trivialization of the state sheaf, including its full positive-coordinate action. Let \(u_{\rm tr}\) be the section represented by \(u\), and define the actual outgoing current
\[
\Upsilon_u=[u_{\rm tr}\theta_0]\in\mathfrak l.
\tag{10}
\]
For a fixed input, all its residue actions are finite. Its action at the node has the form
\[
a_O^0(u)=u_{-1}+\Pi_O(u),
\tag{11}
\]
where \(\Pi_O(u)\) is the complete regular, density and coordinate correction. Its action on the vacuum at \(P_0\) is exactly
\[
-\;u^{(0)},\qquad
u^{(0)}=U(f_{P_0,0})u.
\tag{12}
\]
The actual coordinate map \(f_{P_0,0}\) is integral with unit linear coefficient, so \(u\mapsto u^{(0)}\) is an automorphism of the seed. No quasiprimary approximation is made.

At \(P_\pm\), (9) makes the action on an occupied primal state a finite positive-mode row
\[
Q_\pm^0(u)b
=\operatorname{Res}_{w=0}
Y\!\left(U(f_{\pm,w})u,w\right)b\;\theta_0.
\tag{13}
\]
Every state and Hasse coefficient in this expression remains. Its action on a vacuum at those marks is zero.

Consequently, if \(\mathbf b_i\) inserts the full primal state \(b_i=W_i\mathcal B_i\) at \(P_i\), with the original vacuum at the other branch marks, the actual degree-one current generator has boundary
\[
\begin{aligned}
d[\Upsilon_u;\mathbf b_i\otimes m]
={}&\mathbf b_i\otimes(u_{-1}+\Pi_O(u))m\\
&+\iota_i(Q_i^0(u)b_i;m)
-\iota_{i,0}(b_i,u^{(0)};m).
\end{aligned}
\tag{14}
\]
This is an unscaled current relation on the actual original marks. In particular the last term is not absent because \(P_0\) originally carried a vacuum.

The scalar residue obstruction in (8) cannot be removed by replacing \(\theta_0\) by the derivative of a global meromorphic function. More generally the coefficient of \(z^{-1}\) in \(\partial_z^{[r]}f\), \(r>0\), is zero: the only candidate coefficient is \(\binom{r-1}{r}=0\). This is a statement about the scalar principal-part seam. It does not claim that the resulting VOA current class is nonzero. The characteristic-independent residue theorem is described in [Tate, “Residues of differentials on curves”](https://www.numdam.org/item/10.24033/asens.1162.pdf).

## A genuine trace-null connecting row

The selected version of (14) has an exact domain description. Because
\[
h u=L_0u\in I,
\]
every local state coefficient of the current \(h\Upsilon_u\) lies in the coordinate-stable ideal \(I\). Its full mode action on \(M\) therefore lands in \(I_{\rm tot}\). For an actual primal tensor \(m\in M\), the fractional chain
\[
k(u,m)=[\Upsilon_u;h m/12]\in C_1(F)
\tag{15}
\]
has differential in \(C_0(L^{(1)})\). Its image \(\bar k(u,m)\) in \(C_1(Q^{(1)})\) is a cycle, and the coefficient connecting map gives
\[
\boxed{
\partial_Q[\bar k(u,m)]
=
\left[\frac1{12}\rho(h\Upsilon_u)m\right]
\in H_0C(L^{(1)}).
}
\tag{16}
\]
This formula keeps every node, branch and vacuum-mark term of (14). It is an actual current-domain map, not a zero-matrix observation. It is valid without an integral lift of the fraction to the node-only selected module.

Its original rational trace is zero:
\[
\boxed{\epsilon_K\!\left(\partial_Q[\bar k(u,m)]\right)=0.}
\tag{17}
\]
The reason is specific: over \(K\), (15) is a legitimate original outgoing-current chain, and (16) is its full boundary. Equation (17) asserts only trace annihilation of the complete row. It does not make \(\bar k\) zero, make its connecting image an integral-current boundary, or make any separate summand integral.

If \(3\mid h\), the coefficient \(h/12\) is integral and (15) is already primal; the corresponding domain class is zero. When \(h\) is a unit modulo three, \(u/12\in L_e\), but \(h m/12\) need not lie in \(L^{(1)}\). The nontrivial case of (16) is precisely the movement of the selected state from the field label into the coefficient input. It has an explicit unit vacuum-mark endpoint.

These are independently certified trace-null zero-cycles that may be used in a trace-only primitive certificate. Their existence is weaker than the desired assertion that the complete marked return is a sum of such rows and primal rows.

## The complete right-star lift retains its period

The same construction extends to the entire local right-star kernel without introducing another mark. For \(h\ge1\), put
\[
\psi_h(z)=\frac{(1+z)^{h-1}}z,\qquad
\phi_h(z)=\frac{(1+z)^h}{z^2},\qquad
g_h(z)=\frac{(1+z)^h}z.
\]
All are rational functions with poles only among the original four marks. Let \(D_E\) be the invariant vector dual to \(\eta\), and \(v(z)=D_Ez\). Then
\[
D_Eg_h=v(z)(h\psi_h-\phi_h).
\tag{18}
\]
For the actual state-sheaf connection, the full-Hasse current quotient contains the ordinary connection relation
\[
[\nabla(g_hu_{\rm tr})]=0.
\]
Consequently the genuine outgoing sections obey
\[
\boxed{
h[u_{\rm tr}v\psi_h\eta]
-[u_{\rm tr}v\phi_h\eta]
+[g_h\nabla_{D_E}u_{\rm tr}\,\eta]=0.
}
\tag{19}
\]
The last term is the actual covariant derivative, not an asserted constant \(Tu\) in a moving frame. Its coordinate and positive-mode columns remain. The ordinary connection and its quotient by translation are part of the full current construction; see [Griffin, §6.4 and §7](https://arxiv.org/html/2609.38376v1#S6.SS4).

Near the node \(v(z)=1+2z^4+\cdots\). Thus the two first sections have the intended circle and right-star leading jets, together with explicit additional positive-mode and density terms. The \(P_0\) residue of the right-star section remains the unit seam; the other rational terms can have poles at \(P_\pm\), whose complete creation returns must be included. Equation (19) does not identify either full elliptic lift with its formal node kernel alone.

This explains precisely why the literal state identity (5) and the four-row reindexing are compatible with the retained differentiated elliptic period. They do not remove it.

## The trace-only certificate at the original conductor

The companion [marked-conductor-bockstein.md](marked-conductor-bockstein.md) constructs a weaker target than full current-class vanishing. It uses
\[
D_Z=\operatorname{Cone}\!\left(C(M)\oplus Z[0]\longrightarrow C(L^{(1)})\right),
\tag{20}
\]
where \(Z\) consists only of named zero-cycles whose **absolute original trace** has separately been proved zero. The rows (16)–(17) are eligible elements of \(Z\); their current-domain cycles and higher syzygies are retained rather than declared zero.

Suppose the complete four-row correction admits an actual decomposition into a primal zero-chain, an original current boundary, and such a named trace-null row. Combining it with the existing witness chain yields a concrete \(K\in(D_Z)_1\) with
\[
dK=\gamma J_{\rm RET}.
\tag{21}
\]
This is a conditional certificate, not an asserted decomposition. Reduction modulo the original \(\gamma\) gives a cycle. Its scalar obstruction lands in
\[
(\gamma R:3)/\gamma R,\qquad
(\gamma R:3)=\{a\in R:3a\in\gamma R\}.
\tag{22}
\]
The next numerator map is
\[
[a]\longmapsto b\bmod3R,\qquad 3a=\gamma b.
\tag{23}
\]
It preserves the original conductor and gives exactly the original relative numerator of \(J_{\rm RET}\). Equation (23) is defined using the integral scalar lifts in the stated ideal; it is not cancellation of \(\gamma\) in \(E_e\) or \(K/R\).

It suffices to place the actual residual cycle in the sum of reduced integral cycles, actual boundaries, and separately certified null classes for this obstruction. That is weaker than proving the whole primitive divisible by \(\gamma\). No such placement for the complete physical return is currently proved.

## The normal source and the remaining relation

The accepted normal class \(\alpha_{\rm geom}z^2\eta_A\) has its actual unit-only current primitive and full orbit, lower-stress and vacuum correction. Its mixed \(k/3\) cycle remains in the original coefficient-current sequence. The auxiliary-mark normal witness lift has its actual vacuum-propagation comparison and higher cone. None of those maps automatically identifies the fixed-component cycles (16) with the normal horizontal carrier.

A proposed unscaled normal cancellation must therefore supply two concrete items:

* A full original-current or original-cut mode comparison carrying the retained normal \(k/3\), its covariant derivative correction, and both integration-domain components into the completed return certificate.
* A decomposition of that completed return into primal rows and independently trace-null rows such as (16), with the actual residual conductor class (22) killed at its original precision.

The first task is a source comparison; the second is a trace-level assertion. Neither requires all current classes to vanish. Conversely, the existence of (17), a generic holomorphic line, or a \(\gamma\)-weighted relation does not establish either task.

The achieved new input is the explicit unit vacuum-mark seam and its actual connecting map, together with a weaker fixed-conductor trace certificate. The unscaled selected numerator, and therefore the universal divisibility conclusion, remains unresolved.
