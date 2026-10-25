# Trace moment obstruction and finite stress repair

Author derivation, 2026-10-25, continuing from `9030c89`. The [entry](../ENTRY.md) was reread in full. Changing from the Heisenberg trace to a current-free ordinary trace does not repair the actual stress descent on \(n\equiv2\pmod9\): every individual normalized trace with the stated integral low-grade multiplicities fails a model-independent norm condition. A linear combination of separately normalized traces has an additional second-moment parameter. Using that parameter gives a different rational all-input stress block whose components through state weight eight are actual elements of \(I\). They give a common \(K=\nu I/A\)-valued correction for every input of weight at most three through sewing degree two.

The bounded construction is not a solution with full conformal support. In particular, further Gram poles and the actual integral descent at larger state weights remain. This note neither excludes arbitrary intrinsic torsion corrections nor claims the full six-input kernel criterion is solved.

The inputs are the [first norm obstruction](stress-block-norm-obstruction.md), the [exact rational trace and Ward formula](stress-trace-two-jet.md), and the [simultaneous stress presentation](simultaneous-virasoro-relation.md). The accompanying [symbolic certificate](stress-trace-moment-certificate.py) computes universal rational functions; it does not scan VOA families or test their divisibility.

For intrinsic statements retain the standing conformal-line setting \(V_2=F\omega\), the coefficient DVR above three, \(3\nmid n\), and the actual lattices \(A\subseteq L=L^\#\subseteq U=A^\#\). Thus \(\omega\in I=A\cap\nu^{-1}U\), \(\nu=n/12\), and \(H_I=(\nu I+L)/A\).

## The low-grade parameters of one trace

Let an auxiliary trace have central charge \(c=24n\), a one-dimensional vacuum ground space, and nonnegative integer grading. Assume its Virasoro decomposition in grades at most two is

\[
\begin{array}{c|l}
0&\text{the vacuum},\\
1&r\text{ highest-weight-one vectors},\\
2&L_{-2}\mathbf1,\quad
r\text{ first descendants of those vectors},\quad
D-r-1\text{ highest-weight-two vectors}.
\end{array}
\tag{1}
\]

Here \(r,D\in\mathbb Z\), with nonnegative multiplicities for an ordinary auxiliary VOA. The same formulas make sense for integral virtual multiplicities. This covers in particular the ordinary traces of CFT-type auxiliaries with their usual semisimple positive-energy Virasoro decomposition. It does not assert this decomposition for an arbitrary logarithmic block.

Let \(P_h(a)\) be the top-line zero-mode functional of highest weight \(h\), \(F_1(a)\) the zero-mode trace on its first descendant line, and \(E(a)\) the zero-mode trace on the vacuum descendant line \(F\omega\). On a homogeneous positive vacuum-Virasoro state of weight \(b\),

\[
\begin{aligned}
F_1(a)&=P_1(a)+\frac{b-1}{2}
\bigl(bP_1(a)+P_1(L_1a)\bigr),\\
E(a)\omega&=(-1)^bL_{b-2}a.
\end{aligned}
\tag{2}
\]

The second identity follows by applying \([a_{b-1},L_{-2}]\) to the vacuum. These are finite mode identities; their [full derivation](stress-trace-two-jet.md) also includes the vacuum values and exact all-input Ward identities.

Normalize the trace by its vacuum character \(1+rQ+DQ^2+\cdots\). The first two positive-state coefficient functionals are

\[
\boxed{
\varphi_1=rP_1,\qquad
\varphi_2=(E-P_2)+DP_2+r(F_1-P_2)-r^2P_1.
}
\tag{3}
\]

Both are zero on the vacuum after including the normalization there. The rational representing vectors are denoted \(\psi_1,\psi_2\). The candidate correction is \(h_q=-\nu\psi_q\), \(\nu=n/12\).

The hypothesis \(h_q\in\widehat H_I\) forces \(3h_q\in\widehat L\), and \(3\nu\) is a unit when \(3\nmid n\). Thus every graded norm \(B(\psi_{q,b},\psi_{q,b})\) must be integral. This is a necessary condition for the actual correction, independent of the choice of integral model.

## Every individual trace fails on the indicated branch

Put

\[
\delta=v_3(40n+1).
\]

For \(n\equiv2\pmod9\), one has \(\delta\ge2\). The first coefficient in state weight two gives

\[
B(\psi_{1,2},\psi_{1,2})=\frac{r^2}{12n}.
\tag{4}
\]

The preceding weight-eight computation applies after replacing its Heisenberg multiplicity \(c\) by \(r\). It gives

\[
\boxed{v_3B(\psi_{1,8},\psi_{1,8})
=2v_3(r)-1-\delta}
\tag{5}
\]

for \(r\ne0\); the zero vector imposes no restriction. Therefore an integral first coefficient on this branch requires

\[
r=9a,\qquad a\in\mathbb Z.
\tag{6}
\]

The second coefficient in state weight two has norm

\[
B(\psi_{2,2},\psi_{2,2})
=\frac{(2D-r^2)^2}{12n}.
\tag{7}
\]

Under (6), its integrality requires

\[
D=3b,\qquad b\in\mathbb Z.
\tag{8}
\]

These necessary conditions contradict the weight-eight norm of the second coefficient. Here is the exact universal computation. Use the weight-eight basis and Gram matrix \(G_c\) in [the norm note](stress-block-norm-obstruction.md#the-first-sewing-coefficient-is-a-highest-weight-one-functional). In that basis, the rows in (3) are

\[
\begin{aligned}
p_1&=(7,7,14,21,21,28,105)^T,\\
p_2&=(14,24,44,60,80,108,384)^T,\\
v&=(0,35/2,0,0,10,18,96)^T,\\
u&=(0,32,26,24,88,116,456)^T,
\end{aligned}
\tag{9}
\]

where \(E-P_2=cv\) and \(F_1-P_2=u\). Thus

\[
f_2=cv+Dp_2+ru-r^2p_1,
\qquad
B(\psi_{2,8},\psi_{2,8})=f_2^TG_c^{-1}f_2.
\tag{10}
\]

Set

\[
\mathcal D(n)=(36n+23)(40n+1)(42n+17)(48n-1)(60n+11).
\tag{11}
\]

Substituting \(c=24n,r=9a,D=3b\) in (10) gives an exact identity

\[
\boxed{
B(\psi_{2,8},\psi_{2,8})
=\frac{3\mathcal P(n,a,b)}{4n\mathcal D(n)},
\qquad \mathcal P\in\mathbb Z[n,a,b],
}
\tag{12}
\]

with

\[
\mathcal P(n,a,b)\equiv b n(n+1)-n^3\pmod3.
\tag{13}
\]

Equations (9)–(10) specify the rational function completely; the certificate constructs \(\mathcal P\), proves that it is an integral polynomial, and verifies (13). For \(n\equiv-1\pmod3\), its reduction is one, independently of \(a,b\). All factors in (11) other than \(40n+1\) are units at three. Therefore

\[
\boxed{v_3B(\psi_{2,8},\psi_{2,8})=1-\delta<0.}
\tag{14}
\]

**Theorem.** On \(n\equiv2\pmod9\), no individual normalized auxiliary trace with the integral multiplicities (1) gives an \(H_I\)-valued correction through \(Q^2\), for any admissible integral model or self-dual midpoint. If its first coefficient fails (4) or (5), the obstruction is already at \(Q\). Otherwise (7) or (14) obstructs the second coefficient. The same statement holds for integral virtual multiplicities satisfying (3).

In particular, making the auxiliary current-free sets \(r=0\) and removes the first coefficient, but does not solve the problem. If \(3\nmid D\), (7) obstructs it in state weight two. If \(3\mid D\), (14) obstructs it in state weight eight. Thus the proposed replacement by a current-free holomorphic auxiliary trace is covered without any need to inspect its higher character coefficients.

This is a theorem about the indicated rational trace construction. It does not assert that the full intrinsic torsion Ward system is inconsistent, or that an eligible target exists for every parameter in the branch.

## The independent second moment of a mixture

Let \(\Psi_j\) be separately normalized trace blocks with parameters \(r_j,D_j\), and let \(\alpha_j\) be scalars with \(\sum_j\alpha_j=1\). Their linear combination is again a rational stress-Ward block with vacuum one. Define

\[
R=\sum_j\alpha_jr_j,\qquad
\overline D=\sum_j\alpha_jD_j,\qquad
S_2=\sum_j\alpha_jr_j^2.
\tag{15}
\]

On positive states its coefficients are

\[
\boxed{
\varphi_1=RP_1,\qquad
\varphi_2=(E-P_2)+\overline D P_2+R(F_1-P_2)-S_2P_1.
}
\tag{16}
\]

The second moment need not equal \(R^2\). Thus the theorem for one trace does not apply to such a mixture merely by replacing \(r,D\) with \(R,\overline D\).

There is an exact arithmetic test for this new direction. Substitute

\[
R=9a,\qquad \overline D=3b,\qquad S_2=3k
\tag{17}
\]

in the weight-eight norm of (16). Then

\[
B(\psi_{2,8},\psi_{2,8})
=\frac{3\mathcal P_{\mathrm{mix}}(n,a,b,k)}{4n\mathcal D(n)},
\qquad\mathcal P_{\mathrm{mix}}\in\mathbb Z[n,a,b,k],
\tag{18}
\]

and the exact reduction is

\[
\mathcal P_{\mathrm{mix}}
\equiv bk(n+1)+bn(n+1)+k^2-kn-n^3\pmod3.
\tag{19}
\]

At \(n\equiv-1\pmod3\), this becomes

\[
\boxed{\mathcal P_{\mathrm{mix}}\equiv(k-1)^2\pmod3.}
\tag{20}
\]

Consequently, on that branch, \(S_2\equiv3\pmod9\) can remove the leading obstruction that was unavoidable for one trace, where \(S_2=R^2\) forced \(k\equiv0\). Equation (20) is only the first residue condition; it does not by itself establish integrality at a higher valuation of \(40n+1\).

The exact rational pole is canceled by the stronger relation

\[
\boxed{615(\overline D-1)-209R-14S_2=0.}
\tag{21}
\]

Indeed, at \(c=-3/5\) the weight-eight null vector normalized to have \(L_{-2}^4\mathbf1\)-coefficient one has Zhu polynomial

\[
P_s(h)=\frac{h(4h-3)(5h-1)(20h+1)}{400}.
\tag{22}
\]

It satisfies \(E(s)=0\), \(F_1(s)=29P_1(s)\), and
\(P_2(s)/P_1(s)=615/14\). The functional (16) on this vector is precisely

\[
\frac3{200}\bigl(615(\overline D-1)-209R-14S_2\bigr).
\tag{23}
\]

The explicit inverse Gram matrix, or the rank-one pole calculation, then shows that (21) cancels its \(5c+3\) denominator. The certificate verifies (23) directly and verifies the canceled vector below.

## An actual finite correction

Choose

\[
R=\overline D=0,\qquad S_2=-615/14.
\tag{24}
\]

These moments are realized by an explicit finite linear combination of actual Virasoro-module trace blocks. Let

\[
\begin{aligned}
W_0&=L(c,0),& W_1&=W_0\oplus L(c,1),\\
W_2&=W_0\oplus L(c,1)^{\oplus2},&
W_3&=W_0\oplus L(c,2).
\end{aligned}
\tag{25}
\]

Their pairs \((r,D)\) are \((0,1),(1,2),(2,3),(0,2)\). Use the separately normalized trace blocks with coefficients

\[
\boxed{
\left(2-\frac{615}{28},\ \frac{615}{14},\ -\frac{615}{28},\ -1\right).
}
\tag{26}
\]

They sum to one and give (24). Every denominator in (26) is a unit at three. This is a linear combination of Virasoro-module traces; it is not asserted to be the ordinary trace of a holomorphic auxiliary VOA.

The first coefficient vanishes. The second is the functional

\[
\boxed{
\varphi_2=E-P_2+\frac{615}{14}(P_1-P_0).
}
\tag{27}
\]

It has zero vacuum value. By the exact identities in [the rational two-jet calculation](stress-trace-two-jet.md), it satisfies, on **every** rational state input,

\[
\varphi_2H=0,\qquad
\varphi_2\mathsf A=-2P_0P_2^{\mathrm{op}},\qquad
\varphi_2\mathsf B=-P_0P_2^{\mathrm{op}}.
\tag{28}
\]

Here \(P_2^{\mathrm{op}}\) denotes the local mode operator named \(P_2\) in the stress presentation, to distinguish it from the highest-weight-two functional. Let \(\psi_{2,b}\) represent (27) in vacuum Virasoro grade \(b\). For every \(3\nmid n\), these states through grade eight are actual elements of \(I\), as follows.

On the full target, the functional is composed with the orthogonal projection to its vacuum Virasoro summand. This projection commutes with all stress operators and fixes the vacuum functional, so (28) extends from that summand to every actual rational input. No integral preservation of the projection is used in the construction below.

For \(2\le b\le7\), solve the finite Gram system for (27) in the ordinary PBW basis. Every resulting coordinate has a denominator dividing the corresponding entry below, after multiplication by an integer unit at three if necessary:

| State weight | Common denominator |
| --- | --- |
| \(2\) | \(56n\) |
| \(3\) | \(112n\) |
| \(4\) | \(112n(60n+11)\) |
| \(5\) | \(56n(60n+11)\) |
| \(6,7\) | \(224n(42n+17)(48n-1)(60n+11)\) |

All are units at three. These are expressions in actual ordinary stress modes on the vacuum, hence belong to the ideal generated by \(\omega\), which is contained in \(I\). For example,

\[
\psi_{2,2}=\frac{205}{56n}\omega,
\qquad
\psi_{2,3}=-\frac{205}{112n}T\omega.
\tag{29}
\]

In weight eight, replace the final PBW state \(L_{-2}^4\mathbf1\) by the actual divided coordinate state

\[
w_4=L_{-2}^4\mathbf1/24\in A_8.
\tag{30}
\]

The rewritten coordinates have common denominator

\[
32n(36n+23)(42n+17)(48n-1)(60n+11),
\tag{31}
\]

again a unit at three. In particular the coefficient of \(w_4\) is

\[
\frac{41(1008n-5)}
{2n(36n+23)(42n+17)(48n-1)(60n+11)}.
\tag{32}
\]

All other weight-eight basis vectors are ordinary stress words. Also \(w_4\in I\): the ordinary stress acts trivially on \(A/I\), so \(L_0w_4=8w_4\) belongs to \(I\), and eight is a unit at three. Thus

\[
\boxed{\psi_{2,b}\in I_b\quad(2\le b\le8).}
\tag{33}
\]

The certificate constructs these vectors directly, checks their defining Gram equations, and checks that every displayed-basis denominator remains a unit for both nonzero residues of \(n\) modulo three. It can print all coordinates with `--show-vectors`.

## What the bounded construction solves

Set

\[
h_0=h_1=0,\qquad
h_{2,b}=-\nu\psi_{2,b}\in K_b=\nu I_b/A_b
\quad(b\le8).
\tag{34}
\]

This is an actual correction in the smaller allowed module, without a projection-glue premise. For every finite input in \(U\) of weight at most three, \(\mathsf A\) has output weight at most six and \(\mathsf B\) at most eight. Therefore (28), paired with the actual states (34), proves **both** inhomogeneous generator equations through \(Q^2\) on every such input. It also supplies the homogeneous translation equations whose input and output weights lie in the displayed truncation.

Equivalently, the full six-input relation map restricted to \((U_{\le3})^6\) has a common actual source functional furnished by (34). This is stronger than testing a few selected current/input pairs. It is still a bounded-input assertion: higher-pole currents or larger input weights can see higher components not controlled by (33).

The rational functional (27) has a completion in every conformal grade and satisfies the full rational stress identities there. Membership in \(I\) or \(H_I\) above weight eight has not been established. The present work therefore gives an actual finite simultaneous repair and identifies a new moment parameter that ordinary individual traces miss, while leaving the complete integral Ward lift and the selected arithmetic cancellation open.
