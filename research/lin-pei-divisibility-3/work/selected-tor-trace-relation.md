# The selected Tor trace relation

The named class \(\eta_A=[A/3]\), \(A=L_{-2}^2 1\), now has two concrete source mechanisms. The literal holomorphic witness has an exact mixed-domain connecting class, and an actual divided-center operator transfers \(\eta_A\) to the normalizer defect of a specified outgoing-current primitive. Neither mechanism cancels the original clearing scalar or proves the required physical trace vanishing.

The complete original \(S\to L_e\to E_e\) current triangle and the numerator map \(\operatorname{num}_3\) are retained. The new constructions below are author derivations awaiting independent review. The accepted current, coefficient, and separating-source results are inputs, not re-audited.

## The actual selected class and its trace

Work over the original DVR \(R\) above three. Set
\[
I=I_\omega,\qquad
L_e=S+\frac1{12}I=S+\frac13I,\qquad
E_e=L_e/S.
\tag{1}
\]
The equality uses that four is a unit. The two marked classes are
\[
\eta_\omega=[\omega/3]=[4e],\qquad
\eta_A=[A/3]=[4L_{-2}e]\in E_e[3].
\tag{2}
\]
Their actual coefficient boundary sends them to \(\omega\bmod3S\) and \(A\bmod3S\).

Let \(\Gamma_R\) be the full original outgoing-current envelope and let \(P_\bullet\) be a free right-current resolution. Use
\[
C(M)=P_\bullet\otimes_{\Gamma_R}M.
\tag{3}
\]
The actual coefficient sequence gives
\[
C(S)\longrightarrow C(L_e)\longrightarrow C(E_e)\longrightarrow.
\tag{4}
\]
Freeness over the current envelope makes this a valid coefficient triangle without requiring that envelope to be \(R\)-flat.

The original elliptic Ward transport sends
\[
\delta_t\eta_\omega=-\eta_A.
\tag{5}
\]
The negative separating modulus bridge therefore contributes \(1\otimes\eta_A\). Its original relative trace is normalized by
\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad [u/3]\longmapsto u\bmod3R.
\tag{6}
\]
This is not multiplication by three in \(K/R\). With the first original vacuum evaluator, the selected value is
\[
\boxed{\quad
\operatorname{num}_3\!
\left(\epsilon_1(1)\epsilon_{2,\mathrm{rel}}(\eta_A)\right)
=\epsilon_1(1)\epsilon_2(A)\bmod3R.
\quad}
\tag{7}
\]
On the supplied supersingular chart this reduces to \(2na_n^2\). The desired scalar conclusion requires the vanishing of this original evaluated class. It does not require the vanishing of every class in (4).

## The current Tor edge cannot silently lose the mark

The [actual current Tor calculation](current-image-tor.md), with its [explicit chain construction](current-tor-transgression.md), gives a stronger exact comparison than ordinary coefficient reduction. Use the cone of \(C(S)\to C(L_e)\), with the original inclusion in its differential. Since \(3C(E_e)=0\), a class represented by \(b\bmod S\) has the Tor lift represented by
\[
j([b])=(0,3b\bmod3S).
\tag{8}
\]
The differential of its integral lift is \(3(b,0)\). Consequently the original coefficient Bockstein satisfies
\[
\boxed{\quad \beta\,j=\mathrm{id}
\quad\text{on }H_0(C(E_e)).\quad}
\tag{9}
\]
The sign is positive in this cone convention.

Thus the selected Tor edge is split injective in the full free-resolution current source. It cannot disappear merely because an underived reduction or an own-current comparison omits a coefficient. This does not assert that \(\eta_A\) is nonzero in current homology: actual current relations can still act on it. It says that an argument losing its Tor edge must supply the corresponding relation or trace comparison in the full source.

For the scalar target (7), a trace-zero class suffices. No stronger universal current-class vanishing is imposed.

## An exact mixed-domain quotient

