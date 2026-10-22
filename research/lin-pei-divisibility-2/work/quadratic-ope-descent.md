# Quadratic descent from the actual OPE

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full. The scope remains the full specified holomorphic VOA class, without unitarity or a perfect integral invariant form. Earlier results are retained without a new audit.

There is an actual OPE pullback of the endomorphism quadratic function through the critical higher-Zhu action. There is also an actual translation-invariant quadratic construction from weight-two zero modes. They solve different compatibility problems and do not combine automatically. The obstruction is now explicit: the translation quotient and the integral Zhu coordinate relation already conflict on the conformal vector, the quadratic trace for odd \(n\) does not descend through all matrix commutators, and replacing integral states by their canonical dual changes the sewing type.

The result below is a comparison with these precise limitations, rather than another carrier whose selected value merely equals the desired phase. No holomorphic quadratic null-homotopy or universal divisibility is proved.

## Setup

Let \(R\) be the supplied characteristic-zero DVR at two, with fraction field \(K\), and let \(M\) be its coordinate hull. Write \(B\) for the normalized invariant form and

\[
N=M^\vee=\{v\in V_K:B(v,M)\subseteq R\},\qquad
W=M_n,\quad D=\operatorname{rank}_R W,\quad E=\operatorname{End}_R(W).
\tag{1}
\]

The canonical dual is perfect as an evaluation dual; the inclusion \(j:M\to N\) defined by \(B\) need not be an isomorphism. All finite-grade traces below are ordinary matrix traces.

The [open endomorphism refinement](open-quadratic-trace.md) restricts on constant matrices to

\[
q_n:E/2E\longrightarrow \tfrac14R/R,
\qquad q_n([X])=\frac n4\operatorname{Tr}(X^2),
\qquad
\beta_n(X,Y)=\frac n2\operatorname{Tr}(XY).
\tag{2}
\]

Its raw marked class is \([I]\), and \(q_n(I)=nD/4\). Applying the factor \(n\) to the class instead gives \(q_n(nI)=n^3D/4\); for \(n\equiv2\pmod4\), \([nI]=0\) and the desired half-value can be lost. This distinction is retained throughout.

## An actual higher-Zhu pullback

Use the explicit integral module presentation \(A_n^{\mathrm{pres}}(M)\) from [higher-zhu-relative-trace.md](higher-zhu-relative-trace.md). Its relations annihilate \(M_m\) for \(m\le n\), so the actual zero modes define

\[
\rho_n:A_n^{\mathrm{pres}}(M)\longrightarrow E,
\qquad [a]\longmapsto o_n(a).
\tag{3}
\]

This needs neither associativity of the unsaturated presentation at two nor a new integral Morita equivalence. One can instead use its already constructed finite physical order. Pulling back (2) gives

\[
\boxed{\quad
Q_n^{\mathrm{Zhu}}([a])
=\frac n4\operatorname{Tr}\bigl(o_n(a)^2\bigr)
=\frac n4\,t_n(a*_n a)
\quad\text{on }A_n^{\mathrm{pres}}(M)/2,
\quad}
\tag{4}
\]

where \(t_n(a)=\operatorname{Tr}o_n(a)\). The equality follows from the integral physical identity \(o_n(a*_n b)=o_n(a)o_n(b)\). Replacing \(a\) by \(a+2b\) changes (4) by

\[
n\operatorname{Tr}\bigl(o_n(a)o_n(b)+o_n(b)^2\bigr)\in R.
\tag{5}
\]

Thus (4) is genuinely defined by the OPE, with polarization \(n\,t_n(a*_n b)/2\). It sends the vacuum class to the raw identity. If \(n\) is odd, \(\omega/n\) is an integral state with the same critical image, and even \([\omega]\) and \([\omega/n]\) have the same image modulo two. If \(n\) is even, dividing \(\omega\) by \(n\) is not justified.

