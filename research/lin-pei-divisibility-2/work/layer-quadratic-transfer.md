# Quadratic state transfer on the pairing layer

Author derivation, 2026-10-27, from clean synchronized commit \(\mathtt{de5b177}\). The [entry](../ENTRY.md) and current next step were reread in full. This note derives actual two-insertion data from the [finite layer transfer](layer-mode-transfer.md) and its [regular product correction](layer-joint-flux.md). It uses the companion [fused-state commutant](layer-fused-state-commutant.md) and [original two-state return](layer-two-state-return.md) only at their stated interfaces.

There is an exact finite operator identity between the symmetric zero-mode product, a weight-four normal product, a weight-two product, and lower state-mode returns. It gives a new relation for the regular \(\Theta\) correction and both off-block returns. The complete crossed OPE coevaluation retains a single critical rank, and its contraction with the conformal vector is the original critical Casimir. Arbitrary weight-two inputs additionally retain a current-current trace; no \(V_1=0\) assumption is used.

## Actual finite fusion

For arbitrary \(a,b\in M_2\), put
\[
A_r=a_{r+1},\qquad B_r=b_{r+1},\qquad
g=\tfrac12(a_1b+b_1a),\qquad
w=\tfrac12(a_{-1}b+b_{-1}a).
\tag{1}
\]
The factor two is a unit in the supplied coefficient DVR. Write
\[
S=o(g)=g_1,\qquad W=o(w)=w_3,\qquad
D(a,b)=\tfrac12(A_0B_0+B_0A_0).
\]
The normal-ordering identity gives the actual operator equation
\[
\boxed{
W=D(a,b)+S+\mathscr L(a,b),\qquad
\mathscr L(a,b)=\sum_{r\ge1}
(A_{-r}B_r+B_{-r}A_r).
}
\tag{2}
\]
On old grade \(h\), the sum stops at \(r=h\), because the rightmost positive mode lowers the grade by \(r\). Every summand factors through the actual lower grade \(h-r\). Thus (2) is a finite state-product identity before taking a trace.

For a direct derivation, the ordinary iterate formula gives
\[
o(a_{-1}b)=B_0A_0+B_1A_{-1}
+\sum_{r\ge1}B_{-r}A_r+\sum_{r\ge2}A_{-r}B_r.
\]
Symmetrize in \(a,b\), and move the two \(r=1\) annihilation modes to the right. Their commutator contribution is exactly \(S\): use
\[
[A_0,B_0]=o(a_0b)+o(a_1b),\qquad
[A_1,B_{-1}]=o(a_0b)+2o(a_1b)+o(a_2b),
\]
together with \(a_2b+b_2a=0\). These are identities of the actual state modes. They do not identify \(o(a_1b)\) with \(A_0B_0\).

The maximum-depth product bound places \(g,w\), and every state \(a_jb\) occurring here, in \(F^e\) under the hypothetical failure. Their modes therefore vanish on all layers of depth below \(e\). The identity descends to every actual higher layer, including all state-mode returns in \(\mathscr L\).

## Full input and its current term

Quasiprimary projection cannot be applied independently to two insertions without a correction. For \(a\in M_2\), set
\[
a^\circ=a-\tfrac12TL_1a,\qquad
J_a=(L_1a)_0,\qquad
A^\circ=o(a^\circ)=A_0+\tfrac12J_a.
\tag{3}
\]
Invariance gives \(L_1^2a=0\), so \(A^\circ\) is self-adjoint and \(J_a\) is skew-adjoint. The current zero mode \(J_a\) commutes with every Virasoro mode, the supplied divided Virasoro operators, and the projectors \(P,Q\). Consequently
\[
\boxed{
\operatorname{Tr}_{(G_s)_h}A_0B_0
=\operatorname{Tr}_{(G_s)_h}A^\circ B^\circ
+\tfrac14\operatorname{Tr}_{(G_s)_h}J_aJ_b.
}
\tag{4}
\]
The mixed self-adjoint/skew-adjoint traces vanish. The current-current term in (4) need not vanish.

The same decomposition holds in either first-root block. Current zero modes preserve both blocks, so every off-block term below depends only on \(a^\circ,b^\circ\). They also intertwine both translation edges. Hence their quadratic contribution transfers without a \(\Theta\) correction. All subsequent commutant arguments may therefore use quasiprimary inputs, while (4) retains the complete arbitrary-input answer.

