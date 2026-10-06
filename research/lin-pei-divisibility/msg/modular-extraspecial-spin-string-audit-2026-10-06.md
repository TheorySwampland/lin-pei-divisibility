# Extraspecial integral Spin and String gate

**PASS, with exact range.** Let

\[
E=(Q_8\times Q_8)/\langle(-1,-1)\rangle,
\qquad
V=\mathbb H,\qquad [a,b]\cdot x=axb^{-1}.
\]

The defining real four-dimensional representation is faithful and oriented. Write $t=[-1,1]=[1,-1]$ for its central parity, and put $P=p_1(V)\in H^4(BE;\mathbb Z)$. Then

\[
\boxed{\operatorname{ord}(P)=4,\qquad
\lambda(12nV)=6nP,\qquad
\lambda(12nV)=0\ \Longleftrightarrow\ n\text{ is even}.}
\tag{1}
\]

The action on $12nV$ has sixteen Spin lifts. Every one has positive normalized parity, every one has the same integral String obstruction, and every one admits a String structure exactly for positive even $n$. The global upper bound on $P$ is proved by an exterior-square identity, not inferred from vanishing on subgroups. No spectral comparison or orbifold-extension assertion is made here.

## Representation and Spin descent

The covering homomorphism

\[
\operatorname{Spin}(4)=SU(2)_L\times SU(2)_R
\longrightarrow SO(4),\qquad (a,b)x=axb^{-1},
\]

has kernel $\langle(-1,-1)\rangle$. It restricts to the displayed faithful representation of $E$. The diagonal map into $k$ orthogonal four-dimensional blocks lifts to a homomorphism from $\operatorname{Spin}(4)$ to $\operatorname{Spin}(4k)$. Each block sends the covering-kernel element to the central Spin element $-1$, so the diagonal lift sends it to $(-1)^k$. Thus this lift descends to $E$ whenever $k$ is even.

There is no Spin lift for odd $k$. The element $h=[i,i]$ is an involution in $E$. Its action on $V$ is conjugation by $i$, with eigenvalues $(1,1,-1,-1)$ in the basis $(1,i,j,k)$. If $z$ generates $H^1(BC_2;\mathbb F_2)$, then the total Stiefel–Whitney class of this restriction is $(1+z)^2=1+z^2$. Consequently $w_2(kV)|_{\langle h\rangle}=kz^2$, which is nonzero for odd $k$.

For the requested $k=12n$, descent therefore always exists. A second description makes the integral half-Pontryagin class unambiguous. Put $W=V\otimes_{\mathbb R}\mathbb C$. Its determinant is trivial because the original matrices belong to $SO(4)$, so it is an $SU(4)$ representation. As oriented real representations,

\[
W_{\mathbb R}\cong V\oplus V.
\]

The complex orientation agrees with the two-block real orientation: interleaving the two real bases makes $4\cdot3/2=6$ transpositions. The $SU(4)$-induced Spin lift of $2V$ agrees with the descended diagonal lift, since their pullbacks to the connected group $\operatorname{Spin}(4)$ lift the same orthogonal homomorphism and agree at the identity. For an $SU$ bundle the integral identity is $\lambda(W_{\mathbb R})=-c_2(W)$. Hence

\[
\lambda(2V)=-c_2(W)=p_1(V)=P,
\qquad
\lambda(kV)=\frac{k}{2}P\quad(k\text{ even}).
\tag{2}
\]

This proves the exact formula for a specified lift; it does not divide a torsion Pontryagin class by two inside $H^4(BE;\mathbb Z)$.

## Global order of the Pontryagin class

The self-dual and anti-self-dual two-forms give the real representation identity

\[
\Lambda^2V\cong\operatorname{Ad}_L\oplus\operatorname{Ad}_R.
\tag{3}
\]

Here the two adjoint representations act on the imaginary quaternions by conjugation by $a$ and $b$, respectively. Conjugation by $Q_8$ fixes each of the three lines spanned by $i,j,k$. Thus each adjoint factors through $Q_8/\{\pm1\}$ and is the sum of its three nontrivial real sign characters. These characters descend separately to $E$, since they kill both central minus signs.

Consequently $\Lambda^2W$ is a sum of six complex line representations of order at most two. Every first Chern class of those lines is killed by two, so their pairwise products, and therefore $c_2(\Lambda^2W)$, are killed by two.

For an arbitrary complex rank-four bundle the integral splitting-principle identity is

\[
c_2(\Lambda^2W)=2c_2(W)+3c_1(W)^2.
\tag{4}
\]

For completeness, if its roots are $x_1,\ldots,x_4$, those of its exterior square are $x_i+x_j$. Their sum is $3c_1(W)$ and their sum of squares is $3c_1(W)^2-4c_2(W)$; the second elementary symmetric polynomial gives (4). This is an integral universal polynomial identity. Since $c_1(W)=0$, equations (3) and (4) give

\[
2c_2(\Lambda^2W)=4c_2(W)=0,
\qquad \boxed{4P=0\text{ in }H^4(BE;\mathbb Z).}
\tag{5}
\]

To show exactness, embed $Q_8$ as $[a,1]$. The restriction of $V$ is its defining quaternionic real representation, whose complexification is two copies of the defining complex two-dimensional representation $U$. Therefore

\[
P|_{BQ_8}=-2c_2(U).
\tag{6}
\]

