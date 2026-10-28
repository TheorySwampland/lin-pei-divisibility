# Cyclic node propagation with the full insertion

The functional-dual node propagator has a canonical ternary Tate image on the curve with parameter \(Q=q^3\). Cyclic contraction gives an exact three-point trace comparison, including every raising and lowering mode. Its divided trace difference is an integral exterior-power polynomial of the actual finite node operator.

The nonlinear operation retains a Ward contact and does not automatically descend through the primal current quotient. After polarization toward an invariant-form dual insertion and vacuum normalization, it acts on the positive-\(q\) fractional trace residue by an invertible integral triangular operator. It removes no nonzero residue in that positive-\(q\) carrier. Constant vacuum contacts behave differently and must be retained. These are new author derivations, without an independent-review claim. The [entry](../ENTRY.md) was read in full, and the [integral chiral evaluator](integral-chiral-evaluation.md), [literal node propagator](nodal-twisted-trace.md), and [elliptic sphere contact](elliptic-sphere-contact.md) are inputs.

## Finite node operator

Work over the original characteristic-zero DVR \(R\), with \(S_m\) finite free and literal restricted dual \(S^\vee=\bigoplus_mS_m^*\). Put \(L=L_0\). For a fixed \(q\)-jet use

\[
R_N=R[q]/(q^{N+1}),\qquad P_N=\bigoplus_{m=0}^N S_m.
\tag{1}
\]

Let \(A\) be an actual finite mode word, a finite sum of such words, or the field of a fixed finite-state-support input evaluated between the retained endpoint grades. Its finite matrix is obtained **after** composing the word on \(S\), then restricting its input and output to \(P_N\). Internal returns inside the word can exceed \(N\) and are not discarded. Define

\[
B=Aq^L\in\operatorname{End}_R(P_N)\otimes_R R_N.
\tag{2}
\]

For a field of a homogeneous state \(a\in S_h\), its component between grades \(r\) and \(s\) is the single actual mode \(a_{h-1-(r-s)}\). Thus (2) contains all field modes between the retained endpoints, not just \(o(a)\).

This cutoff computes \(\operatorname{Tr}(B^k)\bmod q^{N+1}\) correctly for each fixed positive \(k\). Each intermediate **cut** grade contributes its own nonnegative power of \(q\); a cut above \(N\) has total exponent above \(N\). The same argument applies to the exterior-power traces below. This does not license truncating the internal modes of \(A\) before composing them.

## Canonical propagator under the cubic map

Write the original coevaluation as

\[
c_m=\sum_i e_{m,i}\otimes e_m^i\in S_m\otimes_R S_m^*,
\qquad \Delta_N(q)=\sum_{m=0}^Nq^mc_m.
\tag{3}
\]

Under the natural regrouping of physical and functional factors, the propagator of \(S^{\otimes3}\) is

\[
\Delta_{S^{\otimes3},N}(q)=\Delta_N(q)^{\otimes3}\pmod{q^{N+1}}.
\tag{4}
\]

Let \(\Gamma\) denote the cubic Tate diagonal, and put \(A_3=R/3R\). The [universal Tate vertex construction](ternary-tate-moonshine.md) identifies the compressed physical and literal dual modules with \(F^*(S/3S)\) and its ordinary linear dual. The perfect pairing here is the canonical pairing with \(S^\vee\); no perfect invariant form is assumed.

In a homogeneous basis, every nonconstant cyclic triple in (4) is a norm. The surviving tensor is

\[
\boxed{
[\Delta_N(q)^{\otimes3}]
=\sum_{3m\le N}q^{3m}\sum_i
\Gamma(e_{m,i})\otimes\Gamma(e_m^i)
=\Delta_{F^*S}(Q),\qquad Q=q^3.
}
\tag{5}
\]

The result is canonical despite the basis used to calculate it: the surviving sum is the canonical coevaluation of the Frobenius-base-changed finite free module and its literal dual.

