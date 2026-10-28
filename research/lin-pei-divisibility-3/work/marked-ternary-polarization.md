# Marked ternary polarization in the literal source

Research date: 2026-10-28. A complete original graded coevaluation has zero projection to the weight-four/current-dual mixed block, including a scalar energy mark. The literal critical holomorphic matrix identity therefore cancels the corresponding coherent tensor and cyclic-composition cubes without dividing its clearing scalar.

The selected higher-circle source is a diagonal sum with a specified norm correction, not that coherent cube. The correction is made explicit below. Noncommuting marks, coefficient-action faces, the elliptic tail, the vacuum endpoint, the \(1/27\) cap coefficient, and the original physical-dual conductors remain. The entry was reread in full. These are author derivations without an independent-review claim.

## Exact witness-indexed state tensor

Fix the original finite homogeneous witness

\[
\alpha\omega=\sum_{i\in I}a_i\circ b_i,\qquad
0\ne\alpha\in R,\qquad
h_i=\operatorname{wt}a_i,\quad k_i=\operatorname{wt}b_i.
\tag{1}
\]

No unit hypothesis is placed on \(\alpha\). Put

\[
y_{i,m}=(a_i)_m b_i,\qquad
c_{i,m}=\binom{h_i}{m+2},\qquad
x_i=a_i\circ b_i=\sum_m c_{i,m}y_{i,m}.
\tag{2}
\]

A binomial coefficient outside its ordinary range is zero. The actual cubic level-two circle is

\[
A_i=(a_i^{\otimes3})\circ_2(b_i^{\otimes3})
=\sum_{m_1,m_2,m_3}
\binom{3h_i+2}{m_1+m_2+m_3+8}
y_{i,m_1}\otimes y_{i,m_2}\otimes y_{i,m_3}.
\tag{3}
\]

This follows by expanding the three actual fields in the residue
\((1+z)^{3h_i+2}z^{-6}\).
The sum is finite. For example, every possibly contributing mode belongs to
\([-2h_i-2k_i-6,h_i+k_i-1]\), using CFT-type truncation in each slot.

Let \(g\) cyclically rotate the three state factors and \(N_g=1+g+g^2\).
Choose the lexicographically least representative of each nonconstant cyclic mode orbit. Define the fixed integral state

\[
\begin{aligned}
P_i={}&
\sum_{\substack{[(m_1,m_2,m_3)]_{C_3}\\\text{nonconstant}}}
\left[
\binom{3h_i+2}{m_1+m_2+m_3+8}
-\prod_{j=1}^3 c_{i,m_j}
\right]
y_{i,m_1}\otimes y_{i,m_2}\otimes y_{i,m_3}\\
&+\sum_m
\frac{\binom{3h_i+2}{3m+8}-c_{i,m}^3}{3}\,
y_{i,m}^{\otimes3}.
\end{aligned}
\tag{4}
\]

The divided diagonal coefficient is integral: the binomial congruence gives
\(\binom{3h_i+2}{3m+8}\equiv c_{i,m}\equiv c_{i,m}^3\pmod3\).
Consequently

\[
\boxed{A_i-x_i^{\otimes3}=N_gP_i.}
\tag{5}
\]

Now choose the same representative convention for nonconstant cyclic witness-index triples, and set

\[
\boxed{
\Xi_\alpha=
\sum_iP_i-
\sum_{\substack{[(i,j,k)]_{C_3}\\\text{nonconstant}}}
x_i\otimes x_j\otimes x_k.
}
\tag{6}
\]

Expanding the actual state equality (1) gives the exact source relation

\[
\boxed{
\sum_i A_i
=\alpha^3\omega^{\otimes3}+N_g\Xi_\alpha.
}
\tag{7}
\]

Thus the selected input is the diagonal sum of the actual cubic pairs (3), together with the labelled norm correction (4)–(6). It is not replaced by a coherent cube of a sum of bilocal functions. All integers in this correction are fixed by the original modes and witness; \(\alpha\) has not been cancelled.

## Complete coevaluation projection

Let \(P_r=S_r\). For a degree-preserving operator \(B_r\) on the original \(P_r\), define the complete physical trace state

\[
B(\tau^{B}_{r,4},c)
=\operatorname{Tr}_{P_r}(B_r\,o(c)),
\qquad c\in S_4.
\tag{8}
\]

