# Dihedral physical orbifold gate

This note proves the actual physical construction requested in [the dihedral prospect](root-dihedral-fermion-next-2026-10-06.md). It determines the positive-parity Spin action, all four Spin-character choices, both reflection orbifold lattices, the full quotient anomaly, and all six independent-pair twisted traces. It then constructs an actual holomorphic extension and computes its character. Global String trivializations and spectral comparison remain separate gates.

Let

\[
G=D_8=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle,
\qquad t=r^2,
\qquad m=12n,\quad N=2m=24n,
\]

where $n\ge1$. The real representation is $24n$ copies of the defining real plane, of total rank $48n$. Put $L=D_N^+$ and $V=V_L$.

## Result

There are exactly four Spin lifts of the fixed real action. All send $t$ to the positive volume element. Write their character parameters as $\varepsilon=\ell(r)$ and $\delta=\ell(s)$. Their actual quotient actions on $V$ have full anomaly

\[
[\omega_{\varepsilon,\delta}]=(n+\varepsilon)(u^2+uv)
\quad\text{in }H^4(B(C_2^2);\mathbb Z),
\tag{1}
\]

where $u,v$ are dual to $\bar r,\bar s$. Thus the good choices are exactly $\varepsilon=n\bmod2$, with either $\delta$. Those two actual actions are Spin-conjugate.

For either good choice and every coherent trivialization of the zero quotient anomaly, there is an actual strongly rational holomorphic VOA $W$ of central charge $24n$ with

\[
Z_W=\frac{Z_{L_{3n}}+2Z_{P_n}-Z_{D_{24n}^+}}2.
\tag{2}
\]

Here $L_{3n}$ is the lattice in the frozen [quartic comparison](../work/quartic-fermion-sigma-comparison.md). The rank-$24n$ reflection lattice $P_n$ is

\[
P_n=
\begin{cases}
\text{the extension of }D_{12n}\perp D_{12n}
\text{ by }\{(0,0),(s,s),(c,v),(v,c)\},&n\text{ odd},\\
D_{12n}^+\perp D_{12n}^+,&n\text{ even}.
\end{cases}
\tag{3}
\]

The symbols $0,v,s,c$ in (3) are discriminant cosets, not group elements. All six ordered pairs of distinct nonidentity quotient elements have zero actual twisted trace, for every scalar normalization, including both reflection quantum signs. Equation (2) follows only after the actual extension and these traces are established below.

## Positive Spin action

Complexifying the real defining plane gives a complex two-dimensional representation $U$ with determinant the reflection character. The direct sum $U^{\oplus m}$ has determinant one because $m=12n$ is even. Its underlying real representation is the required $2m=24n$ real-plane copies, with the product orientation, and

\[
G\longrightarrow SU(N)\longrightarrow\operatorname{Spin}(2N)
\]

gives the canonical actual Spin lift.

In a unitary eigenbasis for $r$, each complex pair is

\[
r=\begin{pmatrix}i&0\\0&-i\end{pmatrix},\qquad
s=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
rs=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\tag{4}
\]

These matrices satisfy the dihedral relation exactly. Parity is $-I_N$. Its special-unitary Spin lift differs from the positive volume endpoint by $(-1)^{N/2}=(-1)^{12n}=1$, so $t$ has the required positive normalization.

Two lifts of the fixed orthogonal action differ by a character $G\to\{\pm1\}$. Since $[G,G]=\langle t\rangle$ and $G/\langle t\rangle\cong C_2^2$, there are exactly four such characters, with independent values $\varepsilon,\delta$ on $r,s$. They all kill parity and retain its normalization.

In the positive GSO extension

\[
V=F_{\mathrm{even}}\oplus S^+\cong V_{D_N^+},
\]

positive volume acts trivially, while the central scalar $-1$ of Spin acts by the quantum involution $\tau$, equal to $+1$ on $V_{D_N}$ and $-1$ on the spinor coset. Thus the three quotient involutions are the actual operators

\[
g=\tau^\varepsilon r_0,\qquad
h=\tau^\delta s_0,\qquad
k=gh=\tau^{\varepsilon+\delta}(rs)_0.
\tag{5}
\]

