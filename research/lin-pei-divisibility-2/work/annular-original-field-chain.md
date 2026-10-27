# Annular original-field chain

Author derivation, batch 45 from synchronized commit \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) and current next step were read in full. The [actual translation carrier](annular-translation-sewing.md) is an accepted input. This note controls original field insertions on that carrier, rather than replacing those insertions by transported selected matrices.

Every finite word of homogeneous zero modes has a finite binomial return with its complete raised-state source. An explicit convergent relative Hochschild chain compares its actual annular insertion to that finite return. The chain uses the original selected object as one of its two objects; closing it uses the original coevaluation once. Applied to the full ordinary-primary handle, the return has exactly three original-source terms. Its normal-order correction has a separate four-channel Gram formula with the vacuum return retained.

These are characteristic-zero actual-source identities, with the stated integral damping bounds. They do not identify a pairing-layer dual with the original inverse Gram, and they do not establish the remaining arithmetic cancellation.

## Original selected carrier

Let \(R\) be the supplied characteristic-zero DVR at two or three, \(K\) its fraction field, and \(M\) the full-coordinate model. Keep the original invariant pairing \(B\), selected grade \(P=M_n\) of positive rank, and actual completed word-state space \(E\). Use the accepted maps

\[
I_m=D^{[m]}|_P,\qquad
T_m=P_nL_1^{[m]},\qquad
K_m=T_mI_m,\qquad D=L_{-1}.
\tag{1}
\]

Here \(I_0\) is inclusion and \(T_0\) is the selected grading projection. Every \(K_m\) is invertible over \(K\), and

\[
T_mI_l=\delta_{ml}K_m.
\tag{2}
\]

Fix a rational damping constant \(t\), with \(0<t<1\), sufficiently divisible at the relevant prime that

\[
t^mK_m^{-1}\in R[K_1]\qquad(m\geq1).
\tag{3}
\]

The preceding note gives an explicit uniform bound using the distinct eigenvalues \((a+1)(2n-a)\) of \(K_1=L_1D|_P\). The coefficients in (3) are coefficients of actual mode polynomials. Put \(q=t\eta\), where \(\eta\) may be a formal parameter or a complex parameter with \(|\eta|\leq1\). Integral assertions below are over \(R[[\eta]]\); analytic sums converge for \(|q|<1\).

For a specified selected endomorphism \(A\), retain its original field-word presentation and define

\[
\Phi_q(A)=\sum_{m\geq0}q^mI_mAK_m^{-1}T_m.
\tag{4}
\]

The fixed word-source construction proves nuclearity and the exact sewing law \(\Phi_q(A)\Phi_r(B)=\Phi_{qr}(AB)\). These results are used without another audit.

## A higher-state contraction

For \(m\geq j\geq0\), the following identity holds on \(V_{n+j}\):

\[
\boxed{
K_m^{-1}P_nL_1^{[m]}D^{[m-j]}
=\binom mjK_j^{-1}P_nL_1^{[j]}.
}
\tag{5}
\]

On the image \(I_jP_K\), the divided-power identity gives \(D^{[m-j]}I_j=\binom mj I_m\), so both sides of (5), followed by \(I_j\), equal \(\binom mj I_P\). Its orthogonal complement in \(V_{n+j}\) consists of positive-energy \(\mathfrak{sl}_2\) strings whose lowest weights exceed \(n\). They have fewer than \(j\) descendants there. The right side kills them; after \(D^{[m-j]}\), they still have fewer than \(m\) descendants, so the left side kills them too. This proves (5) without positivity or an integral primitive decomposition.

The higher-grade annihilation map \(T_j\) and its correction \(K_j^{-1}\) are actual parts of (5). They have not been replaced by the identity.

## Finite original zero-mode word

Let

\[
X=o(a_1)\cdots o(a_r)
=(a_1)_{k_1}\cdots(a_r)_{k_r},
\qquad k_i=\operatorname{wt}(a_i)-1\geq0.
\tag{6}
\]