Holomorphicity does not thereby supply a null-homotopy for (4). Its ordinary Zhu relation belongs to \(O_0(V_K)\), whereas the critical action factors through \(O_n\). At characteristic zero, the semisimple higher-Zhu algebra has the blocks \(\operatorname{End}_K(V_m)\), \(m\le n\), and \([\omega]\) acts on the \(m\)-block by \(m\); this is the rational higher-Zhu structure of [Dong–Li–Mason, Theorem 4.10 and §3](https://arxiv.org/pdf/q-alg/9612010).

There is an explicit integral state, with any fixed parenthesization of the higher product,

\[
p_n=\omega *_n(\omega-\mathbf1)*_n\cdots *_n
(\omega-(n-1)\mathbf1).
\tag{6}
\]

Its action is zero on every grade below \(n\) and is \(n!I\) on grade \(n\). Thus \(e_n=p_n/n!\), over \(K\), is a representative of the raw critical block identity and lies in \(O_0(V_K)\). This supplies an actual generic ordinary-Zhu primitive for a state acting as \(I\), not an integral primitive or a quadratic null-homotopy.

The denominator is structural for a polynomial projector: if an integral polynomial \(p(H)\) separates the eigenvalues \(n\) and an active older grade \(m\), then

\[
1=p(n)-p(m)\in(n-m)R.
\tag{7}
\]

Consequently every such difference must be a unit. Conversely, when all relevant differences are units, the Lagrange interpolation product is integral. An integral operator such as \(\binom{L_0}{n}\) does not by itself give an integral state representative or an integral primitive for (6).

Applying (4) after this particular denominator clearing gives \(Q_n^{\mathrm{Zhu}}(p_n)=(n!)^2nD/4\), which is zero at two for every \(n\ge2\). Thus the quadratic construction cannot recover the selected value from this cleared projector. Other integral critical projectors are not excluded.

### An integral state transition

There is a stronger actual OPE input, recorded with its direct mode proof in [critical-transition-state.md](critical-transition-state.md). For \(n\ge1\) and \(u,v\in M_n\), set

\[
\iota_n(v)=(-1)^n e^{L_1}v,\qquad
S_n(u,v)=\operatorname{Res}_z
\frac{(1+z)^{2n}}{z^{2n+1}}Y(u,z)\iota_n(v).
\tag{7a}
\]

The divided positive Möbius operators make this an integral state, including its inhomogeneous second input. Its full zero mode is zero on every grade below \(n\), and on \(M_n\) it is exactly \(u\otimes j_n(v)\), namely \(w\mapsto B(v,w)u\). There is also the literal integral relation

\[
S_n(u,v)
=C_{n-1,1}(u,\iota_n(v))
+C_{n-1,0}(u,\iota_n(v)).
\tag{7b}
\]

Thus the actual state transition kernel contains the pairing-defined rank-one algebra at both primes; this statement needs no native associativity theorem at two. If \(\mathfrak d_n=\operatorname{Ann}_R(N_n/M_n)\), its physical image contains \(\mathfrak d_nE\). Pulling (2) back along this state map gives

\[
Q_n^{\mathrm{Zhu}}(S_n(u,v))
=\frac n4B(v,u)^2.
\tag{7c}
\]

Over \(K\), contracting (7a) against the canonical dual basis gives a state acting as the raw critical identity. The specified coevaluation tensor is integral in the all-\(M\) input lattice exactly when \(j_n\) is perfect. Cancellation in its state output, or a different integral representative, is not excluded. The quadratic value and polarization of this actual transition still require (8)–(9); being in the preceding-level relation space does not make either vanish at the critical level.

## The full quadratic boundary defect

Let \(C_1\xrightarrow d C_0\) be a proposed integral OPE relation complex, and let \(\rho:C_0\to E\) be its proposed operator comparison. For a lift of a reduced cycle satisfying \(dc=a_0a\), where \(a_0\in R\setminus\{0\}\), put \(X=\rho(a)\). Replacing the identical reduced chain by \(c+a_0b\) replaces \(X\) by \(X+C_b\), where \(C_b=\rho(db)\). The change of quadratic value is exactly

\[
\boxed{\quad
\Delta_b q_n(X)
=\frac n4\operatorname{Tr}(C_b^2)
+\frac n2\operatorname{Tr}(XC_b).
\quad}
\tag{8}
\]

There are two obligations: a quadratic value on the boundary itself, and a mixed term with the state being transported. A trace-zero boundary need not satisfy either obligation. For an additive boundary image \(J\) and a module of allowed cycle images \(L\), ordinary quotient descent is equivalent to

\[
q_n(J)=0,\qquad \beta_n(L,J)=0.
\tag{9}
\]

For a commutator boundary \(C_b=[A,B]\), cyclicity of matrix trace gives the explicit form

\[
\Delta_b q_n(X)=\frac n2\left(
\operatorname{Tr}(ABAB-A^2B^2)
+\operatorname{Tr}([X,A]B)\right).
\tag{10}
\]

This includes the self-term omitted by a purely linear trace calculation. It also shows why assigning a correction depending only linearly on the boundary cannot repair a nonzero mixed term while retaining the same polarization.

There is already a linear obstruction to one proposed chain map over \(K\). A map from the ordinary Zhu relation complex to the ordinary Hochschild complex of \(\operatorname{End}_K(V_n)\), extending physical zero modes in degree zero, would send a primitive \(dp=\omega\) to a Hochschild boundary equal to \(nI\). Every such boundary has trace zero, whereas \(\operatorname{Tr}(nI)=nD\ne0\) when \(D>0\). Thus the generic Zhu primitive is not an ordinary cyclic null-homotopy of its critical physical operator. This does not exclude a comparison involving additional relative terms or the derived sewing bimodule described below.

### Exact commutator criterion

For \(D\ge2\), the function (2) descends through the entire matrix cocenter if and only if \(n\) is even.

If \(n\) is odd, take \(C=[E_{11},E_{12}]=E_{12}\). Although \(q_n(C)=0\),

\[
\beta_n(E_{21},C)=\frac n2\ne0\quad\text{in }K/R.
\tag{11}
\]

Even the self-term can fail: \([E_{12},E_{21}]=E_{11}-E_{22}\) has value \(n/2\). These are universal matrix calculations, not VOA counterexamples. They exclude automatically replacing an actual integral OPE image by the full matrix cocenter; whether those matrix units occur integrally in a specific OPE image is a separate lattice question.

For the actual order \(\Lambda\subseteq E\), the exact criterion is instead \(n\operatorname{Tr}(c^2)\in4R\) and \(n\operatorname{Tr}(ac)\in2R\) for every \(c\in[\Lambda,\Lambda]_R\) and \(a\in\Lambda\). A nonsaturated order can satisfy these conditions even when \(n\) is odd.

For even \(n\), let \(c_2(X)\) be the second coefficient of the characteristic polynomial. The integral identity

\[
\operatorname{Tr}(X^2)=(\operatorname{Tr}X)^2-2c_2(X)
\tag{12}
\]

implies

\[
q_n(X)=\frac n4(\operatorname{Tr}X)^2\pmod R.
\tag{13}
\]

Hence it factors through \(E/[E,E]\simeq R\) and its reduction modulo two. At the identity, \(n(D^2-D)/4\in R\), so the selected value is preserved. For \(n\equiv2\pmod4\), this is an actual positive cyclic descent; its remaining selected information is the parity of \(D\).

For odd \(n\), adding the universal quadratic correction \(n c_2(X)/2\) also produces (13), but changes the marked value by

\[
\frac n4D(D-1).
\tag{14}
\]

It therefore does not preserve the required quarter-phase universally. When \(D\) is even, the raw identity has zero image in the mod-two cocenter; every quadratic function on that quotient sends it to zero, whereas (2) gives a nonzero half-value when \(D\equiv2\pmod4\). No correction living only on that ordinary quotient can restore the lost value.

### A characteristic class retaining the second coordinate

There is a positive cyclic construction that retains the term discarded in (13). Put \(k=R/2R\), and let \(W_2(k)\) denote the length-two, two-typical Witt vector ring. The characteristic coordinates of a matrix are

\[
\chi_2(X)=\bigl(\operatorname{Tr}X,-c_2(X)\bigr)\pmod2
\in W_2(k).
\tag{14a}
\]

There is a canonical **unital** ring map, including for ramified \(R\),

\[
\gamma_2:W_2(k)\longrightarrow R/4R,
\qquad (a,b)\longmapsto\widetilde a^{\,2}+2\widetilde b\pmod{4R}.
\tag{14b}
\]

Changing either lift changes this expression by a multiple of four. The Witt formulas in characteristic two are
\((a,b)+(c,d)=(a+c,b+d-ac)\) and
\((a,b)(c,d)=(ac,a^2d+c^2b)\); substitution proves additivity and multiplicativity of (14b), and \(\gamma_2(1,0)=1\). It need not be an isomorphism and requires no Frobenius lift to \(R\).

Newton's identity now gives an exact factorization of the actual quadratic pullback:

\[
q_n(X)=\frac n4\gamma_2\chi_2(X),\qquad
Q_n^{\mathrm{Zhu}}(a)
=\frac n4\gamma_2\chi_2(\rho_n(a)).
\tag{14c}
\]

Here division by four means the canonical additive identification \(R/4R\to(\tfrac14R)/R\). In particular,

\[
\chi_2(I_D)=\left(D,-\binom D2\right)\pmod2,
\qquad \gamma_2\chi_2(I_D)=D\pmod4.
\tag{14d}
\]

The second coordinate retains the rank carry that ordinary mod-two trace loses. The factor \(n\) is applied after this characteristic class, so the even-\(n\) raw-identity issue is not hidden.

Unlike additive-commutator descent, product cyclicity is valid: \(\chi_2(AB)=\chi_2(BA)\). Characteristic determinants also show compatibility with direct sums and block-triangular exact sequences. The noncommutative characteristic-element construction and its cyclic/Morita properties are developed by [Dotto–Krause–Nikolaus–Patchkoria, Theorems A and B](https://arxiv.org/abs/2002.01538). Formula (14a) is available on the actual integral zero-mode image, including the transition states (7a); it is not asserted to be additive under arbitrary addition of two operators on the same module. No OPE homotopy or holomorphic cancellation of this characteristic class has been supplied. Its value is that the missing second coordinate now has a concrete characteristic target rather than being discarded by an ordinary cocenter.

## Translation and the half-adjoint construction

The actual maps \(f_{2,n}\) and \(F_{2,n}\) in [quadratic-tate-refinement.md](quadratic-tate-refinement.md#an-actual-translation-invariant-bridge) use the weight-two projection. Their additional structure can be made precise.

For \(w\in M_2\), put

\[
X_w=o_n(w),\qquad J_w=o_n(L_1w),\qquad
F_w=2X_w+J_w,\qquad H_w=F_w/2.
\tag{15}
\]

The invariant-form adjoint identity, with \(L_1M_1=0\), gives

\[
X_w^\dagger=X_w+J_w,\qquad J_w^\dagger=-J_w,
\qquad F_w=X_w+X_w^\dagger.
\tag{16}
\]

For \(v\in M_1\), \(o_n(Tv)=-v_0\) and \(L_1Tv=2v\), so \(F_{Tv}=H_{Tv}=0\). Thus \(F\) is an integral map on \(C=M_2/TM_1\), while \(H\) is a canonical rational map on the same quotient. It sends \(\omega\) to \(nI\).

The precise operator obstruction to dividing the integral bridge by two is

\[
\delta_n:C\longrightarrow E/2E,
\qquad \delta_n([w])=[J_w].
\tag{17}
\]

It is well-defined because replacing \(w\) by \(w+Tv\) changes \(J_w\) by \(2v_0\). Moreover

\[
H_w\in E\quad\Longleftrightarrow\quad\delta_n([w])=0.
\tag{18}
\]

If \(\delta_n=0\), the half-adjoint map gives a genuine integral OPE comparison \(C/2C\to E/2E\), and its pullback of (2) is translation-invariant. The sufficient integral quasiprimary splitting \(L_1M_2=2M_1\) implies this vanishing; it is not part of the coordinate-hull theorem. Perfectness of \(B\) alone would not imply it.

### The quadratic defect is weaker than the operator defect

Even without (18), there is a well-defined rational quadratic function on \(C\):

\[
q_H(w)=\frac1{16}\operatorname{Tr}(F_w^2)
=\frac14\operatorname{Tr}(X_w^2)+\frac18c_2(J_w).
\tag{19}
\]

Indeed \(\operatorname{Tr}J_w=0\), \(\operatorname{Tr}(J_w^2)=-2c_2(J_w)\), and the adjoint identities give \(\operatorname{Tr}(X_wJ_w)=-\operatorname{Tr}(J_w^2)/2\). Consequently (19) is always eighth-valued on \(M_2\). Its defect from being quarter-valued is exactly

\[
\epsilon_n([w])=c_2(J_w)\pmod{2R},
\tag{20}
\]

which is unchanged by \(w\mapsto w+Tv\). For example, the purely algebraic data \(B=I_2\), \(X=E_{12}\), \(J=E_{21}-E_{12}\) satisfy (16), but give \(q_H=1/8\). This only proves that the adjoint identities and a perfect form do not force quarter-integrality; it is not a VOA example.

Set

\[
T(w,v)=\frac12\operatorname{Tr}(F_wF_v)\in R.
\tag{21}
\]

Integrality follows from \(\operatorname{Tr}(F_wF_v)=2\operatorname{Tr}(X_wF_v)\). The function (19) descends to \(C/4C\), since changing \(w\) by \(4v\) changes it by an integer. Its further descent to \(C/2C\) has the exact obstruction

\[
q_H(w+2v)-q_H(w)=\frac{T(w,v)+T(v,v)}2\pmod R.
\tag{22}
\]

Thus global descent holds precisely when \(T(C,C)\subseteq2R\). For the externally weighted function \(nq_H\), the criterion is \(nT(C,C)\subseteq2R\), which holds automatically when \(n\) is even. This does not repair the absence of the raw state \(\omega/n\) at even \(n\).

For odd \(n\), the selected integral state \(w_*=\omega/n\) has \(F_{w_*}=2I\) and \(T(w_*,v)=\operatorname{Tr}F_v=2\operatorname{Tr}X_v\). The selected coset \(w_*+2C\), even without global descent, has a representative-independent quadratic value if and only if

\[
\epsilon_n(v)=0\quad\text{for every }v\in C.
\tag{23}
\]

When defined, \(nq_H(w_*)=nD/4\). Equations (17), (20), and (22) separate integral operator descent, quarter-valuedness, and mod-two quadratic descent; none is silently replaced by another.

### The Zhu coordinate relation cannot be discarded

The full zero-mode map (3) and the translation-invariant weight-two map are different maps. In the enlarged integral presentation, the relation

\[
s_2(\omega)=T^{(2)}\omega-3\omega
\tag{24}
\]

has zero full zero mode. However, every coefficientwise translation-invariant linear map \(\Phi\) kills \(T^{(2)}\omega\), so

\[
\Phi(s_2(\omega))=-3\Phi(\omega).
\tag{25}
\]

Since \(3\) is a unit at two, no such map can simultaneously respect (24) and send \(\omega\) to a nonzero raw identity class. In particular, the conditional integral map \(H\) above does not thereby factor through the enlarged Zhu presentation. This obstruction already uses an accepted divided-coordinate relation; it does not depend on the unresolved associativity of that presentation at two.

Equation (25) concerns an ordinary coefficientwise quotient map. A coordinate-dependent comparison with higher homotopies is not excluded. It must retain the correction between the two relation systems instead of declaring both zero.

## What the canonical dual repairs

There is a concrete mixed-lattice OPE construction reaching all of \(E\). For \(f\in N_n\), the opposite contragredient field gives the finite annihilation row

\[
q_f=(-1)^n\sum_{k\ge0}
\left(\frac{L_1^k f}{k!}\right)^{\mathrm{op}}_{2n-k-1}
:M_n\longrightarrow N_0,
\qquad q_f(v)=B(f,v)\varepsilon,
\tag{26}
\]

where \(\varepsilon=j(\mathbf1)\) generates \(N_0\). Identify \(N_0=R\varepsilon\) with \(M_0=R\mathbf1\), and then apply creation \(a_{-1}\), for \(a\in M_n\). The resulting operator is exactly

\[
v\longmapsto B(f,v)a,
\tag{27}
\]

so mixed creation and annihilation realize the canonical integral map \(M_n\otimes N_n\simeq E\). On this rank-one operator, (2) is explicitly

\[
q_n(a\otimes f)=\frac n4 B(f,a)^2.
\tag{28}
\]

The issue is the vacuum identification between the two module types. An \(M\)-module map \(r:N\to M\) extending \(\varepsilon\mapsto\mathbf1\) exists if and only if \(N=M\). After passage to \(K\), generic simplicity makes the normalized map the identity under the invariant-form identification; integrality would force \(N\subseteq M\). Thus (27) is an actual finite sequence of integral OPE operations with a grade-zero linear identification, but that identification is not automatically a module-intertwining sewing map.

There is a related involution issue. The order on which the \(B\)-adjoint is integral is

\[
\mathcal O_B=\operatorname{End}_R(M_n)\cap\operatorname{End}_R(N_n)
\subseteq\operatorname{End}_K(V_n).
\tag{29}
\]

Indeed, \(X^\dagger\) preserves \(M_n\) precisely when \(X\) preserves \(N_n\). Integral state modes belong to this order. The mixed construction (27) reaches all of \(E\), which can be larger, so it does not automatically preserve the integral involution needed for a hermitian or quadratic surgery construction.

For a state \(w\in N_2\), its opposite zero mode naturally has type \(M_n\to N_n\). It need not lie in \(E\), and the eighth-denominator bound in (19) was only asserted for \(w\in M_2\). If \(\rho\) annihilates \(N_n/M_n\), then \(\rho X_w\) and \(\rho J_w\) are integral, giving at best a denominator bound \(1/(8\rho^2)\). The corrected OPE trace state \(\kappa_n=(D/12)\omega\in N_2\) illustrates the exact issue: its zero mode is \((nD/12)I\), whose integrality is not a consequence of membership in \(N_2\).

### The discriminant is actual data

The finite torsion module

\[
\mathcal D_n=N_n/M_n,
\qquad \lambda(\bar u,\bar v)=B(u,v)\pmod R
\tag{30}
\]

has a nonsingular linking pairing. Intermediate lattices \(M_n\subseteq L\subseteq N_n\) correspond to submodules \(H=L/M_n\); integrality means \(H\subseteq H^\perp\), and self-duality means \(H=H^\perp\). Adding a perfect hyperbolic lattice leaves this discriminant unchanged. Even when an appropriate \(H\) exists, compatibility with every mode and coordinate operation is an additional requirement.

No evenness of \(B\) is assumed. If \(B\) is even, \(B(u,u)/2\) supplies its quadratic linking refinement on \(\mathcal D_n\). A canonical alternative without evenness is the discriminant of the scaled form \(2B\):

\[
\mathcal D_n^{(2)}=(\tfrac12N_n)/M_n,
\qquad \widetilde q(\bar u)=B(u,u)\pmod R.
\tag{31}
\]

Changing \(u\) by \(m\in M_n\) changes the value by \(2B(u,m)+B(m,m)\in R\), so this is well-defined. It retains the original discriminant as well as the dyadic contribution. In contrast, the unweighted refinement underlying (2) comes from the scaled perfect trace lattice \((E,2\operatorname{Tr})\). An OPE map between these lattices is not automatically a quadratic isometry or a quadratic null-cobordism.

The cotangent vertex extension makes the cost of forcing perfectness explicit. The square-zero construction \(M\ltimes N\), with \(N^2=0\), has the integral invariant form

\[
\mathcal B((a,f),(b,g))=B(a,b)+f(b)+g(a),
\qquad
\operatorname{Gram}(\mathcal B)=
\begin{pmatrix}B&I\\ I&0\end{pmatrix}.
\tag{32}
\]

The vertex extension is the zero-cocycle case of [Huang, §3, equation (3.2)](https://arxiv.org/pdf/1008.2351v2); the coordinate hull and contragredient module make its coefficients integral. Generically it is \(V_K\otimes K[\varepsilon]/(\varepsilon^2)\), and the Frobenius functional taking both \(1\) and \(\varepsilon\) to \(1\) verifies invariance of (32).

The form is perfect and \(N_n\) is a Lagrangian for its norm-divided-by-four refinement. But the total grade rank is \(2D\), so its endomorphism identity has value \(nD/2\), losing one factor of two. Keeping the projection \(P_M\) would recover \(nD/4\), but for a field from the added ideal,

\[
[P_M,Y((0,f),z)]=-Y((0,f),z).
\tag{33}
\]

It is therefore not preserved by the extended OPE. The extension also has a square-zero ideal and a rank-two vacuum grade. Perfectness obtained this way does not give the required holomorphic sewing cancellation.

## The coefficient-degree twist and the actual diagonal OPE

There is a useful correction to the apparent grading obstruction. Let

\[
S=R[\lambda^{\pm1},(1-\lambda^2)^{-1}],\quad
\sigma\lambda=-\lambda^{-1},\quad
t=\lambda-\lambda^{-1},\quad
A=R[t^{\pm1}].
\tag{34}
\]

Then \(S=A[\lambda]/(\lambda^2-t\lambda-1)\), and \(S^\sigma=A\). A four-input critical OPE with output weight two has coefficient degree \(d=2-4n\). Its homogeneous coefficient module is

\[
S_d=hS,\qquad h=(xy)^{1-2n},\qquad gh=-h.
\tag{35}
\]

Put

\[
s=\frac{\lambda+\lambda^{-1}}{t}.
\qquad \sigma s=-s,\qquad s^2=1+4/t^2.
\tag{36}
\]

The invariant elements of the twisted endomorphism module are \(hs\operatorname{End}_A(W\otimes A)\), and its cyclic norms are twice that module. For example, the anti-invariant elements of \(S\) are \((2\lambda-t)A\), and \((1-\sigma)\lambda=2\lambda-t\). Hence the quarter-valued function on invariant representatives

\[
Q_d([m])=\frac n4\operatorname{Tr}\bigl((m/h)^2\bigr)\pmod A
\tag{37}
\]

satisfies \(Q_d([hsX])=n\operatorname{Tr}(X^2)/4\). Multiplication by \(hs\) therefore identifies the relevant Tate quotient and its quadratic refinement with the untwisted target. The element \(s\) need not be a unit; no global division by \(s\) is being used. The grading twist is consequently not itself the missing quadratic information.

There is nevertheless an obstruction for the original identical-input diagonal. Let \(a\in M_n\), and suppose its actual open OPE image is sent through \(F_{2,n}\):

\[
m=F_{2,n}\mu_4(a^{\otimes4})=hsX(t).
\tag{38}
\]

Locality makes this diagonal rational OPE invariant under exchanging \(x\) and \(y\), which exchanges identical inputs. Under that reflection, \(h\) is fixed while \(s\mapsto-s\) and \(t\mapsto-t\). Therefore

\[
X(-t)=-X(t).
\tag{39}
\]

Over the torsion-free coefficient ring, \(X\) has only odd Laurent powers of \(t\). Its reduction modulo two cannot be the nonzero constant matrix \(I\). Thus this particular raw diagonal OPE image does not identify with the global marked class \([hsI]\). This argument does not apply to the alternating \(M,N,M,N\) coevaluation tensor, whose dual types change under the reflection, or to a separate shape specialization.

One more comparison must be kept explicit. The direct endomorphism refinement (2) is not automatically the pullback of the [alternating four-tensor refinement](quadratic-tate-refinement.md#tate-diagonal-and-frobenius) through its Tate diagonal. That diagonal lands in \(F^*E_{R/2}\), and Frobenius squares coefficients. For the rank-one operator in (27), its weighted finite-Tate value is \(nB(f,a)^4/4\), whereas the direct OPE value (28) is \(nB(f,a)^2/4\). These agree over \(\mathbb Z_2\), but not over an arbitrary supplied DVR. The raw identity normalization is unaffected. A general comparison must retain the Frobenius base change, rather than silently replacing it by an integral Frobenius lift.

## The remaining quadratic sewing datum

The actual comparisons above determine what a successful correction must do. It must preserve the raw critical identity, control the self-term and mixed term in (8), compare the translation coordinate homotopy with the Zhu coordinate relation (24), and carry the discriminant contribution from the dual-state sewing. Neither an ordinary cocenter nor a symmetric pairing alone supplies those data.

In algebraic surgery, this is precisely the distinction between a symmetric structure and a compatible quadratic structure on a chain complex: symmetrization is an additional map, and quadratic Poincaré data include coherent chain-level information. This terminology follows [Ranicki, *Algebraic Poincaré Cobordism*, §3](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/algpoinc.pdf). No such quadratic structure on the OPE complex has been constructed here.

There is now a concrete derived sewing object on which to ask for it. [Nafcha I, Theorems 5.9 and 5.11](https://arxiv.org/pdf/2603.30037v3) gives nodal gluing over the derived nonunital chiral Zhu algebra \(Z^0\); self-gluing is Hochschild homology with the indicated bimodule coefficients. [Nafcha II, Theorem 4.11](https://arxiv.org/pdf/2606.13986v2) identifies \(H_0(Z^0)\) with the ordinary Zhu algebra. For a holomorphic VOA this zeroth algebra is \(K\), but that does not determine the higher derived structure. These are characteristic-zero constructions; an integral model with the required duality and quadratic homotopies is still missing.

The forward problem is therefore specific: construct that integral derived comparison and its quadratic null-homotopy, or find an OPE identity forcing the exact defects above to vanish on the selected sewing class. The positive higher-Zhu pullback (4), the conditional half-adjoint comparison (18), and the mixed-dual rank-one map (27) are actual OPE maps available for that task. None presently proves \(4\mid n\dim V_n\).

The subsequent [characteristic OPE relation](characteristic-ope-relation.md) realizes the Witt comparison on actual transition states by the integral determinant identity \(\det(1-zUF)=\det(1-zFU)\). It retains all crossed contractions in the second coordinate and computes the exact defect of inserting energy once. Under a unit pairing-value hypothesis, it also gives a relative perfect endomorphism lift in the full physical state order, retaining its presentation-torsion discrepancy. Neither comparison makes the selected characteristic class vanish.
