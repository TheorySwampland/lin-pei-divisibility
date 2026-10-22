# Integral current transport through a node

Status: an explicit integral local plumbing construction, with the full Möbius correction, typed duality, and a compatible Euler insertion. The proposed weighted evaluation relation is the transposed and branch-swapped relation of the actual sewing tensor. No integral global factorization theorem or cyclic norm cancellation is asserted. Written 2026-10-22.

## Model and completion

Use the accepted DVR model \(M\) from the [coordinate hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement), and put

\[
N=\bigoplus_{h\geq0}\operatorname{Hom}_R(M_h,R).
\]

Every \(M_h\) is finite free. Thus \(M_h\) and \(N_h\) are canonically perfect duals, irrespective of whether the invariant form on \(M_h\) is perfect. The divided operators \(E^{(j)}=L_1^j/j!\) act integrally, and

\[
\gamma=e^{L_1}(-1)^{L_0}
=\sum_{j\geq0}E^{(j)}(-1)^{L_0}
\tag{1}
\]

is an integral involution. The sum is finite on every algebraic state.

Let \(\mathscr R=R[[q]]\). State spaces are completed \(q\)-adically from their algebraic direct sums:

\[
\widehat{\mathscr S}
=\varprojlim_t (M\otimes_RN)\otimes_R R[q]/(q^t).
\tag{2}
\]

Each coefficient of \(q\) has finite conformal support. Relation submodules in completed state spaces are taken with their \(q\)-adic closure. An unrestricted product of all weight spaces is not used; \(\gamma\) need not act on that product. For the canonical coevaluations \(c_h\in M_h\otimes_RN_h\), the sewing tensor

\[
C(q)=\sum_{h\geq0}q^h c_h
\tag{3}
\]

belongs to (2). The local model is

\[
B=\mathscr R[[z,w]]/(zw-q),
\qquad
\lambda=\frac{dz}{z}=-\frac{dw}{w}.
\tag{4}
\]

Here \(\lambda\) generates the relative dualizing module. The two Laurent expansions of \(z^iw^j\) are \(q^jz^{i-j}\) and \(q^iw^{j-i}\). They are interpreted coefficientwise in \(R((z))[[q]]\) and \(R((w))[[q]]\), allowing the Laurent lower bound to vary with the \(q\)-coefficient.

## The local logarithmic extension

The full state-coordinate transition under \(z=q/w\) is

\[
F_q(w)=e^{w^{-1}L_1}(-w^2/q)^{L_0}.
\tag{5}
\]

This expression is used on the generic annular chart. The integral extension itself is specified by the branch frames below, without inverting \(q\). They turn (5) into the constant integral transition \(\gamma\):

\[
w^{-L_0}F_q(w)z^{L_0}=\gamma,
\qquad z=q/w.
\tag{6}
\]

Indeed, \((-w^2/q)^{L_0}z^{L_0}=(-w)^{L_0}\), and \([L_0,L_1]=-L_1\) gives \(w^{-L_0}e^{w^{-1}L_1}w^{L_0}=e^{L_1}\).

Consequently the free local state extension \(B\otimes_RM\) has branch realizations

\[
a\longmapsto
\bigl(z^{L_0}a,\ w^{L_0}\gamma a\bigr).
\tag{7}
\]

For \(a\in M_h\), multiplication by the regular node monomial \(z^iw^j\) gives

\[
\left(
 q^jz^{h+i-j}a,\
 (-1)^h q^i\sum_{k\geq0}
 w^{h-k+j-i}E^{(k)}a
\right),
\qquad i,j\geq0.
\tag{8}
\]

All descendant corrections are retained, with integral coefficients.

