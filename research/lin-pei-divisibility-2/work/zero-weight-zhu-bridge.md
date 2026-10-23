# The finite Zhu obstruction to ground-state generation

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This continuation from `516ca1c` reread the [entry](../ENTRY.md) in full. It gives a finite algebra formulation of two different missing steps in the [four-point generation route](zero-weight-monodromy-route.md). One quotient detects three-point blocks invisible on ground spaces; a separate summand detects positive-weight intermediate channels. Their descriptions are exact. Neither vanishing follows from the rationality input used here. The deductions below are author derivations, without a separate review.

## The finite algebra

Let \(U\) be the strongly rational CFT-type base used in the structural route, and assume every simple \(U\)-module has nonnegative conformal weight. Write \(M_i\) for its simple modules, \(h_i\) for their lowest weights, and \(T_i=(M_i)_{h_i}\) for their lowest spaces. Put

\[
A=A(U),\qquad
Z=\{i:h_i=0\},\qquad
e=\sum_{i\in Z}e_i,\qquad
Q=eAe.
\tag{1}
\]

Here \(e_i\) is the central idempotent of the simple block \(\operatorname{End}(T_i)\). Since \([\omega]\) acts on that block by \(h_i\),

\[
Q\cong A/([\omega])
\cong\bigoplus_{i\in Z}\operatorname{End}(T_i).
\tag{2}
\]

For a module \(X\), use the ordinary Frenkel–Zhu bimodule \(A(X)=X/O(X)\). This is the construction denoted \(\mathbf A_0(X)\) by Dong–Ren; its defining quotient does not separately impose \((L(-1)+L(0))X=0\).

The rational Frenkel–Zhu comparison is

\[
\mathcal I\binom{M_j}{X\ M_i}
\xrightarrow{\sim}
\operatorname{Hom}_{A}
\bigl(A(X)\otimes_A T_i,T_j\bigr).
\tag{3}
\]

For irreducible \(X\), it yields the bimodule decomposition

\[
A(X)\cong
\bigoplus_{i,j}N_{Xi}^{j}\,T_j\otimes T_i^*.
\tag{4}
\]

