# Channel sewing map

Status: the finite resonant node chain now has an explicit integral lift to a genuine two-mark global Tate Ward complex. Vacuum insertion gives an actual map from the old global complex, and its relative cone retains a specified auxiliary creation compensator. Formal module fusion evaluates that compensator with vacuum component \(-Q^nd_n\), exactly opposite to the retained main endpoint. Thus the auxiliary point cannot be removed by forgetting its positive-weight state before fusion. The construction supplies a finite global channel comparison with explicit correction, but does not prove holomorphic cancellation. Written 2026-10-23.

The subsequent [vacuum-forgetting comparison](vacuum-forgetting-linking.md) supplies an integral inverse on ordinary coinvariants for the selected \(I\)-current auxiliary module \(R\mathbf1+I\), and propagates the correction within \(H_I\). Its explicit compensator state has vacuum \(-d_n\), so forgetting returns the original arithmetic equation. Higher derived equivalence and selected scalar cancellation remain open.

## Scope

The [entry](../ENTRY.md) was reread in full. Retain the actual modules

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad C=L\cap\nu^{-1}U,
\qquad Q_\nu=U/C,
\]
\[
I=A\cap\nu^{-1}U,
\qquad H_I=(\nu I+L)/A,
\qquad \nu A_n\subseteq U_n.
\tag{1}
\]

All labels of the selected current therefore lie in the actual coordinate-stable ideal \(I\). The pairing with the torsion vacuum is still \(\varepsilon\mapsto\nu\bmod R\). The old unit, original-row invariant class, and state tail from [resonant Ward comparison](resonant-ward-comparison.md) are accepted inputs.

Let \(t\) be an auxiliary mark, and work over

\[
S=R[t,t^{-1},(t-1)^{-1}],
\qquad S_n^Q=S[[Q]]/(Q^{n+1}).
\tag{2}
\]

These are geometric units separating the marks \(1,t\) from one another and from the old node. No residue-characteristic integer is inverted. The original vacuum module at the auxiliary mark is the actual vertex algebra \(A\), not \(A/I\).

## Why a single simple pole does not globalize

The Möbius-transformed resonant current has highest-label term

\[
Q^n\left(\frac pz-\frac p{z-1}\right)dz.
\tag{3}
\]

A scalar log-frame lift with this simple principal part at the only mark cannot be a global elliptic current with no other poles or added principal parts. Its scalar coefficient multiplied by the invariant differential \(dz/z\) has residue \(-Q^np\) at that mark. A global meromorphic differential on the proper Tate curve has total residue zero, including over the truncated base \(S_n^Q\). Since the selected state lattice is free, this residue is nonzero whenever \(p\ne0\).

This is a restriction on the proposed scalar highest-label lift. Lower-weight coordinate descendants cannot cancel its associated highest-label residue. Additional poles, higher principal parts, or additional state relations would change the problem. The construction below uses the required second pole and retains its actual state action.

## One global interpolant for the finite node chain

Choose dual bases \(p_i\in A_n\), \(w_i\in U_n\), and set

\[
\alpha_{ik}=L_1^{(k)}p_i,\qquad h=n-k,
\qquad
v_i=\sum_{r=0}^{2n-1}(-1)^rT^{(r)}w_i.
\tag{4}
\]

The reflected finite node chain from the preceding batch can be written

\[
\widehat\Theta_n
=(-1)^n\sum_{i,k}
[Q^nP_{\alpha_{ik}}(x^{-1}(1+x)^{n+h});v_i],
\qquad x=z-1.
\tag{5}
\]

Its input grades lie between \(n\) and \(3n-1\), and

\[
d\widehat\Theta_n
=Q^n(\widetilde G_n+\mathcal N_n),
\qquad
\mathcal N_n\in U_{n+1,\ldots,4n-1}.
\tag{6}
\]

Dividing the current coefficient in (5) by its weight frame \(z^{h-1}\) leaves the same scalar target for every \(k\):