It is the actual opposite-OPE map applied to the original coevaluation with insertion \(B_r\), as in [the full physical-dual contraction](mixed-cm-dual-contraction.md#complete-opposite-ope-coefficient-map). All divided-\(L_1\) terms remain. The state generally lies in the invariant-form dual, not in \(S_4\).

For the original physical-dual current \(x=a_\varphi\), define

\[
u_r(B,x)=B(L_1^{[3]}\tau^B_{r,4},x),\qquad
w_r(B,x)=B(L_1L_2\tau^B_{r,4},x).
\tag{9}
\]

The same generic-fiber mixed-block formula applies:

\[
F_{B,x}(P)
=aY\left(Xu_r(B,x)-\frac{u_r(B,x)+w_r(B,x)}{\beta}\right).
\tag{10}
\]

These projected values may lie in \(K\), because (8) can already be physical-dual. Their original denominators are retained. In particular the integral-input unit-layer formula is not applied to them without checking its coefficient lattice.

The two projection values are exact marked finite traces:

\[
\boxed{
u_r(B,x)=-\operatorname{Tr}_{P_r}(B_r x_0),\qquad
w_r(B,x)=\operatorname{Tr}_{P_r}B_r\,o(L_{-2}Tx).
}
\tag{11}
\]

For the first equality use
\(o(T^{[3]}x)=-x_0\).
For the second, move \(L_1L_2\) across the original invariant form; its adjoint is \(L_{-2}T\).

## Exact scalar-mark cancellation

For the unmarked coevaluation, and for every scalar \(B_r=c_rI\),

\[
\boxed{
L_1^{[3]}\tau^B_{r,4}=0,\qquad
L_1L_2\tau^B_{r,4}=0.
}
\tag{12}
\]

Here is a finite proof that does not assume a perfect integral pairing. Every current has skew-adjoint zero mode over the original generic fiber, so
\(\operatorname{Tr}_{P_r}x_0=0\).
For \(p>0\), the literal commutator
\([L_p,x_{-p}]=p x_0\), together with rectangular cyclicity, gives

\[
\operatorname{Tr}_{P_r}(L_p x_{-p})
=\operatorname{Tr}_{P_{r-p}}(L_p x_{-p}).
\tag{13}
\]

The lower endpoint is zero when its required grade is negative. The analogous recurrence for \(L_{-p}x_p\) also terminates at zero. The \(p=0\) term is
\(r\operatorname{Tr}_{P_r}x_0=0\).
Thus every complete two-mode trace with one Virasoro mode and one current mode is zero. No division by the mode number occurs.

The full normal-order expression is

\[
o(L_{-2}Tx)
=\sum_{p\le-2}(p-1)L_p x_{-p}
+\sum_{p\ge-1}(p-1)x_{-p}L_p.
\tag{14}
\]

Every trace in this expression is zero by the preceding recurrences. On a fixed grade the effective normal-order sums are finite. Pairing with every current proves both state equalities in (12) over the generic fiber, hence for the original trace state.

Therefore the full CM current-dual block of a complete scalar-marked coevaluation vanishes, before any point coefficient, frame, Gram contraction or pole residue is applied. The ordinary critical energy mark is scalar on its fixed grade and is covered by this statement.

## Noncommuting marked projection

A noncommuting mode-word mark is different. Put

\[
\chi_r=\operatorname{Tr}_{P_r}(B_r x_0),\quad
A_{r,p}=\operatorname{Tr}_{P_r}(B_r L_{-p}x_p),\quad
C_{r,p}=\operatorname{Tr}_{P_r}(B_r x_{-p}L_p).
\]

Using \(x_1L_{-1}=L_{-1}x_1+x_0\) in (14) gives the complete finite formula

\[
\boxed{
u_r=-\chi_r,\qquad
w_r=-(r+2)\chi_r
-\sum_{p=1}^r(p+1)A_{r,p}
+\sum_{p=1}^r(p-1)C_{r,p}.
}
\tag{15}
\]

All intermediate grades in this form are at most \(r\). The current-zero-mode contact \(-(r+2)\chi_r\) is part of the formula.

For a retained family of marks \(B_s\), rectangular transport makes their defects explicit. With negative-grade terms set to zero,

\[
\boxed{
\begin{aligned}
A_{r,p}
={}&A_{r-p,p}+p\chi_{r-p}\\
&+\operatorname{Tr}_{P_{r-p}}
(x_pB_r-B_{r-p}x_p)L_{-p},\\
C_{r,p}
={}&C_{r-p,p}+p\chi_{r-p}\\
&+\operatorname{Tr}_{P_{r-p}}
(L_pB_r-B_{r-p}L_p)x_{-p}.
\end{aligned}
}
\tag{16}
\]

Iterating these finite recurrences expresses the marked projection using the literal current traces and the actual kernel-action commutators. It does not replace an inserted operator by its scalar trace.

## Literal holomorphic coherent subrow

At the critical grade, the original balanced-circle recursion gives actual operators

\[
B_{i,t,+}=t(a_i)_t(b_i)_{-t},\qquad
B_{i,t,-}=-t(b_i)_t(a_i)_{-t},
\]

with degree-shifting mode subscripts and the complete lower return \(P_{n-t}\) retained. Their exact sum is

\[
\boxed{\sum_\lambda B_\lambda=\alpha n I_{P_n}.}
\tag{17}
\]

Both maps in (11) are linear in the marked operator. Equations (12) and (17) therefore give

\[
\boxed{
\sum_\lambda u_n(B_\lambda,x)=0,\qquad
\sum_\lambda w_n(B_\lambda,x)=0.
}
\tag{18}
\]

No inverse of \(\alpha\) is used.

For three original current-dual labels \(x_1,x_2,x_3\), apply the common linear coefficient and frame transport only after the actual sums. The complete coherent tensor cube then satisfies

\[
\boxed{
\sum_{\lambda_1,\lambda_2,\lambda_3}
\prod_{j=1}^3F_{B_{\lambda_j},x_j}(P_j)
=\prod_{j=1}^3\left(\sum_\lambda F_{B_\lambda,x_j}(P_j)\right)
=0.
}
\tag{19}
\]

This is an equality of the actual meromorphic blocks. Hence every full common residue, Hasse coefficient and original physical-dual contraction of this subrow is zero.

The coherent cyclic-composition variant also cancels after the complete index sum: its marked operator is

\[
\sum_{\lambda_1,\lambda_2,\lambda_3}
B_{\lambda_3}B_{\lambda_2}B_{\lambda_1}
=(\alpha n)^3I,
\tag{20}
\]

and (12) applies again.

These statements concern the original critical node matrix identity. The elliptic positive-\(q\) state row, its marked path defects, and the diagonal source (7) have not been identified with (19). A label-dependent coefficient cannot be pulled through (18). Those are the remaining, explicitly retained comparisons.

## The residual current image of a marked coevaluation

The [selected global polar comparison](selected-global-collision-cycle.md) reduces the unmatched current-descendant part through the actual unit-denominator map

\[
\Upsilon_g=
\frac{(L_3-2L_1L_2+3L_1^{[3]})g}{2(24n-1)}.
\tag{21}
\]

For a complete original marked coevaluation this image has a new exact factor. Define the original current-dual state \(\kappa_r^B\) by

\[
\boxed{
B(\kappa_r^B,x)
=\operatorname{Tr}_{P_r}B_r\,o(\omega\circ x)
=\sum_{p=1}^{r}p\,
\operatorname{Tr}_{P_r}B_r(L_{-p}x_p-x_{-p}L_p).
}
\tag{22}
\]

The right side is the complete ordinary-circle mode identity for a stress field and a current. If \(B_r\) preserves the original lattice, it is integral for every primal current \(x\), so \(\kappa_r^B\in S_1^\#\). No primal membership of this state is asserted.

Then

\[
\boxed{
(L_3-2L_1L_2+3L_1^{[3]})\tau^B_{r,4}
=3\kappa_r^B,\qquad
\Upsilon_{\tau^B_{r,4}}
=\frac{3}{2(24n-1)}\kappa_r^B.
}
\tag{23}
\]

Only the displayed unit \(2(24n-1)\) is inverted. This is a relation in the original current dual before any further physical-dual pairing.

One proof makes every mode contact visible. Normal ordering gives

\[
B(L_3\tau^B_{r,4},x)
=-(2r+1)\chi_r+
\sum_{p=1}^{r}(p-2)A_{r,p}
-\sum_{p=1}^{r}(p+2)C_{r,p}.
\tag{24}
\]

Combining (24) with (15) cancels the current-zero-mode term \(\chi_r\) exactly and leaves \(3\sum_p p(A_{r,p}-C_{r,p})\). Also (16) gives

\[
\boxed{
\begin{aligned}
A_{r,p}-C_{r,p}
={}&A_{r-p,p}-C_{r-p,p}\\
&+\operatorname{Tr}_{P_{r-p}}\left[
(x_pB_r-B_{r-p}x_p)L_{-p}
-(L_pB_r-B_{r-p}L_p)x_{-p}
\right].
\end{aligned}
}
\tag{25}
\]

Thus the residual current image is a finite sum of the actual marked transport commutators. Their current-zero-mode contacts cancel before any evaluator is applied.

There is also a compact state proof retaining the full opposite-OPE states in weights one through four. The zero-mode translation identities give

\[
L_1\tau^B_{r,4}=-3\tau^B_{r,3},\qquad
L_1\tau^B_{r,2}=-\tau^B_{r,1},\qquad
L_1^{[3]}\tau^B_{r,4}=-\tau^B_{r,1}.
\]

Using \([L_1,L_2]=-L_3\) then gives (23), with

\[
\kappa_r^B=L_3\tau^B_{r,4}+2L_2\tau^B_{r,3}+L_1\tau^B_{r,2}.
\tag{26}
\]

The last expression is precisely the dual of
\(\omega\circ x=L_{-3}x+2L_{-2}x+Tx\).
It is the actual mixed Zhu-circle source, not an equality inferred from a character.

The factor three in (23) must be kept in its stated lattice. Pairing \(\kappa_r^B\) with another original physical-dual current can still introduce a conductor. Likewise the separate \(1/27\) cap and original node scale have not been cancelled. The new relation connects the completed descendant projection to the marked finite return; it does not by itself prove three-integrality of every scalar obtained afterwards.


## Exact coincident state-column cancellation

Let \(\operatorname{pr}_4\) be the literal seed weight-four projection in the chosen common collision frame. The conformal term in (7) has tensor weight \((2,2,2)\). Hence

\[
\boxed{
\operatorname{pr}_4^{\otimes3}\sum_i A_i
=\operatorname{pr}_4^{\otimes3}N_g\Xi_\alpha.
}
\tag{27}
\]

Every common linear current-dual block map, physical contraction, coefficient multiplication or full residue map on this fused column preserves (27). Its entire weight-four/current-dual mixed contribution cancels between the diagonal and norm columns, including a common fractional cap scale. No integrality premise or inverse of \(\alpha\) is needed.

The projection is at the stated fused state column. If an earlier polar-mode operation raises the conformal input's weight, its actual image must be retained before projecting; (27) is not a claim that every later weight-four descendant of the stress term is zero.

This projection has finite explicit witness coefficients. Put

\[
m_i=h_i+k_i-5,\quad y_i=(a_i)_{m_i}b_i,\quad
c_i=\binom{h_i}{3-k_i},\quad
d_i=\binom{3h_i+2}{9-3k_i}.
\]

Then

\[
\boxed{
\operatorname{pr}_4x_i=c_i y_i,\qquad
\operatorname{pr}_4^{\otimes3}A_i=d_i y_i^{\otimes3},
\qquad \sum_i c_i y_i=0.
}
\tag{28}
\]

Only right-input weights \(k_i\le3\) contribute to this tensor-weight column. Higher-weight and higher-dual-grade channels elsewhere in the source are not removed.

For the same original current functional on all three legs, let
\(u_i=\varphi(L_1^{[3]}y_i)\), \(w_i=\varphi(L_1L_2y_i)\), and retain

\[
\Lambda(z_1,z_2,z_3)
=\sum_iw(z_i)\prod_{j\ne i}u(z_j)
-\sum_iu(z_i)\prod_{j\ne i}w(z_j).
\]

Since \(\Lambda(y^{\otimes3})=3u(y)w(y)(u(y)-w(y))\), (27) gives

\[
\boxed{
\Lambda(\operatorname{pr}_4^{\otimes3}\Xi_\alpha)
=\sum_i d_i\,u_iw_i(u_i-w_i).
}
\tag{29}
\]

This raw norm value need not vanish. For distinct current-dual labels, use the full tensor formula (4)–(6); the specialized diagonal expression (29) is not substituted for it.

The common-map qualification in (27) is the remaining geometric issue. Different pre-collision coefficients, pinned marks or state-coordinate maps cannot be pulled through (27) without their actual correction faces.

## An actual presentation-change test

The raw value of \(\Xi_\alpha\) is not by itself a selected invariant. If \(S_1\ne0\), take the actual integral states from [the preceding mixed test](ternary-zero-jet-relation.md#the-complete-mixed-polarization),

\[
g_+=-L_{-3}b+\frac54T^{[3]}b,\qquad
g_-=\frac12(L_{-3}b-T^{[3]}b),\qquad \varphi(b)=1.
\]

Their projected pairs are \((1,0)\) and \((0,1)\). Add the three vacuum pairs \((g_i,\mathbf1)\), where

\[
g_1=g_+,\qquad g_2=g_++g_-,\qquad
g_3=-2g_+-g_-.
\]

Their sum is literally zero in the bilinear Zhu chain, so the original \(\alpha\) and linear primitive are unchanged. But

\[
\operatorname{pr}_4(g_i\circ\mathbf1)=4g_i,\qquad
\operatorname{pr}_4^{\otimes3}
((g_i^{\otimes3})\circ_2\mathbf1^{\otimes3})
=\binom{14}{5}g_i^{\otimes3}=2002g_i^{\otimes3}.
\]

Here the three pairs are \((1,0),(1,1),(-2,-1)\), and
\(\sum_i u_iw_i(u_i-w_i)=-2\).
Therefore, including all cross terms with the original witness,

\[
\boxed{
\Lambda(\operatorname{pr}_4^{\otimes3}\Delta\Xi_\alpha)
=-4004\equiv1\pmod3.
}
\tag{30}
\]

The diagonal source changes simultaneously by
\(\Delta\sum_iA_i=N_g\Delta\Xi_\alpha\).
Every common linear transported state column therefore cancels this unit-layer variation exactly.

The [selected collision construction](selected-global-collision-cycle.md) also gives a full integral norm primitive, retaining every translation descendant. Set \(u=g_+\), \(v=g_-\), and

\[
R_0=-2u^{\otimes3}-3u\otimes u\otimes v-u\otimes v\otimes v.
\]

Then
\(N_gR_0=u^{\otimes3}+(u+v)^{\otimes3}-(2u+v)^{\otimes3}\).
With the full tensor translation, define

\[
\mathcal S_5(T)=\sum_{j=0}^{5}\binom{14}{5-j}T^{[j]}.
\]

The exact state change is

\[
\boxed{
\Delta\sum_iA_i=N_gR_{\mathrm{vac}},\qquad
R_{\mathrm{vac}}=\mathcal S_5(T)R_0.
}
\tag{31}
\]

Its current-action companion is retained in the total Tate bar. This is the actual norm homotopy for the presentation change. It does not identify arbitrary choices of higher collision primitives; their possible kernel cycles and marked endpoints remain.

## Marked orbit and complete return primitive

The [marked-orbit calculation](ternary-marked-orbit-return.md) uses the original coevaluation
\(c_d(T)=\sum_a\varphi_a\otimes Te_a\).
Simultaneous permutation of its primal and dual labels gives

\[
\boxed{
\tau_{\epsilon,B}(N_gT)
=\tau_{\epsilon,B^{\mathrm{orb}}}(T),\qquad
B^{\mathrm{orb}}=\sum_{j=0}^{2}g^{-j}Bg^j,\qquad \epsilon=1,g.
}
\tag{32}
\]

An invariant mark therefore preserves the exact orbit factor three. A mark pinned to one physical leg has the explicit defect \(B^{\mathrm{orb}}-3B\), represented in the child note by the original rectangular six-mode commutators. A bare one-leg energy mark is special: its three conjugates sum to \(H=3rI\) on \(U_{3r}\), so it also preserves the orbit factor.

The total Euler mark on full propagator degree \(3n\) is the integral scalar \(n\). Across a resonant cut \(3r\to3(r+t)\), its intrinsic-state part contributes \(-t\), while the retained coefficient/propagator contributes \(+t\). Nonresonant cuts do not acquire separate integral \(H/3\) marks; only their full fixed-total-degree mark is integral.

For the complete finite kernel primitive, the actual marked relation is

\[
\boxed{
\begin{aligned}
M_B\mathcal Z_N-d\Psi_{N;B}
={}&-\sum_{k=1}^N\sum_{m=0}^{N-k}
a_{m,k}q^{m+k}[W_{r,k}(B)]_r\\
&+\sum_{m=1}^N\ell_{m,0}q^m
[[B_{N-m},U_0]V_0]_{N-m},
\qquad r=N-m-k,
\end{aligned}
}
\tag{33}
\]

where

\[
W_{r,k}(B)
=(B_rV_{-k}-V_{-k}B_{r+k})U_k
-(B_rU_{-k}-U_{-k}B_{r+k})V_k.
\]

Every zero-frequency and \(r=0\) term remains. The finite maps (15)–(16) and (22)–(25) apply when these original mode-word caps close. No unpaired physical-dual row is silently converted to a scalar mark.

The creator-cube relation also retains its literal vacuum coefficient:

\[
\boxed{
c_n^{\otimes3}-D^3c_0^{\otimes3}
=\sum_i(c_i^{\otimes3}-c_0^{\otimes3})
+N_g(\Omega_n-\nu_Dc_0^{\otimes3}),
\qquad \nu_D=\frac{D^3-D}{3}.
}
\tag{34}
\]

Its cyclic critical contraction is \(D\), while the original vacuum coefficient is \(D^3\). The intrinsic energy mark gives \(nD\); transporting the total propagator mark also gives the vacuum its \(nD^3\) contribution. These observations are not identified. Thus the fully compensated scalar telescope is still not a new divisibility theorem.

If an observation takes values in a module killed by three, (32) kills the norm there. For a generally fractional physical-dual value it gives multiplication by three in the original value module, not automatic zero. The separate \(1/27\) coefficient and the unmatched physical or node-frame denominator cannot be removed by this one factor.

## Actual point and coefficient action

The global source has distinct sheet and ordered-point actions \(g,\rho\). Write \(\sigma=\rho^{-1}g\). For the actual coefficient \(k\), the point-bar chain

\[
B_k(T)=\sum_{j=1}^{2}[\rho^{-j};\,k g^jT]
\]

has the exact boundary

\[
\boxed{
d_{\mathrm{pt}}B_k(T)
=k(N_\sigma-N_g)T+\mathcal A_k(T),\qquad
\mathcal A_k(T)=
\sum_{j=1}^{2}(\rho^{-j}k-k)\sigma^jT.
}
\tag{35}
\]

This is the [fixed coefficient-action identity](selected-global-collision-cycle.md), without averaging. Replacing a geometric norm by a sheet norm therefore retains both the point boundary and the two explicit coefficient-action faces. The current, Hasse, Čech and node differentials on the same point-bar chain are retained as well.

For the original source, \(k=(x-1)^2\Delta_3X(x,q)\) and its two-current Cauchy coefficient are not elliptic, although \(\Delta_3X\) itself is. Their [literal overlap differences](global-mixed-polar-comparison.md#global-overlap-of-the-fixed-polar-primitive) remain; neither an elliptic \(z^2\) nor the good-CM selector is substituted.

The actual framed annulus calculation identifies the marked overlap. For a retained mode word \(P\), insertion \(B\), and the original field \(A(a,x)\),

\[
\boxed{
\operatorname{Tr}(B P A(a,qx)q^H)
-\operatorname{Tr}(B A(a,x)Pq^H)
=\operatorname{Tr}([A(a,x),B]Pq^H).
}
\tag{36}
\]

This uses \(A(a,qx)q^H=q^H A(a,x)\), with the original state frame. For a rank-one cap,
\([A,v\otimes\varphi]=(Av)\otimes\varphi-v\otimes\varphi A\).
Thus unmarked closed annulus caps absorb the overlap, while a pinned mark retains its actual mode-word commutator. The [complete seam calculation](selected-polar-cech-seam.md) keeps its polar boundary and finite grade cutoff.

## Remaining source map

There are now three precise positive relations. Complete scalar-marked graded coevaluations have zero mixed current projection, and the literal holomorphic matrix sum cancels their coherent cubes. The common coincident weight-four/current-dual column cancels between the diagonal and norm terms by (27). The residual current image of every integral marked coevaluation has the actual mixed-circle factor \(3\kappa_r^B\) in (23).

The raw mixed unit detector is not a separate selected invariant: the original-state test (30) changes it by a unit while the matching diagonal state and norm homotopy compensate exactly. Its occurrence with a unit coefficient in an isolated diagram therefore does not decide the full source.

The full pre-collision selected cycle has not been reduced to the cancelled pieces alone. Its remaining data are the fixed tensor \(\Xi_\alpha\) in (4)–(6), the noncommuting mark projections (15)–(16), the marked return primitive (33), the coefficient-action faces (35), the framed seam (36), and every original endpoint, Hasse and cap scale. Their combined value, rather than any raw mixed scalar, is the remaining observation.

The arithmetic current-kernel comparison accepts literal labelled current relations. These remaining coefficient and mark defects have not been shown to lie in that kernel; zero matrix action is not substituted for an enveloping-algebra multiplication relation. Its original evaluator and Tor correction are not extended to the physical-dual mixed block here.

No cancellation of \(\alpha^3\), the physical-dual conductor of \(\kappa_r^B\), the vacuum shift, or \(1/27\) is assumed. The universal ternary divisibility assertion remains unresolved.
