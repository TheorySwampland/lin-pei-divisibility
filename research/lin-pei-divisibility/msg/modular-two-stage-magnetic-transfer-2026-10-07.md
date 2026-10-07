# Actual two-stage magnetic extension and three-primary transfer

The proposed two-stage construction passes under explicit actual orbifold hypotheses. If $E=A\oplus B$ is the anomaly-zero elementary abelian action below, every full magnetic $E$-extension is an actual magnetic $B$-orbifold of a first-stage $A$-extension. The residual $B$-action depends on the cross term of the coherent choice. Its full anomaly vanishes, including its type-III component.

Consequently the frozen finite-group elliptic congruence transfers the required factor three from the completed Pauli first stage. It supplies no missing factor two when $B$ is a nontrivial $2$-group. Establishing the joint $E$-action, its anomaly and positivity, and the resulting current-free or unframed structure belongs to the separate physical gate.

## Actual premise and source

Let $V$ be strongly rational and holomorphic with central charge $24n$. Assume an actual faithful action of $E=A\oplus B$, with $A,B$ elementary abelian $2$-groups, such that $U=V^E$ is strongly rational and the full $E$-anomaly is zero. Fix a coherent trivialization. Assume every nonvacuum irreducible $U$-module has positive conformal weight. Write its actual simple currents as $M_d$, indexed compatibly with this orbifold by

\[
D=E\oplus E^*,\qquad
q_D(e,\chi)=\frac{\chi(e)}2\pmod1.
\tag{1}
\]

Here $E^*=\operatorname{Hom}(E,\mathbb F_2)$, and the vacuum has label zero. Compatibility means that the electric extension $\bigoplus_{\chi\in E^*}M_{(0,\chi)}$ is the actual seed $V$, with its prescribed $E$-action. Such compatible labels come from the actual orbifold theorem, rather than an arbitrary abstract equivalence of quadratic spaces: [Gannon–Riesen, Theorem 3.1 and the following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1).

