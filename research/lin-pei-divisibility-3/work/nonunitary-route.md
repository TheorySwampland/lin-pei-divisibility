# Nonunitary construction and Virasoro positivity

The nonunitary route does not currently give a counterexample or a universal proof. Two natural ways to vary a known VOA preserve its entire character: changing its conformal vector while retaining self-dual CFT type, and applying scalar conjugation to a graded form. A separate all-order construction shows that modularity, positive integral dimensions, and even a unitary Virasoro representation do not force the Lin–Pei congruence. Thus the missing input must constrain the full vertex products or their arithmetic.

## Conformal vector invariance

For a simple CFT-type VOA, self-contragredience is equivalent to strong CFT type, namely \(L_1V_1=0\). [Moriwaki, arXiv:1810.04899v1, §2 and Theorem 5.1](https://arxiv.org/html/1810.04899v1#S5) proves that all strong-CFT conformal vectors of the same simple vertex algebra are conjugate under its vertex algebra automorphism group. Consequently, if both \((V,\omega)\) and \((V,\widetilde\omega)\) satisfy the target hypotheses, then

\[
c_{\widetilde\omega}=c_\omega,
\qquad
\dim V_m^{\widetilde\omega}=\dim V_m^\omega
\quad(m\ge0).
\]

In particular, every conformal modification preserving the full target class preserves the divisibility question.

The weight-one derivative shift admits a direct diagnosis. Suppose
\(\widetilde\omega=\omega+Th\), \(h\in V_1\). Then
\(\widetilde L_0=L_0-h_0\) and
\(\widetilde L_1=L_1-2h_1\). If the new grading is semisimple, so is \(h_0\). The nondegenerate invariant form on \(V_1\) implies that a nonzero \(h\) pairs nontrivially with some \(b\in\ker h_0\): it pairs trivially with every nonzero eigenspace. Then \(b\in\widetilde V_1\), but

\[
\widetilde L_1b=-2h_1b\ne0.
\]

This violates self-contragredience. This is the mechanism in Moriwaki’s Lemma 5.2.

## Scalar conjugation and graded deformation

Suppose a VOA has a graded form \(V_K=\bigoplus_{m\ge0}(V_K)_m\) over a field \(K\subset\mathbb C\), with its conformal vector and all vertex products defined over \(K\). For an embedding \(\sigma:K\to\mathbb C\), form

\[
V^\sigma=\mathbb C\otimes_{K,\sigma}V_K.
\]

If the central charge is \(24n\), then scalar conjugation fixes it. Since \(L_0|_{(V_K)_m}=mI\), scalar conjugation also fixes every eigenvalue and its multiplicity. Therefore

\[
Z_{V^\sigma}=Z_V.
\]

No preservation theorem for rationality is needed for this conclusion: whenever the conjugate belongs to the target class, it has exactly the original arithmetic. Galois conjugation of modular data alone is a different operation and does not supply such a VOA.

Similarly, in a connected graded algebraic family with fixed central charge and finite locally free degree pieces, each graded rank is constant. This makes the target congruence constant in the family. A family relating every target to a known example could prove the assertion, but ordinary deformations cannot create a counterexample on an already divisible connected component. No such connecting-family theorem is asserted here.

## A positive Virasoro spectrum for every critical residue

Let

\[
\Phi(q)=\prod_{r\ge1}(1-q^r),
\qquad
E_4(q)=1+240\sum_{r\ge1}\sigma_3(r)q^r,
\qquad
j=\frac{E_4^3}{q\Phi^{24}}.
\]

For every \(n\ge1\) and every integer \(a\) with \(0\le a\le24n-1\), define

\[
f_{n,a}=j^n+a,
\qquad
F_{n,a}=q^nf_{n,a}
=\frac{E_4^{3n}}{\Phi^{24n}}+aq^n.
\]

Each \(f_{n,a}\) is a modular invariant function with the required vacuum pole, leading coefficient one, and nonnegative integral Fourier coefficients. It also has nonnegative integral multiplicities of unitary Virasoro highest-weight modules at central charge \(24n\), in every degree.

To prove the last assertion, recall that for \(c>1\) and \(h>0\) the Virasoro Verma module is irreducible and unitarizable; the vacuum module has unshifted character \((1-q)/\Phi\). The Kac determinant gives the nondegeneracy, and [Langlands, *On unitary representations of the Virasoro algebra*, Lemma 3, pp. 2–3](https://publications.ias.edu/sites/default/files/VirasoroAlg-ps.pdf) gives positivity in this region. Thus the required primary multiplicity series is

\[
\begin{aligned}
P_{n,a}(q)
&=\Phi(q)F_{n,a}(q)-(1-q)\\
&=\frac{E_4(q)^{3n}}{\Phi(q)^{24n-1}}-1+q
+aq^n\Phi(q).
\end{aligned}
\tag{1}
\]

The constant coefficient is zero. For every \(h\ge1\), the coefficient of \(q^h\) in the first term is at least \(24n-1\): already \(\Phi^{-(24n-1)}\) counts the \(24n-1\) distinct one-part colored partitions of \(h\). Euler’s pentagonal number theorem says that every coefficient of \(\Phi\) lies in \(\{0,1,-1\}\). Hence every positive-degree coefficient of (1) is at least

\[
(24n-1)-a\ge0.
\]

Consequently,

\[
L(24n,0)\ \oplus\!
\bigoplus_{h\ge1}L(24n,h)^{\oplus[q^h]P_{n,a}}
\tag{2}
\]

is an actual unitary positive-energy Virasoro representation with finite-dimensional graded pieces and character \(f_{n,a}\). This is a representation of the Virasoro algebra; a full VOA structure on (2) is not supplied.

The critical coefficient of \(j^n\) is divisible by 24. Here is an elementary verification that does not assume Lin–Pei. Since \(E_4^{3n}\equiv1\pmod{24}\), it suffices to consider \(A(q)=\Phi(q)^{-24n}=\sum b_rq^r\). Logarithmic differentiation gives

\[
q\frac{dA}{dq}
=24n\left(\sum_{k\ge1}\sigma_1(k)q^k\right)A,
\qquad
b_n=24\sum_{k=1}^n\sigma_1(k)b_{n-k}.
\]

Thus

\[
[q^0]f_{n,a}\equiv a\pmod{24}.
\tag{3}
\]

In particular, \(f_{n,1}\) violates Lin–Pei whenever \(12\nmid n\). More strongly, the allowed values \(a=0,\ldots,11\) exhibit every residue modulo 12 with all the properties above. This tests a proposed universal mechanism; it is not a verification scan over a family of eligible VOAs.

## The remaining unitarity condition

For an actual target VOA, its nondegenerate invariant bilinear form and the nondegenerate positive-weight Virasoro Verma modules give, grade by grade, a decomposition into the vacuum module and positive integral highest-weight modules. At each grade, take the orthogonal complement of the descendants generated earlier; it is a primary multiplicity space. Choosing positive Hermitian forms on those spaces gives a Virasoro-invariant positive Hermitian form on the whole graded vector space.

VOA unitarity asks for more: an antilinear involution preserving every vertex product, for which the adjoint identity holds for every field. Neither the decomposition nor a freely chosen positive multiplicity-space form provides that involution. Equations (1)–(3) prove that the resulting Virasoro positivity and modular character conditions alone cannot yield the desired arithmetic. The supplied unitary VOA–net theorem therefore still requires its full VOA unitarity premise.

## Higher Zhu algebra and the canonical dual energy

Put \(D=\dim V_n\), and retain the inherited [full-grade corrected trace state](../../lin-pei-divisibility/work/full-grade-trace-casimir.md):

\[
\kappa_n=\frac D{12}\omega,
\qquad
B(\kappa_n,x)=\operatorname{Tr}_{V_n}o(x)
\quad(x\in V_2).
\tag{4}
\]

This is an identity of actual states, including the descendant corrections in the cited construction. Its critical zero mode is

\[
T_n=o(\kappa_n)|_{V_n}=\lambda I,
\qquad
\lambda=\frac{nD}{12}.
\tag{5}
\]

For rational holomorphic \(V\), the higher Zhu theorem gives
\[
A_N(V)\simeq\bigoplus_{\substack{0\le k\le N\\V_k\ne0}}
\operatorname{End}_{\mathbb C}(V_k),
\qquad
[\omega]|_{V_k}=kI.
\tag{6}
\]
The defining quotient includes
\((L_{-1}+L_0)V\subset O_N(V)\). These facts follow from [Dong–Li–Mason, arXiv:q-alg/9612010v2, §2, Proposition 3.4 and Theorem 4.10](https://arxiv.org/html/q-alg/9612010v2).

The normalized invariant VOA form does **not** descend to this quotient. In every target VOA,
\[
r=(L_{-1}+L_0)\omega=L_{-1}\omega+2\omega\in O_N(V),
\qquad
B(r,\omega)=2B(\omega,\omega)=24n\ne0.
\tag{7}
\]
The pairing of the degree-three term with \(\omega\) vanishes by grading. Consequently the state coevaluation used in (4) cannot simply be replaced by a Frobenius coevaluation of the semisimple algebra (6).

There is an actual canonical nonintegral element, without introducing an arbitrary scalar matrix as a model. The dual to the conformal vector inside its one-dimensional Virasoro line is
\[
\omega^\vee=\frac{\omega}{B(\omega,\omega)}
=\frac{\omega}{12n}.
\]
It is fixed by every VOA automorphism and has the critical action
\[
o(\omega^\vee)|_{V_n}=\frac1{12}I.
\tag{8}
\]
For every nonzero critical block, this action is not integral over \(\mathbb Z\), or over \(\mathbb Z_{(2)}\) or \(\mathbb Z_{(3)}\). The inherited state is exactly
\[
\kappa_n=(nD)\omega^\vee.
\]
Thus canonicality, semisimplicity, invariant-form dualization, and the integral energy spectrum already coexist with the relevant denominator in actual target VOAs. What is missing is the cancellation of that denominator by \(nD\).

## Frobenius normalization and Higman trace

The finite-algebra normalization can be computed completely. For \(A=\operatorname{Mat}_D(K)\) in characteristic zero and
\[
t_\beta(x)=\beta\operatorname{Tr}(x),\qquad \beta\in K^\times,
\]
the matrix units have dual basis \(\beta^{-1}E_{ji}\). Consequently the Casimir tensor and Higman map are
\[
C_\beta=\beta^{-1}\sum_{i,j}E_{ij}\otimes E_{ji},
\qquad
H_\beta(x)=\beta^{-1}\operatorname{Tr}(x)I,
\qquad
H_\beta(1)=\frac D\beta I.
\tag{9}
\]
Here the terminology is that of [Broué, *Higman criterion revisited*, August 2007, §3](https://webusers.imj-prg.fr/~michel.broue/Higman.pdf); the formulas follow by multiplying matrix units.

For a rank-one primitive idempotent \(e\), \(H_\beta(e)=\beta^{-1}I\). Such idempotents and their integer ranks do not determine \(\beta\). The ordinary trace \(\beta=1\) gives \(DI\); the regular trace \(\beta=D\) gives \(I\). To obtain (5) as \(H_\beta(1)\), one would have to supply the particular normalization \(\beta=12/n\), together with an arithmetic reason why this Higman value is integral. Equation (7) prevents identifying that normalization with the VOA form by passage to the quotient.

Even a split integral algebra does not make all normalized Casimir tensors integral. Let \(R=\mathbb Z_{(p)}\) and \(p\mid D\). The algebra \(\operatorname{Mat}_D(R)\) has a perfect ordinary-trace pairing, but its regular-trace Casimir is
\[
C_{\mathrm{reg}}=\frac1D\sum_{i,j}E_{ij}\otimes E_{ji},
\]
which is not in \(\operatorname{Mat}_D(R)\otimes_R\operatorname{Mat}_D(R)\). Nevertheless the same algebra is separable over \(R\), with the explicit separability element
\[
s=\sum_iE_{i1}\otimes E_{1i},
\qquad
\mu(s)=I,
\qquad
(x\otimes1)s=s(1\otimes x).
\tag{10}
\]
Thus semisimplicity or separability cannot supply an arbitrarily prescribed coevaluation normalization. The cancellation \(\mu(C_{\mathrm{reg}})=I\) also shows why failure of tensor integrality does not itself disprove a selected scalar integrality statement.

## Exact scalar criterion from the trace of the square

There is a useful reduction that retains only an ordinary scalar trace. For \(D>0\),
\[
\boxed{
\lambda\in\mathbb Z
\quad\Longleftrightarrow\quad
\operatorname{Tr}_{V_n}(T_n^2)
=\frac{n^2D^3}{144}\in\mathbb Z.
}
\tag{11}
\]
The forward implication is immediate. For the converse, write
\(a=v_p(n)\), \(b=v_p(D)\). At two, trace integrality says
\(2a+3b\ge4\), which is equivalent for nonnegative integers \(a,b\) to
\(a+b\ge2\): the only pairs with \(a+b<2\) are \((0,0),(1,0),(0,1)\), and all fail. At three, \(2a+3b\ge2\) is equivalent to \(a+b\ge1\). Other primes impose no condition. These are exactly the two conditions in \(12\mid nD\). If \(D=0\), both assertions are automatic.

The same proof is prime-local. Since the scalar in (11) is rational, algebraic-integrality in any number field also implies its ordinary integrality. It would therefore suffice to express this one trace as an algebraic integer through actual VOA data, even if the coevaluation tensor is nonintegral. Such an expression has not been obtained here.

Primitive central idempotents do not close this gap. For \(N\ge n\) and \(D>0\), the critical projector in (6) is the spectral polynomial
\[
e_n=\prod_{\substack{0\le k\le N\\V_k\ne0,\ k\ne n}}
\frac{[\omega]-k}{n-k}.
\]
It is integral as an element of the abstract semisimple algebra because \(e_n^2=e_n\), independently of the denominators in this expression. But
\[
e_n[\kappa_n]=\lambda e_n
\]
is integral over \(\mathbb Z\) precisely when \(\lambda\) is an algebraic integer, hence precisely when the target holds. Moving to the critical block therefore isolates the desired arithmetic; it does not establish it.

## Current scope

The conformal-vector restriction is a published theorem applied in its stated scope. Scalar conjugation, graded-rank constancy, and the all-order formal construction above have complete elementary derivations. The latter is an obstruction to a proof from the listed character and Virasoro conditions, not a counterexample to the specified VOA proposition. The higher-Zhu calculation exhibits the exact incompatibility between the state pairing and the quotient pairing, an actual canonical denominator, and the equivalent scalar criterion (11). It does not rule out a new comparison using the full VOA products. No universal unitarization theorem or counterexample satisfying all target hypotheses has been obtained by this route.
