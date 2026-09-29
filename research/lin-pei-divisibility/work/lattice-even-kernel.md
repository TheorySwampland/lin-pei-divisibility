# Even norm in the content-two kernel case

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note treats the remaining content-two case in [the square-current theorem](lattice-square-current.md): every fixed-lattice norm is divisible by four. It classifies the square's fixed-current lattice and gives an exact character criterion in the cases where that lattice has even pairings.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\) odd. Let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order four and type zero, where \(\nu\) has order four and \(h\in K\otimes\mathbb Q\), \(K=L^\nu\). Define

\[
\chi(k)=e^{2\pi iB(h,k)},\qquad K_0=\ker\chi,
\qquad N=L\cap\ker(\nu+1).
\]

Assume

\[
\operatorname{content}(K)=2,
\qquad B(k,k)\in4\mathbb Z\ (k\in K),
\qquad B(K_0,K_0)\subset4\mathbb Z,
\qquad B(N,N)\subset2\mathbb Z.
\tag{1}
\]

Put \(F=L^{\nu^2}\), let \(\psi\) be the scalar by which \(g^2\) acts on lattice states in \(V_F\), and put \(F_0=\ker\psi\). The glue parameter \(e\in\{0,1,2\}\) defined below gives:

| \(e\) | Square phase \(\psi\) | Content of \(F\) | Content of \(F_0\) | Conclusion |
| ---: | --- | ---: | ---: | --- |
| 0 | trivial | 2 | 2 | \(12\mid\dim W_n\iff48\mid P_L(0)\) |
| 1 | trivial | 1 | 1 | \(12\mid\dim W_n\) |
| 1 | nontrivial | 1 | 2 | \(12\mid\dim W_n\iff48\mid P_L(0)\) |
| 2 | nontrivial | 1 | 1 | \(12\mid\dim W_n\) |

