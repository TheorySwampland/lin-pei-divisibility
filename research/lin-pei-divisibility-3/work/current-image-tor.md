# The full-current image of the selected coefficient Tor bridge

Thirteenth-batch research, 2026-10-28. The coefficient Tor bridge has a split-injective image after the **original integral derived current construction**, once its input is taken in the original relative-current homology. Its left inverse is the explicit universal-coefficient Bockstein. This is a derived-source calculation, not an assumption that coefficient Tor injects into current homology.

Consequently, the selected edge carried by \([A/3]\), \(A=L_{-2}^2\mathbf1\), cannot disappear merely through coefficient reduction or a smaller ordinary reduced-current model. Removing it requires an actual boundary, or an actual trace-annihilating comparison, for the original relative-current class. The finite separating problem is thereby reduced to specified normal-current equations below. No such boundary is established in this record.

The [entry](../ENTRY.md) was read in full. These are author derivations awaiting independent review. The [aggregate node calculation](aggregate-interlayer-evaluator.md), its coordinate cancellation, and its numerator normalization are accepted inputs and are not recomputed. The companion [current transgression note](current-tor-transgression.md) derives the free-resolution formulas, ordinary reduced-current comparison, and low-degree current rows. No unitarity, flatness of the outgoing-current algebra, or perfect residual form is assumed.

## The actual finite-family coefficient module

Use an integral lift of the finite separating family underlying [separating-current-jet.md](separating-current-jet.md), with an \(R\)-flat finite parameter algebra \(\widetilde{\mathcal A}\). Its characteristic-three Artin chart is
\[
\mathcal A_0=(R/3R)[\alpha,z]/(\alpha^3,z^3);
\]
further residue-field reduction gives the accepted \(k\)-chart. The original full-Hasse outgoing-current algebra and its envelope are denoted
\[
\mathfrak l_{\widetilde{\mathcal A}}(S),\qquad
\Gamma=\mathcal U(\mathfrak l_{\widetilde{\mathcal A}}(S)).
\tag{1}
\]
All original state relations, pole coefficients, marked branches, and nonvacuum insertion grades are retained. A cofinite own-current comparison is a subsequent map, with its derived correction; it is not built into (1) by declaring a quasi-isomorphism.

For one selected insertion put
\[
L_e=S+\frac1{12}I_\omega=S+\frac13I_\omega,
\qquad E_e=L_e/S,
\tag{2}
\]
where the second equality is local at three. The full Hasse/coordinate ideal \(I_\omega\) and \(L_e\) are the accepted actual modules. Thus \(3E_e=0\).

For the four-mark family, a permutation-stable version is
\[
M=S^{\otimes4},\qquad
I_{\rm Vir}=\sum_{i=1}^4
S^{\otimes(i-1)}\otimes I_\omega\otimes S^{\otimes(4-i)},
\]
\[
L=M+\frac13 I_{\rm Vir},\qquad E=L/M.
\tag{3}
\]
This is the sum of the actual single bounded-dual legs, not a tensor product allowing arbitrary multiple-dual denominators. It is stable under the original currents, coordinates, and mark permutations. Each finite state grade of \(M,L\) is \(R\)-free, and \(3E=0\). The same argument below applies either to (2), with the other marked modules retained, or to (3).