Their Spin commutators are parity, which is killed on $V$, so they commute on the entire VOA. The action of $A=\{1,g,h,k\}$ is faithful: its three nonidentity elements have nonscalar orthogonal representatives and act nontrivially on the adjoint current space.

The two values of $\delta$ at fixed $\varepsilon$ are actually conjugate. Choose one original oriented real defining plane and let $J=e_1e_2$ be its Clifford volume, viewed as an element of $\operatorname{Spin}(48n)$. Rotation preserves that plane's orientation, while reflection reverses it. For any chosen lifts $R,S$ of $r,s$ this gives

\[
RJR^{-1}=J,\qquad SJS^{-1}=-J,
\]

and hence $JRJ^{-1}=R$ and $JSJ^{-1}=-S$. The orthogonal image of $J$ is $-I$ on that one plane and identity elsewhere. Conjugation by $J$ therefore changes $\delta$ and preserves $\varepsilon$, including after the GSO quotient. No unrelated choice of lattice lift is being used.

## Actual cyclic action

The rotation in (4) has the opposite-angle determinant-one path in each pair. Its exact inner action on $V_L$ is the shift

\[
a_\varepsilon=a+\varepsilon e_1,
\qquad
a=\tfrac14(1,-1)^m,
\qquad
2a=\tfrac12(1^N)+(0,-1)^m\in L.
\tag{6}
\]

Indeed $\exp(2\pi i e_j(0))=\tau$ on $V_L$, independently of $j$. An even number $m$ of coordinate sign changes identifies the opposite-angle chart with the all-positive quartic chart while preserving the positive spinor lattice. The frozen quartic result therefore gives

\[
\rho_g=\frac{3n+\varepsilon}{4},\qquad
\operatorname{type}(g)=n+\varepsilon\pmod2.
\tag{7}
\]

For $\varepsilon=n\bmod2$, the actual cyclic orbifold is $V_{L_{3n}}$.

For either reflection, diagonalize its eigenlines in each pair. In that chart the canonical shift is

\[
b=(0,\tfrac12)^m.
\tag{8}
\]

Its actual Spin sign is fixed as follows. The displayed real-plane angles have total $m\pi$. Correcting one angle by $-m\pi$ gives a special-unitary path and changes the Spin endpoint by $(-1)^{m/2}=(-1)^{6n}=1$. Thus (8) describes the canonical action on the full GSO extension. The canonical $s$ and $rs$ are conjugate inside the special-unitary group, using $\operatorname{diag}(e^{i\pi/4},e^{-i\pi/4})$ in each pair. Their character-modified shifts are consequently

\[
b+\delta e_1,\qquad b+(\varepsilon+\delta)e_1,
\tag{9}
\]

in their respective eigenbases. Since $2b\in D_N$, these are involutions.

