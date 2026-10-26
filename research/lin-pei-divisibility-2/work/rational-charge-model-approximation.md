# Rational charge model approximation

Research date: 2026-10-27, continuing from clean commit `5d22ba2`. The [entry](../ENTRY.md) was reread in full. The [irrational charge construction](irrational-charge-maximal-order.md) gives an inclusion-maximal coordinate order with infinite full \(C_2\), and the [residual construction](irrational-charge-residual-bottom.md) gives actual subquotients with unbounded absolute bottoms. This note supplies a contrasting positive result in the same target: rational slopes with denominator prime to the residue characteristic give cofinite maximal orders, and they agree with the irrational order on any prescribed finite weight block.

The positive proof uses actual nonconformal exponential products through the inherited primitive lattice and lattice-module theorem. It constructs an integral finite module presentation; no generic module decomposition or rational projection is substituted for that presentation. Thus a finite block of an actual maximal order, even together with its uniform dual conductor, does not determine whether the whole model is cofinite. A further rule for selecting a model remains possible.

## The charge order

Fix \(R=\mathbb Z_{(p)}\), with \(p=2\) or \(3\), fraction field \(F=\mathbb Q\), and uniformizer \(\pi=p\). Let \(\Lambda\) be a positive-definite even unimodular lattice, for example \(E_8^{\oplus3}\). Write the standard actual lattice order as

\[
L=\bigoplus_{\gamma\in\Lambda}L_\gamma,
\qquad
L_\gamma=\mathcal S_{\Lambda,R}e^\gamma,
\tag{1}
\]

where \(\mathcal S_{\Lambda,R}\) is its integral neutral Fock algebra. The accepted standard lattice input supplies finite free grades, the original conformal vector, full coordinate stability, and the normalized perfect pairing. Fix a primitive homomorphism

\[
\ell:\Lambda\longrightarrow\mathbb Z.
\tag{2}
\]

For a real number \(t\), define

\[
A_t=\bigoplus_{\gamma\in\Lambda}
\pi^{\lceil t\ell(\gamma)\rceil}L_\gamma.
\tag{3}
\]

Only integer powers of \(\pi\) occur in (3); an irrational slope does not enlarge the coefficient field. The companion construction proves mode closure by subadditivity of the ceiling, and coordinate stability by charge preservation. Its neutral-module argument proves inclusion-maximality for these rounded orders, including rational slopes. The dual exponent is zero on charges for which \(t\ell(\gamma)\) is integral and one on the other charges.

Take an irrational \(\theta\), such as \(\sqrt2\). Then \(A_\theta\) has global dual conductor exactly one. It is the bad maximal order used below. Its failure of full \(C_2\)-finiteness and of the residual bottom bound is proved in the two companion notes, rather than inferred from approximation.

## Rational slope gives an actual finite module presentation

Let

\[
t=\frac aq,
\qquad q>0,
\qquad \gcd(a,q)=1,
\qquad p\nmid q.
\tag{4}
\]

Set

\[
K=\{\gamma\in\Lambda:\ell(\gamma)\in q\mathbb Z\}.
\tag{5}
\]

This is a positive-definite even sublattice of index \(q\). In particular \(q\Lambda\subseteq K\). The first integral point is

\[
\boxed{\mathcal S_{K,R}=\mathcal S_{\Lambda,R}.}
\tag{6}
\]

To prove (6), use the actual standard generating series

\[
S_\alpha(z)
=\exp\left(\sum_{n\ge1}\frac{\alpha(-n)}n z^n\right)
=\sum_{n\ge0}h_n(\alpha)z^n.
\tag{7}
\]

For \(\alpha\in\Lambda\), the vector \(q\alpha\) lies in \(K\), and ordinary multiplication in the Fock algebra gives

\[
S_{q\alpha}(z)=S_\alpha(z)^q.
\tag{8}
\]

The coefficient of \(z^n\) on the right is

\[
q\,h_n(\alpha)
+P_n\bigl(h_1(\alpha),\ldots,h_{n-1}(\alpha)\bigr),
\qquad P_n\in\mathbb Z[X_1,\ldots,X_{n-1}].
\tag{9}
\]

Because \(q\) is a unit in \(R\), induction on \(n\) puts every \(h_n(\alpha)\) in \(\mathcal S_{K,R}\). Taking \(\alpha\) from a lattice basis gives the nontrivial inclusion in (6); the reverse inclusion follows from \(K\subseteq\Lambda\). This is a coefficientwise integral recursion. It does not divide by \(n!\) or assume an integral change of basis merely from a rational one.

The function

\[
\chi:K\longrightarrow\mathbb Z,
\qquad
\chi(\kappa)=\frac{a\ell(\kappa)}q
\tag{10}
\]

is additive. Therefore

\[
B_t=\bigoplus_{\kappa\in K}\pi^{\chi(\kappa)}L_\kappa
\subseteq A_t
\tag{11}
\]

