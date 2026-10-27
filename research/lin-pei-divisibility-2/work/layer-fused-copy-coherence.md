# Fused copy coherence on the pairing layer

Author derivation, 2026-10-27, from synchronized commit \(\mathtt{6566892}\). The [entry](../ENTRY.md) and current next step were reread in full. This note derives an actual multiplicative constraint from the [fused state](layer-fused-state-commutant.md) and the [divided quadratic commutant](layer-two-state-return.md). It uses no \(V_1=0\) assumption.

The old-weight-two quasiprimary space has two orthogonal copies in old weight eight, with pairing multipliers \(1\) and \(n\). Their compressed weight-two actions agree after those multipliers. Their fused weight-four actions have different, explicitly computed corrections. Combining them with the full divided commutant gives a four-state Gram-return identity between the actual excursion outside both copies, a weight-six return, and a weight-one current return. These maps need not vanish separately.

## Actual source and copy

Work over the supplied DVR above three under the hypothetical failure \(3\nmid nD\), where \(c=24n\), \(D=\dim V_n\), and \(e=v_\pi(3)\). Fix any actual higher layer \(G_t\), \(t\ge e\), with its perfect graded pairing \(b_t\). In particular
\[
(G_t)_0=0.
\tag{1}
\]
Until the critical normalization section, the reduced identities act on this actual layer. Intermediate characteristic-zero lifts are stated explicitly.

Use
\[
E=L_1,\quad T=L_{-1},\quad U=L_2,\quad F=L_{-2},
\quad B_\pm=L_{\pm2}^{\,3}/3.
\]
Let \(P_h\) be the first-root Steinberg projector in old grade \(h\), with \(Q_h=1-P_h\). The subscript denotes the old grade, not the second root. Set
\[
X=P_2(G_t)_2.
\]
Because \(E(G_t)_1\subseteq(G_t)_0=0\), the quasiprimary projection on old grade two is
\[
p=1-\tfrac12TE=P_2,\qquad
X=\ker E\cap(G_t)_2,\qquad
Q_2(G_t)_2=T(G_t)_1.
\tag{2}
\]
For \(t=e\), \(X\) is precisely the finite algebra \(A_e\) of the fused-state note. The decomposition (2) retains the current descendant space.

Define the actual maps into old grade eight
\[
i_R=TL_{-5}p,\qquad
i_S=P_8B_-p.
\tag{3}
\]
On \(X\), the reduced commutator \([E,B_-]=-L_{-5}\) gives
\[
B_-p=i_R+i_S.
\]
The first map lands in \(Q_8(G_t)_8\), the second in \(P_8(G_t)_8\). The usual old-weight-two root calculation gives
\[
\boxed{
i_R^\dagger i_R=I_X,\qquad
i_S^\dagger i_S=nI_X,\qquad
i_R^\dagger i_S=0,\qquad
B_+B_-p=(n+1)p.
}
\tag{4}
\]
For completeness, \(z=L_{-5}x\) is \(E\)-closed of old residue one. Thus \(ETz=2z\), while \(L_5L_{-5}x=2x\), proving the first equality. The first-root Casimir of \(TL_{-5}x\) is zero, and that of \(B_-x\) gives \(P_8B_-x=B_-x-TL_{-5}x\). Orthogonality and the full second-root return prove the remaining equalities.

Since \(n\) is a unit, the orthogonal projection onto both actual copies is
\[
\boxed{
\Pi=i_Ri_R^\dagger+n^{-1}i_Si_S^\dagger.
}
\tag{5}
\]
It is a specified finite word in the supplied coordinate operators on this grade. No external seed projector is inserted into an internal path.

## Full linear compression

For \(a\in M_2\) quasiprimary, write \(A=a_1\) and
\[
L_a=pAp|_X.
\]
Then
\[
\boxed{
i_R^\dagger A i_R=L_a,\qquad
i_R^\dagger A i_S=i_S^\dagger A i_R=0,\qquad
i_S^\dagger A i_S=nL_a.
}
\tag{6}
\]
Here \(a_2X\) may be nonzero in \((G_t)_1\); it is not discarded.

