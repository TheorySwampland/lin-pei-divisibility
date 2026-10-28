# Order-three residue transfer

For an actual type-zero order-three orbifold at central charge \(24n\), let \(D=\dim W_n\), let \(u\) be the dimension of either nontrivial \(g\)-eigenspace in \(W_n\), and let \(D'=\dim(W^{\operatorname{orb}(g)})_n\). Under the standard cyclic orbifold hypotheses specified below,

\[
D'\equiv3D-8u\pmod{24}.
\tag{1}
\]

Thus the dyadic part of Lin–Pei is preserved without an additional group hypothesis. The ternary part at the new endpoint is precisely \(3\mid nu\). Two general conditions on actual automorphisms force \(3\mid u\): a centralizer commutator condition, and a transitive normalizer action on a larger elementary abelian \(3\)-group. Combined with the separately established integral-current trace identity, the formula also proves preservation for the current-defined inner automorphisms specified below.

These are author derivations from established cyclic orbifold theory and the two-cusp modular function calculation below. They have not received a separate independent review. No formal character is claimed to be a VOA.

## Orbifold hypothesis

Let \(W\) be a strongly rational holomorphic complex VOA of CFT type and central charge \(24n>0\). Let \(g\in\operatorname{Aut}(W)\) have order three and type zero. Assume the standard positivity hypothesis for the fixed-point VOA \(W^{\langle g\rangle}\): every irreducible module other than its vacuum module has strictly positive lowest conformal weight. In this cyclic setting it is enough to assume that the two nontrivial twisted \(W\)-modules have positive lowest weight, since the nonvacuum untwisted eigenspaces already have positive integral weight.

Theorem 5.1 of [van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3](https://arxiv.org/html/1507.08142) gives the regularity of the fixed-point VOA. Their Theorems 5.13 and 5.16 give labels \(M_{i,j}\), \(i,j\in\mathbb F_3\), with

\[
M_{i,j}\boxtimes M_{k,l}=M_{i+k,j+l},
\qquad
h_{i,j}\equiv ij/3\pmod1,
\qquad
M_{i,j}'\cong M_{-i,-j},
\tag{2}
\]

and an actual strongly rational holomorphic CFT-type extension

\[
W'=
W^{\operatorname{orb}(g)}
=M_{0,0}\oplus M_{1,0}\oplus M_{2,0}.
\tag{3}
\]

The proof below only uses the actual trace functions, the phase-free covariance in (4), and the actual decomposition (3). Consequently it also applies if these facts and the CFT endpoint have been established separately under weaker hypotheses. The standard positivity theorem above is a sufficient realization hypothesis, not an assumption of unitarity. No fixed-point theorem for an arbitrary noncyclic group is used.

Define

\[
F_{a,b}(\tau)=
\sum_{j\in\mathbb F_3}\zeta^{bj}\chi_{M_{a,j}}(\tau),
\qquad \zeta=e^{2\pi i/3}.
\]

Then \(F_{0,b}\) is the ordinary trace of \(g^b\) on \(W\), and \(F_{a,0}\) is the character of the actual \(g^a\)-twisted module. The \(S,T\) matrices in the cited theorem give

\[
F_{a,b}(-1/\tau)=F_{b,-a}(\tau),
\qquad
F_{a,b}(\tau+1)=F_{a,b+a}(\tau).
\tag{4}
\]

Here \(24\mid c\) removes the central-charge character. Type zero removes the cyclic anomaly. These two hypotheses are essential to the phase-free formula used here.

## Integral two-cusp lemma

Set

\[
t(\tau)=
\left(\frac{\eta(\tau)}{\eta(3\tau)}\right)^{12}
=q^{-1}\prod_{m\ge1}
\left(\frac{1-q^m}{1-q^{3m}}\right)^{12}.
\tag{5}
\]

The function \(t\) is a Hauptmodul for \(\Gamma_0(3)\), with its only pole at \(\infty\), its only zero at \(0\), and no zero or pole in the upper half-plane. There are exactly these two cusp classes. These facts, including the displayed eta product, are recorded in [van Ekeren–Möller–Scheithauer, arXiv:1704.00478v3, Section 4.1, after Lemma 4.7](https://arxiv.org/html/1704.00478).

The eta transformation gives

\[
t(-1/\tau)=\frac{729}{t(\tau/3)}.
\tag{6}
\]

Suppose \(f\) is a weight-zero modular function for \(\Gamma_0(3)\), holomorphic on the upper half-plane, whose expansions at both cusps are integral:

\[
f(\tau)\in\mathbb Z((q)),
\qquad
f(-1/\tau)\in\mathbb Z((q^{1/3})).
\tag{7}
\]

Then there is a finite expansion

\[
f=a_0+\sum_{k\ge1}a_k t^k
+\sum_{k\ge1}b_k(729/t)^k,
\qquad a_0,a_k,b_k\in\mathbb Z.
\tag{8}
\]

To prove this, first use the genus-zero description and the absence of interior poles: \(f\) is a Laurent polynomial in \(t\). Its principal part at \(\infty\) determines the coefficients of positive powers of \(t\) by triangular subtraction, since \(t=q^{-1}+O(1)\) has integral expansion. These coefficients are integers. At the other cusp, \(729/t\) has expansion \(t(\tau/3)\), with leading coefficient one; the same subtraction gives integral coefficients for the remaining pole there. The remainder is a constant, integral at either cusp. The subtractions at one cusp introduce no pole at the other.

For every \(k\ge1\),

\[
[q^0]t^k\in12\mathbb Z.
\tag{9}
\]

Indeed, logarithmic differentiation of (5) gives

\[
q\frac{d}{dq}\log t=-1+12H(q),
\]

where

\[
H(q)=\sum_{m\ge1}
\left(
\frac{3m q^{3m}}{1-q^{3m}}
-\frac{m q^m}{1-q^m}
\right)\in q\mathbb Z[[q]].
\]

The constant coefficient of \(q(d/dq)t^k\) vanishes. Dividing the resulting exact equality by \(k\) gives

\[
[q^0]t^k=12[q^0](H t^k).
\]

Negative powers of \(t\) have zero constant coefficient. Equations (6), (8) and (9) consequently prove

\[
[q^0]f(\tau)
\equiv
[q^0]f(-1/\tau)
\pmod{12}.
\tag{10}
\]

The constant coefficient on the right is taken in the local variable \(q^{1/3}\); this is the same exponent-zero coefficient. The modulus 12 is sharp for the general class (7), since \(f=t\) has cusp constants \(-12\) and \(0\). This sharpness statement is only about modular functions.

## Actual critical dimension

The normalized invariant bilinear form on \(W\) is preserved by every automorphism. Its restriction to \(W_n\) pairs the \(\zeta\)- and \(\zeta^2\)-eigenspaces nondegenerately. Therefore

\[
u=\dim W_n(\zeta)=\dim W_n(\zeta^2),
\qquad
\dim W_n^g=D-2u.
\tag{11}
\]

The same argument in each degree gives integral coefficients for the twining trace

\[
f=F_{0,1}=F_{0,2};
\qquad
[q^0]f=D-3u.
\tag{12}
\]

Equation (4) shows that \(f\) is modular for \(\Gamma_0(3)\): this group sends the pair \((0,1)\) to \((0,1)\) or \((0,-1)\) modulo three, and the corresponding trace functions agree. It is holomorphic on the upper half-plane and has only cusp poles. At the other cusp,

\[
f(-1/\tau)=F_{1,0}(\tau)
\]

is the character of an actual twisted module. Type zero gives exponents in \(\frac13\mathbb Z\), and its coefficients are nonnegative integers. Thus (7) applies.

Put

\[
v=[q^0]F_{1,0}
=\dim W(g)_n.
\]

Contragredience in (2) gives \(\dim W(g^2)_n=v\). For nonzero \(i\), the equality \(h_{i,j}\equiv ij/3\) means that a vector of integral weight can occur only in \(M_{i,0}\). Thus the critical coefficient of the full twisted character is exactly the critical dimension selected by the actual orbifold. The two-cusp lemma gives

\[
v\equiv D-3u\pmod{12}.
\tag{13}
\]

Taking degree \(n\) in (3) yields the exact equality

\[
D'=D-2u+2v.
\tag{14}
\]

Substitution of (13) proves (1).

Equivalently, the same conclusion uses only the actual fixed subspace:

\[
D'+D\equiv4\dim W_n^g\pmod{24}.
\]

In particular,

\[
D'\equiv3D\pmod4,\qquad D'\equiv u\pmod3.
\tag{15}
\]

Hence, without first assuming Lin–Pei for the base, the exact criterion is

\[
12\mid nD'
\quad\Longleftrightarrow\quad
4\mid nD
\ \text{ and }\
3\mid nu.
\tag{16}
\]

If the base satisfies \(12\mid nD\), every order-three step with \(3\mid n\) preserves Lin–Pei. When \(3\nmid n\), preservation is equivalent to \(3\mid u\). No estimate on the twisted lowest weight beyond the stated realization hypothesis enters the residue calculation.

## Centralizer commutator criterion

Let \(H\le C_{\operatorname{Aut}(W)}(g)\) be an actual subgroup containing \(g\). It need not be finite. Suppose

\[
g\in[H,H].
\tag{17}
\]

The space \(W_n(\zeta)\) is an honest finite-dimensional \(H\)-representation. Its determinant is a one-dimensional character of \(H\), so it is trivial on \([H,H]\). Since \(g\) acts there as the scalar \(\zeta\),

\[
1=\det(g|_{W_n(\zeta)})=\zeta^u.
\]

Therefore \(3\mid u\). Together with (1), this proves

\[
D'\equiv3D\pmod{24}.
\tag{18}
\]

In particular, an actual order-three orbifold satisfying (17) preserves Lin–Pei whenever its base satisfies Lin–Pei.

A convenient sufficient condition is the existence of two actual automorphisms \(a,b\) centralizing \(g\) such that \([a,b]=g\) or \(g^2\). More generally a product of such commutators suffices. No orbifold by \(H\), no lift of \(H\) to the new endpoint, and no anomaly calculation for \(H\) are needed: the representation used in the proof is the ordinary action on the original \(W_n\).

### Extraspecial strengthening

If \(W\) carries an actual action of an exponent-three extraspecial group of order \(3^{1+2r}\), and \(g\) generates its center, then

\[
3^r\mid u.
\tag{19}
\]

One can prove this directly. Choose commuting generators \(x_1,\ldots,x_r\) and \(y_1,\ldots,y_r\), of order three, with \([x_i,y_j]=g^{\delta_{ij}}\). On \(W_n(\zeta)\), the commuting \(x_i\) diagonalize simultaneously. Each \(y_j\) shifts the \(j\)-th eigenvalue by a nontrivial third root of unity. All \(3^r\) simultaneous eigenspaces consequently have the same dimension. This argument uses actual linear automorphisms, not projective actions on a twisted sector.

## Larger normalizer criterion

There is a different condition which can apply even when the centralizer in the displayed finite acting group is abelian.

Suppose an actual elementary abelian group

\[
A\cong(\mathbb Z/3\mathbb Z)^r,\qquad r\ge2,
\]

acts on \(W\), contains \(g\), and its normalizer in \(\operatorname{Aut}(W)\) acts transitively on \(\widehat A\setminus\{1\}\). Decompose

\[
W_n=\bigoplus_{\chi\in\widehat A}(W_n)_\chi.
\]

Normalizer conjugation identifies the nontrivial character spaces, so they all have one dimension \(m\). Exactly \(3^{r-1}\) characters satisfy \(\chi(g)=\zeta\). Therefore

\[
u=3^{r-1}m.
\tag{20}
\]

This implies \(3\mid u\), the residue (18), and Lin–Pei preservation. For \(r\ge3\), it also gives \(9\mid u\). A sufficient normalizer action is multiplication by \(\mathbb F_{3^r}^{\times}\) on \(A\cong(\mathbb F_{3^r},+)\), or a group containing \(\operatorname{SL}_r(\mathbb F_3)\) in its action on \(A\).

The transitive hypothesis can be weakened. For every normalizer orbit \(\mathcal O\subseteq\widehat A\), define

\[
r_{\mathcal O}(g)=
\#\{\chi\in\mathcal O:\chi(g)=\zeta\}.
\]

If each \(r_{\mathcal O}(g)\) is divisible by three, then

\[
u=\sum_{\mathcal O}m_{\mathcal O}r_{\mathcal O}(g)
\]

is divisible by three for the actual multiplicities \(m_{\mathcal O}\). Thus this is a finite orbit condition on an acting automorphism group, independent of the critical dimension and of the twisted character.

The normalizer of the cyclic subgroup alone supplies much less. Its quotient by the centralizer embeds in \(\operatorname{Aut}(C_3)\cong C_2\), so its action on the two nontrivial eigenspaces only interchanges them. Their equal dimension was already supplied by contragredience. A larger normalizer condition such as (20), or a condition on the centralizer representation such as (17), is needed for the argument above.

## Inner automorphism from an integral current

This corollary uses the established identity in [the integral-current branch](ternary-fusion-integrality.md#a-finite-integral-current-operation), equations (3)–(8). Let \(h\in W_1\) have semisimple integral \(h_0\)-spectrum, write

\[
\kappa(h,h)=2M,\qquad M\in\mathbb Z,
\qquad g=\exp(2\pi i h_0/3),
\tag{21}
\]

and suppose \(g\) has order three and satisfies the actual type-zero orbifold hypotheses above. Integrality of \(M\), and the actual Li transport used here, are supported by [Krauel–Mason, arXiv:1103.0994v1, Theorems 2–3 and Proposition 2.1](https://arxiv.org/html/1103.0994v1).

On the transported twisted module the conformal operator is

\[
L_0^{\mathrm{tw}}=L_0\pm h_0/3+M/9.
\]

Thus \(9\rho(W(g))\equiv M\pmod3\), so type zero implies \(3\mid M\). The sign convention for the twisting automorphism does not affect this conclusion.

Put

\[
T_h=\operatorname{Tr}_{W_n}\binom{h_0}{2},\qquad
\Sigma_n=\sum_{s=1}^n\sigma_1(s)\dim W_{n-s}.
\]

The cited integral-current identity is

\[
T_h+2M\Sigma_n=\frac{MD}{12}\in\mathbb Z.
\tag{22}
\]

Charge pairing under the invariant bilinear form gives equal multiplicities at charges \(\ell\) and \(-\ell\). Their contribution to \(T_h\) is \(\ell^2\) times that common multiplicity. Their contribution to \(u\) is the common multiplicity if \(3\nmid\ell\), and zero otherwise. Hence

\[
u\equiv T_h\pmod3.
\tag{23}
\]

Assume the base obeys Lin–Pei. If \(3\nmid n\), then \(3\mid D\). Since \(3\mid M\) as well, the integer \(MD/12\) in (22) is divisible by three. Both terms involving \(M\) are therefore divisible by three, so (22)–(23) give \(3\mid u\). If \(3\mid n\), the ternary condition at the new endpoint is automatic. Equation (16) proves that every actual orbifold in the current-defined scope (21) preserves Lin–Pei.

This conclusion does not require the centralizer or normalizer hypotheses. It uses the precise integral current and its actual transported twisted sector; it does not assume that an arbitrary finite-order automorphism has a presentation of the form (21).

## Remaining obstruction

An order-three counterexample obtained from a base satisfying Lin–Pei must have \(3\nmid n\) and \(u\not\equiv0\pmod3\). Consequently \(g\) must survive in the abelianization of its full centralizer, no acting elementary abelian extension with the stated orbit condition can contain \(g\), and \(g\) cannot have the integral-current presentation (21). These are necessary escape conditions, not a construction of such an endpoint.

The calculation retains the full central charge and the actual twisted grading; it does not pass to a doubled theory or replace an extension by a formal modular invariant. The unresolved datum is now the residue of an ordinary automorphism eigenspace in the original critical degree. The two symmetry criteria give broad actual preservation theorems, but they do not establish that all admissible order-three automorphisms satisfy them.
