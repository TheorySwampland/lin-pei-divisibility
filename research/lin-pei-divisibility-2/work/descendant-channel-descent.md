# Full descendant channel and forced torsion

Research date: 2026-10-23. The [entry](../ENTRY.md) was read in full. This continues the [conformal-channel construction](nonvacuum-relation-descent.md#an-actual-transition-through-the-conformal-line), on its stated branch \(V_2=K\omega\) and \(3\nmid n\). The new construction removes the descendant limitation: every rescaled critical pairing operator has an ordinary finite mode realization, hence an actual state realization at three. It also forces a large submodule of the presentation-torsion transition and proves that the entire normalized trace extension cannot vanish. The selected Lin–Pei trace is still unresolved.

## Scope and notation

Let \(R\) be the supplied characteristic-zero DVR at three, with fraction field \(K\), uniformizer \(\pi\), and residue field \(k\). Let \(M\) be an admissible coordinate model of a target VOA of charge \(24n\). Assume

\[
V_2=K\omega,\qquad 3\nmid n.
\tag{1}
\]

The preceding note gives

\[
M_1=0,\qquad M_2=R\omega,\qquad B(\omega,\omega)=12n.
\tag{2}
\]

Write \(P=M_n\), \(d=\operatorname{rank}_R P\), and

\[
\mathcal T=P\otimes_R B(P,-),\qquad
I_n=\ker(B_n\longrightarrow B_{n-1}),
\tag{3}
\]

where \(B_N\) is the physical state-zero-mode order through grade \(N\). The [exact transition theorem](critical-quotient-relation.md) identifies

\[
I_n/\mathcal T\cong\operatorname{coker}(\tau_n\longrightarrow\tau_{n-1}),
\tag{4}
\]

with \(\tau_N\) the torsion in the enlarged level-\(N\) presentation. These are the original integral objects; no perfectness or saturation is added.

## Ordinary words create every translated conformal state

Put \(T=L_{-1}\). There are homogeneous finite words \(W_l\) in ordinary Virasoro modes, with coefficients in \(\mathbb Z[1/2]\) and degree \(l\), such that

\[
W_l\omega=T^{(l)}\omega=L_{-l-2}\mathbf1.
\tag{5}
\]

They may be chosen recursively as

\[
W_0=1,\qquad W_1=L_{-1},\qquad W_2=\frac12L_{-1}^2,
\tag{6}
\]

and, for \(l\ge3\),

\[
\boxed{
W_l=\frac12\left(
L_{-2}W_{l-2}-L_{-l}
-L_{-3}W_{l-3}+L_{-(l-1)}L_{-1}
\right).
}
\tag{7}
\]

Indeed, assuming (5) for the earlier indices, the first two terms applied to \(\omega\) are

\[
[L_{-2},L_{-l}]\mathbf1
=(l-2)L_{-l-2}\mathbf1.
\]

The last two terms, before their subtraction, give

\[
[L_{-3},L_{-(l-1)}]\mathbf1
=(l-4)L_{-l-2}\mathbf1.
\]

Their difference is twice the required state. This works also for \(l=3,4\), and no central commutator occurs because both indices are negative. The initial cases follow directly from translation of \(\omega=L_{-2}\mathbf1\).

This is an identity on the conformal input, not an assertion that the global divided operator \(T^{(l)}\) belongs to the ordinary mode algebra. That stronger assertion is unnecessary. All coefficients in (6)–(7) are integral in \(R\).

## An ordinary creation word through the conformal line

For \(u\in P\), skew symmetry gives the finite identity

\[
n u=\omega_1u
=\sum_{j=0}^{n}(-1)^jT^{(j)}(u_{j+1}\omega).
\tag{8}
\]

Terms beyond \(n\) vanish by their negative output weight. The divided Leibniz identity and the ordinary derivative formula imply

\[
T^{(j)}(u_{j+1}\omega)
=\sum_{i=0}^{j}(-1)^i\binom{j+1}{i}u_{j+1-i}T^{(j-i)}\omega.
\tag{9}
\]

Set \(l=j-i\) and sum. The integer identity

\[
\sum_{j=l}^{n}\binom{j+1}{l+1}
=\binom{n+2}{l+2}
\]

then yields

\[
\boxed{
n u=\sum_{l=0}^{n}(-1)^l\binom{n+2}{l+2}u_{l+1}T^{(l)}\omega.
}
\tag{10}
\]

Let \(H=L_0\). Define the finite ordinary mode word, linear in \(u\),

\[
\boxed{
A_u=\frac1n\sum_{l=0}^{n}(-1)^l\binom{n+2}{l+2}u_{l+1}W_l\frac H2.
}
\tag{11}
\]

Both \(2\) and \(n\) are units in \(R\). Each summand has degree \(n-2\), and (5), (10) give

\[
\boxed{A_u\omega=u,\qquad A_u\mathbf1=0.}
\tag{12}
\]

The final \(H/2\) is essential: it fixes \(\omega\) while killing the vacuum. No energy projector or arbitrary integral endomorphism has been adjoined.

The input \(u\) is arbitrary in \(M_n\), including every derivative and every divided-coordinate descendant already present in that lattice. Thus (11) avoids the kernel and the nonunit coefficient of the single map \(u\mapsto u_1\omega\).

## The rescaled pairing ideal lies in the state order

The integral mode-adjoint formula expresses \(A_v^\dagger\) as a finite sum of ordinary mode words whose state labels are integral divided positive-coordinate transforms of \(v\). It is therefore an integral ordinary word of degree \(2-n\). For \(z\in P\), (2) and (12) imply

\[
A_v^\dagger z
=\frac{B(v,z)}{12n}\omega.
\tag{13}
\]

In particular, the coefficient in (13) belongs to \(R\). This recovers the integrality of the rescaled pairing directly from the ordinary channel.

Compose the two words. On the critical grade,

\[
\boxed{
A_uA_v^\dagger|_P
=\frac1{12n}uB(v,-).
}
\tag{14}
\]

On \(M_m\) for \(m<n\), the intermediate weight after \(A_v^\dagger\) is \(m-n+2\). A negative weight vanishes; weight one vanishes by \(M_1=0\); and weight zero is killed by \(A_u\mathbf1=0\). Hence

\[
A_uA_v^\dagger|_{M_m}=0\qquad(m<n).
\tag{15}
\]

Equations (14)–(15) prove membership in the ordinary balanced-mode critical ideal. The accepted [native degree-zero comparison](higher-zhu-relative-trace.md#the-first-divided-energy-operators-in-the-mode-order), used only at three where \(2\in R^\times\), identifies the finite ordinary mode image with \(B_n\). Consequently

\[
\boxed{
\widetilde{\mathcal T}:=\frac1{12n}\mathcal T
=\frac1{12}\mathcal T
\ \subseteq\ I_n.
}
\tag{16}
\]

The equality of the two lattices uses the unit \(n\). Thus every operator in (14) has an integral state representative with the same action through grade \(n\). The explicit object supplied here is the ordinary word (11) and its adjoint composition; the passage to a state uses the established native comparison, rather than an additional closed residue formula. No residue-two use of that comparison is made.

The construction does not place these states in the presentation transition kernel. That kernel has exact physical image \(\mathcal T\), as in (4). Every new class outside \(\mathcal T\) is therefore precisely an old presentation-torsion class that fails to lift.

Let \(\beta=B/(12n)\). Adjoint stability makes \(\widetilde{\mathcal T}=P\otimes_R\beta(P,-)\) a two-sided ideal in the full critical state image. Its product remains

\[
(u\otimes\beta_v)(x\otimes\beta_y)
=\beta(v,x)u\otimes\beta_y.
\tag{17}
\]

It follows that repeated channel composition stays in the same ideal. It does not provide a second division by twelve.

## A forced torsion block

The inclusion (16) and (4) give the canonical injection

\[
\boxed{
\mathcal T/(12n)\mathcal T
\ \cong\ \widetilde{\mathcal T}/\mathcal T
\ \hookrightarrow\ \operatorname{coker}(\tau_n\longrightarrow\tau_{n-1}),
}
\tag{18}
\]

where the first map sends \(t\) to \(t/(12n)\). As an \(R/(12n)R\)-module, the source is free of rank \(d^2\). Since \(n\) is a unit at three, its coefficient ring is \(R/3R\). Over a ramified DVR this is not silently replaced by the residue field.

The faithful discriminant action in the [critical quotient relation](critical-quotient-relation.md#the-full-state-quotient-is-exactly-missing-torsion) gives a useful equivalent description. Put \(D=P^\#/P\). Integrality of \(\beta\) implies \(P\subseteq(12n)P^\#\), and

\[
\widetilde{\mathcal T}=\operatorname{Hom}_R((12n)P^\#,P).
\tag{19}
\]

Modulo \(\mathcal T\), this is exactly the full block

\[
\operatorname{Hom}_R\bigl(D/(12n)D,\ D[12n]\bigr)
\subseteq\operatorname{End}_R(D).
\tag{20}
\]

To verify fullness, diagonalize the inclusion \(P\subseteq P^\#\) as \(P=\bigoplus_i\pi^{a_i}Re_i\), with every \(a_i\ge e=v_\pi(12n)\). An element of (19) has row entries in \(\pi^{a_i-e}R\), while \(\mathcal T\) has row entries in \(\pi^{a_i}R\). Their reductions are precisely all maps from the quotient killed by \(\pi^e\) to the submodule killed by \(\pi^e\). The operator therefore kills \((12n)D\), has image in \(D[12n]\), and every such map is obtained.

If \(\delta R=\operatorname{Ann}_R D\), then \(\delta/(12n)\in R\) and (19) also improves the earlier scalar bound to

\[
\boxed{\frac{\delta}{12n}\operatorname{End}_R(P)
\subseteq\widetilde{\mathcal T}\subseteq I_n.}
\tag{21}
\]

This lowers the maximal Gram denominator by exactly \(e\), without asserting that it becomes zero.

The algebra structure of the forced block does not itself impose a rank congruence. After reduction modulo \(\pi\), its product is the matrix sandwich product determined by \(\bar\beta\). If \(r\) is the rank of that form, a basis change reduces the sandwich matrix to \(\operatorname{diag}(I_r,0)\). The top-left block gives a quotient \(\operatorname{Mat}_r(k)\); the kernel has cube zero. This statement includes the zero-product case \(r=0\). Neither \(r\) nor \(d\) is forced to be a multiple of three by these algebra identities.

## The entire trace extension is necessarily nonzero

Assume \(P\ne0\), and write \(B(P,P)=gR\). The preceding note defines the actual trace-extension functional

\[
\ell_g:I_n/\mathcal T\longrightarrow K/R,
\qquad [X]\longmapsto\frac{\operatorname{Tr}(X)}g\bmod R.
\tag{22}
\]

It is well defined because \(\operatorname{Tr}(\mathcal T)=gR\). The new ideal has trace image

\[
\operatorname{Tr}(\widetilde{\mathcal T})
=\frac g{12n}R.
\tag{23}
\]

Therefore

\[
\boxed{
\ell_g(\widetilde{\mathcal T}/\mathcal T)
=\frac1{12n}R/R\ne0.
}
\tag{24}
\]

Concretely, choose \(u,v\in P\) with \(B(u,v)=g\); a Gram entry of minimal valuation, followed by multiplication by a unit, provides such a pair. Then (14) gives an actual critical state operator \(X\) with

\[
\ell_g([X])=\frac1{12n}\bmod R.
\tag{25}
\]

Its annihilator is exactly \(12nR=3R\). Thus an attempt to prove that the entire functional (22) vanishes is now excluded on every nonzero critical grade in this branch. This is stronger than merely observing that such vanishing has not yet been proved.

The target concerns a particular scalar class. Where \(rI_P\in I_n\) for \(r=gn/12\), its value remains

\[
\ell_g([rI_P])=\frac{nd}{12}\bmod R.
\tag{26}
\]

Equations (18) and (24) provide no relation killing that selected class, and (21) does not automatically prove the required scalar membership for this \(r\). Additional arithmetic information about the specific scalar and the actual torsion action is still needed.

## The smaller discriminant forgets the selected value

There is a precise residual comparison after removing the forced block. The new discriminant

\[
D_\beta=(12n)P^\#/P
\tag{27}
\]

is an actual module for the degree-zero state order, and \(I_n/\widetilde{\mathcal T}\) acts faithfully on it. Indeed, every state operator preserves both lattices in (27), and its action vanishes exactly when it sends \((12n)P^\#\) into \(P\), which is the criterion (19).

Put \(h=g/(12n)\). The smaller quotient therefore has its own normalized trace extension

\[
\ell_h:I_n/\widetilde{\mathcal T}\longrightarrow K/R,
\qquad [X]\longmapsto\frac{\operatorname{Tr}(X)}h\bmod R,
\tag{28}
\]

with the exact compatibility

\[
\ell_h([X])=12n\,\ell_g([X]).
\tag{29}
\]

The source sequence

\[
0\longrightarrow\widetilde{\mathcal T}/\mathcal T
\longrightarrow I_n/\mathcal T
\longrightarrow I_n/\widetilde{\mathcal T}\longrightarrow0
\tag{30}
\]

maps to

\[
0\longrightarrow(12n)^{-1}R/R
\longrightarrow K/R\xrightarrow{\,12n\,}K/R\longrightarrow0,
\tag{31}
\]

and the left vertical map is surjective by (24). This identifies the full trace ambiguity introduced by removing the first pairing depth.

In particular, for the selected scalar from (26), whenever its membership is established,

\[
\ell_h([rI_P])=n^2d=0\quad\text{in }K/R.
\tag{32}
\]

This vanishing is automatic, regardless of the original Lin–Pei value. The original value lies in the kernel of multiplication by \(12n\), precisely the subgroup supplied by the forced block. Changing a lift through (30) can change its trace by every element of that subgroup. Thus a trace-zero lift in the smaller quotient is insufficient: it has forgotten the entire selected three-primary defect. A proof using this new state-order comparison must retain the original scalar and control its specific component in (18).

## Result and remaining issue

The single-channel descendant obstruction has been removed at three on (1). Finite ordinary mode words produce all of \(\mathcal T/12\), and the accepted native comparison puts it in the actual state critical ideal. The enlarged ideal forces the full block (18) in the presentation-torsion transition and proves nonvanishing of the whole normalized trace extension.

The remaining problem is consequently more selective: establish the required scalar class and a relation annihilating its value, or find a different mechanism that controls \(nd/12\). Whole-extension vanishing, repeated application of the same conformal channel, and replacement of the discriminant by a perfect pairing do not supply that step. The full universal proposition, including the other VOA branches and the two-primary condition, remains unresolved.