For any isotropic subgroup $L\subset D$, put $U[L]=\bigoplus_{d\in L}M_d$. The extension and its modules are supplied by [van Ekeren–Möller–Scheithauer, Theorems 4.1–4.2](https://arxiv.org/html/1507.08142#S4): $U[L]$ is strongly rational; its simple modules are the sums over cosets in $L^\perp/L$; and it is holomorphic when $L=L^\perp$. These are actual VOA statements under the positivity premise above.

Extension structures on a fixed isotropic support can be identified over the base VOA. Indeed, the relevant intertwining spaces are one-dimensional. The ratio of two nonzero simple-current multiplications is a $2$-cocycle; locality makes this ratio symmetric. A symmetric $2$-cocycle on a finite abelian group with values in $\mathbb C^\times$ is a coboundary, so rescaling the summands identifies the structures. We use this observation only to identify common intermediate extensions and first-stage extension supports, without choosing numerical ground phases.

## Two Lagrangian subgroups

Let $\beta:E\times E\to\mathbb F_2$ be alternating bilinear, recording an arbitrary coherent relative choice. Put

\[
\begin{aligned}
H_\beta&=\{(a,b;\beta((a,b),-)):(a,b)\in E\},\\
L_A&=\{(a,0;\beta_A(a,-),\psi):a\in A,\ \psi\in B^*\},
\end{aligned}
\tag{2}
\]

where $\beta_A=\beta|_{A\times A}$ and $\beta_{AB}(a,b)=\beta((a,0),(0,b))$. Both groups are isotropic and have order $|E|$, so they are Lagrangian. The first gives the target $W_\beta=U[H_\beta]$.

The second gives an old $A$-orbifold, not an additional assumed VOA. The pure $B$-electric subgroup

\[
P_B=\{(0,0;0,\psi):\psi\in B^*\}
\]

has extension $U[P_B]=V^A$, by taking the $A$-invariants of the actual electric seed decomposition. Its local-module discriminant is

\[
P_B^\perp/P_B\cong A\oplus A^*,
\qquad (a,0;\chi,\psi)\longmapsto(a,\chi).
\tag{3}
\]

Under (3), $L_A/P_B$ is precisely the magnetic graph of $\beta_A$. Thus

\[
W_A:=U[L_A]
\]

is the actual first-stage $A$-extension with that coherent choice relative to the restricted $E$-trivialization. A different previously chosen reference only relabels the first-stage torsor. All coherent choices in the completed Pauli family are covered, so no numerical identification of that reference is needed.

The intersection is explicitly

\[
I=H_\beta\cap L_A
=\{(a,0;\beta_A(a,-),\beta_{AB}(a,-)):a\in A\}.
\tag{4}
\]

It has order $|A|$. Let $C=U[I]$, identified as a common actual subVOA of $W_A$ and $W_\beta$. Its discriminant group is $D_C=I^\perp/I$, of order $|B|^2$. Its simple modules are

\[
N_{d+I}=\bigoplus_{i\in I}M_{d+i},\qquad d\in I^\perp.
\tag{5}
\]

Every nonvacuum module in (5) retains positive conformal weight: its coset contains no zero label, and it is a finite sum of positive $U$-modules.

The subgroups

\[
K=L_A/I\cong B^*,\qquad J=H_\beta/I\cong B
\tag{6}
\]

are complementary isotropic subgroups of $D_C$. The first identification sends the class of $(a,0;\beta_A(a,-),\psi)$ to $\psi+\beta_{AB}(a,-)$; the second is projection to the $B$-flux. Representatives of $K$ can therefore be taken to be the pure $B$-electric labels. The polar pairing between these representatives and a class of $J$ with flux $b$ is $\psi(b)/2$. It is perfect, so this is a hyperbolic splitting that retains the actual electric subgroup.

## The actual residual action

Set $Q=\widehat K\cong B$. The $K$-grading of $W_A=\bigoplus_{k\in K}N_k$ defines a faithful actual VOA action by multiplying its graded summands by characters. In the original $U$-decomposition, the element indexed by $b\in B$ acts on the $(a,\psi)$ summand of (2) as

\[
\boxed{\mathsf q_b\big|_{M_{(a,0;\beta_A(a,-),\psi)}}
=(-1)^{\psi(b)+\beta_{AB}(a,b)}.}
\tag{7}
\]

This is multiplicative in the grading labels, so it preserves the actual vertex operators. It is faithful because the summands with $a=0$ contain every character of $B$. Its fixed-point VOA is exactly

\[
W_A^Q=C.
\tag{8}
\]

On $V^A\subset W_A$, where $a=0$, (7) is the original $B$-action. On the added $A$-twisted summands, the cross term supplies the necessary quantum-character modification. Equation (7) is the actual lift of the residual action used here.

## Actual twisted sector and full anomaly

Write $j_b\in J$ for the class with flux $b$. Free induction from $C$ to $W_A$ gives

\[
X_b=W_A\boxtimes_C N_{j_b}
\cong\bigoplus_{k\in K}N_{j_b+k}.
\tag{9}
\]

The categorical twisted-module condition is actual VOA twistedness by [McRae, Theorems 4.14–4.15](https://arxiv.org/html/1910.13226#S4.SS2); his Theorem 4.17 identifies induction with the actual equivariantization equivalence. These hypotheses hold because $W_A$ is simple, $Q$ is an actual finite group, and $C=W_A^Q$ is strongly rational. The polar pairing in (6) makes (9) the $\mathsf q_b$-twisted module. In this exponent-two situation there is no inverse-label ambiguity.

The extension algebra is separable, so its algebra-module category is semisimple. Each $X_b$ is simple: induction adjunction gives

\[
\operatorname{Hom}_{W_A}(X_b,X_{b'})
\cong\bigoplus_{k\in K}
\operatorname{Hom}_C(N_{j_b},N_{j_{b'}+k}),
\tag{10}
\]

which is one-dimensional if $b=b'$ and zero otherwise, since $J\cap K=0$. All fluxes occur; holomorphicity gives one irreducible twisted module for each. Nonidentity flux modules have positive conformal minimum by (5).

There is a full associator argument, beyond checking cyclic types. The actual multiplication in $W_\beta=\bigoplus_{j\in J}N_j$ supplies compatible nonzero maps $N_j\boxtimes_C N_{j'}\to N_{j+j'}$. Its associativity makes this $J$-subcategory tensor equivalent to $\operatorname{Vec}_J$ with trivial associator. Free induction is a tensor functor, by the induction equivalence above followed by forgetting equivariance. Restricting it to this subcategory is fully faithful by (10) and reaches every twisted simple by (9). Hence it is a $Q$-graded tensor equivalence

\[
\boxed{\operatorname{TwMod}_Q(W_A)\simeq\operatorname{Vec}_Q.}
\tag{11}
\]

The identification $J\cong Q$ is the perfect pairing in (6). Equation (11) proves that the full anomaly of the action (7) is zero, including any type-III component.

The induced coherent centralizer action has an explicit normalization: on the summand $N_{j_b+k}$ of $X_b$, let $h\in Q$ act by the character $h(k)$. This is the canonical action on the first factor of $W_A\boxtimes_C N_{j_b}$. It implements the automorphism $h$ because a field of $K$-degree $k_0$ shifts that summand to degree $k+k_0$. The actions are compatible with the tensor products induced from the $J$-multiplication. Moreover $q_{D_C}(j_b+k)$ is the polar pairing of $j_b$ and $k$, so the distinguished element $\mathsf q_b$ acts as $e^{2\pi iL_0}$ on $X_b$.

Consequently $X_b^Q=N_{j_b}$, with the common vacuum normalization at $b=0$. The target extension therefore has the actual magnetic decomposition

\[
\boxed{W_\beta=\bigoplus_{b\in B}X_b^Q
=W_A^{\operatorname{orb}(Q)}.}
\tag{12}
\]

The last notation uses the coherent trivialization just constructed. Its multiplication is the actual extension multiplication of $W_\beta$, transported through the identifications above.

## Arithmetic consequence and boundary

All hypotheses of the frozen [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md#result) are now checked for (7): $W_A$ is strongly rational and holomorphic, its fixed point $C$ is strongly rational, (11) is full anomaly triviality, and (12) is an actual magnetic extension with that same coherent normalization. Since $Q\cong B$ is a $2$-group,

\[
\boxed{|B|\,\dim(W_\beta)_n
\equiv\dim(W_A)_n\pmod3.}
\tag{13}
\]

Thus the factor three transfers from an already covered first-stage Pauli extension. In particular, whenever that first stage supplies the needed three-primary Lin–Pei component, so does the full extension. The theorem does not transfer the two-primary component through this even-order group. For positive even $n$, the only remaining required component after (13) can be the factor two at $n\equiv2\pmod4$.

The [block sign code construction](../work/pauli-sign-code-current-free.md) supplies these actual joint-action premises for the real-thirty-two Pauli family with $A\cong\mathbb F_2^{10}$ and $B=C/\langle\mathbf1\rangle$. Its complete proof verifies the faithful joint action, zero full anomaly, strongly rational fixed point, and positivity. Thus every magnetic extension constructed there has the actual two-stage interpretation (12), with the residual action (7), and satisfies (13). Its separate current and frame arguments give the current-free and unframed conclusions. For $4\mid n$ the transferred three-primary factor is the entire remaining Lin–Pei divisor; for $n\equiv2\pmod4$ the required evenness remains outside this transfer.

The theorem is a source-backed structural transfer under the actual joint-action premise. It does not infer divisibility from formal sector sums and performs no String or sigma calculation.

## Review

The author read the complete saved argument and directly checked the cited extension and twisted-induction theorems. The independently derived [staged-orbifold source gate](staged-orbifold-source-gate-2026-10-07.md) passes the same actual construction and identifies its exact source hypotheses. Its final section records an independent whole-file **PASS** on this transfer argument, including all hypotheses of the frozen elliptic congruence. The author read that complete source gate and the complete block sign code construction. The supervisor read this complete proof, including all thirteen numbered displays and the application paragraph, and the complete source gate including its final independent review: **PASS**, with no correction. The supervisor also directly checked McRae's Proposition 4.13 and Theorems 4.14 and 4.17, and Shimakura's Theorem 2.1. This reviewed proof is frozen.