## Crossed OPE coevaluation

Let \(\widetilde K_{s,h}\) be the actual weight-two bilinear OPE map on \((G_s)_h\), with
\[
\langle\widetilde K_{s,h}(x,y),\bar a\rangle
=b_s(a_1x,y).
\]
Choose a basis \(x_i\) and its \(b_s\)-dual basis \(x^i\). Define the crossed contraction
\[
\boxed{
\mathcal Q_{s,h}
=\sum_{i,j}
\widetilde K_{s,h}(x_i,x^j)
\otimes
\widetilde K_{s,h}(x_j,x^i)
\in U_s\otimes_kU_s.
}
\tag{5}
\]
It is basis independent and symmetric in its two tensor factors, because
\[
\langle\mathcal Q_{s,h},\bar a\otimes\bar b\rangle
=\operatorname{Tr}_{(G_s)_h}(a_1b_1).
\tag{6}
\]
The crossing of the two coevaluations is essential. The tensor \(c_{s,h}\otimes c_{s,h}\) instead evaluates the product of two separate traces.

At the original critical grade let
\(\mathcal Q_n=\sum_{s\ge e}\mathcal Q_{s,n}\).
The actual original trace comparison applies to the product of the two state modes. Since \(o(\omega)=nI\) on this grade,
\[
\boxed{
\mathcal Q_n(\omega,-)=n\bar\kappa_n,\qquad
\mathcal Q_n(\omega,\omega)=n^2D.
}
\tag{7}
\]
Thus a single critical rank \(D\) remains; it has not been replaced by \(D^2\). Under the hypothetical failure \(D\in k^\times\), the tensor
\[
\mathcal Q_n-D^{-1}\bar\kappa_n\otimes\bar\kappa_n
\tag{8}
\]
has zero contraction with \(\omega\) in either leg. Equation (8) isolates the additional two-point data; it does not assert that tensor is zero. It uses \(\bar\kappa_n\) as a dual OPE class, never as an integral state whose modes are silently applied to the layer.

## Complete block product

For the next formulas take \(a,b\) quasiprimary, so \(A=A_0\) and \(B=B_0\) are self-adjoint. On one layer set
\[
\begin{aligned}
p_h(a,b)&=\operatorname{Tr}_{S_h}(PAP\,PBP),\\
q_h(a,b)&=\operatorname{Tr}_{R_h}(QAQ\,QBQ),\\
m_h(a,b)&=\operatorname{Tr}_{S_h}(PAQBP),
\end{aligned}
\qquad S_h=P(G_s)_h,\quad R_h=Q(G_s)_h.
\tag{9}
\]
Adjoints and rectangular cyclicity give \(m_h(a,b)=m_h(b,a)\) and the exact full decomposition
\[
\boxed{
\operatorname{Tr}_{(G_s)_h}AB=p_h(a,b)+q_h(a,b)+2m_h(a,b).
}
\tag{10}
\]
Both mixed orientations have been retained.

The mixed-state formula with \(Z_a=[C,A]=A_{-1}E-TA_1\) gives
\[
m_h(a,b)
=\operatorname{Tr}_{S_h}\bigl(PZ_a(2-C)Z_bP\bigr).
\tag{11}
\]
There are simpler descriptions in the two critical residue classes:
\[
\boxed{
\begin{aligned}
h\equiv2:\quad&m_h(a,b)=2\operatorname{Tr}_{S_h}(a_0b_2),\\
h\equiv1:\quad&m_h(a,b)=2\operatorname{Tr}_{S_h}(a_2b_0).
\end{aligned}}
\tag{12}
\]
The first factors through \(R_{h-1}\), while the second factors through \(R_{h+1}\).

For the first identity, the actual mixed state map is \(Qa_1P=-Ta_2P\). Its \(a_2P\) image is \(E\)-closed in regular residue one, hence has \(C=0\). Its adjoint product therefore has \(ET=2\) on the intermediate space. For the second identity, \(TS_h=0\) and \([T,a_0]=0\) imply that \(a_0P\) is \(T\)-closed in regular residue two. The inverse regular edge gives \(Qa_1P=-(2+C)Ea_0P\). Its adjoint product reduces to \(2a_2b_0\), since \(C=0\) on that \(T\)-closed image. In particular the grade-\(h+1\) state return in the second line is real and is not omitted.

