# Origin current differential

Status: actual nonvacuum currents give an exact torsion-vacuum Ward boundary on the open origin curve, under the stated ideal-annihilation hypothesis. Integral jet interpolation proves this directly. The construction has an explicit proper-node obstruction and changes the collision vacuum object: its collision target kills the same torsion vacuum. An ordinary \(M/N\) Cauchy-current comparison retains both collision endpoints. None of these statements proves Lin–Pei divisibility. Written 2026-10-23.

## Scope and actual module

The [entry](../ENTRY.md) was read in full, starting from clean batch \(d4ddb47\). The [proper-origin comparison](origin-ward-transport.md), [actual global current presentation](ward-linking-comparison.md), and selected cyclic Ward operation are accepted inputs. This note does not reconstruct the scalar norm-one function.

Let \(A\) be the actual integral vertex algebra acting on the supplied lattices
\[
A\subseteq L\subseteq U,\qquad U=A^\#.
\]
Here \(U\) is an actual \(A\)-module; no multiplication of two arbitrary \(U\)-states is used. For the prescribed scalar \(\nu\), put
\[
C_\nu=L\cap\nu^{-1}U,\qquad
Q_\nu=U/C_\nu,\qquad
D_\nu=A\cap\nu^{-1}U,\qquad
V_\nu=A/D_\nu.
\tag{1}
\]
The argument applies whenever these are the actual coordinate-stable module lattices of the torsion-vacuum construction. Then \(D_\nu=A\cap C_\nu\) is an ideal of \(A\), and \(V_\nu\) is the vacuum-generated submodule of \(Q_\nu\). Every field with label in \(D_\nu\) is zero on all of \(V_\nu\).

Assume the selected row satisfies
\[
\nu A_n\subseteq U_n,\qquad n>0.
\tag{2}
\]
Thus \(A_n\subseteq D_\nu\). Choose dual bases
\[
p_i\in A_n,\qquad w_i\in U_n,\qquad
B(p_i,w_j)=\delta_{ij}.
\tag{3}
\]
This uses the canonical \(A_n/U_n\) pairing, not a perfect form on \(A_n\). The same calculation works for a smaller physical row, with its actual pairing ideal in place of the unit pairings in (3).

The current differential is the actual operator presentation
\[
d[J;v]=\rho(J)v.
\tag{4}
\]
In particular, at residue characteristic two no abstract Lie structure on an unsaturated current quotient is needed.

## Integral annihilator jet

For \(p\in A_n\), write \(E^{(k)}p=L_1^kp/k!\). The supplied coordinate lattice makes these integral. The actual annihilation identity is
\[
q_p=(-1)^n\sum_{k\geq0}
(E^{(k)}p)_{2n-k-1},\qquad
q_pw=B(p,w)\mathbf1
\quad(w\in U_n).
\tag{5}
\]
It follows from invariant contragredience and the creation identity. Only finitely many \(k\) occur, and every nonzero label in (5) has positive weight. Since \(D_\nu\) is coordinate-stable, all these labels belong to \(D_\nu\).

Let \(a\) be a smooth additional origin, disjoint from the retained marked divisor \(D=P_1+\cdots+P_r\). Its coordinate is \(u=z/a-1\). For a term with label weight \(h=n-k\), put
\[
\ell_k=2n-k=n+h.
\]
A regular current whose local coefficient is
\[
u^{\ell_k-1}\pmod {u^{\ell_k}}
\tag{6}
\]
acts on \(w\in U_n\) by exactly \((E^{(k)}p)_{\ell_k-1}w\): all higher Taylor terms have negative output weight and vanish.

In the accepted logarithmic current frame, a global coefficient \(F_k(z;a)\) gives
\[
J_k=F_k(z;a)\,z^{h-1}E^{(k)}p\,dz.
\tag{7}
\]
Its expression at the origin has coefficient
\((1+u)^{h-1}F_k(a(1+u);a)\). Therefore the needed coefficient jet is
\[
F_k(a(1+u);a)
\equiv (1+u)^{1-h}u^{\ell_k-1}
\pmod {u^{\ell_k}}.
\tag{8}
\]
This is integral, including for negative binomial exponents.

