# The full witness chain on the marked return

The full fixed holomorphic witness has a finite action on the actual marked tensor \(b\otimes Te\). A useful new fact is that its translated right inputs always belong to the intrinsic selected module:
\[
Tv_i/12\in L_e,
\]
even when \(v_i/3\notin L_e\). The resulting current chain has boundary
\[
\gamma\,b\otimes Te
+\text{translated period correction}
+\text{other-mark action}
-\text{node translation commutator}.
\]
Every term below is specified before evaluation. The scalar \(\gamma\), the complete branch state \(b=W_i\mathcal B_i\), and all inhomogeneous state components remain.

These fourteenth-batch author derivations await independent review. The [complete branch-return source](normal-divided-current-relation.md#the-literal-other-mark-creation-terms), the [fixed holomorphic witness](holomorphic-trace-source.md), and the [intrinsic mixed-domain extension](holomorphic-mixed-domain.md) are inputs. The formulas use a valid free current resolution; no PBW theorem or flat current envelope is assumed. For the general resolution formalism, see [Stacks, Differential Graded Algebra](https://stacks.math.columbia.edu/tag/09JD).

## The actual branch and node insertion

Work over the original characteristic-zero DVR \(R\) above three, with its actual integral coefficient chart. All displayed divisions take place in the original fractional lattices before any coefficient reduction. Retain
\[
e=\omega/12,\qquad I=I_\omega,\qquad
L_e=S+\frac1{12}I.
\tag{1}
\]
The node is \(O\), and the other retained marks are \(P_0,P_+,P_-\). Put
\[
\mathcal B=S_{P_0}\otimes_RS_{P_+}\otimes_RS_{P_-}.
\tag{2}
\]
Fix one of the two actual primal branch states
\[
b=W_i\mathcal B_i\in S_{P_i},\qquad i\in\{+,-\},
\tag{3}
\]
with the complete creation residue and invariant-vector action of the input construction. Let \(\mathbf b\in\mathcal B\) insert this \(b\) at \(P_i\) and the original vacuum at the remaining branch marks. The state \(b\) can be inhomogeneous; no component is removed.

The marked coefficient is
\[
r_b=\mathbf b\otimes Te
\in\mathcal B\otimes_RL_e.
\tag{4}
\]
In particular, neither \(b\) nor \(\mathbf b\) is replaced by a vacuum or by its one-point scalar.

Let \(\mathfrak l\) be the actual outgoing current Lie algebra, with every Hasse and coordinate relation retained, and let \(U=U_R(\mathfrak l)\). For an actual outgoing current \(\xi\), write its complete coefficient action as
\[
\rho(\xi)=B_\xi\otimes1+1\otimes a_\xi.
\tag{5}
\]
Here \(a_\xi\) is the action at \(O\), while
\[
B_\xi=\sum_{p\ne O}\rho_p(\xi)
\]
acts on all three primal branch factors. The two summands commute because they act at different marks.

For example,
\[
B_\xi\mathbf b
=
\iota_i\bigl(\rho_i(\xi)b\bigr)
+\sum_{\substack{p\ne O\\p\ne P_i}}
\iota_{i,p}\bigl(b,\rho_p(\xi)\mathbf1\bigr).
\tag{6}
\]
The notation includes the unchanged vacua at all unlisted marks. Thus (6) retains both the action on the specified state \(b\) and any creation at the other vacuum marks.

## The full node witness and its period

Keep the fixed state identity
\[
W_\gamma=\sum_{a=1}^m[u_a,v_a],
\qquad
d_\circ W_\gamma
=\sum_a u_a\circ v_a
=\gamma\omega,
\qquad 0\ne\gamma\in R.
\tag{7}
\]
The inputs are the original homogeneous witness states; all coefficients have their original values. For \(h_a=\operatorname{wt}u_a\), let
\[
C_a
=\sum_{j=0}^{h_a}\binom{h_a}{j}(u_a)_{j-2}.
\tag{8}
\]
Then \(C_av_a=u_a\circ v_a\), with every output weight retained.

Choose the supplied actual outgoing generators \(\Gamma_a\) which transport these rows at the node. Write
\[
a_a=a_{\Gamma_a}=C_a+P_a,\qquad
B_a=B_{\Gamma_a}.
\tag{9}
\]
The operator \(P_a\) is the complete difference between the actual node action and the literal circle action. It includes the elliptic period, coordinate, descendant and endpoint terms appropriate to the supplied transport. Define
\[
\mathcal R_\gamma=\sum_aP_av_a.
\tag{10}
\]
The actual node identity is therefore
\[
\boxed{\sum_a a_av_a=\gamma\omega+\mathcal R_\gamma.}
\tag{11}
\]
No assertion that \(\mathcal R_\gamma\) vanishes follows from (7).

For the established Tate transport, its explicit state value is
\[
\begin{aligned}
\mathcal R_\gamma(q)
=\sum_a\sum_{\ell\geq1}\frac{\ell q^\ell}{1-q^\ell}
\sum_{j\geq0}
\Bigl[
&\binom{h_a-1+\ell}{j}
+\binom{h_a-1-\ell}{j}\\
&-2\binom{h_a-1}{j}
\Bigr](u_a)_jv_a.
\end{aligned}
\tag{12}
\]
The \(j\)-sum is finite by state truncation, and the first two binomial rows vanish. On another actual elliptic chart, (9)–(11) use that chart's full supplied operators instead of substituting the Tate kernel. Formula (12) records the original period correction where that kernel is used.

## A free current model with named generators

Choose a free right \(U\)-resolution \(F_\bullet\to R\) containing the named degree-one generators for the finitely many outgoing currents in use. Write
\[
[\xi;m]\in F_1\otimes_UM,
\qquad
d[\xi;m]=\rho(\xi)m.
\tag{13}
\]
These generators can be retained explicitly in a free presentation of the augmentation ideal and then completed to a resolution. Relations between current labels, including coefficient and Hasse relations, remain among the higher relation generators.

The calculation consequently applies in
\[
C_\bullet(M)=F_\bullet\otimes_UM
\tag{14}
\]
for every actual insertion module \(M\) below. The use of a free right resolution makes coefficient short exact sequences degreewise exact. It does not require that the current envelope be flat over \(R\), and it does not assert that a naive Chevalley–Eilenberg complex computes the full source.

## The untranslated marked chain and its domain

Temporarily use the larger actual coefficient module
\[
M_{\rm big}=\mathcal B\otimes_R\tfrac13S.
\]
Since four is a unit in \(R\), every \(v_a/12\) belongs to \(\tfrac13S\). Define the literal finite chain
\[
H_\gamma(\mathbf b)
=\sum_a[\Gamma_a;\mathbf b\otimes v_a/12]
\in C_1(M_{\rm big}).
\tag{15}
\]
Its boundary is
\[
\boxed{
dH_\gamma(\mathbf b)
=
\gamma\,\mathbf b\otimes e
+\mathbf b\otimes\mathcal R_\gamma/12
+X_\gamma(\mathbf b),
}
\tag{16}
\]
where the complete other-mark term is
\[
X_\gamma(\mathbf b)
=\sum_a B_a\mathbf b\otimes v_a/12.
\tag{17}
\]
In (17), each \(B_a\mathbf b\) is the full expression (6). There is no reason for it to vanish because the original \(b\) is primal.

Chain (15) need not belong to \(C_1(\mathcal B\otimes L_e)\). Its node right factor lies in \(L_e\) precisely when \(v_a\in3S+I\), with possible bilinear regrouping as described by the exact mixed-domain quotient. The larger source in (15) is recorded explicitly and is not silently treated as the selected domain.

## The translated chain is intrinsically admissible

The actual state identity
\[
Tv=\omega_0v\in I\qquad(v\in S)
\tag{18}
\]
holds because \(I\) is the full state ideal generated by \(\omega\). Thus the translated chain
\[
\boxed{
H_\gamma^T(\mathbf b)
=
\sum_a[\Gamma_a;\mathbf b\otimes Tv_a/12]
\in C_1(\mathcal B\otimes_RL_e)
}
\tag{19}
\]
exists for every fixed witness (7). This construction does not assume that the untranslated chain (15) has the selected domain.

Using
\[
a_aTv_a=T(a_av_a)-[T,a_a]v_a
\]
and the full node identity (11), one obtains
\[
\boxed{
\begin{aligned}
dH_\gamma^T(\mathbf b)
={}&\gamma\,\mathbf b\otimes Te
+\mathbf b\otimes T\mathcal R_\gamma/12\\
&+X_\gamma^T(\mathbf b)
-N_\gamma^T(\mathbf b),
\end{aligned}
}
\tag{20}
\]
with the exact finite definitions
\[
\boxed{
\begin{aligned}
X_\gamma^T(\mathbf b)
&=\sum_a B_a\mathbf b\otimes Tv_a/12,\\
N_\gamma^T(\mathbf b)
&=\sum_a\mathbf b\otimes[T,a_a]v_a/12.
\end{aligned}
}
\tag{21}
\]
Every term in (20) lies in the original one-selected-leg coefficient module.

For the commutator term, this follows from the actual identity
\[
[T,a_a]v_a=T(a_av_a)-a_a(Tv_a)\in I.
\tag{22}
\]
The first term is in \(I\) by (18); the second is in \(I\) because the full node action of an \(S\)-current preserves that ideal. The period term lies in \(I/12\) by the same argument. Formula (20) therefore does not rely on a cancellation between terms outside the selected lattice.

This repairs the coefficient domain by translating the actual right inputs. It does not turn node translation into an endomorphism of the outgoing-current complex: the failure is precisely \(N_\gamma^T\), while the full branch action is \(X_\gamma^T\).

## An explicit finite translation contact

The commutator in (21) is an actual current-label operation. If the complete node expansion is
\[
a_a=\sum_{\lambda,r}c_{a,\lambda,r}(s_{a,\lambda})_r,
\]
then
\[
\boxed{
[T,a_a]
=-\sum_{\lambda,r}
r\,c_{a,\lambda,r}(s_{a,\lambda})_{r-1}.
}
\tag{23}
\]
All frame and density coefficients already present in \(a_a\) remain. On the retained input, only finitely many terms can act.

For the literal circle part, this becomes the explicit full-state contact
\[
\boxed{
\mathcal A_\gamma^{\rm tr}
:=\sum_a[T,C_a]v_a
=
-\sum_a\sum_{j=0}^{h_a}
(j-2)\binom{h_a}{j}(u_a)_{j-3}v_a.
}
\tag{24}
\]
It belongs to \(I\). It is not the single Virasoro state \(A=L_{-2}^2\mathbf1\) used elsewhere; (24) retains every original witness input.

Define the period evaluated on the translated inputs by
\[
\mathcal R_\gamma^T=\sum_aP_aTv_a.
\tag{25}
\]
Because
\[
T\mathcal R_\gamma-\sum_a[T,P_a]v_a
=\mathcal R_\gamma^T,
\]
formula (20) has the equivalent finite form
\[
\boxed{
dH_\gamma^T(\mathbf b)
=
\gamma\,\mathbf b\otimes Te
+\mathbf b\otimes
\frac{\mathcal R_\gamma^T-\mathcal A_\gamma^{\rm tr}}{12}
+X_\gamma^T(\mathbf b).
}
\tag{26}
\]
Both \(\mathcal R_\gamma^T\) and \(\mathcal A_\gamma^{\rm tr}\) lie in \(I\). This version can be assembled directly from the complete circle and period columns on the original finite witness.

In particular, a vacuum right factor cannot be suppressed before this calculation. It has \(Tv_a=0\), so its contribution to (19) vanishes, but its full circle translation contact in (24) need not vanish. The boundary identity (26) keeps the compensation through all other rows and the original state equality.

## The original graded coordinate

There is an additional operator statement with a precise coordinate scope. In the original graded coordinate used for the Zhu trace, let \(v_a\) have weight \(k_a\). Since
\[
(Tv_a)_r=-r(v_a)_{r-1},
\]
its individual zero mode is
\[
\boxed{
o(Tv_a/12)
=-\frac{k_a}{12}\,o(v_a).
}
\tag{26a}
\]
If \(k_a=3m_a\), this becomes
\[
o(Tv_a/12)=-\frac{m_a}{4}\,o(v_a),
\tag{26b}
\]
an integral operator on every original finite free primal grade above three. For the vacuum right factor it is zero. This uses the original homogeneous state and its actual zero-mode index.

Equation (26b) does not make the entire field \(Y(Tv_a/12,z)\) integral: its other mode indices retain the coefficient \(-r/12\). Nor does it establish integrality of a two-input trace with another divided branch creation. In particular, an integration-by-parts comparison which reintroduces the actual pair \(\mathcal B_i\otimes v_a/12\) must retain that pair's two fractional insertion factors and its coefficient-domain correction. The one-selected-leg chain (19) does not provide that additional comparison.

The scalar formula (26a) is not transported unchanged to another local coordinate. The full \(U(f)\) action on the state, every relevant coordinate jet, the transformed mode kernel and its density have to be carried together. In general \(U(f)Tv_a\) cannot be replaced by \(T\,U(f)v_a\). The operators \(a_a\) and \(P_a\) in (9) already retain those complete data at their specified marks.

## The marked relation in the original relative source

Let \(E_e=L_e/S\), and retain the same free-resolution current source with coefficients \(\mathcal B\otimes E_e\). Project (20) to that relative source. With brackets denoting its ordinary current class,
\[
\boxed{
\gamma[\mathbf b\otimes Te]
=
\left[
N_\gamma^T(\mathbf b)
-X_\gamma^T(\mathbf b)
-\mathbf b\otimes T\mathcal R_\gamma/12
\right].
}
\tag{27}
\]
Equivalently,
\[
\boxed{
\gamma[\mathbf b\otimes Te]
=
\left[
\mathbf b\otimes
\frac{\mathcal A_\gamma^{\rm tr}-\mathcal R_\gamma^T}{12}
-X_\gamma^T(\mathbf b)
\right].
}
\tag{28}
\]
These are actual marked-current relations for the parent return source. The degree-one boundary is the specified chain (19), not an unnamed vanishing assertion.

Apply the construction separately to the two original states \(b_i=W_i\mathcal B_i\), and then add their complete chains. This gives the same formulas for the sum of the two marked returns. No relation between their scalar traces is used in the construction. The original \(\gamma\) remains on the left, including when it is a nonunit. Neither the fact that \(b_i\) is primal nor the coefficient torsion of \(E_e\) removes the right side.

## A global current comparison for the translation contact

The node operator \(T\) is local. To relate its defect to actual global labels, retain the original outgoing invariant-vector current \(\mathsf D=J_{D_E}\). Write its complete actions as
\[
a_{\mathsf D}=T+K_O,\qquad
B_{\mathsf D}=B_D.
\tag{29}
\]
Here \(K_O\) contains all the remaining node Virasoro modes and coordinate terms; none is dropped on an arbitrary witness input. At each other mark, \(B_D\) includes the actual \(W_p\)-action. When \(\mathsf D\) is regular at the remaining vacuum marks, their vacuum actions vanish, but the action on \(b_i\) remains the actual \(W_i b_i=W_i^2\mathcal B_i\).

Since \([\mathsf D,\Gamma_a]\) is an actual outgoing current,
\[
a_{[\mathsf D,\Gamma_a]}
=[T+K_O,a_a],
\qquad
B_{[\mathsf D,\Gamma_a]}=[B_D,B_a].
\tag{30}
\]
Consequently
\[
[T,a_a]
=a_{[\mathsf D,\Gamma_a]}-[K_O,a_a].
\tag{31}
\]
The difference between node translation and the global current thus retains both the positive node correction and the full other-mark commutator.

There is an explicit degree-two coherence. Retain in the free resolution a lift of the actual enveloping relation
\[
e_{\Gamma_a}\mathsf D-e_{\mathsf D}\Gamma_a
+e_{[\mathsf D,\Gamma_a]}.
\]
Its augmentation-ideal differential is zero because
\(\Gamma_a\mathsf D-\mathsf D\Gamma_a+[\mathsf D,\Gamma_a]=0\).
Write the corresponding two-chain as
\(K(\mathsf D,\Gamma_a;m)\), with orientation
\[
\boxed{
dK(\mathsf D,\Gamma_a;m)
=
[\Gamma_a;\rho(\mathsf D)m]
-[\mathsf D;\rho(\Gamma_a)m]
+[[\mathsf D,\Gamma_a];m].
}
\tag{32}
\]
Such a relation cell may be included explicitly and the free resolution then completed. This does not assume that an uncorrected Lie exterior complex computes all current homology.

Put \(m_a=\mathbf b\otimes v_a/12\), and define in the larger coefficient source
\[
\begin{aligned}
K_\gamma(\mathbf b)
&=\sum_aK(\mathsf D,\Gamma_a;m_a),\\
J_\gamma(\mathbf b)
&=\sum_a[[\mathsf D,\Gamma_a];m_a],\\
V_\gamma(\mathbf b)
&=\sum_a
\left[
\Gamma_a;\
B_D\mathbf b\otimes v_a/12
+\mathbf b\otimes K_Ov_a/12
\right].
\end{aligned}
\tag{33}
\]
Summing (32) gives the exact degree-one identity
\[
\boxed{
H_\gamma^T(\mathbf b)
=
dK_\gamma(\mathbf b)
+[\mathsf D;dH_\gamma(\mathbf b)]
-J_\gamma(\mathbf b)
-V_\gamma(\mathbf b).
}
\tag{34}
\]
The occurrence of
\[
dH_\gamma(\mathbf b)
=
\gamma\,\mathbf b\otimes e
+\mathbf b\otimes\mathcal R_\gamma/12
+X_\gamma(\mathbf b)
\]
inside (34) retains the original period and branch terms. The individual chains on the right can require the larger module \(\tfrac13S\). Their sum is the intrinsic selected chain on the left; their individual domains are not changed by that equality.

## The marked domain connecting map

Because the primal branch module is \(R\)-flat, the intrinsic coefficient extension gives an exact sequence of actual current modules
\[
\boxed{
0\longrightarrow
M_e:=\mathcal B\otimes_RL_e
\longrightarrow
M_{\rm big}:=\mathcal B\otimes_R\tfrac13S
\longrightarrow
M_Q:=\mathcal B\otimes_RQ_\omega
\longrightarrow0,
}
\tag{35}
\]
where
\[
Q_\omega=S/(3S+I).
\]
The free-resolution functor (14) makes (35) degreewise exact and supplies its connecting map
\[
\partial_{\rm dom}:H_1C(M_Q)\longrightarrow H_0C(M_e).
\tag{36}
\]
All higher terms of the actual current resolution remain.

For the quotient convention \(q(v/3)=\bar v\), the coefficient of (15) projects as
\[
q(v_a/12)=\tfrac14\bar v_a.
\]
The factor \(1/4\) is a unit and equals one on the three-torsion quotient, but the original factor twelve remains in every integral lift. Define
\[
\overline H_\gamma(\mathbf b)
=\sum_a[\Gamma_a;\mathbf b\otimes\tfrac14\bar v_a].
\tag{37}
\]
Let
\[
P_\gamma(\mathbf b)
=
\mathbf b\otimes\mathcal R_\gamma/12
+X_\gamma(\mathbf b).
\tag{38}
\]
Then the exact quotient differential is
\[
\boxed{
d\,\overline H_\gamma(\mathbf b)
=\overline{P_\gamma(\mathbf b)}.
}
\tag{39}
\]
The ordinary circle differential of \(Q_\omega\) is zero, but neither the elliptic period nor the other-mark action in (38) is an ordinary circle on that quotient. Both remain in (39). In particular, the quotient insertion at the node does not quotient the original primal branch factors.

If the right side of (39) is zero, then
\[
\boxed{
\partial_{\rm dom}[\overline H_\gamma(\mathbf b)]
=
[\gamma\,\mathbf b\otimes e+P_\gamma(\mathbf b)].
}
\tag{40}
\]
More generally, suppose an actual prescribed correction
\(c_Q\in C_1(M_Q)\) satisfies
\[
dc_Q=-\overline{P_\gamma(\mathbf b)}.
\]
Choose its actual lift \(\widetilde c\in C_1(M_{\rm big})\). Then
\[
\boxed{
\partial_{\rm dom}
[\overline H_\gamma(\mathbf b)+c_Q]
=
[\gamma\,\mathbf b\otimes e
+P_\gamma(\mathbf b)+d\widetilde c].
}
\tag{41}
\]
The representative on the right belongs to \(M_e\) precisely because the projected differential is zero. Different lifts of the same correction change it by an \(M_e\)-boundary. Existence of such a correction with the required geometric and marked properties is not inferred from the circle witness.

## Translation of a chosen connecting representative

For a specified finite one-chain
\[
h=\sum_r[\xi_r;m_r]\in C_1(M_{\rm big}),
\]
translate only its node coefficient:
\[
t h=\sum_r[\xi_r;(1\otimes T)m_r]\in C_1(M_e).
\tag{42}
\]
This is defined on the named free-resolution generators. It is not asserted to be a \(U\)-linear coefficient map or a canonical chain endomorphism. Define its exact defect by
\[
\kappa_T(h)
=\sum_r[\,1\otimes T,\rho(\xi_r)\,]m_r
\in M_e.
\tag{43}
\]
Every summand lies in \(M_e\), because \(1\otimes T\) maps \(M_{\rm big}\) into \(M_e\) and all actual current actions preserve \(M_e\). The chain identity is
\[
\boxed{
d(t h)=(1\otimes T)\,dh-\kappa_T(h).
}
\tag{44}
\]
For the witness chain, (44) is exactly (20).

If \(\bar h\) is an actual quotient cycle and \(F=dh\in M_e\) represents its domain connecting image, then
\[
\boxed{
(1\otimes T)F-\kappa_T(h)=d(t h).
}
\tag{45}
\]
Thus translation of the chosen connecting representative retains its current-label defect. It is not a well-defined translation action on ordinary coinvariants with that defect omitted.

For the corrected chain in (41), formula (45) gives the explicit selected relation
\[
\begin{aligned}
d\,t(H_\gamma+\widetilde c)
={}&\gamma\,\mathbf b\otimes Te
+(1\otimes T)\bigl(P_\gamma+d\widetilde c\bigr)\\
&-\kappa_T(H_\gamma+\widetilde c).
\end{aligned}
\tag{46}
\]
The original scalar, the full correction, and the actual chosen lift all remain.

The global comparison (34) also projects to the quotient source. Since the translated chain has zero quotient coefficient, it gives
\[
\boxed{
d\overline K_\gamma
=
\overline J_\gamma+\overline V_\gamma
-[\mathsf D;d\overline H_\gamma].
}
\tag{47}
\]
For the actual stress current \(\mathsf D\), its node action is zero on \(Q_\omega\), so the quotient of \(V_\gamma\) retains the branch action \(B_D\mathbf b\). Equation (47) is a concrete degree-two current relation involving those branch terms. It is not a claim that \(\overline H_\gamma\) is a cycle or has been filled.

## The finite source supplied to the marked return

For each original \(b_i=W_i\mathcal B_i\), the construction supplies the actual chain (19) and its complete boundary (20), equivalently (26). Its node translation contact is the explicit finite sum (24). Its branch contribution is (21), with every term of (6). Its untranslated domain component and any corrected connecting image are (39)–(41). The actual outgoing invariant-vector current supplies the two-chain coherence (34) and (47).

All sums have finite state support for the fixed witness and the actual branch state. Finite pole order bounds the creation modes, and truncation bounds the remaining modes on those inputs. Formal elliptic coefficient series remain as their original coefficients; at a fixed jet they are finite as well. This does not replace the retained fields by finite collections of zero-mode observations.

The equations give a full-current relation for \(\gamma\) times the named marked return. They do not cancel \(\gamma\), remove the period, replace \(b_i\) by a scalar, or assert annihilation of the original relative multipoint evaluation. Those further conclusions require an actual relation on the displayed correction terms.