Define
\[
K=3L_e=3S+I,\qquad
Q_\omega=S/K.
\tag{10}
\]
There is an actual mode-, Hasse-, and coordinate-compatible coefficient sequence
\[
\boxed{\quad
0\longrightarrow L_e
\longrightarrow \tfrac13S
\longrightarrow Q_\omega
\longrightarrow0,
\qquad
v/3\longmapsto v\bmod K.
\quad}
\tag{11}
\]
The middle module is not declared to be an integral vertex order or a physical dual lattice. Its fractional vacuum remains part of the coefficient data.

The quotient \(Q_\omega\) is a characteristic-three vertex quotient with vanishing conformal vector. Since \(\omega_1=L_0\), its nonzero homogeneous pieces can occur only in weights divisible by three. Since the ordinary translation and all Virasoro modes vanish, the weight commutator identity shows that its fields have only modes with indices
\[
j\equiv-1\pmod3.
\tag{12}
\]
Its Hasse translations may survive at orders divisible by three; they are not discarded.

The ordinary circle differential on this quotient is identically zero. A surviving left state has weight \(3h\). Lucas's binomial identity makes \(\binom{3h}{j}\) zero modulo three unless \(3\mid j\), whereas the circle mode \(u_{j-2}\) can survive only if \(j\equiv1\pmod3\). The two conditions are disjoint.

This is a full-state statement about \(Q_\omega\), not an equality inferred from finitely many vacuum zero modes.

## The exact holomorphic mixed-domain obstruction

Let the literal cleared holomorphic witness be
\[
\gamma\omega=\sum_i u_i\circ v_i
\quad\text{in }S,
\qquad 0\ne\gamma\in R.
\tag{13}
\]
Every inhomogeneous output component is retained. Because the quotient circle differential is zero, (11) gives the canonical connecting map
\[
\boxed{\quad
\delta_\circ:
\bigoplus_h S_h\otimes_R Q_\omega
\longrightarrow L_e/O(S;L_e),
\qquad
u\otimes\bar v\longmapsto[(u\circ v)/3].
\quad}
\tag{14}
\]
The [mixed-domain construction](holomorphic-mixed-domain.md) proves its balancing and independence of lifts. The original witness maps to
\[
\boxed{\quad
\mathfrak o_\gamma=[\gamma\omega/3]
\in L_e/O(S;L_e).
\quad}
\tag{15}
\]
Changing the witness by an actual full-state circle cycle does not change this class.

Its vanishing is equivalent to the existence of a circle witness for the **same** \(\gamma\omega\) with every right factor satisfying
\[
v_i\in K,\qquad\text{equivalently }v_i/3\in L_e.
\tag{16}
\]
This is the exact integral mixed-domain requirement. The class is killed by three; it is not therefore zero.

Every right factor of weight prime to three already satisfies (16), since \(hS_h\subset I\). Only right weights \(0,3,6,\ldots\) can contribute to the domain obstruction. A finite state matrix in the companion retains all output components and the same scalar \(\gamma\).

Writing
\[
\mathfrak a_{\rm hol}=\{\gamma:\gamma\omega\in O(S)\},
\qquad
\mathfrak a_{\rm mix}=\{\gamma:\gamma\omega\in O(S,K)\},
\]
the exact marked obstruction is the quotient of ideals
\[
3\mathfrak a_{\rm hol}
\subseteq\mathfrak a_{\rm mix}
\subseteq\mathfrak a_{\rm hol}.
\tag{17}
\]
No nonunit is cancelled.

There is a sharp conditional detector. If
\[
S_1=0,\qquad I_0\subseteq3R1,
\tag{18}
\]
then the weight-two part of every mixed circle belongs to \(S_2\). Weight-two projection therefore detects
\[
\mathfrak o_\gamma\longmapsto
\gamma\omega\bmod3S_2.
\tag{19}
\]
The conformal vector is primitive, so a unit \(\gamma\) cannot have a mixed primitive under (18). This is a general source obstruction, not a family survey. It keeps all higher components in the original state relation.