The regular diagonal follows by using \(z=L_{-5}x\), \(Ez=0\), and
\[
EA Tz=A z+T a_2z,\qquad pL_5T=0,\qquad
pL_5AL_{-5}p=L_a
\]
after reduction. For the mixed return,
\[
i_R^\dagger A B_-p
=L_a+pL_5B_-a_2p.
\]
The actual integral commutator is
\[
[L_5,B_-]=7F^2L_3+35FE+35T.
\]
On \((G_t)_1\), the first two terms vanish by (1), so
\[
pL_5B_-a_2p=2pTa_2p=0.
\tag{7}
\]
This is the current correction that must be retained until the final quasiprimary projection. It proves the zero mixed block in (6).

Finally \([B_+,A]=2a_3U^2\), while \(U^2B_-p=0\). Therefore
\[
pB_+AB_-p=(n+1)L_a.
\tag{8}
\]
Equations (4), (7), and (8) give the last diagonal in (6).

For an arbitrary \(a\in M_2\),
\[
a_1=p(a)_1-\tfrac12(L_1a)_0.
\tag{9}
\]
The current zero mode commutes with every map in (3)–(5), preserves \(X\), and has no excursion out of either copy. Thus (6) holds for arbitrary inputs with \(L_a=pa_1p\), including their current derivations. Products still retain the full current-current term; (9) is not permission to omit it.

## Fused divided return

Take quasiprimary \(a,b\in M_2\), and put
\[
g=a*b=p(a_1b),\qquad
w=\tfrac12(a_{-1}b+b_{-1}a),\qquad
S=o(g),\quad W=o(w),\quad Y=W-2S.
\tag{10}
\]
As before, \(\lambda_a=B(\omega,a)\), \(\lambda_b=B(\omega,b)\), and \(\mu=B(a,b)\) lie in \(3R\). The accepted state calculation proves that \(W\) commutes with the ordinary first root and \(Y\) with the ordinary second root after reduction.

The new first divided commutator is
\[
\boxed{[B_+,Y]=w_9+g_7.}
\tag{11}
\]
It is obtained by an integral calculation before reduction. In fact
\[
[U,Y]=3Z,\qquad
Z=2w_5-6g_3+(\lambda_a/3)b_3+(\lambda_b/3)a_3.
\]
The inherited state depth makes \(Z\) integral. Reordering \([U^3/3,Y]\) leaves \((\operatorname{ad}U)^2Z\) modulo three, and
\[
(\operatorname{ad}U)^2Z
=16w_9-164g_7+4\lambda_ab_7+4\lambda_ba_7.
\]
This proves (11). Ordinary commutation of \(Y\) has therefore not been promoted to divided commutation.

On the actual old-grade-two source,
\[
\boxed{
w_9B_-p=(2W+S)p,\qquad
g_7B_-p=Sp.
}
\tag{12}
\]
Here is the normalization behind these formulas. Let \(R_F(X)=[X,F]\). The exact third commutators, divided in characteristic zero, are
\[
\begin{aligned}
\tfrac13R_F^3(w_9)
={}&320W+544S
+64(\lambda_ab_1+\lambda_ba_1)\\
&+(372\mu+12\lambda_a\lambda_b)I,\\
\tfrac13R_F^3(g_7)
={}&64S+32\mu I.
\end{aligned}
\tag{13}
\]
In \([w_9,F^3]/3\) and \([g_7,F^3]/3\), all other terms end in positive modes taking the source to grade zero or a negative grade. Equation (1) kills those terms on the layer. Reduction of the integral expressions (13) gives (12).

Combining (4), (11), and (12) proves
\[
\boxed{
pB_+YB_-p=n\,pYp,\qquad
pB_+WB_-p=n\,pWp+2L_g.
}
\tag{14}
\]
The coefficient \(n\), rather than \(n+1\), in the first equation is the actual divided correction.