is the character rescaling of the standard integral lattice order \(V_{K,R}\). Equation (6) identifies its neutral lattice literally with that of \(L\). The rescaling preserves every actual product because its exponent is additive in charge; it preserves the conformal vector and every coordinate operation because those operations are neutral. Thus \(B_t\) is an actual fully coordinate-stable conformal suborder.

Choose coset representatives \(\gamma_0,\ldots,\gamma_{q-1}\) for \(\Lambda/K\). Each lies in \(K^*\), since \(\Lambda\) is integral. Let

\[
N_j=V_{K+\gamma_j,R}
\tag{12}
\]

be the standard integral lattice module. Its neutral Fock lattice agrees with that in (1) by (6). On its charge \(\gamma_j+\kappa\), define the actual rescaling

\[
\Psi_j\bigl(f e^{\gamma_j+\kappa}\bigr)
=\pi^{\lceil a\ell(\gamma_j)/q\rceil+\chi(\kappa)}
f e^{\gamma_j+\kappa}.
\tag{13}
\]

The exact ceiling identity

\[
\left\lceil\frac{a\ell(\gamma_j+\kappa)}q\right\rceil
=\left\lceil\frac{a\ell(\gamma_j)}q\right\rceil+\chi(\kappa)
\tag{14}
\]

identifies its image with the corresponding charge-coset summand of \(A_t\). Charge additivity also proves that \(\Psi_j\) intertwines the original lattice-module action with the action of the character-rescaled base \(B_t\). Consequently there is an actual integral direct-sum presentation

\[
\boxed{A_t=\bigoplus_{j=0}^{q-1}\Psi_j(N_j)
\quad\text{as }B_t\text{-modules}.}
\tag{15}
\]

No conductor is needed to identify (15). In particular, its equality is stronger than a decomposition after tensoring with \(F\).

## Cofiniteness from primitive exponential products

