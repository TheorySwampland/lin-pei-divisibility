# Quaternion root glue

## Result

Let \(n\ge1\), let \(J\) be positive definite even unimodular of rank \(8n\), and put

\[
N=\sqrt2J,\qquad M=D_4^{\perp4n}.
\tag{1}
\]

Their discriminant quadratic forms admit anti-isometries. For every such anti-isometry \(\phi:A_N\to A_M\), the graph lattice

\[
L_\phi=\{(v,w)\in N^*\perp M^*:w+M=\phi(v+N)\}
\tag{2}
\]

is positive definite even unimodular of rank \(24n\), and satisfies the coefficientwise congruence

\[
\boxed{\Theta_{L_\phi}(\tau)\equiv\Theta_J(2\tau)\pmod{16}.}
\tag{3}
\]

In particular every positive odd-index shell of \(L_\phi\) has cardinality divisible by sixteen. If \(n\) is odd, then

\[
48\mid P_{L_\phi}(0),\qquad
12\mid\dim\bigl(V_{L_\phi}^{\operatorname{orb}(g)}\bigr)_n
\tag{4}
\]

for every actual type-zero order-four automorphism \(g\) of \(V_{L_\phi}\). For even \(n\), the established universal order-four factor six gives the Lin–Pei target. Thus all type-zero order-four orbifolds of this family satisfy that target.

For the explicit case \(n=3\), \(J=\Lambda\) the Leech lattice, every choice of \(\phi\) gives an indecomposable rank-72 seed whose roots are exactly \(D_4^{12}\). This existence and indecomposability statement does not require enumerating the gluing orbits.

## Discriminant existence

Use \(q_Q(v+Q)=v^2\pmod{2\mathbb Z}\) on \(A_Q=Q^*/Q\). The three nonzero classes of \(D_4^*/D_4\) all have representatives of norm one. Its discriminant form is therefore an anisotropic quadratic plane over \(\mathbb F_2\). The orthogonal sum for \(M\) has dimension \(8n\) and Arf invariant \(4n\equiv0\pmod2\), hence is of plus type.

For \(N\), the identification \(N^*=J/\sqrt2\) gives

\[
A_N\cong J/2J,\qquad q_N(x/\sqrt2+N)=x^2/2\pmod2.
\]

