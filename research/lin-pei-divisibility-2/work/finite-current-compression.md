# Finite state compression and the cost of an outer derivation

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full for the continuation from `516ca1c`. This note proves that a conformal derivation with a finite zero-mode representative is a weight-one current, without assuming that the vacuum space is one-dimensional. It also gives a quantitative finite approximation criterion: an outer derivation must require representative weight growing at least linearly with the grade through which it is represented. The [canonical charge torus](joint-current-charge.md) supplies a specific derivation to which this alternative applies. These are author derivations, not independently reviewed results.

## Setting

Let

\[
H=\bigoplus_{j\geq0}H_j,
\qquad T=L_{-1},\qquad L=L_1,
\tag{1}
\]

be a vertex operator algebra with finite-dimensional homogeneous pieces. The argument does not require \(H_0=\mathbb C1\). For a finite state \(f=\sum_jf_j\), put

\[
o(f)=\sum_j(f_j)_{j-1}.
\tag{2}
\]

A conformal derivation \(E\) fixes the vacuum and the conformal vector and is a derivation of every vertex product. It commutes with every Virasoro mode.

The first theorem is

\[
\boxed{\quad E=o(f)\text{ for some finite }f\in H
\quad\Longrightarrow\quad E=u_0\text{ for some }u\in H_1.\quad}
\tag{3}
\]

In particular, replacing an actual current by a finite state with the same zero mode does not enlarge the space of conformal derivations. Local representations on successively larger finite truncations are a different assertion.

## The positive-weight Möbius decomposition

For every \(h\geq1\), the linear map

\[
LT:H_h\longrightarrow H_h
\tag{4}
\]

is invertible. To prove injectivity, suppose \(LTx=0\) with \(x\ne0\), and let \(k\) be maximal with \(L^kx\ne0\). Nonnegative grading gives \(0\leq k\leq h\). The \(\mathfrak{sl}_2\) commutator formula gives

\[
0=L^{k+1}Tx
=TL^{k+1}x+(k+1)(2h-k)L^kx
=(k+1)(2h-k)L^kx,
\tag{5}
\]

which is impossible. Finite dimensionality now proves invertibility.

Consequently, for \(j\geq2\),

\[
H_j=\ker(L:H_j\longrightarrow H_{j-1})\oplus TH_{j-1}.
\tag{6}
\]

Indeed, subtract \(T(LT)^{-1}Lf\) from any \(f\in H_j\), and use (4) to prove that the intersection is zero. This proof allows nonzero \(LH_1\subset H_0\), so it does not silently assume a strong CFT-type Möbius decomposition.

Since

\[
o(Ta)=-(\operatorname{wt}a)o(a),
\tag{7}
\]

repeated use of (6) rewrites the zero mode of every finite state of positive weight as

\[
o(f)=u_0+\sum_{j=2}^{W}o(q_j),
\qquad u\in H_1,\quad q_j\in H_j,\quad Lq_j=0,
\tag{8}
\]

where \(W\) bounds its state weights. If \(o(f)1=0\), its weight-zero component is zero: positive-weight zero modes kill \(1\), whereas \((f_0)_{-1}1=f_0\). Thus (8) applies to every representative in (3).

## An explicit finite projection

On grade-preserving operators define

\[
\mathcal C(A)=[T,[L,A]].
\tag{9}
\]

For a quasiprimary \(q_j\) with \(j\geq2\), the mode commutators give

\[
[L,(q_j)_{j-1}]=(j-1)(q_j)_j,
\qquad
\mathcal C(o(q_j))=-j(j-1)o(q_j).
\tag{10}
\]

For an arbitrary \(u\in H_1\),

\[
[L,u_0]=(Lu)_0,
\qquad [T,(Lu)_0]=0,
\qquad \mathcal C(u_0)=0.
\tag{11}
\]

The first equality permits a nonscalar \(Lu\in H_0\). Define

