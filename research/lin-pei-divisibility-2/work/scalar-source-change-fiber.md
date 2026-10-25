# Scalar source change and its correction fiber

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full for batch 36 from commit 47c991a. The actual scalar state products give an integral multiplication-by-\(d\) homotopy on the entire fused relative one-color bar, apart from its two explicit free low-degree summands. Restoring the ordinary old source by a homotopy fiber retains the actual nonzero lift period. The root cycle lifts to this corrected target, but its fused degree-three \(d\)-null-homotopy has a nonzero source-change obstruction. A finite corrected source records the resulting relation \(du=z\), rather than imposing \(du=0\).

All of these claims concern the specified scalar bar. The original selected geometric primitive uses the \(P\)-family; its source change is calculated separately in [the selected-lift note](selected-lift-source-change.md). The root \(Q\)-family below is not identified with that selected \(P\)-family.

## The actual source diagram

Keep the standing DVR \(R\), its nonzero scalar \(d\), and \(T=R/dR\). Nonvanishing assertions below concern nonunit \(d\). Use precisely the [scalar state algebra and loop bimodule](scalar-state-bar-period.md):

\[
A_d=R[e]/(e^2-de),\qquad
A_{\rm sc}=R[e,v]/(e^2-de,ev-dv,v^2),
\]
\[
\mathsf M_{\rm loop}=Rn\oplus Tm\oplus Ra,\qquad
vn=nv=m,\qquad en=ne=dn.
\tag{1}
\]

The remaining one-color actions of \(v\) are zero, and \(e\) acts by \(d\) on every coefficient. Thus \(a\) remains a free passive auxiliary coefficient. The augmentation sends \(e,v\) to zero. The external augmentation unit is distinct from the allowed scalar label \(e=d\mathbf1\).

There is a specified diagram of ordinary and fused scalar bars

\[
O=\mathcal B(R[E],T)
\xrightarrow{\ f\ }
F=C_\bullet(A_d,Tm)
\xrightarrow{\ i\ }
D=C_\bullet(A_{\rm sc},\mathsf M_{\rm loop}).
\tag{2}
\]

The ordinary generator \(E\) acts by zero on \(T\), and \(f\) evaluates \(E\mapsto e\). On a positive word,

\[
f\bigl(m[E^{a_1}|\cdots|E^{a_r}]\bigr)
=d^{\sum_j(a_j-1)}t_r,\qquad
t_r=m[e|\cdots|e]\in F_r.
\tag{3}
\]

Since \(dT=0\), this is zero unless every \(a_j=1\). In \(F\) every differential is zero. Write \(M_r=i(t_r)\).

Use the cone convention

\[
K=\operatorname{Cone}(if:O\to D),\qquad
G=\operatorname{Cone}(i:F\to D),
\]
\[
\partial_K(y,o)=(by+ifo,-b_Oo),\qquad
\partial_G(y,z)=(by+iz,-b_Fz).
\tag{4}
\]

The original ordinary source is \(O\), so \(K\) is the source-preserving target. Replacing \(K\) by \(G\) is an actual source change.

## An insertion homotopy covers every scalar position

For \(i,j\ge0\), put \(r=i+j+1\) and

\[
X_{i,j}=n[\underbrace{e|\cdots|e}_{i}|v|
                 \underbrace{e|\cdots|e}_{j}],
\qquad
\alpha_{i,j}=\mathbf1_{i=0}+(-1)^r\mathbf1_{j=0}.
\]
\[
q_{i,j}=(X_{i,j},-\alpha_{i,j}t_{r-1})\in G_r.
\tag{5}
\]

In particular, \(\alpha_{0,0}=0\) and \(q_{0,0}=x=n[v]\). The old term in (5) cancels exactly the main coefficient endpoint of the actual Hochschild boundary. The surviving faces use \(ee=de\) or \(ev=ve=dv\). Their alternating sum is

