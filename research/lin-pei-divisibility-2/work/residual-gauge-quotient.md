# Residual gauge quotient

Author derivation, 2026-10-25, continuing from `f44c147`. The [entry](../ENTRY.md) and current next step were read in full. The explicit zero-output gauge has a complete description on the residual compensator: its image is exactly the space of finite rational translation boundaries. This gives an exact criterion for choosing an ordinary-invariant residual input while keeping all three actual outputs fixed. A quotient of the actual projected row retains the source modulo three after that criterion is met.

The inputs are the frozen [divided triangular relation](divided-triangular-source.md), the [actual Möbius action](divided-mobius-source.md), and the standing positive-energy Virasoro module. The criterion below is not asserted to hold for every actual triple. In particular, an inverse operator over the fraction field is not treated as an integral operation.

## The gauge image is the translation image

Keep \(S,F,\mathcal W\), \(H=T+L_0\), \(P_2=\mathsf P_2\), and

\[
\overline{\mathcal K}=S\mathbf1\oplus\mathcal K,
\qquad \mathscr C=U(u+u^2/2).
\]

The accepted zero-output gauge changes the residual input by

\[
q\longmapsto q+\frac{4-H^2}{3}z,
\qquad z\in\mathcal W,
\tag{1}
\]

without changing any of the three literal outputs. All inputs and states here have finite conformal support.

Pass to the normalized coordinate and set

\[
h=\mathscr CH\mathscr C^{-1}=T+2L_0,
\qquad E=L_1,
\qquad \mathscr CP_2\mathscr C^{-1}=4E.
\tag{2}
\]

Define the integral ordinary-mode operator

\[
Q=hE-2Eh-2\operatorname{id}.
\tag{3}
\]

The \(\mathfrak{sl}_2\) commutators give

\[
[h,[h,E]]=4E+2h,
\qquad
\boxed{E(4-h^2)=hQ.}
\tag{4}
\]

Moreover \(Q\) is an automorphism of the algebraic finite-state space over \(F\). For proof, decompose the positive-energy module rationally into its \(\mathfrak{sl}_2\) lowest-weight chains. If \(a\) is quasiprimary of weight \(d>0\), write \(e_j=T^{[j]}a\) and \(e_{-1}=0\). Then

\[
Ee_j=(2d+j-1)e_{j-1},\qquad
he_j=(j+1)e_{j+1}+2(d+j)e_j,
\]

with the first expression zero at \(j=0\). Consequently

\[
\boxed{
Qe_j=-(j+2)(2d+j+1)e_j
-2(d+j+1)(2d+j-1)e_{j-1}.
}
\tag{5}
\]

Every diagonal coefficient is nonzero in characteristic zero. The restriction to each finite initial segment is triangular and invertible, so its inverse sends finite inputs to finite inputs. On the vacuum line, \(Q\mathbf1=-2\mathbf1\). The rational chain decomposition follows inductively from the nonzero coefficients of \(L_1T^j a\); no integral quasiprimary splitting is used.

Equations (2)–(5) prove the image equality

\[
\boxed{
P_2(4-H^2)\mathcal W=H\mathcal W.
}
\tag{6}
\]

Thus the change in \(P_2q\) under (1) ranges over every finite rational translation boundary, and only such boundaries. The factor \(1/3\) does not change this image over \(F\). This is stronger than saying that the source of the gauge change is zero.

## The residual functional on a chain

Let \(\mathcal P\) be the rational direct sum of positive-weight quasiprimary spaces \(\ker L_1\cap\mathcal W_d\). There is a canonical projection along the image of \(h\),

\[
\Psi:\mathcal W_{>0}\longrightarrow\mathcal P,
\]

characterized on each chain by

\[
\boxed{
\Psi(T^{[j]}a)=(-2)^j\binom{d+j-1}{j}a.
}
\tag{7}
\]

Indeed \(\Psi(he_j)=0\) by the binomial recurrence. In the ordinary basis \(T^j a\), the leading coefficient of \(hT^j a\) is one, so reduction by \(h\) leaves exactly one coefficient on the chain. Therefore