Since \(W\) commutes with \(E,T,P\), its two-copy off-diagonal blocks vanish. Its regular diagonal is
\[
\begin{aligned}
i_R^\dagger W i_R
&=2pL_5WL_{-5}p\\
&=p(W+S)p.
\end{aligned}
\]
The second equality uses \([L_5,W]=2g_6\), \(L_5L_{-5}p=2p\), and \(g_6L_{-5}p=Sp\). Subtract this diagonal from (14). If \(W_X=pWp\), the complete new compression is
\[
\boxed{
i_R^\dagger W i_R=W_X+L_g,\qquad
i_S^\dagger W i_S=(n-1)W_X+L_g,\qquad
i_R^\dagger W i_S=0.
}
\tag{15}
\]

## Actual multiplication excursion

Let
\[
J_{ab}=L_a\circ L_b,\qquad
N_{ab}=p(a_0b_2+b_0a_2)p,
\qquad A\circ B=\tfrac12(AB+BA).
\tag{16}
\]
The current return \(N_{ab}\) factors through \((G_t)_1\). On old grade two,
\[
pa_1Q_2b_1p=2pa_0b_2p.
\]
Indeed \(Q_2b_1p=-Tb_2p\), its adjoint is \(-pa_0E\), and \(ET=2\) on the intermediate current space. Therefore
\[
p(a_1\circ b_1)p=J_{ab}+N_{ab}.
\tag{17}
\]

The actual normal-order return is
\[
\mathscr L_{ab}
=\sum_{r\ge1}(a_{1-r}b_{1+r}+b_{1-r}a_{1+r}).
\]
It is finite on every fixed grade. On old grade two its only surviving layer term is \(r=1\), because the \(r=2\) term factors through (1). The exact fusion consequently gives
\[
\boxed{W_X=J_{ab}+L_g+2N_{ab}.}
\tag{18}
\]

Define the actual excursions outside both copies,
\[
\lambda_R(a)=(1-\Pi)a_1i_R,\qquad
\lambda_S(a)=(1-\Pi)a_1i_S,
\]
and their symmetric paired returns
\[
\mathcal E_X(a,b)
=\tfrac12\bigl(\lambda_X(a)^\dagger\lambda_X(b)
+\lambda_X(b)^\dagger\lambda_X(a)\bigr),
\qquad X=R,S.
\tag{19}
\]
Equation (6) gives
\[
i_R^\dagger(a_1\circ b_1)i_R=J_{ab}+\mathcal E_R,
\qquad
i_S^\dagger(a_1\circ b_1)i_S=nJ_{ab}+\mathcal E_S.
\]
Compress the finite fusion on grade eight and use (15)–(18). This proves the two complete operator identities
\[
\boxed{
\begin{aligned}
\mathcal E_R+i_R^\dagger\mathscr L_{ab}i_R
&=L_g+2N_{ab},\\
\mathcal E_S+i_S^\dagger\mathscr L_{ab}i_S
&=-J_{ab}+2(n-1)N_{ab}.
\end{aligned}}
\tag{20}
\]
The sums in the grade-eight \(\mathscr L\) retain every actual intermediate grade. In particular (20) is not a representation law \(L_{a*b}=L_a\circ L_b\).

The maps (19) depend only on the quasiprimary parts of arbitrary inputs: a current zero mode exactly intertwines both copies, so its excursion is zero. The inside-copy product still contains the mixed current terms and the current-current term obtained by expanding (9). Thus (20) is a full quasiprimary multiplication constraint with explicit current intermediates, not an assumption that the ambient VOA has no currents.

## Full divided Gram return

The corrected quadratic operator of the two-state note has the following particularly useful reduction:
\[
\boxed{
\bar K_{ab}
=a_1\circ b_1-S+D_{2,ab},\qquad
D_{2,ab}=a_{-1}b_3+b_{-1}a_3.
}
\tag{21}
\]
This is the reduction of an integral operator commuting with every supplied divided operation of the second root. In particular it commutes with \(B_\pm\). On the old-grade-two source \(D_{2,ab}p=0\). Apply \(pB_+(\cdot)B_-p\) to (21), and use (8). One obtains the genuine product compression
\[
\boxed{
pB_+\bigl(a_1\circ b_1+D_{2,ab}\bigr)B_-p
=(n+1)p(a_1\circ b_1)p.
}
\tag{22}
\]

