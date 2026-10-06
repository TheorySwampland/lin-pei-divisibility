# Eight-dimensional extraspecial first gate

For the real Pauli representation $R$ of $G=2_+^{1+6}$, the global Pontryagin class has exact order two. Consequently the representation $6nR$ admits a parity-normalized String lift exactly when $n$ is even. At every even parameter, including $n\equiv2\pmod4$, exactly one of its $64$ normalized Spin lifts induces an anomaly-free bosonic quotient action: the canonical lift. These are separate integral and actual-action statements; this note does not yet construct the quotient extension or compare its character with the sigma trace.

The question and later comparison scope are specified in [the prospect](../msg/root-extraspecial-eight-next-2026-10-06.md). The topological proof is independently documented in [the integral audit](../msg/modular-extraspecial-eight-integral-audit-2026-10-06.md), [the exterior-square proof](../msg/modular-extraspecial-eight-integral-obstruction-2026-10-06.md), and [the Spin(8) proof](../msg/modular-extraspecial-eight-spinor-integral-gate-2026-10-06.md). The actual action and anomaly are derived in [the physical gate](../msg/fusion-extraspecial-eight-spin-anomaly-gate-2026-10-06.md).

## Representation and normalized Spin lift

On $R=(\mathbb R^2)^{\otimes3}$ take

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\operatorname{diag}(1,-1),
\]

and write $X_i,Z_i$ for their actions in each tensor position. Together with $t=-I_R$, these generate $128$ distinct matrices

\[
t^eT_{x,z}=t^eX^xZ^z,
\qquad e\in\mathbb F_2,\quad x,z\in\mathbb F_2^3.
\]

Their quotient by $\langle t\rangle$ is $A=\mathbb F_2^6$, with quadratic form and polarization

\[
q(x,z)=x\cdot z,\qquad
B((x,z),(x',z'))=x\cdot z'+z\cdot x'.
\tag{1}
\]

Indeed, $T_v^2=t^{q(v)}$ and $[T_v,T_w]=t^{B(v,w)}$. Nondegeneracy of $B$ gives $Z(G)=[G,G]=\langle t\rangle$. The plus form has $28$ anisotropic labels and $35$ nonzero singular labels. Each $X_i,Z_i$ has four negative eigenvalues, so $R$ is oriented. Every noncentral group element has real trace zero.

Put $W=R\otimes\mathbb C$, of complex rank eight. Its determinant is trivial. Pairing the $6n$ real copies identifies their oriented representation with the realification of $W^{\oplus3n}$. Interleaving two eight-dimensional bases has sign $(-1)^{28}=1$, so this identification preserves the fixed orientation. The actual homomorphism

\[
G\longrightarrow SU(24n)\longrightarrow\operatorname{Spin}(48n)
\tag{2}
\]

defines the canonical Spin lift. At $t$, the special-unitary path correction to the positive Clifford volume is $(-1)^{24n/2}=1$, so its parity lift is positive. Equivalently, the repeated Spin(8) vector map descends to a continuous $SO(8)\to\operatorname{Spin}(48n)$ because its covering kernel maps to $(-1)^{6n}=1$; this fixes the same canonical lift.

The other Spin lifts are indexed by $\ell\in\operatorname{Hom}(G,C_2)=A^*$, by multiplication with $(-1)^{\ell}$. All $64$ characters kill $t$, hence all lifts preserve positive parity.

## Exact integral obstruction

Let $P=p_1(R)=-c_2(W)$. The matrices $T_v$ form a basis of $\operatorname{End}_{\mathbb R}(R)$, and

\[
T_v^{\mathsf T}=(-1)^{q(v)}T_v,\qquad
T_wT_vT_w^{-1}=(-1)^{B(w,v)}T_v.
\]

Identifying skew-adjoint endomorphisms with $\Lambda^2R$ therefore gives an actual decomposition into $28$ sign lines:

\[
\Lambda^2R=\bigoplus_{q(v)=1}\mathbb R_{B(-,v)}.
\tag{3}
\]

