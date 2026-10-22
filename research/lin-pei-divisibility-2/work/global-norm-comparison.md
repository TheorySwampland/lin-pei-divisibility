# Global norm comparison

Status: an actual extra-point elliptic function realizes the old affine moving-origin action. A simpler integral elliptic function has norm one with only simple retained-mark poles, including over the fixed shape divisor. Its finite proper-origin pushforward gives an explicit two-step relative complex. That complex transfers the selected critical class to \(H^1(\mathcal O)\) with coefficient unchanged; it does not cancel the class. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full, starting from clean batch \(9f53f7c\). The [selected cyclic finite Ward transport](cyclic-global-transport.md), including its cyclic invariance, is an accepted input. The task is to transport the actual moving-origin primitive through that comparison and determine what happens when the origin is forgotten.

Write \(A\) for the integral shape ring completed in the radial parameter \(q\). The retained marked Tate curve \(C/A\) has
\[
Q=a(\lambda)q^r,\qquad
p_i=q^{i-1}U_i,\qquad p_1=1,\qquad r=3,4.
\tag{1}
\]
Its central fibre is the actual \(I_r\) cycle. The marked points lie on separate components. The active edges are
\[
(e_1,\ldots,e_r)=
\begin{cases}
(q,(\lambda-1)q,-\lambda q),&r=3,\\
(q,\lambda q,-q,-\lambda q),&r=4.
\end{cases}
\tag{2}
\]
In particular \(\sum_i e_i=0\). No opposite-point collision factor \(\lambda^2-1\) is inverted in the four-cycle shape ring.

The retained shape divisors are \(\Delta_3=(\lambda^2-\lambda+1)\) and \(\Delta_4=(\lambda^2-1)\). On the cyclic plumbing plane these are parameter directions; no additional collision among the retained Tate marks is asserted there. The divisor \(D\) used below will instead denote the sum of those actual marked sections.

Let \(W\) be the actual integral global regular-current Ward quotient used by the selected construction. It may have torsion and need not have finite rank. Denote its selected cyclic invariant coefficient by \(m\). Whenever the scalar critical extraction is applied, the accepted calculation gives
\[
\operatorname{Tr}_{\mathrm{crit}}(m)
=\binom{rn}{r}d_n
\equiv n d_n\pmod r,
\qquad d_n=\dim V_n.
\tag{3}
\]
All coefficient constructions below are split over \(A\) before taking the group action, so tensoring them with \(W\) does not require a flatness assumption.

## An actual elliptic moving origin

Let \(a\) be an additional point of the Tate curve and put
\[
Z_i(a)=Z(a/p_i,Q).
\tag{4}
\]
Each \(Z_i\) has quasiperiod \(-1\) under \(a\mapsto Qa\). Cyclic relabelling and reselection of the identity give, with the compatible deck representatives,
\[
gZ_i=Z_{i+1}\quad(i<r),\qquad
gZ_r=Z_1+1.
\tag{5}
\]
The actual units \(U_i\) in (1) remain in these formulas. Replacing the retained positions by their leading monomials is unnecessary.

The combination
\[
t(a)=\sum_{i=1}^r e_i Z_i(a)
\tag{6}
\]
is elliptic, since the coefficients sum to zero. Equations (2) and (5) give
\[
g t=t+e_1.
\tag{7}
\]
Thus substitution of (6) in the old moving-origin polynomial is an actual equivariant scalar map, not a formal identification of unrelated origin coordinates. It realizes the affine action underlying
\[
u_3=\frac{t^2}{xy},\qquad
u_4=-\frac{t^3}{xy(x+y)}.
\]

This is a scalar map of cyclic Tate complexes. It does not identify the full old state-valued expression \(E(t)\mu_r\) with translation on the Tate curve. The function \(t(a)\) is not a global additive coordinate: pushing \(\partial_t\) to the actual origin would require \((\delta_a t)^{-1}\delta_a\), introducing poles on its ramification divisor. That additional state-valued comparison is not used below.

