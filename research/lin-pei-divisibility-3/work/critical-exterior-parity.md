# The exterior residual and its OPE homology

The critical exterior contribution admits actual VOA-derived homological operations, but their known identities do not yet give the needed parity. Relative translation has a precise homology which still contains the middle tensor square. The critical odd-weight OPE gives an alternating three-form and a candidate Chevalley–Eilenberg boundary; its square is a full Jacobiator containing higher-state zero modes and descendant return terms. Those terms cannot be removed by physical conformal degree, since each has degree zero. This note retains the original pairings and records the source-level obstruction to treating that candidate as an acyclic, self-dual complex.

The argument concerns arbitrary odd \(n\), with the explicit quasiprimary projector below used for \(n\ge3\). It imposes no condition on automorphism-isotypic multiplicities. The universal divisibility remains unresolved. The new deductions are author arguments awaiting independent review.

## The actual middle square

Let \(V\) be the original strongly rational holomorphic VOA of central charge \(24n\), and put \(D=\dim V_n\). Retain the magnetic coefficient space from [the actual graded decomposition](magnetic-clifford-boundary.md#the-even-commutator-boundary):

\[
Y=U_{20}[4n]
\cong\bigoplus_{r=0}^{n-1}V_r\otimes V_{2n-r}
\ \oplus\operatorname{Sym}^2V_n.
\tag{1}
\]

For odd \(n\), the first summand has its literal embedding

\[
a\otimes b\longmapsto
a\otimes b+(-1)^{r+1}b\otimes a.
\tag{2}
\]

This follows from the marked action \(g(a\otimes b)=(-1)^{n+r}b\otimes a\) on the original double-transposition twisted module. All invariant forms in (1) are the original ones; (2) does not authorize replacing their pullbacks by separately normalized tensor forms.

The off-critical sum has dimension \(12\gamma\), where

\[
\operatorname{CT}Z_V^2=D^2+24\gamma.
\]

Hence

\[
\dim Y\equiv\dim\operatorname{Sym}^2V_n
=\frac{D(D+1)}2\pmod2.
\tag{3}
\]

Under the specified weaker genus-two premise \(D\) is even, and

\[
\dim\operatorname{Sym}^2V_n
\equiv\dim\Lambda^2V_n
\equiv D/2\pmod2.
\tag{4}
\]

This is a parity comparison of actual coefficient spaces, not an isomorphism removing their diagonal contribution. The ordinary negative-flip space of \(V\otimes V\) has the exterior middle summand and the same off-critical dimensions. Its off-critical embeddings differ from (2); a homological operation on that ordinary flip module must retain this distinction.

Under the literal exterior embedding \(a\wedge b\mapsto a\otimes b-b\otimes a\), the inherited tensor form is twice the determinant form. Thus its physical dual coevaluation has a factor \(1/2\). This factor is retained in [the actual exterior mode construction](dyadic-exterior-mode.md); changing to an abstract perfect exterior pairing would change the selected normalization.

The earlier order-four collision state \((5\omega_B-2\Omega_{\mathrm{adj}}-\Omega_{\mathrm{opp}})/64\) and its original current coevaluations remain the ones in [the literal collision calculation](dyadic-jacobi-source.md#the-collision-state-is-explicit). The projected OPE construction below does not replace that state or its dual source.

## A full critical OPE three-form

Write \(T=L_{-1}\), and let

\[
Q_n=\ker(L_1:V_n\to V_{n-1}).
\]

For \(n\ge2\), the original \(\mathfrak{sl}_2\) action gives an orthogonal decomposition

\[
V_n=Q_n\oplus TV_{n-1}.
\tag{5}
\]

The orthogonal projector is the literal finite mode expression

\[
\boxed{
\pi_n=
\sum_{k=0}^{n-1}
\frac{(-1)^k(2n-k-2)!}{k!(2n-2)!}
T^kL_1^k\Big|_{V_n}.
}
\tag{6}
\]

Indeed the coefficients satisfy \(c_{k+1}(k+1)(2n-k-2)=-c_k\), giving \(L_1\pi_n=0\), and \(\pi_n\) is identity on \(Q_n\) and zero on \(TV_{n-1}\). Each \(T^kL_1^k\) is selfadjoint for the original form. No integrality of the denominators in (6) is claimed.

Put \(P_n=1-\pi_n\). Define the actual critical product on \(Q_n\) by

\[
\mu(a,b)=\pi_n(a_{n-1}b),
\qquad
\phi_n(a,b,c)=B_V(a_{n-1}b,c).
\tag{7}
\]

For odd \(n\), \(\phi_n\) is an alternating three-form. The quasiprimary adjoint formula gives \(o(a)^\dagger=-o(a)\), so it is skew in its last two arguments. Full VOA skew symmetry gives

\[
a_{n-1}b+b_{n-1}a
=\sum_{j\ge1}\frac{(-1)^{j+1}}{j!}T^j b_{n-1+j}a.
\tag{8}
\]

Pairing with \(c\in Q_n\) kills every displayed translation term by \(T^\dagger=L_1\). Thus it is skew in the first two arguments as well. This proves alternation using all descendant contacts rather than ignoring them. In particular \(\mu\) is anticommutative and satisfies

\[
B_V(\mu(a,b),c)=\phi_n(a,b,c).
\]

The operation is automorphism-equivariant as a tensor, and permits every seed representation type and multiplicity. There is no chosen invariant single skew endomorphism.

The full skew-symmetry and commutator formulas used here are the ordinary VOA identities, recorded for example in [van Ekeren–Heluani, equations (2.5)–(2.6)](https://arxiv.org/html/1804.00017v2#S2). Projection and all subsequent formulas are deductions from those identities with the original form.

## The exact differential defect

Use \(\mu\) in the usual exterior boundary formula:

\[
\partial(x_1\wedge\cdots\wedge x_k)
=\sum_{i<j}(-1)^{i+j+1}
\mu(x_i,x_j)\wedge
x_1\wedge\cdots\widehat{x_i}\cdots\widehat{x_j}\cdots\wedge x_k.
\tag{9}
\]

This is an actual operator constructed from the critical OPE. It is not yet a differential. On three inputs its square is

\[
\partial^2(a\wedge b\wedge c)
=\mu(\mu(a,b),c)+\mu(\mu(b,c),a)+\mu(\mu(c,a),b).
\tag{10}
\]

For clarity put \(A_a=\pi_no(a)|_{Q_n}\), and define the equivalent curvature

\[
R(a,b)c=[A_a,A_b]c-A_{\mu(a,b)}c
=-\partial^2(a\wedge b\wedge c).
\tag{11}
\]

The VOA commutator yields its complete expression:

\[
\boxed{\begin{aligned}
R(a,b)c={}&
\pi_n\sum_{j=0}^{n-2}\binom{n-1}{j}o(a_jb)c
+\pi_no\bigl(P_n(a_{n-1}b)\bigr)c\\
&-\pi_no(a)P_no(b)c
+\pi_no(b)P_no(a)c.
\end{aligned}}
\tag{12}
\]

The first row includes every higher-state OPE term and the descendant part of the critical product. The second row is the complete returned path through \(TV_{n-1}\). Formula (12) follows by inserting \(1=\pi_n+P_n\) into the two operator products and retaining the term \(j=n-1\) in

\[
[o(a),o(b)]
=\sum_{j=0}^{n-1}\binom{n-1}{j}o(a_jb).
\tag{13}
\]

No term in (12) has been shown to vanish universally. In particular skewness of the tensor (7) alone does not supply the Jacobi identity or a Chevalley–Eilenberg complex.

Every zero mode on the right of (12) has physical degree zero. Although \(a_jb\) has weight \(2n-j-1>n\) when \(j<n-1\), its zero mode still acts within \(V_n\). Thus contraction by a nonzero physical energy cannot remove these terms: their operator degree is the same as that of \(a_{n-1}b\). The returned descendant states also lie at physical grade \(n\). This identifies the precise extra OPE data that a homological correction must retain.

## The retained descendant square

The original exterior residual is \(\Lambda^2V_n\), not merely \(\Lambda^2Q_n\). Equation (5) gives

\[
\Lambda^2V_n
\cong\Lambda^2Q_n
\oplus(Q_n\otimes TV_{n-1})
\oplus\Lambda^2(TV_{n-1}).
\tag{14}
\]

The last two summands are retained. Under the actual map \(T:V_{n-1}\to TV_{n-1}\), their source form pulls back as

\[
B_V(Tu,Tv)
=B_V\bigl(u,(2(n-1)+TL_1)v\bigr).
\tag{15}
\]

Consequently identifying a descendant with its predecessor changes the Gram by the displayed Ward operator. It is not a unit normalization at the dyadic place. Removing these summands from a proposed parity argument would require an actual compatible homological pairing, in addition to a correction of (12).

There is a concrete stress contact in this discarded descendant summand. For odd \(n\ge3\),

\[
\boxed{
\pi_n(T^{n-2}\omega)=0,
\qquad
o(T^{n-2}\omega)|_{V_n}
=-n(n-1)!I_{V_n}.
}
\tag{16}
\]

The second equality follows by iterating \(o(Ta)=-\operatorname{wt}(a)o(a)\). Thus the quasiprimary projection removes a nonzero scalar stress operation. Its normalization contains an even factorial, so recovering it after projection is not a dyadic unit operation. The full holomorphic stress relation cannot be replaced by its projection to (7).

## The original four-point curvature

The defect has a basis-independent expression using the original duals. Let \(u_i,u^i\) be dual bases of \(Q_n\) for \(B_V\), and define

\[
\boxed{\begin{aligned}
\Sigma_n(a,b,c,d)
={}&\sum_i\phi_n(a,b,u_i)\phi_n(c,d,u^i)\\
&-\sum_i\phi_n(a,c,u_i)\phi_n(b,d,u^i)\\
&+\sum_i\phi_n(a,d,u_i)\phi_n(b,c,u^i).
\end{aligned}}
\tag{17}
\]

This is an alternating four-form, and invariance of the metric product (7) gives

\[
\Sigma_n(a,b,c,d)
=B_V\bigl(\partial^2(a\wedge b\wedge c),d\bigr)
=-B_V(R(a,b)c,d).
\tag{18}
\]

Thus the obstruction to the proposed exterior differential is a fully specified four-point OPE contraction, with no change of Gram or averaging normalization. Equations (12) and (18) give its two descriptions: one by complete higher-state and descendant returns, the other by the original critical three-form. They do not establish that this contraction vanishes.

Even if a further identity proved \(\partial^2=0\), the determinant form induced by \(B_V\) on \(\Lambda^2Q_n\) is symmetric. Exterior degree two by itself does not change that sign. An alternating homological pairing would require an additional actual duality or degree shift, together with a comparison retaining (14)–(16). Also a minimal higher Lie structure supported only on \(Q_n\) in degree zero cannot repair a nonzero (18): its arity-three identity still requires the binary Jacobiator to vanish. A correction would have to keep additional chain degrees and their source terms.

## Relative translation retains the entire middle square

The companion [relative-translation construction](relative-translation-parity.md) supplies a genuine two-term complex with all bidegrees present. Put \(W=V\otimes V\), \(\mathsf D=T\otimes1-1\otimes T\), and \(\mathsf F=\mathsf D^\dagger=L_1\otimes1-1\otimes L_1\). For total degree \(N\ge2\), its homology is

\[
W_{N-1}\otimes\varepsilon
\xrightarrow{\mathsf D}W_N,
\qquad
H^{-1}=0,\qquad
H^0=K_N=\ker\mathsf F.
\tag{19}
\]

The original form gives a symmetric derived self-duality through the actual orthogonal projection \(\Pi_N\). In particular the auxiliary exterior generator \(\varepsilon\) does not turn its degree-zero homology into an alternating space. At \(N=2n\), the ordinary swap has exact homology trace

\[
\operatorname{Tr}_{K_{2n}}(\sigma)=D.
\tag{20}
\]

More strongly, the actual projection gives nondegenerate injections

\[
\operatorname{Sym}^2V_n\hookrightarrow K_{2n}^+,
\qquad
\Lambda^2V_n\hookrightarrow K_{2n}^-.
\tag{21}
\]

Every automorphism multiplicity survives. This is a statement about the maps themselves, not just their dimensions. To record the normalization, let \(x\in Q_r\), \(y\in Q_s\), \(u=n-r\), \(v=n-s\), and \(k=u+v\), with \(r,s>0\). The pullback of the original form under the projection of \(T^ux\otimes T^vy\) has coefficient

\[
\boxed{
\kappa_{r,s,k}
=\frac{(2r)_k(2s)_k}{\binom{4n-2}{k}}.
}
\tag{22}
\]

It multiplies \(B_V(x,x')B_V(y,y')\). Relative to the original form of the unprojected middle-bidegree tensor, the ratio is \(\kappa_{r,s,k}/\bigl(u!(2r)_u v!(2s)_v\bigr)\). On \(Q_n\otimes Q_n\), both the projection and this ratio are identity. The proof retains every term of the relative highest-weight vector, so the off-critical states contribute to (22) rather than being discarded.

This complex is for the ordinary swap. Its differential is not equivariant for the magnetic action in (2):

\[
g\mathsf D=-(T\otimes1+1\otimes T)g.
\tag{23}
\]

On the common middle bidegree, \(g=\sigma\), which identifies precisely the carrier used in (21). Transport to other bidegrees changes the original pairing by an explicit sign. Therefore (19) is neither a magnetic differential nor an alternating pairing on \(Y\). It proves that the ordinary relative-translation homology retains the desired residual, instead of cancelling it.

## The full holomorphic exterior contact

There is additional information from holomorphicity beyond the critical product (7). The [exterior circle calculation](dyadic-exterior-correction.md) starts with the literal state witness

\[
\alpha\omega=\sum_i u_i\circ v_i,
\qquad 0\ne\alpha\in R,
\]

in the supplied integral seed. Its diagonal lift to the actual negative-flip module \(\mathcal A\) retains

\[
(\Delta u)\circ(\Delta v)
=\Delta(u\circ v)+\kappa(u,v),
\qquad
\kappa(u,v)=((T+\operatorname{wt}u)u)\otimes v
+v\otimes((T+\operatorname{wt}u)u).
\tag{24}
\]

The sum of these contacts for the witness is not a removable choice. Its zero mode acts as \(-\alpha\ell I\) on the actual lowest positive module grade \(\ell\). At critical grade the complete finite relation is

\[
\boxed{
\alpha n\dim\mathcal A_{2n}
=\frac12\sum_i\sum_{s=1}^{2n}s\,
\operatorname{Tr}_{\mathcal A_{2n-s}}\mathcal K_{i,s}
+\sum_i\sum_{j=1}^{n}j\,
\operatorname{Tr}_{S_{n-j}}K_{i,2j}.
}
\tag{25}
\]

With \(U_{i,s},V_{i,s}\) the original degree-\(s\) seed modes, \(K_{i,s}=V_{i,-s}U_{i,s}-U_{i,-s}V_{i,s}\); \(\mathcal K_{i,s}\) is the same returned expression for their diagonal actions on the full exterior module. The factor \(1/2\) applies to the complete first sum, known to be even, not to each individual term. The second sum is the exact even-shift contact, including all lower and upper intermediate seed grades.

Equation (25) retains the parity carrier from (4), but the clearing scalar \(\alpha\) need not be a dyadic unit. It also does not prove evenness of the complete right side. Neither the higher-state terms in (12) nor the exterior contact in (24) can be removed by using only ordinary Zhu annihilation on a lowest module grade.

The [physical-grading sphere source](physical-grading-sphere-source.md) gives the corresponding homological boundary. Its actual Euler insertion satisfies \(dI+Id=w\,\mathrm{id}\); at physical total degree zero this is an anticommutation relation, not a contraction by a nonzero weight. Its relative cone retains the labelled vacuum coefficient

\[
-2n\binom D2\pmod{4R}.
\tag{26}
\]

Thus that source implements physical grading without already proving the exterior parity. It also retains a Ward contact with raw value \(nD\) that a normalized scalar-identity bar would omit. These facts agree with the explicit critical stress loss (16) and the physical degree of (12).

## What a chiral completion would still need

A full chiral complex is a legitimate way to retain OPE collisions beyond (9). The explicit elliptic complexes of [van Ekeren–Heluani, Section 11](https://arxiv.org/html/1804.00017v2#S11) include all collision products and both endpoint actions; their differential squares to zero before projection. This existence does not identify their homology with the middle exterior coefficient or give it an alternating integral self-duality.

The available vanishing theorem has a material extra hypothesis. [Van Ekeren–Heluani, Theorem 10.21](https://arxiv.org/html/2103.06322v1#S10) assumes classical freeness, finite-dimensional first Poisson homology of the \(C_2\)-algebra, and vanishing first Hochschild homology of the Zhu algebra. Rationality supplies the last condition, and \(C_2\)-cofiniteness supplies the indicated finiteness, but classical freeness is not among the hypotheses of the present problem. Even an applicable characteristic-zero vanishing theorem would still require a comparison preserving the selected coefficient, the full Gram factors and the dyadic normalization in (26). No such comparison is inferred here.

The source now has an exact homological boundary which permits arbitrary symmetry multiplicities: translation homology preserves the middle square; the critical OPE boundary has the fully retained curvature (12), (17); and the known holomorphic and physical-grading completions retain the exterior contact (25)–(26). A successful parity operation must correct that curvature on actual additional chains and transport the original duality to the selected exterior coefficient. Neither a new alternating self-duality nor annihilation of that coefficient has been constructed.
