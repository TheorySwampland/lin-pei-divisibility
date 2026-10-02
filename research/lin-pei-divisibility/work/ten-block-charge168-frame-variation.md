# Frame invariance of the charge-168 odd residue

The remaining dimension-59 residue in the [ten-block reduction](ten-block-charge168-reduction.md) is invariant under independent isometries of the full fourteen-dimensional residual quadratic spaces of its nine active charge-sixteen blocks. The charge-eight coordinate map is held fixed. This result concerns the actual odd symbol, including its XOR pullback; it does not prove that the residue is zero.

The full exploration entry, the preceding [odd-symbol refinement](ten-block-charge168-odd-symbol.md), and the Markdown skill were read for this continuation. No finite quadratic-space isometry is asserted to lift to a VOA automorphism.

## Local variation

Use the actual residual coordinates of a charge-sixteen block, with

\[
q_R=e_1+e_2,\qquad
\mathcal X=e_2+te_1,\quad
\mathcal Y=e_4,\quad
\mathcal Z=e_8.
\]

These belong to the mod-two integral symbol algebra

\[
\mathscr R_{14}=\mathbb F_2[t,u_1,\ldots,u_{14}]
/(t^2,\ u_j^2-tu_j).
\]

Their reductions modulo \(t\) are

\[
x=\gamma_1(b_R),\qquad y=\gamma_2(b_R),\qquad z=\gamma_4(b_R),
\]

where \(b_R\) is the residual alternating form. The exact phase factorization proved in the preceding note is

\[
\widehat{(-1)^{q_R}}=(1+\mathcal X)(1+\mathcal Y)(1+\mathcal Z).
\tag{1}
\]

Let \(\tau\in O(R,q_R)\) be a full quadratic isometry, and let \(\Delta\) mean actual binary-linear pullback by \(\tau\), minus the original symbol. The even parts \(x,y,z\) are fixed. There is an exterior cubic \(a_3\) in the same fourteen-dimensional source such that

\[
\boxed{
\Delta\mathcal X=ta_3,\qquad
\Delta\mathcal Y=ta_3(1+x),\qquad
\Delta\mathcal Z=ta_3y(1+x).
}
\tag{2}
\]

Here and below a factor already multiplied by \(t\) may be treated in the ordinary exterior algebra.

For completeness, the XOR substitution of the primary reduction sends a source coordinate to \(L_j+tP_j\), with \(L_j\) linear and \(P_j\) quadratic. An even elementary symmetric polynomial of degree \(d\) can acquire odd terms only in degrees \(d-1\), from one repeated coordinate, and \(d+1\), from one \(P_j\). Thus the possible shapes are

\[
\Delta\mathcal X=t(a_1+a_3),\quad
\Delta\mathcal Y=t(b_3+b_5),\quad
\Delta\mathcal Z=t(c_7+c_9).
\]

The degree-one coefficient of \(\Delta\mathcal X\) on a basis vector \(e_j\) is \(q_R(\tau e_j)+q_R(e_j)=0\). Hence \(a_1=0\). Since \(\tau\) preserves the full phase (1), its first-order variation, divided by the invertible even phase \((1+x)(1+y)(1+z)\), gives

\[
a_3(1+x)+(b_3+b_5)(1+y)+(c_7+c_9)(1+z)=0.
\]

Successive exterior degrees \(3,5,7,9\) give \(b_3=a_3\), \(b_5=a_3x\), \(c_7=a_3y\), and \(c_9=a_3xy\). The remaining degrees are above fourteen. This proves (2). In particular,

\[
a_3\,yz=a_3\gamma_6(b_R)=0.
\tag{3}
\]

After an arbitrary actual binary-linear map into this residual space, \(ta_3\) pulls back as \(t\) times the ordinary exterior pullback of \(a_3\). Any additional odd term carries a second \(t\). Both (2) and (3) therefore remain valid on the actual support.

## Variation of the paired numerator

Fix a support \(K\) of dimension 59 in the ten-block reduction, and use its five-choice symmetrized numerator \(A=A_T+A_W\). In the formal square-zero algebra for the nine active blocks put

\[
g_a(i)=x_i^{a_0}y_i^{a_1}z_i^{a_2},
\qquad a=a_0+2a_1+4a_2,\quad 0\le a\le7,
\]

and give \(x_i,y_i,z_i\) weights \(1,2,4\), respectively. Let \(O_\lambda\) denote a full nine-slot orbit sum and let \(\Gamma_k\) be the degree-\(k\) divided-power addition polynomial. Its actual evaluation is \(\gamma_k(\sum_i b_i)\).

The weight-29 and weight-30 even components of \(\widehat A\) are

\[
P_{29}=T_{29}+\Gamma_5\beta_{24},
\qquad
P_{30}=T_{30}+\Gamma_5\beta_{25},
\]

\[
\begin{aligned}
T_{29}&=O_{(2^6,5,6^2)}+O_{(1,2^5,6^3)},&
T_{30}&=O_{(2^6,6^3)},\\
\beta_{24}&=O_{(0,1^4,5^4)},&
\beta_{25}&=O_{(0,1^4,5^3,6)}+O_{(0,1^3,2,5^4)}.
\end{aligned}
\tag{4}
\]

Distinguish the varied block as slot zero. Define derivations on its full local square-zero algebra by

\[
D_1=\partial_{x_0}+x_0\partial_{y_0}+x_0y_0\partial_{z_0},
\qquad
D_2=\partial_{y_0}+y_0\partial_{z_0}.
\tag{5}
\]