For an actual homogeneous mode word \(T\) of degree \(d\), the original relation

\[
q^{d_+}(T\otimes1)\Delta_N(q)
=q^{d_-}(1\otimes T^{\mathsf t})\Delta_N(q)
\tag{6}
\]

becomes the same relation at \(Q\) on (5), with \(T\) replaced by its Frobenius-base-changed action. For a state mode this action is supplied by

\[
\Gamma(a)_{3r+2}\Gamma(v)=\Gamma(a_rv).
\tag{7}
\]

Its old grading shift is \(3d\), so the matched powers are \(q^{3d_+},q^{3d_-}\). The complete opposite-mode descendant sum is transported by the same rule for divided \(L_1\). This agrees with the branch map \(X=x^3,Y=y^3,Q=q^3\) and logarithmic Cartier trace used in [the chiral Frobenius calculation](ternary-chiral-frobenius.md#coordinate-and-node-normalization). No opposite-branch descendant term is omitted.

The physical vacuum normalization is exact:

\[
q^{-3n}\Delta_{F^*S}(q^3)=Q^{-n}\Delta_{F^*S}(Q).
\tag{8}
\]

An integral lift of (5) has the form diagonal lift plus \(N\Pi\). Its norm preimage \(\Pi\) depends on cyclic orbit representatives. Discarding it is valid in Tate degree zero; dividing an integral formula by three requires retaining its evaluated contribution.

## Full cyclic trace and the insertion point

Let \(\sigma\) be the right cyclic permutation on three physical factors. Canonical contraction with the original three propagators gives

\[
\boxed{
\operatorname{Tr}_{S^{\otimes3}}
\bigl(\sigma(A_1q_1^L\otimes A_2q_2^L\otimes A_3q_3^L)\bigr)
=\operatorname{Tr}_S(A_3q_3^L A_2q_2^L A_1q_1^L).
}
\tag{9}
\]

For homogeneous degrees \(d_1,d_2,d_3\) summing to zero, and \(Q=q_1q_2q_3\), its right side is

\[
q_2^{d_1}q_3^{d_1+d_2}
\sum_mQ^m\operatorname{Tr}_{S_m}(A_3A_2A_1).
\tag{10}
\]

Each nonzero summand has actual intermediate cut grades \(m,m+d_1,m+d_1+d_2\), all nonnegative. Its weight before rewriting is \(q_1^m q_2^{m+d_1}q_3^{m+d_1+d_2}\). Formula (10) introduces no illicit negative power into the actual propagator; its apparent Laurent prefactor records the changed cut.

For the full normalized fields \(\mathcal Y(a,z)=z^{\operatorname{wt}a}Y(a,z)\), equation (9) at equal \(q_i=q\) becomes

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{S^{\otimes3}}
\bigl(\sigma(\mathcal Y(a_1,z_1)\otimes\mathcal Y(a_2,z_2)\otimes\mathcal Y(a_3,z_3))q^{L^{(1)}+L^{(2)}+L^{(3)}}\bigr)\\
&\qquad=\operatorname{Tr}_S\bigl(
\mathcal Y(a_3,z_3)\mathcal Y(a_2,qz_2)\mathcal Y(a_1,q^2z_1)q^{3L}
\bigr).
\end{aligned}}
\tag{11}
\]

The ordering on the right determines the annular expansion. Equation (11) uses the actual mode identity \(q^L\mathcal Y(a,z)q^{-L}=\mathcal Y(a,qz)\); it is more than a character substitution.

## Integral Witt correction with all modes

For every finite node operator (2), Newton's third identity gives

\[
\boxed{
\mathcal W_3(B)
=\frac{(\operatorname{Tr}B)^3-\operatorname{Tr}(B^3)}3
=\operatorname{Tr}(B)\operatorname{Tr}(\Lambda^2B)
-\operatorname{Tr}(\Lambda^3B)
\in R_N.
}
\tag{12}
\]