Because every \(e_i\) is divisible by \(q\), write \(t=q\Theta\). The substituted primitives are
\[
u_3(t(a))=\frac{\Theta^2}{\lambda},
\qquad
u_4(t(a))=-\frac{\Theta^3}{\lambda(1+\lambda)}.
\tag{8}
\]
The apparent negative powers of \(q\) cancel in this actual substitution. The dyadic shape pole is different: at \(p_1\), the principal part of \(\Theta\) is \(1/v_1\), where \(v_1=a/p_1-1\). Hence the cubic principal term in the second expression of (8) is
\[
-\frac{1}{\lambda(1+\lambda)v_1^3}.
\]
It has a genuine pole at \(\lambda=-1\). The cyclic orbit forces the corresponding boundary layer at \(\lambda=1\). The [polynomial origin calculation](origin-boundary-extension.md) specifies this defect in its finite coefficient lattice. It is a limitation of that polynomial presentation, rather than an obstruction to every elliptic primitive.

## A simple-pole primitive through the fixed divisor

Define
\[
f_i=
\begin{cases}
Z_{i+1}-Z_i,&i<r,\\
Z_1+1-Z_r,&i=r.
\end{cases}
\tag{9}
\]
These are actual elliptic functions. Equations (5) give
\[
g f_i=f_{i+1},\qquad
\sum_{i=1}^r f_i=1.
\tag{10}
\]
Consequently
\[
\boxed{N_r f_1=1.}
\tag{11}
\]

Each \(f_i\) has only simple poles at two adjacent retained points. It has no \(q\)-denominator and no factor \((1+\lambda)^{-1}\) or \((1-\lambda)^{-1}\). The node regularity follows from the actual \(I_r\) expansions: if \(a=q^j x\) on a node chart \(xy=q\), then \(a/p_s=q^{j-k_s}x/U_s\). For \(j\geq k_s\), this ratio and \(Q/(a/p_s)\) are regular. For \(j<k_s\), use
\[
Z(\zeta,Q)=1-Z(\zeta^{-1},Q),\qquad
\zeta^{-1}=q^{k_s-j-1}U_s y.
\]
The integer constants cancel in each elliptic difference or contribute the integral wrap term in (9). Thus (11) remains available on the retained fixed shape divisor.

This is stronger than the trace-two element in the polynomial \(\Theta\)-algebra. The extra elliptic functions supply a trace-one element outside that algebra.

On the open set where the old primitive (8) is defined, its replacement by \(f_1\) is also an explicit Tate homotopy. Set \(w=u_r(t(a))-f_1\), so \(N_rw=0\), and
\[
s_i=\sum_{j=0}^{i-1}g^jw,\qquad
v=\sum_{i=0}^{r-1}g^i(f_1)s_i.
\]
The accepted trace-one identity gives
\[
(1-g)v=w.
\tag{12}
\]
The comparison uses only finitely many products. Its origin pole order is at most \(r\). The homotopy can retain the old shape poles, while the new primitive itself extends integrally across the fixed divisor.

## The actual Ward carrier

On the origin open \(U=C^{\mathrm{sm}}\setminus D\), add a new \(M\)-module marked point at \(a\), with its vacuum state. There is a well-defined map from the old Ward presentation to the new one,
\[
\pi^*W\longrightarrow W_+,\qquad
[v]\longmapsto[v\otimes\mathbf1].
\tag{13a}
\]
Indeed, every old global current is regular at the extra point, and its nonnegative modes annihilate the new vacuum. Thus an old Ward relation maps to a new Ward relation. The map is equivariant under the actual action on the marked curve. Multiplication by \(f_i(a)\) consequently places (16) below in a genuine marked global-current quotient.

This assertion needs no integral propagation-of-vacua isomorphism. In particular it does not identify all of \(W_+\) with \(\pi^*W\).

The selected scalar sewing comparison also extends over the relevant stabilization bubbles. When the extra point meets a retained mark, the inserted field is \(Y(\mathbf1)=\operatorname{id}\). When it reaches a node and the stabilization inserts a vacuum bubble, the two plumbing parameters \(u,v\) have product equal to the old parameter. On each finite grade, the canonical propagators satisfy
\[
C_h(u)\circ C_h(v)=C_h(uv).
\tag{13b}
\]
This is the contraction of \(M_h\) with its actual module dual \(N_h\); it uses the canonical evaluation and coevaluation, not an integral identification \(M_h=N_h\). Therefore the additional vacuum bubble changes neither the selected trace nor its critical coefficient.

