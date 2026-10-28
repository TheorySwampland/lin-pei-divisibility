# A coherent cyclic cube of the actual vacuum primitive

The actual sphere primitive admits a finite integral \(C_3\)-coherent tensor cube. The last correction is the signed chain \(-h_n^{\otimes3}\). The critical energy observation extends across the first two resolution equations modulo three, but extension across the last equation is equivalent to the vanishing of \((nD)^3\bmod3R\). Thus the cube constructs the complete source on which a holomorphic correction must act; it does not supply that correction.

The holomorphic circle witness also has a coherent cube. Its coefficient is \(\alpha^3\), and the smallest witness carrier retains a marked class with exact annihilator \((3,\alpha^3)\). A Bockstein detects this residual class instead of cancelling it. These are author derivations, not an independent review. The [entry](../ENTRY.md) was read in full for this task, and the [finite holomorphic witness](holomorphic-trace-source.md) and [actual sphere primitive](holomorphic-vacuum-nullhomotopy.md) are adopted with their original state and dual labels.

## Full cyclic primitive

Let \(C\) be a homological chain complex over the DVR \(R\), and suppose

\[
|c|=|v|=0,\qquad |h|=1,\qquad dc=dv=0,\qquad dh=c-v.
\tag{1}
\]

Products of letters below denote tensor products in \(C^{\otimes3}\), never multiplication in a quotient. Use the signed right cyclic permutation

\[
\sigma(a\otimes b\otimes c)
=(-1)^{|c|(|a|+|b|)}c\otimes a\otimes b,
\qquad N=1+\sigma+\sigma^2.
\tag{2}
\]

Define

\[
K_0=hcc+vhc+vvh,\qquad
K_1=hhc+hvh,\qquad
J=hhh.
\tag{3}
\]

Direct application of the tensor differential gives the complete coherence:

\[
\boxed{
\begin{aligned}
dK_0&=ccc-vvv,\\
(\sigma-1)K_0&=dK_1,\\
NK_1&=dJ,\\
(\sigma-1)J&=0.
\end{aligned}}
\tag{4}
\]

For example,

\[
\begin{aligned}
d(hhc)&=chc-vhc-hcc+hvc,\\
d(hvh)&=cvh-vvh-hvc+hvv,\\
dJ&=chh-vhh-hch+hvh+hhc-hhv.
\end{aligned}
\tag{5}
\]

The signs in (5) are essential. In particular,

\[
N(hhc)=hhc+chh-hch,
\qquad
N(hvh)=hvh-hhv-vhh.
\tag{6}
\]

A three-cycle acts trivially on \(h^{\otimes3}\), since moving its last odd factor past two odd factors has sign \(+1\).

For the periodic resolution, let the group cochain degree be \(p\), the internal homological degree be \(q\), and the total degree be \(q-p\). Put

\[
\delta^p=
\begin{cases}
\sigma-1,&p\text{ even},\\
N,&p\text{ odd},
\end{cases}
\qquad
D=d+(-1)^q\delta.
\tag{7}
\]

Place \(K_0,K_1,-J\) in bidegrees \((0,1),(1,2),(2,3)\). Each has total degree one, and (4) states exactly

\[
\boxed{D(K_0+K_1-J)=ccc-vvv.}
\tag{8}
\]

This finite chain lies in both the homotopy-fixed and Tate total complexes. There is no division by three and no averaging of \(K_0\). Equation (8) is natural under chain maps preserving the three supplied labels.

## Application to the original sphere source

