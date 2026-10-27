# Charged second endpoint boundary

Author derivation, batch 45. The [entry](../ENTRY.md) and current next step were read in full. The complete paired transfer has an actual finite circle-product correction at its first placement. At its second placement, separating the exterior OPE from the circle tail produces a nonzero boundary after summing all original neutral coevaluations. A finite Virasoro-trace formula computes this boundary. The original finite state representing \(E_0/m\) remains well defined.

The calculation uses the [complete transfer state](charged-complete-transfer-state.md), including its original divided Möbius operations, both coevaluations, both coefficient placements, ordinary product junction and raising branch. It does not infer physical Fourier-circle membership from ordinary tensor-circle membership or from agreement on a selected bottom.

## Actual trace-adjoint state

Retain

\[
U=(V^{\otimes m})^{C_m},\qquad
h=nm,\qquad N=2h,\qquad
m>\max(2n,3),
\]

with the original prime \(m\), neutral reflection \(r_0\), and invariant form \(B_U\). Its conformal vector is denoted by \(\omega\). In this note \(\omega\) is the neutral tensor conformal vector, of central charge \(24nm\).

For the actual dual bases \(b_\lambda,b^\lambda\) of \(U_a\), put

\[
c^\epsilon_{\lambda,A}
=L_1^{[a-A]}r_0^\epsilon b^\lambda,\qquad
d_{\lambda,B}=L_1^{[a-B]}b_\lambda,
\qquad 0\le A,B\le a,
\tag{1}
\]

and define an actual state in every weight \(d\):

\[
\boxed{
f^\epsilon_{a,d}
=\sum_{\lambda,A,B}(-1)^B
(c^\epsilon_{\lambda,A})_{A+B-d-1}d_{\lambda,B}.
}
\tag{2}
\]

The labels and their pairing are unchanged. The family
\(\widehat f^\epsilon_a=(f^\epsilon_{a,d})_{d\ge0}\) belongs to the graded product \(\widehat U=\prod_{d\ge0}U_d\). Equivalently, weight by weight,

\[
\widehat f^\epsilon_a
=(-1)^a\sum_\lambda
Y(e^{L_1}r_0^\epsilon b^\lambda,1)e^{-L_1}b_\lambda.
\tag{3}
\]

For every \(u\in U_d\), its exact defining pairing is

\[
\boxed{
B_U(u,f^\epsilon_{a,d})
=(-1)^d\operatorname{Tr}_{U_a}(r_0^\epsilon o(u)).
}
\tag{4}
\]

Indeed, move the first field in (3) across the invariant form. Its adjoint label is
\(e^{L_1}(-1)^{L_0}e^{L_1}r_0^\epsilon b^\lambda=(-1)^ar_0^\epsilon b^\lambda\).
Skew symmetry then moves \(e^{L_{-1}}\) onto \(e^{-L_1}b_\lambda\), canceling these two divided coordinate actions. The remaining contraction is
\(\sum_\lambda B_U(Y(u,-1)r_0^\epsilon b^\lambda,b_\lambda)\). Only the zero mode contributes, proving (4). Every pairing in this argument is finite.

Write

\[
\chi^\epsilon_a=\operatorname{Tr}_{U_a}(r_0^\epsilon),
\qquad \alpha_a=\chi^1_a.
\]

Equation (4), the derivative identity and adjointness give

\[
\boxed{
\begin{aligned}
f^\epsilon_{a,0}&=\chi^\epsilon_a\mathbf1,&
f^\epsilon_{a,1}&=0,\\
L_1f^\epsilon_{a,d+1}&=d f^\epsilon_{a,d},&
B_U(\omega,f^\epsilon_{a,2})&=a\chi^\epsilon_a.
\end{aligned}}
\tag{5}
\]

For the weight-one statement, \(u_0^\dagger=-u_0\) and \(r_0^\dagger=r_0\), so \(\operatorname{Tr}(r_0^\epsilon u_0)=0\). No commutation of \(u_0\) with \(r_0\) is needed. In particular, every \(f^\epsilon_{a,2}\) is quasiprimary.

