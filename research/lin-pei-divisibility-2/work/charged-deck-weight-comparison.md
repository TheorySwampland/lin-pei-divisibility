# Charged deck weight comparison

Author derivation, 2026-10-27, batch 45. The [entry](../ENTRY.md) and current next step were read in full. The finite state compiled in [the complete transfer](charged-complete-transfer-state.md) has a specified comparison with the original complete sewing class \(\kappa_N\). The comparison retains both original placements, every positive-level partner, the order of the two kernels, and the original neutral coevaluations. Its extra term is an explicit polynomial in the conformal class.

The comparison is proved in the ordinary Zhu algebra by normal ordering the original mode words. It is not inferred from agreement on the selected charged bottom. A lowest nonconstant coefficient already detects the difference between the two whole families on another actual deck bottom. This detector does not prove that the complete extracted correction is nonzero. An integral, labelled circle certificate for the complete difference remains unconstructed.

## Fixed source and physical weight

Retain

\[
U=(V^{\otimes m})^{C_m},\qquad
h=nm,\qquad N=2h,\qquad
\omega=\omega_U,\qquad T=L_{-1},
\tag{1}
\]

and the actual reflection \(r_0\). The selected charged bottom is \(H\cong V_n\), of physical conformal weight \(h\). For \(0\le s<m\), the seed space \(V_s\) is also a bottom for the restriction to \(U\), when it is nonzero, but its physical conformal weight is

\[
\lambda_s=n\left(m-\frac1m\right)+\frac sm
=h-\frac{n-s}{m}.
\tag{2}
\]

Write \(\mathcal B^\epsilon(z,y)\) and \(\mathcal B^\epsilon_{a,i}\) for exactly the state family and its coefficients in [the complete transfer](charged-complete-transfer-state.md), (8)–(10). In particular, the factor \((1-y)^{-2h}\) in that family stays fixed on all these bottoms. It is not replaced by \((1-y)^{-2\lambda_s}\).

The complete magnetic sewing class compared here is precisely

\[
\kappa_N=\mu_{r_0}(K_N-C_{2N})\in A(U),
\qquad
\mu_{r_0}(a\otimes b)=a*r_0(b),
\tag{3}
\]

from [the sewing reduction](charged-sewing-reduction.md), (12), (15), and (19). This specifies the full physical square source. The primitive magnetic state \(F_h-X_h\) and its associator relation are different contractions; no identification with (3) is made.

## Finite original mode word

For a homogeneous neutral state \(b\in U_a\) and \(i\ge0\), use divided powers on the module and define

\[
\begin{aligned}
\mathsf C_{a,i}(b)
&=\sum_{k=0}^{i}(-1)^{a+k-i}
T^{[k]}b_{a+k-i-1},\\
\mathsf A_{a,i}(b)
&=\sum_{k=0}^{i}\sum_{u=0}^{a}(-1)^{k-i}
(L_1^{[u]}b)_{a-k+i-u-1}L_1^{[k]}.
\end{aligned}
\tag{4}
\]

Their degrees are \(i\) and \(-i\), respectively. These are the actual coefficient words of

\[
e^{tT}Y(b,-t),\qquad
Y\left(e^{-sL_1}(-s^{-2})^{L_0}b,-s^{-1}\right)e^{sL_1}
\tag{5}
\]

used in [the common seed transfer](charged-seed-transfer.md), (8)–(9). The sums over \(k\) truncate at \(i\) on a bottom and its level-\(i\) intermediate space. The second formula is the full invariant-form adjoint of the first, including every nonprimary \(L_1\)-component. No charged intermediate Gram is inserted.

With the original invariant-form dual bases \(b_\alpha,b^\alpha\) of \(U_a\), retain the degree-zero words

\[
\mathsf M^\epsilon_{a,i}
=\sum_\alpha
\mathsf A_{a,i}(r_0^\epsilon b^\alpha)
\mathsf C_{a,i}(b_\alpha),
\qquad \epsilon=0,1.
\tag{6}
\]

On the selected bottom these are the original \(\mathcal C_{a,i}\) and \(\mathcal R_{a,i}\). On an arbitrary bottom of physical weight \(\lambda\), they are the continuation of the same creation and annihilation words. The intermediate seed weight in the permutation realization is \(s+mi\), not \(s\). All further intermediate grades inside (4) remain present. The reduction below is applied only after the entire degree-zero word is formed.

## Algebraic bottom reduction