The actual Li twisted module for an inner shift $u$ has momenta $L+u$ and conformal energies $\|p\|^2/2$ plus nonnegative integer oscillator energy, as in the [Li-shift formula recalled by Lam–Shimakura, Proposition 3.1 and equation (3.2)](https://arxiv.org/html/1501.05094#S3.SS1). This positive-shift convention initially gives the inverse twist; every bosonic action here is an involution and $2u\in L$, so it is the same actual twisted module, with $L+u=L-u$.

For either shift in (9), every momentum has exactly $m$ half-integral coordinates and $m$ integral coordinates, whether its old lattice label is integral or spinorial. Its squared norm is therefore at least $m/4$. This lower bound is attained in either old-label coset and for either quantum sign: cancel any integer displacement and choose the signs of the half-integral coordinates to repair the even-sum condition. Changing one such sign changes the old-label parity without increasing its norm. Hence

\[
\rho_h=\rho_k=\frac m8=\frac{3n}{2},\qquad
\operatorname{type}(h)=\operatorname{type}(k)=0.
\tag{10}
\]

These minima concern the actual bosonic twisted modules, not just a fermion vacuum count.

The cyclic self-insertion can also be fixed explicitly. For a shift $u$, let $Q_u$ be the bare diagonal action on the old lattice labels, $Q_ue^\lambda=e^{2\pi i(u,\lambda)}e^\lambda$, with identity action on the oscillators. Since the old lattice has integral conformal weights,

\[
\Phi_u=e^{2\pi iL_0^{\mathrm{tw}}}
=e^{2\pi i u^2/2}Q_u.
\tag{C1}
\]

In the exact charts (6), (8), and (9), where $e_1$ has zero $b$-coordinate, this reads

\[
\Phi_{a_\varepsilon}
=e^{2\pi i\,3(n+\varepsilon)/4}Q_{a_\varepsilon},
\qquad
\Phi_{b+\gamma e_1}=(-1)^{n+\gamma}Q_{b+\gamma e_1}.
\tag{C2}
\]

For the good rotation value and either reflection sign these are actual involutions. Their invariant subspaces are exactly the integral-weight twisted parts. An alternative shift representative may change the displayed bare phase; the operator $e^{2\pi iL_0^{\mathrm{tw}}}$ and its selected subspace are unchanged.

## Reflection lattice

Reorder the complex coordinates into the negative and positive eigenspaces and write

\[
B=D_m\perp D_m,
\qquad a_s=(\tfrac12(1^m),0^m).
\]

This is the same canonical reflection shift as (8) in the reordered chart. For $D_m$, use $v=e_1+D_m$, $s=\tfrac12(1^m)+D_m$, and $c=s+v$. Because $m=12n$ is divisible by four, its discriminant group is $C_2^2$, with

\[
q(v)=\tfrac12,\qquad q(s)=q(c)=\frac m8=\frac{3n}{2}\pmod1.
\tag{11}
\]

The original lattice has diagonal glue

\[
L/B=\{(0,0),(v,v),(s,s),(c,c)\}.
\tag{12}
\]

The canonical reflection acts on a momentum $x$ by $e^{2\pi i(a_s,x)}$. Its fixed lattice $L_0$ and its other eigencoset $L_1$ have glue labels

\[
L_0/B=\{(0,0),(s,s)\},\qquad
L_1/B=\{(v,v),(c,c)\}.
\tag{13}
\]

Its twisted momenta are $L+a_s$. Since $a_s^2/2=3n/2$, their integral conformal weights are precisely

\[
a_s+L_{n\bmod2}.
\tag{14}
\]

Consequently the actual cyclic extension lattice is

\[
P_n=L_0\cup(a_s+L_{n\bmod2}).
\tag{15}
\]

For even $n$, its labels are $00,ss,s0,0s$, giving $D_m^+\perp D_m^+$. For odd $n$, they are $00,ss,cv,vc$, giving (3). These four-label subgroups are isotropic by (11), so the lattices are even; their order four and $\det B=16$ make them unimodular. They are positive definite by construction.

This identifies an actual cyclic orbifold, not merely its theta series. The fixed VOA is $V_{L_0}$, because the automorphism is inner and fixes the Heisenberg oscillators. The Li realization identifies its integral twisted part with the lattice coset module in (14). The even lattice in (15) supplies its actual extension products. The scalar two-cocycle ambiguity for the resulting order-two simple-current extension is trivial, since $H^2(C_2,\mathbb C^\times)=0$.

Multiplying the reflection by $\tau$ replaces $a_s$ by $a_s+e_1$, whose discriminant label is $(c,0)$. The fixed labels become $00,cc$. The integral twisted labels become $c0,0c$ for even $n$, and $sv,vs$ for odd $n$. Reversing one coordinate in each $D_m$ factor exchanges $s,c$ simultaneously, fixes $0,v$, preserves the original lattice (12), and identifies the resulting lattice with $P_n$. This even coordinate sign change is also an actual Weyl conjugacy of the two reflection automorphisms. Thus both global reflections in (5), with whichever signs their character assigns, have the same actual cyclic orbifold character $Z_{P_n}$.

## Full quotient anomaly

For an involution, its cyclic anomaly is $4\rho\bmod2$. The three types in (7) and (10) are therefore $(n+\varepsilon,0,0)$ on the $g,h,k$ lines. The full rank-two detector is

\[
H^4(BA;\mathbb Z)=\mathbb F_2\{u^2,uv,v^2\},
\qquad
(A_0,B_0,C_0)\longmapsto(A_0,C_0,A_0+B_0+C_0).
\]

This is injective, and it yields (1). Hence choosing $\varepsilon=n\bmod2$ kills the full quotient class for all positive $n$, with either $\delta$. No inference from inflation to $D_8$ is used.

## Actual mixed-sector operator

The three matrices in (4) anticommute pairwise. In an eigenbasis of any one of them, either other matrix exchanges the two eigenlines of every complex pair. This remains true after a quantum-involution modification, whose Cartan action is trivial. Let $w$ denote this pair swap.

Fix a twisted element $x\in\{g,h,k\}$ with its shift $u$ from (6) or (9), and a distinct insertion $y$. In that chart write $H$ for the actual automorphism $y$. Choose a normalized bimultiplicative lattice cocycle $\epsilon_L$, and retain the actual coefficients

\[
H e^\lambda=\eta_H(\lambda)e^{w\lambda}.
\]

In particular, any quantum factor is part of $\eta_H$; it is not discarded. In the Li realization

\[
M_u=\bigoplus_{\lambda\in L}\mathcal F_{\lambda+u},
\]

put $d=wu-u$. The possibilities are

\[
d=-2a+\varepsilon(e_2-e_1)
\quad\text{or}\quad
d=2a+\gamma(e_2-e_1),\qquad\gamma\in\{0,1\}.
\tag{16}
\]

Thus $d$ is in the spinor coset of $L$ and $wd=-d$. Naturality of Li twisting gives $H:M_u\to M_{wu}$, covering the actual automorphism $H$. The identity-covering isomorphism

\[
T_d:M_{wu}\longrightarrow M_u,
\qquad
T_de^\lambda=\epsilon_L(\lambda,d)e^{\lambda+d}
\]

preserves creation operators and physical charge. Its covariance on the lattice fields follows from bimultiplicativity:

\[
\epsilon_L(\mu,\lambda)\epsilon_L(\lambda+\mu,d)
=\epsilon_L(\lambda,d)\epsilon_L(\mu,\lambda+d).
\]

Consequently the actual centralizer intertwiner is

\[
\mathcal H=T_dH,
\qquad
\mathcal He^\lambda
=\eta_H(\lambda)\epsilon_L(w\lambda,d)e^{w\lambda+d}.
\tag{17}
\]

It satisfies covariance with the actual insertion on all vertex operators and sends physical charge $p=\lambda+u$ to $wp$. Since $H^2=1$, cocycle compatibility gives the precise scalar square

\[
\mathcal H^2=\kappa I,
\qquad
\kappa=\eta_H(d)\epsilon_L(-d,d).
\tag{18}
\]

One may rescale by $\kappa^{-1/2}$ to make this one operator an involution, or use the scalar supplied by a coherent global trivialization. Every intertwiner for this actual insertion is a scalar multiple of (17), by irreducibility. The following vanishing applies to every such scalar.

## All six omitted traces

Every $\lambda\in L$ has integral pair differences $\lambda_{2j-1}-\lambda_{2j}$. Its physical pair differences are

\[
\lambda_{2j-1}-\lambda_{2j}+\tfrac12
+\varepsilon\mathbf1_{j=1}
\]

for a rotation twist, and

\[
\lambda_{2j-1}-\lambda_{2j}-\tfrac12
+\gamma\mathbf1_{j=1}
\]

for a reflection twist. They are always half-integral, so $L+u$ has no charge fixed by $w$. At each conformal weight there are finitely many charge blocks, and (17) sends each to a distinct block. Oscillator actions and cocycle phases stay within these off-diagonal blocks and cannot contribute to the trace. Thus

\[
\operatorname{Tr}_{M_x}\!\left(\zeta\mathcal H_y
q^{L_0-N/24}\right)=0
\quad\text{for all }x,y\in\{g,h,k\},\ x\ne y,
\tag{19}
\]

for every nonzero scalar $\zeta$. The result also holds on the integral-weight part. These are all six ordered quotient pairs with noncommuting dihedral lifts. The argument checks both directions directly and does not assume that a reflection is conjugate to a quarter rotation. It holds even before selecting the good $\varepsilon$.

## Actual extension

Choose $\varepsilon=n\bmod2$, either $\delta$, and one coherent trivialization of the zero anomaly. Put $U_0=V^A$. The [frozen quaternion existence proof](modular-quaternion-actual-extension-source-gate-2026-10-06.md) applies with the following hypotheses checked anew.

The seed $V$ is a positive-definite even unimodular lattice VOA, and $A$ is finite solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) makes $U_0$ strongly rational, with its unique inherited vacuum. [Gannon–Riesen, Theorem 3.1 and its restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify its braided module category, under the chosen trivialization, with $\mathcal Z(\operatorname{Vec}_A)$. Its sixteen simple objects $M_{(x,\chi)}$ are invertible and occur in the restrictions of the actual $x$-twisted modules.

Every nonvacuum simple module has strictly positive conformal weight. The nontrivial untwisted summands have no vacuum and hence weight at least one. The twisted minima are (7) and (10); in the good branch the smallest rotation value is $1$ at $n=1$, and the smallest reflection value is $3/2$. All remain positive for every $n\ge1$.

The proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) now identifies self-braiding with the actual conformal-weight twist. In the untwisted double it is $\chi(x)$. Hence the magnetic subgroup

