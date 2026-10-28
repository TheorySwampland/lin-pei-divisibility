# The first nodal trace contraction

Twelfth-batch research, 2026-10-28. The first weight-two block has an exact partial contraction in the original mixed coefficient module. On the local-unit-\(n\) branch, it is the rank-one stress projector. Its original scalar is not represented by any integral primal transition element, even when that scalar happens to be integral. The actual mixed coefficient kernel and its Bockstein remain visible before a geometric jet comparison.

This is an obstruction to replacing the original propagator by a primal transition element after taking only the prescribed traces. It does not exclude a scalar evaluator on the full universal nodal source which uses additional current relations. New derivations await independent review; no scalar smoothing evaluator or divisibility theorem is asserted.

## Original coefficient

Use the accepted refined integral seed \(S\) over a characteristic-zero DVR \(R\), with fraction field \(K\), original normalized invariant form \(B\), and central charge \(24n\). Write

\[
M=S_2,\qquad Q_2=M^\#,\qquad
P=S_n,\qquad D=\operatorname{rank}_R P,\qquad
e=\frac\omega{12},\qquad \tau_n=De.
\]

The complete original map \(\Phi_n:\operatorname{End}_R(P)\to Q_2\) satisfies

\[
B(\Phi_n(X),a)=\operatorname{Tr}_P(Xo(a)),\qquad
\Phi_n(I_P)=\tau_n.
\]

All divided opposite-coordinate corrections are included in this map. The actual two critical coefficients select

\[
B(\tau_n,\tau_n)=\frac{nD^2}{12}.
\]

The original scalar evaluator is the torus trace on \(S\), including its raw vacuum character; it is not the graded character of a cofinite quotient.

## Transition and mixed coefficient

For \(a\in M\), let \(C_a\mathbf1=a\) and let \(A_a=B(a,-):M\to R\mathbf1\) be its complete original opposite-mode annihilator. Then

\[
A_bC_a=B(b,a),\qquad C_aA_b(x)=aB(b,x).
\]

The physical image of

\[
\mathcal A_2=A_{2,0}(S)\otimes_{A_0(S)}A_{0,2}(S)
\]

is \(M\otimes_R B(M,-)\subset\operatorname{End}_R(M)\). After residue-field reduction, every such operator kills the original Gram radical, including the retained stress state. This excludes a strong identity, but not every scalar trace replacement.

The integral mixed propagator belongs instead to \(M\otimes_R Q_2\). Its relative coefficient class is retained by

\[
[M\otimes M\longrightarrow M\otimes Q_2].
\]

The physical-image assertion follows from the original adjoint argument in [modular-mode-transition.md](modular-mode-transition.md). It does not identify \(\mathcal A_2\) with its image, and no identity in a trace quotient is declared to lift to \(\mathcal A_2\).

## Exact stress splitting

For the remainder of the calculation suppose \(n\in R^\times\). This includes the active ternary branch. The accepted refined seed has \(e\in Q_2\), and

\[
B(e,\omega)=n\in R^\times.
\]

Define

\[
M_\perp=\ker B(e,-)|_M,
\qquad h=\frac e n=\frac\omega{12n}.
\]

Then the following are actual integral orthogonal decompositions:

\[
\boxed{
M=R\omega\oplus M_\perp,
\qquad
Q_2=Rh\oplus M_\perp^\#.
}
\tag{1}
\]

Indeed, the first projection is \(a\mapsto B(e,a)\omega/n\). Orthogonality follows from \(\omega=12e\), and \(B(h,\omega)=1\) determines the dual decomposition. No perfect form on \(M_\perp\) is required.

Under the original identification \(M\otimes_RQ_2=\operatorname{End}_R(M)\), put

\[
\boxed{
p_\omega=\omega\otimes h,
\qquad
p_\omega(a)=\frac{B(e,a)}n\omega.
}
\tag{2}
\]

This is an integral endomorphism and an actual mixed coefficient tensor. It satisfies

\[
p_\omega^2=p_\omega,
\qquad p_\omega\omega=\omega,
\qquad p_\omega M_\perp=0,
\qquad \operatorname{Tr}_M p_\omega=1.
\tag{3}
\]

Its rectangular realization is literal:

\[
C_\omega=L_{-2}|_{S_0},\qquad
A_\omega=L_2|_M,\qquad
A_h=\frac{L_2}{12n}\Big|_M,
\]

\[
A_\omega C_\omega=12n\,I_{S_0},
\qquad A_h C_\omega=I_{S_0},
\qquad C_\omega A_h=p_\omega.
\tag{4}
\]

