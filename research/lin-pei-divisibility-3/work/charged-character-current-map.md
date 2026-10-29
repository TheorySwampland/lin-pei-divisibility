# Charged character current map

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fifteenth batch. The actual asymmetric return, graph lift, ambient Ward term, and good-frame homotopy are inputs from [the fourteenth-batch construction](asymmetric-charged-index-return.md). This note constructs the additional physical coefficient/current map; it does not repeat the graph conductor calculation. New derivations are by the author and await review.

## Original physical source

Retain the full rank-one associated lattice \(\langle12\rangle\), \([h_m,h_{-m}]=12m\), and its actual commutant modules \(M_x\). Put

\[
E=n-\frac1{24},\quad H_1=M_1[E],\quad H_5=M_5[E],
\quad A_{u,v}=\mathscr S_{u,v}:H_1\to H_5,
\quad B_w=w_{d-1}:H_5\to H_1,
\]

where \(u,v,w\in M_8[d]\) are actual primary ground states, \(d\ge4/3\), and \(\Delta=d+2/3\in\mathbb Z\). The original index is \(\dim H_1-\dim H_5\equiv D\pmod3\). Its two-term complex and asymmetric homotopy remain

\[
[H_1\xrightarrow A H_5],\qquad
dB+Bd=\operatorname{diag}(BA,AB).
\tag{1}
\]

The coefficient cap is the actual opposite \(M_4[d]\) vacuum three-point tensor transported through three original charged coevaluations. Every inverse Gram factor remains. The physical charge and grade path is

\[
1\to-7\to-11\xrightarrow{J}1,
\qquad +2,+3,-5,
\qquad J=(e^h)_{10}.
\tag{2}
\]

All maps below are first identities over the actual arithmetic fraction field \(K\). A common finite conductor for the original seed, projected coefficient maps, and physical coevaluations is retained whenever an integral statement is made. No factor-compatible replacement order or unit charged cap is assumed.

## Multiplication by the actual VOA numerator

Use the original algebraic coordinates and differential

\[
a^3=t(t-1),\quad b^3=(1-\rho)(1-t\rho),
\quad\omega_t=\frac{dt}{a^2},\quad
\eta_*=\omega_t\frac{d\rho}{\rho b}.
\]

The complete actual three-field coefficient form has the shape

\[
\eta_{\mathrm{VOA}}
=\mathcal N(t,\rho)b^{-4}\omega_t\,d\rho
=\mathcal F(t,\rho)\eta_*,
\quad
\mathcal F=\frac{\rho\mathcal N}{(1-\rho)(1-t\rho)}.
\tag{3}
\]

Here \(\mathcal N\) includes the original \(\rho^{2\Delta-3}t(t-1)^{2\Delta-4}\) kernel, the complete ordinary dressed VOA matrix coefficient, all lattice cocycles, and the actual ground caps. Formula (3) may be used entrywise before taking the outer trace or after the full cubic coefficient contraction. In either case \(\mathcal F\) is the actual rational coefficient; it is not replaced by its scalar vacuum term.

The known good-frame identity is

