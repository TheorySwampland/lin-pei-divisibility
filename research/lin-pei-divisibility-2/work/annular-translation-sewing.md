# Annular translation sewing

Research date: 2026-10-27, batch 44. The [entry](../ENTRY.md) and current next step were read in full. The [nuclear word-source construction](annular-wightman-trace.md) and [selected annular normalization](selected-annular-source-normalization.md) are accepted inputs. The full strongly rational holomorphic class remains the target; no positive invariant form is assumed.

The previously formal infinite Witt inverse now has an actual integral nuclear realization using the vacuum and one stress-field word. There is also a direct realization on translation copies of the original selected space, with an exact sewing law and a nuclear ladder retaining its endpoint. Its source has exactly the original coevaluation conductor. Arbitrary field insertions retain all middle contractions; they are not replaced by their action on the selected grade. Physical energy contributes an explicit extra term. These constructions provide an actual infinite comparison, not a twelfth-root or divisibility theorem.

## Standing source

Let \(V\) have central charge \(24n\), with \(n\geq1\), and let \(M\) be its supplied full-coordinate model over a characteristic-zero DVR \(R\) of residue characteristic \(p\in\{2,3\}\). Write \(K\) for its fraction field, \(\pi\) for a uniformizer, and \(e=v_\pi(p)\). The original normalized invariant form \(B\) is integral on \(M\) and nondegenerate over \(K\). Both \(D^{[m]}=L_{-1}^m/m!\) and \(L_1^{[m]}\) preserve \(M\).

Let \(E\) be the actual completed word-state space of the annular construction. Its finite field words and grading projections are continuous. The invariant pairing extends continuously, word Fourier coefficients have polynomial seminorm growth, and the finite-grade approximation gives the unique cyclic nuclear trace. The arguments below use these established properties, rather than an auxiliary Hilbert completion of the full VOA.

All integral assertions about an infinite source mean coefficientwise integrality in its product by conformal grades. No valuation completion of \(R\) is imposed. Analytic sums are taken after the given complex realization.

## Actual stress carrier

Put

\[
w_0=\mathbf1,\qquad
w_m=L_{-(m+1)}\mathbf1=D^{[m-1]}\omega\quad(m\geq1),
\]

and

\[
\beta_0=1,\qquad
\beta_m=B(w_m,w_m)
=2n\,m(m+1)(m+2)
=12n\binom{m+2}{3}.
\tag{1}
\]

The states have distinct physical grades: zero for \(m=0\), and \(m+1\) for \(m\geq1\). Hence \(B(w_m,w_l)=\delta_{ml}\beta_m\). Every nonvacuum state in (1) is a Fourier coefficient of the single actual field word \(Q_\omega\).

Choose an integer \(\ell>p\) prime to \(p\), and a positive integer \(s\) with

\[
s\geq\max\{v_p(12n),2\},
\qquad q=(p/\ell)^s.
\tag{2}
\]

Then \(0<q<1\) as a complex number and

\[
q^m/\beta_m\in R\quad(m\geq0).
\tag{3}
\]

Indeed \(\binom{m+2}{3}\leq4^{m-1}\) for \(m\geq1\): the successive ratio is \((m+3)/m\leq4\). Thus its \(p\)-valuation is at most \(2(m-1)\), and
\(v_p(\beta_m)\leq v_p(12n)+2(m-1)\leq sm\). Ramification multiplies both valuations by \(e\).

Define the actual paired source and its return by

\[
\mathcal K_q=\sum_{m\geq0}\frac{q^m}{\beta_m}w_m\otimes w_m,
\qquad
N_qx=\sum_{m\geq0}\frac{q^m}{\beta_m}w_mB(w_m,x).
\tag{4}
\]

