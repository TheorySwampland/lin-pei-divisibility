# Ten-block divisibility at charge 168

Every actual holomorphic simple-current extension of \(U_8\otimes U_{16}^{\otimes10}\) satisfies

\[
\boxed{12\mid\dim V_7.}
\tag{1}
\]

The [ten-block reduction](ten-block-charge168-reduction.md) and its two even certificates already remove every support except dimension 59. This note proves that its remaining odd coefficient also vanishes. The proof uses the [exact integral-symbol model](ten-block-charge168-reduction.md#algebra-for-the-odd-coefficient), the [local phase factorization](ten-block-charge168-odd-symbol.md#exact-local-factorization), and the [cubic variation certificate](ten-block-charge168-frame-variation.md). A final pair of finite identities is saved below.

The full exploration entry and Markdown skill were read for this continuation. Synthetic local symbol replacements are used only inside the proved integral algebra; they are not asserted to be actual module characters or VOA automorphisms.

## Remaining actual coefficient

For fixed charge-sixteen coordinate \(f\), the primary reduction gives

\[
K_f=L\cap\{x_f=0,\ x_i\in E_i\ (i\ne f)\},
\qquad \dim K_f\ge59.
\]

It removes the invariant fully active core by actual weighted quotient transfer, and removes the collective charge-eight half-weight sector by the actual conformal trace. The surviving one-\(J\) and one-vacuum corrections obey

\[
\dim V_7\equiv\sum_{f=1}^{10}(T_f+W_f)\pmod4,
\qquad
T_f+W_f\equiv-2^{-29}\sum_{K_f}A_f\pmod4.
\tag{2}
\]

Use the valid five-choice symmetrization of the vacuum numerator. A correction with \(\dim K_f\ge60\) already vanishes. On a support \(K=K_f\) of dimension 59, write its full actual symbol as \(\widehat A=\lambda(A)+t\mu(A)\). The degree-58 certificate gives

\[
T_f+W_f\equiv2[X_1\cdots X_{59}]\mu(A)\pmod4.
\tag{3}
\]

All source symbols must be pulled back by the actual XOR rule before taking \(\mu\). It remains to prove \(\mu(A)_{59}=0\).

## Hyperbolic local replacement

Choose seven hyperbolic pairs \(u_{ij},v_{ij}\), \(1\le j\le7\), in each of the nine active residual quadratic spaces. These spaces have plus type. In the source integral-symbol algebra put

\[
p_{ij}=u_{ij}v_{ij},\qquad
\mathcal X_i'=e_1(p_i),\quad
\mathcal Y_i'=e_2(p_i),\quad
\mathcal Z_i'=e_4(p_i).
\tag{4}
\]

Each \(p_{ij}\) squares to zero because \(p_{ij}^2=t^2p_{ij}=0\). The three elementary polynomials in (4) also square to zero, and

\[
(1+\mathcal X_i')(1+\mathcal Y_i')(1+\mathcal Z_i')
=\prod_{j=1}^7(1+p_{ij})
=\widehat{(-1)^{q_{R,i}}}.
\tag{5}
\]

The last equality is exact: on one hyperbolic pair, \((-1)^{uv}=1-2uv\) has symbol \(1+uv\).

Transport the actual local lifts \(\mathcal X_i,\mathcal Y_i,\mathcal Z_i\) into these hyperbolic coordinates using actual XOR pullback. Their even parts equal those in (4). Their possible odd degrees are respectively \(1,3\), \(3,5\), and \(7,9\). The degree-one part of \(\mathcal X_i\) is zero, since the hyperbolic quadratic function has no linear term. Comparing their common exact phase with (5), exactly as in the frame-variation proof, gives

\[
\mathcal X_i-\mathcal X_i'=ta_i,\quad
\mathcal Y_i-\mathcal Y_i'=ta_i(1+x_i),\quad
\mathcal Z_i-\mathcal Z_i'=ta_i y_i(1+x_i),
\tag{6}
\]

where \(a_i\) is a cubic exterior form in that fourteen-dimensional source and \(a_i y_i z_i=0\).

The cubic variation certificate used only these degree shapes, the common phase, and this same-source annihilator. It did not require the difference to arise from a literal group action. It therefore proves that replacing all nine actual triples by (4) leaves \(\mu(A)_{59}\) unchanged, with the charge-eight map held fixed. This remains true after arbitrary actual XOR pullback.

The replacements are pure even only in their source coordinates. Their images on \(K\) can have odd terms, and these are retained below.

## Total phase lemma

Also choose five hyperbolic pairs \(r_j,s_j\) in the charge-eight space and put \(p_{8,j}=r_js_j\). There are sixty-eight pair products in total: sixty-three from the residual spaces and five from the charge-eight space. Let \(G_k\) be the elementary polynomial of degree \(k\) in all of them, pulled back to \(K\).

Total singularity gives the exact phase identity

\[
\sum_{k=0}^{68}G_k
=\prod(1+p)
=1.
\tag{7}
\]

For \(k>0\), the even part is \(\gamma_k\) of the sum of all local alternating forms, and hence zero. Thus each such \(G_k\) is divisible by \(t\), and \(G_aG_b=0\) for \(a,b>0\). The exact elementary-product rule for square-zero variables is

\[
G_aG_b=\binom{a+b}{a}G_{a+b}.
\tag{8}
\]

If \(k\) has at least two nonzero binary digits, split those digits into two disjoint nonempty groups. The resulting binomial coefficient in (8) is odd, so \(G_k=0\).

Before pullback, each monomial of \(G_k\) is a product of \(2k\) distinct source coordinates. Under the XOR rule its odd part can have degrees only \(2k-1\), from one collision, and \(2k+1\), from one quadratic parity term. This statement is about the actual pulled-back symbol, not an assumption that the image remains pure even.

Among the surviving power-of-two indices, only \(k=1\) and \(k=2\) have a shared possible odd degree, namely three. Every possible odd degree of a higher power of two is unique in (7). Separating ordinary exterior degrees in (7) therefore gives

\[
\boxed{
G_1=G_2=t\theta,\qquad G_k=0\ (k\ge3),
\qquad \deg\theta=3.
}
\tag{9}
\]

This argument does not set the cubic \(\theta\) itself to zero.

Use \(z\) as a formal generating parameter, distinct from \(t\). Let \(\mathcal G_k\) be the elementary polynomial in the sixty-three residual pair products alone, and let \(\mathcal D_a\) be that in the five charge-eight pair products. Since every pair product squares to zero,

\[
\left(\sum_{a=0}^5\mathcal D_a z^a\right)^2=1.
\]

Equation (9) consequently gives the exact identities on \(K\)

\[
\boxed{
\mathcal G_k=\mathcal D_k+t\theta(\mathcal D_{k-1}+\mathcal D_{k-2}),
}
\tag{10}
\]

with \(\mathcal D_a=0\) outside \(0\le a\le5\). In particular,

\[
\mathcal G_6=t\theta(\mathcal D_5+\mathcal D_4),\qquad
\mathcal G_8=\mathcal G_{16}=0,
\]

\[
\mathcal G_5+\mathcal D_5=t\theta(\mathcal D_4+\mathcal D_3).
\tag{11}
\]

The correction in the second line must be retained. Equality of the even parts of \(\mathcal G_5\) and \(\mathcal D_5\) alone would miss it.

## Exact secondary expression

Write \(x_i,y_i,z_i\) for the three even polar generators of the residual forms, and \(\Gamma_a\) for the divided power of their total alternating form. Its actual value is also the degree-\(a\) divided power of the charge-eight form. Define the symmetric orbit sums

\[
\beta_{24}=O_{(0,1^4,5^4)},\qquad
\beta_{25}=O_{(0,1^4,5^3,6)}+O_{(0,1^3,2,5^4)}.
\]

The \(\Gamma_6\) multipliers in the saved weight-29 and weight-30 certificates are

\[
R_{23}=O_{(2^4,3^5)},\qquad
R_{24}=O_{(1^2,3^6,4)}+O_{(0,3^8)}.
\tag{12}
\]

Those full formal certificates are

\[
P_{29}=T_{29}+\Gamma_5\beta_{24}
=\Gamma_6R_{23}+\Gamma_8S_{21}+\Gamma_{16}U_{13},
\]

\[
P_{30}=T_{30}+\Gamma_5\beta_{25}
=\Gamma_6R_{24}+\Gamma_8S_{22}+\Gamma_{16}U_{14}.
\tag{13}
\]

The hyperbolic replacements satisfy the same square-zero generator algebra, so (13) holds there exactly with \(\Gamma_k\) replaced by the residual pair polynomial \(\mathcal G_k\), before as well as after pullback.

In the ten charge-eight source coordinates, its actual vacuum symbol is

\[
D_8=\widehat{32\delta_8}
=\prod_{j=1}^5\bigl(r_js_j+t(r_j+s_j)\bigr)
=\mathcal D_5+t\eta,
\qquad \eta=e_9(r_1,s_1,\ldots,r_5,s_5).
\tag{14}
\]

Thus the replaced numerator has a pure-even source part \(F\) and a part \(t\eta B\). Only source weights 29 and 30 in \(F\) can contribute odd degree 59 after pullback. Its corresponding homogeneous pieces satisfy

\[
F_{29}=P_{29}+(\mathcal G_5+\mathcal D_5)\beta_{24},
\qquad
F_{30}=P_{30}+(\mathcal G_5+\mathcal D_5)\beta_{25}.
\tag{15}
\]

Only the weight-25 component \(\beta_{25}\) of \(B\) contributes to odd degree 59; \(t\eta\) pulls back as \(t\) times an ordinary exterior nine-form. Substituting (11) into (13)--(15) and separating degrees gives

\[
\boxed{
\mu(A)_{59}
=\theta C_{28}+\eta\beta_{25},
}
\tag{16}
\]

\[
\boxed{
C_{28}=
\Gamma_5R_{23}+\Gamma_4R_{24}
+\Gamma_4\beta_{24}+\Gamma_3\beta_{25}.
}
\tag{17}
\]

The forms \(\theta\) and \(\eta\) in (16) have different origins: \(\theta\) is the cubic from the total pulled-back phase, while \(\eta\) is the pullback of the charge-eight source nine-form. All factors already multiplied by \(t\) use ordinary exterior multiplication. Since \(\mathcal G_6\), \(\mathcal G_8\), \(\mathcal G_{16}\), and \(\mathcal G_5+\mathcal D_5\) have zero even part on \(K\), neither collisions with a remaining even multiplier nor its odd part supply an additional term.

## Two finite identities

The final identities in the nine-slot square-zero polar algebra are

\[
\boxed{
C_{28}\in(\Gamma_6,\Gamma_8,\Gamma_{16}),
\qquad
\beta_{25}\in(\Gamma_1,\Gamma_2,\Gamma_4,\Gamma_8,\Gamma_{16}).
}
\tag{18}
\]

The [compact certificate data](ten-block-charge168-odd-certificate.json) gives nine multiplier orbits for the first identity, distributed as \(1,5,3\), and nineteen for the second, distributed as \(2,3,6,7,1\). Each entry is a sorted nine-tuple specifying an orbit sum with coefficient one.

These are exact polynomial identities, verified on all symmetric output orbits. For an output exponent tuple \(b\), a source exponent \(a_i\) is allowed in slot \(i\) exactly when \(a_i\) is a binary submask of \(b_i\). The complementary exponent in the \(\Gamma_k\) factor is then unique, and the weight difference fixes their total. Counting assignments of the source multiset to the nine labeled output slots proves every coefficient, without an orbit-size factor.

The [independent replay](ten_block_charge168_odd_certificate_check.py) checks all 441 output orbits of weight 28 and all 379 of weight 25. It derives (17) from the displayed source orbit sums and uses no discovery matrix. Their target supports contain twelve and two orbits, respectively.

The total residual polar form has rank at most ten, so \(\Gamma_6=\Gamma_8=\Gamma_{16}=0\); the first identity kills \(\theta C_{28}\). For the second term, \(\eta\) and every positive \(\Gamma_a\) come from the same ten-dimensional charge-eight source. Their exterior degree is \(9+2a>10\), so

\[
\eta\Gamma_a=0\qquad(a\ge1).
\tag{19}
\]

This remains true after arbitrary pullback. The second identity therefore kills \(\eta\beta_{25}\). Equations (16)--(19) prove \(\mu(A)_{59}=0\).

## Divisibility and scope

Every minimal-support correction in (3) is now zero modulo four. The earlier even-boundary certificate and filtration cover all larger supports. Equation (2) gives \(4\mid\dim V_7\), and the established framed factor three proves (1).

Together with the previously proved mixed range, this covers every mixed \(U_8/U_{16}\) presentation at charge 168. It also proves the full Lin--Pei target at every charge for all feasible \(N\le11\): the only previously uncovered case with \(N=10\) was \((n,M,N)=(7,1,10)\), while \(N=11\) was already covered. This statement does not assert that every framed VOA admits such a mixed presentation or settle the universal conjecture.

The separate [geometric comparison theorem](odd-third-boundary-completion.md) proves the larger uniform range \(N\le n+3\) for odd \(n\). The present proof is retained as an independent algebraic derivation of its first new case; it does not use that geometric completion.

## Verification

Run the new certificate replay from the repository root:

    uv run research/lin-pei-divisibility/work/ten_block_charge168_odd_certificate_check.py

The research lead and the u16_pair_review agent independently passed the complete saved theorem, including the actual correction bridge, hyperbolic replacement, total phase lemma, exact passage to (16), final annihilation, and stated corollaries. A separate reader independently derived the full source-phase and secondary-symbol argument. The reed_muller_review agent passed the saved certificate identities and their scope. The author independently replayed all 820 final certificate coefficients using ordinary integer assignment counts; a separate reader used Frobenius expansion without importing the saved checker and found zero mismatches. Both saved certificate checks pass.
