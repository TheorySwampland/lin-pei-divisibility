# Actual source seed preimage

Author derivation, 2026-10-25, continuing from clean `47c991a`. The [entry](../ENTRY.md) and current next step were read in full. The known divided-kernel witness has an explicit original-input seed carrying exactly its source, with no complementary component. Subtracting this seed reduces its simultaneous preimage equations to one positive target with zero source. The seed's first two outputs are not relation states, so this is a reduction of the exact preimage problem, not an original kernel certificate.

The companion [nodal PBW preimage](nodal-pbw-preimage.md) constructs a finite first-output presentation and detects its exact input conductor. Its invariant excludes repair by the entire known second-generator gauge family. That detected conductor survives the source-seed subtraction below. Neither calculation excludes a different integral presentation using further syzygies or the full supplied divided translation relations.

## The full target

Keep the standing conformal-line branch above three, with coefficient DVR \(S\), uniformizer \(\varpi\), fraction field \(F\), and

\[
\kappa=12n,\qquad \nu=n/12,\qquad 3\nmid n,
\qquad e=v_\varpi(3).
\tag{1}
\]

The original lattices and their projected vacuum rows are

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I=A\cap3U,\qquad C=L\cap3U,
\]
\[
\mathcal U=\pi U=(A\cap\mathcal W)^\#,
\qquad \overline{\mathcal K}=\pi(A+C)=S\mathbf1\oplus\mathcal K.
\tag{2}
\]

Let \((v,w,k)\in\mathcal K^3\) be the [actual divided-kernel witness](actual-divided-kernel-witness.md), using its divided-flow section. Retain its actual glue exponent \(r>0\), and choose \(0<s\le\min(r,e)\). With

\[
R=4200\kappa^2+6610\kappa-251,
\qquad
J=108380124\kappa^2+156555151\kappa+24898045,
\tag{3}
\]

both \(R,J\) are units, and the exact accepted source is

\[
\mathcal E(v)=-\frac{2\kappa J}{R\varpi^s},
\qquad
\alpha(v)=\nu\mathcal E(v)\pmod S,
\qquad
\operatorname{Ann}_S\alpha(v)=\varpi^sS.
\tag{4}
\]

In particular \(\mathcal E(v)\in S\). The [original lift equations](original-triangular-lift.md) have the literal target

\[
\boxed{\mathbf y=(v,w,k-\mathcal E(v)\mathbf1).}
\tag{5}
\]

All three entries of (5) in fact belong to \(U\cap\mathcal W\). To see the additional original membership, the primitive weight-eight state \(z\) lies in \(A_8=I_8\), since eight is a unit. Thus

\[
z/\varpi^s=(3/\varpi^s)(z/3)\in U\cap\mathcal W.
\tag{6}
\]

Every divided descendant used in the witness preserves the full original \(U\), and its section corrections lie in the coordinate row \(\mathcal B_c\subseteq A\cap\mathcal W\). This proves the assertion, including the integral vacuum term. Their membership in \(A+C\), however, has only been established after projection.

Write

\[
\mathsf A=L_{-3}+2L_{-2}+T,
\qquad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\]
\[
H=T+L_0,
\qquad
P_2=4L_1+\sum_{m\ge3}(-1)^{m+1}L_m.
\tag{7}
\]

For inputs \(a_i,b_i,t_i\), \(0\le i\le2\), the ordinary translation form of the triangular map is

\[
\begin{aligned}
y_0&=\mathsf Aa_0+\mathsf Bb_0+Ht_0,\\
y_1&=\mathsf Aa_1+\mathsf Bb_1+Ht_1+L_1a_0,\\
y_2&=\mathsf Aa_2+\mathsf Bb_2+Ht_2
+L_1(a_1+a_0)+P_2(2a_0+b_0).
\end{aligned}
\tag{8}
\]

The seed construction and exact subtraction below also hold when the \(Ht_i\) columns are replaced by all finite supplied divided translation fillers: the seed uses none of those columns.

## An original source seed

The actual low-grade theorem gives

\[
\pi A_3=A_3\cap\mathcal W=ST\omega,
\qquad B(T\omega,T\omega)=4\kappa.
\tag{9}
\]

Consequently the pure original and projected dual rows coincide in this grade:

\[
(U\cap\mathcal W)_3=\mathcal U_3
=\frac1{4\kappa}ST\omega.
\tag{10}
\]

For the original assertion, pairing a pure state with \(A\) is the same as pairing it with \(\pi A\); equation (9) then proves (10). No integral projection is assumed in any other grade.

Define the finite actual input

\[
\boxed{
b_{\rm src}=-\frac{\mathcal E(v)}{4\kappa}T\omega
=\frac{J}{2R\varpi^s}T\omega
\in U\cap\mathcal W.
}
\tag{11}
\]

Its membership follows from (4) and (10). The elementary Virasoro identities are

\[
L_1T\omega=4\omega,
\qquad P_2T\omega=16\omega+4\kappa\mathbf1.
\tag{12}
\]

Take the actual original triangular inputs

\[
b_0=b_{\rm src},\qquad a_1=-4b_{\rm src},
\qquad a_0=b_1=a_2=b_2=t_0=t_1=t_2=0.
\tag{13}
\]

Equations (8) and (12) give their complete literal output:

