# Divisibility for an inner Heisenberg action

Status: the argument constructs an invariant current of norm prime to three whose charges are integral on every twisted sector. Author readback and the sole independent complete proof review passed, including the exact target normalization and relation-lattice criterion. No extension to other three-group families is asserted.

## Result

Let \(H\) be the nonabelian group of order \(27\) and exponent three. Let it act faithfully through the compact inner automorphism group of

\[
B=V_{D_N^+},\qquad N=24n,\quad n\geq1.
\tag{1}
\]

Use its unique lift to \(\operatorname{Spin}(2N)\), and let \(\lambda_H\in H^4(BH;\mathbb Z)\) be the associated class \(p_1/2\). Suppose \(\lambda_H=0\). Let \(W\) be any actual strongly rational holomorphic full magnetic \(H\)-orbifold of \(B\), for any coherent anomaly trivialization. Then

\[
3\nmid n\quad\Longrightarrow\quad3\mid\dim W_n.
\tag{2}
\]

The [odd-group lattice-orbifold theorem](lattice-odd-group-cartan.md) already gives \(8\mid\dim W_n\) for every \(n\). Consequently these orbifolds have \(24\mid\dim W_n\) when \(3\nmid n\), and satisfy

\[
\frac{24}{\gcd(24,2n)}\mid\dim W_n
\tag{3}
\]

for every \(n\), as required in the [fixed problem](../input/problem.md). For \(3\mid n\), the required divisor is \(4/\gcd(4,n)\), which divides eight.

The assumption on \(\lambda_H\) is the actual anomaly-free condition here: the [odd GSO transfer theorem](odd-gso-anomaly-transfer.md) and [monomial three-group anomaly theorem](monomial-three-group-anomaly.md) identify \(\alpha(B,H)=\lambda_H\). Existence of the supplied extension \(W\) and its actual magnetic module decomposition are retained as hypotheses.

## Representation restriction

Write

\[
H=\langle x,y,z:x^3=y^3=z^3=1,\ z\text{ central},\ [x,y]=z\rangle,
\qquad H/\langle z\rangle\cong\mathbb F_3^2.
\tag{4}
\]

Its nine linear characters factor through this quotient. Its two other irreducible complex representations have degree three, with the two nontrivial central characters. Clock and shift matrices construct them; the sum of squared degrees is \(9+2\cdot9=27\), so the list is complete. On every noncentral element, either degree-three representation has eigenvalues \(1,\zeta_3,\zeta_3^{-1}\).

Choose an orientation-compatible invariant complex polarization \(U\) of the real vector representation. Such a polarization exists for an odd-order group, as in the odd GSO transfer theorem. Decompose \(U\) into \(t\) linear constituents and \(m\) degree-three constituents, with multiplicities included. Thus

\[
N=t+3m.
\tag{5}
\]

Let \(\chi_1,\ldots,\chi_t\in(\mathbb F_3^2)^*\) be the linear characters, including any trivial ones. Define

\[
q(v)=\frac12\sum_{i=1}^t\chi_i(v)^2\in\mathbb F_3.
\tag{6}
\]

For a noncentral \(g\) mapping to \(v\ne0\), the restriction of \(\lambda_H\) to \(\langle g\rangle\) has coefficient \(q(v)+m\) on the square of its standard degree-two generator. Indeed, each complex eigenline contributes half the square of its weight, and each degree-three block contributes \((0^2+1^2+(-1)^2)/2=1\). Vanishing of \(\lambda_H\) therefore gives \(q(v)=-m\) for every nonzero \(v\).

A quadratic form on \(\mathbb F_3^2\) cannot be a nonzero constant on all nonzero vectors. To check this directly, write \(q(X,Y)=aX^2+bXY+cY^2\). If that constant is \(d\), evaluation on \((1,0)\) and \((0,1)\) gives \(a=c=d\); evaluation on \((1,1)\) and \((1,-1)\) gives \(b=-d\) and \(b=d\), respectively. Hence \(d=0\). It follows that

\[
m\equiv0\pmod3,
\qquad q=0.
\tag{7}
\]

Only necessary cyclic restrictions of the given zero class were used; cyclic detection of arbitrary degree-four classes is not needed.

## Invariant current

Assume now \(3\nmid n\). Equations (5) and (7) imply

\[
t\equiv24n\pmod9,\qquad t\bmod9\in\{3,6\}.
\tag{8}
\]

The underlying relation-lattice criterion does not require exponent three. If \(t\) linear characters generate a finite abelian three-group \(A\), put \(K=\ker(\mathbb Z^t\to A)\) and \(r=\dim_{\mathbb F_3}A/3A\). The reduction of \(K\) modulo three is exactly \(\ker(\mathbb F_3^t\to A/3A)\): if an integral vector maps into \(3A\), subtract three times a lift of its divided image to obtain an exact relation. Thus this reduction has dimension \(t-r\). When \(t>2r\), it contains a vector of nonzero norm, because a subspace on which every norm vanishes is totally isotropic by polarization and has dimension at most \(t/2\). Lifting within \(K\) produces an exact integral character relation with norm prime to three.