Here is a reduction which does not use faithfulness of any family of modules. Work over the characteristic-zero field and let \(\mathfrak g(U)\) be the mode Lie algebra, with

\[
\deg a_p=\operatorname{wt}(a)-p-1,\qquad
[a_p,b_q]=\sum_{j\ge0}\binom pj(a_jb)_{p+q-j}.
\tag{7}
\]

The translation relation \((Ta)_p=-p\,a_{p-1}\) is imposed. Put \(\mathfrak g_+=\bigoplus_{d>0}\mathfrak g_d\), and similarly define \(\mathfrak g_-\) and \(\mathfrak g_0\). PBW gives a triangular vector-space decomposition of the enveloping algebra with positive-degree factors first, zero-degree factors next, and negative-degree factors last.

Let

\[
I=\mathcal U(\mathfrak g)\mathfrak g_-,\qquad
I_0=I\cap\mathcal U(\mathfrak g)_0.
\tag{8}
\]

Every element of negative total degree lies in \(I\): in its triangular PBW expansion at least one negative-degree factor must occur. Consequently \(I_0\) is a two-sided ideal of the degree-zero algebra. For right stability, if \(x\in\mathfrak g_-\) and \(q\) has degree zero, then \(xq\) has negative degree and hence lies in \(I\). Left stability follows from the definition of \(I\).

Thus retaining only the zero-degree PBW words defines an algebra homomorphism

\[
\operatorname{HC}:\mathcal U(\mathfrak g)_0
\longrightarrow\mathcal U(\mathfrak g_0).
\tag{9}
\]

It kills precisely the triangular words with a negative-degree factor remaining on the right. This is an algebraic ideal statement, not a test on an actual bottom.

The map \(a_{\operatorname{wt}(a)-1}\mapsto[a]\) is a Lie map from \(\mathfrak g_0\) to \(A(U)\). Its translation relation is \([Ta]=-\operatorname{wt}(a)[a]\), and its bracket relation is the ordinary Zhu commutator. These are supplied by the level-zero specializations of [the explicit Ward and commutator source](charged-higher-commutator-source.md). The associativity needed for multiplying the resulting classes is the level-zero specialization of [the explicit associator source](charged-higher-associator-source.md), (5). Therefore

\[
\Phi:\mathcal U(\mathfrak g)_0
\xrightarrow{\operatorname{HC}}\mathcal U(\mathfrak g_0)
\longrightarrow A(U)
\tag{10}
\]

is an algebra homomorphism. A concrete representative of \(\Phi(q)\) is obtained by a fixed sequence of mode commutators followed by a fixed bracketing of ordinary star products of the remaining zero-mode labels. The normalization sends the vacuum mode to \([\mathbf1]\). This is exactly the normal-ordering recipe already used to define \(\Theta_N\) in the sewing reduction.

All applications here involve finite words. In particular, discarding the terms \(k>i\) in (4) is justified inside (8): the rightmost creation mode has negative degree, or the word \(L_1^{[k]}\mathsf C_{a,i}\) has negative degree. No additional bottom relation is assumed.

## Exact weight correction

Define the Zhu-class series

\[
\widehat{\mathsf M}^{\epsilon}(z,y)
=\sum_{a,i\ge0}z^ay^i\Phi(\mathsf M^\epsilon_{a,i}).
\tag{11}
\]

The whole-family identity is

\[
\boxed{
\widehat{\mathsf M}^{\epsilon}(z,y)
=(1-y)^{2(h-[\omega])}[\mathcal B^\epsilon(z,y)].
}
\tag{12}
\]

The power on the right is expanded at \(y=0\) in the central subalgebra generated by \([\omega]\).

For completeness, the proof occurs before evaluation on any module. The formal identity

\[
e^{sL_1}e^{tT}
=e^{tT/(1-st)}(1-st)^{-2L_0}e^{sL_1/(1-st)}
\tag{13}
\]

uses only the three Virasoro commutators of \(T,L_0,L_1\). Commute its two outer exponentials through the two fields in (5), using the actual Möbius covariance commutators, and rescale their positions to \(1,y\), where \(y=st\). Apply \(\operatorname{HC}\) to the degree-zero coefficients. An outer \(L_1\) on the right lies in \(I\); an outer \(T\) on the left multiplies a word of negative degree and also lies in \(I\). The remaining \(L_0\) maps to \([\omega]\), giving

