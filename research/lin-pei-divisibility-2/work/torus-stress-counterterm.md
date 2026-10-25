# The actual stress counterterm for torus rotation

Research date: 2026-10-25. The [entry](../ENTRY.md) and latest [status](status.md#full-character-and-current-locality-batch) were reread. Differentiating the actual torus rotation relation supplies a definite stress insertion on the returning path. It compensates the exterior energy defect in the differentiated trace identity, with the crossed product and both physical return factors retained.

The insertion has actual old-grade support through the common cutoff. This does not establish its membership in the original old-current source. A compatible connection exists on the punctured-parameter twisted bar and on an explicit energy-shifted integral bar lattice. Neither construction identifies that lattice with the original source normalization or with a full global elliptic sewing complex.

## The actual returning path

Use the actual sector and maps of [the exterior energy transgression](exterior-energy-transgression.md). The two objects are

\[
L=R(\omega\otimes\omega),\qquad
F=\operatorname{Alt}(P\otimes P),
\tag{1}
\]

at total energies \(4\) and \(2n\). Retain

\[
\Delta=2n-4,\qquad
\nu=n/12,\qquad
\kappa=B(\omega,\omega)=12n.
\tag{2}
\]

The odd integer \(n\) is at least three. For a general nondegenerate normalized pairing \(S=\nu B\), choose its conductor generator \(\mu\) and integral \(w_i\) satisfying
\(S(w_i,p_j)=\mu\delta_{ij}\). Put \(\beta=\mu^2\). In the unimodular case take \(\mu=1\).

Let \(X\) be the critical matrix of an actual state, let \(F_X=\bigwedge^2X\) on \(F\), and put \(Q_X=c_2(X)\). The actual creation and ordered annihilation words give

\[
C_{ij}:L\longrightarrow F,\qquad
R_{ij}=A_{ij}F_X:F\longrightarrow L,
\tag{3}
\]

with shifts \(\Delta,-\Delta\), and

\[
\boxed{
\sum_{i<j}C_{ij}R_{ij}=\beta F_X,\qquad
\sum_{i<j}R_{ij}C_{ij}=\beta Q_Xe_L.
}
\tag{4}
\]

The nonunimodular statement uses restrictions to these actual invariant objects. It does not divide \(\beta\) to construct an ambient projection onto \(F\).

All expressions below are exact on this finite corner. The same homogeneous ordinary mode words act on the actual tensor VOA, and their displayed support and compressed state formulas hold through total cutoff \(2n\). No statement about a compressed state's higher-grade action is needed.

## The twisted boundary and its genuine return term

Let \(H\) be the actual total stress zero mode, and let \(q\) be the torus parameter. Rectangular trace cyclicity gives

\[
\operatorname{Tr}(q^HC_{ij}R_{ij})
=q^\Delta\operatorname{Tr}(q^HR_{ij}C_{ij}).
\tag{5}
\]

For the chain \(\mathscr H_X=\sum_{i<j}C_{ij}[R_{ij}]\), define its twisted boundary by

\[
\boxed{
b_q\mathscr H_X
=\sum_{i<j}(C_{ij}R_{ij}-q^\Delta R_{ij}C_{ij})
=\beta(F_X-q^\Delta Q_Xe_L).
}
\tag{6}
\]

Its graded trace is zero. Compared with the ordinary mode-bar boundary, the difference is the actual return operator

\[
b\mathscr H_X-b_q\mathscr H_X
=(q^\Delta-1)\beta Q_Xe_L.
\tag{7}
\]

Thus the passage to twisted cyclicity does not discard a face. It retains a specified old-grade return with its full conductor.

Put \(D=q\partial_q\). Differentiating (6), keeping the physical modes fixed, gives

\[
D(b_q\mathscr H_X)
=-\Delta q^\Delta\beta Q_Xe_L.
\tag{8}
\]

The coefficient in (8) is forced by the actual torus rotation. It is not a freely chosen scalar correction.

## An actual fused stress insertion

The derivative term has a direct mode-theoretic representative. Homogeneity gives the exact stress commutator

\[
[H,C_{ij}]=\Delta C_{ij}.
\tag{9}
\]

Consequently the finite actual word

\[
\boxed{
W_X=\sum_{i<j}R_{ij}[H,C_{ij}]
=\Delta\beta Q_Xe_L
}
\tag{10}
\]

is supported on the original grade-four reference through the cutoff, and (8) becomes

\[
D(b_q\mathscr H_X)=-q^\Delta W_X.
\tag{11}
\]

The insertion \(H\) is the zero mode of the total conformal vector. Expanding the creation words and using the ordinary mode commutator formula expresses (9) by actual fused stress/OPE faces. Equivalently, the derivation rule for \([H,-]\) assigns to each mode its integral energy shift, whose sum is \(\Delta\). Ordinary-word compression therefore gives an integral state whose zero-mode action through the cutoff is (10).

This establishes an actual stress-return representative. Its compressed state can have high state weight. Old-grade operator support does not prove that it is an \(I\)-labelled old current, or that it lies in the prescribed old source under the fixed state-to-current map.

The construction is quadratic on the actual state label. If \(Y\) is another critical matrix, the polarized insertion is

\[
\boxed{
W_{X+Y}-W_X-W_Y
=\Delta\beta
\bigl(\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY)\bigr)e_L.
}
\tag{12}
\]

