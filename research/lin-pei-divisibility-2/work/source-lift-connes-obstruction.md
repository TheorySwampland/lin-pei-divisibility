# Source lift and its Connes obstruction

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full and the latest status inspected. A mixed extension of the selected free resolution into the actual current coefficient bar exists precisely when its module-bar map is chain nullhomotopic. This gives an endpoint obstruction and a separate, explicit extension class carried by the free \(C\)-lift. For the alternative free-mixed source, the first obstruction of the original degree-two cycle has a finite detector built from actual state actions. On a normalized three-bar its value is an ordered main-action cup term; on the selected first Connes image it is the prescribed period. These statements retain the old source. They do not construct the missing native collision comparison or annihilate its period.

## The fixed source and actual current bar

Keep the original free resolution

\[
P_2=N=A_n\otimes C_n
\xrightarrow{\iota}
P_1=\widetilde T=A_n\otimes U_n,
\qquad T=\widetilde T/N.
\tag{1}
\]

All calculations can be made over the actual coefficient ring \(\Lambda\) at a finite sewing truncation. The displayed source modules, after that scalar extension, are finite free. Write \(\mathcal B\) for the actual old-relative current module bar, with differential \(\beta\), and \(C\) for its actual old-relative one-coefficient mixed bar, with operators \(b,B\). The established [current retraction](current-bar-retraction.md) gives

\[
J:\mathcal B\longrightarrow C,
\qquad \rho:C\longrightarrow\mathcal B,
\qquad e:C_j\longrightarrow C_{j-1},
\]
\[
bJ=J\beta,\quad \rho b=\beta\rho,\quad
\rho J=1,\quad eb=-be,\quad
\rho eB=\rho,\quad eJ=0.
\tag{2}
\]

The relative operators include their specified signs on the shifted old summand. Thus the old correction is retained in every chain and equation below.

Suppose the prescribed ordinary source map has actually been represented as

\[
g:P\longrightarrow\mathcal B,
\qquad g_1:\widetilde T\longrightarrow Z_1(\mathcal B),
\qquad g_2=0,
\qquad g_1\iota=0,
\tag{3}
\]

and put \(f_0=Jg\). For the endpoint presentation, \(g_1\) includes the actual old-current correction. Identifying this map with the full original ordered and fused collision source remains comparison data: the retraction does not construct that identification.

## A finite mixed extension is equivalent to a nullhomotopy

First give \(P\) the zero Connes operator. A negative cyclic source map with leading term \(f_0\) must begin

\[
f^-=f_0+u\kappa+\cdots,
\qquad |u|=-2,\quad |\kappa|=2.
\]

Its first chain-map equation is

\[
\boxed{b\kappa+Bf_0=\kappa d_P.}
\tag{4}
\]

Apply \(\rho e\). If \(h=\rho e\kappa\), equations (2) give

\[
-\beta h+g=hd_P,
\qquad\text{hence}\qquad
\boxed{g=\beta h+hd_P.}
\tag{5}
\]

Conversely, suppose an actual chain homotopy \(h:P\to\mathcal B[1]\) satisfies (5). Then the explicit formula

\[
\boxed{\kappa=BJh,\qquad f^-=Jg+uBJh}
\tag{6}
\]

satisfies (4), and \(B\kappa=0\). It is therefore a full negative cyclic map with only one correction. No further tower or convergence choice is needed.

Consequently

\[
\boxed{
\begin{aligned}
&f_0\text{ has a first negative cyclic extension from }(P,B_P=0)\\
&\quad\Longleftrightarrow g\text{ is chain nullhomotopic}\\
&\quad\Longleftrightarrow f_0\text{ has the finite extension (6).}
\end{aligned}}
\tag{7}
\]

This is stronger than requiring the endpoint homology map to vanish. The homotopy in (5) must also respect the actual relation module \(N\).

## The free lift gives a separate extension class

In components, (5) is the pair of actual chain equations

\[
\boxed{
\beta h_1=g_1,
\qquad
\beta h_2=-h_1\iota,
}
\qquad
h_1:\widetilde T\to\mathcal B_2,\quad
h_2:N\to\mathcal B_3.
\tag{8}
\]

The first obstruction is the induced map

\[
\overline g:T\longrightarrow H_1(\mathcal B).
\tag{9}
\]

It vanishes exactly when the first equation of (8) can be solved: \(\widetilde T\) is free, so a chain filling can be chosen for each basis element. Fix one such \(h_1\). Since \(g_1\iota=0\), the relation values \(h_1\iota(n)\) are actual closed two-chains. Their homology classes define

\[
\omega_{h_1}:N\longrightarrow H_2(\mathcal B),
\qquad n\longmapsto[h_1\iota(n)].
\tag{10}
\]

Changing \(h_1\) by a cycle-valued map changes (10) by restriction of a map \(\widetilde T\to H_2(\mathcal B)\). Every such homology-valued map can be lifted to cycles because \(\widetilde T\) is free. Thus the invariant second obstruction is

