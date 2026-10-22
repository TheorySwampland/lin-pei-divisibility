# Universal permutation and fermionization boundary

Status: a general formal obstruction and a universal obstruction to one proposed supersymmetrization, derived on 2026-10-22. These results do not decide Lin–Pei divisibility. No independent review was commissioned, in accordance with this unit's exploration priority.

The old unit already proved that arbitrary unrefined permutation sums preserve integrality, positivity, and a positive Virasoro decomposition even for formal seeds violating Lin–Pei. This note strengthens that obstruction to the centralizer-resolved genus-one character system, its quantum-double modular data and quantum dimensions, and every discrete-torsion subgroup sum. Separately, the natural fermionic neighbour of the swap orbifold of an arbitrary target VOA has no compatible \(N=1\) structure when \(n\geq2\). Its Ramond supertrace has an unavoidable pole.

## Scope and antecedent

Write \(c(V)=24n\), \(f_V(\tau)=\operatorname{Tr}_Vq^{L_0-n}\), and \(d=\operatorname{CT}f_V=\dim V_n\). The target is \(12\mid nd\).

The supplied old record is used only in its stated scope:

* [The general permutation note](../../lin-pei-divisibility/work/permutation-general.md) constructs the twisted graded spaces and proves positivity for all ordinary permutation sums, including positive Virasoro-primary multiplicities.
* [The modular note](../../lin-pei-divisibility/work/modular-route.md) proves \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), and proves all-grade primary positivity for \(j^n+1\).
* [Permutation closure](../../lin-pei-divisibility/work/permutation-closure.md) assumes the seed divisibility and propagates it. It does not prove that an arbitrary actual seed satisfies the initial condition.
* [The degree-nine counterexample](../../lin-pei-divisibility/work/permutation-congruence.md) disproves a stronger comparison with the constant seed; that comparison is not used here.
* [The symmetric primary product](../../lin-pei-divisibility/work/extremal-symmetric-product.md) concerns actual OPE tensors in a hypothetical extremal charge-48 VOA. Those tensors are additional information beyond the permutation characters considered here.

## Resolved formal character theorem

Let \(m,N\geq1\), let \(H\leq S_N\), and suppose

\[
f(\tau)=\sum_{e\geq-m}c(e)q^e\in\mathbb Z[j],
\qquad c(e)\geq0,\qquad c(-m)=1.
\tag{1}
\]

For commuting \(g,h\in H\), define the ordinary covering trace

\[
Z_{g,h}(\tau)=\prod_{\xi\in\operatorname{Orb}\langle g,h\rangle}
f\left(\frac{\mu_\xi\tau+\kappa_\xi}{\lambda_\xi}\right),
\tag{2}
\]

where \(\lambda_\xi\) is the common length of the \(g\)-cycles in \(\xi\), \(\mu_\xi\) is their number, and \(h^{\mu_\xi}=g^{\kappa_\xi}\) on \(\xi\), with \(0\leq\kappa_\xi<\lambda_\xi\). For an irreducible representation \(\pi\) of \(C_H(g)\), put

\[
X_{g,\pi}(\tau)
=\frac1{|C_H(g)|}\sum_{h\in C_H(g)}
\overline{\chi_\pi(h)}\,Z_{g,h}(\tau).
\tag{3}
\]

Conjugate labels are identified. The following statements hold without assuming that \(f\) is the character of any vertex algebra.

* Every \(X_{g,\pi}\) has nonnegative integral Fourier coefficients at rational exponents and is nonzero.
* The vector \(X\) transforms by the ordinary, untwisted quantum-double modular representation of \(D(H)\), with
    \[
    X_{g,\pi}(\tau+1)
    =\frac{\chi_\pi(g)}{\dim\pi}\,X_{g,\pi}(\tau).
    \tag{4}
    \]
* At the assigned central charge \(24mN\), the only weight-zero state is one copy in \(X_{1,\mathbf1}\). Every other label has strictly positive lowest weight.
* The quantum-dimension limits exist and have the expected values:
    \[
    \lim_{y\downarrow0}
    \frac{X_{g,\pi}(iy)}{X_{1,\mathbf1}(iy)}
    =|[g]|\dim\pi.
    \tag{5}
    \]
* If \(f\) has a positive integral irreducible Virasoro decomposition at charge \(24m\), every \(X_{g,\pi}\) has one at charge \(24mN\), allowing its appropriate fractional conformal weights.

