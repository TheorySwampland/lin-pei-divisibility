# Current coefficient cyclic bar

Continuation: [the current-bar retraction](current-bar-retraction.md) now reduces the prescribed filling to an explicit actual module-bar cycle and proves that its image admits a negative cyclic lift exactly when that cycle is a boundary; every such lift is exact. The comparison with external theta coefficients and the required source shift are stated there.

Status: the actual compatible current action gives an integral associative coefficient bimodule and explicit Chevalley-to-Hochschild maps in degrees zero through two. A square-zero associative extension gives a genuine Connes operator while retaining the physical dual color and the old-current map. The actual colored collision primitive does not automatically map into this bar: its boundary is an explicit relative Hochschild class. A calculation on the actual scalar/dual-current subdiagram detects its absolute logarithmic representative before the old source and further current relations are imposed. This identifies a concrete low-degree OPE comparison that must be supplied before the expression \(BP\) has a meaning in this associative model. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Work at a fixed sewing truncation over the accepted integral coefficient ring. Let \(\mathfrak g\) be the compatible colored global current presentation, retaining its individual marked actions and the scalar current \(c=D_{d\mathbf1}\). Let

\[
\mathsf M=(A\oplus\epsilon M)\otimes(A_I^\circ\oplus\epsilon U),
\qquad M=U/C,
\tag{1}
\]

with the part of physical color degree greater than one set to zero when appropriate. The current action is the actual sum of the two local vertex actions. Alternatively, use the actual quotient dual color \(W_\nu=U/(C+A)\) for the \(H_I\)-correction problem. The formulas below use only that genuine module action and its Jacobi identity.

The physical dual color \(\epsilon\) is distinguished from the auxiliary square-zero ideal used below. Tracking both gradings avoids confusing a formal associative coefficient module with the original cotangent vertex algebra.

## An actual coefficient bimodule

Put \(\mathsf A=U_R(\mathfrak g)\), retaining the labelled current algebra rather than replacing it by its total operator image. Define

\[
\mathsf N=\mathsf M\otimes_R\mathsf A.
\tag{2}
\]

Its right action is multiplication on the second factor. Its left action is the actual Hopf diagonal action:

\[
a\cdot(m\otimes u)=\sum a_{(1)}m\otimes a_{(2)}u,
\qquad
(m\otimes u)\cdot a=m\otimes ua.
\tag{3}
\]

For a current \(x\), this reads

\[
x\cdot(m\otimes u)=xm\otimes u+m\otimes xu.
\tag{4}
\]

The two actions commute by associativity and the Hopf coproduct. Thus (2) is an actual integral \(\mathsf A\)-bimodule. No PBW basis or derived Shapiro theorem is needed to define it.

Use normalized Hochschild chains \(C_r(\mathsf A,\mathsf N)=\mathsf N\otimes\overline{\mathsf A}^{\otimes r}\), with

\[
b(n[x])=n\cdot x-x\cdot n,
\]
\[
b(n[x|y])=n\cdot x[y]-n[xy]+y\cdot n[x].
\tag{5}
\]

Let \(\iota(m)=m\otimes1\). For the current convention

\[
d[x,y;m]=[x;ym]-[y;xm]-[[x,y];m],
\]

the explicit comparison is

\[
\boxed{
\begin{aligned}
\Phi_0(m)&=\iota(m),\\
\Phi_1([x;m])&=-\iota(m)[x],\\
\Phi_2([x,y;m])&=-\iota(m)[x|y]+\iota(m)[y|x].
\end{aligned}}
\tag{6}
\]

Equations (4)–(5) directly give \(b\Phi_1=\Phi_0d\) and \(b\Phi_2=\Phi_1d\). In particular, the brackets in (6) are the actual current commutators, including their actual OPE central terms. This is an integral low-degree chain map, not a quasi-isomorphism assertion.

## A genuine cyclic completion

A general coefficient bimodule does not itself provide a cyclic operator. Here there is a specified associative completion:

