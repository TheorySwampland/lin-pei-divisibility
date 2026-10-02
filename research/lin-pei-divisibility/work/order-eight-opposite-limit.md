# Limit of two opposite-involution shortcuts

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. This note records two precise method limits in the remaining \(b_0=0\) case of the [opposite-involution theorem](order-eight-opposite-involution.md). Neither limit excludes cancellation in the actual weighted critical coefficient.

## Setup

Retain the full fixed-content-eight and minus-content-eight hypotheses, nontrivial exponent-two complement glue, and \(b_0=0\). The local decomposition is

\[
L_2=M\perp T,\qquad
M\cong\mathbb Z_2[C_8]^r,\qquad
T\cong R_6^m\perp T_8,
\]

with \(R_6=\mathbb Z_2[X]/(X^6+X^4+X^2+1)\), \(m>0\) even, and \(T_8\) purely primitive-eighth. Put

\[
F=L^{\nu^2},\qquad
B_8=L\cap\ker(\nu^4+1),\qquad
A=T\cap\ker(\nu^2+1).
\]

Then \(A=2A^*\), and \(C=B|_A/2\) is even unimodular. All lattices and duals in the operator argument below are understood over \(\mathbb Z_2\).

## Operator obstruction

Suppose \(P\) is an integral endomorphism of \(L_2\), commutes with \(\nu\), and kills \(F\otimes\mathbb Q_2\). Write \(S=P+P^*\), and suppose

\[
\operatorname{Tr}(S|_{B_8\otimes\mathbb Q_2})=0.
\tag{1}
\]

If, for any fixed \(p\in B_8\otimes\mathbb Q_2\), every individual momentum weight on the affine dual coset is integral,

\[
B(v,Pv)\in\mathbb Z_2
\qquad(v\in B_8^*-p),
\tag{2}
\]

then

\[
\boxed{\operatorname{Tr}P\in4\mathbb Z_2.}
\tag{3}
\]

Thus no trace-two operator of this kind can make all weights integral on the actual shifted coset used by the opposite involution. In particular, imposing \(S|_{B_8}=0\) cannot eliminate the residual term. No assumption on the parity of the weights on \(Q=L^{\nu^4}\) is needed for this obstruction.

To prove (3), first compress \(P\) to the orthogonal summands \(M,T\). These compressions remain integral and commuting; off-diagonal blocks do not affect the trace.

On \(M\), the commuting endomorphism is an \(r\)-by-\(r\) matrix over \(\mathbb Z_2[C_8]\). Killing the \(+1\) and \(-1\) constituents makes each matrix entry vanish at \(X=1,-1\), hence divisible by \(X^2-1\). Evaluation at \(X=i\) therefore lies in \(2\mathbb Z_2[i]\). The ordinary trace of the \(\Phi_4\)-compression on \(M\) is a multiple of four.

For the \(T\)-compression, polarize (2). Writing \(q_P(v)=B(v,Pv)\), one has

\[
q_P(x+y-p)-q_P(x-p)-q_P(y-p)+q_P(-p)
=B(x,Sy)\in\mathbb Z_2
\tag{4}
\]

for all \(x,y\in B_8^*\). This is why an arbitrary affine shift does not evade the obstruction.