The reflection character is

\[
\sum_{a\ge0}\alpha_at^a
=f_V(t)f_V(t^2)^{(m-1)/2},
\qquad f_V(t)=\sum_{j\ge0}\dim V_j\,t^j.
\tag{6}
\]

Thus \(\alpha_N>0\). Equations (5) imply that \(f^1_{N,d}\ne0\) for every \(d\ge2\). This is an actual infinite state family, with its original coevaluation.

## Coordinate change in the graded product

For homogeneous \(c\in U_A,d\in U_B\), retain the actual ordinary full circle

\[
C_q(c,d)=\operatorname{Res}_w
\frac{(1+w)^A}{w^{q+2}}Y(c,w)d.
\]

The literal split from the preceding note is

\[
(1+\xi)^AY(c,\xi)d
=\mathfrak P(c,d;\xi^{-1})
+\xi\sum_{q\ge0}\xi^qC_q(c,d).
\tag{7}
\]

The fixed-label cancellation and its retained bottom return are treated separately in [the finite completion boundary](circle-completion-return-boundary.md); the [annular topology calculation](annular-circle-tail-topology.md) gives its actual analytic consequence. A graded resummation alone supplies no finite circle membership. For the complete source here, use

\[
\widehat U_y=\prod_{d\ge0}U_d((y)),
\qquad \xi=\frac{1-y}{y}.
\tag{8}
\]

This allows the lower Laurent bound to depend on \(d\).

Now retain all original factors in the complete transfer. Let
\(\mathcal B^\epsilon_a(y)=[z^a]\mathcal B^\epsilon_m(z,y)\). Define its exterior and circle branches by substituting (7) into its actual label formula. With
\(\xi=(1-y)/y\), the circle branch is

\[
\mathcal T^\epsilon_a(y)
=\sum_{\lambda,A,B}(-1)^B
y^{a-B}(1-y)^{A+B-N}
\xi\sum_{q\ge0}\xi^q
C_q(c^\epsilon_{\lambda,A},d_{\lambda,B}).
\tag{9}
\]

Each weight component is a finite rational Laurent expression. The exterior branch simplifies exactly to

\[
\boxed{
\operatorname{pr}_{U_d}\mathcal E^\epsilon_a(y)
=y^{a-d}(1-y)^{d-N}f^\epsilon_{a,d},
\qquad
\mathcal B^\epsilon_a=\mathcal E^\epsilon_a-\mathcal T^\epsilon_a.
}
\tag{10}
\]

The cancellation of the powers of \(1-y\) in this formula uses both divided coordinate actions in (1). These expressions lie in \(\widehat U_y\), which is larger than a Laurent series with a uniform lower bound and coefficients in \(\widehat U\). Write \(\mathcal E^\epsilon(z,y)=\sum_{a\ge0}z^a\mathcal E^\epsilon_a(y)\), and similarly for \(\mathcal T^\epsilon\).

The actual principal-part state \(\mathcal B^\epsilon_a(y)\) has weights at most \(2a\). At the second endpoint it has the especially simple finite formula

\[
\boxed{
\mathcal B^\epsilon_{a,0}
=(-1)^a\sum_\lambda
(e^{L_1}r_0^\epsilon b^\lambda)*b_\lambda
\in\bigoplus_{d=a}^{2a}U_d.
}
\tag{11}
\]

The first label of \(*\) is interpreted componentwise. Formula (11) is obtained directly from the original principal part; it uses no completed action.

## Both relative placements

The exterior part of the two original relative placements is

\[
\boxed{
\begin{aligned}
[y^h]\mathcal E^1_h(y)
&=\sum_{d=0}^{N-1}\binom{N-1}{d}f^1_{h,d},\\
[y^0]\mathcal E^1_N(y)
&=\sum_{d\ge N}(-1)^{d-N}f^1_{N,d}.
\end{aligned}}
\tag{12}
\]

The first expression is finite. The second has a nonzero component in every weight \(d\ge N\), by (5)–(6). Their difference cannot cancel that tail.

