# The secondary norm contact of a current filling

Research date: 2026-10-28. The next norm coherence has an explicit finite chain formula and a choice-independent secondary class. An original-generator detector gives an unconditional criterion for the first two fillings together: its specified value is zero exactly when actual chains \(F,G\) satisfy \(dF=\mathfrak V\) and \(NF=dG\). The detector retains full two-current and three-current residue relations, original duals, and the physical pairing factor two.

No actual first filling \(F\) is constructed in this branch. The preceding notes are accepted unchanged. The unit [ENTRY.md](../ENTRY.md) was reread in full for the twelfth batch.

The task is the next coherence after \(dF=\mathfrak V\), not the construction of that first filling. The actual degree-two endpoint-moving witness \(\mathcal B_s\), the original symmetric-dual creator \(J_L\), and the source contacts \(\mathcal O\) and \(\mathcal K_{\mathrm{merge}}\) remain attached to their specified chains. These are author derivations awaiting independent review.

## The retained source

Write \(C_\bullet=C_\bullet^{\mathrm{sp}}(S\otimes S)\), \(\tau\) for the actual tensor flip, \(\delta=\tau-1\), and \(N=1+\tau\). The differential is the full integral sphere residue differential. For the actual natural-current comparison, the preceding calculation gives
\[
\delta Z_s=d_2(\delta\mathcal B_s)+\mathfrak V,
\qquad d_1Z_s=0,\qquad\tau\mathfrak V=-\mathfrak V.
\]
Assume an actual finite integral \(F\in C_2\) has been supplied with \(d_2F=\mathfrak V\). The following sections compute the remaining secondary class and its source-level dependence on choices.

Here \(H_2(C_\bullet)\) means the homology of this specified ordered integral Hasse-residue complex. No identification with a different geometric higher-homology model, and no finiteness theorem for its full \(C_2,C_3\), is assumed.

## The actual next component and its norm