\[
\boxed{
\partial_Gq_{i,j}
=d\left(
 \mathbf1_{\substack{i>0\\i\ {\rm even}}}q_{i-1,j}
 +(-1)^{i+1}
 \mathbf1_{\substack{j>0\\j\ {\rm even}}}q_{i,j-1}
\right).}
\tag{6}
\]

There is no division by \(d\) in (6). When a term on the right has a shifted old component, its \(d\)-multiple is zero because that component lies in \(T\).

The \(q_{i,j}\) span a free subcomplex \(Q\). Define the actual insertion operator of degree \(+1\) by

\[
\boxed{
hq_{i,j}=
\begin{cases}
q_{i+1,j},&i\text{ odd},\\
-q_{0,j+1},&i=0,\ j\text{ odd},\\
0,&\text{otherwise}.
\end{cases}}
\tag{7}
\]

Let \(\pi_x\) keep only \(q_{0,0}\). Removing the displayed factor \(d\) from (6) defines an integral differential \(\beta\) on the free module \(Q\). If \(i\) is odd, the left face of \(\beta h\) gives \(q_{i,j}\), while the right-face terms in \(\beta h+h\beta\) cancel. If \(i>0\) is even, the left face of \(h\beta\) gives \(q_{i,j}\). For \(i=0\), the remaining alternating \(j\)-complex is contracted by the second case of (7). Therefore

\[
\beta h+h\beta=1-\pi_x,\qquad
\boxed{\partial_Gh+h\partial_G=d(1-\pi_x)\quad\text{on }Q.}
\tag{8}
\]

This includes every position of the integrated free dual label, not only the first position.

The rest of the one-color complex has an equally explicit description. The triangular basis change (5) gives

\[
G^{(1)}
=Q\oplus
\bigoplus_{r\ge0}\left(TM_r\oplus Tt_r[1]\right)
\ \oplus\ \bigoplus_{r\ge0}RA_r,
\qquad A_r=a[e|\cdots|e].
\tag{9}
\]

The middle summand has \(\partial(t_r[1])=M_r\), and \(d\) vanishes on it as a chain operator. Set \(h=0\) there. The auxiliary differential and homotopy are

\[
bA_r=
\begin{cases}
dA_{r-1},&r>0\text{ even},\\
0,&r\text{ odd or }r=0,
\end{cases}
\qquad
hA_r=
\begin{cases}
A_{r+1},&r\text{ odd},\\
0,&r\text{ even}.
\end{cases}
\tag{10}
\]

Consequently the complete formula is

\[
\boxed{
\partial_Gh+h\partial_G
=d(1-\pi_{\rm low}),\qquad
\pi_{\rm low}G^{(1)}=Rx\oplus RA_0.}
\tag{11}
\]

Both low summands have zero differential and are direct summands. A multiplication-by-\(d\) null-homotopy on the whole \(G^{(1)}\) is impossible: its free classes \(x\) and \(A_0\) survive. Formula (11) is a full integral homotopy on their canonical complement.

For the root cycle, write

\[
V_1=n[v|e],\quad W_1=n[v|e|e],\quad
\Gamma_f=(V_1,-t_1),\quad H_3=(-W_1,+t_2).
\]

Then (7) gives \(h\Gamma_f=H_3\), and

\[
\boxed{\partial_GH_3=d\Gamma_f.}
\tag{12}
\]

For the alternating class \(L=n[e|v]-n[v|e]\), (7) gives

\[
h(L,0)=(n[e|e|v]+n[v|e|e],0),\qquad
\partial_Gh(L,0)=d(L,0).
\tag{13}
\]

The old components cancel in (13). More generally, for \(r\ge1\), the root pair

\[
\Gamma_{2r}=(n[v|e^{\,2r-1}],-t_{2r-1}),
\qquad
H_{2r+1}=(-n[v|e^{\,2r}],+t_{2r})
\]

satisfies \(\partial_GH_{2r+1}=d\Gamma_{2r}\). Here powers inside a bar denote repeated entries, not their fused product.