Here \(W=V_L^{\operatorname{orb}(g)}\) is the actual canonical extension and \(Z_L=P_L(j)\). Thus \(48\mid P_L(0)\) is sufficient throughout the family (1). In particular every nontrivially orthogonally decomposable seed in this family is covered, by [the decomposable-seed character lemma](lattice-square-parity.md#decomposable-seed).

In both rows with content \(F_0=2\), there is a positive definite **even** unimodular lattice \(J\) such that \(F_0=\sqrt2J\). Its rank is \(R=r+t\), and the parameter \(d=s-R/2\) satisfies \(d\equiv4\pmod8\), hence \(d\ge4\). The eigenvalue multiplicities of \(\nu\) are \((r,t,s,s)\).

## Glue classification

The reviewed [kernel classification](lattice-kernel-jump.md), with [its weakened hypothesis](lattice-square-current.md#divisible-kernel-content), gives \([K:K_0]=2\), \(\delta=2\), and

\[
A_K\cong(\mathbb Z/2)^2\oplus(\mathbb Z/4)^{r-2},
\qquad \det(K_0,B/4)=1.
\tag{2}
\]

Locally at two, \(K=2U\perp4T\), where \(U\) is even unimodular of rank two and \(T\) is even unimodular. The evenness of \(U\) is exactly the all-norms-divisible-by-four condition in (1). The exact fourth-power condition gives the evenness of \(T\), as in the marked kernel proof.

Let \(\Gamma\subset A_K\oplus A_N\) be the graph glue defining \(F\) over \(K\perp N\), and let \(H\subset A_K\) be its projection. Both projections of \(\Gamma\) are injective. The action of \(\nu\) is \(+1\) on \(A_K\) and \(-1\) on \(A_N\). Invariance of the graph therefore makes \(\Gamma\) elementary two-primary, so \(H\subset A_K[2]\).

Since the discriminant group \(A_F=\Gamma^\perp/\Gamma\) has exponent two,

\[
2\Gamma^\perp\subset\Gamma.
\tag{3}
\]

If \(\alpha\in H^\perp\), then \((\alpha,0)\in\Gamma^\perp\). Equation (3) and graph injectivity imply \(2\alpha=0\). Taking annihilators gives

\[
2A_K\subset H\subset A_K[2].
\]

Set

\[
E=H/2A_K\subset A_K[2]/2A_K,
\qquad e=\dim_{\mathbb F_2}E.
\tag{4}
\]

The ambient quotient in (4) has dimension two. Thus \(e=0,1,2\), and \(|\Gamma|=2^{r-2+e}\).

Both projections of \(\Gamma^\perp\) are surjective: a prescribed character on either projected glue subgroup extends to its full nondegenerate discriminant group, allowing the other component to cancel it. Therefore \(2\Gamma^\perp\), itself a subgroup of the graph \(\Gamma\), projects bijectively onto \(2A_K\) and \(2A_N\). It follows that

\[
|2A_N|=|2A_K|=2^{r-2}.
\]

Moreover (3), surjectivity and the exponent-two property of \(\Gamma\) imply that \(A_N\) has exponent at most four. Since \(N\) has even pairings, all its Smith invariants are two or four. Consequently

\[
A_N\cong(\mathbb Z/2)^{t-r+2}\oplus(\mathbb Z/4)^{r-2},
\qquad \det N=2^{t+r-2}.
\tag{5}
\]

The determinant of \(F\) is therefore

\[
\det F=\frac{\det K\det N}{|\Gamma|^2}
=2^{R-2e},\qquad R=r+t.
\tag{6}
\]

Its elementary discriminant means that its Smith invariants are one or two. Hence the alternating pairing induced by its even Gram matrix modulo two has rank \(2e\).

## The square phase

Since \(P=(K_0,B/4)\) is unimodular and \(\chi\) is trivial on \(K_0\),

\[
h=z/4\qquad\text{for some }z\in K_0.
\tag{7}
\]

This equality is global. For \(f\in F\), put \(k=f+\nu f\in K\). The standard-lift square formula gives

\[
\psi(f)=(-1)^{B(k,k)/2}\chi(k)=\chi(k),
\]

because every norm on \(K\) is divisible by four. Equivalently, the standard square acts trivially on \(V_F\), and (7) gives

\[
\boxed{\psi(f)=(-1)^{B(z,f)}.}
\tag{8}
\]

To interpret this intrinsically on the glue, for \(\alpha\in A_K[2]\) choose a representative \(\widetilde\alpha\in K^*\) and define

\[
\ell(\alpha)=\chi(2\widetilde\alpha)\in\{\pm1\}.
\]

This is independent of the representative because \(\chi^2=1\). It is trivial on \(2A_K\), since \(4K^*\subset K_0\) in the marked \(\delta=2\) case. The resulting character on \(A_K[2]/2A_K\) is nontrivial: even pairings give \(k/2\in K^*\) for every \(k\in K\), and a choice with \(\chi(k)=-1\) detects it. Its restriction to \(E\) describes \(\psi\). Thus \(e=0\) gives trivial \(\psi\), \(e=2\) gives nontrivial \(\psi\), and the two alternatives for \(e=1\) are distinguished by this restriction. This definition avoids treating \(\chi\), originally a character of \(K\), as a character of a quotient of \(K^*\) without specifying the doubling map.

By (8), \(\psi\) annihilates the radical of the pairing on \(F/2F\). If it is nontrivial, its kernel is the perpendicular hyperplane to a nonzero vector in the symplectic quotient, so restricting the pairing lowers its rank by two. If it is trivial, the rank is unchanged. Therefore

\[
\operatorname{rank}_{\mathbb F_2}(B_{F_0}\bmod2)
=2e-2\,\mathbf1_{\psi\ne1}.
\tag{9}
\]

Here reduction of the sublattice \(F_0\) maps onto that hyperplane in \(F/2F\); any additional kernel in \(F_0/2F_0\) is radical and does not change the rank.

When (9) is positive, \(F_0\) has an odd pairing and determinant a power of two, hence content one. Integral currents from \(V_{F_0}\subset U=V_L^{\operatorname{orb}(g^2)}\) give \(24\mid\dim U_n\). The [reviewed order-four reduction](lattice-square-current.md#reduction-of-the-remaining-odd-parameter-case) then gives \(12\mid\dim W_n\).

When (9) is zero, either \(e=0\) and \(F_0=F\), or \(e=1\) and \([F:F_0]=2\). Equation (6) gives \(\det F_0=2^R\) in both cases. Since every pairing on \(F_0\) is even, division of its form by two yields an integral unimodular lattice \(J\):

\[
F_0=(J,2C),\qquad \det J=1.
\tag{10}
\]

## Evenness of the scaled lattice

For any actual involution with underlying lattice involution and fixed lattice \(F\), its phase \(\psi\) obeys

\[
\psi(v)=(-1)^{B(v,v)/2}\qquad(v\in2F^*).
\tag{11}
\]

This is the order-two version of the exact standard-lift cancellation formula: write \(v=(1+\nu^2)\lambda\), and use \(B(v,v)/2=B(\lambda,\lambda)+B(\lambda,\nu^2\lambda)\). It applies to the actual automorphism \(g^2\), independently of whether a separately chosen standard lift doubles its order.

If \(e=0\), then \(F=F_0\), \(2F^*=F\), and \(\psi=1\). Equations (10)–(11) say that every norm of \(J\) is even.

Now let \(e=1\) and \(\psi\ne1\). Write, in the common rational space with form \(C\),

\[
F=J+\mathbb Z(u/2),\qquad u\in J\setminus2J,
\qquad C(u,u)\in4\mathbb Z.
\]

The last assertion is the evenness of \(F\) in its original form \(B=2C\). Then

\[
2F^*=J_u:=\{v\in J:C(u,v)\equiv0\pmod2\}.
\]

Since \(J_u\subset F_0\), equation (11) says that \(J_u\) is even in the form \(C\). Thus either \(J\) is even or \(u\) is characteristic in the odd unimodular lattice \(J\).

The second possibility is excluded by the actual shift. The vector \(z\) in (7) belongs to \(K_0\subset F_0=J\), and

\[
C(z,z)=B(z,z)/2\in2\mathbb Z.
\]

But \(\psi(u/2)=-1\), so (8) gives \(C(z,u)\) odd. A characteristic \(u\) would instead give \(C(z,u)\equiv C(z,z)\equiv0\pmod2\). This contradiction proves that \(J\) is even in both cases.

Consequently \(8\mid R\). Let

\[
d=s-R/2,\qquad R+d=12n.
\]

For odd \(n\), \(d\equiv4\pmod8\). Also \(\det F=2^{R-2e}\le2^{2s}\), since the complementary lattice has rank \(2s\) and the same elementary discriminant. Thus \(d\ge-e\), where \(e=0\) or one. It follows that

\[
\boxed{d\ge4.}
\tag{12}
\]

The full \(g^2\)-twisted character has the integral multiplicity

\[
D_2=2^{(2s-(R-2e))/2}=2^{d+e}.
\]

After removing this factor, its shifted-lattice theta and oscillator products have integral coefficients. Therefore its constant coefficient \(c\) is divisible by sixteen.

## Twining in the index-two case

Write \(\theta_M(\tau)=\sum_{v\in M}e^{\pi i\tau C(v,v)}\) for theta series in the form \(C\). When \(e=0\), the square phase is trivial and the exact twining function is

\[
G_2=\theta_J(2\tau)
\frac{\eta(\tau)^{2d}}{\eta(2\tau)^{R+2d}}.
\tag{13}
\]

Since \(J\) is even, its theta series is unchanged by adding one to its argument. The theta identity \(\vartheta_4(2\tau)=\eta(\tau)^2/\eta(2\tau)\) identifies (13) with the signed theta expression for \(J\perp\mathbb Z^d\) used in [the square-parity proof](lattice-square-parity.md#constant-coefficient-reduction).

For \(e=1\), \(J_u\) has index two in the even unimodular lattice \(J\). Besides \(J\), it has one even unimodular neighbor \(J_{\mathrm e}\) and one odd unimodular neighbor \(J_{\mathrm o}\). Explicitly, choose \(v\in J\) with \(C(u,v)\) odd. The two additional extensions adjoin the classes \(u/2\) and \(u/2+v\); their norms differ in parity because \(C(u,u)\in4\mathbb Z\). Each is integral of index two over \(J_u\), and hence unimodular. The even sublattice of \(J_{\mathrm o}\) is \(J_u\).

Use the original form \(B=2C\) for the signed fixed-lattice series,

\[
\theta_{F,\psi}(\tau)=\sum_{f\in F}\psi(f)e^{\pi i\tau B(f,f)}.
\]

The theta series of \(J\), \(J_{\mathrm e}\) and \(J_{\mathrm o}\) use the form \(C\). The outside coset \(F\setminus F_0\) is \(u/2+J\). Splitting it into its two \(J_u\)-cosets gives the exact signed identity

\[
\boxed{
\theta_{F,\psi}(\tau)
=\theta_J(2\tau)-\theta_{J_{\mathrm e}}(2\tau)
+\theta_{J_{\mathrm o}}(2\tau+1).
}
\tag{14}
\]

Indeed the signed theta series of \(J_{\mathrm o}\) is \(2\theta_{J_u}-\theta_{J_{\mathrm o}}\). This accounts for the sign in (14); the last term is not its ordinary unsigned theta series.

Let \(q=e^{2\pi i\tau}\). Multiplying (14) by

\[
\frac{\eta(\tau)^{2d}}{\eta(2\tau)^{R+2d}}
=\frac{\vartheta_4(2\tau)^d}{\eta(2\tau)^{12n}}
\]

gives the square twining character. The difference \(\theta_J(2\tau)-\theta_{J_{\mathrm e}}(2\tau)\) has even coefficients and only even powers of \(q\). Since \(4\mid d\), every odd-power coefficient of \(\vartheta_4(2\tau)^d\) is divisible by eight: expand \((1+2A(q))^d\) modulo eight, or group the Jacobi series by parity. The denominator is \(q^n\) times an integral series in \(q^2\). Because \(n\) is odd, the constant coefficient contributed by this theta difference is therefore divisible by sixteen.

In both cases there is an integral unimodular lattice \(A\) of rank \(12n\), containing \(\mathbb Z^d\) as an orthogonal summand, such that

\[
b:=\operatorname{CT}G_2
\equiv-\operatorname{CT}\frac{\theta_A(2\tau)}{\eta(2\tau)^{12n}}
\pmod{16}.
\tag{15}
\]

For \(e=0\), take \(A=J\perp\mathbb Z^d\), and (15) is an equality. For \(e=1\), take \(A=J_{\mathrm o}\perp\mathbb Z^d\). The minus sign comes from replacing \(q\) by \(-q\) at the odd distinguished degree \(n\).

## Character criterion

The [shadow and constant-coefficient proof](lattice-square-parity.md#shadow-divisibility) applies to every such \(A\): its \(\mathbb Z^d\) summand and (12) force its degree-\(n\) theta-basis coefficient to be divisible by sixteen. Nonleading theta-basis coefficients are even, positive powers of the two scalar character generators have constant coefficients divisible by twenty-four, and those generators agree modulo sixteen. With \(z_L=\operatorname{CT}Z_L\), equation (15) therefore gives

\[
z_L+b\equiv P_L(0)\pmod{16}.
\tag{16}
\]

The actual square orbifold has

\[
\dim U_n=(z_L+b)/2+c,
\qquad16\mid c,
\qquad12\mid\dim U_n.
\]

Thus \(24\mid\dim U_n\) is equivalent to \(z_L+b\equiv0\pmod{16}\). The reviewed odd-sector multiplicity reduction gives \(12\mid\dim W_n\iff24\mid\dim U_n\). Finally every seed lattice has \(24\mid P_L(0)\). These facts and (16) give

\[
\boxed{12\mid\dim W_n\iff48\mid P_L(0)}
\]

in the two content-two rows of the result table. The other rows were proved by currents after (9).

## General sufficient condition

Combining the reviewed order-four results now gives a statement for every type-zero automorphism \(g\) of order four on an even unimodular lattice VOA \(V_L\), without assumptions on its fixed lattice:

\[
\boxed{
48\mid P_L(0)
\quad\Longrightarrow\quad
\frac{12}{\gcd(12,n)}\mid
\dim V_L^{\operatorname{orb}(g)}{}_n.
}
\tag{17}
\]

For odd \(n\), the proof gives the stronger conclusion \(12\mid\dim V_L^{\operatorname{orb}(g)}{}_n\). Here is the exhaustive reduction.

The [normal-form theorem](lattice-normal-form.md) reduces \(g\), by conjugacy, to a fixed shift times a standard lift of a lattice isometry \(\nu\) whose order divides four. The [order-four theorem](lattice-order-four.md) already gives divisibility by six, which proves (17) whenever \(n\) is even. It also gives divisibility by twelve when the underlying \(\nu\) has order at most two.

For odd \(n\) and genuine order-four \(\nu\), surviving kernel content at most two is handled by integral currents in the final orbifold. In every other case, including \(K=0\), the [weakened multiplicity theorem](lattice-square-current.md#reduction-of-the-remaining-odd-parameter-case) gives \(D\ge4\). An odd pairing in the minus-one eigenlattice then proves divisibility by twelve by the reviewed projection theorem.

It remains to take even minus-one pairings. For \(K=0\) or full fixed content four, [the square-parity criterion](lattice-square-parity.md) applies. Full fixed content one is covered by [the content-one kernel criterion](lattice-kernel-one.md); the classification forces its surviving content to be exactly four. At full fixed content two, the existence of a norm \(2\pmod4\) is covered by [the square-current theorem](lattice-square-current.md); if all fixed norms are divisible by four, the present note applies. These exhaust the possibilities, since the exponent-four fixed discriminant forces the nonzero fixed lattice's pairing content to be one, two or four. Every resulting character criterion is implied by \(48\mid P_L(0)\), proving (17).

The [decomposable-seed lemma](lattice-square-parity.md#decomposable-seed) gives \(48\mid P_L(0)\) for every nontrivial orthogonal decomposition of an even unimodular lattice into nonzero factors. Therefore **every type-zero order-four orbifold of a nontrivially orthogonally decomposable even unimodular lattice VOA satisfies Lin–Pei**.

The automorphism may mix the orthogonal factors, and the initial conjugation to normal form may be inner. The argument uses the seed character rather than preservation of its factorization. It does not assert that every indecomposable seed satisfies \(48\mid P_L(0)\), or that all even-\(n\) outputs have dimension divisible by twelve.

## Independent review

The `local_smith` agent and its focused reviewers independently derived the discriminant classification and the exact content table. The supervising arithmetic agent independently checked the graph argument, the square phase, the scaled-lattice evenness and the neighboring-lattice reduction. The fresh `even_kernel_review` agent passed the whole assembled theorem, checked the lift and modular-normalization sources directly, and verified the exhaustive general sufficient condition, including its even-\(n\) versus odd-\(n\) scope and the decomposable-seed corollary. Its separate theta specialist and fresh shadow reviewer also passed. The suggested explicit normalization of \(\theta_{F,\psi}\) was incorporated. No claim that every local row has a positive-definite global type-zero realization is required or made.
