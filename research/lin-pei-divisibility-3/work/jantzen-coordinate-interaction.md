# Coordinate and OPE interaction between the original Gram layers

Eleventh-batch research, 2026-10-28. The perfect Gram layers retain the original mode traces, but their interaction is not a vertex algebra structure on their direct sum. Actual state products have a maximum-depth bound, rather than the additive bound needed for a state Rees algebra. Positive-coordinate transport has a further obstruction: it preserves the first Frobenius kernel, but can move a state to a lower reduced Gram layer under the full coordinate group. The missing maps have an explicit adjoint description in terms of the original restricted conformal creation operator.

The original stress creation and annihilation maps remain integral on the reflected Rees **module**. Promoting the divided stress to a Rees **state**, or extending its literal trace there, restores the original selected denominator. Thus these constructions preserve the arithmetic obstruction instead of proving its vanishing. A new trace identity does extend the original central-ideal annihilation to coordinate-decorated returns; that identity is still blind to the selected divided stress.

These are author derivations awaiting independent review. The [original Gram-module construction](residual-form-trace-obstruction.md), [full integral coordinate action](integral-coordinate-action.md), and [restricted conformal state](restricted-conformal-tail.md) are accepted input. The companion [coordinate calculation](jantzen-coordinate-extension.md) proves the finite-jet estimate and gives the explicit failure of full coordinate preservation. The [reflected Rees comparison](interlayer-selected-propagator.md) supplies the original mixed coevaluation. No unitarity, perfect integral seed, or rationality of a residual quotient is assumed.

## The original filtration and its two meanings

Let \(R\) be a DVR with uniformizer \(\pi\), residue field \(k\) of characteristic \(p=2\) or \(3\), and \(e_p=v_\pi(p)\). Let \(S\) be the accepted full-coordinate integral seed, with normalized invariant form \(B\) and generic central charge \(c=24n\). Define

\[
S_h^{[r]}=\{x\in S_h:B(x,S_h)\subset\pi^rR\},\qquad
F_h^r=(S_h^{[r]}+\pi S_h)/\pi S_h,\qquad
J_h^r=F_h^r/F_h^{r+1}.
\tag{1}
\]

The distinction between \(S^{[r]}\) and \(F^r\) is essential. Failure to preserve the integral lattice \(S^{[r]}\) does not by itself prove failure to preserve the reduced flag \(F^r\): an anomalous output can still lie in \(\pi S\). The companion note contains separate examples for these two statements.

Every original mode and its original adjoint preserve \(S^{[r]}\). Divided translation and divided \(L_1\) have the same property. Consequently \(F^r\) is a homogeneous Hasse-stable vertex ideal of \(\bar S=S/\pi S\). The perfect module form on \(J_h^r\) is

\[
b_r(\bar x,\bar y)=\pi^{-r}B(x,y)\pmod\pi.
\tag{2}
\]

Each \(J^r\) is an actual module for \(B_1=\bar S/(c_p)\), and the original trace is the finite grade-by-grade sum of these module traces. This does not identify the state space of \(B_1\), the original regular module \(\bar S\), and \(\bigoplus_rJ^r\).

## The actual product has maximum depth

For all \(r,s\geq0\), all modes \(m\), and all original homogeneous inputs,

\[
\boxed{(S^{[r]})_mS^{[s]}\subset S^{[\max(r,s)]},\qquad
(F^r)_mF^s\subset F^{\max(r,s)}.}
\tag{3}
\]

The bound by \(s\) follows because every original left mode preserves the pairing lattice. The bound by \(r\) follows from integral skew symmetry: every coefficient of \(Y(x,z)y=e^{zT}Y(y,-z)x\) is a finite sum of divided translations of modes acting on \(x\in S^{[r]}\). Intersecting the two bounds gives (3). This argument retains the actual Hasse descendants.

For a fixed \(r\), the ideal quotient \(F^r/F^{r+1}\) therefore has its inherited nonunital vertex operation. For distinct depths \(r>s\), there is in general no induced product