The last expression defines the integral polynomial; it uses neither division in \(R_N\) nor a chosen lift of Frobenius on \(R\). It is basis independent and compatible with reducing the \(q\)-jet. Exterior powers here are finite linear-algebra carriers of the actual mode operator, not newly asserted VOAs.

For a homogeneous state \(a\), put \(A=\mathcal Y(a,1)\) between the finite endpoint grades. Then \(\operatorname{Tr}(Aq^L)=\mathsf Z(a;q)\), while

\[
\operatorname{Tr}((Aq^L)^3)
=\operatorname{Tr}_{S^{\otimes3}}
\bigl(\sigma\,o_{S^{\otimes3}}(a^{\otimes3})q^{L^{(1)}+L^{(2)}+L^{(3)}}\bigr).
\tag{13}
\]

The second equality retains all degree triples of the field. Write \(A=\sum_dA_d\), with \(A_d\) raising degree by \(d\), and set

\[
T(d_1,d_2,d_3;q)
=\operatorname{Tr}(A_{d_3}q^L A_{d_2}q^L A_{d_1}q^L).
\tag{14}
\]

Only triples with sum zero contribute. Cyclic rotation preserves (14), including its changed starting-grade weight. The only length-one orbit is \((0,0,0)\). Hence

\[
\boxed{
\operatorname{Tr}((Aq^L)^3)
=\operatorname{Tr}(o(a)^3q^{3L})+3\mathcal R_{\mathrm{mode}}(a;q),
}
\tag{15}
\]

where

\[
\mathcal R_{\mathrm{mode}}(a;q)
=\sum_{\substack{[(d_1,d_2,d_3)]_{C_3}\\d_1+d_2+d_3=0,\ (d_1,d_2,d_3)\ne0}}
T(d_1,d_2,d_3;q).
\tag{16}
\]

At each retained jet this is a finite integral sum of actual returns. Consequently

\[
\mathcal W_3(\mathcal Y(a,1)q^L)
=\mathcal W_3(o(a)q^L)-\mathcal R_{\mathrm{mode}}(a;q).
\tag{17}
\]

The same formulas apply coefficientwise to a finite-state-support formal input \(a(q)\). Replacing its full field by its zero mode before dividing by three would discard precisely (16).

## Ward contact of the nonlinear operation

The first polarization of (12) in an actual matrix direction \(C\) is

\[
\boxed{
\mathrm D\mathcal W_3(B)[C]
=(\operatorname{Tr}B)^2\operatorname{Tr}C
-\operatorname{Tr}(B^2C).
}
\tag{18}
\]

Retain an actual two-edge mode path \(X:S_s\to S_r\), \(Y:S_r\to S_s\), and put \(M=\max(r,s)\). Its weighted bar boundary has trace-zero matrix image

\[
C=q^M\operatorname{diag}(XY,-YX)
\tag{19}
\]