Retain the original cap lift \(p_s(dq)\), its symmetric-dual creator \(J_{dq}\), and the natural corrected current \(F_{1,s}(q)\) from [the undoubled comparison](undoubled-creator-comparison.md#the-next-obstruction-when-the-natural-current-map-is-retained). Their exact relations are
\[
Z_s=F_{1,s}(q)-\mathsf H(p_s(dq)),\qquad
\delta\mathsf H(p_s(dq))=-J_{dq},\qquad
\delta Z_s=\delta F_{1,s}(q)+J_{dq}.
\tag{1}
\]
Thus the actual finite degree-two correction is
\[
\boxed{X_s=\delta\mathcal B_s+F,\qquad
d_2X_s=\delta Z_s,\qquad NX_s=NF.}
\tag{2}
\]
The original endpoint-moving cell \(\mathcal B_s\) remains in the correction. It disappears only from its norm, by the literal identity \(N\delta=0\).

For clarity, use the periodic resolution convention of the companion: at group degree \(p\), the group differential is \(\delta\) for \(p\) even and \(N\) for \(p\) odd; the total differential is \(\mathscr D=d+(-1)^q d_{\mathrm{group}}\), where \(q\) is the sphere degree. The original target cap is
\[
z_{dq}=p_s(dq)_{(0,0)}+(J_{dq})_{(1,1)}.
\]
The complete two-stage current map satisfies
\[
\boxed{
\mathscr D\left(F_{1,s}(q)_{(0,1)}+(X_s)_{(1,2)}\right)
-z_{dq}=(NF)_{(2,2)}.}
\tag{3}
\]
In particular, this calculation retains the prescribed natural current and the same original cap, rather than replacing the current map by a creator-only filling.

The norm is a genuine two-cycle:
\[
d_2(NF)=N\mathfrak V=0,\qquad\tau(NF)=NF.
\tag{4}
\]
If an actual \(G\in C_3\) satisfies \(d_3G=NF\), then
\[
\boxed{
\mathscr D\left(F_{1,s}(q)_{(0,1)}+(X_s)_{(1,2)}-G_{(2,3)}\right)
-z_{dq}=(\delta G)_{(3,3)}.}
\tag{5}
\]
This fixes the sign of the next component. The new residual \(\delta G\) is a three-cycle; no further filling of it is asserted here.

If a supplied filling is written as a finite sum of actual raw two-current cells
\[
F=\sum_\ell\lambda_\ell f_\ell(z_1,z_2)
a_\ell\otimes b_\ell\otimes\Phi_\ell\otimes v_\ell,
\]
its norm in (3) is literally the finite sum of each displayed cell and
\[
\lambda_\ell f_\ell(z_1,z_2)
\tau a_\ell\otimes\tau b_\ell\otimes\tau\Phi_\ell\otimes\tau v_\ell.
\tag{6}
\]
Every mode, kernel, original dual, and endpoint is retained. Neither an averaging factor nor a perfect-dual replacement is introduced.

## The fixed and choice-independent obstruction

For a fixed first filling \(F\), the next obstruction is exactly
\[
\boxed{[NF]\in H_2(C_\bullet)^\tau.}
\tag{7}
\]
It vanishes if and only if that particular norm has an actual integral three-current filling, allowing a finite sum of such cells and all their full relations.

Two first fillings differ by an actual two-cycle: \(F'=F+K\), \(d_2K=0\). Their norms differ by \(NK\). Therefore the obstruction when the first filling may be changed is the well-defined class
\[
\boxed{
\nu(\mathfrak V)=[NF]
\quad\text{in}\quad
H_2(C_\bullet)^\tau/NH_2(C_\bullet).}
\tag{8}
\]
Its vanishing is equivalent to the existence of some first filling whose norm is a boundary. Indeed, if \([NF]=N[K]\), choose an actual cycle representative \(K\), replace \(F\) by \(F-K\), and retain the actual three-chain witnessing \(NF-NK\) as a boundary. The converse follows by subtracting two first fillings. This argument uses no division by two and makes no flatness assumption on a Hasse quotient.

The same operation can be stated directly on the actual current-cycle class. For \([Z]\in H_1(C_\bullet)^\tau\), choose \(d_1Z=0\) and \(X\in C_2\) with \(d_2X=\delta Z\), and set
\[
\boxed{\mathfrak n([Z])=[NX]
\in H_2(C_\bullet)^\tau/NH_2(C_\bullet).}
\tag{9}
\]
Changing \(Z\) by \(d_2Q\) changes \(X\) by \(\delta Q\), whose norm is zero. Changing \(X\) by a two-cycle changes its norm by a norm class. Thus (9) is an additive, well-defined secondary map. It vanishes on norm classes in \(H_1\): for \(Z=NY+d_2Q\), choose \(X=\delta Q\). The explicit preceding construction gives
\[
\mathfrak n([Z_s])=\nu(\mathfrak V).
\tag{10}
\]
This is also the degree-two transgression obtained by filtering the actual periodic resolution by its group degree; the chain proof above is the asserted construction.

Every value of (8) is killed by the integer two, because \(NF\) is invariant and \(2[NF]=N[NF]\). This is a statement over the original ring \(R\), including ramification. It is not a replacement of \(2R\) by the maximal ideal.

## A detector on the original residue generators

There is an unconditional source detector that does not presuppose a first filling. Define
\[
\boxed{
\mathscr N(C)=
\frac{C_1\oplus C_2}
{\left\langle
(d_2B,-NB),\ (0,d_3W)
:B\in C_2,\ W\in C_3
\right\rangle}.}
\tag{11}
\]
The modules \(C_i\) already retain their original Hasse and linear-state relations. Put
\[
\mu(v)=[(v,0)],\qquad\lambda(B)=[(0,B)].
\]
The defining relations are exactly
\[
\boxed{\mu(d_2B)=\lambda(NB),\qquad\lambda(d_3W)=0.}
\tag{12}
\]
Thus a two-current boundary is retained together with its actual norm rather than simply set to zero in degree one.

For the actual flip-odd cycle \(\mathfrak V\), there is an exact equivalence
\[
\boxed{
\mu(\mathfrak V)=0
\quad\Longleftrightarrow\quad
\exists F\in C_2,\ G\in C_3:
d_2F=\mathfrak V,\quad NF=d_3G.}
\tag{13}
\]
To prove it, a relation expressing \((\mathfrak V,0)\) as zero in (11) can be collected into
\((\mathfrak V,0)=(d_2F,-NF)+(0,d_3G)\), which gives both equations. The reverse implication is the same displayed relation. All sums involved are finite. This is an unconditional two-stage criterion, even when no first filling has been supplied.

Once \(d_2F=\mathfrak V\) is known,
\[
\boxed{\mu(\mathfrak V)=\lambda(NF).}
\tag{14}
\]
For a two-cycle \(K\), \(\lambda(K)=0\) if and only if \(K\in N\ker d_2+\operatorname{im}d_3\). Consequently (14) detects exactly the secondary quotient (8) on the invariant norm cycle. It is independent of the chosen first filling. Moreover
\(2\mu(\mathfrak V)=\lambda(N(NF))=\mu(d_2NF)=0\).

A concrete scalar or module-valued detector of (11) is equivalently a pair of original-source linear maps \(u:C_1\to M\), \(v:C_2\to M\) satisfying
\[
u\,d_2=vN,\qquad v\,d_3=0.
\tag{15}
\]
It evaluates the actual obstruction as \(u(\mathfrak V)=v(NF)\). These conditions have to hold on the full retained collision and Hasse relations. A globally flip-invariant scalar cochain on all of \(C_2\) that kills norms automatically would not detect this secondary value; the paired condition in (15) retains its boundary dependence.

## The original collision and merge input to the detector

The map \(\mu\) in (11) can be evaluated on the specific finite generator list before a filling is found. For the collision transfer, retain the exact notation of [the preceding transgression](exterior-contact-transgression.md#the-exact-class-required-by-the-undoubled-current-lift):
\[
\beta=\Delta b,\quad
X_i=j(a_{-1}e_i\wedge\mathbf1),\quad
S_i=\varphi\otimes\eta_i+\eta_i\otimes\varphi,
\quad n=\operatorname{wt}(a)+k.
\]
The unconditional two-stage detector is the original finite element
\[
\boxed{
\begin{aligned}
\mu(\mathfrak V_{\mathcal O})={}&
\sum_i\sum_{r=1}^{n}
\mu[X_i;r-1;S_i\beta_{-r-1};\mathbf1_{\mathcal T}]\\
&+\sum_i\sum_{r=0}^{k-1}
\mu[\beta;r;S_i(X_i)_{-r-2};\mathbf1_{\mathcal T}].
\end{aligned}}
\tag{16}
\]
The original dual grades are \(n-r\) and \(k-r-1\). The current \(X_i\) contains the complete original \(a_{-1}\)-path, and \(\beta\) acts on both tensor factors. Formula (16) uses no matrix compression or trace replacement.

For the repeated-label source, the corresponding input is
\[
\boxed{
\mu(\mathfrak V_{\mathrm{merge}})
=\mu\mathcal V_m\bigl(\Delta a;m;
\varphi\otimes\varphi A+\varphi A\otimes\varphi;
j(v_1\wedge v_2)\bigr),\qquad A=a_m,}
\tag{17}
\]
with the complete generalized-binomial two-family formula for \(\mathcal V_m\) in the preceding note, equation (24). It retains the original contact \(\varphi\wedge\varphi A^2\) and the symmetric-dual creator defect \(-(\varphi A)\otimes(\varphi A)\). The higher source problem is the vanishing of the specified elements (16) and (17) in (11), not their ordinary scalar evaluation.

A specified finite residue diagram gives a finite presentation of this detector: take its original current, two-current, and three-current generators, their displayed full residue faces and flips, and their specified Hasse relations. A zero certificate in that presentation supplies actual finite chains \(F,G\) in (13). A nonzero value in one finite diagram need not remain nonzero after further actual cells are added. A global nonvanishing claim requires a detector satisfying (15) on the full source, or an equivalent proof that the finite class survives those additional relations. No global finiteness of \(C_2,C_3\), or of their homology, is inferred from finite support of (16)–(17).

## Replacement by a full collision chain

The dependence on collision replacements is controlled by actual chains, not by equality of mode matrices or equality of traces. The required three-current differential is particularly explicit. For a raw original cell
\[
W=f(z_1,z_2,z_3)
a^1\otimes a^2\otimes a^3\otimes\Phi\otimes v,
\]
let \(R_{ij}W\) be the residue at \(z_i=z_j\), omitting the \(i\)-th current and replacing the \(j\)-th by the full field \(Y(a^i,z_i-z_j)a^j\). Let \(P_i^0W\) and \(P_i^\infty W\) be the original state-endpoint and contragredient dual-endpoint residues, respectively. The full convention is
\[
\boxed{
\begin{aligned}
d_3W={}&R_{12}W+R_{13}W-R_{23}W\\
&+P_1^0W+P_1^\infty W
-P_2^0W-P_2^\infty W
+P_3^0W+P_3^\infty W.
\end{aligned}}
\tag{18}
\]
The infinity terms include the original opposite-coordinate action and all divided adjoints. This is the degree-three specialization of the full ordered residue differential in [Cardoso–van Ekeren–Guzman–Heluani, §4](https://arxiv.org/html/2408.06444v1#S4), used with the established integral Hasse quotient. It retains three collision residues and six endpoint residues; keeping only the collision trees would not give the replacement used here.

The flip is an actual VOA automorphism, so it commutes with every residue in (18). Therefore
\[
F'=F+d_3W
\quad\Longrightarrow\quad
NF'=NF+d_3(NW).
\tag{19}
\]
If \(G\) fills \(NF\), then the literal replacement
\[
\boxed{G'=G+NW}
\tag{20}
\]
fills \(NF'\). Moreover \(\delta G'=\delta G\), so this full three-current replacement does not alter even the next residual of (5). No division or averaging is used.

All elementary changes can be combined in one finite formula. Suppose the actual full tensor source supplies
\[
Z_s'=Z_s+d_2Q,\qquad
\mathcal B_s'=\mathcal B_s+Q+P,
\]
where \(P,Q\in C_2\) are specified integral residue chains. Then
\[
\mathfrak V'=\mathfrak V-d_2(\delta P).
\]
For a full three-current chain \(W\) and an actual two-cycle \(K\), choose
\[
F'=F-\delta P+d_3W+K.
\]
The resulting complete corrections obey
\[
\boxed{
\begin{aligned}
X_s'&=X_s+\delta Q+d_3W+K,\\
NX_s'&=NF+d_3(NW)+NK.
\end{aligned}}
\tag{21}
\]
The first equality keeps the actual endpoint-moving chains. The second separates a genuine three-boundary from the genuine choice of a two-cycle. It proves invariance of (8) under these replacements and gives the required actual replacement of a norm-filling whenever the latter exists.

If a two-current witness \(Q\) is itself replaced by \(Q+d_3T\), its change in \(X_s\) is \(d_3(\delta T)\), whose norm is literally zero. Thus full degree-three coherences between degree-two collision witnesses are retained, rather than discarded at the homology level.

An arbitrary change of the primary representative \(\mathfrak V' =\mathfrak V+d_2T\) is different: it changes the detector by the exact amount
\[
\boxed{\mu(\mathfrak V')-\mu(\mathfrak V)=\lambda(NT).}
\tag{22}
\]
The right side need not vanish. Equality of primary \(H_1\) classes alone therefore does not identify the secondary data. For the structured changes in (21), \(T=-\delta P\), so its norm is zero and the detector is unchanged. This is the concrete distinction required when changing an original collision presentation.

The accepted negative-flip two-current relation maps strictly to the doubled full tensor source. An ordered undoubled current lift can retain its already displayed annihilator-current period. Applying (21) to such a change requires the actual full tensor two-chain \(Q\); its doubled norm, or an equality of finite endpoint operators, is not substituted for that witness.

## The doubled source and the preserved cap

The norm of the natural current remains the canonical doubled insertion:
\[
NF_{1,s}(q)=\mathsf Dq,\qquad
NZ_s=\mathsf Dq-\mathsf H(\mathsf Ddq).
\tag{23}
\]
Here \(\mathsf D\) is the original integral negative-flip source map, which uses \(j^\vee\) on the dual and \(j\) on the state. Its coefficient map is twice the physical half-normalized antisymmetric cap. The symmetric-dual correction in \(F_{1,s}\) has norm zero, but its actual creator \(J_{dq}\) remains in (1) and (3).

The choices of \(F\), \(G\), and the collision replacements above change only the higher components of the comparison. The degree-zero cap \(p_s(dq)\), its original rational average, and its specified tensor vacuum are fixed. A different dual extension or natural current representative must first supply its actual current-change chain before (21) can be invoked; the degree-zero creator homotopy alone does not supply that chain.

There is a strict sufficient case worth isolating. If the original first reduction gives \(\mathfrak V=0\) as a chain, take \(F=0\). Then \(X_s=\delta\mathcal B_s\) is literally flip odd and \(NX_s=0\), so no new norm-filling is required. More generally a supplied flip-odd filling \(F\) has the same property. A first filling with unspecified flip behavior does not have this consequence.

The output of this branch is the explicit current correction (2)–(5), the secondary class (8)–(10), the unconditional original-generator detector (11)–(17), and the full collision replacement formulas (18)–(22). No actual first filling of the general original \(\mathfrak V_{\mathcal O}\) or \(\mathfrak V_{\mathrm{merge}}\) is constructed here, and no numerical value or vanishing of their secondary detector is asserted.

## The exact weight-two specialization

The subsequent [holomorphic current homotopy](holomorphic-current-homotopy.md) supplies an exact specialization for \(\operatorname{wt}(a)=2\) and every \(k=\operatorname{wt}(b)>0\), without an assumption on \(S_1\). Retain its original coefficient \(c\), single-factor current \(\Theta\), factor insertion maps \(\iota_1,\iota_2\), and actual chains \(P_1,B_{\mathrm{cross}}\). Its source identity is
\[
\boxed{
o_\Gamma=\delta Z_s
=d_2F_{\mathrm{exp}}+c(\iota_1-\iota_2)\Theta,
\qquad
F_{\mathrm{exp}}=\delta(\mathcal B_s-P_1+cB_{\mathrm{cross}}),
\qquad NF_{\mathrm{exp}}=0.}
\tag{24}
\]
If an actual integral single-factor chain \(Y\) satisfies \(dY=c\Theta\), the same source provides
\[
\boxed{
X=F_{\mathrm{exp}}+(\iota_1-\iota_2)Y,
\qquad d_2X=o_\Gamma,
\qquad NX=0.}
\tag{25}
\]
Its factor-projection comparison identifies the existence of this single-factor filling with the original \(H_1\) filling condition on the displayed weight-two source. Consequently this specific source has no additional norm obstruction after that first condition is filled: its next norm is zero as an actual chain. The existence of \(Y\) is not asserted universally here. The general detector (11) and all original dual, cap, and pairing normalizations remain unchanged.