\[
F_n^{\rm tar}(z)=\frac{z^{n+1}}{z-1}.
\tag{7}
\]

The [two-mark current lift](two-mark-current-lift.md) constructs an explicit integral elliptic function \(F_n^{(L)}(z,t,Q)\), with \(L=4n-1\), whose only poles are at \(1,t\). Its constant term \(F_0(z,t)\) is regular at both old nodes, with equal values there, and satisfies

\[
F_0(z,t)-F_n^{\rm tar}(z)\in(z-1)^L S[[z-1]].
\tag{8}
\]

For clarity, that construction is finite and explicit. Put

\[
s=\frac{z-1}{z-t},\qquad
C_0(z)=\frac z{z-1}-\frac z{z-t}.
\]

Take the degree-\(<L\) Taylor polynomial \(P(s)\) of \(F_n^{\rm tar}-C_0\), set \(\delta=P(1)-P(t^{-1})\), and use

\[
F_0=C_0+P(s)
-\frac{\delta}{1-t^{-1}}s^L(s-t^{-1}).
\tag{9}
\]

The last term fixes the equality of the node values without changing the required jet. Its denominator is already a unit in (2). Decomposing \(F_0-C_0\) into a constant and the functions \(z/(z-t)^{j+1}\), \(1\le j\le L\), gives a full Tate lift by replacing those functions with the integral Hasse derivatives \(\partial_t^{(j)}Z(z/t,Q)\) and replacing \(C_0\) by \(Z(z,Q)-Z(z/t,Q)\). This proves globality and node regularity without division by factorials or by \(1-t^{-L}\).

For \(\alpha\in A_h\), define the actual global current

\[
\mathcal J_{n,h}^{(L)}(\alpha)
=Q^nF_n^{(L)}(z,t,Q)z^{h-1}\alpha\,dz.
\tag{10}
\]

At the main mark, (8) makes its action exactly the action in (5) on every \(v_i\), modulo \(Q^{n+1}\). The error has mode index at least \(L\); its output on a state of weight at most \(3n-1\) is negative. Positive \(Q\)-coefficients of the interpolant do not contribute at the selected order. Thus (10) is a global lift of the entire finite action, not only of its vacuum component.

## The auxiliary state and global boundary

Use the multiplicative coordinate \(v=z/t-1\) at the auxiliary mark. Define

\[
\gamma_{h,r}(t)
=[v^{-r}]\bigl((1+v)^{h-1}F_0(t(1+v),t)\bigr),
\qquad 1\le r\le L+1,
\]
\[
K_h(\alpha)=\sum_{r=1}^{L+1}\gamma_{h,r}(t)T^{(r-1)}\alpha.
\tag{11}
\]

This is the actual auxiliary residue on its genuine vacuum. It belongs to \(I\), has weights from \(h\) through \(h+L\), and hence has weights at most \(5n-1\). Put

\[
\mathfrak K_n=(-1)^n\sum_{i,k}v_i\otimes K_{n-k}(\alpha_{ik}),
\tag{12}
\]

and let \(\iota\) denote vacuum insertion \(u\mapsto u\otimes\mathbf1\). The actual two-mark global chain is

\[
\Gamma_n=(-1)^n\sum_{i,k}
[\mathcal J_{n,n-k}^{(L)}(\alpha_{ik});v_i\otimes\mathbf1].
\tag{13}
\]

It has the exact boundary

\[
\boxed{
d\Gamma_n
=Q^n\iota(\widetilde G_n+\mathcal N_n)
+Q^n\mathfrak K_n
\pmod{Q^{n+1}}.
}
\tag{14}
\]

The main and auxiliary actions are both retained. The compensator lies in \(U\otimes I\), and remains a well-defined finite tensor after reducing the first factor to \(Q_\nu\). Its first-factor grades are at most \(3n-1\), and its second-factor grades at most \(5n-1\). No flatness of the torsion first factor is needed to form the explicit chain or its boundary.