The first circle correction is also a literal finite source:

\[
\boxed{
[y^h]\mathcal T^1_h(y)
=\sum_{\lambda,A,B}(-1)^B
\sum_{q\ge0}\binom{N-A-1}{q+B+1}
C_q(c^1_{\lambda,A},d_{\lambda,B}).
}
\tag{13}
\]

Only \(q\le N-A-B-2\) contributes. At the second placement, put \(k=q+B+1-N\). Its coefficient in (9) is instead

\[
(-1)^B(-1)^k\binom{k+A}{A}
\quad(k\ge0),
\tag{14}
\]

with no upper cutoff on \(q\). Thus retaining the original factors distinguishes the two placements. A finite resummation for a fixed bare label does not remove the original second endpoint.

## Finite first paired placement

Use the original ordinary product order
\(\mathcal B^0*\mathcal B^1\). Every product below retains the actual bottom projector junction when its zero mode acts on \(V_n\).

The complete first exterior extraction is the finite actual state

\[
\boxed{
\mathscr E_{\mathrm{first}}
=\sum_{a+b=N}
\sum_{\substack{r,s\ge0\\r+s<2N}}
\binom{2N-1}{r+s}
f^0_{a,r}*f^1_{b,s}.
}
\tag{15}
\]

Indeed, its scalar coefficient is

\[
[y^N]y^{N-r-s}(1-y)^{r+s-2N}
=\binom{2N-1}{r+s}.
\tag{16}
\]

This vanishes when \(r+s\ge2N\), before any infinite product of completed states is taken.

The entire first circle correction is finite as an actual labelled source as well. To make the bounds explicit, take an exterior state \(f_{a,r}\), a circle label pair of weights \(C,D\) from neutral weight \(b\), and \(a+b=N\). The coefficient multiplying its product with \(C_p(c_C,d_D)\) is

\[
\boxed{
(-1)^D\binom{2N-C-1}{r+D+p+1},
\qquad r+p\le2N-C-D-2.
}
\tag{17}
\]

The formula applies to either product order, with the circle's first-label weight in the upper binomial. For two actual circle factors from label weights \(A,B\) and \(C,D\), the coefficient is

\[
\boxed{
(-1)^{B+D}
\binom{2N-A-C-1}{B+D+q+p+2},
\qquad
q+p\le2N-A-B-C-D-3.
}
\tag{18}
\]

Consequently

\[
\mathscr C_{\mathrm{first}}
=[z^Ny^N]\left(
\mathcal E^0*\mathcal T^1+
\mathcal T^0*\mathcal E^1-
\mathcal T^0*\mathcal T^1\right)
\tag{19}
\]

is defined by the finite sums (17)–(18), with the original coevaluation indices and product order. Its difference from (15) is exactly the original complete first placement. Each summand displays an actual full-circle factor. The zero mode of every such finite product vanishes on every ordinary \(U\)-bottom, by the ordinary bottom product identity. No integral presentation of the whole circle ideal is needed for this zero-mode statement.

Equations (17)–(19) specify an evaluated circle-product source: the neutral circle factor is evaluated and then multiplied in the displayed ordinary star order. They are not a literal Fourier-circle-label witness. No finite ideal expansion turning these products into a sum of single physical Fourier circles is supplied. Both original coevaluations and their combined source cost remain in the evaluated products.

The subsequent [neutral circle-product record](charged-neutral-circle-product.md) gives integral right closure in (3) and the finite single-circle expansion of \(\mathscr C_{\mathrm{first}}\) in (7)–(8), at the unchanged original source cost.

This gives a finite formula retaining the entire defect:

\[
\boxed{
\mathfrak e_m
=\mathscr E_{\mathrm{first}}
-\sum_{a+b=2N}\mathcal B^0_{a,0}*\mathcal B^1_{b,0}
-\mathscr C_{\mathrm{first}}.
}
\tag{20}
\]

