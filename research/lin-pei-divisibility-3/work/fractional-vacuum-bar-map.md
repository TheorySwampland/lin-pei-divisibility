# The fractional-vacuum horizontal bar map

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. The actual horizontal domain cycle is homologous to a unit multiple of a named **linear horizontal stress-current period**. It is not identified with the current cube. The relation has an explicit degree-two scalar-bar chain, and its full fractional-vacuum lift retains both the horizontal ideal-coefficient correction and the original chain \([j]\eta_{j^2v}\).

The [entry](../ENTRY.md) was read in full. The [Cartan homotopy](smoothing-cartan-homotopy.md), [actual two-variable lift](separating-current-jet.md#an-actual-two-variable-ward-lift), [normal packet](normal-bar-return.md), and original split current-Tor edge are accepted inputs. The task here is the actual current derivative and the resulting bar relation, not another boundary-value test.

## Original source and sign

Work over
\[
A=k[\alpha,z]/(\alpha^3,z^3),\qquad
\varepsilon=z^2,\qquad \Delta=1+\alpha^2,
\qquad s^2=\varepsilon\Delta^{-1}.
\tag{1}
\]
Keep the original current envelope \(\Gamma=U_A(\mathfrak l)\), its augmentation module \(A\), and the actual coefficient sequence
\[
0\longrightarrow E\longrightarrow F\longrightarrow Q\longrightarrow0,
\qquad
F=(\tfrac13M)/M,\quad E=L/M,\quad Q=(\tfrac13M)/L.
\tag{2}
\]
The fractional vacuum is \(q_0=[v/3]\in F\), with \(v=\mathbf1^{\otimes4}\). Its image in \(Q\) is denoted by the same letter when the coefficient domain is specified.

Use the absolute \(k\)-bar of the actual envelope. Its relevant faces are
\[
d([u]m)=\epsilon(u)[]m-[]um,
\]
\[
d([u|w]m)=\epsilon(u)[w]m-[uw]m+[u]wm.
\tag{3}
\]
Scalar elements of \(A\) inside the envelope are not silently moved to the leftmost coefficient factor.

The Cartan overlap current has the inherited Ward-minus convention:
\[
j=\lambda j_V,\qquad
\lambda=\frac{d(\alpha)}{r(\alpha+\varepsilon)},
\qquad
d=1-\alpha+\alpha^2,
\qquad
V(x)=r-s^2x.
\tag{4}
\]
Thus \(j_V\) is the stress current of the geometric field \(V\) with the Ward sign used in \(gDg^{-1}-D=L_j\). The explicitly plus-residue current \(J_V\) in [normal-current-tor-relation.md](normal-current-tor-relation.md) is \(-j_V\). This convention is not changed to align a zero row.

The horizontal domain cycle under consideration is
\[
k_Q=-[j]q_0+(\alpha+\varepsilon)[j']q_0,
\qquad j'=\delta_\Gamma j,
\tag{5}
\]
after projection to \(Q\). Both \(j\) and \(j'\) are original current labels; their stress action on \(Q\) is zero. The omitted ideal-coefficient terms in (5) are restored explicitly below.

## The actual current derivative

The supplied lift has
\[
H_\alpha(\alpha)=1,\qquad H_\alpha(z)=0,\qquad
H_\alpha(x)=dx.
\]
The finite branch coefficients are
\[
q=1-\alpha-\alpha^2,\qquad
r=-1-\alpha+\alpha^2,\qquad
r'=\Delta r.
\tag{6}
\]
Here \(q\) is the branch root, distinct from \(q_0\). Also
\[
\partial_\alpha(s^2)=\alpha s^2.
\]
Consequently
\[
\begin{aligned}
[H_\alpha,V](x)
&=r'-dr-\partial_\alpha(s^2)x\\
&=\alpha(r-s^2x)=\alpha V(x).
\end{aligned}
\]
The curve equation gives the same identity on the other affine coordinate, and both supplied fields extend across the actual node and unmarked points. Hence this is an equality of the actual global fields and their outgoing stress currents:
\[
\boxed{\delta_\Gamma j_V=\alpha j_V.}
\tag{7}
\]
The zero root-frame scalar phase and the reduced stress central term are retained as in the accepted construction. Equation (7) is not inferred merely from equality on one insertion module.

Differentiating the actual scalar in (4) gives
\[
\frac{\lambda'}{\lambda}
=1+\alpha+\alpha^2+\alpha\varepsilon.
\]
Thus the specified Cartan current obeys
\[
\boxed{
j'=h j,\qquad h=d+\alpha\varepsilon.
}
\tag{8}
\]
Further differentiation gives the exact finite current identities
\[
\boxed{
j''=\varepsilon d\,j,\qquad j'''=0.
}
\tag{9}
\]
These use the original current derivation. No restricted-envelope relation \(j^3=0\) is imposed.

There is a particularly simple horizontal global current:
\[
\boxed{\mathfrak p=\Delta j_V,\qquad
\delta_\Gamma\mathfrak p=0.}
\tag{10}
\]
Indeed \(\Delta'=-\alpha\) in characteristic three and \(\alpha\Delta=\alpha\). In terms of \(j\),
\[
\mathfrak p=a j,\qquad
a=-d-\varepsilon q\in A^\times.
\tag{11}
\]
This is a named current of the actual family, not a freely chosen scalar model.

## A degree-two reduction of the horizontal cycle

Set
\[
t=\alpha+\varepsilon,\qquad
u=-1+th=-d+\varepsilon q,\qquad
\nu=1+\varepsilon\Delta.
\tag{12}
\]
Both \(u\) and \(\nu\) are units, and \(u=\nu a\).

For any scalar \(b\in A\), the original bar face is
\[
d([b|j]q_0)
=b[j]q_0-[bj]q_0+[b]jq_0.
\tag{13}
\]
In \(Q\), the last term is zero because \(jq_0=0\). Combining (5), (8), and (13) gives
\[
\boxed{
k_Q=u[j]q_0-d\bigl(t[h|j]q_0\bigr).
}
\tag{14}
\]
Applying (13) again to \(\mathfrak p=aj\) produces the exact degree-two relation
\[
\boxed{
k_Q-\nu[\mathfrak p]q_0=d\mathcal T_Q,
\qquad
\mathcal T_Q=\nu[a|j]q_0-t[h|j]q_0.
}
\tag{15}
\]
All scalar slots in this chain are displayed.

Therefore the horizontal domain class is exactly the unit multiple
\[
\boxed{[k_Q]=(1+z^2\Delta)\,[[\mathfrak p]q_0]
\quad\text{in }H_1C_\Gamma(Q).}
\tag{16}
\]
Its vanishing is equivalent to vanishing of this original linear current-period class. It is not decided by the decomposability of a cubic envelope element.

## The complete fractional-vacuum lift

Let \(D\) be the original Ward derivation on the absolute bar. The accepted Cartan chains are
\[
a_1=-[j]v,\qquad
a_2=-[j']v-2[j]Dv-[j]jv.
\]
Thus the actual coefficient-third of \(r_1=a_1-ta_2\) in \(F\) is
\[
\boxed{
K_F=-[j]q_0+t[j']q_0
+2t[j]\eta_{Dv}+t[j]\eta_{jv}.
}
\tag{17}
\]
The original positive Ward and current columns have their specified divided coefficients in \(E\). In \(Q\), the last two terms vanish and (17) projects to (5).

The term \([h]jq_0\) in (13) does not vanish in \(F\). It is \([h]\eta_{jv}\). Therefore the full lift of (14) is
\[
\boxed{
K_F=u[j]q_0+\mathcal E_{\rm hor}
-d\bigl(t[h|j]q_0\bigr),
}
\tag{18}
\]
where
\[
\boxed{
\mathcal E_{\rm hor}
=t[h]\eta_{jv}
+2t[j]\eta_{Dv}
+t[j]\eta_{jv}\in C_1(E).
}
\tag{19}
\]
The first term is a scalar-bar correction; the other two are the actual Cartan current returns. None has been moved into a new coefficient domain.

Equivalently, the full lift of (15) is
\[
K_F=\nu[\mathfrak p]q_0+
\mathcal E_{\rm hor}-\nu[a]\eta_{jv}
+d\mathcal T_Q,
\tag{20}
\]
where the chain \(\mathcal T_Q\) is now read in \(F\).

The connecting map of (2) consequently has the exact original-current value
\[
\boxed{
\partial_{\rm dom}[k_Q]=-u[\eta_{jv}]
=-\nu[\mathfrak p q_0]
\quad\text{in }H_0C_\Gamma(E).
}
\tag{21}
\]
This follows from (18): the other displayed terms are actual \(E\)-boundaries. Equation (19), rather than only its zeroth-homology consequence, remains part of the lifted comparison.

Using the accepted complete vacuum packet,
\[
\eta_{jv}
=-d\,\eta_\Omega+\varepsilon q\,\eta_{Qv}
-\varepsilon\Delta^{-1}\eta_{\omega_+},
\]
one may also display the current value of (21) as
\[
\boxed{
-u\eta_{jv}
=-(1+\alpha)\eta_\Omega
+\varepsilon\left(
(1+\alpha+\alpha^2)(\eta_{\omega_1}-\eta_{\omega_0})
-(1-\alpha)\eta_{\omega_+}
\right).
}
\tag{22}
\]
The letters \(\Omega,Qv\) have the original meanings from [normal-bar-return.md](normal-bar-return.md); no right \(A\)-state or physical cap has been substituted for this linear divided orbit packet.

## Comparison with the cube and its original return

Write
\[
c_Q=[j^3]q_0,\qquad
\mathcal C=-[j|j^2]q_0.
\]
The accepted quotient filling is \(d\mathcal C=c_Q\) in \(Q\). Its full original lift is instead
\[
\boxed{
d\mathcal C=c_F-\mathcal B,\qquad
\mathcal B=[j]\eta_{j^2v}.
}
\tag{23}
\]
The full normal state and scalar-slot expansion of \(\mathcal B\), together with its original cube return, are retained in [normal-bar-return.md](normal-bar-return.md). In particular it is not replaced by \([j]\eta_A\).

For any scalar \(f\in A\), equations (18) and (23) give the exact lifted relation
\[
\boxed{
K_F-fc_F
=u[j]q_0+\mathcal E_{\rm hor}-f\mathcal B
-d\left(t[h|j]q_0+f\mathcal C\right).
}
\tag{24}
\]
This is the concrete degree-two comparison furnished by the known bar faces. Its remaining term includes the linear current period, every term of (19), and the entire original \([j]\eta_{j^2v}\) correction.

After projection to \(Q\), the ideal-coefficient terms disappear, but the unit multiple of \([j]q_0\) remains:
\[
k_Q-fc_Q
=u[j]q_0-d\left(t[h|j]q_0+f\mathcal C\right).
\tag{25}
\]
Thus a degree-two relation reducing \(k_Q\) to a multiple of the cube exists if and only if the original linear class \([j]q_0\), equivalently \([\mathfrak p]q_0\), has an actual degree-two primitive. The known cube filler does not supply that primitive.

## The precise conormal period class

Let \(\Lambda\) be the actual outgoing-current envelope of the conformal-zero coefficient quotient through which the \(Q\)-action factors, and put
\[
\mathcal K=\ker(\Gamma\longrightarrow\Lambda).
\]
The full Hasse-relation kernel is part of this map. The currents \(j,j',\mathfrak p\) belong to \(\mathcal K\), and \(Q\) is an actual \(\Lambda\)-module. No centrality of \(\mathcal K\) or flatness of either envelope is assumed.

The relevant conormal coinvariant is
\[
\mathcal N=
A\otimes_\Lambda(\mathcal K/\mathcal K^2)
\otimes_\Lambda Q.
\tag{26}
\]
The actual linear period representative is
\[
\boxed{
\mathfrak c_{\rm hor}
=(1+\varepsilon\Delta)\,
\overline{\mathfrak p}\otimes q_0\in\mathcal N.
}
\tag{27}
\]
Its edge image is exactly (16). In contrast, \(j^3\in\mathcal K^3\subset\mathcal K^2\), so the cube has zero conormal representative.

The full change-of-rings five-term sequence, formed with free resolutions, retains
\[
\operatorname{Tor}_2^\Gamma(A,Q)
\longrightarrow\operatorname{Tor}_2^\Lambda(A,Q)
\xrightarrow{\ d_2\ }\mathcal N
\longrightarrow\operatorname{Tor}_1^\Gamma(A,Q)
\longrightarrow\operatorname{Tor}_1^\Lambda(A,Q)
\longrightarrow0.
\tag{28}
\]
Indeed \(\operatorname{Tor}_1^\Gamma(\Lambda,Q)\cong
(\mathcal K/\mathcal K^2)\otimes_\Lambda Q\), since \(\mathcal KQ=0\). This derivation does not assume a flat relative bar over \(A\).

Consequently the remaining exact criterion is
\[
\boxed{
[k_Q]=0
\quad\Longleftrightarrow\quad
\mathfrak c_{\rm hor}\in\operatorname{im}d_2
\text{ in the actual sequence (28)}.
}
\tag{29}
\]
This identifies the precise possible current-period transgression. It does not declare \(\mathfrak c_{\rm hor}\) nonzero, and it does not replace the original current comparison by its own-current quotient. A proposed annihilation must exhibit the actual quotient-current degree-two cycle and its full conormal image, with the original coefficient corrections in (19) and (24).

The achieved relation is therefore the explicit linear horizontal period (15)–(16), its full fractional-vacuum lift (18)–(24), and its exact conormal criterion (29). No primitive for that period, or zero original scalar return of its connecting image, has been constructed here.