\[
\boxed{
\mathfrak o(g)=
[\omega_{h_1}]
\in
\operatorname{coker}\!\left(
\operatorname{Hom}_\Lambda(\widetilde T,H_2\mathcal B)
\longrightarrow
\operatorname{Hom}_\Lambda(N,H_2\mathcal B)
\right)
\cong\operatorname{Ext}^1_\Lambda(T,H_2\mathcal B).
}
\tag{11}
\]

Its vanishing is necessary and sufficient for the second equation in (8), after changing \(h_1\). For sufficiency, choose the cycle-valued change so that every value of the modified \(h_1\iota\) is a boundary, then lift those boundaries through \(\beta:\mathcal B_3\to B_2(\mathcal B)\), using the freeness of \(N\).

Therefore (7) has the exact two-stage criterion

\[
\boxed{\overline g=0\quad\text{and}\quad\mathfrak o(g)=0.}
\tag{12}
\]

No integrated \(C\)-state was discarded to obtain (11). The class is precisely the obstruction carried by its actual lift-change chains.

Over the original DVR \(R\), choose Smith coordinates with \(N\) generated by \(a_i t_i\) inside \(\widetilde T\). Let \(h_i\) be an actual filling of \(g_1(t_i)\). Then (11) is the explicit list

\[
\boxed{
[a_i h_i]\in H_2(\mathcal B)/a_iH_2(\mathcal B).
}
\tag{13}
\]

The factor \(a_i\) is retained. A change of filling adds \(a_i\) times a homology class; it does not license division by \(a_i\). Formula (13) is also a practical finite test whenever the relevant actual two-cycle quotient has been computed.

The native face representative \(\mathcal A_h=-F_hb\) does not detect (10): it vanishes on each closed lift-change chain. Its vanishing there is the cochain identity \(b^2=0\), not evidence that (11) vanishes in homology. A detector for (11) needs additional actual state-product data on these closed two-cycles.

## The source correction changes the cone mixed operator

When (8) has been solved, the cone of the finite map (6) has underlying ordinary cone

\[
Q_r=C_r\oplus P_{r-1},
\qquad b_Q(c,p)=(bc+f_0p,-d_Pp),
\]

and the explicit Connes operator

\[
\boxed{B_Q(c,p)=(Bc+BJh(p),0).}
\tag{14}
\]

Equations (4) and \(B^2=0\) prove \(b_QB_Q+B_Qb_Q=B_Q^2=0\). The off-diagonal term is necessary: setting it to zero would require the false strict compatibility \(Bf_0=0\) in general.

For the primitive specifically supplied by the homotopy, the original-degree cycle

\[
\Gamma_t=(-Jh_1(t),t)
\]

satisfies \(B_Q\Gamma_t=0\) literally. This gives a genuine cyclic enhancement with a degree-two selected cycle, conditional on (12). The source has \(B_P=0\); it is not the free-mixed source whose whole cone has a contraction for multiplication by \(u\).

The specified native primitive need not be this \(Jh_1\). Retaining that primitive and its torsion lift-period imposes the additional conditions derived in [the prescribed relative Connes class](prescribed-relative-connes-class.md). In particular, for a prescribed primitive in the image of \(J\), its first cyclic lift forces its difference from \(Jh_1\) to be a boundary in the module-bar retract. For an arbitrary primitive, a cycle in \(\ker\rho\) remains and must not be deleted. Thus (14) is not an automatic period-preserving comparison for the original native cofiber.

## The free-mixed obstruction has an actual state detector

There is a different source enhancement that always exists. Give \(P\) its free mixed envelope

\[
\mathbb F(P)=P\oplus\eta P,
\qquad b(p+\eta q)=d_Pp-\eta d_Pq,
\qquad B(p+\eta q)=\eta p,
\]

and use the actual mixed map

\[
\widehat f(p+\eta q)=Jg(p)+BJg(q).
\tag{15}
\]

Let \(\widehat Q=\operatorname{Cone}(\widehat f)\). Suppose an actual current-bar primitive \(\mathcal H(t)\in C_2\) has been supplied, with \(b\mathcal H(t)=f_0(t)\). Then

\[
\Gamma_t=(-\mathcal H(t),t),
\qquad
B_{\widehat Q}\Gamma_t=(-B\mathcal H(t),-\eta t).
\tag{16}
\]

The second chain is the first obstruction to lifting the first as a negative cyclic cycle. Its source projection is known to retain \(-\eta t\). The following detector also locates its value on actual current faces.

Let \(F=\psi_h\rho:C_1\to F/R\) be the actual action cochain from [the state counterterm](relative-state-counterterm.md), understood coefficientwise over the fixed sewing ring. On a main-color coefficient and a positive ordinary enveloping word it is