These jets can be interpolated by actual global regular currents. Take \(m\geq2n+1\), and allow poles of order at most \(m\) at the old retained marks. Over an affine neighborhood in the smooth origin open, use
\[
0\longrightarrow\mathcal O_C(mD-\ell_k a)
\longrightarrow\mathcal O_C(mD)
\longrightarrow\mathcal O_C(mD)|_{\ell_k a}
\longrightarrow0.
\tag{9}
\]
On every component of an \(I_r\) fiber the first line bundle has positive degree: it has degree \(m-\ell_k\geq1\) on the component containing \(a\), and degree \(m\) elsewhere. The normalization sequence shows its \(H^1\) vanishes over the integral base; evaluation at the two ends of each component is surjective because its degree is at least one. The smooth fibers have positive total degree. Cohomology and base change, followed by formal lifting in the smoothing parameter, give a surjective jet map in (9).

Its target is a finite free jet module in the coordinate \(u\), so locally on the origin base it admits a lift of (8). No integer or discriminant denominator is introduced. The currents (7) are regular at the semistable nodes in the accepted logarithmic state extension; their opposite-branch descendants remain in \(D_\nu\).

## Exact open-origin boundary

Put a \(V_\nu\)-vacuum at every old retained point and the class of \(w_i\) in \(Q_\nu\) at the new origin. Every old-mark residue of (7) is zero, including negative modes, because its label belongs to \(D_\nu\) and the entire field is zero on \(V_\nu\).

With interpolating currents \(J_{i,k}\), define
\[
Z_i=(-1)^n\sum_k
[J_{i,k};\mathbf1_{V_\nu}^{\otimes r}\otimes\overline w_i].
\tag{10}
\]
Equations (5)–(8) give the exact boundary
\[
\boxed{
dZ_i=
B(p_i,w_i)\,
\mathbf1_{V_\nu}^{\otimes r}\otimes\overline{\mathbf1}_{Q_\nu}.
}
\tag{11}
\]
There is no positive-weight smoothing correction. Summing gives
\[
d\sum_i Z_i=d_n\,
\mathbf1_{V_\nu}^{\otimes r}\otimes\overline{\mathbf1}_{Q_\nu}.
\tag{12}
\]
For the dual bases (3), the individual identity (11) is stronger: the torsion vacuum itself is a boundary on this open pointed Ward presentation. Inserting \(L_0\) on the label multiplies (12) by \(n\).

This does not show that the vacuum state is zero in \(Q_\nu\). It shows that a particular augmented Ward quotient kills it. A scalar functional taking that torsion vacuum to a nonzero linking value consequently cannot be assumed to descend to this quotient.

Changing a jet interpolant changes \(J_{i,k}\) by a current whose origin action on \(w_i\) is zero. Its old-mark action remains zero. Thus differences of local choices in (10) are actual degree-one cycles. The local primitives can have a Čech gluing class in the kernel of (4); a global primitive is not supplied merely by the local surjectivity of (9).

## Proper-node jet obstruction

The obstruction to extending this particular interpolation over a stabilized origin node is explicit. When the new origin reaches an old node, stabilization inserts a rational bubble with two nodes and the new origin. No old retained point lies on this bubble. The pullback of \(\mathcal O_C(mD)\) therefore has degree zero there, for every \(m\).

Choose the bubble coordinate \(x\), its nodes at \(0,\infty\), and its origin at \(x=1\). A global coefficient regular at both nodes restricts to a constant on the bubble. For a homogeneous label of weight \(h\), its local current at the origin consequently has coefficient
\[
c(1+u)^{h-1},\qquad u=x-1.
\tag{13}
\]
Its highest possible mode is \(h-1\). Acting on a state of weight \(n>0\), every resulting state has weight at least \(n\); it cannot have a vacuum component.