For a regular edge \(k\equiv1\), let \(t_k=T:R_k\to R_{k+1}\). The established correction is
\[
t_k^{-1}(QAQ)_{k+1}t_k=-(QAQ)_k+\Theta_{a,k},
\qquad
\Theta_{a,k}=(2+C)Qa_0EQ+2C(QAQ)_k.
\tag{13}
\]
Define its quadratic trace defect by
\[
\boxed{
\delta_{s,k}(a,b)
=-\operatorname{Tr}_{R_k}
 \bigl((QAQ)\Theta_{b,k}+\Theta_{a,k}(QBQ)\bigr)
+\operatorname{Tr}_{R_k}\Theta_{a,k}\Theta_{b,k}.
}
\tag{14}
\]
Then \(q_{k+1}=q_k+\delta_{s,k}\). The equality \(\operatorname{Tr}\Theta_{a,k}=0\) does not remove (14).

On a Steinberg edge \(j=T^2:S_h\to S_{h+2}\), \(h\equiv2\), the state transport is \(-(\cdot)^\dagger\). Consequently
\[
p_{h+2}(a,b)=p_h(a,b).
\tag{15}
\]
This quadratic equality also holds for arbitrary weight-two inputs: two adjoints reverse the order inside a cyclic trace.

Thus the complete two-insertion trace at \(n=3r+1\) or \(3r+2\) has the finite boundary reconstruction
\[
\boxed{
\begin{aligned}
n=3r+1:\quad
\operatorname{Tr}_{(G_s)_n}AB
&=q_n(a,b)+p_{n-2}(a,b)+2m_n(a,b),\\
n=3r+2:\quad
\operatorname{Tr}_{(G_s)_n}AB
&=q_{n-1}(a,b)+p_n(a,b)
 +\delta_{s,n-1}(a,b)+2m_n(a,b).
\end{aligned}}
\tag{16}
\]
For arbitrary inputs, retain their diagonal current-current contribution from (4); \(m\) and \(\delta\) use the quasiprimary parts. This gives the full trace represented by (5), not merely the product of the signed one-state boundary traces.

## Finite multiplicativity defect

The contraction \((i_n,p_n,h_n)\) of the finite complex \(\mathsf K_n\) gives an exact additional description. For an actual degree-zero mode word \(A\), let \(A^{\rm raw}\) be its componentwise action and put
\[
\alpha_n(A)=p_nA^{\rm raw}i_n,\qquad \Pi_n=i_np_n.
\]
Componentwise composition is associative, but the extracted boundary map has defect
\[
\boxed{
\begin{aligned}
\mathfrak m_n(A,B)
&:=\alpha_n(AB)-\alpha_n(A)\alpha_n(B)\\
&=p_nA^{\rm raw}(1-\Pi_n)B^{\rm raw}i_n\\
&=-p_n(\delta A^{\rm raw})h_nB^{\rm raw}i_n
  +p_nA^{\rm raw}h_n(\delta B^{\rm raw})i_n.
\end{aligned}}
\tag{17}
\]
The last equality uses \(1-\Pi_n=dh_n+h_nd\), \(p_nd=di_n=0\), and the actual differential commutators. It remains valid when the raw maps are not chain maps.

