# Ramified rational charge selector

Research date: 2026-10-27, continuing from clean commit `de5b177`. The [entry](../ENTRY.md) and current next step were reread in full. Finite ramification gives an explicit positive repair of the [pinned wild rational selector](unrestricted-wild-global-selector.md). The scalar extension of its selected order remains noncofinite, but reoptimization above the images of the **same finite seeds** gives a larger rounded order. Its denominator is obtained by removing the common divisor with the ramification index. Clearing the \(p\)-part of the original denominator suffices for full \(C_2\)-finiteness; clearing the whole denominator gives a self-dual character transform of the standard lattice order.

The construction retains the original conformal vector and every supplied coordinate operation. It applies to the explicit lattice target and its pinned rational functional. It does not provide a ramification bound or a cofinite construction for an arbitrary strongly rational holomorphic VOA.

## Actual scalar extension

Use the standard integral lattice VOA over \(R=\mathbb Z_{(p)}\), with positive-definite even unimodular charge lattice \(\Lambda\):

\[
L=\bigoplus_{\gamma\in\Lambda}L_\gamma,
\qquad L_\gamma=\mathcal M e^\gamma,
\qquad
\lambda=\frac aq\ell,
\qquad \gcd(a,q)=1,\quad q>0,
\tag{1}
\]

where \(\ell:\Lambda\to\mathbb Z\) is primitive. Let

\[
A=A_\lambda
=\bigoplus_\gamma p^{\lceil\lambda(\gamma)\rceil}L_\gamma,
\qquad
K=\{\gamma:\lambda(\gamma)\in\mathbb Z\}.
\tag{2}
\]

Fix the actual finite hull \(H\subseteq A\) from the unrestricted-selector construction: its seeds include the original \(\omega\), the paired states \(p^{\pm\lambda(\kappa_i)}e^{\pm\kappa_i}\) for a basis of \(K\), and suitably scaled finitely many generic strong generators.

Let \(R\subseteq R'\) be a finite extension of DVRs with uniformizer \(\varpi\), residue field \(k'\), and