The [primitive lattice theorem](primitive-lattice-c2-model.md#integral-input-and-statement) gives finite full \(C_2\) for \(V_{K,R}\). Its [integral module theorem](primitive-lattice-c2-model.md#finite-integral-extension-criterion) gives finite relative full negative-product quotient for every standard module (12). Transport through the actual isomorphisms (11) and (13) preserves those statements.

Since \(B_t\subseteq A_t\), every relative negative product used in those module quotients is an actual full \(C_2(A_t)\)-relation. Therefore (15) gives a surjection from finitely many finite \(R\)-modules onto the full quotient, and proves

\[
\boxed{A_{a/q}/C_2(A_{a/q})\text{ is finite over }R
\qquad(p\nmid q).}
\tag{16}
\]

This result holds before reduction and hence in the special fiber as well. The underlying multiplication reduction is the primitive pair and charge-transfer identity of the lattice theorem; all denominators in arbitrarily high oscillator degrees were removed by the explicit recursion (9).

An explicit weight bound is available. Choose a basis \(\beta_i\) of \(K\), and write \(d_i=(\beta_i,\beta_i)\). For the \(j\)-th coset, the theorem uses only charges satisfying \(|(\beta_i,\gamma)|\le d_i\) and Schur partitions contained in \(d_i\times d_i\). Thus one may take

\[
B_{a/q}
=\max_{\substack{0\le j<q,\ \gamma\in K+\gamma_j\\
|(\beta_i,\gamma)|\le d_i\ \forall i}}
\frac{(\gamma,\gamma)}2
+\sum_i d_i^2.
\tag{17}
\]

Every full quotient grade above (17) vanishes integrally. The scalar rescalings in (13) do not change conformal weight. No bound uniform in \(q\) is asserted.

When \(q>1\), the same model has dual conductor exactly one, just as \(A_\theta\) does: primitivity of \(\ell\) supplies a charge with nonintegral \(a\ell(\gamma)/q\). When \(q=1\), (3) is a character transform of the self-dual standard order and is self-dual. The global conductor alone therefore does not separate the cofinite rational models from the noncofinite irrational model.

## Good maximal orders approximate every finite bad block

Fix a finite conformal-weight cutoff \(b\). Positive definiteness makes

\[
S_b=\{\gamma\in\Lambda:(\gamma,\gamma)/2\le b\}
\tag{18}
\]

finite. For \(\ell(\gamma)\ne0\), irrationality makes \(\theta\ell(\gamma)\) nonintegral. Therefore there is \(\varepsilon_b>0\) such that

\[
|t-\theta|<\varepsilon_b
\quad\Longrightarrow\quad
\lceil t\ell(\gamma)\rceil
=\lceil\theta\ell(\gamma)\rceil
\quad(\gamma\in S_b).
\tag{19}
\]

For example, take any positive number smaller than
\(\min_{\gamma\in S_b,\,\ell(\gamma)\ne0}
\operatorname{dist}(\theta\ell(\gamma),\mathbb Z)/|\ell(\gamma)|\); if the finite set is empty, any positive choice works. Charges with \(\ell(\gamma)=0\) need no restriction.

Rational numbers \(a/q\) with \(q\) prime to \(p\) occur in every such interval. One can take a sufficiently large prime \(q\ne p\) and choose the nearest integer \(a\) to \(q\theta\). For sufficiently large \(q\), this fraction is nonintegral and has reduced denominator \(q\). Equations (3) and (19) give

\[
\boxed{
(A_{a/q})_{\le b}=(A_\theta)_{\le b},
\qquad A_{a/q}/C_2(A_{a/q})\text{ finite},
\qquad A_\theta/C_2(A_\theta)\text{ not finite}.
}
\tag{20}
\]

Both orders are inclusion-maximal by the companion theorem. When desired, both also have the same global dual conductor one.

The comparison can retain a specified finite seed hull. Let \(Y\subset A_\theta\) be any finite set of actual states, and let \(H\) be its full mode and coordinate hull. Every state in \(Y\) has finite charge support. Add those charges to the finite set in (18), and choose the approximation in (19) for the enlarged set. Then \(Y\subset A_{a/q}\), and closure gives

\[
\boxed{H\subseteq A_\theta\cap A_{a/q}.}
\tag{21}
\]

This applies to a legitimate full-generic-fiber starting hull, including the original conformal vector. The core construction explains how to choose such a finite seed set inside both \(A_\theta\) and the standard good model. Thus (20) is a comparison of allowed maximal overorders of the same finite-seed input, rather than a change in the generic VOA or its conformal structure.

## A necessary bottom bound grows in the approximation

There is an explicit reason not to expect the cofinite bounds of these approximants to be uniform. Choose \(\Lambda=E_8^{\oplus3}\) and the root coordinate \(\ell(\gamma)=(\alpha,\gamma)\) used in the [residual layer calculation](irrational-charge-residual-bottom.md#an-explicit-residual-layer-for-every-nonzero-integer). That calculation proves

\[
\min_{\ell(\gamma)=r}\frac{(\gamma,\gamma)}2
=\left\lceil\frac{r^2}{4}\right\rceil
\qquad(r\in\mathbb Z).
\tag{22}
\]

For the rational model, filter its actual dual quotient by the fractions \(\{a\ell(\gamma)/q\}\), exactly as in the companion note. For a nonzero residue \(r\bmod q\), the layer at \(\{ar/q\}\) consists of the charges with \(\ell(\gamma)\equiv r\pmod q\). Nonintegral charges lower the fraction and vanish on this layer; integral charges preserve the congruence. Thus this is a genuine residual subquotient with absolute bottom

\[
b_r=\left\lceil\frac{\operatorname{dist}(r,q\mathbb Z)^2}{4}\right\rceil.
\tag{23}
\]

For odd \(q\), take \(r=(q-1)/2\). Every valid absolute-bottom bound for this good maximal order is therefore at least

\[
\boxed{\left\lceil\frac{(q-1)^2}{16}\right\rceil.}
\tag{24}
\]

These bounds grow while the generic VOA, residue DVR and global dual conductor one remain fixed. They are compatible with cofiniteness of each individual rational model and with its finite bound (17).

## Later discriminant improvement is not an inclusion

The pairing of charge \(\gamma\) with charge \(-\gamma\) is scaled by

\[
\lceil t\ell(\gamma)\rceil+\lceil-t\ell(\gamma)\rceil
=\begin{cases}
0,&t\ell(\gamma)\in\mathbb Z,\\
1,&t\ell(\gamma)\notin\mathbb Z.
\end{cases}
\tag{25}
\]

The original charge pairing is perfect. Therefore every grade-wise Gram Smith exponent is zero or one, with exponent one precisely on its nonintegral-charge summands. For irrational \(\theta\), this means \(\ell(\gamma)\ne0\); for reduced \(a/q\), it means \(q\nmid\ell(\gamma)\). Consequently

\[
\boxed{
v_\pi\det\operatorname{Gram}((A_{a/q})_h)
\le v_\pi\det\operatorname{Gram}((A_\theta)_h)
\quad\text{for every }h.
}
\tag{26}
\]

There is a strict inequality eventually. Choose \(\gamma_0\) with \(\ell(\gamma_0)=1\); the charge \(q\gamma_0\) is integral for \(a/q\) and nonintegral for \(\theta\). Its top grade supplies a strict drop. Relative to any common full lattice \(H\) in (21), the lattice-index determinant identity therefore gives at least as large an index for the rational order in every grade, and a strictly larger index in some later grade.

These statements do not give \(A_\theta\subset A_{a/q}\). Distinct inclusion-maximal orders are incomparable, and an improvement in Gram index is not an enlargement of a previously fixed whole order. The successive-maximizer existence proof chooses overorders of its entire current order, so its admissible competitors depend on all prior choices. Formula (26) alone does not classify that construction or rule out a further specified rule selecting good models.

The exact conclusion is (20): every finite initial block of this bad maximal order is also the block of a good maximal order. Cofiniteness cannot be certified from that block alone. A finite certificate containing a proven all-height product reduction, such as (9) and (15), remains sufficient and is not contradicted by the approximation.
