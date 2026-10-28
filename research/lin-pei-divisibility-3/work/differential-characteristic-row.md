# A characteristic defect for the added differential row

Research date: 2026-10-28. The added twelve-rows preserve the selected quadratic characteristic coefficient modulo two. The added polynomial rows do so as well on the entire ordinary integral Virasoro differential source, with all left and right Ore multiples retained. This positive descent follows from an actual finite mode-return formula and an even-trace theorem for balanced Virasoro words at central charge \(24n\).

For a general state source, the same formula reduces the quadratic descent test to explicit finite two-mode and four-mode returns. Scalar evaluation alone does not remove those returns, and the result on the ordinary Virasoro source does not include additional divided states merely lying in its rational span.

This note uses the accepted integral Ward lift and the characteristic correction. It does not replace their physical invariant form by coefficient duality. All formulas below are author derivations awaiting independent review.

## The actual Ward source and coefficient packing

Work over a dyadic DVR \(R\) with the full conformal seed \(S\) supplied by the same-character number-field construction. The original complex VOA and the chosen representative need not be isomorphic; their entire characters, and hence the selected target scalar, agree. Put \(A=R[[q]]\), \(\Theta=q\partial_q\), and

\[
\nabla=\nabla_{\mathrm{raw}}=\Theta_{\mathrm{coeff}}+\mathcal A(q),
\qquad
\mathcal A(q)=L_{-2}+2T+L_0-\sum_{j\geq0}\kappa_j(q)L_{j-1},
\tag{1}
\]

\[
\kappa_j(q)=\sum_{k\geq1}
\left(\binom{k+1}{j}-\binom{1-k}{j}\right)
\frac{q^k}{1-q^k}.
\tag{2}
\]