The second term here is exactly (11), not a separately regularized exterior tail. Equations (13) and (20) are finite source identities. They do not identify the actual magnetic numerator \(F_h-X_h\) with these states.

## Complete second boundary

The second exterior placement requires a separate calculation. Let \(Q_T\) be the actual state-weight cutoff through \(T\), applied before taking products, and define

\[
\begin{aligned}
\mathscr E^{[T]}
&=\left([z^Ny^N]-[z^{2N}y^0]\right)
\left((Q_T\mathcal E^0)*(Q_T\mathcal E^1)\right),\\
\mathscr C^{[T]}
&=\left([z^Ny^N]-[z^{2N}y^0]\right)
\left((Q_T\mathcal E^0)*(Q_T\mathcal T^1)
+(Q_T\mathcal T^0)*(Q_T\mathcal E^1)
-(Q_T\mathcal T^0)*(Q_T\mathcal T^1)\right).
\end{aligned}
\tag{21}
\]

For every \(T\ge4N\), these are finite actual states and

\[
\boxed{\mathfrak e_m=\mathscr E^{[T]}-\mathscr C^{[T]}.}
\tag{22}
\]

This exact cancellation follows from (10) and the weight bound on \(\mathcal B_a\). A state-weight cutoff of a full-circle series need not itself be a sum of full circles; (21) is a boundary diagnostic, not a replacement algebraic circle witness.

The second exterior extraction before the final subtraction in (21) is

\[
\mathscr E_{\mathrm{second}}^{[T]}
=\sum_{a+b=2N}
\sum_{\substack{0\le r,s\le T\\r+s\ge2N}}
(-1)^{r+s-2N}f^0_{a,r}*f^1_{b,s}.
\tag{23}
\]

Its weight-two component has a particularly exact form. Set
\(v_b=f^1_{b,2}\). A Zhu product of weights \(r,s\) has output weight at least \(s\). The \(s=1\) term is zero by (5), and \(s=0\) cannot meet the constraint \(r+s\ge2N\) while producing weight two. Thus

\[
\boxed{
\operatorname{pr}_{U_2}\mathscr E_{\mathrm{second}}^{[T]}
=\sum_{a+b=2N}\sum_{r=2N-2}^{T}
(-1)^r o(f^0_{a,r})v_b.
}
\tag{24}
\]

This uses the full sum over \(a+b=2N\), not a chosen neutral grade or an isolated stress label.

For any quasiprimary \(v\in U_2\), invariant-form adjointness and (4) give

\[
B_U(\omega,o(f^0_{a,r})v)
=\operatorname{Tr}_{U_a}o(v_{3-r}\omega).
\tag{25}
\]

For \(r>a+2\) and \(r\ge4\), the actual normal-product identity
\(v_{3-r}\omega=(T^{(r-4)}v)_{-1}\omega\) yields

\[
\boxed{
(-1)^r\operatorname{Tr}_{U_a}o(v_{3-r}\omega)
=\sum_{k=-1}^{a}
\binom{r+k-3}{k+1}
\operatorname{Tr}_{U_a}\!\left(L_{-k}v_{k+1}\right).
}
\tag{26}
\]

To verify the truncation, the negative-mode part of the normal product has \(k\le-2\) and coefficient \(\binom{-k-2}{r-4}\). A nonzero coefficient requires \(-k\ge r-2>a\), so its rightmost positive Virasoro mode kills \(U_a\). The other part has \(k\ge-1\), and \(v_{k+1}\) kills \(U_a\) for \(k>a\). The term \(k=-1\) is the actual raising path \(L_1v_0\) through \(U_{a+1}\); it has been retained.

Define the finite polynomial

\[
\boxed{
p(t)=\sum_{a+b=2N}\sum_{k=-1}^{a}
\binom{t+k-3}{k+1}
\operatorname{Tr}_{U_a}\!\left(L_{-k}(v_b)_{k+1}\right).
}
\tag{27}
\]

For \(T>4N\), the first placement has already stabilized, so (24)–(27) imply