Its normalized Gauss sum is \(e^{2\pi i(8n)/8}=1\), by [Milgram's formula, as proved in Taylor, Theorem 2.1](https://arxiv.org/pdf/2208.06319). Thus this nondegenerate quadratic space also has plus type and dimension \(8n\). The classification of nondegenerate quadratic spaces over \(\mathbb F_2\) supplies an isometry between the two spaces. Since their quadratic values are integral modulo two, negation does not change them, and the isometry is also a discriminant anti-isometry.

The graph in (2) is isotropic and has order \(|A_N|=|A_M|=2^{8n}\). Hence its inverse image is even, and its index over \(N\perp M\) is \(2^{8n}\). As \(\det(N\perp M)=2^{16n}\), the lattice is unimodular. The graph description also gives

\[
L_\phi\cap N_{\mathbb Q}=N,\qquad
L_\phi\cap M_{\mathbb Q}=M.
\tag{5}
\]

## Quaternion action

Realize

\[
D_4=\{(a,b,c,d)\in\mathbb Z^4:a+b+c+d\equiv0\pmod2\}
\]

as integral quaternions \(a+bi+cj+dk\) with even coordinate sum. Left multiplication by the quaternion units gives, for example,

\[
i(a,b,c,d)=(-b,a,-d,c),\qquad
j(a,b,c,d)=(-c,d,a,-b).
\tag{6}
\]

These are signed permutations with an even number of negative signs. They lie in the Weyl group \(W(D_4)\) and generate a quaternion group \(Q_8\). A root reflection acts trivially on \(D_4^*/D_4\), because its displacement on a dual vector is an integral multiple of that root. Thus \(Q_8\) fixes every discriminant class.

Left multiplication by any nonidentity quaternion unit fixes no nonzero real quaternion. It follows that every positive-norm shell in every coset of \(D_4\) in \(D_4^*\) has cardinality divisible by eight. In particular

\[
\Theta_{D_4}=1+8F
\]

for an integral series \(F\) with zero constant term. Therefore

\[
\Theta_M=(1+8F)^{4n}\equiv1\pmod{16}.
\tag{7}
\]

Every positive-norm shell in every coset of \(M\) in \(M^*\) is likewise eight-divisible. To see this without any division of orbit sizes, partition its vectors by their first nonzero \(D_4^*\) coordinate block. The quaternion group on that block preserves the partition and the specified discriminant coset, and acts freely.

## Theta congruence

The graph glue gives

\[
\Theta_{L_\phi}(\tau)=
\sum_{a\in A_N}\Theta_{N+a}(\tau)\Theta_{M+\phi(a)}(\tau).
\tag{8}
\]

For \(a\ne0\), the first coset has no zero vector and is invariant under negation, since \(A_N\) has exponent two. Every coefficient of its theta series is even. The second coset also excludes zero, and every coefficient of its theta series is divisible by eight by the quaternion action. Hence every nonzero-class term in (8) vanishes modulo sixteen. The zero-class term is \(\Theta_N\Theta_M\equiv\Theta_N\pmod{16}\) by (7). This proves (3), because \(\Theta_N(\tau)=\Theta_J(2\tau)\).

These products can be computed in integral formal series in \(q^{1/2}\); the anti-isometry condition ensures that their products have integral powers of \(q=e^{2\pi i\tau}\). Thus the congruence applies coefficient by coefficient in the ordinary lattice theta series. Since \(\Theta_J(2\tau)\) has only even-index terms, all positive odd-index shells of \(L_\phi\) are sixteen-divisible.

For odd \(n\), the [finite shell filter](lattice-shell-parity.md#lagrange-coefficient) now gives \(16\mid P_{L_\phi}(0)\). The lattice constant theorem supplies \(24\mid P_{L_\phi}(0)\), proving the first part of (4). The [general order-four sufficient condition](lattice-even-kernel.md#general-sufficient-condition) proves its second part for every type-zero order-four automorphism of the seed. The same cited reduction supplies the universal factor six for even \(n\), which contains \(12/\gcd(12,n)\).

## Leech specialization

Take \(n=3\) and \(J=\Lambda\). The minimum norms of \(N\) and \(N^*\) are eight and two. Every nonzero discriminant coset of \(M=D_4^{12}\) has minimum at least one. Hence a vector of \(L_\phi\) outside \(N\perp M\) has norm at least three, and evenness raises this lower bound to four. Within \(N\perp M\), all norm-two vectors lie in \(M\). Therefore

\[
R(L_\phi)=D_4^{12},\qquad
\operatorname{span}_{\mathbb Q}R(L_\phi)=M_{\mathbb Q},\qquad
L_\phi\cap M_{\mathbb Q}^{\perp}=\sqrt2\Lambda.
\tag{9}
\]

The Leech lattice is indecomposable. Indeed a nontrivial orthogonal decomposition into integral lattices would have even unimodular factors of ranks divisible by eight, and in rank 24 one factor would have rank eight. Its theta series would be \(E_4\), so it would contain roots, contradicting the Leech minimum four. Scaling preserves indecomposability, so \(N=\sqrt2\Lambda\) is also indecomposable.

Suppose \(L_\phi=L_1\perp L_2\) is a nontrivial orthogonal decomposition. Both factors are even unimodular. A root must lie entirely in one factor, because nonzero vectors in both factors would have total norm at least four. Each connected \(D_4\) root component therefore lies in one factor. Thus the rational root span decomposes as

\[
M_{\mathbb Q}=U_1\perp U_2,
\]

where each \(U_i\) is the sum of the component spaces assigned to \(L_i\). Its rational orthogonal complement also decomposes, giving

\[
N=(L_1\cap N_{\mathbb Q})\perp(L_2\cap N_{\mathbb Q}).
\]

Indecomposability of \(N\) forces one of these intersections to vanish, say \(L_1\cap N_{\mathbb Q}=0\). These are rational subspaces, so their intersections with the full lattices have full rank in them. Consequently the entire rational span of \(L_1\) equals \(U_1\subset M_{\mathbb Q}\). Equation (5) now gives

\[
L_1=L_\phi\cap U_1=M\cap U_1=D_4^{\perp a}
\]

for some positive \(a\). Its determinant \(4^a>1\) contradicts unimodularity of \(L_1\). Thus every \(L_\phi\) in this specialization is indecomposable.

## Displayed order-four action

Let \(\iota\) act by left multiplication by \(i\) on each \(D_4\) block. Since it fixes every discriminant class, the isometry

\[
\nu=(-1)_N\perp\iota_M
\]

preserves every gluing (2). It is fixed-point-free and has order four, with \(t=s=8n\). The [Gaussian glue calculation](gaussian-glue-model.md#actual-lift-and-type) gives a standard lift of order four and

\[
\rho=\frac{5n}{4},\qquad16\rho=20n\equiv0\pmod4.
\]

Thus this is an actual type-zero order-four action; for the Leech specialization its conformal weight is \(15/4\).

The action of \(\iota_M\) is in the Weyl group generated by the displayed \(D_4\) roots. In the quotient by the Weyl group, \(\nu\) therefore has the same image as the involution \((-1)_N\perp1_M\). This particular action is already accessible to the order-at-most-two outer normal form. The conclusion (4) concerns every actual type-zero order-four automorphism of the seed, and follows from its theta constant without requiring it to preserve the gluing presentation.

## Independent review

The `d4_glue_family_review` agent independently checked discriminant existence, quaternion coset divisibility, the theta congruence and the scope of the displayed action. Its separate reviewer passed the Leech specialization's root system and indecomposability. The family reviewer then passed the full assembled note, including the uniform parameter \(n\), all determinant and rank factors, the odd/even divisibility scope, and the lift normalization \(\rho=5n/4\). Final review status: **PASS**.