\[
\ker\Psi=h\mathcal W,
\qquad
\mathcal W_{>0}/h\mathcal W\simeq\mathcal P.
\tag{8}
\]

Equivalently, the normalized scalar functional on this chain is

\[
\psi_d(T^j a)=(-2)^j(d)_j,
\qquad \psi_d(a)=1.
\tag{9}
\]

It is the unique normalized functional annihilating \(E(4-h^2)\), because (4) and invertibility of \(Q\) identify that image with \(h\mathcal W\). In particular the residual functionals asked for by the rational chain calculation have the integral binomial values (7). They are not derivatives with unbounded factorial denominators on the supplied divided chain.

If \(a\) is actual, every \(T^{[j]}a\) is actual. Formula (7) is integral on its standard divided-chain span. This does not assert that the rational quasiprimary projection \(\Psi\) preserves the full actual projected lattice.

## The actual ordinary-gauge criterion

Use the actual \(S\)-submodule

\[
\Lambda=\Psi(\mathcal K)\subseteq\mathcal P.
\tag{10}
\]

No integral splitting of \(\mathcal K\) into quasiprimary chains, and no finite-generation assertion for this full module, is needed. For a residual input \(q\), define

\[
p(q)=\Psi(\mathscr CP_2q),
\qquad
\boxed{\Gamma(q)=[p(q)]\in\mathcal P/\Lambda.}
\tag{11}
\]

The argument of \(\Psi\) is positive: \(\mathscr CP_2q=4E\mathscr Cq\) has zero vacuum component.

**Gauge criterion.** The following are equivalent:

