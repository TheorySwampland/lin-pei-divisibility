# Higher-rank coefficient behind the neighbor

This records the original candidate behind the higher-rank continuation. Its proposal language is retained below. The current disposition at the end records the completed independent proofs and the resulting fixed-rank-eight theorem.

Let $m\ge1$ and $s$ be integers, and let $T$ be any positive definite even unimodular lattice of rank $24m+8s$, where $0\le s<3m$. With $q=e^{2\pi i\tau}$, the proposed universal congruence is

\[
\operatorname{CT}\left[\eta(\tau)^{-24m}
\bigl(\Theta_T(\tau/2)-1\bigr)\right]\equiv0\pmod{16}.
\tag{1}
\]

There are no negative theta powers. On replacing $\tau$ by $2\tau$, this is the same constant as $(\Theta_T-1)\Delta(2\tau)^{-m}$. The integral triangular modular expansion is

\[
\Theta_T=E_4^{3m+s}+\sum_{i=1}^{m+\lfloor s/3\rfloor} a_i E_4^{3(m-i)+s}\Delta^i,
\qquad a_i\in2\mathbb Z.
\]

The parity of every $a_i$ follows inductively from antipodal pairing and $E_4\equiv1\pmod2$. Modulo sixteen the first term minus one vanishes and the other $E_4$ factors can be removed. For odd $i$, the identity $\varphi(q)^{24}\equiv\varphi(q^2)^{12}\pmod8$ makes $\Delta^i$ supported in odd degrees modulo eight, so its product with $\Delta(2\tau)^{-m}$ has zero constant modulo eight. The even prefactor $a_i$ gives sixteen. Here “odd degrees” means degree parity, not one fixed residue modulo eight.

For $i=2j$, the identity $\Delta(\tau)^2\equiv\Delta(2\tau)\pmod{16}$ gives the constant of $\Delta(2\tau)^{j-m}$; since $2j\le m+\lfloor s/3\rfloor\le2m-1$, hence $j<m$, its constant is divisible by twenty-four. Indeed, if $b_k=[q^k]\varphi^{-24k}$, logarithmic differentiation at index $k$ gives $b_k=24\sum_{\ell=1}^k\sigma_1(\ell)[q^{k-\ell}]\varphi^{-24k}$. Again the even $a_i$ gives sixteen. The binomial product congruences used above follow from $(1-x)^{2^a}\equiv(1-x^2)^{2^{a-1}}\pmod{2^a}$ for $a\ge1$, raised to the relevant power. This would prove (1).

For the higher even-fixed-form branch with $r=8$ and odd $m$, the same exchanged $P=E_8^2$ and the fourvolution construct an actual neighbor $T$ of rank $24m+16$ from a maximal singular subspace of $H$. Thus (1) would remove the total neighbor coefficient in all these parameters; the remaining problem is still the exact complement coefficient. The low Niemeier identities used when $m=1$ cannot simply be reused for rank $24m$.

There is also an all-degree simplification on the fixed rank-sixteen side. Weyl transitivity on $E_8/2E_8$ gives, exactly,

\[
\theta_0(q)=E_4(q^4),\qquad
\theta_a(q)=2\sum_{\ell\ \mathrm{odd}>0}\sigma_3(\ell)q^\ell
\quad(q(a)=1),
\]

while every nonzero singular coset has theta coefficients divisible by sixteen. The last statement follows by dividing the even shell count minus the zero-coset count among its 135 classes: at degree $2^t u$ with $u$ odd it is $16\cdot8^{t-1}\sigma_3(u)$. Hence all higher-shell terms involving a nonzero singular $E_8$ class vanish modulo sixteen. With $A(q)=\sum_{\ell\ \mathrm{odd}>0}\sigma_3(\ell)q^\ell$, the actual exchange and fourvolution then suggest the reduction

\[
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)
\sum_{\substack{a\in E_1\\q(a)=1}}
\vartheta_{J,a}(\tau/4)\pmod{16}.
\tag{2}
\]

Here $E_1$ is the actual first plus eight-space in $J/2J$, and $\vartheta_{J,a}$ is its single coset theta function. The terms with two anisotropic projections have coefficient $4A^2$ and a fourvolution-stable union of nonzero momentum fibers, hence vanish modulo sixteen. Equation (2) leaves a finite coset contraction at the critical degree, whose required divisibility by four after removing the displayed factor is not proved. In particular, neither the neighbor lemma nor the all-degree $E_8$ formula should be called a closure of the higher-parameter branch.

## General even-branch range

The coefficient lemma was initially proposed only for $s=0,1,2$, but the same proof gives the stated range $s<3m$. In the full even-fixed-form branch $s=r/4$ is even, $m$ is odd, and the actual rank bound is $r\le12m$. Hence $s\le3m-1$, precisely inside that range.

A general neighbor construction would additionally require $\operatorname{rank}(1+\bar\sigma)=r$ on $P/2P$. The actual fixed and negative eigensublattices are scaled unimodular lattices, so their index-$2^r$ graph glue is a candidate way to prove this rank statement. If it holds, the fourvolution on $J$ has rank $12m$, leaving rank $12m-r$ on $H$ of dimension $24m-2r$. Its image is then a maximal singular subspace and constructs the same neighbor $T$ of rank $24m+2r$. This paragraph is a proposed generalization to audit, not an already proved extension of the new rank-seventy-two theorem. The complement theta contraction still remains even if the general neighbor exists.

## Current disposition

The strengthened coefficient lemma and the actual general neighbor have now passed complete independent derivations and saved-file review in the [arithmetic assembly](2026-10-06-arithmetic-general-neighbor-review.md) and [dyadic audit](2026-10-06-dyadic-higher-rank-neighbor-review.md), with the [separate construction review](2026-10-06-general-even-neighbor-review.md). The integral projection argument proves exactly the rank assertion proposed above. Thus the general neighbor and its total-coefficient cancellation are established; the unrestricted complement identity remains open.

The all-degree $E_8$ contraction also passed its independent audit. The later actual signed-cusp argument proves the missing coefficient parity and yields the [fixed-rank-eight theorem](../work/order-eight-even-rank-eight.md) for every allowed odd $m$, beyond the earlier rank-seventy-two result. The [research-lead review](root-higher-coset-cusp-review-2026-10-06.md) records the complete candidate and saved-file checks. None of these results assumes that a general higher-rank $P$ decomposes into $E_8$ factors.
