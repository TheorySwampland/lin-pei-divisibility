# A graded quarter-return extension retaining the full source

Research date: 2026-10-25. The [entry](../ENTRY.md) and latest [status](status.md#actual-lattice-and-relative-period-batch) were reread. This note places the actual quarter-return row in a higher component of an explicit extension of the full free collision diagram. Every free cell has a displayed image, including the cell resolving the connecting class. Projection back to the original diagram is a chain retraction, so the original \(\Gamma\), its half-valued period, and the complete class \(Z=-4\Gamma\) are retained.

The extension is split as a chain complex. It supplies a consistent graded placement, not arithmetic cancellation or a native current comparison. The final section gives the additional current-lift and two-parameter equations required for such a comparison, retaining the native Connes operator rather than assigning it zero.

## The actual quarter row and its free relation

Work at two with odd \(n\ge3\), and retain

\[
P=A_n,\qquad U=A^\#,\qquad
\iota:C\hookrightarrow U,\qquad \nu=n/12.
\tag{1}
\]

Here \(C\to U\) is the fixed actual coefficient-lattice inclusion from the physical source resolution. Initially suppose the normalized form \(S=\nu B|_P\) is unimodular. Choose \(p_i\) and its \(S\)-dual \(w_i\), and put \(u^i=\nu w_i\), so that \(B(u^i,p_j)=\delta_{ij}\).

For an actual critical matrix \(X=(x_{ij})\), define

\[
v_i(X)=\sum_{j>i}
\bigl(x_{jj}Xp_i-x_{ji}Xp_j\bigr),
\qquad
t_X=\frac1n\sum_i v_i(X)\otimes u^i
\in P\otimes_R U_n.
\tag{2}
\]

The index \(x_{ji}\) in the second term is essential. Contraction gives

\[
\sum_iB(u^i,v_i(X))
=\sum_{i<j}(x_{ii}x_{jj}-x_{ji}x_{ij})
=c_2(X).
\tag{3}
\]

The actual canonical return map of [the physical source resolution](physical-colored-source-resolution.md#the-canonical-return-descends-on-the-actual-coefficient-resolution) therefore sends

\[
\boxed{
f_0(t_X)=\frac{c_2(X)}{12}\omega.
}
\tag{4}
\]

This is a state in \(U_2\); no divided state is asserted to lie in the original lattice \(A_2\). The [actual old-source placement](quadratic-old-source-placement.md) retains this row and the original selected row simultaneously. If the original source carries an allowed scalar label \(\lambda\), multiply the displayed row construction by that same \(\lambda\); it is not divided away.

The quarter relation has an actual free lift upstairs:

\[
\boxed{
c_X=4t_X
=\frac13\sum_i v_i(X)\otimes w_i
\in P\otimes A_n\subseteq P\otimes C_n.
}
\tag{5}
\]

The inclusion \(A_n\subseteq C_n\) uses the integral normalized conformal pairing. Thus

\[
Q_X=(Rc_X\xrightarrow{\ \iota\ }Rt_X),
\qquad \iota(c_X)=4t_X,
\tag{6}
\]

is an actual two-term coefficient subcomplex of \(P\otimes(C_n\to U_n)\), rather than an order-four module introduced only by its scalar trace. If \(t_X=0\), all displayed maps on this summand are simply zero.

The canonical return maps (6) to the actual reference inclusion \(C_2\to U_2\), taking \(c_X\) to \(c_2(X)\omega/3\). In particular the cone of multiplication by two retains the literal coefficient Tor cycle

\[
\boxed{(c_X,-2t_X),}
\tag{7}
\]

whose differential is \(4t_X-2(2t_X)=0\). Its two entries and their free labels are not replaced by the vanishing scalar \(4\bar t_X\).

## The Euler totalization with its state relation

Write \(N=2n\), let \(D=q\partial_q\), and use a formal logarithmic one-form \(\eta\). The following homological complex is the Euler totalization of the actual coefficient complex (6), shifted to the degrees needed below:

\[
\begin{aligned}
\mathcal E_2&=Rt_X[[q]]\,\eta,\\
\mathcal E_3&=Rt_X[[q]]\oplus Rc_X[[q]]\,\eta,\\
\mathcal E_4&=Rc_X[[q]].
\end{aligned}
\tag{8}
\]

Its differential is

\[
\boxed{
d_{\mathcal E}(v,c\eta)=(Dv+\iota c)\eta,\qquad
d_{\mathcal E}(c)=(\iota c,-Dc\,\eta).
}
\tag{9}
\]

The two maps commute with coefficient differentiation, so \(d_{\mathcal E}^2=0\). Every expression is integral on the displayed state lattices. These are \(R\)-linear complexes and maps; the Euler differential is not \(R[[q]]\)-linear. The finite source \(K\) below is kept over \(R\), rather than being extended with a zero sewing differential and then incorrectly treated as an \(R[[q]]\)-linear source.

Set

\[
\gamma=q^Nt_X\in\mathcal E_3,\qquad
\alpha=D(q^Nt_X)\,\eta=Nq^Nt_X\,\eta\in\mathcal E_2,
\]
\[
\chi=4q^Nc_X\in\mathcal E_4.
\tag{10}
\]

As an actual state inclusion, \(\iota\chi=16q^Nt_X\). Therefore

\[
d_{\mathcal E}\gamma=\alpha,\qquad
d_{\mathcal E}\chi=(16\gamma,-D\chi\,\eta).
\tag{11}
\]

The second equation retains its \(C\)-lattice Euler face. It is stronger than replacing \(16\gamma\) by zero after a coefficient quotient.

After the actual return (4) and the prescribed fractional trace, the first two entries have values

\[
\gamma\longmapsto\frac{c_2(X)}{12}q^{2n},
\qquad
\alpha\longmapsto2\nu c_2(X)q^{2n}\eta.
\tag{12}
\]

Thus the quarter primitive is in degree three and its half-valued Euler form is in degree two. This is the degree distinction absent from a scalar assignment \(\Gamma\mapsto\gamma\).

## Every free collision cell is retained

Let \(K=\widetilde{\mathcal K}_4\) be the actual free resolution from equation (16) of [the physical colored source note](physical-colored-source-resolution.md#every-relation-of-the-finite-collision-diagram-has-a-free-lift). Its generators and differential are

\[
\begin{array}{c|l}
1&\sigma\\
2&P,a_2,Z,t_2\\
3&R_3,b_3,z_3
\end{array}
\]
\[
\begin{aligned}
dP&=da_2=\sigma,&dt_2&=4\sigma,&dZ&=0,\\
dR_3&=4P-Z-t_2,&db_3&=-4a_2+t_2,&dz_3&=4Z.
\end{aligned}
\tag{13}
\]

The original cycle is \(\Gamma=a_2-P\), with \(H_2(K)=R/16R[\Gamma]\) and \([Z]=-4[\Gamma]\).

Define a degree-one map \(H:K\to\mathcal E\) on every free cell by

\[
\boxed{
\begin{array}{c|c}
\text{cell}&H(\text{cell})\\ \hline
a_2&\gamma\\
Z&-4\gamma\\
t_2&4\gamma\\
z_3&\chi\\
\sigma,P,R_3,b_3&0.
\end{array}}
\tag{14}
\]

Now put

\[
F=d_{\mathcal E}H+Hd_K.
\tag{15}
\]

This gives the explicit degree-zero chain map

\[
\boxed{
\begin{array}{c|c}
\text{cell}&F(\text{cell})\\ \hline
a_2&\alpha\\
Z&-4\alpha\\
t_2&4\alpha\\
z_3&(0,-D\chi\,\eta)\\
\sigma,P,R_3,b_3&0.
\end{array}}
\tag{16}
\]

For \(R_3\) and \(b_3\), the two \(4\gamma\) terms in (14) cancel exactly. For \(z_3\), the first term of \(d_{\mathcal E}\chi\) cancels \(H(4Z)=-16\gamma\), leaving the displayed actual lift-stress face. Its differential is

\[
d_{\mathcal E}F(z_3)=-16\alpha=F(4Z).
\tag{17}
\]

Thus (16) respects the full lifted connecting relation, before any fractional trace or quotient of \(C\)-states.

## The graph extension preserves the original period and connecting class

Form the explicit homotopy fiber of (15):

\[
\mathcal G_j=K_j\oplus\mathcal E_{j+1},
\qquad
d_{\mathcal G}(k,e)=(d_Kk,Fk-d_{\mathcal E}e).
\tag{18}
\]

The map

\[
\boxed{s(k)=(k,Hk)}
\tag{19}
\]

is a chain map, because (15) gives \(Fk-d_{\mathcal E}Hk=Hd_Kk\). Projection \(\pi:\mathcal G\to K\) satisfies \(\pi s=1\). In particular

\[
s(\Gamma)=(\Gamma,\gamma),\qquad
s(Z)=(Z,-4\gamma),\qquad
s(z_3)=(z_3,\chi).
\tag{20}
\]

The original \(\Gamma\) has not been sent into a quarter-valued scalar line. It remains the first component, while its new old component is one degree higher.

Every original closed period cochain \(\Theta\) pulls back to \(\Theta\pi\), with

\[
(\Theta\pi)(s(\Gamma))=\Theta(\Gamma).
\tag{21}
\]

The two source periods must be distinguished. The actual class \(\Gamma_{t_X}\) has canonical source period \(c_2(X)/12\), which can be quarter-valued. Its Euler component \(F(\Gamma)\) has the different period \(2\nu c_2(X)\). Projection in (21) retains whichever original source class was chosen; it does not replace its period by the Euler component.

For the original selected row \(t_0\) and characteristic operator \(X=T\), the original source period is \(\nu d\). On the full unimodular channel, the coefficient in (12) agrees with this half period by the established congruence \(c_2(T)\equiv d/2\pmod2\). One may take \(K\) to be that selected finite diagram and use the additional row \(t_T\) in (14). This does not identify the two source rows. The difference

\[
s_T=t_0-2nt_T
\tag{22}
\]

remains an actual source row with zero selected scalar period. The exact linear source identity is \(\Gamma_{t_0}=2n\Gamma_{t_T}+\Gamma_{s_T}\). The remainder is not declared zero or a boundary, and the full source decomposition is retained when attaching the finite graph to the actual row diagram.

Since \(s\) is a chain section, it is injective on homology. Hence the complete original classes survive:

\[
[s(Z)]=-4[s(\Gamma)],\qquad
\operatorname{ord}[s(\Gamma)]=16,\qquad
\operatorname{ord}[s(Z)]=4.
\tag{23}
\]

These are consequences of the retraction, not of matching torsion orders in two unrelated coefficient modules.

There is also an exact limitation. The change of coordinates

\[
(k,e)\longmapsto(k,e-Hk)
\tag{24}
\]

identifies \(\mathcal G\) with the split complex \(K\oplus\mathcal E[1]\), whose shifted second differential is \(-d_{\mathcal E}\). Therefore this construction cannot itself cancel \(\Gamma\). It proves that the quarter primitive, the half period, and the full connecting class can coexist in one explicitly graded extension.

## The general conductor is not absorbed into the root

For a general normalized pairing conductor \(\mu\), retain integral \(w_i\) with \(S(w_i,p_j)=\mu\delta_{ij}\). The unscaled row

\[
t_X^0=\frac1n\sum_i v_i(X)\otimes u^i
\tag{25}
\]

still belongs to \(P\otimes U_n\) and still has return \(c_2(X)\omega/12\). Now \(u^i=(\nu/\mu)w_i\), so

\[
\boxed{
4\mu t_X^0=\frac13\sum_i v_i(X)\otimes w_i
\in P\otimes C_n.
}
\tag{26}
\]

This does not prove \(4t_X^0\in P\otimes C_n\). Its actual quotient class is an additional obstruction annihilated by \(\mu\). In particular the unscaled version of the \(z_3\) assignment requires the actual membership \(16t_X^0\in P\otimes C_n\); it cannot be inferred only from the reference return's membership in \(C_2\).

The previous physical ordered channel uses \(t_X^{\rm phys}=\mu^2t_X^0\). For that row,

\[
4t_X^{\rm phys}
=\frac{\mu}{3}\sum_i v_i(X)\otimes w_i
\in P\otimes C_n,
\tag{27}
\]

so (8)–(24) apply with their original factor \(\mu^2\). The original vacuum comparison adds the further factor \(\kappa^2=(12n)^2\), whose quarter trace is integral. Neither scaling is removed in this construction.

The root coefficient source remains the original cone of multiplication by its prescribed denominator. It is not replaced by the cone of \(4\mu\) merely because (26) is available. The full cycles in \(\operatorname{Cone}(d:C\to U)\), including (7) in the unimodular row, must be carried by any subsequent native attachment.

## The two-parameter operation has the required degree

There is a compatible degree pattern for a native realization of (12). Use the homological convention

\[
|u|=-2,\qquad |\eta_q|=|\eta_t|=1,
\tag{28}
\]

where \(\eta_q=d\log q\) is the sewing direction and \(\eta_t=d\log t\) is the already constructed marked direction. Then \(u\eta_q\eta_t\) has degree zero.

Let \((\mathcal N,\delta)\) be an actual source-relative cyclic complex, with \(\delta=d_{\rm coll}+d_Q+uB_{\rm nat}\), and suppose the required connections have been supplied. Here \(\nabla_q\) lifts \(q\partial_q\), and \(\nabla_t\) is the logarithmic marked connection lifting \(t\partial_t\); it is \(t\) times the plain marked connection used with \(dt\). A trial two-parameter differential is

\[
\delta_{\rm ext}
=\delta+u\eta_q\nabla_q+u\eta_t\nabla_t.
\tag{29}
\]

For a degree-two chain \(G_X\), the quarter-placement candidate is the degree-three chain \(\eta_tq^{2n}G_X\). With forms written on the left,

\[
\boxed{
\delta_{\rm ext}(\eta_tq^{2n}G_X)
=-q^{2n}\eta_t\delta G_X
+u q^{2n}\eta_q\eta_t(2nG_X+\nabla_qG_X).
}
\tag{30}
\]

Thus the desired \(2n\) multiple appears in degree two. The native cyclic defect \(\delta G_X\) and the sewing connection term remain visible. The marked-parameter connection term is killed here by \(\eta_t^2=0\), not by an assumption that \(G_X\) is marked-horizontal.

If the connections strictly commute with \(\delta\) and each other, (29) squares to zero. A general lift \(c+\eta_qp+\eta_tv+\eta_q\eta_tr\) must satisfy

\[
\boxed{
\delta c=0,\qquad
\delta p=u\nabla_qc,\qquad
\delta v=u\nabla_tc,\qquad
\delta r=u(\nabla_tp-\nabla_qv).
}
\tag{31}
\]

These are the two connection faces and their mixed square. If commutation holds only up to homotopy, its actual curvature homotopy must be inserted as an additional term. The [actual stress word](torus-stress-counterterm.md#an-actual-fused-stress-insertion) supplies a specified sewing face; it does not supply the mixed square automatically.

More generally one may retain every native term by defining \(F=\delta_{\rm ext}H+Hd_K\) before forming (18). The graph calculation still works. Its new \(B_{\rm nat}\)- and connection faces must then be identified with the actual source faces. Setting them to zero because the finite coefficient diagram has no displayed Connes operator would lose precisely the data in question.

## The exact native old-current datum

The remaining attachment is constrained by the actual current calculation, not merely by (31). Write

\[
\widetilde T=P\otimes U_n,\qquad
N_{\rm src}=P\otimes C_n,
\]

and let \(g_1:\widetilde T\to Z_1(\mathcal B)\) be the actual ordinary current-source map. A compatible cyclic correction requires the full homotopy

\[
\boxed{
h_1:\widetilde T\to\mathcal B_2,\qquad
h_2:N_{\rm src}\to\mathcal B_3,\qquad
\beta h_1=g_1,\quad
\beta h_2=-h_1\iota.
}
\tag{32}
\]

In particular, the free relation \(c_X\) in (5) must have its actual \(h_2\) image. Endpoint filling on \(t_X\) alone does not supply it.

With the actual current-bar section \(J\), the source-cone Connes operator is then

\[
B_K(y,p)=(By+BJh(p),0).
\tag{33}
\]

It closes the primitive made from this particular \(h_1\). Matching the original native primitive \(p_t\) additionally requires

\[
\boxed{bx_4-Bp_t+(BJh)_1(t)=0.}
\tag{34}
\]

These are the explicit equations of [the source lift](source-lift-connes-obstruction.md) and [the prescribed relative Connes class](prescribed-relative-connes-class.md). They cannot be replaced by declaring an abstract \(\Gamma\) to be \(B\)-closed.

Let \(\rho\) be the actual current-module retraction and put \(\zeta_t=p_t-J\rho p_t\). Then \(b\zeta_t=0\) and \(\rho\zeta_t=0\). If \(at\in N_{\rm src}\), equations (32)–(34) force the retained connecting class to satisfy

\[
\boxed{[Z_t]=[a\zeta_t],\qquad Z_t=-a\Gamma_t.}
\tag{35}
\]

For the quarter relation, \(a=4\). Thus a native realization of the graded extension must supply the relevant component in the actual retraction kernel, as well as the half-valued period. An ordinary-current filler \(p_t=Jq_t\) has \(\zeta_t=0\) and cannot preserve a known nonzero \(Z_t\) under these equations.

The construction (8)–(24) keeps that connecting class by retaining the original source as a retract. Realizing its higher old component through actual currents requires (32)–(35), the two-parameter square (31), and the original root and deck comparison. No such native filler or arithmetic cancellation is inferred from the graph extension alone.