\[
\boxed{
\mathsf E=\mathsf A\ltimes\mathsf N,
\qquad
(a,n)(a',n')=(aa',an'+na'),
\qquad \mathsf N^2=0.
}
\tag{7}
\]

In the normalized Hochschild complex of \(\mathsf E\), the summand containing exactly one \(\mathsf N\)-entry is preserved by \(b\) and by the actual Connes operator \(B\). It is an integral mixed complex. It can simultaneously be restricted to exactly one physical \(\epsilon\)-color, because multiplication and cyclic rotation preserve that count.

The coefficient-position chains in (5) embed in this complex. Cyclic rotation moves the coefficient ideal to other positions, so it is not suppressed. For example,

\[
B(n)=1[n],
\qquad
B(n[x])=1[n|x]-1[x|n].
\tag{8}
\]

Thus the image of the retained endpoint

\[
\sigma(m)=[c;m],\qquad cm=0,
\]

is the explicit Hochschild cycle

\[
\boxed{
z_\sigma=-\iota(m)[c],
\qquad
Bz_\sigma=-1[\iota(m)|c]+1[c|\iota(m)].
}
\tag{9}
\]

Formula (9) defines the first cyclic image without declaring a Connes operator on the current or collision complex. The square-zero completion is an associative comparison object; it has not been identified with the native chiral Zhu algebra or its punctured-normalization coefficient bimodule.

## The exact obstruction to mapping the collision primitive

The old source must be retained in the target as well. Apply (2)–(7) to the actual old current algebra \(\mathfrak g_{\mathrm{old}}\) and its coefficient module \(\mathsf M_{\mathrm{old}}=A\oplus\epsilon M\). The maps of current algebras and \(m\mapsto m\otimes\mathbf1\) give an associative algebra map \(\mathsf E_{\mathrm{old}}\to\mathsf E\): the auxiliary action of an old current on the vacuum is zero. Denote the induced mixed-complex map by \(f\), and put

\[
\mathcal R_r=C_r(\mathsf E)\oplus C_{r-1}(\mathsf E_{\mathrm{old}}),
\qquad
b(x,y)=(bx+fy,-by),
\qquad
B(x,y)=(Bx,-By).
\tag{9a}
\]

These formulas satisfy \(bB+Bb=0\). Thus this is the actual relative mixed bar for the specified old-current inclusion. The compatible maps (6) give its current-cone comparison in the displayed degrees.

Write the genuine colored collision identity as \(dP=\sigma+i\Omega\), where \(d\Omega=0\). Its relative chain is \(\widehat P=(P,-\Omega)\), with boundary \((\sigma,0)\). A comparison retaining the prescribed old component must supply an actual bar chain \(p\in C_2(\mathsf E)\) satisfying

\[
\boxed{bp=z_\sigma+f\Phi_1(\Omega).}
\tag{10}
\]

The absolute endpoint class and the obstruction with that old component fixed are respectively

\[
\boxed{\gamma(m)=[-\iota(m)[c]]\in HH_1(\mathsf E)_{\text{one coefficient, one dual color}}.}
\qquad
\boxed{\gamma_{\Omega}(m)=[z_\sigma+f\Phi_1(\Omega)]\in HH_1(\mathsf E).}
\tag{11a}
\]

Here \(\gamma\) is only the absolute endpoint class; it is not the full relative obstruction. If the old component may change by an old Hochschild one-cycle, the obstruction is instead exactly

\[
\boxed{\Gamma(m)=[(z_\sigma,0)]\in H_1(\mathcal R).}
\tag{11b}
\]

Equation (10) is necessary and sufficient to extend the degree-two map with the indicated old component. Vanishing of (11b) is necessary and sufficient when that component is allowed to vary. Extending to further OPE and ternary relations imposes their additional chain identities. Nothing in the ordinary current antisymmetrization (6) supplies (10): the source \(P\) contains a diagonal state-product collision and is not a Chevalley wedge.

If an actual \(p\) satisfying (10) is supplied, then \(\widehat p=(p,-\Phi_1\Omega)\) is the specified relative image of \(\widehat P\). Its Connes image is now defined, and

\[
\boxed{
B\widehat p=(Bp,B\Phi_1\Omega),
\qquad b(B\widehat p)=-(Bz_\sigma,0).
}
\tag{12}
\]

If two relative choices differ by a relative Hochschild two-cycle \(z\), their cyclic images differ by \(Bz\). Thus even after (11b) vanishes, the comparison of \(B\widehat P\) retains a definite higher ambiguity. If the old correction has separately been mapped to zero, (10) reduces to \(bp=z_\sigma\), and \(b(Bp)=-Bz_\sigma\). In the scalar case where all entries have homological degree zero,

\[
B(a_0[a_1|a_2])
=1[a_0|a_1|a_2]+1[a_1|a_2|a_0]+1[a_2|a_0|a_1].
\tag{13}
\]

This is an actual three-position cyclic expression with no averaging denominator.

## The unit OPE exposes the missing relation

The obstruction has a concrete calculation on an actual small current subdiagram. Fix a positive dual state \(v\), and retain

\[
c=D_{d\mathbf1},\qquad x=D_{\epsilon v}.
\]

The scalar field is central, so these two currents commute. On the coefficient submodule generated by the vacuum \(e\) and the two color placements \(m_1,m_2\) of \(v\), their actual actions are

\[
ce=cm_1=cm_2=0,
\qquad xe=m_2-m_1.
\tag{14}
\]

The main and auxiliary Cauchy residues give respectively \(-v\) and \(+v\). After keeping only one physical dual color, \(xm_1=xm_2=0\). For a chosen torsion endpoint, \(m_1\) has its actual order in \(M\), while the auxiliary lift \(m_2\) is retained integrally.

The current Chevalley relation is only

\[
d[c,x;e]=[c;m_2]-[c;m_1].
\tag{15}
\]

It moves the endpoint between colors but does not contract their common class. This is exactly the distinction between the product of two Cauchy kernels and the additional global product kernel in the actual colored primitive.

For the restricted abelian algebra, \(U(Rc\oplus Rx)=R[c,x]\). Let \(V\) be the coefficient quotient identifying \(m_1=m_2=\bar v\) and sending \(e\) to zero. Sending \(x\) to zero gives a compatible algebra and bimodule map to

\[
R[c],\qquad V\otimes_RR[c],
\]

where the target bimodule is symmetric. The endpoint has image

\[
\boxed{-\bar v\,dc\in HH_1(R[c],V\otimes_RR[c])
\cong (V\otimes_RR[c])\,dc.}
\tag{16}
\]

The displayed Hochschild group follows directly from the two-term diagonal resolution of the polynomial algebra. That resolution is free, so it remains valid for torsion \(V\). The element in (16) is nonzero whenever \(\bar v\ne0\).

The same detection persists after the square-zero cyclic completion: the target algebra is \(R[c]\ltimes(V\otimes_RR[c])\), and its map \(HH_1\to\Omega^1\) sends the endpoint to \(-\bar v\,dc\). Applying the derivation \(\partial_c\) sends this form to \(-\bar v\ne0\). Thus a cyclic rotation or insertion of a bar unit does not supply the missing primitive in this subdiagram.

This is not a proof that (11a) survives after every other VOA current is restored, or that the relative class (11b) is nonzero. Further currents or the actual old-source image can kill it. It is a precise calculation showing why the small enveloping-current bar alone does not reproduce the geometric primitive: the actual collision uses

\[
(d\mathbf1)_{-1}\epsilon v=d\epsilon v
\tag{17}
\]

together with its retained main and node faces. The Lie module relation (15) records only the difference of the two local actions. A bar comparison must send the full state-product relation (17) and those faces to a genuine solution of (10), or exhibit an allowed variation of the old component that kills (11b).

## Relation with the selected cofiber

The selected cofiber from [normalized cyclic cofiber](normalized-cyclic-cofiber.md) is defined on the actual collision primitive, not on an assumed bar image. A map of that cofiber into the present relative mixed complex requires (10), and then compatibility with the lift-change two-cycles. Its degree-two period cannot be identified with \(B\widehat p\) solely from its degree or its scalar value: \(B\widehat p\) lies in degree three and has the different defining relation (12). Any comparison must state its shift or transgression explicitly.

If the lift of \(v\) changes by an element of \(C\), the actual collision primitives differ by the specified lift-period cycle. A comparison must map that cycle to the corresponding bar two-cycle; its Connes image is then part of the ambiguity just described. This retains the earlier extension class rather than replacing it by a scalar normalization.

## Native factorization scope

The existing native gluing theorem uses a derived associative chiral Zhu algebra and a specified punctured-normalization bimodule. It does not replace that bimodule by the regular algebra. See [Nafcha I, Theorem 1.3 and §5.2](https://arxiv.org/html/2603.30037v3#S5.SS2). Its local calculation identifies zeroth homology with the Zhu and mode-transition constructions, while retaining the derived objects; see [Nafcha II, Theorem 1.1](https://arxiv.org/html/2606.13986v2).

The present \(\mathsf N\) is explicit and uses the actual current action, but no identification with that native bimodule has been proved. Its square-zero completion and the actual old-source map give a real relative mixed bar, while (10)–(17) isolate the first missing OPE comparison. Establishing a native cyclic sewing theorem requires an actual filling of (11b), retaining the prescribed old component when required, compatible with the full colored product and node relations; it then requires the specified native bimodule comparison and arithmetic pairing.