\[
J^r\otimes J^s\longrightarrow J^r:
\tag{4}
\]

changing the second input by an element of \(F^{s+1}\) need not change the output by \(F^{r+1}\). The canonical operation with this target is instead

\[
(F^r/F^{r+1})\otimes(\bar S/F^{r+1})
\longrightarrow F^r/F^{r+1},
\tag{5}
\]

with the full filtered extension in the second input retained. Formula (5) is an actual quotient of the original OPE, not an operation defined by choosing a splitting of the layer sequence.

The pairing (2) is an invariant **module** pairing. For \(r>0\), \(J_0^r=0\), so it cannot be recovered as a normalized vacuum coefficient of the internal operation of \(J^r\). In particular, the nonunital operation just described does not turn the orthogonal sum of the \(J^r\) into a VOA with its perfect module pairing as the original state form.

There is an immediate physical counterexample to additive depth. Assume for this paragraph that \(n\in R^\times\), set \(s=v_\pi(12)>0\), and write \(12=\pi^s\varepsilon_{12}\) with \(\varepsilon_{12}\in R^\times\). The accepted integral functional \(e_\omega=\omega/12\) gives

\[
S_2=R\omega\mathbin\perp\ker B(e_\omega,-),\qquad
B(\omega,\omega)=\pi^s\varepsilon_{12}n.
\tag{6}
\]

Thus \(\omega\) has exact Gram depth \(s\), whereas its actual fourth-pole product is

\[
\omega_3\omega=12n\mathbf1=\pi^s\varepsilon_{12}n\mathbf1
\notin S_0^{[2s]}.
\tag{7}
\]

This is the original central contact. It rules out an additive state filtration even when all actual mode actions preserve the filtration as module operators.

## Positive coordinate transport and its first Frobenius part

The full integral action \(U(f)\) preserves the original lattice \(S\) and lowers conformal weight. It need not preserve (1). Its coefficients are integral positive-coordinate operators; their adjoints need not be integral negative-coordinate operators.

For the genuine integral coordinate \(f_a(z)=z+az^3\), put

\[
A_2=[a^2]U(f_a)=\frac{L_2^2-3L_4}{2},\qquad
A_3=[a^3]U(f_a)
=\frac{L_2^3-9L_4L_2+30L_6}{6}.
\tag{8}
\]

These are actual operators preserving \(S\); no arbitrary divided positive mode is substituted for them. The companion note proves the following finite estimate. A coordinate coefficient lowering physical weight by \(d\) satisfies

\[
A(S^{[r]})\subset
S^{[\max(0,r-e_pv_p(\lfloor d/2\rfloor!))]}.
\tag{9}
\]

The Möbius factor contributes no loss, since its coefficients have integral divided-translation adjoints. For the remaining elementary factors, the denominator bound is the displayed factorial. This is a finite coordinate correction; it is not a globally preserved Gram filtration.

There is an actual coordinate-stable replacement on any finite physical window \(M_H=\bigoplus_{h\leq H}S_h\). Set \(\nu_h=v_\pi(\lfloor h/2\rfloor!)\), interpret nonpositive pairing depths as the whole grade, and define

\[
\widetilde S_H^{[r]}
=\bigoplus_{h=0}^H S_h^{[r-\nu_H+\nu_h]}.
\tag{9a}
\]

The factorial inequality \(\nu_h\geq\nu_\ell+\nu_{h-\ell}\) proves that (9a) is preserved by every coordinate and its inverse. It starts at \(M_H\), contains \(S_{\leq H}^{[r]}\), and its depth-\((r+\nu_H)\) piece is contained in \(S_{\leq H}^{[r]}\). This is an integral finite-jet transport, not just a loss estimate.

The correction has an explicit cost for the original current action. An original mode \(A:S_h\to S_\ell\), with both endpoints in this window, satisfies

\[
A\,\widetilde S_{H,h}^{[r]}
\subset
\widetilde S_{H,\ell}^{[r+\nu_h-\nu_\ell]}.
\tag{9b}
\]

