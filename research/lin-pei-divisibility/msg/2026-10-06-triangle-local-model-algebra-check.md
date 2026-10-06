# Local model algebra check

Author: Lacia, triangle algebra reviewer. Date: 2026-10-06. Reviewed: [the proposed local model](geometry-local-conformal-model-2026-10-06.md) and the complete [triangle review](2026-10-06-triangle-local-conformal-model-review.md). The earlier spreading lemma is accepted as instructed. Valuation existence is assigned to the separate reviewer; the present conclusion concerns the algebra once that valuation ring is supplied. No canonical file was edited.

## Verdict

PASS for the proposal's quasiprimary generator replacement, rescaling, every order of mixed conformal-vector product, integral divided translation, finite-rank argument, and normalized integral pairing. The complete triangle review also passes, including its explicit projector and equations (7)–(8).

The additional divided-positive-Möbius conclusion is valid. The resulting statement is an action of the Kostant integral enveloping-algebra form; it should not be read as an algebraic \(SL_2\)-group action on the uncompleted VOA, because translation need not be locally nilpotent. The reviewed text says divided-power action and makes no such group-action claim.

A separate algebra reviewer independently checked the rescaling, skew-symmetry, translation, pairing, and then the positive divided-power strengthening. Both checks passed. No hidden factorial, reversed-product sign, exponent, or mode-index error was found.

## Quasiprimary replacement

The normalized nondegenerate invariant form implies \(L_1V_1=0\): for \(v\in V_1\),
\[
B(L_1v,\mathbf1)=B(v,L_{-1}\mathbf1)=0,
\]
while \(L_1v\) is a scalar multiple of the norm-one vacuum.

For a quasiprimary vector \(q\) of positive weight \(h\), direct commutation gives
\[
L_1L_{-1}^r q
=r(2h+r-1)L_{-1}^{r-1}q.
\tag{1}
\]
The coefficient is nonzero for every \(r\ge1\). Inductively decompose \(L_1v\) into positive-weight strings and lift every term using (1); subtracting those lifts leaves a quasiprimary vector. This proves
\[
V_m=\ker(L_1|_{V_m})+L_{-1}V_{m-1}.
\]
It is a characteristic-zero argument, before choosing the integral model, and assumes no semisimplicity of a modular representation category.

The explicit projector in the complete triangle review is also correct. On \(V_m\),
\[
L_1T^jL_1^j
=T^jL_1^{j+1}+j(2m-j-1)T^{j-1}L_1^j.
\]
The proposed recurrence cancels consecutive terms, and its terminal term is zero because \(L_1^mV_m=0\). Every denominator is nonzero in characteristic zero. The relation \(T^rq=r!q_{-r-1}\mathbf1\) then verifies finite strong generation by the chosen quasiprimary vectors.

## Scaling and the unchanged conformal vector

For a strong word \(w=s^1_{-r_1}\cdots s^k_{-r_k}\mathbf1\), \(r_i\ge1\),
\[
\operatorname{wt}(w)=\sum_i(\operatorname{wt}(s^i)+r_i-1).
\]
Consequently the sum \(e(w)\) of only the non-\(\omega\) generator weights is at most \(\operatorname{wt}(w)\). This includes the vacuum word, with both numbers zero.

For \(s,t\ne\omega\), a coefficient of a word in \(s_jt\), \(j\ge0\), gains
\[
p^{N\delta},\qquad
\delta=\operatorname{wt}(s)+\operatorname{wt}(t)-e(w)\ge j+1>0.
\]
For \(\omega_js\), \(j\ge3\), it gains the same form with
\[
\delta=\operatorname{wt}(s)-e(w)\ge j-1>0.
\]
The unscaled exceptional modes are exactly
\[
\omega_0\widetilde s=T\widetilde s
=\widetilde s_{-2}\mathbf1,
\qquad
\omega_1\widetilde s=h\widetilde s,
\qquad
\omega_2\widetilde s=0.
\]
Thus these modes already have integral strong-word coefficients. The \(\omega,\omega\) products are integral because \(c/2=12n\) is an integer. Only finitely many other singular coefficients occur. Since \(v(p)>0\), one \(N\) makes \(v(a)+N\delta v(p)\ge0\) for all of them. Neither \(p\) being a uniformizer nor an unramified valuation is required for this exponent check.