If \(q_n\) is the outgoing block of the last translation edge, \(n'\) its preceding grade, and \(D_n,J_n\) that edge and its inverse, (17) is concretely
\[
\mathfrak m_n(A,B)
=q_nA(1-q_n)Bq_n
+D_nA(1-q_{n'})BJ_n.
\tag{18}
\]
The second term uses the actual preceding grade. These are two genuine omitted intermediate blocks.

Associativity of the original mode words gives the exact coherence
\[
\alpha(A)\mathfrak m(B,C)-\mathfrak m(AB,C)
+\mathfrak m(A,BC)-\mathfrak m(A,B)\alpha(C)=0.
\tag{19}
\]
The strict full lifts \(i_nAp_n\) compose exactly; their endpoint correction restores (18). Neither a single vanishing trace of \(\Theta\) nor a scalar signed reconstruction proves that this correction is zero.

## Fused-state constraint on the product correction

For quasiprimary \(a,b\), the companion fused-state calculation proves that \(g\) is quasiprimary and, on the actual layers,
\[
[E,W]=[T,W]=[C,W]=[P,W]=0.
\tag{20}
\]
This is ordinary Möbius commutation. No commutation with all divided root operators is assumed.

Write
\[
g^X_h=\operatorname{Tr}_{X_h}S,\quad
w^X_h=\operatorname{Tr}_{X_h}W,\quad
\ell^X_h=\operatorname{Tr}_{X_h}\mathscr L_h(a,b),
\qquad X=P,Q.
\]
Compressing the actual fusion identity (2), and using (10), gives
\[
\boxed{
p_h+m_h=w^P_h-g^P_h-\ell^P_h,\qquad
q_h+m_h=w^Q_h-g^Q_h-\ell^Q_h.
}
\tag{21}
\]
The operator identity also gives the off-diagonal constraint
\[
P\,D(a,b)\,Q=-P(S+\mathscr L)Q,
\tag{22}
\]
since \(PWQ=0\). This is additional actual state-product information, rather than an equality between one-point characters.

Transport (21) across the two actual edges. The \(w^X\) traces are unchanged by (20), while the \(g^X\) traces reverse sign. Equations (14) and (15) therefore give
\[
\boxed{
\begin{aligned}
\mathscr E^R_{s,k}
&:=\delta_{s,k}+m_{k+1}-m_k
  +\ell^Q_{k+1}-\ell^Q_k
 =2g^Q_k,\qquad k\equiv1,\\
\mathscr E^S_{s,h}
&:=m_{h+2}-m_h+\ell^P_{h+2}-\ell^P_h
 =2g^P_h,\qquad h\equiv2.
\end{aligned}}
\tag{23}
\]
Every \(\ell\) is the finite lower state return from (2). In particular (23) controls the combination of \(\Theta\) with the off-block return, without deleting either.

At the critical grade these two equations reconstruct the full fused Griess trace:
\[
\boxed{
\begin{aligned}
n\equiv1:\quad
\sum_{s\ge e}\bigl(\mathscr E^S_{s,n-2}
                  +2\mathscr E^R_{s,n}\bigr)
&=\langle\bar\kappa_n,\bar g\rangle,\\
n\equiv2:\quad
\sum_{s\ge e}\bigl(\mathscr E^R_{s,n-1}
                  +2\mathscr E^S_{s,n}\bigr)
&=\langle\bar\kappa_n,\bar g\rangle.
\end{aligned}}
\tag{24}
\]
Negative boundary spaces are zero. The right side is the original full Casimir. The companion norm calculation gives, for these quasiprimary inputs,
\[
\boxed{
\langle\bar\kappa_n,\bar g\rangle
=\overline{\frac D6 B(a,b)}.
}
\tag{25}
\]
The division in (25) is performed in the original DVR before reduction; its integrality is supplied by the actual trace. It cannot be replaced by first reducing \(B(a,b)\) to zero. For arbitrary weight-two inputs the full norm is
\(\overline{\frac D{12}(2B(a,b)-B(Ea,Eb))}\), and the current-current term in (4) remains in their two-insertion trace.

Equations (23)–(25) are a complete critical product constraint involving both blocks, finite actual lower state returns, and the regular correction. They do not say that their left sides vanish. For the stress input, the mixed zero-mode terms and \(\Theta\) vanish, while the lower Virasoro returns still carry the nonzero fused scalar.

## Original two-point comparison and the root endpoint

The original trace bridge applies to every product in (5), (10), and (17), and to the finite state-mode terms of (2). The resulting two-point series is the coefficientwise reduction of the original trace
\[
Z_{a,b}(q)=\operatorname{Tr}_V(a_1b_1q^{L_0}).
\]
For arbitrary inputs, put \(\mu=a_3b\in R\), \(F_x(q)=\operatorname{Tr}_Vo(x)q^{L_0}\), and \(\chi_{\rm old}(q)=\operatorname{Tr}_Vq^{L_0}\). Taking the original trace of the finite fusion identity gives the integral normal-order relation
\[
\boxed{
Z_{a,b}(q)
=F_w(q)-F_g(q)
-2\sum_{m\ge1}\frac{q^m}{1-q^m}
 \left(mF_g(q)+\binom{m+1}{3}\mu\chi_{\rm old}(q)\right).
}
\tag{26}
\]
The sum is finite coefficientwise. This is the symmetric form of the companion two-state formula. Its new input is the actual fused weight-four state \(w\), not another weight-two Ward rewriting.

Uninserted scalar terms retain the established decomposition
\[
\bar\chi_{\rm old}(q)
=\sum_{h\ge0}\sum_{s\ge e}\dim(G_s)_h\,q^h+\ell(q^3),
\qquad \ell(0)=1.
\tag{27}
\]
In particular the scalar term of (26), when expressed through higher-layer dimensions, includes its \(\mu\ell(q^3)\) contribution. For this undivided reduction \(\mu\in3R\) annihilates that scalar term. This does not identify the uninserted character with the higher-layer character or justify discarding its low-depth term in a subsequent divided normalization. No individual layer or projector trace has acquired a modular transformation law.

There is also an exact link to the retained root endpoint. For a self-adjoint root insertion \(Z_h\), such as \(B_-B_+\) or \(B_+B_-\), the quasiprimary product satisfies
\[
\boxed{
\operatorname{Tr}_{(G_s)_h}Z_hA_0B_0
=\operatorname{Tr}_{(G_s)_h}Z_hW
-\operatorname{Tr}_{(G_s)_h}Z_hS
-\operatorname{Tr}_{(G_s)_h}Z_h\mathscr L_h.
}
\tag{28}
\]
Self-adjointness equates the two orders inside the trace. For arbitrary inputs (28) is applied to their quasiprimary parts and retains
\(\tfrac14\operatorname{Tr}Z_hJ_aJ_b\). The mixed current terms vanish because the root insertion commutes with the currents.

For a degree-zero operator family \(X\), use the full covariance
\[
\Gamma^{\rm full}_{X,h}
=\operatorname{Tr}_{(G_s)_h}(B_+B_-X_h)
-\operatorname{Tr}_{(G_s)_{h+6}}(B_-B_+X_{h+6}).
\]
The symbol \(\Gamma^{\rm full}_{a,b}\) means \(X_h=a_1b_1\), with the complete layer sum taken when the original comparison is invoked. Its current-current contribution has zero covariance because the currents intertwine both roots. The same linear decomposition as (28) holds for this two-grade covariance. After the original trace comparison, the complete covariance of \(S\) vanishes in the two critical residue classes, so, using the quasiprimary parts to construct \(w,g,\mathscr L\) for arbitrary original inputs,
\[
\Gamma^{\rm full}_{a,b}
=\Gamma^{\rm full}_{W}-\Gamma^{\rm full}_{\mathscr L}
\quad\text{there}.
\tag{29}
\]
This is only the complete summed covariance. Ordinary commutation in (20) does not set the divided-root covariance of \(W\) to zero. The companion two-state calculation supplies its additional invariant quadratic source.

Finally, for quasiprimary \(a,b\), evaluating the joint endpoint equation on the actual fused state \(g\) gives
\[
\begin{aligned}
&\bigl\langle\mathcal F(n+6)-\mathcal F(n)
+\nu(\mathfrak P_1(n)+\mathfrak P_2(n^\ast)),\bar g\bigr\rangle\\
&\hspace{2em}
=\bigl(\lfloor n/3\rfloor+2\bigr)
 \overline{\frac D6B(a,b)},
\end{aligned}
\tag{30}
\]
where \(\nu=n\bmod3\), \(n^\ast=n-3\) in residue one and \(n^\ast=n+3\) in residue two. Equations (24) and (28) identify actual two-insertion and lower-state-return expressions for the terms in this relation. The outgoing grade-six term remains an actual returned operator.

The new data are the finite operator fusion (2), crossed coevaluation (5), complete off-block and \(\Theta\) reconstruction (12)–(18), and critical product constraint (23)–(25). They preserve the full critical Casimir, the integer rank, arbitrary-input currents, and the uninserted low-depth term. A cancellation of these product returns sufficient for universal divisibility has not been proved. The displayed new identities have direct author derivations; no unchanged audit or VOA-family scan was performed.
