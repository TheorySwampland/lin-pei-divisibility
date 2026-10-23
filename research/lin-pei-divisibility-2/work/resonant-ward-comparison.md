# Resonant Ward comparison

Status: the canonical resonant current now has an integral diagonal weighting, an exact Möbius comparison with the first periodized coefficient, and an actual finite chain comparison with the selected global Ward boundary. The comparison retains a computable nonvacuum tail in weights \(n+1\) through \(4n-1\). A common original-row connecting cocycle evaluates both chains with opposite selected values. The Möbius exchange changes the sewing channel, so this does not identify the extra node chain with a current in the original global Ward complex or prove divisibility. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Retain the actual lattices and modules

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad C=L\cap\nu^{-1}U,
\qquad Q_\nu=U/C,
\]
\[
I=A\cap\nu^{-1}U,
\qquad E=(\nu A+L)/A,
\qquad H_I=(\nu I+L)/A,
\qquad \nu=u/d.
\tag{1}
\]

The only selected-row premise is \(\nu A_n\subseteq U_n\), hence \(A_n\subseteq I\). The [original-row exact sequence](original-row-invariant.md) is

\[
0\longrightarrow H_I\longrightarrow E
\longrightarrow A/I\longrightarrow0,
\tag{2}
\]

dual to the vacuum-generated inclusion \(A/I\subseteq Q_\nu\). Its distinguished vacuum lift is \(v_\nu=\nu\mathbf1+A\), and \((H_I)_0=0\).

Write \(a,b\) for the two node parameters and \(Q=ab\). This \(Q\) is the sewing parameter, distinct from the module \(Q_\nu\). All selected global formulas below are taken modulo \(Q^{n+1}\). No midpoint condition or perfect vertex lattice is added.

## The diagonally weighted resonant chain

Choose invariant dual bases \(p_i\in A_n\), \(w_i\in U_n\), and put

\[
\alpha_{ik}=L_1^{(k)}p_i,
\qquad h=n-k,
\qquad f_{n,k}(x)=x^{-1}(x-1)^{2n-k}.
\tag{3}
\]

Only \(0\le k<n\) occurs: \(L_1^np_i=0\) by pairing with the vacuum and using \(T^n\mathbf1=0\). For a Laurent polynomial \(f=\sum_jf_jx^j\), use the actual paired mode operator

\[
P_\alpha(f)=\sum_j f_j\alpha_j
\tag{4}
\]

on \(A,U\). The right field is

\[
\mathscr R_w(z)b=e^{zT}Y_U(b,-z)w.
\tag{5}
\]