The [integral logarithmic Ward theorem](cofinite-selected-evaluation.md#an-integral-logarithmic-ward-operator) supplies (1) as an action on the full current source. In particular, the opposite-node terms and all descendant terms in (2) are part of this action. The raw evaluation is

\[
\mathsf Z(\nabla u)=\Theta\mathsf Z(u).
\tag{3}
\]

For \(N\geq0\), define

\[
\mathscr U_N=\bigoplus_{m=0}^N S_m,
\qquad
\mathfrak o_N(u(q))
=\bigoplus_{m=0}^N o(u_{N-m})|_{S_m},
\quad u(q)=\sum_{r\geq0}u_rq^r.
\tag{4}
\]

Zero modes of inhomogeneous states mean the sum of the zero modes of their homogeneous components. Formula (4) uses actual integral state operators, and

\[
\operatorname{Tr}\mathfrak o_N(u)=[q^N]\mathsf Z(u).
\tag{5}
\]

The source remains physically graded. In particular, the selected stress cell retains \(B(\omega,\omega)=12n\); no physical pairing is divided in (4).

## One derivative is a scalar plus a finite mode return

Let \(u\in S_h\). Write

\[
U_k=u_{h-1-k}:S_m\longrightarrow S_{m+k},
\qquad
c_k(u)=\sum_{j\geq0}\binom{k+1}{j}\,o(L_{j-1}u).
\tag{6}
\]

The Virasoro commutator identity gives

\[
c_k(u)=[L_k,U_k].
\tag{7}
\]

The normal-product identity, including the exceptional \(L_{-1}\) term, is

\[
o(L_{-2}u)|_{S_m}
=(m+h)o(u)
+\sum_{k=1}^{m}
\left(L_{-k}U_{-k}+U_kL_k\right).
\tag{8}
\]

Indeed the \(L_{-1}\) normal-order term is initially \(U_{-1}L_{-1}\), and
\([U_{-1},L_{-1}]=h\,o(u)\). Since \(o(Tu)=-h\,o(u)\), the two additional terms in (1) cancel exactly this weight correction:

\[
o((L_{-2}+2T+L_0)u)|_{S_m}
=m\,o(u)+
\sum_{k=1}^{m}
\left(L_{-k}U_{-k}+U_kL_k\right).
\tag{9}
\]

Define the following block diagonal operator on \(\mathscr U_N\):

\[
\begin{aligned}
\mathscr R_N(u)
={}&
\left.\sum_{k=1}^{N}
(L_{-k}U_{-k}+U_kL_k)\right|_{S_N}\\
&-\sum_{d=1}^{N}
\left.\sum_{k\mid d}\bigl(c_k(u)-c_{-k}(u)\bigr)\right|_{S_{N-d}}.
\end{aligned}
\tag{10}
\]

Each displayed summand acts only on its specified grade. Both the raising/lowering pairs and all \(\kappa_j\)-contacts of (1) occur in (10).

There is an exact commutator decomposition of (10). For \(1\leq k\leq N\) and \(a\geq0\) with \(m=N-ak\geq k\), put \(\ell=m-k\). Extend the following four maps by zero to \(\mathscr U_N\):

\[
\begin{array}{ll}
X_{k,\ell}=L_{-k}:S_\ell\to S_m,
&Y_{u,k,\ell}=U_{-k}:S_m\to S_\ell,\\
X'_{u,k,\ell}=U_k:S_\ell\to S_m,
&Y'_{k,\ell}=L_k:S_m\to S_\ell.
\end{array}
\tag{11}
\]

Then

\[
\boxed{
\mathscr R_N(u)=
\sum_{\substack{k\geq1,\ a\geq0\\N-ak\geq k}}
\left([X_{k,\ell},Y_{u,k,\ell}]
+[X'_{u,k,\ell},Y'_{k,\ell}]\right).
}
\tag{12}
\]

The upper block of the pair is \(L_{-k}U_{-k}+U_kL_k\). The lower block is its negative on \(S_\ell\), minus \(c_k(u)-c_{-k}(u)\). Telescoping in \(a\) proves (12), with the last return zero because its lowering map lands in a negative grade. This is a state-specific sum of current-mode arrows, not an arbitrary representation of a trace-zero matrix.

Extend (10) linearly over the finite homogeneous decomposition of a state. For a series, put

\[
\mathscr R_N(u(q))
=\sum_{r=0}^{N}\iota_{N-r,N}\mathscr R_{N-r}(u_r),
\tag{13}
\]

where \(\iota\) extends a block operator by zero on the higher grades. Equations (1), (2), and (9) now give the exact operator identity

\[
\boxed{
\mathfrak o_N(\nabla u)=N\mathfrak o_N(u)+\mathscr R_N(u).
}
\tag{14}
\]

In particular \(\operatorname{Tr}\mathscr R_N(u)=0\), with the complete finite witnesses (11)–(12). Neither an invariant-form inverse nor a selected projection was used.

## The polynomial row retains a specified return

For every \(H(t)\in R[t]\), define its integral divided difference

\[
H^{\langle N\rangle}(t)=\frac{H(t)-H(N)}{t-N}\in R[t].
\]

Iterating (14) gives

\[
\boxed{
\mathfrak o_N(H(\nabla)u)
=H(N)\mathfrak o_N(u)
+\mathscr R_N\bigl(H^{\langle N\rangle}(\nabla)u\bigr).
}
\tag{15}
\]

The argument of \(\mathscr R_N\) is an actual integral state series, with all derivatives in (1) applied before taking its finite \(q\)-jet. For the specific row

\[
G(t)=t(t-1)(t-2)(t-3)=t^4-6t^3+11t^2-6t,
\]

formula (15) becomes

\[
\boxed{
\mathfrak o_N(G(\nabla)u)
=G(N)\mathfrak o_N(u)
+\mathscr R_N(H_N(\nabla)u),
}
\tag{16}
\]

\[
H_N(t)=t^3+(N-6)t^2+
(N^2-6N+11)t+(N-1)(N-2)(N-3).
\tag{17}
\]

The first term is divisible by twenty-four. The second is the explicit finite return (12) for the state (17). Its trace vanishes integrally, but no operator vanishing is asserted.

## All left and right Ore multiples

The finite differential carrier uses the two-sided ideal

\[
\langle12,G(\delta)\rangle
\subset A[\delta;\Theta],
\qquad \delta a-a\delta=\Theta a.
\tag{18}
\]

It is therefore necessary to retain right multiplication by nonconstant coefficients. After taking a finite \(q\)-jet, an arbitrary polynomial-row representative is a finite sum of terms

\[
q^a\nabla^rG(\nabla)q^b\nabla^s u,
\qquad a,b,r,s\geq0,
\tag{19}
\]

with coefficients in \(R\). General formal power series coefficients have this finite expansion at the selected jet. The exact Ore identity is

\[
q^a\nabla^rG(\nabla)q^b\nabla^s u
=q^{a+b}H_{b,r}(\nabla)\nabla^s u,
\qquad
H_{b,r}(t)=(t+b)^rG(t+b).
\tag{20}
\]

For \(N=n-a-b\geq0\), its packed operator on \(\mathscr U_n\) is

\[
\boxed{
\iota_{N,n}\left[
(n-a)^rG(n-a)\,\mathfrak o_N(\nabla^s u)
+\mathscr R_N\left(
H_{b,r}^{\langle N\rangle}(\nabla)\nabla^s u
\right)\right].
}
\tag{21}
\]

When \(a+b>n\), the packed operator is zero. The scalar coefficient in (21) lies in \(24R\), including the case \(r=0\). Thus every left and right multiple has a concrete decomposition

\[
R_{\mathrm{poly}}=24X+\mathscr R,
\qquad X\in\operatorname{End}_R(\mathscr U_n),
\tag{22}
\]

where \(\mathscr R\) is the specified finite sum of the mode commutators in (12). This sum must be formed before applying a quadratic characteristic coefficient; cross terms between row summands remain.

## The characteristic defect is a finite mode-loop expression

Let \(C=\mathfrak o_n(\Xi_H)\) be the accepted [quadratic Ward-column operator](graded-characteristic-correction.md#an-actual-ward-column-lifts-the-selected-characteristic-source). Its exact source formula gives

\[
C=F+4E,\qquad
F|_{S_n}=fI,\quad F|_{S_m}=0\ (m<n),
\qquad f=n(2n+1),
\tag{23}
\]

with \(E\) integral and every Virasoro return retained. For any integral row operator \(R_0\), exterior polarization gives

\[
e_2(C+R_0)-e_2(C)
=\operatorname{Tr}C\,\operatorname{Tr}R_0
-\operatorname{Tr}(CR_0)+e_2(R_0).
\tag{24}
\]

Every twelve-row is literally \(12X\), including all its left and right Ore multiples. Consequently

\[
e_2(C+12X)-e_2(C)
=12\left(\operatorname{Tr}C\,\operatorname{Tr}X
-\operatorname{Tr}(CX)\right)+144e_2(X)\in12R.
\tag{25}
\]

Thus these rows preserve \(e_2(C)\bmod2R\) and the quartic contact \(-2e_2(C)^2\bmod4R\).

For the complete polynomial row (22), formula (24) instead reduces to

\[
\boxed{
e_2(C+R_{\mathrm{poly}})-e_2(C)
\equiv
e_2(\mathscr R)-f\operatorname{Tr}_{S_n}(\mathscr R|_{S_n})
\pmod{2R}.
}
\tag{26}
\]

This is a source-specific remaining condition. In particular, a term (21) with \(a+b>0\) has no \(S_n\) block, so its linear term in (26) is zero. For sums of such terms, their quadratic cross returns are still present.

There is an integral mode-loop expansion of \(e_2(\mathscr R)\) itself. Index the actual off-diagonal arrow pairs in (12), with their integral coefficients absorbed into one arrow, by \(\alpha\). Write

\[
D_\alpha=[X_\alpha,Y_\alpha],\qquad
\mathscr R=\sum_\alpha D_\alpha.
\]

Each \(X_\alpha:S_{\ell_\alpha}\to S_{m_\alpha}\) and \(Y_\alpha:S_{m_\alpha}\to S_{\ell_\alpha}\) is one of the Virasoro/state-mode pairs (11). The rectangular determinant identity gives

\[
e_2(D_\alpha)
=-\operatorname{Tr}_{S_{m_\alpha}}
\left((X_\alpha Y_\alpha)^2\right).
\tag{27}
\]

Since \(\operatorname{Tr}D_\alpha=0\), polarization yields

\[
\boxed{
e_2(\mathscr R)=
-\sum_\alpha\operatorname{Tr}_{S_{m_\alpha}}
\left((X_\alpha Y_\alpha)^2\right)
-\sum_{\alpha<\beta}
\operatorname{Tr}_{\mathscr U_n}(D_\alpha D_\beta).
}
\tag{28}
\]

Equations (11), (17), (20), (26), and (28) are the complete finite two-mode/four-mode return test for every added polynomial row. They include intersections of distinct grade ladders and all descendants of the row state. No division by two defines (27) or (28), and no Frobenius map on \(R/2R\) is silently identified with the identity.

## Positive descent on the ordinary Virasoro source

Let

\[
\mathcal V_R^{\mathrm{ord}}
=\operatorname{span}_R
\left\{L_{-r_1}\cdots L_{-r_s}\mathbf1:
s\geq0,\ r_i\geq2\right\}\subset S.
\tag{29}
\]

This is the ordinary integral Virasoro source. It is preserved by the ordinary Virasoro modes and divided translation. For example, commuting \(T\) through a negative mode and taking a divided power gives the integral coefficients
\(\binom{r+a-2}{a}L_{-r-a}\). Its state fields therefore expand, on every bounded physical grade, into finite integral sums of ordinary Virasoro mode words. No extra vector in \(S\cap\operatorname{Vir}_K(\omega)\) is included merely because it has a rational Virasoro expression.

The parent branch supplies the following even-trace lemma. If

\[
W=L_{i_1}\cdots L_{i_s},\qquad
\sum_\alpha i_\alpha=0,
\]

and at least one \(i_\alpha\ne0\), then

\[
\boxed{
\sum_{m\geq0}\operatorname{Tr}_{S_m}(W)q^m
\in2R[[q]].
}
\tag{30}
\]

Here the trace is on the entire original grade \(S_m\), including every primary and current sector. It is not a trace on the Virasoro vacuum submodule.

To prove (30), induct on the length of a balanced word containing a nonzero mode. Choose a positive mode \(L_r\) and commute it to the last position. The resulting commutator errors are shorter balanced words; their evenness is handled in the same way as the shorter words below. For the resulting term \(W'L_r\), graded trace cyclicity gives

\[
\operatorname{Tr}\left(W'L_rq^{L_0}\right)
=\frac{q^r}{1-q^r}
\operatorname{Tr}\left([L_r,W']q^{L_0}\right).
\tag{31}
\]

The commutator expands into shorter balanced words. A term still containing a nonzero mode is even by induction. A term with only zero modes can arise only from an opposite-mode commutator, whose full central term is

\[
[L_r,L_{-r}]
=2rL_0+2n(r^3-r)I.
\tag{32}
\]

It has an explicit factor two. The factor \(q^r/(1-q^r)\) in (31) has integral coefficients. This proves the coefficientwise statement (30), without any assumption about a perfect integral pairing.

Now take \(u(q)\in\mathcal V_R^{\mathrm{ord}}[[q]]\). The actual \(\nabla\), all coefficient derivatives, and all Ore shifts in (20) preserve this source. In (11), each mode \(U_{\pm k}\) consequently has a finite integral expansion in Virasoro words of its specified physical degree. Every trace in (28), and every trace of the top block in (26), is a finite sum of balanced ordinary Virasoro words containing a nonzero mode. The intermediate grade restrictions in (11) are automatic along these fixed-degree mode paths; they do not change the trace being taken in (30). Therefore

\[
\operatorname{Tr}_{S_n}(\mathscr R|_{S_n})\in2R,
\qquad
e_2(\mathscr R)\in2R.
\tag{33}
\]

This argument includes the cross terms between distinct ladders and between distinct polynomial-row summands. Combining (25), (26), and (33) proves

\[
\boxed{
e_2(C+R_0)\equiv e_2(C)\pmod{2R}
}
\tag{34}
\]

for every sum \(R_0\) of arbitrary twelve-rows and two-sided polynomial rows based on \(\mathcal V_R^{\mathrm{ord}}[[q]]\). The full quartic contact \(-2e_2(C)^2\bmod4R\) is consequently unchanged as well.

In particular, the actual vacuum source, the marked stress state \(\omega=\nabla\mathbf1\), and the corrected Ward column \(\Xi_H\) all lie in this closed source. Thus the added differential relations cause no new quadratic defect on their ordinary Virasoro differential span. This is a characteristic descent statement on actual state representatives, not merely the identity \(G(\Theta)=0\) for their scalar traces.

## Remaining source condition

The added twelve-rows and the entire ordinary Virasoro family of added polynomial rows cause no quadratic descent defect. For rows based on other strong generators, formula (26) retains the explicit mode loops (28). Establishing their vanishing still requires an actual full-state identity, together with compatibility for the original Ward rows and mixed relation sums. An integral strong-generator relation can mix the selected stress source with these other states. The result (34) does not permit those terms to be omitted.

The source restriction in (29) is essential: a divided vector in \(S\cap\operatorname{Vir}_K(\omega)\) can require nonintegral coefficients in its ordinary-mode expansion, so the proof of (30) cannot simply be divided by its denominator. Also, the condition \(V_1=\mathcal P_2=0\) makes the weight-two source stress-only; it does not exclude strong generators of higher weight or supply the missing full-state descent.

This calculation keeps the raw gauge throughout. Changing to \(\mathsf Z/P\) requires simultaneous transport of \(\nabla\) and the selected coefficient functional. It does not change the physical Gram \(12n\) or remove the endpoint contacts of the [physical critical adjoint](physical-critical-adjoint.md).
