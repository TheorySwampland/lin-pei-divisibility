# A finite quasiprimary characteristic correction

Research date: 2026-10-28. The full positive-Virasoro correction for a quasiprimary input has an exact finite reduction to the single state \(L_2u\) and its integral divided-\(L_1\) descendants. Physical adjunction compresses the required divided order to at most \(n-2\) in the selected grade window, while transporting every higher descendant from the opposite endpoint.

There is also a positive cancellation beyond fully primary inputs. If \(u\) is even-weight quasiprimary and \(L_2u\in2S\), its complete mode-return row has even characteristic defect. The explicit integral operator
\[
\mathcal Q_h=L_{-2}-\frac{3}{2h+1}T^{[2]}
\]
preserves this class. It therefore constructs an infinite quasiprimary descendant family from each even-weight primary, with all positive-Virasoro and mixed-path contacts included. The general strong-generator correction is not proved to vanish.

These are author derivations awaiting independent review. The accepted ordinary Virasoro and fully even-primary results are used without rechecking them.

## The physical source and its remaining correction

Use the full-coordinate conformal seed \(S\) over a dyadic DVR \(R\), with
\[
c=24n,\qquad B(\omega,\omega)=12n,\qquad
P_m=S_m,\qquad \mathscr U_n=\bigoplus_{m=0}^nP_m.
\]
The physical form \(B\) remains the original normalized invariant form. Its selected stress Gram factor is \(12n\).

