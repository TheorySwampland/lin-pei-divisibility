# A marked trace relation and its primary remainder

The marked class has an actual two-point source: it is the conformal column of the adjoint of the critical zero-mode action. A new integral quadratic operation in the current-free case gives a concrete additional relation: twice the weight-four primary part of \(s_{-1}s\) is integral at two, and its full trace vanishes modulo two in every even physical grade. For odd critical degree, a specified weight-four primary constant coefficient survives.

The order-four permutation calculation supplies a second actual carrier, a negative eigenspace in a holomorphic orbifold. Under the weaker genus-two integrality premise, half its dimension has exactly the marked quadratic value, with an explicit integer contact. No morphism identifying the two integral carriers, or holomorphic null-homotopy killing their value, has been constructed. Lin–Pei remains unresolved. These are author derivations, not an independent-review result.

## Arithmetic and coordinate source

For every original target character, use the [same-character number-field specialization](arithmetic-finite-presentation.md#statement) and the [global conformal seed](conformal-dvr-seed.md#global-model-over-a-number-field). Work with that eligible arithmetic representative, denoted \(V\), at a DVR \(R\) over two, with fraction field \(K\). Its seed \(S\) has finite free grades, vacuum and conformal vector, all modes, divided \(L_{\pm1}\), and integral normalized form \(B\). It may also be chosen to have the full integral formal-coordinate action of [integral-coordinate-action.md](integral-coordinate-action.md#consequence-for-the-original-character). The even replacement remains compatible with that action.

The representative has the same entire character as the original complex VOA; its OPE need not be isomorphic to the original one. The rational scalars used here transfer by character equality. No perfect pairing or simple special fiber is assumed. Put

\[
c=24n,\qquad P=S_n,\qquad D=\operatorname{rank}_R P,
\qquad \tau_n=\frac D{12}\omega.
\tag{1}
\]

For the even grade-two seed \(M=R\omega+2S_2\), the existing marked carrier is

\[
t_n=\tau_n+M\in M^\#/M,\qquad
q(\bar x)=\frac12B(x,x)\bmod R,\qquad
nq(t_n)=\frac{n^2D^2}{24}\bmod R.
\tag{2}
\]

Its complete source and exact annihilator are retained from [the discriminant note](discriminant-trace.md). This batch seeks an actual relation on that source rather than another unmarked discriminant reduction.

## The adjoint two-point map

Let \(\rho_n(a)=a_1|_{V_n}\) for \(a\in V_2\). The complete trace-state map is characterized by

\[
B(\Phi_n(X),a)=\operatorname{Tr}_{V_n}(X\rho_n(a)).
\tag{3}
\]

For an original basis \(u_i\) and its \(B\)-dual basis \(u^i\), it is the finite state operation

\[
\Phi_n(X)=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(L_1^{[k]}Xu_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i.
\tag{4}
\]

This is the full descendant expression from [the mode-path construction](mode-morita-trace.md#converting-a-mode-path-to-a-state), not its leading quasiprimary term. In particular,

\[
\Phi_n(I)=\tau_n,\qquad
\Phi_n(\operatorname{End}_R(P))\subseteq S_2^\#.
\tag{5}
\]

Define the actual trace-form operator

\[
\boxed{K_n=\Phi_n\circ\rho_n:V_2\longrightarrow V_2.}
\tag{6}
\]

Then

\[
B(K_na,b)=\operatorname{Tr}_{V_n}(\rho_n(a)\rho_n(b)),
\qquad K_n(S_2)\subseteq S_2^\#.
\tag{7}
\]

Trace cyclicity makes \(K_n\) self-adjoint for \(B\). Since \(\rho_n(\omega)=nI\), its conformal column is

\[
\boxed{K_n\omega=n\tau_n.}
\tag{8}
\]

Thus \(nt_n\) is the discriminant image of the two-point trace-form map on the integral state \(\omega\). Establishing integral state-valuedness of this particular column would prove the local target. Integral matrix entries of the bilinear form in (7) do not themselves establish integral state-valuedness.

The same map retains the complete cubic:

\[
\boxed{
\mathcal T_3
=\operatorname{Tr}_{V_n}(\rho_n(\tau_n)^2)
=B(\tau_n,K_n\tau_n).
}
\tag{9}
\]

Expanding (4) and both trace-state occurrences in (9) retains all three original grade-\(n\) coevaluations. This is a source-level adjoint comparison, not just equality after evaluating the conformal scalars.

## The characteristic-polynomial refinement

For \(a\in S_2\), the actual endomorphism \(\rho_n(a)\) preserves \(P\). Its second characteristic coefficient gives

\[
\boxed{
Q_\rho(a)
=\frac{B(\tau_n,a)^2-B(K_na,a)}2
=e_2(\rho_n(a))\in R.
}
\tag{10}
\]

Its polarization is

\[
Q_\rho(a+b)-Q_\rho(a)-Q_\rho(b)
=B(\tau_n,a)B(\tau_n,b)-B(K_na,b).
\tag{11}
\]

These formulas work over ramified DVRs. Their universal modulo-two consequence is

\[
B(K_na,a)\equiv B(\tau_n,a)^2\pmod{2R}.
\tag{12}
\]

The square must remain for a general residue field. Over \(\mathbb Z_2\), or after ordinary restriction of scalars to a \(\mathbb Z_2\)-lattice, \(\operatorname{Tr}(A^2)\equiv\operatorname{Tr}(A)\pmod2\). For odd \(n\), \(\omega\) is consequently a characteristic vector for the *ordinary critical trace form*

\[
T_n(a,b)=\operatorname{Tr}(\rho_n(a)\rho_n(b)),
\qquad T_n(a,a)\equiv T_n(\omega,a)\pmod2.
\tag{13}
\]

This is a characteristic identity for \(T_n\), not for \(B\). Their actual comparison is \(K_n\). Ordinary restriction-of-scalars trace also uses coefficient one; it must not be replaced by the trace-one codifferent functional in [the marked Gauss construction](marked-gauss-source.md) without another compatibility argument. A codifferent element need not act integrally on the critical lattice. Thus (10)–(13) do not yet supply the marked quadratic null-homotopy.

## An integral primary operation from the Griess product

Assume in this section that \(V_1=0\). Every state in \(V_2\) is then quasiprimary. For \(s\in S_2\), set

\[
h=B(\omega,s),\qquad z=B(s,s),\qquad g=s_1s,
\qquad u=30n+11,\quad v=60n+11,
\]

\[
T=L_{-1},\qquad U=L_{-2}^2\mathbf1,\qquad W=L_{-4}\mathbf1.
\]

The companion [primary trace derivation](marked-quadratic-relation.md#an-integral-divided-primary-operation) constructs

\[
\boxed{
\begin{aligned}
b_4(s)={}&2s_{-1}s
-\frac{10h}{u}L_{-2}s
+\frac{3h}{u}T^2s
-\frac{11}{u}L_{-2}g
-\frac{9n}{u}T^2g\\
&+\frac{25h^2+55z}{uv}U
-\frac{15h^2+33z}{uv}W.
\end{aligned}}
\tag{14}
\]

Both \(u\) and \(v\) are dyadic units for every \(n\ge1\). Every state and coefficient in (14) is integral. The complete positive-mode descendant calculation proves

\[
\boxed{
b_4(s)\in S_4\cap\mathcal P_4,\qquad
b_4(s)=2\pi_4(s_{-1}s),
}
\tag{15}
\]

where \(\pi_4\) is the characteristic-zero projection to weight-four Virasoro primaries. The point of (14) is that this divided primary projection is integral after all conformal and primary descendant terms are combined. No perfect Gram matrix is used.

Write \(F_a(q)=\operatorname{Tr}_V o(a)q^{L_0-n}\) and \(\theta=q\,d/dq\). The complete ordinary-mode recursion gives

\[
\boxed{
F_{b_4(s)}\equiv-(\theta+n)F_{s_1s}
\pmod{2R((q))}.
}
\tag{16}
\]

The retained state calculation begins with \(T^2=2T^{[2]}\) and

\[
b_4(s)\equiv-L_{-2}(s_1s)+(h^2+z)(U+W)\pmod{2S_4}.
\tag{17}
\]

Normal ordering and trace cyclicity give \(F_{U+W}\equiv0\) and \(F_{L_{-2}g}\equiv(\theta+n)F_g\pmod2\), including the stress contact. This proves (16). The ordinary-coordinate normalization agrees with the Zhu formulas in [Matsuo, arXiv:math/0007169v1, Section 5, equations (5.3)–(5.6)](https://arxiv.org/html/math/0007169v1#S5). Its large-symmetry trace collapse is not invoked.

The coefficient of physical grade \(m\) in the right side of (16) is multiplied by \(m\). Hence

\[
\operatorname{Tr}_{V_m}o(b_4(s))\in2R
\qquad(m\text{ even}).
\tag{18}
\]

At the critical grade, the complete trace state and \(B(\omega,s_1s)=2B(s,s)\) give

\[
\boxed{
\operatorname{Tr}_{V_n}o(b_4(s))
\equiv-\frac{nD}{6}B(s,s)\pmod{2R}.
}
\tag{19}
\]

The scalar is integral: before multiplication by \(n\), it is the actual trace of the integral mode \(o(s_1s)\). On the unresolved branch \(n\) odd and \(D=2d\) with \(d\) odd, its coefficient \(-nd/3\) is congruent to one. Thus

\[
\operatorname{Tr}_{V_n}o(b_4(s))\equiv B(s,s)\pmod{2R}.
\tag{20}
\]

Equation (20) supplies an actual integral weight-four primary trace refining the diagonal of the unshrunk form. It is not asserted that an odd-norm state exists in every seed. The canonical even shrink \(R\omega+2S_2\) has all norms in \(4R\), so testing only that primal lattice would lose this information. The operation (14) is defined on the original \(S_2\).

## The surviving holomorphic coefficient

Holomorphic one-point modularity makes \(F_{b_4(s)}\) a scalar weakly holomorphic modular form of weight four. Its vacuum coefficient is zero, and \(V_1=0\). Consequently, for \(n\ge2\),

\[
F_{b_4(s)}=E_4P_s(j),\qquad
P_s\in R[j],\qquad \deg P_s\le n-2.
\tag{21}
\]

Integrality follows from the triangular leading-term expansion of \(E_4j^r\) and the integral trace coefficients of (15). For \(n=1\), it is a weight-four cusp form and vanishes; the current-free critical grade is already zero.

Modulo two, \(E_4\equiv1\) and \(\theta j\equiv j\); the latter retains the higher odd powers of \(q\) in \(j\). The physical-grade restriction (18) gives \(\theta F_{b_4(s)}\equiv(n+1)F_{b_4(s)}\). Applying \(\theta\) to (21) therefore yields \(jP_s'(j)\equiv(n+1)P_s(j)\). Comparing polynomial coefficients, which is valid because substitution of the Laurent series \(j=q^{-1}+O(1)\) is injective on polynomials, proves

\[
\boxed{
P_s(j)\bmod2R[j]\text{ contains only }j^r
\text{ with }r\equiv n+1\pmod2.
}
\tag{22}
\]

For even \(n\), the constant term is excluded. For odd \(n\), a polynomial in \(j^2\) is allowed, including its constant coefficient. In particular \(E_4\equiv1\pmod2\) has exactly the permitted nonzero constant. The actual primary remainder in (19) has therefore not been proved even on the unresolved branch.

This locates the needed extra information in a specified integral primary trace, with a complete OPE formula and modular restriction. Setting it to zero by a Norton trace formula would add a conformal-design or large-symmetry assumption absent from the target. The nonholomorphic affine boundary in [cubic-ope-identity.md](cubic-ope-identity.md) also prevents treating the critical trace-state identity alone as the missing holomorphic input.

## The complete order-four return and its marked comparison

For odd \(n\), the permutation branch constructs a holomorphic orbifold \(B\) of \(V^{\otimes4}\), an involution \(\chi\), and the actual critical negative space

\[
E=(B^-)_{4n},\qquad L_n=\dim E=\frac12\dim B_{4n}.
\tag{23}
\]

The [complete dyadic source calculation](dyadic-jacobi-source.md) identifies \(L_n\) with the full finite odd-charge return, retaining every coefficient, original pairing, and descendant. Its weighted moment satisfies

\[
\mathcal M_n=\frac{5n}{2}L_n-30nS_H,\qquad S_H\in\mathbb Z.
\tag{24}
\]

The collision is a literal state identity. With the original current coevaluations,

\[
\eta=\frac{5\omega_B-2\Omega_{\mathrm{adj}}-\Omega_{\mathrm{opp}}}{64},
\qquad
\mathcal M_n=4\operatorname{Tr}_{B_{4n}}o(\eta)-30nS_H.
\tag{25}
\]

The cross-current terms are primary and their complete critical traces vanish. For \(V_1=0\), they are absent and \(\eta=5\omega_B/64\). The Griess products visible in individual charged returns thus cancel in this weighted scalar only after the full sum is retained. Individual terms are not identified with the marked class (2).

Under odd \(n\) and the weaker local premise

\[
\mathcal T_2=\frac{nD^2}{12}\in R,
\tag{26}
\]

the exact scalar comparison is

\[
\boxed{[\mathcal M_n]=[L_n/2]=nq(t_n)\quad\text{in }K/R.}
\tag{27}
\]

The integral contact is explicit. Globally, when \(\mathcal T_2\in\mathbb Z\), write

\[
\operatorname{CT}Z_V^4=D^4+24\alpha,\qquad
\operatorname{CT}Z_V^2=D^2+24\gamma,\qquad
\alpha,\gamma\in\mathbb Z.
\]

Then

\[
\frac{L_n}{2}-\frac{n^2D^2}{24}
=\frac{3D^4+(9-n^2)D^2}{24}+3\alpha+9\gamma
\in\mathbb Z.
\tag{28}
\]

The dyadic part gives (27) with only the local premise (26). This equality concerns complete actual scalar evaluations. It does not construct a morphism from \(E\), or the twisted OPE source, to the quadratic discriminant module. The remaining parity is \(L_n\equiv0\pmod2\).

## Remaining marked relation

The original complete contraction is now represented by the adjoint map \(K_n\), with \(K_n\omega=n\tau_n\) and cubic (9). In the current-free branch, the integral primary operation (14) gives the full holomorphic congruence (16) and residual characteristic relation (20). The order-four source supplies the genuine integer rank (23), whose half-class agrees with the marked value under the stated genus-two premise.

Neither the Newton refinement nor the primary operation has yet been transported through \(K_n\) to a quadratic null-homotopy for \(t_n\). The concrete term left by that attempt is the permitted \(E_4\) coefficient of \(F_{b_4(s)}\) in odd critical degree. Likewise, (27) leaves the parity of the actual negative space. The full coordinate-compatible seed supplies the integral domain for these questions but does not remove either term.

The next needed result is a holomorphic relation controlling that marked primary trace or the complete critical negative-space parity while preserving these source comparisons. No vanishing of \(nt_n\) or \(nq(t_n)\) follows from this batch.
