# Second distribution collision attachment

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full for batch 38 from `0a06e63`, and the current status inspected. The non-scalar second-distribution unary construction now attaches to actual ordered residue collisions. A collision augments the distribution algebra of the integrated first field and retains that of the second field. This works for the independent field distributions, and supplies the same map on every path through the existing three-input collision diagram.

The full scalar root unit kernel gives a further concrete result. Its ordinary relation remains \(b\mathscr R=d\mathcal Q-T_{\rm old}\). In the new unary comparison cone it produces an explicit mixed collision–unary cycle \(\Omega\), with a literal boundary for \(2\Omega\). A full-sewing coefficient functional gives \(\Omega\) value one modulo two in the specified attachment through three fields. Thus its order there is exactly two. Extension of this functional across arbitrary four-field collision chains is not proved. This new comparison cycle does not replace the original root relation \(\partial c=du-z\), its retained \(z\), or the original root Tor.

## The independent unary algebra

Keep the actual dyadic base \(S=R[[Q]]\), and put

\[
\mathscr D_2
=S[\mathsf d,\mathsf h]/
(\mathsf d^2-\mathsf d-2\mathsf h).
\tag{1}
\]

For field \(i\), the actual action from [the current transport](second-distribution-current-transport.md#non-scalar-state-action) is

\[
\mathsf d_i\longmapsto N_i=D_i+T_i+(L_0)_i,
\qquad
\mathsf h_i\longmapsto H_i,
\]

\[
H_i=\delta_{2,i}+D_i(T_i+(L_0)_i)
+T_i^{[2]}+T_i(L_0)_i+\binom{(L_0)_i}{2},
\quad
2H_i=N_i^2-N_i.
\tag{2}
\]

The operators on different fields commute. An actual ordered \(r\)-field section is therefore a module for

\[
\mathscr D_r=\mathscr D_2^{\otimes_S r}.
\tag{3}
\]

This retains separate unary operations on each integrated field. It is stronger data than restriction to the diagonal Hopf action. The main and auxiliary coefficient modules keep their original free or quotient placements.

## The literal two-field residue

Consider a collision in which the first field is integrated into the second. For homogeneous states \(a,b\) of weights \(h,k\), use \(z=z_2\) and \(u=z_1/z_2-1\). If \(F(z_1,z_2)\) is the coefficient in the logarithmic current frames, define

\[
C_j(F;h)(z)
=[u^j](1+u)^{h-1}F(z(1+u),z).
\tag{4}
\]

The complete ordered collision is

\[
\mathcal R_{12}(F;a,b)
=\sum_j C_j(F;h)(z)\,a_jb.
\tag{5}
\]

Every term has its actual fused state. Formula (5) is obtained by retaining the two current frames and the residue Jacobian: the resulting power of \(z\) is \(z^{h+k-j-2}\), exactly the current frame of \(a_jb\). The sums are interpreted in the accepted locally finite current completion.

The integrated first-field operators vanish under this residue:

\[
\boxed{
\mathcal R_{12}N_1=0,
\qquad
\mathcal R_{12}H_1=0.
}
\tag{6}
\]

The first equation is ordinary residue integration by parts. The second is the [actual Hasse residue identity](second-distribution-current-transport.md#the-second-unary-image-has-zero-marked-residue), applied with the second state as the module input. Its two summands are an ordinary derivative and a second Hasse derivative; both have zero residue integrally. There is no cancellation of two on a torsion coefficient module.

The retained second field has the output connection:

\[
\boxed{
\mathcal R_{12}N_2=N_{\mathrm{out}}\mathcal R_{12},
\qquad
\mathcal R_{12}H_2=H_{\mathrm{out}}\mathcal R_{12}.
}
\tag{7}
\]

For completeness, the ordinary identity follows directly from (4). The scalar simultaneous derivative gives the output derivative. The two state-translation terms use

\[
(Ta)_j=-j a_{j-1},
\qquad
a_jTb=T(a_jb)+j a_{j-1}b.
\]

Since \(C_j(F;h+1)=C_j(F;h)+C_{j-1}(F;h)\), their extra contribution is

\[
-\sum_j(j+1)C_j(F;h)a_jb.
\]

Together with the input weight \(h+k\), this supplies the exact fused weight \(h+k-j-1\). Consequently

\[
\mathcal R_{12}(N_1+N_2)=N_{\mathrm{out}}\mathcal R_{12}.
\tag{8}
\]

Combining (6) with (8) proves the first equation of (7). The second follows by applying the actual integral order-two transport to (8), with coproduct

\[
H_{\mathrm{diag}}=H_1+H_2+N_1N_2.
\]

Equivalently, verify the polynomial identity first on the actual free field lattices using (2); their output lattice is torsion free, so equality after multiplication by two proves equality there. The resulting integral identity is then carried through the original coefficient quotient. This proves (7) before reduction, rather than dividing an equality on the main torsion module.

Thus the residue is linear over the actual algebra map

\[
\boxed{
\phi_{12}:\mathscr D_2\otimes\mathscr D_2\longrightarrow\mathscr D_2,
\qquad
\phi_{12}=\varepsilon\otimes1.
}
\tag{9}
\]

All untouched field factors are carried identically. A marked residue instead augments the removed field factor, by the same integral calculation (6). These assertions retain singular mode products, including scalar vacuum returns.

## Actual bar attachment and three-input coherence

For an existing actual ordered residue diagram \(\mathcal Y_r\), take its ordinary normalized independent-distribution bar

\[
\mathcal B_{p,r}
=\mathcal Y_r\otimes_S(\mathscr D_{r,+})^{\otimes p}.
\tag{10}
\]

For a collision or marked face \(f:\mathcal Y_r\to\mathcal Y_{r-1}\), let \(\phi_f\) be the algebra map in (9), with its retained field names. The attached map is literal:

\[
\boxed{
f\bigl(a[x_1|\cdots|x_p]\bigr)
=f(a)[\phi_f(x_1)|\cdots|\phi_f(x_p)].
}
\tag{11}
\]

The usual bar differential commutes with (11), because (6)–(9) give the module identity and \(\phi_f\) preserves multiplication and augmentation. No state-product face is replaced by an ordinary current commutator.

For three fields ordered so that a collision retains the later field, every composite fusion path augments the first two distribution factors and retains the third. Marking the final fused field augments all three. Disjoint faces likewise induce the same composite algebra map. Hence every already established literal residue relation remains a relation after (11).

In particular this construction applies to the finite three-input diagram in [the cotangent collision calculation](cotangent-cyclic-tensor.md#a-finite-three-input-collision-homotopy). Its genuine kernel and state identity are

\[
\mathcal T_G=(b,a,\mathbf1;
G(z_1-z_2)/(z_2-z_3)),
\]

\[
b_{\rm col}\mathcal T_G
=A_G-F_G,
\qquad
A_G=(b,a;G),
\quad
F_G=(c_G,\mathbf1;s^{-1}),
\]

\[
c_G=\operatorname{Res}_sG(s)Y(b,s)a.
\tag{12}
\]

The ordinary/logarithmic current-frame conversion is made before applying (2). It changes none of the states or allowed local pole divisors. In the actual third-field direction, (11) gives the higher cell

\[
\boxed{
\partial\bigl(\mathcal T_G[\mathsf h_3]\bigr)
=H_3\mathcal T_G-A_G[\mathsf h_2]+F_G[\mathsf h_2],
}
\tag{13}
\]

using the convention \(\partial=b_{\rm un}+(-1)^p b_{\rm col}\) in this display. The third input is the retained field on both faces. The term \(H_3\mathcal T_G\), including its differentiated kernel, remains in (13).

The two faces in (12) still contract against an actual dual state to the same value \(B(u,c_G)\). For the actual transformed conformal Cauchy kernel, the selected value remains the recorded

\[
\lambda\frac{t^2+4t+1}{(t-1)^2}\,n\dim V_n,
\tag{14}
\]

when the allowed conformal label is \(\lambda\omega\). Formula (13) changes no normalization in this equality. The actual coordinate maps and both coevaluation factors from that calculation must still be used when transporting a pre-existing selected row. Equality of the local moment (14) is not an identification of the original native period.

This is an attachment to a specified finite OPE diagram whose underlying \(b_{\rm col}^2=0\) is already literal. More generally (10)–(11) apply to any supplied such diagram. They do not assert, without its missing permutation and collision data, that every raw ordered formula defines a complete integral chiral complex.

## The source comparison has universal actual cycles

Use the independent ordinary algebra

\[
\mathscr P_r=S[\mathsf d_1,\ldots,\mathsf d_r]
\longrightarrow\mathscr D_r.
\tag{15}
\]

The maps (11) commute with this inclusion. Thus they extend to its literal unary comparison cone, with vertical differential

\[
\partial_{\mathrm{u}}(y,o)=(b_2y+fo,-b_1o).
\tag{16}
\]

For an arbitrary actual coefficient section \(a\), not necessarily horizontal, put

\[
\boxed{
\begin{aligned}
\mathsf u_i(a)
&=(a[\mathsf h_i],-H_i a),\\
\mathsf k_i(a)
&=(a[\mathsf d_i|\mathsf d_i],
       ((1-N_i)a)[\mathsf d_i]).
\end{aligned}}
\tag{17}
\]

These are actual finite cone chains. Their exact identities are

\[
\boxed{
\partial_{\mathrm{u}}\mathsf u_i(a)=0,
\qquad
\partial_{\mathrm{u}}\mathsf k_i(a)=-2\mathsf u_i(a).
}
\tag{18}
\]

For the second identity, the target bar face is

\[
b_2(a[\mathsf d_i|\mathsf d_i])
=(N_i a)[\mathsf d_i]-a[\mathsf d_i]-2a[\mathsf h_i].
\]

Adding the ordinary component in (17) cancels both first-order bars; its remaining boundary is \(-N_i(1-N_i)a=2H_i a\). This proves (18) with all actual kernel returns retained.

The collision rule is equally explicit:

\[
\boxed{
\begin{aligned}
f\mathsf u_i(a)=f\mathsf k_i(a)&=0
&&\text{if field }i\text{ is augmented},\\
f\mathsf u_i(a)&=\mathsf u_j(fa),
&f\mathsf k_i(a)&=\mathsf k_j(fa)
&&\text{if field }i\text{ is retained as }j.
\end{aligned}}
\tag{19}
\]

In the first line, both the barred symbol and the actual \(H_i\)-output vanish under the face; neither is silently dropped. Thus (17) is meaningful even for the nonconstant root kernels, where simply writing \(a[\mathsf h_i]\) would not give a vertical cycle.

## A new cycle from the full root unit kernel

Use the actual scalar-root notation from [the unit collision homotopy](root-unit-collision-homotopy.md). Keep \(I_0=dR\mathbf1\), the free integrated dual scalar, and the main coefficient \(R/dR\). Assume \(d\in2R\), as on the relevant dyadic branches. Take \(q=d\), and write

\[
\mathcal Q=Q_d(\mathbf1),
\qquad
\mathscr R=\mathscr R_{d,d}(\mathbf1),
\qquad
T=T^{\rm old}_{d,d}(\mathbf1).
\]

Their actual kernels and full boundary are

\[
L(x,y)=Z(x/y)-Z(x/t)+Z(y)-Z(t),
\]

\[
\mathscr R:\quad K(x,y)L(y,z),
\qquad
\boxed{b_{\rm col}\mathscr R=d\mathcal Q-iT.}
\tag{20}
\]

The old term \(T\) is retained in (20). Its source membership is exactly the one specified in the preceding root note; it is not automatically an ordinary old-current chain.

Mark the **integrated free dual field**: it is field two in \(\mathcal Q\) and field three in \(\mathscr R\). The final main face producing \(T\) removes that field, and hence augments its distribution factor. The other faces are those of the complete table in the root note. Equations (19)–(20) therefore give

\[
\boxed{
\begin{aligned}
b_{\rm col}\mathsf u_2(\mathcal Q)
&=b_{\rm col}\mathsf k_2(\mathcal Q)=0,\\
b_{\rm col}\mathsf u_3(\mathscr R)
&=d\,\mathsf u_2(\mathcal Q),\\
b_{\rm col}\mathsf k_3(\mathscr R)
&=d\,\mathsf k_2(\mathcal Q).
\end{aligned}}
\tag{21}
\]

The disappearance of the old term in (21) has a precise reason: its actual residue augments the marked field. It has not disappeared from (20) or from the original source correction fiber.

For the remaining formulas use the equivalent total convention

\[
\partial=b_{\rm col}+(-1)^r\partial_{\mathrm{u}},
\tag{22}
\]

where \(r\) is the integrated-field degree. Define

\[
\boxed{
\Omega
=\mathsf u_3(\mathscr R)
+\frac d2\,\mathsf k_2(\mathcal Q).
}
\tag{23}
\]

The coefficient \(d/2\) is an actual element of \(R\), under the stated assumption. It does not divide a chain or a source class. Equations (18), (21), and the field degrees three and two give

\[
\boxed{
\partial\Omega=0,
\qquad
\partial\mathsf k_3(\mathscr R)=2\Omega.
}
\tag{24}
\]

Thus the two actual null-homotopies, one coming from scalar fusion and one from the second-distribution comparison, have a specified secondary cycle. All its ordinary-source entries are the explicit ones in (17). In particular it includes \(-H_3\mathscr R\) and \((1-N_2)\mathcal Q\); neither may be replaced by a constant state word.

## Its normalized period in the finite attachment

Let \(\mathcal Y_{\le3}^{\rm root}\) be the actual face diagram generated by the scalar chains in (20), their displayed individual faces, and their independent distribution operations, retaining the original coefficient and free-label resolution. It has no four-field collision generator. This defines the scope of the following nonvanishing statement.

On the three-field scalar component with ordered labels

\[
(d\mathbf1,d\mathbf1,\epsilon\mathbf1)
\tag{25}
\]

and vacuum pair coefficient, take the actual coefficient functional

\[
\ell(F)
=\operatorname{CT}_x
\operatorname{Res}_{y=1}
\operatorname{Res}_{z=1}
F(x,y,z)\,\frac{dz}{z}\frac{dy}{y}.
\tag{26}
\]

The final \(\operatorname{CT}_x\) is the accepted old Tate Laurent constant term in the remaining logarithmic current. The free scalar labels in (25) are the original basis vectors of \(I_0\); (26) extracts their coefficient and does not divide their actual products by \(d\).

The two simple-pole coefficients of the root kernel are both one. Hence, at every sewing order,

\[
\ell\bigl(K(x,y)L(y,z)\bigr)=1.
\tag{27}
\]

Each \(D_i\) or \(\delta_{2,i}\) has zero iterated residue/constant term in (26). Thus \(\ell\) is an augmentation-linear functional for the scalar distribution action. This assertion uses actual local residues and the same Hasse residue identity as (6), including at the main marks.

Modulo two, let \(\chi_3\) be the augmentation derivation on \(\mathscr D_3\) with

\[
\chi_3(\mathsf h_3)=1,
\qquad
\chi_3(\mathsf d_i)=0,
\qquad
\chi_3(\mathsf h_i)=0\quad(i\ne3).
\tag{28}
\]

It respects \(\mathsf d_i^2-\mathsf d_i-2\mathsf h_i\), and it kills the ordinary subalgebra in (15). Define a degree-four functional on the total comparison cone by

\[
\Phi(a[x])=\ell(a)\chi_3(x)\pmod2
\tag{29}
\]

on the target unary-degree-one, three-field component (25), and zero on all other components, including the shifted ordinary source.

This is a cocycle on the specified attachment. For vertical boundaries, augmentation-linearity of \(\ell\) kills action terms and the derivation \(\chi_3\) kills products of two augmentation elements. It also kills every ordinary inclusion term. There is no incoming four-field collision face in \(\mathcal Y_{\le3}^{\rm root}\). Therefore (27) gives

\[
\boxed{
\Phi(\Omega)=1\pmod2,
\qquad
\operatorname{Ann}_S[\Omega]=2S
\quad\text{in this specified attachment}.
}
\tag{30}
\]

The second term in (23) is in unary degree two and has zero value under (29). Combining the nonzero value with the literal boundary (24) proves the exact annihilator. Since (26) is coefficientwise over \(S\), multiplication by \(Q^m\) retains the value \(Q^m\pmod2\); positive sewing order does not remove this particular finite-attachment period.

The functional has **not** been extended across arbitrary four-field collision chains. Such a chain is exactly a possible additional incoming face for (29), and can couple a non-scalar state product to the scalar component (25). Equation (30) is therefore not a nonvanishing theorem for the full native object. It identifies a concrete new secondary period that a larger attachment must address.

## Marker transport prevents an automatic global detector

The issue is already visible in the scalar state-product image of the root faces. Write \(e=d\mathbf1\), \(v=\epsilon\mathbf1\), so \(ev=dv\), and retain the actual closed-loop coefficient \(n\) with \(nv=vn=m\). The root comparison uses the genuine words \(V_1=n[v|e]\) and \(W_1=n[v|e|e]\), as recorded in [the scalar state bar](scalar-state-bar-period.md).

After reversing the geometric input order into that convention, an internal state-bar fusion retains the first unary marker and augments the second. For example the marked word \(n[e|v]\), with its unary marker on the ordinary \(e\)-entry, has the two retained marked contributions

\[
-d\,(n[v];\text{marker on }v)
+(m[e];\text{marker on }e).
\tag{31}
\]

The first endpoint drops the marked entry; the internal product retains it while the resulting state becomes dual-colored. A projection that keeps only markers which were already on an integrated dual state is consequently not an integral chain map. It would send the input of (31) to zero and its boundary to \(-d(n[v];\text{marker})\).

Thus actual fusion can transfer the unary marker from an ordinary allowed label into a dual product. A detector for the complete collision attachment must include these transfers, rather than identify a marker position with a permanent physical color. Formula (29) avoids that unsupported assertion by specifying its finite field range. In particular its value is not inferred from a projection of the entire native complex onto a one-color scalar model.

## Original source and remaining cyclic condition

All operations above are linear on the full free integrated labels and commute with \(C\hookrightarrow U\). The old source inclusion remains the given one; adjoining the distribution bar does not change \(T\)'s old-source status or impose the Moore relation \(d\Gamma=0\). The [source correction fiber](scalar-source-change-fiber.md) still retains

\[
\partial c=du-z,
\qquad z\ne0
\tag{32}
\]

in its stated scalar model. The new operation (17) augments a removed integrated-field marker, which explains (21); it is not a period-preserving identification of \(\mathsf u_2(\mathcal Q)\) with the original root \(u\).

The previous constant unary comparison class and its modulo-four Tor also remain in the degree-one-field corner. Equations (17)–(24) add an actual collision relation between their nonconstant-kernel counterparts. They do not erase either that unary Tor or the original root Tor. The literal source correction fiber must carry all of these components when a full map is constructed.

The native marked connection commutes with the residue maps and the independent distribution actions, by the preceding transport construction. Consequently it acts entrywise on (10), (16), and (17), and differentiates the actual root kernels in (20). The previously computed terms \(D_tL=P(t)-P(x/t)\) and \(D_t(KL)\) remain. Likewise node inversion uses the actual antipode \(\mathsf h\mapsto\mathsf h+\mathsf d\), which commutes with the augmentation maps (9). These statements retain the product-rule return \([H_N,F]=(\delta_2F)+(DF)N\); no configuration kernel is treated as horizontal without checking both terms.

The concrete progress is the independent-unary collision map (9)–(11), the actual three-input cell (13), and the new full-root secondary cycle (23) with the exact finite-attachment period (30). A complete cyclic comparison still needs the higher collision and marker-transfer faces and their effect on this period, as well as the prescribed original source relation. No Connes operator on the full native collision complex, or vanishing of the selected Lin–Pei phase, is asserted.