The last annihilator is integral as the original functional-dual coefficient \(h\in Q_2\). It is not asserted to be an original primal mode in \(A_{0,2}(S)\). Adjoining it as a primal transition generator would change the coefficient source.

## A genuine partial coevaluation

Let

\[
\Omega_2=\sum_i v_i\otimes v^i\in M\otimes_RQ_2
\]

be the original mixed coevaluation. The original critical one-point coefficient is

\[
\alpha_n(a)=\operatorname{Tr}_{V_n}o(a)
=B(\tau_n,a)=D B(e,a).
\tag{5}
\]

Extend it \(K\)-linearly when the argument belongs to \(Q_2\). Equation (1) gives

\[
\alpha_n(\omega)=nD,
\qquad \alpha_n(h)=\frac D{12},
\qquad
\alpha_n(M_\perp)=\alpha_n(M_\perp^\#)=0.
\tag{6}
\]

Therefore the entire original first partial contraction is already supplied by (2):

\[
\boxed{
(\alpha_n\otimes1)\Omega_2
=(\alpha_n\otimes1)p_\omega
=De=\tau_n.
}
\tag{7}
\]

In particular,

\[
(\alpha_n\otimes\alpha_n)\Omega_2
=(\alpha_n\otimes\alpha_n)p_\omega
=\frac{nD^2}{12}.
\tag{8}
\]

This is a genuine partial coevaluation in the supplied original mixed module. It uses the complete trace identity before removing the perpendicular block. It provides no replacement for that block before the first trace has been taken.

To see this last point on every original coefficient, the complete map satisfies

\[
\boxed{
\Phi_n(X)=(\operatorname{Tr}_P X)e+\Phi_n^\perp(X),
\qquad \Phi_n^\perp(X)\in M_\perp^\#.
}
\tag{9}
\]

Pairing with \(\omega\) proves (9), since \(o(\omega)|_P=nI_P\). The full trace identity gives \(\Phi_n^\perp(I_P)=0\); it does not say that \(\Phi_n^\perp(X)=0\) for an individual creator coefficient. Thus a cut change before the complete critical trace still needs the bounded full-dual carrier and its coefficient kernel from [global-selected-cap-comparison.md](global-selected-cap-comparison.md#a-bounded-carrier-before-the-critical-trace).

## Exact primal scalar image

Let \(\mathcal J_2\) be the physical image of the primal transition block. Under the original physical-dual identification its tensors are exactly the image of \(M\otimes_RM\). From (1),

\[
\boxed{
p_\omega\mathcal J_2p_\omega=12R\,p_\omega.
}
\tag{10}
\]

For a generator \(T=C_uA_v\), the coefficient in (10) is

\[
p_\omega T p_\omega
=\frac{12}{n}B(e,u)B(e,v)p_\omega.
\]

The values \(B(e,M)\) generate \(R\), because \(B(e,\omega)=n\) is a unit. This proves both inclusions in (10).

Define the original scalar functional on the mixed coefficient module by

\[
\Lambda_n=(\alpha_n\otimes\alpha_n):M\otimes_RQ_2\longrightarrow K.
\]

Then the exact two image ideals are

\[
\boxed{
\Lambda_n(M\otimes Q_2)=\frac{nD^2}{12}R,
\qquad
\Lambda_n(\mathcal J_2)=D^2R.
}
\tag{11}
\]

The second equality also follows directly from \(\alpha_n(M)=DR\). Since \(R\) is a domain and \(D>0\), equations (8) and (11) imply

\[
\boxed{
\exists T\in\mathcal J_2:\Lambda_n(T)=\Lambda_n(\Omega_2)
\quad\Longleftrightarrow\quad
\frac n{12}\in R.
}
\tag{12}
\]

On the active branch at two or three, the right side is false. This remains false if \(D\) is divisible enough that the selected value \(nD^2/12\) itself lies in \(R\). Thus exact scalar replacement by an integral primal transition is stronger than the desired selected integrality. It cannot be used as an equivalent formulation of that target.

Equation (12) concerns an actual integral element of the universal transition block through its physical action over \(R\). Exact zero physical image over this characteristic-zero ring has zero original double-trace contraction. Reduction is different: the fractional functional (13) need not factor through the reduced physical image. The surviving stress tensor below gives an explicit counterexample to such a factorization. In particular, (12) cannot be used to delete residual universal kernels.

## Why an ordinary trace class is insufficient

For \(T\in\operatorname{End}_R(M)\), equation (1) gives

\[
\boxed{
\Lambda_n(T)=\frac{nD^2}{12}\operatorname{Tr}_M(p_\omega T).
}
\tag{13}
\]

The original selected contraction is a stress-weighted trace, not the ordinary matrix trace on the weight-two block. If \(\operatorname{rank}M>1\), choose a basis vector \(v\) of \(M_\perp\) and the two integral matrix units exchanging \(R\omega\) and \(Rv\). Their commutator is \(p_\omega-p_v\), so

\[
\operatorname{Tr}_M(p_\omega-p_v)=0,
\qquad
\Lambda_n(p_\omega-p_v)=\frac{nD^2}{12}.
\tag{14}
\]

Consequently \(\Lambda_n\) does not descend to \(\operatorname{End}_R(M)/[\operatorname{End}_R(M),\operatorname{End}_R(M)]\). These matrix units are used only to test that module trace quotient; they are not claimed to be original universal mode transitions. When \(M\) has rank one, the exact image obstruction (11) already decides the question.

There is a different, valid cyclic trace after the first critical contraction. Equation (9) gives

\[
B(\tau_n,\Phi_n(X))
=\frac{nD}{12}\operatorname{Tr}_P X.
\tag{15}
\]

This scalar does descend to the ordinary trace quotient at the critical grade. It does not lift the needed class to a primal transition. In fact, for a critical vacuum path \(X\in\mathcal J_n\), the original complete OPE map has \(\Phi_n(X)\in M\). Its stress component in (9) is \((\operatorname{Tr}X)\omega/12\); the integral splitting (1) therefore forces

\[
\boxed{\operatorname{Tr}_P(\mathcal J_n)\subset12R
\qquad(n\in R^\times).}
\tag{16}
\]

In particular, a primal vacuum path with the same ordinary trace \(D\) as \(I_P\) already requires \(D\in12R\). The trace quotient is weaker than strong unity, but the original mixed coefficient has not disappeared from its lift problem.

## The retained mixed kernel and Bockstein

The stress-stress part of the actual coefficient complex is a direct summand:

\[
\boxed{
[R(\omega\otimes\omega)
\xrightarrow{\ 12n\ }
Rp_\omega]
\subset
[M\otimes M\longrightarrow M\otimes Q_2].
}
\tag{17}
\]

Here \(\omega\otimes\omega\) maps to \(12n p_\omega\). Thus the relative class of \(p_\omega\) has exact annihilator \(12R\), independent of the conductor of \(M_\perp\). The first partial trace in (7) sends it to \(D[e]\) in the original selected coefficient module. The second original trace sends it to

\[
\frac{nD^2}{12}\bmod R.
\tag{18}
\]

Equivalently, the scalar coefficient pushout of the original Bockstein is

\[
\boxed{
0\longrightarrow Ru\longrightarrow
\frac{Ru\oplus Rz}{(12z-nD^2u)}
\longrightarrow R/12R\longrightarrow0.
}
\tag{19}
\]

This is the same normalized extension as the actual two-current source in [genus-two-separating-source.md](genus-two-separating-source.md#an-actual-two-current-source-for-the-selected-coefficient). The derivation (17) locates it inside the first rectangular block. Its external basis \(u\) is not the sphere vacuum; the two original uninserted torus coefficients send the vacuum product to \(D^2u\).

At three, put \(A=R/3R\), retaining possible ramification. The stress summand of (17) reduces to two zero-differential copies. The original coefficient sequence modulo nine has Bockstein from degree one to degree zero equal to multiplication by

\[
\frac{12n}{3}=4n\in A^\times.
\tag{20}
\]

Thus both copies are essential. On the un-tensored coefficient map \(j:M_A\to(Q_2)_A\), the stress class obeys

\[
j(\bar\omega)=0,
\qquad A_h(\bar\omega)=1,
\qquad \bar\alpha_n(\bar\omega)=nD.
\tag{21}
\]

The original dual annihilator cannot factor through \(\operatorname{im}j\), and the original critical trace factors through that image on this stress block exactly when \(D=0\) in \(A\). The perpendicular block contributes zero to \(\alpha_n\), so this is also the exact condition for that trace to annihilate the full kernel of \(j\). Deleting the coefficient kernel before taking the original trace therefore assumes the active ternary divisibility condition.

For the tensor source, the degree-one stress cycle \(\omega\otimes\omega\) has original two-primal-trace value \(n^2D^2\). This is the nonzero coefficient which a replacement by the image of the mixed Gram map would lose. It is not the graded character of the cofinite quotient.

The same distinction is present inside the universal transition block. Its actual stress element

\[
t_\omega=C_\omega\otimes A_\omega
\]

has physical image \(12n p_\omega\) over \(R\), and original double-trace value \(n^2D^2\). Modulo three its physical image is zero, while that value can be a unit. Thus

\[
\boxed{
\rho_A(\bar t_\omega)=0,
\qquad
\overline\Lambda_n(\bar t_\omega)=n^2D^2.
}
\tag{21a}
\]

Here the source is the actual base change of the original integral transition block, and \(\overline\Lambda_n\) is the reduction of its original integral functional. No identification with a further quotient's entire universal block is needed for (21a). The functional is not the reduction of an integral functional on all of \(\operatorname{End}_R(M)\), since (13) has denominator twelve. Consequently even the original scalar trace can see a residual universal kernel which the module representation forgets. A proposed scalar construction must keep this contact; the kernel is not automatically available as a zero relation or as a strong identity.

## The scalarized first rectangular equation

Let \(W\) be an accepted cofinite residual quotient over \(A=R/3R\) whose defining tail starts above weight two. Its original low states and traces are retained. Every element \(\xi_2\) of

\[
A_{2,0}(W)\otimes_{A_0(W)}A_{0,2}(W)
\]

has physical action \(T_2\) satisfying \(T_2\bar\omega=0\). Consequently the stress-creator equation with normalized vacuum block has the exact original scalar defect

\[
\boxed{
\bar\alpha_n\bigl(T_2C_\omega\mathbf1-C_\omega\mathbf1\bigr)
=-nD.
}
\tag{22}
\]

Closing the other elliptic vacuum with its original critical coefficient multiplies (22) by \(D\), and gives \(-nD^2\). Thus passing from the strong equation to this particular scalarized equation does not remove its stress obstruction on the violating ternary branch.

The mixed projector (2) does satisfy the rectangular equation, because \(p_\omega C_\omega=C_\omega\). It supplies precisely the actual partial contraction (7), together with the coefficient extension (19). It does not supply an integral scalar on that extension when (18) is nonzero.

Equations (22) and (19) concern the specified physical contraction of the universal block. They do not prove that every possible scalar Hodge evaluator must impose each rectangular identity separately. A construction on the full current source could use further boundary terms and universal kernels. Such a construction must give those terms and their original evaluator, preserve (21), and prove cancellation of the selected scalar; an ordinary trace-class identity alone does not do this.

## Two stress-supported observations

The exact image argument is not restricted to the critical coefficient. Let \(\lambda_0,\lambda_1:M\to R\) be two supplied original observations which vanish on \(M_\perp\), and write \(b_i=\lambda_i(\omega)\). Extend them to \(Q_2\) through the original generic pairing. Then

\[
\boxed{
(\lambda_0\otimes\lambda_1)(\mathcal J_2)=b_0b_1R,
\qquad
(\lambda_0\otimes\lambda_1)(p_\omega)
=\frac{b_0b_1}{12n}.
}
\tag{23}
\]

If \(b_0b_1\ne0\) and \(12\) is not a unit, no integral primal transition has the second value. The assertion still holds when the second value is integral. If the observations are coefficients of actual families of covectors, it applies to that coefficient only after the required vanishing of every perpendicular contribution has been proved. This supplies a direct interface to an actual mixed smoothing coefficient without assuming full strong identities.

## The original good-coordinate CM coefficient

The [physical separating cap calculation](separating-critical-cap-jet.md#actual-low-weight-one-point-covector) supplies precisely two such observations, in its original good marked coordinates \(q_i=-x_i/y_i\). Write

\[
\beta^2=-3,\qquad F=16^n a,
\qquad
\lambda_0=\Psi_\beta|_M,
\qquad
\lambda_1=\left.\partial_\xi\Psi_t\right|_{\xi=0,M}.
\]

Its actual current and translated-current covectors vanish, and every genuine primary of weight two vanishes to order at least \(\xi^2\). Thus both displayed observations vanish on \(M_\perp\). The source's exact stress values are

\[
b_0=4n\beta F,
\qquad b_1=n(1-6n)F.
\tag{24}
\]

On the local-unit-\(n\) branch, (23) now gives

\[
\boxed{
(\lambda_0\otimes\lambda_1)(\mathcal J_2)
=\beta F^2R,
\qquad
(\lambda_0\otimes\lambda_1)(p_\omega)
=-\frac{n(1-6n)F^2}{\beta}.
}
\tag{25}
\]

The factors \(4n^2(1-6n)\) are units at three. For \(F\ne0\), the physical value lies outside the primal image ideal, even when it lies in \(R\). This rules out an exact integral primal-transition replacement for this original good-coordinate first deformation coefficient. It does not rule out the full Hodge-gauged scalar evaluator using its other coordinate, vacuum, or determinant-line contacts. Those contacts and the actual smoothing scale are separately retained in the cited source.