The scalar map from the old moving-origin ring is used contravariantly by (6). No trace along \(t:C\to\mathbb P^1\) is taken: generically that map has degree \(r\), and its ordinary finite trace would send the unit to \(r\), losing the normalization required here.

There is also an actual finite evaluation on the old configuration open. The origin Ward calculation constructs \(r\) equivariant smooth origin sections \(O_i\), one on each component, satisfying \(t(O_i)=-qA_i\), where \(qA_i\) are the original affine vertices. It does this by solving the central-component equation with unit derivative and lifting \(q\)-adically. The normalized old orbit algebra evaluates isomorphically on this divisor. The absolute algebra instead gives its explicit \(q\)-weighted sublattice.

On these sections the old coefficients \(u_r(t(O_i);q,\lambda q)\) are independent of \(q\). Their multiplication therefore commutes with the selected radial jet, and vacuum insertion supplies its actual Ward realization. This finite comparison is restricted to the old pairwise-difference open; it does not extend the fourfold orbit sections through \(\Delta_4\). The functions (9) give the distinct boundary extension used here.

## The finite proper-origin complex

Put \(D=p_1+\cdots+p_r\) on the actual proper curve \(C\), and let
\[
F=H^0(C,\mathcal O_C(D)),\qquad
P=H^0(C,\mathcal O_C(D)/\mathcal O_C).
\tag{13}
\]
Let \(\eta_i\) denote the principal part \(1/v_i\) at \(p_i\). The principal-part map has
\[
\operatorname{pp}(f_i)=\eta_{i+1}-\eta_i
\]
with cyclic indices. The \(f_i\) form an integral basis of \(F\), and the \(\eta_i\) form an integral basis of \(P\).

Here is a direct basis argument. For any section of \(\mathcal O_C(D)\), its simple-pole coefficients have sum zero by the residue theorem for the invariant dualizing differential \(da/a\). A vector with sum zero is an integral linear combination of the adjacent differences \(\eta_{i+1}-\eta_i\). Subtracting the corresponding combination of the \(f_i\) leaves a global regular function, hence an element of \(A\); this is generated by \(\sum_i f_i=1\). A linear relation among the \(f_i\) first forces all coefficients equal by principal parts, and then forces their common value to be zero by (10).

Both bases are permuted cyclically. The resulting exact sequence is
\[
\boxed{
0\longrightarrow A
\xrightarrow{\,1\mapsto\sum_i f_i\,}
F
\xrightarrow{\operatorname{pp}}
P
\xrightarrow{\,\sum\operatorname{res}\,}
A
\longrightarrow0.
}
\tag{14}
\]
The last \(A\) is \(H^1(C,\mathcal O_C)\), normalized by the invariant differential. In these bases, (14) is the actual geometric version of
\[
0\longrightarrow A
\longrightarrow A[C_r]
\xrightarrow{\,g-1\,}
A[C_r]
\longrightarrow A
\longrightarrow0.
\tag{15}
\]
In particular, both middle terms are induced modules. The final term is present because the proper origin curve has arithmetic genus one.

This calculation is finite in the origin direction before taking any scalar trace. It does not replace the marked curve by a projective origin line or assume that a finite origin representation is already the finite critical grade.

The [origin Ward calculation](origin-ward-transport.md) gives the marked-point implementation and the exact coordinate action used in (5)–(14).

## The selected class and its node obstruction

Tensor (14) with \(W\), with the diagonal semilinear cyclic action. The sequence remains exact, and the middle terms remain induced: the state action is removed successively from their cyclic summands. In particular their Tate cohomology vanishes, regardless of the rank or torsion of \(W\).

For the selected invariant \(m\), the actual primitive is
\[
b=f_1m,\qquad N_rb=m.
\tag{16}
\]
Its proper-origin defect is equally explicit:
\[
\operatorname{pp}(b)
=(\eta_2-\eta_1)m
=(g-1)(\eta_1m).
\tag{17}
\]
With the Tate differential \(1-g\), take \(c=-\eta_1m\). Then
\[
(1-g)c=\operatorname{pp}(b),\qquad
\sum\operatorname{res}(c)=-m.
\tag{18}
\]
Thus the two-step connecting map of the actual proper-origin complex sends the class of \(m\) to its negative. Reversing the chosen Hodge generator makes this the usual identity periodicity map. There is no factor of two, three, or four.

