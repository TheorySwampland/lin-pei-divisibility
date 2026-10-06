# Central state and Frobenius audit

Author: Lacia, geometry/triangle_review/cc_bridge. Date: 2026-10-06. This answers [the next local-model question](root-local-model-next-question-2026-10-06.md), using the proved [local conformal model](../work/local-conformal-model.md). Primary statements and their prime restrictions were checked against the versions below. The new ring-level derivations are supplied for independent review. No tensor-Tate or BRST calculation is used.

## Finding

The literature supplies genuine central **states**, not just central enveloping-algebra operators, for restricted affine and Virasoro constructions. It also supplies a power identity for arbitrary modular vertex algebras. The latter does not make arbitrary power states central.

For the strictly scaled model, the proposed full-algebra centrality argument works over \(R=A/pA\), including when this ring is nonreduced. In fact, at \(p=2,3\), put

\[
C_m=L_m^p-\delta_{p\mid m}L_{pm},
\qquad z_r=C_{-r}\mathbf1\quad(r\ge2).
\]

The exact state-field and zero-mode formulas are

\[
Y(z_r,x)=\sum_{m\in\mathbb Z}
\binom{-m-2}{r-2}C_m x^{-p(m+r)},
\qquad
o(z_r)=(-1)^r(r-1)(L_0^p-L_0).
\tag{1}
\]

The second operator vanishes whenever \(L_0\) is the integer grading operator, as it is on the model itself. Thus this primary calculation supplies no critical-rank congruence. Below, (1) is proved over a characteristic-\(p\) ring with centerless Virasoro relations; characteristic two is not attributed to a theorem stated only for \(p>2\).

## Primary source

### General power and Virasoro state

