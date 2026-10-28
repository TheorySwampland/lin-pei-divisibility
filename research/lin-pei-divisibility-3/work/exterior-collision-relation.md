# Exterior descent of a full sphere collision

Research date: 2026-10-28. A concrete diagonal-pole collision supplies a complete integral three-edge relation after its four endpoint residue families are retained. Its ninth-batch exterior correction has an actual invariant-current sphere transfer and two explicit remaining contacts through other grade pairs. A repeated-label merge has a second explicit transfer; its remaining contact is the original double-mode path \(\varphi A^2\). When that path has negative input grade, the merge has a genuine integral primitive.

The finite source for the even remainder is constructed below. The natural physical antisymmetric source retains its original pairing factor two. An integral primitive of its doubled correction is supplied in the actual tensor-VOA sphere source. The undoubled physical correction is reduced to the displayed contacts, not asserted to be a boundary. Scalar coherence of \(\operatorname{Tr}G=2H\) is not promoted to source descent.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the tenth batch. The input is the ninth-batch [paired-return correction](exterior-paired-return.md), with the fixed corrected operator \(C=F+4E\), the original physical grades, and original literal duals. These are author derivations awaiting independent review.

## The complete diagonal-pole cell

Let \(a\in S_h\), \(b\in S_k\), with \(h,k>0\), put \(n=h+k\), and choose \(\varphi\in S_n^\vee\). Write \(N=a_{-1}b\). The actual two-current cell is

\[
B=\frac{1}{z_2(z_1-z_2)}\,a\otimes b\otimes\varphi\otimes\mathbf1.
\]

Its differential retains the collision and all four endpoint families:

\[
\begin{aligned}
q=d_2B={}&-[N;-1;\varphi;\mathbf1]\\
&+\sum_{j\ge0}[b;-j-2;\varphi;a_j\mathbf1]\\
&+\sum_{j\ge0}[b;j-1;\varphi a_{-j-1};\mathbf1]\\
&+\sum_{j\ge0}[a;-j-1;\varphi;b_{j-1}\mathbf1]\\
&+\sum_{j\ge0}[a;j;\varphi b_{-j-2};\mathbf1].
\end{aligned}
\tag{1}
\]

All sums are finite on the original state and dual. The second row is zero by creation. The fourth row has only \(j=0\). The third row has the creator term at \(j=0\), while its \(j\ge1\) terms and the fifth row are genuine vacuum-right cycles. They are retained in \(q\), even though their actual finite endpoint operators vanish. Thus

\[
q=-[N;-1;\varphi;\mathbf1]
+[b;-1;\varphi a_{-1};\mathbf1]
+[a;-1;\varphi;b]+q_{\mathrm{vac}},
\tag{2}
\]

where \(q_{\mathrm{vac}}\) is the displayed sum of those vacuum-right cycles. Applying

\[
d_1[u;m;\psi;v]=\psi\otimes u_mv-(\psi u_m)\otimes v
\]

to all of (1) gives the literal mixed-tensor identity \(d_1q=0\). In (2), the three creator contributions cancel as tensors through \(N=a_{-1}b\); each retained term of \(q_{\mathrm{vac}}\) has zero differential by its nonnegative mode index and the vacuum identity. No equality of traces is substituted for this tensor cancellation.

