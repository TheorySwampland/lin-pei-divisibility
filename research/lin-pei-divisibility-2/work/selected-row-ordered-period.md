# The selected ordered row and its individual nodal period

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read in full for batch 36 from `47c991a`. The individual nodal periods of the selected quadratic row and its remainder have exact finite matrix formulas. Their order-independent part is a weighted trace of actual Virasoro words and is determined by the character through the critical grade. Their remaining ordered part is an explicit trace-zero row operator; it is not determined by the characteristic polynomial alone.

Reversing the existing ordered basis supplies a second actual row, without changing the selected operator or the critical lattice. A finite Virasoro trace inequality implies that at least one of these two orders has both the selected row and the retained remainder individually detected. The exact source identity and the original evaluator are preserved, while the changed zero-evaluator row remains explicit.

## The selected finite operator

Retain odd \(n\ge3\), \(P=A_n\), \(d=\operatorname{rank}P\), \(\nu=n/12\), and the actual normalized-pairing conductor \(\mu\). To distinguish the selected operator from translation, write

\[
\boxed{
\mathsf T=\mathcal K_n^\circ=aM+bI,
\qquad
M=L_{-2}L_2|_P,
\qquad
a=8n+3,\quad b=27n^2+6n.
}
\tag{1}
\]

This is the actual balanced ordinary-mode operator from the [selected characteristic calculation](selected-relative-characteristic.md). Let

\[
G=G_n=(-1)^n\sum_{r\ge0}L_{-1}^{(r)}L_1^{(r)},
\qquad g=\operatorname{Tr}_P G.
\tag{2}
\]

The [raw row detector](quadratic-row-nodal-detector.md) proves that \(g\ne0\), and computes every raw top product using this actual integral Möbius operator. In particular, for odd \(n\), \(g\) is a negative integer.

Fix the original ordered basis \(p_1,\ldots,p_d\), its actual \(B\)-dual basis \(u^i\), and the integral \(w_i\) with \(S(w_i,p_j)=\mu\delta_{ij}\). The following formulas keep this order until an explicit reversal is specified.

## An exact ordered normal form

For a matrix \(X=(x_{ki})\), with \(Xp_i=\sum_kx_{ki}p_k\), define the actual ordered row endomorphism

\[
Q_{<}(X)=\sum_i\sum_{j>i}
\bigl(x_{jj}Xp_i-x_{ji}Xp_j\bigr)\otimes u^i.
\tag{3}
\]

Introduce the integral matrix operation

\[
\boxed{
R_{<}(X)
=\operatorname{diag}\!\left(\sum_{j>i}x_{jj}\right)
-\sum_{j>i}x_{ji}E_{ji}.
}
\tag{4}
\]

It is linear in \(X\), and direct multiplication gives

\[
\boxed{Q_{<}(X)=XR_{<}(X).}
\tag{5}
\]

The basis-dependent matrices in (4) are actual row endomorphisms in \(P\otimes U_n\). They are not being declared uncolored integral mode words on a channel where such a declaration has not been established.

Let

\[
D_{<}=\operatorname{diag}(d-1,d-2,\ldots,0),
\qquad R_M=R_{<}(M).
\]

Since \(R_{<}(I)=D_{<}\), the specific operator (1) has the finite quadratic normal form

\[
\boxed{
Q_{<}(\mathsf T)
=a^2MR_M+ab(MD_{<}+R_M)+b^2D_{<}.
}
\tag{6}
\]

Put

\[
\boxed{F_{<}=\operatorname{Tr}(GQ_{<}(\mathsf T)).}
\tag{7}
\]

Equation (6) computes it using the actual matrix entries of \(M\) and \(G\). An equivalent pairwise formula, useful for a specified basis, is

\[
\boxed{
F_{<}
=\sum_{i<j}
\left(t_{jj}(G\mathsf T)_{ii}
-t_{ji}(G\mathsf T)_{ij}\right).
}
\tag{8}
\]

No invariant-pairing scalar has replaced the raw OPE contraction in these formulas.

## The two individual periods

Let \(t_{\mathsf T}^{<}=Q_{<}(\mathsf T)/n\) denote the actual original-source row under the \(B\)-endomorphism identification. Keep

\[
t_0=\sum_i p_i\otimes u^i,
\qquad
s_{\mathsf T}^{<}=t_0-2n t_{\mathsf T}^{<},
\]
\[
c_{\mathsf T}^{\mu,<}=4\mu t_{\mathsf T}^{<},
\qquad
c_s^{\mu,<}=4\mu s_{\mathsf T}^{<}.
\tag{9}
\]

