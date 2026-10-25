# Integral transfer of the cyclic connection

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. This note gives explicit integral transfer formulas for the cyclic operator and actual marked-coordinate connection along a specified chain contraction. It also constructs the resulting absolute-parameter comparison maps and their homotopy. No contraction from the associative current bar to the native state-labelled collision complex is asserted to exist. The formulas identify the precise actual chain data that would suffice, including when the coordinate connection commutes with the comparison only up to a supplied homotopy.

## The actual relative connection and the absolute Cartan operator

Use the base \(K=R[Q]/Q^N\), or its indicated sewing completion, and

\[
S=K[t,t^{-1},(t-1)^{-1}].
\tag{1}
\]

All operators fix \(Q\). The actual associative current algebra \(\mathsf E\) and its coordinate derivation \(\nabla_{\mathsf E}\) are those in [the absolute parameter construction](absolute-marked-parameter.md). On relative normalized bars

\[
C=C_\bullet(\mathsf E/S)
\]

the simultaneous entrywise connection satisfies

\[
\nabla_C(sc)=s\nabla_Cc+(\partial_ts)c,
\qquad [\nabla_C,b]=[\nabla_C,B]=0.
\tag{2}
\]

The operators \(b,B\) are \(S\)-linear; \(\nabla_C\) is a connection and is only \(K\)-linear.

On the **absolute** bar \(C_\bullet(\mathsf E/K)\), the integral normalized Cartan formulas for the \(K\)-derivation \(\nabla_{\mathsf E}\) are

\[
e_\nabla(a_0[a_1|\cdots|a_q])
=(-1)^{q+1}\nabla_{\mathsf E}(a_q)a_0[a_1|\cdots|a_{q-1}],
\]
\[
E_\nabla(a_0[a_1|\cdots|a_q])
=\sum_{1\le i\le j\le q}(-1)^{iq+1}
1[a_i|\cdots|a_{j-1}|\nabla_{\mathsf E}(a_j)|a_{j+1}|\cdots|a_q|a_0|\cdots|a_{i-1}].
\tag{3}
\]

With \(e_\nabla=0\) in degree zero, they obey

\[
be_\nabla+e_\nabla b=0,\qquad
BE_\nabla+E_\nabla B=0,
\]
\[
Be_\nabla+e_\nabla B+bE_\nabla+E_\nabla b=L_\nabla.
\tag{4}
\]