\[
p=u\varpi^e,
\qquad e\ge1,
\qquad u\in(R')^\times.
\tag{3}
\]

Write \(L'=R'\otimes_RL\), \(H'=R'\otimes_RH\), and \(A'=R'\otimes_RA\). Flatness and multilinearity identify \(H'\) with the full \(R'\)-linear mode and coordinate hull of the original finite seed images. Each conformal grade remains finite free and full in the scalar-extended generic VOA.

For every integer \(b\), including negative \(b\), multiplication by \(u^b\) preserves an \(R'\)-lattice. Thus the scalar extension is literally

\[
\boxed{
A'=\bigoplus_\gamma
\varpi^{e\lceil\lambda(\gamma)\rceil}L'_\gamma.
}
\tag{4}
\]

An old paired seed in charge \(\kappa\in K\) becomes

\[
p^{\lambda(\kappa)}e^\kappa
=u^{\lambda(\kappa)}
\varpi^{e\lambda(\kappa)}e^\kappa.
\tag{5}
\]

The unit can be removed by \(R'\)-linear multiplication inside \(H'\), and the opposite unit cancels in its paired exponential product. No root of \(u\) is chosen or required.

## Reoptimization and its denominator

Define the replacement order

\[
\boxed{
C_e=\bigoplus_\gamma
\varpi^{\lceil e\lambda(\gamma)\rceil}L'_\gamma.
}
\tag{6}
\]

The ceiling inequality gives the actual all-grade inclusion

\[
H'\subseteq A'\subseteq C_e,
\qquad
\lceil et\rceil\le e\lceil t\rceil
\quad(t\in\mathbb R).
\tag{7}
\]

Every original mode adds charges, and \(\lceil e\lambda(\gamma+\eta)\rceil\le\lceil e\lambda(\gamma)\rceil+\lceil e\lambda(\eta)\rceil\), so (6) is mode-closed. Every supplied coordinate distribution preserves charge and \(L'\), hence preserves (6). Its charge-zero lattice is exactly \(\mathcal M'=R'\otimes_R\mathcal M\), so its vacuum normalization and original conformal vector are unchanged. These statements concern the actual scalar-extended multiplication and complete supplied coordinate action.

Put

\[
g=\gcd(q,e),
\qquad
q_e=\frac qg,
\qquad
a_e=\frac{ea}{g}.
\tag{8}
\]

Then \(a_e/q_e\) is reduced and \(e\lambda=(a_e/q_e)\ell\). Its integral-charge lattice is

\[
K_e=\{\gamma:e\lambda(\gamma)\in\mathbb Z\}
=\{\gamma:\ell(\gamma)\in q_e\mathbb Z\},
\qquad [\Lambda:K_e]=q_e.
\tag{9}
\]

The old finite-index lattice \(K\) is contained in \(K_e\). The original seed images (5) already pin \(e\lambda\) on \(K\), which determines it uniquely on \(\Lambda\otimes\mathbb Q\). Additional paired seeds on the larger lattice \(K_e\) are unnecessary.

## The same finite hull selects the replacement

The unrestricted first-difference theorem applies over \(R'\) with the paired costs \(e\lambda|_K\). The required base-change points are as follows.

* The [finite paired-seed projector](finite-paired-seed-charge-projection.md) uses integral Schur identities and binomial digits in the prime field \(\mathbb F_p\subseteq k'\). Its unit-resultant lift works over \(R'\). Thus every competitor \(B\supseteq H'\) splits by charge, and its exponential bottom costs satisfy \(f_B(\gamma)\ge\lceil e\lambda(\gamma)\rceil\).
* The [exact neutral quotient and lower-product annihilator](unrestricted-wild-global-selector.md#the-exact-neutral-full-quotient) base-change to \(R'\) and \(k'\). At a prime-power weight the annihilator is still spanned by \(\alpha_i(-1)^m\mathbf1\). A nonzero coefficient in \(k'\) is detected by the corresponding dual basis charge, so extending the residue field causes no loss of the neutral ground-eigenvalue test.
* The [finite-weight charge return](finite-weight-charge-return.md) is an integral identity. After base change it still uses labels whose weights do not exceed the oscillator weight, strictly below the total weight of a nonzero charge state.

These are exactly the inputs of the existing first-difference proof. Consequently, for every normalized graded fully coordinate-stable order \(B\supseteq H'\),

\[
B_j=(C_e)_j\quad(j<m)
\quad\Longrightarrow\quad
B_m\subseteq(C_e)_m.
\tag{10}
\]

Since (6) is itself a competitor, (10) proves

\[
\boxed{
C_e\text{ is the unique unrestricted lexicographic grade-index optimum above }H'.
}
\tag{11}
\]

All indices in (11) are measured over the same \(H'\). The assertion uses the original finite seed images, not a newly chosen starting hull. It also applies to the smaller competitor class above \(A'\), because \(A'\subseteq C_e\).

There is a stronger inclusion statement for that smaller class. Every overorder \(B\supseteq A'\) contains the whole neutral lattice \(\mathcal M'\). The finite-weight return is then available at every oscillator weight; combined with the pinned bottom bound, it gives \(B_\gamma\subseteq\varpi^{\lceil e\lambda(\gamma)\rceil}L'_\gamma\) in all grades. Therefore

\[
\boxed{C_e\text{ is the largest normalized coordinate overorder of }A'.}
\tag{12}
\]

## Full quotient after ramification

First consider the untouched scalar extension (4). Full negative-product relations commute with scalar extension:

\[
\mathcal C_2(A')=R'\otimes_R\mathcal C_2(A),
\qquad
A'/\mathcal C_2(A')
\cong R'\otimes_R(A/\mathcal C_2(A)).
\tag{13}
\]

Indeed, every actual mode is bilinear and every tensor input is a finite sum of pure tensors. Flatness identifies the displayed relation submodule inside \(A'\). When \(p\mid q\), the old divided-power quotient therefore gives

\[
\boxed{
(A'/\mathcal C_2(A'))\otimes_{R'}k'
\twoheadrightarrow\Gamma_{k'}(x).
}
\tag{14}
\]

Thus scalar extension alone leaves the old selected model noncofinite, at every finite ramification index.

For the replacement (6), the exact tame/wild classification instead uses \(q_e\):

\[
\boxed{
C_e/\mathcal C_2(C_e)\text{ is finite over }R'
\iff p\nmid q_e
\iff p^{v_p(q)}\mid e.
}
\tag{15}
\]

Here is the actual construction on the finite side. If \(p\nmid q_e\), then \(q_e\) is a unit of \(R'\). From \(q_e\Lambda\subseteq K_e\) and \(S_{q_e\alpha}(t)=S_\alpha(t)^{q_e}\), the coefficient recursion

\[
h_n(q_e\alpha)
=q_e h_n(\alpha)
+P_n(h_1(\alpha),\ldots,h_{n-1}(\alpha))
\tag{16}
\]

proves \(\mathcal S_{K_e,R'}=\mathcal M'\). The integral-charge suborder of \(C_e\) is a character rescaling of \(V_{K_e,R'}\). Its \(q_e\) charge-coset summands are the actual rescaled standard modules \(V_{K_e+\gamma,R'}\). The [primitive lattice and integral-module reduction](rational-charge-model-approximation.md#cofiniteness-from-primitive-exponential-products) gives finite relative full negative-product quotients for these finitely many modules. Their relations are actual full \(\mathcal C_2(C_e)\)-relations, proving finiteness before reduction. No factorial or nonunit is divided in (16).

If \(p\mid q_e\), the [wild rational symbol](wild-rational-charge-order.md#the-full-negative-product-relation), with uniformizer \(\varpi\) and residue field \(k'\), gives a surjection from the full special-fiber quotient of \(C_e\) onto \(\Gamma_{k'}(x)\). This proves the other direction of (15).

Consequently a residue-field extension, or a ramification index prime to \(p\), cannot repair a wild denominator. A sufficiently ramified extension followed by the explicit enlargement (6) does repair it while retaining every original seed image.

## Exact pairing conductor

Measure all conductors here in powers of \(\varpi\). Charge-perfectness of the standard form gives

\[
(C_e^\#)_\gamma
=\varpi^{\lfloor e\lambda(\gamma)\rfloor}L'_\gamma,
\qquad
\lceil e\lambda(\gamma)\rceil-\lfloor e\lambda(\gamma)\rfloor
=\mathbf1_{\{q_e\nmid\ell(\gamma)\}}.
\tag{17}
\]

Primitivity of \(\ell\) makes the resulting uniform dual conductor exact:

\[
\boxed{
\delta(C_e)=
\begin{cases}0,&q\mid e,\\1,&q\nmid e,
\end{cases}
\qquad
\delta(A')=
\begin{cases}0,&q=1,\\e,&q>1.
\end{cases}}
\tag{18}
\]

These are also the minimum possible conductors above \(H'\). If \(q_e>1\), exact charge splitting and the pinned bottom inequality give \(f_B(\gamma)+f_B(-\gamma)\ge1\) for a charge with nonintegral \(e\lambda(\gamma)\), excluding a self-dual competitor. Formula (6) attains conductor one. If \(q_e=1\), it is self-dual. Thus conductor minimization followed by global index optimization selects the same \(C_e\).

When \(q\mid e\), the function \(e\lambda:\Lambda\to\mathbb Z\) is additive, and

\[
\Theta_e(fe^\gamma)=\varpi^{e\lambda(\gamma)}fe^\gamma
\tag{19}
\]

is an actual charge-character automorphism of the generic VOA. It preserves every original product, the invariant form, \(\omega\), and every coordinate operation, and sends \(L'\) onto \(C_e\). This gives the self-dual and cofinite model directly, without any choice of a fractional power of \(u\).

## Exact enlargement and index gain

For a charge \(\gamma\), put

\[
\Delta_e(\gamma)
=e\lceil\lambda(\gamma)\rceil
-\lceil e\lambda(\gamma)\rceil\ge0.
\tag{20}
\]

It is zero when \(\lambda(\gamma)\) is integral. If its fractional part is \(j/q\), \(1\le j<q\), then

\[
\Delta_e(\gamma)=e-\left\lceil\frac{ej}{q}\right\rceil.
\tag{21}
\]

All these fractions occur because \(\ell\) is primitive and \(a/q\) is reduced. Hence the least uniform exponent carrying the replacement back into the old scalar extension is

\[
\boxed{
\min\{d\ge0:\varpi^d C_e\subseteq A'\}
=e-\left\lceil\frac eq\right\rceil
=\left\lfloor\frac{e(q-1)}q\right\rfloor.
}
\tag{22}
\]

For \(q=1\) the value is zero. In general it is at most \(e-1\), and \(A'\subsetneq C_e\) exactly when \(q>1\) and \(e>1\). Thus a nontrivial ramified scalar extension of a nonintegral rational rounded order ceases to be inclusion-maximal; (12) supplies its largest replacement.

In the original \(p\)-valuation this also gives \(pC_e\subseteq A'\subseteq C_e\): one power of \(p\) always carries the replacement back into the old scalar extension. That relative \(p\)-exponent is exactly one when the inclusion is strict, although the required ramification index need not have a uniform bound.

Let \(d_{h,\gamma}=\operatorname{rank}_{R'}(L'_\gamma)_h\), interpreted as zero below the charge bottom. The complete finite-grade quotient is

\[
\boxed{
(C_e)_h/A'_h
\cong
\bigoplus_\gamma
\left(R'/\varpi^{\Delta_e(\gamma)}R'\right)^{d_{h,\gamma}}.
}
\tag{23}
\]

Only finitely many charges occur at a fixed \(h\). Therefore the gain in the common-hull index is

\[
\begin{aligned}
i_h(C_e)
&=e\,i_h(A)
+\sum_\gamma d_{h,\gamma}\Delta_e(\gamma),\\
i_h(A)&=\operatorname{length}_R(A_h/H_h),
\qquad
i_h(C_e)=\operatorname{length}_{R'}((C_e)_h/H'_h).
\end{aligned}
\tag{24}
\]

The factor \(e\) follows from the elementary divisors of \(A_h/H_h\), since \(p^bR'=\varpi^{eb}R'\). The residue degree does not enter this length formula.

For an equivalent Gram expression, define

\[
D_h(r)=\sum_{\gamma:\,r\nmid\ell(\gamma)}d_{h,\gamma}.
\tag{25}
\]

Opposite charges have the same rank, and

\[
\Delta_e(\gamma)+\Delta_e(-\gamma)
=e\mathbf1_{\{q\nmid\ell(\gamma)\}}
-\mathbf1_{\{q_e\nmid\ell(\gamma)\}}.
\tag{26}
\]

Consequently

\[
\boxed{
2\operatorname{length}_{R'}((C_e)_h/A'_h)
=eD_h(q)-D_h(q_e).
}
\tag{27}
\]

The two terms on the right are exactly the old and new grade-wise Gram determinant valuations. If \(q>1\) and \(e>1\), the first strict improvement occurs at

\[
h_*=
\min_{\gamma:\,q\nmid\ell(\gamma)}\frac{(\gamma,\gamma)}2.
\tag{28}
\]

Below that grade the lattices agree. At that grade an opposite nonintegral-charge pair contributes a positive gain by (26), and its oscillator descendants give a positive gain in every later grade.

## A finite choice of ramification

Write \(q=p^s q_0\) with \(p\nmid q_0\). The smallest possible positive ramification index yielding a cofinite replacement is \(e=p^s\). It leaves denominator \(q_e=q_0\), so it need not give self-duality. The smallest positive index giving self-duality is \(e=q\).

Each choice is realized explicitly by the Eisenstein extension

\[
R_e=R[\varpi]/(\varpi^e-p),
\qquad
\varpi^e=p.
\tag{29}
\]

This is a finite totally ramified DVR of degree \(e\), with residue field \(\mathbb F_p\). For \(e=q\), the output is especially simple:

\[
C_q=\bigoplus_\gamma
\varpi^{a\ell(\gamma)}L'_\gamma,
\qquad
\varpi^{q-1}C_q\subseteq A'\subseteq C_q.
\tag{30}
\]

The left exponent is exact when \(q>1\). Thus the finite rational pinning data provide an explicit finite extension, an actual self-dual cofinite replacement, and a uniform conductor for its inclusion over the old scalar extension.

## Dependence on the finite hull

Fix the same target \(V_{E_8^{\oplus3}}\), the same prime \(p\), and the same primitive \(\ell\). For each \(r\ge1\), take \(\lambda_r=\ell/p^r\) and the corresponding finite paired seed hull \(H_r\). Its reoptimized scalar extension has reduced denominator

\[
q_{r,e}=p^{\max(r-v_p(e),0)}.
\tag{31}
\]

By (15), that selected order is cofinite exactly when \(p^r\mid e\); in this pure prime-power case it is then also self-dual. The least successful positive ramification index is \(p^r\), which is unbounded as the finite hull varies.

Thus no ramification bound depending only on the generic VOA and the residue prime guarantees cofiniteness of the reoptimized selector above **every** finite starting hull. Every individual \(H_r\) nevertheless has the explicit finite successful extension (29). This separates a finite construction for each specified hull from a uniform bound over arbitrary hulls in one fixed target. It does not assert that every possible cofinite order above \(H_r\) must be a selected order, or exclude a different competitor with a smaller index profile.

## Contraction and Galois stability

Let \(F=\mathbb Q\) be the original generic field. For a coefficient \(c\in F^\times\), normalized valuations satisfy

\[
\begin{aligned}
v_{\varpi}(c)\ge\lceil e\lambda(\gamma)\rceil
&\iff e\,v_p(c)\ge\lceil e\lambda(\gamma)\rceil\\
&\iff v_p(c)\ge\lceil\lambda(\gamma)\rceil.
\end{aligned}
\tag{32}
\]

The second equivalence uses the fact that \(v_p(c)\) is an integer. Apply it coefficientwise in an \(R\)-basis of each standard charge and oscillator block. This gives the exact contraction

\[
\boxed{C_e\cap V_{\Lambda,F}=A_\lambda.}
\tag{33}
\]

In particular, even a self-dual cofinite replacement with \(q\mid e\) contracts to the original noncofinite order when \(p\mid q\).

If the extension is chosen Galois as a valued extension, with group \(G\) preserving \(R'\) and generic fixed field \(F\), then \(\sigma(\varpi)/\varpi\in(R')^\times\) for every \(\sigma\in G\). Each charge lattice in (6) is therefore \(G\)-stable. Equations (7), (22), and (33) give, when \(q>1\) and \(e>1\),

\[
\boxed{
C_e^G=A_\lambda,
\qquad
R'\otimes_R C_e^G=A'\subsetneq C_e.
}
\tag{34}
\]

For an arbitrary chosen prime in a finite Galois number-field extension, the same stability statement holds for its decomposition group; one should not assume that every global Galois automorphism preserves that chosen valuation ring.

For the pinned family \(q=p^r\), \(r\ge1\), an explicit Galois realization is \(R'=R[\zeta_{p^{r+1}}]\), with uniformizer \(\zeta_{p^{r+1}}-1\) and ramification index \(e=p^r(p-1)\). Indeed, the shifted cyclotomic polynomial has constant coefficient \(p\) and reduces modulo \(p\) to \(T^{p^r(p-1)}\), so it is Eisenstein. Its ring is a DVR, and every cyclotomic automorphism preserves it. Here \(q\mid e\), so (34) is an actual Galois-stable self-dual cofinite model whose invariant order is the original wild one.

Thus Galois stability of this ramified lattice does not identify it with scalar extension of its contraction. In a ramified extension, a group action alone is weaker than a full faithfully flat descent datum. There is no contradiction with descent of a genuinely base-changed full quotient: (13) applies to \(A'\), whereas the cofinite quotient belongs to the strictly larger actual order \(C_e\).

## Successive extension and its limit

Suppose \(R'\subseteq R''\) has relative ramification index \(f\), and write \(\psi\) for a uniformizer of \(R''\). Repeating the same construction gives

\[
R''\otimes_{R'}C_e
\subseteq C_{ef},
\qquad
q_{ef}=\frac{q_e}{\gcd(q_e,f)},
\tag{35}
\]

and the exact relative enlargement conductor is

\[
f-\left\lceil\frac f{q_e}\right\rceil.
\tag{36}
\]

Once the cumulative ramification is divisible by \(q\), the selected order is self-dual and further extensions require no enlargement. Once it is divisible by \(p^s\), its replacement is already cofinite. No infinite extension is needed for either result when the appropriate finite index is chosen.

For comparison, let cumulative indices \(e_n\mid e_{n+1}\) tend to infinity. Normalize valuations by \(v(p)=1\). The charge thresholds of the successive selected orders are

\[
\frac{\lceil e_n\lambda(\gamma)\rceil}{e_n}
\searrow\lambda(\gamma),
\qquad
0\le
\frac{\lceil e_n\lambda(\gamma)\rceil}{e_n}
-\lambda(\gamma)<\frac1{e_n}.
\tag{37}
\]

In the union valuation ring, with value group \(G=\bigcup_n e_n^{-1}\mathbb Z\), the direct-limit charge coefficient module is the fractional ideal \(I_{\lambda(\gamma)}=\{c:v(c)\ge\lambda(\gamma)\}\). If \(\lambda(\gamma)\notin G\), equality cannot occur, the ideal has no least valuation, and it is not finitely generated. In particular, a tower of only \(p\)-power ramification with \(q_0>1\) reaches cofinite finite-stage replacements but never the exact self-dual threshold; its direct limit has nonprincipal charge-ground modules. This limit lies outside the finite-free DVR-order setting. The finite denominator-clearing construction (29)–(30) avoids that loss of structure.