For the required length \(\ell=n+h\), the interpolation defect is the explicit class
\[
\boxed{
u^{n+h-1}\ \bmod\
R\,(1+u)^{h-1}
\quad\text{in}\quad
R[u]/u^{n+h}.
}
\tag{14}
\]
It is nonzero with unit highest coefficient. The quotient by the displayed primitive rank-one vector is free of rank \(n+h-1\). Thus the obstruction survives modulo two and three and cannot be removed by increasing the old pole bound \(m\).

Equivalently, the line bundle in (9) has degree \(-\ell\) on the new bubble, and its jet-evaluation cokernel has the corresponding missing directions. Allowing a pole at a node, changing the allowed coefficient sheaf, or inserting an additional nonvacuum bubble state could change this calculation. Each would be additional data beyond the original global regular-current interpolation.

This is a finite jet obstruction at the actual proper boundary. It prevents treating (12) as an already extended differential on the accepted proper-origin \(H^1(\mathcal O_C)\) class.

## Collision vacuum quotient

The ideal-annihilation construction also changes the vacuum at a collision. A vacuum propagation rule
\[
V_\nu\otimes Q_\nu\longrightarrow Q_\nu
\]
whose vacuum acts as the identity requires
\[
Y_{Q_\nu}(d,z)=0\qquad(d\in D_\nu).
\tag{15}
\]
Indeed, the usual creation and module associativity identity would identify the field produced by the class of \(d\) in \(V_\nu\) with \(Y_{Q_\nu}(d,z)\). That class is zero. Conversely, if (15) holds, the module action factors through \(A/D_\nu\), so the usual vacuum rule does factor.

The universal quotient on which this rule can hold is
\[
\overline Q_\nu=Q_\nu/(D_\nu\cdot Q_\nu),
\tag{16}
\]
where \(D_\nu\cdot Q_\nu\) is the \(A\)-submodule generated by all modes of \(D_\nu\). Equation (5) gives
\[
\sum_iq_{p_i}\overline w_i=d_n\overline{\mathbf1}
\in D_\nu\cdot Q_\nu.
\tag{17}
\]
With a unit dual pair, already \(\overline{\mathbf1}\in D_\nu\cdot Q_\nu\). Thus the collision quotient itself deletes the torsion vacuum detected by (11). A comparison retaining its linking value must control this quotient; it cannot use an unproved vacuum-propagation identification with the original \(Q_\nu\).

## Ordinary dual collision current

The contrast with the original physical modules has an exact current formula. This paragraph uses the accepted \(M\)-module dual \(N\), without the ideal-annihilating quotient.

For \(b\in M_h,\ f\in N_h\), set
\[
\Xi_h(b,f;u)=(-1)^h\sum_{k\geq0}
u^{2h-k-1}Y_N(E^{(k)}b,u)f.
\tag{18}
\]
Contragredience cancels \(e^{uL_1}e^{-uL_1}\), giving, for every \(c\in M\),
\[
\langle\Xi_h(b,f;u),c\rangle
=u^{-1}\langle f,Y_M(b,u^{-1})c\rangle.
\tag{19}
\]
Therefore
\[
\Xi_h(b,f;u)=f(b)u^{-1}\mathbf1+
\sum_{m\geq1}u^{m-1}C_m(b,f),
\qquad C_m(b,f)\in N_m.
\tag{20}
\]
All nonvacuum output is regular in the origin separation. Canonical coevaluation gives principal part \(d_hu^{-1}\mathbf1\); applying \(L_0\) to the first leg gives \(hd_hu^{-1}\mathbf1\).