These are the finite normalized formulas over a commutative ground ring in [Banerjee, §2, equation (6)](https://www.numdam.org/item/10.1016/j.crma.2009.07.016.pdf#page=3). Thus, with \(D=b+uB\), \(|u|=-2\),

\[
\boxed{D(e_\nabla+uE_\nabla)
+(e_\nabla+uE_\nabla)D=uL_\nabla.}
\tag{5}
\]

There is no factorial or averaging denominator in (3).

The word absolute in this application is essential. The cap operator in (3) does **not** descend to relative bars over \(S\). Already

\[
1|t=0\quad\text{in }C_1(\mathsf E/S),
\qquad e_\nabla(1|t)=1.
\tag{6}
\]

The simultaneous Lie derivative in (2) descends because the derivatives of all balanced factors compensate; the single-entry cap in (6) does not. Consequently (5) cannot be used to declare \(u\nabla_C\) nullhomotopic in the relative complex. The relative parameter connection sequence in the preceding note retains exactly this missing direction.

## The exact contraction hypothesis

Let \((Y,d)\) be a proposed state-labelled collision complex over \(S\). The following transfer theorem starts with actual specified \(S\)-linear maps

\[
i:Y\longrightarrow C,
\qquad p:C\longrightarrow Y,
\qquad h:C\longrightarrow C[1],
\]
\[
\boxed{
b\circ i=i\circ d,
\quad pb=dp,
\quad pi=1,
\quad bh+hb=1-ip,
\quad hi=ph=h^2=0.
}
\tag{7}
\]

All objects and maps must retain the actual state lattices, old inclusion, colored face, and source carrier on which the comparison is claimed.

These hypotheses are not consequences of complex or rational quasi-isomorphism. For example the two-term integral complex \(R\xrightarrow{m}R\) cannot retract by \(R\)-linear chain maps onto its nonzero homology \(R/mR\): every map from that torsion module to the free degree-zero term is zero. Thus an unsupported integral deformation retract would erase precisely the kind of arithmetic source data relevant here.

The formula (7) is an input, not a claim that the current Lie bar already contains the diagonal state-product collision. In particular it must not be inferred from the degree-zero-through-two current antisymmetrization alone.

## All cyclic transfer coefficients

Define the following formal series, coefficientwise in \(u\):

\[
\begin{aligned}
i_u&=(1+u hB)^{-1}i,\\
p_u&=p(1+u Bh)^{-1},\\
h_u&=h(1+u Bh)^{-1}
=(1+u hB)^{-1}h,\\
D_Y&=d+u\,pB(1+u hB)^{-1}i.
\end{aligned}
\tag{8}
\]

Every inverse is its geometric formal series. Thus every coefficient is a finite composition of the given integral maps. There is no inversion of an arithmetic integer or of the operator \(hB\).

Put

\[
\boxed{
D_Y=d+\sum_{r\ge1}u^rB_r,
\qquad
B_r=(-1)^{r-1}pB(hB)^{r-1}i.
}
\tag{9}
\]

Direct substitution using (7) gives the contraction identities

\[
\begin{gathered}
D_Y^2=0,\qquad D_Ci_u=i_uD_Y,
\qquad p_uD_C=D_Yp_u,\\
p_ui_u=1,\qquad
D_Ch_u+h_uD_C=1-i_up_u,\\
h_ui_u=p_uh_u=h_u^2=0,
\qquad D_C=b+uB.
\end{gathered}
\tag{10}
\]

For instance, expanding the geometric identities \(i_u=i-u hBi_u\), \(p_u=p-u p_uBh\), and \(h_u=h-u hBh_u\), then replacing \(bh+hb\) by \(1-ip\), proves (10) successively in each coefficient of \(u\). Completeness makes these compatible identities of the full formal complexes.

The transferred cyclic structure need not be a strict mixed complex. Its first equations are

\[
dB_1+B_1d=0,
\qquad dB_2+B_2d+B_1^2=0.
\tag{11}
\]

Thus merely naming \(B_1=pBi\) a native Connes operator would omit \(B_2=-pBhBi\), which measures its square. Higher \(B_r\) are part of the comparison unless further actual identities kill or strictly rectify them. Formula (9) transfers the complete cyclic differential without making that extra claim.

## Transfer of the coordinate connection

On the complex with differential (9), set

\[
\boxed{\mathcal A(u)=p_u\nabla_Ci_u.}
\tag{12}
\]

Using (2) and the chain identities in (10) gives

\[
\boxed{[D_Y,\mathcal A(u)]=0.}
\tag{13}
\]

This calculation uses the connection as an operator on entries of \(i_u\); it does not treat the coefficients of the comparison maps as constant.

Because the maps in (8) are \(S[[u]]\)-linear and \(p_ui_u=1\),

\[
\mathcal A(u)(sy)=s\mathcal A(u)y+(\partial_ts)y.
\tag{14}
\]

Write \(\mathcal A(u)=\sum_{r\ge0}u^rA_r\). Then

\[
\boxed{
A_r=(-1)^r\sum_{a+b=r}
p(Bh)^a\nabla_C(hB)^b i.
}
\tag{15}
\]

The term \(A_0=p\nabla_Ci\) is a connection. Every \(A_r\) with \(r>0\) is \(S\)-linear, despite appearances in the individual summands of (15): its scalar symbol is \((\partial_ts)\) times the coefficient of \(u^r\) in \(p_ui_u\), which is zero. This cancellation is why \(S\)-linearity of the specified contraction is substantive.

Suppose the target already has its actual coordinate connection \(\nabla_Y\), commuting with \(d\), and the comparison is horizontal only up to an actual \(S\)-linear degree-one homotopy \(a:Y\to C[1]\):

\[
\boxed{\nabla_Ci-i\nabla_Y=ba+ad.}
\tag{16}
\]

The left side is \(S\)-linear, since the two connection symbols cancel. Equation (16) must be solved in \(S\)-linear maps on the actual carrier. A merely \(K\)-linear homotopy is not silently substituted.

Put \(k_0=pa\). Equations (7), (16) give

\[
A_0-\nabla_Y=dk_0+k_0d.
\]

Consequently

\[
\boxed{
\mathcal A'(u)
=\mathcal A(u)-(D_Yk_0+k_0D_Y)
=\nabla_Y+\sum_{r\ge1}u^rH_r
}
\tag{17}
\]

commutes with \(D_Y\), has exactly the prescribed constant connection, and satisfies

\[
\boxed{H_r=A_r-(B_rk_0+k_0B_r).}
\tag{18}
\]

All \(H_r\) are integral \(S\)-linear maps of degree \(2r\). Their complete recurrence is

\[
\boxed{
[d,H_r]=[\nabla_Y,B_r]
-\sum_{j=1}^{r-1}[B_j,H_{r-j}].
}
\tag{19}
\]

Here commutators are graded; the \(H_r\) and connections have even degree. In particular,

\[
[d,H_1]=[\nabla_Y,B_1].
\tag{20}
\]

Thus the first commutator sought in the absolute-parameter comparison has an explicit integral homotopy whenever the specified contraction and (16) are supplied. The higher equations do not require new denominator choices.

## A finite first formula using both comparison defects

There is also a useful degree-two formula before forming any infinite series. Suppose the two actual comparison defects have specified \(S\)-linear homotopies

\[
\nabla_Ci-i\nabla_Y=ba+ad,
\qquad
\nabla_Yp-p\nabla_C=dc+cb.
\tag{21}
\]

Then

\[
\boxed{H_1^{\mathrm{cmp}}=cBi-pBa}
\tag{22}
\]

satisfies

\[
\boxed{[d,H_1^{\mathrm{cmp}}]=[\nabla_Y,pBi].}
\tag{23}
\]

Indeed, the right side is

\[
(\nabla_Yp-p\nabla_C)Bi
+pB(\nabla_Ci-i\nabla_Y).
\]

Substitute (21), use \(bB=-Bb\), and collect it as \(d(cBi-pBa)-(cBi-pBa)d\). Every term is one of the specified finite chain operations.

If only (16) is supplied, a compatible projection homotopy is already determined by the contraction:

\[
\boxed{c=-pap-p\nabla_Ch.}
\tag{24}
\]

To prove this, write \(\nabla_Yp-p\nabla_C=-p(\nabla_Ci-i\nabla_Y)p-p\nabla_C(1-ip)\), then use (7). The map \(p\nabla_Ch\) is \(S\)-linear because its scalar symbol is \(ph=0\). Thus (24) is an allowed integral homotopy, not a connection-valued replacement for one.

Formula (22) and the first coefficient of (17) may differ by an explicit higher homotopy, but they solve the same required commutator equation. A construction needing a fixed comparison homotopy must retain that higher difference rather than identify arbitrary choices pointwise.

## The resulting absolute-parameter comparison

The formulas extend to an actual contraction of parameter complexes. Define

\[
\begin{aligned}
\widehat D_C(c+dt\,q)
&=D_Cc+dt(u\nabla_Cc-D_Cq),\\
\widehat D_Y(y+dt\,z)
&=D_Yy+dt(u\mathcal A'(u)y-D_Yz).
\end{aligned}
\tag{25}
\]

Equations (2), (13), (17) show that their squares vanish. Put

\[
\boxed{
a_u=h_u\nabla_Ci_u+i_uk_0,
\qquad
c_u=-p_u\nabla_Ch_u-k_0p_u.
}
\tag{26}
\]

The perturbed contraction (10) gives the exact connection homotopies

\[
\boxed{
\begin{aligned}
\nabla_Ci_u-i_u\mathcal A'(u)&=D_Ca_u+a_uD_Y,\\
\mathcal A'(u)p_u-p_u\nabla_C&=D_Yc_u+c_uD_C.
\end{aligned}}
\tag{27}
\]

All maps in (26) are \(S[[u]]\)-linear: their possible scalar symbols contain \(h_ui_u\) or \(p_uh_u\), both zero. Now define

\[
\boxed{
\begin{aligned}
\widehat i(y+dt\,z)
&=i_uy+dt(i_uz+u a_uy),\\
\widehat p(c+dt\,q)
&=p_uc+dt(p_uq+u c_uc),\\
\widehat h(c+dt\,q)
&=h_uc+dt(-h_uq+u h_u\nabla_Ch_uc).
\end{aligned}}
\tag{28}
\]

Then

\[
\boxed{
\begin{gathered}
\widehat D_C\widehat i=\widehat i\widehat D_Y,
\qquad
\widehat p\widehat D_C=\widehat D_Y\widehat p,
\qquad
\widehat p\widehat i=1,\\
\widehat D_C\widehat h+\widehat h\widehat D_C
=1-\widehat i\widehat p.
\end{gathered}}
\tag{29}
\]

The first two identities are direct substitutions of (27). For the homotopy identity, the only additional coefficient calculation is

\[
\begin{aligned}
[D_C,h_u\nabla_Ch_u]
={}&[\nabla_C,h_u]
+h_u\nabla_Ci_up_u-i_up_u\nabla_Ch_u,
\end{aligned}
\tag{30}
\]

obtained by replacing \(D_Ch_u+h_uD_C\) by \(1-i_up_u\). This is exactly the off-diagonal term required in (29). The two terms involving \(k_0\) cancel. The last correction in (28) is \(S[[u]]\)-linear because its scalar symbol is \(h_u^2=0\).

At \(u=0\), the new inclusion homotopy need not equal the given \(a\) literally, but its difference is already specified:

\[
\boxed{a_u|_{u=0}-a=-b(ha)+(ha)d.}
\tag{31}
\]

Thus even this change is controlled by an explicit homotopy of homotopies. Equation (31) is relevant when an old face or lift-period fixes the original choice of \(a\).

If the maps in (7) and (16) commute with the old-source inclusion, every geometric series and finite composition above does too, and the same formulas apply to the old/new relative cones. If they do not, the missing old-source homotopies must be supplied. Restricting these maps after tensoring with a residue field is not a substitute for their integral action on the source resolution or its root Tor class.

## Scope for the actual native comparison

The existing free-mixed module-bar retract from [the current transgression](current-cyclic-transgression.md) is naturally compatible with the actual connection: the Hopf section and counit are natural under the current derivation, and the Euler counting derivation commutes with \(\nabla_{\mathsf E}\). Thus the already constructed current summand introduces no new connection defect. Its known cyclic and arithmetic limitations remain.

The state-product collision is a different comparison. For it, the substantive inputs to the present theorem are actual maps (7) and the actual \(S\)-linear identity (16), with the specified colored primitive and old face retained. The theorem neither supplies those maps nor infers them from scalar cyclic lifts, finite mode products, or homology dimensions.

What it does supply is the exact no-denominator continuation once those chain data are available: the complete cyclic differential (9), the corrected connection (17), the finite first obstruction filler (22), and the absolute-parameter contraction (28). The potential failure is now a concrete failure to construct the required integral comparison or its source-compatible connection homotopy; it is not an unspecified obstruction to writing higher cyclic formulas. No vanishing of the selected Lin–Pei phase is inferred.