These formulas agree with the local extension in [Damiolini–Gibney–Tarasca, §8.2, formula (45), and Remark 8.3.1](https://arxiv.org/html/1909.04683v5#S8.SS2). That paper proves global sewing over characteristic zero. The assertion over \(R\) here is the explicit local construction (6)–(8), using the divided operators supplied by the coordinate hull.

The connection extends integrally as well. Put \(T=L_{-1}\), \(H=T+L_0\), and \(\delta=z\partial_z-w\partial_w\). Since \(\delta(q)=0\), this is a relative derivation. The branch connection \(d+T\,dz\), expressed in the \(z^{L_0}\)-frame, becomes

\[
\nabla_{\mathrm{rel}}
=d+H\lambda,
\qquad
\nabla_{\mathrm{rel}}(Fa)
=\bigl((\delta F)a+FHa\bigr)\lambda.
\tag{9}
\]

The Virasoro relations give

\[
\gamma H\gamma^{-1}=-H.
\tag{10}
\]

For example, conjugation by \(e^{L_1}\) sends \(T\) to \(T+2L_0+L_1\), and \(L_0\) to \(L_0+L_1\). Equation (10), together with \(\lambda=-dw/w\), identifies the two branch connections. This defines the local current module modulo connection images. At residue characteristic two, no abstract Lie structure on an unsaturated current quotient is needed; the following statements use actual residue operators and their relation spans.

## The regular current relation

For \(a\in M_h\), write

\[
A=a_m,\qquad s=h-m-1.
\tag{11}
\]

Thus \(A\) raises conformal weight by \(s\). Its opposite-coordinate expression is

\[
\theta(a_m)
=(-1)^h\sum_{k\geq0}
(E^{(k)}a)_{2h-m-k-2}.
\tag{12}
\]

Each summand has degree \(-s\). Under the contragredient action on \(N\), the expression \(\theta(a_m)\) acts as the ordinary transpose \(A^t\).

Multiplying (8) by \(\lambda\) and taking the two residues gives

\[
\bigl(q^j a_{h+i-j-1},\
      -q^i\theta(a_{h+i-j-1})\bigr).
\tag{13}
\]

The minus sign comes from the second component of the dualizing differential. Here \(s=j-i\). Every pair \(i,j\geq0\) with this difference is obtained from \(i=(-s)_+\), \(j=s_+\), where \(x_+=\max(x,0)\), by adding the same nonnegative integer to both indices. The primitive regular operator on the standard branch space \(\mathscr S=M_z\otimes_RN_w\) is therefore

\[
T_s=q^{s_+}A\otimes1
       -q^{(-s)_+}1\otimes A^t.
\tag{14}
\]

This is a regular local plumbing current, including at \(q=0\). The powers of \(q\) are forced by regular node monomials, and (12) supplies the full coordinate transport.

For a primary state this valuation is visible directly: its current \(a z^m dz\), expressed in the logarithmic frame, has scalar factor \(z^{m+1-h}=z^{-s}\). If \(s>0\), multiplication by \(q^s\) turns it into the regular monomial \(w^s\); if \(s\leq0\), it is already regular.

The connection relation (9) has zero residue action. For a monomial \(z^iw^j a\), the first branch gives

\[
(Ta)_{h+i-j}+(h+i-j)a_{h+i-j-1}=0,
\tag{15}
\]

by the integral translation identity. The second branch is identical after coordinate transport.

The actual residue-operator image is closed under commutators. A mode commutator of homogeneous degrees \(s,t\) has degree \(s+t\), and \(s_++t_+-(s+t)_+\geq0\). Hence the commutator of primitive operators (14) is an integral linear combination of operators of the same form. No abstract alternating-bracket claim is required.

Regular formal sums act continuously on (2). For a fixed first-factor state of weight \(u\), the \((i,j)\)-term is zero unless \(u+j-i\geq0\), and its coefficient contains \(q^j\). At a fixed \(q\)-coefficient only finitely many \(j\), and then finitely many \(i\), contribute. The second branch has the symmetric bound. Thus a full regular formal section \(F(z,w)a\), and finite sums of these, has a well-defined action.

## The sewing tensor and its dual evaluation

Canonical duality gives

\[
(A\otimes1)C(q)
=q^{-s}(1\otimes A^t)C(q).
\tag{16}
\]

This may be read after Laurent localization, or multiplied by the primitive integral power to give

\[
T_sC(q)=0.
\tag{17}
\]

No invariant Gram matrix is inverted.

The placement of the dual matters. The graded dual of \(\mathscr S=M_z\otimes N_w\) is \(\mathscr D=N_z\otimes_RM_w\), with pairing

\[
\langle\phi\otimes u,\ v\otimes\psi\rangle
=\phi(v)\psi(u).
\tag{18}
\]

Transposing (14), then swapping \(\mathscr D\) to \(M_w\otimes N_z\), gives the negative of

\[
R_s=q^{(-s)_+}A\otimes1
       -q^{s_+}1\otimes A^t.
\tag{19}
\]

Thus (19) is the evaluation-side relation dual to the regular plumbing current (14). It is not the relation on the original placement \(M_z\otimes N_w\).

Pairing with \(C(q)\) defines a continuous map

\[
\operatorname{ev}_q:
\widehat{M_w\otimes_RN_z}\longrightarrow R[[q]],
\qquad
\operatorname{ev}_q(u_h\otimes\phi_k)
=
\begin{cases}
q^h\phi_h(u_h),&h=k,\\
0,&h\ne k.
\end{cases}
\tag{20}
\]

Equation (17) says precisely that (20) kills the relation span of (19).

There is an exact balanced reduction. Take \(a=u_h\), \(m=-1\), and apply (19) to \(\mathbf1\otimes\phi_h\). Creation gives

\[
[u_h\otimes\phi_h]
=q^h\phi_h(u_h)[\mathbf1\otimes\varepsilon].
\tag{21}
\]

The relation span is homogeneous for the difference of the two state weights. Its balance-zero quotient, completed \(q\)-adically, is exactly \(R[[q]]\): (21) gives generation, while (20) sends the vacuum generator to one. Consequently,

\[
[c_h^{\mathrm{ev}}]
=q^hd_h[\mathbf1\otimes\varepsilon],
\qquad d_h=\operatorname{rank}_RM_h.
\tag{22}
\]

Here \(c_h^{\mathrm{ev}}\in M_{w,h}\otimes N_{z,h}\) is the canonical coevaluation in the evaluation-side ordering. No assertion about the unbalanced quotient is needed.

At \(q=0\), (14) retains first-branch lowering operators for \(s<0\), second-branch lowering operators for \(s>0\), and the balancing relation for \(s=0\). Its horizontal tensor specializes to \(\mathbf1\otimes\varepsilon\). On the dual side, (21) kills every positive balanced grade modulo \(q\).

## The Euler insertion

Write \(D_q=q\partial_q\). The actual sewing tensor satisfies

\[
(D_q-L_0^{M_z})C(q)=0,
\qquad
(D_q-L_0^{N_w})C(q)=0.
\tag{23}
\]

On the evaluation-side ordering, put

\[
\nabla_q=D_q+L_0^{M_w}.
\tag{24}
\]

It preserves the relation module, since

\[
[\nabla_q,R_s]=s_+R_s.
\tag{25}
\]

For the first term of (19), differentiating its \(q\)-power contributes \((-s)_+\), while \([L_0,A]=sA\) contributes \(s\), totaling \(s_+\). The second term has the same coefficient \(s_+\). This proves compatibility on the relation module itself.

The duality identity is

\[
D_q\operatorname{ev}_q(x)
=\operatorname{ev}_q(\nabla_qx).
\tag{26}
\]

Hence the descended connection on the balanced quotient is exactly \(D_q\), and

\[
\operatorname{ev}_q(\nabla_qc_h^{\mathrm{ev}})
=h\,d_hq^h.
\tag{27}
\]

One may instead use \(D_q+L_0^{N_z}\). It also preserves the relation module; the difference of the two choices is the balance-degree operator, which vanishes on the balanced quotient.

The \(D_q\) term repairs the failure of \(L_0\) alone to preserve relations for modes that change conformal weight. Equations (25)–(27) retain the selected weighted rank as a coefficient of an actual descended map.

## Forward sewing for global regular currents

There is a global consequence that does not require a sewing isomorphism. Fix a formal plumbing family with the local extension above, together with its comparison family having separate branch points \(Q_z,Q_w\). Let \(X\) be the tensor product of the external module lattices. Define both global Ward quotients using actual residue images of regular global current sections, taking their closed relation spans. Assume the comparison restriction sends a smoothing current \(\sigma\) to the same external residues \(\sigma_P\) and a pair of branch residues \((\sigma_z,\sigma_w)\) belonging to the regular node lattice (13). This is the explicit node compatibility required of the chosen global current model.

Then there is a well-defined forward sewing map

\[
\mathsf S:
\frac{\widehat X}{\langle\sigma_Px:\sigma\text{ a smoothing current}\rangle}
\longrightarrow
\frac{\widehat{X\otimes_RM_z\otimes_RN_w}}
{\langle\tau y:\tau\text{ a comparison-family global current}\rangle},
\qquad
[x]\longmapsto[x\otimes C(q)].
\tag{28}
\]

Indeed, for a smoothing current and its restriction,

\[
(\sigma_Px)\otimes C(q)
=\sigma\bigl(x\otimes C(q)\bigr)
-x\otimes(\sigma_z\otimes1+1\otimes\sigma_w)C(q).
\tag{29}
\]

The first term is a global Ward relation in the target; the second is zero by (17). This proves the map over \(R[[q]]\), without a perfect invariant form or a statement about global ranks. The same cancellation is the well-definedness step of the characteristic-zero sewing construction in [Damiolini–Gibney–Tarasca, §8.5, Step 1](https://arxiv.org/html/1909.04683v5#S8.SS5).

Equation (28) is not asserted to be injective or surjective. Nor does (25) automatically furnish a connection preserving every global Ward relation: extending the local Euler lift to the chosen global family, with its external coordinate terms, is a further requirement. The local connection and the forward global map are distinct established pieces.

## Scope for global sewing

The local verdict is affirmative and typed: (19) is the dual evaluation relation of the regular current extension on \(zw=q\), rather than a formally invented weighted quotient. The full \(L_1\)-correction, integral node boundary, completion, and Euler connection are explicit.

The node calculation also gives the forward global map (28) for a specified compatible regular-current model. A global current on a proper smoothing must extend away from the node and satisfy relations at the external marked points. No claim is made that arbitrary node sections globalize, that integral global coinvariants are flat, or that the characteristic-zero factorization isomorphism extends over the chosen DVR. Nor does this identify (27) with the primitive four-point collision class or make that class a cyclic norm.

The new input for that comparison is concrete: a genuine local smoothing Ward map carries \(h d_hq^h\) through a compatible differential. Further global or cyclic arguments must act on this typed construction and prove their additional extension or norm statement.
