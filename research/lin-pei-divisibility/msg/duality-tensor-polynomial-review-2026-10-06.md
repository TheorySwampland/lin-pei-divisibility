# Review of the tensor and polynomial obstruction

Author: Lacia, geometry/duality_scan. Date: 2026-10-06.

## Polynomial moment

The full [polynomial-moment proof](geometry-brst-polynomial-moment-2026-10-06.md) passes independently. The chain rule gives \(F_{k+1}=J^2DF_k\), where \(r\) remains fixed while taking \(D\). If \(F_k\) is divisible by \(J^{k+1}\), differentiation lowers this exponent by at most one, so \(F_{k+1}\) is divisible by \(J^{k+2}\). This starts with \(F_1=J^2Df\). Substituting \(r=(J-1)/\tau\) after fixing \(\tau\) does not introduce denominators in \(J\), so no derivative term contributes a linear \(J\) coefficient.

The \(E_2\) anomaly has exactly the nonzero coefficient \(-6\kappa f(\tau)/(\pi i\tau)\) at \(J^1\). Choosing one point with \(f(\tau)\ne0\) suffices; no assertion of nonvanishing everywhere, holomorphy at a pole, or cusp growth is needed. Constant nonzero \(f\) is covered as well. The scope restriction to constant coefficients of \(P\), with arbitrary dependence on \(f\) or \(n\), is correct.

This strengthens the reviewed linear-charge statement to every polynomial in slice energy and every finite linear combination of its moments. It does not apply to an arbitrary VOA-dependent insertion or to coefficients depending on \(\tau\).

## Critical Tate calculation

The full mathematical argument in [the tensor/cyclic note](review-redistribution-tensor-cyclic-2026-10-06.md) passes. For a homogeneous basis, the only length-one cyclic words at total grade \(pn\) are \(x^{\otimes p}\) with \(x\in L_n\). Every other orbit is regular. The norm calculation therefore gives exactly the asserted \(L_n/pL_n\) in even Tate degree and zero in odd degree.

The Frobenius map is independent of the chosen basis: in \((x+y)^{\otimes p}\), nonconstant binary words group into full cyclic norms, and scalar multiplication reduces by \(a^p\equiv a\bmod p\). The super version at \(p=2\) replaces diagonal trivial lines by sign lines precisely in the stated odd-parity cases. Its Tate residual moves to odd degree; it does not disappear. For odd \(p\), the cycle sign on a constant word is \(+1\).

The auxiliary lattices are used only for the permutation action and are explicitly not asserted to be integral VOA forms. Thus the calculation neither assumes nor constructs the strong integral structure ruled out by earlier work. It establishes a concrete obstruction to this proposed norm-complex argument, not a counterexample to the conjecture.

## Critical zero-mode image

The cited primary source, [Dong–Li–Mason](https://arxiv.org/html/q-alg/9612010), was reopened. Proposition 3.4(iii) gives irreducibility of each nonzero grade up to the cutoff as an \(A_n(V)\)-module, and Theorem 3.2 identifies its action with zero modes. Burnside then gives the complete matrix image on \(V_n\). Theorem 2.3(ii) supplies the stated anti-involution, and invariance of the symmetric form identifies its image with transpose. The conformal element is \(nI\).

The matrix homology statements also check directly: matrix algebras are separable over the ground field, hence positive Hochschild homology vanishes; the degree-zero trace quotient is one-dimensional. The cyclic periodicity sequence then gives \(HC_{2j}=\mathbb C\), \(HC_{2j+1}=0\), for \(j\ge0\). The identity class is \(d[E_{11}]\). Retaining that class records \(d\) but does not force any divisor, because the complete marked orthogonal matrix algebra exists at every positive size.

The quadratic-space, exterior-power, fixed-vector, and two-term energy-complex arguments have the stated limited scope and are correct. In particular, they do not discard the possibility of an operation using the full VOA multiplication. Two editorial fixes were requested: repair inline mathematical delimiters lost during file writing and state \(j\ge0\) in the ordinary cyclic-homology formula. Both were made, and the corrected whole file was read in full. Final mathematical review: PASS.