Its nonvacuum part is \(Q_\omega H_qQ_\omega'J\), where \(Jx=B(x,-)\) and the opposite-circle Fourier kernel has multiplier \(q^m/\beta_m\) on the mode \(-(m+1)\). This multiplier decays exponentially. It is a genuine smoothing nuclear map from circle distributions to smooth circle functions. Consequently (4), including its finite vacuum term, is a nuclear endomorphism of \(E\) built from actual fields, and its source coefficients are integral by (3).

The complete middle contraction is the displayed \(\delta_{ml}\beta_m\). It gives

\[
N_qN_r=N_{qr},\qquad
\operatorname{Tr}(N_q^a)=\sum_{m\geq0}q^{am}=\frac1{1-q^a}
\quad(a\geq1),
\tag{5}
\]

and therefore

\[
\boxed{
\det(1-zN_q)^{-1}
=\prod_{m\geq0}(1-q^mz)^{-1}
=\mathcal B_q(z).
}
\tag{6}
\]

Here \(\mathcal B_q\) is the integral infinite Witt inverse previously constructed formally. Equation (6) now follows from an actual stress-word source, with its original invariant contractions. It is not an assertion that an unrelated scalar diagonal operator is an OPE realization.

There is a simple exact source check for the tensor construction. For any original selected coevaluation \(\Omega\), the infinite source \(\Omega\otimes\mathcal K_q\) has the same scalar conductor as \(\Omega\). Sufficiency follows from (3). Necessity follows by applying the actual normalized vacuum cap in both auxiliary factors: the auxiliary grade-zero coefficient of \(\mathcal K_q\) is exactly \(\mathbf1\otimes\mathbf1\), so this cap returns \(\Omega\). Thus realizing the Witt inverse does not invert the Gram scalar clearing \(\Omega\).

## Selected translation matrix

A direct construction retains the original selected space inside \(V\). Put

\[
P=M_n,\qquad d=\operatorname{rank}_R P>0,
\qquad I_m=D^{[m]}|_P,
\qquad T_m=P_nL_1^{[m]},
\qquad K_m=T_mI_m.
\tag{7}
\]

The case \(d=0\) has zero selected class. Here \(P_n\) denotes the original grading projection, and \(I_0\) is the inclusion of \(P\), so \(T_0=P_n\) and \(K_0=I_P\). Grading gives the exact contraction

\[
\boxed{T_mI_l=\delta_{ml}K_m.}
\tag{8}
\]

The equal-index matrix \(K_m\) must be retained.

Write \(Q_h=\ker L_1\cap V_h\). The positive-energy \(\mathfrak{sl}_2\) decomposition gives

\[
V_n=\bigoplus_{a=0}^{n-1}D^aQ_{n-a}.
\tag{9}
\]

For completeness, \(L_1V_1=0\) follows by pairing with the vacuum. On a string generated by \(v\in Q_h\),
\(L_1D^av=a(2h+a-1)D^{a-1}v\). Inductively \(L_1D\) is invertible on every positive-weight space already decomposed. Thus every state of the next weight is uniquely the sum of a state killed by \(L_1\) and a derivative, proving (9). No Hermitian positivity is used.

On the \(a\)-th summand in (9),

\[
K_m=b_{a,m}I,\qquad
b_{a,m}=
\binom{m+a}{a}
\binom{m+2n-a-1}{2n-a-1}.
\tag{10}
\]

This follows directly by applying \(L_1^{[m]}D^{[m]}\) to the string. All these integers are nonzero, so every \(I_m\) is injective, every \(K_m\) is invertible over \(K\), and \(I_mP_K\) is a nondegenerate \(d\)-dimensional subspace of \(V_{n+m}\).

The inverse uses only one fixed actual mode matrix. Set

\[
f_a=(a+1)(2n-a),\qquad
C_n=\prod_{0\leq a<b\leq n-1}(f_b-f_a),
\]

with empty product one. The \(f_a\) are distinct, because \(f_{a+1}-f_a=2(n-a-1)>0\). Define

\[
E_a=\prod_{b\ne a}\frac{K_1-f_b}{f_a-f_b},
\qquad
K_m^{-1}=\sum_{a=0}^{n-1}b_{a,m}^{-1}E_a.
\tag{11}
\]

A zero summand in (9) simply makes the corresponding \(E_a\) zero. The denominator of every displayed polynomial \(E_a\) divides \(C_n\).

## Uniform integral damping

The reciprocal matrices in (11) have a uniform actual-word bound. The number \(\binom{m+a}{a}\) counts nondecreasing words of length \(m\) in an alphabet of size \(a+1\), so

\[
b_{a,m}\leq[(a+1)(2n-a)]^m
\leq[n(n+1)]^m.
\tag{12}
\]

Choose \(t=(p/\ell)^s\), with \(\ell>p\) prime to \(p\), and

\[
s\geq v_p(C_n)+\left\lceil\log_p(n(n+1))\right\rceil.
\tag{13}
\]

Then for every \(m\geq1\),

\[
\boxed{t^mK_m^{-1}\in R[K_1].}
\tag{14}
\]

Indeed the coefficient of \(\prod_{b\ne a}(K_1-f_b)\) is
\(t^m/(b_{a,m}\prod_{b\ne a}(f_a-f_b))\). Equations (12)–(13) give it nonnegative \(p\)-valuation. Thus (14) clears the coefficients of an actual polynomial in \(K_1=L_1D|_P\), not merely the entries of an arbitrary matrix. Again the argument includes ramified \(R\).

Increase \(s\) when needed so that (2) holds too and the original selected pairing admits the already established actual return \(t^2I_P\). This is possible by the accepted scalar-conductor bound. From now on put

\[
\kappa=t^2.
\tag{15}
\]

All positive powers of \(t\) satisfy the same damping bounds. The complex absolute value remains below one.

## Actual selected return

Let \(A\) be an endomorphism of \(P_K\); when an integral statement is made about its mode action, assume \(A(P)\subseteq P\). If \(A\) is a specified selected field word, retain that word. Define

\[
\boxed{
\Phi_q(A)=\sum_{m\geq0}q^mI_mAK_m^{-1}T_m,
\qquad |q|<1.
}
\tag{16}
\]

This is an actual word-source kernel. Choose original state labels \(u_1,\ldots,u_d\) forming an \(R\)-basis of \(P\), let \(G=(B(u_i,u_j))\), and put

\[
u_{i,m}=I_mu_i=(u_i)_{-m-1}\mathbf1.
\]

These are the Fourier coefficients of the fixed one-field words \(Q_{u_i}\), at shifted mode \(-(n+m)\). Their equal-level Gram matrix is

\[
\Gamma_m=(B(u_{i,m},u_{j,m}))=GK_m.
\tag{17}
\]

The crossed source coefficient in (16) is precisely

\[
C_m(q,A)=q^mAK_m^{-1}G^{-1},
\qquad
\Phi_q(A)x=
\sum_{m,i,j}C_m(q,A)_{ij}u_{i,m}B(u_{j,m},x).
\tag{18}
\]

Every entry of \(K_m^{-1}\) has polynomial growth as a complex function of \(m\); in fact (10)–(11) give \(O((1+m)^{-(2n-1)})\). Word continuity bounds every seminorm of \(u_{i,m}\) polynomially. Therefore the matrix Fourier multiplier in (18) decays exponentially and defines a smoothing nuclear kernel between the original finite direct sums of circle test spaces. Composition with their actual word maps and \(J\) makes \(\Phi_q(A)\) nuclear on \(E\). The sum is defined on all of \(E\); it is not an uncontrolled series of high differential operators.

There is also an explicit trace-class factor through a Hilbert space, derived from these same sources. Choose \(|q|<\sigma<1\), and set

\[
\mathscr U e_{i,m}=\sigma^m u_{i,m},
\qquad
(\mathscr V_Ax)_m=
(q/\sigma)^mAK_m^{-1}G^{-1}
(B(u_{j,m},x))_j.
\tag{19}
\]

Polynomial seminorm bounds and Cauchy–Schwarz make \(\mathscr U:\ell^2(\mathbb N;\mathbb C^d)\to E\) and \(\mathscr V_A:E\to\ell^2(\mathbb N;\mathbb C^d)\) continuous. The actual contractions (17) give

\[
\mathscr U\mathscr V_A=\Phi_q(A),\qquad
\mathscr V_A\mathscr U=\bigoplus_{m\geq0}q^mA.
\tag{20}
\]

The second operator is trace class. Its block form is a consequence of the original word pairing, not a replacement for that pairing.

## Exact source conductor

Since \(K_m=I_m^*I_m\), it is self-adjoint for \(B|_P\), so

\[
K_m^{-1}G^{-1}=G^{-1}(K_m^{-1})^{\mathsf t}.
\tag{21}
\]

Let \(\Omega_A=(A\otimes I)\Omega_P\) be the original selected coevaluation with its specified insertion. Its coefficient matrix is \(AG^{-1}\). For \(q=t^a\), \(a\geq1\), equations (14), (18) and (21) give

\[
C_m(q,A)=(AG^{-1})(q^mK_m^{-1})^{\mathsf t},
\qquad C_0(q,A)=AG^{-1}.
\tag{22}
\]

The divided maps \(I_m\) preserve the integral model. Thus every scalar clearing \(\Omega_A\) clears every coefficient of the infinite source. Conversely, its level-zero coefficient is exactly \(\Omega_A\). Consequently

\[
\boxed{
\{a\in R:a\,\operatorname{Source}(\Phi_q(A))\text{ is coefficientwise integral}\}
=\{a\in R:a\Omega_A\text{ is integral}\}.
}
\tag{23}
\]

This is equality for the displayed actual source, including any cancellation already present in \(A\Omega_P\). It is not only an upper bound obtained from the uninserted Gram matrix.

For the actual cleared return \(\kappa A\), its amplified coefficient is

\[
C_m(\kappa,\kappa A)
=(\kappa AG^{-1})(\kappa^mK_m^{-1})^{\mathsf t}.
\tag{23a}
\]

When \(\kappa\Omega_P\) is integral and \(A\) preserves \(P\), every coefficient in (23a) is integral. The corresponding coefficient for the original \(A\) still begins with \(AG^{-1}\). This is the explicit difference between realizing the Witt inverse and inverting the Gram-clearing scalar.

There is a separate operator assertion. If \(A\) preserves \(P\), then (14) and the divided-mode factorization (16) show that \(\Phi_{t^a}(A)\) preserves the algebraic graded lattice \(M\): on a finite homogeneous input only one summand acts. This does not make its specified paired source integral. At level zero the operator is \(AP_n\), while its original state source still has coefficient \(AG^{-1}\). In particular, the infinite construction does not invert the scalar \(\kappa\) clearing that source.

## Sewing and determinant

The complete middle contractions (8), or equivalently (17), give

\[
\boxed{\Phi_q(A)\Phi_r(B)=\Phi_{qr}(AB).}
\tag{24}
\]

In source matrices the calculation is

\[
C_m(q,A)\Gamma_m C_m(r,B)
=(qr)^mABK_m^{-1}G^{-1}.
\tag{25}
\]

All crossed entries of \(\Gamma_m\) are present. No commutation of \(A\) or \(B\) with \(K_m\) is assumed. This is an actual sewing law for transported selected words, with annular parameters multiplied at each composed edge.

The nuclear trace and (20) give

\[
\operatorname{Tr}\bigl(\Phi_{q_1}(A_1)\cdots\Phi_{q_r}(A_r)\bigr)
=\frac{\operatorname{Tr}_P(A_1\cdots A_r)}{1-q_1\cdots q_r},
\tag{26}
\]

and

\[
\mathfrak C_q(A;z)
:=\det(1-z\Phi_q(A))^{-1}
=\prod_{m\geq0}\det(1-zq^mA)^{-1}.
\tag{27}
\]

For \(A\in\operatorname{End}_R(P)\) and \(q=t^a\), this Fredholm characteristic has coefficients in \(R[[z]]\), even without completing \(R\). Indeed, if \(D_A(z)=\det(1-zA)=\sum_jd_jz^j\) and \(\mathfrak C_q(A;z)=\sum_mc_mz^m\), then

\[
\mathfrak C_q(A;qz)=D_A(z)\mathfrak C_q(A;z),
\qquad
c_m=-\frac{\sum_{j=1}^{\min(m,d)}d_jc_{m-j}}{1-q^m}.
\tag{28}
\]

Every denominator is a unit of \(R\). This is determinant integrality for the actual transported operator; it does not contradict the exact source conductor (23).

In particular, the relative pair preserving the original selected identity and its actual cleared return satisfies

\[
\boxed{
\frac{\mathfrak C_\kappa(I_P;z)}
{\mathfrak C_\kappa(\kappa I_P;z)}
=(1-z)^{-d}.
}
\tag{29}
\]

More generally, replace \(I_P\) by the same marked \(A\) in numerator and denominator to obtain \(\det(1-zA)^{-1}\). Formula (29) is the actual infinite realization of the previous Witt normalization. It compares two actual nuclear returns and retains the original selected source; it does not supply a twelfth root.

## Nuclear ladder and endpoint

The normalization has a cyclic witness in the algebra of these actual nuclear kernels, with both factors nuclear. Define

\[
\begin{aligned}
U_t(A)&=\sum_{m\geq0}t^mI_{m+1}AK_m^{-1}T_m,\\
V_t&=\sum_{m\geq0}t^{m+1}I_mK_{m+1}^{-1}T_{m+1}.
\end{aligned}
\tag{30}
\]

The same fixed-word estimates prove continuity and nuclearity. Under (13), both preserve \(M\) for integral \(A\), using actual divided modes and the polynomials (14). Their paired sources have at most the original inserted and uninserted coevaluation costs; source integrality is not inferred from lattice preservation.

Retaining every middle contraction gives

\[
V_tU_t(A)=t\Phi_{t^2}(A),
\qquad
tU_t(A)V_t=\Phi_{t^2}(A)-AP_n.
\tag{31}
\]

Hence

\[
\boxed{
t[U_t(A),V_t]=(1-t^2)\Phi_{t^2}(A)-AP_n.
}
\tag{32}
\]

The nonzero selected endpoint is explicit. It is not asserted to be a traceable commutator by itself. Both products on the left are genuinely nuclear and cyclic, so taking their trace yields the exact unit normalization

\[
(1-\kappa)\operatorname{Tr}\Phi_\kappa(A)=\operatorname{Tr}_P A.
\tag{33}
\]

The upper endpoint is explicit at a finite cutoff too. Write \(A_m=I_mAK_m^{-1}T_m\), truncate \(\Phi\) through \(m=M\), and truncate each ladder to edges from \(m\) to \(m+1\) with \(0\leq m<M\). Direct multiplication gives

\[
t[U_t^{\leq M}(A),V_t^{\leq M}]
=(1-\kappa)\sum_{m=0}^{M}\kappa^mA_m
-AP_n+\kappa^{M+1}A_M.
\tag{33a}
\]

The last term is necessary for the finite trace identity. Its source seminorms grow polynomially before multiplication by \(\kappa^{M+1}\), so it tends to zero in the same nuclear expansion used above. This justifies the infinite endpoint in (32).

Replacing \(t,A\) in (32) by \(t^r,A^r\) gives the corresponding actual witness for every ghost \((1-\kappa^r)\operatorname{Tr}(\Phi_\kappa(A)^r)=\operatorname{Tr}(A^r)\). No undamped unilateral shift, inverse shift, or trace of an unbounded index commutator is used.

## Full inserted contraction

Transporting a selected word and inserting its original field on every translated grade are different operations. Both can be retained explicitly. For a fixed actual continuous field word \(X\), define

\[
M_{m,l}(X)=\bigl(B(u_{i,m},Xu_{j,l})\bigr)_{i,j}.
\tag{34}
\]

For actual insertions \(X_1,\ldots,X_r\), the full trace is

\[
\begin{aligned}
&\operatorname{Tr}\bigl(\Phi_{q_1}(A_1)X_1\cdots
\Phi_{q_r}(A_r)X_r\bigr)\\
&=\sum_{m_1,\ldots,m_r\geq0}
\operatorname{Tr}_d\left(
C_{m_1}(q_1,A_1)M_{m_1,m_2}(X_1)\cdots
C_{m_r}(q_r,A_r)M_{m_r,m_1}(X_r)
\right).
\end{aligned}
\tag{35}
\]

Continuity of \(X_i\) and \(B\) bounds the entries of (34) polynomially in both indices. The exponential factors in (18) make (35) absolutely convergent. Thus cyclic rotation and the actual middle contractions are justified. Only \(X_i=I\), or a separately proved intertwining identity, reduces (35) to (26).

The retained higher-state correction is already explicit for an ordinary mode:

\[
\boxed{
a_kD^{[m]}=
\sum_{j=0}^{m}\binom{k}{j}D^{[m-j]}a_{k-j}.
}
\tag{36}
\]

This follows by iterating \([D,a_k]=-k a_{k-1}\); its coefficients are integral also for negative \(k\). If \(a\) has weight \(h\) and \(k=h-1\), the \(j>0\) terms first act into \(V_{n+j}\). Replacing them by the selected matrix \(o(a)|_P\) discards actual OPE outputs. The construction proves a sewing law for the deliberately transported selected maps, together with the full formula (35) for other insertions. It does not identify these two operations automatically.

For the simpler stress carrier (4), the analogous inserted formula is

\[
\operatorname{Tr}(N_qX_1\cdots N_qX_r)
=\sum_{m_1,\ldots,m_r\geq0}
\prod_{i=1}^r\left(
\frac{q^{m_i}}{\beta_{m_i}}
B(w_{m_i},X_iw_{m_{i+1}})\right),
\quad m_{r+1}=m_1.
\tag{37}
\]

For example the genuine stress-mode insertion gives

\[
\operatorname{Tr}(N_qL_1N_qD)
=\sum_{m\geq1}m(m+3)q^{2m+1}
=\frac{2q^3(2-q^2)}{(1-q^2)^3}.
\tag{38}
\]

Thus the integral actual realization of \(\mathcal B_q\) does not erase auxiliary field insertions.

## Physical energy correction

On \(I_mP\), the physical energy is \(n+m\). Therefore

\[
\boxed{
\operatorname{Tr}(L_0\Phi_q(A))
=\operatorname{Tr}_P(A)
\left(\frac n{1-q}+\frac q{(1-q)^2}\right).
}
\tag{39}
\]

The original selected mark is \(n\), and its transported version is \(\Phi_q(nA)\). Replacing it by the physical \(L_0\) in (39) adds the second term.

The ladder retains exactly this correction. Its two directions have physical shifts one and minus one, so

\[
[L_0,U_t(A)]=U_t(A),\qquad [L_0,V_t]=-V_t.
\]

All compositions involved are nuclear, because \(L_0\) is continuous on \(E\). Cyclicity therefore gives

\[
\begin{aligned}
&(1-\kappa)\operatorname{Tr}(L_0\Phi_\kappa(A))
-n\operatorname{Tr}_P(A)\\
&=t\operatorname{Tr}(L_0[U_t(A),V_t])
=t\operatorname{Tr}(U_t(A)V_t)
=\operatorname{Tr}\Phi_\kappa(A)-\operatorname{Tr}_P(A).
\end{aligned}
\tag{40}
\]

This is the actual energy-insertion defect; it is not zero by unmarked cyclicity. In the auxiliary vacuum/stress carrier, the first edge has physical shift two, so its total-energy mark has a further vacuum-edge correction. Using the direct selected carrier avoids silently replacing the original mark by that auxiliary total energy.

## Full-handle first trace

The [full ordinary/cylinder handle comparison](global-full-handle-coordinate.md) supplies an actual source identity whose zero-mode return at grade \(h\) is

\[
\mathcal A_h
=\mathcal C_{{\rm ord},h}-\mathcal C_{{\rm cyl},h}
-\tfrac12\mathcal C_{1,h}
=\left(\frac h6-\frac n{12}\right)I_{V_h}.
\tag{41}
\]

Here \(\mathcal C_{1,h}\) is the complete current handle; the common primary contribution and all current terms are retained in that comparison. The current zero modes commute with \(D\) and \(L_1\), because weight-one states are primary. Consequently their actual action on the carrier agrees with their transported selected action. The energy term in (41) still varies with \(m\).

Applying (39) to the complete operator (41) gives the actual annular trace

\[
\operatorname{Tr}(\mathcal A\Phi_q(I_P))
=d\left(\frac n{12(1-q)}+
\frac q{6(1-q)^2}\right),
\]

and hence

\[
\boxed{
(1-q)\operatorname{Tr}(\mathcal A\Phi_q(I_P))
=\frac{nd}{12}+\frac{dq}{6(1-q)}.
}
\tag{42}
\]

Choosing the already allowed damping with \(v_p(q)\geq v_p(6)\) makes the second term integral at the relevant prime. This is a relative first-trace normalization using the complete physical channel difference. It does not assert that its first trace is integral: the level-zero source remains the original one, and (23) prevents deriving that assertion merely from the infinite smoothing.

## Remaining comparison

The infinite Witt correction has an actual integral stress-word realization. The original selected source has a direct nuclear translation realization, an exact sewing law, an explicit Hilbert trace-class factor, and a ladder with its endpoint intact. The full source conductor survives exactly, while integral operator coefficients and integral Fredholm coefficients are separate properties. Arbitrary field insertions and physical energy have the explicit retained corrections (35)–(40).

The [finite Möbius source completion](positive-mobius-source-completion.md) supplies complementary primitive-channel data with its own denominators. The [vacuum-circle approximation](source-circle-output-return.md) concerns a different completion: density there does not produce a finite circle witness. Here positive-width composition and cyclic trace are proved; a zero-width unit limit or a full native root/collision comparison has not been constructed.

A new relation must still control those original selected source terms, or prove the required integrality of the full-channel trace in (42). Neither the countable nuclear construction nor its cyclic normalization supplies the missing factor twelve. The universal Lin–Pei proposition remains unresolved.

Author checks covered the actual source domains, all matrix orders, the complete inserted contractions and the energy boundary. Exact arithmetic checks additionally covered 468 string eigenvalues and growth bounds, 192 polynomial-coefficient integrality instances at two and three, and 12 finite ladder identities including their upper endpoint. These concern the new construction; no unchanged certificate or family divisibility calculation was rerun.