## The source cofiber measures the lost relation

Keep the actual source map \(f\) and form

\[
S=\operatorname{Cone}(f:O\to F),\qquad
S_n=F_n\oplus O_{n-1},
\qquad
\partial_S(w,o)=(b_Fw+fo,-b_Oo).
\tag{14}
\]

The ordinary polynomial scalar bar has \(H_0(O)=H_1(O)=T\) and no higher homology, with degree-one generator \(s_1=m[E]\). The integral contraction is displayed in [the scalar state-bar note](scalar-state-bar-period.md#the-ordinary-scalar-source-retains-an-order-squared-extension). The map \(f\) is the identity on those two homology groups. Hence

\[
\boxed{
H_0(S)=H_1(S)=0,\qquad
H_n(S)=T[\tau_n]\quad(n\ge2),\qquad
\tau_n=(t_n,0).}
\tag{15}
\]

The generator \(\tau_n\) is an actual fused old chain modulo the ordinary old source. It is not an independently assigned shifted old class.

There is a chain map

\[
\delta:G\longrightarrow S[1],\qquad
\delta(y,z)=(z,0),
\tag{16}
\]

where the differential on \(S[1]\) is \(-\partial_S\). Define the correction carrier to be its homotopy fiber:

\[
\widehat G_n=G_n\oplus S_n,\qquad
\boxed{
\widehat\partial(g,s)=(\partial_Gg,\partial_Ss-\delta g).}
\tag{17}
\]

Thus, in the four actual components,

\[
\widehat\partial((y,z),(w,o))
=((by+iz,-b_Fz),(b_Fw+fo-z,-b_Oo)).
\tag{18}
\]

The following maps identify this carrier with the original ordinary-source cone:

\[
\boxed{
\begin{aligned}
I:K&\longrightarrow\widehat G,
& I(y,o)&=((y,fo),(0,o)),\\
P:\widehat G&\longrightarrow K,
& P((y,z),(w,o))&=(y+iw,o).
\end{aligned}}
\tag{19}
\]

They are chain maps and \(PI=1_K\). The explicit degree-\(+1\) homotopy

\[
\mathsf H((y,z),(w,o))=((0,-w),(0,0))
\tag{20}
\]

satisfies

\[
\boxed{\widehat\partial\mathsf H+\mathsf H\widehat\partial
=1_{\widehat G}-IP.}
\tag{21}
\]

Indeed the left side is \(((-iw,z-fo),(w,0))\), exactly the difference on the right. These formulas construct the correction from the two actual source maps in (2). They show which ordinary-source information has to be restored after passing to the fused source.

## The cycle lifts and its null-homotopy does not

The ordinary-source cycle is

\[
\Gamma=(V_1,-s_1)\in K_2,\qquad
\widehat\Gamma=I\Gamma
=\bigl((V_1,-t_1),(0,-s_1)\bigr).
\tag{22}
\]

Its lift is literal:

\[
\partial_S(0,-s_1)=(-t_1,0)=\delta\Gamma_f.
\]

Thus the root cycle has no obstruction to lifting through \(\widehat G\to G\). The first homotopy has a different outcome. Since

\[
\delta H_3=(t_2,0)=\tau_2,
\]

equations (12), (17), and \(ds_1=0\) give

\[
\boxed{
d\widehat\Gamma-\widehat\partial(H_3,0)
=(0,\tau_2).}
\tag{23}
\]

A correction \(s_3\in S_3\) would turn \((H_3,s_3)\) into a filler of \(d\widehat\Gamma\) exactly when

\[
\partial_Ss_3=\tau_2.
\tag{24}
\]

Equation (15) excludes such a correction whenever \(d\) is a nonunit. Under the actual map \(P\),

\[
\boxed{P(0,\tau_2)=(M_2,0)=Z\in K_2.}
\tag{25}
\]

This is the previously detected ordinary-source lift period, with exact annihilator \(dR\). It remains nonzero because \(\widehat G\) retracts to \(K\). The obstruction is intrinsic to the prescribed root cycle, not just to the displayed choice of \(H_3\).

Multiplying (23) by \(d\) removes the source cofiber term as an actual chain, since \(d\tau_2=0\). Therefore

\[
\widehat\partial(dH_3,0)=d^2\widehat\Gamma,
\qquad
\operatorname{Ann}_R[\widehat\Gamma]=d^2R.
\tag{26}
\]

For the higher root cycle \(\Gamma_{2r}\), \(r\ge2\), the lift obstruction itself is \(-[\tau_{2r-1}]\ne0\). The degree-two root is exceptional because \(H_1(S)=0\). The successive homotopy defects are the actual even classes \(\tau_{2r}\).

## A finite source records the corrected free relation

Define a two-term source by

\[
\mathcal U_2=Ru\oplus Tz,\qquad
\mathcal U_3=Rc,\qquad
\partial c=du-z.
\tag{27}
\]

Its actual comparison to the correction carrier is

\[
\boxed{
u\longmapsto\widehat\Gamma,\qquad
z\longmapsto(0,\tau_2),\qquad
c\longmapsto(H_3,0).}
\tag{28}
\]

Equation (23) proves that this is a chain map. Applying \(P\) gives the equally explicit comparison to the original cone:

\[
u\longmapsto(V_1,-s_1),\qquad
z\longmapsto(M_2,0),\qquad
c\longmapsto(-W_1,0).
\tag{29}
\]

Its boundary is the actual product identity \(bW_1=M_2-dV_1\). Thus

\[
H_2(\mathcal U)=R/d^2R,\qquad [z]=d[u].
\tag{30}
\]

No Moore relation \(du=0\) can map \(u\) to this prescribed class. The corrected relation \(du=z\), with \(dz=0\), is forced by the ordinary-to-fused source cofiber.

This also retains the scalar free inclusion \(C_0=dR\hookrightarrow U_0=R\). For a free label \(v_u=u\mathbf1\), every displayed chain is \(R\)-linear in \(u\), while its main coefficient is \(\bar u\in T\). If \(c=du\in C_0\), then the main coefficient vanishes but the integrated label does not:

\[
\Gamma_c=(n[v_c|e],0)=d\Gamma_u,\qquad
[\Gamma_c]=uZ.
\tag{31}
\]

The corrected source sends that inclusion to the actual \(z\)-term. Quotienting the free integrated label by \(C_0\) would remove precisely (31). The construction therefore commutes with the free inclusion before taking the main quotient.

## The correction has a genuine mixed completion

The coefficient bars in (2) are not declared cyclic by themselves. Use their actual square-zero algebra completions

\[
\mathsf E_O=R[E]\ltimes T,\qquad
\mathsf E_F=A_d\ltimes T,\qquad
\mathsf E_D=A_{\rm sc}\ltimes\mathsf M_{\rm loop}.
\tag{32}
\]

The actions on the first two coefficient ideals are the augmentation actions; these agree with the actual main scalar action because \(dT=0\). The maps \(E\mapsto e\) and \(T\ni\bar r\mapsto\bar r m\) give genuine algebra maps

\[
\mathsf E_O\longrightarrow\mathsf E_F\longrightarrow\mathsf E_D.
\tag{33}
\]

Take the normalized Hochschild mixed complex with exactly one square-zero coefficient entry, retaining the physical dual color separately. Its coefficient-root subcomplex is precisely the corresponding bar in (2). The natural integral coefficient-position contraction gives the mixed envelope

\[
\mathbb F(L)=L\oplus\eta L,\qquad
b(p+\eta q)=bp-\eta bq,\qquad
B(p+\eta q)=\eta p.
\tag{34}
\]

The actual contraction and its finite Euler formulas are recorded in [the coefficient-position calculation](integrated-tail-kernel-class.md#the-integral-euler-formula-contracts-every-coefficient-position). This is a completion of the specified scalar module bar. If an application instead retains the larger free enveloping coefficient \(T\otimes R[E]\), it must use that larger ordinary source throughout the same construction; (15) is not asserted for that different source.

For any such genuine mixed diagram \(O\to F\to D\), equations (14)–(21) remain valid with their actual \(B\)-operators. Explicitly,

\[
B_K(y,o)=(B_Dy,-B_Oo),\qquad
B_G(y,z)=(B_Dy,-B_Fz),
\]
\[
B_{\widehat G}((y,z),(w,o))
=((B_Dy,-B_Fz),(B_Fw,-B_Oo)).
\tag{35}
\]

The signs on the shifted old components give

\[
B_{\widehat G}I=IB_K,\qquad
PB_{\widehat G}=B_KP,\qquad
B_{\widehat G}\mathsf H+\mathsf H B_{\widehat G}=0.
\tag{36}
\]

Thus the correction is a genuine mixed deformation retract of the ordinary-source cone. It does not replace a failed cyclic equation by a formal old assignment. Naturality of the coefficient-root retraction keeps \(\tau_2\) and its nonzero image \(Z\) visible in this completion.

The insertion homotopy also has a precise mixed extension:

\[
\widetilde h(p+\eta q)=hp-\eta hq.
\tag{37}
\]

It anticommutes with \(B\), and its \(b\)-commutator is \(d(1-\mathbb F(\pi_{\rm low}))\). To realize it on the actual square-zero bars, let \(\mathcal R,\mathcal S,E_{\rm pos}\) be the natural mixed retraction, section, and Euler position homotopy, with

\[
1-\mathcal S\mathcal R=bE_{\rm pos}+E_{\rm pos}b,
\qquad BE_{\rm pos}+E_{\rm pos}B=0.
\]

Then the actual operator

\[
h_{\rm cyc}
=\mathcal S\widetilde h\mathcal R+dE_{\rm pos}
\tag{38}
\]

satisfies

\[
bh_{\rm cyc}+h_{\rm cyc}b
=d\bigl(1-\mathcal S\mathbb F(\pi_{\rm low})\mathcal R\bigr),
\qquad
Bh_{\rm cyc}+h_{\rm cyc}B=0.
\tag{39}
\]

The low exception now includes the mixed closures of \(x,A_0\), hence also their Connes images. In particular, the free degree-two class \(Bix\) is retained. Formula (39) is an actual cyclic-compatible insertion homotopy on the complement; it does not assert a negative cyclic lift of the nonzero prescribed \(\Gamma\).

## Marked compatibility is functorial in the actual diagram

If the input source diagram carries genuine marked connections with

\[
\nabla_D i=i\nabla_F,\qquad
\nabla_F f=f\nabla_O,
\tag{40}
\]

the componentwise connection on (17) commutes with \(I,P,\mathsf H\). This follows directly from (18)–(20), and introduces no new connection choice. The insertion homotopy is horizontal when its actual labels \(e,v\), its coefficient basis, and \(d\) are horizontal. Without that hypothesis, its commutator with the connection must be retained.

For the geometric kernel realization, those qualifications have content. With \(L=K-H\), the actual derivatives are

\[
D_tL(x,y)=P(t)-P(x/t),
\]
\[
D_t\bigl(K(x,y)L(y,z)\bigr)
=P(t)L(y,z)+K(x,y)\bigl(P(t)-P(y/t)\bigr),
\qquad D_tK=P(t).
\tag{41}
\]

The [root unit construction](root-unit-collision-homotopy.md#cyclic-and-marked-faces-remain-additional-conditions) retains these faces. A geometric comparison must supply them in the input diagram of (40); assigning a constant state-bar connection does not establish that comparison.

The result is therefore a concrete scalar source correction, an all-degree insertion formula, and an exact obstruction class retaining the ordinary free-lift period. The original selected \(P\)-lift, non-scalar fused faces, and actual marked geometric comparison remain distinct inputs. No order for the full native selected class is inferred from the scalar order in (26).
