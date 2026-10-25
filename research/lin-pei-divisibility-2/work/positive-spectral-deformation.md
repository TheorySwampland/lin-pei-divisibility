# Positive spectral deformation

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `0049917`. This note gives an exact obstruction to forcing the selected arithmetic from the presently established spectral and genus-one character properties alone. Starting with any supplied actual paired base, an explicit formal deformation preserves its modular representation, integral spectral polynomial, positive ordinary coefficients, and nonnegative Virasoro-primary multiplicities for the entire pairing tower. It can nevertheless retain a nonzero critical residue. The deformation is not a VOA or module construction and is not a counterexample to Lin–Pei. Its purpose is to identify the additional use of actual products or endpoint control that remains necessary.

## Actual starting point

Let \(U\) be a strongly rational CFT-type conformal base of central charge \(24n\) inside an eligible holomorphic host, with specified ribbon equivalence

\[
\operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}.
\tag{1}
\]

Put \(s=|\operatorname{Irr}(\mathcal C)|\), and let \(X(\tau)\) be its actual \(s\times s\) paired character matrix. The [spectral theorem](paired-character-spectral-integrality.md) gives

\[
X(\gamma\tau)=\rho(\gamma)X(\tau)\rho(\gamma)^{-1},
\qquad
\det(t-X)\in\mathbb Z[j,t].
\tag{2}
\]

The actual pairing endpoint for \(\pi\in S_k\) over \(U^{\otimes k}\) has character

\[
P_\pi(j)=\operatorname{Tr}(P_\pi X^{\otimes k})
=\prod_{c\text{ cycle of }\pi}P_{|c|}(j),
\qquad P_r(j)=\operatorname{Tr}X^r.
\tag{3}
\]

These endpoints are supplied by the author completion theorem in its recorded scope. Each \(P_\pi\) is monic of degree \(nk\), has nonnegative integral Fourier coefficients, and has one leading vacuum coefficient. The diagonal modules appearing in \(\operatorname{Tr}X\) have integral nonnegative lowest weights \(h_a\); all but the vacuum have positive lowest weight because they occur in an actual CFT-type pairing endpoint.

Let \(H=V_{E_8}^{\otimes3}\). The lattice-character formula and \(\Theta_{E_8}=E_4\), as used in the inherited [Jacobi construction](../../lin-pei-divisibility/work/permutation-closure.md), give

\[
c(H)=24,\qquad
Z_H=\frac{E_4^3}{\eta^{24}}=j.
\tag{4}
\]

Choose a positive integer \(M\), put \(N=n+M\), and impose

\[
N\ge\max_a h_a,
\qquad 24M-1\ge s.
\tag{5}
\]

The integer \(M\) may be taken arbitrarily large and divisible by twelve. The actual stabilized base \(U\otimes H^{\otimes M}\) then has the same module category and character matrix \(j^M X\), and remains inside an actual holomorphic host. This stabilization is only the starting point for the formal test below; it is not proposed as a way to change the unknown host through a retained factor.

## Formal matrix and its exact scope

Define

\[
\boxed{\widetilde X(\tau)=j(\tau)^M X(\tau)+I_s.}
\tag{6}
\]

After the addition of \(I_s\), the entries are formal candidate character functions, not the characters of modules of the original or stabilized VOA. The following properties are nevertheless exact.

* The modular representation and all categorical label, fusion, and twist data are unchanged. The scalar \(j^M\) is invariant, and \(I_s\) commutes with every \(\rho(\gamma)\).
* The Fourier coefficients of every entry remain nonnegative integers, with the same allowed exponent congruence. The diagonal labels have twist one, so a constant term is allowed there.
* The new constants occur at conformal weight \(N>0\), relative to central charge \(24N\). They change no weight-zero space or vacuum multiplicity. By (5), they do not change the lowest weight of any diagonal entry either.
* The entries remain holomorphic on the upper half-plane, with finite cusp poles and the same finite modular image.
* High-temperature character ratios are unchanged: the common factor \(j^M\) dominates the added constants. Thus the positive categorical dimension data remain compatible with the formal characters.
* The matrix has an integral spectral polynomial, by the same integral-minor and conjugation argument as in (2). Thus all the established Frobenius/Witt congruences hold for its power traces.

The resulting power traces have the explicit expansion

\[
\widetilde P_r(j)
:=\operatorname{Tr}(\widetilde X^r)
=\sum_{\ell=0}^{r}\binom r\ell j^{M\ell}P_\ell(j),
\qquad P_0=s.
\tag{7}
\]

