# Physical coefficient density and representative weight

Research date: 2026-10-23. The entry was reread in full for this continuation. This note constructs an actual state of weight at most \(4N\) representing any prescribed grading-preserving linear map from \(U_{\le N}\) to \(H_{\le N}\), where \(U\) is a self-contragredient CFT-type conformal subVOA of a nonnegative extension \(H\). The extension may have \(\dim H_0>1\). The construction uses one coefficient-state insertion and the physical mode-composition identity from [the dyadic state channel](dyadic-state-channel.md#integral-composition-on-every-old-grade). The final section gives a global \(5N+K\) bound for all graded endomorphisms of a non-CFT \(H\), using one fixed state of weight at most \(K\) to isolate the vacuum line in \(H_0\). These are physical state identities, stronger than congruences in higher Zhu bimodules. Neither bound supplies the selected current-lifting threshold. The argument and dimension comparison below are author deductions; no separate review is claimed.

## Setting

Let

\[
U\subset H,\qquad U_0=\mathbb C\mathbf1,
\qquad U_n=H_n=0\quad(n<0)
\tag{1}
\]

be a conformal inclusion of integrally graded VOAs with finite-dimensional grades. Suppose that \(U\) has a nondegenerate invariant bilinear form \(\beta\), normalized by \(\beta(\mathbf1,\mathbf1)=1\). Neither rationality nor \(C_2\)-cofiniteness is needed for the construction. No invariant form on \(H\), and no restriction on \(H_0\), is used.

Write \(H_{\le W}=\bigoplus_{j=0}^{W}H_j\). For an inhomogeneous state, \(o\) means the linear extension of \(o(v)=v_{\operatorname{wt}(v)-1}\). The coefficient field

\[
I(w,z)v=Y_H(w,z)v\qquad(w\in H,\ v\in U)
\tag{2}
\]

is the canonical right intertwining operator. Since \(H\) is an actual extension, all mixed compositions below are ordinary state products inside \(H\).

## A rank-one channel through the base vacuum

Fix \(r\ge0\), \(u\in U_r\), and \(w\in H_r\). The invariant-form adjoint of the creation mode is

\[
A_u=(u_{-1})^{\dagger}
=(-1)^r\sum_{j\ge0}\frac1{j!}
(L_1^ju)_{2r-j-1}.
\tag{3}
\]

The sum is finite. Every summand has degree \(-r\), so \(A_u\) annihilates \(U_i\) for \(i<r\) and sends \(U_r\) to \(U_0\). For \(v\in U_r\), invariance gives

\[
\beta(\mathbf1,A_uv)
=\beta(u_{-1}\mathbf1,v)=\beta(u,v).
\]

Thus

\[
A_uv=\beta(u,v)\mathbf1,
\qquad
w_{-1}A_uv=w\,\beta(u,v).
\tag{4}
\]

Using the adjoint in (3) avoids assuming that \(u\) is quasiprimary. The single mode \(u_{2r-1}\) need not give precisely the functional \(\beta(u,-)\) when \(L_1u\ne0\).

## An explicit coefficient state

Define the actual finite state

\[
\boxed{
C_r(w,u)=(-1)^r\sum_{j\ge0}\frac1{j!}
\operatorname{Res}_z
\frac{(1+z)^{2r}}{z^{2r+1}}
Y_H(w,z)L_1^ju.
}
\tag{5}
\]

Equivalently,

\[
C_r(w,u)=(-1)^r\sum_{j\ge0}\sum_{k=0}^{2r}
\frac1{j!}\binom{2r}{k}
w_{k-2r-1}L_1^ju.
\tag{6}
\]

**Channel identity.** On every input grade through \(r\),

\[
\boxed{
o(C_r(w,u))=w_{-1}A_u.
}
\tag{7}
\]

Consequently this zero mode vanishes on \(U_{<r}\), and its restriction to \(U_r\) is the rank-one map \(w\beta(u,-)\).

To verify (7), apply the physical generalized composition formula with \(m=q=r\) and \(p=0\). Its residue is exactly

\[
w*_{r,0}^{r}b
=\operatorname{Res}_z
\frac{(1+z)^{2r}}{z^{2r+1}}Y_H(w,z)b,
\]

and the two operators it composes are

\[
o_{r,0}(w)=w_{-1},
\qquad
o_{0,r}(b)=b_{\operatorname{wt}(b)+r-1}.
\]

For \(b=L_1^ju\), the second operator is the corresponding summand of (3). The mode-Jacobi calculation underlying the formula is unchanged by the coefficient label: in the first ordering, every unwanted term sends an input \(U_i\), \(i\le r\), first to \(U_{i-r-k}\) with \(k>0\); in the reversed ordering, the rightmost \(w\)-mode sends it to \(H_{i-r-k-1}\) with \(k\ge0\). These spaces vanish by (1). The surviving term is precisely the product in (7). This is the \(p=0\) specialization of [Dong–Jiang, Lemma 4.1](https://arxiv.org/html/math/0601626v2), used as an identity of physical operators as in [the earlier residue proof](dyadic-state-channel.md#integral-composition-on-every-old-grade), without assuming associativity of a quotient presentation.

The homogeneous summand indexed by \((j,k)\) in (6) has weight

\[
r+(r-j)-(k-2r-1)-1=4r-j-k.
\tag{8}
\]

In particular,

\[
C_r(w,u)\in H_{\le4r}.
\tag{9}
\]

Every term contains exactly one state from \(H\) as a coefficient insertion; the other state lies in \(U\).

## Density with a linear weight bound

**Theorem.** For every \(N\ge0\), the physical zero-mode restriction map

\[
\boxed{
H_{\le4N}\longrightarrow
\bigoplus_{r=0}^{N}\operatorname{Hom}_{\mathbb C}(U_r,H_r),
\qquad c\longmapsto o(c)|_{U_{\le N}},
}
\tag{10}
\]

is surjective. If the prescribed map kills \(\mathbf1\), the representative may be chosen with no weight-zero component.

**Proof.** Let \(F\) be a prescribed map on the right side of (10). Start with \(c^{(0)}=F(\mathbf1)\in H_0\), whose zero mode has the correct action on \(U_0\). Suppose \(c^{(<r)}\) already agrees with \(F\) through grade \(r-1\), and set

\[
R_r=F|_{U_r}-o(c^{(<r)})|_{U_r}.
\]

Choose a basis \(u_1,\ldots,u_d\) of \(U_r\) and its \(\beta\)-dual basis \(u^1,\ldots,u^d\). Put

\[
c^{(r)}=\sum_{i=1}^{d}C_r(R_ru_i,u^i).
\tag{11}
\]

Equations (4) and (7) show that \(o(c^{(r)})\) is \(R_r\) on \(U_r\) and zero on all lower grades. It therefore corrects the next grade without changing any preceding one. Iterating through \(N\) proves (10), since every summand has weight at most \(4N\) by (9). When \(F(\mathbf1)=0\), the initial term is zero, and all states in (11) for \(r>0\) have strictly positive weight. \(\square\)

No input projector polynomial in \(L_0\) is needed. The triangular correction is what keeps the representative-weight bound linear in \(N\).

## What the estimate does not imply

In the research setting, apply the construction to the original conformal inclusion \(U\subset H\) in [the relative lifting criterion](relative-current-lift.md). It applies in particular to the conformal coefficient derivation \(F|_U\) obtained there. The later critical conformal deformation leaves the vertex products and \(L_0\) unchanged, so the constructed state zero modes retain their meaning.

The bound (10) does not meet the selected current-lifting threshold. If a generating subspace of \(U\) has weights at most \(s\), the relative version of [finite current compression](finite-current-compression.md) succeeds from a representative of weight at most \(W\) agreeing with the conformal coefficient derivation through \(N\) when

\[
N\ge s+W-1.
\tag{12}
\]

The universal bound \(W\le4N\) gives no such inequality. The new result removes physical finite-truncation density as an additional premise; it leaves the selected representative-weight problem intact.

There is a general dimension reason not to expect an improvement of this size for arbitrary linear maps. Suppose, separately, that

\[
\log\dim U_n=\alpha\sqrt n+o(\sqrt n),
\qquad
\log\dim H_n=\beta\sqrt n+o(\sqrt n),
\qquad \alpha,\beta>0.
\tag{13}
\]

If a sequence of cutoffs \(W_N\) gives surjectivity as in (10), then

\[
\dim H_{\le W_N}
\ge\sum_{r=0}^{N}\dim U_r\dim H_r
\ge\dim U_N\dim H_N.
\]

Taking logarithms along any subsequence on which \(W_N/N\) stays bounded gives

\[
\boxed{
\liminf_{N\to\infty}\frac{W_N}{N}
\ge\left(1+\frac\alpha\beta\right)^2.
}
\tag{14}
\]

If the ratio is unbounded there is nothing to prove. In the equal-exponent case, (14) gives the constant \(4\). This is a conditional dimension statement; equal central charges alone have not been substituted for the explicit growth hypotheses (13). It concerns all linear maps, whose dimension grows with \(N\), and does not obstruct better representatives for the finite-dimensional space of derivations. A successful selected improvement must use their Leibniz identities or another constraint absent from arbitrary matrix density.

## Global density with a higher-dimensional weight-zero space

Now work on \(H\) itself. Assume that \(H\) is nonnegatively integrally graded with finite-dimensional grades and a nondegenerate invariant form \(\beta_H\). Put \(B=H_0\) and define

\[
\lambda(b)=\beta_H(\mathbf1,b),
\qquad
P:B\longrightarrow B,\qquad P(b)=\lambda(b)\mathbf1.
\tag{15}
\]

No normalization of \(\beta_H(\mathbf1,\mathbf1)\) is imposed. The operator \(P\) is rank one because \(\beta_H|_B\) is nondegenerate. It need not be an idempotent: if the vacuum has zero norm, then \(P^2=0\).

Choose once and for all a finite state

\[
p=\sum_{h=0}^{K}p_h,\qquad p_h\in H_h,
\qquad o(p)|_B=P.
\tag{16}
\]

The rational holomorphic VOA under consideration supplies (16) through \(A_0(H)\cong\operatorname{End}_{\mathbb C}(B)\), the grade-zero case of the higher Zhu decomposition used in [finite current compression](finite-current-compression.md). The construction below only needs the single lift (16); \(K\) is fixed independently of \(N\).

For \(u,w\in H_r\), define \(A_u\) by (3), now using \(\beta_H\). It still has degree \(-r\). On \(H_r\), invariance gives

\[
\lambda(A_uv)=\beta_H(u,v),
\qquad
w_{-1}P A_uv=w\,\beta_H(u,v).
\tag{17}
\]

On \(H_{<r}\), the same operator is zero. Thus the inserted fixed operator \(P\) replaces the one-dimensional base-vacuum argument from (4).

First compress the two rightmost operators into

\[
D_r(u;p)=(-1)^r\sum_{h=0}^{K}\sum_{j\ge0}\frac1{j!}
\operatorname{Res}_z
\frac{(1+z)^{h+r}}{z^{r+1}}
Y_H(p_h,z)L_1^ju.
\tag{18}
\]

This is the generalized product \(p_h*_{r,0}^{0}L_1^ju\), summed with the adjoint coefficients. The physical composition identity gives

\[
o_{0,r}(D_r(u;p))=o(p)A_u
\quad\text{on }H_{\le r}.
\tag{19}
\]

Each homogeneous summand in (18) has weight at most \(h+2r-j\), so \(D_r(u;p)\in H_{\le K+2r}\). Next define

\[
\boxed{
G_r(w,u;p)=\operatorname{Res}_z
\frac{(1+z)^{2r}}{z^{2r+1}}
Y_H(w,z)D_r(u;p).
}
\tag{20}
\]

This is \(w*_{r,0}^{r}D_r(u;p)\). Applying the composition identity again yields

\[
\boxed{
o(G_r(w,u;p))|_{H_{\le r}}
=w_{-1}o(p)A_u|_{H_{\le r}}.
}
\tag{21}
\]

Equations (16)–(17) therefore identify (21) with the rank-one map \(w\beta_H(u,-)\) on \(H_r\) and zero on lower grades. The second residue adds at most \(3r\) to the weight of its second input, giving

\[
G_r(w,u;p)\in H_{\le K+5r}.
\tag{22}
\]

These formulas also hold for \(r=0\). Using dual bases for the nondegenerate form on each \(H_r\), the same triangular correction as in (11), now starting with the rank-one channels (20) at grade zero, proves

\[
\boxed{
H_{\le K+5N}\longrightarrow
\bigoplus_{r=0}^{N}\operatorname{End}_{\mathbb C}(H_r)
\quad\text{is surjective.}
}
\tag{23}
\]

In particular, the selected representative complexity from [finite current compression](finite-current-compression.md) obeys the explicit upper bound

\[
w_N(E)\le5N+K.
\tag{24}
\]

For a canonical torus derivation that remains outer, the strengthened [adjoint compression obstruction](adjoint-current-compression.md#a-stronger-finite-lifting-threshold) and (24) give

\[
2N-2s+3\le w_N(E)\le5N+K\qquad(N\ge s).
\tag{25}
\]

The global bound requires the fixed vacuum-line operator (16), whereas the coefficient bound (10) uses the already one-dimensional \(U_0\) and has no additive constant. The global bound still does not reach the adjoint lifting threshold \(W\le2N-2s+2\). The coefficient bound likewise does not reach its relative threshold in (12); no current lift is inferred from either density construction.
