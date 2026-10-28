# A derived divided square of the actual selected source

Research date: 2026-10-28. The genuine Dold–Puppe divided square of the original marked two-term source has an additional degree-one class. Its map through the original stress Gram differential acts on this class by \((d/3)^2\), where \(D=2d\). The original physical quadratic cap on the stress cell then gives exactly \(n^2D^2/24\). This supplies an actual derived quadratic carrier and its conductor map.

A tempting degree-raising transgression has a precise naturality obstruction. A degree-one operation exists on the marked model, but its defect through the actual \(12n\) Gram map is the displayed derived class. When \(d\) is odd, no chain homotopy repairs that square. This restricts that proposed operation; it does not prove divisibility or exclude a corrected physical comparison.

The full [ENTRY.md](../ENTRY.md) and [input guide](../input/README.md) were read; the entry was reread before saving. The [selected half-rotation source](selected-half-rotation-extension.md), [primal quadratic descent](mixed-characteristic-ward-relation.md), and [mixed exterior correction](quadratic-exterior-descent.md) are used in their stated author-derived scopes. New calculations below await independent review. No independent proof audit or family test was undertaken.

## The actual marked map and its physical stress factorization

Work over the dyadic DVR \(R\), with fraction field \(K\), on the residual branch
\[
n\text{ odd},\qquad D=\dim V_n=2d.
\]
Keep the original form and modules:
\[
B(\omega,\omega)=12n,\qquad e=\frac{\omega}{12},\qquad
M_D=S+DL_e,\qquad \tau=De,\qquad
b=2\tau=\frac d3\omega.
\tag{1}
\]
The actual full-current cone is
\[
\mathsf E_D=\operatorname{Cone}\bigl(\mathsf C(S)\longrightarrow\mathsf C(M_D)\bigr).
\]
Its existing marked map from \(K_2=[R\xrightarrow2R]\), in homological degrees one and zero, is
\[
f_0(1)=\tau,\qquad f_1(1)=b.
\tag{2}
\]
The current differential, Hasse relations, and higher current terms remain in the target. The small complex specifies one actual marked map into the full source.

Put
\[
m=12n,\qquad \omega^*=\frac{\omega}{12n}=\frac en.
\]
Since \(n\) is a dyadic unit, \(\omega^*\in L_e\). The physical stress cell
\[
K_m=[R\omega\xrightarrow{m}R\omega^*]
\tag{3}
\]
maps into \(\mathsf E_e=\operatorname{Cone}(\mathsf C(S)\to\mathsf C(L_e))\). The selected map into \(\mathsf E_e\) factors through (3), with literal coefficients
\[
\boxed{
f_0=\beta=nD,\qquad f_1=\alpha=\frac D6=\frac d3,
\qquad m\alpha=2\beta.}
\tag{4}
\]
Indeed \(\tau=nD\,\omega^*\) and \(b=(D/6)\omega\). The invariant form and Gram multiplier are unchanged. The inclusion \(\mathsf E_D\to\mathsf E_e\) and all maps above come from actual state-module inclusions.

## The normalized divided-square complex

