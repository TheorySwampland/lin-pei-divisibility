# Common subalgebra coverage audit

This audit follows the [entry](../ENTRY.md), [fixed problem](../input/problem.md), and current research checkpoint. It concerns actual VOA coverage and the arithmetic information retained by finite conformal extensions. Write

\[
c=24n,\qquad d_V=\dim V_n,\qquad D(n)=\frac{12}{\gcd(12,n)}.
\tag{1}
\]

The universal Lin–Pei statement remains open. The sources checked here do not connect an arbitrary strongly rational holomorphic VOA to a lattice or framed seed by actual extensions with sufficient arithmetic control. They do support a narrower reconstruction argument inside a given pointed common subalgebra; the grading issue in that argument can be resolved without assuming that its Heisenberg commutant is positive.

## Coverage boundary

[Möller–Rayhaun II, Definition 4.3, Theorem 5.1, Conjecture 5.6, and Proposition 3.6](https://arxiv.org/html/2410.18166v2) distinguish the relevant statements. Orbifold equivalence means a chain with common strongly rational conformal subalgebras. It implies Witt equivalence; the converse for positive strongly rational VOAs is conjectural. Proposition 3.6 produces two separate extensions in the same bulk genus, not a common subalgebra. Theorem 5.17 concerns inner orbifold equivalence and requires the same Heisenberg commutant through Definition 3.15. None of these statements gives the required universal seed bridge.

There is also an elementary obstruction to using an extension of the holomorphic VOA itself. If a CFT-type conformal VOA extension \(X\supset V\) exists and \(V\) is strongly rational and holomorphic, rationality gives

\[
X\cong V^{\oplus r}
\tag{2}
\]

as a \(V\)-module. The multiplicity is finite because its copies of \(V_0\) lie in finite-dimensional \(X_0\). Conformal inclusion preserves the absolute grading, so \(r=\dim X_0=1\), and the inclusion is an isomorphism. Consequently, a construction that merely extends each of two holomorphic VOAs cannot connect them unless a further step is supplied.

[Möller–Rayhaun I, Proposition 2.14 and Example 2.15](https://arxiv.org/html/2408.07117v1#S2.SS3) give a finite simple-current presentation over \(C\otimes V_L\), with strongly rational Heisenberg commutant \(C\) and associated positive-definite even lattice \(L\). When \(V_1=0\), this reduces to \(L=0\) and \(C=V\). Thus this universal presentation makes no reduction for the current-free case. A pure lattice VOA has trivial \(C\), so preserving \(C\) cannot connect a nontrivial current-free VOA to a pure lattice VOA.

Reconstructing a representation category also does not identify a prescribed VOA. For example, [Gannon–Riesen, Theorem 3.2](https://arxiv.org/html/2410.00809v1#S3.SS1) realizes twisted-double categorical data by an orbifold construction, assuming its orbifold-rationality conjecture; that assumption is unnecessary for solvable groups. Its conclusion is existence with the specified category, not isomorphism with every VOA carrying that category. All holomorphic VOAs already have the category \(\mathrm{Vec}\); the missing information includes their characters and operator products.

## Exact arithmetic retained by an extension

Suppose \(U\) is an actual common strongly rational conformal subalgebra of \(V\) and \(W\). Let \(M_i\) be its finitely many irreducible modules. Rationality and finite-dimensional graded pieces give finite decompositions

\[
V=\bigoplus_i a_iM_i,\qquad W=\bigoplus_i b_iM_i,
\qquad a_i,b_i\in\mathbb Z_{\ge0}.
\tag{3}
\]

There is no independent grading shift in these decompositions: the common conformal vector fixes \(L_0\). Put \(t_i=\dim(M_i)_n\), with zero understood if weight \(n\) is absent. Then

\[
d_V=\sum_i a_it_i,\qquad d_W=\sum_i b_it_i,
\qquad d_W-d_V=\sum_i(b_i-a_i)t_i.
\tag{4}
\]

This is the complete elementary coefficient information. To transfer divisibility modulo \(m\), one needs a relation involving the integers \(t_i\), for example

\[
\sum_i(b_i-a_i)t_i\equiv0\pmod m.
\tag{5}
\]

By contrast, an extension index formed from categorical or Frobenius–Perron dimensions weights the same multiplicities by dimensions of module objects. It does not replace \(t_i\). In a pointed category all simple-object Frobenius–Perron dimensions are one, while their weight-\(n\) dimensions need not agree. The following actual examples show that this distinction affects the primes relevant to Lin–Pei.

## Loss of a two-primary factor

Let \(L\) be the Niemeier lattice with root system \(A_2^{12}\), and let \(V=V_L\). Its 72 roots and rank 24 give

\[
\dim V_1=24+72=96.
\tag{6}
\]

Take the standard lift \(\theta\) of the lattice isometry \(-1\). [van Ekeren–Möller–Scheithauer, Propositions 7.4, Theorem 7.6, and Theorems 5.13 and 5.16](https://arxiv.org/pdf/1507.08142v3), PDF pp. 29–30 and 18–21, give order two, twisted lowest weight \(24/16=3/2\), type zero, and the actual strongly rational holomorphic cyclic orbifold. Positivity holds: every twisted state has weight at least \(3/2\), and nonvacuum untwisted states have positive integral weight.

Write the four irreducible \(U=V^{\theta}\)-modules as \(U,X,Y,Z\), with

\[
V=U\oplus X,\qquad W=U\oplus Y,
\tag{7}
\]

where \(Y\) is the integral-weight twisted sector. The Cartan currents are odd under \(\theta\). Each pair \(e^{\alpha},e^{-\alpha}\) contributes one even and one odd root vector. Thus

\[
\bigl(\dim U_1,\dim X_1,\dim Y_1,\dim Z_1\bigr)
=(36,60,0,0),\qquad \dim W_1=36.
\tag{8}
\]

The four simple objects have Frobenius–Perron dimensions \((1,1,1,1)\); both extensions in (7) have index two. Nevertheless

\[
v_2(96)=5,\qquad v_2(36)=2,\qquad 24\nmid36.
\tag{9}
\]

This is a common strongly rational subalgebra with equal extension indices for which the stronger lattice divisor 24 is lost at two. It is not a Lin–Pei counterexample: \(D(1)=12\) divides both numbers.

## Loss of the three-primary factor

[Gemünden–Keller, Theorem 1.1 and the first row of §8.2](https://arxiv.org/html/1909.09626v1#S8.SS2) construct an actual strongly rational holomorphic orbifold \(W\) of the extremal rank-72 lattice VOA \(V_{\Gamma_{72}}\), for

\[
G=C_7\rtimes_2C_{78},\qquad
Z_W=q^{-3}+12q^{-1}+200+O(q).
\tag{10}
\]

The common subalgebra is the actual fixed-point VOA \(U=V_{\Gamma_{72}}^G\). The source's regularity and anomaly assumptions, and this example, were already checked in the frozen [metacyclic character transfer note](../work/metacyclic-character-transfer.md#known-charge-72-example).

Since \(\Gamma_{72}\) has minimum norm eight, no nonzero momentum contributes below weight four. At weight three the oscillator partitions are \(3\), \(2+1\), and \(1+1+1\). Therefore

\[
d_{V_{\Gamma_{72}}}
=72+72^2+\binom{74}{3}=70080,
\qquad d_W=200.
\tag{11}
\]

Thus \(24\mid70080\) but \(3\nmid200\). This is already an actual current-free, nonframed example at charge 72, not merely candidate character data. Indeed, (10) gives \(\dim W_2=12\), whereas a conformal Ising frame at charge 72 would contribute 144 independent weight-two conformal vectors; this is also recorded in the frozen note's [tensor-family argument](../work/metacyclic-character-transfer.md#tensor-family). Again it does not violate Lin–Pei: \(n=3\), so \(D(3)=4\), which divides 200. The example rules out unconditional preservation of the stronger lattice divisor, not the conjectured divisor \(D(n)\).

## Pointed reconstruction with grading control

The preceding coverage limitation does not invalidate reconstruction once a suitable common base is given. The following lemma supplies the CFT-type check needed for the narrower neighbor route.

**Lemma.** Let \(U\) be strongly rational in the sense of the fixed problem. Suppose its actual vertex tensor category contains an isotropic finite group \(I\) of invertible modules, with the commutative simple-current algebra structure

\[
A=\bigoplus_{a\in I}M_a,\qquad M_0=U,
\tag{12}
\]

whose twist is the identity and whose homogeneous multiplication maps are nonzero. Suppose every selected \(M_a\) is nonnegatively graded. Then the reconstructed extension \(A\) is an actual strongly rational VOA of CFT type. If \(I\) is Lagrangian in a nondegenerate pointed category, it is holomorphic.

**Proof.** [Huang–Kirillov–Lepowsky, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1406.3420), PDF pp. 10–16, give the underlying VOA extension without the strict-positivity assumption; that assumption is used for their separate weight-zero conclusion. Identity twist and the hypothesis here give nonnegative integral grading. Any ideal is a sum of the distinct simple \(U\)-summands; multiplication by the inverse degree puts \(U\) in every nonzero ideal, hence the extension is simple.

The dual group \(\widehat I\) acts on \(A\) by its degree characters, and \(A^{\widehat I}=U\). Let \(\lambda:A_0\to\mathbb C\) be the coefficient of the vacuum after averaging over \(\widehat I\). Because \(L_1\) preserves the group grading and \(L_1U_1=0\),

\[
\lambda(L_1A_1)=0,\qquad\lambda(\mathbf1)=1.
\tag{13}
\]

The invariant-form correspondence used explicitly in [Creutzig–McRae–Shimizu–Yadav, proof of Theorem 4.10](https://arxiv.org/pdf/2409.14618v2), PDF p. 47, associates a nonzero invariant bilinear form to \(\lambda\). It is nondegenerate because \(A\) is simple. Its restriction to \(A_0\) is nondegenerate and satisfies

\[
(a,b)=\lambda(a_{-1}b),\qquad a,b\in A_0.
\tag{14}
\]

Here \(A_0\), with product \(a_{-1}b\), is a finite-dimensional commutative associative algebra. Let \(R\) be its nilradical. It is stable under \(\widehat I\), and \(R^{\widehat I}\subset U_0=\mathbb C\mathbf1\) is zero. For \(r\in R\) and \(b\in A_0\), the average of \(r_{-1}b\in R\) is consequently zero. Equation (14) and nondegeneracy force \(R=0\). Thus \(A_0\) is semisimple.

Every idempotent \(e\in A_0\) is central in the VOA. To check the derivative step explicitly, the differential subalgebra generated by \(A_0\) is commutative: all nonnegative products of its generators and their derivatives vanish, by the grading and the translation identity. In that ordinary differential algebra, with \(D=L_{-1}\),

\[
De=D(e^2)=2e\,De,\qquad (2e-1)^2=1,
\tag{15}
\]

so \(De=0\). Then \(Y(e,z)\) is constant and central. A nontrivial idempotent would split the simple VOA into two ideals. Therefore the semisimple algebra \(A_0\) is just \(\mathbb C\mathbf1\). Theorem 4.10 of the same CMSY source now supplies rationality, self-contragredience and \(C_2\)-cofiniteness. The local-module category of a Lagrangian algebra is \(\mathrm{Vec}\), giving the last assertion. ∎

In the intended application, \(U=C\otimes V_K\) is pointed and already has an actual strongly rational holomorphic extension \(V=\bigoplus_{a\in I}M_a\). The dual group \(G=\widehat I\) acts by degree characters and gives \(U=V^G\). [Möller, Proposition 1.3 and Theorem 1.4](https://arxiv.org/pdf/1803.03702), PDF p. 3, apply because \(G\) is finite abelian: every irreducible \(U\)-module occurs inside a twisted \(V\)-module, and every such twisted module has nonnegative weights. Hence all \(U\)-modules are nonnegatively graded. [Möller–Rayhaun II, Lemma 8.15](https://arxiv.org/html/2410.18166v2#S8.SS4) supplies a categorical prime-neighbor path. The lemma above makes its isotropic intermediates actual CFT-type extensions. Strict positivity of \(C\) is therefore unnecessary in this specific setting. This does not establish positivity for arbitrary strongly rational commutants.

For comparison, [Möller–Rayhaun I, Proposition 2.18 and Proposition 5.3](https://arxiv.org/html/2408.07117v1#S5.SS2) retain a positivity condition or explicit compensating coset-weight inequalities in more general structural and gluing statements. Those hypotheses cannot simply be erased; the actual holomorphic extension of this particular common base is what provides the additional nonnegativity input here.

## Arithmetic condition still needed

The frozen [cyclic elliptic congruence](../work/cyclic-elliptic-congruence.md#result) gives, for an actual type-zero cyclic orbifold of order \(N\) with its canonical normalization,

\[
N d_W\equiv d_V\pmod4\quad(N\text{ odd}),\qquad
N d_W\equiv d_V\pmod3\quad(3\nmid N).
\tag{16}
\]

Thus a chain of actual prime-neighbor steps avoiding a prime \(\ell\in\{2,3\}\) can preserve its required component once each step is identified with the canonical type-zero cyclic construction. It is not enough to know that some chain exists: one must control its prime factors and the actual VOA and sector identifications. The separate hyperbolic-genus route is checking those further hypotheses. It preserves the Heisenberg commutant at its endpoints and therefore does not settle the universal current-free coverage problem described above.

## Review

The complete saved file passed author readback and independent whole-file review, including all sixteen numbered equations, both actual examples, the source hypotheses and the pointed reconstruction lemma. Supervisory review requested an explicit primary nonnegativity argument; the saved revision now uses Möller's Proposition 1.3 and Theorem 1.4 with the actual dual finite group. Author review also made the conditional hypothesis of Gannon–Riesen's reconstruction theorem explicit. The independent reviewer checked both revisions and required no mathematical correction. No canonical result or frozen proof was edited by this audit.