Thus the corrected flag need not be a filtration by original \(S\)-modules. Raising physical weight can lower its depth. In its Rees matrix, an original mode acquires the additional factor \(t^{\nu_h-\nu_\ell}\). This nonlinear weight cost is not a scalar normalization of the original physical pairing, and the corrected layers are not the original perfect \(J^r\). The finite coordinate correction therefore supplies a state-bundle filtration while retaining an explicit unresolved current/OPE comparison.

There is nevertheless a genuine residue-field subgroup action. On the first Frobenius kernel of any finite coordinate jet group, the elementary non-Möbius parameters satisfy \(a_m^p=0\). Only exponents below \(p\) survive in each factor, so all their factorial denominators are units. Therefore

\[
\boxed{F^r\text{ is preserved by the first Frobenius kernel of the coordinate jet group}.}
\tag{10}
\]

Equation (10) is about the residue-field flag and \(k\)-group schemes. Over the possibly nonreduced ring \(R/pR\), the same unit-factorial argument preserves the images \((S^{[r]}+pS)/pS\); these are not the perfect residue-field layers \(J^r\). Neither statement supplies full-coordinate descent or a smoothing-parameter stratification. The first possible coordinate term lowering the flag has Frobenius degree \(p\); mixed degree-\(p\) monomials whose individual exponents are below \(p\) have integral adjoints and do not supply this first loss.

Full reduced preservation is actually false for allowed seeds at two. Set \(d_c=v_\pi(c)\) and use the original stress words

\[
\begin{aligned}
X={}&L_{-9}\mathbf1+L_{-6}L_{-3}\mathbf1
+L_{-5}L_{-4}\mathbf1+L_{-4}L_{-3}L_{-2}\mathbf1,\\
Y={}&L_{-5}\mathbf1+L_{-3}L_{-2}\mathbf1.
\end{aligned}
\tag{11}
\]

The exact calculation in the companion note gives

\[
A_2X=-3(c-27)Y.
\tag{12}
\]

The coefficient is a unit above two. The original grade-five Virasoro Gram matrix in the displayed two-word basis is

\[
c\begin{pmatrix}10&4\\4&c+6\end{pmatrix},
\tag{13}
\]

with both elementary valuations \(d_c+e_2\). The finitely many other generator words can be scaled within the accepted full-coordinate seed construction so that \(X\in S_9^{[d_c+2e_2]}\), while no lift of \(\bar Y\) lies in \(S_5^{[d_c+e_2+1]}\). In particular, (12) genuinely lowers the reduced flag, not merely an integral lift. This is a universal stress-word mechanism in actual target seeds, rather than a survey of VOA families.

## The lowering map is paired with an actual central creation map

For \(p=2,3\), let \(A_p\) be the corresponding operator in (8), and define its integral numerator adjoint

\[
Z_p=(p!A_p)^\dagger.
\tag{14}
\]

Explicitly,

\[
Z_2=L_{-2}^2-3L_{-4},\qquad
Z_3=L_{-2}^3-9L_{-2}L_{-4}+30L_{-6}.
\tag{15}
\]

The operators \(A_p\) lower physical weight by \(2p\); \(Z_p\) raises it by \(2p\). Put \(p!=\pi^{e_p}\epsilon_p\), with \(\epsilon_p\in R^\times\). Since \(A_p\) preserves \(S\), adjunction gives the exact integral bounds

\[
Z_pS^{[r]}\subset S^{[r+e_p]},\qquad
A_pS^{[r+e_p]}\subset S^{[r]}.
\tag{16}
\]

Thus there are canonical opposite-depth symbols

\[
z_{p,r}:J_h^r\longrightarrow J_{h+2p}^{r+e_p},\qquad
a_{p,r}:J_{h+2p}^{r+e_p}\longrightarrow J_h^r.
\tag{17}
\]

Their precise adjunction is