Vacuum factors may be retained as identities. Finite inhomogeneous labels are treated by their original homogeneous components. Keep the order in (6), and define

\[
X^{\langle j\rangle}
=\sum_{\substack{j_1+\cdots+j_r=j\\0\leq j_i\leq k_i}}
\left(\prod_i\binom{k_i}{j_i}\right)
(a_1)_{k_1-j_1}\cdots(a_r)_{k_r-j_r}.
\tag{7}
\]

Then \(X^{\langle0\rangle}=X\), \(X^{\langle j\rangle}\) maps \(V_n\) to \(V_{n+j}\), and it vanishes for \(j>L:=\sum_i k_i\). Iterating the actual translation commutator gives

\[
XD^{[m]}
=\sum_{j=0}^{\min(m,L)}
D^{[m-j]}X^{\langle j\rangle}.
\tag{8}
\]

Equivalently, \(X^{\langle j\rangle}\) is the divided \(j\)-th power of the derivation \(X\mapsto[X,D]\). Formula (7) shows its integral coefficients before any selected matrix is taken.

Set

\[
\Theta_j(X)=K_j^{-1}T_jX^{\langle j\rangle}|_P.
\tag{9}
\]

Equations (5) and (8) give the complete returned matrix

\[
\boxed{
K_m^{-1}T_mXI_m
=\sum_{j=0}^{L}\binom mj\Theta_j(X).
}
\tag{10}
\]

Use \(\binom mj=0\) for \(j>m\). Thus the original insertion, returned through the actual translated source, is a finite matrix polynomial in the translation level. Every raised state \(X^{\langle j\rangle}P\) remains.

The actual nuclear trace is consequently

\[
\boxed{
\operatorname{Tr}\bigl(X\Phi_q(A)\bigr)
=\sum_{j=0}^{L}
\frac{q^j}{(1-q)^{j+1}}
\operatorname{Tr}_P\bigl(\Theta_j(X)A\bigr).
}
\tag{11}
\]

Absolute convergence follows from the established word estimates. The geometric binomial sum is \(\sum_{m\geq j}\binom mjq^m=q^j/(1-q)^{j+1}\). The \(j=0\) term is the original selected product \(X|_P A\); each higher term is an actual extra contraction. Damping controls \(q^jK_j^{-1}\), not the original coevaluation.

## Actual relative cyclic chain

Use the two actual objects \(E\) and \(P\), with their given inclusion, selected projection and field maps. In their block operator algebra, an arrow \(x:P\to E\) and an arrow \(y:E\to P\) are off-diagonal blocks. Their Hochschild boundary is \(b(x\otimes y)=xy-yx\), with the two terms respectively in the \(E\)- and \(P\)-corners.

Define

\[
\mathfrak c_q(X,A)
=\sum_{m\geq0}
(XI_mA)\otimes(q^mK_m^{-1}T_m),
\tag{12}
\]

and the finite returned endomorphism

\[
\mathcal Y_q(X,A)
=\sum_{j=0}^{L}
\frac{q^j}{(1-q)^{j+1}}\Theta_j(X)A.
\tag{13}
\]

Both arrows in (12) are actual mode/source maps. The first retains \(X\) on the original translated state. The second is its complete selected annihilation map, with the polynomial correction (3). Their multiplication gives

\[
\boxed{
b\mathfrak c_q(X,A)
=\bigl(X\Phi_q(A),-\mathcal Y_q(X,A)\bigr).
}
\tag{14}
\]

Here is a concrete chain topology justifying this boundary. In a fixed basis of \(P\), the vectors \(XI_mu_i\) have polynomial growth in every \(E\)-seminorm. Joint continuity of \(B\) bounds the rows \(T_m\) polynomially by one continuous seminorm on \(E\). For \(|q|<\sigma<1\), multiply the first arrow by \(\sigma^m\) and the second by \(\sigma^{-m}\). The first sequence is bounded in \(\operatorname{Hom}(P,E)\); the second is absolutely summable in a Banach space of rows controlled by that one seminorm, including \(K_m^{-1}\). Thus (12) converges in the corresponding completed projective tensor space. Its boundary sums converge respectively in the concrete nuclear expansion and the finite-dimensional \(P\)-corner. This argument does not assume joint continuity of arbitrary composition on all strong operator spaces.

