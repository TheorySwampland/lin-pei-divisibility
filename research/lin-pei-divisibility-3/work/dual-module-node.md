# Dual module insertion at an integral node

There is an actual integral skew intertwining operator
\[
\mathcal I:S^\#\otimes_RS\longrightarrow S^\#((z)).
\]
Its output is the dual module, and it cannot generally be replaced by a primal-valued field. Sewing this insertion produces a canonical \(K/R\)-valued trace, obtained by linking the two dual output legs. The coefficient for the divided stress state \(e=\omega/12\) is exactly the Lin–Pei fraction.

The construction gives a module source, a relative node propagator, and a literal connecting map into the retained torsion of primal coinvariants. It does not prove that the marked relative trace vanishes.

## The fixed coefficient module

Use an accepted conformal coordinate-stable DVR seed \(S\subset V_K\), with fraction field \(K\), normalized invariant form \(B\), and finite free grades. Put
\[
Q=S^\#=\bigoplus_{\ell\ge0}S_\ell^\#,
\qquad
S_\ell^\#=\{v\in V_\ell:B(v,S_\ell)\subset R\},
\qquad
D=Q/S.
\tag{1}
\]
The letter \(D\) in this note denotes the discriminant module, not \(\dim V_n\).

The module \(Q\) is canonically the graded ordinary dual of \(S\), using \(B\). For \(a\in S_h\), invariant adjunction gives
\[
(a_r)^\dagger
=(-1)^h\sum_{j\ge0}(L_1^{[j]}a)_{2h-r-j-2}.
\tag{2}
\]
Every term preserves \(S\). Therefore
\[
a_rQ\subset Q.
\tag{3}
\]
Divided translation is also integral on \(Q\), because
\[
B(T^{[j]}m,a)=B(m,L_1^{[j]}a)\in R
\quad(m\in Q,\ a\in S).
\tag{4}
\]
The analogous argument with \(T^{[j]}\) on \(S\) proves divided-\(L_1\) stability of \(Q\).

Thus
\[
0\longrightarrow S\xrightarrow{\iota}Q\longrightarrow D\longrightarrow0
\tag{5}
\]
is an exact sequence of \(S\)-modules with their divided Möbius operations. No vertex-algebra structure on \(Q\), and no same-representation positive \(\operatorname{Aut}(\mathcal O)\)-stability of \(Q\), is asserted. The marked coordinate is fixed. Ordinary dual frame changes and the explicit opposite-mode action are available as in [nodal-twisted-trace.md](nodal-twisted-trace.md).

