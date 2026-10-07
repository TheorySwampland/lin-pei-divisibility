# A holomorphic VOA with one-dimensional weight two

Status: proved and independently reviewed. The [sole complete assembly review](../msg/arithmetic-one-dimensional-weight-two-review-2026-10-07.md) passes the original fifteen displays, both actual reconstructions, the full anomaly argument, and the model corollaries. The independently reviewed supplements below prove its Lin–Pei divisibility. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this construction. It constructs an actual member of the target class satisfying Lin–Pei and disproves a proposed universal integral-model premise. Its exact critical dimension is not computed.

## Result

There is an actual strongly rational holomorphic complex VOA \(W\) with
\[
c_W=24n,\qquad n=2^{10414},\qquad
W_1=0,\qquad W_2=\mathbb C\omega_W.
\tag{1}
\]
The large explicit parameter is an existence bound, not a minimality claim. Its only use below is that it is a power of two and the intermediate twisted sectors lie above weight two.

For every graded conformal DVR model of this \(W\), closed under all vertex modes and with finite free grades, one has
\[
M_2=A\omega_W,\qquad
B(\omega_W,M_2)=12nA,
\tag{2}
\]
where \(B(\mathbf1,\mathbf1)=1\). Thus the sufficient condition \(n\in B(\omega_W,M_2)\) fails at both primes two and three. In particular it fails at three although \(3\nmid n\). A perfect normalized weight-two model does not exist at these primes, even if the conformal vector is not initially required to lie in the model.

The construction also has no nontrivial splitting of its conformal vector into two weight-two Virasoro conformal factors. It nevertheless satisfies \(3\mid\dim W_n\), its full Lin–Pei target. Thus these are limitations of the proposed model and factor arguments, not counterexamples to the fixed divisibility conjecture.

## Actual framed input and anomaly cancellation

The independently reviewed [tensor-code construction](../msg/modular-tensor-code-transitive-framed-base-2026-10-07.md), at its fixed parameter \(m=9\), supplies an actual strongly rational holomorphic framed VOA \(F\) and a faithful finite two-group \(G\) with
\[
c_F=2^{13},\qquad |G|=2^{1486},\qquad
F_1=0,\qquad (F_2)^G=\mathbb C\omega_F.
\tag{3}
\]
Every nonidentity \(g\)-twisted \(F\)-module has lowest weight at least \(1/2\). The group acts transitively on the \(2^{14}\) individual Ising frame vectors spanning \(F_2\). Its actual action comes from an invariant Lagrangian module support and a finite automorphism-group extension; no splitting of that group extension is assumed.

Apply the [regular tensor anomaly cancellation theorem](regular-tensor-anomaly-cancellation.md) with
\[
N=|G|,\qquad H_2=(C_N)^7,\qquad
k=N^7=2^{10402},\qquad
X=F^{\otimes k},\qquad K=G\times H_2.
\tag{4}
\]
Here \(G\) is diagonal and \(H_2\) translates the tensor labels regularly. This is an actual faithful solvable action. That theorem proves the complete class \(\alpha(X,K)=0\), including all mixed and permutation terms, by restriction to subproducts of at most three \(H_2\)-coordinates and group-order annihilation.

It also proves that every nonidentity twisted \(X\)-module has lowest weight greater than two and that
\[
X_1=0,\qquad (X_2)^K=\mathbb C\omega_X,\qquad
c_X=2^{10415}.
\tag{5}
\]
The absence of currents is essential here: it removes all cross terms \(F_1\otimes F_1\) from weight two.

## Magnetic reconstruction

We state the extension step explicitly because the intermediate charge in (5) is not divisible by twenty-four. Let \(Y\) be strongly rational and holomorphic, and let a finite solvable group \(Q\) act faithfully on \(Y\). Suppose its complete anomaly vanishes and every nonidentity twisted module has lowest weight greater than two.

The solvable fixed-point theorem of [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) makes \(B=Y^Q\) strongly rational. [Gannon–Riesen, Theorems 2.2 and 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) identify its actual module category with \(\mathcal Z(\operatorname{Vec}_Q)\) after choosing a coherent anomaly trivialization. Every simple occurs in an actual twisted sector. All nonvacuum simple \(B\)-modules have positive lowest weight: nonidentity sectors satisfy the stronger assumed bound, and the untwisted sector has a vacuum only in \(B\).