\[
\boxed{
b_r(a_{p,r}x,y)
=\bar\epsilon_p^{-1}b_{r+e_p}(x,z_{p,r}y).
}
\tag{18}
\]

Indeed, divide \(B(A_px,y)=B(x,Z_py)/p!\) by \(\pi^r\). The two sides become exactly the two forms in (18). No newly chosen form or inverse Gram matrix is used.

Modulo \(p\), (15) becomes the actual restricted conformal operator

\[
\bar Z_p=P_{-2}
=L_{-2}^p-\mathbf1_{p=2}L_{-4}
=(c_p)_{-1}.
\tag{19}
\]

The last equality is the full field identity for the accepted restricted state, including its negative modes. Thus the first Frobenius coordinate correction is paired with the central ideal's **off-layer** creation action. That action is zero on each separate diagonal module \(J^r\), but need not be zero between different layers. Formula (12) and perfectness show that such off-layer data are genuinely present.

When \(e_p=1\), (18) detects the entire first possible downward symbol: \(A_p\) preserves the reduced filtration at this order if and only if all \(z_{p,r}\) vanish. When \(e_p>1\), (18) controls the largest possible jump. Smaller jumps retain intermediate \(\pi\)-adic data and cannot be reconstructed merely from the residue-field layers. In particular, replacing ramified precision by one residue-field step loses information even in this finite coordinate calculation.

Rectangular trace cyclicity applies to (17):

\[
\operatorname{Tr}_{J_h^r}(a_{p,r}z_{p,r})
=\operatorname{Tr}_{J_{h+2p}^{r+e_p}}(z_{p,r}a_{p,r}).
\tag{20}
\]

This is an actual equality of interlayer returns. It neither identifies the two spaces nor forces the trace of \(L_0\) on a selected physical grade to vanish.

## Coordinate-decorated central returns still have zero trace

There is a stronger exact extension of the original central-ideal trace calculation. Work over \(k\), retaining the original regular module \(\bar S\), and write \(Z=(c_p)_{-1}=P_{-2}\). For every full positive coordinate \(f(z)=a_1z+\cdots\),

\[
\boxed{U(f)ZU(f)^{-1}=a_1^{2p}Z.}
\tag{21}
\]

To prove (21), use the actual conjugation of the Virasoro mode \(L_{-2}\). The central coefficient is zero in the residue field, and

\[
U(f)L_{-2}U(f)^{-1}=\sum_{j\geq-2}\alpha_jL_j,
\qquad\alpha_{-2}=a_1^2.
\]

Restricted central elements are additive and Frobenius-semilinear under this vector-field substitution. Hence the conjugate of \(P_{-2}\) is \(\sum_{j\geq-2}\alpha_j^pP_j\). For \(j\geq0\), \(P_j=0\) by the actual positive-coordinate restricted action; \(P_{-1}=0\) by divided translation. Only \(j=-2\) remains. This proof uses the original full action and all its mode identities, rather than treating \(Z\) as a scalar variable.

For tangent-to-identity coordinates, every coefficient of \(U(f)\) consequently commutes with \(Z\). In particular,

\[
[\bar A_p,Z]=0.
\tag{22}
\]

Both sides act on the entire original reduced state space. The resulting closed return has zero original trace on every physical grade:

\[
\operatorname{Tr}_{\bar S_h}(\bar A_pZ)
=\operatorname{Tr}_{\bar S_h}(Z\bar A_p)
=\operatorname{Tr}_{\bar S_{h-2p}}(\bar A_pZ)=0,
\tag{23}
\]

by iterating to a negative grade. The argument is rectangular cyclicity, not nilpotence of a matrix. More generally, the same argument applies to any homogeneous closed return containing a positive power of \(Z\), built from original modes and tangent coordinate coefficients: \(Z\) commutes with every other factor, and moving it around the trace lowers the trace grade. A scaling factor only multiplies the recurrence by its explicit unit power.

Thus the original residual evaluator continues to annihilate these coordinate-decorated central returns. The equality includes the interlayer corrections; discarding them is unnecessary and would not justify a stronger conclusion. In particular, this complete trace relation does not provide an additional congruence for \(nD\).