\[
H_{\mathrm{mag}}=\{(x,1):x\in A\}
\]

is isotropic for the actual conformal grading; its orthogonal complement is itself, because monodromy with $(y,\chi)$ is $\chi(x)$. Theorem 4.2 of the same source therefore constructs a genuine strongly rational holomorphic VOA

\[
W\big|_{U_0}=\bigoplus_{x\in A}M_{(x,1)}
\tag{20}
\]

with the inherited conformal vector and central charge $24n$. This proves actual existence before the character calculation. It does not assert uniqueness across coherent trivializations.

## Normalized character

Use the actual centralizer operators supplied by the chosen coherent trivialization. On each twisted module, the self-insertion is $e^{2\pi iL_0}$: on $M_{(x,\chi)}$ both act as $\chi(x)$ by the preceding self-braiding and conformal-weight identification. Its invariant part is therefore precisely the integral-weight part used in the cyclic lattice constructions. Thus restricting these normalized operators to each cyclic subgroup gives the actual cyclic orbifold characters already computed, with no independent local sign choice.

Write $Z(x,y)$ for these physical twisted traces. Equation (20) gives

\[
Z_W=\frac14\sum_{x,y\in A}Z(x,y).
\]

By (19), the six independent pairs vanish. The remaining ten pairs are the union of the three cyclic squares, with the identity pair counted three times. Each cyclic square sums to twice its actual orbifold character. Consequently