The weight-one channel is not suppressed in the general case. Assuming only \(I_0\subseteq3R1\), put
\[
P_2(S_1)=\sum_{h\geq1}(S_h)_{h-2}S_1.
\]
The exact weight-two row space is
\[
\pi_2O(S,K)=3S_2+P_2(S_1).
\tag{19a}
\]
Thus this actual additional channel must remain when \(S_1\ne0\); the sharper obstruction (19) is used only with its stated hypotheses.

Under the same hypotheses (18), the actual vacuum row is also retained:
\[
U_2=\gamma\omega/2,\qquad
d\bigl(W-U_2\otimes1\bigr)=-(\gamma/2)T\omega.
\tag{20}
\]
If \(\gamma\in3R\), that entire row can be written
\[
U_2\otimes1=(\gamma/6)\omega\otimes3\,1
\]
in the good right-factor domain. Its descendant is not dropped, and the remaining resonant rows still have to be filled.

## Transport through the actual elliptic correction

The mixed circle construction is not yet an outgoing-current identity. The fixed original elliptic transport has
\[
d\Gamma_\gamma=\gamma\omega+\mathcal R_\gamma,
\tag{21}
\]
where \(\mathcal R_\gamma\) contains the complete period, descendant, and endpoint correction.

In the larger module \(\tfrac13S\), division of the original coefficients gives the actual chain
\[
d(\Gamma_\gamma/3)
=\gamma\omega/3+\mathcal R_\gamma/3.
\tag{22}
\]
Its projection to \(C(Q_\omega)\) has differential
\[
d\,\overline{\Gamma_\gamma/3}
=\overline{\mathcal R_\gamma/3}.
\tag{23}
\]
The vanishing circle differential of \(Q_\omega\) does not make the right side zero. Full Hasse currents on this Frobenius-type quotient can retain a Cartier period of a second-kind current.

If the exact obstruction (15) is filled and the complete elliptic transport is lifted in \(L_e\), then in the relative source
\[
d\bar\Gamma_\gamma^{\rm mix}
=\gamma\eta_\omega+\bar{\mathcal R}_\gamma^{\rm mix}.
\tag{24}
\]
Applying the actual Ward chain operator and (5) gives
\[
\boxed{\quad
\gamma[\eta_A]
=
[\delta_t\bar{\mathcal R}_\gamma^{\rm mix}]
\quad\text{in the full relative current source.}
\quad}
\tag{25}
\]
The boundary \(d(\delta_t\bar\Gamma_\gamma^{\rm mix})\) is retained before passing to homology.

Equation (25) is the precise trace equation obtainable from such a witness. Under the original evaluator it says that \(\gamma\) times (7) equals the normalized original trace of the differentiated correction. A unit \(\gamma\) would still require that correction's selected trace to vanish. A nonunit \(\gamma\) is not cancelled; when \(\gamma\in3R\), its action on the selected three-torsion class already vanishes.

## A genuine divided-center transfer

There is a second concrete route to the same class. Put
\[
C=L_{-2}^3 1,\qquad
D_5=C_5/3,\qquad
B_{\rm Vir}=L_{-4}1.
\tag{26}
\]
The actual singular divided operator preserves the intrinsic selected module. The completed calculation in [the normal divided-current relation](normal-divided-current-relation.md) gives
\[
\boxed{\quad
D_5\eta_A=\eta_B,\qquad
D_5\eta_B=-\eta_A,
\qquad
\eta_B=[B_{\rm Vir}/3].
\quad}
\tag{27}
\]
This is an invertible coefficient block. It is not yet an endomorphism of current coinvariants.

The actual global invariant-vector current \(J_{D_E}\) has a specified primitive
\[
\mathcal P_B=2\gamma_{D_E}(Te),
\qquad
d\mathcal P_B=B_{\rm Vir}/3+16n\,1.
\tag{28}
\]
The vacuum contact is retained. In \(C(E_e)\), equation (28) makes \(\eta_B\) an actual boundary.