Use the literal dual-state sphere source from [the vacuum homotopy](holomorphic-vacuum-nullhomotopy.md#a-finite-sphere-primitive-with-the-original-dual):

\[
c=c_n=\sum_i\varphi_i\otimes u_i,
\qquad v=Dc_0,
\qquad
h=h_n=\sum_i z^{-1}u_i\otimes\varphi_i\otimes\mathbf1.
\tag{9}
\]

Here \(u_i\) is a basis of the original \(S_n\), and \(\varphi_i\) is its literal linear dual. The actual residue differential gives \(dh_n=c_n-Dc_0\). Substitution into (3) yields

\[
\begin{aligned}
K_{0,n}&=h_n c_n c_n+D\,c_0h_nc_n+D^2c_0c_0h_n,\\
K_{1,n}&=h_nh_nc_n+D\,h_nc_0h_n,\\
J_n&=h_nh_nh_n.
\end{aligned}
\tag{10}
\]

Thus

\[
\boxed{D(K_{0,n}+K_{1,n}-J_n)=c_n^{\otimes3}-D^3c_0^{\otimes3}.}
\tag{11}
\]

All intermediate state, dual-state and vacuum factors remain present. The original invariant form identifies the literal dual with \(S^\#\), so (11) retains the original inverse-Gram coevaluations. It does not replace their pairing with a perfect seed pairing. The closed sphere chain has total global conformal degree zero; its homological degree is not the physical grade \(n\).

## Final evaluator obstruction

The obstruction can be calculated on the free small complex in (1), which maps to the actual source (9). Let \(Q\) be an \(R\)-module and fix \(z\in Q\). Define the degree-zero tensor functional

\[
F_0(ccc)=z,
\qquad F_0(w)=0
\quad\text{for every other word }w\in\{c,v\}^3.
\tag{12}
\]

An extension to a degree-zero cocycle on the total complex needs functionals \(F_j\) on internal tensor degree \(j\), lying in group degree \(j\), such that

\[
\boxed{
F_0d=F_1(\sigma-1),\qquad
F_1d=-F_2N,\qquad
F_2d=F_3(\sigma-1).
}
\tag{13}
\]

The first equation holds for some \(F_1\) if and only if \(3z=0\). Necessity follows by evaluating it on the invariant chain \(hcc+chc+cch\). For sufficiency, take

\[
F_1(chc)=z,\qquad F_1(cch)=2z,
\tag{14}
\]

with zero value on the other ten basis words of internal degree one. The three-cycle on the orbit \(hcc,chc,cch\) produces differences \(z,z,-2z\), which all equal \(z\) precisely when \(3z=0\).

Under the same condition, the second equation is solvable by

\[
F_2(hhc)=-z,
\qquad F_2(w)=0
\quad\text{on the other five degree-two basis words}.
\tag{15}
\]

Indeed, \(F_1d\) takes values \(z,2z,z\) on \(hhc,hch,chh\), respectively, and is zero on the corresponding words containing \(v\). Formula (6) proves (13) for this choice.

The last equation is different. For **every** solution of the first two equations,

\[
\begin{aligned}
F_2dJ
&=F_2NK_1
=-F_1dK_1\\
&=-F_1(\sigma-1)K_0
=-F_0dK_0
=-z.
\end{aligned}
\tag{16}
\]

Since \((\sigma-1)J=0\), no value of \(F_3\) can absorb a nonzero value in (16). Consequently

\[
\boxed{
\text{The first two correction equations are solvable}\iff3z=0,
\qquad
\text{all three are solvable}\iff z=0.
}
\tag{17}
\]

For the actual critical source, define the integral energy observation

\[
E(\varphi\otimes u)=\varphi(L_0u)
=\Theta(\varphi\otimes u)(\omega).
\tag{18}
\]

It has \(E(c_n)=nD\) and \(E(Dc_0)=0\). The functional \(E^{\otimes3}\bmod3R\) restricts to (12) with

\[
Q=R/3R,\qquad z=(nD)^3\bmod3R.
\tag{19}
\]

Thus the first two corrections are always available, while the last correction on the actual chain \(J_n=h_n^{\otimes3}\) requires the ternary target. Here \(nD\) is a rational integer, so \((nD)^3\in3R\) is equivalent to \(3\mid nD\), also for ramified \(R\).

The observation (18) does not annihilate sphere boundaries. Its exact defect is the energy Ward commutator recorded in the [vacuum note](holomorphic-vacuum-nullhomotopy.md#the-selected-value-is-a-boundary-evaluation). Hence (11) does not establish that (18) extends as in (13). Equation (16) isolates that additional compatibility as an actual finite source equation.

## The holomorphic circle primitive retains its scalar

Write the actual finite holomorphic identity as

\[
\alpha\omega=\sum_i u_i\circ v_i,
\qquad0\ne\alpha\in R.
\tag{20}
\]

Let \(\mathcal Z_1\to\mathcal Z_0\) be the two-term integral circle-source complex: \(\mathcal Z_0=S\), and the differential sends each retained labelled pair \([u,v]\) to its actual state \(u\circ v\). Keep

\[
H_\alpha=\sum_i[u_i,v_i],\qquad dH_\alpha=\alpha\omega.
\tag{21}
\]

No assertion about integral Zhu homology is made by introducing this presentation. It simply retains the literal primitive and its state equality. Applying (3) with \(c=\alpha\omega\), \(v=0\), \(h=H_\alpha\) gives

\[
\boxed{
\mathcal K_\alpha
=\alpha^2H_\alpha\omega\omega
+\alpha H_\alpha H_\alpha\omega
-H_\alpha H_\alpha H_\alpha,
\qquad
D\mathcal K_\alpha=\alpha^3\omega^{\otimes3}.
}
\tag{22}
\]

The terms of (22) occupy the same three bidegrees as in (8). In particular, \(-H_\alpha^{\otimes3}\) must be retained before any projection to a Tate quotient or selected observation.

More generally, an actual relation \(dH=\alpha x-y\), with \(x,y\) closed of degree zero, produces

\[
\begin{aligned}
K_0&=\alpha^2Hxx+\alpha yHx+yyH,\\
K_1&=\alpha HHx+HyH,\\
J&=HHH,
\end{aligned}
\qquad
D(K_0+K_1-J)=\alpha^3x^{\otimes3}-y^{\otimes3}.
\tag{23}
\]

Thus lower-grade returns are cubed as actual sums before being transported. Formula (23) does not replace their cube by only its diagonal terms in the integral chain complex.

## Exact residual class of the minimal witness carrier

Consider the free two-term carrier

\[
C_\alpha=[Rh\xrightarrow{\ d\ }Rx],
\qquad |h|=1,\qquad |x|=0,\qquad dh=\alpha x.
\tag{24}
\]

It maps to (21) by \(x\mapsto\omega\), \(h\mapsto H_\alpha\). This map need not be injective on homology; additional actual VOA relations can matter. The following exact calculation concerns the carrier (24), with no such extra relation imposed.

In the periodic Tate total complex of \(C_\alpha^{\otimes3}\), let

\[
a=x^{\otimes3}
\tag{25}
\]

occupy bidegree \((0,0)\). It is a cycle. The norm from bidegree \((-1,0)\) gives \(3a\) as a boundary, while (22) gives \(\alpha^3a\) as a boundary. In fact,

\[
\boxed{\operatorname{Ann}_R([a])=(3,\alpha^3).}
\tag{26}
\]

Here is the complete coefficient argument. Use internal bases

\[
\begin{array}{c|c}
q&\text{basis}\\\hline
0&a=xxx\\
1&B_1=hxx,\ B_2=xhx,\ B_3=xxh\\
2&C_1=hhx,\ C_2=hxh,\ C_3=xhh\\
3&J=hhh.
\end{array}
\tag{27}
\]

Put \(Z=C_1-C_2+C_3\). Then

\[
\begin{aligned}
dB_i&=\alpha a,\\
dC_1&=\alpha(B_2-B_1),\\
dC_2&=\alpha(B_3-B_1),\\
dC_3&=\alpha(B_3-B_2),\\
dJ&=\alpha Z,\\
NC_1&=Z,\qquad NC_2=-Z,\qquad NC_3=Z.
\end{aligned}
\tag{28}
\]

Every total-degree-one chain is a sum with coefficients

\[
t\,a+\sum_i b_iB_i+\sum_i c_iC_i+kJ
\tag{29}
\]

in group degrees \(-1,0,1,2\), respectively. For its differential to equal \(ra\) with all other components zero, the resolution equations force

\[
\begin{aligned}
r&=3t+\alpha(b_1+b_2+b_3),\\
b_2&=b_1-\alpha(c_1-c_3),\\
b_3&=b_1-\alpha(c_1+c_2),\\
c_1-c_2+c_3&=-\alpha k.
\end{aligned}
\tag{30}
\]

Eliminating \(b_2,b_3,c_3\) gives

\[
\boxed{r=3(t+\alpha b_1-\alpha^2c_1)-\alpha^3k.}
\tag{31}
\]

This proves the reverse containment in (26). The two displayed primitives prove the forward containment. No unspecified higher-degree chain can alter this calculation: the internal tensor complex has degrees only zero through three, so (29) lists the entire total degree one.

If \(e=v_\pi(3)\) and \(s=v_\pi(\alpha)\), the marked class therefore has exact order ideal

\[
\pi^{\min(e,3s)}R.
\tag{32}
\]

For an unramified DVR and a nonunit \(\alpha\), it is a nonzero class of exact order three. Thus coherent cubing alone does not cancel the witness denominator, even when the desired image has exponent three.

## Bockstein comparison

The failure in (26) is compatible with Bockstein functoriality. For any complex of free \(R\)-modules, a relation

\[
DH=\pi^r a
\tag{33}
\]

makes \(H\bmod\pi^r\) a cycle, and the connecting map for

\[
0\longrightarrow C\xrightarrow{\pi^r}C\longrightarrow C/\pi^rC\longrightarrow0
\tag{34}
\]

sends its class to \([a]\). This does not imply \([a]=0\). In the minimal carrier, the norm primitive and (22) give such relations with powers \(e\) and \(3s\), after multiplying their primitives by units. The resulting Bockstein detects precisely the residual torsion allowed by (32).

For example, if \(R\) is unramified and \(\alpha=3u\), then

\[
D\mathcal K_\alpha=27u^3a.
\tag{35}
\]

The first ordinary three-Bockstein of \(\mathcal K_\alpha\bmod3\) is zero, since its divided boundary is \(9u^3a\). The norm primitive already has boundary \(3a\); its three-Bockstein is the nonzero class \([a]\). Replacing the factor \(\alpha^3\) by this Bockstein therefore recovers the obstruction, rather than an integral nullhomotopy for it.

## The divided-cube scalar comparison

There is a tempting arithmetic operation on an integer clearing scalar:

\[
\delta_3(a)=\frac{a-a^3}{3}\in\mathbb Z.
\tag{36}
\]

When \(3\mid a\), it lowers its ordinary three-adic valuation by one. The integral norm and cube primitives do allow this operation to be inserted into a closed secondary chain, but their comparison cancels the \(\delta_3\)-label.

Work in (24) with \(\alpha=a\in3\mathbb Z\), and now denote the marked degree-zero tensor by \(x^3\), to avoid confusing it with the integer \(a\). Let

\[
b=x^3\text{ in bidegree }(-1,0),\qquad Db=3x^3,
\tag{37}
\]

and retain the full cube primitive

\[
P_a=a^2B_1+aC_1-J,
\qquad DP_a=a^3x^3,
\tag{38}
\]

with bidegrees as in (22). Comparing the norm primitive for \(ax^3\), the cube primitive, and the norm primitive for \(3\delta_3(a)x^3\) gives

\[
\boxed{
Z_a=\frac a3b-P_a-\delta_3(a)b
=\frac{a^3}{3}b-P_a,
\qquad DZ_a=0.
}
\tag{39}
\]

Its class is not forced to vanish. In this minimal carrier it has exact annihilator

\[
\boxed{\operatorname{Ann}_R([Z_a])=3R.}
\tag{40}
\]

Indeed, the coefficient of \(J\) in bidegree \((2,3)\) is one. In any boundary of total degree one, a contribution to this component can only come from group degree one and internal degree three: there is no internal degree four. That contribution is \(-NJ=-3J\). Hence \(rZ_a\) can be a boundary only if \(r\in3R\).

For the converse, the explicit total-degree-two chain

\[
Q_a=
a^2B_1\text{ in }(-1,1)
+a(2C_1+C_3)\text{ in }(0,2)
-J\text{ in }(1,3)
\tag{41}
\]

satisfies

\[
\boxed{DQ_a=3Z_a.}
\tag{42}
\]

To check (42), its internal degree-zero part is \(a^3b\). The degree-one part is

\[
-a^2(B_1+B_2+B_3)+a^2(B_2+B_3-2B_1)=-3a^2B_1.
\]

The degree-two part is

\[
a(\sigma-1)(2C_1+C_3)-a(C_1-C_2+C_3)=-3aC_1,
\]

and the degree-three part is \(3J\). These are exactly the four components of \(3Z_a\).

Thus \([x^3]\) and \([Z_a]\) are simultaneously nonzero classes of exact order three when \(a\in3\mathbb Z\). In particular, when \(v_3(a)=1\), the scalar \(\delta_3(a)\) is a unit but \(\delta_3(a)[x^3]\ne0\) in this carrier. Closedness of (39), its Bockstein interpretation, and all cyclic correction equations therefore do not imply a saturation rule that replaces \(a\) by \(\delta_3(a)\). An actual VOA comparison would have to impose an additional relation on the retained final \(H_\alpha^{\otimes3}\) source.

An actual holomorphic comparison could still impose an additional relation in the target of (24). What (26) and (40) rule out is a formal cancellation from the single primitive, cyclic coherence, the divided-cube scalar, or Bockstein exactness alone. Such a comparison must kill the nonzero residual class with its original OPE and Ward labels retained.

The [ternary Tate source calculation](ternary-tate-source.md) supplies the separate distinction between the inherited conformal norm and the surviving cubic conformal state. Equations (22) and (26) show exactly what the holomorphic primitive adds to that distinction: a coherent \(\alpha^3\)-multiple boundary, whose residual class has not been proved to vanish in the actual chiral source.
