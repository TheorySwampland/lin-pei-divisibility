# Prime-component transfer through a pointed common subalgebra

The [entry](../ENTRY.md), [fixed problem](../input/problem.md), and current research checkpoint were read. The Markdown style skill is applied. This note proves a transfer theorem for actual holomorphic VOAs with a suitable common conformal subalgebra and derives a consequence for hyperbolic genera. It does not construct such a subalgebra for every pair of holomorphic VOAs and does not settle the universal Lin–Pei conjecture.

## Result

Let \(U\) be a strongly rational complex VOA of central charge \(24n\), with the CFT-type convention of the fixed problem. Assume its actual ribbon category is equivalent to the standard pointed metric category

\[
\operatorname{Rep}(U)\simeq\mathcal C(D,q),
\qquad q:D\longrightarrow\mathbb Q/\mathbb Z.
\tag{1}
\]

Here every simple object has categorical dimension one and conformal twist \(e^{2\pi i q(a)}\). Thus the quadratic form governing the braiding agrees with the conformal-weight form. Mere pointedness without this ribbon qualification is not the hypothesis.

Suppose \(V\) and \(W\) are actual strongly rational holomorphic conformal extensions of \(U\), supported with multiplicity one on Lagrangian subgroups \(I,J\subset D\):

\[
V=\bigoplus_{a\in I}U_a,\qquad
W=\bigoplus_{a\in J}U_a,
\qquad I=I^\perp,\quad J=J^\perp,\quad q(I)=q(J)=0.
\tag{2}
\]

Set

\[
m=[I:I\cap J]=[J:I\cap J],\qquad
d_V=\dim V_n,\qquad d_W=\dim W_n.
\tag{3}
\]

**Theorem.** Under these hypotheses,

\[
\boxed{m\text{ odd}\ \Longrightarrow\ m d_W\equiv d_V\pmod4,}
\qquad
\boxed{3\nmid m\ \Longrightarrow\ m d_W\equiv d_V\pmod3.}
\tag{4}
\]

Consequently the two-primary Lin–Pei component transfers if \(m\) is odd, and the three-primary component transfers if \(3\nmid m\). In particular,

\[
\gcd(m,6)=1
\quad\Longrightarrow\quad
12\mid n d_V\ \Longleftrightarrow\ 12\mid n d_W.
\tag{5}
\]