\[
(-1)^ay^a(1-y)^{2a-2[\omega]}
\sum_\alpha
\Phi\left(
\bigl(
Y(e^{L_1/(1-y)}r_0^\epsilon b^\alpha,1)
Y(e^{-L_1/(1-y)}b_\alpha,y)
\bigr)_0\right).
\tag{14}
\]

The subscript means the total degree-zero part. Every fixed coefficient is computed using the finite words (4), so (14) introduces no change to an annular completion or an infinite circle-tail substitution.

The two-field reduction in (14) is also algebraic. For homogeneous \(c\in U_A,d\in U_B\), its coefficient of \(y^i\), after multiplication by \(y^B\), is

\[
\Phi(c_{A+i-1}d_{B-i-1})
=
\begin{cases}
[c*d],&i=0,\\
\displaystyle\left[\sum_{\ell\ge0}\binom{A+i-1}{\ell}c_\ell d\right],&i>0.
\end{cases}
\tag{15}
\]

For \(i>0\), commuting the lowering mode to the right leaves a term in \(I\). The sum in (15) is finite by actual state truncation. Its generating function is precisely the finite state \(\mathfrak Z(c,d;y)\) from the complete transfer, (1)–(5). Substitution into (14) proves (12). All actual weight components of the two transformed labels remain.

Evaluating (12) on any ordinary bottom of weight \(\lambda\) now gives the consequence

\[
\sum_{a,i}z^ay^i\mathsf M^\epsilon_{a,i}|_W
=(1-y)^{2(h-\lambda)}o_W(\mathcal B^\epsilon(z,y)).
\tag{16}
\]

At \(\lambda=h\) the two continuations agree. On another deck they generally differ. The proof of (12) precedes, and is stronger than, this evaluation statement.

## Full physical square and second placement

Set the following actual finite states, with the original \(\mathcal C\mathcal R\) order:

\[
\begin{aligned}
H_k&=\sum_{\substack{a+b=N\\i+j=k}}
\mathcal B^0_{a,i}*\mathcal B^1_{b,j},\qquad 0\le k\le N,\\
J_N&=\sum_{a+b=2N}
\mathcal B^0_{a,0}*\mathcal B^1_{b,0},\\
\mathfrak e_m&=H_N-J_N.
\end{aligned}
\tag{17}
\]

These are exactly the two placements of the complete transfer, (13). In particular, every \(i+j=N\) partner is retained.

The original \(K_N\) in (3) is computed from \(S_b^\dagger S_c\) on \(U\otimes U\). Its creation generating function factors as

\[
e^{t(T\otimes1+1\otimes T)}Y(b\otimes c,-t)
=\bigl(e^{tT}Y(b,-t)\bigr)\otimes
\bigl(e^{tT}Y(c,-t)\bigr).
\tag{18}
\]

For \(a+b=N\), the coefficient defining \(S\) is the sum of the creation words with \(i+j=N\). After pairing with its adjoint, the algebraic bottom projection kills the terms whose two factor degrees are nonzero and opposite: a negative-degree factor is in the ideal (8) of its own factor. The surviving terms have the same \(i,j\) on both sides. Thus the tensor factorization of the original sewing class is exactly the sum of \(\Phi(\mathsf M^0_{a,i})\otimes\Phi(\mathsf M^1_{b,j})\) with \(a+b=i+j=N\).

Here the symmetry of the original coevaluation and self-adjointness of \(r_0\) convert \(\mathsf A(b_\alpha)\mathsf C(r_0^\epsilon b^\alpha)\) into the summed expression (6). Each contracted word is \(r_0\)-invariant, by invariance of that same coevaluation. Applying \(\mu_{r_0}\) therefore leaves precisely the ordered product of the two single-factor classes in (6). No trace faithfulness is involved in this factorization.

The second sewing placement is equally exact. At \(i=0\), (4) gives

\[
\Phi(\mathsf M^\epsilon_{a,0})
=\left[\sum_\alpha
\tau(r_0^\epsilon b^\alpha)*b_\alpha\right]
=[\mathcal B^\epsilon_{a,0}],
\qquad \tau=e^{L_1}(-1)^{L_0}.
\tag{19}
\]

Factoring the original coevaluation of \((U\otimes U)_{2N}\) therefore sends \(C_{2N}\) to exactly \([J_N]\). There is no weight correction at \(y^0\).

Although \(\mu_{r_0}\) is not multiplicative, it transports the central total conformal element in the required way. With \(\Omega=\omega\otimes1+1\otimes\omega\),

\[
\mu_{r_0}([\Omega]q)=2[\omega]\mu_{r_0}(q).
\tag{20}
\]