After the duality that exchanges the two hyperbolic coordinate triples, these character labels still obey $q=1$. Let $u_1,\ldots,u_6\in H^2(BA;\mathbb Z)$ denote the basic sign-line Chern classes. Each is killed by two. Among the $28$ labels, every coordinate occurs $16$ times, each hyperbolic partner pair occurs together $10$ times, and every other coordinate pair occurs together $8$ times. To see these counts, a fixed coordinate determines its partner once the other four coordinates are chosen; a fixed partner pair leaves the zero locus of a split four-space. For two unpaired fixed coordinates, after choosing the remaining hyperbolic pair, the two unfixed partners satisfy one nonzero linear equation, giving $4\cdot2=8$ choices.

Thus the coefficients of the second Chern polynomial of (3) are

\[
[u_i^2]c_2=\binom{16}{2}=120,\qquad
[u_iu_j]c_2=16^2-N_{ij}\in\{246,248\}.
\]

All are even, and all products $u_iu_j$ are killed by two. Hence $c_2(\Lambda^2W)=0$ integrally, already over $BA$. The universal integral identity for a rank-eight complex bundle is

\[
c_2(\Lambda^2W)=6c_2(W)+21c_1(W)^2.
\]

Since $c_1(W)=0$, it follows that $6P=0$. Restriction and transfer from the trivial subgroup give $128P=0$, and $128-21\cdot6=2$ proves $2P=0$ globally. This uses integral characteristic polynomials and transfer, with no cohomological detection assumption on $G$.

For the lower bound, the elements $I=X_1Z_1$ and $J=Z_1X_2Z_2$ square to $t$ and anticommute. They generate a quaternion subgroup $Q$. Its first two real tensor factors form the quaternion representation, while the third factor is trivial; hence $R|_Q=\mathbb H\oplus\mathbb H$. For the defining complex two-dimensional quaternion representation $U$,

\[
P|_{BQ}=-4c_2(U)\ne0
\quad\text{in}\quad
H^4(BQ_8;\mathbb Z)=\mathbb Z/8\{c_2(U)\}.
\]

The generator statement follows from the sphere-bundle Gysin sequence: the free action on $S(U)=S^3$ makes the integration map multiplication by eight. Therefore

\[
\boxed{\operatorname{ord}P=2,\qquad
\lambda(6nR)=-c_2(W^{\oplus3n})=3nP.}
\tag{4}
\]

The formula has no cross term because $c_1(W)=0$. All $64$ Spin lifts have this same obstruction. Indeed, central Spin-character twisting changes no degree-four class: $B\operatorname{Spin}$ has no degree-two cohomology, so the multiplication pullback of $\lambda$ has no mixed term on $B\operatorname{Spin}\times BC_2$; on the central $BC_2$, the weight-two Spin circle restricts $\lambda=2z^2$ to zero. Thus every fixed Spin lift admits a String structure exactly when $n$ is even. No uniqueness or torsor calculation for these String structures is asserted here.

There is also a distinct check of the upper bound. Explicit Clifford lifts give $G\to\operatorname{Spin}(8)$ with $t$ mapping to the positive volume. Its positive half-spin representation factors through $A$ and splits into eight sign lines. The universal integral identity $c_2(S^+)=-p_1(R)$ then makes $2P=0$. Integrality is established on $B\operatorname{Spin}(8)$, whose fourth integral cohomology is torsion-free, before pullback. The [complete alternative proof](../msg/modular-extraspecial-eight-spinor-integral-gate-2026-10-06.md) checks the Clifford commutator sign and retains possible nonzero products of sign-line Chern classes.

## Actual quotient anomaly

Put $N=24n$ and $L=D_N^+$. The positive GSO extension is $V=V_L=F_{\mathrm{even}}\oplus S^+$. Its Spin kernel is $\{1,\omega_{48n}\}$; the other central scalar $-1$ acts as the quantum involution $\tau$, with sign $-1$ on the spinor summand. Each normalized lift therefore gives a faithful actual action

\[
q_\ell:A\longrightarrow\operatorname{Aut}(V),\qquad
q_\ell(v)=\tau^{\ell(v)}q_0(v).
\tag{5}
\]

For an anisotropic label $q(v)=1$, the special-unitary chart has $12n$ eigenvalues $i$ and $12n$ eigenvalues $-i$. The canonical shift is $a=(1/4)^{12n}\oplus(-1/4)^{12n}$. Reversing the $12n$ negative coordinates is an even Weyl transformation preserving $D_N^+$, and carries it to the canonical all-positive quartic branch. Its exact twisted minimum, including the Spin-character modification $\delta=\ell(v)\in\{0,1\}$, is

