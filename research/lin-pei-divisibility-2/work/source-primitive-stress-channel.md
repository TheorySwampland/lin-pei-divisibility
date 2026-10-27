# Primitive stress channel

Research date: 2026-10-27, batch 45. The [entry](../ENTRY.md) and current next step were read in full. This note constructs a quasiprimary \(C_2\) output from the original stress field and computes its complete return. The return has a positive scalar term and an essential negative \(L_2\) term. On Virasoro primary inputs it is scalar; on general quasiprimary inputs the negative term produces genuine kernels, including the stress vector and its weight-four quasiprimary square.

Under the original reflection-positivity premise, the channel has a uniform positive lower bound on an explicitly specified complementary input space. Its full kernel is reduced to the eigenvalue-one space of a positive contraction on quasiprimary states two weights lower. The new inverse denominator is retained. This constructs actual primitive \(C_2\) outputs, but does not authorize applying their inverse backwards to \(C_2\).

All displayed calculations are author deductions from the original Virasoro and invariant-form identities. No original positivity, finite scalar-defect vanishing, or Lin–Pei divisibility conclusion is proved.

## Actual output

Use the notation and projectors of [finite Möbius completion](positive-mobius-source-completion.md#quasiprimary-projector):

\[
 D=L_{-1},\qquad D^t=L_1,\qquad
 Q_h=\ker L_1\cap V_h,\qquad
 \Pi_h:V_h\longrightarrow Q_h.
 \tag{1}
\]

The projectors are self-transpose rational polynomials in actual conformal modes and satisfy

\[
 I-\Pi_h=DH_h,\qquad \Pi_hD=0.
 \tag{2}
\]

Put \(Q_0=\mathbb C\mathbf1\), \(\Pi_0=I\), and \(Q_h=0\) for \(h<0\). The central charge is \(c\). Positive inequalities below assume a positive real invariant-fiber representative and \(c\geq24\), as in the nontrivial target class.

For \(q\in Q_h\), define

\[
 \boxed{\quad
 X_hq
 =\Pi_{h+3}L_{-3}q
 =L_{-3}q-\frac2{h+2}DL_{-2}q
  +\frac1{(h+1)(h+2)}D^3q.
 \quad}
 \tag{3}
\]

**Proposition 1.** Formula (3) holds for every \(h\geq0\). Its output belongs to \(Q_{h+3}\cap C_2(V)\).

**Proof.** On \(Q_h\),

\[
 \begin{aligned}
 L_1L_{-3}q&=4L_{-2}q,\\
 L_1DL_{-2}q&=2(h+2)L_{-2}q+3D^2q,\\
 L_1D^3q&=6(h+1)D^2q.
 \end{aligned}
 \tag{4}
\]

These cancel in (3). Its difference from \(L_{-3}q\) is a derivative, so (2) identifies it with the indicated projection. Its complete \(C_2\) witness is

\[
 X_hq
 =
 \omega_{(-2)}q
 -\frac2{h+2}(L_{-2}q)_{(-2)}\mathbf1
 +\frac1{(h+1)(h+2)}(D^2q)_{(-2)}\mathbf1.
 \tag{5}
\]

All inputs are retained actual states. \(\square\)

In a reconstructed vertex subalgebra \(U\), apply (3) to \(q=\Pi_hF(z)\), where \(F\) is the original finite mode-word source. Every input in (5) then lies in \(U\) by its displayed construction. This does not add an arbitrary target vector as a new source label or require an unproved negative-word expansion.

Unlike the descendant completion, \(X_h\) already has quasiprimary output. Formula (5) therefore supplies a genuine primitive \(C_2\) channel.

## Complete return

Define

\[
 \begin{aligned}
 \kappa_h&=\frac8{h+2},\\
 \alpha_h
 &=\frac{2h\bigl((h+1)c+(3h-1)(h-2)\bigr)}
 {(h+1)(h+2)}.
 \end{aligned}
 \tag{6}
\]

**Theorem 2.** On \(Q_h\),

\[
 \boxed{\quad
 R_h:=X_h^tX_h
 =\alpha_h I
 +\Pi_hL_{-3}L_3
 -\kappa_h\Pi_hL_{-2}L_2.
 \quad}
 \tag{7}
\]

In particular, at a positive real representative,

\[
 \boxed{\quad
 \|X_hq\|^2
 =\alpha_h\|q\|^2+\|L_3q\|^2
 -\kappa_h\|L_2q\|^2.
 \quad}
 \tag{8}
\]

**Proof.** The output of \(X_h\) is killed by \(L_1\), so its transpose return is \(\Pi_hL_3X_h\). The required commutators on \(q\in Q_h\) give

\[
 \begin{aligned}
 L_3L_{-3}q
 &=(6h+2c)q+L_{-3}L_3q,\\
 L_3DL_{-2}q
 &=(16h+2c)q+4L_{-2}L_2q+DL_{-2}L_3q,\\
 L_3D^3q
 &=24hq+12D^2L_2q+D^3L_3q.
 \end{aligned}
 \tag{9}
\]

Projection by \(\Pi_h\) removes the displayed derivative terms. The remaining scalar is

\[
 6h+2c-\frac{32h+4c}{h+2}
 +\frac{24h}{(h+1)(h+2)}
 =\alpha_h.
 \tag{10}
\]

This proves (7); pairing with \(q\) gives (8). \(\square\)

For \(h>0\) and \(c\geq24\), \(\alpha_h>0\). In fact,

\[
 \alpha_1=\frac23(c-1),\qquad
 \alpha_h\geq c\quad(h\geq2).
 \tag{11}
\]

If \(q\) is Virasoro primary, then \(L_2q=L_3q=0\), and (7) gives the exact scalar return

\[
 R_hq=\alpha_hq.
 \tag{12}
\]

The quasiprimary condition alone does not justify (12). It only gives \(L_1q=0\); the last two terms in (7) must then remain.

## Lower-weight channel

The negative term in (8) has a useful finite decomposition. Suppose \(h>0\), put \(m=h-2\), and define

\[
 K_h=\Pi_mL_2|_{Q_h}:Q_h\longrightarrow Q_m,
 \qquad
 J_h=(I-\Pi_m)L_2|_{Q_h}.
 \tag{13}
\]

For \(h=1\), both maps are zero. Since \([L_1,L_2]=-L_3\),

\[
 L_3q=-L_1L_2q=-L_1J_hq.
 \tag{14}
\]

Thus

\[
 \begin{aligned}
 R_h&=B_h-\kappa_hK_h^tK_h,\\
 B_h&=\alpha_hI+
 J_h^t(DL_1-\kappa_hI)J_h.
 \end{aligned}
 \tag{15}
\]

For \(h=2,3\), \(J_h=0\). For \(h\geq4\), the descendant subspace \(DV_{m-1}\) has

\[
 DL_1\geq2(m-1)I=(2h-6)I.
 \tag{16}
\]

Indeed, on a Möbius string \(D^kq_r\) of total weight \(m=r+k\), its eigenvalue is \(k(2r+k-1)=k(2m-k-1)\); the least nonzero eigenvalue occurs at \(k=1\). Since \(2h-6>\kappa_h\) for \(h\geq4\), it follows that

\[
 \boxed{\qquad B_h\geq\alpha_hI>0.\qquad}
 \tag{17}
\]

Consequently the actual channel has the uniform bound

\[
 \boxed{\quad
 \|X_hq\|^2\geq\alpha_h\|q\|^2
 \quad(q\in\ker K_h).
 \quad}
 \tag{18}
\]

This is a bound on a specified input subspace, not on all quasiprimary states.

The omitted subspace also has an actual description. For \(r\geq0\), let

\[
 Y_r=\Pi_{r+2}L_{-2}|_{Q_r}
 =L_{-2}-\frac3{2(2r+1)}D^2.
 \tag{19}
\]

The same \(L_1\) calculation proves this formula. Its full return is

\[
 \begin{aligned}
 Y_r^tY_r
 &=\beta_rI+\Pi_rL_{-2}L_2,\\
 \beta_r
 &=\frac c2+\frac{r(8r-5)}{2r+1}.
 \end{aligned}
 \tag{20}
\]

The second term is positive at a real representative and \(\beta_r>0\) for \(c\geq24\). Hence \(Y_r\) is injective. Since \(K_h^t=Y_{h-2}\) for \(h\geq2\), with the zero map understood for \(h=1\),

\[
 Q_h=\ker K_h\ \mathbin{\perp}\ \operatorname{im}Y_{h-2}.
 \tag{21}
\]

The space removed in (18) is therefore the explicitly projected level-two stress image. The map \(Y_r\) is used here to identify the input decomposition; its \(L_{-2}=\omega_{(-1)}\) term is not declared to be a \(C_2\) operation.

Writing \(q_h=\dim Q_h\), (18) implies

\[
 \dim\ker X_h\leq q_{h-2},\qquad
 \dim\bigl(C_2(V)\cap Q_{h+3}\bigr)
 \geq\operatorname{rank}X_h
 \geq q_h-q_{h-2}.
 \tag{22}
\]

These are uniform dimension bounds from actual primitive outputs. They do not show that the whole quasiprimary target is covered.

## Exact kernel reduction

The strictly positive operator in (17) supplies an admissible rational inverse with a specified denominator. Define

\[
 Z_h=\kappa_hK_hB_h^{-1}K_h^t
 \quad\text{on }Q_{h-2}.
 \tag{23}
\]

At a positive real point,

\[
 0\leq Z_h\leq I.
 \tag{24}
\]

To see this, conjugate \(R_h=B_h-\kappa_hK_h^tK_h\geq0\) by \(B_h^{-1/2}\). The resulting contraction and (23) have the same nonzero squared singular values. The square root is only used in this positivity argument; the definition (23) is rational in the original conformal tensors.

**Proposition 3.** The maps

\[
 \begin{aligned}
 \ker X_h&\longrightarrow\ker(I-Z_h),
 &q&\longmapsto K_hq,\\
 \ker(I-Z_h)&\longrightarrow\ker X_h,
 &w&\longmapsto\kappa_hB_h^{-1}K_h^tw
 \end{aligned}
 \tag{25}
\]

are inverse isomorphisms.

**Proof.** Since \(R_h=X_h^tX_h\), its kernel is \(\ker X_h\) at a positive real point. Equation \(R_hq=0\) is equivalent to

\[
 q=\kappa_hB_h^{-1}K_h^tK_hq.
 \tag{26}
\]

Applying \(K_h\) gives \(Z_hK_hq=K_hq\). Conversely, if \(Z_hw=w\), the second map in (25) has \(K_hq=w\) and \(R_hq=0\). Equation (26) also proves injectivity of the first map. \(\square\)

Thus the remaining kernel is an exact finite eigenvalue-one problem two weights lower. It is not replaced by an assumption of full Virasoro primarity. For arbitrary \(h\), (25) is a kernel criterion rather than a classification of all its vectors.

The inverse in (23) has denominator \(\det(B_h|_{Q_h})\), which is positive by (17). One can avoid choosing a basis of \(Q_h\) by extending \(B_h\) as the identity on \((I-\Pi_h)V_h\) and taking the ordinary adjugate inverse on \(V_h\). This gives the same restricted inverse and is a real rational covariant. Its nonzero denominator is retained, not assumed to be an integral unit.

## Vacuum and stress exception

The first four positive input weights already distinguish the primary and quasiprimary returns. These are universal operator calculations, not a scan of VOA families.

At weight zero,

\[
 X_0\mathbf1
 =L_{-3}\mathbf1-DL_{-2}\mathbf1=0.
 \tag{27}
\]

At weight one, all positive Virasoro modes annihilate \(Q_1=V_1\), so

\[
 R_1=\frac23(c-1)I.
 \tag{28}
\]

At weight two, \(Y_0\mathbf1=\omega\), \(\|\omega\|^2=c/2\), and

\[
 \boxed{\qquad
 R_2=c(I-P_\omega),\qquad
 \ker X_2=\mathbb C\omega.
 \qquad}
 \tag{29}
\]

Here \(P_\omega\) is the orthogonal projector onto the stress line. In particular, the omitted \(L_2\) term cancels the entire primary scalar on \(\omega\).

At weight three, the lower channel is \(Q_1\) and \(J_3=0\). Formula (20) gives

\[
 Y_1^tY_1=\frac{c+2}{2}I,
 \qquad Z_3=\frac23I.
 \tag{30}
\]

If \(P_{Y_1}\) projects onto \(Y_1Q_1\), then

\[
 \boxed{\quad
 R_3=\frac{2(c+2)}5(3I-2P_{Y_1})
 \geq\frac{2(c+2)}5I.
 \quad}
 \tag{31}
\]

Thus \(X_3\) is injective even on all quasiprimary inputs of that weight.

There is a further universal kernel at weight four. Define

\[
 \Lambda
 =Y_2\omega
 =L_{-2}^2\mathbf1-\frac35L_{-4}\mathbf1.
 \tag{32}
\]

Then

\[
 L_1\Lambda=L_3\Lambda=0,\qquad
 L_2\Lambda=\left(c+\frac{22}{5}\right)\omega,\qquad
 \|\Lambda\|^2=\frac c2\left(c+\frac{22}{5}\right).
 \tag{33}
\]

The complete return (8) gives \(X_4\Lambda=0\) at a positive representative. In fact this vanishing is an actual state identity before positivity: substituting (32) into (3) and commuting negative Virasoro modes cancels the coefficients of

\[
 L_{-3}L_{-2}^2\mathbf1,\quad
 L_{-5}L_{-2}\mathbf1,\quad
 L_{-4}L_{-3}\mathbf1,\quad
 L_{-7}\mathbf1.
 \tag{34}
\]

For the whole weight-four space, decompose

\[
 Q_2=\mathbb C\omega\ \mathbin{\perp}\ P_2^{\mathrm{Vir}},
 \tag{35}
\]

where \(P_2^{\mathrm{Vir}}\) is the Virasoro primary subspace. The map \(L_2Y_2\) preserves \(Q_2\), so \(J_4Y_2=0\). On \(Y_2Q_2\), \(B_4=\alpha_4I\), and (20) gives the return eigenvalues

\[
 0\quad\text{on }\mathbb C\Lambda,
 \qquad
 \frac{2c}{3}\quad\text{on }Y_2P_2^{\mathrm{Vir}}.
 \tag{36}
\]

On the orthogonal complement \(\ker K_4\), (18) gives the lower bound

\[
 \alpha_4=\frac43\left(c+\frac{22}{5}\right).
 \tag{37}
\]

These spaces reduce \(R_4\): the additional positive term in \(B_4\) annihilates \(Y_2Q_2\). Hence

\[
 \boxed{\qquad
 \ker X_4=\mathbb C\Lambda,\qquad
 R_4\geq\frac{2c}{3}(I-P_\Lambda).
 \qquad}
 \tag{38}
\]

The stress-square kernel shows why removing only the vacuum and the weight-two stress vector does not produce a positive lower bound on every \(Q_h\). Higher weights retain the precise kernel problem (23)–(25).

## Return type

On a Virasoro primary input \(q\) of positive weight, (12) supplies the explicit left inverse

\[
 \alpha_h^{-1}\Pi_hL_3(X_hq)=q.
 \tag{39}
\]

This is a valid operator identity. It is not a \(C_2\)-preserving inverse. The forward evaluation has the witness (5); \(L_3\) in the return has no general \(C_2\)-preservation property.

For example, whenever \(u\in V_1\) is nonzero,

\[
 X_1u\in C_2(V)_4,\qquad
 L_3X_1u=\frac23(c-1)u,\qquad
 C_2(V)_1=0.
 \tag{40}
\]

Thus the same actual input and stress modes exhibit the failure of backward preservation. No unrelated target label or finite-matrix counterexample is used.

For a general quasiprimary input, the exact return defect is already (7):

\[
 \Pi_hL_3X_hq-\alpha_hq
 =\Pi_hL_{-3}L_3q
 -\kappa_h\Pi_hL_{-2}L_2q.
 \tag{41}
\]

The first term has a \(C_2\) witness, including its derivative projection correction. The \(L_{-2}\) term is a normal product and must remain. Even when both terms vanish on a primary input, (40) shows that the backward type issue persists.

The new channel can therefore supply high-weight primitive \(C_2\) outputs and the rank bound (22). Pulling those outputs back through (39) or through a selected inverse of \(R_h\) would require an additional relation-space witness. Positivity of the Gram alone does not supply it.

## Source cost

A sufficient scalar denominator for (3) is

\[
 (h+1)(h+2).
 \tag{42}
\]

After clearing it, the literal operator is

\[
 (h+1)(h+2)L_{-3}
 -2(h+1)DL_{-2}+D^3.
 \tag{43}
\]

The level-two map (19) retains \(2(2r+1)\), and projecting an arbitrary supplied input to \(Q_h\) retains the fixed Möbius denominator from the preceding note. The primary left inverse (39) also retains \(\alpha_h^{-1}\); the full kernel reduction retains \(\det B_h\).

At a real positive representative these denominators are nonzero where used. This provides finite rational covariants and quantitative bounds, not unit normalization of the original integral source. The actual higher-field insertion (5), its complete return (7), and its lower-weight kernel criterion are the new data available for a comparison with [translation sewing](annular-translation-sewing.md).
