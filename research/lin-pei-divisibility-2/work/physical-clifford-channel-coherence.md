# Physical Clifford coherence for the rank-two channel

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The [physical determinant-jet calculation](physical-determinant-jet.md) realizes the quadratic extension on each actual rank-two circle block, but excludes gluing all blocks through one linear evaluator. This note supplies a different, explicit coherence on the binary diagonal subgroup of an actual unimodular channel block. Integral creation and annihilation words in the tensor VOA produce Clifford operators. Their triangle relation supplies the missing crossed phase, their four-channel relation is coherent, and their volume operator retains the marked Bockstein.

This is a physical realization of the already specified quadratic cocycle on that subgroup. It does not extend the construction to every trace-zero matrix label, identify a full native collision map, or cancel the marked phase. In particular its auxiliary tensor-sector dimension is not substituted for the original critical rank.

## The actual channel hypothesis

Work on the odd-\(n\) conformal-line branch, with \(n\ge3\), and retain

\[
P=A_n,\qquad S(x,y)=\frac n{12}B(x,y),\qquad \nu=n/12.
\tag{1}
\]

Suppose \(S\) has an actual unimodular orthogonal summand \(W\subseteq P\) of rank \(r\). Choose an ordered basis \(p_1,\ldots,p_r\) of \(W\) and its \(S\)-dual basis \(w_1,\ldots,w_r\), so

\[
S(w_i,p_j)=\delta_{ij}.
\tag{2}
\]

These are the same data that supply the literal circle matrix units

\[
e_{ij}=p_i\otimes S(w_j,-)
\tag{3}
\]

in [the actual pairing channel](selected-circle-characteristic-ambiguity.md). Put \(e_i=e_{ii}\). The block identity is \(e_W=\sum_i e_i\); it is the full critical identity only if \(W=P\). No full residual pairing-rank premise is inferred.

## Integral two-state creation and annihilation