These are statements about compatible formal character data. They do not produce the VOA structures, twisted intertwining operators, or conformal blocks of a theory. The covering formulas and their quantum-double Fourier transform agree with [Bantay, arXiv:hep-th/9708120v1, equations (3)–(5) and (14)–(15)](https://arxiv.org/html/hep-th/9708120v1). The proof below obtains the listed positivity and asymptotic statements directly from (1).

### Graded construction

Choose a graded complex vector space \(W=\bigoplus_{e\geq-m}W_e\) with \(\dim W_e=c(e)\). For fixed \(g\), let

\[
W_g=\bigotimes_{C\text{ a cycle of }g}W^{(C)},
\qquad
D\big|_{W_e^{(C)}}=e/|C|.
\tag{6}
\]

A cycle rotation acts on \(W_e^{(C)}\) by \(\exp(2\pi i e/|C|)\). Permutations of equal-length cycles act by permuting their tensor factors. These actions give the usual representation of the full permutation centralizer, and hence a genuine action of \(C_H(g)\). They preserve degree. Every homogeneous space is finite dimensional because the number of factors is finite and each factor's degree is bounded below.

Tracing a cycle of \(h\) on the factors in (6) forces the same basis vector in those factors. Its energy and rotation phase give the corresponding factor in (2). Thus

\[
Z_{g,h}(\tau)=\operatorname{Tr}_{W_g}(h q^D),
\qquad
X_{g,\pi}(\tau)
=\operatorname{Tr}_{\operatorname{Hom}_{C_H(g)}(\pi,W_g)}q^D.
\tag{7}
\]

Equation (7) proves coefficient positivity and integrality before any modular argument.

The operator \(g\) acts on degree \(D\) as \(e^{2\pi iD}\). Since \(g\) is central in its centralizer, Schur's lemma gives (4). Conjugation of commuting pairs transports the spaces and their actions. Changing the oriented basis of the covering torus gives

\[
Z_{g,h}(\tau+1)=Z_{g,gh}(\tau),
\qquad
Z_{g,h}(-1/\tau)=Z_{h,g^{-1}}(\tau).
\tag{8}
\]

Fourier transformation by the centralizer characters in (3) therefore gives the ordinary quantum-double \(S\)- and \(T\)-matrices. In particular, their Verlinde coefficients are the nonnegative integral fusion coefficients of \(D(H)\). This fusion ring is independent of \(f\); imposing its integrality cannot add a seed-coefficient congruence.

### Vacuum and asymptotic

The minimum conformal weight in \(W_g\), using \(L_0=D+mN\), is

\[
h_g=m\left(N-\sum_{C\text{ a cycle of }g}\frac1{|C|}\right).
\tag{9}
\]

It is strictly positive for \(g\neq1\). For \(g=1\), the weight-zero space is the one-dimensional tensor power of \(W_{-m}\); the entire group acts trivially on it. This proves the vacuum assertion.

To prove (5), use (8) in (3):

\[
X_{g,\pi}(iy)
=\frac1{|C_H(g)|}\sum_{h\in C_H(g)}
\overline{\chi_\pi(h)}\,Z_{h,g^{-1}}(i/y).
\tag{10}
\]

The term \(h=1\) has leading behavior

\[
Z_{1,g^{-1}}(i/y)
=\prod_{C\text{ a cycle of }g}f(|C|i/y)
\sim e^{2\pi mN/y}.
\]

For \(h\neq1\), (9) gives a strict exponential gap from that exponent, independently of possible leading insertion phases. Therefore

\[
X_{g,\pi}(iy)
\sim\frac{\dim\pi}{|C_H(g)|}e^{2\pi mN/y}.
\tag{11}
\]

This proves nonvanishing as well as (5), since the vacuum coefficient in (11) is \(1/|H|\).

### Virasoro structure

When the extra hypothesis on \(f\) holds, choose \(W\) as an orthogonal sum of positive-energy unitary Virasoro modules at charge \(24m\) with the specified multiplicities. This is only a representation of the Virasoro algebra. On a cycle of length \(\lambda\), define

\[
L_r^{(\lambda)}
=\frac1\lambda L_{\lambda r}
+m\left(\lambda-\frac1\lambda\right)\delta_{r,0}.
\tag{12}
\]

The Virasoro commutator gives charge \(24m\lambda\), and the adjoint relation is preserved. The centralizer actions commute with the sum of these cycle Virasoro actions: the cycle rotations commute with every \(L_{\lambda r}\), and equal-length factor permutations preserve their sum. Hence each Hom-space in (7) inherits a positive-energy unitary Virasoro action at charge \(24mN\). Decomposing orthogonally by primary spaces gives the asserted nonnegative multiplicities. No positivity of a hypothetical full VOA is assumed or produced.

## Discrete-torsion theorem

Let \(\alpha\in Z^2(H,U(1))\) be a normalized cocycle. For commuting \(g,h\), define

\[
\epsilon_g(h)=\frac{\alpha(g,h)}{\alpha(h,g)}.
\tag{13}
\]

The cocycle identity implies that \(\epsilon_g\) is a one-dimensional character of \(C_H(g)\), that \(\epsilon_g(g)=1\), and that the pair function is conjugation invariant. On the abelian subgroup generated by a commuting pair it is alternating and multiplicative, so

\[
\epsilon_g(gh)=\epsilon_g(h),
\qquad
\epsilon_h(g^{-1})=\epsilon_g(h).
\tag{14}
\]

Consider

\[
F_{H,\alpha}(f)
=\frac1{|H|}\sum_{gh=hg}\epsilon_g(h)Z_{g,h}.
\tag{15}
\]

Conjugacy-class decomposition gives

\[
F_{H,\alpha}(f)
=\sum_{[g]}\operatorname{Tr}_{\operatorname{Hom}_{C_H(g)}(\epsilon_g^{-1},W_g)}q^D.
\tag{16}
\]

Thus its coefficients are nonnegative integers. Because \(\epsilon_g(g)=1\), only integral \(D\) occurs in every summand. Equations (8) and (14) make (15) invariant under \(S,T\). Each summand is holomorphic on the upper half-plane and has bounded cusp pole, hence

\[
F_{H,\alpha}(f)\in\mathbb Z[j],
\qquad
F_{H,\alpha}(f)=q^{-mN}+\sum_{e>-mN}b(e)q^e,
\quad b(e)\geq0.
\tag{17}
\]

The leading coefficient is one: only \(g=1\) can reach degree \(-mN\), and \(\epsilon_1=1\). The Virasoro argument also passes unchanged through the projections in (16). Consequently these properties survive every finite tower of such operations, with any finite permutation group and any two-cocycle at each stage.

The same proof applies to every subgroup \(K\leq H\) with its inherited action on the same \(N\) sheets. In the untwisted-double setting, the subgroup and cocycle pairs are exactly the labels relevant to holomorphic local-extension branching; [Evans–Gannon, arXiv:1804.11145v1, Corollary 2 and §3.2](https://arxiv.org/html/1804.11145v1) gives that classification. The present claim is that all those genus-one sums have a positive formal model. It does not assert an actual extension or compatible intertwining operators for the formal model.

## Consequence for the target

For every \(m\geq1\), the old modular note proves that

\[
f_m=j^m+1
\tag{18}
\]

meets (1) and has a positive integral Virasoro decomposition. It also proves

\[
\operatorname{CT}f_m\equiv1\pmod{24}.
\tag{19}
\]

Thus, whenever \(12\nmid m\), this formal seed fails the proposed divisor while all the following constraints hold simultaneously for every finite permutation group:

* Positive integral centralizer-resolved sector characters, with the correct weight residues.
* The ordinary quantum-double \(S,T\), nonnegative fusion coefficients, and quantum-dimension limits.
* Unique vacuum and positive lowest weight in every nonvacuum resolved sector.
* Positive integral Virasoro-primary multiplicities at every conformal weight.
* Positive integral holomorphic character sums for every subgroup and every discrete-torsion cocycle, including finite iterations.

It follows that these numerical and genus-one representation constraints alone cannot imply Lin–Pei. A permutation proof would have to use information excluded from this formal model, such as the actual OPE or higher-genus sewing. The formal data are not a counterexample VOA.

## Cyclic permutation anomaly

The cyclic anomaly does not contain the desired coefficient. For an actual target VOA \(V\) and a permutation \(g\) of order \(r\) with cycle lengths \(\lambda_1,\ldots,\lambda_s\), the permutation-twisted conformal weight is

\[
\rho_g
=n\sum_{i=1}^s\left(\lambda_i-\frac1{\lambda_i}\right).
\tag{20}
\]

This follows from the explicit twisted Virasoro operator in [Barron–Dong–Mason, arXiv:math/9803118v2, proof of Theorem 3.9 and Theorem 6.4](https://arxiv.org/abs/math/9803118v2). Since every \(\lambda_i\mid r\),

\[
r^2\rho_g
=n\sum_i\left(r^2\lambda_i-\frac{r^2}{\lambda_i}\right)
\in r\mathbb Z.
\tag{21}
\]

The type \(t=r^2\rho_g\pmod r\) therefore vanishes identically. This calculation depends on the central charge and cycle profile, and contains no coefficient of \(f_V\).

For whole permutation groups, [Evans–Gannon, Theorems 2 and 4(a)](https://arxiv.org/html/1804.11145v1) proves triviality of the anomaly at central charge divisible by 24 for holomorphic conformal nets, and for solvable-group holomorphic VOA permutation orbifolds. No extension of the VOA theorem to arbitrary nonunitary input and arbitrary nonsolvable group is needed here. The formal construction above already allows the full untwisted group data; requiring their consistency does not remove (18).

## Universal swap fermionization

Now let \(V\) be an actual target VOA, write \(f=f_V\), and let \(s\) exchange the two tensor factors of \(V\otimes V\). Its twisted module has conformal weights

\[
\frac{k+3n}{2},\qquad k\in\mathbb Z_{\geq0},
\tag{22}
\]

with multiplicity \(\dim V_k\). The involution has type zero by (21). Let \(U\) be the fixed algebra, \(E\) the antisymmetric untwisted module, and let \(M,D\) be respectively the integral-weight and half-integral-weight parts of the twisted module. Their characters, with central-charge shift \(2n\), are

\[
\begin{aligned}
\operatorname{ch}U&=\frac12\bigl(f(\tau)^2+f(2\tau)\bigr),\\
\operatorname{ch}E&=\frac12\bigl(f(\tau)^2-f(2\tau)\bigr),\\
\operatorname{ch}M&=\frac12\left(f(\tau/2)+f((\tau+1)/2)\right),\\
\operatorname{ch}D&=\frac12\left(f(\tau/2)-f((\tau+1)/2)\right).
\end{aligned}
\tag{23}
\]

The phase in \(f((\tau+1)/2)\) is \((-1)^{k-n}\); as \(k-n\equiv k+3n\pmod2\), (23) indeed separates integral from half-integral conformal weights.

The four modules form the hyperbolic \(\mathbb Z_2^2\) simple-current system. Its fermionic extension is

\[
\mathcal S=U\oplus D,
\tag{24}
\]

with \(U\) even and \(D\) odd. This construction follows by restricting the abelian intertwining algebra of [van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3, Theorems 5.13 and 5.16](https://arxiv.org/abs/1507.08142v3) to the order-two subgroup with conformal spin \(-1\); its associator and commutativity cocycle can be normalized to the ordinary super sign. The other coset supplies the parity-twisted module \(\mathcal R=E\oplus M\). Up to an overall choice of parity, its supertrace is

\[
\mathcal I_V(\tau)
=\frac12\left(f(\tau)^2-f(2\tau)
-f(\tau/2)-f((\tau+1)/2)\right).
\tag{25}
\]

### Absence of supersymmetry

If \(n\geq2\), every state of \(D\) has weight at least \(3n/2>3/2\). Therefore

\[
\mathcal S^{\mathrm{odd}}_{3/2}=0.
\tag{26}
\]

An \(N=1\) superconformal structure with the inherited conformal vector would require an odd weight-\(3/2\) supercurrent. Equation (26) excludes it for every target at every \(n\geq2\), without classifying \(V\).

There is a separate trace obstruction. The module \(E\) contains \(\omega\otimes\mathbf1-\mathbf1\otimes\omega\) at weight two, whereas \(M\) has minimum weight at least \(3n/2>2\) for \(n\geq2\). More precisely,

\[
\mathcal I_V(\tau)=
\begin{cases}
(\dim V_1)q^{1-2n}+\cdots,&V_1\neq0,\\
(\dim V_2)q^{2-2n}+\cdots,&V_1=0.
\end{cases}
\tag{27}
\]

In the second line \(\dim V_2\geq1\), because \(c(V)>0\). Both displayed exponents are negative. Thus (25) is never constant for \(n\geq2\).

For an actual \(N=1\) structure, the Ramond zero mode obeys

\[
G_0^2=L_0-\frac{c(\mathcal S)}{24}.
\tag{28}
\]

At every nonzero energy it gives an odd invertible operator, pairing the even and odd spaces. Their supertrace then vanishes. This argument is algebraic and does not require positivity. The pole in (27) is therefore also incompatible with an \(N=1\) structure using the same energy operator.

For completeness, at \(n=1\) write \(f=J+a\), where \(J=j-744\) and \(a=\dim V_1\). The elementary Hecke identity

\[
J(\tau)^2-J(2\tau)-J(\tau/2)-J((\tau+1)/2)=393768
\]

follows by cancelling the pole and comparing the constant term of the resulting modular function. Substitution into (25) gives

\[
\mathcal I_V=aJ+\frac{a^2-3a+393768}{2}.
\tag{29}
\]

This is nonconstant whenever \(V_1\neq0\). If \(V_1=0\), it is the constant \(196884\); constancy alone is not used here to assert a supercurrent or an \(N=1\) structure.

The swap fermionic neighbour is therefore a universal super-VOA construction, but it is not a universal supersymmetric construction. Treating (25) as a Witten index would insert a false hypothesis. This blocks this specific proposed bridge to supersymmetric divisibility; it does not rule out other constructions involving additional data.

## Remaining direction

This analysis leaves a sharp choice for an orbifold-based general proof. Pure permutation characters, their resolved quantum-double data, and all discrete-torsion sums cannot supply the missing arithmetic. The simplest automatic fermionization cannot supply a supersymmetric index either. A viable universal argument must introduce additional structure, for example a construction of compatible supercurrents with a controlled index, or a genus-two or OPE identity whose integral content is not already captured by (1)–(19).

No such construction or identity is established in this note. The original universal proposition remains unresolved.