This positivity fixes the ribbon normalization. Character asymptotics, or the [least-weight lemma](nonunitary-diagonal-obstruction.md#least-weight-lemma), give positive canonical categorical dimensions equal to Frobenius–Perron dimensions. The standard double has the same positive dimensions. The ratio of the two ribbon structures is a monoidal sign on simple objects; positivity of both dimensions makes every sign \(+1\). Thus the actual conformal twist is the standard twist on the double.

The regular magnetic algebra is
\[
\mathcal A_Q=\mathbb C[Q]
=\bigoplus_{g\in Q}\mathbb C e_g,\qquad
|e_g|=g,\qquad
x\cdot e_g=e_{xgx^{-1}},\qquad e_ge_h=e_{gh}.
\tag{6}
\]
It is a connected étale Lagrangian algebra in the double, has trivial twist, and contains exactly one electric simple: the vacuum. Equivalently, its simple decomposition is \(\bigoplus_{[g]}[g,\mathbf1]\). These facts are also the \(H=Q\) case of [Davydov–Simmons, Corollary 2.21 and Remark 2.22](https://arxiv.org/pdf/1603.04650). Braided commutativity follows directly from \(g\cdot e_h=e_{ghg^{-1}}\); averaging over the finite group supplies the separability splitting.

The actual vertex tensor extension correspondence of [Huang–Kirillov–Lepowsky, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1406.3420v1), with the local-module identification in [Creutzig–Kanade–McRae, Theorem 3.65](https://arxiv.org/html/1705.05017v2#S3.Thmrema65), reconstructs a VOA \(Y//Q\) from (6). All weights are nonnegative integers, and the vacuum is unique. The algebra is simple in the graded equivariant category: a nonzero graded ideal contains some \(e_g\), whose product with \(e_{g^{-1}}\) contains the unit. This gives simplicity of the extension. [Creutzig–McRae–Shimizu–Yadav, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47) then gives strong rationality, and the Lagrangian property makes the actual local module category trivial, hence the VOA holomorphic.

Every nonidentity magnetic summand starts above weight two, and the identity summand is exactly \(Y^Q\). Therefore
\[
(Y//Q)_j=(Y^Q)_j\quad(0\le j\le2).
\tag{7}
\]
No part of this extension argument requires the charge to be a multiple of twenty-four. Apply it to (4)–(5), obtaining an actual strongly rational holomorphic VOA \(A=X//K\) with
\[
c_A=2^M,\qquad M=10415,\qquad
A_1=0,\qquad A_2=\mathbb C\omega_A.
\tag{8}
\]

## A fixed twelve-factor action

Let \(E=(\mathbb F_9,+)\cong C_3^2\), viewed as the affine plane \(\mathbb F_3^2\), and let
\[
H=E\rtimes\mathbb F_9^\times=\operatorname{AGL}_1(9).
\tag{9}
\]
It has order \(72\), is solvable, and acts faithfully and transitively on the twelve affine lines of this plane. There are four line directions, each with three parallel lines. Translations act transitively within each parallel class; the multiplicative group acts transitively on directions.

Let \(H\) permute the twelve factors of \(A^{\otimes12}\). To prove that its entire anomaly vanishes, it suffices to check its Sylow restrictions. We use the actual permutation-twisted conformal weight formula of [Barron–Dong–Mason, Theorem 3.9 and Theorem 6.4(3)](https://arxiv.org/pdf/math/9803118v2):
\[
\rho(g)=\frac{c_A}{24}\sum_{\text{cycles of }g}
\left(\ell-\frac1\ell\right).
\tag{10}
\]
The seed is holomorphic with vacuum weight zero. For an automorphism of order \(r\), its restricted cyclic anomaly is the type \(r^2\rho(g)\bmod r\), as in [van Ekeren–Möller–Scheithauer, the definition before Proposition 5.12 and Theorem 5.13](https://arxiv.org/html/1507.08142#S5).

A Sylow two-subgroup is the cyclic multiplicative group of order eight. A primitive multiplier has cycle shape \(4^1 8^1\) on affine lines. Its four lines through the origin form a four-cycle. A noncentral line has trivial stabilizer under the multiplier group: the only possible nonidentity scalar preserving its direction is \(-1\), which takes that line to the distinct opposite parallel line. Hence the other eight lines form one orbit. It follows that
\[
\rho_8=\frac{31c_A}{64},\qquad
8^2\rho_8=31c_A\equiv0\pmod8.
\tag{11}
\]
Thus the whole cyclic Sylow-two restriction vanishes.

The Sylow three-subgroup is \(E\). A nonzero translation fixes the three lines parallel to itself and cycles the other nine lines in three triples. Therefore every nonidentity element has shape \(1^3 3^3\), giving
\[
\rho_3=\frac{c_A}{3},\qquad
3^2\rho_3=3c_A\equiv0\pmod3.
\tag{12}
\]
Here cyclic tests do detect the full Sylow-three anomaly. The coefficient exact sequence and the integral Künneth calculation give
\[
H^3(E,\mathbb C^\times)\cong H^4(BE,\mathbb Z)
=\mathbb F_3\{x^2,xy,y^2\}.
\tag{13}
\]
For a cyclic subgroup generated by \((a,b)\), restriction substitutes \(x\mapsto at\), \(y\mapsto bt\). A quadratic form vanishing on \((1,0),(0,1),(1,1)\) has all coefficients zero. Thus (12) kills the entire restriction to \(E\), not merely its cyclic components. There is no rank-three alternating component for this rank-two group.

If \(\beta\) is the full \(H\)-anomaly, restriction and corestriction for the two Sylow subgroups now give \(9\beta=0\) and \(8\beta=0\), respectively. Since \(8\) and \(9\) are coprime, \(\beta=0\). This proves full anomaly cancellation without a general classification of permutation anomalies.

Every nonidentity permutation has at least one cycle of length at least two. Equation (10) therefore gives \(\rho(g)\ge c_A/16>2\). This lower bound is sufficient; the exact element types give the stronger minimum \(c_A/4\). Because \(A_1=0\), the weight-two space of \(A^{\otimes12}\) is the direct sum of its twelve conformal lines. Transitivity of \(H\) fixes exactly their sum. Apply the magnetic reconstruction above to define
\[
W=A^{\otimes12}//H,\qquad
c_W=12\cdot2^{10415}=24\cdot2^{10414},\qquad
W_1=0,\qquad W_2=\mathbb C\omega_W.
\tag{14}
\]
This proves the actual existence assertion (1).

## Consequence for an integral model

Work over any characteristic-zero field of definition and a DVR \(A\) above two or three. If \(u\omega_W\) belongs to the weight-two lattice of any full graded mode-closed model, its zero mode \(uL_0\) preserves the nonzero grades two and three. Grade three is nonzero because \(L_1L_{-3}\mathbf1=4\omega_W\). A scalar preserving a nonzero finite free lattice is integral, so
\[
2u,3u\in A,\qquad u=3u-2u\in A.
\tag{15}
\]
Since \(W_2\) is a conformal line, a conformal model containing \(\omega_W\) consequently has \(M_2=A\omega_W\). Its normalized pairing is exactly \(B(\omega_W,\omega_W)=c_W/2=12n\), proving (2).

The fraction \(n/(12n)=1/12\) is nonintegral at both relevant primes, so \(n\notin12nA\). This disproves universal existence of the weaker pairing-ideal condition in the [model assessment](../msg/conformal-pairing-ideal-gate-2026-10-07.md), rather than just blocking a method of constructing it. At three it also disproves the remaining proposal of perfectness restricted to \(p\nmid n\).

More generally, without requiring \(\omega_W\) initially, write the full weight-two lattice as \(aA\omega_W\). Equation (15) gives \(a\in A\). Its rank-one Gram entry \(a^2\,12n\) has positive valuation above both two and three, and hence is never a unit. Thus no such mode-closed model has a perfect normalized pairing in weight two.

Finally, any weight-two Virasoro conformal vector is \(e=t\omega_W\). The identity \(e_1e=2e\) forces \(t^2=t\), so \(e=0\) or \(e=\omega_W\). There is no nontrivial commuting conformal-factor decomposition. This does not exclude a proper subVOA sharing the full conformal vector, such as the Virasoro subalgebra itself.

## Critical divisibility

Choose one coherent trivialization of the full \(H\)-anomaly and restrict it to its normal subgroup \(E=C_3^2\). Let \(Y=A^{\otimes12}//E\). The [four-triple elliptic theorem](four-triple-elliptic-vanishing.md) proves \(P_Y(0)=0\), and hence \(24\mid\dim Y_n\). It uses the actual characters of \((A^{\otimes3})^{C_3}\), including their nonzero cyclic anomaly. At the cubic elliptic point these characters lie in a common pure-cubic multiple of an abelian number field; fourfold products cannot give a nonzero rational value. The four parallel classes of affine lines supply the required conformal subalgebra in \(Y\).

The [actual pointed bridge](affine-line-pointed-transfer.md) constructs a common strongly rational conformal subVOA \(T\) of \(Y\) and \(W\). Its ribbon category is the untwisted double of \(H/E=C_8\), and the two extensions have electric and magnetic supports with overlap index eight. The frozen pointed transfer theorem therefore gives
\[
8\dim W_n\equiv\dim Y_n\equiv0\pmod3,
\qquad\boxed{3\mid\dim W_n}.
\tag{16}
\]
Since \(n=2^{10414}\), this is exactly the full required divisor. The intermediate \(Y\) is chosen compatibly with the full anomaly trivialization; the elliptic theorem applies to every such choice. The proof uses actual algebra inclusions and does not assume a sequential gauging theorem.

## Scope and review

The construction uses finitely many actual code extensions, finite solvable actions, anomaly cancellation for the full groups, and actual magnetic reconstruction. The very large exponent in (1) follows from a uniform cohomological annihilation bound and is not optimized.

The exact value of \(\dim W_n\) is not computed. Its required factor three follows from (16), independently of the failed integral-model premise and the absence of a proper weight-two conformal factor. This example does not settle arbitrary VOAs.

The framed input has completed author and independent whole-proof review. The regular tensor theorem passed its [sole complete review](../msg/intrinsic-regular-tensor-anomaly-review-2026-10-07.md). The final affine-line group and Sylow calculation were independently checked, followed by the [sole complete assembly review](../msg/arithmetic-one-dimensional-weight-two-review-2026-10-07.md) of both reconstructions and all direct corollaries. The author read back the complete proof. No mathematical correction remained; the reviewer refined only the cyclic-type source citation.

Each of the two divisibility supplements passed author readback and root's sole independent whole-proof review. Equation (16) is their direct composition at the same central charge and with the compatible intermediate extension.
