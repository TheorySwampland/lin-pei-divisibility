# The complete marked return trace

Fourteenth-batch author derivation, 2026-10-28; awaiting independent review. The complete outgoing-current commutator has a definite original multipoint trace. Its two branch returns carry equal scalar values, and their sum retains the original coefficient-kernel numerator. The integral frame and vacuum contribution is also explicit. The differentiated full holomorphic witness now acts in the actual marked domain, with a complete mode realization and current correction. These identities transport the selected obstruction; an additional holomorphic relation is still required to make it vanish.

The [entry](../ENTRY.md) was reread in full. The [completed divided-current source](normal-divided-current-relation.md#the-literal-other-mark-creation-terms), the preceding [local scalar contact](noninner-separating-trace.md#the-original-scalar-return), and the [actual coefficient cell](coefficient-kernel-derived-trace.md) are accepted inputs and are not counted again as new work. The original physical pairing, one-selected-leg domain, full holomorphic witness, clearing scalar, lower-grade return and nonvacuum channel remain.

## The complete original observation

Work over the original DVR \(R\) above three, with fraction field \(K\), on the active branch \(n\in R^\times\). Retain

\[
A=L_{-2}^2\mathbf1,\qquad
B=T^{[2]}\omega,\qquad e=\omega/12,
\]

\[
u=40(3n+2),\qquad
v=6(252n+31),\qquad
\chi_B=32n(756n+253).
\tag{1}
\]

On the fixed normalization component \(E_0:y^2=x^3-x\), the node is \(O\), the branch marks are \(P_0=(0,0)\) and \(P_\pm=(\pm1,0)\), and the original coordinates are \(z=-x/y\) at \(O\) and \(w=y\) at the branch marks. Write \(\mathcal B_i\) for the full translated creation residue in the accepted source, including its density and coordinate state action, and \(W_i\) for the actual invariant-vector current at \(P_i\).

The complete outgoing-current relation is

\[
\begin{aligned}
d\mathfrak K={}&
\iota_O\!\left(uA/3+(\chi_B-16nv)\mathbf1\right)\\
&-2\sum_{i=\pm}\iota_i(W_i\mathcal B_i;Te).
\end{aligned}
\tag{2}
\]

Every insertion in (2) is in the original one-selected-leg domain \(S^{\otimes3}\otimes L_e\). In particular, \(W_i\mathcal B_i\in S\), whereas the node input remains the actual divided state \(Te\in L_e\). The residue at \(P_0\) is zero by the positive order of the scalar kernel there, not by a scalar trace convention.

Let \(\epsilon_K\) be the original generic multipoint evaluator, including the unchanged second elliptic vacuum and the fixed Hodge frames. Define

\[
\begin{aligned}
b&=\epsilon(A\otimes\mathbf1),&
c_0&=\epsilon(\mathbf1\otimes\mathbf1),\\
s_i&=\epsilon_K\!\left(\iota_i(W_i\mathcal B_i;Te)\right),&
s_{\rm tot}&=s_++s_-.
\end{aligned}
\tag{3}
\]

Here \(b,c_0\in R\), while \(s_i\in3^{-1}R\). The branch state and the node state in \(s_i\) are evaluated together; a one-point trace of the primal branch state is not substituted. Propagation of the other vacuum insertions identifies the first line of (2) with the original values in (3).

The original generic evaluator kills the actual outgoing-current boundary. Applying it to (2) gives

\[
2s_{\rm tot}=\frac{ub}{3}+(\chi_B-16nv)c_0.
\tag{4}
\]

The complete integral endpoint simplifies exactly:

\[
\boxed{\chi_B-16nv=5120n.}
\tag{5}
\]

Thus the complete marked trace is

\[
\boxed{
s_{\rm tot}=\frac{20(3n+2)}3\,b+2560n c_0.
}
\tag{6}
\]

In particular, the quadratic \(n\)-terms in the two integral endpoint coefficients cancel, while the displayed linear vacuum value remains in the original scalar line. It is not omitted from (6) when passing to a relative observation.

## The symmetry of the two branch return

After the finite étale coefficient extension adjoining \(\jmath\) with \(\jmath^2=-1\), the original elliptic curve has the group automorphism

\[
h(x,y)=(-x,\jmath y).
\tag{7}
\]

It exchanges \(P_+\) and \(P_-\), fixes \(O,P_0\), and transforms the actual coordinates and differential by

\[
z\longmapsto\jmath z,\qquad
w\longmapsto\jmath w,\qquad
\eta=\frac{dx}{2y}\longmapsto\jmath\eta.
\tag{8}
\]

The translation trivialization is natural for this group automorphism. Its constant state \(d_3=L_{-2}^3\mathbf1/3\) has weight six and hence acquires \(\jmath^6=-1\). The scalar differential \(z^5\eta\) acquires the same factor. Consequently the actual module-valued current

\[
\mathfrak q=z^5\eta\cdot(d_3)_{\rm tr}
\]

is invariant. Transporting its full creation residue therefore gives

\[
h\mathcal B_+=\mathcal B_-.
\tag{9}
\]

The invariant-vector current has weight one under this transport:
\(hW_ih^{-1}=\jmath W_{h(i)}\). This can also be checked at the node from \(W=T+2L_3+\cdots\): each nonzero mode has the same factor \(\jmath\). The node input \(Te\) has weight three and acquires \(\jmath^3\). Thus the entire return column has factor \(\jmath\jmath^3=1\), and

\[
h\,\iota_+(W_+\mathcal B_+;Te)
=\iota_-(W_-\mathcal B_-;Te).
\tag{10}
\]

The original Hodge evaluator has phase \(\jmath^{12n}=1\) on this component, with the second component unchanged. Its covariance therefore yields

\[
\boxed{s_+=s_-.}
\tag{11}
\]

This equality descends to \(R\), since the coefficient extension is faithfully flat. It retains the entire translated residue at both branch marks; it is not a comparison of selected monomials of their coordinate expansions.

Combining (6) and (11) determines each original multipoint trace:

\[
\boxed{
s_+=s_-=\frac{10(3n+2)}3\,b+1280n c_0.
}
\tag{12}
\]

## The original relative numerator

Keep the actual relative target \((3^{-1}R)/R\), and its specified isomorphism

\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad[x/3]\longmapsto x\bmod3R.
\tag{13}
\]

