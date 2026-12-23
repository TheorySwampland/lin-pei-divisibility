# Charged paired source tuple

Author derivation, 2026-10-27, batch 45, beginning from synchronized commit 3e3b2d6. The [entry](../ENTRY.md) and current next step were read in full. This note gives a finite actual state carrier for the complete physical identity \(E_0/m=\mathcal P+\mathcal O+2\Psi\). It retains both original coefficient extractions, every charged level, the two original dual insertions, and the grade and matrix marks used by the evaluator. An integral divided square linearizes the exterior return without a half-projector.

The carrier supplies the precise first and secondary source rows for a combined finite extraction. Its reflected output splits into actual circle-containing, mixed singular, and quadratic singular terms. None of those terms is deleted. A new vacuum calculation exhibits the constant-label row which distinguishes this whole source from a positive physical square. The state-map premise through weight \(16h\) remains separate from integrality of the selected matrices at \(c\); no state conductor is inferred from a quadratic polynomial law.

## Anchored actual state

Put

\[
h=nm,\qquad N=2h,\qquad
H=P^+_h,\qquad D=\dim H,\qquad
\epsilon=(-1)^h.
\tag{1}
\]

Use the original dual bases \(u_k\in H\), \(v^j\in P^-_h\), the canonical neutral tensor order \(U_R=(S_R^{\otimes m})^{C_m}\), and its reflection \(r\). Write

\[
\mathcal U=\bigoplus_{a=0}^{2N}U_a,\qquad
W=H\otimes\mathcal U.
\]