Let \(\xi=J_{D_E}\), and define the actual finite module return
\[
\mathcal E_5=[D_5,\rho(\xi)](2Te)\in L_e.
\tag{29}
\]
Since \(D_5\) preserves both \(S\) and \(L_e\), this also defines a relative coefficient. Applying the operator to (28), while keeping the current term \(\rho(\xi)D_5(2Te)\), gives
\[
\boxed{\quad
[\eta_A]=-[\mathcal E_5]
\quad\text{in }H_0(C(E_e)).
\quad}
\tag{30}
\]
The current term is an actual boundary; no assertion that \(D_5\) preserves all boundaries is used.

Consequently the original physical trace obeys the genuine identity
\[
\boxed{\quad
\operatorname{num}_3
\bigl(\epsilon_1(1)\epsilon_{2,\rm rel}(\eta_A)\bigr)
=
-\operatorname{num}_3
\bigl(\epsilon_1(1)\epsilon_{2,\rm rel}(\mathcal E_5)\bigr).
\quad}
\tag{31}
\]
This transfers the desired trace to a named finite commutator defect on the literal current primitive. It does not show that the right side vanishes.

## The marked return in the global comparison

The defect in (29) has explicit integral Hasse labels. In the retained coordinate, write
\[
\xi=J_{p(z)}(\omega).
\]
Then the local commutator is
\[
\boxed{\quad
[D_5,\xi]
=
\sum_{j=0}^{5}\binom5j
J_{z^{5-j}p(z)}
\left(C_j\omega/3\right).
\quad}
\tag{32}
\]
Each displayed state is integral: it is an actual singular divided-center state, not an unlabelled matrix coefficient. The original first divided contact and all translation terms remain.

The kernel \(z^5\) is not globally regular away from the original marking. Its completed divided-center current has additional poles at the branch marks, and creates the actual state \(d_3=C/3\) there. Those marked returns and the opposite endpoint must be included in any global use of (32).

The needed conclusion is that the complete marked return in the global completion of (32) has zero original normalized trace. An actual outgoing boundary for \(\mathcal E_5\) would suffice, but is stronger than necessary. Merely observing the unit block (27), or treating \(D_5\) as a boundary-preserving endomorphism, would omit precisely the remaining source contribution.

The conormal lift-action and multiplication-syzygy maps from [the selected current-kernel construction](selected-current-kernel-action.md) apply to this completion. They retain the scalar-current interaction and the original numerator normalization. No quotient-dual cap or new integral vertex order is substituted.

## The divided horizontal homotopy has a domain component

The same mixed-domain quotient controls the actual horizontal carrier on the separating family. Suppose the retained primal chain relation is
\[
(g-1)h_1+z^2h_2=d k.
\tag{33}
\]
For the actual separating comparison one may take the named Cartan homotopy \(k=r_1=a_1-(\alpha+z^2)a_2\) from [the smoothing Cartan construction](smoothing-cartan-homotopy.md), with all of its original current labels. If (33) is initially supplied only in the residual presentation, choose lifts of the entire named finite row and retain
\[
\widetilde a-d\widetilde k=3r,
\tag{33a}
\]
where \(\widetilde a\) lifts its left side. No integral group action on an unstable coefficient lift is assumed. The defect \(r\) is part of the original current coefficient data.

The positive stress coefficients \(h_i\) admit lifts \(b_i=h_i/3\) in the sum of single-\(L_e\) insertions. The chain \(\widetilde k/3\) exists in the corresponding \(\tfrac13S\) coefficient module, but need not belong to the selected \(L_e\) domain. Its image in the tensor version of \(Q_\omega\) is a genuine current cycle. Before projecting to \(E_e\), its coefficient connecting representative is \(\widetilde a/3-r\). After that projection, the primal term \(r\) vanishes and the map gives
\[
\boxed{\quad
\partial_{\rm dom}[\overline{\widetilde k/3}]
=
[(g-1)b_1+z^2b_2].
\quad}
\tag{34}
\]
This is the lifted horizontal relation with its actual current-domain correction. It is not obtained by declaring \(k/3\) integral.

