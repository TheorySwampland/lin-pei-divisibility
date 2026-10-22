# Critical quotient relation

Research date: 2026-10-22. Status: the actual image of the enlarged higher-Zhu transition kernel is determined exactly. It is the pairing-defined rank-one ideal, and the explicit states \(S_N\) split this image off the presentation kernel as an \(R\)-module. Consequently the full critical state-order quotient is exactly a torsion-transition cokernel, faithfully represented by actual fields on the discriminant module. These relations use all homogeneous fields and hold at both primes. They do not yet imply the selected factor-twelve divisibility.

The [entry](../ENTRY.md) was reread in full. The target is the full specified strongly rational holomorphic complex VOA class, without unitarity or a perfect integral pairing. The [state transition](critical-transition-state.md) and [pairing-order calculation](critical-order-descent.md) are accepted inputs; the latter's Tor calculation is not repeated.

## The discriminant is an actual module

Let \(R\) be the supplied characteristic-zero DVR, \(F\) its fraction field, and \(M\) the coordinate-hull model. Write

\[
 M^\#_h=\{x\in M_h\otimes_R F:B(x,M_h)\subseteq R\},
 \qquad D=M^\#/M.
 \tag{1}
\]

The divided-adjoint formula shows that every mode of every state of \(M\) preserves \(M^\#\): pair its output with \(M\) and move the mode to its integral adjoint. Thus \(M^\#\) and \(D\) are actual graded \(M\)-modules. They have finite grades, and

\[
 D_0=0
 \tag{2}
\]

because the normalized vacuum pairing is perfect. The module \(D\) is torsion; no semisimplicity or cofiniteness of its reduction is assumed.

Fix \(N\geq1\), put \(P=M_N\), and use

\[
 T_N=P\otimes_Rj_N(P)\subseteq\operatorname{End}_R(P),
 \qquad j_N(v)=B(v,-).
 \tag{3}
\]

Equivalently, after regarding \(P\) and \(P^\#\) as lattices in the same \(F\)-space,

\[
 T_N=\operatorname{Hom}_R(P^\#,P)
 \subseteq\operatorname{End}_F(P_F).
 \tag{4}
\]

The tensor interpretation in (3) and the operator interpretation in (4) coincide. If \(N\)-th grade is zero, all the assertions below have their evident zero interpretation.

## The full-field critical circle relation

For a homogeneous state \(a\) of weight \(h\), write

\[
 J_r(a)=a_{h-1+r}.
 \tag{5}
\]

It lowers degree by \(r\). For homogeneous \(a,b\), mode Jacobi gives the integral identity

\[
\begin{aligned}
 o(C_{N-1,t}(a,b))
 =\sum_{i\geq0}(-1)^i\binom{-2N-t}{i}
 \bigl(&J_{-N-t-i}(a)J_{N+t+i}(b)\\
 &-(-1)^tJ_{-N-i}(b)J_{N+i}(a)\bigr).
\end{aligned}
 \tag{6}
\]

Here \(C_{N-1,t}\) is the generalized circle from the enlarged presentation, with numerator exponent \(h+N-1\) and denominator exponent \(2N+t\). Formula (6) is the mode Jacobi identity with the two degree parameters \(N,N+t\); all binomial coefficients are integers. Each sum is locally finite on a module vector.

In particular, the rightmost mode in every summand lowers degree by at least \(N\). Equation (2) therefore gives

\[
 \boxed{o(C_{N-1,t}(a,b))D_N=0.}
 \tag{7}
\]

Divided-translation relations also act by zero, as already proved. Hence the entire relation module \(O_{N-1}^{\mathrm{pres}}\) annihilates \(D_N\). This gives an \(R\)-linear physical action

\[
 A_{N-1}^{\mathrm{pres}}\longrightarrow\operatorname{End}_R(D_N)
 \tag{8}
\]

without requiring associativity of the unsaturated presentation at residue two.

There is a more explicit critical-grade form of (6). Define

\[
 p_a=J_{-N}(a)\mathbf1\in P,\qquad
 q_a=J_N(a)|_P:P\longrightarrow R\mathbf1\cong R.
 \tag{9}
\]

The integral adjoint formula gives \(q_a\in j_N(P)\). On \(P\), only rightmost lowering degree exactly \(N\) can survive. Thus

\[
 \boxed{
 \begin{aligned}
 o(C_{N-1,0}(a,b))|_P&=p_aq_b-p_bq_a,\\
 o(C_{N-1,t}(a,b))|_P&=(-1)^{t+1}p_bq_a
 \qquad(t\geq1).
 \end{aligned}}
 \tag{10}
\]

On every lower grade the operators are zero. These are relations for arbitrary homogeneous fields, including non-Virasoro fields. They determine the complete physical image of the circle generators, rather than only the special \(S_N\) combination.

## Exact presentation-transition image

Use the established notation

\[
 A_N^{\mathrm{pres}}=M/O_N^{\mathrm{pres}},\qquad
 K_N=\ker(A_N^{\mathrm{pres}}\to A_{N-1}^{\mathrm{pres}}),
\]

\[
 B_N=\operatorname{im}\left(A_N^{\mathrm{pres}}\to
 \bigoplus_{m\leq N}\operatorname{End}_R(M_m)\right),
 \qquad I_N=\ker(B_N\to B_{N-1}).
 \tag{11}
\]

Here \(B_N\) is the state-zero-mode order, not an enlargement by arbitrary balanced-mode operators.

**Theorem.** At both primes,

\[
 \boxed{\operatorname{im}(K_N\to I_N)=T_N.}
 \tag{12}
\]

**Proof.** A class in \(K_N\) has a representative in \(O_{N-1}^{\mathrm{pres}}\). Every generalized circle acts on the critical grade through (10), hence in \(T_N\); every divided-translation relation acts by zero. This proves the inclusion from left to right.

Conversely, the proved states

\[
 S_N(u,v)=\operatorname{Res}_z
 \frac{(1+z)^{2N}}{z^{2N+1}}
 Y(u,z)(-1)^Ne^{L_1}v
 \tag{13}
\]

belong to \(O_{N-1}^{\mathrm{pres}}\) and act by \(uB(v,-)\) on \(P\), zero below \(N\). They realize every generator of \(T_N\). \(\square\)

There is also a module-theoretic proof of the first inclusion. By (7), its operators act trivially on \(D_N=P^\#/P\), so they send \(P^\#\) into \(P\). Equation (4) puts them in \(T_N\).

The explicit formula (13) gives a canonical \(R\)-linear section

\[
 s_N:T_N\longrightarrow K_N,\qquad
 u\otimes j_N(v)\longmapsto[S_N(u,v)].
 \tag{14}
\]

The map \(j_N:P\to j_N(P)\) is an isomorphism onto its indicated image, so this definition involves no choice of basis or dual integral basis. Its physical action is the identity on \(T_N\).

Let

\[
 \tau_N=\operatorname{tors}_R A_N^{\mathrm{pres}}.
 \tag{15}
\]

Generic rationality and holomorphicity identify the kernel of the physical action with \(\tau_N\), as in the earlier finite-order theorem. Equations (12)–(14) then give the split exact sequence of \(R\)-modules

\[
 0\longrightarrow\ker(\tau_N\to\tau_{N-1})
 \longrightarrow K_N
 \longrightarrow T_N
 \longrightarrow0
 \tag{16}
\]

and the canonical decomposition

\[
 \boxed{K_N\cong
 \ker(\tau_N\to\tau_{N-1})\oplus s_N(T_N).}
 \tag{17}
\]

This is an \(R\)-module splitting. Multiplicativity of \(s_N\), or splitting of the native algebra, is not asserted.

## The full state quotient is exactly missing torsion

The earlier snake sequence now becomes

\[
 \boxed{I_N/T_N\cong
 \operatorname{coker}(\tau_N\to\tau_{N-1}).}
 \tag{18}
\]

Thus every extra actual critical state operator beyond the pairing ideal comes from an old-level torsion class that does not lift to new-level torsion. This is an equality, strengthening the previous containment and discriminant bound.

The correspondence is concrete. Given \(X\in I_N\), choose a state \(a\in M\) whose physical action through grade \(N\) is \(X\). Its action on the old grades is zero, so \([a]_{N-1}\in\tau_{N-1}\). Changing the state lift changes this class by the image of \(\tau_N\). The kernel of the resulting map \(I_N\to\operatorname{coker}(\tau_N\to\tau_{N-1})\) is exactly \(T_N\), by (12).

Equation (8) makes the torsion quotient in (18) act faithfully on \(D_N\). Indeed, an old-level torsion class can be represented by an integral state with zero action on all old free grades; its grade-\(N\) operator lies in \(I_N\). Classes lifted from \(\tau_N\) act by zero on \(P^\#\), since they have zero action on \(P\) and the two lattices have the same generic fiber. If the remaining class acts by zero on \(D_N\), its critical operator lies in \(T_N\), and subtracting its \(S_N\) representative puts the original old class in the image of \(\tau_N\).

Holomorphicity enters precisely in the two uses of “zero physical action implies presentation torsion.” The state identity (10) and the equality (12) themselves only use the actual module and pairing identities. The faithful torsion identification (18) is the additional consequence for the specified holomorphic class.

## A finite endomorphism description

The actual grade-\(N\) state operators preserve \(P\) and \(P^\#\). Put

\[
 \mathcal O_B=\operatorname{End}_R(P)\cap
 \operatorname{End}_R(P^\#)
 \subseteq\operatorname{End}_F(P_F).
 \tag{19}
\]

There is an exact sequence of \(R\)-algebras

\[
 0\longrightarrow T_N\longrightarrow\mathcal O_B
 \longrightarrow\operatorname{End}_R(D_N)\longrightarrow0.
 \tag{20}
\]

For a direct verification, choose a basis of \(P^\#\) in which

\[
 P=\bigoplus_i\pi^{a_i}Re_i,\qquad a_i\geq0.
\]

An operator preserving both lattices has entries

\[
 x_{ij}\in\pi^{\max(0,a_i-a_j)}R,
\]

while \(T_N=\operatorname{Hom}_R(P^\#,P)\) has entries \(x_{ij}\in\pi^{a_i}R\). Reducing each row modulo \(\pi^{a_i}\) is precisely the usual matrix description of an endomorphism of \(\bigoplus_iR/\pi^{a_i}R\), and every such endomorphism has a lift of the indicated form. This proves (20).

Combining (18) and (20) identifies

\[
 \boxed{
 I_N/T_N
 =\text{the actual critical field image in }\operatorname{End}_R(D_N)
 \cong\operatorname{coker}(\tau_N\to\tau_{N-1}).
 }
 \tag{21}
\]

It does not identify that image with all of \(\operatorname{End}_R(D_N)\). Computing the actual image requires the non-Virasoro OPE data where those fields are present.

## The marked coevaluation in this quotient

Let \(e_N\) denote the rational identity on the critical grade and zero on the old grades. The pairing construction realizes an integral scalar multiple of it precisely when that scalar annihilates \(D_N\). The larger state order has the sharper exact criterion

\[
 \boxed{
 r e_N\in I_N
 \quad\Longleftrightarrow\quad
 r\,\operatorname{id}_{D_N}\in I_N/T_N
 \subseteq\operatorname{End}_R(D_N)
 \qquad(r\in R).
 }
 \tag{22}
\]

For sufficiency, lift the discriminant operator on the right to \(X\in I_N\). The difference \(rI_P-X\) acts trivially on \(D_N\), hence belongs to \(T_N\subseteq I_N\). Necessity is immediate. Equation (21) therefore identifies any improvement over the pairing coevaluation denominator with a particular scalar endomorphism supplied by an old-level presentation torsion class.

There is an equally precise trace comparison. Put \(J=B(P,P)=gR\). If \(g\) is a unit, \(T_N\) already has full trace ideal \(R\), and the discriminant quotient introduces no new trace denominator. Suppose \(g\) is not a unit. Since \(P\subseteq gP^\#\), one has the canonical identification

\[
 D_N/gD_N=P^\#/gP^\#,
 \tag{23}
\]

a free \(R/gR\)-module of rank \(d_N\). The trace of the induced action on this module is exactly the reduction modulo \(g\) of the ordinary critical trace. Hence, writing \(C_N=I_N/T_N\),

\[
 \boxed{
 \operatorname{Tr}(I_N)
 =\{r\in R:\bar r\in
 \operatorname{Tr}_{D_N/gD_N}(C_N)\}.
 }
 \tag{24}
\]

The reverse inclusion in (24) uses \(\operatorname{Tr}(T_N)=gR\): after lifting the required residue trace, a pairing operator adjusts its trace by any prescribed element of \(gR\).

The selected rational class \((N/12)[e_N]\) has trace \(Nd_N/12\). Equations (21)–(24) determine exactly which extra integral trace residues can be supplied by presentation torsion. They do not show that \(Nd_N/12\) belongs to \(R\); that remains the required local divisibility. In particular, an integral lift from the presentation kernel itself still requires \(Nd_N/12\in J\), because its exact physical image is \(T_N\). A lift using the full state critical ideal can use additional residues only through the faithful torsion action in (21).

## The remaining actual relation

The new relation (10) closes one concrete ambiguity: the enlarged-presentation transition cannot hide additional free critical operators outside the pairing ideal. Its free part is explicitly split by (14), and all excess state-order operators are exactly the old torsion failure in (18).

This also identifies an actual state-level defect for a further derived construction. For \(x,y\in T_N\), the state expression

\[
 s_N(x)*_Ns_N(y)-s_N(xy)
 \tag{25}
\]

has zero physical action on every grade through \(N\), so its class lies in \(\tau_N\). Where the unsaturated native product is defined, it also lies in \(\ker(\tau_N\to\tau_{N-1})\). At residue two, (25) is interpreted as the explicit higher-Zhu product formula applied to the displayed state representatives; no unsaturated associativity assertion is needed for its zero physical action or torsion conclusion.

For a scalar \(r\) annihilating \(D_N\), take \(x=rI_P\in T_N\). Its actual state representative has the torsion idempotent defect

\[
 s_N(x)*_Ns_N(x)-r\,s_N(x)\in\tau_N.
 \tag{26}
\]

These are full-field OPE defects attached to the selected coevaluation construction, not newly assigned numerical phases. Controlling them, or the faithful torsion action (21), requires additional arithmetic information. Their ordinary physical traces vanish, so that vanishing alone does not establish a divided trace or the factor twelve. The universal Lin–Pei proposition remains unresolved.
