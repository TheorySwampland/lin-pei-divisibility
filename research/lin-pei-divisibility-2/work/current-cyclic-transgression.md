# Current cyclic transgression and the source cone

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. The actual one-coefficient current bar contains a strict mixed retract, not merely a Hochschild retract, onto the free mixed envelope of its module bar. This identifies its selected first cyclic layer explicitly. A compatible contraction for multiplication by the cyclic parameter also exists on the free-mixed source cone, with a specified correction term. These results give a further obstruction to mapping that layer to the full scalar Tate cycle with nonzero residue. They do not identify the native degree-two lift-period with an absolute degree-one endpoint or with its degree-shifted Connes transgression.

## The actual retract and its free mixed envelope

Use the objects and integral operators constructed in [the current bar retraction](current-bar-retraction.md):

\[
C=C^{(1)}_\bullet(\mathsf A\ltimes\mathsf N),
\qquad \mathcal B=\mathcal B_\bullet(\mathsf A,\mathsf M),
\qquad J:\mathcal B\longrightarrow C,
\qquad \rho=\pi r:C\longrightarrow\mathcal B.
\tag{1}
\]

Their differentials are \(b,\beta\). Write \(e,E\) for the displayed Euler Cartan operators, of degrees \(-1,+1\). The identities needed here are

\[
\begin{gathered}
bJ=J\beta,\qquad \rho b=\beta\rho,\qquad \rho J=1,\\
be+eb=0,\qquad BE+EB=0,\\
Be+eB+bE+Eb=1,\qquad \rho B=\rho E=0,\\
\rho eB=\rho.
\end{gathered}
\tag{2}
\]

There is also the strict identity

\[
eJ=0.
\tag{3}
\]

Indeed, every term of the Hopf section \(J\) has its unique \(\mathsf N\)-coefficient at the root, while all barred entries lie in \(\mathsf A\). The formula for \(e\) applies the Euler derivation to the last barred entry, hence vanishes on each such term.

For any chain complex \((P,d)\), define its free mixed envelope

\[
\mathbb F(P)=P\oplus\eta P,
\qquad |\eta|=1,
\]
\[
b_{\mathbb F}(p+\eta q)=dp-\eta dq,
\qquad B_{\mathbb F}(p+\eta q)=\eta p.
\tag{4}
\]

Here \(\eta\) is a new mixed-complex generator, unrelated to the physical dual color or the auxiliary square-zero coefficient. Its square is zero. Given a chain map \(i:P\to C\), the unique mixed map extending it is \(p+\eta q\mapsto i(p)+Bi(q)\).

For (1), define

\[
\boxed{
S(p+\eta q)=Jp+BJq,
\qquad
R(c)=\rho c+\eta\rho ec.
}
\tag{5}
\]

These are strict mixed maps and

\[
\boxed{RS=1_{\mathbb F(\mathcal B)}.}
\tag{6}
\]

For example,

\[
RBc=\eta\rho eBc=\eta\rho c=B_{\mathbb F}Rc,
\]

while \(\rho eb=-\beta\rho e\) proves compatibility with \(b\). Equations (2)–(3) give \(RJp=p\) and \(RBJq=\eta q\). Thus the full free mixed module-bar summand is present integrally in the actual current complex. No projectivity, PBW comparison, averaging, or additional coefficient flatness is used.

## The first cyclic layer is an explicit transgression

Put \(D=b+uB\), with \(|u|=-2\). The negative cyclic complex of (4) is

\[
\mathbb F(P)^-=P[[u]]\oplus\eta P[[u]],
\qquad
D(p+\eta q)=dp+\eta(up-dq).
\tag{7}
\]

There is a chain projection

\[
\Pi_{\mathbb F}:\mathbb F(P)^-\longrightarrow P[1],
\qquad \Pi_{\mathbb F}(p+\eta q)=q_0,
\tag{8}
\]

where \(q_0\) is the constant coefficient in \(u\), the shifted differential on \(P[1]\) is \(-d\), and \(u\) acts as zero there. This projection is \(R[[u]]\)-linear. It is a quasi-isomorphism: the \(R\)-linear inclusion \(q\mapsto\eta q\), together with

\[
H(p+\eta q)=\sum_{j\ge1}u^{j-1}q_j,
\tag{9}
\]