Set
\[
\Lambda_a=(1-\Pi)a_1B_-p,\qquad
\zeta_a=a_3B_-p,\qquad
\eta_a=a_2p.
\tag{23}
\]
The three targets are, respectively, the actual complement of the two copies in grade eight, grade six, and grade one. There is also a simple actual formula for the middle map:
\[
\boxed{\zeta_a=Fa_1Fp.}
\tag{24}
\]
To verify it, expand the integral commutator with \(B_-=F^3/3\):
\[
[a_3,B_-]
=F^2(4a_1+\lambda_a)+8Fa_{-1}.
\]
The term \(B_-a_3p\) factors through (1). After reduction, the displayed expression is \(F^2a_1+2Fa_{-1}=Fa_1F\).

The part of \(pB_+(a_1\circ b_1)B_-p\) passing through \(\Pi\) is \((n+1)J_{ab}\), by (6). Its complementary part is the symmetric Gram return of \(\Lambda\). The \(D_2\) term is the Gram return of \(\zeta\), and \(N_{ab}\) is that of \(\eta\). Equation (22) therefore becomes
\[
\boxed{
\begin{aligned}
&\tfrac12\bigl(\Lambda_a^\dagger\Lambda_b
+\Lambda_b^\dagger\Lambda_a\bigr)
+\zeta_a^\dagger\zeta_b+\zeta_b^\dagger\zeta_a\\
&\hspace{4em}
=(n+1)\bigl(\eta_a^\dagger\eta_b+\eta_b^\dagger\eta_a\bigr).
\end{aligned}}
\tag{25}
\]
Both old-weight-eight root blocks and their complementary excursions have been restored before this equation is taken.

There is an explicit version for arbitrary original inputs. Retain the definitions of \(\Lambda_a\) and \(\zeta_a\) in (23), and replace the last map by
\[
\widehat\eta_a=\bigl(a_2+(L_1a)_1\bigr)p.
\]
Then (25) holds for every \(a,b\in M_2\), with \(\eta\) replaced by \(\widehat\eta\). Indeed, for \(a^\circ=a-\tfrac12T L_1a\),
\[
a^\circ_1=a_1+\tfrac12(L_1a)_0,\qquad
a^\circ_2=a_2+(L_1a)_1,\qquad
a^\circ_3=a_3+\tfrac32(L_1a)_2.
\]
The current zero mode has no outside-copy excursion, and the last correction is zero after reduction. Thus \(\Lambda_{a^\circ}=\Lambda_a\), \(\zeta_{a^\circ}=\zeta_a\), and \(\eta_{a^\circ}=\widehat\eta_a\). Formula (24) for a raw input is correspondingly \(\zeta_a=F(a_1+\tfrac12(L_1a)_0)Fp\). The current modes have been displayed rather than assumed absent.

In particular,
\[
\boxed{\Lambda_a^\dagger\Lambda_a+2\zeta_a^\dagger\zeta_a
=2(n+1)\eta_a^\dagger\eta_a.}
\tag{26}
\]
For \(n\equiv2\), the two left Gram operators are equal after moving the second term across. For \(n\equiv1\), their difference is \(\eta_a^\dagger\eta_a\). These are equalities for the invariant bilinear forms. No positivity, injectivity, or separate vanishing follows merely from them.

Equivalently, for arbitrary \(x,y\in X\), the full four-state identity is
\[
\begin{aligned}
&\tfrac12\bigl[
 b_t(\Lambda_ax,\Lambda_by)+b_t(\Lambda_bx,\Lambda_ay)\bigr]\\
&\quad+b_t(\zeta_ax,\zeta_by)+b_t(\zeta_bx,\zeta_ay)\\
&\hspace{3em}
=(n+1)\bigl[
 b_t(\eta_ax,\eta_by)+b_t(\eta_bx,\eta_ay)\bigr].
\end{aligned}
\tag{27}
\]
This retains arbitrary nonstress inputs in all four positions. It is stronger than its conformal partial contraction.

## Critical normalization and source comparison

On the exact-depth quasiprimary algebra \(A_e=X\), write \(3=\varepsilon\pi^e\). The perfect form and the original critical functional satisfy
\[
\beta_e(x,y)=\overline{\pi^{-e}B(x,y)},\qquad
t(x*y)=\frac{\bar D}{2\bar\varepsilon}\beta_e(x,y),
\tag{28}
\]
with \(t(\bar x)=\overline{\operatorname{Tr}_{V_n}(x_1)}\). The coefficient in (28) is a unit under the hypothetical failure.