This follows from the actual mixed tensor state and its restriction to \(F\). In particular the crossed \(\operatorname{Tr}(XY)\) term is retained.

## The differentiated normalized identity

Distinguish the divided raw trace from the energy trace:

\[
t_q(Z)=\frac1{12}\operatorname{Tr}(q^HZ),\qquad
\varepsilon_q(Z)=\frac1{12}\operatorname{Tr}(q^HHZ).
\tag{13}
\]

For a \(q\)-dependent insertion,

\[
D\,t_q(Z)=\varepsilon_q(Z)+t_q(DZ).
\tag{14}
\]

Applying (14) to (6), whose graded trace vanishes, proves the exact identity

\[
\boxed{
\varepsilon_q(b_q\mathscr H_X)
-t_q(q^\Delta W_X)=0.
}
\tag{15}
\]

On the finite corner both terms equal

\[
\frac{\Delta\beta Q_X}{12}\,q^{2n}.
\tag{16}
\]

Modulo \(R\), their common value is

\[
\boxed{
2\nu\beta c_2(X)\,q^{2n}
}
\quad\text{in }(\tfrac12R)/R.
\tag{17}
\]

Indeed, \(\Delta/12=2\nu-1/3\). For trace-even \(X,Y\), polarization of (17) is
\(2\nu\beta\operatorname{Tr}(XY)q^{2n}\).

The compensation in (15) uses the divided raw trace of the actual stress-return insertion. Its ordinary energy trace on the grade-four source is integral:

\[
\frac1{12}\operatorname{Tr}(HW_X)
=\frac{\Delta\beta Q_X}{3}\in R.
\tag{18}
\]

Thus (15) does not prove that the original energy detector has vanished on an old-source relation. It specifies the additional raw-trace component needed for the differentiated sewing identity. Identifying that component in the original source is a separate task.

## A connection on the punctured twisted bar

There is a chain-level form of (15). Work first over \(R((q))\) on the actual two-object mode category, and put

\[
\sigma_q(Z)=q^HZq^{-H}.
\tag{19}
\]

For a homogeneous arrow of energy shift \(s\), this is multiplication by \(q^s\). In the twisted Hochschild bar, the last face is twisted by \(\sigma_q^{-1}\). In degree one,

\[
b_q(a_0[a_1])
=a_0a_1-\sigma_q^{-1}(a_1)a_0.
\tag{20}
\]

For \(a_0=C_{ij}\), \(a_1=R_{ij}\), this is exactly (6).

Multiplying the first bar factor by the actual propagator defines

\[
\Phi_q(a_0[a_1|\cdots|a_m])
=(q^Ha_0)[a_1|\cdots|a_m].
\tag{21}
\]

It intertwines the twisted boundary with the ordinary boundary. For the last face this follows from

\[
a_mq^H=q^H\sigma_q^{-1}(a_m).
\tag{22}
\]

The other faces are immediate. On a cyclic path, all energy shifts sum to zero. Thus twisted cyclic rotation has finite cyclic order, and (21) also intertwines the twisted Connes operator \(B_q\) with the ordinary \(B\).

Transferring the coefficient derivation through (21) gives

\[
\boxed{
\nabla=\Phi_q^{-1}D\Phi_q
=D+H\cdot
}
\tag{23}
\]

on the first bar factor. It obeys

\[
[\nabla,b_q]=0,\qquad
[\nabla,B_q]=0.
\tag{24}
\]

This is the actual stress connection on this finite mode-bar family. For the displayed chain,

\[
\nabla\mathscr H_X=2n\,\mathscr H_X,
\tag{25}
\]

because the first arrow has target energy \(2n\). On its boundary, differentiating the \(q^\Delta\) coefficient contributes (11), while \(H\) has source value \(4\). Their sum is