The accepted [characteristic Ward calculation](characteristic-ward-descent.md#even-primary-mode-return-descent) gives
\[
C=\mathfrak o_n(\Xi_H)=F+4E,\qquad
F=n(2n+1)\operatorname{pr}_{P_n},
\]
and, for a trace-zero packed return \(R_0\),
\[
\mathfrak d_C(R_0)
=e_2(R_0)-\operatorname{Tr}(CR_0).
\tag{1}
\]
All the calculations below concern the actual complete return
\(\mathsf W_n(u)\) in
\[
\mathfrak o_n(\nabla_{\mathrm{raw}}u)
=n\mathfrak o_n(u)+\mathsf W_n(u).
\tag{2}
\]

Let \(u\in S_h\) satisfy \(L_1u=0\), put \(\varepsilon=(-1)^h\), and use physical-grade modes
\[
U_s=u_{h-1-s}:P_m\longrightarrow P_{m+s}.
\tag{3}
\]
The actual physical adjoint is \(U_s^\dagger=\varepsilon U_{-s}\). For a path with upper grade \(m+r\), lower grade \(m\), and \(r>0\), the first return is
\[
Z_{m,r}
=\operatorname{diag}
\left(L_{-r}U_{-r}|_{P_{m+r}},
-U_{-r}L_{-r}|_{P_m}\right).
\tag{4}
\]
The full return is \(Z+\varepsilon Z^\dagger\), summed over all geometric-series translates and all input coefficients. Its cross terms satisfy
\[
\operatorname{Tr}(Z_iZ_j^\dagger)
=\operatorname{Tr}(Z_jZ_i^\dagger).
\tag{5}
\]
Thus the off-diagonal pairs contribute twice their full original trace. No perfectness of \(B\) over \(R\) is used: the displayed adjoints are actual integral mode operators, and trace adjunction is applied over the fraction field.

For one path, the extra quasiprimary terms in the accepted norm calculation are
\[
\begin{aligned}
\mathcal K_{m,r}(u)
={}&
\sum_{j\geq2}\binom{r+1}{j+1}
\operatorname{Tr}_{P_m}
\left(U_{-r}L_{-r}\,o(L_ju)\right)\\
&+
\sum_{j\geq2}\binom{1-r}{j+1}
\operatorname{Tr}_{P_m}
\left(U_{-r}(L_ju)_{h-j-1-2r}L_r\right).
\end{aligned}
\tag{6}
\]
Both sums are finite, but the negative-binomial sum initially reaches every nonzero \(L_ju\). The central contact
\[
[L_r,L_{-r}]=2rL_0+2n(r^3-r)I
\tag{7}
\]
and the primary terms \(rh\) and \(r(2-h)\) remain in the full identity. When \(h\) is even, they are even. Equations (1), (4), and (5) then reduce the characteristic defect precisely to the sum of the terms (6) modulo \(2R\).

## Every positive descendant comes from one lowering state

Put \(v=L_2u\). Since \(L_1u=0\), the Virasoro relation
\([L_1,L_j]=(1-j)L_{j+1}\) gives
\[
L_1^aL_2u=(-1)^a a!L_{a+2}u.
\]
The established integral divided-\(L_1\) action therefore gives the exact source identity
\[
\boxed{
L_{a+2}u=(-1)^aL_1^{[a]}v
\qquad(a\geq0).
}
\tag{8}
\]
This is an equality of actual states in \(S\), obtained in characteristic zero and integral on both sides. It retains the divided action, rather than dividing a residual Lie-algebra identity by \(a!\).

Set
\[
V_{a,s}
=(L_1^{[a]}v)_{h-a-3-s}.
\tag{9}
\]
Define two finite physical-mode sums
\[
\mathcal C_{r,s}(u)
=\sum_{a\geq0}(-1)^a
\binom{r+1}{a+3}V_{a,s},
\qquad
\mathcal D_{r,s}(u)
=\sum_{a\geq0}(-1)^a
\binom{1-r}{a+3}V_{a,s}.
\tag{10}
\]
Equation (8) identifies these with the two positive-descendant sums in (6). The first sum has \(0\leq a\leq r-2\); the second initially has the full finite state-weight range.

The complete adjoint of (9) is
\[
V_{a,s}^\dagger
=\varepsilon(-1)^a
\sum_{b\geq0}\binom{a+b}{a}V_{a+b,-s}.
\tag{11}
\]
Every term is retained. Vandermonde's identity and the negative-binomial identity give
\[
\sum_{a=0}^{c}
\binom{r+1}{a+3}\binom ca
=\binom{r+c+1}{c+3},
\]
\[
(-1)^c\binom{1-r}{c+3}
=-\binom{r+c+1}{c+3}.
\]
Hence the actual physical transpose is
\[
\boxed{
\mathcal C_{r,s}(u)^\dagger
=-\varepsilon\,\mathcal D_{r,-s}(u).
}
\tag{12}
\]
Formula (12) is a state-mode adjoint with the original \(B\). It is not a coefficient-pairing transpose.

Taking the physical adjoint of the second trace in (6), and using \(U_{-r}^\dagger=\varepsilon U_r\), now gives the exact compressed correction
\[
\boxed{
\mathcal K_{m,r}(u)
=\operatorname{Tr}_{P_m}
\left(
U_{-r}L_{-r}\mathcal C_{r,0}(u)
-L_{-r}\mathcal C_{r,-2r}(u)U_r
\right).
}
\tag{13}
\]
No descendant was set to zero: the entire long second sum of (6) was transported by (11)–(12).

In the first term, the grade path is \(m\to m\to m+r\to m\). In the second it is \(m\to m+r\to m-r\to m\), so that term is zero when \(m<r\). All nonzero intermediate grades are at most \(m+r\leq n\). Since \(r\leq n\), formula (13) requires only
\[
v,\ L_1^{[1]}v,\ldots,L_1^{[n-2]}v
\qquad(n\geq2).
\tag{14}
\]
The correction for \(r=1\) is identically zero. The first two nontrivial coefficient states are
\[
\mathcal C_{2,s}=V_{0,s},\qquad
\mathcal C_{3,s}=4V_{0,s}-V_{1,s}.
\tag{15}
\]
This supplies a finite descendant recursion on the actual selected physical window, independent of how large the original quasiprimary weight is.

## A positive class closed under an integral raising operation

For even \(h\), define the actual source submodule
\[
\mathcal E_h
=\{u\in S_h:L_1u=0,\ L_2u\in2S_{h-2}\}.
\tag{16}
\]
Equation (8) shows that every positive \(L_ju\), \(j\geq2\), is even for \(u\in\mathcal E_h\). Hence all coefficient operators in (10), and all correction traces in (13), are even. The accepted physical-adjoint cancellation (5), the full central contact (7), and the even primary coefficients then give
\[
\boxed{
\mathfrak d_C(\mathsf W_n(u))\in2R
\qquad(u\in\mathcal E_h,\ h\ \text{even}).
}
\tag{17}
\]
The same statement holds for a finite series of such inputs, with arbitrary integral coefficients: the cross-path contributions are the doubled actual traces (5), and each diagonal contribution is covered by (13). There is no restriction to a prime residue field.

This class has a concrete integral closure operation. Put
\[
\alpha_h=\frac{3}{2h+1}\in R,\qquad
\mathcal Q_h(u)=L_{-2}u-\alpha_hT^{[2]}u.
\tag{18}
\]
The denominator is odd for every \(h\). Direct Virasoro identities give
\[
L_1L_{-2}u=3Tu,\qquad
L_1T^{[2]}u=(2h+1)Tu
\qquad(L_1u=0),
\]
and therefore
\[
L_1\mathcal Q_h(u)=0.
\tag{19}
\]
More importantly, its one lowering state obeys the exact recursion
\[
\boxed{
L_2\mathcal Q_h(u)
=\left(L_{-2}-\alpha_hT^{[2]}\right)L_2u
+\eta_hu,
}
\tag{20}
\]
\[
\eta_h
=4h+12n-\frac{9h}{2h+1}
=\frac{8h^2+24nh-5h+12n}{2h+1}.
\tag{21}
\]
The conformal central contact \(12n\) in (21) is retained. For even \(h\), \(\eta_h\in2R\), so
\[
\boxed{\mathcal Q_h(\mathcal E_h)\subset\mathcal E_{h+2}.}
\tag{22}
\]

For completeness, the full positive-mode recursion behind (20) is
\[
\begin{aligned}
L_j\mathcal Q_h(u)
={}&L_{-2}L_ju+(j+2)L_{j-2}u
+12n\,\delta_{j,2}u\\
&-\alpha_h
\left(
T^{[2]}L_ju+(j+1)TL_{j-1}u
+\binom{j+1}{2}L_{j-2}u
\right),
\qquad j\geq2.
\end{aligned}
\tag{23}
\]
Thus the recursive statement does not omit any \(L_j\)-descendant.

Starting from any integral even-weight fully primary \(b\), set
\[
b^{(0)}=b,\qquad
b^{(a+1)}=\mathcal Q_{\operatorname{wt}b+2a}(b^{(a)}).
\tag{24}
\]
These are actual integral quasiprimary states and every complete row
\(\mathsf W_n(b^{(a)})\) has even characteristic defect. In particular, for \(\operatorname{wt}b=4\), the first two states are the previously constructed
\[
L_{-2}b-\frac13T^{[2]}b,\qquad
L_{-2}b^{(1)}-\frac3{13}T^{[2]}b^{(1)}.
\]
The new conclusion is their characteristic descent, rather than a new construction of those already accepted states.

## An even quasiprimary from an odd primary

There is a further integral construction connecting the correction to an odd primary source. Let \(b\) be fully primary of odd weight \(h\), and put
\[
u=\mathcal R_{3,h}(b)
=\frac{h(h+1)}2L_{-3}b
-(h+1)L_{-2}Tb+3T^{[3]}b.
\tag{24a}
\]
The first coefficient is an integer, so (24a) is an actual state in \(S_{h+3}\). Direct positive-mode action gives
\[
L_1u=0,\qquad
L_2u=\gamma_hTb,\qquad
L_3u=-2h\gamma_hb,\qquad
L_ju=0\quad(j\geq4),
\tag{24b}
\]
\[
\gamma_h
=\frac{-3h^2+7h-2-24n(h+1)}2\in\mathbb Z.
\tag{24c}
\]
For example, the first identity uses
\[
L_1L_{-3}b=4L_{-2}b,\quad
L_1L_{-2}Tb=2hL_{-2}b+6T^{[2]}b,\quad
L_1T^{[3]}b=(2h+2)T^{[2]}b.
\]
The \(L_2\)-calculation retains the central term
\(L_2L_{-2}Tb=(4h+4+12n)Tb\).

For \(h\equiv3\pmod4\), \(\gamma_h\) is even. Thus this new even quasiprimary belongs to \(\mathcal E_{h+3}\), and its complete characteristic defect vanishes by (17). It and every iterated \(\mathcal Q\)-descendant give another explicit positive family.

For \(h\equiv1\pmod4\), the remaining correction also becomes particularly small. Write \(B_s=b_{h-1-s}\) and let \(U_s\) denote the physical modes of (24a). Since
\[
L_1Tb=2hb,\qquad L_1^{[a]}Tb=0\quad(a\geq2),
\]
formula (13) reduces modulo two to
\[
\mathcal K_{m,r}(u)
\equiv
\gamma_h\binom{r+1}{3}
\operatorname{Tr}_{P_m}
\left(
U_{-r}L_{-r}B_0
-L_{-r}B_{-2r}U_r
\right)
\pmod{2R}.
\tag{24d}
\]
The coefficient \(\binom{r+1}{3}\) is odd exactly when \(r\equiv2\pmod4\). Thus the only remaining paths for this constructed family have that frequency. Formula (24d) retains their mixed odd-primary state, their original grades, and the original physical adjoint; no vanishing of these remaining traces is claimed.

## The differential step retains an explicit translation contact

The closure (22) is not silently extended to the entire raw differential module. For a constant \(u\in\mathcal E_h\), the complete Ward formula gives
\[
\nabla_{\mathrm{raw}}u
\equiv\mathcal Q_h(u)+T^{[2]}u
\pmod{2S[[q]]}.
\tag{25}
\]
Here all the \(\kappa_jL_{j-1}u\) terms have been retained before using their actual evenness; \(h\) is even and \(L_1u=0\). The additional coefficient derivative must also be included for a nonconstant series.

The exact physical modes of the remaining translation term are
\[
(T^{[2]}u)_{h+1-s}
=\binom{h+1-s}{2}U_s.
\tag{26}
\]
Consequently its two path families carry the distinct integral coefficients
\[
A_{h,r}=\binom{h+1+r}{2},\qquad
B_{h,r}=\binom{h+1-r}{2},
\qquad
A_{h,r}-B_{h,r}=r(2h+1).
\tag{27}
\]
For the same actual first-family paths (4),
\[
\boxed{
\mathsf W_n(T^{[2]}u)
=\sum_{\text{paths}}
\left(
B_{h,r}(Z_{m,r}+Z_{m,r}^\dagger)
+r(2h+1)Z_{m,r}
\right).
}
\tag{28}
\]
All geometric-series translates remain in this sum. In particular, the two families cannot be assigned the same coefficient modulo two when \(r\) is odd.

Formula (28) is a finite source recursion for the term left by (25). If its two displayed sums are denoted \(A\) and \(B\), their full characteristic defect includes
\[
\mathfrak d_C(A+B)
=\mathfrak d_C(A)+\mathfrak d_C(B)
-\operatorname{Tr}(AB).
\tag{29}
\]
The cross trace in (29) remains part of the problem. Thus (22) and (25) do not by themselves settle all \(G(\nabla_{\mathrm{raw}})\)-rows on a nonconformal primary input.

## Actual restricted relations on the lowering state

The full positive-coordinate action gives a further genuine relation, independently of an assumed primary decomposition. Its restricted characteristic-two action satisfies
\[
L_j^2-\mathbf1_{2\mid j}L_{2j}=0
\quad\text{on }S/2S,\qquad j\geq0.
\tag{30}
\]
This is the accepted [positive restricted-coordinate identity](restricted-conformal-tail.md#the-actual-conformal-central-state), valid over \(R/2R\), including nilpotents from ramification.

For the actual lowering state \(v=L_2u\), equation (8) converts (30) into
\[
\boxed{
(L_2-L_1^{[2]})v\in2S,
}
\tag{31}
\]
and, more generally,
\[
\boxed{
L_jL_1^{[j-2]}v
-\mathbf1_{2\mid j}L_1^{[2j-2]}v
\in2S\qquad(j\geq2).
}
\tag{32}
\]
For odd \(j\), the harmless sign from (8) disappears modulo two. These are actual finite lowering-state relations: every term has weight \(h-2j\), so they terminate as \(j\) increases. Together with (13), they specify a finite source recursion with the full Hasse data retained.

Relations (31)–(32) are weaker than \(v=0\) modulo two. In particular they do not justify dividing the restricted coordinate identity by two or declaring the mixed traces in (13) zero.

## Comparison with the actual cofinite residual source

The accepted [restricted conformal quotient](restricted-conformal-tail.md#a-cofinite-quotient-preserving-any-chosen-finite-range) is available over \(R/2R\), including ramification. Its full-coordinate-stable central ideal \(I_M\) has minimum weight \(4M\), and \(B_M=(S/2S)/I_M\) has finite full \(C_2\) quotient. The [original-current triangle](derived-current-bockstein.md#a-cofinite-residual-source-with-the-original-evaluator) retains the original evaluator and its higher derived terms.

Choose \(4M>n\). Every grade path in (13) and (28) then survives unchanged in \(B_M\), and an ideal-state mode acts as zero on these paths. The parent records this exact mode-window factorization; no quotient dual is needed or chosen.

There is a useful precise consequence for the correction: if the class of \(L_2u\) lies in \(I_M\), full coordinate stability puts every \(L_1^{[a]}L_2u\) there. Formula (13) then vanishes on the original selected grade window modulo \(2R\). This gives the same positive descent (17) for any integral even quasiprimary lift whose image is primary in this specified quotient.

Finite full \(C_2\) of \(B_M\) does not assert that the images of all the lowering states \(L_2u\) vanish. For the remaining inputs, (13) is the exact finite state correction that the genuine quotient relations must address. The original full-state Ward relation, its mixed returns, the physical pairing \(B\), and the factor \(12n\) remain in the comparison.