satisfies \(DH+HD=1-\iota\Pi_{\mathbb F}\). The inclusion and this homotopy are only asserted to be \(R\)-linear. In particular the inclusion is not a strict \(R[[u]]\)-linear map from a module with zero \(u\)-action.

Composing (8) with the negative cyclic map induced by \(R\) gives

\[
\boxed{
\Pi:C^-\longrightarrow\mathcal B[1],
\qquad
\Pi\left(\sum_{j\ge0}u^jc_j\right)=\rho e c_0.
}
\tag{10}
\]

For every actual module-bar cycle \(\xi\in Z_q(\mathcal B)\), there is therefore the explicit negative cyclic cycle

\[
\boxed{\mathsf t(\xi)=BJ\xi\in Z_{q+1}(C^-),
\qquad \Pi\mathsf t(\xi)=\xi.}
\tag{11}
\]

It needs no higher cyclic components: \(bBJ\xi=-BJ\beta\xi=0\) and \(B^2=0\). Consequently its homology class is nonzero exactly when \([\xi]\ne0\), and

\[
\boxed{u\mathsf t(\xi)=D(J\xi).}
\tag{12}
\]

For the actual colored endpoint,

\[
\xi_v=-m_v[c]+m_{(T+k)v}[e_{\mathrm{old}}],
\tag{13}
\]

formula (11) gives a genuine degree-two transgression retaining the exact old-chain correction. This differs from asserting that \(J\xi_v\), in degree one, has a negative cyclic lift. The latter still requires \([\xi_v]=0\), as proved in the preceding note. Here the unchanged nonzero module-bar class occurs one degree higher, in a layer killed by \(u\).

All maps in (5) are natural under the actual old-current inclusion. Thus (5)–(12) apply equally to its relative mixed cone, with the usual negative sign for odd operators on the shifted old summand. The old component in (13) is retained, not set to zero by this transgression.

## A contraction on the free-mixed source cone

Let \(P\) be the actual selected carrier resolution

\[
P_2=N\longrightarrow P_1=\widetilde T,
\qquad H_1(P)=T,
\tag{14}
\]

or the one-generator resolution of the selected normalization line. Let \(i:P\to\mathcal B\) be the prescribed chain map into the actual module bar. In the endpoint presentation its degree-one component is (13), evaluated on the coefficient class; its degree-two component is zero. The latter prescription is a chain map because the coefficient class kills \(N\).

The induced mixed map is

\[
f:\mathbb F(P)\longrightarrow C,
\qquad f(p+\eta q)=Ji(p)+BJi(q).
\tag{15}
\]

Consider the actual negative cyclic cone

\[
\mathcal Q=\operatorname{Cone}(f^-),
\qquad
D_{\mathcal Q}(c,s)=(D_Cc+f(s),-D_{\mathbb F}s).
\tag{16}
\]

The current contraction is \(K_C=e+uE\), with \(D_CK_C+K_CD_C=u\). On (7), put

\[
K_{\mathbb F}(p+\eta q)=q,
\qquad
D_{\mathbb F}K_{\mathbb F}+K_{\mathbb F}D_{\mathbb F}=u.
\tag{17}
\]

These contractions need not commute strictly with \(f\). Their exact defect is nevertheless controlled. Define a degree-zero map

\[
L(p+\eta q)=-EJi(q).
\tag{18}
\]

Then

\[
\boxed{K_Cf-fK_{\mathbb F}=D_CL-LD_{\mathbb F}.}
\tag{19}
\]

On \(p\), both sides equal \(uEJi(p)\). On \(\eta q\), the left side is \(eBJi(q)+uEBJi(q)-Ji(q)\). Use (2), (3), and \(EB=-BE\) to obtain \(-D_CEJi(q)-EJi(dq)\), exactly the right side of (19).

Consequently the cone has the explicit degree-minus-one operator

\[
\boxed{
K_{\mathcal Q}(c,p+\eta q)
=\bigl(K_Cc+EJi(q),-K_{\mathbb F}(p+\eta q)\bigr),
}
\tag{20}
\]

and a direct calculation gives

\[
\boxed{D_{\mathcal Q}K_{\mathcal Q}
+K_{\mathcal Q}D_{\mathcal Q}=u\,1_{\mathcal Q}.}
\tag{21}
\]

