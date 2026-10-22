# Finite support of a zero-mode trace

Status: the argument below proves that the graded trace of a finite polynomial in actual ordinary zero modes cannot have nonzero finite Fourier support. It closes the trace-cancellation alternative left open by the [finite-rank theorem](intrinsic-ope.md). A second result is a canonical character of the actual zero-mode algebra obtained from square-bracket vacuum projection. This character differs from ordinary vacuum action. The argument uses a primary recursion covering arbitrary noncommuting zero modes, corrects its coefficient homogeneity at one index, and establishes a lower bound on the resulting modular weights. It has not been independently reviewed. Neither result proves the Lin–Pei divisibility.

The [entry](../ENTRY.md) was reread in full. The [input guide](../input/README.md) and [current status](status.md) determine the scope: every strongly rational holomorphic complex VOA with central charge \(24n\), without a unitarity hypothesis.

## Result

Retain the actual algebra

\[
\mathcal Z(V)=\operatorname{Alg}_{\mathbb C}\{I,o(v):v\in V\}
\subseteq\prod_{m\geq0}\operatorname{End}(V_m),
\qquad
F_A(\tau)=\operatorname{Tr}_V A q^{L(0)-n}.
\tag{1}
\]

Elements of \(\mathcal Z(V)\) are finite sums of finite products, with constant complex coefficients. No completed sums and no modular-function coefficients are included in this notation.

**Theorem.** If \(A\in\mathcal Z(V)\) and \(\operatorname{Tr}_{V_m}A=0\) for every sufficiently large \(m\), then

\[
\boxed{F_A=0,
\qquad \operatorname{Tr}_{V_m}A=0\quad\text{for every }m\geq0.}
\tag{2}
\]

In particular, no finite polynomial in ordinary zero modes has the same nonzero graded trace as a projector onto a finite collection of conformal grades. This includes the critical projector onto \(V_n\) whenever \(V_n\ne0\), even if no finite-support condition is imposed on the operator itself.

The theorem concludes that the trace is zero, not that the operator is zero. For example, commutators of zero-mode polynomials have zero trace on every grade by ordinary finite-dimensional cyclicity. The older operator theorem and the present trace theorem therefore address different hypotheses.

## Exact primary input

