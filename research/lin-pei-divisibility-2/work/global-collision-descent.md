# Global collision descent

Status: the single trace has an actual integral global regular-current Ward realization, and both finite boundary generators have genuine Lefschetz kernels. The critical energy insertion fails to descend through the resulting vacuum quotient, by an explicit integral Ward relation. This identifies the missing map before any norm cancellation is attempted. No universal divisibility or counterexample is established. Written 2026-10-22.

## Scope

The [entry](../ENTRY.md) was read in full, and the clean preceding batch \(2229afc\) is retained. The target is the full [Lin–Pei proposition](../input/01-lin-pei-divisibility.md). The accepted coordinate hull supplies a graded, mode-closed DVR model \(M\), its integral generically nondegenerate invariant form \(B\), and all coordinate distributions. Its canonical graded dual is \(N=M^\vee\). No perfect form or integral higher-genus factorization is assumed.

The preceding [local construction](nondegenerate-collision-trace.md#finite-coefficient-class) gives

\[
\mathfrak c_n
=[\,\overline{\kappa_n}\otimes\beta_4\,],
\qquad
B(\kappa_n,\omega)=n d_n,
\qquad d_n=\dim V_n.
\tag{1}
\]

Its external-product formula alone did not give global sewing or cancellation. This continuation makes two actual global maps explicit and determines what happens to the selected energy operator under them.

## Global regular-current trace

The [integral sphere calculation](holomorphic-coinvariant-descent.md#model-and-coordinate) uses polynomial currents on \(\mathbb A^1_R\), and Laurent currents on \(\mathbb G_{m,R}\), modulo the translation relation. This is an explicit global regular-current model. It agrees with the usual sphere Ward presentation over the characteristic-zero field; no integral comparison with a saturated sheaf quotient or derived chiral coinvariants is inferred.

Write \(a_m^t\) for the graded transpose of an actual mode on \(M\), expressed at infinity using the contragredient coordinate conversion. The two-point quotient is

\[
W^{(2)}
=\frac{M\otimes_RN}
{\langle a_m u\otimes\phi-u\otimes a_m^t\phi\rangle}.
\tag{2}
\]

Let \(\varepsilon\in N_0\) evaluate to one on the vacuum. Integral vacuum propagation gives

\[
W^{(2)}\cong N/J,
\qquad
J=\sum_{a\in M,\ m\geq0}a_m^tN,
\qquad
[u\otimes\phi]\longmapsto[u_{-1}^t\phi].
\tag{3}
\]

The full quotient has the form \(R\varepsilon\oplus T\), where \(T\) is a quotient of the positive-grade discriminant module and \(hT_h=0\). Its balanced component, consisting of tensors from \(M_h\otimes N_h\), is exactly \(R\varepsilon\). In that component,

\[
[u\otimes\phi]=\phi(u)[\mathbf1\otimes\varepsilon].
\tag{4}
\]

Consequently the canonical propagator coefficient and its weighted version satisfy

\[
\left[\sum_i e_i\otimes e^i\right]
=d_h[\mathbf1\otimes\varepsilon],
\qquad
\left[\sum_i L_0e_i\otimes e^i\right]
=h d_h[\mathbf1\otimes\varepsilon].
\tag{5}
\]

This is an integral global Ward normalization of the single loop. In particular, the positive-grade torsion \(T\) does not affect the desired balanced trace. Removing that torsion would leave the scalar in (5) unchanged.

## Global fixed-point trace

The boundary generator at three now has a justified geometric kernel. Put

\[
g_3(\lambda)=\frac1{1-\lambda},\qquad
h_3=g_3^{-1}=\frac{\lambda-1}{\lambda}.
\]

Then

\[
K_{h_3}
=\frac{d\lambda}{\lambda-h_3(\lambda)}
=\frac{\lambda\,d\lambda}{\lambda^2-\lambda+1}
=\beta_3.
\tag{6}
\]

At two, put \(g_4(\lambda)=-1/\lambda\), with the abstract \(C_4\)-action factoring through its order-two quotient, and let \(h_4(\lambda)=1/\lambda\). These two automorphisms commute, and

\[
K_{h_4}
=\frac{d\lambda}{\lambda-h_4(\lambda)}
=\frac{\lambda\,d\lambda}{\lambda^2-1}
=-\beta_4.
\tag{7}
\]

The divisor \(D_4\) is the fixed divisor of \(h_4\), not of \(g_4\). The divisor \(D_3\) is the fixed divisor of \(h_3\) inside the open configuration. These distinctions fix the geometric meaning of the denominators.

Both formulas are actual graph–diagonal Lefschetz kernels. Their finite Cartier residue is one, agreeing with

\[
\operatorname{Tr}\bigl(h_i\mid R\Gamma(\mathbb P^1_R,\mathcal O)\bigr)=1.
\tag{8}
\]

The [kernel calculation](lefschetz-boundary-kernel.md#the-actual-trace-map) proves this integrally without separating the merging fixed points. It also records the characteristic-zero trace formula and its primary source.

There is therefore a concrete scalar trace composite

\[
M_h\otimes_RN_h
\longrightarrow W^{(2)}_{\mathrm{bal}}
\xrightarrow{\ \sim\ }R
\xrightarrow{\ 1\mapsto[K_{h_i}]\ }P_i.
\tag{9}
\]

Applied to the weighted coevaluation, it gives \(h d_h[K_{h_i}]\). At the critical grade it has the same scalar moment as (1), with the sign in (7). The first arrow is a global Ward map and the last is a global fixed-point trace.

The cyclic statement currently belongs to the scalar output of (9), where the vacuum has trivial group action. No cyclic identification of the full mixed \(M,N\) input, or comparison of (9) with the original four-state collision differential, is asserted. Thus (9) is an actual global scalar trace construction; it is not yet the required equivariant sewing construction.

The global trace preserves the arithmetic obstruction. Already the canonical vacuum value \(1\) yields a primitive nonzero class in \(R/3R\) or \(R/4R\). An actual equivariant trace of a rank-one line need not be a cyclic norm.

More precisely, the threefold representative satisfies \(g_3^*K_{h_3}-K_{h_3}=-d\lambda/(\lambda-1)\). Its invariant logarithmic average needs \(1/3\). The fourfold representative satisfies \(g_4^*K_{h_4}-K_{h_4}=-d\lambda/\lambda\). Its invariant logarithmic average needs \(1/2\), and an additional norm condition retains the second factor two. These are regular correction terms near the fixed divisors. Equivariance of the principal part does not set those global correction terms to zero.

## Critical energy does not descend

The distinction between the weighted tensor in (5) and an endomorphism of the vacuum quotient is decisive.

**Proposition.** Suppose \(n>0\) and \(M_n\ne0\). The operator

\[
A_n=L_0P_n=nP_n
\tag{10}
\]

on the first factor of \(M\otimes_RN\) does not preserve the global Ward relation submodule in (2). Here \(P_n\) is the grade-\(n\) projection.

**Proof.** Choose a basis vector \(a\in M_n\) and a canonical dual vector \(\phi\in N_n\) with \(\phi(a)=1\). The creation identity and transpose definition give

\[
a=a_{-1}\mathbf1,\qquad
a_{-1}^t\phi=\varepsilon.
\]

Therefore

\[
r=a\otimes\phi-\mathbf1\otimes\varepsilon
\tag{11}
\]

is a single actual Ward relation. But applying \(A_n\otimes1\) gives \(n a\otimes\phi\), whose image under (4) is

\[
n[\mathbf1\otimes\varepsilon]\ne0.
\tag{12}
\]

The vacuum generator is free over the characteristic-zero DVR. Thus the image of (11) is not a Ward relation. ∎

This argument uses the canonical dual, so it does not require choosing a norm-one state for the invariant form or assuming a perfect lattice.

There is a more general necessary condition. Suppose a diagonal operator \(\Phi\) acts on \(M_u\otimes N_v\) by a scalar \(F(u,v)\), and preserves the Ward relations. Applying \(\Phi\) to (11), with \(n\) replaced by any nonzero grade \(h\), forces

\[
F(h,h)=F(0,0)
\qquad\text{whenever }M_h\ne0.
\tag{13}
\]

Thus any such operator induces a constant action on the balanced vacuum sector. The total balance operator \(L_0\otimes1-1\otimes L_0^t\) does preserve the quotient, but acts by zero on every coevaluation in (5). Restoring the balanced grading removes the desired one-leg energy moment.

The proposition also restricts a proposed chain-level repair. If a complex has degree-zero quotient (2), a chain endomorphism whose degree-zero map is exactly \(A_n\otimes1\) would have to preserve its boundary submodule. Equations (11)–(12) exclude this. Adding maps in higher chain degrees while keeping that degree-zero operator unchanged cannot fix the failure. A repair must alter the degree-zero operation, use a relative target, or include a genuine derivative of the sewing parameters with its Ward correction.

## What holomorphicity removes

For the target VOA over the generic field, rationality and holomorphicity imply

\[
A(V_K)=K,\qquad [\omega]=0.
\tag{14}
\]

The only simple module has the one-dimensional vacuum top on which \(L_0=0\). Hence the accepted identity \(\kappa_n=(d_n/12)\omega\) gives

\[
[\kappa_n]=0\text{ in }A(V_K),
\qquad
B(\kappa_n,\omega)=n d_n.
\tag{15}
\]

When \(d_n\ne0\), the nonzero moment in (15) cannot factor through this holomorphic quotient. Thus the vanishing of the ordinary Zhu class is a genuine consequence of holomorphicity, but transferring that vanishing to the desired moment would use a nonexistent descended functional. Equations (11)–(12) exhibit the corresponding failure in actual sphere Ward relations. When \(d_n=0\), the desired numerical contribution is already zero.

The new [higher Ward construction](higher-ward-descent.md) supplies a specific derived nodal-gluing object and the global genus-one frame comparison. Its derived chiral Zhu algebra has \(H_0=A(V_K)\); general higher-homology vanishing is not supplied by that equality. This gives an appropriate place to seek a correction before the grade information is discarded. It does not justify replacing the full gluing object by its rank-one zeroth homology.

An elliptic repair must also specify the joint action on the sewing coordinate. The existing [heat calculation](selected-trace-correction.md#the-heat-identity-retains-extra-arithmetic-data) shows that the integral operator \(D_q-n\) has off-critical torsion cokernels. Critical coefficient extraction alone does not supply the homotopy needed to remove those terms. The static obstruction above and that elliptic torsion calculation concern different steps, and neither is bypassed merely by saying that the generic conformal-block space has rank one.

## Remaining map

The single trace now survives an explicit global regular-current quotient with its exact integral normalization. The primitive finite boundary generators also arise from genuine fixed-point trace kernels. Their composite retains \(n d_n\), and the vacuum example proves that global rank-one trace geometry does not force extension or norm cancellation.

The next construction must retain the critical insertion before taking ordinary vacuum or Zhu coinvariants, compensate the explicit Ward defect (11)–(12), and relate the resulting cyclic or relative class to the unsplit boundary. At two it must prove both the invariant extension and its norm condition. At three it must prove the invariant extension of the actual fixed-point trace class. No such corrected integral map is constructed in this note.

The subsequent [relative sewing insertion](relative-sewing-insertion.md) changes degree zero by adding the smoothing derivative and thereby repairs the explicit static Ward defect. It also supplies integral invariant total logarithmic lifts of both kernels using specified nodal actions. This does not contradict the horizontal extension calculation: the new vertical smoothing residue retains the full order-three or order-four norm obstruction. The local insertion and compatible forward global map still require comparison with the intended global cyclic VOA sewing family.