The finite comparison chain \((I_0\mathcal Y_q(X,A))\otimes T_0\) has the same \(P\)-boundary because \(T_0I_0=I_P\). Therefore

\[
\mathfrak h_q(X,A)
=\mathfrak c_q(X,A)
-(I_0\mathcal Y_q(X,A))\otimes T_0
\tag{15}
\]

satisfies

\[
\boxed{
b\mathfrak h_q(X,A)
=X\Phi_q(A)-I_0\mathcal Y_q(X,A)T_0
}
\tag{16}
\]

in the original state-space corner. At \(q=0\), the two terms of (15) cancel, because \(X\) has degree zero. This is an actual completed relative operator-source chain. It does not assert equality of the insertions before their higher-state terms are included.

At a finite cutoff, replace every infinite sum by \(m\leq M\) and use the corresponding finite \(P\)-return \(\sum_{m\leq M}q^mK_m^{-1}T_mXI_mA\) in the comparison chain. Its boundary identity is exact. The difference from (13) is a polynomially weighted geometric tail, which tends to zero by the same estimates. No finite endpoint has been deleted in taking (16).

## Source and integral coefficient

The two-object description preserves the source cost. In (12), \(I_m\) and \(T_m\) are the original divided creation and annihilation maps between \(P\) and \(E\). No pairing-dual state is inserted to turn each arrow separately into an endomorphism of \(E\). Closing the \(P\)-corner uses the original \(\Omega_P\) once, as in the original selected trace.

If \(X\) is defined by an original tensor, such as the full primary inverse Gram, retain that tensor linearly in every \(X^{\langle j\rangle}\). The operations (7) have integer coefficients, and (3) gives

\[
\frac{q^j}{(1-q)^{j+1}}K_j^{-1}
\in R[K_1][[\eta]]
\qquad(q=t\eta).
\tag{17}
\]

Thus the displayed maps introduce no uncontrolled Gram inverse or additional scalar division beyond the original source and selected trace cap. The \(\eta^0\) coefficient of the finite \(P\)-return is precisely \(X|_P A\), with its original labels. In the displayed labelled source module, forgetting positive-\(\eta\) coefficients recovers that source; its scalar conductor is retained exactly coefficientwise. An evaluated operator sum may have further cancellations, which are a different assertion.

Integral arrows in (12) do not make an originally nonintegral primary coevaluation integral. The labelled source, its actual operator, and its numerical trace remain distinct.

## Several original zero-mode insertions

For original words \(X_i\) as in (6), put

\[
X_i(m)=\sum_j\binom mj\Theta_j(X_i),
\qquad Q=q_1\cdots q_r.
\]

Degree zero makes different translation levels orthogonal. The complete middle contraction is therefore

\[
\boxed{
\operatorname{Tr}\bigl(\Phi_{q_1}(A_1)X_1\cdots
\Phi_{q_r}(A_r)X_r\bigr)
=\sum_{m\geq0}Q^m
\operatorname{Tr}_P\bigl(A_1X_1(m)\cdots A_rX_r(m)\bigr).
}
\tag{18}
\]

This computes, rather than discards, the remaining matrices \(M_{m,m}(X_i)\). Each product of binomial coefficients has the finite integral expansion

\[
\prod_i\binom m{j_i}
=\sum_{k=\max j_i}^{\sum j_i}
\lambda_k(j_1,\ldots,j_r)\binom mk,
\tag{19}
\]

where \(\lambda_k\) counts ordered subsets of a \(k\)-element set, with the stated sizes, whose union is the entire set. Thus (18) is a finite rational function with denominators powers of \(1-Q\), retaining all ordered products of the actual \(\Theta_j(X_i)\).

For a nonzero-mode insertion, distinct levels can meet. The full original \(M_{m,l}(X)\) must then be retained. The chain (12) remains meaningful for a fixed continuous degree-zero word, but its \(P\)-corner need not have the finite form (13) unless the translation derivation on that word is locally nilpotent. Such a word is not replaced by its zero-mode shadow.