The proof constructs a chain of actual canonical type-zero cyclic orbifolds, with prime orders whose product is exactly \(m\). It uses the frozen [cyclic elliptic congruence](cyclic-elliptic-congruence.md#result), including its compatible sector normalization. The extension and positivity checks below ensure that the chain meets its hypotheses.

## Nonnegative module weight

The simple-current grading in (2) gives an action of the finite abelian group \(G=\widehat I\) on \(V\), acting on \(U_a\) by the corresponding character value, with

\[
V^G=U.
\tag{6}
\]

Every irreducible \(U\)-module occurs in a twisted \(V\)-module: use [Möller, Proposition 1.3](https://arxiv.org/html/1803.03702#S1), whose group hypothesis is solvability and hence holds for \(G\). Theorem 1.4 of the same source gives nonnegative lowest weight for every finite-order twisted module of a strongly rational holomorphic VOA. Therefore

\[
\rho(U_a)\ge0\qquad(a\in D).
\tag{7}
\]

Only nonnegativity is used here. Strict positivity of every nonvacuum \(U\)-module is not assumed or inferred.

## Actual isotropic extension

Every isotropic subgroup \(S\subset D\) has the regular commutative algebra

\[
A_S=\bigoplus_{a\in S}U_a
\tag{8}
\]

in the metric category: its multiplication between every pair of homogeneous components is nonzero. Indeed, the restriction of the standard pointed braided category to \(S\) has trivial quadratic form and is the ordinary symmetric category of \(S\)-graded vector spaces up to braided equivalence. The usual group algebra gives the asserted connected, commutative algebra, with identity twist. Its commutative algebra structure is unique up to isomorphism: two choices differ by a symmetric group 2-cocycle, which is a coboundary over \(\mathbb C\).

[Huang–Kirillov–Lepowsky, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1406.3420#page=10) reconstruct the corresponding conformal VOA extension. Remark 3.3, PDF pp. 15–16, removes the strict-positivity condition when the separate one-dimensional weight-zero conclusion is not required. Equations (7)–(8), and identity twist, give a nonnegative integral grading. An ideal is a sum of distinct simple \(U\)-summands; multiplication by the inverse degree puts the vacuum summand in every nonzero ideal. Thus \(A_S\) is simple.

The following argument supplies the CFT-type conclusion explicitly. It avoids a convention mismatch: the strong-rationality definition used in [Creutzig–McRae–Shimizu–Yadav, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47) does not itself explicitly require one-dimensional weight zero.

Let \(H=\widehat S\) be the grading-character group, so \(A_S^H=U\). Average over \(H\) and identify \(U_0=\mathbb C\mathbf1\) to obtain

\[
\lambda:(A_S)_0\longrightarrow\mathbb C,
\qquad \lambda(\mathbf1)=1,
\qquad \lambda\bigl(L_1(A_S)_1\bigr)=0.
\tag{9}
\]

The last equality holds because averaging commutes with \(L_1\) and \(L_1U_1=0\) for the self-contragredient CFT-type VOA \(U\). The invariant-form correspondence used in the proof of CMSY Theorem 4.10 gives a bilinear invariant form \(B\), with \(B(\mathbf1,\mathbf1)=1\). Simplicity makes it nondegenerate. Since distinct weights are orthogonal, its restriction to \((A_S)_0\) is nondegenerate, and invariance gives

\[
B(a,b)=\lambda(a_{-1}b),\qquad a,b\in(A_S)_0.
\tag{10}
\]

The weight-zero algebra, with product \(a_{-1}b\), is finite-dimensional, commutative and associative. Its nilradical \(R\) is \(H\)-stable. Since \(R^H\subset\mathbb C\mathbf1\) and \(R\) contains no unit, \(R^H=0\). Averaging consequently gives \(\lambda(R)=0\), so

\[
B(R,(A_S)_0)=\lambda\bigl(R(A_S)_0\bigr)=0.
\tag{11}
\]

Nondegeneracy forces \(R=0\). Thus \((A_S)_0\) is semisimple. Any idempotent \(e\) in it is central in the VOA: all nonnegative products of weight-zero elements vanish by grading, so their differential vertex subalgebra is commutative. With \(D=L_{-1}\), differentiating \(e^2=e\) in this ordinary differential algebra gives

\[
(2e-1)De=0,\qquad (2e-1)^2=1,
\tag{12}
\]

and hence \(De=0\). Then \(Y(e,z)\) is constant and central. A nontrivial idempotent splits \(A_S\) into two ideals, contrary to simplicity. It follows that \((A_S)_0=\mathbb C\mathbf1\).

CMSY Theorem 4.10 now supplies rationality, self-contragredience and \(C_2\)-cofiniteness. Thus every \(A_S\) is strongly rational in the fixed problem's convention. Its local-module category is the standard pointed category

\[
\operatorname{Rep}(A_S)\simeq\mathcal C(S^\perp/S).
\tag{13}
\]

In particular, a Lagrangian \(S\) gives an actual holomorphic VOA. The local-module identification follows directly from [Creutzig–Kanade–McRae, Theorem 3.65](https://arxiv.org/pdf/1705.05017v2#page=85), which has no module-positivity hypothesis, together with the explicit metric-group condensation. The complementary HKL Theorem 3.4 correspondence is used in this broader extension setting in the proof of CMSY Theorem 4.10. This proves actual existence for all intermediate subgroups used below, without requiring a positive Heisenberg commutant.

## A path controlled by the support overlap

Write \(b(x,y)=q(x+y)-q(x)-q(y)\). If \(I\ne J\), put \(H_0=I\cap J\), choose a prime \(p\mid m\) and an element \(x\in J\) of order \(p\) modulo \(H_0\). Set

\[
K=I\cap x^\perp,
\qquad I'=K+\langle x\rangle.
\tag{14}
\]

Since \(px\in H_0\subset I\), the character \(b(-,x)\) on \(I\) has order dividing \(p\). It is nontrivial because \(x\notin I=I^\perp\), so its order is exactly \(p\), and \([I:K]=p\). Also \(H_0\subset K\), because \(H_0,x\subset J\). Hence \(px\in K\), whereas \(x\notin I\). It follows that

\[
[I':K]=p,\qquad I'\cap I=K,\qquad |I'|=|I|.
\tag{15}
\]

Both summands of \(I'\) are isotropic and mutually orthogonal, so \(I'\) is Lagrangian. Furthermore, \(k+ax\in J\), with \(k\in K\), holds exactly when \(k\in H_0\). Thus

\[
I'\cap J=H_0+\langle x\rangle,
\qquad [I':I'\cap J]=m/p.
\tag{16}
\]

Iteration ends at \(J\), and the product of all successive prime indices is exactly \(m\). This is a direct refinement of the existence statement in [Möller–Rayhaun II, Lemma 8.15](https://arxiv.org/html/2410.18166v2#S8). It controls the overlap index itself rather than merely the order of the entire metric group.

## Canonical cyclic identification

Consider adjacent Lagrangians \(I_0,I_1\) in this path, and let \(P=I_0\cap I_1\), of index \(p\) in both. Put

\[
B=A_P,\qquad X=A_{I_0},\qquad Y=A_{I_1}.
\tag{17}
\]

They are actual strongly rational VOAs by the preceding extension argument. The metric group of \(B\) has order \(p^2\). Its distinct isotropic order-\(p\) subgroups \(I_0/P\) and \(I_1/P\) span the whole group and pair nondegenerately. Choose generators dual under this pairing; then

\[
P^\perp/P\cong\mathbb F_p^2,
\qquad q(a,b)=ab/p\pmod1,
\tag{18}
\]

and the two extension supports are its two coordinate axes.

Every irreducible \(B\)-module is a sum of \(U\)-modules and therefore has nonnegative weight. Every nonvacuum module on either axis has strictly positive weight, since it occurs in the actual CFT-type holomorphic VOA \(X\) or \(Y\), whose only weight-zero state is already in \(B\). Every off-axis label has nonintegral conformal weight by (18), and hence positive lowest weight. Thus \(B\) satisfies full positivity for its nonvacuum modules.

The group of characters of \(I_0/P\) acts faithfully on \(X\); choose a generator \(g\) of this order-\(p\) group. Its fixed-point VOA is exactly \(B\). In the cyclic sector labeling, the map from the metric group to the twist index has kernel the electric axis \(I_0/P\). The second axis pairs nondegenerately with the first, so it selects one module in every \(g^a\)-twisted sector, all of integral weight. In particular the type is zero: the weights in a \(g\)-twisted sector differ by multiples of \(1/p\), and one of them is integral. For type zero and prime \(p\), each nonidentity twisted sector has exactly one integral-weight fixed-point module. Therefore the second axis is the canonical magnetic support, and

\[
Y\cong X^{\operatorname{orb}(g)}
\tag{19}
\]

with the compatible type-zero normalization. This is the actual extension supplied by [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3#S5). The prime cyclic group has no discrete-torsion choice. Uniqueness of the commutative simple-current algebra identifies its extension with \(Y\).

The cyclic elliptic congruence now gives \(p d_Y\equiv d_X\pmod4\) when \(p\) is odd, and \(p d_Y\equiv d_X\pmod3\) when \(p\ne3\). Composing along the path multiplies the coefficients by the product \(m\), proving (4). This also covers \(m=1\): then \(I=J\) and uniqueness gives \(V\cong W\).

## Hyperbolic-genus consequence

Let \(V,W\) be strongly rational holomorphic VOAs of central charge \(24n\), hyperbolically equivalent in the Cartan-preserving sense of [Möller–Rayhaun I, Definition 4.3](https://arxiv.org/html/2408.07117v1#S4). They have isomorphic Heisenberg commutants \(C\) and associated positive-definite even lattices \(L,M\) in the same lattice genus. For holomorphic endpoints the commutant and central charge characterize this equivalence by Corollary 4.11. Write

\[
\delta=|L^*/L|=|M^*/M|=|\operatorname{Irr}(C)|.
\tag{20}
\]

The mirror decomposition gives a ribbon equivalence \(\operatorname{Rep}(C)\simeq\operatorname{Rep}(V_L)^{\mathrm{rev}}\); in particular its simple categorical dimensions are one. These facts are in Part I, Proposition 2.14 and §5.2, especially Proposition 5.3. No VOA unitarity hypothesis is added.

**Corollary.** The required prime component is constant across this hyperbolic genus whenever its prime does not divide \(\delta\):

\[
\begin{aligned}
2\nmid\delta&\quad\Longrightarrow\quad
4\mid n\dim V_n\ \Longleftrightarrow\ 4\mid n\dim W_n,\\
3\nmid\delta&\quad\Longrightarrow\quad
3\mid n\dim V_n\ \Longleftrightarrow\ 3\mid n\dim W_n.
\end{aligned}
\tag{21}
\]

In particular, the full Lin–Pei assertion is constant on the genus if \(\gcd(\delta,6)=1\).

This determinant range is already a satisfying family when the associated lattice has positive rank: if \(t\) is the gcd of its Gram entries, then \(\ell\nmid\delta\) implies \(\ell\nmid t\). The frozen [lattice-subalgebra theorem with trivial group](lattice-subalgebra-odd-group-eight.md#three-primary-corollary) gives \(24\mid t\dim V_n\), and hence the stronger divisor eight for the two-primary component, or divisor three for the three-primary component, individually at either endpoint. Thus (21) supplies a controlled actual transfer construction, not a newly covered family beyond that current theorem. The common-subalgebra theorem (4) has broader hypotheses and does not require nonzero currents.

To prove this, fix \(\ell\in\{2,3\}\) with \(\ell\nmid\delta\). Identify the rational quadratic spaces of \(L,M\). A local isometry \(a_\ell\) sends \(L\otimes\mathbb Z_\ell\) to \(M\otimes\mathbb Z_\ell\). It can be approximated by rational orthogonal maps, with no lattice-neighbor connectivity assumption. Here is an elementary proof of the needed one-place approximation. Every orthogonal map over a field of characteristic zero is a product of reflections in nonisotropic vectors: for a nonisotropic vector \(v\), at least one of \(a(v)-v\), \(a(v)+v\) is nonisotropic, since the sum of their squared lengths is \(4(v,v)\). One reflection, or that reflection followed by reflection in \(v\), makes the map fix \(v\); induction applies on \(v^\perp\). Approximate each reflecting vector over \(\mathbb Q_\ell\) by a rational vector. Nonisotropy is open and the reflection formula is continuous, so the resulting product lies in \(O(L\otimes\mathbb Q)\) and approximates \(a_\ell\).

The stabilizer of a local lattice is open. Hence a sufficiently close rational isometry \(a\) gives \(aL\otimes\mathbb Z_\ell=M\otimes\mathbb Z_\ell\). Relabel \(L\) by \(aL\) and set \(K=L\cap M\). Equal determinants and local equality imply

\[
[L:K]=[M:K]=k,\qquad \ell\nmid k.
\tag{22}
\]

Rank zero is immediate with \(K=L=M=0\), \(k=\delta=1\). This approximation argument also handles ranks one and two and does not use a spinor-genus assertion.

Both endpoints contain the actual common conformal subalgebra \(U=C\otimes V_K\). The ribbon category is the standard metric category with

\[
D=R_C\oplus(K^*/K),\qquad
|D|=\delta\,(\delta k^2)=(\delta k)^2.
\tag{23}
\]

The endpoint decompositions give Lagrangian supports \(I,J\) of order \(\delta k\). Explicitly, each of the \(\delta\) summands in the mirror decomposition over \(C\otimes V_L\) splits into \(k\) distinct simple currents over \(C\otimes V_K\). Thus the multiplicity-one hypothesis in (2) holds. Since

\[
[I:I\cap J]\mid\delta k,
\qquad \ell\nmid\delta k,
\tag{24}
\]

the theorem transfers the chosen component. The two primes may use different rational identifications and different chains; their two conclusions together prove the full assertion when \(\delta\) is coprime to six.

## Coverage boundary

The corollary requires a known seed in the same hyperbolic genus to establish a new case. It cannot by itself reduce an arbitrary current-free VOA to a lattice or framed seed. If \(V_1=0\), its associated lattice is zero and its Heisenberg commutant is \(V\) itself. Hyperbolic equivalence preserves this commutant and the lattice rank, so its hyperbolic genus contains only its isomorphism class. In this case \(\delta=1\), but the transfer is tautological.

The independently checked [hyperbolic invariant audit](../msg/hyperbolic-invariant-source-audit-2026-10-07.md) records this boundary. Ordinary Witt equivalence permits changing the commutant, but the requisite converse from Witt equivalence to actual orbifold equivalence is still [Möller–Rayhaun II, Conjecture 5.6](https://arxiv.org/html/2410.18166v2#S5). Even that conjectural connection would need arithmetic control beyond the existence of a chain. The [common-subalgebra audit](../msg/common-subalgebra-coverage-2026-10-07.md) gives actual examples in which the stronger lattice divisor 24 is lost by orbifolding, while the required Lin–Pei divisor survives.

No claim is made when the relevant prime divides \(m\) in (4), or divides \(\delta\) in (21). The proof supplies neither a violation nor the missing prime component in those cases.

## Review

The complete saved note passed author readback and two independent whole-file reviews: [the transfer review](../msg/pointed-extension-prime-transfer-review-2026-10-07.md) and [the VOA review](../msg/pointed-extension-voa-review-2026-10-07.md). The former incorporates the completed [extension and lattice check](../msg/pointed-extension-prime-transfer-gate-review-2026-10-07.md). They verified all twenty-four equations, the CFT-type argument, exact overlap index, canonical cyclic normalization, local rational approximation, and the explicit overlap with existing numerical coverage. The source and boundary audits are [the bridge audit](../msg/hyperbolic-coverage-source-2026-10-07.md), [the invariant audit](../msg/hyperbolic-invariant-source-audit-2026-10-07.md), and [the common-subalgebra audit](../msg/common-subalgebra-coverage-2026-10-07.md). The root completed its full read and accepted the statement, scope, and contribution to the full objective; its requested direct CKM citation was then added using the already checked source. The note is frozen. No canonical result or status file is changed here.