Equivalently, with \(J=F/A\), the relative element
\[
\overline{f_1m}\in W\otimes_AJ
\tag{19}
\]
has norm zero and connecting class \(m\). The additional exact sequence
\[
0\longrightarrow W\otimes_AJ
\longrightarrow W\otimes_AP
\longrightarrow W
\longrightarrow0
\]
identifies its remaining obstruction with the actual \(H^1(\mathcal O_C)\) term. This supplies a geometric location for the residual class, beyond merely observing that the original invariant need not be a norm.

The same calculation can be tensored with the finite fixed-divisor residue module, since every sequence used here splits as a sequence of \(A\)-modules. For the invariant boundary generator \(\beta\), replace \(m\) by \(m\otimes\beta\) in (16)–(18). The critical scalar extraction therefore gives
\[
\pm\binom{rn}{r}d_n\,\beta
\equiv\pm n d_n\,\beta\pmod r.
\tag{20}
\]
The sign is exactly the Hodge orientation in (18); no part of the critical coefficient is discarded. In particular the dyadic calculation retains the full modulus four rather than the exponent-two quotient of the fully localized four-point configuration.

## Increasing the origin pole order

The proper relative calculation is unchanged by the finite pole enlargements required by Hasse distributions. For \(d\geq1\), the modules
\[
F_d=H^0(C,\mathcal O_C(dD)),\qquad
P_d=H^0(C,\mathcal O_C(dD)/\mathcal O_C)
\]
are finite free of rank \(rd\). An explicit cyclic basis of \(F_d\) consists of the \(f_i\), together with
\[
B_{i,j}=\binom{\delta_a}{j}Z_i,\qquad
1\leq i\leq r,\quad 1\leq j<d.
\tag{21}
\]
The binomial derivative is the integral coefficient of \(s^j\) in \(Z_i((1+s)a)\). It kills the quasiperiod constant and has unit highest principal coefficient \((-1)^j\) at pole order \(j+1\). Thus its principal parts supply equivariant higher-pole basis rows of \(P_d\).

Each added row in (21) maps isomorphically to its principal-part row. Consequently the larger proper-origin complex is the simple-pole complex (14) plus contractible summands. Inclusions between finite pole orders act as the identity on its final \(H^1(\mathcal O_C)\) term.

This also describes the increasing union of finite pole orders: no additional finite Euler trace is taken over that infinite union, and increasing the pole allowance does not erase the selected relative class. The assertion does not identify an arbitrary further completion of origin functions or of output conformal weights with this union.

## What is, and is not, forgotten

The finite jet is constructed first on the actual retained-mark Ward quotient. Multiplication by the equivariant functions (9) then supplies its norm primitive after adjoining the additional origin. This order of construction uses only the accepted selected cyclic invariance. It does not assume cyclic equivariance of the full finite transport on arbitrary origin-dependent colored inputs, or commute a divided Ward operation past \(f_1\) without its coefficient derivatives.

The restriction on that order is concrete. An ordinary origin derivative of \(f_i\) can have a double pole, and its order-\(j\) Hasse derivative can have pole order \(j+1\). Thus the finite module \(F=H^0(\mathcal O_C(D))\) is not preserved by all origin distributions. Those distributions lie in larger, still finite pole-order pieces; they cannot be discarded in a claimed intertwining with the selected jet.

Forgetting the origin in degree zero means returning from meromorphic functions to global regular functions. The exact obstruction is (17), followed by the genus-one class (18). Replacing the origin function ring by its finite simple-pole module does not remove that term.

A scalar residue selection from \(P\) cannot produce an equivariant retraction that both kills (18) and preserves the unit: such a retraction would split the explicit periodicity extension on the same selected class. An additional global Ward or derived sewing differential could in principle kill its image, but that requires an actual comparison with the origin complex. It is not a consequence of the trace-one function itself.

The present construction uses no new holomorphicity input. Complex holomorphicity supplies no vanishing of \(H^1(\mathcal O_C)\); for a proper connected genus-one curve that term is the dual of its one-dimensional space of regular dualizing differentials. What remains is a specific integral statement: identify a further differential or holomorphic sewing comparison that kills the class (18) after its critical boundary evaluation, while retaining the coefficient in (20).