These are [Dong–Ren, Theorem 4.4 and Corollary 4.6](https://arxiv.org/html/1302.6357), specialized to \(n=s=t=0\). Their Section 4 assumes rationality and \(C_2\)-cofiniteness before these statements; these hypotheses hold here. Equation (3) uses the first input as the bimodule, the second input as its right-side lowest space, and the output as its left-side lowest space.

## The three-point quotient

Fix a simple \(X\) with \(h_X=0\), and define

\[
P_X=eA(X)e,\qquad
R_X=Q\,\operatorname{im}(X_0\longrightarrow P_X)\,Q,
\qquad
D_X=P_X/R_X.
\tag{5}
\]

For \(i,j\in Z\), adjunction and (3) identify the intertwining space with

\[
\mathcal I\binom{M_j}{X\ M_i}
\cong
\operatorname{Hom}_{Q-Q}
\bigl(P_X,\operatorname{Hom}_{\mathbb C}(T_i,T_j)\bigr).
\tag{6}
\]

On a ground vector \(x\in X_0\), the map associated to an intertwining operator \(\mathcal Y\) is

\[
x\otimes u\longmapsto
\mathcal Y(x)_{-1}u
\in T_j,
\qquad u\in T_i.
\tag{7}
\]

All three conformal weights are zero, so this is exactly the restriction of its three-point function to the three ground spaces, with the output paired against \(T_j^*\).

A \(Q\)-bimodule map vanishes on the image of \(X_0\) if and only if it vanishes on \(R_X\). Hence (6) gives the exact identification

\[
\boxed{
\operatorname{Hom}_{Q-Q}
\bigl(D_X,\operatorname{Hom}_{\mathbb C}(T_i,T_j)\bigr)
\cong
\ker\left[
\mathcal I\binom{M_j}{X\ M_i}
\longrightarrow
\operatorname{Hom}_{\mathbb C}(X_0\otimes T_i,T_j)
\right].}
\tag{8}
\]

Every simple \(Q\)-bimodule has the form \(T_j\otimes T_i^*\). Semisimplicity therefore proves

\[
\boxed{D_X=0
\quad\Longleftrightarrow\quad
\text{every restriction in (8) is injective}.}
\tag{9}
\]

Thus ordinary module generation by \(X_0\) is not the statement required here: the precise target is generation of the compressed bimodule \(P_X\) by that ground space. The quotient \(D_X\) measures the remaining three-point failure, including its multiplicity in each pair of zero-weight simple blocks.

## The positive intermediate summand

For simple zero-weight \(X,Y\), there is a second obstruction even at the level of finite bimodules. Put \(f=1-e\) and \(A_+=fAf\). The central decomposition \(A=Q\oplus A_+\) gives the canonical direct sum

\[
\begin{aligned}
e\bigl(A(X)\otimes_A A(Y)\bigr)e
&\cong P_X\otimes_QP_Y\ \oplus\ K_{X,Y},\\
K_{X,Y}
&=eA(X)f\otimes_{A_+}fA(Y)e.
\end{aligned}
\tag{10}
\]

No choice of an intertwining basis or tensor comparison is needed for (10). Inserting (4), and contracting \(T_k^*\otimes_A T_l\cong\delta_{kl}\mathbb C\), computes the multiplicity of \(T_j\otimes T_i^*\) in \(K_{X,Y}\):

\[
\boxed{[K_{X,Y}:T_j\otimes T_i^*]
=\sum_{h_k>0}N_{Xk}^{j}N_{Yi}^{k},
\qquad i,j\in Z.}
\tag{11}
\]

The two factors are the fusion multiplicities of the ordered channel \(M_i\xrightarrow{Y}M_k\xrightarrow{X}M_j\). The compression through \(Q\) retains only zero-weight \(M_k\); \(K_{X,Y}\) contains every positive-weight channel with zero-weight endpoints.

The remark following Dong–Ren's Corollary 4.6 also gives \(A(X\boxtimes Y)\cong A(X)\otimes_AA(Y)\), using tensor associativity under the hypotheses of their Theorem 4.2. For this note only the resulting bimodule multiplicities are used. That remark does not identify a particular ground-state OPE map with a tensor comparison or provide the required compatibility with the physical four-point connection.

Consequently the relations \(D_X=D_Y=0\) concern generation inside the first summand of (10). They do not set the second summand to zero, and they alone do not establish four-point ground generation.

## An exact fusion-closure criterion

Rigidity turns (11) into a useful equivalence:

\[
\boxed{
K_{X,Y}=0\text{ for all zero-weight simple }X,Y
\quad\Longleftrightarrow\quad
\text{the zero-weight simples are fusion closed}.}
\tag{12}
\]

If the zero-weight simples are fusion closed, every \(Y\boxtimes M_i\) with \(h_Y=h_i=0\) has only zero-weight summands, so (11) vanishes.

Conversely, suppose \(h_Y=h_i=0\), \(h_k>0\), and \(N_{Yi}^k>0\). The contragredient \(Y^*\) still has weight zero. Set \(X=Y^*\) and \(j=i\). Rigid duality gives

\[
N_{Y^*k}^{i}=N_{Yi}^{k},
\tag{13}
\]

so the corresponding contribution to (11) is \((N_{Yi}^{k})^2>0\). Thus at least one \(K_{Y^*,Y}\) is nonzero. This proves the reverse implication without a positivity assumption on categorical dimensions.

In particular, replacing \(A\) by its zero-central-character quotient \(Q\) does not make the Zhu tensor comparison stay inside the zero-weight sector automatically. Doing so for all zero-weight inputs is already equivalent to the substantive fusion-closure assertion in (12).

## The four-point degree connection

For the zero-weight external quadruple \((M_j^*,X,Y,M_i)\), consider the boundary channel that first fuses \(Y\) with \(M_i\). The contribution of this boundary to the negative degree of the physical coinvariant bundle is

\[
b_{X,Y;j,i}
=\sum_{h_k>0}h_k\,N_{Xk}^{j}N_{Yi}^{k}.
\tag{14}
\]

This is the factorization term in the [physical degree formula](zero-weight-parabolic-section.md). Nonnegative conformal weights imply

\[
b_{X,Y;j,i}=0
\quad\Longleftrightarrow\quad
e_jK_{X,Y}e_i=0.
\tag{15}
\]

Thus \(K_{X,Y}\) is a finite encoding of the same positive intermediate channels that force negative physical degree. The numerical degree also records their actual conformal weights, while the bimodule records their multiplicities. Vanishing of every \(K_{X,Y}\) is equivalent to degree zero for every zero-weight external quadruple, because the degree is the negative sum of three nonnegative boundary contributions.

Generic surjectivity of all the physical four-point ground maps would force this degree-zero condition by the determinant argument. It would also force \(D_X=0\): insert a vacuum as the fourth label and use propagation of vacua to recover (8). These are two distinct necessary finite conditions for that geometric generation claim.

## The remaining mode range

There is a concrete reason why ordinary module generation does not immediately prove (9). For homogeneous \(a\in U_r\), the left and right Zhu actions give

\[
[a]*[x]-[x]*[a]
=\sum_{m\ge0}\binom{r-1}{m}[a_mx].
\tag{16}
\]

The \(a_0x\) term can therefore be replaced by bimodule actions and terms of strictly lower conformal weight. The circle relations and a left action similarly reduce \(a_{-n}x\), \(n\ge1\), by induction on the resulting weight. For a weight-raising mode, the range not covered by these reductions is

\[
1\le m\le r-2.
\tag{17}
\]

This range is empty for a generator of weight at most two, but starts with \(a_1x\) for a weight-three generator. A global reduction using a chosen generating set must also justify the relevant module-spanning statement. Rational semisimplicity by itself supplies neither that missing reduction nor the fusion closure in (12).

The finite target is consequently precise: control \(D_X\) to prove three-point ground detection, and control the positive intermediate summands \(K_{X,Y}\) to connect zero-central-character compression with the four-point degree obstruction. These source-based identifications do not yet prove either required vanishing in the unrestricted case.

## Continuation

The [actual-extension analysis](extension-ground-obstruction.md) shows why the constant block supplied by extension multiplication does not yet establish these vanishings. Its positive-grade OPE image is isotropic, and local induction discards actual zero-energy nonlocal modules whose dual pairs return to the local sector. The [induction note](zero-weight-induction-defect.md) computes the return multiplicity and a finite sufficient condition for its absence on the relevant support. Under the standing finite-symmetry theorem, universal \(K\)-vanishing is already equivalent to strict positivity, because fusion closure makes the zero-weight sector Tannakian.