They satisfy \(D_1g_a=g_{a-1}\) for \(a\ge1\) and \(D_2g_a=g_{a-2}\) for \(a\ge2\), and vanish below those ranges. Equation (2) identifies the first-order change of any expression in \(\mathcal X_0,\mathcal Y_0,\mathcal Z_0\) with \(ta_3(D_1+D_2)\) applied to its even part. Products of two variations vanish by \(t^2=0\).

In this differentiation the charge-eight factor \(D_8=\widehat{32\delta_8}\) is held fixed. Only afterwards is its even part replaced by \(\Gamma_5\). Differentiating \(\Gamma_5\) itself would therefore be incorrect. Since \(D_1\) lowers weight by one and \(D_2\) by two, the degree-59 odd variation is

\[
\boxed{
\Delta\mu(A)_{59}=a_3R_{28},\qquad
R_{28}=D_1T_{29}+D_2T_{30}
+\Gamma_5(D_1\beta_{24}+D_2\beta_{25}).
}
\tag{6}
\]

Every variation in (6) already carries one \(t\) before its odd coefficient is extracted. Consequently neither coordinate-collision corrections, the odd part of \(D_8\), nor changes in another varied factor supply an omitted term.

## Distinguished-slot certificate

For a sorted eight-tuple \(\lambda\), write \(O_{a;\lambda}=g_a(0)O_\lambda(1,\ldots,8)\). By (3), it suffices to calculate \(R_{28}\) in the quotient by \(g_6(0)=y_0z_0\); the allowed distinguished exponents are then \(0,\ldots,5\). The derivatives in (6) must be taken before passing to this quotient. They do not descend to it: for example \(D_1g_6=g_5\).

The direct and charge-eight parts in this quotient are

\[
\begin{aligned}
D_1T_{29}+D_2T_{30}
={}&O_{1;(2^5,5,6^2)}
+O_{1;(1,2^4,6^3)}\\
&+O_{5;(2^6,5,6)}
+O_{5;(1,2^5,6^2)},\\
D_1\beta_{24}+D_2\beta_{25}
={}&O_{3;(0,1^3,2,5^3)}
+O_{3;(0,1^4,5^2,6)}.
\end{aligned}
\tag{7}
\]

The exact identity is

\[
\boxed{
R_{28}=\Gamma_6R_{22}+\Gamma_8S_{20}
\quad\pmod{g_6(0)}.
}
\tag{8}
\]

The [compact certificate data](ten-block-charge168-frame-variation.json) specifies \(R_{22}\) by five distinguished-slot orbit sums and \(S_{20}\) by twenty-five. Each record contains the distinguished exponent and the sorted eight remaining exponents; every coefficient is one. No discovery matrix is needed to interpret these polynomials.

Here is a complete finite coefficient criterion for (8). Fix an output tuple \((b_0;b_1,\ldots,b_8)\) with \(0\le b_0\le5\), sorted remaining entries in \(0,\ldots,7\), and total weight 28. For a source \(O_{a;\lambda}\), let \(m_j\) count the entries \(j\) in \(\lambda\). The coefficient of this fixed output monomial in \(\Gamma_kO_{a;\lambda}\), when the source weight is \(28-k\), is

\[
\mathbf1_{a\subseteq_{\rm bit}b_0}
[s_0^{m_0}\cdots s_7^{m_7}]
\prod_{\ell=1}^8
\left(\sum_{j\subseteq_{\rm bit}b_\ell}s_j\right).
\tag{9}
\]

Each admissible source exponent has a unique complementary exponent in \(\Gamma_k\). The weight difference fixes the sum of those complementary exponents. Thus (9) counts all decompositions of the fixed monomial without an orbit-size factor.

There are exactly 1,638 output orbits of weight 28 in this quotient. The [replay program](ten_block_charge168_frame_variation_check.py) checks (8) on every one using (9), with no elimination matrix. It also derives (7) by differentiating the complete source orbits before quotient reduction. The target has fourteen supported output orbits. The discovery matrix had 2,206 columns and rank 1,115; the saved thirty-term identity is the proof evidence.

## Consequence and limitation

On the actual support, \(\sum_i b_i\) is the pullback of the charge-eight alternating form. Its rank is at most ten, so \(\Gamma_6=\Gamma_8=0\). The quotient error in (8) is killed after multiplying by \(a_3\), by (3). Equations (6) and (8) therefore prove

\[
\boxed{\Delta\mu(A)_{59}=0.}
\tag{10}
\]

This holds for each active residual slot separately, and hence for independent full quadratic isometries in all nine slots. The previous degree-58 certificate gives

\[
\Phi_f=[X_1\cdots X_{59}]\mu(A),
\qquad
T_f+W_f\equiv2\Phi_f\pmod4.
\]

Thus the remaining scalar \(\Phi_f\) and the corresponding correction modulo four are unchanged by those finite residual isometries. The charge-eight map and the actual quadratic refinement are retained throughout. Polar isometries alone are insufficient for the derivation of (2).

This invariance does not imply that \(\Phi_f=0\), and no algebraic symplectic invariant theorem is invoked. The full \(U_8\otimes U_{16}^{10}\) divisibility case remains open.

## Verification

Run the companion program from the repository root:

    uv run research/lin-pei-divisibility/work/ten_block_charge168_frame_variation_check.py

The local variation lemma, exhaustive source-degree shapes, actual pullback, and fixed charge-eight factor were independently passed by the u16_pair_review agent and its separate source-shape reader. The author independently replayed all 1,638 certificate coefficients with ordinary integer assignment counts, separately from the discovery calculation. The u16_pair_review and reed_muller_review agents then independently passed the complete saved note and checker. A separate coefficient reader used grouped Frobenius/Lucas multiplication, without importing the saved labeled-slot recursion, and passed all 1,638 coefficients. The four saved checks pass. Every review retained the full quadratic-isometry hypothesis and the unresolved scalar value.
