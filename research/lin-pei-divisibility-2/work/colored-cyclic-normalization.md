# Colored cyclic normalization

Status: the scalar geometric slot of the colored primitive has an honest integral negative-cyclic comparison on the nodal normalization. Its first Connes image is computed and filled explicitly, and a conductor homotopy-pullback supplies an integral node correction relative to the marked-point base. A residue detects the resulting cyclic class. Absolute normalization over the original DVR instead retains a node \(d\log t\) mismatch; a concrete branch correction has a nonzero first Connes curvature. No Connes operator on the full colored chiral primitive is inferred. Written 2026-10-23.

## The scalar slot is geometric

The [entry](../ENTRY.md) was read in full. The actual colored primitive from [the preceding construction](colored-unit-current-primitive.md) has kernel

\[
G_t(z,w)=H_t(w)\bigl(Z(z/w)-Z(z/t)+Z(w)-Z(t)\bigr)
\tag{1}
\]

and labels \((d\mathbf1,\epsilon v)\). In the first field variable its scalar differential is

\[
\beta_{w,t}(z)
=\bigl(Z(z/w)-Z(z/t)+Z(w)-Z(t)\bigr)\frac{dz}{z}.
\tag{2}
\]

At \(Q=0\),

\[
\boxed{
\beta_{w,t}(z)
=d_z\log\frac{z-w}{z-t}
+\bigl(Z(w,0)-Z(t,0)\bigr)d_z\log z.
}
\tag{3}
\]

The first term has residues \(+1\) at \(z=w\) and \(-1\) at \(z=t\). The second is the old logarithmic node differential. Thus the state label \(d\mathbf1\) does not make the entire geometric slot a constant unit degeneracy.

For clarity, first treat the original scalar Cauchy differential

\[
\eta_t(z)=H_t(z,0)\frac{dz}{z}
=d_z\log g,\qquad
g=\frac{z-t}{z-1}.
\tag{4}
\]

The calculation for the first term in (3) is the same after replacing the branch ratio \(t\) by \(w/t\) and extending the coefficient base. Its \(d\log z\) term is retained as an old-node component.

## An actual negative-cyclic lift

Put

\[
S=R[t,t^{-1},(t-1)^{-1}],
\qquad
\mathcal B=S[g,g^{-1}].
\tag{5}
\]

Use the actual normalized Hochschild mixed complex \(C_\bullet(\mathcal B/S)\), with Hochschild differential \(b\) and Connes operator \(B\). Bars denote tensor positions modulo the scalar unit \(S1\). Define

\[
c_{2k+1}(g)
=g^{-1}\mid g\mid g^{-1}\mid\cdots\mid g,
\tag{6}
\]

with \(2k+2\) alternating factors. Then

\[
bc_1=0,\qquad
Bc_1=1\mid g^{-1}\mid g-1\mid g\mid g^{-1}
=bc_3.
\tag{7}
\]

The last equality is a direct normalized-bar calculation: every interior product in \(bc_3\) is a barred unit and vanishes. More generally,

\[
Bc_{2k-1}=k\,bc_{2k+1}\qquad(k\ge1).
\tag{8}
\]

There are \(k\) cyclic rotations of each alternating orientation in the Connes sum. Consequently, with \(|\mathfrak u|=-2\),

\[
\boxed{
\chi^-(g)=\sum_{k\ge0}(-1)^k k!\,\mathfrak u^k c_{2k+1}(g),
\qquad
(b+\mathfrak u B)\chi^-(g)=0.
}
\tag{9}
\]

This is an actual integral odd negative-cyclic cycle. It uses no inverse factorial and is unrelated to declaring a mixed structure on a Chevalley complex. It can also be truncated modulo \(\mathfrak u^{N+1}\) for any fixed \(N\).

The residue functional

\[
\rho(a_0\mid a_1)
=\operatorname{Res}_{g=0}a_0\,d_g a_1
\tag{10}
\]