\[
P_W(x)=\prod_{j=2}^{W}\left(1+\frac{x}{j(j-1)}\right),
\qquad P_1(x)=1.
\tag{12}
\]

Equations (8)–(11) show that

\[
P_W(\mathcal C)o(f)=u_0.
\tag{13}
\]

If \(o(f)=E\) is a conformal derivation, then \(\mathcal C(E)=0\), so the left side of (13) is \(E\). This proves (3). No limit of states or operators is involved.

The resulting \(u_0\) preserves the conformal vector because it equals \(E\). In the simple setting of the [torus-lifting problem](current-torus-lift.md#the-exact-current-condition), the established identity \(u_0\omega=-T^2L_1u/2\) and \(\ker(T^2|_{H_0})=\mathbb C1\) then make \(L_1u\) scalar. Thus the theorem supplies the actual current required by that problem, rather than merely a derivation of the underlying vertex algebra.

## A finite approximation criterion

Assume now that \(H\) is generated as a vertex algebra by homogeneous states of weights at most \(s\), with the conformal vector included among them. We may take \(s\geq2\).

**Proposition.** Suppose \(E\) is a conformal derivation and a finite state \(f\) of weight at most \(W\geq1\) satisfies

\[
o(f)|_{H_{\leq N}}=E|_{H_{\leq N}},
\qquad N\geq s+W-1.
\tag{14}
\]

Then \(E\) is a weight-one current zero mode on all of \(H\).

The bound follows from a simple locality property of (9). If a grade-preserving operator \(A\) vanishes on \(H_{\leq N}\), then \([L,A]\) vanishes there as well, and

\[
\mathcal C(A)|_{H_{\leq N-1}}=0.
\tag{15}
\]

Thus \(\mathcal C^k(A)\) vanishes through grade \(N-k\). Apply this to \(A=E-o(f)\). Equality on the vacuum makes \(f_0=0\), so (13) applies. Since \(\deg P_W=W-1\),

\[
\bigl(E-u_0\bigr)|_{H_{\leq N-W+1}}=0.
\tag{16}
\]

By (14), the two operators agree on a generating set. Both are derivations of the underlying vertex algebra: this holds for every zero mode \(u_0\). Their agreement therefore propagates through every iterated vertex product. In particular they agree on the conformal vector, and \(E=u_0\) globally.

This criterion retains the relation between the state-weight bound and the tested grade. Equality on a generating set alone is insufficient when the proposed representative is a general zero mode, since that operator need not itself be a derivation before the projection (13).

## Linear growth forced by an outer torus direction

In the rational setting, higher Zhu density supplies finite zero-mode representatives on each finite grade truncation. Define the selected complexity

\[
w_N(E)=\min\left\{W:
E|_{H_{\leq N}}=o(f)|_{H_{\leq N}}
\text{ for some }f\in H_{\leq W}\right\}.
\tag{17}
\]

The finite-dimensional higher Zhu decomposition is the input here; see the statement recalled as [Han, Theorem 2.2](https://arxiv.org/html/2606.05854v5). We use it for the actual rational VOA, not for an arbitrary module-valued derivation. The integers \(w_N(E)\) are finite and nondecreasing in \(N\).

For a nonzero outer conformal derivation, (14) yields the quantitative obstruction

\[
\boxed{\qquad w_N(E)\geq N-s+2\qquad(N\geq s).\qquad}
\tag{18}
\]

Indeed, a representative with \(W\leq N-s+1\) would satisfy (14). Thus any sublinear bound on the selected representative weight, or even one sufficiently favorable finite bound, supplies the missing current lift. Finite generation and density alone give no such estimate.

There is also an exact boundedness criterion:

\[
E\text{ is a current zero mode}
\quad\Longleftrightarrow\quad
\sup_N w_N(E)<\infty.
\tag{19}
\]

One implication uses a weight-one representative. For the converse, choose a common bound \(W\). The sets

\[
X_N=\{f\in H_{\leq W}:o(f)|_{H_{\leq N}}=E|_{H_{\leq N}}\}
\tag{20}
\]

are nested nonempty affine subspaces of one finite-dimensional space. Their dimensions eventually stabilize, at which point the inclusions are equalities. Their intersection therefore contains a finite exact representative, to which (3) applies. Proposition (14) gives the stronger explicit bound (18).

For the integral torus direction with nonzero form character constructed in [joint-current-charge.md](joint-current-charge.md), an actual current lift would contradict the real-spectrum anomaly theorem. Consequently, a remaining non-CFT completion forces that particular integral derivation to obey (18). This is a restriction on a canonical selected derivation, not a claim that the entire finite higher Zhu algebra needs an unbounded number of generators.

## The topology of a moving tail

Coefficientwise convergence of states does not supply the estimate in (14). For any \(u\in H_1\) with \(u_0\ne0\), the finite states

\[
f_W=\frac{(-1)^{W-1}}{(W-1)!}T^{W-1}u\in H_W
\tag{21}
\]

satisfy

\[
f_W\longrightarrow0\text{ in }\prod_{j\geq0}H_j,
\qquad o(f_W)=u_0\text{ for every }W.
\tag{22}
\]

Thus continuity of the zero-mode map on each fixed homogeneous piece does not control a tail whose support moves with \(W\). Each state in (21) is finite, so allowing pointwise finite sums of zero modes does not remove this example. It does not contradict innerness; its fixed operator is already inner. It identifies the estimate a completed approximation argument has to provide.

[Han, Theorem 2.7](https://arxiv.org/html/2606.05854v5) states innerness under the CFT-type hypothesis. The theorem is not being extended here by dropping that hypothesis or by passing from componentwise state convergence to operator convergence. The finite projection (13) is proved directly, while the universal existence of a representative meeting (14) remains open.

## The coefficient version

For the original conformal base \(U\subset H\), let \(F:U\to H\) be a grading-preserving module-valued derivation with \(F(\omega)=0\). It intertwines the Virasoro modes. The same proof applies to a finite right-intertwining zero-mode representative

\[
F=o_{H,U}(f),\qquad
o_{H,U}(f)(a)=\sum_j(f_j)_{j-1}a\quad(a\in U),
\tag{23}
\]

where the products are those of the actual extension. Replace (9) by the corresponding relative operator on \(\operatorname{Hom}(U,H)\):

\[
\mathcal C_{H,U}(A)
=T_H(L_1^H A-A L_1^U)
-(L_1^H A-A L_1^U)T_U.
\tag{24}
\]

The same commutator identities give (10)–(13). Therefore (23) implies \(F=u_0|_U\) for an actual \(u\in H_1\). If \(U\) has generators in weights at most \(s\), the same inequality \(N\geq s+W-1\) is sufficient when (23) holds only on \(U_{\leq N}\). Equality on generators propagates because both maps are module-valued derivations. No higher Zhu approximation theorem with coefficients is assumed to establish the existence of these finite representatives.

The [relative current-lifting system](relative-current-lift.md) remains an alternative way to obtain such a current. Semisimplicity of finite Zhu algebras with coefficients only gives innerness modulo the corresponding coefficient circle subspace: [Qi, arXiv:2108.06566v2, Proposition 2.23 and Remark 2.25](https://arxiv.org/pdf/2108.06566v2). This is not the physical finite-truncation equality in (23).

Conformality alone does not repair that distinction. In the ordinary \(L_0\)-graded coefficient module, the relation \((L_0+T)w\in O_N(H)\) and the coefficient Zhu commutator formula imply

\[
[\omega]*_N[w]-[w]*_N[\omega]=0
\qquad\text{for every }[w]\in A_N(H).
\tag{25}
\]

See the definitions and Lemma 2.18 in the same source. Thus the equation \(F(\omega)=0\) imposes no further restriction on an implementer obtained only in that quotient. The needed improvement is an actual representative as in (23), with the stated weight control, or a solution of the relative current system. No general coefficient cohomology vanishing is inferred.
