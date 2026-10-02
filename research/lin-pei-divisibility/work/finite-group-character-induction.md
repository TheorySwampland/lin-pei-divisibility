# Finite-group character induction

Status: coherent commuting-pair characters and the proved cyclic lattice results imply Lin–Pei for every actual anomaly-free dihedral lattice orbifold with odd prime rotation order. A larger family of odd rotation orders is also covered. Prime-local Burnside induction reduces a general group to a precise subgroup family, but retains every group of prime-power order and does not supply their missing arithmetic. Independent deduction, source, and whole-note review passed.

## Actual dihedral consequence

Let \(L\) be positive definite, even and unimodular of rank \(24n\), and let
\[
G=D_{2m}=\langle a,s\mid a^m=s^2=1,\ sas=a^{-1}\rangle,
\qquad m>1\text{ odd},
\]
act faithfully on \(V_L\). Assume the full anomaly is trivial and the chosen anomaly trivialization gives an actual strongly rational holomorphic orbifold \(W=V_L^{\operatorname{orb}(G)}\). The full nonabelian extension is an existence hypothesis. No existence theorem for an arbitrary nonabelian action is inferred from cyclic existence.

Use this one trivialization and its restrictions for all twisted traces. Let \(Z_m\), \(Z_2\), and \(Z_1\) be the characters of the canonical orbifolds for \(\langle a\rangle\), \(\langle s\rangle\), and the trivial subgroup, respectively. Then
\[
\boxed{Z_W=Z_2+\frac{Z_m-Z_1}{2}.}
\tag{1}
\]
In particular, if \(m=q\) is any odd prime, then
\[
\boxed{\frac{12}{\gcd(12,n)}\mid\dim W_n.}
\tag{2}
\]
For \(q\ge5\), the conclusion strengthens to \(12\mid\dim W_n\) for every \(n\). For \(q=3\), it gives \(4\mid\dim W_n\) always and \(12\mid\dim W_n\) when \(3\nmid n\).