The free defining action of $Q_8$ on $S^3$ gives a Borel sphere bundle with total space homotopy equivalent to $S^3/Q_8$. Its integral Gysin sequence has the fiber-integration map $H^3(S^3/Q_8;\mathbb Z)\to H^0(BQ_8;\mathbb Z)$ equal to multiplication by eight. Its Euler class is $c_2(U)$, so this particular class generates $H^4(BQ_8;\mathbb Z)=\mathbb Z/8$. Equation (6) has exact order four. Combined with the global bound (5), this proves $\operatorname{ord}(P)=4$.

The distinction between $p_1(V)$ and the whole cohomology group matters. The defining Euler class $e(V)$ has order eight, as proved in [Leary, Lemma 9.1](https://archive.mpim-bonn.mpg.de/1567/1/preprint_1995_131.pdf#page=33). That primary source also flags a problem with an older description of the integral ring. The proof above needs neither that description nor an exponent-four claim for $H^4(BE;\mathbb Z)$.

## Explicit global String obstruction

One can express the obstruction using characters, rather than only specifying its order. Choose two of the three nontrivial sign characters in each adjoint representation, and denote their integral first Chern classes by $\alpha,\beta$ on the left and $\gamma,\delta$ on the right. All lie in $H^2(BE;\mathbb Z)$ and are killed by two. The six line classes of $\Lambda^2W$ are

\[
\alpha,\ \beta,\ \alpha+\beta,
\quad\gamma,\ \delta,\ \gamma+\delta.
\]

Each three-line summand has zero first Chern class. Computing its second Chern class and using $2\alpha=2\beta=2\gamma=2\delta=0$ gives

\[
Q=\alpha^2+\alpha\beta+\beta^2
+\gamma^2+\gamma\delta+\delta^2
=c_2(\Lambda^2W).
\]

Equation (4) and $P=-c_2(W)$ imply $2P=-Q=Q$, because $Q$ is killed by two. It follows that

\[
\boxed{\lambda(12nV)=6nP=nQ.}
\tag{7}
\]

The class $Q=2P$ is nonzero and has exact order two; its left quaternion restriction is $-4c_2(U)$. Thus odd $n$ is obstructed, while even $n$ is globally unobstructed. More generally, for any even number of copies, (2) and the exact order of $P$ show that $\lambda(kV)=0$ exactly when $8\mid k$.

## Parity and lift multiplicity

Use the ordered quaternion basis $(1,i,j,k)$ in each real block and the Clifford convention $e_r^2=-1$. The path $a(\theta)=\exp(\pi i\theta)$ in the left $SU(2)$ factor rotates both oriented planes $(1,i)$ and $(j,k)$ by the same angle. Its terminal lift over $t$ in one block is

\[
(e_1e_2)(e_3e_4)=\omega_4,
\]

the positive ordered volume. In $k$ blocks the block volumes multiply to the positive total volume $\omega_{4k}$. When $k$ is even this descends to $E$, and both representatives $(-1,1)$ and $(1,-1)$ of $t$ have the same image. In particular, the canonical lift of $12nV$ is parity-normalized.

The commutator subgroup of $Q_8\times Q_8$ is $C_2^2$. After quotienting by its diagonal it becomes $\langle t\rangle$. Hence

\[
E_{\mathrm{ab}}\cong C_2^4,
\qquad\operatorname{Hom}(E,C_2)\cong C_2^4.
\]

Once one lift exists, every other lift is obtained by multiplying it by one of these sixteen central Spin characters. Every character kills $t$, so all sixteen retain the same positive parity. Normalized parity does not select a unique Spin lift.

For completeness, central character twisting does not change $\lambda$. At the relevant rank, $B\operatorname{Spin}$ is three-connected. Thus in integral degree four on $B\operatorname{Spin}\times BC_2$ there is no mixed term. For the central multiplication map $\mu(s,\epsilon)=\epsilon s$, the difference $\mu^*\lambda-\operatorname{pr}_1^*\lambda$ is pulled back from $H^4(BC_2;\mathbb Z)$. Its coefficient is the restriction of $\lambda$ to the central kernel $C_2$. This restriction is zero: factor it through the Spin circle, whose underlying oriented real plane has weight two. If $z\in H^2(B\operatorname{Spin}(2);\mathbb Z)$ is its generator, then $\lambda=2z^2$; restriction to the order-two subgroup gives $2u^2=0$. Therefore every central twist has the identical class (7).

For even $n$, each of the sixteen lifts consequently admits String structures. Their equivalence classes form a torsor under $H^3(BE;\mathbb Z)$ for each fixed Spin lift. This audit does not compute that group or claim uniqueness of String trivializations.

## Independent check and scope

The reused finite-group reader and its independent reader both checked the global exterior-square proof, the exact order-four lower bound, and the paired-copy formula. A second reused reader independently checked Spin descent, the positive volume, all sixteen lifts, and invariance of $\lambda$; its [separate saved audit](modular-extraspecial-spin-parity-audit-2026-10-06.md) also gives an Adams-operation proof of $4p_1(V)=0$. The explicit character expression (7) is a direct expansion of the globally verified exterior-square identity.

The author read the complete saved file and passed it. The finite-group reader then independently read the entire saved file, including (7), the orientation convention, and the final scope, and returned **PASS with no correction**. The author also read and passed the separate saved Adams-operation audit. This bounded result is ready to archive.

This closes only the integral Spin/String gate for the stated representation. No claim about the full bosonic quotient anomaly, coherent twisted sectors, a holomorphic extension, or a spectral character average follows from this gate alone.