\[
\eta_*=d\mathcal H_*+3\mathcal K,
\qquad
\mathcal H_*=\frac{t-1/2}{\alpha_0^2}\,d\log(x'-t),
\quad x'=\frac{t(1-\rho)}{1-t\rho}.
\]

Its multiplication by the physical coefficient gives the exact new relation

\[
\boxed{\eta_{\mathrm{VOA}}
=d(\mathcal F\mathcal H_*)
-d\mathcal F\wedge\mathcal H_*
+3\mathcal F\mathcal K.}
\tag{4}
\]

The middle term is a real physical contact. Ordinary VOA translation gives, for the dressed ordered product with fixed outer vectors,

\[
\partial_t\bigl(Y(W,1)Y(U,\rho t)Y(V,\rho)\bigr)
=\rho Y(W,1)Y(L_{-1}U,\rho t)Y(V,\rho),
\tag{5}
\]

and the \(\rho\)-derivative has both contributions

\[
tY(W,1)Y(L_{-1}U,\rho t)Y(V,\rho)
+Y(W,1)Y(U,\rho t)Y(L_{-1}V,\rho).
\tag{6}
\]

The derivatives of the full rational kernel in (3) remain in addition to (5)–(6). A current realization must also transport the original output ground extraction, lattice return \(J\), and outer cap. Thus the scalar primitive alone is not a current primitive for \(\eta_{\mathrm{VOA}}\).

## A finite complete lower-grade contact

The physical term in (4) has an exact bounded form after the marked graph residue. Expand the complete commutant density at \(\rho=0\) as

\[
\eta_{\mathrm{VOA}}=
\sum_{r\ge h(M_5)-E}\rho^{r-1}\mathcal R_r(t)\omega_t\,d\rho.
\tag{7}
\]

Every \(r\) is an integer. The actual coefficient \(\mathcal R_r\) retains the two-field product through the exact intermediate space \(M_5[E+r]\), followed by the shifted single mode

\[
B_r=w_{d+r-1}:M_5[E+r]\longrightarrow H_1.
\tag{8}
\]

In particular \(I(\mathcal R_0)=B_wA_{u,v}\). The physical intermediate grade is \(n+2+r\); the dressed single mode is \(W_{\Delta+r-4}\), with shift \(3-r\), and the final lattice mode in (2) still has shift \(-5\). No intermediate grade is reset to \(n+2\).

On the original marked branch \(b=1\) at \(\rho=0\), equation (3) gives

\[
\mathcal F=b\sum_r\mathcal R_r(t)\rho^r.
\]

Put

\[
c_\ell(t)=[z^\ell](1-z)^{1/3}(1-tz)^{-2/3},
\quad
\boxed{\mathcal Q(t)=\sum_{\ell=0}^{E-h(M_5)}c_\ell(t)\mathcal R_{-\ell}(t).}
\tag{9}
\]

The sum is finite and has at most \(n\) terms, since \(h(M_5)\ge23/24\). These are actual lower-grade coefficient maps, not dimension counts or separate scalar moment estimates.

To derive its current meaning, write \(\mathcal F=\sum_k\mathcal F_k(t)\rho^k\) and \(h(t)=(t-1/2)/\alpha_0^2\). The full original primitive is

\[
\mathcal H_*=h(t)\left[
\left(\frac1t+\frac1{t-1}+\frac\rho{1-t\rho}\right)dt
+\frac{d\rho}{\rho(1-t\rho)}\right].
\tag{10}
\]

Consequently

\[
\operatorname{Res}_{\rho=0}(\mathcal F\mathcal H_*)
=h\sum_{j\ge0}t^j\mathcal F_{-j}=h\mathcal Q,
\]

\[
\boxed{\operatorname{Res}_{\rho=0}(d\mathcal F\wedge\mathcal H_*)
=h(t)\,\partial_t\mathcal Q(t)\,dt.}
\tag{11}
\]

Indeed, the coefficient is
\(h[\sum_{j\ge0}t^j\mathcal F'_{-j}+\sum_{j\ge0}(j+1)t^j\mathcal F_{-j-1}]\), which is the full derivative in (11). The \(\rho\)-derivative row is essential for this equality. Substitution in (4) gives the complete marked relation

\[
\boxed{\mathcal R_0\omega_t
=\frac{\mathcal Q(t)}{\alpha_0^2}\,dt
+3\operatorname{Res}_{\rho=0}(\mathcal F\mathcal K).}
\tag{12}
\]

The first term is the full finite return (9), in the actual invariant differential frame \(dt\). It is not already an original \(\omega_t\)-coefficient identity modulo three. Strict character projection and the original Hodge/evaluator comparison must still be applied to the entire right side.

## Complete scalar contacts are integral

The kernels in (9) have a useful exact arithmetic property:

\[
\boxed{I(c_\ell\mathcal A)\subset R\quad(\ell\ge0),
\qquad I(c_0)=1,\quad I(c_\ell)=0\ (\ell>0),}
\tag{13}
\]

where \(\mathcal A=R[t,t^{-1},(1-t)^{-1}]\) is the original evaluator ring. This applies against arbitrary integral actual coefficient multipliers, rather than factoring the nonmultiplicative evaluator.

For completeness put \(\mu_m=I(t^m)=I((1-t)^m)\). The original moment recurrence and Euler's formal hypergeometric transformation give

\[
I\left(t^m(1-z)^{1/3}(1-tz)^{-2/3}\right)
=\mu_m\,{}_2F_1\left(m,\frac13;m+\frac23;z\right),
\tag{14}
\]

and

\[
I\left((1-t)^m(1-z)^{1/3}(1-tz)^{-2/3}\right)
=\mu_m(1-z)^m\,{}_2F_1\left(m,m+\frac13;m+\frac23;z\right).
\tag{15}
\]

For every integer \(m\), the factor \((m)_j/j!\) is an integer, and each remaining Pochhammer ratio is a product of three-units. Partial fractions prove (13). For \(m=0\), (14) is identically one. These are formal identities of the original evaluator, using the same [Gauss series](https://dlmf.nist.gov/15.2.E1) and [Euler transformation](https://dlmf.nist.gov/15.8.E1) as the prior contact construction.

The first two complete kernels are

\[
c_1=\frac{2t-1}{3},\qquad
c_2=\frac{5t^2-2t-1}{9}.
\tag{16}
\]

The first one gives the actual operator relation

\[
I(c_1\mathcal R_{-1})
=-I\bigl(t(t-1)\partial_t\mathcal R_{-1}\bigr).
\tag{17}
\]

It is an integral derivative contact when the full multiplier is integral, not zero in general. Equation (5), the kernel derivative, and the actual cap/current terms below determine its physical meaning. The vanishing \(I(c_\ell)=0\) does not erase \(I(c_\ell\mathcal R_{-\ell})\).

If \(\delta\) is one actual common conductor for the finite collection of original coefficient and cap maps in (9), then (13) proves integrality of \(\delta I(\mathcal Q)\) on that stated carrier. It does not permit cancellation of \(\delta\), prove a unit physical cap, or imply vanishing of the original index.

## A genuine current boundary with the lattice endpoint

The [ambient-current calculation](charged-ambient-current.md) constructs the physical current corresponding to the first derivative rather than treating (17) as a scalar identity. For the dressed insertion points \(\rho t,\rho,1\), use the original vector field

\[
q(z)=z(z-\rho)(z-1),\qquad
Q=L_2-(\rho+1)L_1+\rho L_0.
\]

For the complete dressed primary product \(O\), the exact Ward relation is

\[
\boxed{\rho t(t-1)(\rho t-1)\partial_tO
=[Q,O]-\Delta\bigl(3\rho^2t^2-2\rho(\rho+1)t
+\rho^2-\rho+1\bigr)O.}
\tag{18}
\]

This is an actual one-current Chevalley boundary. Its commutator retains both outer actions. It must also move the original physical return:

\[
\boxed{[Q,J]=5(e^h)_{12}-5\rho J.}
\tag{19}
\]

If the original Heisenberg ground projector is present, its full commutator with \(Q\) remains. The even oscillator and repeated-oscillator contacts, together with (19), must be combined with the physical \(\Delta\)-Ward term before passing to commutant weight \(d\). A raw denominator in one projection term is not a nonintegrality theorem for that complete return.

Thus there is a real current map for the derivative contact in (17), but it is not a zero relation obtained by holding the cap fixed. The child records its full endpoint and projection terms. Neither \(C[1]=0\) nor the vanishing of the different closed Möbius triple density removes those rows.

## Retained character and index comparison

The strict-character cost from the input construction remains

\[
\Pi_\chi\mathcal K=\frac{\Omega}{u_0},\qquad
\chi=(\zeta_3^2,\zeta_3^2),\qquad v_3(u_0^{-1})=-\frac14.
\tag{20}
\]

Multiplication by the actual rational VOA coefficient in (3) does not supply a new unit character projection. It instead adds the complete current contact (11), the finite lower-grade packet (9), and the physical boundary (18)–(19). The original \(I\), Hodge scale, Gram factors, quantum phase and actual lattice grade return remain.

The coordinated opposite-cap source is a different full contraction: its raised reverse and raised forward endpoints have distinct intermediate grades and the retained \(L_2\) Ward returns. No identification of that scale-endpoint trace with the cubic packet (9) is asserted. Any such comparison must preserve both original coevaluations and their complementary caps.

This gives an explicit bounded physical obstruction to applying the scalar good-frame homotopy directly: its missing term is the actual finite packet of shifted modes and field derivatives above, together with the moving lattice/ground cap. The complete original index still requires either a cap-compatible primitive for this entire packet at the original conductor, or a three-unit scalar-return identity with vanishing full defect trace. No such primitive, scalar inverse, divisibility theorem, or eligible counterexample has been obtained.