The character formula is the dihedral case of the [Gemünden–Keller metacyclic identity](https://arxiv.org/html/1909.09626v1#S3.SS3). The [metacyclic transfer note](metacyclic-character-transfer.md) fixes the same coherent phase convention. Its prime-to-denominator criterion alone does not cover the two-part here; the extra lattice divisor eight is what permits division by two.

## Character and arithmetic proof

For a subgroup \(H\le G\), write
\[
Z_H=\frac1{|H|}\sum_{\substack{x,y\in H\\xy=yx}}T(x,y),
\tag{3}
\]
where \(T(x,y)\) is the compatible trace on the \(x\)-twisted sector with insertion \(y\). The underlying canonical nonabelian orbifold character formula is [Gemünden–Keller, §2 and equation (44)](https://arxiv.org/html/1909.09626v1#S2). All subgroup sums below use restrictions of this same trace system. A cyclic subgroup has no discrete torsion, since \(H^2(C_r,\mathbb C^\times)=0\), so these restrictions give the usual canonical type-zero cyclic characters.

When \(m\) is odd, every nonidentity rotation has centralizer \(C_m\), while every reflection has centralizer its own subgroup of order two. The commuting-pair set is therefore the union of \(C_m^2\) and the squares of the \(m\) reflection subgroups. The only intersection is the identity pair. Conjugation permutes all reflection subgroups transitively. Thus
\[
\sum_{xy=yx}T(x,y)=mZ_m+2mZ_2-mZ_1,
\]
which proves (1) after division by \(2m\). This proof includes composite odd \(m\).

Put \(d_H=[q^0]Z_H\), so all critical grades are the same \(n\). The lattice theorem gives \(24\mid d_1\). The arbitrary-automorphism normal form and the [shifted lattice involution theorem](lattice-involution.md), with scope recorded in [the normal-form note](lattice-normal-form.md), give \(12\mid d_2\). The [shifted odd-prime lattice theorem](lattice-shift.md) gives
\[
8\mid d_q\quad\text{for every odd prime }q,
\qquad
24\mid d_q\quad\text{if }q\ge5\text{ or }3\nmid n.
\tag{4}
\]
Consequently \((d_q-d_1)/2\) is divisible by four in every case, and by twelve in the stated stronger cases. Taking constant terms in (1) proves (2). The lattice positivity and cyclic extension hypotheses follow from [the canonical factor audit](lattice-mixed-order.md#positivity-for-lattice-input).

There is no order-13 exception for lattice input: (4) supplies divisor 24 directly. The weaker internal order-13 congruence modulo four matters only after leaving the lattice input class, or when using a cyclic tower whose intermediate arithmetic has only been controlled modulo four.

## Composite rotation order

The same proof establishes the following useful sufficient condition:
\[
\boxed{8\mid d_m,\qquad 3\mid nd_m
\quad\Longrightarrow\quad12\mid n\dim W_n.}
\tag{5}
\]
The divisor eight controls the denominator two in (1); its three-part needs only the usual cyclic target because two is a unit modulo three.

In particular, let
\[
m=3^a7^bq,\qquad a,b\ge0,
\]
where \(q=1\) or \(q\) is one odd prime different from three and seven. Then (2) holds provided
\[
\boxed{a\le1\quad\text{or}\quad3\mid n.}
\tag{6}
\]
To obtain \(8\mid d_m\), begin with the lattice orbifold of order \(q\) if \(q>1\), and with the lattice seed if \(q=1\). Its critical dimension is divisible by eight. Apply the [canonical cyclic factor lemma](lattice-mixed-order.md#canonical-cyclic-factor) repeatedly to the remaining factors three and seven. The exact internal congruences \(d'\equiv3d\pmod8\) and \(d'\equiv7d\pmod8\) preserve that divisor. These are actual compatible type-zero intermediate orbifolds; no intermediate VOA is assumed to remain a lattice VOA.

If \(a\le1\), the [cyclic lattice consequence](cyclic-elliptic-congruence.md#lattice-consequence) supplies \(3\mid nd_m\), since \(v_3(m)\le1\). If \(3\mid n\), this condition is automatic. This proves (6). More precise order-\(3^a\) results can be substituted in (5) when their actual hypotheses hold.

For a general odd composite \(m\), the cyclic elliptic theorem supplies a congruence modulo four, which is insufficient by itself to prove \(8\mid d_m\). Division by two in (1) can then lose one required factor. Neither that limitation nor (6) asserts failure of divisibility for other rotation orders.

## Prime-local subgroup reduction

There is also a general induction statement, valid for any finite group with a coherent conjugation-invariant trace system as in (3). It is a reduction of the arithmetic problem, rather than a proof of the remaining cases.

Fix a prime \(p\), let \(R=\mathbb Z_{(p)}\), and let \(\mathcal H_p\) consist of subgroups \(H\le G\) having a normal abelian subgroup \(A\) such that
\[
p\nmid|A|,\qquad A\text{ is generated by at most two elements},
\qquad H/A\text{ is a }p\text{-group}.
\tag{7}
\]
There are coefficients \(c_H\in R\), depending only on \(G\) and \(p\), such that
\[
\boxed{Z_G=\sum_{(H)\subset\mathcal H_p}c_HZ_H.}
\tag{8}
\]
The sum uses one representative of each conjugacy class. If the appearing subgroup sums are actual orbifold characters and every \(d_H\) is divisible by \(p^e\), then so is \(d_G\). Coherent phases are necessary: separately chosen discrete torsion on noncyclic subgroups need not satisfy (8).

Here is a proof using marks of finite \(G\)-sets. For a finite \(G\)-set \(X\), define
\[
\Phi_T(X)=\frac1{|G|}\sum_{xy=yx}
|X^{\langle x,y\rangle}|T(x,y).
\]
Double counting, using conjugation invariance of \(T\), gives
\[
\Phi_T(G/H)=Z_H.
\tag{9}
\]
Therefore a virtual \(G\)-set with mark one at every abelian subgroup generated by at most two elements has the same \(\Phi_T\)-value as a point, namely \(Z_G\).

Write \(O^p(H)\) for the smallest normal subgroup of \(H\) with \(p\)-group quotient. [Dress's idempotent theorem, in Böhme, Theorem 3.4](https://arxiv.org/html/1802.01938#S3.SS1), supplies an idempotent \(e_A\in R\otimes B(G)\) for each conjugacy class of \(p\)-perfect subgroups \(A\), with mark one at \(H\) precisely when \(O^p(H)\) is conjugate to \(A\). Here \(B(G)\) denotes the Burnside ring.

Sum these idempotents over all abelian \(p'\)-subgroups \(A\) generated by at most two elements, including the trivial subgroup. The resulting element \(e\) has mark one exactly on \(\mathcal H_p\). Indeed, a subgroup satisfying (7) has \(O^p(H)=A\), because a \(p'\)-group has no nontrivial \(p\)-group quotient. Conversely, that description of \(O^p(H)\) gives (7). Every two-generated abelian subgroup belongs to \(\mathcal H_p\), by taking its prime-to-\(p\) factor.

The family \(\mathcal H_p\) is closed under taking subgroups: intersect with \(A\) in (7). Expand \(e\) in the transitive basis \([G/H]\). Only subgroups in \(\mathcal H_p\) occur. Otherwise choose a maximal subgroup outside the family with nonzero coefficient. Terms from larger subgroups outside the family have zero coefficient by maximality, and no subgroup inside the family can contain it. Its mark would therefore equal its nonzero coefficient times \(|N_G(H):H|\), contradicting the zero mark of \(e\). This proves the support assertion, and (9) proves (8). It is the finite-group, two-generator case of the mechanism in [Fausk, §6, Theorem 6.3 and Lemma 6.4](https://fausk.com/pub/Filer/ArtinBrauer-April13.2007.pdf).

## Induction limit

The family (7) includes every \(p\)-group, by taking \(A=1\). A universal identity of the form (8), valid for arbitrary conjugation-invariant commuting-pair functions, cannot reduce the sum to proper subgroups for a nontrivial \(p\)-group: if it used only proper \(H\), its mark at the trivial subgroup would be
\[
\sum_{H<G}c_H|G:H|\in pR,
\]
and could not equal one. This obstruction already occurs at the identity pair; it is independent of the more difficult twisted sectors.

Likewise, cyclic subgroups cannot universally detect all commuting-pair functions. In \(C_p\times C_p\), a pair of independent elements lies in no cyclic subgroup. A trace function supported on such pairs vanishes on all cyclic restrictions, while its full sum need not vanish. This is an obstruction to an identity for arbitrary conjugation-invariant pair functions, not an assertion that such a formal function is an actual VOA trace system.

At \(p=2\), every odd dihedral group in (1) already belongs to \(\mathcal H_2\). Thus the Burnside theorem does not remove its denominator problem. The actual progress in (2) comes from the stronger lattice divisor (4), rather than subgroup induction alone.