## Full ordinary-primary handle

Let

\[
\mathfrak c_P=\sum_i a_i\otimes b_i
\tag{20}
\]

be the full original invariant-form coevaluation of the ordinary weight-two primary space. The actual primary handle is \(Q=\sum_i(a_i)_1(b_i)_1\). Do not replace \(b_i\) by a pairing-layer dual. Its complete raised-state list is

\[
\begin{aligned}
Q^{\langle0\rangle}&=Q,\\
Q^{\langle1\rangle}&=
\sum_i\bigl((a_i)_0(b_i)_1+(a_i)_1(b_i)_0\bigr),\\
Q^{\langle2\rangle}&=\sum_i(a_i)_0(b_i)_0.
\end{aligned}
\tag{21}
\]

The intermediate outputs have grades \(n,n+1,n+2\). Thus

\[
\boxed{
\begin{aligned}
\operatorname{Tr}(Q\Phi_q(A))
={}&\frac{\operatorname{Tr}(Q|_P A)}{1-q}\\
&+\frac q{(1-q)^2}
\operatorname{Tr}\bigl(K_1^{-1}T_1Q^{\langle1\rangle}A\bigr)\\
&+\frac{q^2}{(1-q)^3}
\operatorname{Tr}\bigl(K_2^{-1}T_2Q^{\langle2\rangle}A\bigr).
\end{aligned}
}
\tag{22}
\]

The original outer \(\Omega_P\) and inner \(\mathfrak c_P\) remain in all three terms and in their chain (12). Neither higher term is declared zero.

## Quasiprimary outer channel

Set

\[
g_P=\sum_i(a_i)_1b_i,\qquad
R_1=\sum_i(a_i)_0(b_i)_2,\qquad
\mathcal C=4Q+2R_1+o(g_P).
\tag{23}
\]

Here \(R_1\) is the original-normalized current Gram return, distinct from the normal-order term \(\sum_i(a_i)_{-1}(b_i)_3\). Symmetry of (20) and skew symmetry give

\[
\sum_i(a_i)_2b_i=0,\qquad
\sum_i(a_i)_0b_i=\tfrac12Dg_P.
\tag{24}
\]

The half is not asserted to be a unit at two. The resulting commutator identities have their displayed integral coefficients. Indeed the primary identities \([L_1,a_0]=2a_1\), \([L_1,a_1]=a_2\), and the actual reordered sum
\(\sum_i[(a_i)_2,(b_i)_0]=o(g_P)\) give

\[
[L_1,Q^{\langle1\rangle}]=\mathcal C,\qquad
[L_1,Q^{\langle2\rangle}]=2Q^{\langle1\rangle}.
\tag{25}
\]

On an outer state killed by \(L_1\), this implies

\[
L_1Q^{\langle1\rangle}
=L_1^{[2]}Q^{\langle2\rangle}
=\mathcal C.
\tag{26}
\]

Let \(Q_h^{\rm qp}=\ker L_1\cap V_h\), \(h>0\), with original bilinear orthogonal projection \(p_h\). The [finite Möbius source completion](positive-mobius-source-completion.md) records that projection and its denominator; no integral projection is assumed here. On this outer channel,
\((D^{[m]})^*D^{[m]}=b_mI\), where \(b_m=\binom{m+2h-1}{m}\). Equations (10), (21), and (26) give

\[
\boxed{
\frac1{b_m}p_hL_1^{[m]}QD^{[m]}|_{Q_h^{\rm qp}}
=p_hQ|_{Q_h^{\rm qp}}
+\frac{m(m+2h)}{2h(2h+1)}
p_h\mathcal C|_{Q_h^{\rm qp}}.
}
\tag{27}
\]

The current channel \(R_1\) is part of the actual primary return. For old outer weight two, the pure divided-translation copies in weights six and eight have

