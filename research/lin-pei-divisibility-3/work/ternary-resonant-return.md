# The complete resonant ternary return

Research date: 2026-10-28. The complete higher-circle row now reduces modulo nine to a finite grid of resonant smoothing degrees and mode shifts, with every actual seed return explicit. Its literal holomorphic relation retains \(\alpha^3\), the norm state, and the two additional three-torsion caps.

There is also a new mixed good-CM identity: the complete first-jet orbit trace of three original weight-four/current-dual blocks is integral, with every displayed \(\beta\)-denominator cancelled. Equal inputs give a factor of three. The companion zero-jet trace retains an explicit \(1/\beta\) term, so this does not cancel the complete marked residue.

The entry was reread in full. These are author derivations without an independent-review claim. The universal divisibility assertion remains open.

## Fixed source

Let \(R\) be the arithmetic DVR at three, \(S\) the accepted conformal integral seed, \(U=S^{\otimes3}\), \(P_m=S_m\), and \(D=\operatorname{rank}P_n\). Keep the original finite state identity

\[
\alpha\omega=\sum_i a_i\circ b_i,\qquad 0\ne\alpha\in R,
\]

with its elliptic positive-\(q\) terms. No unit condition on \(\alpha\) is imposed. The original physical return is \(q^{-3n}\), and all coefficient extractions below use the unnormalized trace; division by the character is not implicit.

