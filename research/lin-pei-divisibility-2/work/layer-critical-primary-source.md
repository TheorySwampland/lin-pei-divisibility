# Critical primary source comparison

Author derivation, 2026-10-27, from synchronized commit \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) and current next step were reread in full. This note fixes the original outer critical coevaluation in the comparison between the [filtered Gram lift](layer-filtered-primary-lift.md) and the full primary tensor in the [handle coordinate relation](global-full-handle-coordinate.md).

There is an actual critical two-point trace operator, defined by the original \(V_n\) source. Its primary trace is exactly the prescribed primary handle trace. It takes the integral weight-two lattice into its pairing dual; preservation of the original lattice is not known. The filtered characteristic-zero lift can be inserted into this operator without changing any source coefficient, giving a complete critical trace relation. Its inverse-Gram valuation remains explicit.

## Actual two-point state source

Work over the original characteristic-zero coefficient field \(K=\operatorname{Frac}(R)\). Let \(c=24n\), \(D=\dim V_n\), and normalize the invariant form \(B\) by \(B(\mathbf1,\mathbf1)=1\). For \(x,y\in V_h\), use the accepted corrected opposite-field product
\[
K_h(x,y)=(-1)^h\sum_{j,l\ge0}(-1)^j
\bigl(L_1^{(l)}x\bigr)_{2h-j-l-3}L_1^{(j)}y.
\tag{1}
\]
Its finite state formula has
\[
B(K_h(x,y),a)=B(a_1x,y)\qquad(a\in V_2).
\]
All divided Möbius corrections in (1) remain; the raw uncorrected product is not substituted.

Choose original \(B\)-dual bases \(u_\alpha,u^\alpha\) of the full \(V_n\). Define
\[
\boxed{
T_n(a)=\sum_\alpha K_n(a_1u_\alpha,u^\alpha)
\qquad(a\in V_2).
}
\tag{2}
\]
This is independent of the bases and uses the prescribed outer tensor
\(\Omega_n=\sum_\alpha u_\alpha\otimes u^\alpha\). Its defining evaluation is
\[
\boxed{
B(T_n a,b)=\operatorname{Tr}_{V_n}(a_1b_1).
}
\tag{3}
\]
The two zero modes may be interchanged by the finite trace. Thus \(T_n\) is self-adjoint for \(B\). It is an actual state-valued contraction, not an independently chosen matrix with the same trace.