The [resonant cycle](derived-node-comparison.md#opposite-euler-and-the-surviving-residue) for the \(k\)-th label has coefficient \(a^nb^{n-k}f_{n,k}\). Multiplying that cycle by \(b^k\) gives the actual integral diagonal sum

\[
\boxed{
\mathcal R_n^{\rm diag}
=(-1)^n\sum_{i,k}
[Q^nP_{\alpha_{ik}}(f_{n,k});\mathscr R_{w_i}(1)].
}
\tag{6}
\]

Every current in (6) is regular at the old node. After dividing by the weight frame \(x^{h-1}\), its scalar coefficient is

\[
Q^n x^{-h}(x-1)^{n+h},
\]

whose Laurent exponents lie in \([-h,n]\), inside the permitted window \([-n,n]\) for \(a^nb^n\). This weighting does not divide by either smoothing parameter.

The actual two-node Jacobi identity gives \(d\mathcal R_n^{\rm diag}=0\) in the typed-field complex. Its origin Taylor coefficient vanishes through the largest mode that can act on \(w_i\). The two node terms nevertheless have the same nonzero selected endpoint. Canonical annihilation gives

\[
(-1)^n\sum_{i,k}(\alpha_{ik})_{2n-k-1}w_i
=d_n\mathbf1.
\tag{7}
\]

Accordingly each node endpoint of (6), after evaluating on the input vacuum and projecting the output to weight zero, is exactly

\[
\boxed{Q^nd_n\mathbf1.}
\tag{8}
\]

The equality uses the actual mode products in (7), not evaluation of a formal smoothing series at \(b=1\).

## An exact Möbius current comparison

The finite vector-valued current in (6), for one \(p\in A_n\), is

\[
\mathcal J_n^{\rm diag}(p)
=(-1)^nQ^n x^{-1}(x-1)^{2n}
\exp\bigl(L_1/(x-1)\bigr)p\,dx.
\tag{9}
\]

The supplied divided coordinates make (9) integral; its apparent inverse powers are cleared termwise. Under

\[
z=\frac{x}{x-1},
\tag{10}
\]

the [explicit current transformation](mobius-residue-comparison.md) gives

\[
\boxed{
\phi_*\mathcal J_n^{\rm diag}(p)
=Q^n\left(\frac pz-\frac p{z-1}\right)dz.
}
\tag{11}
\]

The first term is precisely the \(Q^n\)-coefficient of the existing periodized current \(J_n(p)\). The second term is an actual pole at the exchanged point. In the local coordinate \(u=z-1\), its combined residue operator is

\[
Q^n\left(\sum_{j\ge0}(-1)^j p_j-p_{-1}\right),
\tag{12}
\]

with the positive-mode sum finite on every input state. Thus the correction cannot be discarded as a scalar normalization.

The points transform as \(0\mapsto0\), \(\infty\mapsto1\), and \(1\mapsto\infty\). The old origin becomes the outgoing point and an old node becomes the new mark. Formula (11) is therefore a change of sewing channel, not an automorphism of the old Tate node pairing. The local coordinate series at all three points are recorded in the supporting note. The following direct mode calculation handles the state endpoints without assuming that this channel exchange has already descended to the original global Ward complex.

## Evaluation is an actual chain map with a creation defect

For the finite-band node operators, let \(\mathscr H\) be the module of typed right fields \(A\to\widehat U\), with action

\[
X\cdot F=X^UF-FX^A.
\tag{13}
\]

The ordinary evaluation map

\[
\operatorname{ev}:\mathscr H\otimes_R A\longrightarrow\widehat U,
\qquad F\otimes a_0\longmapsto F(a_0)
\tag{14}
\]

is equivariant for the diagonal action. Indeed,

\[
\operatorname{ev}\bigl((X\cdot F)\otimes a_0+F\otimes Xa_0\bigr)
=X^UF(a_0).
\]

Consequently (14) induces an actual map of Chevalley complexes. Anchoring the input at the vacuum is not itself equivariant; its exact degree-one defect is

\[
\boxed{
d[X;F\otimes\mathbf1]
=(X\cdot F)\otimes\mathbf1+F\otimes X\mathbf1.
}
\tag{15}
\]

For the cycle (6), the first term sums to zero and the second term is the retained node creation state. This supplies the typed chain comparison behind (8).

These completed formulas use only finite-band node operators and are read weight by weight. No action of an arbitrary infinite positive-mode global current on a completed output is assumed. The next construction truncates the coefficient states and gives an actual finite chain in the common mode complex, where the original global current operators are well-defined on every input.

## A finite node chain in the selected state range

Let \(\Pi_{\le m}\) denote the ordinary projection to weights at most \(m\), and set

\[
u_i=\Pi_{\le3n-1}e^Tw_i
=\sum_{r=0}^{2n-1}T^{(r)}w_i.
\tag{16}
\]

Define the actual finite state-current chain

\[
\Theta_n=(-1)^n\sum_{i,k}
[Q^nP_{\alpha_{ik}}(f_{n,k});u_i],
\]
\[
\mathcal A_n=(-1)^n\sum_{i,k}
P_{\alpha_{ik}}(f_{n,k})u_i,
\qquad d\Theta_n=Q^n\mathcal A_n.
\tag{17}
\]

The current modes in (17) shift weight between \(-n\) and \(h\le n\). Therefore

\[
\mathcal A_n\in U_{\le4n-1}.
\tag{18}
\]

Replacing \(u_i\) by the completed \(e^Tw_i\) changes only output weights at least \(2n\), because every discarded input has weight at least \(3n\). Hence the finite boundary agrees with the completed one through weight \(2n-1\).

The completed boundary has a useful exact state expression. In (15),

\[
P_{\alpha_{ik}}(f_{n,k})\mathbf1=(-1)^k\alpha_{ik}.
\]

It follows that

\[
\Omega_n=(-1)^n\sum_i
\mathscr R_{w_i}(1)e^{-L_1}p_i
=(-1)^n\sum_iY(p_i,1)e^{-L_1}w_i.
\tag{19}
\]

The second equality uses symmetry of canonical coevaluation in the generic invariant pairing. Its right side is integral, since every label \(p_i\) is in \(A\) and every coefficient state is in \(U\). Thus it is a valid equality in the product of actual graded \(U\)-spaces, without a perfect form on \(A\).

Put \(r=(-1)^{L_0}\), acting on states and by conjugation on their actual modes. The invariant form, the lattices in (1), and the vacuum are preserved. Expansion of (19) gives

\[
r\Omega_n
=(-1)^{n+1}\sum_i\sum_{j\in\mathbb Z}
(-1)^j(p_i)_j e^{L_1}w_i.
\tag{20}
\]

The nonnegative-mode part is exactly the existing first smoothing state

\[
\widetilde G_n
=(-1)^{n+1}\sum_i\sum_{j\ge0}
(-1)^j(p_i)_j e^{L_1}w_i.
\tag{21}
\]

The remaining negative-mode part has weights at least \(n+1\). Indeed, every nonzero component of \(e^{L_1}w_i\) has weight at least one, and \(j<0\). There is no weight-zero component, since \(L_1^nw_i=0\).

Apply \(r\) as a chain isomorphism to (17), and write \(\widehat\Theta_n=r\Theta_n\). Define the completely finite tail

\[
\boxed{
\mathcal N_n=r\mathcal A_n-\widetilde G_n.
}
\tag{22}
\]

Equations (18)–(21) prove

\[
\boxed{
\mathcal N_n\in U_{n+1,\ldots,4n-1},
\qquad
d\widehat\Theta_n
=Q^n(\widetilde G_n+\mathcal N_n).
}
\tag{23}
\]

Through weight \(2n-1\), this tail is exactly
\((-1)^{n+1}\sum_{i,j<0}(-1)^j(p_i)_je^{L_1}w_i\). In higher weights, (16)–(22) specify the required finite cutoff correction. Thus (23) does not pair two infinite completions or discard a cutoff error.

## Comparison with the periodized boundary

The existing selected global chain is

\[
z_n=\sum_i[J_n(p_i);(-1)^ne^{L_1}w_i],
\qquad
dz_n=\widetilde S_n-Q^n\widetilde G_n
\pmod{Q^{n+1}}.
\tag{24}
\]

The state \(\widetilde S_n\) has positive weight at most \(4n\). Regard both (24) and the finite node chain (23) in the common actual mode-operator complex, and reduce their outputs to \(Q_\nu\) if desired. Their sum gives the strict finite chain identity

\[
\boxed{
d(z_n+\widehat\Theta_n)
=\widetilde S_n+Q^n\mathcal N_n
\pmod{Q^{n+1}}.
}
\tag{25}
\]

Every state on the right is nonvacuum, and every displayed output lies in the already selected weight range \(\le4n\). The new degree-one chain uses input grades through \(3n-1\), so it enlarges the old selected source rather than identifying it with the former source \(A_n\otimes(Q_\nu)_n\). Equation (25) compares actual currents and states; it is stronger than equality of their vacuum coefficients.

The common complex is the complex of actual mode operators generated by the original global currents and the indicated finite node currents, acting on the direct sum of state spaces. The latter are not yet identified with global currents for the original Tate node pairing. Formula (11) explains the additional pole and changed sewing channel. Thus (25) is not an assertion that its left side belongs to the old global Ward subcomplex without adding this channel comparison.

## The common original-row cocycle

Let \(\mathfrak a_I\) be the operator Lie algebra generated by the two sets of currents in (25). All their labels lie in \(I\), including the divided \(L_1\)-descendants and their reflected labels. They preserve the modules in (1) and act trivially on \(A/I\). The actual sequence (2) therefore has a connecting cocycle

\[
\boxed{
c_{\rm mode}(X)=-X^\dagger v_\nu
\in\widehat H_I.
}
\tag{26}
\]

Its restriction along the original global-current inclusion is exactly the previously constructed \(c_I\), hence represents the restriction class \(\beta_I\). Its restriction to the node-current algebra uses the same module sequence and the same vacuum lift. This is a naturality statement for an actual connecting class, not a definition of a new scalar defect.

For every finite state-current chain \(\sum[X;u]\), invariant duality gives

\[
\sum B(u,c_{\rm mode}(X))
=-B\left(d\sum[X;u],v_\nu\right)
\pmod R.
\tag{27}
\]

The reflected finite node chain consequently has

\[
\boxed{
\langle c_{\rm mode},\widehat\Theta_n\rangle
=-Q^n\nu d_n,
\qquad
\langle c_{\rm mode},z_n\rangle
=+Q^n\nu d_n
\pmod{Q^{n+1}}.
}
\tag{28}
\]

These are evaluations of a cochain on specified chains, which need not be cycles. Their cancellation is explained by the actual pure-nonvacuum boundary (25).

At the typed level, (27) and the evaluation defect (15) give

\[
B(F\mathbf1,c_{\rm mode}(X))
=-B\bigl((X\cdot F)\mathbf1+F(X\mathbf1),v_\nu\bigr).
\tag{29}
\]

For the resonant typed cycle, the first term sums to zero and the second term is precisely its nonvacuum input-creation endpoint. On the finite chains used in (28), every pairing is finite. Thus (15), (25), and (29) provide the requested chain-level bridge from the resonant two-node carrier to the original-row connecting construction.

## The retained finite pairing

Suppose a correction \(h(Q)=\sum_{j=0}^nQ^jh_j\in\widehat H_I[[Q]]/(Q^{n+1})\) makes the vacuum functional invariant under the common mode algebra \(\mathfrak a_I\). Pairing (23) and (25) with that corrected functional gives

\[
\boxed{
B(\widetilde G_n^++\mathcal N_n,h_0)
=\nu d_n\pmod R,
}
\tag{30}
\]
\[
\boxed{
B(\widetilde S_n,h_n)+B(\mathcal N_n,h_0)=0\pmod R.
}
\tag{31}
\]

Their combination is exactly the old original-row nonvacuum equation. These are finite pairings: \(\widetilde S_n\) has weights at most \(4n\), \(\widetilde G_n^+\) at most \(2n-1\), and \(\mathcal N_n\) lies between \(n+1\) and \(4n-1\).

The lower bound on \(\mathcal N_n\) does not remove it from the selected correction. The original finite problem permits \(h_0\) in all the indicated grades of \(H_I\), and no vanishing of its pairing with \(\mathcal N_n\) is supplied. A correction invariant only under the original global currents also need not be invariant under the extra node currents; extending it to \(\mathfrak a_I\) is additional data.

The positive result is an exact, finite comparison with every endpoint retained: the weighted polynomial current transforms to the first periodized coefficient plus its exchanged-mark pole; its anchored state boundary yields \(\widetilde G_n+\mathcal N_n\); and both chains are evaluated by restrictions of one actual original-row connecting cocycle. The remaining task is an integral change-of-channel or derived sewing map compatible with that cocycle and controlling the explicit tail pairing. No such holomorphic cancellation is proved here.

The subsequent [global channel lift](channel-sewing-map.md) constructs an integral two-mark Tate current realizing this entire finite action. Its genuine vacuum-insertion map retains an explicit auxiliary creation compensator, whose actual fusion has vacuum value \(-d_n\). Thus the global lift now exists with its correction; derived forgetting and compatibility with the original linking still require that compensator and the tail to be controlled.
