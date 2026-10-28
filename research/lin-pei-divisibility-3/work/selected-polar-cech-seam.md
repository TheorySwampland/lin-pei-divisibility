# Marked Čech seam of the fixed polar primitive

The nonelliptic coefficients of the actual sphere primitive have a precise marked trace interface. A complete periodic cap turns their overlap into the Čech coboundary of the capped primitive; its annular boundary is exactly the retained polar residue sum. A cap with a pinned insertion instead leaves an explicit mode commutator. For the original functional-dual slot, this commutator is the difference of the primal endpoint action and literal dual precomposition. Thus the scalar ellipticity of the multiplier does not, by itself, cancel the overlap on the original marked source.

This note is a direct derivation from [the polar primitive](polar-primitive-residue.md), [its global comparison](global-mixed-polar-comparison.md), and [the finite node sewing convention](nodal-twisted-trace.md). The [entry](../ENTRY.md) was reread in full. The calculation is awaiting independent review. It does not replace the fixed selected source by a coherent cube.

## Literal sum and its Hasse witness

Put

\[
K(x,q)=\Delta_3X(x,q),\qquad
Q(x,q)=(x-1)^2K(x,q),\qquad
F(x_1,x_2)=\frac{Q(x_2,q)}{x_1-x_2}.
\tag{1}
\]

For the same original labels \(u\in S_1\), \(\varphi\in S_1^\vee\), and \(r=\varphi(u)\), the literal sum is

\[
\boxed{
\Phi_\Sigma
=-F(T\omega\otimes u+\omega\otimes Tu)\otimes\varphi\otimes\mathbf1
-2K\,u\otimes\omega\otimes\varphi\otimes\mathbf1
-rQ\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
}
\tag{2}
\]

The coefficient \(K\), or \(Q\), in the final two terms is evaluated at \(x_2\). This is an ordered raw two-current source. No interchange of the two points is made in (2).

Let \(W_H\) denote the sum of the two actual first-translation relation generators with underlying ordered tensor \(\omega\otimes u\) and coefficient \(F\). Its relation differential is

