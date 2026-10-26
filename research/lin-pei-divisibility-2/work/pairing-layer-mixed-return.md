# Mixed return on the pairing layer

Author derivation, 2026-10-27, continuing from clean synchronized commit \(\mathtt{3f2ace2}\). The [entry](../ENTRY.md) was reread in full, together with the current next step. This note continues the actual [root interface](pairing-layer-root-interface.md). The [divided regular return](divided-regular-return.md) supplies the complementary outward return used below; its calculation is not repeated.

The first-root projector has an explicit commutator with the second divided root. Consequently both complementary products are ordinary mode polynomials on the actual higher pairing layer. On the first-root Steinberg part in old residue two, their difference is its identity minus two returns through strictly lower grades. Transporting the compressed divided operations across the Steinberg translation edge adds exactly \(-P L_{\pm6}P\). A state-valued version of the compressed trace identity retains a further explicit covariance term and the complete holomorphic Casimir relation.

No common Virasoro deflation or divisibility conclusion is asserted. The outgoing compressed return and the inserted OPE terms remain actual operators.

## Actual carrier

Use the supplied pairing layers
\[
G_s=F^s/(F^{s+1}+\pi F^{s-1}),\qquad
F^s=M\cap\pi^sM^\#,
\]
with their nondegenerate graded forms. Write
\[
T=L_{-1},\quad E=L_1,\quad U=L_2,\quad F=L_{-2},\quad H=L_0,
\]
\[
C=H^2-H-TE,\qquad P=C^2,\qquad Q=1-P,
\qquad B_+=L_2^3/3,\quad B_-=L_{-2}^3/3.
\tag{1}
\]
The divided symbols denote the integral operators supplied before reduction. They preserve every pairing layer and satisfy \(B_+^\dagger=B_-\). The accepted first-root relations are
\[
C^2(C+1)=0,\qquad CP=2P,\qquad C^2Q=0,\qquad
P^\dagger=P.
\tag{2}
\]
Put \(S_h=(PG_s)_h\). Both \(PG_s\) and \(QG_s\) remain present. Under the hypothetical failure, the original rank is still
\[
D=\dim V_n=\sum_{s\ge e}\dim_k(G_s)_n,\qquad e=v_\pi(3).
\tag{3}
\]
The exact two-block reconstructions in the [Möbius carrier](layer-mobius-euler.md#actual-steinberg-deflation) are unchanged.

## Mixed projector commutator

Define the ordinary mode polynomials
\[
\begin{aligned}
A&=L_3U^2-L_5U+L_7,\\
D_-&=L_{-3}F^2+L_{-5}F+L_{-7},\\
K_+&=TA-L_5E,\\
K_-&=TL_{-5}-D_-E.
\end{aligned}
\tag{4}
\]
Their old degree shifts are \(-7,7,-6,6\), respectively. The accepted mixed divided commutator gives
\[
[B_+,E]=A,\qquad [B_+,T]=-L_5,\qquad
[B_-,E]=L_{-5},\qquad [B_-,T]=-D_-.
\tag{5}
\]
Since \([H,B_\pm]=\mp6B_\pm=0\) on a layer, (1) and (5) prove
\[
\boxed{
[C,B_\pm]=K_\pm,\qquad
[P,B_\pm]=CK_\pm+K_\pm C.
}
\tag{6}
\]
In particular \(K_-=-K_+^\dagger\). Formula (6) retains ordinary modes with indices up to seven; it does not declare the projector equivariant.

For either choice of sign, the two mixed blocks of (6) can be solved using the nilpotent regular Casimir:
\[
\boxed{
PB_\pm Q=PK_\pm Q(2+C),\qquad
QB_\pm P=(1-C)QK_\pm P.
}
\tag{7}
\]
Indeed, \(PK_\pm Q=PB_\pm Q(2-C)\) and
\(QK_\pm P=(C-2)QB_\pm P\). On \(QG_s\),
\[
(2-C)^{-1}=2+C,\qquad (C-2)^{-1}=1-C.
\]
The square-zero part of \(C\) is necessary in these inverses.

Let the actual complementary endomorphisms of \(S_h\) be
\[
\mathcal V_h^+=P_hB_+Q_{h+6}B_-P_h,\qquad
\mathcal V_h^-=P_hB_-Q_{h-6}B_+P_h.
\tag{8}
\]
Equations (2) and (7) give the operator identities
\[
\boxed{
\mathcal V_h^+=
P_hK_+(2-C)K_-P_h,\qquad
\mathcal V_h^-=
P_hK_-(2-C)K_+P_h.
}
\tag{9}
\]
Here the middle factor already kills \(PG_s\), because \(CP=2P\). Algebraically,
\(Q(2+C)(1-C)Q=Q(2-C)=2-C\).
Thus the divided complementary returns have been replaced by explicit ordinary mode products, on the same carrier.

## Two lower returns in residue two

Suppose \(h\equiv2\pmod3\). Then \(ES_h=0\), and the regular translation edge has inverse \((2+C)E\). From (5),
\[
AP_h=-EB_+P_h\in(QG_s)_{h-7}.
\tag{10}
\]
The first equality shows why its image is in the regular block: \(E\) kills the Steinberg summand in old residue two and preserves both blocks. Applying the regular inverse gives
\[
\boxed{
Q_{h-6}B_+P_h=-T(2+C)AP_h=T(1-C)AP_h.
}
\tag{11}
\]
On the intermediate regular space in old residue one, \(ET=2-C\). Taking the adjoint product in (11) therefore yields
\[
\boxed{
\mathcal V_h^-=
P_h A^\dagger(2+C)AP_h,
\qquad
A^\dagger=F^2L_{-3}-FL_{-5}+L_{-7}.
}
\tag{12}
\]
The product factors through grade \(h-7\). No positivity of this adjoint product is used.

The [outward-return calculation](divided-regular-return.md) gives, on the same \(S_h\),
\[
Q_{h+6}B_-P_h=TL_{-5}P_h,\qquad
\mathcal V_h^+=P_h-P_hL_{-5}L_5P_h.
\tag{13}
\]
Define
\[
N_{5,h}=P_hL_{-5}L_5P_h,\qquad
N_{7,h}=P_hA^\dagger(2+C)AP_h.
\]
Combining (12) and (13) gives
\[
\boxed{
\mathcal V_h^+-\mathcal V_h^-=P_h-N_{5,h}-N_{7,h}.
}
\tag{14}
\]
Both remaining products pass through strictly lower old grades, \(h-5\) and \(h-7\). Negative grades are zero. This statement requires no assumption that the entire old grade two is Steinberg.

Let
\[
a_h=P_hB_+P_{h+6}:S_{h+6}\longrightarrow S_h,\qquad
b_h=a_h^\dagger,
\]
\[
u_s(h)=\operatorname{Tr}_{S_h}(b_{h-6}a_{h-6}),\qquad
\rho_s(h)=\operatorname{Tr}_{(G_s)_h}(P P_2),
\]
where \(P_2\) is the second-root Casimir projector. If \(h=3a+2\), substitution in the root-interface identity gives
\[
\boxed{
u_s(h+6)-u_s(h)
=(n+a)\dim S_h+2\rho_s(h)
+\operatorname{Tr}_{S_h}N_{5,h}
+\operatorname{Tr}_{S_h}N_{7,h}.
}
\tag{15}
\]
The two formerly unspecified complementary traces have disappeared from (15). The outgoing term \(u_s(h+6)\) has not.

## Transport across the Steinberg edge

For \(k\equiv2\pmod3\), the actual isometry
\[
j_k=T^2:S_k\xrightarrow{\;\cong\;}S_{k+2},\qquad j_k^{-1}=E^2
\tag{16}
\]
identifies the two first-root Steinberg boundary realizations. With the projections in the source and target grades understood,
\[
\boxed{
j_{k\mp6}^{-1}(PB_\pm P)j_k
=P(B_\pm-L_{\pm6})P
\quad\text{on }S_k.
}
\tag{17}
\]
For the positive sign, (5) and \([T,L_5]=0\) give
\[
[B_+,T^2]=L_5T.
\]
For \(x\in S_k\), \(Ex=0\) and \(ETx=x\). Ordinary commutation gives
\[
E^2L_5Tx=L_6x-L_7Tx.
\]
At the target grade \(k-6\), \(PT=0\), while
\(L_7T=TL_7-L_6\). Thus the correction is
\[
PE^2L_5TP=2PL_6P=-PL_6P.
\]
This proves (17) for \(+\); the negative identity follows by adjoints and the isometry (16).

For example, write \(a_\pm=PB_\pm P\) and
\(\ell_\pm=PL_{\pm6}P\) on the residue-two string. The exact trace transported from residue one is
\[
u_s(k+2)
=\operatorname{Tr}_{S_k}
\bigl((a_--\ell_-)(a_+-\ell_+)\bigr).
\tag{18}
\]
It differs from \(u_s(k)\) by the three displayed ordinary/divided mixed products obtained by expanding (18). Hence changing the first-root boundary realization does not leave the compressed second-root action unchanged. Formula (17) identifies its correction without replacing the full carrier or a higher Cartan distribution.

## Inserted OPE contraction

Use the same integral opposite-field bilinear construction as the accepted \(\widetilde K_s\), with the two input states in old grade \(h\), and denote it by \(\widetilde K_{s,h}\). Before layer descent its actual finite formula is
\[
K_h(x,y)=(-1)^h\sum_{j,\ell\ge0}(-1)^j
\bigl(E^{(\ell)}x\bigr)_{2h-j-\ell-3}E^{(j)}y.
\]
Here \(E^{(j)}=L_1^j/j!\) is the supplied integral coordinate distribution. Skew symmetry and opposite-field adjointness give \(B(K_h(x,y),w)=B(w_1x,y)\), exactly as in the accepted [full-grade trace construction](../../lin-pei-divisibility/work/full-grade-trace-casimir.md#exact-trace-state). The maximum-depth product bound gives the same layer descent for every \(h\). No holomorphicity is needed for this change of input grade. For an actual grade-preserving endomorphism \(Z\) of \((G_s)_h\), put
\[
\mathcal C_{s,h}(Z)=
\widetilde K_{s,h}\bigl((Z\otimes1)\operatorname{coev}_{s,h}\bigr)
\in U_s\subseteq M_2^\#/\pi M_2^\#.
\tag{19}
\]
Its defining evaluation is
\[
\langle\mathcal C_{s,h}(Z),\bar w\rangle
=\operatorname{Tr}_{(G_s)_h}\bigl(Z\,o_h(w)\bigr).
\tag{20}
\]
The construction uses the actual nondegenerate layer form. The source and its regular complement have not been replaced by a character. In particular,
\[
\mathcal C_{s,n}(P)+\mathcal C_{s,n}(Q)
=\mathcal C_{s,n}(I),
\qquad
\boxed{\sum_s\mathcal C_{s,n}(I)=\bar\kappa_n.}
\tag{21}
\]
This is the full accepted holomorphic Casimir relation.

Every endomorphism inserted into \(\mathcal C\) below is self-adjoint. Therefore these insertions annihilate the trace contribution of \(TM_1\): the zero mode of \(Tv\), \(v\in M_1\), is skew-adjoint, and two is invertible. For arbitrary \(w\in M_2\), one may consequently replace it by the integral quasiprimary
\[
p(w)=w-\tfrac12TL_1w.
\tag{22}
\]
For the remainder of the calculation take \(L_1w=0\) and write \(W_r=w_{r+1}\). The weight-two commutator gives
\[
[B_+,W_0]=2W_2U^2,\qquad
Z_w:=[C,W_0]=W_{-1}E-TW_1.
\tag{23}
\]
These are actual ordinary mode polynomials. In particular
\([P,W_0]=CZ_w+Z_wC\), with no assumption that \(W_0\) preserves the two Casimir blocks.

Let \(w_h=P_hW_0P_h|_{S_h}\), and define the compressed covariance defect
\[
\Delta_{w,h}=w_h a_h-a_h w_{h+6}:S_{h+6}\longrightarrow S_h.
\]
Using (7) also for \(W_0\), its exact ordinary-mode expression is
\[
\boxed{
\Delta_{w,h}
=P_h\bigl(
-2W_2U^2-Z_w(2-C)K_++K_+(2-C)Z_w
\bigr)P_{h+6}.
}
\tag{24}
\]
Indeed, expand
\[
PW_0PB_+P-PB_+PW_0P
=P[W_0,B_+]P-PW_0QB_+P+PB_+QW_0P
\]
and apply the two regular-block inverses from (7). This proves (24) as an operator identity, rather than only after taking a trace.

In old residue two, (24) simplifies further:
\[
\boxed{
\Delta_{w,h}
=P_h\bigl(-2W_2U^2-W_{-1}A+L_5W_1\bigr)P_{h+6},
\qquad h\equiv2.
}
\tag{25}
\]
Here \(W_1P\) is \(E\)-closed in old residue one, so \(CW_1P=0\). Thus \(QW_0P=-TW_1P\) and \(PW_0Q=-PW_{-1}E\). Inserting (11), and using \(PT=0\) at the output grade, gives (25).

Define the actual inserted compressed return and its transport correction by
\[
\mathcal U_{s,h}
=\mathcal C_{s,h}(b_{h-6}a_{h-6}),
\qquad
\langle\Gamma_{s,h},\bar w\rangle
=\operatorname{Tr}_{S_{h+6}}(b_h\Delta_{w,h}).
\tag{26}
\]
The latter is an actual OPE contraction in \(U_s\), because rectangular cyclicity gives
\[
\Gamma_{s,h}
=\mathcal C_{s,h}(a_hb_h)
-\mathcal C_{s,h+6}(b_ha_h).
\tag{27}
\]
It cannot be omitted for a general inserted state. At \(w=\omega\), however, (24) has \(Z_\omega=0\) and \(U^3=0\), so
\(\langle\Gamma_{s,h},\bar\omega\rangle=0\).

## Full state-valued interface

For \(h=3a+r\), \(r=1,2\), put
\(\kappa_h=n+a+\delta_{r,2}\). Compress the actual operator identity
\([B_+,B_-]=\kappa_hI+rP_2\), and apply (19). Equations (8) and (27) prove
\[
\boxed{
\begin{aligned}
\mathcal U_{s,h+6}-\mathcal U_{s,h}
+\Gamma_{s,h}
+\mathcal C_{s,h}(\mathcal V_h^+-\mathcal V_h^-)
={}&\kappa_h\mathcal C_{s,h}(P)\\
&+r\,\mathcal C_{s,h}(PP_2P).
\end{aligned}
}
\tag{28}
\]
The right insertion is \(PP_2P\); it cannot be replaced by an intersection rank or, for general \(w\), by \(PP_2\).

In residue two, (14) turns this into
\[
\boxed{
\begin{aligned}
\mathcal U_{s,h+6}-\mathcal U_{s,h}+\Gamma_{s,h}
={}&(n+a)\mathcal C_{s,h}(P)
+2\mathcal C_{s,h}(PP_2P)\\
&+\mathcal C_{s,h}(N_{5,h})
+\mathcal C_{s,h}(N_{7,h}).
\end{aligned}
}
\tag{29}
\]
Evaluating at \(\omega\), and dividing by the unit \(h\bmod3\), recovers (15).

At the critical grade \(h=n\), sum (28) or (29) over the actual layers and use
\[
\sum_s\mathcal C_{s,n}(P)
=\bar\kappa_n-\sum_s\mathcal C_{s,n}(Q).
\tag{30}
\]
Thus the full holomorphic relation is retained, with its regular contribution explicit. The sums involve only finitely many layers in the finite grades appearing in these formulas. If \(S_h=0\), all products factoring through it in (26)–(28) vanish.

The remaining universal cancellation is now an identity involving the inserted lower returns, the covariance term \(\Gamma\), and the outgoing compressed return. Equation (21) controls the uninserted sum; it does not by itself identify these additional coevaluations. The nonzero regular return in the companion note prevents setting their entire complementary channel to zero.

The mixed formulas, regular inverses, edge correction, and state-valued cyclicity have the direct derivations above. Four new restricted-PBW checks verified the two residue-two complementary identities, the edge correction, and the adjoint relation on the universal \(E\)-closed weight-two Steinberg input. Another 375 matrix coefficient comparisons verified the mixed-block inverses, complementary products, and covariance formula with a nonzero square-zero regular Casimir. All passed. Auxiliary symbolic normal ordering also retained the scalar term \(H-H^2\) in the positive complementary trace polynomial and no scalar term in the negative one. No unchanged certificate or VOA-family divisibility calculation was rerun.