The [previous complete calculation](ternary-regular-current-evaluation.md#complete-higher-circle-trace-congruence) supplies

\[
\begin{aligned}
\operatorname{Tr}_{U_{3n}}o(u\circ_2v)
&\equiv
\sum_{t=1}^{n}t\,
\operatorname{Tr}_{U_{3(n-t)}}
(V_{-3t}U_{3t}-U_{-3t}V_{3t})
\pmod{9R},\\
\sum_i(a_i^{\otimes3})\circ_2(b_i^{\otimes3})
&=\alpha^3\omega^{\otimes3}+N\Xi_\alpha .
\end{aligned}
\tag{1}
\]

The integral norm primitive \(\Xi_\alpha\), its divided trace, the literal functional-dual cap, the elliptic period, and the nonflat node comparison remain in the source.

## Finite elliptic tail

Put

\[
X(x,q)=X_0(x)+\sum_{m\ge1}q^mX_m(x),\qquad
X_0=\frac{x}{(x-1)^2},\quad
X_m=\sum_{d\mid m}d(x^d+x^{-d}-2),
\]

and \(\sigma_3(m)=\sum_{d\mid m}d^3\). The complete positive-\(q\) correction to the level-two kernel has the finite form

\[
\boxed{
[q^m]X(x,q)^3=3\sigma_3(m)X_0(x)+L_m(x),
\qquad L_m\in\mathbb Z[x,x^{-1}],\quad
L_m(x^{-1})=L_m(x),\quad \deg_\pm L_m\le m .
}
\tag{2}
\]

Indeed \(X_m(1+t)=\sigma_3(m)t^2-\sigma_3(m)t^3+O(t^4)\), while

\[
[q^m]X^3
=3X_0^2X_m
+3X_0\sum_{a=1}^{m-1}X_aX_{m-a}
+\sum_{\substack{a,b,c>0\\a+b+c=m}}X_aX_bX_c.
\tag{3}
\]

Only the first term has a pole at \(x=1\); its complete principal part is \(3\sigma_3(m)X_0\). Monic division by \(x-1\) shows that removing it leaves an integral Laurent polynomial. The bounds at zero and infinity give the stated exponent bound. This proves (2) over the original coefficient ring, without averaging over three sheets.

For example,

\[
L_1=0,\qquad L_2=3(x+x^{-1}),\qquad
L_3=x^3+6x^2+30x-20+30x^{-1}+6x^{-2}+x^{-3}.
\tag{4}
\]

These examples are polynomial evaluations of (3), not a VOA-family test.

For homogeneous \(u,v\in U\), write \(U_s=u_{\operatorname{wt}u-1-s}\), and similarly \(V_s\). For a Laurent polynomial \(f\), the exact singular-OPE current formula is

\[
o(\mathcal R_{x^k}(u,v))=[U_{-k},V_k].
\tag{5}
\]

It follows directly from the mode commutator formula with the original binomial coefficient \(\binom{\operatorname{wt}u-1+k}{j}\). No intermediate mode is projected out.

Let \(H_M^{(e)}(u,v)=\operatorname{Tr}_{U_M}o(u\circ_e v)\), where \(e=0,2\), and put \(\ell_{m,k}=[x^k]L_m\). The global integral \(X^3\) residue has the exact, finite, evaluated form

\[
\boxed{
H_N^{(2)}(u,v)
+3\sum_{m=1}^{N}\sigma_3(m)H_{N-m}^{(0)}(u,v)
+\sum_{m=1}^{N}\sum_{k=-m}^{m}
\ell_{m,k}\operatorname{Tr}_{U_{N-m}}[U_{-k},V_k]=0.
}
\tag{6}
\]

This is the complete positive-\(q\) correction, including the ordinary-circle contact. Its proof uses the actual periodic two-point trace and paired node residues from [the integral evaluator](integral-chiral-evaluation.md#an-integral-tate-two-point-kernel). It is not a claim that an arbitrary formal character supplies these OPE traces.

## Two resonant indices

Take \(u=a^{\otimes3}\), \(v=b^{\otimes3}\), and \(N=3n\). Equation (6) has a further exact reduction modulo \(9R\):

\[
\boxed{
H_{3n}^{(2)}(u,v)
+\sum_{\ell=1}^{n}\sum_{s=-\ell}^{\ell}
\ell_{3\ell,3s}\,
\operatorname{Tr}_{U_{3(n-\ell)}}[U_{-3s},V_{3s}]
\equiv0\pmod{9R}.
}
\tag{7}
\]

Here both the smoothing degree and the mode shift are resonant. To prove the reduction, first observe that the trace of \(o(u\circ v)\) on \(U_M\) belongs to \(3R\) for every \(M\). When \(3\nmid M\), the whole grade has only free three-element basis orbits. When \(3\mid M\), its balanced-circle formula has coefficient divisible by three at shifts divisible by three, and a free-orbit lower-grade trace at the other shifts. Thus the middle term of (6) belongs to \(9R\).

For \(3\nmid m\), every coefficient of \([q^m]X^3\), hence of \(L_m\), is divisible by three. Its trace acts on the free-orbit grade \(U_{3n-m}\), giving the second factor of three.

For \(m=3\ell\), reduction modulo three gives

\[
L_{3\ell}(x)\equiv X_\ell(x^3)\pmod3.
\tag{8}
\]

Consequently \(\ell_{3\ell,k}\in3\mathbb Z\) if \(3\nmid k\). Rectangular cyclicity expresses the trace of \([U_{-k},V_k]\) on \(U_{3(n-\ell)}\) using the two intermediate grades \(3(n-\ell)+k\) and \(3(n-\ell)-k\). For \(3\nmid k\), each nonnegative such grade has only free three-element orbits, so its trace belongs to \(3R\). Negative-grade terms are zero. This proves (7).

All grade paths in (7) stay between zero and \(3n\), because \(|s|\le\ell\). The \(s=0\) term is the trace of an ordinary endomorphism commutator and is zero. The retained coefficients can also be reduced modulo three:

\[
\ell_{3\ell,3s}\equiv
\begin{cases}
|s|,&s\ne0,\ |s|\mid\ell,\\
0,&s\ne0,\ |s|\nmid\ell,
\end{cases}
\pmod3.
\tag{9}
\]

Equation (9) does not replace the coefficients modulo nine in (7).

Combining (7) with the accepted higher-circle reduction in (1) gives the new finite relation

\[
\boxed{
\begin{aligned}
0\equiv{}&
\sum_{t=1}^{n}t\,
\operatorname{Tr}_{U_{3(n-t)}}(V_{-3t}U_{3t}-U_{-3t}V_{3t})\\
&+\sum_{\ell=1}^{n}\sum_{\substack{|s|\le\ell\\s\ne0}}
\ell_{3\ell,3s}\,
\operatorname{Tr}_{U_{3(n-\ell)}}[U_{-3s},V_{3s}]
\pmod{9R}.
\end{aligned}
}
\tag{10}
\]

This retains arbitrary actual non-Virasoro \(a,b\). Its terms are actual closed mode returns, not ranks assigned independently of an OPE.

## Collective mixed residue

Keep the collective coefficient

\[
\Delta_3X(x,q)=\frac{X(x^3,q^3)-X(x,q)^3}{3}.
\tag{11}
\]

Its collective integrality does not assert integrality in each separated three-torsion disc.

For three possibly different pairs \(a_i\in S_{h_i}\), \(b_i\in S_{k_i}\), put

\[
F_i(x,q)=
\operatorname{Tr}_S\bigl(\mathcal Y(a_i,x)\mathcal Y(b_i,1)q^{L_0}\bigr),
\qquad
G(x,q)=\prod_{i=1}^{3}F_i(x,q).
\tag{12}
\]

These are the original finite-grade traces, with their functional-dual coevaluations closed in the stated order. Thus \(G\) is exactly the unpermuted two-point trace of \(u=a_1\otimes a_2\otimes a_3\) and \(v=b_1\otimes b_2\otimes b_3\). It is not the cyclic single-seed six-mode trace.

After adjoining a primitive cube root \(\zeta\), the two extra cap residues are

\[
\boxed{
\mathcal C(q)=
\frac1{27}\sum_{\epsilon\in\{\zeta,\zeta^2\}}
\sum_{i=1}^{3}
(D_xF_i)(\epsilon,q)
\prod_{j\ne i}F_j(\epsilon,q),
\qquad D_x=x\partial_x.
}
\tag{13}
\]

This follows from the exact principal part
\(\Delta_3X(\epsilon(1+s),q)\,d\log x=ds/(27s^2)+O(1)\,ds\).
For three equal factors the formula becomes

\[
\mathcal C(q)=
\frac19\sum_{\epsilon\in\{\zeta,\zeta^2\}}
F(\epsilon,q)^2D_xF(\epsilon,q).
\tag{14}
\]

The factors \(27\) and \(9\) are retained. The two cap values are a Galois-invariant sum, but this does not make either separated-disc evaluation integral.

At the identity, let \(H=\sum_i h_i\), \(K=\sum_i k_i\), and define

\[
\delta^{H}_{m,j}
=[q^mt^j]\left(\Delta_3X(1+t,q)(1+t)^{H-1}\right).
\]

The complete diagonal residue, including all singular OPE terms, is

\[
\boxed{
\mathcal D_N=
\sum_{m=0}^{N}\sum_{j=-6}^{H+K-1}
\delta^{H}_{m,j}\,
\operatorname{Tr}_{U_{N-m}}o(u_jv),
\qquad
\mathcal D_N+[q^N]\mathcal C(q)=0 .
}
\tag{15}
\]

The lower bound is the true pole order six; the upper bound is the CFT-type truncation \(u_jv=0\) for \(j\ge H+K\). In particular, the required state height is at most \(H+K+5\). The actual finite OPE state expands as

\[
u_jv=
\sum_{r_1+r_2+r_3=j-2}
(a_1)_{r_1}b_1\otimes(a_2)_{r_2}b_2\otimes(a_3)_{r_3}b_3.
\tag{16}
\]

The upper truncations in each factor and the fixed sum make this finite. Equations (15)–(16) retain the regular coefficients of the kernel which multiply singular OPE terms; using only its displayed principal part would miss them.

For a completely explicit finite evaluation of (13), write

\[
T_{i,0}(q)=\operatorname{Tr}_S(o(a_i)o(b_i)q^{L_0}),
\qquad C_{i,j}(q)=\mathsf Z((a_i)_jb_i;q).
\]

With \(K_{h,j}\) the integral mode kernel in the integral evaluator, the chosen ordering in (12) gives

\[
F_i(x,q)=T_{i,0}(q)+
\sum_{j=0}^{h_i+k_i-1}K_{h_i,j}(x^{-1},q)C_{i,j}(q).
\tag{17}
\]

Thus at \(\epsilon\),

\[
F_i=T_{i,0}+\sum_j\kappa_{i,j}^{\epsilon}C_{i,j},
\qquad
D_xF_i=\sum_j\lambda_{i,j}^{\epsilon}C_{i,j},
\tag{18}
\]

where
\(\kappa_{i,j}^{\epsilon}=K_{h_i,j}(\epsilon^{-1},q)\) and
\(\lambda_{i,j}^{\epsilon}=-(t\partial_tK_{h_i,j})(\epsilon^{-1},q)\).
Every fixed \(q\)-jet of these coefficients is an explicit rational Laurent function evaluated at \(\epsilon\). The only singular input states in (18) are the actual \((a_i)_jb_i\). Every term in a cap has at least one such singular-OPE trace; a product of three arbitrary regular constants contributes nothing to (13).

The formulas remain valid over \(K\) with a literal physical-dual input. In that extension its original inverse Gram matrix must remain in \(T_{i,0}\) and \(C_{i,j}\). Neither the integrality statement for primal inputs nor the free-orbit trace congruence is transferred across an unpaired inverse Gram denominator.

## Literal holomorphic combination

For the original pairs \((a_i,b_i)\), let \(E_{i,N}\) denote the complete two sums after \(H_N^{(2)}\) in (6), and put

\[
X_{\alpha,n}=\operatorname{Tr}_{U_{3n}}o(\Xi_\alpha),\qquad
M_n=\operatorname{Tr}_{U_{3n}}o(\omega^{\otimes3})
=\sum_{r+s+t=3n}rst\,d_rd_sd_t.
\tag{19}
\]

The complete state row in (1) and the full elliptic evaluator now give the exact scalar relation

\[
\boxed{
\alpha^3M_n+3X_{\alpha,n}+\sum_iE_{i,3n}=0.
}
\tag{20}
\]

The factor three is the actual trace of the norm state, not a claim that \(X_{\alpha,n}\) vanishes modulo three. If \(\mathcal A_n\) denotes the sum of \(rst\,d_rd_sd_t\) over nonconstant cyclic orbits with \(r+s+t=3n\), then
\(M_n=n^3D^3+3\mathcal A_n\).
Consequently the entire literal row has the following finite form modulo nine:

\[
\boxed{
\begin{aligned}
0\equiv{}&
\alpha^3n^3D^3+
3\bigl(X_{\alpha,n}+\alpha^3\mathcal A_n\bigr)\\
&+\sum_i\sum_{\ell=1}^{n}
\sum_{\substack{|s|\le\ell\\s\ne0}}
\ell_{3\ell,3s}\,
\operatorname{Tr}_{U_{3(n-\ell)}}
[U_{i,-3s},V_{i,3s}]
\pmod{9R}.
\end{aligned}
}
\tag{21}
\]

This uses the actual witness fields, their mixed OPE returns, and the originally chosen \(\Xi_\alpha\). Dividing the equation by four is harmless at three. Its leading term then has residue
\(\alpha^3nD/4\), with \(\alpha^3\) still present. The formula does not turn that scalar into the unmultiplied mark \(nD/4\).

There is an explicit finite description of every remaining trace in (10) and (21). For \(r,r+t\ge0\), let

\[
\mathcal B_1(r,t;a,b)
=\operatorname{Tr}_{U_{3r}}(V_{-3t}U_{3t}).
\]

The [complete mode-return calculation](ternary-resonant-mode-return.md#arbitrary-signed-resonant-shift) gives

\[
\boxed{
\begin{aligned}
\mathcal B_1(r,t;a,b)
&=\sum_{\substack{m_1+m_2+m_3=3r\\
k_1+k_2+k_3=3(r+t)}}
\prod_{j=1}^{3}
\operatorname{Tr}_{S_{m_j}}
\bigl(b_{m_j-k_j}a_{k_j-m_j}\bigr),\\
\operatorname{Tr}_{U_{3r}}[U_{-3s},V_{3s}]
&=\mathcal B_1(r,s;b,a)-\mathcal B_1(r-s,s;b,a).
\end{aligned}
}
\tag{22}
\]

Here the seed subscripts denote conformal-degree shifts, and a term with a negative required grade is zero. The scalar products in the first line are actual closed two-mode paths. The fixed cyclic tuple is the cube of its original seed trace; every other tuple occurs in an explicit three-element orbit. The child note also gives each scalar factor in terms of finite singular-OPE one-point traces, retaining the zero-shift pair moment.

The cyclic seam has the different formula

\[
\operatorname{Tr}_{U_{3r}}(\sigma V_{-3t}U_{3t})
=
\sum_{\substack{\sum m_j=3r\\\sum k_j=3(r+t)}}
\operatorname{Tr}_{S_{m_1}}(C_3C_2C_1),\qquad
C_j=b_{m_{j+1}-k_j}a_{k_j-m_j}.
\tag{23}
\]

It is a six-mode closed loop. Its difference from (22), and the original \(D^3-D\) creator contact, are retained in the child calculation. In particular, (23) is not substituted for the ordinary trace in the proved congruence (21).

## Full cover contact

The diagonal and cap formula is compatible with (20) before taking a residue class. For each original pair let

\[
A_{i,N}=[q^N]\operatorname{Res}_{x=1}
X(x^3,q^3)\,F_{a_i,b_i}(x,q)^3\,d\log x,
\qquad
C_{i,N}=[q^N]\mathcal C_i(q).
\tag{24}
\]

The cover kernel has double-pole coefficient \(1/9\) at either nonidentity cube root, while \(\Delta_3X\) has coefficient \(1/27\). Its actual periodic residue equation and the definition of \(\Delta_3X\) give

\[
\boxed{
A_{i,N}+3C_{i,N}=0,\qquad
H_N^{(2)}(a_i^{\otimes3},b_i^{\otimes3})+E_{i,N}
=A_{i,N}+3C_{i,N}.
}
\tag{25}
\]

Thus the complete evaluated holomorphic combination can be retained explicitly as

\[
\boxed{
\alpha^3M_n+3X_{\alpha,n}
+\sum_iE_{i,3n}
=\sum_i(A_{i,3n}+3C_{i,3n})=0.
}
\tag{26}
\]

Each \(A_{i,N}\) has a finite OPE expression analogous to (15), using
\([t^j]X_m((1+t)^3)(1+t)^{3h_i-1}\),
the grade \(N-3m\), and the mode range \(-2\le j\le3h_i+3k_i-1\).
This makes both sides finite in the original state source. The factors \(1/9\), \(1/27\), the separate caps, and the physical shift \(q^{-3n}\) have not been suppressed.

The source identity in (26) cancels the complete cover residue; it does not set a separate cap, its divided trace, or the holomorphic norm primitive to zero. In particular it gives no permission to remove \(\alpha^3\), or to identify the good-CM collision discs with three separate integral Tate discs.

## Actual mixed zero and retained dual scope

The [physical-dual contraction](mixed-cm-dual-contraction.md#an-accepted-mixed-cm-zero) supplies a genuine additional vanishing: a true weight-four primary against a current has zero full two-point block on the specified good-CM curve. Therefore every coefficient of its diagonal Laurent series, every Hasse derivative, and every cap residue is zero before multiplication by the original current Gram inverse.

The [good-CM branch](cm-mixed-period-saturation.md#integral-reduction-of-the-full-weight-four-mixed-cap) also proves that a current against a true weight-two primary has zero full two-point block at every elliptic modulus, and the full Virasoro Ward identity extends that zero to the entire Virasoro module generated by the primary. This applies in particular to the literal \(L_{-2}\) weight-four component. It requires no integral primary projection: only a row already identified as such a primary or descendant is removed.

The formulas above preserve the distinction between a closed original mode path, where the invariant pairing and its inverse cancel, and an unmatched physical-dual CM coefficient. The latter is the actual discriminant trace

\[
\operatorname{Tr}(G^{-1}F_{\mathrm{sel}})\bmod R
\]

of the complete geometric coefficient matrix, with all marked Hasse and energy contacts retained. The zero blocks just described are in its kernel before any division. Neither primal integrality nor the finite resonant formulas prove that the remaining full coefficient is in that kernel.

## Complete mixed CM orbit

There is a further actual cancellation for the remaining nonprimary weight-four/current-dual block. Use the accepted good curve

\[
Y^2=Q(X)=X^3+\beta X^2-X,\qquad
\beta^2=-3,\qquad
\eta=\frac{dX}{2Y},
\tag{27}
\]

and the original covering vacuum value \(a=P_V(0)\). The [exact convention-fixed mixed block](mixed-chiral-collision-evaluation.md#exact-global-mixed-block) supplies, for actual \(g_i\in S_4\) and original current functionals \(\varphi_i\),

\[
\begin{aligned}
u_i&=\varphi_i(L_1^{[3]}g_i),&
w_i&=\varphi_i(L_1L_2g_i),&
v_i&=u_i+w_i,\\
F_i(P)&=
\mathcal F_{\mathrm{CM}}(a_{\varphi_i}(P),g_i(O))
=aY\left(Xu_i-\frac{v_i}{\beta}\right).
\end{aligned}
\tag{28}
\]

Here \(a_{\varphi_i}\) is the original physical-dual current. Its Gram inverse cancels only through the actual pairing
\(B(a_{\varphi_i},b)=\varphi_i(b)\).
In particular \(u_i,w_i\in R\); an integral physical-dual state is not assumed.

Let \(\operatorname{Tr}_{\mathrm{orb}}\) be the sum over the actual three-point good-CM deck orbit at fixed \(Y\). Its three \(X\)-coordinates are the roots of \(Q(X)-Y^2\). Put

\[
\mathcal U=u_1u_2u_3,\qquad
\mathcal W=w_1w_2w_3,\qquad
\mathcal M=\sum_{i=1}^{3}u_i\prod_{j\ne i}w_j.
\tag{29}
\]

Then the full zero-jet and first-jet traces are

\[
\boxed{
\operatorname{Tr}_{\mathrm{orb}}(F_1F_2F_3)
=a^3Y^3\left(3Y^2\mathcal U+
\frac{\mathcal U+\mathcal W}{\beta}\right),
}
\tag{30}
\]

\[
\boxed{
\operatorname{Tr}_{\mathrm{orb}}
\left(\partial_\eta(F_1F_2F_3)\right)
=-a^3Y^2(11Y^2-\beta)\mathcal M.
}
\tag{31}
\]

Thus the complete first-jet orbit trace is integral even though its separated physical-dual blocks can have a \(1/\beta\) contact. The complete zero jet retains the explicitly displayed single \(1/\beta\) term. These statements concern the actual mixed block, not a hypothetical perfect seed or an arbitrary integral character.

Here is a finite derivation. Write

\[
P(X)=\prod_i\left(Xu_i-\frac{v_i}{\beta}\right)
=p_0+p_1X+p_2X^2+p_3X^3.
\]

The Newton sums of the actual cubic quotient, with \(S_j=\operatorname{Tr}_{\mathrm{orb}}X^j\), are

\[
S_0=3,\quad S_1=-\beta,\quad S_2=-1,\quad
S_3=3Y^2,\quad
S_4=-1-4\beta Y^2,\quad
S_5=\beta-10Y^2.
\tag{32}
\]

Since \(\partial_\eta X=2Y\) and \(\partial_\eta Y=Q'(X)\), direct substitution gives

\[
\begin{aligned}
\operatorname{Tr}_{\mathrm{orb}}P
&=3Y^2p_3-p_2-\beta p_1+3p_0,\\
\operatorname{Tr}_{\mathrm{orb}}
\bigl(3Q'P+2Y^2P'\bigr)
&=(11Y^2-\beta)(3p_1-2\beta p_2-3p_3).
\end{aligned}
\tag{33}
\]

The coefficients of the actual product satisfy

\[
3p_1-2\beta p_2-3p_3
=-\sum_i u_i\prod_{j\ne i}(v_j-u_j)
=-\mathcal M.
\tag{34}
\]

Likewise the first line of (33) becomes
\(3Y^2\mathcal U+(\mathcal U+\mathcal W)/\beta\).
Multiplying by the original \(a^3Y^3\), or differentiating that factor before taking the trace, proves (30)–(31). No inverse to three or to \(\beta\) is suppressed during this calculation.

For three equal original pairs, (31) has the stronger integral factor

\[
\boxed{
\operatorname{Tr}_{\mathrm{orb}}\partial_\eta(F^3)
=-3a^3Y^2(11Y^2-\beta)\,u\,w^2.
}
\tag{35}
\]

The mixed positive-Virasoro images \(u,w\) remain. This is not a scalar character congruence: the two contractions in (28) are actual current images of the specified weight-four field.

The unit current-descendant projection of the good-CM branch makes the surviving zero-jet term particularly concrete. For \(g=L_{-3}b\) one has \(u=4\varphi(b)\), \(w=10\varphi(b)\), so

\[
F=a\,\varphi(b)Y(4X-14/\beta).
\]

The directions \(L_{-2}L_{-1}b\) and \(T^{[3]}b\) instead give integral full blocks. The original resonant \(j=2\) row is

\[
\epsilon_z(g_2a_\varphi)
=-\frac a\beta\varphi(L_1L_2g-2L_1^{[3]}g),
\tag{36}
\]

as proved in the same source. Under the fixed constant Bockstein it lies in
\(\beta R/3R\), rather than the unit layer of \(R/3R\). Neither (31) nor this bound makes the unmultiplied mark \(nD/4\) zero.

Finally, the complete residue has both jet rows. For an actual orbit-constant pair of principal coefficients \(c_2,c_1\) in \(\eta\)-flat local parameters,

\[
\sum_{\mathrm{orb}}\operatorname{Res}(h\,F_1F_2F_3\,\eta)
=c_2\,\operatorname{Tr}_{\mathrm{orb}}\partial_\eta(F_1F_2F_3)
+c_1\,\operatorname{Tr}_{\mathrm{orb}}(F_1F_2F_3).
\tag{37}
\]

The second term retains (30). If the actual kernel coefficients or local differential frames vary along the orbit, they must stay inside the trace; (37) is not substituted for that different source. In particular the Tate coefficient \(1/27\), the original node scale, and the nonflat comparison have not been identified with integral good-CM coefficients. Equations (30)–(35) supply new evaluated mixed rows for that comparison, not an unproved geometric identification.

## Result

The new finite relation is (21), with the complete cover and cap form (26). It reduces the actual higher-circle source to a finite grid of simultaneous \(3\ell\) smoothing degrees and \(3s\) mode shifts, and (22)–(23) give all its seed OPE returns. Equations (13)–(18) retain the exact diagonal and \(\mu_3\) contacts, including the coefficients which act on singular OPE states.

The grade-four primary/current and weight-two-primary-descendant/current channels admit actual full-block cancellation. For every full weight-four/current-dual block, the additional complete orbit derivative (31) cancels its separated \(\beta\)-denominators, while the explicit zero-jet contact (30) remains. Equal inputs give the factor three in (35).

The remaining normalized mark is not proved zero: the original nonunit \(\alpha^3\), its norm primitive, the cyclic seam contact, and the surviving physical-dual mixed coefficient still have to be related in the same global chiral source. No ordinary character congruence or regular stress identity is used to cancel them.