\[
\nabla b_q\mathscr H_X
=2n\,b_q\mathscr H_X.
\tag{26}
\]

This directly exhibits the stress counterterm required by the chain connection.

The punctured-parameter qualification is essential. The map \(\Phi_q\) is invertible only after allowing negative powers of \(q\). Moreover, \(\sigma_q^{-1}(C_{ij})=q^{-\Delta}C_{ij}\), so the full unshifted matrix order over \(R[[q]]\) is not preserved. The integral formula (23) alone does not establish an unshifted \(q\)-adic bar comparison.

## An explicit integral path lattice

An exact integral mixed-complex model can be specified, with its changed lattice visible. For a cyclic composable path
\(a_0[a_1|\cdots|a_m]\), let the first arrow have target energy \(h_0\). Assign this summand the coefficient lattice

\[
q^{-h_0}R[[q]].
\tag{27}
\]

The only possible target energies here are \(4\) and \(2n\), so the permitted poles are finite and explicitly bounded.

The last face changes the first target from \(h_0\) to \(h_m\) and contributes \(q^{h_0-h_m}\). Hence

\[
q^{h_0-h_m}\,q^{-h_0}R[[q]]
=q^{-h_m}R[[q]],
\tag{28}
\]

which proves stability under that face. The other faces retain \(h_0\). The same calculation for cyclic rotation, together with degeneracy, proves stability under \(B_q\).

Multiplication by \(q^{h_0}\) identifies (27) with the ordinary bar coefficient lattice \(R[[q]]\). Consequently \(\Phi_q\) gives an integral isomorphism of mixed complexes for this specified path lattice, and \(\nabla=D+h_0\) preserves it. These statements also extend coefficientwise to the formal negative cyclic complex.

This is an energy-shifted bar lattice, not an assertion that the full matrix order is \(\sigma_q\)-stable. The old-object subcomplex is preserved by the connection, so the corresponding algebraic relative complex exists. Its identification with the original old-current source, including its prescribed \(q\)-adic lattice and trace, remains unproved.

## The true vacuum return

Use the actual maps

\[
J:L_{\rm vac}\longrightarrow L,\qquad
K:L\longrightarrow L_{\rm vac},
\qquad
KJ=\kappa^2e_{\rm vac},\quad JK=\kappa^2e_L,
\tag{29}
\]

from the original tensor vacuum. Define

\[
C_{ij}^{\rm vac}=C_{ij}J,\qquad
R_{ij}^{\rm vac}=KR_{ij}.
\tag{30}
\]

Their shifts are \(2n,-2n\). The actual twisted vacuum boundary and stress return are

\[
\boxed{
\begin{aligned}
b_q\mathscr H_X^{\rm vac}
&=\beta\kappa^2(F_X-q^{2n}Q_Xe_{\rm vac}),\\
W_X^{\rm vac}
&=\sum_{i<j}R_{ij}^{\rm vac}[H,C_{ij}^{\rm vac}]
=2n\beta\kappa^2Q_Xe_{\rm vac}.
\end{aligned}
}
\tag{31}
\]

The same differentiated identity and mixed-bar connection apply, now with object energies \(0,2n\). The counterterm's divided trace is

\[
t_q(q^{2n}W_X^{\rm vac})
=2\nu\beta\kappa^2Q_Xq^{2n}\in R[[q]],
\tag{32}
\]

since \(2\nu\kappa^2=24n^3\in R\). In fact the return primitive's coefficient
\(\beta\kappa^2Q_X/12\) is already integral. Every formal scalar multiple of this particular returning correction therefore remains integral.

This is a positive exact statement about the original vacuum channel with its actual return factor. It controls the \(\mu^2\kappa^2\)-scaled relation, not the coefficient-one selected relation. No inverse conductor, unit vacuum evaluator, or alternating-row division has been used.

## The remaining source comparison

The forced torus counterterm is the actual stress word (10), with a native fused stress description and the correct crossed polarization. The punctured sewing connection (23) and the explicit integral path lattice (27) explain why it appears in the differentiated cyclic identity.

To use this for the selected arithmetic cancellation, one still needs an actual old-current or global elliptic sewing comparison that accepts the stress-return term while preserving the original source and its normalized detector. Old-grade support alone is insufficient. Passing to the energy-shifted path lattice or replacing the divided energy trace by its raw-trace companion is not silently made into that comparison.

The full conductor and original vacuum return are explicit in (17) and (31)–(32). The calculation supplies a concrete stress counterterm and compatible chain connection; it does not establish the unscaled selected phase's vanishing.