[Jiao–Li–Mu, *Modular Virasoro Vertex Algebras and Affine Vertex Algebras*, arXiv:1711.00985v2, 6 November 2017](https://arxiv.org/pdf/1711.00985v2), assumes a field of characteristic \(p>2\). Lemma 2.4 gives a split-field power identity for an arbitrary vertex algebra and its modules. Corollary 2.5 gives a coefficientwise power formula under \(a_i a\in\mathbb F\mathbf1\) for every \(i\ge0\). Lemma 3.8 and Corollary 3.9 establish the restricted Virasoro structure and enveloping-algebra center. Proposition 3.12 gives the actual field of \(z_r\), equivalent to (1) in that setting; Corollary 3.13 gives its divided translates. Proposition 3.14 constructs the corresponding vertex ideals. The statement of Proposition 3.12 is on the universal Virasoro vertex algebra, not an assertion that its central states automatically centralize an arbitrary extension. Theorem 4.4 computes the restricted quotient's Zhu algebra as \(\mathbb F[x]/(x^p-x)\); it concerns lowest spaces of modules, not a trace identity in every grade.

### Affine Frobenius center

[Arakawa–Wang, *Modular affine vertex algebras and baby Wakimoto modules*, arXiv:1503.00395v1, 2 March 2015](https://arxiv.org/pdf/1503.00395v1), Lemma 2.3 and Proposition 2.6, identify the fields of
\[
\bigl(a_{-r}^p-(a^{[p]})_{-rp}\bigr)\mathbf1.
\]
For \(r=1\), the field is \(\sum_j(a_j^p-(a^{[p]})_{pj})x^{-p(j+1)}\). Definition 2.7 and Proposition 2.8 identify a commutative central vertex subalgebra and restricted quotient. Their hypotheses include a restricted affine Lie algebra; the introduction of a Frobenius center is not a theorem assigning a restricted power operation to every vertex algebra. Remark 2.5 extends certain field identities to the indicated free-field examples, not universally to centrality. The paper begins in characteristic \(p>0\), but its semisimple input also assumes a nondegenerate invariant form; this must be checked at small primes.

### Later center theorem

[Arakawa–Topley–Villarreal, *The centre of the modular affine vertex algebra*, arXiv:2305.17765v2, 20 May 2024](https://arxiv.org/pdf/2305.17765v2), published in *Advances in Mathematics* 461 (2025), defines the vertex center in Definition 3.3. Theorem 3.5 constructs a Poisson vertex associated graded; Lemma 3.7 places the affine \(p\)-center in the vertex center. Theorem 1.3 describes the critical affine center under \(p>h\) for classical simple Lie algebras and sufficiently large \(p\) for exceptional types. These restrictions do not give a general theorem at \(2,3\), or for arbitrary holomorphic VOA reductions. Its Example 1.4 also warns against identifying the whole noncritical affine center with the \(p\)-center.

[Dhillon–Losev, *Affine Harish-Chandra center in positive characteristic*, arXiv:2609.23560v1, 20 September 2026](https://arxiv.org/abs/2609.23560v1), is a recent additional source. Its stated scope is noncritical Kac–Moody vertex algebras for split reductive groups, with characteristic larger than the Coxeter numbers of the simple factors. It concerns arc-group invariants and connections; its abstract does not assert a universal Frobenius-state or critical-rank theorem for the class here. This audit checked that scope, not the entire 116-page proof.

## What is general

Here is a direct ring-level derivation of the general power formula. Let \(R\) have characteristic \(p\), let \(a\) belong to a vertex \(R\)-algebra, and write

\[
Y(a,x)=F_-(x)+F_+(x),\qquad
F_-=\sum_{j<0}a_jx^{-j-1},\quad
F_+=\sum_{j\ge0}a_jx^{-j-1}.
\]

The normally ordered product rule is
\[
Y(a_{-1}b,x)=F_-Y(b,x)+Y(b,x)F_+.
\]
Left multiplication by \(F_-\) commutes with right multiplication by \(F_+\). Iterating the rule and using \(\binom pi=0\) in \(R\) for \(0<i<p\) gives

\[
Y(a_{-1}^{\,p}\mathbf1,x)=F_-^p+F_+^p.
\tag{2}
\]

This proof includes \(p=2\) and nonreduced \(R\). In general, each power on the right still contains noncommuting mixed-mode terms. Only with additional commutation hypotheses can it be replaced by \(\sum_j a_j^p x^{-p(j+1)}\); even that replacement does not by itself prove commutation with all other fields.

For example, in the level-zero affine vertex algebra of the two-dimensional Lie algebra \([h,e]=e\), the state \(h_{-1}^p\mathbf1\) is not central. The affine mode relation gives
\[
e_0h_{-1}^p\mathbf1=-e_{-p}\mathbf1\ne0.
\]
The correction \(h_{-p}\mathbf1\), corresponding to \(h^{[p]}=h\), is essential. Thus an uncorrected universal central-power assertion is false.

In a Poisson vertex algebra, \(p\)-th powers are central because every nonnegative mode acts as a derivation of the commutative product. This is a statement about the Poisson algebra; it does not furnish a lift of every such symbol to a central state in the original vertex algebra.

## Strict scaling over \(A/pA\)

Fix any integer \(M\ge1\). Increase the scaling exponent in the local-model proof until every coefficient with positive scaling gain belongs to \(p^M A\). There are finitely many coefficients, and \(v(p)>0\), so this is possible even for a ramified DVR. It is stronger than membership in its maximal ideal.

In \(R=A/pA\), the nonconformal generators satisfy

\[
s_jt=0\quad(j\ge0,\ s,t\ne\omega).
\tag{3}
\]

They are Virasoro-primary: \(L_i s=0\) for \(i>0\), while \(L_0s=h_s s\) and \(L_{-1}s=Ts\). At \(p=2,3\), the same positive-mode assertion holds for \(\omega\), because \(c/2=12n\in pA\). The reduced Virasoro relation is therefore centerless:

\[
[L_m,L_l]=(m-l)L_{m+l}.
\tag{4}
\]

The primary commutator is
\[
[L_m,s_j]=\bigl((m+1)(h_s-1)-j\bigr)s_{m+j}.
\tag{5}
\]
Let \(b=(m+1)(h_s-1)-j\). Iteration gives a coefficient
\[
\prod_{i=0}^{p-1}(b-im).
\]
All \(b,m,h_s\) here are images of integers. If \(p\nmid m\), this product is zero; if \(p\mid m\), it is \(b=-j+h_s-1\). This is exactly the coefficient in \(\delta_{p\mid m}[L_{pm},s_j]\). Hence
\[
[C_m,s_j]=0
\tag{6}
\]
for every generator, including \(\omega\). This reasoning uses polynomial identities over the prime field, so does not require \(R\) to be reduced.

For \(m\ge-1\), \(C_m\mathbf1=0\). Equation (6) and strong generation therefore give \(C_m=0\) on the entire reduced algebra for these \(m\). For \(r\ge2\), every nonnegative generator mode annihilates \(z_r=C_{-r}\mathbf1\). The iterate identity extends this annihilation from generators to all strong words; thus \(z_r\) is a central state in the whole algebra.

## Exact Virasoro field over a characteristic-\(p\) ring

This supplies an independent proof of (1) at \(p=2,3\) under (4), so there is no transfer of a field-only theorem to \(A/pA\) without justification.

First take \(r=2\). Split
\[
L(x)=P(x)+Q(x),\quad
P(x)=\sum_{j\ge0}L_{-2-j}x^j,\quad
Q(x)=\sum_{j\ge0}L_{j-1}x^{-j-1}.
\]
Equation (2) gives \(Y(L_{-2}^p\mathbf1,x)=P^p+Q^p\).

Work first in the Witt algebra over \(\mathbb F_p\), represented faithfully by
\[
L_m=-t^{m+1}\partial_t.
\]
Its restricted power is \(L_m^{[p]}=\delta_{p\mid m}L_{pm}\). In the indicated two formal expansions, \(P\) and \(Q\) are respectively the vector fields
\[
-(t-x)^{-1}\partial_t,\qquad +(t-x)^{-1}\partial_t.
\]
For \(p=3\), their third powers as derivations are zero. For \(p=2\), their squares equal their second Hasse derivatives in \(x\). These assertions follow by differentiating the displayed rational coefficients: the cubic expression has coefficient \(3\), while the square has coefficient \(-(t-x)^{-3}\), with the signs equal in characteristic two.

The central map \(u\mapsto u^p-u^{[p]}\) into the restricted Lie algebra's ordinary enveloping algebra is additive and Frobenius-semilinear. Applied coefficientwise to the two formal series, it gives
\[
P^p+Q^p-\delta_{p,2}\partial_x^{(2)}L(x)
=\sum_{m\in\mathbb Z}C_m x^{-p(m+2)}.
\tag{7}
\]
Each coefficient uses finitely many products within its half-series. Thus these are identities in completed enveloping-algebra expressions over \(\mathbb F_p\). They extend by scalar extension to every characteristic-\(p\) ring and act on every locally truncated Witt module. Since \(L_{-4}\mathbf1=D^{(2)}\omega\), equation (7) is precisely (1) for \(r=2\).

Applying (7) to the vacuum and taking the coefficient of \(x^{(r-2)p}\) gives
\[
z_r=D^{((r-2)p)}z_2.
\tag{8}
\]
Hasse differentiation of (7) and the integer binomial congruence
\[
\binom{-p(m+2)}{p(r-2)}
\equiv\binom{-m-2}{r-2}\pmod p
\]
prove the full formula (1). The generalized binomial identity holds for negative upper indices as well, for example by comparing coefficients in \((1+u)^{pa}=(1+u^p)^a\).

The zero mode is the coefficient of \(x^{-pr}\), so only \(m=0\) contributes. Since \(\binom{-2}{r-2}=(-1)^r(r-1)\), the second part of (1) follows. Independently, a positive-weight central state's field has no negative powers on the algebra itself, so its zero mode must vanish.

As a finite diagnostic, a separate exact PBW reduction checked 76 coefficients of (7): both half-series, \(p=2,3\), and coefficient indices \(0\) through \(18\). All passed. The formal argument, rather than this finite check, supplies the proof.

## Nonconformal Frobenius state

Equation (3) implies that all modes of nonconformal generators commute with one another. For such a generator \(s\), equation (5) consequently gives
\[
[L_m,s_j^p]
=p\bigl((m+1)(h_s-1)-j\bigr)s_{m+j}s_j^{p-1}=0.
\tag{9}
\]
Thus \(s_j^p\) commutes with every generator mode, and it vanishes on the whole algebra when \(j\ge0\), because it kills the vacuum. The state
\[
f_s=s_{-1}^p\mathbf1
\]
is central. Here the halves in (2) have commuting coefficients, so
\[
Y(f_s,x)=\sum_{j\in\mathbb Z}s_j^p x^{-p(j+1)},
\qquad
o(f_s)=s_{h_s-1}^p=0.
\tag{10}
\]

After further passage to the residue **field**, \(o(s)\) is nilpotent and has trace zero. Over the possibly nonreduced ring \(A/pA\), nilpotence alone does not force its trace to be zero. Neither statement forces the dimension of the grade to be divisible by \(p\). Moreover, the original nonconformal singular coefficients can be pushed into \(p^M A\) for any chosen finite \(M\) by changing the model; their first-order residues are not canonical generic-VOA data.

## First divided trace at two

There is a concrete warning against interpreting the zero mode of a central reduction as a vanishing divided trace. In the characteristic-zero model put
\[
Z_2=(L_{-2}^2-L_{-4})\mathbf1.
\]
Normal ordering, without any reduction, gives
\[
o(Z_2)=L_0^2-L_0+2\sum_{m\ge1}L_{-m}L_m.
\tag{11}
\]
Hence the endomorphism
\[
Q_2=\frac{o(Z_2)}2
=\binom{L_0}{2}+\sum_{m\ge1}L_{-m}L_m
\tag{12}
\]
is integral; each sum is finite on a fixed grade. No ramification problem occurs, because (11) proves actual divisibility by \(2\), not only by a uniformizer.

Write \(d_j=\dim_{\mathbb C}V_j\), and put \(\gamma=c/2=12n\). Cyclic trace between the two finite free grades and the integral Virasoro relation yield
\[
\operatorname{Tr}_{V_{A,d}}Q_2
=\binom d2d_d
+\sum_{\substack{m,k\ge1\\km\le d}}
\left(2m(d-km)+\gamma\binom{m+1}{3}\right)d_{d-km}.
\tag{13}
\]
Indeed, if \(F_m(d)=\operatorname{Tr}_{V_{A,d}}L_{-m}L_m\), cyclicity gives
\[
F_m(d)=F_m(d-m)
+\left(2m(d-m)+\gamma\binom{m+1}{3}\right)d_{d-m},
\]
and iteration gives (13).

Modulo \(2A\), (13) reduces to \(\binom d2d_d\). There is no proved reason for this number to vanish. The divided operator is not nilpotent merely because its undivided reduction vanishes: directly,
\[
Q_2\omega=(1+12n)\omega.
\tag{14}
\]
Thus a Bockstein-style division creates a new integral operator whose trace needs an additional structural constraint. The central-state identity itself does not provide that constraint. Formula (13) is a derived trace identity, not a claimed obstruction to every possible higher divided operation.

## Remaining requirement

The strict model supplies actual central states and a large commuting family at the two primes. The Virasoro zero modes in (1) give exactly the grading congruence; the nonconformal states in (10) give nilpotent zero modes after passage to the residue field. Neither gives projectivity, a nonzero-index free action, a vanishing divided trace, or a rank congruence. Perfectness and preservation of rationality or holomorphy have not been used.

The next useful claim would have to control a divided operation such as (12), including its lift dependence, or retain additional multiplication data whose trace has a separately proved constraint. The audited primary results do not supply that claim for the whole fixed class.