Both lifted rows belong to the actual \(C\)-source: the first is the established conductor lift, and the second follows from it and the literal lift of \(4\mu t_0\). This does not turn a \(4\mu\)-relation into a four-relation when \(\mu\) is a nonunit.

Write \(\mathsf B_n=(2n+1)!/(n!)^2\), with the endpoint orientation \(\Delta=G(\infty)-G(0)\). The exact raw top scalars and nodal periods are

\[
\boxed{
\begin{aligned}
F_{\rm top}(c_{\mathsf T}^{\mu,<})
&=\frac{4\mu}{n}F_{<},\\
F_{\rm top}(c_s^{\mu,<})
&=4\mu(g-2F_{<}),
\end{aligned}}
\tag{10}
\]

\[
\boxed{
\begin{aligned}
\Pi(c_{\mathsf T}^{\mu,<})
&=\frac{(-1)^n4\mu}{n\mathsf B_n}F_{<},\\
\Pi(c_s^{\mu,<})
&=\frac{(-1)^n4\mu}{\mathsf B_n}(g-2F_{<}).
\end{aligned}}
\tag{11}
\]

These compute the two specific rows in the given order. The first is detected exactly when \(F_{<}\ne0\); the remainder is detected exactly when \(2F_{<}\ne g\). Their source combination remains

\[
\boxed{
2n\Pi(c_{\mathsf T}^{\mu,<})+\Pi(c_s^{\mu,<})
=\frac{(-1)^n4\mu}{\mathsf B_n}g.
}
\tag{12}
\]

The nonzero right side is the actual coevaluation period. Neither the vanishing selected energy of the remainder nor a characteristic congruence evaluates the separate factors in (11).

## Reversal separates the canonical trace from the ordered defect

Reverse the same basis and its duals. Denote the resulting row, expressed back in the original basis, by \(Q_{>}(X)\). Its column \(i\) sums over \(j<i\). Thus

\[
R_{<}(X)+R_{>}(X)=(\operatorname{Tr}X)I-X,
\]

and the exact integral row identity is

\[
\boxed{
Q_{<}(X)+Q_{>}(X)
=(\operatorname{Tr}X)X-X^2.
}
\tag{13}
\]

For the selected operator put

\[
\boxed{
W=(\operatorname{Tr}\mathsf T)\operatorname{Tr}(G\mathsf T)
-\operatorname{Tr}(G\mathsf T^2).
}
\tag{14}
\]

Then

\[
\boxed{F_{<}+F_{>}=W.}
\tag{15}
\]

This is the order-independent weighted trace. The exact remaining ordered datum is

\[
\mathcal A_{<}
=2Q_{<}(\mathsf T)
-(\operatorname{Tr}\mathsf T)\mathsf T+\mathsf T^2,
\qquad A_{<}=\operatorname{Tr}(G\mathcal A_{<}).
\tag{16}
\]

It satisfies

\[
\boxed{
\operatorname{Tr}\mathcal A_{<}=0,
\qquad 2F_{<}=W+A_{<},
\qquad \mathcal A_{>}=-\mathcal A_{<}.
}
\tag{17}
\]

There is no division by two in the actual row identity. Numerically, (11) can equivalently be written

\[
\boxed{
\begin{aligned}
\Pi(c_{\mathsf T}^{\mu,<})
&=\frac{(-1)^n2\mu}{n\mathsf B_n}(W+A_{<}),\\
\Pi(c_s^{\mu,<})
&=\frac{(-1)^n4\mu}{\mathsf B_n}(g-W-A_{<}).
\end{aligned}}
\tag{18}
\]

The trace-zero row \(\mathcal A_{<}\) cannot be erased: its weighted trace \(A_{<}\) is precisely what distinguishes the two individual nodal periods from their canonical sum.

For example, exchanging adjacent basis positions \(i,j\) changes only their mutual ordered pair. If \(H=G\mathsf T\), the exact change is

\[
\boxed{
F_{<}-F_{\rm swap}
=t_{jj}H_{ii}-t_{ji}H_{ij}
-t_{ii}H_{jj}+t_{ij}H_{ji}.
}
\tag{19}
\]

This supplies a finite update using actual matrix entries. A character-only calculation of \(W\) does not determine (19) or the originally fixed \(A_{<}\).

## The canonical weighted trace is strictly nonzero

The companion [finite Virasoro trace calculation](selected-mobius-weighted-trace.md) computes (14) from the character through grade \(n\). In particular, with

\[
m_1=\operatorname{Tr}M,
\qquad g_j=\operatorname{Tr}(GM^j)\quad(j=0,1,2),
\qquad g_0=g,
\]