on the two endpoint grades. This is exactly the image of [the weighted source boundary](nodal-twisted-trace.md#integral-twisted-trace-evaluator), with its endpoint trace weights already included. Formula (18) gives

\[
\boxed{
\mathrm D\mathcal W_3(B)[C]
=-q^M\operatorname{Tr}_{S_s}
Y\bigl((B^2)_{rr}X-X(B^2)_{ss}\bigr).
}
\tag{20}
\]

For the full field matrix, \((B^2)_{rr}\) contains all returns through intermediate cut grades; it is not the square of \(B_{rr}\). If \(A_{rk}:S_k\to S_r\) is the actual field component, then

\[
(B^2)_{rr}=\sum_kq^{r+k}A_{rk}A_{kr}.
\tag{21}
\]

Equations (20)–(21) are the complete inserted Ward contact. Ordinary trace annihilates (19), but its nonlinear Witt correction does not automatically do so. The full primal trace evaluator, even with its holomorphic rank-one torsionfree quotient, does not by itself make (12) a function on that quotient. The original path source and its Ward map remain necessary.

## The holomorphic row and its norm contribution

Use the elliptic lift of the finite holomorphic circle witness,

\[
W_\alpha(q)=\alpha\omega+\sum_{m\ge1}q^m w_m,
\qquad\mathsf Z(W_\alpha(q);q)=0.
\tag{22}
\]

The selected leading term uses \(\omega\in O(V_K)\) and the retained clearing scalar. Each \(w_m\) is an actual finite combination of seed states in the chosen jet. For its zero-mode sector put

\[
A_0(q)=\alpha L+C_0(q),\qquad
C_0(q)=\sum_{m\ge1}q^m o(w_m),\qquad Q=q^3.
\tag{23}
\]

All operators in (23) preserve degree, so \(L\) commutes with them. The full cyclic trace has the exact expansion

\[
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl((\mathcal Y(W_\alpha(q),1)q^L)^3\bigr)
={}&\alpha^3\operatorname{Tr}(L^3Q^L)
+\sum_{m\ge1}q^{3m}\operatorname{Tr}(o(w_m)^3Q^L)\\
&+3\bigl(\mathcal R_\alpha(q)
+\mathcal R_{\mathrm{mode}}(W_\alpha(q);q)\bigr),
\end{aligned}}
\tag{24}
\]

where

\[
\begin{aligned}
\mathcal R_\alpha(q)
={}&\alpha^2\operatorname{Tr}(L^2C_0(q)Q^L)
+\alpha\operatorname{Tr}(LC_0(q)^2Q^L)\\
&+\sum_{\substack{[(r,s,t)]_{C_3}\\r,s,t\ge1,\ (r,s,t)\text{ not constant}}}
q^{r+s+t}\operatorname{Tr}(o(w_t)o(w_s)o(w_r)Q^L).
\end{aligned}
\tag{25}
\]