This follows on each pure tensor from centrality of \([\omega]\) and \(r_0\omega=\omega\). It justifies the two energy factors in (12) combining to the exponent \(4(h-[\omega])\) in the retained product; it does not promote \(\mu_{r_0}\) to an algebra map.

Combining (12), (17)–(20) gives the finite complete-source comparison

\[
\boxed{
\begin{aligned}
\kappa_N
&=[y^N](1-y)^{4(h-[\omega])}
\sum_{k\ge0}[H_k]y^k-[J_N]\\
&=[\mathfrak e_m]
+\sum_{j=1}^{N}(-1)^j
\binom{4(h-[\omega])}{j}[H_{N-j}].
\end{aligned}}
\tag{21}
\]

In the first line, extend the definition of \(H_k\) in (17) to all \(k\ge0\); only \(k\le N\) contributes. The second placement is the actual \(J_N\), with its original coevaluation and normalization. The two kernel factors still compose through their common bottom. On \(V_n\), that is the original \(P_n\) junction; no joining of unprojected root powers has occurred.

## Actual representative and coefficient cost

Choose an actual representative \(\widehat\kappa_N\in U\) by the fixed normal-ordering and fixed star bracketing of the original sewing words just described. This is a permitted representative of the already defined class (3), not a new selected-action definition of it.

Put \(X=4(h\mathbf1-\omega)\), and choose the actual states

\[
R_0=\mathbf1,\qquad
R_j=\frac{(-1)^j}{j!}
\bigl(\cdots((X*(X-\mathbf1))*(X-2\mathbf1))\cdots
*(X-(j-1)\mathbf1)\bigr),\quad j\ge1.
\tag{22}
\]

For \(j=1\), this means \(R_1=-X\). Formula (21) is the generic-fiber relation

\[
\boxed{
\widehat\kappa_N-\mathfrak e_m
-\sum_{j=1}^{N}R_j*H_{N-j}
\in O(U).
}
\tag{23}
\]

The correction state is finite: \(H_k\) has weight at most \(2N\), \(R_j\) has weight at most \(2j\), and every term displayed in the correction has weight at most \(4N\). This bound is for the displayed correction, and is not a claim about an arbitrary normal-ordering representative of \(\kappa_N\).

No new inverse Gram matrix appears. Each \(H_k\) retains the original two neutral coevaluations with \(a+b=N\); \(J_N\) retains those with \(a+b=2N\). The original divided operations in (4) and the sewing recipe also remain. However, the polynomial representatives (22) explicitly contain \(j!\) in the denominator. Their source cost cannot be discarded because their evaluation at a particular deck weight is integral. Keeping the original divided-coordinate mode words is an alternative presentation of the same classes, not a proof that (22) belongs to the canonical integral tensor order at the original conductor.

For a concrete naive bound, suppose \(\omega\in U_R\), the ordinary star product preserves \(U_R\), and \(\pi^{\Delta_N}H_k\in U_R\) for every \(0\le k\le N\). Then \(\pi^{\Delta_N+v_\pi(N!)}\sum_{j=1}^N R_j*H_{N-j}\in U_R\). This bounds the displayed polynomial correction state. It does not bound a labelled integral certificate for its comparison with \(\widehat\kappa_N\).

The elementary commutator, Ward, and associator relations used in (10) have the explicit labelled sources cited there. This note has not compiled all normal-ordering and Gauss steps into one finite integral list of such circle labels for (23). Thus (23) is not an assertion of membership in the unsaturated integral presentation at the original two-coevaluation cost. It also does not identify ordinary fixed-algebra circles with physical permutation Fourier circles.

## Actual deck action and a labelled detector

On a deck bottom \(V_s\), (21) becomes

\[
\boxed{
o_m(\widehat\kappa_N-\mathfrak e_m)|_{V_s}
=\sum_{j=1}^{N}(-1)^j
\binom{4(n-s)/m}{j}\,o_m(H_{N-j})|_{V_s}.
}
\tag{24}
\]

At \(s=n\), every coefficient on the right is zero, recovering the original selected trace identity. Equation (24) retains the other deck bottoms explicitly. It is not an equality of the two actual states, nor an action identity on every higher seed grade: ordinary circles can act nontrivially above a bottom.

There is an actual detector for the first nonconstant coefficient of the whole family. The neutral weight-zero input is \(b=\mathbf1\), so (4) gives