[Addabbo–Keller, *Modularity of Vertex Operator Algebra Correlators with Zero Modes*, arXiv:2411.08008v2, June 17, 2025, Theorem 3.4 and Corollary 3.5](https://arxiv.org/html/2411.08008v2#S3) establish weakly holomorphic mixed quasimodularity for traces of arbitrary finite products of ordinary zero modes. Their inputs may be square-bracket homogeneous and need not be primary or mutually commuting. Their stated holomorphic \(c\in24\mathbb Z\) scope contains every target here. The cusp pole has order at most \(n\). The version matters: v2 explicitly repairs a gap in the original proof. No additional HHA or commuting-field hypothesis is imposed here.

Their Proposition 3.3 supplies the recursion used below. Its coefficient functions require a correction to the homogeneous-weight assertion in Appendix A: \(g_1^i\) has an additional scalar constant when \(i\) is odd, as well as the familiar constant in \(g_1^0=P_1\). The next calculation retains those constants. They do not obstruct mixed quasimodularity or the lower bound proved here.

Every finite state has a finite decomposition into square-bracket homogeneous states. Consequently their theorem applies linearly to every \(A\) in (1). The general noncommuting theorem is essential: restricting to commuting currents or to single-state insertions would not prove (2).

## The coefficient correction

Use the paper's additive elliptic coordinate \(z\), and put

\[
C_i=\frac{(2\pi i)^{i+1}B_{i+1}}{i+1},
\qquad
\widehat g_j^i=g_j^i-\delta_{j,1}C_i,
\qquad B_1=-\frac12.
\tag{3}
\]

Then \(\widehat g_j^i\) has homogeneous modular weight \(i+j\), while the removed term has weight zero. Thus \(C_0=-\pi i\); for positive even \(i\), \(C_i=0\). For \(j>1\), no correction is needed.

Here is a direct derivation of the modular-weight assertion used in this note. For \(i\geq1\), the defining Fourier series gives

\[
g_1^i(z,\tau)
=(2\pi i)^{i+1}
\sum_{a\geq0}\frac{(2\pi iz)^a}{a!}
\bigl(1+(-1)^{i+a+1}\bigr)
\sum_{r,s\geq1}r^a s^i q^{rs}.
\tag{4}
\]

It converges near \(z=0\), where the derivatives of the defining series converge normally. Only \(i-a\) odd contributes. Set \(u=\min(i,a)\) and \(w=|i-a|+1\), so \(w\geq2\) is even. The inner Lambert series is

\[
\sum_{r,s\geq1}r^a s^i q^{rs}
=D^u\sum_{N\geq1}\sigma_{w-1}(N)q^N
=\frac{B_w}{2w}D^u(1-E_w),
\qquad D=q\frac{d}{dq}.
\tag{5}
\]

If \(u>0\), the constant disappears and the coefficient is homogeneous quasimodular of weight \(w+2u=i+a+1\). If \(u=0\), then \(a=0\), since \(i\geq1\). Its only extra term is precisely \(C_i\). After removing it, every coefficient of \(z^a\) has weight \(i+a+1\), with quasimodular depth bounded by \(i+1\), independently of \(a\). Consequently the normally convergent Taylor series has homogeneous modular weight \(i+1\), with a finite quasimodular anomaly; the transformation identity then extends by analytic continuation. Finally,

\[
g_j^i=\frac{1}{(j-1)!}\partial_z^{j-1}g_1^i
\tag{6}
\]

proves the assertion for \(j>1\), killing the extra constant. For \(i=0\), it is the standard decomposition of \(P_1\) and its derivatives. Only this modular transformation assertion is needed for the trace argument; no unproved choice of integration constant is used.

The first correction is directly visible:

\[
g_1^1(0,\tau)
=2(2\pi i)^2\sum_{r\geq1}\frac{q^r}{(1-q^r)^2}
=\frac{(2\pi i)^2}{12}(1-E_2).
\tag{7}
\]

This is not homogeneous of weight two. Appendix A, equation (A.0.5), omits the integration constants and would instead give zero at \(z=0\). The correction above is therefore necessary when applying the recursion to general noncommuting inputs. All corrected pieces remain regular at the cusp, so the finite-pole statement used below is unaffected.

## A lower bound on modular weight

Consider a mixed correlator with \(r\) zero modes and any number of vertex insertions, all square-bracket homogeneous, with total square-bracket weight \(H\). The primary theorem gives a finite sum of homogeneous weakly holomorphic quasi-Jacobi forms. Its recursion gives the following refinement:

\[
\boxed{\text{Every occurring weight lies in }[H-r,H].}
\tag{8}
\]

This assertion concerns a homogeneous decomposition, not Fourier exponents. It does not say that a zero-mode correlator of noncommuting fields has one modular weight.

**Proof.** Induct on the number of zero modes, simultaneously for all numbers of vertex insertions. At \(r=0\), Zhu's theorem gives homogeneous weight \(H\). To construct a correlator with \(r+1\) zero modes, solve Proposition 3.3 for the term where the first vertex insertion is replaced by its zero mode.

The term on the other side with \(r\) zero modes retains total weight \(H\), so by induction its weights are in \([H-r,H]\). The correction terms have two forms.

* A correction involving a proper subtuple retains \(s\) zero modes, removes \(u=r-s\geq1\), and replaces two vertex states by \(d^{\vec u}(a)[m]b\). Here \(d^{\vec u}(a)\) is obtained by applying \(u\) bracket zero modes. The total state weight becomes \(H-u-m-1\). Its coefficient is \(g_{m+1}^{t}\), with \(1\leq t\leq u\). The homogeneous piece has weight \(m+1+t\). After induction, that piece has resulting weights in
    \[
    [H-u-m-1-s+m+1+t,\ H-u-m-1+m+1+t]
    =[H-r+t,\ H-u+t]\subseteq[H-r+1,H].
    \]
    The extra scalar \(C_t\) can occur only when \(m=0\). Its resulting weights are in \([H-u-1-s,H-u-1]=[H-r-1,H-u-1]\), still inside the required interval.
* A correction retaining all \(r\) zero modes replaces two vertex states by \(a[m]b\), so its state weight is \(H-m-1\). For the weight-\((m+1)\) part of its coefficient, induction gives weights in \([H-r,H]\). The only additional possibility is the weight-zero constant in \(g_1^0\), with \(m=0\). Its weights lie in \([H-r-1,H-1]\).

Thus every term lies in \([H-(r+1),H]\), proving the induction. A zero contracted state contributes nothing; a vacuum contracted state is allowed and has weight zero. Neither case changes the estimates. ∎

A pure trace of \(r\geq1\) zero modes is also a mixed correlator of \(r-1\) zero modes and one vertex insertion: only the degree-zero mode of that vertex operator contributes to the trace. Applying (8) in this presentation gives

\[
\boxed{F_{o(v_1)\cdots o(v_r)}
\text{ has weights only in }
[H-r+1,H],
\qquad H=\sum_i\operatorname{wt}[v_i].}
\tag{9}
\]

In particular, if all inputs have positive square-bracket weight, then \(H\geq r\), so their trace has strictly positive modular weights. Odd weights may vanish under the full modular group; no use of that extra restriction is needed.

For completeness, passing from the mixed quasi-Jacobi decomposition to the scalar decomposition preserves these weight bounds. One may take a Laurent expansion after simultaneously replacing all elliptic variables by \(\varepsilon z_i\) and extract its \(\varepsilon^0\) coefficient. The constant coefficient of a homogeneous quasi-Jacobi form of weight \(k\) obeys a quasimodular transformation of weight \(k\): the finite anomaly terms contribute only additional powers of \(c/(c\tau+d)\). For the pure correlator this constant coefficient is the correlator itself. Thus no change of weights occurs when its elliptic variables disappear.

## The bracket-vacuum character

Write the square-bracket decomposition of a finite state as

\[
v=\alpha(v)\mathbf1+\sum_{h>0}v^{[h]}.
\tag{10}
\]

Expanding a word into these components and using (9), its weight-zero trace component is exactly

\[
\left[F_{o(v_1)\cdots o(v_r)}\right]_{\mathrm{wt}=0}
=\alpha(v_1)\cdots\alpha(v_r)Z_V.
\tag{11}
\]

Mixed quasimodular weights form a direct sum; a proof is given below. If a finite word relation is zero as an actual operator, its trace and hence its weight-zero component vanish. Since \(Z_V\ne0\), (11) shows that evaluating each generator \(o(v)\) at \(\alpha(v)\) respects every actual operator relation. Therefore it defines a well-defined algebra character

\[
\boxed{\beta:\mathcal Z(V)\longrightarrow\mathbb C,
\qquad \beta(o(v))=\alpha(v),
\qquad [F_A]_{\mathrm{wt}=0}=\beta(A)Z_V.}
\tag{12}
\]

This character is distinct from ordinary vacuum action \(\chi_0(A)\mathbf1=A\mathbf1\). Indeed, \(\widetilde\omega=\omega-n\mathbf1\) has square-bracket weight two, so

\[
\beta(L(0))=n,
\qquad
\chi_0(L(0))=0,
\qquad
\beta(L(0)-n)=0.
\tag{13}
\]

The elementary trace identity

\[
F_{L(0)}=D Z_V+nZ_V,
\qquad D=q\frac{d}{dq},
\tag{14}
\]

is a useful check: its weight-zero component is \(nZ_V\), not \(\chi_0(L(0))Z_V\). A proof using the latter formula would already fail for the conformal zero mode.

No continuity for finite-grade approximation follows from (12). If \(\beta\) factored through

\[
A_N(V)\cong\bigoplus_{m\leq N}\operatorname{End}(V_m),
\tag{15}
\]

then a one-dimensional representation of this semisimple algebra would have to come from a one-dimensional block. Equation (13) forces that block to be \(V_n\). Thus such factorization requires \(N\geq n\) and \(\dim V_n=1\); it is impossible whenever the critical grade is absent or has larger dimension. This illustrates why one cannot identify \(\beta\) with an automatically available finite higher Zhu module.

The subsequent [arithmetic operator calculation](zero-mode-arithmetic.md#failure-of-a-highest-weight-or-finite-zhu-realization) excludes the remaining one-dimensional possibility as well: a canonical operator \(K\) is nonnegative on every physical grade, while \(\beta(K)=-n/12<0\). Thus \(\beta\) does not factor through any finite higher Zhu algebra. The same note determines its unbounded denominators on an actual integral operator ring.

## Independence of the modular weights

Here is a direct argument for the grading used in (11)–(12). Let \(f_k\), for finitely many integer weights \(k\), be quasimodular forms with transformation laws

\[
f_k(\gamma\tau)=
\sum_{r=0}^{p_k}c^r(c\tau+d)^{k-r}f_{k,r}(\tau),
\qquad f_{k,0}=f_k.
\tag{16}
\]

Suppose \(\sum_k f_k=C\), with \(C\) constant. Fix \(\tau\) and choose \(D\geq0\) so that all \(k-r+D\) are nonnegative. Multiplying the transformed identity by \((c\tau+d)^D\) gives a polynomial identity

\[
\sum_k\sum_r f_{k,r}(\tau)c^r(c\tau+d)^{k-r+D}
=C(c\tau+d)^D
\tag{17}
\]

for every primitive integer pair \((c,d)\). Such pairs are Zariski dense: for each positive integer \(c\), the infinitely many values \(d=1+sc\) first force vanishing as a polynomial in \(d\); varying \(c\) then forces every coefficient to vanish. Hence (17) is a genuine polynomial identity in \(c,d\).

The summand indexed by \(k\) is homogeneous of total degree \(k+D\). Distinct weights therefore separate. Evaluating each homogeneous identity at \((c,d)=(0,1)\) yields

\[
f_k=0\quad(k\ne0),
\qquad f_0=C.
\tag{18}
\]

Taking \(C=0\) proves directness. Neither a modular-ring presentation nor algebraic independence of Eisenstein series is required.

## Finite Fourier support and quasimodularity

We need the following analytic lemma, which also allows negative weights.

**Lemma.** A finite Laurent polynomial in \(q\) that is a finite sum of weakly holomorphic quasimodular forms for \(\mathrm{SL}_2(\mathbb Z)\) is constant.

Here weak holomorphy includes a finite cusp pole for the finitely many coefficient functions in (16), as supplied by the correlator theorem and its recursion.

**Proof.** Write

\[
F(\tau)=\sum_{j=a}^{b}c_j e^{2\pi i j\tau}=\sum_k f_k(\tau).
\tag{19}
\]

Apply \(S\) in (16) at \(\tau=i/t\), with \(t>0\). Expanding the finitely many \(f_{k,r}\) at the cusp gives

\[
F(it)=\sum_{\ell\geq J}P_\ell(t)e^{-2\pi\ell/t},
\tag{20}
\]

where \(J\in\mathbb Z\) and the \(P_\ell\) are Laurent polynomials whose powers all belong to one fixed finite interval. On the other hand, (19) makes \(F(it)=\sum_j c_j e^{-2\pi jt}\) entire in \(t\), and in particular bounded near zero.

If a negative-index \(P_\ell\) were nonzero, choose the smallest such index. Its exponential growth dominates all later terms as \(t\to0^+\), contradicting boundedness. Therefore all negative-index terms vanish, and convergence of the cusp expansions gives

\[
F(it)=P_0(t)+O(t^{-M}e^{-2\pi/t})
\tag{21}
\]

for some \(M\). Boundedness removes the negative powers of \(P_0\), making it a polynomial. The analytic function \(F(it)-P_0(t)\) is exponentially flat at zero, so its Taylor series is zero and it vanishes identically. Thus \(F(\tau)\) is a polynomial in \(\tau\). Its period one forces it to be constant. ∎

To prove the theorem, eventual vanishing of the graded traces makes \(F_A\) a finite Laurent polynomial. The primary modularity theorem and the lemma give \(F_A=C\). By weight independence and (12),

\[
C=\beta(A)Z_V.
\tag{22}
\]

But \(Z_V=q^{-n}+\cdots\), with \(n\geq1\), is nonconstant. Therefore \(\beta(A)=0\) and \(C=0\), proving (2).

## Consequence for the completed projector

The preceding [completion construction](intrinsic-ope.md#an-exact-integral-completion) provides

\[
\widehat P_n=\sum_{k\geq n}(-1)^{k-n}\binom kn\binom{L(0)}k,
\qquad F_{\widehat P_n}=\dim V_n.
\tag{23}
\]

Its graded action is integral and locally finite, and its scalar trace is constant modular. The present theorem shows that even its trace cannot be replaced by that of a fixed finite zero-mode polynomial when \(\dim V_n\ne0\). This strengthens the earlier exclusion of an exact operator replacement.

The character \(\beta\) also records a concrete discontinuity. Let \(P_n^{(K)}\) be (23) truncated at \(k=K\geq n\). Since \(\beta(L(0))=n\),

\[
\beta(P_n^{(K)})=
\sum_{k=n}^{K}(-1)^{k-n}\binom kn\binom nk=1.
\tag{24}
\]

Every finite approximation consequently has weight-zero trace component exactly \(Z_V\), although their coefficientwise limit has trace the constant \(\dim V_n\). Thus extraction of the modular weight-zero component does not commute with this locally finite completion. The phenomenon is explicit and is unrelated to denominators in the projector's graded action.

The result does not cover arbitrary sums with modular-function coefficients, unbounded-weight completions, products involving nonzero modes, or a new local sewing construction for the completed projector. Those require separate control. The full Lin–Pei proposition remains open: the present result rules out finite trace isolation and supplies the bracket-vacuum character, while no arithmetic normalization or determinant orientation has been constructed.