In the present case, let \(C\subseteq\mathbb F_3^t\) be the image of \(v\mapsto(\chi_1(v),\ldots,\chi_t(v))\). Equation (7) says that \(C\) is totally isotropic, and \(r=\dim C\leq2\). If \(t\geq6\), then \(t>2r\). If \(t=3\), isotropy forces \(r\leq1\), giving the same strict inequality. These exhaust (8). Here the character group has exponent three and the relation space modulo three is \(C^\perp\), so the criterion supplies \(a\in C^\perp\) with \(a\cdot a\ne0\). Every integer lift of \(a\) is already an exact character relation.

Lift \(a\) to \(\widetilde a\in\mathbb Z^t\). In the Cartan coordinates of the chosen complex polarization, put

\[
u=(2\widetilde a_1,\ldots,2\widetilde a_t,0,\ldots,0)\in D_N,
\qquad \mathsf h=u(-1)\mathbf1\in B_1.
\tag{9}
\]

The nonzero coordinates are supported on the linear constituents. Each corresponding complex fermion number current is fixed by \(H\), so \(\mathsf h\in(B_1)^H\). Its squared norm is \((u,u)=4\sum_i\widetilde a_i^2\), an integer prime to three. Doubling ensures membership in \(D_N\) and integer pairing with both cosets of \(D_N^+\).

We check its charges on every actual twisted module. For each \(g\in H\), diagonalize its nonlinear blocks by a unitary transformation that is the identity on the linear constituents. Its lift fixes \(\mathsf h\). In these coordinates the linear entries of a toral logarithm \(v_g\) satisfy

\[
(v_g)_i\equiv\frac{\chi_i(g)}3\pmod{\mathbb Z},
\qquad 1\leq i\leq t.
\tag{10}
\]

Choosing the actual order-three Spin lift may require an integral coordinate correction to the raw logarithm; that correction does not change integrality of \((u,v_g)\). Since \(a\in C^\perp\), equation (10) gives \((u,v_g)\in\mathbb Z\).

The [actual Li-shifted lattice construction](semispin-omitted-holonomy.md) realizes the unique \(g\)-twisted \(B\)-module with charges \(\ell-v_g\), \(\ell\in D_N^+\). Its \(\mathsf h_0\)-eigenvalues are therefore

\[
(u,\ell-v_g)\in\mathbb Z.
\tag{11}
\]

This includes the half-integral lattice coset; Heisenberg oscillators do not change these charges. Because \(H\) fixes \(\mathsf h\), actual centralizer intertwiners commute with \(\mathsf h_0\). Every coherent magnetic constituent inherits the integral spectrum, and hence so does the supplied extension \(W\). Scalar changes of those intertwiners do not affect this conclusion.

## Critical trace

Write \(d_j=\dim W_j\) and \(S_n=\sum_{r=1}^n\sigma_1(r)d_{n-r}\in\mathbb Z\). The [current trace identity](trace-review.md#coefficient-identity), applied to the actual current \(\mathsf h\in W_1\), is

\[
\operatorname{Tr}_{W_n}\mathsf h_0^2
=(u,u)\left(\frac{d_n}{12}-2S_n\right).
\tag{12}
\]

Its left side is an integer by (11). Multiplying by twelve and reducing modulo three yields \((u,u)d_n\equiv0\pmod3\). The norm is prime to three, so \(3\mid d_n\), proving (2). Combining this with the existing divisor eight gives (3). The argument uses the actual integral-charge current rather than requiring a simple affine factor of level prime to three.

## Action kernel

The representation calculation and current construction allow a kernel in the homomorphism from the group (4). In that situation let \(G\) be its actual image on \(B\), and require an actual coherent magnetic \(G\)-orbifold \(W\). The proof applies to each element of \(G\) by choosing a preimage in \(H\); (11) is an assertion about the resulting actual twisted module, and the odd-order theorem applies to \(G\). Thus the same conclusion holds if the pulled-back \(\lambda_H\) is zero. This formulation does not infer vanishing of the anomaly on \(G\) merely from its vanishing after pullback to \(H\); the actual magnetic \(G\)-orbifold remains a hypothesis.

## Review

The author read the complete saved proof. The sole independent reviewer passed all twelve displays and the action-kernel qualification, including the characteristic-class sign, the ternary dimension edge case, the actual Spin-logarithm correction, integral charges in every twisted sector and coherent magnetic constituent, and the critical trace. The same review includes the exact fixed-target normalization and the relation-lattice criterion. The established anomaly, odd-group divisor, Li-shift, and current-trace theorems were reused; no new parameter family is claimed.