the exact finite formula is

\[
\boxed{
W=a^2(m_1g_1-g_2)
+ab\bigl(m_1g_0+(d-2)g_1\bigr)
+b^2(d-1)g_0.
}
\tag{20}
\]

These are traces of simultaneous actual operator products. Separate eigenvalue lists for \(G\) and \(M\) cannot replace them.

There is also a strict inequality, obtained from a finite positive Virasoro adjoint form through the required cutoff. This form is constructed using the universal finite descendant Gram matrices at central charge \(24n\), rather than assuming that the whole VOA is unitary. In that form,

\[
A=-G=\sum_r(L_1^{(r)})^\dagger L_1^{(r)}\ge I,
\qquad M=L_2^\dagger L_2\ge0,
\qquad \mathsf T\ge bI.
\tag{21}
\]

For \(d\ge2\), the operator \(\mathsf T((\operatorname{Tr}\mathsf T)I-\mathsf T)\) is at least \(b^2(d-1)I\). Therefore

\[
\boxed{
-W\ge b^2(d-1)(-g)>-g>0,
\qquad d\ge2.
}
\tag{22}
\]

No commutation of \(G\) with \(\mathsf T\) is used: the trace of a positive operator times \(A\) is nonnegative. The finite Gram proof and the terminating character-trace recursion are recorded in the companion calculation.

## An actual order detecting both individual rows

For \(d\ge2\), the two numbers \(F_{<}\) and \(F_{>}=W-F_{<}\) cannot both belong to

\[
\{0,g/2\}.
\tag{23}
\]

Otherwise their sum would be one of \(0,g/2,g\), contradicting (22). Consequently the following finite rule chooses an actual ordered representative for which both periods in (11) are nonzero:

* Keep the given order if \(F_{<}\ne0\) and \(2F_{<}\ne g\).
* Otherwise reverse that order.

The test uses exact actual matrix traces. Reversal permutes the same integral basis; it introduces no denominator, no new carrier and no altered selected operator. It yields

\[
\boxed{
\Pi(c_{\mathsf T}^{\mu,*})\ne0,
\qquad
\Pi(c_s^{\mu,*})\ne0.
}
\tag{24}
\]

Thus both chosen actual rows separately obstruct the first ordinary-current residual equation. This is stronger than detecting only their coevaluation combination. It is not a claim that both were already nonzero for an arbitrary previously fixed order; their original values are the exact formulas (11) and (18).

If \(d=1\), the quadratic row is zero, \(Q_{<}=0\), and the remainder is the coevaluation. Then only the latter is detected. The case relevant to the residual even-rank dyadic branch has \(d\ge2\).

## The source change is retained exactly

When reversal is used, keep the actual row difference

\[
\delta=t_{\mathsf T}^{>}-t_{\mathsf T}^{<}
\in P\otimes U_n.
\tag{25}
\]

Both ordered rows have contraction \(c_2(\mathsf T)/n\). Hence their original canonical conformal return satisfies

\[
\boxed{f_0(\delta)=0.}
\tag{26}
\]

This is an exact zero in the conformal reference state, not an identification of the source row with zero. Its available free lift and remainder change are

\[
\boxed{
4\mu\delta=c_{\mathsf T}^{\mu,>}-c_{\mathsf T}^{\mu,<},
\qquad
s_{\mathsf T}^{>}-s_{\mathsf T}^{<}=-2n\delta.
}
\tag{27}
\]

Their actual nodal changes are

\[
\boxed{
\Pi(4\mu\delta)
=\frac{(-1)^n4\mu}{n\mathsf B_n}(W-2F_{<}),
\qquad
\Pi(c_s^{\mu,>}-c_s^{\mu,<})=-2n\Pi(4\mu\delta).
}
\tag{28}
\]

Thus a row killed by the original scalar return can carry the exact nodal period transferred between the selected component and its remainder.

On the normalized-unimodular channel, the prescribed linear source family retains

\[
\boxed{
\Gamma_{t_0}
=2n\Gamma_{t_{\mathsf T}^{<}}+\Gamma_{s_{\mathsf T}^{<}}
=2n\Gamma_{t_{\mathsf T}^{>}}+\Gamma_{s_{\mathsf T}^{>}},
}
\tag{29}
\]

with the corresponding original connecting and root-Tor data. The four-lifts in that case are literal. For general \(\mu\), (27) retains its actual \(4\mu\)-lift and makes no replacement of the original root denominator. The \(\kappa^2\) vacuum return is unchanged.

## The actual native endpoint state also retains the ordered row