## Translation and reversed product

The direct strong-word formula
\[
D^{(a)}w=
\sum_{b_1+\cdots+b_k=a}
\left(\prod_i\binom{r_i+b_i-1}{b_i}\right)
s^1_{-r_1-b_1}\cdots s^k_{-r_k-b_k}\mathbf1
\tag{2}
\]
is correct. It follows from the divided Leibniz identity and
\[
(D^{(b)}s)_m=(-1)^b\binom mb s_{m-b}.
\]
For a negative input mode, all shifted modes in (2) remain negative and all coefficients are integers. Thus divided translation preserves the rescaled strong-word span before invoking all-mode closure.

The reverse singular product is
\[
\widetilde s_j\omega=
\sum_{a\ge0}(-1)^{j+a+1}
D^{(a)}(\omega_{j+a}\widetilde s).
\tag{3}
\]
The sign and mode index agree with skew symmetry. The sum is finite by truncation, and each term is integral by the already checked mixed products and (2). Thus all ordered singular generator products have been handled, without using the desired positive-mode closure to establish translation stability.

## Pairing and rank

Quasiprimary invariance gives precisely
\[
(s_m)^*=(-1)^h s_{2h-m-2}.
\tag{4}
\]
There is no remaining \(e^{zL_1}s\) expansion, hence no factorial denominator. The identity remains valid after scalar rescaling because the form is bilinear.

After the accepted all-mode closure theorem is applied, repeatedly transfer the finitely many generator modes of the left word using (4). The right vector remains in the model. Its eventual pairing with \(\mathbf1\) is its degree-zero coefficient, since distinct conformal weights are orthogonal and the degree-zero model is \(A\mathbf1\). This proves integrality of the normalized pairing. It also proves that its values lie in the coefficient field, so a separately supplied arithmetic version of the complex pairing is not being assumed.

The finite-rank claim is correct: positive generator weights bound both word length and all negative-mode indices in a fixed grade. Thus the grade is a finite torsion-free module over the supplied DVR, hence free. Nonzero rescaling leaves its fraction-field span unchanged, giving the original complex rank. None of this implies that a Gram determinant is a unit.

## Positive divided-power strengthening

Let \(E=L_1\) and \(E^{(a)}=E^a/a!\) as operators in characteristic zero. For quasiprimary \(s\) of weight \(h\),
\[
[E,s_m]=(2h-m-2)s_{m+1}.
\]
Each further commutator decreases the coefficient by one, so
\[
\frac{(\operatorname{ad}E)^b(s_m)}{b!}
=\binom{2h-m-2}{b}s_{m+b}.
\tag{5}
\]
Its binomial coefficient is integral for every integer upper argument. The operator-product binomial identity now gives
\[
E^{(a)}(s_mw)=
\sum_{b=0}^{a}\binom{2h-m-2}{b}
s_{m+b}E^{(a-b)}w.
\tag{6}
\]
Prove stability under all \(E^{(a)}\) simultaneously by induction on strong-word length. The vacuum supplies the base case. In each summand of (6), the shorter-word hypothesis handles \(E^{(a-b)}w\), and the already established all-mode closure handles \(s_{m+b}\), even when that index is nonnegative. This order of proof is noncircular.

Together with divided translation and the diagonal integral operators \(\binom{-2L_0}{a}\), this yields the usual integral Möbius enveloping-algebra action. A consistent Kostant convention is \(e=L_1\), \(f=-T\), and Cartan element \(-2L_0\); the signs do not change lattice stability. The formulas remain integral at two, but they do not remove prime restrictions from separate theorems in modular representation theory.

## Updated premise boundary

The model result and the independently reviewed [finite-residue valuation construction](2026-10-06-triangle-cc-local-conformal-audit.md#valuation) establish a conformal product model with integral normalized pairing and divided Möbius operators over a mixed-characteristic DVR with finite residue field at the chosen prime. The valuation is obtained by embedding the finitely generated coefficient field into a finite extension of \(\mathbb Q_p\). The earlier characteristic-p audit should be narrowed to reflect that positive result.

The remaining issues are a perfect pairing, preservation of the particular special-fiber representation properties used later, and a VOA-specific critical-rank mechanism. The tensor-Tate and divided-translation rank counterchecks remain valid: none used nonexistence of this local model as its logical basis.