When the divided stress mark is used, replace \(S\) by the accepted refinement
\[
(S\cap\operatorname{Vir}(\omega))+12S.
\tag{6}
\]
It contains \(\omega\), retains all required module operations, and puts \(\omega/12\) in \(Q_2\); see [integral-elliptic-duality.md](integral-elliptic-duality.md#two-actual-bounded-marks).

## The actual skew intertwiner

For \(m\in Q\) and \(a\in S\), define
\[
\boxed{
\mathcal I(m,z)a=e^{zT}Y_Q(a,-z)m
=\sum_{r\in\mathbb Z}\mathcal I_r(m)a\,z^{-r-1}.
}
\tag{7}
\]
All divided translations in the exponential are the operators in (4). Coefficient extraction gives the full finite formula
\[
\boxed{
\mathcal I_r(m)a
=\sum_{j\ge0}(-1)^{r+j+1}T^{[j]}a_{r+j}m\in Q.
}
\tag{8}
\]
For fixed \(r,a,m\), truncation makes the sum finite. If \(m,a\) have weights \(h,k\), every summand has weight \(h+k-r-1\).

Over \(K\), skew symmetry identifies (7) with the actual field \(Y_{V_K}(m,z)a\). Therefore the intertwining Jacobi and translation identities hold in the generic fiber. Since every coefficient in (8) is already in the torsion-free module \(Q\), these identities hold over \(R\). This is an intertwiner of type
\[
\binom{Q}{Q\ S}.
\]
The assertion requires neither rational reduction nor a fusion-category identification over \(R\).

Its codomain is exact in the following sense:
\[
\boxed{
\mathcal I(m,z)S\subset S((z))
\quad\Longleftrightarrow\quad m\in S.
}
\tag{9}
\]
The reverse implication is mode closure. For necessity, use
\[
\mathcal I(m,z)\mathbf1=e^{zT}m;
\]
its constant coefficient is \(m\). Thus primal-valued insertion cannot be inferred from dual-module integrality.

Reduction modulo \(S\) gives the well-defined skew module operation
\[
\overline{\mathcal I}:D\otimes_RS\longrightarrow D((z)).
\tag{10}
\]
Replacing \(m\) by \(m+s\), \(s\in S\), changes (8) by a primal state. This retains the actual residual insertion rather than declaring it zero.

## Relative trace of an actual mixed map

Fix a grade \(\ell\), and write \(P_\ell=S_\ell\), \(Q_\ell=S_\ell^\#\), and \(D_\ell=Q_\ell/P_\ell\). A map
\[
A:P_\ell\longrightarrow Q_\ell
\]
is not necessarily an endomorphism of the primal lattice. Its generic extension is an endomorphism of \(V_\ell\), because the inclusion \(P_\ell\hookrightarrow Q_\ell\) becomes the identity after identifying both generic fibers with \(V_\ell\).

Define
\[
\operatorname{tr}^{\mathrm{rel}}_\ell(A)
=\operatorname{Tr}_{V_\ell}(A_K)\bmod R.
\tag{11}
\]
Adding an element of \(\operatorname{End}_R(P_\ell)\) does not change (11). Projectivity of \(P_\ell\) consequently gives a canonical map
\[
\boxed{
\operatorname{Hom}_R(P_\ell,D_\ell)
\longrightarrow K/R.
}
\tag{12}
\]
It sends a residual map to the trace of any lift to \(Q_\ell\), modulo \(R\).

This trace has a finite expression using the original pairing. For a basis \(e_i\) of \(P_\ell\), let \(e^i\in Q_\ell\) be its \(B\)-dual. The discriminant linking form is
\[
b_\ell(\bar x,\bar y)=B(x,y)\bmod R
\quad(x,y\in Q_\ell).
\]
Then
\[
\boxed{
\operatorname{tr}^{\mathrm{rel}}_\ell(A)
=\sum_i b_\ell(\overline{Ae_i},\overline{e^i}).
}
\tag{13}
\]
The sum is independent of the basis because it is the ordinary generic trace. The two dual legs in (13) are essential.

For an actual integral seed-mode map \(T:P_s\to P_r\), let \(T_Q:Q_s\to Q_r\) be its dual-module action. If \(J:P_r\to Q_s\) is a mixed map, generic rectangular trace cyclicity gives
\[
\boxed{
\operatorname{tr}^{\mathrm{rel}}_r(T_QJ)
=\operatorname{tr}^{\mathrm{rel}}_s(JT).
}
\tag{14}
\]
This is a relative cyclic trace on the actual mixed bimodule. It does not require \(J\) to extend integrally from \(Q_r\) to \(Q_s\). Composing two mixed maps is a separate operation and is not authorized by (14).

## The inserted node propagator

For a homogeneous \(m\in Q_h\), its zero mode is
\[
J_\ell(m)=\mathcal I_{h-1}(m)|_{P_\ell}:P_\ell\longrightarrow Q_\ell.
\tag{15}
\]
At finite sewing order \(N\), apply this actual insertion to the primal leg of the canonical coevaluation:
\[
\Gamma_N(m)
=\sum_{\ell=0}^Nq^\ell\sum_i
J_\ell(m)e_i\otimes e^i
\in\bigoplus_{\ell=0}^N(Q_\ell\otimes_RQ_\ell)\otimes_RR_N,
\qquad R_N=R[q]/(q^{N+1}).
\tag{16}
\]
The output now has two dual legs. Its reduction
\[
\overline\Gamma_N(\bar m)
=\sum_{\ell=0}^Nq^\ell\sum_i
\overline{J_\ell(m)e_i}\otimes\overline{e^i}
\tag{17}
\]
depends only on \(\bar m\in D\).

Linking the legs in (17) gives
\[
\boxed{
\overline F_N(\bar m)
=\sum_{\ell=0}^Nq^\ell
\operatorname{Tr}_{V_\ell}o(m)\bmod R_N
\in K_N/R_N,
\qquad K_N=K[q]/(q^{N+1}).
}
\tag{18}
\]
This is the canonical relative node evaluation. It is not an \(R_N\)-valued trace asserted without proof.

For one mixed action \(J:P_r\to Q_s\), the weighted cut relation is integral and exact:
\[
q^{M-r}q^r\operatorname{tr}^{\mathrm{rel}}_r(T_QJ)
-q^{M-s}q^s\operatorname{tr}^{\mathrm{rel}}_s(JT)=0,
\qquad M=\max(r,s).
\tag{19}
\]
It is the relative version of the twisted trace evaluator from the preceding batch.

## The complete residue correction for a moving insertion

The inserted tensor (16) is not claimed invariant by itself. For an actual seed mode \(T=a_k\) of degree \(d\), its paired node action gives
\[
\begin{aligned}
&q^{d_+}(T_Q\otimes1)\Gamma_N(m)
-q^{d_-}(1\otimes T^\dagger)\Gamma_N(m)\\
&\qquad=
q^{d_+}\sum_{\ell=0}^Nq^\ell
\left(
\bigl(T_QJ_\ell(m)-J_{\ell+d}(m)T\bigr)\otimes1
\right)c_\ell
\pmod{q^{N+1}}.
\end{aligned}
\tag{20}
\]
The second operator is the complete invariant adjoint on the dual leg. The same cutoff argument as for the uninserted coevaluation removes only terms whose displayed \(q\)-order exceeds \(N\).

The commutator in (20) is the actual intertwining Jacobi residue:
\[
\boxed{
[a_k,o(m)]
=\sum_{j\ge0}\binom{k}{j}
(a_jm)_{k+h-1-j}
}
\tag{21}
\]
as maps \(S\to Q\). Each \(a_jm\) lies in \(Q\), and each field mode on the right is defined by (8). Thus all descendants and module-valued collision terms are retained. Their primal reduction is precisely the residual \(D\)-module action.

On the rational normalization, the sphere Ward identity for (7) has the external module-action term as well as the two branch terms. Sewing and applying (20) cancels them together. Consequently
\[
F_N^\#(m):=\sum_{\ell=0}^Nq^\ell\operatorname{Tr}_{V_\ell}o(m)\in K_N
\tag{22}
\]
annihilates the ordinary current relations with coefficient module \(Q\), in the fixed marked coordinate. Modulo the primal evaluator, (18) annihilates the corresponding current relations with coefficient module \(D\). This uses the full module Jacobi identity; dropping the right side of (20) would give an incorrect invariance assertion.

No full positive-coordinate action on \(Q\) has been inserted into this proof. The global current sections belong to the already constructed state sheaf of \(S\), and act on \(Q\) through their modes at the fixed marking. Opposite-branch transport uses the integral divided Möbius formula.

## A literal connecting map into primal torsion

Let \(\mathfrak g_N\) be the actual integral current module for the accepted node quotient. To make the ordinary connecting calculation explicit without assuming its flatness, let \(L_N^{\mathrm{free}}\) be the free \(R_N\)-module on its actual current sections. For \(M=S\otimes_RR_N,Q\otimes_RR_N,D\otimes_RR_N\), use the relation presentation
\[
C_1(M)=L_N^{\mathrm{free}}\otimes_{R_N}M
\xrightarrow{d}
C_0(M)=M,\qquad
d([\xi]\otimes m)=\xi m.
\tag{23}
\]
Its zeroth homology is the ordinary current quotient. This is not asserted to compute full derived chiral homology.

Because \(L_N^{\mathrm{free}}\) and \(R_N\) are free over their indicated base rings, (5) gives a short exact sequence of these two-term complexes. For a literal cycle
\[
z=\sum_i[\xi_i]\otimes\bar m_i\in C_1(D),
\qquad \sum_i\xi_i\bar m_i=0,
\]
choose lifts \(m_i\in Q\). Then
\[
s_z=\sum_i\xi_im_i\in S,
\]
and the connecting map is
\[
\boxed{
\partial[z]=[s_z]\in H_0C(S).
}
\tag{24}
\]
Changing the lifts changes \(s_z\) by a primal current boundary.

The module Ward identity gives
\[
F_N(s_z)=\sum_iF_N^\#(\xi_im_i)=0.
\tag{25}
\]
By the accepted primal splitting,
\[
H_0C(S)=R_N[\mathbf1]\oplus\operatorname{Tor}_R H_0C(S).
\]
Therefore every connecting class (24) lies in the retained primal torsion summand. This is a precise connecting statement; it does not identify that torsion with zero.

The evaluator diagram is
\[
\begin{array}{ccccccccc}
0&\to&S&\to&Q&\to&D&\to&0\\
&&\downarrow F_N&&\downarrow F_N^\#&&\downarrow\overline F_N\\
0&\to&R_N&\to&K_N&\to&K_N/R_N&\to&0,
\end{array}
\tag{26}
\]
with the coefficient modules understood after tensoring by \(R_N\). The vertical maps extend to the degree-zero evaluators on (23).

In particular, if \(I_N^\#=F_N^\#(H_0C(Q))\subset K_N\), then
\[
\operatorname{im}\overline F_N=I_N^\#/R_N.
\tag{27}
\]
The primal image is all of \(R_N\), since its vacuum value has constant coefficient one. Equation (27) measures exactly the additional values supplied by dual insertions.

## The divided stress coefficient

After the refinement (6), put
\[
e=\frac{\omega}{12}\in Q_2,\qquad \bar e=e+S_2.
\]
The actual intertwiner is
\[
\mathcal I(e,z)a
=\frac1{12}Y(\omega,z)a
=\frac1{12}\sum_{r\in\mathbb Z}L_ra\,z^{-r-2},
\tag{28}
\]
and (8) proves that these coefficients lie in \(Q\). On \(P_\ell\),
\[
J_\ell(e)=\frac{\ell}{12}I.
\tag{29}
\]
Let
\[
P_N(q)=\sum_{\ell=0}^N(\dim V_\ell)q^\ell.
\]
Then
\[
\boxed{
F_N^\#(e)=\frac1{12}q\frac{dP_N}{dq},
\qquad
[q^n]\overline F_N(\bar e)
=\frac{n\dim V_n}{12}\bmod R
\quad(N\ge n).
}
\tag{30}
\]
Thus the required fraction is a selected coefficient of the actual relative module-insertion trace.

The coefficient relation \(12e=\omega\in S\) gives a literal annihilation witness:
\[
12\,\overline\Gamma_N(\bar e)=0,\qquad
12\,\overline F_N(\bar e)=0.
\tag{31}
\]
In the coefficient cone \([S\to Q]\), the state \(\omega\) is the degree-one chain with boundary \(12e\). This preserves the original factor twelve; it is not a proof that the selected coefficient in (30) is zero.

The primal vacuum-normalized evaluator uses the unit \(P_N(q)\). Extending that normalization to the dual insertion gives
\[
\pi_N^\#(e)=\frac1{12}q\frac{d}{dq}\log P_N(q).
\tag{32}
\]
Its \(q^n\) coefficient need not equal the coefficient in (30). The target is recovered from
\[
[q^n]\bigl(P_N(q)\pi_N^\#(e)\bigr),
\]
so the vacuum factor and all lower-grade contacts must remain.

## Remaining selected statement

The skew intertwiner, finite propagator, relative linking trace, and connecting map are actual constructions over the original coefficient ring. They distinguish three different assertions: \(e\) is a dual-integral module state; its zero mode need not preserve a primal grade; its selected trace may nevertheless be integral.

The remaining assertion is
\[
[q^n]\overline F_N(\bar e)=0.
\]
The module exact sequence and the primal rank-one splitting identify where that value lives, but do not annihilate it. A further holomorphic source relation must control this selected relative evaluation while retaining the module-valued Ward terms (20)–(21) and the factor \(P_N(q)\) in (32).