Given \(a,a'\in A^*\), choose glue lifts \(z=a+b\), \(z'=a'+b'\) in \(T\), with \(b,b'\) in the primitive-eighth dual lattice. Integrality of \(S\) on \(T\), equation (4), and orthogonality of the rational constituents give

\[
B(a,S_Aa')=B(z,S_Tz')-B(b,S_Tb')\in\mathbb Z_2.
\]

Here \(P_A\) is the \(\Phi_4\)-compression of \(P_T\), and \(S_A=P_A+P_A^*\). Since \(A^*=A/2\) and \(B|_A=2C\), this says

\[
C(x,S_Ay)\in2\mathbb Z_2\qquad(x,y\in A).
\]

Unimodularity of \(C\) shows that \(P_A\) is self-adjoint modulo two.

Let \(O=\mathbb Z_2[i]\), with \(i=\nu\) on \(A\), and choose an \(O\)-basis. Let \(H\) be the Gaussian Hermitian matrix of \(C\). Its diagonal entries are even. Modulo \(2O\), conjugation is trivial, so \(H\) is invertible alternating, and \(HP_A\) is symmetric. The inverse of an invertible alternating matrix is alternating, including over the ring \(O/2O\). Consequently

\[
\operatorname{tr}_O P_A
=\operatorname{tr}_O\bigl(H^{-1}(HP_A)\bigr)
\equiv0\pmod{2O}.
\tag{5}
\]

Indeed the diagonal of \(H^{-1}\) vanishes, and the two off-diagonal contractions cancel in characteristic two. Taking the field trace from \(\mathbb Q_2(i)\) to \(\mathbb Q_2\) makes the ordinary \(\Phi_4\)-trace a multiple of four.

The \(F\)-trace is zero by hypothesis. Equation (1) implies that the total \(\Phi_8\)-trace of \(P\) is zero, because the trace of an adjoint equals the original trace. Adding the two \(\Phi_4\)-traces proves (3).

This argument does not assert that the sum of half-integral weights has odd parity. A critical shell sum or another actual arithmetic identity could still supply the missing factor two.

## Klein-four comparison

Let \(\tau\) be the actual type-zero opposite involution constructed in the preceding theorem, and set

\[
\alpha=g^4,\qquad \delta=\alpha\tau.
\]

Both \(\alpha\) and \(\tau\) have order two. Their product lifts the lattice isometry \(-1\). Every lift of \(-1\) has order two: it is an inner-torus factor times a standard inversion lift, and inversion reverses that factor. Thus \(\alpha\) and \(\tau\) commute. The product \(\delta\) is conjugate to standard inversion and is type zero, with twisted ground weight \(24n/16=3n/2\).

Use the traceless quadratic state \(a_{S_8}\) from the opposite-involution proof. In the untwisted seed, its traces with insertion \(\alpha\) or \(\delta\) vanish coefficientwise. Their fixed momenta have no primitive-eighth component, and their scalar \(-1\) action on the primitive-eighth oscillators leaves an insertion proportional to \(\operatorname{Tr}S_8=0\).

In an \(\alpha\)-twisted module, the momentum term again vanishes. The actions of \(\tau\) and \(\delta\) on the primitive-eighth oscillator space are scalar \(+1\) and \(-1\), so the corresponding inserted traces vanish as well. In a \(\delta\)-twisted module there is no momentum space, and the same scalar-oscillator calculation gives zero. These statements retain any action on the defect space: its trace only multiplies the zero oscillator contribution.

In the \(\tau\)-twisted module, insertion of \(\alpha\) or \(\delta\) negates the momentum. Only zero momentum could contribute to the trace, where the quadratic weight is zero; the oscillator trace is also zero. Hence either of the two eigenspace projections for the commuting involution has exactly half the original weighted critical trace. The zero inserted trace makes this conclusion independent of the scalar normalization of its action on the twisted module.

With \(A_\tau,T_\tau\) as in the [exact opposite-involution identity](order-eight-opposite-involution.md#traceless-insertion), the common untwisted invariant contribution is therefore \(A_\tau/4\), and the selected \(\tau\)-twisted contribution is \(T_\tau/2\). The other twisted contributions to this quadratic comparison are zero. Its resulting relation is

\[
\frac{A_\tau}{4}+\frac{T_\tau}{2}=0,
\tag{6}
\]

which is exactly the already established \(A_\tau=-2T_\tau\). This Klein-four quadratic comparison adds no new parity constraint. The actual defect-one condition

\[
\frac{\dim U_n}{12}\equiv-\frac{T_\tau}{4}\pmod2
\qquad(n\text{ odd})
\]

remains unresolved.

## Review

The operator obstruction and affine strengthening were independently derived and checked, as was the exact Klein-four trace comparison. Fresh complete saved-note reviews passed, including separate checks of off-diagonal compression, affine polarization, the Gaussian trace argument over the nonreduced ring, and scalar normalization of the twisted eigenspace projections. Both limitations concern the stated shortcuts; neither is a counterexample to Lin–Pei or an obstruction to further critical-coefficient cancellation.