\[
\rho_\ell(v)=\frac{3n+\delta}{4},\qquad
\operatorname{type}_\ell(v)=n+\delta\pmod2.
\tag{6}
\]

This is the [frozen quartic minimum](quartic-fermion-sigma-comparison.md) with its parameter equal to $3n$; the traceless opposite-angle path establishes which actual Spin branch occurs.

For a nonzero singular label, the canonical chart has shift $b=0^{12n}\oplus(1/2)^{12n}$. Its determinant correction has even winding $6n$, so this is again the actual canonical branch. For either $\delta$, momenta in $L+b+\delta e_j$ have $12n$ half-integral coordinates and minimum squared norm $3n$. A sign change of a half-integral coordinate adjusts the old-label parity at no energy cost. Consequently

\[
\rho_\ell(v)=\frac{3n}{2},\qquad
\operatorname{type}_\ell(v)=0.
\tag{7}
\]

These positive-shift Li charts initially label inverse twists, which are the same involutions here; $2a,2b,2e_j\in L$. The actual cyclic-type function for all $63$ nontrivial elements is therefore

\[
T_\ell(v)=(\bar n+\ell(v))q(v),\qquad\bar n=n\bmod2.
\tag{8}
\]

For completeness, these cyclic types determine the full anomaly. Integral Künneth and the universal coefficient theorem give

\[
H^4(BA;\mathbb Z)\cong(C_2)^{6+15+20}.
\]

For degree-one mod-two coordinates $y_i$ and their integral Bocksteins $u_i=\beta y_i$, a basis is $u_i^2$, $u_iu_j$ for $i<j$, and $\beta(y_iy_jy_k)$ for $i<j<k$. Their mod-two reductions have distinct one-, two-, and three-variable supports, proving independence; the dimension count proves completeness. On a cyclic line generated by $v$, these restrict respectively as $v_i$, $v_iv_j$, and $v_iv_jv_k$ times the degree-four generator. The resulting squarefree Boolean monomials are independent, as successive evaluation on Hamming weights one, two, and three shows. Thus restriction to all cyclic lines is injective, including on the type-III part.

Write $\ell=\sum_i(a_ix_i+b_iz_i)$ in hyperbolic coordinates, and put $u_i=\beta x_i$, $v_i=\beta z_i$. The complete anomaly is consequently

\[
\begin{aligned}
\alpha_\ell={}&\sum_i(\bar n+a_i+b_i)u_iv_i\\
&+\sum_{i\ne j}\left(a_j\beta(x_iz_ix_j)+b_j\beta(x_iz_iz_j)\right).
\end{aligned}
\tag{9}
\]

Every nonzero $a_j$ or $b_j$ gives a nonzero triple coefficient with $i\ne j$: its triple contains a unique complete hyperbolic pair, so no other term cancels it. Hence all noncanonical lifts have nonzero anomaly. For the canonical lift, $\alpha_0=\bar n\sum_i u_iv_i$, which vanishes exactly for even $n$. The anomaly is the actual twisted-category associator class, whose cyclic restriction is the computed type; this argument does not infer vanishing from inflation to $G$.

## Consequence and review

The decisive target $n\equiv2\pmod4$ passes both first gates. For every positive even $n$, the canonical lift has zero global String obstruction and gives the unique anomaly-free action among the $64$ normalized Spin choices. This supports continuing to actual holomorphic extension existence and a globally normalized sigma comparison, but supplies neither conclusion itself. In particular, mixed $C_4\times C_2$ restrictions still require a coherent String normalization.

The constituent notes have complete independent reviews. The author read the entire assembled proof and passed it. Both independent complete-file reviews passed: [the integral and assembly review](../msg/modular-extraspecial-eight-combined-review-2026-10-06.md) and [the physical and assembly review](../msg/fusion-review-extraspecial-eight-canonical-2026-10-06.md). The research lead's [complete saved-file review](../msg/root-extraspecial-eight-gate-review-2026-10-06.md) also passed. Two explanatory precision changes in the coordinate-count paragraph and generator description were read back and passed; no formula or conclusion changed. This first-gate theorem is complete and frozen.