\[
\psi_h((\epsilon u\otimes a)[x])
=-\frac{\operatorname{pr}_0(Y_xa)}d B(u,h).
\tag{17}
\]

It vanishes on the other specified color placements and on the old source. Write

\[
\Delta_h=\ell-Ff_0:T\longrightarrow F/R
\tag{18}
\]

for the actual state correction of [the native face representative](native-face-relative-period.md). Define a degree-three cochain on the free-mixed cone by

\[
\boxed{
\chi_h(c_3,n+\eta t)
=Feb(c_3)-\Delta_h(\pi t).
}
\tag{19}
\]

This is an ordinary closed cochain. Indeed, a degree-four source component is \(\eta n\), whose cone boundary is \(\eta\iota(n)\) because \(g_2=0\). The target contribution to (19) is killed by \(b^2=0\), and its source contribution is killed by \(\Delta_h\pi\iota=0\).

It is also the actual Euler transgression of the original relative representative. The constant term of the [source-cone contraction](current-cyclic-transgression.md#a-contraction-on-the-free-mixed-source-cone) is

\[
e_{\widehat Q}(c_3,n+\eta t)
=\bigl(ec_3+EJg_1(t),-t\bigr),
\]

where \(E\) is the integral second Cartan operator. For \(\Theta_h(c_2,t)=-Fb(c_2)+\Delta_h(\pi t)\), one has

\[
\boxed{\chi_h=\Theta_h e_{\widehat Q}.}
\]

Indeed, \(be=-eb\) gives the physical term in (19), and \(FbE=\psi_h\beta\rho E=0\) kills the displayed cross term. The cross term is retained in the actual chain operator even though its value under this particular cochain is zero. Thus (19) is derived from the original degree-two representative, rather than an unrelated assignment of the same scalar.

Using \(\rho eB=\rho\), its value on (16) is

\[
\begin{aligned}
\chi_h(B_{\widehat Q}\Gamma_t)
&=Feb(-B\mathcal H(t))+\Delta_h(\pi t)\\
&=FeBf_0(t)+\Delta_h(\pi t)\\
&=Ff_0(t)+\Delta_h(\pi t)\\
&=\ell(\pi t).
\end{aligned}
\tag{20}
\]

For the canonical coevaluation, this is the original selected \(\mu\). Under the stated linking normalization, \(\Delta_h\) vanishes on that selected element. Then the physical component \(Feb\) alone reads the entire \(\mu\) on \(-B\mathcal H(t)\).

Thus a nonzero selected phase obstructs the first cyclic lift in this free-mixed cone through a cochain determined by actual state actions. No arbitrary scalar extension or faithful operator trace is used. If no current-bar image of the native primitive has been supplied, (20) is a conditional comparison test; it does not manufacture such an image.

## A three-bar computes the ordered state-product value

The physical part of (19) has a direct finite formula. Take ordinary primitive currents \(x,y\), a main-color coefficient \(m=\epsilon u\otimes a\), and the auxiliary algebra-ideal entry \(n=m\otimes1\). In the actual normalized mixed bar,

\[
b(1[x|y|n])
=x[y|n]-1[xy|n]+1[x|yn]-n[x|y].
\tag{21}
\]

The displayed Euler formula is \(e(c_0[c_1|c_2])=-\delta(c_2)c_0[c_1]\). Apply it to (21) and then use the actual counit retraction. Since \(x\) is primitive, the right-action term has counit zero, giving

\[
\boxed{\rho eb(1[x|y|n])=m[xy]-(ym)[x].}
\tag{22}
\]

The diagonal state action is \(ym=\epsilon X_yu\otimes a+\epsilon u\otimes Y_ya\). Inserting (17), the terms with \(\tau_{xy}(a)=\tau_x(Y_ya)\) cancel. What remains is

\[
\boxed{
\chi_{\rm phys}(1[x|y|n])
=\tau_x(a)B(X_yu,h),
\qquad
\chi_{\rm phys}=Feb.
}
\tag{23}
\]

In particular, with the actual scalar current \(x=c=D_{d\mathbf1}\) and auxiliary vacuum, this is \(B(X_yu,h)\). Antisymmetrizing \(x,y\) recovers exactly

\[
\tau_x(a)B(X_yu,h)-\tau_y(a)B(X_xu,h),
\tag{24}
\]

the previously computed actual cup defect. Formula (23) shows that the first Connes detector is an ordered state-product operation in the original integral current action. The extra source component in (19) retains the normalization on inputs where the physical face cochain alone does not equal \(\ell\).

The constructive distinction is now explicit. A source with zero Connes operator needs the actual free-lift extension class (11) to vanish and needs the prescribed primitive compatibility separately. The free-mixed source exists without that premise, but (19)–(24) detect its first obstruction with the original selected value. Neither construction changes the original root resolution \((C\to U)\), its Tor cycles, or the full Tate deck data; matching those data to the native collision source remains required.