satisfies \(\rho b=0\) and \(\rho B=0\) on degree-zero inputs, since the residue of an exact rational differential is zero. Applied only to the degree-one component, it is a continuous scalar cochain on the negative-cyclic complex, and

\[
\boxed{\rho(\chi^-(g))=1.}
\tag{11}
\]

Thus the first Connes obstruction is explicitly filled, while the geometric residue remains nonzero. Unit normalization does not contract this logarithmic class.

## The actual node comparison square

In the coordinate \(g\), the normalization of the punctured nodal curve is \(\operatorname{Spec}\mathcal B\). Its node branches are

\[
g|_{z=0}=t,\qquad g|_{z=\infty}=1.
\]

Set

\[
\mathcal D=S\oplus S,\qquad
\mathcal A=\{f\in\mathcal B:f(t)=f(1)\}.
\tag{12}
\]

The conductor is \((g-t)(g-1)\mathcal B\), and there is a genuine cartesian algebra square

\[
\begin{array}{ccc}
\mathcal A&\longrightarrow&\mathcal B\\
\downarrow&&\downarrow(e_t,e_1)\\
S&\longrightarrow&\mathcal D,
\end{array}
\tag{13}
\]

where the lower map is diagonal. The two evaluation ideals are comaximal because \(t-1\) is already a geometric unit.

The element \(g\) is not a unit of \(\mathcal A\): its branch values are \(t\) and \(1\). This is an obstruction to this particular unit's descent, not an assertion that its Hochschild or negative-cyclic differential cannot descend. The distinction is essential.

Let

\[
\mathcal G_S
=\operatorname{hofib}\left(
C_\bullet(\mathcal B/S)\oplus C_\bullet(S/S)
\longrightarrow C_\bullet(\mathcal D/S)
\right)
\tag{14}
\]

be the actual homotopy-pullback mixed complex. Write a degree-\(j\) element as \((a,s,h)\), with \(h\in C_{j+1}(\mathcal D/S)\), and use

\[
b(a,s,h)=(ba,bs,f(a,s)-bh),
\qquad
B(a,s,h)=(Ba,Bs,-Bh),
\tag{15}
\]

where \(f\) is branch evaluation minus the diagonal map. These formulas satisfy the mixed identities because all maps in (13) induce actual mixed-chain maps.

There is a natural mixed-chain map \(C_\bullet(\mathcal A/S)\to\mathcal G_S\). It is not asserted to be a quasi-isomorphism. Ordinary Hochschild or negative-cyclic excision for the conductor square is an additional comparison, not a consequence of the cartesian algebra square.

## An integral node filling relative to \(S\)

Let \(e=(1,0)\in\mathcal D\). The branch image of \(g\) is

\[
q=(t,1)=1+(t-1)e.
\tag{16}
\]

In \(C_\bullet(\mathcal D/S)\), its first logarithmic chain has the exact integral primitive

\[
\boxed{
q^{-1}\mid q
=b y_2,\qquad
y_2=(t-t^{-1})e\mid e\mid e
-(t-1)1\mid e\mid e.
}
\tag{17}
\]

Indeed,

\[
b(e\mid e\mid e)=e\mid e,
\qquad
b(1\mid e\mid e)=2e\mid e-1\mid e,
\]

and substitution gives (17). No division by two occurs.

The full negative-cyclic node filling is also explicit. All positive normalized chains of \(\mathcal D/S\) are of the form

\[
(Ae+B1)\mid e^{\otimes r},\qquad A,B\in S.
\]

On positive even degree, \(b\) is the integral involution

\[
(Ae+B1)\mid e^{\otimes 2m}
\longmapsto
\bigl((A+2B)e-B1\bigr)\mid e^{\otimes(2m-1)}.
\tag{18}
\]

On odd degree it is zero. Connes \(B\) is zero on odd chains, and on even chains is

