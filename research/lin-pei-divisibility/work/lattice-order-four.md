# Lattice orbifold of order four

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill was applied. This note extends the completed prime-order result without assuming that arbitrary successive orbifolds have lattice input. Every extension below is the actual canonical type-zero extension.

## Result

Let \(L\) be positive definite, even, and unimodular of rank \(24n\), and let \(g\in\operatorname{Aut}(V_L)\) have order four and type zero. Its canonical orbifold \(W\) exists in the class required by the problem, and

\[
\boxed{6\mid\dim W_n.}
\tag{1}
\]

Consequently the full Lin–Pei conjecture holds for this family whenever \(n\) is even. Stronger conclusions established below are:

* If the normal-form lattice isometry underlying \(g\) has order at most two, then \(12\mid\dim W_n\) for every \(n\). This includes arbitrary shifts and order-doubled standard lifts of involutions.
* If the surviving fixed lattice has pairing content at most two, then \(12\mid\dim W_n\).
* A rank-two projection in the \(-1\) eigenspace gives \(12\mid\dim W_n\) under the explicit multiplicity or empty-grade condition below.
* Every finite-order pure inner torus automorphism of a lattice VOA, of any order, has \(24\mid\dim W_n\) when its canonical type-zero orbifold is formed.

The general case of genuine order-four lattice isometry and odd \(n\) remains open in this note. Its precise remaining eigenspace congruence is recorded below. No conclusion for arbitrary composite order or arbitrary iteration is asserted.

## Canonical extension and its intermediate involution

The [normal-form theorem](lattice-normal-form.md) writes, up to conjugacy,

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in (L^\nu)\otimes\mathbb Q,\qquad \nu^4=1.
\tag{2}
\]

The standard lift can have order larger than \(\nu\). Throughout, the order and type assumptions concern the actual automorphism \(g\), not its two factors separately.

Every nonidentity power of \(g\) has positive twisted conformal weight. If its lattice isometry is nontrivial, its moving oscillator anomaly is positive and its real shifted momentum energy is nonnegative. If its lattice isometry is trivial, it is a nonidentity torus shift, whose momentum coset excludes zero. This verifies positivity directly from the general shifted-lattice construction in [Möller–Scheithauer, Section 2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). The nonvacuum untwisted eigenspaces are positive as well. Thus [EMS, Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5) gives all required simplicity, rationality, \(C_2\)-cofiniteness, self-contragredience, CFT-type and holomorphicity properties.

Write \(X_{ij}\), with indices modulo four, for the canonical irreducible \(V_L^{\langle g\rangle}\)-modules. The type-zero quadratic module, by EMS Theorem 5.13, is

\[
X_{ij}\boxtimes X_{kl}=X_{i+k,j+l},\qquad
q(i,j)=ij/4\pmod1,\qquad X_{ij}'=X_{-i,-j}.
\tag{3}
\]

In particular \(g^2\) has type zero. Its canonical orbifold is

\[
U=V_L^{\operatorname{orb}(g^2)}
=X_{00}\oplus X_{02}\oplus X_{20}\oplus X_{22}.
\tag{4}
\]

There is a specific involution \(k\) of \(U\), defined on these four summands by \((-1)^{j/2}\). Its fixed VOA is \(X_{00}\oplus X_{20}\). The four modules for this fixed algebra are obtained from

\[
\langle(2,0)\rangle^\perp/\langle(2,0)\rangle;
\]

representatives \(00,02,10,12\) have conformal weights \(0,0,0,1/2\pmod1\). Hence \(k\) has type zero, and its twisted module has

\[
U(k)_{\mathbb Z}=X_{10}\oplus X_{30},\qquad
U(k)_{\mathbb Z+1/2}=X_{12}\oplus X_{32}.
\tag{5}
\]

The same positive modules ensure the required positivity for this extension. Therefore

\[
U^{\operatorname{orb}(k)}
=X_{00}\oplus X_{10}\oplus X_{20}\oplus X_{30}
=W.
\tag{6}
\]

This is a justified identification of one canonical order-four orbifold with two particular involution extensions. The phase matters: multiplying \(k\) by the quantum symmetry of \(U/V_L^{g^2}\) instead fixes \(X_{00}\oplus X_{22}\), and the resulting involution has twisted conformal weights \(1/4,3/4\pmod1\), hence type one. That other lift cannot replace \(k\) in (6).

The completed [lattice involution theorem](lattice-involution.md), with normal form, gives

\[
12\mid d_U:=\dim U_n.
\tag{7}
\]