\[
\boxed{
\begin{aligned}
B_U(\omega,\mathscr E^{[T]}-\mathscr E^{[T-1]})
&=-p(T),\\
B_U(\omega,\mathscr C^{[T]}-\mathscr C^{[T-1]})
&=-p(T).
\end{aligned}}
\tag{28}
\]

The polynomial \(p\) is nonzero, including after the complete original coevaluation sum. Put

\[
b_*=
\begin{cases}
1,&V_1\ne0,\\
2,&V_1=0,
\end{cases}
\qquad a_*=2N-b_*.
\tag{29}
\]

Then \(v_b=0\) for \(b<b_*\), whereas \(B_U(\omega,v_{b_*})=b_*\alpha_{b_*}>0\). For \(a\ge2\), rectangular trace cyclicity through the actual vacuum gives

\[
\boxed{
\operatorname{Tr}_{U_a}\!\left(L_{-a}v_{a+1}\right)
=\operatorname{Tr}_{U_0}\!\left(v_{a+1}L_{-a}\right)
=\binom{a+1}{3}B_U(\omega,v).
}
\tag{30}
\]

Here \(L_{-a}\mathbf1=T^{(a-2)}\omega\), and the divided derivative identity gives the displayed integer binomial. Hence

\[
\boxed{
p(t)=\gamma\binom{t+a_*-3}{a_*+1}
+\text{a polynomial of degree at most }a_*,
\qquad
\gamma=b_*\alpha_{b_*}\binom{a_*+1}{3}>0.
}
\tag{31}
\]

Only the pair \(a=a_*,b=b_*\) can contribute this degree. Every other pair in the complete source has lower degree. This proves the asserted surviving boundary without positivity of the VOA invariant form.

Equivalently, the partial boundary has leading binomial
\(\gamma\binom{T+a_*-2}{a_*+2}\), up to a polynomial of degree at most \(a_*+1\) and its initial constant. An Abel marker records its exact pole:

\[
\boxed{
\lim_{x\to1}(1-x)^{a_*+2}
\sum_{r\ge r_0}p(r)x^r=\gamma
}
\tag{32}
\]

for any sufficiently large fixed \(r_0\). This is the rational generating function of the finite polynomial (27); it is not a prescription to discard the pole or choose a finite part.

The first full paired source cannot cancel (31), because its finite expression (15) has already stabilized. The separated exterior and circle branches therefore do not converge even in the weight-two component of the graded product. A fixed scalar clearing their original source does not change this conclusion. The same nonzero polynomial increments fail to tend to zero in a nonarchimedean coefficient field: a fixed congruence subsequence preserves a nonzero value's valuation.

## Original source cost and retained boundary

If \(\pi^{\delta_a}\) clears the original neutral coevaluation in weight \(a\), then it clears each contracted state in (2), each weight component of (3), every finite circle correction in (13), and every finite cutoff of the corresponding normalized source. Equations (15)–(23) use the original two-source cost \(\delta_a+\delta_b\). All coefficient formulas are integer binomials and actual divided coordinate operations. The polynomial trace detector cancels its first coevaluation exactly through (4); this fact alone does not improve the conductor of the original whole state.

The finite first-placement source (17)–(20) is available for further actual tensor-source comparison. At the second placement, (27)–(31) specify a boundary that a continuation must retain or cancel with an additional actual source. Removing that boundary is not justified by a completed bare-circle cancellation.

These are state-level conclusions. They do not assert a pole or nonintegrality of the selected scalar \(E_0/m\), which is represented by the unchanged finite state \(\mathfrak e_m\), nor do they show that its selected trace detects the weight-two pairing used above. They do not identify ordinary tensor-circle products with the prescribed coordinate-normalized Fourier source. A finite algebraic relation at that source, or a completion equipped with an explicit boundary correction and a proved descent, remains necessary.

The new coefficient bounds and the two endpoint coefficient formulas were checked exactly for \(2\le N\le7\), with 84,724 integer coefficient comparisons. The actual state, normal-product, trace and leading-boundary identities are the author derivations above. No VOA-family divisibility scan or unchanged proof was rerun.