\[
B\bigl((Ae+B1)\mid e^{\otimes2m}\bigr)
=(2m+1)A\,1\mid e^{\otimes(2m+1)}.
\tag{19}
\]

Let \(z_{2k+1}=(-1)^k k!\,c_{2k+1}(q)\), set \(y_0=0\), and recursively define

\[
\boxed{
y_{2k+2}
=b_{\mathrm{even}}^{-1}
\bigl(z_{2k+1}-B y_{2k}\bigr),
\qquad
Y^-=\sum_{k\ge0}\mathfrak u^k y_{2k+2}.
}
\tag{20}
\]

The inverse in (20) is exactly (18), with no extra arithmetic hypothesis. Therefore

\[
(b+\mathfrak u B)Y^-=\chi^-(q).
\]

Combining (9), (15), and (20) gives the genuine cycle

\[
\boxed{
\gamma=(\chi^-(g),0,Y^-)
\in CC^-_1(\mathcal G_S),
\qquad
\rho(\gamma)=1.
}
\tag{21}
\]

The same formulas give \(\gamma_N\) modulo \(\mathfrak u^{N+1}\). The residue ignores the node-correction component, kills boundaries by (10), and still takes value one. Thus the scalar geometric class has a specified integral relative-\(S\) cyclic descent in the conductor homotopy-pullback. Whether (21) comes from the native nodal algebra or the native sewn chiral object is not settled by this construction.

## Absolute normalization has a different first obstruction

Now take all Hochschild complexes over \(R\), so that the moving mark \(t\) is no longer a scalar in the base. The degree-one Hochschild class of the branch image of \(g\) is

\[
(d\log t,0)
\in\Omega^1_{S/R}\oplus\Omega^1_{S/R}.
\tag{22}
\]

Its class modulo the diagonal image is \(dt/t\ne0\). Hence the unchanged cycle \(\chi^-(g)\) cannot have the node filling (21) over \(R\), even after adding arbitrary diagonal node data. Relative-to-\(S\) normalization in (17) killed \(dt\); absolute normalization does not.

There is a concrete first-Connes calculation if one tries to repair the branches. Put

\[
f(g)=\frac{g-1}{t-1},
\qquad
\xi'_1=g^{-1}\mid g-f(g)t^{-1}\mid t
\in C_1(\mathcal B/R).
\tag{23}
\]

The correction has branch values \(1,0\), so it cancels the mismatch (22) at the level of \(HH_1\). But \(\mathcal B\) is smooth over \(R\), and the actual Connes map on its Hochschild homology is the de Rham differential. Thus