## A genuine map of global Ward complexes

Let \(\mathscr C_{\rm old}\) be the actual global-current complex with its original marked module \(U\), and let \(\mathscr C_{\rm two}\) be the two-mark complex with marked modules \(U,A\). Retain the current labels and actual commutator relations in both presentations. Equivalently, use the simultaneous paired operator Lie algebra acting on both coefficient modules; do not take separate operator-image quotients that could discard a current acting trivially on only one side. Every old global current is regular at \(t\). Its auxiliary Taylor modes are nonnegative and annihilate the genuine vacuum. Therefore inclusion of the old current labels and the map \(u\mapsto u\otimes\mathbf1\) give an actual chain map

\[
\boxed{\iota:\mathscr C_{\rm old}\longrightarrow\mathscr C_{\rm two}.}
\tag{15}
\]

This statement uses the genuine vacuum identity only. It does not invoke an integral factorization isomorphism or identify the two complexes after forgetting the mark.

Use the homological cone convention

\[
\operatorname{Cone}(\iota)_j
=(\mathscr C_{\rm two})_j\oplus(\mathscr C_{\rm old})_{j-1},
\qquad
d(x,y)=(dx+\iota y,-dy).
\tag{16}
\]

Equation (14) gives the explicit relative relation

\[
\boxed{
d\left(\Gamma_n,-Q^n(\widetilde G_n+\mathcal N_n)\right)
=(Q^n\mathfrak K_n,0).
}
\tag{17}
\]

Thus the lifted node operation has a specified finite relative boundary, rather than an unspecified missing change-of-channel term. This does not declare the compensator to vanish in the old one-mark complex.

The old periodized chain has \(dz_n=\widetilde S_n-Q^n\widetilde G_n\). Combining it with (14) gives another actual global boundary, now wholly in the two-mark complex:

\[
\boxed{
d(\Gamma_n+\iota z_n)
=\iota\widetilde S_n
+Q^n\iota\mathcal N_n
+Q^n\mathfrak K_n.
}
\tag{18}
\]

The former common-mode identity is therefore globalized with the explicit auxiliary correction. Replacing the auxiliary module by \(A/I\) would set the last term to zero, but would change the vacuum object and the fusion operation. That replacement is not made.

## Actual fusion of the compensator

To compare the two local coordinates, put \(\zeta=z-t\). The additive-coordinate creation state is

\[
\widetilde K_h(\alpha)=t^{L_0}K_h(\alpha)
=\operatorname{Res}_{\zeta=0}
(t+\zeta)^{h-1}F_0(t+\zeta,t)e^{\zeta T}\alpha\,d\zeta.
\tag{19}
\]

The equality follows termwise: the coefficient of \(\zeta^{-r}\) is \(t^{h+r-1}\gamma_{h,r}\), exactly the factor by which \(t^{L_0}\) acts on \(T^{(r-1)}\alpha\). Since \(t\) is a geometric unit, this coordinate transport is integral.

The actual module fusion operation, in its specified separation expansion, is

\[
\mathsf F_t(u\otimes a_0)
=Y_U(t^{L_0}a_0,t-1)u.
\tag{20}
\]

It sends \(u\otimes\mathbf1\) to \(u\). For a finite auxiliary state, every fixed output-weight coefficient in (20) is a finite sum; scalar pairing with any fixed graded test state is unambiguous. No unrestricted action of global positive-mode series on a completed fused output is required.

Divided translation covariance proves an exact residue formula for the compensator:

\[
\boxed{
\mathsf F_t(u\otimes K_h(\alpha))
=\operatorname{Res}_{z=t}
z^{h-1}F_0(z,t)Y_U(\alpha,z-1)u\,dz.
}
\tag{21}
\]