The actual finite-family realization of this hull and its orbit-sum current row is recorded in [horizontal-smoothing-comparison.md](horizontal-smoothing-comparison.md#the-orbit-sum-bounded-dual-hull). An ordinary image killing the primal \(h_1,h_2\) in \(L/3L\) is kept separate from their coefficient Tor lifts.

Multiplication by three gives the exact coefficient boundary
\[
\theta:E\longrightarrow M/3M,\qquad
[b]\longmapsto3b\pmod{3M}.
\tag{4}
\]
It is injective and has image
\[
J=(I_{\rm Vir}+3M)/3M.
\tag{5}
\]
For a single leg this is the actual reduced conformal ideal
\[
J_\omega=(I_\omega+3S)/3S.
\tag{6}
\]
Thus the Tor coefficient is an actual current module, not an unrelated vector space. In particular,
\[
\theta(\eta_\omega)=\bar\omega,\qquad
\theta(\eta_A)=\bar A,\qquad
\eta_\omega=[\omega/3],\quad \eta_A=[A/3].
\tag{7}
\]

## A current resolution retaining the original algebra

Choose a free right \(\Gamma\)-resolution \(P_\bullet\to\widetilde{\mathcal A}\) of the actual trivial outgoing-current module. Its generators and relations are those of (1); a free or semi-free refinement retains every coefficient syzygy. No ordinary Chevalley complex over a nonflat current module is silently substituted.

For \(X=M,L,E\), put
\[
C_X=P_\bullet\otimes_\Gamma X.
\tag{8}
\]
Each term is a direct sum of copies of the original insertion module \(X\). Therefore the actual coefficient sequence gives a termwise exact sequence
\[
0\longrightarrow C_M\longrightarrow C_L\longrightarrow C_E
\longrightarrow0.
\tag{9}
\]
The first two complexes are termwise \(R\)-flat, while
\[
\boxed{3C_E=0\quad\text{on the nose}.}
\tag{10}
\]
These properties do not require \(\Gamma\) to be \(R\)-flat.

Use the actual cone, in homological degree,
\[
D=\operatorname{Cone}(C_M\longrightarrow C_L),\qquad
D_j=(C_L)_j\oplus(C_M)_{j-1},
\]
\[
d_D(\ell,s)=(d\ell+i(s),-ds).
\tag{11}
\]
It is an \(R\)-flat model of the original relative current complex \(C_E\). Hence \(D/3D\) computes its derived coefficient reduction.

The degree-one bridge from (4) is the strict chain map
\[
j:C_E[1]\longrightarrow D/3D,\qquad
e\longmapsto(0,\theta(e)).
\tag{12}
\]
Current-linearity of \(\theta\) is part of the actual module construction. Thus (12) descends through all original outgoing-current boundaries; it is not merely a map of coefficient spaces.

## The explicit left inverse

The coefficient sequence
\[
0\longrightarrow D\xrightarrow{\,3\,}D
\longrightarrow D/3D\longrightarrow0
\]
gives the universal-coefficient Bockstein
\[
\beta:H_1(D/3D)\longrightarrow H_0(D)[3]
=H_0(C_E).
\tag{13}
\]
The last equality uses (10).

Its value on the original Tor bridge is completely explicit. Let \(e=b\bmod M\in E\), with \(b\in L\). Since \(3e=0\), \(3b\in M\), and
\[
j(e)=(0,3b\bmod3M).
\]
Its integral lift in \(D_1\) has differential
\[
d_D(0,3b)=3(b,0).
\tag{14}
\]
Therefore
\[
\boxed{
\beta\circ j=\operatorname{id}_{H_0(C_E)}.
}
\tag{15}
\]
The sign is positive for the convention (11). In particular,
\[
\boxed{
H_0(C_E)\xrightarrow{\ j\ }H_1(D/3D)
\text{ is split injective.}
}
\tag{16}
\]

This does not assert that every nonzero coefficient in \(E\) has a nonzero current class. Such a coefficient may already be an actual boundary in \(C_E\). It says that **after** taking its original full relative-current class, the coefficient Tor edge cannot erase it. In particular,
\[
j([\eta_A])=0
\quad\Longleftrightarrow\quad
[\eta_A]=0\text{ in }H_0(C_E).
\tag{17}
\]

There is also an exact state-level test using the actual domain of the currents. Write \(I=I_\omega\) in one leg, or \(I=I_{\rm Vir}\) in (3). Since \(E\cong I/(I\cap3M)\), ordinary degree-zero derived coinvariants give
\[
H_0(C_E)=
\frac{I}{(I\cap3M)+\mathfrak l_{\widetilde{\mathcal A}}(S)\,I}.
\tag{17a}
\]
For a specified \(X\in I\),
\[
\boxed{
[\eta_X]=0
\quad\Longleftrightarrow\quad
X\in3M+\mathfrak l_{\widetilde{\mathcal A}}(S)\,I.
}
\tag{17b}
\]
The current labels and insertion coefficients in this formula are the full original ones. The domain is \(I\), not all of \(M\). In particular, the normal selected boundary test is membership of \(\alpha z^2A\) in the right side of (17b) for the actual finite-family current algebra. A finite list of vacuum-block mode identities is not that membership test.

An equivalent description of the splitting uses (10): the coefficient Koszul complex for three has zero scalar differential on \(C_E\). The proof (14) is preferable because it identifies the precise original marked bridge and its sign without choosing a state decomposition or a new pairing.

## Why a smaller reduced-current transgression is different

Reducing the coefficient inclusion gives the actual two-extension
\[
0\longrightarrow J\longrightarrow\bar M
\longrightarrow\bar L\longrightarrow J\longrightarrow0,
\qquad
\bar M=M/3M,\quad\bar L=L/3L.
\tag{18}
\]
Let \(C=\bar M/J\). Over an ordinary reduced current envelope \(\bar\Gamma\), a free resolution gives a two-row spectral sequence. Its possible edge differential has the form
\[
d_2:
\operatorname{Tor}^{\bar\Gamma}_2(\mathcal A_0,J)
\longrightarrow H_0C_{\bar\Gamma}(J).
\tag{19}
\]
For an actual cycle \(z\) in degree two, lift it to \(\ell\) with coefficients in \(\bar L\), then lift \(d\ell\) through \(\bar M\), say \(i(s)=d\ell\). The differential is represented by
\[
d_2[z]=[ds].
\tag{20}
\]
In particular, its image maps to zero in the primal current homology of \(\bar M\).

Formula (20) is valid in its stated reduced-current model. It is not permission to delete the comparison between that model and the original integral current construction. The original source uses the derived algebra
\[
\Gamma\otimes_R^{\mathbf L}R/3R
\tag{21}
\]
and retains its higher coefficient homology. The explicit original edge (15) must survive that comparison. A proposed transgression annihilating the original marked edge while its class in \(H_0(C_E)\) survives contradicts (14).

This distinction is relevant even when the ordinary reduced current algebra has a convenient finite presentation. Passing to it may be useful, but its comparison cone, coefficient Tor, and state-module maps must remain in the computation.

## The boundary current observation is already honest

At the normalization of the separating boundary, the existing product of primal elliptic evaluators restricts to the actual relative-current evaluator of \(E_e\). It kills full outgoing-current boundaries. Its value on the selected relative class is
\[
\epsilon_{\rm rel}(\eta_A)
=[\epsilon(A)/3]\in(3^{-1}R)/R.
\tag{22}
\]
Composing with the numerator isomorphism
\[
\operatorname{num}_3:[b/3]\longmapsto b\bmod3R
\]
and the first original vacuum evaluation gives, after residue-field reduction,
\[
\operatorname{num}_3\bigl(
\epsilon_1(\mathbf1)\epsilon_{\rm rel}(\eta_A)\bigr)
=-na_n^2.
\tag{23}
\]
The full-current Tor edge has the same detector by composing (22) with its left inverse \(\beta\).

Thus on the hypothetical active branch \(3\nmid n\), \(a_n\ne0\), the boundary relative-current class and its original coefficient-Tor edge are both nonzero. This is a conditional detection by an existing full-current chain map; it is not an assumed injection of coefficient Tor into current homology. It also does not rule out a new normal-family relation for \(z^2\eta_A\), whose boundary specialization is zero.

## The actual normal transgression to be constructed

The remaining problem lies in the normal differential of the genuine finite family. Use \(z\) as its separating parameter and retain the full current resolution over \(\widetilde{\mathcal A}\). Expanding that actual differential through the second normal jet gives
\[
d=d_0+z\,d_1+z^2d_2\pmod{z^3}.
\tag{24}
\]
The maps in (24) are the coefficients of the original current relations on the actual family, including their pole, branch-mark, and Hasse terms. They are not new scalar matrices chosen to fit the desired boundary.

An actual degree-one relative chain
\[
h=h_0+zh_1+z^2h_2
\]
would make \(z^2\eta_A\) a boundary only if
\[
\boxed{
\begin{aligned}
d_0h_0&=0,\\
d_0h_1+d_1h_0&=0,\\
d_0h_2+d_1h_1+d_2h_0&=\eta_A.
\end{aligned}}
\tag{25}
\]
For the geometric mark, the right side is multiplied by its actual elliptic coefficient \(\alpha\). The equations retain every original module channel. By (17), coefficient reduction alone cannot replace them.

A trace-annihilating comparison could be weaker than (25), but it must still be an actual map on these full current complexes and carry the retained Tor class through (15). An equality only after ordinary dual reduction does not provide it.

## The holomorphic witness retains a further chain condition

Let
\[
\gamma\omega=\sum_i u_i\circ v_i
\tag{26}
\]
be the literal holomorphic state relation, with its original conductor. The coordinated mixed-domain calculation uses the actual quotient
\[
C_\omega=S/(3S+I_\omega).
\tag{27}
\]
Its conformal vector is zero. It has only weights divisible by three; the ordinary circles act as zero. Consequently the extension
\[
0\longrightarrow L_e\longrightarrow\tfrac13S
\longrightarrow C_\omega\longrightarrow0
\tag{28}
\]
gives a genuine connecting construction whose circle row is
\[
\delta_\circ:S\otimes C_\omega\longrightarrow
L_e/O(S;L_e),\qquad
u\otimes\bar v\longmapsto[(u\circ v)/3].
\tag{29}
\]
The full witness maps to the undivided class \([\gamma\omega/3]\). This is a connecting image, not its annihilation.

To use this row in the full geometric current complex, its elliptic period and descendant correction must first make it an actual current cycle. In the ordinary two-extension description (18), a corrected class \(b\in H_1C(C)\) can come from a degree-two \(J\)-cycle only if its image in
\[
H_1C(\bar L)
\]
is zero. Concretely one needs an actual degree-two chain \(\ell\) satisfying \(d\ell=b_{\bar L}\), not merely equality of the zero-mode observations. The companion spells out this lifting criterion.

The original derived cone imposes the additional invariant (15): any successful full comparison must give a genuine boundary or trace-annihilating relation for the relative class itself. Neither division by \(\gamma\) nor deletion of the elliptic correction is available. No such chain solving (25) has been supplied by the current holomorphic witness.

The [actual mixed-domain calculation](selected-tor-trace-relation.md#the-exact-holomorphic-mixed-domain-obstruction) supplies the precise domain of (29). When its complete geometric lift exists, it gives the genuine relative-current equation
\[
\gamma[\eta_A]=[\delta_t\overline{\mathcal R}^{\,\rm mix}_\gamma].
\tag{30}
\]
The differentiated period, descendant, and endpoint correction on the right is retained. A unit \(\gamma\) does not make that correction's trace zero; a nonunit \(\gamma\) is not cancelled.

## An actual current representative of the remaining class

There is a concrete degree-one calculation beyond the coefficient edge. Let
\[
C_3=L_{-2}^3\mathbf1,\qquad D_5=(C_3)_5/3,\qquad
B_{\rm Vir}=L_{-4}\mathbf1,\qquad
\eta_B=[B_{\rm Vir}/3].
\]
The actual local operator has
\[
D_5\eta_A=\eta_B,\qquad D_5\eta_B=-\eta_A.
\tag{31}
\]
The global invariant-vector current \(J_{D_E}\) has the actual primitive
\[
d\mathcal P_B=B_{\rm Vir}/3+16n\mathbf1,
\qquad \mathcal P_B=2\gamma_{D_E}(Te).
\tag{32}
\]
Thus \(\eta_B\) is an actual relative-current boundary, while its lift retains the vacuum contact \(16n\). The companion note gives a further original current row relating \(\eta_A\) to a higher descendant, with the separate \(4n\) vacuum contact retained.

The [divided-center transfer](selected-tor-trace-relation.md#a-genuine-divided-center-transfer) applies \(D_5\) to (32) without pretending that \(D_5\) is a global chain map. It defines the actual finite module return
\[
\mathcal E_5=[D_5,\rho(J_{D_E})](2Te)
\]
and proves
\[
\boxed{[\eta_A]=-[\mathcal E_5]\quad\text{in }H_0(C(E_e)).}
\tag{33}
\]
The term \(\rho(J_{D_E})D_5(2Te)\) is the retained outgoing-current boundary. Hence the original coefficient-Tor edge is also \(-j([\mathcal E_5])\) by (12). This identifies its full-current image with a named commutator contact.

This commutator acts on an insertion state. Cyclicity of a finite matrix trace does not make its original relative-current evaluation zero.

The local coefficient block (31) alone cannot kill it. Completing \(D_5\) globally introduces further marked divided-center states and opposite endpoints. Those terms, or a weaker comparison preserving their original relative trace, must be handled before (33) yields a vanishing statement.

## The actual horizontal domain cycle

The horizontal overlap supplies a second named current input. Use the canonical relative coefficient sequence
\[
0\longrightarrow E=L/M
\longrightarrow F=(\tfrac13M)/M
\longrightarrow Q=M/(3M+I_{\rm Vir})
\longrightarrow0.
\tag{34}
\]
Multiplication by three identifies \(F\) with \(M/3M\), and the first map with \(\theta\). All three modules use the original outgoing-current algebra.

Let the retained actual primal row be
\[
(g-1)h_1+z^2h_2=d k,
\]
and let \(\eta_{h_i}\in E\) be the canonical lifts under (4). The current chain \(k\) corresponds to a chain \(k/3\) in \(C_1(F)\), with no choice of an integral lift of the wild automorphism needed. Its image in \(C_1(Q)\) is a cycle. The connecting map for (34) gives
\[
\boxed{
\partial_{\rm dom}[\overline{k/3}]
=[(g-1)\eta_{h_1}+z^2\eta_{h_2}]
\quad\text{in }H_0(C(E)).
}
\tag{35}
\]
This is the relative form of the [divided horizontal homotopy](selected-tor-trace-relation.md#the-divided-horizontal-homotopy-has-a-domain-component). An integral lift of the row may retain additional primal contacts in the larger cone; passing to (34) does not assert that they are zero there.

The stress labels of \(k\) vanish in the quotient's own Frobenius current algebra. Its original-current conormal and higher-Tor fiber therefore cannot be dropped: it carries the actual domain cycle in (35). Constant behavior of the quotient's Frobenius-twisted normal family does not make that connecting image zero. Equation (35), together with the split edge (15), is a concrete input for the remaining genuine smoothing comparison.

## Status of the selected current image

The induced cone and its marked edge are now explicit on the original full-current source. The edge is split injective after passing to original relative-current homology, with a concrete Bockstein left inverse. The actual normalization-boundary evaluator detects the selected class on the branch where a contradiction is sought.

The open step is consequently a genuine separating-family normal relation or an equally precise trace-annihilating map. It must retain the original state relation, its conductor, the period corrections, and all nonvacuum layers. No coefficient reduction, independent perfect layer cap, or ordinary reduced-current transgression establishes that step. Universal Lin–Pei divisibility remains unresolved.