This is realized by an actual global current near a collision with \(P_1=1\). Choose another retained mark \(P_j\), put \(a=1+u\), and set
\[
K_a(z)=Z(z/a,Q)-Z(z/p_j,Q),
\]
\[
J_h(b;u,z)=(-1)^h\sum_k
u^{2h-k-1}(1+u)^{k-h}
K_a(z)z^{h-k-1}E^{(k)}b\,dz.
\tag{21}
\]
The coefficient is elliptic, integral, regular at the semistable nodes, and has poles only at the moving origin and \(P_j\). Apply it to \(f\) at \(P_1\) and a genuine \(M\)-vacuum at the origin. Its origin residue inserts
\[
A_h(b;u)=(-1)^h\sum_k u^{2h-k-1}E^{(k)}b,
\tag{22}
\]
which is regular in \(u\). Its residue at \(P_1\) has principal part
\[
-f(b)u^{-1}\mathbf1.
\tag{23}
\]
To check (23), use
\(K_a(1+x)=(1+x)/(x-u)+\text{regular}\).
The Cauchy expansion evaluates the polynomial
\((1+x)^{h-k}\) at \(x=u\), cancelling the factor in (21); the remaining polar part is \(-\Xi_h\). Other retained-mark residues are regular in \(u\).

Under actual collision fusion, the apparently regular nonvacuum insertion (22) contributes
\[
Y_N(A_h(b;u),u)f=\Xi_h(b,f;u).
\tag{24}
\]
Its positive vacuum pole cancels (23). Thus coefficient extraction before fusion would discard an actual endpoint. This explains concretely why the ordinary dual current does not yield the isolated boundary (11).

If \(\lambda N_h\subseteq M_h\), multiplying the canonical coevaluation chain by \(\lambda\) makes it physical. Its unscaled physical-row defect is entirely in the regular positive-weight tail of (20), since its vacuum principal part is already integral. Removing that tail is additional descent, not a consequence of its regularity.

## A finite residue realization of the trace state

The same collision operator produces the corrected trace state without inserting its scalar value by hand. For canonical coevaluation in weight \(h\), denote the coefficient in (20) by \(C_{h,m}\). Pairing (19) with \(c\in M_m\) gives the right zero-mode trace. Skew symmetry and graded cyclicity give the integral generating-series identity
\[
\sum_{h\geq0}t^h\langle C_{h,m},c\rangle
=(-1)^m(1-t)^m
\sum_{h\geq0}t^h\operatorname{Tr}_{M_h}o(c).
\tag{25}
\]
Here \(t\) is an independent energy variable. One direct derivation puts
\(F_j(t)=\operatorname{Tr}(t^{L_0}T^{(j)}c_{m+j-1})\);
commuting the divided translation through the mode gives
\[
F_j=t^j\sum_{\ell=0}^j
\binom{m+j-1}{\ell}F_{j-\ell},
\qquad
F_j=\binom{m+j-1}{j}
\left(\frac{t}{1-t}\right)^jF_0.
\]
Summing the skew-symmetry signs proves (25). Only formal units \(1-t^j\) are inverted.

In particular
\[
\kappa_h=\sum_{k=1}^h(h-k+1)C_{k,2}\in N_2,
\qquad
L_2\kappa_h=hd_h\mathbf1.
\tag{26}
\]
There is also an actual elliptic residue selector. Write
\[
S_1(Q)=\sum_{s\geq1}\frac{sQ^s}{1-Q^s},\qquad
E_i(a)=-\delta_aZ(a/p_i,Q)-2S_1(Q).
\]
At \(u=a/p_i-1\), one has
\(E_i=(1+u)/u^2+O(u)\). Hence
\[
\operatorname{Res}_{P_i}
E_i(a)\,\Xi_h(b,f;u)\,\frac{da}{a}
=C_2(b,f).
\tag{27}
\]
Equations (18), (26), and (27) are an explicit local OPE/residue construction of the trace-state endpoint. The current \(\omega v^3\,dv\), in the separate coordinate \(v\) at the fused output, acts on it as \(L_2\). This is a local collision-output differential. Its extension as a global regular current still has the retained-mark contributions and the node jet restriction described above.

The substantive output is therefore an actual open-origin boundary with a finite proper-node defect, together with the precise collision quotient and ordinary dual endpoint comparison. An integral comparison killing the original proper-origin class while retaining its linking functional remains unproved.