It is not multiplication by three inside \(K/R\). Equations (6) and (12) give the full coefficient-precision identities

\[
\boxed{
\operatorname{num}_3[s_{\rm tot}]=b\pmod{3R},
\qquad
\operatorname{num}_3[s_\pm]=-b\pmod{3R}.
}
\tag{14}
\]

The accepted residue-field evaluation is \(\bar b=-na_n^2\). Hence

\[
\boxed{
\overline{\operatorname{num}_3[s_{\rm tot}]}=-na_n^2,
\qquad
\overline{\operatorname{num}_3[s_\pm]}=+na_n^2.
}
\tag{15}
\]

The integral vacuum terms in (6) and (12) are retained in the original trace and vanish only under the explicit relative projection in (13). Equality of the two branch returns supplies no additional annihilation: their complete original relative values have the same sign. No nonvanishing is asserted for an eligible VOA, and no injection of coefficient Tor into current homology is used.

## The translated holomorphic witness is in the actual domain

The full literal state witness has the form

\[
\gamma\omega=\sum_s u_s\circ v_s,\qquad 0\ne\gamma\in R.
\tag{16}
\]

An important domain distinction applies to the present mark. Although \(v_s/12\) need not lie in \(L_e\),

\[
\boxed{Tv_s/12\in L_e}
\tag{17}
\]

always does: \(Tv_s=\omega_0v_s\in I_\omega\). The [full marked witness calculation](marked-return-holomorphic-witness.md) therefore differentiates the actual state equation, without a new clearing scalar. Writing \(\delta=T/12\), it obtains

\[
\boxed{
\gamma Te
=\sum_{s,j}\binom{\operatorname{wt}(u_s)}j
\left((\delta u_s)_{j-2}v_s+(u_s)_{j-2}\delta v_s\right).
}
\tag{18}
\]

Every summand contains precisely one selected \(L_e\) input. All state components of (16) remain before applying \(T\). The exact mode iterate of (18) retains both directions of each three-mode return, every intermediate physical grade, and the original nonvacuum witness states.