\[
\mathsf M^\epsilon_{0,1}=L_1T,
\qquad
\Phi(L_1T)=2[\omega],
\qquad
\mathcal B^\epsilon_{0,1}=2h\mathbf1.
\tag{25}
\]

The middle equality follows directly from \([L_1,T]=2L_0\). A literal state version which also records a circle label is

\[
\begin{aligned}
u_1&=\operatorname{Res}_w(1+w)^2Y(\omega,w)\omega
=T\omega+4\omega,\\
\mathcal C_{0,0}(\omega,\mathbf1)
&=\operatorname{Res}_w\frac{(1+w)^2}{w^2}Y(\omega,w)\mathbf1
=T\omega+2\omega,\\
\boxed{u_1-2h\mathbf1
=\mathcal C_{0,0}(\omega,\mathbf1)
+2(\omega-h\mathbf1).}
\end{aligned}
\tag{26}
\]

This is equality of actual states, not merely of classes. On the actual seed vacuum deck \(V_0\), the circle term acts as zero and the remaining term acts as

\[
2(\lambda_0-h)=-\frac{2n}{m}\ne0.
\tag{27}
\]

For the ordered product of the two complete families, the coefficient of \(z^0y^1\) similarly has natural class \(4[\omega]\), whereas the fixed-weight compiled product gives \(4h[\mathbf1]\). With the representatives in (26), its literal difference is

\[
2\mathcal C_{0,0}(\omega,\mathbf1)
+4(\omega-h\mathbf1),
\tag{28}
\]

which acts on \(V_0\) as \(-4n/m\). These are nonzero generic-fiber detectors; no assertion that they are units at two or three is made.

The detector is for the whole family. It does **not** survive automatically after the original \(z^Ny^N\) minus \(z^{2N}y^0\) extraction. In particular, the ordinary vacuum functional cannot detect the complete correction in (21). If \(\beta_N\) retains the complete transfer's notation, its exact vacuum calculation gives

\[
\varepsilon_U\left(\sum_{k\ge0}H_ky^k\right)
=\beta_N y^N(1-y)^{-4h}.
\tag{29}
\]

Hence \(\varepsilon_U(H_{N-j})=0\) for every \(j\ge1\). Ordinary vacuum augmentation is multiplicative for \(*\), so the whole correction in (23) has zero ordinary vacuum component. No nonvanishing of the complete residual in (24) is concluded.

## Relative placement and remaining boundary

The same source calculation also keeps both placements of the relative scalar. Let \(\widehat t\) denote the class obtained by applying \(\Phi\) to \(\mathsf M^1_{h,h}-\mathsf M^1_{N,0}\). Then

\[
\boxed{
\widehat t
=[\mathfrak t_m]
+\sum_{j=1}^{h}(-1)^j
\binom{2(h-[\omega])}{j}
[\mathcal B^1_{h,h-j}],
\qquad
\mathfrak t_m=\mathcal B^1_{h,h}-\mathcal B^1_{N,0}.
}
\tag{30}
\]

Its second placement is unchanged for the same coefficient reason as (19). This relative identity is separate from the complete physical square (21), and supplies no license to discard its positive-level partners or stress-square contribution.

The complementary [second endpoint boundary](charged-second-endpoint-boundary.md) gives a finite identity for \(\mathfrak e_m\) retaining the actual \(J_N\) and the first finite circle-product source. The [neutral circle-product compiler](charged-neutral-circle-product.md), (3), (7)–(8), converts that particular product source into single circles; it does not compile (23). The new comparison here identifies the extra energy correction needed when the fixed-weight family is compared with the original complete sewing class on all deck bottoms. It leaves two precise requirements: a finite integral labelled relation for (23) at the retained source cost, and control of the complete lower-deck correction (24), including any cancellation in its original extraction. Neither a faithful-bottom argument, the low coefficient detector, nor a completion of the two separated tails supplies those requirements. The universal arithmetic conclusion remains unresolved.

## Author check

The signs and indices in (4) were rederived directly from (5) and the invariant-form mode adjoint. The \(a=0,i=1\) specialization gives exactly \(T\), \(L_1\), and (25); the original tensor specialization \(a=i=N\), with \(N\) even, gives the two sewing words (6) and (9) of the cited reduction. The finite convolution and exponent doubling in (21) were checked as polynomial identities through extraction degree six. The new file was read back for the distinction between an actual state identity, a generic Zhu-class identity, and a bottom action identity. No VOA-family experiment or re-audit of the frozen input was performed.