The [full conformal channel](full-dyadic-channel.md#the-entire-critical-pairing-channel) gives actual integral ordinary words with

\[
B_p\omega=np,
\qquad
B_w^\dagger x=\frac{B(w,x)}{12}\omega
\quad(x\in P).
\tag{4}
\]

Let \(E_2,E_n\) be the actual common-cutoff energy projectors. On the two-state free module

\[
Q_i=R\omega\oplus Rp_i\subseteq A,
\tag{5}
\]

define the actual finite ordinary operators

\[
\boxed{
c_i=n^{-1}B_{p_i}E_2,
\qquad
a_i=nB_{w_i}^\dagger E_n.
}
\tag{6}
\]

Only the odd unit \(n\) is inverted. Equations (2) and (4) give

\[
c_i\omega=p_i,\quad c_ip_i=0,
\qquad
a_ip_i=\omega,\quad a_i\omega=0.
\tag{7}
\]

Thus \(Q_i\) is preserved exactly, with no excursion through a discarded grade, and

\[
\boxed{c_i^2=a_i^2=0,\qquad a_ic_i+c_ia_i=I_{Q_i}.}
\tag{8}
\]

The reference line is \(R\omega\), not the VOA vacuum. These equations therefore do not replace the determinant-state evaluator \(h=d!\det B_P\) by a unit. They use the separate normalized conformal channel under its stated unimodularity hypothesis. No identification of a dual vacuum with the original vacuum is used.

Write

\[
N_i=c_ia_i,
\qquad Z_i=I-2N_i,
\qquad X_i=c_i+a_i.
\tag{9}
\]

All are integral physical operators on \(Q_i\). One has \(Z_i^2=X_i^2=I\) and \(Z_iX_i=-X_iZ_i\).

## Actual tensor Clifford operators

Inside the actual tensor VOA \(A^{\otimes r}\), take the finite sector

\[
\mathscr Q=Q_1\otimes_R\cdots\otimes_RQ_r.
\tag{10}
\]

Operators on different factors commute. Define

\[
\boxed{\Gamma_i=Z_1\cdots Z_{i-1}X_i.}
\tag{11}
\]

The factor \(X_i\) anticommutes with the sole factor \(Z_i\) occurring in \(\Gamma_j\) for \(j>i\). Hence direct multiplication gives

\[
\boxed{\Gamma_i^2=I,\qquad
\Gamma_i\Gamma_j=-\Gamma_j\Gamma_i\quad(i\ne j).}
\tag{12}
\]

This construction uses finite sums and products of actual tensor-mode words. It introduces no denominator at two and no formal Clifford representation detached from the state channel. The central operator

\[
z=-I_{\mathscr Q}
\tag{13}
\]

has order two over the characteristic-zero DVR and is nontrivial. Reduction of the operators modulo two would identify it with the identity and discard the phase; that reduction is not made in this realization.

## The binary diagonal cocycle is realized exactly

Let

\[
H_W=\left\{x=(x_1,\ldots,x_r)\in\mathbb F_2^r:
\sum_i x_i=0\right\}.
\tag{14}
\]

Its actual operator label is \(D_x=\sum_i x_i e_i\). These labels have zero trace modulo two. For support \(i_1<\cdots<i_s\), set

\[
U_x=\Gamma_{i_s}\cdots\Gamma_{i_1}.
\tag{15}
\]

Using (12) to reorder the product and cancel repeated generators gives the exact relation

\[
\boxed{
U_xU_y=z^{c_D(x,y)}U_{x+y},
\qquad
c_D(x,y)=\sum_{i<j}x_i y_j\pmod2.
}
\tag{16}
\]

This is precisely the restriction of the [quadratic bar cocycle](selected-quadratic-bar-extension.md) to these actual diagonal labels. It follows that

\[
U_x^2=z^{\binom{|x|}{2}},
\qquad
[U_x,U_y]=z^{\operatorname{Tr}(D_xD_y)}.
\tag{17}
\]

The second equality uses the even-parity condition in (14). Thus both the diagonal characteristic term and the crossed physical product are realized simultaneously by actual operators.

The normalization of the central sign is the group homomorphism

\[
\{I,z\}\longrightarrow(\tfrac12R)/R,
\qquad z\longmapsto2\nu.
\tag{18}
\]

No trace of the \(2^r\)-dimensional auxiliary sector is taken. Equation (18) retains the normalization of the original rank-two circle phase.

## The triangle and its four-channel coherence

For \(i<j\), let \(f_{ij}=e_i+e_j\) and

\[
u_{ij}=U_{f_{ij}}=\Gamma_j\Gamma_i.
\tag{19}
\]

For \(i<j<k\), equations (12) give

\[
\boxed{
u_{ij}^2=z,
\qquad u_{ij}u_{jk}=z\,u_{ik},
\qquad u_{jk}u_{ij}=u_{ik}.
}
\tag{20}
\]

The two overlapping edge lifts generate a quaternion group of order eight. Their nontrivial commutator has the actual physical contraction

\[
f_{ij}f_{jk}=e_j,
\qquad \operatorname{Tr}(e_j)=1
\tag{21}
\]

as its exponent. Thus the triangle correction is the retained crossed OPE term, not an arbitrarily adjoined sign. The underlying circle operators \(f_{ij},f_{jk}\) commute, while their quadratic lifts have this central commutator. This is exactly the extra structure unavailable in a mere pushout of their ordinary unit jets.

For four ordered distinct indices, the two triangle decompositions agree:

\[
\begin{aligned}
(u_{ij}u_{jk})u_{k\ell}
&=z^2u_{i\ell}=u_{i\ell},\\
u_{ij}(u_{jk}u_{k\ell})
&=z^2u_{i\ell}=u_{i\ell}.
\end{aligned}
\tag{22}
\]

More generally all higher associativity constraints hold because (16) is an actual operator multiplication law; its scalar formula obeys \(\delta c_D=0\). Thus this channel diagram has an explicit coherent triangle correction. There is no further quadruple associator to discard or normalize in this binary diagonal construction.

## A local evaluator change preserves its rank-two mark

The two distinguished rank-one evaluators in a fixed two-by-two block give cocycles

\[
c_i(X,Y)=\operatorname{Tr}(e_iXY),
\qquad c_j(X,Y)=\operatorname{Tr}(e_jXY).
\tag{23}
\]

Here the matrix entries lie in the residue field of characteristic two. For trace-zero block matrices

\[
X=\begin{pmatrix}a&b\\c&a\end{pmatrix},
\qquad Y=\begin{pmatrix}d&e\\f&d\end{pmatrix},
\]

their difference is \(bf+ce\). The explicit additive-bar cochain

\[
h_{ij}(X)=bc
\tag{24}
\]

satisfies \(\delta h_{ij}=c_i+c_j\). This is an actual matrix-entry contraction on the circle block. It vanishes on the block identity \(f_{ij}\), so the induced extension isomorphism preserves that chosen marked lift. On all binary diagonal labels, (24) is zero. These local changes therefore do not remove the triangle phase (20); the Clifford correction supplies the missing interaction between different channels.

## The block mark survives gluing

Suppose now \(r\) is even. The product of disjoint edge lifts has underlying operator label \(e_W\):

\[
\Omega_W=u_{12}u_{34}\cdots u_{r-1,r}.
\tag{25}
\]

Disjoint edges commute. Hence

\[
\boxed{\Omega_W^2=z^{r/2}.}
\tag{26}
\]

Under (18), its marked square is \(2\nu(r/2)=\nu r\pmod R\). When \(W=P\), this is exactly the original selected phase \(\nu d\), and the order-four marked lift persists when \(d\equiv2\pmod4\). For a proper summand it is only that block's marked value; no replacement of the full critical identity is made.

The operators \(\Gamma_i\) generally change conformal energy by \(\pm(n-2)\). More precisely, the total energy on this sector is

\[
H=2rI+(n-2)\sum_iN_i,
\qquad
\Omega_WH\Omega_W^{-1}=r(n+2)I-H.
\tag{27}
\]

Indeed, the volume operator exchanges every occupied and unoccupied state. Consequently (26) is not a new zero-mode index theorem or a symmetry preserving each critical energy space. It is a concrete coherence relation on the stated actual tensor sector. Neither its large dimension nor ordinary traces on that sector are used to infer divisibility of \(d\).

The result settles this bounded gluing problem positively: local rank-two quadratic phases on the binary diagonal channel admit actual nonlinear operator lifts with coherent triangle and quadruple relations, and the marked Bockstein is retained. What remains is a comparison encompassing general trace-zero labels and the full native collision source, with the required energy normalization. This construction supplies coherent transport, not arithmetic cancellation.
