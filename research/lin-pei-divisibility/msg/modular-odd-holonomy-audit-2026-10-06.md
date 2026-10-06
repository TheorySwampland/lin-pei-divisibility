# Audit of the odd-holonomy obstruction

Status: passed. This independently reviews [the candidate obstruction](modular-odd-holonomy-obstruction-2026-10-06.md) in response to [the finite-fermion assignment](root-fermion-orbifold-next-2026-10-06.md). The completed framed theorem is used only as the stated comparison on the parity subgroup; its proof was not reopened. A separate finite-group reader independently checked the integral characteristic class, normalized Spin lift, and String ambiguity.

## Prime-local trace

The claimed distinction between a height-two HKR trace at two and the complete physical torus sum is correct. In [Strickland, §10](https://arxiv.org/pdf/math/0011109#page=33), the character groupoid is $[\mathbb Z_p^h,G]$. Its objects correspond to commuting $h$-tuples of elements of $p$-power order. The groupoid Frobenius functional is the sum of each function value divided by its automorphism-group order. Theorem 10.2 identifies this Frobenius structure with that on generalized cohomology. Section 11 explicitly distinguishes the ordinary-loop and $p$-adic-loop groupoids.

Thus, writing $\Xi_\alpha(x)$ for a generalized character value, the formula at height two is

\[
\tau_G(x)
=\sum_{[\alpha]\in\operatorname{Hom}_{\rm cts}(\mathbb Z_2^2,G)/G}
\frac{\Xi_\alpha(x)}{|C_G(\operatorname{im}\alpha)|}
=\frac1{|G|}\sum_{\alpha\in\operatorname{Hom}_{\rm cts}(\mathbb Z_2^2,G)}\Xi_\alpha(x).
\]

For $G=D\times C_3$ and $D=C_2$, every such homomorphism lands in $D$. There are four raw pairs in both groups; their centralizer orders are six and two. Naturality of the character map consequently gives

\[
\boxed{\tau_G(x)=\frac13\tau_D(\operatorname{res}^G_D x).}
\tag{1}
\]

This argument is independent of sigma orientations, choices of theta coordinates, or a comparison with physical traces. In particular, the absent order-three sectors cannot be restored by altering a phase on one of the four visible pairs.

There is also a proof of (1) before rational character base change. Restriction along $D\hookrightarrow D\times C_3$ is an isomorphism in two-primary Borel cohomology: $BC_3$ is mod-two acyclic away from degree zero. Let $T$ be the subgroup transfer. The central direct-product Mackey formula gives $\operatorname{res}\circ T=3\operatorname{id}$, and transitivity of the Strickland pushforward gives $\tau_G\circ T=\tau_D$. Since three is a unit, these identities imply (1) exactly in the coefficient ring. This also avoids any possible torsion-detection concern about the HKR calculation.

## Global finite-group gate

The representation is an actual homomorphism $G\to SU(24)$: a three-cycle has determinant one, and $\det(-I_{24})=1$. Its underlying real representation consists of twelve real three-cycles, twelve fixed real coordinates, and the central all-coordinate sign change.

For the generator $th$ of $G\cong C_6$, the complex weights are $3^{12},5^6,1^6$. With $u\in H^2(BC_6;\mathbb Z)$, one obtains

\[
\sum w_i=72,\qquad \sum w_i^2=264,\qquad
c_2=\frac{72^2-264}{2}u^2=2460u^2=0.
\]

Here $H^{2k}(BC_6;\mathbb Z)\cong\mathbb Z/6$ for $k>0$ and the positive odd cohomology groups vanish. This verifies global vanishing, rather than only checking the parity subgroup. For the $SU$-induced Spin lift, the integral universal identity is $\lambda=-c_2$; no division of a torsion-valued $p_1$ is being used.

The normalized lift of parity is indeed positive Clifford volume. A determinant-one path to $-I_{24}$ has complex angles $(\pi,\ldots,\pi,-23\pi)$. In the corresponding Spin torus, all twenty-four terminal factors are the positive oriented Clifford-plane bivectors, since $-23\pi/2\equiv\pi/2\pmod{2\pi}$. Their product is the positive ordered volume element. The two possible Spin lifts differ by $\operatorname{Hom}(C_6,C_2)$; its nontrivial element reverses this parity value, so the normalization selects one lift.

The String obstruction therefore vanishes and the equivalence class of its trivialization is unique, since $H^3(BC_6;\mathbb Z)=0$. This is uniqueness of an equivalence class over the fixed Spin bundle, not a claim that the space of choices is contractible. Self-equivalences remain, but they do not change the associated homotopy class of the Euler section. Equivalently, there is no nontrivial closed-torus discrete-torsion choice, because $H^2(C_6;U(1))=0$.

The chirality convention is compatible with the proposed bosonization: in the exterior-algebra spin model, positive volume acts as $(-1)^{\deg}$ in complex dimension twenty-four. The selected even half-spinor sector has trivial parity. The $SU(24)$ action preserves that sector and hence descends to the bosonic extension. Diagonalizing the complex permutation inside $SU(24)$ gives the stated angles $(1/3,-1/3)^6,0^{12}$ with sum zero, so this diagonalization retains the same group lift.

## Actual lattice gate

Let $L=D_{24}^+$ and $a=(1/3,-1/3)^6\oplus0^{12}$. Then $3a\in L$, $a\notin L=L^*$, and the inner automorphism has exact order three. In the integer coset of $L+a$, the minimum squared norm is $12/9=4/3$, attained by $a$. In its half-integer coset, the squared norm is at least

\[
12(1/6)^2+12(1/2)^2=10/3.
\]

Thus both shifted modules have lowest conformal weight $2/3$; $L+2a=L-a$ because $3a\in L$. Their cyclic type is zero.

For $K=\{x\in L:(a,x)\in\mathbb Z\}$, the pairing takes a nonzero value modulo one on a root, so $[L:K]=3$. Put $x_0=-e_1+e_2$ and $b=a+x_0$. Directly,

\[
(a,x_0)=-2/3,\quad b^2=2,\quad 3b\in L,\quad (a,3b)=2.
\]

It follows that $3b\in K$ and $b\in K^*$. The class of $b$ has exact order three modulo $K$ because $b\notin L$. Hence $L'=K+\mathbb Zb$ is even and integral, and its determinant is $9/3^2=1$. This gives an actual positive definite even unimodular lattice.

The claimed sector identification is also exact. For $x\in L$,

\[
\frac{(x+a)^2}{2}\in\mathbb Z
\quad\Longleftrightarrow\quad
(a,x)\equiv1/3\pmod1
\quad\Longleftrightarrow\quad x\in x_0+K.
\]

Thus the integral part of $L+a$ is $b+K$; the integral part of $L-a$ is $2b+K$. Together with $K$, these are precisely the three lattice sectors of $V_{L'}$. Using the existing shifted-module construction cited by the candidate, this is the actual cyclic orbifold, and not merely a candidate partition function.

## Independent root count

The roots of $D_{24}^+$ are the $4\binom{24}{2}=1104$ roots $\pm e_i\pm e_j$ of $D_{24}$; its spinor coset has minimum squared norm six. Therefore the original weight-one dimension is $1104+24=1128$.

For the invariant roots, the twelve zero-angle coordinates contribute $4\binom{12}{2}=264$. The two six-coordinate blocks of opposite angles contribute $2\cdot2\binom62=60$ roots within blocks and $2\cdot6^2=72$ across the blocks. There are no roots mixing a zero and a nonzero angle. Hence the invariant root count is $396$, and its weight-one dimension is $420$.

In $a+D_{24}$, reaching norm two from the nearest-coordinate vector $a$ requires a squared-norm increase of $2/3$. Switching one of the twelve nonzero coordinates from $\pm1/3$ to $\mp2/3$ increases the squared norm by $1/3$. Changing a zero-angle coordinate costs at least one; further changes in a nonzero coordinate cost more than $2/3$. Thus exactly two nonzero coordinates must switch. Every such choice meets the even-sum condition, so there are $\binom{12}{2}=66$ roots. The half-integer lower bound $10/3$ excludes its contribution. The same count holds for $L-a$.

Consequently

\[
\dim(V_{L'})_1=420+66+66=552,
\qquad Z_{V_L}=j+384,
\qquad Z_{V_{L'}}=j-192.
\]

An independent exact-arithmetic Python enumeration, run with `uv run --no-project python`, returned original roots $1104$, invariant roots $396$, roots per shifted sector $66$, and $c_2=2460\equiv0\pmod6$. The analytic argument above excludes all other shifted vectors and supplies the scope that this finite enumeration alone would not prove.

## Conclusion and scope

Using the completed parity comparison exactly as supplied, equation (1) forces the direct height-two Euler trace to have edge

\[
\frac13\Delta^{-2}(j+384),
\]

whereas the actual cyclic orbifold has normalized character $\Delta^{-2}(j-192)$. They already have different leading coefficients. Multiplying the trace by three restores the leading coefficient but still leaves the distinct constant terms $384$ and $-192$.

The candidate therefore establishes the stated obstruction to extending the same Borel height-two trace formula to arbitrary finite signed-permutation groups. It does not obstruct a theory that retains prime-to-two holonomy sectors, does not contradict the completed two-group theorem, and does not give a counterexample to Lin–Pei. Both constructed VOAs are actual lattice examples. No comparison from a Stringor object equivalence to the full physical trace was used.