\[
Z_W=\frac12\left(Z_{L_{3n}}+Z_{P_n}+Z_{P_n}-Z_{D_N^+}\right),
\]

which is (2). Different coherent trivializations differ by $H^2(A,U(1))\cong C_2$; the nontrivial choice changes signs only on the six independent ordered pairs. Their zero traces imply that the character is independent of this choice. No isomorphism between the resulting extension algebras is inferred from character equality.

At $n=1$, the reflection lattice has root system $D_{12}\perp D_{12}$: its nontrivial glue cosets have minimum squared norms $6,4,4$, so add no roots. Its weight-one dimension is $24+2\cdot264=552$, giving $Z_{P_1}=j-192$. The frozen quartic lattice has $Z_{L_3}=j-120$, while $Z_{D_{24}^+}=j+384$. Therefore

\[
Z_W=j-444,\qquad \dim W_1=300.
\]

These are consequences of the actual construction, used as a consistency check. No current-algebra identification or framing assertion is needed here.

## Review and boundary

The final saved proof has passed two independent whole-file reviews, including the exact cyclic phases, the mixed scalar square, and the final Li-convention clarification:

* [Clifford whole-file review](clifford-dihedral-combined-review-2026-10-06.md): **PASS**, no correction required.
* [Physical whole-file review](fusion-review-dihedral-whole-main-2026-10-06.md): **PASS**, no correction required.

The constituent proofs are [the Spin and reflection gate](clifford-dihedral-spin-reflection-gate-2026-10-06.md), with its [independent whole-file review](fermion-dihedral-reflection-lattice-gate-2026-10-06.md), and [the dihedral trace and extension gate](fusion-review-dihedral-trace-and-extension-2026-10-06.md), independently checked in [the anomaly and extension review](walsh-review-dihedral-anomaly-extension-2026-10-06.md). The author read the complete saved main proof and all these reports, and passed them. The parent also read and passed the complete main proof.

This physical gate and its descendant work are complete and frozen.

This note claims no equality with a spectral Euler section and makes no choice of simultaneous String restrictions to the two upstairs Klein-four subgroups. Those global compatibility questions remain the assigned separate gate.