Let \(\Gamma_R^2\) be the degree-two divided power functor, with
\[
v\cdot v=2\gamma_2(v),\qquad
\gamma_2(av)=a^2\gamma_2(v),\qquad
\gamma_2(v+w)=\gamma_2(v)+v\cdot w+\gamma_2(w).
\]
Its Dold–Puppe derived functor applies \(\Gamma^2\) to a simplicial projective resolution and then normalizes; see [Breen–Mikhailov–Touzé, *Derived functors of the divided power functors*, §3](https://msp.org/gt/2016/20-1/gt-v20-n1-p04-s.pdf). The calculation below is explicit over \(R\); no residue-field classification is imported into the ramified setting.

For \(K_m=[Rp\xrightarrow m Rq]\), its Dold–Kan simplicial resolution has degree-\(r\) module
\[
Rq\oplus Rp_1\oplus\cdots\oplus Rp_r.
\]
The first face sends \(p_1\) to \(mq\) and shifts the other \(p_j\); an internal face merges adjacent \(p_j\); the last face drops \(p_r\). A degeneracy inserts a zero coordinate. Applying \(\Gamma^2\) and quotienting by degenerate simplices leaves
\[
\begin{array}{c|c}
\text{chain degree}&\text{basis}\\\hline
0&g=\gamma_2(q)\\
1&x=q\cdot p,\quad y=\gamma_2(p)\\
2&w=p_1\cdot p_2.
\end{array}
\]
There are no surviving terms in higher degree: a degree-two monomial cannot involve three or more nondegenerate coordinates. Alternating face sums give
\[
dx=2m\,g,\qquad dy=m^2g,\qquad dw=mx-2y.
\]
Consequently
\[
\boxed{
L\Gamma^2(K_m)=
\left[R\xrightarrow{(m,-2)}R^2
\xrightarrow{(2m,m^2)}R\right],}
\tag{5}
\]
in degrees two, one, and zero. In particular,
\[
\boxed{
L\Gamma^2(K_2)=
\left[R\xrightarrow{(2,-2)}R^2
\xrightarrow{(4,4)}R\right].}
\tag{6}
\]
The coefficients four come from the actual divided-power face maps. Replacing (6) by \([R\xrightarrow4R]\) deletes a genuine derived term.

For nonzero even \(m\), put
\[
z_m=\frac m2x-y.
\]
The kernel of \((2m,m^2)\) is \(Rz_m\), since \(R\) is a domain, while the preceding image is \(2Rz_m\). Thus
\[
\boxed{
H_0L\Gamma^2(K_m)=R/(2m),\qquad
H_1L\Gamma^2(K_m)=(R/2)z_m,\qquad
H_2L\Gamma^2(K_m)=0.}
\tag{7}
\]
For \(m=2\), these are \(R/4\) and \(R/2\), with \(z_2=x-y\). The ideal is the full \(2R\); ramification and nilpotents in \(R/2R\) remain.

## The selected derived class and its exact conductor map

A map \(K_2\to K_m\) with coefficients \((\beta,\alpha)\) satisfying \(m\alpha=2\beta\) induces the normalized map
\[
\begin{array}{c|c}
\text{degree}&L\Gamma^2(f)\\\hline
0&g\longmapsto\beta^2g\\
1&x\longmapsto\alpha\beta x,\quad y\longmapsto\alpha^2y\\
2&w\longmapsto\alpha^2w.
\end{array}
\tag{8}
\]
For (4), \(\beta=(m/2)\alpha\). Hence
\[
\boxed{
L\Gamma^2(f)(z_2)=\alpha^2z_m
=\left(\frac d3\right)^2z_{12n}.}
\tag{9}
\]
The square is forced by a map of normalized complexes. The degree-one coefficient \((d/3)^2\) and degree-zero coefficient \((nD)^2\) cannot be interchanged.

Applying the derived functor to (2) gives the actual class
\[
\boxed{
\kappa_D=L\Gamma^2(f)_*([z_2])
\in H_1L\Gamma^2(\mathsf E_D).}
\tag{10}
\]
Its marked simplicial representative is
\[
\tau\cdot b-\gamma_2(b).
\tag{11}
\]
Here \(b\) denotes the degree-one cone simplex with faces \(2\tau\) and zero. This is not an expression in the ordinary divided power algebra of the degree-zero state module. Both terms have boundary \(4\gamma_2(\tau)\); the degree-two simplex gives twice (11) as a boundary.

When the full current presentation is not projective over \(R\), \(L\Gamma^2(\mathsf E_D)\) uses a simplicial projective replacement. The marked map from projective \(K_2\) lifts in the derived category. All actual current and Hasse relations remain. Naive application of \(\Gamma^2\) to a nonflat underived quotient is not substituted. Formula (11) describes the marked image from the explicitly free source (6).

The image of (10) in \(H_1L\Gamma^2(\mathsf E_e)\) factors through (9). It is not proved that \([z_m]\), or its selected multiple, survives that full-current map. Generic-fiber acyclicity of \(K_m\) gives no integral vanishing of the class (7).

## The original physical quadratic evaluation on the stress cell

On the conformal discriminant the original linking function is
\[
q_n(a\omega^*)
=\frac n2B(a\omega^*,a\omega^*)
=\frac{na^2}{2m}\pmod R.
\tag{12}
\]
It is well defined modulo \(m\), because \(m\) is even. Its divided-power linearization on \(H_0L\Gamma^2(K_m)=R/(2m)\) sends
\[
g\longmapsto\frac n{2m}=\frac1{24}\pmod R.
\tag{13}
\]
For the degree-one comparison, the original stress vector singles out
\[
\frac m2\omega^*=\frac\omega2.
\]
This order-two class has the original weighted quadratic value
\[
q_n(\omega/2)=\frac{nm}{8}=\frac{3n^2}{2}\pmod R.
\tag{14}
\]
Since \(4\mid m\), it is killed by two and determines a well-defined comparison on this physical stress cell:
\[
\chi_m:(R/2)z_m\longrightarrow K/R,\qquad
z_m\longmapsto q_n(\omega/2).
\tag{15}
\]
The normalization uses the given conformal vector and original form. It is not asserted to be a natural transformation on arbitrary complexes or to extend through the full current source.

Combining the actual map (9) with (14) gives
\[
\boxed{
\chi_{12n}\!\left(L\Gamma^2(f)_*[z_2]\right)
=\left(\frac d3\right)^2\frac{3n^2}{2}
=\frac{n^2D^2}{24}\pmod R.}
\tag{16}
\]
The [selected half-rotation](selected-half-rotation-extension.md#the-selected-half-class-is-the-residual-degree-one-element) obtains this value from the original current homotopy and
\[
H_1\left[R/4\longrightarrow(\tfrac12R)/2R\right]=2R/4R.
\]
Equation (16) does not itself construct a chain map between that target and \(L\Gamma^2(\mathsf E_D)\). It supplies a specified derived source class, actual conductor map, and physical stress-cell observation. The extension to the full current complex is still missing.

## A precise naturality obstruction for a degree-raising operation

For even \(m\), the complex (5) has an integral degree-one chain map
\[
\begin{aligned}
T_m(g)&=\frac m2x-y=z_m,\\
T_m(rx+sy)&=-\frac m2(2r+ms)w,\\
T_m(w)&=0.
\end{aligned}
\tag{17}
\]
Direct substitution gives \(dT_m+T_md=0\). It induces reduction \(R/(2m)\to R/2\). For \(m=2\),
\[
T_2(g)=x-y,\qquad T_2(rx+sy)=-2(r+s)w.
\]
It is a legitimate operation on this marked model, but is not natural through the physical Gram map.

Put
\[
u=m/2=6n,\qquad \alpha=d/3,\qquad\beta=u\alpha,
\qquad c=\alpha^2(1-u^2).
\]
For \(F=L\Gamma^2(f)\), let \(\Delta=FT_2-T_mF\). The complete normalized formula is
\[
\boxed{
\Delta(g)=c\,z_m,\qquad
\Delta(rx+sy)=-2c(r+s)w,\qquad
\Delta(w)=0.}
\tag{18}
\]
It induces the defect \(1\mapsto\alpha^2z_m\) from \(H_0L\Gamma^2(K_2)\) to \(H_1L\Gamma^2(K_m)\), because \(u\) is even.

If \(c\in2R\), the explicit degree-two map
\[
H(g)=\frac c2w,\qquad H(x)=H(y)=H(w)=0
\]
satisfies
\[
\Delta=dH-Hd.
\tag{19}
\]
If \(c\notin2R\), no such homotopy exists: (18) is nonzero on homology. Since \(1-36n^2\) is a dyadic unit and \(d\) is an integer, the obstruction vanishes exactly when \(d\) is even.

Changing the particular formula for \(T_m\) cannot repair naturality while preserving the nonzero operation induced by \(T_2\). Every \(R\)-linear map
\[
H_0L\Gamma^2(K_m)=R/(2m)\longrightarrow R/2
\]
kills \(\beta^2g\), since \(\beta=nD\) is even. But \(FT_2\) sends \(g\) to \(\alpha^2z_m\). When \(d\) is odd, no degree-one \(R\)-linear operation on the stress-cell model can make this square commute even on homology.

The obstruction uses the actual selected inclusion and original stress Gram cell, with every coefficient fixed. A model-wise transgression cannot simply be declared natural. Additional physical pairing, current, or exterior corrections remain possible; (18) specifies the class that such a correction must carry.

## Relation to the corrected source and the remaining gap

The accepted exterior calculation gives
\[
\mathcal G_C(h_n)=
(f+D)I\big|_{S_0\wedge S_n}
-I\big|_{\Lambda^2S_n},
\qquad f=n(2n+1).
\]
Its selected parity is \(\binom D2\bmod2\), while (9) has coefficient \((d/3)^2\bmod2\). Both detect the integer \(d\)'s parity. This does not identify their full physical sources. The antisymmetric pairing still has factor two, and the actual exterior collision and dual contacts remain. A physical comparison must connect these specified source classes, rather than delete the mixed correction.

The companion [multiplicative Ward calculation](multiplicative-quadratic-ward-source.md) investigates the actual second jet of \((1+tAB)(1+tBA)^{-1}\) for endpoint maps. Endpoint determinant identities alone do not supply the missing physical current observation here.

Cofinite evaluated quotients induce maps of the actual selected cone and hence images of (10). Applying the derived functor retains Tor from a nonflat quotient. Cofiniteness does not prove that the image vanishes or that (15) extends to it.

The exact remaining step is an actual current-compatible quadratic observation, or a corrected source comparison, relating \(\kappa_D\) to the selected half-rotation and exterior counterterm. It must retain the primal quadratic boundary contribution, original dual conductor, Gram multiplier \(12n\), and naturality defect (18). No such extension or holomorphic nullhomotopy is constructed here. The universal Lin–Pei proposition remains open.