Every term is finite at each retained jet. These two return sums give an explicit full-mode evaluation of the norm contribution discarded by the cubic Tate diagonal. The trace-zero identity (22) and (12) imply that the left side of (24) is divisible by three. They do not make the return sums zero, nor replace \(\alpha^3\) by a unit. The [coherent cube calculation](ternary-cyclic-cube-homotopy.md#the-divided-cube-scalar-comparison) retains the integral secondary source before this trace evaluation.

## Dual polarization preserves the positive residue

Let \(b\) be a positive-weight generic-fiber state whose original invariant-form dual class is retained; one may take \(b\in S_2^\#\). Write

\[
P(q)=\operatorname{Tr}_S q^L,\qquad
Z_b(q)=\operatorname{Tr}_S(o(b)q^L),\qquad
g_b(q)=P(q)^{-1}Z_b(q).
\tag{26}
\]

The series \(g_b\) has zero constant coefficient. The original evaluator defines its residue modulo \(R_N\), as in [the finite dual trace ideal](integral-chiral-evaluation.md#the-actual-finite-ideal-of-dual-trace-values).

Polarize the **full-field** operation at the vacuum: take \(B=q^L\), with variation \(\mathcal Y(b,1)q^L\). Since \(B\) is diagonal in the energy grading, its linear trace variation selects exactly the zero mode. Equation (18) becomes

\[
\mathrm D\mathcal W_3(q^L)[\mathcal Y(b,1)q^L]
=P(q)^2Z_b(q)-Z_b(q^3).
\tag{27}
\]

After the actual vacuum normalization put

\[
U(q)=\frac{P(q^3)}{P(q)^3}\in R_N^\times,\qquad
\varphi(f)(q)=f(q^3).
\]

Then the exact linear operation is

\[
\boxed{
P(q)^{-3}\mathrm D\mathcal W_3(q^L)[\mathcal Y(b,1)q^L]
=g_b(q)-U(q)g_b(q^3)
=(1-U\varphi)g_b.
}
\tag{28}
\]

The operator \(U\varphi\) raises every positive \(q\)-order by at least a factor of three. Consequently

\[
\boxed{
(1-U\varphi)^{-1}
=\sum_{k\ge0}(U\varphi)^k
}
\tag{29}
\]

is finite at every jet. Both maps preserve \(qR_N\), so they induce inverse \(R\)-linear automorphisms of

\[
qK[q]/(q^{N+1})\;\big/\;qR[q]/(q^{N+1}).
\tag{30}
\]

Thus (28) preserves the exact annihilator of every observed positive-\(q\) dual trace residue. Its first nonintegral coefficient remains unchanged, since the substituted term only uses smaller coefficient indices. This does not assert that the original trace observation is injective on \(S_2^\#/S_2\); it asserts that the cyclic Witt comparison adds no kernel on its positive-\(q\) image.

For \(e=\omega/12\), the selected polarization is

\[
\boxed{
\mathrm D\mathcal W_3(q^L)[\mathcal Y(e,1)q^L]
=\frac1{12}\,q\frac d{dq}\mathcal W_3(q^L).
}
\tag{31}
\]

The right side is an actual dual-insertion value. Primal integrality of \(\mathcal W_3\) gives integrality of its derivative, but supplies no division by twelve.

## Constant contact and the selected coefficient

The coefficients of \(P\) are rational integers, so

\[
P(q)^3-P(q^3)\in3R[[q]],\qquad U(q)\equiv1\pmod{3R[[q]]}.
\tag{32}
\]

For a residue class \([g]\) killed by three, equation (28) simplifies to

\[
[(1-U\varphi)g]=[g(q)-g(q^3)].
\tag{33}
\]

It therefore preserves every coefficient with index prime to three exactly in \(K/R\). In particular this applies to \(g_e=\pi(e)\), because \(3g_e=(1/4)qP'/P\) is integral at three.

This coefficient statement concerns the normalized trace \(g_e\). The original target is the coefficient \([q^n]Z_e=nD/12\), whereas \([q^n]g_e\) also contains the lower-grade convolution from \(P^{-1}\). Returning to the original physical coefficient must retain that unit and all its lower-grade contributions. No identification of those two coefficient extractions is assumed.

The positive-\(q\) restriction in (30) is essential. For a constant three-torsion residue \(c\in K/R\),

\[
(1-U\varphi)c=c(1-U)=0\quad\text{in }K[[q]]/R[[q]].
\tag{34}
\]

Thus this operation automatically kills a constant three-torsion vacuum contact. The cylinder or logarithmic contact cannot be erased from the source on the ground that its Witt comparison is zero. The [actual elliptic sphere contact](elliptic-sphere-contact.md) supplies that constant with the original physical normalization.

## Vacuum shift and scope

Restore the physical character \(Z(q)=q^{-n}P(q)\). Its Witt correction is \(q^{-3n}\mathcal W_3(q^L)\), and

\[
\frac{Z(q^3)}{Z(q)^3}=U(q).
\tag{35}
\]

The normalized dual operation (28) is unchanged. For the physical propagator \(B=q^{L-n}\), equation (31) reads

\[
\mathrm D\mathcal W_3(B)[\mathcal Y(e,1)q^{L-n}]
=\frac1{12}(q\partial_q+3n)\mathcal W_3(B).
\tag{36}
\]

The \(3n\) term is the full vacuum-shift contact. Substituting cylinder energy and dropping this term would change the physical insertion.

The propagator comparison, full-field cyclic trace, exterior-power correction, and Ward contact are automatic for every supplied integral VOA model. Holomorphicity supplies the particular row (22) and the generic rank-one current quotient. Neither use identifies the nonlinear correction with a primal current boundary or extends the evaluator to the marked dual. The norm returns (24) and the Ward contact (20) must be included in such a comparison. No ternary divisibility proof is claimed.