\[
\boxed{
[B\xi'_1]
=-d f(g)\wedge\frac{dt}{t}
=-\frac{dg\wedge dt}{t(t-1)}
\ne0
\quad\text{in }HH_2(\mathcal B/R)=\Omega^2_{\mathcal B/R}.
}
\tag{24}
\]

Here no factorial-normalized chain formula is used. The diagonal of \(\mathcal B\) over \(R\) has the regular sequence \(g_L-g_R,t_L-t_R\). Its integral Koszul resolution, tensored over \(\mathcal B\otimes_R\mathcal B\) with \(\mathcal B\), has zero differential and identifies \(HH_2\) with the free rank-one module \(\mathcal B(dg\wedge dt)\). The degree-two Koszul-to-bar comparison sends its generator to \(1\mid g\mid t-1\mid t\mid g\). Consequently \(B(a_0\mid a_1)=1\mid a_0\mid a_1-1\mid a_1\mid a_0\) represents \(da_0\wedge da_1\) under this integral identification. In particular the coefficient in (24) is a unit, so the free scalar class is nonzero, including at two. This argument does not use the raw differential-form projection on two bar positions, which would introduce a factor of two. Equation (24) is a first negative-cyclic lifting obstruction for this corrected degree-one class.

There is a stronger free-scalar statement. Any absolute closed one-form whose relative-to-\(S\) de Rham class is \([dg/g]\) has the form

\[
\alpha=\frac{dg}{g}+dF(g,t)+c(t)\,dt,
\qquad F\in\mathcal B,\quad c\in S.
\tag{24a}
\]

Indeed, equality of relative classes gives its \(dg\)-part, and closedness forces the difference of its \(dt\)-coefficient from \(\partial_tF\) to be independent of \(g\), since the coefficient ring has characteristic zero. The difference of its branch restrictions is

\[
\frac{dt}{t}+d\bigl(F(t,t)-F(1,t)\bigr).
\tag{24b}
\]

It cannot vanish: the second term is the differential of a rational function of \(t\), whose residue at \(t=0\) is zero, whereas the first has residue one. Thus no absolute closed free-scalar lift preserving this relative de Rham class has equal branch restrictions. This is a boundary connection obstruction, not just failure of the particular interpolation in (23).

The free-scalar qualification is essential. After imposing torsion coefficients, derivatives of powers can vanish and (24a) need not describe every closed form. The displayed linear interpolation still has the computed curvature (24), but a different torsion-sensitive correction is not excluded by this argument. No nonvanishing after every possible torsion correction is asserted.

On the full Tate curve, the corresponding theta ratio satisfies

\[
\frac{\Theta(Qz/t,Q)}{\Theta(Qz,Q)}
=t\,\frac{\Theta(z/t,Q)}{\Theta(z,Q)}.
\tag{25}
\]

Its logarithmic \(z\)-derivative is the global scalar Cauchy differential, but its multiplier is still \(t\). Equations (22)–(25) locate the additional moving-mark connection data. They do not assert that every possible absolute or derived cyclic enhancement is impossible.

## The scalar lattice remains a separate comparison

The geometric construction does not remove the nonflat scalar-label issue. Keep the rank-one allowed label module \(dS\) rather than identifying its generator with an unrestricted unit field. For \(v\in M[d]\), the cycle

\[
\alpha_d(v)=d\otimes\gamma_N\otimes v
\tag{26}
\]

is detected by the divided-label residue

\[
d\otimes x\otimes v\longmapsto\rho(x)v.
\tag{27}
\]

Its image under \(dS\hookrightarrow S\), followed by ordinary tensoring with \(M\), is zero because \(dv=0\). In the source, (27) still returns \(v\). Thus the actual cyclic comparison has a detectable kernel and the corresponding degree-two mapping-cone class. This is the geometric mixed-complex version of the [scalar-current saturation defect](scalar-current-saturation.md), rather than a way around it.

In particular, normalizing a barred state slot \(d\mathbf1\) after passing to the ambient unit algebra and normalizing the nonconstant geometric unit \(g\) are different operations. The former can erase the scalar lattice and torsion coefficient. The latter retains (11), together with the node correction (17) or the absolute obstruction (24).

## Relation to the colored primitive

The first scalar slot of \(\mathcal P(v)\) has the explicit relative geometric model (3), so (7)–(21) provide a genuine Connes calculation for that slot. The ordinary cotangent sphere functional divided by twelve, when integral on its stated domain, evaluates the positive-weight primitive with vacuum coefficient states to zero. The functional \(\Psi\) that instead returns the selected period first extracts and divides the auxiliary scalar ideal by \(d\). The two normalizations are not identified by the geometric cyclic construction.

No chain map from the entire colored global collision complex to (14), or to a native sewn bimodule mixed complex, has been constructed here. Such a map must carry both moving fields, their OPE collision and marked-point faces, the old logarithmic node term in (3), and the coefficient lattice comparison (26). Therefore \(B(\mathcal P(v))\) itself remains undefined in the present chiral model. The explicit scalar-slot \(B\)-image (7), its node homotopy (17)–(20), and its absolute curvature (24) are actual comparison data for constructing or obstructing that map; they are not a Connes operator assigned to the Chevalley cone.