Equations (21)–(23) also hold directly over \(R/pR\). The restricted field identities and coordinate conjugation are universal in characteristic \(p\), and the original graded pieces \(S_h/pS_h\) remain finite free over that possibly nonreduced ring. Rectangular cyclicity is valid there. This is a direct original-module trace statement; it does not use a decomposition into residue-field Jantzen layers and does not identify precision modulo \(p\) with precision modulo \(\pi\).

## The stress bridge in the original Rees module

Return to \(n\in R^\times\), \(12=\pi^s\varepsilon_{12}\), and the original selected state \(\tau=D\omega/12\). Use the canonical reflected Rees ring

\[
\mathscr A=R[t,v]/(tv-\pi),
\]

where \(v\) is a Rees parameter and is not the external coefficient-pushout basis \(u\) used elsewhere. The first stress basis is \(t^{-s}\omega\). The actual original mode actions give the finite bridge

\[
L_{-2}\mathbf1=t^s(t^{-s}\omega),\qquad
L_2(t^{-s}\omega)=v^s\varepsilon_{12}n\mathbf1.
\tag{24}
\]

Both coefficients belong to \(\mathscr A\). At its closed node \(t=v=0\), both arrows disappear, while the perfect stress-layer norm remains \(\varepsilon_{12}n\). The original module before specialization retains the arrows and their product \(\pi^s\varepsilon_{12}n\).

There is no corresponding state Rees algebra: the fourth-pole product of the proposed state \(t^{-s}\omega\) with itself is

\[
(t^{-s}\omega)_3(t^{-s}\omega)
=\varepsilon_{12}n(v/t)^s\mathbf1,
\tag{25}
\]

which is not regular in \(\mathscr A\). This is (7) in the actual Rees family. The mixed reflected pairing is regular because it uses a different second leg; replacing that leg by the first is exactly the forbidden physical cap substitution.

The literal original critical trace on this proposed state is

\[
\operatorname{Tr}_{S_n}o(t^{-s}\omega)=nD\,t^{-s}.
\tag{26}
\]

Its regularity requires \(v_\pi(nD)\geq s\), the local target. Multiplying a reflected lift by an extra power of \(t\) regularizes a different state map, not (26). The two-selected-leg cap similarly retains \(nD^2/12\), as computed in the reflected Rees note.

The full integral coordinate law of the actual bounded dual is nevertheless regular:

\[
U(f)e_\omega=a_1^2e_\omega+n\beta(f)\mathbf1,
\qquad
U(f)\tau=a_1^2\tau+nD\beta(f)\mathbf1,
\qquad
\beta(f)=\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}.
\tag{27}
\]

For an integral coordinate, \(\beta(f)\) is integral, so (27) imposes no divisibility on \(D\). The selected denominator appears when the original trace or physical same-leg cap is evaluated, or when a divided logarithmic/projective comparison is made. It cannot be obtained by calling an ordinary integral coordinate transition a divided one.

## What a global scalar comparison must still supply

The actual aggregate \(\bar S\), and the full-coordinate cofinite quotient \(B_M\), retain the OPE and coordinate corrections above. The diagonal module trace realization \(\bigoplus_rJ^r\) retains every original ordinary mode trace but does not carry their original creation maps, their full positive-coordinate transport, or their original same-leg physical cap.

Consequently, a genus-two scalar Hodge section with separating boundary equal to the square of the original genus-one character cannot be inferred by gluing the separate perfect module forms. Such a section remains a meaningful weaker target than full perfect sewing. It would have to be produced from an aggregate source that controls (5), the lowering map (18), and the physical pole (25), with the actual holomorphic state relations and nonvacuum residual channels retained.

The new coordinate-decorated identity (23) eliminates the central return itself, but not the divided stress trace (26). No vanishing of the selected coefficient, no regularization of the original same-leg cap, and no universal Lin–Pei divisibility theorem has been proved here.