\[
\begin{array}{c|c|c}
m&b_m&\text{normalized return}\\ \hline
4&35&p_2(Q+\tfrac85\mathcal C)|_{Q_2^{\rm qp}}\\
6&84&p_2(Q+3\mathcal C)|_{Q_2^{\rm qp}}.
\end{array}
\tag{28}
\]

Their maps are \(D^{[4]}\) and \(D^{[6]}\), not the \(TL_{-5}\), \(B_-\), or \(Fa_1F\) maps of the [higher-layer Gram return](layer-fused-copy-coherence.md). The factor \(84\) retains a ternary denominator in the normalized projection. Equation (28) does not authorize reduction of the original inverse-Gram source as if that factor were a unit.

## Retained normal-order channel

The full constrained primary operator in the [global cyclic/Euler comparison](global-primary-cyclic-euler-return.md) is

\[
K_P=Q-o(g_P)-R_2-\tfrac12rI,\qquad
R_2=\sum_i(a_i)_{-1}(b_i)_3,\qquad
r=\dim P_2^{\rm prim}.
\tag{29}
\]

The notation \(\Theta_2(Q)\) in (9)–(22) is not this \(R_2\). The latter contains a negative mode, so the finite zero-mode theorem is not applied to it by omission.

Its entire translated Gram return nevertheless has a finite physical-channel formula. For every primary \(a\in V_2\),

\[
\boxed{
a_3I_m
=\sum_{i=0}^{\min(3,m)}
\binom3iD^{[m-i]}a_{3-i}|_P.
}
\tag{30}
\]

The four original outputs have grades \(n-2,n-1,n,n+1\). Since \(a_{-1}^*=a_3\), for \(u,v\in P_K\) and
\(\mathcal R_m=K_m^{-1}T_mR_2I_m\), the complete pairing is

\[
\boxed{
\begin{aligned}
B(u,K_m\mathcal R_mv)
={}&\sum_\lambda\sum_{i,j=0}^{3}
\binom3i\binom3j\\
&\quad B\!\left(
D^{[m-i]}(a_\lambda)_{3-i}u,\,
D^{[m-j]}(b_\lambda)_{3-j}v
\right).
\end{aligned}
}
\tag{31}
\]

A negative divided-translation index means zero. Every mixed pair of these four outputs remains. The finite Möbius decomposition of their output spaces may be used to evaluate the matrices, but no residue-layer pairing has replaced them.

At \(m=0\), only \(i=j=0\) remains. On the original ordinary-primary outer space of weight two,

\[
(a_\lambda)_3u=B(a_\lambda,u)\mathbf1,\qquad
R_2|_{P_2^{\rm prim}}=I.
\tag{32}
\]

Thus the vacuum return required by the [critical primary-source interface](layer-critical-primary-source.md) is present in the undamped first coefficient. It cannot be removed as a positive-level correction. Every rescaling of (20) rescales this endpoint and all other terms together.

## Remaining source relation

The new comparison is the actual relative chain (15)–(16), with finite returned operator (13), for original zero-mode words. The full original primary handle has the three-term version (22); the distinct normal-order channel retains all four physical outputs and its vacuum return in (31)–(32). These are actual source targets for the global and ternary comparisons, without promoting \(K_P\) to a Möbius commutant.

The [annular circle-tail topology](annular-circle-tail-topology.md) gives a separate restriction on the proposed second endpoint: the fixed-label, fixed-conductor approximants are unbounded in the actual completion, and damping changes their bottom return. The convergent chain here cannot discard that endpoint or replace algebraic circle descent by a weightwise closure.

An additional relation must control the full original-primary terms at their original normalization, or prove the required first-trace integrality. No arithmetic cancellation, native root/collision descent, or source-conductor improvement is asserted here.

Author checks covered the arrow types, one-cap source normalization, boundary convergence, primary commutators and restored vacuum channel. Exact calculations checked 625 instances of the new higher-state contraction and 387 multiple-insertion binomial identities. The quasiprimary primary-handle normalization also agrees with the direct stress-tower return in the global companion note. No unchanged certificate or family divisibility scan was rerun.