The reviewed [internal involution congruence](involution-route.md) preserves divisibility by three between \(U\) and \(W\). Thus \(3\mid\dim W_n\) in every case, including when \(L^\nu=0\).

## Cyclic kernel lemma

Let \(K\) be a positive integral lattice of rank \(r\), and let \(K_0\subset K\) have cyclic quotient. Let \(e\) be the exponent of \(K^*/K\), and let \(b\) be the positive gcd of all pairings on \(K_0\). Then

\[
\boxed{r\ge3\quad\Longrightarrow\quad b\mid e.}
\tag{8}
\]

Choose a basis \(e_1,\ldots,e_r\) of \(K\) such that \(K_0\) has basis \(q e_1,e_2,\ldots,e_r\). Suppose \(p^{v_p(e)+1}\mid b\). For \(r\ge3\), the kernel of the integral functional \(B(e_1,\cdot)\) on \(\langle e_2,\ldots,e_r\rangle\) contains a primitive vector \(x\) of \(K\). The lower-right Gram block is divisible by \(b\), so

\[
B(K,x)\subset p^{v_p(e)+1}\mathbb Z,
\qquad x\in p^{v_p(e)+1}K^*.
\]

Localizing at \(p\) and using \(eK^*\subset K\) gives \(x\in pK_{(p)}\), contradicting primitivity. This excludes each prime exponent by which \(b\) could exceed \(e\), proving (8). The quotient need not have prime order.

Apply this to

\[
K=L^\nu,\qquad
K_0=\{u\in K:B(h,u)\in\mathbb Z\}.
\tag{9}
\]

Unimodularity and averaging give \(\pi_\nu L=K^*\) and \(4K^*\subset K\), even when \(|\nu|<4\). The standard lift fixes \(V_K\) pointwise, so \(g^4=1\) makes \(K/K_0\) cyclic of order dividing four. Write

\[
\det K=2^a,\qquad [K:K_0]=2^\ell,
\qquad0\le a\le2r,\quad0\le\ell\le2.
\]

Then \(\det K_0=2^{a+2\ell}\), so its pairing content \(b\) is a power of two.