\[
\begin{aligned}
d_HW_H
&=F(T\omega\otimes u+\omega\otimes Tu)
 +(\partial_{x_1}+\partial_{x_2})F\,\omega\otimes u\\
&=F(T\omega\otimes u+\omega\otimes Tu)
 +\frac{Q'(x_2)}{x_1-x_2}\,\omega\otimes u.
\end{aligned}
\tag{3}
\]

Here \(Q'=\partial_{x_2}Q\), including the derivative of \(K\). Therefore

\[
\boxed{
\Phi_\Sigma=\Psi_\Sigma-d_HW_H,\qquad
\Psi_\Sigma=
\frac{Q'(x_2)}{x_1-x_2}\,\omega\otimes u\otimes\varphi\otimes\mathbf1
-2K\,u\otimes\omega\otimes\varphi\otimes\mathbf1
-rQ\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
}
\tag{4}
\]

In particular, \(\delta_{\check C}\Phi_\Sigma=\delta_{\check C}\Psi_\Sigma-d_H\delta_{\check C}W_H\). The overlap of the Hasse witness remains in the total source. Formula (4) is not an equality of raw ordered tensors after deleting that witness.

The two descendants satisfy

\[
L_{-3}u+L_{-2}Tu=T(L_{-2}u).
\tag{5}
\]

Thus the sum of the diagonal faces is exactly \(-\mathsf J(L_{-2}u;Q';\varphi;\mathbf1)\). The Cauchy-square polar faces cancel in this literal equal-label sum. The remaining extra-pole face at an actual polar point \(p\) is

\[
\boxed{
\operatorname{Ins}_p\!\left(\omega;\frac{Q'(w)}{z-w};u\right)
-2\operatorname{Ins}_p(u;K(w);\omega)
-r\operatorname{Ins}_p(\omega;Q(w);\omega).
}
\tag{6}
\]

The exact local state and differential frames in the cited polar calculation are understood in (6), including the separated \(1/27\) caps and the original dual. Distinct selected coefficients or labels are summed term by term using (2); the cancellation in (3) and (6) applies only where the original sum actually has these equal coefficients and labels.

## Trace interface to be evaluated

The remaining sections give a finite formula for the full overlap, including the original endpoint and coordinate action. The key identity is the actual cyclic trace relation with a pinned mark, rather than an assertion that the multiplier makes the primitive elliptic.

## Original node tensor identity

Write \(c_s=\sum_\alpha e_{s,\alpha}\otimes\varphi_{s,\alpha}\) for the original coevaluation in \(S_s\otimes S_s^\vee\), and

\[
\Delta_N=\sum_{s=0}^Nq^s c_s.
\tag{7}
\]

For an actual homogeneous mode word \(A:S_s\to S_{s+d}\), set \(d_+=\max(d,0)\) and \(d_-=\max(-d,0)\). The canonical tensor identity gives

\[
q^{d_+}(A\otimes1)\Delta_N
-q^{d_-}(1\otimes A^{\mathsf t})\Delta_N=0
\pmod{q^{N+1}}.
\tag{8}
\]

The transpose is the literal ordinary-dual action. No invariant Gram inverse is used in (7) or (8).

For a retained grade-preserving mark \(B_s\), keep the actual inserted tensor

\[
\Gamma_N(B)=\sum_{s=0}^Nq^s(B_s\otimes1)c_s.
\tag{9}
\]

Its output coefficient module is the original one. In particular, when \(B\) is a physical-dual insertion, (9) is not asserted to lie in the primal tensor lattice. Direct reindexing of (8) proves the finite marked identity

\[
\boxed{
\begin{aligned}
&q^{d_+}(A\otimes1)\Gamma_N(B)
-q^{d_-}(1\otimes A^{\mathsf t})\Gamma_N(B)\\
&\quad=q^{d_+}\sum_{s=0}^Nq^s
\bigl((AB_s-B_{s+d}A)\otimes1\bigr)c_s
\pmod{q^{N+1}}.
\end{aligned}}
\tag{10}
\]

The omitted end terms have displayed order greater than \(N\). Intermediate state grades are not truncated before the mode word is composed. Formula (10) is an identity on the original marked node tensor, before a scalar trace.

For the original divided energy insertion \(E_s=sI/12\), it becomes

\[
\boxed{
q^{d_+}(A\otimes1)\Gamma_N(E)
-q^{d_-}(1\otimes A^{\mathsf t})\Gamma_N(E)
=-\frac d{12}q^{d_+}\sum_{s=0}^Nq^s(A\otimes1)c_s.
}
\tag{11}
\]

Thus a nonzero degree-changing return has an explicit finite marked seam. It is not removed by (8).

The shifted mark \(E'_s=(s-n)I/12\) has exactly the same right side in (11). Nevertheless,

\[
\boxed{
\Gamma_N(E')-\Gamma_N(E)=-\frac n{12}\Delta_N,
\qquad
\operatorname{ev}\Gamma_N(E')-\operatorname{ev}\Gamma_N(E)
=-\frac n{12}P_N(q).
}
\tag{12}
\]

Therefore cancellation of every seam commutator cannot identify the ordinary and cylinder-normalized vacuum endpoint.

## Literal endpoint and coordinate action

A coefficient slot \(\varphi\otimes v\) can be recorded without changing its dual as the finite-rank map

\[
R_{v,\varphi}(w)=\varphi(w)v.
\tag{13}
\]

For every actual mode word \(A\),

\[
\boxed{
[A,R_{v,\varphi}]
=R_{Av,\varphi}-R_{v,\varphi\circ A}.
}
\tag{14}
\]

These are exactly the primal endpoint action and the original functional precomposition in the sphere differential. If the actual pinned mark is an ordered product, its commutator is expanded in that original order. For example,

\[
[A,ER_{v,\varphi}]
=[A,E]R_{v,\varphi}
+E R_{Av,\varphi}-E R_{v,\varphi\circ A}.
\tag{15}
\]

Equation (15) does not prescribe a new placement of the mark: it applies when this is the actual order at the chosen cut. Other orders use the ordinary product rule with their retained labels.

For a centered coordinate change whose finite-window state matrix is \(U\), the correct transport is

\[
 v\longmapsto Uv,
\qquad \varphi\longmapsto\varphi\circ U^{-1},
\qquad A\longmapsto UAU^{-1},
\qquad R_{v,\varphi}\longmapsto U R_{v,\varphi}U^{-1}.
\tag{16}
\]

Consequently (10) and (14) transport by conjugation. Replacing the ordinary inverse-transpose dual action by the same positive-coordinate state action would change these identities.

For the shift \(x=1+z\), the old infinity parameter changes by \(t\mapsto t/(1+t)\). The state matrix there is \(U_\infty=e^{-L_1}\), so the original grade-one functional becomes, on the full retained window \(F_HS\),

\[
\boxed{
\varphi_\infty^x
=\varphi\circ e^{L_1}
=\sum_{j=0}^{H-1}\varphi\circ L_1^{[j]}.
}
\tag{17}
\]

The \(j\)-th summand is supported in the original grade \(j+1\). It is an actual composed functional, not an independently chosen higher-grade dual. For example, for the original weight-one primary \(u\),

\[
\varphi_\infty^x(T^{[j]}u)=(j+1)\varphi(u).
\tag{18}
\]

Thus grade-one endpoint vanishing before the coordinate shift cannot be reused after the shift by discarding the other summands of (17). The complete pairing in (16) is coordinate-invariant; (18) is a retained component of that pairing, not a new coordinate-dependent obstruction.

At the plumbing node \(xy=q\), the actual inversion transport is

\[
\Theta_{q,x}a
=(-1)^h\sum_{j\ge0}q^{h-j}x^{j-2h}L_1^{[j]}a
\quad(a\in S_h).
\tag{19}
\]

For the four state labels occurring in (2), this is explicitly

\[
\begin{array}{c|l|l}
 a&\Theta_{q,x}a&\text{opposite action of }a_k\text{ on the ordinary dual}\\ \hline
 u&-qx^{-2}u&-u_{-k}^{\mathsf t}\\
 \omega&q^2x^{-4}\omega&\omega_{2-k}^{\mathsf t}\\
 T\omega&-q^3x^{-6}T\omega-4q^2x^{-5}\omega&-k\,\omega_{3-k}^{\mathsf t}\\
 Tu&q^2x^{-4}Tu+2qx^{-3}u&k\,u_{1-k}^{\mathsf t}.
\end{array}
\tag{20}
\]

The descendant terms in (20) are essential. In particular, the two translated currents are not transported as primary states.

All further original attachment matrices, including \(q_{\mathrm{node}}=a_{\mathrm{node}}Y\) and \(a_{\mathrm{node}}^2=-3\beta\), are applied through (16), (19), and the original differential Jacobian. Their nonunit scale factors remain in the displayed coefficient module. No unpaired physical-state factor is canceled against an unrelated dual leg.

## Exact trace interface

Use the original multiplicative node field

\[
\mathcal A(a,x)=x^hY(a,x)
=\sum_{d\in\mathbb Z}A_d(a)x^d,
\qquad A_d(a)=a_{h-1-d}.
\tag{21}
\]

Its dilation identity, valid also for the descendants in (20), is

\[
\mathcal A(a,qx)q^{L_0}=q^{L_0}\mathcal A(a,x).
\tag{22}
\]

Let \(P\) denote the actual ordered remaining operator word at the chosen seam. It may contain the other current, all further original insertions, physical-dual maps, and the other sewing factors \(q^{L_0}\). Let \(B\) be the pinned insertion at that cut. Rectangular trace cyclicity gives

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}\bigl(BP\mathcal A(a,qx)q^{L_0}\bigr)
-\operatorname{Tr}\bigl(B\mathcal A(a,x)Pq^{L_0}\bigr)\\
&\qquad=\operatorname{Tr}\bigl([\mathcal A(a,x),B]Pq^{L_0}\bigr).
\end{aligned}}
\tag{23}
\]

Indeed, the first trace is \(\operatorname{Tr}(BPq^{L_0}\mathcal A(a,x))=\operatorname{Tr}(\mathcal A(a,x)BPq^{L_0})\). No state permutation or averaging is hidden in (23). The change of cut is the displayed cyclic-bar face. When it is compared with a different point order, that comparison retains the original point-permutation bar.

Formula (23) has an entirely finite meaning. Expand every retained coefficient and field mode, impose the closed-return grade condition, and compose each word on its full intermediate grade before the \(q\)-cutoff. For \(A:S_s\to S_r\), \(P:S_r\to S_s\), and \(M=\max(r,s)\), its energy-mark component is

\[
\boxed{
q^{M-s}\,q^s\operatorname{Tr}_{S_s}(E_sPA)
-q^{M-r}\,q^r\operatorname{Tr}_{S_r}(E_rAP)
=\frac{s-r}{12}q^M\operatorname{Tr}_{S_s}(PA).
}
\tag{24}
\]

This is the scalar image of (11). All powers in (24) are nonnegative. The source maps are the actual mode-category compositions, rather than a replacement of those maps by their traces.

More generally, the right side of (24) is

\[
q^M\operatorname{Tr}_{S_s}\bigl(P(AB_s-B_rA)\bigr).
\tag{25}
\]

The other original propagator weights and scalar coefficients multiply (24) or (25) unchanged. Thus, in a threefold selected cell, the original factor \(q^{r+s+t-3n}\) remains; it is not replaced by the weight of a single critical trace.

The geometric endpoint part of (23) is (14), with the full opposite action (20) and the transported original functional (17). The compatibility of two moving-current seams is the actual commutator identity

\[
[A,[C,B]]-[C,[A,B]]=[[A,C],B].
\tag{26}
\]

The last term is the original collision/OPE face. Hence the two seam operations commute in the full residue-and-Čech total source with its collision face retained. This does not assert that independently permuted scalar caps have the same point action.

## Complete endpoint of the literal sum

For clarity, the sum of the five-row sphere differentials can also be written without two separate primitive correction symbols. This formula is in the original additive parameter \(z=x-1\), before applying the simultaneous transports (16)–(20). Write \(\chi=\varphi\circ u_0\), and define

\[
\begin{aligned}
U_j(H;u)&=\sum_\ell H_\ell^0u_{\ell+j}\mathbf1,\\
V_j(H;u)&=\sum_\ell H_\ell^\infty\,\varphi\circ u_{\ell-j-1},\\
\Omega^0(H)&=\sum_\ell H_\ell^0\omega_\ell\mathbf1,\\
\Omega^\infty(H;\psi)&=\sum_\ell H_\ell^\infty\psi\circ\omega_\ell.
\end{aligned}
\tag{27}
\]

The superscripts refer to the separate original Laurent expansions, not to a common formal series. With \(\mathsf J(a;f;\psi;v)=f(z)a\otimes\psi\otimes v\), the original endpoint correction to the sum is exactly

\[
\boxed{
\begin{aligned}
\mathcal R_\Sigma^{0,\infty}
={}&\sum_{j\ge0}\mathsf J(\omega;z^{-j-1};\varphi;U_j(Q';u))
+\sum_{j\ge0}\mathsf J(\omega;z^j;V_j(Q';u);\mathbf1)\\
&-2\mathsf J(\omega;K;\chi;\mathbf1)\\
&-2\mathsf J(u;1;\varphi;\Omega^0(K))
+2\mathsf J(u;1;\Omega^\infty(K;\varphi);\mathbf1)\\
&-r\mathsf J(\omega;Q';\varphi_0;\mathbf1)\\
&-r\mathsf J(\omega;1;\varphi_0;\Omega^0(Q))
+r\mathsf J(\omega;1;\Omega^\infty(Q;\varphi_0);\mathbf1).
\end{aligned}}
\tag{28}
\]

For example,

\[
U_j(Q;Tu)=-U_j(Q';u)-jU_{j-1}(Q;u),
\qquad
\widetilde V_j(Q;u)=V_j(Q';u)-(j+1)V_{j+1}(Q;u),
\tag{29}
\]

with the first second term zero when \(j=0\). Substitution in the two separate corrections makes their Cauchy-square rows cancel and gives (28). Equivalently, (28) is the direct five-row differential of (4). Together with (6),

\[
\boxed{
d\Phi_\Sigma
=-\mathsf J(L_{-2}u;Q';\varphi;\mathbf1)
+\mathcal R_\Sigma^{0,\infty}
+\sum_p\mathcal R_{\Sigma,p}^{\mathrm{new}}.
}
\tag{30}
\]

Every term is a specified finite original mode or functional operation. The full finite coefficient formula for \(K\) in the preceding polar note supplies the coefficients in (27); no scalar-jet replacement is made here.

## Actual coefficient in the seam

To display the differential frame explicitly, a raw two-current cell
\(f(x_1,x_2)Y(a,x_1)Y(b,x_2)\,dx_1dx_2\), with weights \((h_1,h_2)\), is

\[
\widehat f\,\mathcal A(a,x_1)\mathcal A(b,x_2)\,\eta_1\eta_2,
\qquad
\widehat f=x_1^{1-h_1}x_2^{1-h_2}f,
\quad\eta_i=d\log x_i.
\tag{31}
\]

This identity is a change of current trivialization. Arbitrary nonlinear changes still use the full matrices (16) and (19); (31) does not assume that a descendant is primary.

In the invariant differential trivialization, let \(\tau_i\) replace \(x_i\) by \(qx_i\), and carry the state and opposite endpoint as in (20)–(23). The four coefficient rows of the literal sum are

\[
\begin{array}{c|c|c|c|c}
\lambda&(a,b)&\epsilon_\lambda&\psi_\lambda&\widehat f_\lambda\\ \hline
1&(T\omega,u)&-1&\varphi&x_1^{-2}F\\
2&(\omega,Tu)&-1&\varphi&(x_1x_2)^{-1}F\\
3&(u,\omega)&-2&\varphi&x_2^{-1}K\\
4&(\omega,\omega)&-r&\varphi_0&(x_1x_2)^{-1}Q.
\end{array}
\tag{32}
\]

The complete transformed coefficients, with \(K=K(x_2,q)\), are

\[
\begin{array}{c|c|c}
\lambda&\tau_1\widehat f_\lambda&\tau_2\widehat f_\lambda\\ \hline
1&\displaystyle\frac{q^{-2}Q(x_2)}{x_1^2(qx_1-x_2)}
&\displaystyle\frac{(qx_2-1)^2K}{x_1^2(x_1-qx_2)}\\[6pt]
2&\displaystyle\frac{q^{-1}Q(x_2)}{x_1x_2(qx_1-x_2)}
&\displaystyle\frac{q^{-1}(qx_2-1)^2K}{x_1x_2(x_1-qx_2)}\\[6pt]
3&\displaystyle\frac K{x_2}
&\displaystyle\frac{q^{-1}K}{x_2}\\[6pt]
4&\displaystyle\frac{q^{-1}Q(x_2)}{x_1x_2}
&\displaystyle\frac{q^{-1}(qx_2-1)^2K}{x_1x_2}.
\end{array}
\tag{33}
\]

These are the actual \(Q\) and \(F\) from (1), including their current-density factors. In particular, neither replacing \(Q\) by an elliptic lift nor dropping the density factors gives this overlap.

The negative powers of \(q\) in this punctured-overlap notation are not evaluated by inverting \(q\) in \(R[q]/(q^{N+1})\). Each corresponding mode row is implemented by the finite nonnegative-power source identity (10), or its paired source (8), and the weighted cut (24). In a filtered selected source the original cylinder shift is retained before the jet quotient. Thus (33) is a compact coordinate presentation of the overlap, not a localization that discards the node-supported source.

For the Hasse-reduced representative (4), its first coefficient is

\[
\widehat f_H=\frac{Q'(x_2)}{x_1(x_1-x_2)}.
\tag{34}
\]

Its two overlaps are obtained by the same rule, with

\[
Q'(qx)=2(qx-1)K(x)+q^{-1}(qx-1)^2K'(x).
\tag{35}
\]

The overlaps of the exact Hasse witness in (3) are retained alongside (34). In particular, the \(Q'\) row is not made elliptic by differentiating only the scalar kernel.

## Annular residue identity with the pinned mark

Fix one specified seam and put the crossing current last on its inner boundary, using the actual cut-changing bar. For each row \(\lambda\), let

\[
G_\lambda
=\operatorname{Tr}\bigl(B_\lambda\mathcal A(a_i,x_i)P_{\lambda,i}q^{L_0}\bigr),
\qquad
W_{\lambda,i}
=\operatorname{Tr}\bigl([\mathcal A(a_i,x_i),B_\lambda]P_{\lambda,i}q^{L_0}\bigr).
\tag{36}
\]

The other current, original endpoint maps, other propagators and all remaining selected labels occur in \(P_{\lambda,i}\) and \(B_\lambda\) at their original places. The inner-boundary trace transported to the outer coordinate is \(G_\lambda+W_{\lambda,i}\), by (23).

Choose the annular boundary orientation “outer minus inner.” Let \(\mathsf P_i(\widehat fG)\) be the sum of the actual polar residues between those two boundaries, including every marked, torsion, and moving collision pole met by this deformation. The coefficientwise rational residue theorem gives the finite identity

\[
\boxed{
\operatorname{CT}_{x_i}
\left((\tau_i\widehat f-\widehat f)G
 +(\tau_i\widehat f)W_i\right)
=-\mathsf P_i(\widehat fG).
}
\tag{37}
\]

Here constant term means the specified Laurent-region seam integral against \(d\log x_i\); the remaining variable is retained until its own residue is taken. Equation (37) follows directly by subtracting the inner contour from the outer one. At a fixed selected \(q\)-order and pole bound, it is a finite formal residue calculation. Analytic integration and an infinite trace interchange are unnecessary.

Applying (37) successively in both variables includes the diagonal collision face. At their corner, (26) is exactly the required OPE compatibility. Thus (37), with (20) and (28), gives a trace/interface identity for the full two-current primitive, rather than a scalar overlap identity detached from its source.

Define the explicit missed marked row by

\[
\boxed{
\mathsf W_{\Sigma,i}
=\sum_{\lambda=1}^4\epsilon_\lambda
\operatorname{CT}_{x_i}
\left((\tau_i\widehat f_\lambda)
\operatorname{Tr}\bigl([\mathcal A(a_i,x_i),B_\lambda]
P_{\lambda,i}q^{L_0}\bigr)\right).
}
\tag{38}
\]

Every coefficient of (38) is fixed by (32)–(33). Every operator is a mode in (21), its full adjoint (20), or the endpoint precomposition (14). Expanding \(\tau_i\widehat f_\lambda=\sum c_{\nu,k}q^\nu x_i^k\) replaces that row by the finite sum

\[
\sum_{\lambda,\nu,k}\epsilon_\lambda c_{\nu,k}q^\nu
\operatorname{Tr}\bigl([A_{-k}(a_i),B_\lambda]
P_{\lambda,i}q^{L_0}\bigr),
\tag{39}
\]

with the other variable and its exact coefficients retained. Only the actual closed returns survive the trace. For the energy mark their summands are \(k/12\) times the corresponding unmarked closed return; for a functional-dual endpoint they are precisely (14). Equations (38)–(39) do not replace these values by ranks.

Let \(\mathsf S_{\mathrm{coeff},i}\) denote the overlap obtained from the coefficient difference alone, and let \(\mathsf P_{\Sigma,i}\) carry the same four source signs as (2). The exact applied identity is

\[
\boxed{
\mathsf S_{\mathrm{coeff},i}(\Phi_\Sigma)
+\mathsf P_{\Sigma,i}(\Phi_\Sigma)
=-\mathsf W_{\Sigma,i}.
}
\tag{40}
\]

Adding the actual marked Ward/interface row (38) makes the left side zero. Omitting it is legitimate only when the specified complete cap is already periodic, or when its complete original sum has been shown to annihilate (38).

## Complete closed-return cancellation

The individual contacts in (11), (24), and (39) do cancel on a complete ordinary closed mode loop when all its marked cut-changing faces occur with their actual transported common coefficient. Let

\[
A_j:S_{m_{j-1}}\longrightarrow S_{m_j},
\qquad d_j=m_j-m_{j-1},
\qquad m_\ell=m_0.
\tag{41}
\]

Rectangular trace cyclicity identifies the trace of each cyclically cut word with the same original trace \(t\). After bringing the full coefficient and every sewing factor to the same absolute filtration, the sum of the oriented energy-mark defects is exactly

\[
\boxed{
-\frac1{12}\sum_{j=1}^{\ell}d_j\,t
=-\frac{m_\ell-m_0}{12}\,t=0.
}
\tag{42}
\]

The full original scalar coefficient and common \(q\)-power multiply all sides of (42). This is an actual cancellation of closed-return terms, without replacing \(t\) by a rank. Equivalently, the sum of the conjugated commutators is \([A_\ell\cdots A_1,E]\), which is zero because the complete word has degree zero. The same statement holds for \(E'=(L_0-n)/12\).

A word with an unpaired functional endpoint is not automatically such a loop. Its missing term is explicitly (14). Likewise, distinct labelled summands of the fixed selected source cannot be grouped into (42) unless its actual cut-changing bar supplies that grouping. In particular, a point permutation is not substituted for the original sheet action.

There is a useful exact bookkeeping formula when the successive scalar coefficients are written in different chart frames. Let \(f_j\) be the completely transported coefficient at cut \(j\). Then

\[
\begin{aligned}
\frac{f_{j-1}m_{j-1}-f_jm_j}{12}\,t
&=-\frac{f_jd_j}{12}\,t
-\frac{(f_j-f_{j-1})m_{j-1}}{12}\,t,\\
\sum_j\frac{f_{j-1}m_{j-1}-f_jm_j}{12}\,t
&=\frac{(f_0-f_\ell)m_0}{12}\,t.
\end{aligned}
\tag{43}
\]

Thus the weighted cut commutators and the coefficient Čech difference must be transported together. If the complete capped block is periodic, \(f_\ell=f_0\) and (43) is zero. For the nonelliptic primitive, its remaining coefficient difference is precisely the overlap balanced by the polar side of (37). It is not an additional unexplained contact.

The coefficient contribution also has to be retained when an absolute-energy connection is used. On a weighted path with maximum grade \(M\), the actual connection is \(\mathcal E=q\partial_q+M\). Hence

\[
\boxed{
\mathcal E(q^\nu[\text{path}])
=(\nu+M)q^\nu[\text{path}],
\qquad
q\partial_q\bigl(q^{\nu+M}t\bigr)
=(\nu+M)q^{\nu+M}t.
}
\tag{44}
\]

The contribution \(\nu q^\nu\) is the derivative of the actual kernel coefficient. It cannot be omitted when using a Ward derivative to compare a state energy mark with the differentiated full block. On the original threefold selected term this same product rule reads

\[
(q\partial_q-3n)\bigl(q^{\nu+r+s+t}t\bigr)
=(\nu+r+s+t-3n)q^{\nu+r+s+t}t.
\tag{45}
\]

Equation (45) is the derivative of the full cylinder-weighted term. It is not an identification with the original one-leg mark \(r/12\); the other state energies, the kernel degree, and the vacuum normalization remain explicit. The selected constant condition is still \(\nu+r+s+t=3n\), applied after the full word and coefficient are formed.

The same bookkeeping shows why (42) does not settle the vacuum value. Both \(E\) and \(E'\) have the same cut commutators, but their complete coefficient-overlap and polar rows differ by the vacuum multiple in (12). In particular, the original creator coefficient \(D^3\) and the cyclic contraction \(D\) retain their difference \(D^3-D\). A cancellation of moving marks does not replace either original vacuum coefficient.

## Consequence for the fixed selected source

For the ordinary sewn sector, the complete periodic full-cap block has an actual canceling seam: (37) cancels the nonelliptic coefficient overlap against its complete polar boundary, and (42) cancels all energy-mark closed-return interfaces supplied by the full original cut bar. This conclusion includes the two separate primitive rows in (2), their literal sum (4), every original endpoint in (28), and their full coordinate transport (17)–(20). No extra ordinary scalar seam anomaly remains once those hypotheses hold.

For an incomplete cap, or for a cut whose endpoint is still unpaired in the specified source, the exact remaining interface is (38)–(40). Its energy component is the finite closed-return trace (24), and its original functional-dual component is (14), with the higher dual grades (17) retained. These are explicit finite mode operations; they are not assertions that the entire selected sum is nonzero.

The derivation supplies a direct reduction of the selected overlap to the original marked and polar source. It does not supply a new relation identifying the ordinary mark with its cylinder shift, changing the creator vacuum coefficient, or annihilating an unpaired physical-dual insertion. The original nonunit \(\alpha^3\), separated \(1/27\) caps, and attachment scales remain in every coefficient.

Finally, (8)–(45) act on the ordinary sewn tensor and its specified finite residue observations. They do not identify that tensor with the independent nonflat cubic node-comparison fiber, and do not kill its shifted jet-residue maps. A conclusion for the complete selected cycle still needs its literal point-bar and nonflat-node maps to land in the periodic full-cap combination just described, or an evaluation of their remaining explicitly labelled rows. No universal Lin–Pei vanishing is inferred from the seam cancellation alone.

## Direct finite Čech formula without punctured parameter inversion

There is a useful version of the calculation that never uses the symbols \(q^{-1}\) in (33). Keep the two original formal node overlaps separately. After the complete coordinate and adjoint expansion (17)–(20), write a retained mode component of their residue actions as

\[
\kappa_d^+(q)(A_d\otimes1)
-\kappa_d^-(q)(1\otimes A_d^{\mathsf t}).
\tag{46}
\]

The coefficients are the actual two branch Laurent coefficients. In the scalar invariant frame, the positive-branch coefficient is the coefficient of \(x^{-d}\); the opposite-branch coefficient is the coefficient of \(y^d\), with the full opposite state action included before it is expressed as \(A_d^{\mathsf t}\). For the present primitive these coefficients are obtained directly from the four rational rows (32), using their separate zero and infinity expansions. Additional lower-state terms are exactly those in (20). This does not assume that the branch pair is a matched global node section.

On the original inserted tensor, (46) is precisely

\[
\boxed{
\sum_{\substack{s\ge0\\s+d\ge0}}
\left(
q^s\kappa_d^+\,A_dB_s
-q^{s+d}\kappa_d^-\,B_{s+d}A_d
\right)\otimes1\;c_s
\pmod{q^{N+1}}.
}
\tag{47}
\]

A term is retained whenever either displayed \(q\)-order can contribute. In particular, one does not impose both \(s\le N\) and \(s+d\le N\) before forming the difference. At a fixed selected coefficient, pole bound, and source word, (47) is finite, with each displayed exponent nonnegative. It is valid on the original finite node ring.

The exact separation into coefficient mismatch and marked return is

\[
\boxed{
\begin{aligned}
(47)=\sum_{s}\bigl[&
(q^s\kappa_d^+-q^{s+d}\kappa_d^-),A_dB_s\\
&+q^{s+d}\kappa_d^-
(A_dB_s-B_{s+d}A_d)
\bigr]\otimes1\;c_s.
\end{aligned}}
\tag{48}
\]

For the genuine matched monomial \(x^iy^j\), one has

\[
d=j-i,\qquad
\kappa_d^+=q^j,\qquad
\kappa_d^-=q^i,
\]

so the first line of (48) vanishes identically and its second line is (10). For the nonelliptic \(Q\) and \(F\), the first line must instead be kept. It is the actual finite Čech coefficient mismatch whose capped image is the first term of (37); the second line is the marked Ward term in that formula.

Equations (46)–(48) are therefore the original finite-node interpretation of the punctured-annulus presentation, including when the polar coefficient itself does not extend to a matched node section. They prevent the invalid shortcut of applying the paired cancellation (8) directly to an unmatched branch pair. The complete residue identity (37), rather than scalar ellipticity of \(K\), is what cancels that first line in a periodic full-cap combination.

## Explicit dual-grade endpoint contact

For the four crossing-current labels, all mode operators in (47) are particularly simple:

\[
\boxed{
A_d(u)=u_{-d},\qquad
A_d(\omega)=L_{-d},\qquad
A_d(T\omega)=(d-2)L_{-d},\qquad
A_d(Tu)=(d-1)u_{-d}.
}
\tag{49}
\]

Their complete opposite actions remain (20). Substitution of (49) and the four signs in (32) makes (47) a finite sum of the original \(u\)- and Virasoro-mode matrices, with no unspecified state transport.

There is an exact grade contact that identifies what an unpaired functional endpoint is missing. Let \(v\in S_s\), let the literal functional \(\psi\) be supported on \(S_t\), and let the retained word \(P:S_s\to S_t\) include every other original operator on that path. Then \(R_{v,\psi}\) has degree \(s-t\), and

\[
\operatorname{Tr}_{S_t}(PR_{v,\psi})
=\operatorname{Tr}_{S_s}(R_{v,\psi}P)
=\psi(Pv).
\tag{50}
\]

The sum of the energy-mark cut defects over the current edges of \(P\), transported to the same coefficient and absolute sewing weight, is

\[
\boxed{
-\frac{t-s}{12}\,\psi(Pv).
}
\tag{51}
\]

The cut across the original endpoint map contributes

\[
\boxed{
-\frac{s-t}{12}\,\psi(Pv)
=\frac{t-s}{12}\,\psi(Pv).
}
\tag{52}
\]

Equations (51) and (52) cancel on the complete closed path. If that endpoint cut is absent from the given source, (51) is the exact remaining dual-grade contact. A scalar cyclic trace that closes this path without recording (52) would change the original marked source.

In the first three rows of the primitive (32), \(v=\mathbf1\) and the unshifted original functional has \(t=1\). Its current-only contact is therefore

\[
-\frac1{12}\,\varphi(P\mathbf1),
\tag{53}
\]

with each row's actual sign, coefficient, and sewing weight. After the coordinate transport (17), put

\[
\varphi_j=\varphi\circ L_1^{[j]},\qquad t=j+1.
\]

The complete finite endpoint completion is consequently the explicit sum

\[
\boxed{
\sum_{\lambda=1}^{3}\epsilon_\lambda
\sum_{j=0}^{H-1}\frac{j+1}{12}\,
\mathsf{Sel}\left(
 f_{\lambda,j}^{\mathrm{full}}\,
 \varphi\bigl(L_1^{[j]}P_{\lambda,j}\mathbf1\bigr)
\right).
}
\tag{54}
\]

Here \(P_{\lambda,j}\) is the actual composed original word with output grade \(j+1\), and \(f_{\lambda,j}^{\mathrm{full}}\) is its unchanged coefficient after (31)–(33), including all three original propagator weights, node frames, and any original holomorphic coefficient. The operation \(\mathsf{Sel}\) is the original selected coefficient; for the threefold cell it retains exactly \(q^{\nu+r+s+t-3n}\) with \(\nu+r+s+t=3n\). This notation specifies which already given coefficients to extract; it does not introduce a freely chosen scalar cap.

The negative of (54) is the current-only residue (51). The fourth row has \(\varphi_0\) and vacuum input, so its endpoint grade difference is zero; its other stress, polar, and coefficient-mismatch rows remain. Formula (54) is a concrete source-level description of the higher-dual contact left by an unpaired endpoint. It is not a claim that this complete labelled sum is nonzero, and it is not a replacement for its endpoint face when that face is supplied by the actual selected cycle.