The cross term in (20) is necessary: simply putting the two contractions diagonally on a mapping cone would leave the defect (19). This is a source-relative statement with the actual carrier resolution, not just the absolute current contraction. It is also natural after retaining the old-current cone, since every operation used in it has that naturality.

## The original degree-two cofiber needs a different identification

Suppose a primitive \(h(p)\in C_2\) has actually been supplied for an input \(p\in P_1\): \(bh(p)=Ji(p)\). Then

\[
\Gamma_p=(-h(p),p)
\tag{22}
\]

is a degree-two cycle in the underlying ordinary source cone. An actual native collision primitive gives the analogous cycle in its own collision cofiber. No map of those primitives to \(C\) is inferred here.

Even when (22) exists in the current source cone, its literal negative cyclic lift in the free-mixed enhancement (16) is obstructed if \([p]\ne0\in H_1(P)\). The first Connes image projects to

\[
-\eta p\in H_2(\mathbb F(P),b).
\tag{23}
\]

This is nonzero exactly when \([p]\ne0\), because \(H_\bullet(\mathbb F(P),b)=H_\bullet(P)\oplus\eta H_\bullet(P)\). Thus (23) cannot be a Hochschild boundary. Equivalently, a proposed negative cyclic lift of \(\Gamma_p\) would project to a lift of the unshifted source class \(p\), but (7)–(8) put the source's negative cyclic homology in the \(\eta\)-shifted summand.

This obstruction is independent of the endpoint filling. It proves that the original degree-two selected cofiber period is not automatically its lift in the free-mixed cone. Its Connes transgression \(B_{\mathcal Q}\Gamma_p\), when (22) exists, is instead a degree-three negative cyclic cycle; its source projection is (23), and it is killed by \(u\) via \(D_{\mathcal Q}\Gamma_p=uB_{\mathcal Q}\Gamma_p\). A construction retaining the original degree-two normalization must specify the source shift or a different cyclic source. Renaming this degree-three class does not provide that identification.

## The full Tate residue cannot receive this layer

Let \(\mathcal S^-\) be the actual scalar Tate deck negative cyclic complex with constant external torsion coefficient module \(M_0\). Its [prime-power cycle](tate-prime-power-cyclic-lift.md), including the corrected quarter-order node, has a residue map

\[
\operatorname{res}:\mathcal S^-\longrightarrow M_0[[u]][1],
\tag{24}
\]

whose value on the chosen cycle \(X(v)\) is \(v\). Componentwise, this map takes the vertical logarithmic residue on every Hochschild degree-one component and is zero on every other Hochschild degree and on the deck-homotopy component. It kills Hochschild boundaries and the Connes images of degree-zero chains. It is therefore a chain map, and it is \(R[[u]]\)-linear. Its degree shifts are the ones visible in

\[
\operatorname{res}(u^rX(v))=u^rv
\qquad(r\ge0).
\tag{25}
\]

Multiplication by \(u\) is injective on \(M_0[[u]]\), even though \(M_0\) has arithmetic torsion. Thus \(u^r[X(v)]\ne0\) whenever \(v\ne0\).

Suppose an \(R[[u]]\)-linear chain comparison from \(C^-\), or from the source-relative cone \(\mathcal Q\), sends one of its \(u\)-annihilated homology classes to the scalar Tate class \([X(v)]\), with the appropriate fixed degree shift. Equations (12) or (21) imply that \(u[X(v)]=0\). Applying (24) instead gives \(uv=0\), forcing \(v=0\). Hence

\[
\boxed{
\text{no such comparison can retain a nonzero full Tate residue.}
}
\tag{26}
\]

This is a cyclic-parameter obstruction, distinct from the moving-mark coefficient connection and from the old-source degree obstruction (23). It is not an obstruction to the scalar Tate cycle itself. A scalar target reduced or made relative to multiplication by \(u\) can retain an arithmetic period in a first \(u\)-torsion layer, and is not excluded by (26). Such a target is different from the full scalar negative cyclic object in (24).

The new actual data are the mixed retract (5), the transgression (11), and the source-cone contraction (20). They locate a possible normalized comparison more precisely, while preserving the native lift-period and its source placement as separate data. They prove neither that the selected scalar period vanishes nor that the genuine color-moving OPE cofiber is already the free-mixed current source cone.