* There is a finite rational zero-output gauge (1) for which \(P_2q'\in\overline{\mathcal K}\).
* \(P_2q\in\overline{\mathcal K}+H\mathcal W\).
* \(\Gamma(q)=0\).

The first equivalence is exactly (6). For the second, conjugate by the actual automorphism \(\mathscr C\) and use (8). A representative in \(\overline{\mathcal K}\) with zero \(\Psi\)-vacuum coordinate is positive, so the module needed in (10) is precisely \(\Psi(\mathcal K)\).

This is an actual criterion: its right side uses the image of the original projected lattice. When it holds, all three outputs of the triangular presentation remain literally unchanged and actual. In the chosen new presentation the residual class belongs to the domain of the ordinary-invariance obstruction \(\beta_3\).

The vector \(p(q)\) itself, and hence the class \(\Gamma\), is invariant under the explicit zero-output gauges (1). No assertion is made here that it is invariant under every possible rational syzygy between triangular presentations. Such a stronger assertion would require controlling those additional syzygies.

A concrete sufficient case is useful. If

\[
\mathscr CP_2q=\sum_{i,j}c_{ij}T^{[j]}a_i,
\]

where the \(a_i\) are specified actual quasiprimary states of weights \(d_i>0\), then

\[
\sum_jc_{ij}(-2)^j\binom{d_i+j-1}{j}\in S
\quad\text{for every }i
\tag{12}
\]

implies \(\Gamma(q)=0\). The resulting representative is the corresponding integral sum of the \(a_i\). The original coefficients \(c_{ij}\) may be fractional. Condition (12) is sufficient; actual glue can make \(\Lambda\) larger than this specified chain module.

## Retaining the source

The functional

\[
\sigma(\Psi x)=\operatorname{pr}_0(\mathscr C^{-1}x),
\qquad x\in\mathcal W_{>0},
\tag{13}
\]

is well defined because \(\operatorname{pr}_0\mathscr C^{-1}h=\operatorname{pr}_0H\mathscr C^{-1}=0\). It satisfies

\[
\sigma(p(q))=\operatorname{pr}_0P_2q,
\qquad \sigma(\Lambda)\subseteq S.
\tag{14}
\]

For a presentation of an actual triangular triple, the exact source identity gives

\[
\sigma(p(q))=-\mathcal E(v)\in S.
\tag{15}
\]

This necessary integrality condition does not say that \(p(q)\in\Lambda\). Nor, after an ordinary-invariant gauge is found, does it force the source to be divisible by three.

To retain that last distinction, put

\[
\mathcal P_{\rm int}=\{p\in\mathcal P:\sigma(p)\in S\},
\qquad
\Lambda_3=\{\lambda\in\Lambda:\sigma(\lambda)\in3S\}.
\tag{16}
\]

There is an exact sequence of actual \(S\)-module quotients

\[
\boxed{
0\longrightarrow\Lambda/\Lambda_3
\longrightarrow\mathcal P_{\rm int}/\Lambda_3
\longrightarrow\mathcal P_{\rm int}/\Lambda
\longrightarrow0.
}
\tag{17}
\]

Its kernel is exactly \(S/3S\). To see surjectivity of \(\sigma:\Lambda\to S\) without adding a vacuum direction to \(\mathcal P\), use the accepted actual divided cubic \(w_3\) and the unit \(\lambda=\operatorname{pr}_0\mathscr Cw_3\). The state

\[
k=\mathscr Cw_3-\lambda\mathbf1\in\mathcal K
\]

is positive and actual, and \(\sigma(\Psi k)=-\lambda\) is a unit. Therefore \(\Lambda/\Lambda_3\simeq S/3S\).

The desired source descends on the middle quotient as

\[
\boxed{
[p]\longmapsto-\nu\sigma(p)\pmod S,
\qquad \nu=n/12.
}
\tag{18}
\]

It restricts to an isomorphism from the kernel in (17) onto the subgroup \((\tfrac13S)/S\) killed by three. Thus the rightmost quotient tests whether the specified ordinary-invariant gauge exists, while the middle quotient retains its integral source modulo three. Neither quotient is replaced by an unrelated period group.

The complete third actual output supplies a further literal constraint. In the normalized notation of the triangular note, put \(\widetilde q=\mathscr Cq\) and \(R=Nx_2+J(a_1+a_0)\). Since \(R+4E\widetilde q\in\overline{\mathcal K}\),

\[
\boxed{\Gamma(q)=-[\Psi(R_+)]\quad\text{in }\mathcal P/\Lambda.}
\tag{19}
\]

The vacuum component removed from \(R\) is integral. Equation (19) retains the complete higher-column tail; it does not make its summands actual. The first two actual outputs and (19) have not been shown to annul the middle class in (17).

## A sufficient integral gauge lift

The rational inverse in (5) has explicit denominators. On a fixed chain write

\[
A_j=(j+2)(2d+j+1),\qquad
B_j=2(d+j+1)(2d+j-1).
\]

For a finite state \(u=\sum_{j=0}^Nu_je_j\), the coefficients of \(z=Q^{-1}u\) are determined, downward, by

\[
\boxed{
z_N=-u_N/A_N,\qquad
z_j=-(u_j+B_{j+1}z_{j+1})/A_j.
}
\tag{20}
\]

These denominators are retained. For example, at lowest weight two the coefficient \(A_1=18\) is not a unit. No general integral inverse is inferred from rational triangularity.

Suppose a representative \(k\in\mathcal K\) has been chosen with

\[
\mathscr CP_2q-k=hu.
\]

Then the gauge parameter in the normalized coordinate can be taken as

\[
\boxed{z'=-\frac34Q^{-1}u.}
\tag{21}
\]

Equations (4) and (21) make the change in \(\mathscr CP_2q\) equal to \(-hu\), as required. If in addition \(Q^{-1}u\in U\cap\mathcal W\), then \(\mathscr C^{-1}z'\in3U\cap\mathcal W\). Every input of the zero-output syzygy remains in \(U\): its only nonunit denominator is the displayed factor of three, and all its ordinary Virasoro operators preserve \(U\). Thus this is a sufficient criterion for a gauge that also preserves actual input membership, beyond merely preserving the actual outputs.

One can verify this sufficient condition on a specified divided chain inside \(U\) using (20); integral coefficients of \(Q^{-1}u\) suffice. It is not claimed to be necessary when the actual lattice has extra glue.

The new reduction identifies the exact residual functionals, the full image of the explicit gauge, and the actual quotient carrying the ordinary-gauge obstruction together with the remaining source. Proving source cancellation still requires a relation forcing the actual triangular image to have zero value under (18), or an actual gauge choice with that additional property. The calculation supplies no automatic integral division and no nonzero-source actual secondary triple.
