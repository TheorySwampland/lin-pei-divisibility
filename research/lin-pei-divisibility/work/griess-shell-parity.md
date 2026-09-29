# Griess shell parity

## Result

Let \(U\), \(M\) and \(N\) be positive definite even unimodular lattices of rank 24 in an actual polarization

\[
\Upsilon=\frac{U}{\sqrt2},\qquad
M+N=\Upsilon,\qquad
M\cap N=I=2\Upsilon.
\tag{1}
\]

Then the rank-72 lattice \(L=L(M,N,3)\) in Griess's construction satisfies

\[
\boxed{48\mid |L_6|,\qquad 48\mid P_L(0).}
\tag{2}
\]

Here \(X_k=\{x\in X:(x,x)=k\}\), and \(\Theta_L=\Delta^3P_L(j)\). Roots are allowed in all three input lattices. In particular, this extends the [triple-Leech argument](triple-leech-parity.md) to every actual even Niemeier polarization in this construction.

By the [general sufficient condition](lattice-even-kernel.md#general-sufficient-condition), every type-zero order-four automorphism \(g\) of \(V_L\) therefore satisfies

\[
12\mid\dim\bigl(V_L^{\operatorname{orb}(g)}\bigr)_3.
\tag{3}
\]

No existence assertion is made for a prescribed triple of Niemeier types. The proof applies whenever the embeddings in (1) actually exist.

## Construction and source

The construction and its unimodularity are in [Griess, *Rank 72 high minimum norm lattices*, Notation 2.4 and 2.6 and Proposition 2.8](https://arxiv.org/html/0910.2055). Its equivalent tuple description is

\[
L=\left\{(r_1,r_2,r_3)\in\Upsilon^3:
r_i-r_j\in M\text{ for all }i,j,\quad
r_1+r_2+r_3\in N\right\}.
\tag{4}
\]

Indeed choose \(w\in N\) representing the common coset \(r_i+M\). Then \(x_i=r_i-w\in M\), and \(\sum_i x_i\in M\cap N=I\), giving the original presentation \((x_1+w,x_2+w,x_3+w)\).

For completeness, \([M:I]=[N:I]=2^{12}\). The lattice \(L_M=\{(x_1,x_2,x_3)\in M^3:\sum_i x_i\in I\}\) has determinant \(2^{24}\), and adjoining the diagonal copy of \(N\) gives index \(2^{12}\). The cross-pairing is integral because \(\sum_i x_i\in I\subset N\); both summands are even. Thus \(L\) is even unimodular.

The norms in \(\Upsilon\) are integers, and those in \(I=\sqrt2U\) are divisible by four. A vector of \(L\) of norm two cannot have three nonzero coordinates. A zero coordinate forces all coordinates into \(M\); two nonzero coordinates then have total norm at least four, while a single nonzero coordinate belongs to \(I\). Therefore \(L_2\) is empty.

Independent coordinate signs and permutations preserve (4), because \(2\Upsilon\subset M\cap N\). Hence

\[
B_3=(\mathbb Z/2\mathbb Z)^3\rtimes S_3,\qquad |B_3|=48,
\tag{5}
\]

acts on every shell of \(L\).

## Root coset lemma

**Lemma.** If \(Q\) is an even unimodular lattice of rank 24 and \(w\in\frac12Q\), then

\[
8\mid |(w+Q)_2|.
\tag{6}
\]

**Proof.** The assertion is immediate when the shell is empty. Otherwise replace \(w\) by a norm-two representative of its coset. If \(w\in Q\), the shell is the root system of \(Q\), whose size is \(24h_Q\).

Suppose \(w\notin Q\). Since \(Q=Q^*\) and \(2w\in Q\), the lattice

\[
Q^{\mathrm{int}}_w=\{u\in Q:(u,w)\in\mathbb Z\}
\]

has index two in \(Q\). The extension

\[
Q'=Q^{\mathrm{int}}_w+\mathbb Zw
\]

is even and integral: \(w^2=2\), \((w,Q^{\mathrm{int}}_w)\subset\mathbb Z\), and \(2w\in Q^{\mathrm{int}}_w\). It has index two over \(Q^{\mathrm{int}}_w\), so it is unimodular. Every root \(w+u\) of the full coset \(w+Q\) has \((u,w)=-u^2/2\in\mathbb Z\), and hence belongs to \(Q'\).

Let \(R_Q=|Q_2|\), \(R_{Q'}=|Q'_2|\), and let \(D\) be the number of roots \(a\in Q_2\) with \((a,w)\notin\mathbb Z\). Then

\[
|(w+Q)_2|=R_{Q'}-R_Q+D.
\tag{7}
\]

Both root counts on the right are divisible by 24. To control \(D\), choose one root from every pair \(\{a,-a\}\) in \(Q_2\). The Niemeier root moment identity gives

\[
\sum_{\{\pm a\}\subset Q_2}(a,2w)^2
=h_Q(2w)^2=8h_Q.
\tag{8}
\]

The integer \((a,2w)\) is odd exactly for the \(D/2\) pairs counted by \(D\). Reducing (8) modulo four gives \(D/2\equiv0\pmod4\), hence \(8\mid D\). Equation (7) proves (6). \(\square\)

The source inputs \(R_Q=24h_Q\) and \(\sum_{a\in Q_2}(a,y)^2=2h_Qy^2\) are [Borcherds, *The Leech lattice and other lattices*, Lemmas 2.2.2–2.2.5, printed page 17](https://math.berkeley.edu/~reb/papers/thesis/thesis.pdf). They include the rootless case \(h_Q=0\). The moment identity follows from vanishing of the degree-two harmonic theta series, a cusp form of weight 14. In (8) its argument \(2w\) belongs to \(Q\), so no extension of the stated identity is needed.

## Polarization coset consequence

For either \(T=M\) or \(T=N\), every coset \(c\in T/I\) satisfies

\[
8\mid |c_4|.
\tag{9}
\]

If the shell is nonempty, choose \(y\in c_4\) and put \(w=y/\sqrt2\). Then \(w^2=2\), \(2w=\sqrt2y\in U\), and

\[
\frac{y+I}{\sqrt2}=w+U.
\]

Thus (9) is exactly (6), including the trivial coset. This scaling uses \(I=\sqrt2U\); it does not identify \(M\), \(N\) or \(U\) with one another.

Also, for every root \(z\in N_2\),

\[
8\mid |(z+M)_2|,
\tag{10}
\]

because \(2z\in I\subset M\), so the root coset lemma applies with base lattice \(M\).

## Exceptional orbit count

Define the finite ordered-pair counts

\[
\begin{aligned}
C&=\#\{(x,y):x\in M_2,\ y\in M_4,\ x+y\in I\},\\
A&=\#\{(x,z):x\in\Upsilon_1,\ z\in N_4,\ x-z\in M\},\\
B&=\#\{(x,z):x\in\Upsilon_2,\ z\in N_2,\ x-z\in M\},\\
R_N&=|N_2|.
\end{aligned}
\tag{11}
\]

If \(f\) is the number of free \(B_3\)-orbits in \(L_6\), the exact orbit count is

\[
\boxed{|L_6|=48f+6(C+A+B)-8R_N.}
\tag{12}
\]

To prove it, first consider a norm-six tuple with a zero coordinate. All its coordinates lie in \(M\). A single nonzero coordinate would belong to \(I\), which has no norm-six vector. Thus the two nonzero norms are two and four, and the membership condition is exactly the one counted by \(C\). Their six possible ordered positions give precisely \(6C\) tuples. Each such \(B_3\)-orbit has size 24.

For a tuple with no zero coordinate, a nontrivial stabilizer exists exactly when two coordinates agree up to sign. Independent signs allow it to be written as \((x,x,z)\). Membership is equivalent to

\[
z\in N,\qquad x-z\in M,
\]

because \(2x\in I\). The norm equation \(2x^2+z^2=6\), with positive integral coordinate norms and positive even \(z^2\), has only the possibilities \((x^2,z^2)=(1,4)\) and \((2,2)\).

In the first possibility, \(A\) counts four oriented pairs for every pair of sign classes. Every corresponding orbit has size 24, so this sector contributes \(6A\).

In the second possibility, the pairs with \(x=\pm z\) account for \(2R_N\) of the \(B\) pairs. Every remaining pair of sign classes specifies one orbit of size 24, giving \(6(B-2R_N)\) tuples. The all-equal sign-class tuples have orbit size eight, one orbit for each root pair of \(N\), and contribute \(4R_N\). Together these contributions are \(6B-8R_N\).

All other tuples have three nonzero, distinct sign classes, hence trivial stabilizer and orbit size 48. This proves (12) without assuming a free action on the full shell.

## Divisibility of the exceptional contribution

For fixed \(x\in M_2\), the vectors \(y\) counted by \(C\) are precisely \((x+I)_4\). Equation (9) therefore gives \(8\mid C\).

For fixed \(x\in\Upsilon_1\), choose the unique class \(z_0+I\in N/I\) such that \(x-z_0\in M\), using \(\Upsilon=M+N\) and \(M\cap N=I\). Its norm-four shell is exactly the set of \(z\) counted in \(A\). Equation (9) gives \(8\mid A\).

For fixed \(z\in N_2\), equation (10) gives a multiple of eight choices of \(x\) in \(B\). Hence \(8\mid B\). Finally \(R_N=24h_N\), so every term on the right of (12) is divisible by 48. This proves \(48\mid |L_6|\).

Equations (11)–(12) also supply an exact expression in root and glue data before these divisibilities are used. The result does not require enumerating possible polarizations or choosing a Niemeier root system.

## Theta polynomial and order-four application

Write \(a_2=|L_4|\) and \(a_3=|L_6|\). Since \(L_2\) is empty, the rank-72 theta expansion is

\[
P_L(j)=j^3-2160j^2+(a_2+965520)j
+a_3-672a_2-27302400.
\tag{13}
\]

Both 672 and 27302400 are divisible by 48. Thus (13) gives \(P_L(0)\equiv a_3\equiv0\pmod{48}\), proving (2) and then (3).

There is also a concrete order-four lattice isometry in every polarization:

\[
\nu(r_1,r_2,r_3)=(-r_2,r_1,-r_3).
\tag{14}
\]

Its fixed lattice is zero, its minus-one lattice is \(\{(0,0,z):z\in I\}\), and its eigenvalue multiplicities are \(r=0\), \(t=s=24\). Its standard lift has order four: for \(r\in L\),

\[
(r,\nu^2r)=-r_1^2-r_2^2+r_3^2
=r^2-2(r_1^2+r_2^2)\in2\mathbb Z.
\]

The standard-lift power and twisted-weight formulas in [Gemünden–Keller, Theorem 3.3, Corollary 3.4 and Theorem 3.8](https://arxiv.org/html/1802.10581v1) give

\[
\rho=\frac{24}{16}+\frac{3\cdot24}{32}=\frac{15}{4},\qquad
16\rho\equiv0\pmod4.
\]

Thus this lift is an actual type-zero order-four example, and its orbifold obeys (3). The theta-constant conclusion proves the same divisibility for every other type-zero order-four automorphism of this seed through the cited general sufficient condition.

## Independent review

The `griess_orbit_review` agent independently derived the complete exceptional orbit formula and the root coset lemma, then checked the scaling that proves (9), with a second helper independently confirming that scaling. The supervising arithmetic agent independently checked the lemma and all three applications. The fresh `griess_whole_review` agent passed the whole assembled note, reopened the Borcherds and Gemünden–Keller sources, and independently verified (13) by an exact truncated \(E_4\)/\(\Delta\) expansion. Its separate `orbit_audit` reviewer passed the tuple characterization, rootlessness, and every orbit case in the exact formula (12). Final review status: **PASS**.