\[
\boxed{
\mathbf y_{\rm src}
=\bigl(\mathsf Bb_{\rm src},-4\mathsf Ab_{\rm src},
(P_2-4L_1)b_{\rm src}\bigr)
=\bigl(\mathsf Bb_{\rm src},-4\mathsf Ab_{\rm src},
-\mathcal E(v)\mathbf1\bigr).
}
\tag{14}
\]

The original source of these inputs is

\[
\varepsilon_2=\nu\operatorname{pr}_0P_2b_{\rm src}
=-\nu\mathcal E(v)=-\alpha(v)\pmod S.
\tag{15}
\]

It has exact annihilator \(\varpi^sS\). In particular a nonzero source can occur on actual original inputs before imposing all three output relations.

## Exact reduction of the preimage problem

Subtract (14) from (5). The remaining literal target is

\[
\boxed{
\mathbf y_{\rm rem}
=\bigl(v-\mathsf Bb_{\rm src},
w+4\mathsf Ab_{\rm src},k\bigr).
}
\tag{16}
\]

This target is positive and belongs to \((U\cap\mathcal W)^3\). The accepted identity
\(\mathcal E\mathsf B=-\operatorname{pr}_0P_2\) gives

\[
\mathcal E(v-\mathsf Bb_{\rm src})=0.
\tag{17}
\]

Adding or subtracting the fixed integral input (13) proves an exact equivalence: (5) has a preimage with all inputs in \(\mathcal U\) if and only if (16) does. The same equivalence holds for literal original \(U\)-inputs, for pure original \(U\cap\mathcal W\)-inputs, and with every supplied divided translation filler retained. It preserves all higher-column equations because (14) is an identity in the complete map (8).

This equivalence does not give a kernel certificate. Put \(c_{\rm src}=J/(2R\varpi^s)\), of valuation \(-s\). The lowest nonzero grade of the first seed output is

\[
\Pi_5(\mathsf Bb_{\rm src})
=c_{\rm src}\bigl(L_{-3}L_{-2}\mathbf1+L_{-5}\mathbf1\bigr).
\tag{18}
\]

The [actual weight-five row](low-grade-vacuum-lattice.md#weight-five) is the ordinary PBW lattice, so (18) is not in \(\mathcal K[5]\). Likewise,

\[
\Pi_4(-4\mathsf Ab_{\rm src})=-4c_{\rm src}T^2\omega
\notin\mathcal K[4],
\tag{19}
\]

by the same low-grade theorem. Thus the seed's first two outputs are not projected relation states, and neither are the first two outputs of (16). The zero-source target (16) is a preimage target, not another actual secondary triple. An original relation lift must still satisfy the relation-lattice and complementary-output constraints of the original lift theorem.

## A detected conductor remains after subtraction

The companion [finite PBW construction](nodal-pbw-preimage.md) gives

\[
v=\mathsf Aa_0+\mathsf Bb_0+Ht_0,
\qquad
(a_0,b_0,t_0)=\frac1{R\varpi^s}(a_R,b_R,t_R),
\tag{20}
\]

with \(a_R,b_R,t_R\in\mathcal B_c\) and maximum weights \(17,15,19\). For the actual divided cubic \(w_3=L_{-2}^3\mathbf1/6\), its exact finite certificate proves

\[
B(w_3,a_R)\equiv-n,
\qquad B(w_3,b_R)\equiv n,
\qquad B(w_3,t_R)\equiv0\pmod{3S}.
\tag{21}
\]

The first two inputs and their joint triple therefore have exact \(\mathcal U\)-conductor \(\varpi^s\). These are actual dual-row detections, not conclusions from an unexpanded factorial denominator.

For every finite rational parameter \(\zeta\), the known second-generator gauge changes the first inputs by

\[
\Delta a_0=-\frac{H^2-1}{6}\zeta,
\qquad \Delta b_0=\zeta,
\qquad
\Delta t_0=-\frac{H\mathsf A-2\mathsf AH}{6}\zeta.
\tag{22}
\]

Its invariant is the literal vector

\[
Z=6a_0+(H^2-1)b_0,
\qquad
v_\varpi B(w_3,Z)=-s.
\tag{23}
\]

The valuation follows from (21): after pairing with \(w_3\), the numerator of \((H^2-1)b_0\) reduces to \(35n\) modulo three. Its other terms pair through \(L_1w_3\in I_5\) and \(L_1^2w_3\in I_4\), and hence are divisible by three. If both transformed \(a_0,b_0\) were in \(\mathcal U\), then ordinary-mode stability would give \(Z\in\mathcal U\), contradicting (23).

The presentation induced by (20) for the first residual output in (16) replaces \(b_0\) by \(b_0-b_{\rm src}\). Its corresponding invariant is

\[
Z_{\rm rem}=Z-(H^2-1)b_{\rm src}.
\tag{24}
\]

The subtracted term belongs to \(U\cap\mathcal W\) and has weights only three through five. Thus it has zero pairing with \(w_3\), and

\[
v_\varpi B(w_3,Z_{\rm rem})=-s.
\tag{25}
\]

The source subtraction therefore does not remove this obstruction within the known gauge orbit. The specified canonical presentation and its residual presentation both need additional syzygies if an integral first-output preimage is to be obtained.

The seed (11)–(15) and the reduction (16) are exact original-input constructions. The obstruction (20)–(25) concerns one fully specified rational preimage and the entire displayed gauge family. General integral preimages, the simultaneous higher-column equations, and the original complementary-output correction remain unresolved; no unrestricted stress obstruction or failure of Lin–Pei divisibility follows from this batch.