The [native source comparison](selected-lift-source-change.md) supplies an actual linear endpoint map

\[
r(p\otimes u)=\frac{c_0(p)}{d_{\rm sc}}\,u,
\qquad
c_0(p)\mathbf1=\operatorname{pr}_0(Y_{\lambda\omega}p).
\tag{29a}
\]

Here \(d_{\rm sc}\) is the retained scalar-label generator from that comparison; the critical rank remains \(d\). The unique weight-zero stress output gives

\[
\frac{c_0(p)}{d_{\rm sc}}
=\frac{\lambda f_{2,n+1}(t,Q)}{d_{\rm sc}}
B(L_{-n}\mathbf1,p).
\]

Consequently the actual coevaluation endpoint is

\[
\boxed{
\xi_0=r(t_0)
=\frac{\lambda f_{2,n+1}(t,Q)}{d_{\rm sc}}L_{-n}\mathbf1
\in U_n.
}
\tag{29b}
\]

Its integrality is the existing endpoint-source theorem; the scalar prefactor is not separately declared to lie in \(R\). For a row endomorphism \(A=\sum_jp_j\otimes u_j\), invariant adjointness gives the exact identity

\[
\boxed{r(A)=A^*\xi_0,}
\tag{29c}
\]

where \(A^*\) is the \(B\)-adjoint on the actual graded dual lattice. Indeed \(A^*v=\sum_j u_jB(p_j,v)\), so (29c) is precisely (29a), not a new evaluator.

For the specific selected and remainder rows this yields

\[
\boxed{
\begin{aligned}
r(t_{\mathsf T}^{<})&=n^{-1}Q_{<}(\mathsf T)^*\xi_0,\\
r(s_{\mathsf T}^{<})&=(I-2Q_{<}(\mathsf T)^*)\xi_0,\\
r(\delta)&=n^{-1}(Q_{>}(\mathsf T)-Q_{<}(\mathsf T))^*\xi_0.
\end{aligned}}
\tag{29d}
\]

Multiplying the first two lines by \(4\mu\) gives their actual free \(C_n\)-states, since the endpoint map preserves the original inclusion \(C\hookrightarrow U\). The prescribed native free-lift map applies its genuine colored primitive to those very states, with the full old correction and parameter-dependent kernel as specified in the source comparison.

In particular (26) does not imply \(r(\delta)=0\). A zero canonical conformal return can change both the nodal period in (28) and the actual non-scalar native endpoint state in (29d). These are explicit linear images of the retained source row; neither is identified with the other by matching a scalar value. The parameter factor in \(\xi_0\), the actual kernel derivatives and the original free relation remain in a native attachment.

## A closed specialization of the ordered data

The first odd critical grade provides an especially short instance of the normal form, without choosing a VOA family. At \(n=3\), the conformal-line hypothesis gives \(V_1=0\), hence \(M=L_{-2}L_2|_{V_3}=0\). Therefore

\[
\mathsf T=261I,
\qquad
G_3=-I-L_{-1}L_1.
\tag{30}
\]

Write the actual vector and functional

\[
v=L_{-1}\omega\in P,
\qquad L_1p=\ell(p)\omega,
\qquad \ell(v)=4.
\]

If \(v=\sum_i v_ip_i\) and \(\ell_i=\ell(p_i)\), then the given ordered basis gives

\[
\boxed{
F_{<}=-261^2J_{<},
\qquad
J_{<}=\frac{d(d-1)}2+
\sum_i(d-i)v_i\ell_i,
\qquad g=-d-4.
}
\tag{31}
\]

The integer \(d(d-1)/2\) is only a scalar coefficient; no half-integral state is introduced. Since \(\mathsf B_3=140\), the actual two periods are

\[
\boxed{
\Pi(c_{\mathsf T}^{\mu,<})
=\frac{\mu\,261^2}{105}J_{<},
\qquad
\Pi(c_s^{\mu,<})
=\frac\mu{35}\bigl(d+4-2\cdot261^2J_{<}\bigr).
}
\tag{32}
\]

Reversal gives

\[
J_{<}+J_{>}=(d-1)(d+4),
\tag{33}
\]

but the individual value in (31) retains the coordinates of the actual translation line inside the integral critical lattice. Formula (32) illustrates exactly what additional ordered data a character does not specify.

These results compute the selected and remainder periods with their actual source dependence, and give a finite choice of order detecting both when \(d\ge2\). They establish no ordinary filling and erase no zero-energy source. An attachment to a target retaining genuine fused collisions must still compute the new boundary faces and their effect on these explicit nodal periods; a positive-sewing construction must also retain its complete returning cycle and both parameter connections.
