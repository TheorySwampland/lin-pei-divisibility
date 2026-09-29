# Prime lattice orbifold review

The final derivation in [lattice-defect.md](lattice-defect.md) passes independent review. For a positive-definite even unimodular lattice \(L\) of rank \(24n\), \(n\geq1\), a prime-order lattice isometry \(\nu\), and a standard lift \(g\) of the same prime order and type zero, its standard orbifold \(W\) satisfies

\[
\boxed{12\mid n\dim W_n.}
\]

This is exactly the fixed Lin–Pei target, since \(24/\gcd(24,2n)=12/\gcd(12,n)\). The proof supplies the stated stronger divisors: 12 for order two, 24 for primes at least five, and eight for order three, with the additional factor three for order three whenever \(3\nmid n\). No assumption that arbitrary VOAs arise from this family enters the argument.

The full entry and fixed problem were read. This review checks the final root draft, including the extension hypotheses, integral currents, determinant and covolume arguments, insertion normalization, and the exceptional numerical branch.

## Source and extension

The relevant source assertions were checked directly:

* [Gemünden–Keller, arXiv:1802.10581v1](https://arxiv.org/html/1802.10581v1), Definition 3.2, Corollary 3.4, and Theorems 3.7–3.8 give the standard-lift convention, lift order, twining character, and twisted lowest weight.
* [EMS, arXiv:1507.08142v3](https://arxiv.org/html/1507.08142v3), Proposition 5.4 and its proof give twisted one-point modularity with square-bracket weight and insertion-independent constants. Proposition 5.5 gives \(\lambda_{0,j}=1\), including for nonvacuum insertions.
* EMS Theorem 5.13(ii) gives the fixed-point-module conformal weights modulo one. Theorem 5.16 gives the simple, rational, \(C_2\)-cofinite, self-contragredient extension of CFT type, and holomorphicity for the relevant maximal isotropic subgroup.

For prime order, every nonidentity power has the same fixed lattice and moving eigenvalue profile. Its standard lift fixes the corresponding fixed lattice vectors without phases. The moving subspace is nonzero, so its oscillator vacuum anomaly is strictly positive; the unshifted fixed momentum coset contains zero. All nontrivial twisted modules therefore have positive lowest conformal weight. Every nonvacuum untwisted eigenspace also has positive weight, because the lattice VOA has a unique invariant weight-zero vacuum. These observations verify the positivity hypothesis in EMS Theorem 5.16.

The assumed type zero supplies the isotropic extension \(\bigoplus_i W^{(i,0)}\). Its central charge remains \(24n\). For order two, the separate assumption that \(g\) has order two is necessary; an order-four standard lift is outside this theorem.

## Fixed-current reduction

Set \(K=L^\nu\), \(M=L\cap K_{\mathbb Q}^{\perp}\), and \(\pi=p^{-1}\sum_{j=0}^{p-1}\nu^j\). Both orthogonal sublattices are primitive. Primitivity of \(K\) makes every integral functional on \(K\) extend to an integral functional on \(L\); unimodularity realizes the extension by an element of \(L\). Orthogonal projection consequently gives

\[
\pi L=K^*,\qquad pK^*\subseteq K.
\tag{1}
\]

Projection onto either summand identifies \(L/(K\oplus M)\) with the corresponding discriminant group. Thus both determinants are \(p^a\), their discriminant groups have exponent dividing \(p\), and \(a\leq\operatorname{rank}K\).

When \(K\neq0\), its pairing content \(b\) divides \(p\). Indeed, for any basis vector \(k_i\) and its dual \(k_i^*\), equation (1) puts \(pk_i^*\) in \(K\), and \(B(pk_i^*,k_i)=p\).

The integral-charge hypothesis in the torus criterion holds on the entire orbifold, including its twisted summands. A useful proof avoiding explicit twisted-module coordinates is:

1. The standard lift fixes the complete lattice subVOA \(V_K\) pointwise.
2. Its inclusion into \(W\) preserves the ordinary conformal grading of its states, so the ambient nonnegative grading makes \(W\) an admissible \(V_K\)-module.
3. Rationality and the ordinary module classification of the positive-definite lattice VOA decompose \(W\) into modules \(V_{K+\lambda}\), \(\lambda\in K^*/K\).
4. Every current \(h\in K\) therefore has integral, semisimple zero-mode eigenvalues on \(W\).

The mixed-current result in [trace-review.md](trace-review.md#integral-current-extension) gives \(24\mid B(u,v)\dim W_n\) for every \(u,v\in K\). It applies because these zero modes commute and the symmetric invariant form on \(W_n\) pairs opposite integral joint charges. Bézout's identity yields

\[
24\mid b\dim W_n,\qquad b\in\{1,p\}.
\tag{2}
\]

This proves the claimed divisor for every nonzero fixed lattice except the extra factor three in the case \(p=3\), \(b=3\). If \(K=0\), the previously audited [fixed-point-free prime theorem](lattice-prime-orbifold.md) supplies the required divisors away from that same three-primary issue. No general internal-orbifold congruence is needed for this reduction.

## Order-three top multiplicity

For \(p=3\), write \(r=\operatorname{rank}K\), \(\operatorname{rank}M=2m\), and \(\det K=\det M=3^a\). The standard-lift trace and its \(S\)-transform are

\[
G=\frac{\theta_K}{\eta(\tau)^{r-m}\eta(3\tau)^m},
\qquad
H=D\frac{\theta_{K^*}}{\eta(\tau)^{r-m}\eta(\tau/3)^m},
\qquad D=3^{(m-a)/2}.
\tag{3}
\]

The scalar is correct: Poisson summation contributes \(3^{-a/2}\), the transformed \(\eta(3\tau)^m\) contributes \(3^{m/2}\), and all powers of \(-i\tau\) cancel. The modular normalization is exactly \(+1\), by EMS Proposition 5.5.

The leading term is \(Dq^{m/9-n}\). Positivity of the fixed lattice makes the leading coefficient of its theta series one. Hence \(D\) is a positive integer, and necessarily

\[
D=3^t,\qquad t=(m-a)/2\in\mathbb Z_{\geq0}.
\tag{4}
\]

In particular the argument does not assume this integrality merely because an expression involving a square root was written down. The twisted lowest weight is \(m/9\), and type zero is precisely \(m\equiv0\pmod3\). The same assertions hold for \(g^2\): its fixed lattice is \(K\), its standard-lift phases on \(K\) are trivial, and its moving eigenvalues interchange the two primitive cube roots.

## Covolume and projection

Suppose \(D>1\). On \(M\), set \(A=\nu-\nu^2\); then \(A^2=-3\) and \(|\det A|=3^m\). If all pairings \(B(M,AM)\) were divisible by three, then \(AM\subseteq3M^*\). The direction of the covolume inequality is

\[
3^m\operatorname{covol}(M)
=\operatorname{covol}(AM)
\geq\operatorname{covol}(3M^*)
=3^{2m-a}\operatorname{covol}(M).
\]

This would imply \(a\geq m\), contradicting (4) with \(D>1\). Thus there are \(u,v\in M\) with \(B(u,Av)\) a unit modulo three.

The invariant span of \(u,\nu u,v,\nu v\) has rank four and Gram determinant prime to three, by the fully checked matrix identity in [lattice-projection-review.md](lattice-projection-review.md). Explicitly, writing the four pairings as in the root draft,

\[
\det Q=(3\alpha\beta-x^2-xy-y^2)^2
\equiv(x-y)^4\pmod3,
\qquad B(u,Av)\equiv x-y\pmod3.
\]

Its partial Heisenberg conformal vector \(e_S\) has central charge four, is fixed by \(g\), and has a commuting orthogonal complement. These field identities persist in \(W\), since the fixed-point VOA embeds conformally.

On the untwisted lattice space, the projection-energy formula is \(q^TQ^{-1}q/2\), with integral \(q\), plus an integral oscillator energy. Its denominator divides \(2\det Q\), a unit at three. Restricting the semisimple operator to the \(g\)-invariants preserves this spectral property. Therefore its trace on \((V_L^g)_n\) lies in \(\mathbb Z_{(3)}\). Averaging over \(g\) is not used in this step, so there is no concealed denominator three.

## Twisted insertion

The precise insertion calculation also passes. The subspace \(S\) contains two copies of the nontrivial two-dimensional rational representation. Its normalized twining oscillator factor is \(\eta(\tau)^2/\eta(3\tau)^2\). Fixed momenta lie in \(K\), which is orthogonal to \(S\), so logarithmic differentiation gives

\[
\operatorname{Tr}_{V_L}(L_S(0)-1/6)gq^{L_0-n}
=G\frac{E_2(\tau)-3E_2(3\tau)}{12}.
\tag{5}
\]

The subtraction is \(c_S/24=1/6\). The state \(e_S-\mathbf1/6\) has square-bracket weight two, which is the grading required in the one-point modularity theorem.

Under \(S\), the \(E_2\) anomaly terms cancel. More explicitly,

\[
\tau^{-2}\bigl(E_2(-1/\tau)-3E_2(-3/\tau)\bigr)
=E_2(\tau)-\frac13E_2(\tau/3).
\]

EMS Proposition 5.4 and Proposition 5.5 therefore transform (5) without an insertion-dependent phase. Restoring the \(1/6\) term gives the twisted trace

\[
H\left(\frac29
-2\sum_{j\geq1}\sigma_1(j)q^j
+\frac23\sum_{j\geq1}\sigma_1(j)q^{j/3}\right).
\tag{6}
\]

In particular both the constant \(2/9\) and the coefficient \(2/3\) are needed; replacing the shift by a denominator three would be incorrect.

After its overall leading rational power of \(q\) is extracted, \(H/D\) has integral coefficients. This follows directly from (3), including when \(r-m\) is negative: integer powers of the Euler factors still have integer expansions. Thus every coefficient of (6) lies in \((D/9)\mathbb Z\). For \(D\geq9\), the full twisted grade-\(n\) trace is integral.

There is no additional projection division by three. EMS Theorem 5.13(ii), with type zero, gives conformal weights \(ij/3\pmod1\) for \(W^{(i,j)}\). For \(i=1,2\), only \(j=0\) can contain integral weight \(n\). Consequently the entire grade-\(n\) part of the full twisted module is the grade-\(n\) part of the orbifold summand \(W^{(i,0)}\). This observation justifies using the integral coefficient above directly.

Combining both twisted traces with the untwisted invariant trace gives

\[
\operatorname{Tr}_{W_n}L_S(0)\in\mathbb Z_{(3)}.
\]

The already audited conformal-factor residue identity gives the same trace as \(\dim W_n/6\). Hence \(3\mid\dim W_n\) whenever \(D\geq9\). This reasoning does not require a literal defect tensor factor to remain intact under an extra eigenspace projection.

## Exceptional branch and final divisor

Only \(B(K,K)\subseteq3\mathbb Z\) remains after the fixed-current reduction. If \(r>0\), an integral Gram matrix divisible by three has determinant divisible by \(3^r\), so \(a\geq r\). The elementary discriminant group gives \(a\leq r\); hence \(a=r\). The same equality holds by convention when \(K=0\).

Using \(m=a+2t\) in the rank identity gives

\[
24n=r+2m=3a+4t.
\]

Reducing modulo three yields \(3\mid t\). If \(t>0\), then \(D\geq27\), so the preceding insertion argument supplies the missing factor three. If \(t=0\), then \(m=a=r=8n\); type zero gives \(3\mid m\), and therefore \(3\mid n\). In this last branch, divisibility by eight already implies the exact Lin–Pei divisor, which is at most four when \(3\mid n\).

This establishes every branch of the stated prime-order theorem. The finite integer-branch checks described in the root note are consistency checks; the displayed algebra proves the branch dichotomy for all \(n\). The review does not claim the existence of a lattice for every arithmetically allowed tuple.

## Scope

The main theorem verified above assumes positive-definite even unimodular lattice input, prime lattice-isometry order, a standard lift of that same order, type zero, and \(n\geq1\). The next corollary handles order-doubled involution lifts separately. Arbitrary shifts, composite-order lattice isometries, and further orbifold iterations are not covered automatically. The conclusion is a rigorous family theorem within the fixed VOA class, not a completion of the universal research objective.

## Order-doubled involution corollary

The preceding main theorem assumes that the lift and the lattice isometry have the same prime order. A separately reviewed corollary removes that restriction for standard lifts of involutions: if \(\nu\) has order two, its standard lift \(g\) has order four and type zero, and \(L\) has rank \(24n\), then the actual standard orbifold exists and satisfies

\[
\boxed{12\mid\dim(V_L^{\operatorname{orb}(g)})_n.}
\]

The relevant general lattice formulas appear in §2.2, printed pages 6–7, of [Möller–Scheithauer, A Geometric Classification of the Holomorphic Vertex Operator Algebras of Central Charge 24](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). That section gives the exact sequence

\[
1\longrightarrow\operatorname{Hom}(L,\{\pm1\})
\longrightarrow O(\widehat L)
\longrightarrow O(L)
\longrightarrow1
\]

for arbitrary positive-definite even \(L\), identifies these kernel characters as inner automorphisms, and records the general twisted-module lattice-coset conformal-weight formula. The statements used here precede or are explicitly broader than its later specialization to the Leech lattice. The linked capitalized filename is the live source; the older lowercase filename returned a 404 when checked.

Since \(g^2\neq1\) lifts the identity isometry, it is a nontrivial character in \(\operatorname{Hom}(L,\{\pm1\})\). Unimodularity realizes it as

\[
g^2=e^{2\pi ih_0},\qquad
h\in\tfrac12L,\qquad h\notin L.
\]

Its unique twisted module has lowest conformal weight

\[
\rho_{g^2}=
\min_{\alpha\in-h+L}\frac{B(\alpha,\alpha)}2>0.
\]

The strict inequality follows because this discrete positive-definite lattice coset does not contain zero. The sign of \(h\) does not affect the minimum. The \(g\)- and \(g^3\)-twisted modules have positive oscillator vacuum anomaly, since both underlying lattice isometries are the nontrivial involution \(\nu\). Thus every nontrivial twisted module has positive lowest weight; nonvacuum untwisted eigenspaces have positive weight as before. Type zero and EMS Theorem 5.16 now supply the strongly rational holomorphic order-four orbifold of central charge \(24n\).

The fixed lattice \(K=L^\nu\) is nonzero. Otherwise \(\nu=-1\), whose standard lift has order two on an even lattice: the order-doubling obstruction \(B(\alpha,\nu\alpha)=-B(\alpha,\alpha)\) is always even. Because \(g\) is standard, \(V_K\) remains fixed pointwise, even though \(g\) has order four. The same admissible-\(V_K\)-module argument gives integral fixed-current charges throughout the extension. Moreover \(2K^*\subset K\) depends only on the underlying involution, so its pairing content divides two. The current theorem therefore gives \(12\mid\dim W_n\).

This corollary requires no order-four analogue of the prime twisted-sector projection argument. Together with the main theorem, it proves Lin–Pei for the standard orbifold of every type-zero standard lift of a prime-order lattice isometry, including order doubling for involutions. It still does not cover arbitrary shifted lifts or arbitrary composite-order lattice isometries.

## Numerical example audit

The separate `arithmetic_review` agent independently checked the final \(E_8^{12}\) example in the derivation and [its exact script](lattice_defect_check.py). It reconstructed the root Gram matrix and reflection product, verified the fixed-point-free order-three isometry, and confirmed \(K\cong\sqrt3E_8^3\), \(r=a=24\), \(m=36\), and \(\rho=4\). Its review caught and corrected a preliminary arithmetic slip in the example: the multiplicity is \(3^{(36-24)/2}=3^6=729\), not \(3^{12}\). The general theorem's multiplicity formula was already correct and required no change.

Independent coefficient expansion gives \(\operatorname{CT}j^4=2042124031080\) and \(\operatorname{CT}G=-9171\). Independently tensoring the three permutation twists and three fixed-point-free twists also gives the top multiplicity \(1^3\cdot9^3=729\). The two entire integer-grade tops contribute, giving the corrected final dimension \(680708005704=24\cdot28362833571\). The example and script passed after the correction.
