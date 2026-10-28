# The actual smoothing Cartan homotopy

Thirteenth-batch research, 2026-10-28. This note constructs chain-level homotopies for the actual Ward overlap in [separating-current-jet.md](separating-current-jet.md#an-actual-two-variable-ward-lift). It uses the full current envelope and a bar resolution over the coefficient field. No PBW statement, coefficient flatness of the current envelope, or strict commutation on higher current homology is assumed.

The construction gives an actual derived \(C_3\)-equivariant map from the vacuum three-jet carrier, with a specified degree-two norm correction. The simultaneous restricted Ward comparison has a further named cycle: up to an explicit bar boundary, it is the current-cube relation \([j^3-j^{[3]}]v\). Its vanishing in full current homology is not proved. These are new author derivations awaiting independent review; no scalar smoothing evaluator is constructed.

## Actual current and coefficient

Keep

\[
A=k[\alpha,z]/(\alpha^3,z^3),\qquad
\operatorname{char}k=3,\qquad
g(\alpha)=\alpha+z^2,\qquad g(z)=z.
\]

Let \(\mathfrak l\) be the actual outgoing current Lie algebra on the four-mark separating curve, let \(U=U_A(\mathfrak l)\), and let \(M\) be its original four-fold insertion module. Its current augmentation is \(\epsilon:U\to A\). The strict coordinate/permutation action satisfies \(g^3=1\), and the actual vacuum \(v\) is fixed.

The chosen meromorphic lift supplies a coefficient derivation \(\partial_\alpha\), a compatible derivation \(\delta_U\) of \(U\), and a Ward operator \(\delta_M\) on \(M\). The actual overlap is the outgoing stress current

\[
j=\frac{d(\alpha)}{r(\alpha+z^2)}j_V,
\qquad
g\delta g^{-1}-\delta=L_j.
\]

The notation \(L_j\) means the current action on insertions and the inner derivation on the envelope. The original root-frame scalar phase is zero. This named current, rather than an arbitrary scalar correction, will be inserted into the resolution.

## A bar resolution without PBW

Regard \(A,U,M\) as modules over the field \(k\). The ordinary augmented bar resolution of the right \(U\)-module \(A\) has terms

\[
P_r=A\otimes_k U^{\otimes_k r}\otimes_k U.
\]

Every term is free as a right \(U\)-module, and the standard extra-unit contraction proves exactness. Thus

\[
C_r=P_r\otimes_U M
=A\otimes_k U^{\otimes_k r}\otimes_k M
\]

is a valid model of \(A\otimes_U^{\mathbf L}M\). All coefficient and current-derived terms are retained. In particular, this is not the relative bar over \(A\) whose validity would need extra flatness hypotheses.

Write its chains as \(a[u_1|\cdots|u_r]m\), with the usual bar differential, whose degree-one value is

\[
d(a[u]m)=a\epsilon(u)[]m-a[]um.
\]

The group acts on every factor. The Ward derivation acts by the Leibniz rule on every factor and commutes with this differential.

More explicitly, the differential in degree \(r\) is

\[
\begin{aligned}
d\bigl(a[u_1|\cdots|u_r]m\bigr)
={}&a\epsilon(u_1)[u_2|\cdots|u_r]m\\
&+\sum_{i=1}^{r-1}(-1)^i
a[u_1|\cdots|u_i u_{i+1}|\cdots|u_r]m\\
&+(-1)^r a[u_1|\cdots|u_{r-1}]u_rm.
\end{aligned}
\tag{1}
\]

This keeps each envelope coefficient in its original bar factor. In particular, insertion of \(aj\) into a bar factor need not equal multiplication of an inserted \(j\) by \(a\) in the leftmost coefficient factor. Such a balancing shortcut would change this resolution and can erase coefficient-derived terms.

## The original Cartan insertion

For an actual outgoing current \(j\), with \(\epsilon(j)=0\), define the degree-one operator

\[
\boxed{
\mathcal I_j\bigl(a[u_1|\cdots|u_r]m\bigr)
=\sum_{i=0}^r(-1)^{i+1}
a[u_1|\cdots|u_i|j|u_{i+1}|\cdots|u_r]m.
}
\tag{2}
\]

It is \(A\)-linear for the leftmost coefficient action. In degree zero it is \(\mathcal I_j(a[]m)=-a[j]m\), so the sign in (1) gives the positive original current action. Expanding adjacent bar faces gives

\[
\boxed{d\mathcal I_j+\mathcal I_jd=L_j,}
\tag{3}
\]

where

\[
L_j\bigl(a[u_1|\cdots|u_r]m\bigr)
=\sum_{i=1}^r a[u_1|\cdots|[j,u_i]|\cdots|u_r]m
+a[u_1|\cdots|u_r]jm.
\tag{4}
\]

In (3), the face immediately before an inserted \(j\) combines with the face immediately after it to give the commutator in (4). All other internal faces cancel against \(\mathcal I_jd\); the final face gives the insertion action on \(m\). Thus (3) holds on this actual free resolution without identifying it with a Chevalley–Eilenberg model.

The same insertion formulas give

\[
\begin{aligned}
g\mathcal I_jg^{-1}&=\mathcal I_{gj},\\
[\delta,\mathcal I_j]&=\mathcal I_{\delta_Uj},\\
[L_j,\mathcal I_h]&=\mathcal I_{[j,h]},\\
\mathcal I_j\mathcal I_h+\mathcal I_h\mathcal I_j&=0,
\qquad \mathcal I_j^2=0.
\end{aligned}
\tag{5}
\]

The last identities follow by pairing the two insertion orders in each resulting bar word. They remain literal identities before any coefficient or current quotient.

Put \(D=\delta\), \(D_1=gDg^{-1}\), and \(K=\mathcal I_j\). The actual overlap is therefore

\[
\boxed{D_1-D=dK+Kd.}
\tag{6}
\]

Equation (6) proves commutation on current homology. It is a specified homotopy on the whole resolution, rather than strict commutation of the chain operators.

## The first two vacuum derivatives

Write \(v=1[]\mathbf1^{\otimes4}\), so \(dv=0\) and \(gv=v\). Define actual degree-one chains

\[
\boxed{
a_1=Kv,
\qquad a_2=(D_1K+KD)v.
}
\tag{7}
\]

Since \(D,D_1\) commute with \(d\), telescoping the square in (6) gives

\[
\boxed{
(g-1)Dv=da_1,
\qquad
(g-1)D^2v=da_2.
}
\tag{8}
\]

These chains can be written with the original outgoing current and its Ward derivative. Put \(j'=\delta_Uj\). Then

\[
\boxed{
a_1=-[j]v,
\qquad
a_2=-[j']v-2[j]Dv-[j]jv.
}
\tag{9}
\]

Every term in (9) is a specified actual bar word. In particular, the return \([j]jv\) is not omitted when the vacuum action of \(j\) is a zeroth-homology boundary. On the fixed vacuum, the insertion outputs needed by (9) have total original state weight at most four, as in the current-jet construction; the full current coefficients remain in their bar factors.

## The cyclic norm correction

For \(i=0,1,2\), put

\[
j_i=g^ij,\qquad K_i=\mathcal I_{j_i},\qquad
D_i=g^iDg^{-i},\qquad L_i=dK_i+K_id.
\]

The actual vector-field overlap telescopes around the three curve isomorphisms. Because the root-frame scalar phase is zero, this gives an equality of the named outgoing currents,

\[
\boxed{j_0+j_1+j_2=0.}
\tag{10}
\]

This is stronger input than merely saying that their total action is zero on one representation. It follows from the supplied geometric lift and its order-three overlap, not from faithfulness of the insertion module. Additivity of (2) gives \(K_0+K_1+K_2=0\), while

\[
D_{i+1}-D_i=L_i,\qquad D_3=D_0.
\]

Let \(N=1+g+g^2\) on chains. Equation (7) first gives \(Na_1=0\). The square homotopy has a nonzero second-level correction. Define

\[
\boxed{b=K_0K_1v\in C_2.}
\tag{11}
\]

Then

\[
\boxed{Na_2=db,\qquad gb=b.}
\tag{12}
\]

For the first identity, the norm of the operator in (7) is

\[
\sum_{i=0}^2(D_{i+1}K_i+K_iD_i).
\]

Using \(\sum K_i=\sum L_i=0\) and the anticommutation in (5), direct expansion identifies this with the differential of

\[
\sum_{0\le i<j\le2}K_iK_j=K_0K_1.
\]

Here the differential of a degree-two operator \(B\) is \(dB-Bd\). Applying it to \(v\) proves \(Na_2=db\). For the second identity,

\[
g(K_0K_1)g^{-1}=K_1K_2
=K_1(-K_0-K_1)=K_0K_1.
\]

Thus the next cyclic coherence closes exactly. The degree-two chain \(b\) is retained; no division by three or assertion \(Na_2=0\) has been used.

There is an actual partial derived comparison as a consequence. Let \(J\) be the free \(A\)-module with basis \(e_0,e_1,e_2\), with \(g\) acting on coefficients and fixing this basis. Use its usual periodic free resolution over the skew group algebra \(A\rtimes C_3\), whose differentials alternate \(g-1\) and \(N\). The following columns define a chain map to the actual current complex:

\[
\begin{array}{c|ccc}
\text{degree}&e_0&e_1&e_2\\\hline
0&v&Dv&D^2v\\
1&0&a_1&a_2\\
2&0&0&b\\
\ge3&0&0&0.
\end{array}
\tag{13}
\]

Extend each row equivariantly from the free generators. Equations (8), (10), and (12) are exactly its chain-map equations. This constructs a morphism \(J[0]\to C\) in the equivariant derived category, not just a map into \(H_0(C)\). It is not claimed to identify this three-generator carrier with the full current source.

## The horizontal coefficient homotopy

The restricted Ward input supplies the actual vertical current \(x\) of \(H_\alpha^3\). On this bar model the exact relation is

\[
D^3=L_x=d\mathcal I_x+\mathcal I_xd.
\tag{14}
\]

Indeed, \(\partial_\alpha^3=0\), the envelope derivation has cube \(\operatorname{ad}_x\), and the original insertion action has cube \(\rho(x)\). On a tensor over the field of characteristic three, the cross terms between the separate factor derivations vanish. Equation (14) is the bar-model counterpart of the restricted Ore relation. It does not set \(D^3\) equal to zero as a chain operator.

Put \(X=\mathcal I_x\) and \(\varepsilon=z^2\), with \(\varepsilon^2=0\). Choose the same degree-zero representatives as the actual horizontal carrier:

\[
\begin{aligned}
h_0&=v-\alpha Dv+\frac{\alpha^2}{2}D^2v,\\
h_1&=Dv-\alpha D^2v,\\
h_2&=D^2v.
\end{aligned}
\tag{15}
\]

Their reconstruction is an exact chain identity,

\[
v=h_0+\alpha h_1+\frac{\alpha^2}{2}h_2.
\]

Their horizontality is the following specified homotopy:

\[
\boxed{
Dh_i=dt_i,\qquad
(t_0,t_1,t_2)
=\left(\frac{\alpha^2}{2}Xv,-\alpha Xv,Xv\right).
}
\tag{16}
\]

For example, \([D,\alpha]=1\) gives \(Dh_0=\alpha^2D^3v/2\), which is the first boundary in (16). Thus the classes are horizontal, while their representatives need not be strictly horizontal on higher current terms.

Their overlap formulas also have explicit primitives:

\[
\boxed{
\begin{aligned}
(g-1)h_0+\varepsilon h_1&=dr_0,\\
(g-1)h_1+\varepsilon h_2&=dr_1,\\
(g-1)h_2&=dr_2,
\end{aligned}}
\tag{17}
\]

where

\[
\begin{aligned}
r_0&=-(\alpha+\varepsilon)a_1
+\left(\frac{\alpha^2}{2}+\alpha\varepsilon\right)a_2,\\
r_1&=a_1-(\alpha+\varepsilon)a_2,\\
r_2&=a_2.
\end{aligned}
\tag{18}
\]

These follow by substituting (8) into \(g\) applied to (15), including the coefficient shift \(g\alpha=\alpha+\varepsilon\). They lift the three zeroth-homology identities of the current-jet source to the actual bar complex.

The higher cyclic formulas transport without losing the coefficient shift. Let \(H\) be the free \(A\)-carrier with horizontal basis \(f_0,f_1,f_2\), connection \(\partial_\alpha\), and

\[
gf_0=f_0-\varepsilon f_1,
\qquad gf_1=f_1-\varepsilon f_2,
\qquad gf_2=f_2.
\]

The triangular map to the jet basis is

\[
B(\alpha)=
\begin{pmatrix}
1&0&0\\
-\alpha&1&0\\
\alpha^2/2&-\alpha&1
\end{pmatrix},
\qquad gB=B(1-\varepsilon S),
\]

where \(Sf_0=f_1\), \(Sf_1=f_2\), \(Sf_2=0\). It intertwines the stated semilinear group actions. In \(\operatorname{Hom}_A(H,C)\), give maps the conjugation action using this actual action on \(H\). If \(F(f_i)=h_i\), the normalized first and second homotopies are

\[
\begin{aligned}
K_H&=\left(-\alpha a_1+\frac{\alpha^2}{2}a_2,
\ a_1-\alpha a_2,\ a_2\right),\\
Q_H&=\left(\frac{\alpha^2}{2}b,-\alpha b,b\right).
\end{aligned}
\tag{19}
\]

They satisfy

\[
\boxed{(g-1)F=dK_H,\qquad NK_H=dQ_H,
\qquad(g-1)Q_H=0.}
\tag{20}
\]

The ordinary-vector formulas (18) and the conjugation-cochain formulas (19) use different conventions for the domain action; their difference is the displayed factor \(1-\varepsilon S\), not a dropped current term.

## The remaining restricted Ward coherence cycle

The equivariant map (13) alone does not establish a simultaneous comparison with every restricted Ward operator. The first mixed compatibility has an explicit cycle in the same current resolution.

Use the jet basis \(J\), with its actual intended connection

\[
D_J e_0=e_1,\qquad D_Je_1=e_2,\qquad D_Je_2=0,
\qquad [D_J,a]=\partial_\alpha a.
\]

Then \(D_J^3=0\). Let \(F_J\) be the degree-zero row of (13), \(K_J=(0,a_1,a_2)\), and \(T_J=(0,0,Xv)\). Equations (8) and (14) say

\[
(g-1)F_J=dK_J,
\qquad DF_J-F_JD_J=dT_J.
\tag{21}
\]

The comparison between applying these two homotopies in opposite orders is

\[
\boxed{
Z=gT_J-T_J-(DK_J-K_JD_J)-K\,gF_J.
}
\tag{22}
\]

It is a degree-one cycle: apply \(d\), use (21), and use \(gDg^{-1}=D+dK+Kd\). Its first two columns vanish identically. For the third column,

\[
Z(e_2)=(\mathcal I_{gx}-\mathcal I_x)v
-Da_2-KD_1^2v.
\tag{23}
\]

Every term is fixed by the actual vector field and the original bar resolution. Extending the displayed square to a simultaneous homotopy-coherent Ward/group comparison on the uncorrected free carrier requires a filling of this cycle. An enlarged source can retain the corresponding current-derived term; it cannot simply discard the class.

There is a concrete current-expression reduction. Put \(j''=\delta_U^2j\), and let \(j^{[3]}\) denote the outgoing stress current of the restricted cube of its actual vertical vector field. The characteristic-three derivation identity is

\[
gx-x=j''+[j',j]+j^{[3]}.
\tag{24}
\]

This uses the original zero scalar phase and the actual restricted current action, not an equality obtained by deleting an operator kernel. Expanding (9) in (23) gives

\[
\begin{aligned}
Z(e_2)
={}&d\bigl([j'|j]v-[j|j']v\bigr)\\
&+[j]j^2v-[j^{[3]}]v.
\end{aligned}
\tag{25}
\]

Since

\[
d([j|j^2]v)=-[j^3]v+[j]j^2v,
\]

equation (25) is equivalently

\[
\boxed{
Z(e_2)
=[j^3-j^{[3]}]v
+d\bigl([j'|j]v-[j|j']v+[j|j^2]v\bigr).
}
\tag{26}
\]

The degree-one bar word \([j^3-j^{[3]}]v\) is a cycle because the original restricted insertion action kills \(j^3-j^{[3]}\). That operator equality does not make the bar word a boundary in the ordinary current-envelope resolution. It records the actual kernel of the restricted current action, with its original insertion coefficient.

On the finite separating family, the vertical field in the source has

\[
V(x)=r-s^2x,\qquad V^3=s^4V.
\tag{27}
\]

The second identity follows by taking three derivatives of \(x\) and then the curve equation; it is first an identity of the original rational vector fields, hence of their regular outgoing extensions. Since \(s^4=0\) on \(A\), and the coefficient of \(j\) is constant along this vertical field,

\[
j^{[3]}=0
\]

for the present named current. Thus the remaining class in (26) is the explicit current-cube class \([j^3]v\). It is not replaced by an abstract scalar normal form.

Its cyclic behavior is also concrete. On this base,

\[
\left(\frac{d(\alpha)}{r(\alpha+z^2)}\right)^3=-1,
\qquad
j^3=-j_V^3.
\]

The actual overlap multiplies \(j_V\) by \(C_0^{1/2}=1-\alpha z^2\), whose cube is one. Therefore

\[
\boxed{g([j^3]v)=[j^3]v,\qquad N([j^3]v)=0.}
\tag{28}
\]

These are strict identities of the named bar cycle, not its vanishing. If \(q_2\) denotes the explicit degree-two chain in parentheses in (26), then

\[
(g-1)Z(e_2)=d((g-1)q_2),
\qquad
NZ(e_2)=d(Nq_2).
\tag{29}
\]

This tracks the group coherence of the remaining current-derived class without averaging it away.

With the conjugation convention of (19), the horizontal-basis version is exactly \(ZB(\alpha)\). Its three columns are \(\alpha^2Z(e_2)/2\), \(-\alpha Z(e_2)\), and \(Z(e_2)\). No new cancellation follows from the horizontal notation.

## Scope of the partial comparison

Equations (2), (7), (11), and (13) construct an actual equivariant chain comparison for the vacuum and its first two Ward derivatives. Equations (16)–(20) propagate it to the named horizontal carrier while retaining the degree-two norm homotopy. This is stronger than commutation on \(H_0\), and does not claim strict commutation on all current Tor.

The simultaneous restricted Ward comparison still encounters the actual cycle (26), specialized to \([j^3]v\) on the present geometry. Passing from the ordinary current envelope to a quotient that kills this relation changes the derived source and must retain its current-change-of-rings terms. The coefficient-Tor bar calculation and the holomorphic mixed witness are separate inputs; they are not substituted for a filling of this current-cube cycle.

No vanishing of (26), no comparison with the invariant bounded-dual vacuum, and no integral scalar smoothing evaluator is proved here. A further comparison can now use these named chains and must either fill the remaining mixed coherence cycle or carry it explicitly through the original evaluator.