Thus pairing either operator identity (20) or (25) with arbitrary \(x,y\in A_e\) is equivalently a critical-Casimir identity obtained by applying \(t\) to the actual product of its returned old-weight-two state with \(y\). In particular (27) has a complete critical four-state interpretation; no replacement of \(D\) by \(\dim A_e\) is involved.

The stress line can already be removed from this bilinear source. Indeed
\[
\Lambda_\omega=0,\qquad \eta_\omega=Ep=0.
\]
Equation (25), with one input equal to \(\omega\), consequently proves
\[
\zeta_\omega^\dagger\zeta_b+\zeta_b^\dagger\zeta_\omega=0
\qquad(b\text{ quasiprimary}).
\]
Thus each of its three symmetric Gram kernels factors through \(A_e/k\omega\). Their contraction with the full exact-depth coevaluation equals their contraction with its orthogonal nonstress summand.

This summand has an actual integral primary-state description. For \(a\in A_R\),
\[
a^{\rm prim}=a-\frac{B(\omega,a)}{12n}\,\omega
\]
is integral because \(B(\omega,a)\in3R\), and satisfies \(Ea^{\rm prim}=Ua^{\rm prim}=0\). The projection preserves the pairing filtration and descends to \(A_e\cap\omega^\perp\). The orthogonal conformal line has exactly depth \(e\); at larger pairing depth its component disappears from the layer. Hence all the old-two higher layers in this note have a primary-source interpretation after the explicit depth-\(e\) stress subtraction.

It may also be contracted against the perfect exact-depth coevaluation. Its comparison with a full original inverse-Gram source has a precise cost. Choose an orthogonal elementary-divisor decomposition of the quasiprimary lattice; residue characteristic three permits this integral diagonalization. In its exact-depth sector, a \(\beta_e\)-dual vector is the reduction of \(\pi^e\) times the corresponding original \(B\)-dual vector. Hence two such contractions carry the factor
\[
\pi^{2e}
\tag{29}
\]
relative to two original \(B\)-dual insertions in that sector. Deeper pairing sectors and the current sector remain in the full original source.

The [full handle coordinate comparison](global-full-handle-coordinate.md) separately identifies the critical transported source with the full ordinary-primary weight-two inverse-Gram return, including its coordinate current correction. The finite Gram source above has already removed its stress line. Its remaining comparison with that full primary source concerns the deeper pairing sectors and the scaling in (29); neither is inferred from coordinate transport alone.

This distinction matters when comparing (27) with the charged four-top associator. Its weight-two specialization has actual weight-three and current channels, compatible with the state-product setting here. Its full critical source, however, uses the prescribed original \(V_n\) coevaluation. The equality of the sources at a unit normalization has not been proved. A local top-fusion coefficient divisible by six does not by itself cancel the source cost (29), nor identify its other circle labels with the excursions in (25).

All mode words in this note arise from the original states and supplied integral coordinate operations; the normalized \(B_\pm\) are integral before reduction. The original trace bridge therefore remains available for their complete layer sums. Uninserted character terms retain the established form
\[
\bar\chi_{\rm old}
=\sum_{h\ge0}\sum_{t\ge e}\dim(G_t)_h\,q^h+\ell(q^3),
\qquad \ell(0)=1.
\tag{30}
\]
No source calculation here removes that low-depth term from a later divided normalization.

The new multiplicative constraints are (15), (20), and the full Gram return (25). The companion [associator coherence](layer-associator-coherence.md) controls weighted regular corrections, while the [commutant product](layer-commutant-product.md) retains the Jacobi term in products of the full divided invariants. Together these supply actual nonstress comparisons without deleting either root block or the current contribution. The remaining universal step is to control their complete prescribed critical source, or the corresponding outgoing and regular quadratic traces. No critical-Casimir vanishing is asserted.

Seven exact author checks verified the new divided state-mode commutators used above, including the integral normalizations in (11)–(13) and (24). No unchanged audit or VOA-family scan was performed.