Every term is an integral polynomial. For \(r\ge1\), the leading term has degree \(Nr\) and coefficient one. For every tensor power and pairing permutation, put

\[
\widetilde P_\pi(j)
=\operatorname{Tr}(P_\pi\widetilde X^{\otimes k})
=\prod_{c\text{ cycle of }\pi}\widetilde P_{|c|}(j).
\tag{8}
\]

These functions satisfy all exact permutation trace identities and all integral spectral identities of the paired construction. They are monic of degree \(Nk\) and have nonnegative integral Fourier coefficients. Their leading vacuum coefficient is one: only the term taking \(j^M X\) in every tensor position has pole order \(Nk\); every term using at least one identity has smaller pole order.

They are formal candidates for central charge \(24Nk\). Their positivity and modularity do not make them actual extensions. In particular, (6) supplies no state-field map, intertwining multiplication, or nondegenerate sewing compatible with the old base.

## Positivity of every Virasoro-primary tower

The deformation can also preserve the stronger formal Virasoro condition, uniformly in \(k\) and \(\pi\). Write

\[
\phi(q)=\prod_{r\ge1}(1-q^r).
\tag{9}
\]

At central charge greater than one, a positive highest-weight Virasoro module has character \(q^{h-c/24}/\phi(q)\); the vacuum character is \(q^{-c/24}(1-q)/\phi(q)\). Thus a character with a single vacuum has nonnegative primary multiplicities exactly when the coefficients at positive weights of \(\phi(q)q^{c/24}Z(q)\), with the vacuum correction at weight one, are nonnegative. The already established [Virasoro decomposition convention](unitarity-reduction.md#virasoro-positivity) is used here. This is a statement about formal graded Virasoro representations, not an assertion of a VOA extension.

First consider a diagonal module entry. Write its original character as \(q^{h_a-n}D_a(q)\), where \(D_a\) has nonnegative coefficients and positive constant term. The normalized primary series of the stabilized entry is

\[
\phi(q)q^N j^M f_{a,a}(q)
=q^{h_a}D_a(q)\Theta_{E_8^{3M}}(q)
\phi(q)^{-(24M-1)}.
\tag{10}
\]

Every coefficient on the right is nonnegative, and every coefficient at an integral weight at least \(h_a\) is at least one. The added constant in (6) contributes \(q^N\phi(q)\). Euler's pentagonal identity gives coefficients only in \(\{0,1,-1\}\). Condition (5) therefore prevents any negative primary multiplicity. The vacuum correction at weight one is positive. The other matrix entries receive no constant and already have the positive free-boson expression analogous to (10). For any entry with a weight-zero top, use that many copies of the vacuum Virasoro module; its correction at weight one is again positive.

For the whole tower, expand (8) by selecting the identity or \(j^M X\) in each tensor position. A cycle containing \(r>0\) selected \(X\)-positions contributes \(P_r(j)\); a cycle containing none contributes \(s\). Consequently every term with \(\ell>0\) selected positions is a positive integer multiple of

\[
j^{M\ell}\prod_bP_{r_b}(j),
\qquad \sum_b r_b=\ell.
\tag{11}
\]

The product in (11) is the character of a tensor product of actual cyclic pairing endpoints, of charge \(24n\ell\). Its product with \(j^{M\ell}\) has a free-boson factor of rank \(24M\ell\). After multiplication by \(\phi(q)\), all its primary-series coefficients are nonnegative, just as in (10). Regarding it at the total charge \(24Nk\) only shifts its starting weight by \(N(k-\ell)\ge0\).

The sole term without a free-boson factor is the constant

\[
c_\pi=s^{c(\pi)}\le s^k,
\tag{12}
\]

where \(c(\pi)\) is the number of cycles. Its contribution to the normalized primary series is \(c_\pi q^{Nk}\phi(q)\), whose negative coefficients have magnitude at most \(s^k\).

The leading term \(j^{Mk}P_\pi(j)\) dominates this entire negative tail. After multiplication by \(\phi(q)q^{Nk}\), its coefficients at every degree \(u\ge Nk\) are at least the coefficient of degree \(u\) in \(\phi(q)^{-(24Mk-1)}\). These colored-partition coefficients are nondecreasing. Since \(Nk\ge k\), they are at least

\[
\binom{24Mk+k-2}{k}
=\prod_{j=1}^{k}\frac{24Mk-2+j}{j}
\ge(24M-1)^k
\ge s^k.
\tag{13}
\]

The middle inequality follows termwise from
\(24M(k-j)+2j-2\ge0\) for \(1\le j\le k\).
Thus every negative coefficient from (12) is absorbed. All remaining terms contribute nonnegative primary coefficients. This proves

\[
\boxed{\text{every }\widetilde P_\pi
\text{ has nonnegative integral Virasoro-primary multiplicities,
uniformly for all }k\text{ and }\pi.}
\tag{14}
\]

No finite truncation or numerical family check enters this estimate.

## Elliptic residue and spectral field

At the order-three elliptic point, \(j(\rho)=0\) and \(M>0\), so

\[
\boxed{\widetilde X(\rho)=I_s,
\qquad \widetilde P_\pi(0)=s^{c(\pi)}.}
\tag{15}
\]

The critical coefficient of every formal endpoint satisfies the inherited integral-polynomial congruence

\[
[q^0]\widetilde P_\pi(j)
\equiv s^{c(\pi)}\pmod{24}.
\tag{16}
\]

In particular, the one-copy formal endpoint has critical residue \(s\). Whenever the required Lin–Pei divisor at \(N\) does not divide \(s\), it violates that divisor while satisfying every property proved above. Taking \(M\) divisible by twelve leaves \(N\equiv n\pmod{12}\), so this is not an artifact of changing to a charge where the required divisor becomes trivial.

At \(i\), put \(a=1728^M\). Then

\[
\widetilde X(i)=aX(i)+I_s.
\tag{17}
\]

If \(\lambda_1,\ldots,\lambda_s\) are the original spectral roots, with multiplicity, the new roots are \(1+a\lambda_j\). They are all units at two and reduce to one. Nevertheless, for each individual root,

\[
\boxed{\mathbb Q_2(1+a\lambda_j)=\mathbb Q_2(\lambda_j).}
\tag{18}
\]

Its maximal local field, ramification index, and different are unchanged. The entire splitting field is also unchanged. If the original polynomial has nonzero discriminant, the new polynomial has

\[
\operatorname{disc}\widetilde F_i
=a^{s(s-1)}\operatorname{disc}F_i.
\tag{19}
\]

For \(s>1\), its valuation can therefore be made arbitrarily large while the actual local root fields stay fixed. If the original polynomial already has repeated roots, both discriminants are zero; the field assertion (18) still holds for the distinct roots.

The actual Perron eigenspace and its \(S\)-character are unchanged by (17). Entrywise positivity persists. The deformation therefore passes the [Perron fixed-line condition](perron-spectral-norm-obstruction.md) and moves every residue root into one nonseparated cluster. This does not supply the field-different gain required by [selected spectral trace](selected-spectral-trace.md): the growth in (19) comes from the order generated by the affine-transformed root, not from a change of its maximal field.

For a selected permutation combination \(Y=\sum c_\pi P_\pi\), equations (15)–(16) give the exact formal residue

\[
\boxed{
\sum_\pi c_\pi[q^0]\widetilde P_\pi(j)
\equiv\operatorname{Tr}\bigl(Y|_{(\mathbb C^s)^{\otimes k}}\bigr)
=\sum_\pi c_\pi s^{c(\pi)}
\pmod{24}.}
\tag{20}
\]

Any selected congruence that fails this finite rank trace is therefore not a consequence of the preserved formal properties. If it passes, the present deformation supplies no further obstruction to that selected comparison; actual endpoint information can still be useful.

## Consequence for the research route

The result isolates a boundary beyond the earlier existential-lattice obstruction. Integral spectral coefficients, Frobenius/Witt relations, all positive pairing-endpoint characters, nonnegative Virasoro-primary towers, the actual categorical modular matrices, and arbitrarily deep collision of polynomial roots can coexist with the residue (20). Polynomial discriminant valuation alone cannot replace a maximal-field different or a calculation of the selected trace residues.

The [CM spectral comparison](cm-spectral-inertia.md) gives genuine arithmetic control of the actual character entries and, in a bounded noncollision range, of the local spectral fields. The deformation is compatible with the same conjugation transformation law; it does not contradict that comparison. It demonstrates why an additional statement using actual multiplication, an actual integral state object, or independently controlled endpoint values is needed to exclude these formal candidates.

No deformed entry or endpoint in this note is asserted to be realized by a VOA. The universal Lin–Pei proposition remains unresolved.