The [coordinated direct current construction](holomorphic-marked-return.md#an-intrinsic-chain-for-every-fixed-witness) uses actual current labels \(\Gamma_s\), with node action \(a_s\) and branch action \(A_s\). Its complete node identity is

\[
\sum_s a_s v_s=\gamma\omega+\mathcal R_\gamma,
\tag{19}
\]

where \(\mathcal R_\gamma\) includes the original elliptic period and endpoint correction. Put \(b_i=W_i\mathcal B_i\), and retain

\[
J_{\rm ret}=2\sum_i\iota_i(b_i;Te).
\]

Because of (17), the chain

\[
H_{\gamma,\rm ret}
=2\sum_{i,s}[\Gamma_s;\,b_i\otimes Tv_s/12]
\tag{20}
\]

is in the original one-selected-leg domain for every witness. Its differential is the actual full-state identity

\[
\boxed{dH_{\gamma,\rm ret}
=\gamma J_{\rm ret}+P_\gamma+X_\gamma-C_\gamma,}
\tag{21}
\]

with

\[
\begin{aligned}
P_\gamma&=2\sum_i b_i\otimes T\mathcal R_\gamma/12,\\
X_\gamma&=2\sum_{i,s}(A_s b_i)\otimes Tv_s/12,\\
C_\gamma&=2\sum_{i,s}b_i\otimes[T,a_s]v_s/12.
\end{aligned}
\tag{22}
\]

The terms in (22) keep the complete branch tensor. In the last row,
\([T,a_s]v_s=T(a_sv_s)-a_sTv_s\) belongs to \(I_\omega\), so it too has the required domain. These formulas neither divide \(v_s\) as an input nor discard an action at another mark.

Under the original multipoint evaluator, (21) and (4) give the definite trace relation

\[
\boxed{
\epsilon_K(C_\gamma-P_\gamma-X_\gamma)
=\gamma\left(\frac{ub}{3}+5120n c_0\right).
}
\tag{23}
\]

In particular its original relative numerator is \(\gamma u b\bmod3R\), with \(\gamma\) retained. This is the actual holomorphic relation on the completed return, including its cross-action and period terms. It is not a vanishing statement for their sum.

## The integration by parts domain

There is an exact current identity for moving the invariant vector off the branch state. It explains why such a move does not remove \(X_\gamma\) and \(C_\gamma\) without further comparison.

For fixed \(i,s\), put

\[
m_{is}=\mathcal B_i\otimes Tv_s/12.
\tag{24}
\]

This lies in the original coefficient module with two selected legs. Let \(W=W_{\rm br}+W_O\) be the genuine global invariant-vector current on the full marked source. Its node action is

\[
W_O=T+P_O,
\tag{25}
\]

where \(P_O\) is the complete positive-mode tail beginning with \(2L_3\). For a general witness state it is not truncated to its action on the earlier low Virasoro input.

Use the actual degree-two commutator generator in a free current resolution, normalized by

\[
dQ_{\Gamma_s,W}(m)
=[\Gamma_s;Wm]-[W;\Gamma_sm]-[[\Gamma_s,W];m].
\tag{26}
\]

Since \(W_{\rm br}\mathcal B_i=b_i\), its literal consequence is

\[
\boxed{
\begin{aligned}
[\Gamma_s;b_i\otimes Tv_s/12]
={}&dQ_{\Gamma_s,W}(m_{is})
 +[W;\Gamma_s m_{is}]\\
&+[[\Gamma_s,W];m_{is}]
 -[\Gamma_s;W_Om_{is}].
\end{aligned}
}
\tag{27}
\]

All labels in (27) are the actual original global currents. Their coefficient terms can require the two selected legs in (24). Their sum belongs to the original one-selected-leg module because the left side does. No individual term on the right is declared to lie in that smaller domain.

The precise first domain quotient, with other primal factors suppressed, is

\[
\frac{L_{e,\rm br}\otimes L_{e,O}}
{S_{\rm br}\otimes L_{e,O}}
\simeq E_{e,\rm br}\otimes L_{e,O}.
\tag{28}
\]

The class of (24) is \([\mathcal B_i]\otimes Tv_s/12\). The finite-grade coefficient modules are free over \(R\), so this is the actual coefficient quotient. No nonvanishing or current-homology injection is asserted.

Commuting the remaining node translation through the terms of (27) further uses the original input

\[
\mathcal B_i\otimes v_s/12.
\tag{29}
\]

The associated node-domain sequence is

\[
0\longrightarrow L_{e,\rm br}\otimes L_{e,O}
\longrightarrow L_{e,\rm br}\otimes\tfrac13S_O
\longrightarrow L_{e,\rm br}\otimes Q_\omega
\longrightarrow0,
\tag{30}
\]

where \(Q_\omega=S/(3S+I_\omega)\). In the accepted map \(v/3\mapsto v\bmod(3S+I_\omega)\), the actual class of (29) is

\[
\mathcal B_i\otimes\left(v_s/4\bmod(3S+I_\omega)\right).
\tag{31}
\]

Thus the integral factor four from the original \(1/12\) normalization is retained. The node translation kills this quotient because \(Tv_s\in I_\omega\); the branch current sends \(\mathcal B_i\) to the primal state \(b_i\). These facts explain why the doubly transformed input in (20) has the right domain, without supplying either intermediate mixed input as a one-selected-leg chain.

The direct construction (20) has no missing input. The extra domain classes appear only in an attempted integration by parts cancellation. Completing that cancellation requires the actual coefficient/current connecting terms from (28) and (30), with the original pairing and both fractional marks retained. Ordinary cyclicity of a generic-fiber trace does not provide the necessary integral marked comparison.

## The zero-mode weight does not remove the shifted mark

The right-weight divisibility observation also has an exact limit. For a homogeneous \(v\) of weight \(h\), write its energy-indexed mode as \(V_s=v_{h-1-s}\). Translation gives

\[
\boxed{(Tv/12)_{h-s}=-\frac{h-s}{12}V_s.}
\tag{32}
\]

When \(3\mid h\), the zero-energy row \(s=0\) is integral above three. A closed two-point return has a branch mode of energy \(t\) and the node mode of energy \(-t\), however. Its original translated factor is

\[
-\frac{h+t}{12}V_{-t}.
\tag{33}
\]

The nonzero shift \(t\), every reverse return, and the coefficient of the actual elliptic kernel remain. Divisibility of \(h\) alone gives no integrality of (33). Moving the derivative to the branch also retains the first fractional input (29). Neither observation replaces the full multipoint trace by an individual zero mode.

## The remaining holomorphic relation

The complete scalar values (6), (12), and (14) follow from actual Virasoro current, coordinate and symmetry data. They do not constrain the extra nonvacuum returns of a holomorphic witness. The state insertion (18), the actual current chain (20)–(22), and the mode realization in the companion note now identify those additional terms without a domain assumption on \(v_s/12\).

A new cancellation must act on the explicit full sum \(C_\gamma-P_\gamma-X_\gamma\), or its full mode iterate, while preserving the current-domain terms (28)–(31), all lower and upper physical returns, and the original clearing scalar. Equation (23) is the known value which such a relation must respect. A nonunit \(\gamma\) is not cancelled; if it vanishes modulo three, its multiplied relative trace supplies no new constraint on \(b\).

The [finite mode companion](marked-return-holomorphic-witness.md#a-concrete-additional-source-relation-that-would-suffice) makes one sufficient additional relation testable on named words. Its actual marked cyclic chain obeys

\[
b_{\rm cyc}\mathsf C_\gamma
=\gamma\mathsf J_{\rm RET}^{\rm mode}-\mathsf L_\gamma,
\tag{34}
\]

where \(\mathsf L_\gamma\) is the full four-row return table, with the singular products of the actual nonvacuum witness fields, both marked branches, and the physical propagator retained. A sufficient field-dependent certificate would consist of an original primal zero-chain \(\mathsf P\) and integral marked chains \(\mathsf H,\mathsf K\) such that, on the actual torsionfree coefficient lifts,

\[
\mathsf L_\gamma-\gamma\mathsf P=b_{\rm cyc}\mathsf H,
\qquad
\mathsf C_\gamma+\mathsf H=\gamma\mathsf K.
\tag{35}
\]

These are literal identities on the displayed return words, including their current and coordinate completion. They imply
\(\mathsf J_{\rm RET}^{\rm mode}-\mathsf P=b_{\rm cyc}\mathsf K\)
before evaluation, so the original relative trace vanishes. The second identity in (35) is genuine extra coefficient divisibility when \(\gamma\) is a nonunit; it is not inferred from divisibility of a scalar trace. This is one sufficient source certificate, stronger than necessary scalar vanishing. Neither assertion in (35) has been proved.

The [actual normal-current relation](normal-current-tor-relation.md) supplies a separate degree-zero return \(\mathcal R_{\rm norm}\), with a genuine degree-one primitive for its difference from \(\alpha z^2\eta_{A_+}\). Its whole orbit sum, antisymmetric orbit term, lower divided stress and intrinsic vacuum contact remain. Applying the fixed-normalization observation above to that return requires the actual mark/current comparison. It is not an evaluation of the primitive itself, nor of a degree-one current-cube bar; specializing its boundary does not supply the missing normal comparison.

No additional relation making the complete original relative trace vanish, nor an integral scalar smoothing evaluator, is established in this note. Pure Virasoro identities and formal character manipulations are not promoted to a holomorphic divisibility theorem.
