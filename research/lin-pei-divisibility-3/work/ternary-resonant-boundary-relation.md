# A finite boundary for the complete resonant kernel row

The complete cubed-\(X\) row, including its zero-\(q\) higher-circle term, ordinary-circle contact, constant Laurent coefficient, and vacuum cut, has an explicit finite primitive in the actual weighted mode-path carrier. For cubic inputs this primitive is invariant under the external sheet cycle.

Its evaluated resonant grid consequently telescopes modulo nine. This is an automatic compatibility of the original mode returns with the periodic elliptic kernel; it supplies no independent cancellation of the marked CM zero-jet or frame term. The primitive nevertheless records exactly where a marked evaluator fails to annihilate that boundary.

The [entry](../ENTRY.md) was read in full. The input is the full kernel decomposition and trace row from [ternary-resonant-return.md](ternary-resonant-return.md#finite-elliptic-tail), with the original literal holomorphic witness and its fixed scalar \(\alpha\). These are author derivations without an independent-review claim.

## Complete scalar coefficient recurrence

Write
\[
X(x,q)^3
=X_0(x)^3+3S_3(q)X_0(x)
+\sum_{m\ge1}q^mL_m(x),
\]
\[
X_0(x)=\frac{x}{(x-1)^2},\qquad
S_3(q)=\sum_{m\ge1}\sigma_3(m)q^m,
\qquad
\ell_{m,k}=[x^k]L_m(x).
\tag{1}
\]
The accepted decomposition has \(L_m(x^{-1})=L_m(x)\) and \(\ell_{m,k}=0\) for \(|k|>m\).

For \(k>0\), put
\[
c_k=\binom{k+2}{5},\qquad
L_k(q)=\sum_{m\ge1}\ell_{m,k}q^m.
\tag{2}
\]
Thus \(c_1=c_2=0\), and the expansion on the annulus \(|q|<|x|<1\) is
\[
X_0(x)^3=\sum_{k\ge1}c_kx^k,\qquad
X_0(x)=\sum_{k\ge1}kx^k.
\]
The coefficient of \(x^k\) in \(X^3\) is
\(c_k+3kS_3+L_k\), while that of \(x^{-k}\) is \(L_k\).

Inversion and elliptic periodicity give \(X(q/x,q)^3=X(x,q)^3\). Both sides have expansions on that same annulus. Comparing the two Fourier coefficients therefore proves
\[
\boxed{
(1-q^k)L_k(q)=q^k\bigl(c_k+3kS_3(q)\bigr).
}
\tag{3}
\]
This fixes the nonconstant Laurent coefficients with the original zero-jet normalization \(c_k\), rather than differentiating the kernel and losing its constant term.

With \(\sigma_3(j)=0\) for \(j\le0\), the exact coefficient recurrence is
\[
\boxed{
\ell_{m,k}-\ell_{m-k,k}
=\delta_{m,k}c_k+3k\,\sigma_3(m-k).
}
\tag{4}
\]
Negative indices and \(\ell_{0,k}\) are zero. Equivalently,
\[
\ell_{m,k}
=\mathbf1_{k\mid m}\,c_k
+3k\sum_{\substack{j\ge1\\m-jk>0}}\sigma_3(m-jk).
\tag{5}
\]
Every sum is finite. The recurrence holds over \(\mathbb Z\), before any reduction.

For the resonant coefficients, (5) and the accepted congruence \(c_{3s}\equiv s\pmod{27}\) imply the stronger relation
\[
\boxed{
\ell_{3\ell,3s}
\equiv s\,\mathbf1_{s\mid\ell}\pmod9,
\qquad s>0.
}
\tag{6}
\]
The negative-\(s\) coefficient is the same by inversion symmetry. The terms \(3kS_3\) in (3) become \(9sS_3\), so they remain in the exact source even though they vanish in (6).

## The constant Laurent coefficient is retained

Equation (3) does not determine the \(x^0\) coefficient. Define its actual value by
\[
L_0(q)=\sum_{m\ge1}\ell_{m,0}q^m
=[x^0]X(x,q)^3
\tag{7}
\]
in the same annulus. This is part of the original kernel, not an adjustable normalization.

For an explicit integral expression, put
\[
S_1(q)=\sum_{r\ge1}\frac{r q^r}{1-q^r}.
\]
Expanding the original Fourier series of \(X\) gives
\[
\boxed{
\begin{aligned}
L_0(q)={}&-8S_1(q)^3
-12S_1(q)\sum_{r\ge1}\frac{r^2q^r}{(1-q^r)^2}\\
&+6\sum_{r,s\ge1}
\frac{rs(r+s)q^{r+s}}
{(1-q^r)(1-q^s)(1-q^{r+s})}.
\end{aligned}}
\tag{8}
\]
At each \(q\)-order this is finite. No separate arithmetic consequence is drawn from (8); its purpose is to retain the coefficient left undetermined by periodicity.

The corresponding source row is \(\ell_{m,0}[U_0,V_0]\). Its ordinary trace is zero, but it is not deleted as a state or as a marked current relation. It has the literal mode-bar primitive given below.

## Actual weighted path

Let \(u,v\) be the retained VOA states, initially arbitrary, and use their complete degree-shifting modes \(U_k,V_k\). For \(r\ge0\) and \(k>0\), retain the two actual paths between grades \(r\) and \(r+k\):
\[
p^+_{r,k}=(U_{-k}\mid V_k),
\qquad
p^-_{r,k}=(V_{-k}\mid U_k).
\tag{9}
\]
These are elements of the weighted mode-path source from [nodal-twisted-trace.md](nodal-twisted-trace.md#a-weighted-cyclic-bar-complex-of-the-actual-mode-category). They use the original mode labels and their functional-dual coevaluations. The physical representation need not be faithful.

Write the complete degree-preserving words
\[
\begin{aligned}
E_{r,k}&=[V_{-k}U_k-U_{-k}V_k]_r,\\
C_{r,k}&=[U_kV_{-k}-V_kU_{-k}]_r,
\end{aligned}
\tag{10}
\]
and set a path through a negative grade to zero. The actual weighted bar differential is
\[
dp^+_{r,k}
=q^k[U_{-k}V_k]_r-[V_kU_{-k}]_{r+k},
\]
\[
dp^-_{r,k}
=q^k[V_{-k}U_k]_r-[U_kV_{-k}]_{r+k}.
\]
Consequently, with \(R_{r,k}=p^-_{r,k}-p^+_{r,k}\),
\[
\boxed{dR_{r,k}=q^kE_{r,k}-C_{r+k,k}.}
\tag{11}
\]
This is a relation of labelled paths before taking traces.

There is also the same-grade path
\[
p_{r,0}=(U_0\mid V_0),
\qquad dp_{r,0}=[U_0,V_0]_r.
\tag{12}
\]
Equation (12) retains the entire coefficient (7).

## Primitive for the complete kernel row

Use the accepted VOA iterate identities to write the higher-circle and ordinary-circle actions as
\[
[o(u\circ_2v)]_r=\sum_{k\ge1}c_kC_{r,k},
\qquad
[o(u\circ v)]_r=\sum_{k\ge1}kC_{r,k}.
\tag{13}
\]
Only \(k\le r\) contribute. These are the particular full mode identities used in the comparison, not an assumption identifying an arbitrary current algebra with its finite matrix image.

For fixed target grade \(N\), the complete mode image of the cubed-\(X\) row is
\[
\begin{aligned}
\mathcal Z_N={}&[o(u\circ_2v)]_N
+3\sum_{m=1}^N\sigma_3(m)q^m[o(u\circ v)]_{N-m}\\
&+\sum_{m=1}^N\sum_{k=-m}^m
\ell_{m,k}q^m[U_{-k},V_k]_{N-m}.
\end{aligned}
\tag{14}
\]
The \(q^m\) coefficients multiply zero-chains at grade \(N-m\); their return already includes \(q^{N-m}\). No propagator weight is inserted twice.

For \(k>0\),
\[
[U_{-k},V_k]_r+[U_k,V_{-k}]_r=C_{r,k}-E_{r,k}.
\tag{15}
\]
Define the integral scalar series
\[
A_k(q)=\frac{c_k+3kS_3(q)}{1-q^k}
=\sum_{m\ge0}a_{m,k}q^m.
\tag{16}
\]
Equation (3) says \(L_k=q^kA_k\). Explicitly,
\[
a_{m,k}
=c_k\mathbf1_{k\mid m}
+3k\sum_{\substack{j\ge0\\m-jk>0}}\sigma_3(m-jk).
\tag{17}
\]
In particular \(a_{0,k}=c_k\).

Combining (3), (13), and (15), without deleting (7), gives the finite actual primitive
\[
\boxed{
\begin{aligned}
\Psi_N={}&
-\sum_{k=1}^N\sum_{m=0}^{N-k}
a_{m,k}q^m R_{N-m-k,k}\\
&+\sum_{m=1}^N\ell_{m,0}q^m p_{N-m,0},
\qquad
d\Psi_N=\mathcal Z_N.
\end{aligned}}
\tag{18}
\]
Indeed the coefficient of \(C_{N-m,k}\) in (14) is
\[
c_k\delta_{m,0}+3k\sigma_3(m)+\ell_{m,k}=a_{m,k},
\]
and its paired \(E\)-coefficient is \(-a_{m-k,k}\). Equation (11) then gives the first line of (18), while (12) supplies the zero-frequency term.

All paths in (18) use grades from zero through \(N\). The \(m=0\) terms retain the original higher-circle zero jet. The terms \(N-m-k=0\) retain the literal vacuum cut. No further lower endpoint is declared zero unless its grade is negative.

For cubic inputs \(u=a^{\otimes3}\), \(v=b^{\otimes3}\), every displayed mode and path is invariant under the external sheet cycle. Thus the group differential \(g-1\) on this degree-zero group component vanishes, and (18) is also a boundary identity in the associated finite periodic Tate total carrier. This statement concerns the supplied weighted mode-path comparison. It does not identify that carrier with the complete global chiral complex or remove its ordered-point and node comparison terms.

## Resonant grid as a finite telescoper

Set \(N=3n\), \(Q=q^3\). For \(s>0\), the resonant coefficients of (16) satisfy
\[
a_{3j,3s}\equiv s\,\mathbf1_{s\mid j}\pmod9.
\tag{19}
\]
The corresponding integral resonant path sum is
\[
\boxed{
\Psi_n^{\mathrm{res}}
=-\sum_{s=1}^n s
\sum_{j=0}^{\lfloor n/s\rfloor-1}
Q^{js}R_{3(n-(j+1)s),\,3s}.
}
\tag{20}
\]
Its differential is exactly
\[
\begin{aligned}
d\Psi_n^{\mathrm{res}}
={}&\sum_{s=1}^n s\,C_{3n,3s}\\
&+\sum_{\ell=1}^n Q^\ell
\sum_{\substack{s>0\\s\mid\ell}}
s\left([U_{-3s},V_{3s}]
+[U_{3s},V_{-3s}]\right)_{3(n-\ell)}.
\end{aligned}
\tag{21}
\]
The final term for each \(s\) is retained even when its lower grade is zero. If that grade is positive but smaller than \(3s\), its upper-cut \(C\)-term vanishes because it would pass through a negative grade; its lower-cut \(E\)-term remains. This is the finite endpoint of the telescope.

Taking the ordinary return, or the compatible cyclic return on these invariant cube paths, converts the first line into
\[
\sum_{s=1}^n s\,
\operatorname{Tr}_{U_{3(n-s)}}E_{3(n-s),3s}.
\]
The second line is its negative. With (6), this explains the evaluated resonant grid modulo nine: it is the reduction of the actual boundary (18), rather than an additional constraint on independently assigned coefficients.

Equation (21) is exact in the retained mode-path carrier. Comparing it with the full row (18) modulo nine uses the parent's evaluated divisibility for the nonresonant terms. It does not assert that those discarded terms are nine-divisible in the raw global chiral complex.

The \(s=0\) row was suppressed in the evaluated grid only because its ordinary commutator trace vanishes. Its source primitive is still the second line of (18), including all resonant \(\ell_{3\ell,0}\) coefficients. A marked evaluator must retain it.

## Marked return of the primitive

Let \(B_r\) be an actual degree-preserving insertion on each retained \(U_r\), allowed over \(K\) when the original physical-dual insertion requires it. The marked trace on a zero-chain is
\[
\operatorname{tr}^B([A]_r)=q^r\operatorname{Tr}_{U_r}(B_rA).
\tag{22}
\]
For (11), its exact Ward defect is
\[
\boxed{
\begin{aligned}
\operatorname{tr}^B(dR_{r,k})
=q^{r+k}\operatorname{Tr}_{U_r}\bigl(
&(B_rV_{-k}-V_{-k}B_{r+k})U_k\\
&-(B_rU_{-k}-U_{-k}B_{r+k})V_k
\bigr).
\end{aligned}}
\tag{23}
\]
The same-grade row retains
\[
\boxed{
\operatorname{tr}^B(dp_{r,0})
=q^r\operatorname{Tr}_{U_r}([B_r,U_0]V_0).
}
\tag{24}
\]
Thus the complete marked evaluation of (18) is a finite weighted sum of (23) and (24), with the original coefficients \(a_{m,k}\) and \(\ell_{m,0}\). It is not generally zero.

For the ordinary energy insertion \(B_r=rI\), equation (23) is
\[
\operatorname{tr}^{L_0}(dR_{r,k})
=-kq^{r+k}\operatorname{Tr}_{U_r}E_{r,k}.
\tag{25}
\]
Subtracting a constant cylinder energy changes neither commutator in (23). The marking therefore retains the energy-return contact even though the unmarked boundary has zero trace.

Equations (23)–(24) are the finite source interface for a complete CM zero-jet/frame evaluation. Its actual state-frame insertion must be transported into these expressions. An integral first derivative or an unmarked zero-jet identity alone does not imply that their sum vanishes. In particular the constant Laurent row (24) and the vacuum terms of (23) must be compared with the parent's complete zero-jet and frame term, not discarded because their separate ordinary traces vanish.

## Physical shift and the fixed holomorphic source

Every term in the return of (18) has total unshifted power \(q^N\): the coefficient \(q^m\), the path factor \(q^k\), and the lower grade \(N-m-k\) sum to \(N\). For \(N=3n\), the original physical factor gives
\[
q^m q^k q^{N-m-k}q^{-3n}=1.
\tag{26}
\]
This includes the lower vacuum endpoint. The original functional-dual coevaluations and their \(D^3-D\) cyclic contact are not changed.

Apply (18) separately to every original pair \(a_i^{\otimes3},b_i^{\otimes3}\) from the fixed witness
\[
\alpha\omega=\sum_i a_i\circ b_i.
\]
The \(m=0\) state row remains
\[
\sum_i(a_i^{\otimes3})\circ_2(b_i^{\otimes3})
=\alpha^3\omega^{\otimes3}+N\Xi_\alpha.
\tag{27}
\]
The construction changes neither \(\alpha\) nor \(\Xi_\alpha\). It packages the complete positive-\(q\) tail with that exact zero jet by an integral mode-path boundary. It does not cancel \(\alpha^3\), replace the full norm trace, or identify the collective three-torsion caps with their ordinary trace.

The result is stronger than a character tautology because (18), (23), and (24) retain the actual modes, path grades, coevaluations, and marked Ward operators. Its unmarked scalar consequence is nevertheless automatic for every supplied VOA: periodicity and trace cyclicity already enforce it. A new marked CM cancellation requires a compatible evaluation of the complete finite boundary, including the zero-frequency and vacuum/frame terms.