There is also a canonical formulation entirely over the residual base, avoiding a choice of integral lift of the group action. Let \(\mathcal M\) be the primal four-mark coefficient module and \(\mathcal L\) the original sum of single-\(L_e\) insertions. Set
\[
E_{\rm orb}=\mathcal L/\mathcal M,\qquad
F_{\rm orb}=(\tfrac13\mathcal M)/\mathcal M
 \cong\mathcal M/3\mathcal M,\qquad
Q_{\rm orb}=(\tfrac13\mathcal M)/\mathcal L.
\]
The actual original-current sequence
\[
0\longrightarrow E_{\rm orb}\longrightarrow F_{\rm orb}
\longrightarrow Q_{\rm orb}\longrightarrow0
\tag{34a}
\]
identifies the given residual chain \(k\) canonically with \(k/3\) in \(C_1(F_{\rm orb})\). Its image in \(C_1(Q_{\rm orb})\) is a cycle, and its exact relative connecting map is
\[
\boxed{\quad
\partial_{\rm rel}[\overline{k/3}]
=(g-1)\eta_{h_1}+z^2\eta_{h_2}.
\quad}
\tag{34b}
\]
This is the relative version of (34). An integral lift recovers the primal defect \(r\) from (33a) in the larger cone; it is not discarded from that comparison.

Exactness makes the remaining condition precise: the connecting image in (34b) vanishes if and only if the quotient-cycle class comes from \(H_1(C(F_{\rm orb}))\). Requiring the quotient cycle itself to be zero would be stronger. For the selected scalar target, vanishing of the original normalized trace of the connecting image is weaker still; that is the needed condition.

The stress labels in \(k\) vanish in the quotient's own Frobenius current algebra. Their original-current conormal and higher-Tor contribution therefore must remain when comparing that algebra with the original one. The fact that the Frobenius-twisted Artin family is constant does not remove (34). Its possible Cartier-period return is precisely where a new geometric comparison would have to act.

There is an explicit degree-two example of this retained correction. Use the actual overlap current \(j\) and the fractional vacuum \(q_0=[v/3]\in F_{\rm orb}\). The source calculation in [the smoothing transgression](selected-smoothing-transgression.md) gives, in its bar-sign convention,
\[
d([j\mid j^2]q_0)
=-[j^3]q_0+[j]\eta_{j^2v},
\qquad
d([j]\eta_{j^2v})=-\eta_{j^3v}.
\tag{35}
\]
The positive Virasoro coefficient \(j^2v\) lies in the conformal ideal, so the middle chain has coefficients in \(E_{\rm orb}\). It vanishes after projection to the own-current Frobenius quotient, but remains in the original-current lift. Thus a two-bar filling of \([j^3]q_0\) in the quotient retains the named current-bearing correction \([j]\eta_{j^2v}\) upstairs.

These are literal labelled rows in the full construction, not a claim that an unresolved relative bar computes all Tor. The original p-center cycle \([j^3-j^{[3]}]v\) and its comparison terms remain. In particular \(j^2v\) is not replaced by \(A\) alone; the full global current and all its state coefficients are kept.

## The remaining trace relation

The completed source mechanisms are (14), (25), (30), and (34). The split Tor edge (9) ensures that ordinary reduction cannot silently lose the selected current image.

No physical trace identity has yet annihilated the right side of (31), nor the differentiated elliptic correction in (25). The precise remaining task is to prove zero original \(\operatorname{num}_3\)-trace for the complete marked return of those named rows. Such a result may be weaker than current-class vanishing, and must preserve the literal \(\gamma\), the vacuum contact, every module channel, and all conormal and multiplication syzygies.
