# Semispin four-lift comparison

Status: proof complete and frozen. Complete author readback and the research lead's sole independent whole-proof review both passed. The local theorem retains the specified toral quotient descent and its trivialization. A global comparison must still satisfy the compatibility stated below.

## Result

Put \(N=24n\), \(D=D_N\), \(L=D_N^+\), \(u=(1/2)^N\), and \(B=V_L\). The Spin torus and its effective quotient on \(B\) are
\[
T=\mathbb R^N/D\longrightarrow\bar T=\mathbb R^N/L,
\qquad\ker(T\to\bar T)=\langle\omega\rangle,
\qquad \exp(2\pi i u)=\omega.
\tag{1}
\]
The quadratic form is \(Q(x)=x^2/2\). It is integral on \(L\), with \(Q(u)=3n\).

Let \(\bar A\leq\bar T\) be a finite two-group and let \(A\leq T\) be its full inverse image. Fix a trivialization \(t\) of the actual \(\bar A\)-anomaly, compared with the toral \(Q\)-gerbe using the lattice construction below. Pull this trivialization through that specified toral descent to obtain the String lift \(\ell\) of the vector representation of \(A\). For a commuting pair \(\bar g,\bar h\in\bar A\), choose lifts \(g,h\in A\). Then the actual sigma Euler characters obey
\[
\boxed{
\sum_{a,b\in\{0,1\}} E_\ell(g\omega^a,h\omega^b)
=2\eta^{-2N}\,T_t(\bar g,\bar h).
}
\tag{2}
\]
Here \(T_t\) is the actual bosonic twisted trace with its coherent insertion determined by \(t\), including the factor \(q^{L_0-n}\). The sigma Euler character is the one in the [toral Spin sigma comparison](unitary-spin-sigma-comparison.md). Both sides of (2) use the same trivialization, rather than independently normalized scalar theta expressions.

## Specified toral descent