For \(0\le a\le2N\), \(0\le i\le N\), and original top indices \(j,k\), use the actual state from the [complete mode compiler](charged-reflection-circle-source.md#state-source-for-every-original-mode-block):

\[
\ell_{a,i}^{jk}
=\epsilon\,\mathsf L_{a,i}(v^j,u_k)\in U_K.
\tag{2}
\]

Its action and weight bound are

\[
\boxed{
o(\ell_{a,i}^{jk})|_{U_b}
=\epsilon(v^j)_{N-a+i-1}(u_k)_{a-i-1}|_{U_b}
\quad(0\le b\le a),\qquad
\operatorname{wt}(\ell_{a,i}^{jk})\le2h+2a.}
\tag{3}
\]

The first identity refers to the full inhomogeneous state, including the reversed path and every singular commutator term. In particular, its largest possible weight is \(10h\). It is not replaced by its action on a single grade.

Let \(\mathscr L_K\) be a finite direct sum of copies of \(U_{K,\le2h+2a}\), one for each mark
\(\lambda=(a,i;j,k)\). Denote by \(x_\lambda\) the actual state (2) in its marked copy. The mark records the physical grade \(a\), the original charged level \(i\), and the matrix unit \(E_{jk}\) on the original \(H\)-basis. On any state \(z\) in that marked copy, define the linear actual mode map by \(E_{jk}\otimes o(z)|_{U_a}\). In particular,

\[
\mathsf A(x_\lambda)
=E_{jk}\otimes o(\ell_{a,i}^{jk})|_{U_a},
\tag{4}
\]

extended by zero on the other summands of \(W\). It gives exactly the original block \(K_{a,i}\) after summing \(j,k\). The reflection \(\rho\) on \(\mathscr L_K\) acts on the actual neutral state and leaves every mark fixed. Thus

\[
\mathsf A(\rho x)=r\mathsf A(x)r.
\tag{5}
\]

The canonical lattice in this state carrier is the direct sum of the indicated copies of \(U_R\). The symbols in (2) need not belong to it at the selected matrix clearing. Their actual canonical coefficients and original source costs are retained below.

## Paired endpoint and integral divided square

For a finite free module \(L\), use its divided square \(\Gamma^2L\). Over the fraction field it identifies with the symmetric tensors, with integral generators

\[
\gamma_2(x)\longleftrightarrow x\otimes x,\qquad
x\cdot y\longleftrightarrow x\otimes y+y\otimes x.
\]

In particular,

\[
\gamma_2(x+y)=\gamma_2(x)+x\cdot y+\gamma_2(y),
\qquad x\cdot x=2\gamma_2(x).
\tag{6}
\]

The exterior-minor polynomial law defines the following linear map by integral formulas:

\[
\begin{aligned}
\mathsf A^{[2]}:\Gamma^2\mathscr L_K
&\longrightarrow\operatorname{End}_K(\wedge^2W),\\
\mathsf A^{[2]}(\gamma_2(x))&=\wedge^2\mathsf A(x),\\
\mathsf A^{[2]}(x\cdot y)&=\wedge^2(\mathsf A(x),\mathsf A(y)).
\end{aligned}
\tag{7}
\]

This is the ordinary exterior-minor polynomial law. Its last line is the polarization
\(u\wedge v\mapsto \mathsf A(x)u\wedge\mathsf A(y)v+\mathsf A(y)u\wedge\mathsf A(x)v\).
The relation \(x\cdot x=2\gamma_2(x)\) is respected. Thus (7) uses no division by two.

Put

\[
\begin{aligned}
k(X,Y)&=\sum_\lambda X^{a_\lambda}Y^{i_\lambda}x_\lambda,\\
\mathfrak e_N&=[X^NY^N]-[X^{2N}Y^0],\\
q&=\mathfrak e_N\gamma_2(k(X,Y))
\in\Gamma^2\mathscr L_K.
\end{aligned}
\tag{8}
\]

For any ordering of the marked labels, this is the explicit finite output

\[
\boxed{
q=\sum_\lambda\eta(2a_\lambda,2i_\lambda)\gamma_2(x_\lambda)
+\sum_{\lambda<\mu}
\eta(a_\lambda+a_\mu,i_\lambda+i_\mu)\,x_\lambda\cdot x_\mu,}
\tag{9}
\]

where
\(\eta(A,I)=\mathbf1_{A=N,I=N}-\mathbf1_{A=2N,I=0}\).
Every diagonal divided square and every polarized pair therefore retains its two original source endpoints. Each endpoint contains exactly one of the original dual states \(v^j\). The first placement has \(a+b=N,\ i+t=N\); the second has \(a+b=2N,\ i=t=0\). No positive partner is removed.

The total tensor weight of a pair in (9) is at most \(8h\) in the first placement and \(12h\) in the second. Each separate leg still has its stated bound \(10h\).

## Actual physical state row

The physical row also has an exact state representative. Let \(*_a\) be the integral higher-Zhu product with
\(o(u*_a v)=o(u)o(v)\) on all ordinary physical grades through \(a\). Define a linear state map

\[
\mathsf Q:\Gamma^2\mathscr L_K
\longrightarrow\bigoplus_{a=0}^{2N}U_K
\tag{10}
\]

on marked-copy elements as follows. For an arbitrary state \(z\) in the copy marked \((a,i;j,k)\), its \(a\)-component on \(\gamma_2(z)\) is \(\delta_{jk}z*_a z\), and all other components are zero. For a polarized pair, it is zero unless both marks have physical grade \(a\) and both matrix units are diagonal; otherwise it is the sum of the two ordered higher-Zhu products of their state components. In particular, on \(x_\lambda\cdot x_\mu\) in that case it is

\[
\ell_\lambda*_a\ell_\mu+\ell_\mu*_a\ell_\lambda.
\tag{11}
\]

These formulas are the polarization of the partial \(H\)-trace square. Writing
\(s_{a,i}=\sum_j\ell_{a,i}^{jj}\), the complete output is

\[
\boxed{
\begin{aligned}
\mathsf Q_h(q)&=\sum_{i=0}^{N}s_{h,i}*_h s_{h,N-i},\\
\mathsf Q_N(q)&=-s_{N,0}*_N s_{N,0},\\
\mathsf Q_a(q)&=0\qquad(a\ne h,N).
\end{aligned}}
\tag{12}
\]

Both orders in (11) are essential. Equations (3) and the actual higher-Zhu action give

\[
\boxed{
\sum_a\operatorname{Tr}_{U_a}\bigl(r\,o(\mathsf Q_a(q))\bigr)
=\mathcal P.}
\tag{13}
\]

The output weights in (12) are at most \(10h\) and \(16h\), respectively: a product of two inputs of weights at most \(2h+2a\) has weight at most \(4h+6a\). This is a finite additional state-map requirement through \(16h\). It is stronger than the old statement that \(cK_{a,i}\) and \(cT_{\mathrm{sel}}\) are integral matrices.

## Complete first and secondary row

Retain the canonical necklace projections \(f,e\), the actual partial interchange \(\iota_H\), and the integral operator

\[
\mathcal B_r=\mathfrak d(re)+\mathfrak d(f)\mathfrak d(e)+\wedge^2f
\]

from the [complete exterior identity](charged-exterior-norm-return.md#integral-permutation-norm). Put

\[
\mathsf T(z)
=\operatorname{Tr}_{\wedge^2W}
\bigl(\mathcal B_r\iota_H\mathsf A^{[2]}(z)\bigr),
\qquad
\rho_2=\Gamma^2\rho.
\tag{14}
\]

The actual finite output tuple is

\[
\boxed{
\mathcal T(q)=
\bigl(\mathsf Q(q),\;(\rho_2-1)q,\;q\bigr).}
\tag{15}
\]

Its three fixed evaluation rows are, respectively, (13), \(\mathsf T\), and \(\mathsf T\). They give exactly

\[
\boxed{
\mathcal P=\operatorname{ev}_{\mathsf Q}\mathsf Q(q),\qquad
\mathcal O=\mathsf T((\rho_2-1)q),\qquad
\Psi=\mathsf T(q),\qquad
\frac{E_0}{m}=\mathcal P+\mathcal O+2\Psi.}
\tag{16}
\]

Equivalently, the complete exterior source is the actual norm
\((1+\rho_2)q\), with its first and secondary records still separated as in (15). A norm source is not an even source coefficient. In particular, replacing the second row by zero changes the prescribed first residue.

The accepted physical matching remains exact:

\[
\begin{aligned}
\mathcal P+\mathcal O+2\Psi
={}&\operatorname{Tr}_{U_h}o(F_0)
+\operatorname{Tr}_{P^-_h}o(F_-)+\Xi+V^2\\
&+2\bigl(\Omega+e_2(T_{\mathrm{sel}})+Vq_{\mathrm{sel}}\bigr).
\end{aligned}
\tag{17}
\]

Here \(q_{\mathrm{sel}}=\operatorname{Tr}T_{\mathrm{sel}}\); it is not the divided-square source \(q\). Equation (17) is the complete [physical-square comparison](charged-selected-square-state.md#conductor-and-complete-return). It does not identify the separate state entries of (15) with \(F_0,F_-\), or with the primitive Ward state. The actual raised charged states in the mode compiler, the full \(J_\Phi\) commutator, and any \(H_D\) transport correction remain part of that further labelled comparison. No mark has been moved through a state in (15).

## Full reflected output

Fix the actual occupied-slot normal form for each canonical neutral basis state, extended linearly to the finite marked carrier. Its complete fixed-orientation formula gives

\[
\rho-1=C+J.
\tag{18}
\]

Here \(C(x)\) is the signed sum of the actual same-\(g\) circles in the first line of [the reflection source formula](charged-reflection-circle-source.md#fixed-orientation-source-and-endpoint), and \(J(x)\) is the entire singular correction with the opposite sign prescribed there. With \(\rho-1=r-1\), the latter sign is positive. Every state in \(J(x)\) is one of the nonnegative-mode outputs

\[
\binom{\delta_s}{k}\binom{A-s/m}{j}
(ra)_{j+k-q_0-1}(rb),
\qquad k\ge q_0+1,\quad j\ge0,
\tag{19}
\]

with its original Fourier phase, source coefficient, and mark. The actual truncation makes these sums finite. The symbols \(C,J\) denote these specified linear state-output rules, not a projection onto a quotient.

For linear maps \(A,B\), let \(\mathsf b(A,B)\) be the divided-square polarization, determined by

\[
\begin{aligned}
\mathsf b(A,B)(\gamma_2x)&=Ax\cdot Bx,\\
\mathsf b(A,B)(x\cdot y)&=Ax\cdot By+Ay\cdot Bx.
\end{aligned}
\tag{20}
\]

The complete reflection difference in (15) is then the exact actual output

\[
\boxed{
\begin{aligned}
(\rho_2-1)q
={}&q_C+q_J,\\
q_C
={}&\bigl(\mathsf b(1,C)+\Gamma^2C+\mathsf b(C,J)\bigr)q,\\
q_J
={}&\bigl(\mathsf b(1,J)+\Gamma^2J\bigr)q.
\end{aligned}}
\tag{21}
\]

The mixed circle-singular term occurs in \(q_C\), and the quadratic singular term occurs in \(q_J\). Dropping either would change the full source. A pair containing a twisted circle is not automatically an ordinary circle on the paired carrier, and its marked evaluator is not assumed to vanish. Its literal endpoint return and original source rows must be supplied.

Thus the finite tuple for extraction is

\[
\boxed{
\bigl(\mathsf Q(q),\ q_C,\ q_J,\ q\bigr),
\quad
\text{with rows }
\bigl(\operatorname{ev}_{\mathsf Q},\mathsf T,\mathsf T,2\mathsf T\bigr).}
\tag{22}
\]

All coincident output states and original top contractions must be collected before taking their valuations. The [finite fractional extractor](fractional-circle-tail.md) may act on this combined tuple with its source augmentation; applying it separately to a discarded phase or to only one singular leg would test a different source. The same scalar coefficient operations act on every retained row. The explicit endpoint rule (9) records how each polarization attaches the two original coevaluations.

## Exact vacuum row

There is a new actual constant-label check on this complete carrier. Write \(\varepsilon_0:U_K\to K\) for vacuum augmentation. The exact compiler action on \(U_0=K\mathbf1\) gives

\[
\boxed{
\varepsilon_0(\ell_{a,i}^{jk})
=\delta_{jk}\,\mathbf1_{i\ge a}
\binom{N+i-a-1}{i-a}.}
\tag{23}
\]

Indeed, \(u_{a-i-1}\mathbf1\) is zero for \(i<a\). Otherwise it is
\(T^{[i-a]}u\), and commuting the annihilation mode through that divided translation gives
\(\binom{N+i-a-1}{i-a}\epsilon v_{N-1}u\).
The original primary duality makes the last scalar \(\delta_{jk}\). This proves (23) before taking any selected trace.

For a pair in the first placement of (9), both vacuum coefficients can be nonzero only if
\(i\ge a,\ t\ge b\). Since \(i+t=a+b=N\), this forces
\(i=a,\ t=b\). The second placement has no double-vacuum contribution. Vacuum augmentation is multiplicative for the actual higher-Zhu action on \(U_0\), so (12) gives

\[
\boxed{
\varepsilon_0(\mathsf Q_h(q))=D^2,\qquad
\varepsilon_0(\mathsf Q_N(q))=0.}
\tag{24}
\]

Reflection fixes vacuum augmentation. Consequently \((\rho_2-1)q\) has zero double-vacuum output. When \(D\ne0\), the first row in (24) cannot be silently replaced by a positive state. In particular, both \(F_0\) and \(F_-\) in (17) have positive weight, while \(\mathsf Q_h(q)\) has the displayed constant term \(D^2\). If the selected top is zero, this particular augmentation obstruction is zero as well.

The corresponding secondary vacuum row is also explicit. Let

\[
d_a=\dim U_a,\qquad
\alpha_a=\operatorname{Tr}_{U_a}r,\qquad
t_a=\frac{d_a-\alpha_a}{2}.
\tag{25}
\]

Here \(\alpha_a\) is the number of reflection-fixed necklace basis vectors, and \(t_a\) is the number of exchanged pairs; these are actual nonnegative integers. Let \(q^{\mathrm{vac}}\) be the output obtained by applying (23) to both state legs while retaining all grade and matrix marks. Then

\[
\boxed{
\begin{aligned}
\mathcal P_{\mathrm{vac}}&=D^2\alpha_h,\qquad
\mathcal O_{\mathrm{vac}}=0,\\
\Psi_{\mathrm{vac}}
={}&D\sum_{\substack{a<b\\a+b=N}}
\bigl(\alpha_a\alpha_b+\alpha_a t_b+t_a\alpha_b\bigr)\\
&+D\alpha_h t_h
+D\binom{\alpha_h}{2}
-\alpha_h\binom D2.
\end{aligned}}
\tag{26}
\]

To derive the cross-grade term, the \(H\)-interchange has trace \(D\), while \(\mathcal B_r\) on \(U_a\otimes U_b\) has trace
\(\alpha_a\alpha_b+\alpha_a t_b+t_a\alpha_b\).
On the equal-grade exterior block, the integral partial-interchange identity gives
\(2\Psi_{\mathrm{vac},h}=D\alpha_h(d_h-D)\); the last line of (26) is its explicit integer form. These are traces of the actual fixed-basis selector, not rational reflection projectors.

As a consequence,

\[
\boxed{
\mathcal P_{\mathrm{vac}}+2\Psi_{\mathrm{vac}}
=D\sum_{a+b=N}d_a\alpha_b.}
\tag{27}
\]

Thus even the constant-label specialization needs the secondary row. Equation (27) is a structural calculation inside the prescribed complete source; it is not a divisibility scan of VOA families.

There is a sharp limited obstruction. Every neutral higher-circle or divided-translation relation has zero vacuum augmentation. Hence, when \(D\ne0\), labelwise such relations cannot erase the \(D^2\) component in (24), and at a clearing where \(cD\) is a unit they cannot make that state component divisible by the residue prime. This concerns that candidate relation family. It does not exclude a mixed relation among the distinct physical and exterior source components, nor does it assert that the full scalar in (17) is nonzero modulo two.

The anchors are part of this statement. The state \(\mathsf Q_h(q)\), the positive physical square \(F_0\), the [complete transfer lift](charged-complete-transfer-state.md) \(e_m\), and the original sewing representative \(\kappa_N\) are separately specified contractions or representatives. The vacuum coefficient of \(e_m\) is its recorded \(\beta_N\), not the coefficient in (24). Their differing augmentation rows are data for the candidate comparison; they do not contradict the accepted scalar or selected-action identities. The actual \(\Psi\) row and both source records must accompany any relation between these anchors.

## Original normalization and source augmentation

If the literal selected maps give \(cK_{a,i}\) integral on the specified canonical necklace carrier, then the three evaluated rows

\[
c^2\mathcal P,\qquad c^2\mathcal O,\qquad c^2\Psi
\]

are integral, as already proved by the exterior-minor identity. This does not imply that \(c^2q\), \(c^2\mathsf Q(q)\), or the separate state outputs in (21) lie in the canonical tensor state lattice.

A sufficient stronger premise is that the actual finite three-sector state products defining the labels (2), together with the neutral products in (10), preserve the specified state orders with their original dual insertions. The finite bound through \(16h\) above states precisely the additional range needed. More generally, the complete canonical numerator can be reconstructed and collected before valuation, using the [neutral transpose](permutation-neutral-state-transpose.md) and the actual two-coevaluation reconstruction appropriate to the chosen contraction. The output-dual and any intermediate-dual costs remain. The divided-square construction introduces no new inverse form, but it does not prove their cancellation at \(c^2\).

For a candidate finite relation matrix, retain (22) as actual output and append its first and secondary records. The records at the selected normalization are the actual quantities

\[
\boxed{
\sigma_1=c^2(\mathcal P+\mathcal O),\qquad
\sigma_2=c^2\Psi,\qquad
\sigma_{\mathrm{tot}}=\sigma_1+2\sigma_2.}
\tag{28}
\]

They are computed from the original marks and maps, not assigned to make a relation vanish. The [augmented Bockstein construction](ramified-source-bockstein-certificate.md#retaining-the-original-source-record) therefore applies only after supplying the actual output lattice, the candidate circle columns, and their values in these same rows. A state syzygy with nonzero \(\sigma_2\) is not an allowed unrecorded correction. If an extra output clearing is required to form that matrix, it must remain in the augmented target; it cannot be cancelled merely because the scalar rows already lie in \(R\).

## Actual source row of a circle family

The source row of a proposed uniform circle column can itself be computed by a finite actual mode formula. This is useful for the augmentation in (28), and does not deform the original physical tuple. Let \(a,b\) be homogeneous tensor states of weights \(A,B\), with opposite cyclic eigenlabels when required, and let \(T_s\) be a fixed physical grade of the full tensor algebra. Set

\[
\mathcal N_{a,b}(t)=\sum_{r\ge0}t^r a_{-r-1}b.
\tag{29}
\]

For a homogeneous state, \(o\) always means its own zero mode; on an inhomogeneous family it acts componentwise. The complete actual return is

\[
\boxed{
\begin{aligned}
o(\mathcal N_{a,b}(t))|_{T_s}
={}&\sum_{j=0}^{A+s-1}
(1+t)^{-j-1}\,
b_{A+B-2-j}a_j\\
&+\sum_{u=0}^{s-A}
(1+t)^u\,
a_{-u-1}b_{A+B+u-1}.
\end{aligned}}
\tag{30}
\]

A sum with negative upper bound is empty. The first line retains all intermediate grades \(A+s-j-1\), including the grades above \(s\); the second retains the grades \(s-A-u\). No internal grade projector has been inserted.

Here is a direct proof. Apply the full iterate to \(a_{-r-1}b\), whose zero-mode index is \(A+B+r-1\). Grading truncates the two branches and gives

\[
\begin{aligned}
o(a_{-r-1}b)|_{T_s}
={}&(-1)^r\sum_{j=0}^{A+s-1}
\binom{r+j}{j}\,b_{A+B-2-j}a_j\\
&+\sum_{u=r}^{s-A}
\binom ur\,a_{-u-1}b_{A+B+u-1}.
\end{aligned}
\tag{31}
\]

The identities
\(\sum_{r\ge0}(-t)^r\binom{r+j}{j}=(1+t)^{-j-1}\) and
\(\sum_{r=0}^u\binom ur t^r=(1+t)^u\)
prove (30). This proof uses the actual two orders of the iterate and does not require either input to be primary.

For \(\alpha\in\mathbb Z_p\), put

\[
\begin{aligned}
\mathcal C_\alpha(a,b;t)
&=\operatorname{Res}_z\frac{(1+z)^\alpha}{z-t}Y(a,z)b,\\
h_r^\alpha(t)
&=\frac{(1+t)^\alpha-\sum_{j=0}^r\binom\alpha j t^j}{t^{r+1}}.
\end{aligned}
\tag{32}
\]

The scalar quotients are integral coefficient shifts. Splitting the actual nonnegative and negative modes gives the coefficient-finite state identity

\[
\mathcal C_\alpha(a,b;t)
=(1+t)^\alpha\mathcal N_{a,b}(t)
+\sum_{r=0}^{A+B-1}h_r^\alpha(t)\,a_r b.
\tag{33}
\]

Consequently its entire marked source row is computed from

\[
\boxed{
\begin{aligned}
o(\mathcal C_\alpha(a,b;t))|_{T_s}
={}&\sum_{j=0}^{A+s-1}
(1+t)^{\alpha-j-1}b_{A+B-2-j}a_j\\
&+\sum_{u=0}^{s-A}
(1+t)^{\alpha+u}a_{-u-1}b_{A+B+u-1}\\
&+\sum_{r=0}^{A+B-1}
h_r^\alpha(t)o(a_r b).
\end{aligned}}
\tag{34}
\]

For a permutation circle, \(\alpha=A-1+\ell/m\), so the powers in the first two lines are integral powers of the unit \(1+t\) times one actual fractional power. The last line is its complete finite singular Taylor row. Restriction to the invariant input grade \(U_s\) is valid for a neutral output; its intermediate cyclic eigenlabels remain in the two displayed mode words.

A prescribed starting circle index \(q_0\) is handled by the exact shift

\[
\sum_{q\ge0}t^q\mathsf B_{\alpha,q_0+q}(a,b)
=t^{-q_0}
\left(\mathcal C_\alpha(a,b;t)
-\sum_{q<q_0}t^q\mathsf B_{\alpha,q}(a,b)\right).
\tag{35}
\]

The numerator already vanishes through degree \(q_0-1\). Thus (35) introduces no scalar denominator and retains the actual finite Taylor subtraction. Equations (30) and (34) also compute any fixed original matrix or necklace mark attached after these operators; no cyclic movement of that mark is used.

For a polarized source column, substitute the two complete returns (34) into the integral map (7). For a divided-square column, use its diagonal quadratic law. Products of the fractional factors, all rational Taylor terms, and every source row are then collected together before a [joint fractional extraction](joint-fractional-source-carrier.md). This calculates the actual values of the proposed witness columns in (28); those values need not be zero. It does not assert that a product of two circles is itself an eligible physical-circle witness, or supply missing mixed source columns.

The fixed tuple (22), including its physical comparison and secondary records, can instead be appended as the constant augmentation described in that joint extraction. This keeps the original source unchanged. No shifted physical-square family is needed, and the finite weight bound \(16h\) above concerns the fixed original tuple, not all higher-index coefficients of a candidate uniform circle family.

Author verification included the full state and endpoint readback, 1,980 exact coefficient comparisons of the two branches in (30)–(34), and 33 direct exterior-matrix checks of the new vacuum-secondary formula. The check script (`tmp/check-charged-paired-source.py`, not kept in this repository) uses rational arithmetic and fixed-basis involutions; it is not a VOA-family divisibility scan. The unchanged exterior identity was used as an accepted input.

The new data are the actual divided-square output (9), the physical state map (12), the complete reflection output (21), the constant-label rows (23)–(27), and the full circle-column evaluator (34). They give a finite complete tuple and literal source rows for the next extraction without replacing the physical source by the primitive Ward contraction. The remaining task is an actual combined source relation or residue-syzygy lift at the prescribed conductor, preserving the physical-square correction, all positive partners, \(\Omega\), \(e_2\), and the raised-state and transport rows. No such universal cancellation is inferred here.