The fixed subVOA \(V_{K_0}\) embeds in \(W\). Its integral semisimple current charges on every lattice module follow from regularity of positive-definite lattice VOAs; see [Dong–Li–Mason, Regularity of rational vertex operator algebras](https://arxiv.org/abs/q-alg/9508018). Restricting the VOA or twisted modules gives weak lattice modules, and regularity is enough; a conformal embedding assumption is unnecessary. The [integral-current trace criterion](trace-review.md#integral-current-extension) consequently gives

\[
24\mid b\dim W_n.
\tag{10}
\]

If \(b\le2\), this proves divisibility by twelve. If \(b\le4\), it proves divisibility by six. If \(b\ge8\), (8) forces

\[
\boxed{r\le2.}
\tag{11}
\]

Unlike a determinant-only estimate, this uses the cyclic quotient and obtains rank at most two rather than four.

## Proof of divisibility by six

Only (11) and the separate case \(K=0\) remain after (10). Let the multiplicities of \(+1,-1,i,-i\) on \(L\otimes\mathbb C\) be \(r,t,s,s\), respectively. Thus

\[
r+t+2s=24n.
\tag{12}
\]

The moving oscillator anomaly of either odd power of \(g\) is

\[
\frac t{16}+\frac{3s}{32}
\ge\frac{3(t+2s)}{64}.
\]

All shifted momentum energies are nonnegative. If \(r\le2\), therefore,

\[
\rho_g,\rho_{g^3}\ge\frac{3(24n-2)}{64}>n
\qquad(n\ge1).
\tag{13}
\]

In particular \((X_{10})_n=(X_{30})_n=0\), and (5) says \(U(k)_n=0\). The internal involution trace congruence gives

\[
\operatorname{Tr}_{U_n}k\equiv\dim U(k)_n=0\pmod{24}.
\]

Since \(W_n=(U_n)^k\) in this case,

\[
2\dim W_n\equiv d_U\pmod{24}.
\tag{14}
\]

Equation (7) now proves \(6\mid\dim W_n\). This also covers \(K=0\), for which (13) is even stronger. Together with (10), this proves (1) for every order-four automorphism under consideration.

For even \(n\), the required divisor \(12/\gcd(12,n)\) divides six. Hence (1) proves the full target for all even \(n\).

## Underlying lattice isometry of order at most two

Suppose \(\nu^2=1\). The square \(g^2\) is a nonidentity pure torus involution. Write

\[
g^2=e^{2\pi i z_0},\qquad2z\in L,\quad z\notin L.
\]

Its type zero implies \(B(z,z)\in\mathbb Z\): the energies in \(L-z\) differ from \(B(z,z)/2\) by half-integers. Define the index-two lattice

\[
J=\{\lambda\in L:B(z,\lambda)\in\mathbb Z\}.
\]

Choose \(\lambda_0\in L\) with \(B(z,\lambda_0)\equiv B(z,z)/2\pmod1\), which is possible because the character has order two. Put \(v=\lambda_0-z\). Then \(B(v,v)\in2\mathbb Z\), \(2v\in J\), and \(v\notin J\). The union

\[
J'=J\cup(v+J)
\tag{15}
\]

is an even overlattice of \(J\) of index two. Since \(\det J=4\), the lattice \(J'\) is unimodular. The integer-weight part of the shifted module is exactly \(V_{v+J}\), so

\[
U\cong V_{J'}.
\tag{16}
\]

The multiplication on this two-summand simple-current extension is unique up to rescaling its nontrivial summand, so its identification with the ordinary lattice extension gives the displayed VOA isomorphism. This is a lattice VOA of the original rank. The type-zero involution \(k\) constructed in (5) therefore has lattice input, and the completed prime theorem applies a second time:

\[
\boxed{\nu^2=1\quad\Longrightarrow\quad12\mid\dim W_n.}
\tag{17}
\]

The square of an order-four standard lift of an involution is a torus character, so no lift-doubling case is omitted. Equation (16), rather than a general closure assumption, is what permits the second application.

## Pure inner automorphism of any finite order

The cyclic kernel lemma also proves a separate general corollary. Let \(g=e^{2\pi i h_0}\) have any finite order \(N\), type zero, and act on \(V_L\). Its fixed lattice kernel

\[
L_0=\{u\in L:B(h,u)\in\mathbb Z\}
\]

has cyclic quotient in the unimodular lattice \(L\). Since \(\operatorname{rank}L=24n\ge3\), (8) gives pairing content one. Every nonidentity shift coset \(L-ih\), \(1\le i<N\), excludes zero, verifying the positivity needed for the actual extension. Integral currents from \(V_{L_0}\) and (10) give

\[
\boxed{24\mid\dim V_L^{\operatorname{orb}(g)}{}_n.}
\tag{18}
\]

This corollary does not require an identification of that extension with a lattice VOA. It covers every finite-order inner automorphism: [Höhn–Möller, Proposition 2.12, equivalence of (1) and (4)](https://arxiv.org/html/2010.00849v3#S2.Thmthm12) states that an automorphism of finite order belongs to the full inner group if and only if it is inner-conjugate to \(e^{2\pi i h_0}\) with \(h\in L\otimes\mathbb Q\). The source applies to every positive-definite even lattice, without a root-rank hypothesis. The integration review checked this equivalence directly. Arbitrary composite-order outer automorphisms are not covered by this corollary.

## Projection in the minus-one eigenspace

Assume now that \(|\nu|=4\), and put

\[
N_-=L\cap\ker(\nu+1),\qquad
\det K=2^a,\qquad
D=2^{(t+s-a)/2}.
\tag{19}
\]

Suppose \(N_-\) contains \(u,v\) with \(B(u,v)\) odd. Their rank-two Gram matrix has the form

\[
Q=\begin{pmatrix}2\alpha&\beta\\\beta&2\gamma\end{pmatrix},
\qquad\beta\text{ odd},\qquad\det Q\text{ odd}.
\]

Let \(S=\langle u,v\rangle_{\mathbb Q}\), and let \(e_S\) be its partial Heisenberg conformal vector, of central charge two. It is fixed by \(g\). An integral charge vector \((q_1,q_2)\) has partial momentum energy

\[
\frac{\gamma q_1^2-\beta q_1q_2+\alpha q_2^2}{\det Q}\in\mathbb Z_{(2)}.
\tag{20}
\]

This controls the untwisted sector. It also controls the \(g^2\)-twisted sector, including its canonical subspace \(X_{20}\). Indeed \(g^2\) fixes \(V_{N_-}\) pointwise: its restriction is the square of a lift of inversion, and evenness gives that square the identity; the fixed shift is perpendicular to \(N_-\). Thus the \(g^2\)-twisted module restricts to a weak \(V_{N_-}\)-module. Lattice regularity gives integral current charges, and its \(S\)-oscillator modes are integral. Although individual \(N_-\) currents need not preserve \(X_{20}\), \(L_S(0)\) does commute with \(g\). Its odd-denominator spectrum therefore survives restriction to \((X_{20})_n\).

There is no division by two in this argument. In fact the integer-weight part of \(V_L(g^2)\) is \(X_{20}\oplus X_{22}\); replacing \(X_{20}\) by that whole space would be incorrect.

For the odd twists, the exact twining and twisted characters are

\[
G_h=\frac{\theta_{K,h}}
{\eta(\tau)^{r-t}\eta(2\tau)^{t-s}\eta(4\tau)^s},
\qquad
H_h=D\frac{\theta_{K^*-h}}
{\eta(\tau)^{r-t}\eta(\tau/2)^{t-s}\eta(\tau/4)^s}.
\tag{21}
\]

Poisson summation and the exact \(+1\) EMS \(S\)-normalization give the scalar in (19). It is the lattice twisted-module multiplicity, unchanged by the shift; a shifted top can have more than \(D\) states. Its nonnegative exponent also has a direct lattice proof. Put \(M=L\cap K_{\mathbb Q}^{\perp}\). The map \(1-\nu\) induces an injection

\[
L/(K\oplus M)\hookrightarrow M/(1-\nu)M.
\]

The first group has order \(2^a\), and the second has order \(\det(1-\nu)|_M=2^{t+s}\), so \(a\le t+s\). The leading coefficient in (21) is a positive integer times \(2^{(t+s-a)/2}\). Since it is an actual module dimension, the exponent must be integral; an odd value of \(t+s-a\) would give an irrational coefficient. Thus \(D\) is an integral power of two. These are separate arguments for parity and nonnegativity. The quotient \(H_h/D\) has integral coefficients even when an eta exponent is negative.

The two \(-1\) oscillators in \(S\) have twisted vacuum energy \(1/8\), and their exact insertion is

\[
\operatorname{Tr}_{V_L(g)}L_S(0)q^{L_0-n}
=H_h\left(\frac18
-2\sum_{j\ge1}\sigma_1(j)q^j
+\sum_{j\ge1}\sigma_1(j)q^{j/2}\right).
\tag{22}
\]

This is the same half-integral oscillator calculation as in [the shifted involution proof](lattice-involution.md#twisted-trace-byproduct); the other eigenspaces only change the character factor. Each coefficient belongs to \((D/8)\mathbb Z\). The odd-sector integer grades are precisely \(X_{10}\) and \(X_{30}\), because their first indices are invertible modulo four. Contragredience and self-adjointness of \(L_S(0)\) make their traces equal. Hence their combined grade trace belongs to \((D/4)\mathbb Z\).

If \(D\ge4\), this combined trace is integral. It is also zero if \(\rho_g>n\), since the inverse twist has the same lowest weight. Adding the untwisted and square-twisted contributions and applying the conformal trace identity gives

\[
\frac{\dim W_n}{12}=\operatorname{Tr}_{W_n}L_S(0)
\in\mathbb Z_{(2)}.
\]

Together with (1), this proves

\[
\boxed{B(N_-,N_-)\not\subset2\mathbb Z,\quad
(D\ge4\ \text{or}\ \rho_g>n)
\quad\Longrightarrow\quad12\mid\dim W_n.}
\tag{23}
\]

The hypothesis on \(N_-\) is substantive. A rank-four invariant subspace in the \(\pm i\) eigenspace has central charge four, whose trace identity supplies only the factor two already present in (1) unless an additional even-trace argument is available.

## Small defect for an unshifted standard lift

There is a further restriction in the unshifted content-four branch. Suppose \(g=\widehat\nu\) is a standard lift of actual order four, \(r>0\), and \(B(K,K)\subset4\mathbb Z\). Then

\[
\boxed{D=1\Longrightarrow4\mid n,\qquad D\ne2.}
\]

In particular an odd \(n\) in this branch has \(D\ge4\), so (23) applies whenever \(N_-\) has an odd pairing. The odd-pair condition is not removed by this argument.

First write the discriminant group as

\[
K^*/K\cong(\mathbb Z/2\mathbb Z)^A
\oplus(\mathbb Z/4\mathbb Z)^q.
\]

For every genuine order-four isometry one has

\[
q\le\min(t,s).
\]

To prove this, put \(F=L^{\nu^2}\). Its discriminant group \(A_F=F^*/F\) is elementary two-primary of rank at most \(2s\), and \(\nu\) induces an involution on it. The group \(2(K^*/K)=(2K^*+K)/K\), of dimension \(q\) over \(\mathbb F_2\), injects into \(A_F\) by taking classes modulo \(F\): the kernel is zero because \(F\cap K_{\mathbb Q}=K\). For \(\lambda\in L\), the identity

\[
2\pi_\nu\lambda=(1+\nu)\pi_{\nu^2}\lambda
\]

puts its image inside \(\operatorname{im}(1+\nu:A_F\to A_F)\). Over \(\mathbb F_2\), \((1+\nu)^2=0\), so this image has dimension at most half the rank of \(A_F\), at most \(s\). This proves \(q\le s\).

Also \(2F^*\subset F\), so \(2K^*\subset\pi_\nu F\). The projection quotient \(\pi_\nu F/K\) identifies with a glue subgroup for the primitive orthogonal pair \(K,N_-\subset F\), and injects into \(N_-^*/N_-\). Its elementary two-rank is at most \(t\), proving \(q\le t\).

Now impose content four. The Gram matrix of \(K\) is divisible by four and its discriminant exponent is at most four. Hence \(K^*=(1/4)K\), \(a=2r\), \(q=r\), and \((K,B/4)\) is integral unimodular. It is also even. Indeed the trace map satisfies

\[
(1+\nu+\nu^2+\nu^3)L=4K^*=K.
\]

For \(u=(1+\nu+\nu^2+\nu^3)\lambda\),

\[
\frac{B(u,u)}4
=B(\lambda,\lambda)+2B(\lambda,\nu\lambda)
+B(\lambda,\nu^2\lambda).
\]

The first two terms are even. The last is even because the standard lift has order four rather than eight; this is precisely the no-doubling criterion in [Gemünden–Keller, Corollary 3.4](https://arxiv.org/html/1802.10581v1#S3.SS2). Thus \((K,B/4)\) is even unimodular and \(8\mid r\).

Write \(D=2^u\), \(t=r+x\), and \(s=r+y\). The inequalities just proved give \(x,y\ge0\), and (19) gives \(x+y=2u\). Equation (12) becomes

\[
24n=4r+2u+y.
\]

If \(D=1\), then \(u=x=y=0\), so \(r=6n\); since \(8\mid r\), this forces \(4\mid n\). If \(D=2\), then \(u=1\) and \(0\le y\le2\). Reduction modulo four forces \(y=2\), and then \(r=6n-1\), contradicting \(8\mid r\). This proves the stated small-defect restriction.

The even-unimodular scaling step used the absence of any shift: an inner phase can cancel lift doubling, and the surviving kernel can have index two or four. The argument above therefore does not settle the corresponding shifted small-defect branch.

## Exact remaining obstruction

Let

\[
A=\dim(X_{00})_n,\quad B=\dim(X_{02})_n,\quad
C=\dim(X_{20})_n,\quad F=\dim(X_{22})_n,
\]

and \(E=\dim(X_{10})_n=\dim(X_{30})_n\). Then

\[
d_U=A+B+C+F,\qquad d_W=A+C+2E,
\qquad\dim(U_n)^{k=-1}=B+F.
\]

The exact internal involution congruence gives

\[
d_W\equiv2d_U-3(B+F)\pmod{24}.
\tag{24}
\]

Since \(12\mid d_U\), for odd \(n\) the remaining target is equivalent to

\[
\boxed{4\mid B+F.}
\tag{25}
\]

The general theorem (1) proves that \(B+F\) is even, but does not prove divisibility by four. If the odd twisted grade vanishes, (14) further identifies this obstruction with

\[
\boxed{24\mid d_U.}
\tag{26}
\]

The prime lattice theorem supplies only twelve in general, so (26) cannot be silently substituted into the proof. For genuine order four, \(U\) need not be a lattice VOA; equation (16) was proved only when \(\nu^2=1\).

## Independent review and next step

The `order_four_extension` agent independently derived the isotropic-subgroup tower, the type-one alternative lift, all positivity conditions, the explicit lattice neighbor in (15), and the obstruction (25). It also derived an independent three-cusp modular proof of (1). The `order_four_projection` agent independently checked the cyclic-kernel rank reduction, the mixed oscillator bound, and the minus-one projection argument; its focused reviewer checked the square-sector restriction, the defect normalization, and inverse-sector trace equality. The new bound \(q\le\min(t,s)\) and the unshifted small-defect restriction also passed that independent focused review. These arguments passed review.

The retained gap is mathematical: the content-four case permits large fixed rank, and the canonical square sector is only one of two integer-grade eigenspaces. A further argument controlling (25), possibly using discriminant extremality when the defect in (19) is small, is needed to settle every odd-\(n\) genuine order-four case. No actual counterexample is supplied by these residual numerical possibilities.