Choose an integral bilinear form \(J:L\times L\to\mathbb Z\) with \(J+J^t=\langle\ ,\ \rangle\), and put \(\epsilon(x,y)=e^{\pi iJ(x,y)}\). Extend \(J\) rationally when logarithms occur. The lattice lift group and path action are
\[
\begin{aligned}
H_L&=U(1)\times_{\sigma}L,
&\sigma(a,b)&=\epsilon(b,a),\\
\partial(z,a)&=a,
&\mathsf A_v(z,a)&=(ze^{\pi i\langle v,a\rangle},a).
\end{aligned}
\tag{3}
\]
This is [Ganter's path model, equation (7.1) and Lemma 7.5](https://sigma-journal.com/2018/014/sigma18-014.pdf#page=14), with polarization \(J^t\), in the convention calibrated by the [toral lattice carry comparison](toral-lattice-carry-comparison.md#loop-lift-and-carry-normalization). Its characteristic class is \(+Q\) in that note's right-to-left associator convention.

Restricting (3) from \(L\) to \(D\) gives literally the fixed Spin toral model. Thus the pullback along (1) is a specified gerbe comparison, including its arrows and their multiplication. This statement is stronger than equality of degree-four classes. It constructs only the toral quotient gerbe; no nonabelian Semispin gerbe is assumed.

The actual lattice comparison extends from carries in \(D\) to carries in \(L\). Indeed, all fine-lattice, full-field, and associator identities in the frozen carry proof require that the carry lie in \(L\), that \(J\) be integral on \(L\), and that \(L\) be even; they require no further property of \(D\). For chosen logarithms \(v_{\bar g}\), put \(s_{\bar g}=-v_{\bar g}\) and \(d(\bar g,\bar h)=s_{\bar g}+s_{\bar h}-s_{\bar g\bar h}\in L\). The same actual fusion maps have
\[
\alpha(\bar g,\bar h,\bar k)
=e^{\pi i\langle s_{\bar g},d(\bar h,\bar k)\rangle}
\frac{\epsilon(d(\bar g,\bar h),d(\bar g\bar h,\bar k))}
{\epsilon(d(\bar h,\bar k),d(\bar g,\bar h\bar k))}.
\tag{4}
\]
Their commuting evaluation frame is the actual operator
\[
C_v(w)=e^{-\pi i\langle v,w\rangle}K(w),
\qquad K(w)e^p=e^{2\pi i\langle w,p\rangle}e^p,
\qquad L_0^v=L_0-v(0)+\tfrac12v^2.
\tag{5}
\]
Consequently (3) is compared with the actual \(\bar A\)-crossed lattice category. Its pullback retains the distinct \(A\)-labels, including the ineffective \(\omega\).

## Logarithm transport

Let \(a,b\in L\). For arrows \(\widehat a:v\to v+a\) and \(\widehat b:w\to w+b\), the ordered and reversed tensor transports in (3) are
\[
P=\widehat a\,\mathsf A_v(\widehat b),
\qquad Q=\widehat b\,\mathsf A_w(\widehat a).
\tag{6}
\]
The transpose in (3) gives
\[
\frac QP
=e^{\pi i(\langle a,w\rangle-\langle v,b\rangle)}
\frac{\epsilon(a,b)}{\epsilon(b,a)}
=t_{a,b}(v,w),
\qquad
t_{a,b}(v,w)
=e^{\pi i(\langle a,w\rangle-\langle v,b\rangle+\langle a,b\rangle)}.
\tag{7}
\]
The last equality uses the lattice commutator, rather than discarding it. In the insertion-line direction \(wv\to vw\), transport sends the old raw evaluation frame to \(t_{a,b}^{-1}\) times the new raw frame. Equivalently, the new raw insertion frame is \(t_{a,b}\) times the transported old frame. Trace and Euler sections evaluate this insertion line and therefore have raw values transforming by \(t_{a,b}\). A raw value at the new logarithms receives \(t_{a,b}^{-1}\) when expressed using the common old quotient frame. This keeps the insertion line and its dual section distinct.

There is an independent operator verification before taking any trace. For every \(a\in L\), the actual translation is
\[
T_a e^p=\epsilon(p,a)e^{p+a},
\qquad
T_aL_0^vT_a^{-1}=L_0^{v+a},
\qquad
T_aK(w)T_a^{-1}=e^{-2\pi i\langle a,w\rangle}K(w).
\tag{8}
\]
The full-field covariance is the same calculation as in the frozen carry proof and includes every spinor field. Since \(K(w+b)=K(w)\), equations (5) and (8) give
\[
C_{v+a}(w+b)
=e^{\pi i(\langle a,w\rangle-\langle v,b\rangle-\langle a,b\rangle)}
T_aC_v(w)T_a^{-1}
=t_{a,b}(v,w)T_aC_v(w)T_a^{-1}.
\tag{9}
\]
The two exponents differ by \(2\pi i\langle a,b\rangle\). Thus (7) identifies the actual operator line, including at zeros of its trace. Successive logarithm changes are coherent: the quotient of the composed factor and the factor for their sum is \(e^{-2\pi i\langle a,d\rangle}=1\) for shifts \((a,b)\), \((c,d)\).

In particular,
\[
t_{u,0}=e^{\pi i\langle u,w\rangle},\qquad
t_{0,u}=e^{-\pi i\langle v,u\rangle},\qquad
t_{u,u}=e^{\pi i\langle u,w-v\rangle}.
\tag{10}
\]
Here \(u^2=6n\) is even. Although \(\epsilon(u,u)=(-1)^n\) and \(T_u^2=(-1)^nT_{2u}\), the identical diagonal factors in \(P\) and \(Q\) cancel. There is no additional \((-1)^n\) in (10).

## Sigma section in the corner frame

Write \(q=e^{2\pi i\tau}\), use theta functions with periods \(1,\tau\), and set
\[
z=w-\tau v,\qquad
G(v,w)=e^{\pi i\tau v^2-\pi i\langle v,w\rangle},\qquad
A_j(z)=\prod_{i=1}^N\theta_j(z_i,\tau).
\tag{11}
\]
The actual spectral comparison gives the product of the derivative-normalized odd factors \(i\theta_1/\eta^3\) as a section in the specified differential line. Since \(i^N=1\), its coefficient in the corner frame is
\[
F_1(v,w)=G(v,w)\frac{A_1(z)}{\eta^{3N}}.
\tag{12}
\]
The Gaussian and half phase in (12) can be checked directly on that line. The theta metric is \(\exp(-2\pi\lVert\operatorname{Im}z\rVert^2/\operatorname{Im}\tau)\). At fixed \(\tau\), its Chern connection in the holomorphic theta frame, pulled back by \(z=w-\tau v\), is
\[
A_\theta=-2\pi i\langle v,dw\rangle+2\pi i\tau\langle v,dv\rangle,
\qquad
A_\theta-d\log G
=\pi i(\langle w,dv\rangle-\langle v,dw\rangle)=A_C.
\tag{13}
\]
This is the exact corner connection in [the half-phase calculation](odd-spin-inertia-half-phase.md#corner-and-torus-line). The normalized Thom line and invariant differential fix the comparison at the identity even when the Euler section vanishes there. Thus no scalar is selected by division by an Euler value. The full Spin-lattice characteristic signs cancel because every \(D_N\)-vector has even coordinate sum. The all-prime spectral comparison retains this line and the original lift \(\ell\); (12) is its coefficient, before applying that trivialization.

## Four theta term

The half-period identities, in the period-one convention, are
\[
\begin{aligned}
\theta_1(z+1/2)&=\theta_2(z),\\
\theta_1(z-\tau/2)&=-i e^{\pi iz-\pi i\tau/4}\theta_4(z),\\
\theta_1(z+1/2-\tau/2)&=e^{\pi iz-\pi i\tau/4}\theta_3(z).
\end{aligned}
\tag{14}
\]
They follow from [DLMF, equations 20.2.11–20.2.14](https://dlmf.nist.gov/20.2#iii), after dividing its argument by \(\pi\). Taking \(N\) factors, \((-i)^N=1\), and substituting the Gaussian in (11) gives
\[
\begin{array}{c|c|c}
(a,b)&F_1(v+au,w+bu)&t_{au,bu}^{-1}F_1(v+au,w+bu)\\ \hline
(0,0)&G A_1/\eta^{3N}&G A_1/\eta^{3N}\\
(0,1)&e^{-\pi i\langle v,u\rangle}G A_2/\eta^{3N}&G A_2/\eta^{3N}\\
(1,0)&e^{\pi i\langle u,w\rangle}G A_4/\eta^{3N}&G A_4/\eta^{3N}\\
(1,1)&e^{\pi i\langle u,w-v\rangle}G A_3/\eta^{3N}&G A_3/\eta^{3N}.
\end{array}
\tag{15}
\]
All \(A_j\) in this table are evaluated at the original \(z\). The last column consists of the four sections in the common quotient frame specified by (6)–(10). This is the step that would be lost by assigning the same scalar trivialization to four different raw logarithm frames.

Let \(\chi_t(\bar g,\bar h)\) denote the scalar by which the chosen trivialization evaluates that common corner frame. For a scalar fusion presentation with \(\delta t=\alpha\), it is \(t(\bar h,\bar g)/t(\bar g,\bar h)\). Pullback of the trivialization in the specified model gives exactly
\[
E_\ell(g\omega^a,h\omega^b)
=\chi_t(\bar g,\bar h)\,
t_{au,bu}(v,w)^{-1}F_1(v+au,w+bu).
\tag{16}
\]
This uses one pulled-back String lift. It introduces no independent kernel-row character or alternating bicharacter. Formula (16) is a trivialization of sections and remains valid if one or several entries vanish.

Finally the parity decomposition of the actual charge lattice gives
\[
\Theta_L(z,\tau)=\frac12\bigl(A_1(z)+A_2(z)+A_3(z)+A_4(z)\bigr),
\qquad
\operatorname{Tr}_{\Delta_{-v}B}\!\left(C_v(w)q^{L_0^v-n}\right)
=G(v,w)\frac{\Theta_L(z,\tau)}{\eta^N}.
\tag{17}
\]
For the first identity, the even-sum integer coset contributes \((A_3+A_4)/2\). The even-sum half-integer coset contributes \((A_2+A_1)/2\), because the odd-theta conversion contributes \(i^N=1\). The second identity follows directly by summing over \(p\in L\) in (5), with the usual Heisenberg oscillator factor \(\eta^{-N}\). Multiplying (17) by \(\chi_t\), then summing the last column of (15), proves (2).

## Global application and remaining compatibility

Let \(H\leq\operatorname{Semispin}(2N)\) be a finite two-group, \(\widetilde H\) its full Spin inverse image, and \(t\) the coherent trivialization defining an actual holomorphic magnetic extension \(W\) of \(B\). Suppose a specified global comparison \(\mathcal F\) from the pulled-back bosonic anomaly gerbe to the basic Spin gerbe transports \(t\) to a String lift \(\ell\). Require additionally that, on every toral subgroup generated by a commuting lift pair and \(\omega\), its trivialized commuting-line comparison agree with the quotient descent (3), (7), (16). This is the global compatibility hypothesis; equality of anomaly classes alone does not imply it.

Every commuting pair upstairs lies in a maximal Spin torus. Adjoining the central \(\omega\) keeps it in that torus. Each liftable commuting pair downstairs has exactly four commuting lifts. Applying (2) and the normalized height-two trace therefore gives
\[
\begin{aligned}
\phi_2\bigl(\tau_{\widetilde H}e_\sigma(\rho,\ell)\bigr)
&=\frac1{2|H|}\sum_{[g,h]=1}E_\ell(g,h)\\
&=\frac{\eta^{-2N}}{|H|}
\sum_{\substack{\bar g\bar h=\bar h\bar g\\[g,h]=1}}
T_t(\bar g,\bar h)
=\eta^{-2N}Z_W.
\end{aligned}
\tag{18}
\]
The final equality uses the frozen [vanishing theorem for nonliftable Semispin pairs](semispin-omitted-holonomy.md). Because \(\widetilde H\) is a two-group, every commuting pair occurs in the height-two character formula. For a general finite group the two-primary character sum would instead see commuting two-elements, so that restriction cannot be dropped from (18).

The integral class is the ordinary sigma Euler class followed by the finite-group trace. The denominator in (18) belongs to its character formula; no division by two is performed in integral homotopy. Since \(N=24n\), its normalization is \(\eta^{-2N}=\Delta^{-2n}\). This local proof establishes the four-lift comparison and the conditional implication (18). Constructing a global \(\mathcal F\) with the required compatibility remains separate.

## Review

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof and all eighteen numbered displays, including the literal toral quotient model and its Peiffer identity, extension of the actual lattice comparison to carries in \(L\), insertion-line variance, operator transport, the nontrivial diagonal cocycle cancellation, Chern-frame Gaussian, all four theta terms, common String trivialization, and the conditional global trace normalization. The reviewer directly checked the cited Ganter and DLMF statements and requested no mathematical correction. A supporting check independently verified the same-polarization toral descent and its actual operator transport; it was not a second whole-proof review. A numerical check of (15), for \(N=24,48\) with and without a zero Euler factor, agreed to more than sixty decimal digits. The proof itself uses the exact line, operator, and theta identities above. The author read back the final metadata and review changes. This note is frozen; its global compatibility hypothesis remains explicit. No index or canonical result is changed here.