Formula (1) uses the full sphere convention of [Cardoso–van Ekeren–Guzman–Heluani, §4, equation (4.2)](https://arxiv.org/html/2408.06444v1#S4), evaluated on the displayed kernel. The finite derivation uses integral creation and Hasse identities; it does not replace diagonal-pole homology by ordinary Lie-algebra homology.

## The exact finite paired row

Put \(P=S_n\), \(K=S_k\), and \(O=S_0=R\mathbf1\). The three nonzero rows have weights \((-1,1,1)\) and maps

\[
\begin{array}{c|c|c}
e&A_e&B_e\\\hline
0&O\to P,\quad1\mapsto N&P\to O,\quad x\mapsto\varphi(x)\mathbf1\\
1&O\to K,\quad1\mapsto b&K\to O,\quad y\mapsto\varphi(a_{-1}y)\mathbf1\\
2&K\to P,\quad y\mapsto a_{-1}y&P\to K,\quad x\mapsto\varphi(x)b.
\end{array}
\tag{3}
\]

Every forward map is an actual mode. Every reverse map is the original endpoint rank-one cap, not a replacement of the original dual by a primal state. Write \(R_e=\operatorname{diag}(A_eB_e,-B_eA_e)\), embedded in the actual physical grades \(0,k,n\). Then

\[
\boxed{-R_0+R_1+R_2=0.}
\tag{4}
\]

The upper block of \(R_0\) equals the upper block of \(R_2\); the upper block of \(R_1\) equals the lower return of \(R_2\). The vacuum blocks have scalar \(\varphi(N)\). Explicitly,

\[
\begin{aligned}
&-\varphi\otimes N+\varphi(N)\varphi_0\otimes\mathbf1\\
&+(\varphi a_{-1})\otimes b-\varphi(N)\varphi_0\otimes\mathbf1\\
&+\varphi\otimes N-(\varphi a_{-1})\otimes b=0.
\end{aligned}
\tag{5}
\]

This repeated-block merge retains all three physical grades and holds before tracing.

## An actual finite exterior source for the half

Let \(U\) be the finite direct sum of all retained original physical grades. A positive-degree elementary row has

\[
A_e:Q_e=S_{q_e}\to P_e=S_{p_e},\quad
B_e:P_e\to Q_e,\quad p_e>q_e,
\]

with \(X_e=A_eB_e\), \(Y_e=B_eA_e\), \(R_e=X_e\oplus(-Y_e)\). Write

\[
\mathfrak X(A,B)(x\wedge y)=Ax\wedge By+Bx\wedge Ay,
\qquad T_e=\mathfrak X(A_e,B_e).
\]

The maps are extended by zero only for this finite exterior bookkeeping. They are not the complete action of their original current. Put \(R=\sum_e\lambda_eR_e\), \(T=\sum_e\lambda_eT_e\), and retain the ninth correction

\[
G=T^2-d\Gamma(F)T
-\sum_{e<d}\lambda_e\lambda_d\mathfrak X(R_e,R_d).
\tag{6}
\]

Assume \(R=0\) as a literal physical mixed tensor. Define an integral endomorphism of \(\Lambda^2U\) by

\[
\boxed{
\mathcal H=
\sum_e\lambda_e^2\,\iota_{P_e}\Lambda^2(X_e)\pi_{P_e}
+\sum_{e<d}\lambda_e\lambda_dT_eT_d.}
\tag{7}
\]

The inclusion and projection in the first sum are those of the actual physical equal-grade exterior block. The second sum retains a specified ordering of the current labels. Thus \(c_{\mathcal H}\), formed with the literal exterior dual coevaluation, is an explicit finite integral source, and the ninth identity gives

\[
\boxed{\operatorname{Tr}G=2\operatorname{Tr}\mathcal H.}
\tag{8}
\]

The original selected operator remains \(C=F+4E\). Its term \(-4\operatorname{Tr}(ER)\) vanishes because the original mixed tensor is zero. No change to \(C\) or cancellation of a clearing scalar is made.

At the operator level, integral exterior polarization gives

\[
0=\Lambda^2R
=\sum_e\lambda_e^2\Lambda^2R_e
+\sum_{e<d}\lambda_e\lambda_d\mathfrak X(R_e,R_d).
\]

The complete physical block decomposition also gives

\[
\Lambda^2R_e+T_e^2
=(\Lambda^2X_e)_{P_e}+(\Lambda^2Y_e)_{Q_e}.
\]

Consequently

\[
\boxed{
\begin{aligned}
L:=G-2\mathcal H={}&
\sum_e\lambda_e^2
\left((\Lambda^2Y_e)_{Q_e}-(\Lambda^2X_e)_{P_e}\right)\\
&-d\Gamma(F)T
+\sum_{e<d}\lambda_e\lambda_d[T_d,T_e].
\end{aligned}}
\tag{9}
\]

For an elementary sphere row, \(B_e=v_e\otimes\varphi_e\) is the original rank-one cap. Then \(\Lambda^2X_e=\Lambda^2Y_e=0\), so

\[
\boxed{L=-d\Gamma(F)T+
\sum_{e<d}\lambda_e\lambda_d[T_d,T_e].}
\tag{10}
\]

This is a finite source and exact operator identity, not yet a current primitive of \(c_L\). The finite zero extensions used in (6) are not modes on the full exterior module. Their missing full-mode paths reappear below.

This section concerns positive-degree paired rows. General collisions can also contain degree-zero rows \([A,v\otimes\varphi]\), requiring their separate zero-shift correction. Cell (1) has no nonzero finite degree-zero row, so no unsupported extension of (6) is used.

## The correction for the diagonal-pole relation

Apply (7) to the three rows (3), with their signs. Every \(X_e\) has rank at most one, and the cross operators have distinct supports

\[
T_0:P\wedge O\to P\wedge O,\quad
T_1:K\wedge O\to K\wedge O,\quad
T_2:P\wedge K\to P\wedge K.
\]

Thus \(T_eT_d=0\) for \(e\ne d\), and

\[
\boxed{\mathcal H=0,\qquad
G=f(T_0-T_2),\qquad f=n(2n+1).}
\tag{11}
\]

Indeed \(T=-T_0+T_1+T_2\), while \(d\Gamma(F)\) acts by \(f\) on the first and third mixed blocks and by zero on the second. Relation (4) and the rank-one identity (9) cancel the square and polarization terms of \(G\) exactly.

Choose original dual bases \(e_j\in K\), \(\eta_j\in K^\vee\), and put \(A=a_{-1}:K\to P\). With the functional written before its state,

\[
\boxed{
\frac{c_G}{f}
=-(\varphi\wedge\varphi_0)\otimes(N\wedge\mathbf1)
+\sum_j(\varphi\wedge\eta_j)\otimes(Ae_j\wedge b).}
\tag{12}
\]

Here \(c_G/f\) denotes the displayed integral tensor; it does not divide a source by a nonunit. The two terms lie in exterior degrees \(n\) and \(n+k\), and evaluate to \(-\varphi(N)\) and \(+\varphi(N)\). Thus (8) cancels across distinct physical exterior grades, rather than making either term zero.

## A literal invariant-current transfer and its two contacts

Let \(\mathcal W=(S\otimes S)^\sigma\), \(\mathcal A=\Lambda^2S\), and \(\Delta b=b\otimes\mathbf1+\mathbf1\otimes b\). The actual \(\mathcal W\)-module structure on \(\mathcal A\) is inherited from the negative flip sector. In its sphere complex, use its literal restricted dual, corresponding to the original physical antisymmetric dual described below. Define the finite one-current chain

\[
\boxed{
\Gamma_{a,b,\varphi}
=\sum_j[\Delta b;-1;
\varphi\wedge\eta_j;
Ae_j\wedge\mathbf1].}
\tag{13}
\]

The complete mode is

\[
(\Delta b)_{-1}(x\wedge y)
=b_{-1}x\wedge y+x\wedge b_{-1}y.
\tag{14}
\]

It acts on both factors, including the one already at the critical grade. Its dual action is the full precomposition on both functional factors. Since \(\eta_jb_{-1}=\eta_j(b)\varphi_0\), the actual sphere differential gives

\[
\boxed{
d_1\Gamma_{a,b,\varphi}
=\frac{c_G}{f}+\mathcal O_{a,b,\varphi},}
\tag{15}
\]

where

\[
\boxed{
\begin{aligned}
\mathcal O_{a,b,\varphi}
={}&\sum_j(\varphi\wedge\eta_j)
\otimes(b_{-1}a_{-1}e_j\wedge\mathbf1)\\
&-\sum_j((\varphi b_{-1})\wedge\eta_j)
\otimes(a_{-1}e_j\wedge\mathbf1).
\end{aligned}}
\tag{16}
\]

Every map in (13)–(16) is an original mode, original dual precomposition, or original coevaluation. The basis sums are canonical contractions. The first contact pairs dual grades \((n,k)\) against state grades \((n+k,0)\). The second pairs dual grades \((h,k)\) against state grades \((n,0)\). Their total physical grades match. Each scalar evaluation is zero, but neither mixed tensor has been deleted.

The largest state grade is \(n+k<2n\), and every product is composed before any cutoff. Replacing \(b_{-1}\) by only its block \(S_0\to S_k\) would erase both contacts and falsely turn (13) into a primitive of (12). The exact source statement is

\[
\boxed{c_G=d_1(f\Gamma_{a,b,\varphi})
-f\mathcal O_{a,b,\varphi}.}
\tag{17}
\]

This is a concrete obstruction class in the actual mixed sphere coinvariant of the exterior module. It is neither proved nonzero nor proved to be an integral boundary. An extension across \(B\) must account for (16), even though \(d_1d_2B=0\) and \(\operatorname{Tr}G=0\).

An explicit stress monomial illustrates every map without a quasiprimary simplification. At critical grade \(n=5\), take \(a=\omega\), \(b=T\omega=L_{-3}\mathbf1\), hence \(A=L_{-2}\), \(b_{-1}=L_{-3}\), \(f=55\), and \(N=L_{-2}L_{-3}\mathbf1\). Then

\[
\begin{aligned}
\mathcal O={}&\sum_j(\varphi\wedge\eta_j)
\otimes(L_{-3}L_{-2}e_j\wedge\mathbf1)\\
&-\sum_j((\varphi L_{-3})\wedge\eta_j)
\otimes(L_{-2}e_j\wedge\mathbf1),\qquad e_j\in S_3.
\end{aligned}
\tag{18}
\]

The upper path reaches \(S_8\); the lower dual path uses \(S_2\). Commuting the negative Virasoro modes retains the \(L_{-5}\) term. This is a complete local source calculation, not a family verification or a claim that its higher class survives.

## Repeated-label merging has an explicit lower path

A source construction must respect the literal linear relation

\[
[a;m;\varphi;v_1]+[a;m;\varphi;v_2]
=[a;m;\varphi;v_1+v_2].
\tag{19}
\]

Let the actual mode \(A=a_m\) have positive degree \(d\), with \(v_i\in Q=S_q\), \(\varphi\in P^\vee\), \(P=S_p\), \(p=q+d\). Set \(B_i=v_i\otimes\varphi\). Treat the two labels as adjacent in the ordering of (7), and retain all other labels. Let \(L_{\mathrm{split}}\) and \(L_{\mathrm{merge}}\) be \(G-2\mathcal H\) for these two presentations. Complete quadratic polarization gives

\[
\boxed{L_{\mathrm{split}}-L_{\mathrm{merge}}=[T_2,T_1].}
\tag{20}
\]

Indeed \(G_{\mathrm{split}}-G_{\mathrm{merge}}=-\mathfrak X(R_1,R_2)\), while \(\mathcal H_{\mathrm{split}}-\mathcal H_{\mathrm{merge}}=T_1T_2\). The same-grade exterior polarizations of \(X_i\) and \(Y_i\) vanish because the caps share the literal functional \(\varphi\). The mixed block is the commutator (20), rather than zero.

Put \(\psi=\varphi A\in Q^\vee\). The literal mixed tensor is

\[
c_{[T_2,T_1]}
=(\varphi\wedge\psi)\otimes
(Av_1\wedge v_2-Av_2\wedge v_1).
\tag{21}
\]

The actual invariant-current chain

\[
\Gamma_{\mathrm{merge}}
=[\Delta a;m;\varphi\wedge\psi;v_1\wedge v_2]
\tag{22}
\]

has complete differential

\[
\boxed{
d_1\Gamma_{\mathrm{merge}}
=c_{[T_2,T_1]}-\mathcal K_{\mathrm{merge}},\qquad
\mathcal K_{\mathrm{merge}}
=(\varphi\wedge\varphi A^2)\otimes(v_1\wedge v_2).}
\tag{23}
\]

Its first dual contribution is \((\varphi A)\wedge(\varphi A)=0\); its second is the displayed double-mode path. The functional \(\varphi A^2\) is supported on the original grade

\[
q-d=2q-p.
\tag{24}
\]

Thus (22) is a genuine integral primitive whenever \(p>2q\). If \(p\le2q\), the full source retains \(\mathcal K_{\mathrm{merge}}\). The finite zero extension \(A:Q\to P\) has square zero, but the original mode can have the path

\[
S_{2q-p}\xrightarrow{A}S_q\xrightarrow{A}S_p.
\tag{25}
\]

Using its finite square in (23) would change the actual source. The contact has zero evaluation because its dual grades \((p,2q-p)\) differ from its state grades \((q,q)\); this does not make it a sphere boundary.

For genuinely identical edge labels of scalar weights \(\lambda,\mu\), there is a stronger exact identity:

\[
L_{\mathrm{split}}-L_{\mathrm{merge}}
=2\lambda\mu\left((\Lambda^2X)_P-(\Lambda^2Y)_Q\right).
\tag{26}
\]

This is zero for the rank-one elementary caps of the original sphere source. It handles duplication of an identical label; it does not replace (19) or a merge of different modes at a common physical grade.

## What is integral in the physical two-copy source

The preceding maps are integral in the literal exterior module and its literal dual. Their physical interpretation retains

\[
j(x\wedge y)=x\otimes y-y\otimes x,
\qquad
(B\otimes B)(j\xi,j\eta)=2B_\wedge(\xi,\eta).
\tag{27}
\]

The original physical dual of \(j\mathcal A\) is therefore \(\tfrac12j(\mathcal A^\#)\). For a finite homogeneous exterior operator \(Z\), write \(c_Z=\sum_\alpha\epsilon^\alpha\otimes Ze_\alpha\) using its literal exterior dual. Its physical anti-sector tensor is

\[
\boxed{
c_Z^{\mathrm{phys}}
=\frac12\sum_\alpha j^\vee(\epsilon^\alpha)\otimes j(Ze_\alpha).}
\tag{28}
\]

Here the functional embedding \(j^\vee(\eta\wedge\theta)=\eta\otimes\theta-\theta\otimes\eta\) uses original product duals. Formula (28) evaluates to \(\operatorname{Tr}Z\), not twice that trace. On \(\mathcal A\), it is the original integral module dual. On the entire tensor VOA \(S\otimes S\), its displayed half need not be a literal integral dual functional. These are different source assertions.

There is a canonical integral doubled primitive in the actual tensor-VOA sphere complex. When \(\operatorname{Tr}L=0\), put

\[
\boxed{
\Pi_L=\sum_\alpha
[j(Le_\alpha);-1;j^\vee(\epsilon^\alpha);
\mathbf1\otimes\mathbf1].}
\tag{29}
\]

Every inserted state and dual is an original tensor state or original tensor functional. The actual creation identity gives

\[
\boxed{d_1\Pi_L=2c_L^{\mathrm{phys}}.}
\tag{30}
\]

Its vacuum return is \(2\operatorname{Tr}L=0\). For \(L=G-2\mathcal H\), this is a genuine integral sphere primitive of the doubled correction, with every label retained. It does not treat \(\Lambda^2S\) as a vacuum module: the vacuum is that of the full tensor VOA, where the states \(j(Le_\alpha)\) really are available creators.

A basis-ordered integral extension of a wedge dual, such as \(\eta_i\wedge\eta_j\mapsto\eta_i\otimes\eta_j\) for \(i<j\), also gives a creator primitive of an integral lifted zero-cycle. It does not give (28). Its difference from the physical extension is

\[
\frac12(\eta_i\otimes\eta_j+\eta_j\otimes\eta_i),
\tag{31}
\]

a symmetric functional vanishing on antisymmetric states. That difference changes the tensor sphere chain even though it does not change the scalar evaluation. Averaging the lift or primitive with the flip reinstates the half in (28). An ordered lift is therefore not an equivariant physical primitive without a further comparison.

In (12), the doubled tensor has components in different exterior degrees \(n\) and \(n+k\). Its coefficients cannot cancel merely because its traces cancel. An integral undoubled lift to the full tensor-dual source requires the numerator in (28) to be coefficientwise divisible by two. Neither \(d_1d_2B=0\) nor (8) supplies this condition. No claim is made that divisibility fails for every particular seed; it is a precise additional condition on the original coefficients.

## Hasse compatibility and replacement of the collision witness

For an actual divided translate, the complete mode identity is

\[
(T^{[r]}a)_m=(-1)^r\binom mr a_{m-r}
\tag{32}
\]

on every original physical grade. It follows integrally from the full state Hasse relations, without dividing a mode identity by \(r!\). The same equality holds for \(\Delta(T^{[r]}a)=T^{[r]}\Delta a\) on the actual exterior module. Substituting (32) keeps the same complete mode, original dual precomposition, and full two-step path. In (23), the chain and \(\varphi A^2\) acquire the prescribed square of the scalar in (32).

This handles the displayed monomial Hasse substitution. It does not permit projecting the mode to one grade pair first: that projection can kill (25), while the full Hasse identity preserves it. For a relation presented as a sum of translated monomial currents with the same endpoint cap, (32) reduces it to proportional copies of one complete mode. Their rank-one correction has no new operator-level merge commutator. A general change of collision decomposition can still reassign endpoint caps and invoke (19)–(25).

Keeping \(q=d_2B\) literally fixed keeps (6)–(10) fixed for a fixed labelled presentation. A different two-current witness with the same boundary can, however, change a proposed current primitive by a sphere one-cycle. Equations (15) and (23) display the needed compatibility terms for two concrete presentation operations. No integral higher comparison has been constructed that makes those cycles or the remaining contacts vanish for arbitrary witnesses.

The strongest source conclusions are the complete collision (1)–(5), the finite half-source (7), the primitive modulo the explicit contact (17), the genuine repeated-label primitive when \(p>2q\), and the unconditional doubled physical primitive (29)–(30). General undoubled descent remains the vanishing of the displayed original-dual contact classes and their compatibility under further collisions. Scalar evenness, replacing the physical dual by its double, or a finite mode projection would remove precisely the information still required.
