# Global chiral collision and Tate transfer

This seventh-batch investigation constructs an invariant global composite current and an actual global collision relation for its marked Tate cycle. The relation retains the two marked endpoint currents and the cyclic variation of the collision chain. A further tree reduction has an explicit regular three-current term, but identifying that oriented presentation with the raw global source remains part of the derived comparison.

These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full. The original invariant-form dual, the literal holomorphic state relation, the node comparison cone, and the physical shift \(q^{-n}\) remain part of the source. No ordinary \(R\)-linear Tate diagonal or VOA-to-TMF map is assumed. The universal proposition remains unresolved.

## Retained comparison class

Use the conformal integral seed \(S\) over a DVR \(R\) above three, with \(c=24n\), and put \(A_N=R[q]/(q^{N+1})\). The existing [external spectral construction](chiral-cyclotomic-comparison.md) has a precise local difference from inverse Cartier. For a state \(a\), a Laurent coefficient \(F\), and the three separate sheet currents \(X_i\), it is

\[
d_3(a,F)=J_3(a,F)-X_1X_2X_3,
\qquad
J_3(a,F)=\operatorname{Res}_z z^2F(z)^3Y(a^{\otimes3},z)\,dz.
\tag{1}
\]

Its action on the entire original coefficient module, including \((S^\#)^{\otimes3}\), is a cyclic norm \(NQ_{a,F}\). For an invariant coefficient \(m\), the corresponding finite local Tate-bar cycle is

\[
Z_3(a,F;m)=(d_3(a,F)\mid m)-Q_{a,F}m.
\tag{2}
\]

The two terms lie in bidegrees \((\text{bar},\text{group})=(1,0),(0,-1)\). The class is independent of the chosen representatives of the nonconstant mode orbits. Equation (2) is a cycle, not a boundary. The new task is to produce its actual global chiral collision relation.

## Global elliptic coefficient

Let \(\mathcal K(t,q)\) be the integral elliptic Cauchy kernel from [the ternary construction](ternary-chiral-frobenius.md#the-elliptic-collision-retains-its-period), with

\[
\mathcal K(qt,q)-\mathcal K(t,q)=-1.
\]

The seventh ternary branch constructs the genuinely elliptic coefficient

\[
P(x,y)=\mathcal K(x/y)-\mathcal K(x)+\mathcal K(y),
\qquad H(x,y)=P(x,y)-\frac12.
\tag{3}
\]

It satisfies \(H(y,x)=-H(x,y)\). The denominator two is a unit in \(R\); no division by three occurs. If \(X(x,q)\) denotes the integral Tate Weierstrass coordinate, its complete Fay identity is

\[
H(x,y)H(y,z)+H(y,z)H(z,x)+H(z,x)H(x,y)
=-X(x)-X(y)-X(z)-\frac14.
\tag{4}
\]

Consequently, under cyclic rotation \(g(x,y,z)=(y,z,x)\),

\[
\boxed{
h=-4\bigl(H(x,y)H(y,z)+X(x)\bigr),
\qquad h+gh+g^2h=1.
}
\tag{5}
\]

This coefficient is defined on the actual open three-point elliptic configuration. It has specified poles on pairwise diagonals and at the marked identity. Those poles are essential for the chiral differential.

## Explicit coefficient contraction

Let \(B\) be the configuration coefficient ring containing (5), and let \(M\) be any semilinear \(B[C_3]\)-module occurring in a raw state, Hasse-resolution, or Čech term. Write \(M_f\) for multiplication by \(f\). In the periodic group cochain complex with

\[
\delta^{2j}=g-1,\qquad\delta^{2j+1}=N=1+g+g^2,
\]

define the degree-lowering operators

\[
s^{2j}=M_h,
\qquad
s^{2j+1}=-M_{gh}-M_{g^2h}(1+g).
\tag{6}
\]

They satisfy the literal identities

\[
\boxed{
NM_h+s^{2j+1}(g-1)=1,
\qquad
(g-1)s^{2j+1}+M_hN=1.
}
\tag{7}
\]

For example, the first equality follows by writing

\[
1-NM_h
=\sum_{j=1}^2M_{g^jh}(1-g^j),
\]

and the second follows by the same cyclic reindexing. Thus \(\delta s+s\delta=1\) on the raw coefficient source. Replacing \(s\) by \(s\delta s\) preserves (7) and makes \(s^2=0\), since \(\delta s^2=s^2\delta\) and \(\delta^2=0\).

This is not yet a contraction of the chiral source. Multiplication by \(h\) does not commute with residue extraction or with the Hasse differential. It must be applied before taking those quotients, and every resulting commutator must remain in the transferred differential.

## Actual residue source

Use an ordered colored residue carrier: each of the three original VOA factors has its own color; points carrying different color sets may collide, and their state becomes their literal normal product in \(S^{\otimes3}\). A color set that reaches the marked point acts on the original coefficient module. The coefficient is allowed to be \((S^\#)^{\otimes3}\); its pairing is not replaced.

The one- and two-insertion terms are the actual current and configuration terms of the [full sphere source](holomorphic-cycle-period.md), with global elliptic coefficients and node frames. The two-insertion differential has the diagonal residue and all four marked-endpoint residues of [the complete normal-product formula](ternary-chiral-frobenius.md#local-normal-product-collision). These are the literal differential formulas of [Cardoso–van Ekeren–Guzman–Heluani, §4, equations (4.1)–(4.2)](https://arxiv.org/html/2408.06444v1#S4), used here through their integral residue identities; their characteristic-zero identification with chiral homology is not being extended silently. Higher insertions retain all pairwise collision and endpoint residues. The Hasse translation quotient is resolved before multiplication by (5), rather than replaced by an ordinary connection quotient.

For a raw Hasse model, use the augmented divided-power translation algebra and its two-sided module bar. Each term keeps the state tensor and its function coefficient; its differential is the full Hasse action. This makes multiplication by (5) a defined operator on the raw terms even though it need not be a chain map. A finite Čech cover handles global sections, and the actual derived node tensor is retained in its separate comparison cone.

In the oriented colored stratification, the fixed strata are the full three-color collision, carrying the composite-state current, and the full marked-point collision, carrying the original coefficient module. Partial color partitions and proper nonempty remaining color subsets occur in free three-element orbits. Their direct-sum coefficient modules are induced \(C_3\)-modules and have their explicit group-resolution contraction. The open three-point coefficient term instead uses (6). This describes the geometric stratification; its strict comparison with the raw ordered Hasse-resolved source is not assumed.

This describes the source on which the global homotopy will be calculated. It does not identify it with a finite vacuum representation or discard nonvacuum channels. In particular the literal state relation \(\alpha\omega=\sum u_i\circ v_i\) remains an equality of the same state labels.

## Retained node cone

The map \((x,y)\mapsto(x^3,y^3)\) on \(xy=q\) is not flat at the node. The companion [collision-cone calculation](chiral-collision-cone.md) gives an explicit periodic resolution for its derived self-intersection. The comparison therefore retains

\[
\operatorname{fib}\bigl(B\otimes_A^{\mathbf L}B\longrightarrow B\otimes_A B\bigr),
\quad
A=R[[q,X,Y]]/(XY-q^3),\quad B=R[[x,y]],\quad q=xy.
\tag{8}
\]

Its higher torsion is node-supported and survives in arbitrarily high homological degree. A calculation on a finite residue cycle must not be promoted to a completed spectral Tate equivalence by silently truncating this cone.

The physical node source keeps

\[
d_qh_n=c_n-Dq^nc_0,\qquad
\rho_q(\varphi\otimes v)=\varphi(q^{L_0-n}v).
\tag{9}
\]

Thus the threefold vacuum return is \(D^3q^{3n}c_0^{\otimes3}\), and the original cylinder shift returns it to the constant coefficient. This term remains in every collision transfer.


## A global current representative before node compression

The [global ternary collision](global-ternary-collision.md) supplies a canonical representative on the same nodal curve. For an actual raw global state-valued current \(c\), use the retained invariant dualizing differential \(\eta=d\log x\) and define

\[
\boxed{J_3(c)=\eta^{-2}c^{\otimes3}.}
\tag{10}
\]

The state tensor in (10) is the literal normal product of the three separate sheets. The opposite node frame is the cube of the original complete frame, including every divided \(L_1\) term. Thus (10) is an integral invariant global current before applying \(x\mapsto x^3\).

There is an exact integral comparison with the local representative (1). In a centered coordinate \(z=x-1\), write \(c=aF_z(z)\,dz\), put \(c_a=a^{\otimes3}\), \(b_a=(Ta)\otimes a\otimes a\), and \(\chi=z+z^2\). Then \(Tc_a=Nb_a\), and the two coefficients differ by \((1+2z)F_z^3\). The full Hasse relation gives

\[
\begin{aligned}
[c_a;(1+2z)F_z^3]
&=-[Tc_a;\chi F_z^3]-3[c_a;\chi F_z^2F_z']\\
&=N\bigl(-[b_a;\chi F_z^3]-[c_a;\chi F_z^2F_z']\bigr).
\end{aligned}
\tag{11}
\]

The coefficient-derivative term on the first line is retained. Formula (11) is an equality in the integral local current quotient, not merely an equality of module actions. The [coordinate-cone note](chiral-collision-cone.md) supplies the general integral coordinate norm primitive and retains the corresponding overlap homotopies.

Consequently the global difference

\[
d_{\mathrm g}=J_3(c)-X_1X_2X_3
\]

acts by a norm \(NQ_{\mathrm g}\), where \(Q_{\mathrm g}\) includes both the nonconstant mode-orbit operator and the actual current correction (11). Its full global bar cycle is

\[
Z_{\mathrm g}=(d_{\mathrm g}\mid m)_{(1,0)}
-(Q_{\mathrm g}m)_{(0,-1)}.
\tag{12}
\]

No representative in an integral global current algebra has been inferred solely from degree-zero local Tate cohomology: (10) constructs that representative directly.

## Literal global collision relation

The [global ordered residue formula](global-ternary-collision.md) provides a genuine two-chain for separate-sheet currents. For a decomposition \(c_i=a_iF_i\eta\), let

\[
\mathcal B_{ij,k}(m)
=
H(x,y)F_i(x)F_j(x)F_k(y)\,
(a_i{}_{-1}a_j)\otimes a_k\otimes m
\tag{13}
\]

with both invariant differentials and the original state frames understood. Its boundary is

\[
\boxed{d\mathcal B_{ij,k}(m)=-J_3(c)\mid m+\mathcal E_{ij,k}(m).}
\tag{14}
\]

Here \(\mathcal E_{ij,k}\) is exactly the two marked-current rows in that formula, with the original module action. At the sewn node it includes both opposite endpoint returns. It is not replaced by a dimension, a scalar current, or a product of zero-mode matrices.

Equation (14) is the new actual global relation for the composite-current part of (12). To state its implication without assuming an unknown full bar comparison, attach the ordered residue source to the actual current bar along their common degree-zero coefficient and degree-one current-action source. Concretely, use the homotopy pushout

\[
\mathsf G=
\operatorname{cofib}\!\left(
\mathsf C_{\le1}^{\mathrm{cur}}
\longrightarrow
\mathsf B_{\mathrm{cur}}\oplus\mathsf C_{\mathrm{res}}
\right),
\tag{15}
\]

with the two inclusion maps having opposite signs. All three entries are supplied sources: the bar has the actual global enveloping action, and \(\mathsf C_{\mathrm{res}}\) has the actual global collision residues. Formula (15) is a comparison carrier, not a claim that it already equals canonical integral chiral homology. Its degree-one current inclusion fixes every label in (12)–(14).

In the Tate total complex use \(D=d+(-1)^r\delta\), where \(r\) is internal homological degree. Put \(\mathcal B=\mathcal B_{12,3}\) in bidegree \((2,0)\). Then the exact global relation is

\[
\boxed{
Z_{\mathrm g}+D\mathcal B
=
\bigl(\mathcal E_{12,3}-X_1X_2X_3\mid m\bigr)_{(1,0)}
-(Q_{\mathrm g}m)_{(0,-1)}
+\bigl((g-1)\mathcal B\bigr)_{(2,1)}.
}
\tag{16}
\]

Thus the global collision replaces the single composite current by its complete marked endpoint source and its cyclic variation. This is an actual boundary identity in (15); it improves the earlier statement that \(d_{\mathrm g}\) merely acts by a norm. It does not make the displayed residual vanish.

## Ternary tree and its retained regular term

This section identifies the exact additional relation in the **oriented residue presentation**. Equation (16) already holds in the raw comparison carrier (15). Promoting the following tree calculation to that carrier requires a comparison identifying reordered point tensors, with its derived permutation terms retained. It is not supplied by the scalar Fay identity alone.

The next collision uses the actual three-point tree coefficient \(H(x,y)H(y,z)\). Retain the cyclic orientation on three points. For its two-point faces one may use the oriented projection \((1-\text{swap})/2\); two is a unit at three, and no three-point averaging is performed. For disjoint sheet fields, the skew interchange is the original Hasse translation identity. This projection is made on the actual residue source, not on a finite state representation.

Let \(\mathcal T\) denote that tree chain with the product \(F_1F_2F_3\), and let \(\mathcal E_3\) be its complete marked endpoint residue. The diagonal faces give

\[
\boxed{d\mathcal T=\mathcal B-g\mathcal B+\mathcal E_3.}
\tag{17}
\]

The first pairwise diagonal merges sheets one and two; the second merges sheets two and three. The remaining pairwise diagonal has no pole in this tree kernel. The signs in (17) are those of the ordered residue differential; the two-point orientation identifies the second face with the cyclicly rotated \(\mathcal B\). In particular,

\[
d\mathcal E_3=(g-1)\mathcal E_{12,3},
\tag{18}
\]

which follows by applying \(d^2=0\) while retaining the invariant global current \(J_3(c)\).

Place \(\mathcal T\) in bidegree \((3,1)\). Equations (16)–(17) imply

\[
Z_{\mathrm g}+D(\mathcal B+\mathcal T)
=
(\mathcal E_{12,3}-X_1X_2X_3\mid m)_{(1,0)}
-(Q_{\mathrm g}m)_{(0,-1)}
+(\mathcal E_3)_{(2,1)}
-(N\mathcal T)_{(3,2)}.
\tag{19}
\]

The last row is not zero. Let \(\mathcal W\) be the same global three-current chain with the regular product coefficient, and let \(\mathcal A=X(x)\mathcal W\). The full Fay identity (4) gives

\[
N\mathcal T=-N\mathcal A-\frac14\mathcal W.
\tag{20}
\]

Consequently one more actual boundary gives

\[
\boxed{
\begin{aligned}
Z_{\mathrm g}+D(\mathcal B+\mathcal T+\mathcal A)
={}&(\mathcal E_{12,3}-X_1X_2X_3\mid m)_{(1,0)}
-(Q_{\mathrm g}m)_{(0,-1)}\\
&+(\mathcal E_3+d\mathcal A)_{(2,1)}
+\frac14\mathcal W_{(3,2)}.
\end{aligned}}
\tag{21}
\]

Every coefficient in the oriented relation (21) is integral over \(R\). The regular three-current row \(\mathcal W/4\) is the final retained cyclic coherence term. Discarding it would use only the principal-part tree identity and would contradict the actual constant \(-1/4\) in (4). The raw ordered complex does not identify a cyclicly reordered point tensor with the original tensor. In degree three an averaging shortcut would divide by three. Consequently (21) is a specified relation to transport through the derived ordered-to-oriented comparison, not a proved filling of (12) in the raw carrier (15).

Using \(Nh=1\) to remove \(\mathcal W\) does not itself close (21): the residue of \(h\mathcal W=-4(\mathcal T+\mathcal A)\) returns exactly the collision and marked-point terms already displayed. This is the concrete commutator between coefficient Tate contraction and the chiral residue differential.

## An explicit derived point-permutation carrier

The immediate difference between point rotation and sheet rotation has an integral selected carrier. On the open three-point configuration let \(\rho\) be the point three-cycle and \(g\) the external sheet three-cycle. They act on different labels and commute. The transported colored action used in the scalar Fay identity is

\[
\sigma=\rho^{-1}g.
\tag{21a}
\]

Retain the ordinary point-permutation bar rather than passing directly to point coinvariants. Its degree-one boundary is \(b_{\mathrm{pt}}[u;v]=uv-v\). For any retained three-point tensor \(\mathcal T\), put

\[
L(\mathcal T)
=[\rho^{-1};g\mathcal T]+[\rho^{-2};g^2\mathcal T].
\]

Then the exact raw identity is

\[
\boxed{
b_{\mathrm{pt}}L(\mathcal T)
=N_\sigma\mathcal T-N_g\mathcal T.
}
\tag{21b}
\]

Thus scalar Fay, which concerns \(N_\sigma\), can be compared to the external norm \(N_g\) through an actual permutation one-chain. Its residue differential is retained; it must not be omitted when this bar is combined with the collision source.

On the selected separate-sheet residue family, point relabeling commutes with the full residue differential after the original Hasse identification: it relabels each pairwise collision and each marked endpoint, while separate-sheet normal products keep the same tensor state. Consequently its first mixed boundary has the explicit form

\[
\begin{aligned}
d_{\mathrm{res}}L(\mathcal T)
={}&[\rho^{-1};g(d\mathcal T)]
+[\rho^{-2};g^2(d\mathcal T)],\\
D_{\mathrm{pt,res}}L(\mathcal T)
={}&N_\sigma\mathcal T-N_g\mathcal T-d_{\mathrm{res}}L(\mathcal T).
\end{aligned}
\tag{21d}
\]

Substituting (17) into the first line displays all rotated two-point collision cells and all rotated \(\mathcal E_3\) endpoint rows. Formula (21d) supplies the first actual mixed homotopy; it does not delete those face terms or identify the full derived Hasse source with its ordinary quotient.

The order-three coherence also has an explicit integral carrier. Use the degree-two convention

\[
b_{\mathrm{pt}}[u|v;m]
=[v;m]-[uv;m]+[u;vm].
\]

For \(\rho^3=1\), normalized bars give

\[
\boxed{
b_{\mathrm{pt}}\bigl([\rho|\rho;m]+[\rho|\rho^2;m]\bigr)
=[\rho;(1+\rho+\rho^2)m].
}
\tag{21c}
\]

No division by three occurs in (21b)–(21c). These are genuine bar homotopies, not an assertion that the point bar has no homology: for trivial coefficients, its first positive homology retains \(R/3R\).

On the open color-assignment orbit this has a concrete induction interpretation. The three assignments form \(R[C_3]\otimes M_0\); point rotation is right cyclic translation together with geometric rotation on \(M_0\). Derived point coinvariants recover the transported action. At a full collision or marked endpoint, that assignment orbit ceases to be free. Those fixed strata and their residue faces remain in the comparison.

Equations (21b)–(21d) solve the immediate open-stratum action bookkeeping and its first residue compatibility. Extending them through all higher Hasse and node faces requires the remaining mixed boundary homotopies. The complete source cannot be replaced by its open induced term. This is the precise additional input needed to turn the oriented relation (21) into a relation in the full derived comparison carrier.


## Finite transfer and its scope

There is an explicit finite transfer lemma for a strict resolved source with the stated coefficient and stratum contraction. It does not by itself construct the unresolved ordered-to-oriented comparison. Before imposing Hasse relations, suppose the normalized contraction (6) and the induced-orbit contractions have been assembled into \(h_0\) satisfying

\[
D_0h_0+h_0D_0=1-ip,
\]

where \(i,p\) retain the full-collision and marked-point strata and \(D_0\) is the group-resolution differential. Writing \(d\) for the actual source differential, the transfer expressions are

\[
\begin{aligned}
H&=h_0-h_0dh_0+h_0dh_0dh_0-\cdots,\\
p'&=p-pdh_0+pdh_0dh_0-\cdots,\\
i'&=(1+h_0d)^{-1}i,\\
d_{\mathrm{tr}}&=pd(1+h_0d)^{-1}i.
\end{aligned}
\tag{22}
\]

On a retained source of finite homological height, these sums terminate because \(d\) lowers that height. They give

\[
DH+HD=1-i'p',\qquad Di'=i'd_{\mathrm{tr}},\qquad p'D=d_{\mathrm{tr}}p'.
\tag{23}
\]

These identities are ordinary algebraic elimination identities; their coefficients are the explicit normal-basis operators (6) and the actual residue/Hasse operators. The unresolved work is to assemble their hypothesis on the complete resolved source and compare it with (15). The oriented expression (21) identifies the low-stage terms that such a transfer must retain.

There are two precise limits. First, a raw coefficient contraction cannot be applied after the Hasse quotient: multiplication by \(h\) is not horizontal. Second, finite termination for a particular source does not prove convergence on the completed spectral Tate totalization of the unbounded derived node complex (8). The companion periodic resolution shows that no bounded-amplitude shortcut is available there.

## Remaining marked comparison

The global representative (10), its exact norm overlap (11), and the genuine raw boundary relation (16) are now available. The oriented tree calculation identifies the further regular term \(\mathcal W/4\) in (21). The unresolved statement is that the complete residual, after its derived ordering comparison and with the original physical dual and vacuum return, maps to zero under a source-compatible marked evaluator. Neither ordinary Ward invariance nor the coefficient trace-one identity supplies that assertion.

The required spectral map must also compare the carrier (15) with the full integral chiral source, including its higher ordered-to-oriented coherence and the retained node cone. Its coefficient Frobenius is the spectral Frobenius of \(HA_N\), not an ordinary \(R\)-linear diagonal inside \(D(\mathbb Z)\). The original stress calculation remains

\[
U((1+z)^3-1)\tau_n
=9\tau_n-\frac{2nD}{3}\mathbf1.
\tag{24}
\]

Thus any completed comparison must retain the exact vacuum term in (24), in addition to the unnormalized \(q^{-n}\) shift in (9). The global collision relation has been made concrete; the selected integrality and the universal Lin–Pei assertion remain unresolved.
