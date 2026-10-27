# Filtered primary source lift

Author derivation, 2026-10-27, from synchronized commit \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) was reread in full with the current next step. This note lifts the [layer Gram identity](layer-fused-copy-coherence.md#full-divided-gram-return) to actual characteristic-zero maps and compares its source with the full ordinary-primary inverse Gram in the [handle coordinate relation](global-full-handle-coordinate.md). The stress input has already been subtracted. Its intermediate copy and the current return are retained.

There is an integral orthogonal projection lifting both layer copies, with an explicit exact Gram defect. The original inverse-Gram coefficients restore contact projections that vanished on individual layers before normalization. Summing the actual depth sectors recovers the complete source, with an exact finite tail. This constructs a source comparison, but it does not establish integrality after insertion of the original critical two-point operator.

## Original dual coefficient

Work over the supplied DVR \(R\), with fraction field \(K\), uniformizer \(\pi\), \(3=\varepsilon\pi^e\), \(c=24n\), and \(3\nmid nD\), where \(D=\dim V_n\). Put \(\kappa=12n\). The inherited depth statement \(M_2\subseteq F^e\) makes the orthogonal projections
\[
p_\omega(x)=\frac{B(\omega,x)}{\kappa}\omega,\qquad
p=1-\tfrac12L_{-1}L_1-p_\omega
\tag{1}
\]
integral on \(M_2\). Their images are the conformal line and the ordinary-primary lattice
\[
P_R=pM_2=M_2\cap\ker L_1\cap\ker L_2.
\]
The full quasiprimary lattice is \(P_R\perp R\omega\). No current space has been assumed zero.

Choose an actual orthogonal elementary-divisor decomposition
\[
P_R=\bigoplus_{s\ge e}P_s,\qquad
B|_{P_s}=\pi^s G_s,
\tag{2}
\]
where \(G_s\) is unimodular and only finitely many \(P_s\) are nonzero. Write \(u_{s,i}\) for the chosen basis and \(r_s=\operatorname{rank}P_s\). Define
\[
c_s=\sum_{i,j}(G_s^{-1})_{ij}u_{s,i}\otimes u_{s,j},
\qquad E_s:P_R\longrightarrow P_s.
\]
Then the prescribed full primary coevaluation is literally
\[
\boxed{\mathfrak c_P=\sum_s\pi^{-s}c_s.}
\tag{3}
\]
Every unit coefficient in \(G_s^{-1}\) remains. Reduction of \(c_s\) is the coevaluation for the normalized form
\(\beta_s=\overline{\pi^{-s}B}\) on the corresponding actual layer. It is not the reduction of \(\pi^{-s}c_s\).

The first contact comparison is exact. Let
\[
\mathsf R_{2,s}
=\sum_{i,j}(G_s^{-1})_{ij}(u_{s,i})_{-1}(u_{s,j})_3.
\]
For \(x\in P_R\), the rightmost mode is the actual vacuum evaluation \(B(u_{s,j},x)\mathbf1\). Hence
\[
\boxed{
\mathsf R_{2,s}|_{P_R}=\pi^sE_s,\qquad
\sum_s\pi^{-s}\mathsf R_{2,s}|_{P_R}=I_{P_R}.
}
\tag{4}
\]
Thus the return through the vacuum, which was zero on each positive layer before dual normalization, becomes the identity after restoring the original duals.

For a depth cutoff \(d\), put
\[
\mathfrak c_{\le d}=\sum_{s\le d}\pi^{-s}c_s,\qquad
E_{\le d}=\sum_{s\le d}E_s,\qquad r_{\le d}=\sum_{s\le d}r_s.
\tag{5}
\]
The omitted tensor and its contact are exactly
\[
\mathfrak c_{>d}=\sum_{s>d}\pi^{-s}c_s,\qquad
\mathsf R_2(\mathfrak c_{>d})|_{P_R}=E_{>d}=I-E_{\le d}.
\tag{6}
\]
This is a filtered comparison of actual source tensors and maps, not a replacement of their coefficients by layer dimensions.

## Actual copy projection

Set
\[
T=L_{-1},\quad E=L_1,\quad U=L_2,\quad F=L_{-2},
\qquad B_\pm=L_{\pm2}^3/3.
\]
On the original primary source define
\[
r=TL_{-5}|_{P_R},\qquad b=B_-|_{P_R},\qquad I_P=(r,b).
\tag{7}
\]
Here \(I_P:P_R\oplus P_R\to M_8\). Direct Virasoro commutation gives
\[
I_P^\dagger I_P=G\otimes I_{P_R},
\]
\[
\boxed{
G=
\begin{pmatrix}
7680n+856&768n+652\\
768n+652&128(n+1)(3n+2)(3n+4)
\end{pmatrix}.
}
\tag{8}
\]
The reduction is
\[
\bar G=
\begin{pmatrix}1&1\\1&n+1\end{pmatrix},\qquad
\det\bar G=n.
\]
Thus \(G^{-1}\) is integral. This remains true when \(n\equiv2\), where the second diagonal entry itself is not a unit. No inversion of that entry is used.

The conformal intermediate copy must also be retained. Define \(I_\omega=(TL_{-5},B_-)|_{R\omega}\), with adjoint obtained by the actual projection \(p_\omega\). Its relative Gram is
\[
\boxed{
G_\omega=
\begin{pmatrix}
7680n+856&3072n+652\\
3072n+652&512(n+1)(3n+1)(3n+2)
\end{pmatrix},
\qquad I_\omega^\dagger I_\omega=G_\omega\otimes I_{R\omega}.
}
\tag{9}
\]
Again \(\det\bar G_\omega=n\), so its inverse is integral. The primary and conformal copy spaces are orthogonal: returning any Virasoro word between them gives a pairing of a primary state with the conformal line.

Consequently
\[
\boxed{
\Pi=I_PG^{-1}I_P^\dagger+
I_\omega G_\omega^{-1}I_\omega^\dagger
}
\tag{10}
\]
is an actual integral self-adjoint idempotent on \(M_8\). Its reduction is the complete two-copy projection in the layer Gram identity. Indeed, modulo three, \(b-r\) is the Steinberg copy, while \(r\) is the regular copy; changing from \((r,b)\) to \((r,b-r)\) diagonalizes (8) to multipliers \(1,n\). The conformal summand appears only at exact depth \(e\); on deeper layers it acts by zero. The input source in (3) remains primary throughout.

For example, the entries in (8) can be obtained from
\[
L_5ETL_{-5}= (7680n+856)I,\qquad
L_5EB_-=(768n+652)I
\]
on a primary weight-two vector, and
\[
B_+B_-=128(n+1)(3n+2)(3n+4)I.
\]
Equation (9) uses \(\omega=F\mathbf1\) before taking its relative norm; it does not replace \(\omega\) by a highest-weight vector.

## Exact one-insertion compression

Let \(a\in P_R\), \(A=a_1\), and \(L_a=pa_1p|_{P_R}\). The primary field relation
\([L_m,a_{r+1}]=(m-r)a_{m+r+1}\) gives
\[
\boxed{
I_P^\dagger A I_P=J\otimes L_a,\qquad
J=
\begin{pmatrix}
8160n+3424&768n+2608\\
768n+2608&1152n^3+5760n^2+8704n+4096
\end{pmatrix}.
}
\tag{11}
\]
In particular,
\[
J=G+3H_*,\qquad
H_*=
\begin{pmatrix}
8(20n+107)&652\\
652&256(n+1)(3n+4)
\end{pmatrix}.
\tag{12}
\]
The exact compression is therefore not obtained by substituting the layer coefficient \(1\).

Write
\[
g=G_{22},\qquad j=J_{22},\qquad
m=(JG^{-1}J)_{22}.
\tag{13}
\]
The conformal-primary cross compression in the second source column is
\[
I_\omega^\dagger A\,b\,x
=\frac{B(a,x)}{\kappa}
\begin{pmatrix}15360n+5216\\8g\end{pmatrix}\omega
\qquad(x\in P_R).
\]
Put
\[
v=\begin{pmatrix}15360n+5216\\8g\end{pmatrix},
\qquad \gamma=v^{\!T}G_\omega^{-1}v.
\tag{14}
\]
The factor \(B(a,x)/\kappa\) is integral under the stated depth assumption. It has not been set to zero.

For primary \(a,b\), define
\[
J_{ab}=L_a\circ L_b,\qquad
R_{ab}=a\otimes B(b,-)+b\otimes B(a,-),
\]
\[
\Lambda_a=(1-\Pi)a_1B_-p,\qquad
\zeta_a=a_3B_-p,\qquad \eta_a=a_2p,
\]
\[
\begin{aligned}
\mathcal E_{ab}&=\tfrac12(\Lambda_a^\dagger\Lambda_b+
\Lambda_b^\dagger\Lambda_a),\\
Z_{ab}&=\zeta_a^\dagger\zeta_b+\zeta_b^\dagger\zeta_a,\\
N_{ab}&=\eta_a^\dagger\eta_b+\eta_b^\dagger\eta_a.
\end{aligned}
\tag{15}
\]
All three target spaces are the actual grade-eight complement, grade six, and grade one, respectively. Equations (10)–(14) give
\[
\boxed{
pB_+(a_1\circ b_1)B_-p
=mJ_{ab}+\frac{\gamma}{2\kappa}R_{ab}+\mathcal E_{ab}.
}
\tag{16}
\]
The conformal-copy contribution in (16) is an intermediate return of primary inputs.

There is also an exact source decomposition:
\[
\boxed{
p(a_1\circ b_1)p
=J_{ab}+\tfrac14N_{ab}+\frac2\kappa R_{ab}.
}
\tag{17}
\]
The factor \(1/4\) comes from the actual current-descendant projector \(TE/2\). The stress intermediate follows from \(a_1\omega=2a\) and \(p_\omega b_1x=2B(b,x)\omega/\kappa\). Reducing either intermediate prematurely would change (17).

## Exact Gram defect

Let
\[
s=a*b=\tfrac12(a_1b+b_1a),\qquad \mu=B(a,b),\qquad
s^P=s-\frac{\mu}{6n}\omega.
\tag{18}
\]
This is the actual integral primary projection of \(s\), since \(\mu\in3R\). The complete divided invariant for primary inputs is
\[
K_{ab}=a_1\circ b_1-o(s)-\tfrac12D_{2,ab}-\tfrac\mu2I,
\qquad D_{2,ab}=a_{-1}b_3+b_{-1}a_3.
\tag{19}
\]
On the source, \(D_{2,ab}=R_{ab}\). On the returned source,
\(pB_+D_{2,ab}B_-p=Z_{ab}\).

Because \(K_{ab}\) commutes with the supplied \(B_\pm\), the scalar \(-\mu/2\) in (19) cancels only after the two exact returns have been compared. The remaining fused-state compression is
\[
pB_+o(s)B_-p-g\,po(s)p
=(j-g)L_{s^P}+\frac{\mu g}{n}I.
\tag{20}
\]
This retains the scalar introduced by the primary projection in (18).

Define
\[
\beta=\frac{4g-\gamma}{2\kappa}-\frac g2.
\tag{21}
\]
Combining (16)–(20) gives the exact lift of the reduced Gram identity:
\[
\boxed{
\begin{aligned}
\Delta_{ab}
&:=\mathcal E_{ab}+Z_{ab}-(n+1)N_{ab}\\
&=\tfrac32Z_{ab}+(g-m)J_{ab}
+\left(\tfrac g4-(n+1)\right)N_{ab}\\
&\quad +(j-g)L_{s^P}
+\frac{\mu g}{n}I+\beta R_{ab}.
\end{aligned}
}
\tag{22}
\]
No pairing sector has yet been contracted.

Every term on the right has an actual factor three as an integral operator. From (12),
\[
m-g=6(H_*)_{22}+9(H_*G^{-1}H_*)_{22},\qquad
j-g=3(H_*)_{22},
\]
and \(g/4-(n+1)\in3\mathbb Z_{(3)}\subseteq3R\). In (21), cancellation of its displayed factor-three denominator is exact. Expanding the two-by-two expression gives an evaluated rational scalar \(\beta(n)\in\mathbb Z_{(3)}\): its remaining denominator is a unit at three for every integer \(n\) prime to three. Its ordinary mod-three residue is
\[
\beta(n)\bmod3=\frac{n^2-1}{n}=0.
\tag{23}
\]
Here the integer \(n\) reduces to \(1\) or \(2\). Thus \(\beta\in3\mathbb Z_{(3)}\subseteq3R\), including when \(R\) is ramified. This uses the rational scalar calculation, rather than inferring a factor three from vanishing only modulo \(\pi\). Since \(\mu\in3R\) and \(s^P\) is integral,
\[
\boxed{\Delta_{ab}\in3\operatorname{End}_R(P_R).}
\tag{24}
\]
This is stronger than vanishing only on the associated pairing layers. It is still a statement for integral paired inputs, before the prescribed inverse-Gram coefficients.

For traceability, (8), (9), (11), and (14) can be derived by commuting positive Virasoro modes through a single primary insertion and then through its negative-mode descendant. At the final primary-primary matrix coefficient only \(a_1\) remains. At the conformal-primary coefficient, write the conformal bra as the vacuum bra followed by \(L_2\); only the scalar coefficient of \(a_3\) remains. These finite recurrences retain the central charge \(24n\) and produce the displayed polynomials directly.

## Full source and current return

For any symmetric bilinear kernel \(\Phi_{ab}\), write
\[
\Phi_s=\sum_{i,j}(G_s^{-1})_{ij}\Phi_{u_{s,i},u_{s,j}},
\qquad
\Phi_{\le d}=\sum_{s\le d}\pi^{-s}\Phi_s,
\qquad
\Phi_P=\sum_s\pi^{-s}\Phi_s.
\tag{25}
\]
In particular \(\mu_s=\pi^s r_s\) and \(R_s=2\pi^sE_s\). Contracting (22) with the actual partial source gives
\[
\boxed{
\begin{aligned}
\Delta_{\le d}
={}&\tfrac32Z_{\le d}+(g-m)J_{\le d}
+\left(\tfrac g4-(n+1)\right)N_{\le d}
+(j-g)S_{\le d}\\
&+\frac{g r_{\le d}}nI+2\beta E_{\le d},
\end{aligned}
}
\tag{26}
\]
where \(S_{\le d}=L_{s^P(\mathfrak c_{\le d})}\). The contact terms in the second line are the normalized sum of the literal vacuum returns, not a dimension substitute for the first line.

There is a complete current recoupling. Choose original \(B\)-dual current bases \(v_i,v^i\), retaining their inverse-Gram coefficients. For a primary \(a\),
\[
\eta_a^\dagger v=-v_0a,\qquad
B(v,\eta_ax)=B(a,v_0x).
\]
Current zero modes preserve the ordinary-primary space. Completeness only in the retained primary sectors gives
\[
\boxed{
N_{\le d}
=-2\sum_i(v_i)_0E_{\le d}(v^i)_0\big|_{P_K}.
}
\tag{27}
\]
No commutation of \(E_{\le d}\) with a current is assumed. The exact omitted return is
\[
N_{>d}=-2\sum_i(v_i)_0E_{>d}(v^i)_0.
\]
At the final cutoff,
\[
\boxed{N_P=-2C_1|_{P_K},\qquad
C_1=\sum_i(v_i)_0(v^i)_0.}
\tag{28}
\]
This recovers the full original current inverse-Gram operator. It does not assert its integrality.

Let \(Q_2(\mathfrak c_{\le d})=\sum_{\mathfrak c_{\le d}}a_1b_1|_{V_2}\) be the corresponding partial primary handle. Equation (17) gives another actual filtered comparison:
\[
\boxed{
J_{\le d}
=pQ_2(\mathfrak c_{\le d})p-\tfrac14N_{\le d}
-\frac1{3n}E_{\le d}.
}
\tag{29}
\]
Its scalar-looking term is a retained contact projector. It becomes \(I/(3n)\) only after every primary sector has been restored.

Put \(s_{\le d}=s(\mathfrak c_{\le d})\), the full quasiprimary fused state. Then
\[
S_{\le d}=po(s_{\le d})p-\frac{r_{\le d}}{3n}I.
\tag{30}
\]
Substitute (29)–(30) in (26). Define the integral scalars
\[
a_n=\frac{4g-j}{3n}=384(n+1)(3n+4),\qquad
b_n=\frac{m-g}{3n}+2\beta.
\tag{31}
\]
Their normalization is explicit:
\[
a_n\in3\mathbb Z\subseteq3R,\qquad
b_n=\frac{2(H_*)_{22}+3(H_*G^{-1}H_*)_{22}}n+2\beta,
\qquad
\bar b_n=\frac{2(n+1)}n.
\tag{32}
\]
The complete filtered source identity is
\[
\boxed{
\begin{aligned}
&\Delta_{\le d}-\tfrac32Z_{\le d}
-(g-m)pQ_2(\mathfrak c_{\le d})p\\
&\quad-\left(\tfrac m4-(n+1)\right)N_{\le d}
-(j-g)po(s_{\le d})p\\
&\hspace{5em}=a_n r_{\le d}I+b_nE_{\le d}.
\end{aligned}
}
\tag{33}
\]
The apparent unit part of \(gr_{\le d}/n\) in (26) cancels against the actual primary projection in (30). The further term from (29) is retained in \(b_n\). Neither cancellation can be obtained by first reducing the scalar pairings to zero.

## Finite telescoping and the critical source

Every term in (33) is linear in the actual coevaluation. The difference between two successive cutoffs is exactly the same identity for their intervening sector tensors. The exact remaining error after cutoff \(d\), expressed on the contact side, is
\[
\boxed{a_n r_{>d}I+b_nE_{>d}.}
\tag{34}
\]
On the returned-map side it is the corresponding full combination of
\(\Delta_{>d},Z_{>d},Q_2(\mathfrak c_{>d}),N_{>d},o(s_{>d})\), with the coefficients in (33). Thus finite telescoping does recover the complete source when all sectors are included; it does not remove the tail at an earlier cutoff.

For \(r_P=\dim P_K=\sum_s r_s\), the final contact is
\[
\boxed{\sigma_n I,\qquad
\sigma_n=a_n r_P+b_n,\qquad
\bar\sigma_n=\frac{2(n+1)}n.}
\tag{35}
\]
The coefficient is a unit when \(n\equiv1\), and is zero modulo three when \(n\equiv2\). This is a source coefficient, not the desired divisibility conclusion.

To apply (33) to the prescribed critical source, use the actual operator from the [critical primary comparison](layer-critical-primary-source.md):
\[
B(T_n a,b)=\operatorname{Tr}_{V_n}(a_1b_1)
\qquad(a,b\in P_K).
\tag{36}
\]
It is constructed from the original \(V_n\) coevaluation. In particular,
\[
\operatorname{Tr}_{P_K}T_n=\operatorname{Tr}_{V_n}Q_n.
\tag{37}
\]
The latter \(Q_n\) is the complete ordinary-primary inverse-Gram return in the handle coordinate note. Applying the fraction-field trace \(\operatorname{Tr}_{P_K}(T_n\,\cdot)\) to (33) therefore gives an exact original-source relation. At the final cutoff its right side is
\[
\boxed{\sigma_n\,\operatorname{Tr}_{V_n}Q_n.}
\tag{38}
\]
At a partial cutoff the exact missing contact trace is
\[
a_n r_{>d}\operatorname{Tr}_{V_n}Q_n
+b_n\operatorname{Tr}_{P_K}(T_nE_{>d}).
\tag{39}
\]
This is an actual original-primary tail, not the trace of an unspecified abstract layer.

The arithmetic cost remains visible. Let
\[
(Z_n)_{uv,ij}
=\operatorname{Tr}_{V_n}\bigl((u_{u,i})_1(u_{v,j})_1\bigr).
\]
These entries are integral, but the corresponding block of \(T_n\) is
\[
(T_n)_{uv}=\pi^{-u}G_u^{-1}(Z_n)_{uv}.
\tag{40}
\]
It is not known to preserve \(P_R\). For any contracted integral sector operator \(\Phi_s\), the complete weighted comparison is consequently
\[
\boxed{
\operatorname{Tr}_{P_K}(T_n\Phi_P)
=\sum_{s,u,v}\pi^{-s-u}
\operatorname{Tr}\left(G_u^{-1}(Z_n)_{uv}(\Phi_s)_{vu}\right).
}
\tag{41}
\]
All original unit coefficients, deeper sectors, and off-depth blocks \(u\ne v\) remain.

This also distinguishes the normalized pairing from an actual critical insertion. With no insertion, contracting a returned diagonal block against a second original primary dual gives
\[
\pi^{-s-t}\sum_{i,j}(G_t^{-1})_{ij}
B(\Phi_su_{t,i},u_{t,j})
=\pi^{-s}\operatorname{Tr}_{P_t}(\Phi_s)_{tt}.
\tag{42}
\]
The \(\pi^t\) in the original pairing cancels one inverse factor only at this actual trace step. In (41), the block \((Z_n)_{uv}\) has no proved corresponding \(\pi^u\) factor. The normalized layer form \(\beta_u\) does not supply one.

In particular (24) yields \(\Delta_s=3F_s\) with \(F_s\) integral, but (41) still has coefficients
\(3\pi^{-s-u}\). Already at \(s=u=e\), their normalization is
\(\varepsilon\pi^{-e}\), before any additional valuation of the actual critical matrix is proved. Deeper sectors and off-depth passages cannot be discarded. The finite telescoping (33)–(39) therefore constructs the comparison without proving its arithmetic integrality.

## Scope

The achieved results are the literal sector contact (4), the actual unit-Gram lift (10), its exact defect (22), the filtered current and handle recouplings (27)–(29), and the complete source identity (33) with exact tail (34), (39). The original critical coevaluation enters only through (36), (40)–(41); it has not been replaced by a layer rank or by an endomorphism assumed integral.

The original critical Casimir \(\kappa_n\), integer rank \(D\), and all current contributions remain as in the linked comparisons. The source rank \(r_P\) and the sector ranks \(r_s\) refer only to the primary weight-two source and are not substitutes for \(D\). Scalar original-character terms retain their low-depth contribution \(\ell(q^3)\) before any divided normalization. No layer modularity, positive form, vanishing of an outgoing return, or new source denominator bound is asserted.

The new polynomial Gram and compression coefficients were obtained by exact finite Virasoro commutation, including the nonprimary conformal bra. Exact symbolic checks of those coefficients, the contact normalizations, and their ordinary mod-three residues passed. These are calculations of the new lift. No unchanged Ward audit or VOA-family divisibility scan was performed.