Let \(M\) be the supplied order over the DVR \(R\). Since \(a_1,b_1\) preserve \(M_n\) for \(a,b\in M_2\),
\[
\boxed{T_n(M_2)\subseteq M_2^\#.}
\tag{4}
\]
The same conclusion follows from (1)–(2), using the actual \(M\)-module \(M^\#\). Neither argument places the output in \(M_2\).

## Critical block and the current

Write
\[
A=\ker(L_1:V_2\to V_1),\qquad
P=\ker L_1\cap\ker L_2\subset V_2.
\]
The original orthogonal decomposition is
\[
V_2=K\omega\perp P\perp TV_1,\qquad T=L_{-1}.
\tag{5}
\]
The complete critical Casimir gives
\[
\boxed{
T_n\omega=n\kappa_n=\frac{nD}{12}\omega.
}
\tag{6}
\]
For \(a\in A\), \(a_1\) is self-adjoint. For \(v\in V_1\), \(o(Tv)=-v_0\) is skew-adjoint. Therefore
\[
B(T_n a,Tv)=-\operatorname{Tr}_{V_n}(a_1v_0)=0.
\]
Together with self-adjointness and (6), this proves that \(T_n\) preserves all three summands in (5), exactly in characteristic zero.

Define the original current trace operator \(J_n\) by
\[
B(J_nv,w)=\operatorname{Tr}_{V_n}(v_0w_0).
\]
Since \(B(Tv,Tw)=2B(v,w)\), the descendant block is
\[
\boxed{T_n(Tv)=\tfrac12T J_nv.}
\tag{7}
\]
No current-pair trace has been discarded. Current covariance also gives
\[
\boxed{[v_0,T_n]=0\qquad(v\in V_1).}
\tag{8}
\]
Indeed, apply the trace of the commutator with \(v_0\) to \(a_1b_1\), and use the skew invariance of \(B\).

Let \(\mathfrak c_P=\sum_i p_i\otimes p^i\) be the full original primary coevaluation and
\[
Q_h=\sum_i(p_i)_1(p^i)_1|_{V_h}.
\]
The actual transposition of the two paired sources gives
\[
\boxed{
\operatorname{Tr}_{P}T_n
=\sum_i B(T_np_i,p^i)
=\operatorname{Tr}_{V_n}Q_n.
}
\tag{9}
\]
The left trace does not replace \(D\) by \(\dim P\). The original \(\Omega_n\) is still present inside every \(T_n p_i\).

More generally, for any actual fraction-field operator \(C:P\to P\), define the returned primary tensor and its mode action by
\[
\mathfrak c_P(C)=(C\otimes1)\mathfrak c_P,\qquad
\mathsf Q_h(C)=\sum_i o(Cp_i)o(p^i)|_{V_h}.
\]
Then
\[
\boxed{
\operatorname{Tr}_{P}(T_nC)
=\operatorname{Tr}_{V_n}\mathsf Q_n(C).
}
\tag{10}
\]
This is the insertion rule used below. It retains the original primary dual and the original outer critical dual.

The stress, primary and current blocks also reproduce the complete original first trace:
\[
\operatorname{Tr}_{V_2}T_n
=\frac{nD}{12}
+\operatorname{Tr}_{V_n}Q_n
+\tfrac12\operatorname{Tr}_{V_n}C_{n,1}.
\tag{11}
\]
Thus (9)–(11) compare the same normalization as the full ordinary/cylinder handle, including its current correction.

## Restored vacuum and current source

For the rest of the note work under the hypothetical failure \(3\nmid nD\), with \(3=\varepsilon\pi^e\). The inherited depth \(M_2\subseteq F^e\) makes the primary projection
\[
p=1-\tfrac12TL_1-\frac{B(\omega,-)}{12n}\omega
\]
integral on \(M_2\). Put \(P_R=pM_2\), and let \(r=\dim P\).

Contract the actual quadratic divided invariant against the complete original \(\mathfrak c_P\). With
\[
g_P=\sum_i(p_i)_1p^i,\qquad
R_{2,P}=\sum_i(p_i)_{-1}(p^i)_3,
\]
one gets the exact original-source identity
\[
\boxed{
K_P=Q-o(g_P)-R_{2,P}-\frac r2 I.
}
\tag{12}
\]
Here \(Q\) is the degree-zero operator with restrictions \(Q_h\). The contracted current in the symmetrized state product is zero, so \(g_P\) is quasiprimary. The operator \(K_P\) commutes with both supplied divided second-root directions before reduction.

The vacuum return is literal:
\[
\boxed{R_{2,P}|_P=I_P.}
\tag{13}
\]
For \(x\in P\), the rightmost mode gives
\((p^i)_3x=B(p^i,x)\mathbf1\), and the left mode returns \(p_i\). Consequently
\[
K_P\mathbf1=-\frac r2\mathbf1.
\tag{14}
\]
Neither (13) nor (14) may be obtained by first reducing the individual integral pairs. Their scalar pairings lie in \(3R\), but their prescribed original dual coefficients restore the contact.

There is a second exact source contact. Let \(L_a=pa_1p|_P\) for a primary input and set
\[
\mathcal J_P=\sum_i L_{p_i}L_{p^i}.
\]
For \(\eta_a=a_2|_P\), define the full intermediate-current return
\[
\mathcal N_P
=\sum_i\bigl(\eta_{p_i}^\dagger\eta_{p^i}
+\eta_{p^i}^\dagger\eta_{p_i}\bigr).
\]
Using the original current inverse Gram,
\[
\boxed{
\mathcal N_P=-2C_1|_P,\qquad
pQ_2p=\mathcal J_P+\frac1{3n}I_P-\frac12C_1|_P.
}
\tag{15}
\]
For the first formula, \(\eta_a^\dagger v=-v_0a\) and
\(B(v,\eta_ax)=B(a,v_0x)\). Completeness of the full primary dual basis then recouples the return to the current Casimir. For the second, split the intermediate \(V_2\) into the three spaces in (5). The stress intermediate is \(I/(3n)\), and the descendant intermediate is \(\mathcal N_P/4\). Both are part of the actual source.

The [filtered lift](layer-filtered-primary-lift.md#original-dual-coefficient) gives their sector form. If
\[
P_R=\bigoplus_{s\ge e}P_s,\qquad B|_{P_s}=\pi^sG_s,
\qquad \mathfrak c_P=\sum_s\pi^{-s}c_s,
\]
then \(R_{2,s}|_{P_R}=\pi^sE_s\). The original \(\pi^{-s}\) coefficient restores \(E_s\), and the finite sum restores (13). For a cutoff \(d\), the current return is
\[
\mathcal N_{\le d}
=-2\sum_j(v_j)_0E_{\le d}(v^j)_0.
\tag{16}
\]
The deeper tail has \(E_{>d}\) in the middle. No primary depth sector is assumed current-stable.

The actual finite cyclic comparison in the [global primary return](global-primary-cyclic-euler-return.md) also gives, with \(t_h=\operatorname{Tr}_{V_h}o(g_P)\) and \(d_h=\dim V_h\),
\[
\operatorname{Tr}_{V_n}R_{2,P}
=\sum_{j=1}^{\lfloor n/2\rfloor}(2t_{n-2j}+r d_{n-2j}).
\]
Since \(t_n=rD/6\), equation (12) has the complete critical trace
\[
\boxed{
\operatorname{Tr}_{V_n}Q_n
=\operatorname{Tr}_{V_n}K_P
+\sum_{j=1}^{\lfloor n/2\rfloor}(2t_{n-2j}+r d_{n-2j})
+\frac{2rD}{3}.
}
\tag{17}
\]
The lower returns and the original scalar normalization both remain.

## Complete lifted critical relation

Use the actual characteristic-zero copy projection \(\Pi\) from the filtered-lift note, and put \(B_-=L_{-2}^3/3\). It includes the primary and conformal intermediate copies in old grade eight; the input source remains primary. For primary \(a,b\), define
\[
\Lambda_a=(1-\Pi)a_1B_-p,\qquad
\zeta_a=a_3B_-p,\qquad \eta_a=a_2p,
\]
\[
\mathcal E_{ab}
=\tfrac12(\Lambda_a^\dagger\Lambda_b+\Lambda_b^\dagger\Lambda_a),
\qquad
\mathcal Z_{ab}=\zeta_a^\dagger\zeta_b+\zeta_b^\dagger\zeta_a.
\]
A subscript \(P\) on these bilinear kernels means contraction against the complete original \(\mathfrak c_P\).

For clarity, denote the scalar called \(g\) in that note by \(c_0\) here:
\[
c_0=G_{22},\qquad j_0=J_{22},\qquad
m_0=(JG^{-1}J)_{22}.
\]
The matrices \(G,J,G_\omega\) and the scalar \(\beta\) are the explicit original Gram and compression coefficients in equations (8)–(14), (21) of that note. Their inversions are by units at three. Define
\[
a_n=384(n+1)(3n+4),\qquad
b_n=\frac{m_0-c_0}{3n}+2\beta,\qquad
\sigma_n=a_n r+b_n.
\]
These are evaluated rational three-local scalars, and
\[
a_n\in3R,\qquad
c_0-m_0,\ j_0-c_0\in3R,\qquad
\bar\sigma_n=\frac{2(n+1)}n.
\tag{18}
\]

At the final depth cutoff, the exact Gram lift rearranges to the operator identity
\[
\boxed{
\begin{aligned}
\mathcal A_P:={}&\mathcal E_P-\tfrac12\mathcal Z_P
-\tfrac{m_0}{4}\mathcal N_P
-(c_0-m_0)pQ_2p\\
&-(j_0-c_0)po(g_P)p
=\sigma_n I_P.
\end{aligned}}
\tag{19}
\]
This is an equality before reduction, with every original primary dual coefficient. Inserting (15) replaces the displayed current term by \(m_0C_1|_P/2\); it does not make that term zero.

In particular (19) gives the actual state-tensor identity
\[
\boxed{(\mathcal A_P\otimes1)\mathfrak c_P
=\sigma_n\mathfrak c_P.}
\tag{20}
\]
Apply the same two zero-mode operation and close the unchanged outer \(\Omega_n\). Equations (9)–(10) give the complete critical trace relation
\[
\boxed{
\begin{aligned}
\sigma_n\operatorname{Tr}_{V_n}Q_n
={}&\operatorname{Tr}_{V_n}\mathsf Q_n(\mathcal E_P)
-\tfrac12\operatorname{Tr}_{V_n}\mathsf Q_n(\mathcal Z_P)\\
&-\tfrac{m_0}{4}\operatorname{Tr}_{V_n}\mathsf Q_n(\mathcal N_P)\\
&-(c_0-m_0)\operatorname{Tr}_{V_n}\mathsf Q_n(pQ_2p)\\
&-(j_0-c_0)\operatorname{Tr}_{V_n}\mathsf Q_n(po(g_P)p).
\end{aligned}}
\tag{21}
\]
This is a full primary-source comparison at the original normalization. Every term on the right keeps the inner original source used to construct its operator, the outer primary dual used in \(\mathsf Q_n\), and the original critical dual used to take the trace. Their contact contractions in (13), (15), and (19) account for the simpler source on the left.

For \(n\equiv1\pmod3\), \(\sigma_n\) is a unit, so (20) is an actual expression for the full primary tensor in those retained returned tensors. For \(n\equiv2\), that unit extraction is unavailable. In neither case does (21) assert integrality of its terms.

## Depth of the actual critical insertion

Choose the orthogonal sectors above and define the integral matrix
\[
(Z_n)_{uv,ij}
=\operatorname{Tr}_{V_n}
\bigl((u_{u,i})_1(u_{v,j})_1\bigr).
\]
Equation (3), rather than an assumed lattice action, gives
\[
\boxed{(T_n)_{uv}=\pi^{-u}G_u^{-1}(Z_n)_{uv}.}
\tag{22}
\]
Thus for a full contracted sector operator
\(\Phi_P=\sum_s\pi^{-s}\Phi_s\),
\[
\boxed{
\operatorname{Tr}_{P}(T_n\Phi_P)
=\sum_{s,u,v}\pi^{-s-u}
\operatorname{Tr}\!\left(
G_u^{-1}(Z_n)_{uv}(\Phi_s)_{vu}
\right).
}
\tag{23}
\]
The off-depth blocks are part of the original source.

There is a concrete leading-pole detector. If \(P_R\ne0\), let \(m\) be its largest pairing depth. Then
\[
\boxed{
\begin{aligned}
\overline{\pi^m\operatorname{Tr}_{V_n}Q_n}
={}&\sum_{t\ge m}\sum_{i,j}
\overline{(G_m^{-1})_{ij}}\\
&\quad\cdot\operatorname{Tr}_{(G_t)_n}
\bigl((u_{m,i})_1(u_{m,j})_1\bigr).
\end{aligned}}
\tag{24}
\]
Indeed, only the depth-\(m\) source sector survives multiplication by \(\pi^m\) and reduction. Its states act by zero on outer layers of depth less than \(m\), so the original trace bridge gives the complete sum shown. This detector keeps the full critical module; it is not the rank of its old-weight-two source sector.

The exact lift gives \(\Delta_s\in3\operatorname{End}_R(P_R)\) for an integral sector kernel. But inserting it through (23) still leaves the coefficient
\[
3\pi^{-s-u}.
\tag{25}
\]
At \(s=u=e\), this is \(\varepsilon\pi^{-e}\). No general compensating \(\pi^u\) factor in the actual matrix \((Z_n)_{uv}\) has been proved. The normalized layer pairing \(\beta_u\) cannot supply that factor: it is a different insertion from the original two-point trace matrix.

This explains the remaining arithmetic gap in (21). The coefficients \(c_0-m_0\) and \(j_0-c_0\) have a factor three, but their prescribed inverse-Gram weighted traces can have poles. Reducing those scalar coefficients before the actual contraction would change the source. Finite telescoping restores the whole source and its tail; it does not cancel the costs in (23).

## Product coherence of the trace operator

The trace operator also gives an exact interface with the remaining multiplication defect. On the quasiprimary algebra let \(L_a(b)=a*b\), and write
\[
\Phi(a,b)=a_1\circ b_1-o(a*b).
\]
For quasiprimary \(a,b,c\), invariance of \(B\) and finite cyclicity give
\[
\boxed{
B([T_n,L_a]b,c)
=\operatorname{Tr}_{V_n}
\bigl(b_1\Phi(a,c)-\Phi(a,b)c_1\bigr).
}
\tag{26}
\]
The triple Jordan products cancel exactly. Thus the noninvariance of the critical two-point form under Griess multiplication is an actual product-return trace, not an unspecified failure of functoriality.

The [full primary product coherence](layer-primary-product-coherence.md) controls contracted versions of these terms by an associator trace and Jacobi-commutator Gram. It eliminates a complete quadratic multi-\(\Theta\) combination only together with its opposite-block passage; an actual lower-return square remains. Current invariance (8), and the current invariance of the fully contracted \(K_P\), remove external current commutator insertions. They do not remove the current-pair return in (15) or the off-depth terms in (23).

All state and mode products in this note retain the original critical Casimir and the literal integer identity
\[
D=\sum_{t\ge e}\dim(G_t)_n.
\]
Uninserted scalar character terms keep their low-depth contribution \(\ell(q^3)\). Neither an individual layer nor an individual inserted trace is assigned a modular law.

The concrete source identity is (20), and its full critical trace is (21). The restored vacuum and stress contacts are (13) and (15). The unresolved condition is an arithmetic bound or actual cancellation for the prescribed weighted returns in (23), sufficient for the original handle first trace. No vanishing of the critical Casimir or universal divisibility follows from the comparison alone.
