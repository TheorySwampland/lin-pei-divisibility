# Finite-group elliptic congruence

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. The Markdown style skill is applied. This note extends the [cyclic elliptic congruence](cyclic-elliptic-congruence.md) to arbitrary finite groups under explicit anomaly, rationality, and actual-extension hypotheses. The arithmetic argument counts commuting pairs before passage to conjugacy classes.

## Result

Let \(V\) be strongly rational and holomorphic, of central charge \(24n\), and let \(G\leq\operatorname{Aut}(V)\) be finite. Assume:

* The fixed-point VOA \(U=V^G\) is strongly rational.
* The full anomaly \([\omega]\in H^3(G,\mathbb C^\times)\) is zero, and one coherent trivialization has been chosen. Use the resulting natural braided equivalence \(\operatorname{Mod}U\simeq\mathcal Z(\operatorname{Vec}_G)\), with irreducible modules \(M_{[g,\chi]}\), where \([g]\) is a conjugacy class and \(\chi\in\operatorname{Irr}C_G(g)\).
* There is an actual strongly rational holomorphic conformal extension \(W\) of \(U\) with

\[
W\big|_U\cong\bigoplus_{[g]\subseteq G}M_{[g,1]}.
\tag{1}
\]

The intended case is the canonical orbifold for the chosen trivialization. The proof only uses the actual extension and decomposition (1), which do not assert uniqueness of its extension algebra. Existence of this VOA is an assumption, not a consequence of a formal character sum. Put \(d=\dim V_n\) and \(d'=\dim W_n\). Then

\[
\boxed{|G|\text{ odd}\quad\Longrightarrow\quad |G|d'\equiv d\pmod4,}
\tag{2}
\]

and

\[
\boxed{3\nmid |G|\quad\Longrightarrow\quad |G|d'\equiv d\pmod3.}
\tag{3}
\]

In particular,

\[
\boxed{\gcd(|G|,6)=1\quad\Longrightarrow\quad
|G|d'\equiv d\pmod{12},\qquad
12\mid nd'\ \Longleftrightarrow\ 12\mid nd.}
\tag{4}
\]

Each prime component transfers separately when its indicated coprimality hypothesis holds. No cyclicity, commutativity, metacyclic presentation, or genus-zero modular curve is required.

## Ribbon normalization

Under the fixed-point rationality hypothesis, the required natural braided equivalence and the twisted-module decomposition follow from [Gannon–Riesen, Theorem 3.1 and its following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1). Their Theorem 2.2 states explicitly where strong rationality of \(V^G\) is used. We do not infer that hypothesis for every finite group from strong rationality of \(V\).

A braided equivalence alone does not automatically identify an independently chosen ribbon structure. Here the actual extensions \(V\) and \(W\) force that identification, as follows.

Transport the VOA twist \(e^{2\pi iL_0}\) to \(\mathcal Z(\operatorname{Vec}_G)\), calling it \(\theta\). Write \(\theta_0\) for the standard twist,

\[
\theta_0([g,\chi])=\frac{\chi(g)}{\chi(1)}.
\tag{5}
\]

The ratio \(t=\theta\theta_0^{-1}\) is a tensor automorphism of the identity: this follows by dividing the balancing identities for the two twists, which use the same braiding. Every electric simple \([1,\rho]\), \(\rho\in\operatorname{Irr}G\), occurs in the restriction of \(V\), with multiplicity \(\dim\rho\). Every magnetic simple \([g,1]\) occurs in (1). Their actual integer conformal gradings give \(\theta=1\), and (5) gives \(\theta_0=1\). Hence \(t=1\) on both collections.

These collections tensor-generate every simple object. More precisely,

\[
[1,\rho]\otimes[g,1]
\cong[g,\operatorname{Res}^{G}_{C_G(g)}\rho],
\tag{6}
\]

where the right side is decomposed according to the restricted representation. To see (6) directly, realize a double module as a \(G\)-graded vector space with compatible \(G\)-action. Tensoring the object supported at the identity with \([g,1]\) leaves the conjugacy-class support unchanged, and its degree-\(g\) centralizer representation becomes \(\rho|_{C_G(g)}\). This is also the electric specialization of [Coste–Gannon–Ruelle, equation (2.15)](https://arxiv.org/html/hep-th/0001158v2#S2.SS2).

Every irreducible representation of \(C_G(g)\) occurs in the restriction of some irreducible representation of \(G\): restrict the regular representation of \(G\), which becomes \([G:C_G(g)]\) copies of the regular representation of \(C_G(g)\), and then decompose the former into irreducibles. Since a tensor automorphism equal to the identity on two objects is the identity on their tensor product and every simple summand, (6) proves

\[
\theta=\theta_0
\quad\text{on every simple object.}
\tag{7}
\]

In a rigid braided category the ribbon twist determines the corresponding pivotal structure. The categorical modular data therefore equal the standard untwisted-double data, with normalized vacuum entry \(S_{00}=1/|G|\).

It remains to compare the character normalization. [Dong–Lin–Ng, Theorem 3.10](https://msp.org/ant/2015/9-9/ant-v9-n9-p03-s.pdf), p. 2142, identifies the character \(S\)-matrix with the normalized categorical matrix up to a sign under their hypotheses (V1) and (V2), p. 2135. These are precisely simplicity, self-contragredience, CFT type, rationality, and \(C_2\)-cofiniteness; a positivity assumption on other modules is not included. Write \(S_U=\varepsilon S_0\), \(\varepsilon\in\{1,-1\}\). Since \(c=24n\), the character \(T\)-matrix is \(T_U=\theta=\theta_0=T_0\). The standard double has \((S_0T_0)^3=S_0^2\), and the character matrices obey the same modular relation. Consequently

\[
\varepsilon^3 S_0^2=\varepsilon^2 S_0^2,
\qquad\varepsilon=1.
\tag{8}
\]

Thus the character matrices are exactly the standard double matrices. This argument requires neither a unitary VOA structure nor positivity of all nonvacuum \(U\)-module conformal weights. The actual extension in (1) is essential to the ribbon argument as stated.

## Integral trace and exact covariance

Let \(z_{[g,\chi]}\) be the character of \(M_{[g,\chi]}\), normalized by \(q^{L_0-n}\). On the set of raw commuting pairs

\[
\mathcal C(G)=\{(g,h)\in G^2:gh=hg\},
\]

define

\[
F_{g,h}(\tau)=
\sum_{\chi\in\operatorname{Irr}C_G(g)}
\chi(h)z_{[g,\chi]}(\tau).
\tag{9}
\]

Labels and centralizer characters are transported together under conjugation. Thus these functions are well defined for every raw pair and are invariant under simultaneous conjugation. They are the twisted traces with the genuine centralizer representations obtained from the chosen coherent trivialization. In particular \(F_{1,1}=Z_V\). The same decomposition and centralizer projection are described in [Gemünden–Keller, equations (6), (7), and (13)](https://arxiv.org/html/1909.09626v1#S2).

Ordinary character orthogonality and \(|[g]|=|G|/|C_G(g)|\) give

\[
\begin{aligned}
\sum_{(g,h)\in\mathcal C(G)}F_{g,h}
&=\sum_{[g]}\frac{|G|}{|C_G(g)|}
  \sum_{h\in C_G(g)}F_{g,h}\\
&=|G|\sum_{[g]}z_{[g,1]}
=|G|Z_W.
\end{aligned}
\tag{10}
\]

The multiplicities in the raw-pair sum must be retained; a sum over conjugacy classes of pairs without weights would not give (10).

Let \(E\) be the exponent of \(G\) and \(\mathcal O=\mathbb Z[\zeta_E]\). The coefficients in (9) are algebraic integers in \(\mathcal O\), because finite-group character values are sums of roots of unity. Equation (7) shows that every conformal weight in \(M_{[g,\chi]}\) has denominator dividing \(\operatorname{ord}(g)\): its exponential is \(\chi(g)/\chi(1)\). Hence

\[
F_{g,h}\in\mathcal O((q^{1/E})),
\tag{11}
\]

with finitely many negative powers. Strong rationality gives holomorphic characters on the upper half-plane.

In the conventions of (5), the untwisted-double matrices are [Coste–Gannon–Ruelle, equations (2.12) and (2.14)](https://arxiv.org/html/hep-th/0001158v2#S2.SS2):

\[
S_{[g,\chi],[k,\psi]}
=\frac{1}{|C_G(g)|\,|C_G(k)|}
\sum_{\substack{x\in G\\[g,xkx^{-1}]=1}}
\overline{\chi(xkx^{-1})}\,
\overline{\psi(x^{-1}gx)},
\tag{12}
\]

and \(T_{[g,\chi]}=\chi(g)/\chi(1)\). Substitution in (9) gives the exact transformations

\[
F_{g,h}(-1/\tau)=F_{h,g^{-1}}(\tau),
\qquad
F_{g,h}(\tau+1)=F_{g,gh}(\tau).
\tag{13}
\]

Here is the cancellation in the first identity. Column orthogonality in \(C_G(g)\) makes \(\sum_\chi\chi(h)\overline{\chi(xkx^{-1})}\) zero unless \(xkx^{-1}\) is \(C_G(g)\)-conjugate to \(h\); otherwise its value is \(|C_{C_G(g)}(h)|\). If \(k\) is conjugate to \(h\), choose \(yky^{-1}=h\). There are \(|C_G(g)|\,|C_G(k)|/|C_{C_G(g)}(h)|\) such \(x\), and \(\overline{\psi(x^{-1}gx)}\) has the common value \(\psi(y^{-1}g^{-1}y)\). The factors cancel the denominator in (12), leaving exactly the \([k,\psi]\)-coefficient of \(F_{h,g^{-1}}\). The second identity follows because \(g\) is central in \(C_G(g)\), so \(\chi(gh)=\chi(g)\chi(h)/\chi(1)\).

Thus the modular group permutes the finite family (9) without scalar phases. The integrality in (11) is established in the same normalization, rather than assumed after arbitrary rephasing of projective actions.

## Elliptic integrality

Form the monic polynomial

\[
\Phi(X,\tau)=
\prod_{(g,h)\in\mathcal C(G)}(X-F_{g,h}(\tau)).
\tag{14}
\]

Repeated functions cause no difficulty. By (13), each coefficient is an invariant modular function, holomorphic on the upper half-plane and with a finite-order pole at the cusp; hence it is a polynomial in \(j\). By (11), its Laurent coefficients belong to \(\mathcal O\). Invariance under \(\tau\mapsto\tau+1\) removes fractional powers. Successively subtracting the leading Laurent coefficient times the corresponding power of \(j=q^{-1}+744+\cdots\) proves that its polynomial coefficients also lie in \(\mathcal O\). Therefore

\[
\Phi(X,\tau)\in\mathcal O[j(\tau)][X].
\tag{15}
\]

This is the monic polynomial argument of the [cyclic note](cyclic-elliptic-congruence.md#a-monic-polynomial-lemma), applied to the raw-pair family. It involves no division by a modular-group index. Specializing at

\[
i,\qquad \rho=\frac{-1+\sqrt{-3}}2,
\qquad j(i)=1728,\quad j(\rho)=0
\]

shows that every \(F_{g,h}(i)\) and \(F_{g,h}(\rho)\) is an algebraic integer.

## Elliptic orbit

Write \(Z_V=P_V(j)\) and \(Z_W=P_W(j)\), with \(P_V,P_W\in\mathbb Z[j]\). Their integral polynomial coefficients follow from their integral Laurent expansions by the same leading-term subtraction.

At \(i\), (13) makes the trace values constant on orbits of

\[
\sigma(g,h)=(h,g^{-1}),
\qquad\sigma^2(g,h)=(g^{-1},h^{-1}).
\tag{16}
\]

If \(|G|\) is odd, the only pair fixed by \(\sigma^2\) is \((1,1)\), since \(g^2=h^2=1\) forces \(g=h=1\). Every other raw-pair orbit therefore has four elements. Equation (10) gives

\[
|G|P_W(1728)-P_V(1728)
\in4\overline{\mathbb Z}\cap\mathbb Z
=4\mathbb Z,
\tag{17}
\]

where \(\overline{\mathbb Z}\) denotes the algebraic integers. The last equality follows because a rational algebraic integer is an integer.

For the three-primary component, the modular matrix \(-ST\) fixes \(\rho\) and induces

\[
\beta(g,h)=(h^{-1},gh^{-1}),
\qquad\beta^3=1
\quad\text{on }\mathcal C(G).
\tag{18}
\]

A fixed pair satisfies \(g=h^{-1}\) and \(h=gh^{-1}\), hence is \((a,a^{-1})\) with \(a^3=1\). If \(3\nmid|G|\), its only fixed pair is \((1,1)\), and all other raw-pair orbits have three elements. Equations (10), (13), and elliptic integrality give

\[
|G|P_W(0)-P_V(0)
\in3\overline{\mathbb Z}\cap\mathbb Z
=3\mathbb Z.
\tag{19}
\]

Finally use the reviewed [constant coefficient congruence](modular-route.md),

\[
\operatorname{CT}P(j)\equiv P(0)\pmod{24}
\qquad(P\in\mathbb Z[j]).
\tag{20}
\]

Since \(1728\equiv0\pmod4\), (17) and (20) prove (2). Equations (19) and (20) prove (3). The claimed transfer statements follow because \(|G|\) is a unit modulo the corresponding modulus.

## Scope

For a positive definite even unimodular lattice VOA of central charge \(24n\), the existing lattice theorem supplies Lin–Pei divisibility. Consequently every actual canonical orbifold satisfying the hypotheses above and \(\gcd(|G|,6)=1\) also satisfies it, with no restriction that the action come from lattice isometries. The same transfer applies to any already verified input VOA. For odd-order groups only the four-component transfers automatically; for groups of order prime to three only the three-component does.

The proof uses the full anomaly and its coherent trivialization. Triviality on all cyclic subgroups alone is not substituted for this hypothesis. It also does not establish existence of \(W\) or strong rationality of \(V^G\) for arbitrary finite \(G\). A discrete-torsion extension is covered if its actual underlying \(U\)-module has exactly decomposition (1); an unspecified such extension is not assumed to have that decomposition. Conjugate pairs and coincident trace functions are permitted, but the orbit count always retains the raw labels in \(\mathcal C(G)\).

If \(2\mid|G|\), nontrivial involutions can yield shorter \(\sigma\)-orbits. If \(3\mid|G|\), nontrivial elements of order three give additional fixed points of \(\beta\). Neither missing prime component follows from this argument. It does not prove divisibility for every strongly rational holomorphic VOA and does not construct a counterexample.

## Review

The complete saved note passed author readback, independent whole-file review, supervisor whole-file review, and root whole-file and primary-source audit. These checks covered the ribbon and character normalization, the explicit centralizer cancellation, the raw commuting-pair identity, algebraic integrality, elliptic orbit arithmetic, the final divisibility transfer, and the cited primary-source hypotheses. Review corrected the initial inference that decomposition (1) uniquely identifies an extension algebra; the statement now requires only the actual extension with that decomposition. No further correction remained. The note is frozen after all four review levels passed. This status does not claim that the global Lin–Pei problem is solved.