Indeed, substitute (19) in (20) and use
\(Y_U(e^{\zeta T}\alpha,t-1)=Y_U(\alpha,t-1+\zeta)\). Only the finite principal part at \(t\) contributes. Thus (21) uses the actual original module fields and preserves the labels \(A,U\).

For every fixed output grade, the integrand in (21) is a rational vector-valued function. The main residue at \(z=1\) is exactly the node mode action in (5), by (8). The full residue identity is

\[
\boxed{
P_\alpha(x^{-1}(1+x)^{n+h})u
+\mathsf F_t(u\otimes K_h(\alpha))
=-\operatorname{Res}_{z=0,\infty}
z^{h-1}F_0(z,t)Y_U(\alpha,z-1)u\,dz.
}
\tag{22}
\]

The finite input-weight condition from (4) is used on the main term. The two node residues on the right are retained; (22) is not a scalar fusion rule that omits them. It is a concrete genus-zero contour comparison for the selected global lift. Extension to the complete derived sewing object remains additional work.

## The compensator retains the full vacuum value

The vacuum component of (22) can be evaluated exactly. For a homogeneous positive-weight input \(u\in U_m\),

\[
\operatorname{pr}_0Y_U(\alpha,z-1)u
=(z-1)^{-h-m}\alpha_{h+m-1}u.
\tag{23}
\]

At \(z=0\), the factor \(F_0\) is regular and \(h\ge1\), so the differential in (22) has no vacuum residue there. At infinity it is \(O(z^{-m-1})dz\), since \(F_0\) has a finite node value. For \(m>0\), there is no residue at infinity either. Every component of each \(v_i\) in (4) has positive weight, so both node vacuum terms vanish on all selected inputs.

Consequently the auxiliary fused vacuum is exactly the negative of the main vacuum, before reduction modulo \(d\). Summing the canonical pairs gives

\[
\boxed{
\operatorname{pr}_0\mathsf F_t(\mathfrak K_n)
=-d_n\mathbf1,
\qquad
Q^n\mathfrak K_n
\longmapsto -Q^n\nu d_n\pmod R.
}
\tag{24}
\]

This equality holds over the separated-mark ring \(S\) and is independent of \(t\). It is obtained from actual residues and module products, not from assigning the desired value to a compensator.

Before fusion, the tensor product of the two vacuum projections kills \(\mathfrak K_n\), because its auxiliary factor has strictly positive weight. After fusion, (24) retains the full selected value. These are different functionals on the same finite tensor carrier. Their difference is precisely the effect that a vacuum-preserving channel comparison must control.

The same calculation is valid in \(Q_\nu\): all creation labels lie in \(I\), and actual \(I\)-fields act on the quotient module. Passing to the quotient that makes those fields vanish would delete (24), including the original torsion vacuum. It would therefore not preserve the prescribed linking.

## Scalar compatibility and remaining task

On the old complex, the vacuum correction belongs to \(H_I\) and is measured by the original-row connecting class. The two-mark lift introduces a genuine \(A\)-input and the explicit tensor \(\mathfrak K_n\); its linking-dual auxiliary factor is the actual dual module \(U\), not an arbitrarily identified vacuum line. Formula (24) shows why tensorwise vacuum evaluation cannot stand in for the fused scalar functional.

The main tail \(\mathcal N_n\) still lies in weights \(n+1\) through \(4n-1\) and remains available for pairing with the allowed original-row correction. The new global relation (18) also retains the auxiliary tensor, whose fused scalar is \(-\nu d_n\). Neither high auxiliary weight nor the existence of the global lift forces either pairing to vanish.

The construction now provides an actual integral global map (15), an explicit cone boundary (17), and an actual module-fusion comparison (21)–(24). What remains is an integral derived change-of-channel map compatible with the original \(H_I\)-valued correction and with the retained node residues, or a holomorphic relation controlling their combined finite pairing. The direct single-simple-pole lift is excluded, and discarding the auxiliary creation term loses exactly the selected arithmetic value. No universal divisibility conclusion follows yet.
