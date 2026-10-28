# The integral order-four Tate source

Research date: 2026-10-28. A genuine cyclic fourth-power operation exists on the now-available integral VOA seed and retains an \(R/4R\) layer. Applied to the original mixed coevaluation source, cyclic contraction sends its distinguished class to \(D\bmod4R\). A fixed quadratic function of that class is exactly the marked obstruction \(nq(t)=n^2D^2/24\bmod R\), including its possible order-eight value before the weaker genus-two premise. This constructs an actual finite source for the second dyadic bit; it does not prove that bit vanishes.

Two tempting source nullity claims fail. The bare cyclic fourth power of the coevaluation has exact additive order four for every nonzero critical grade, even when the target holds. Also, the canonical completion of the four-leg alternating primal-dual source from its automatic \(C_2\) symmetry to \(C_4\) is induced and has Tate cohomology killed by two. A holomorphic relation must therefore control a selected cyclic contraction or add a genuinely new marked source correction.

The companion [Pontryagin construction](dyadic-pontryagin-operation.md) gives a second operation directly on the complete trace map. Its selected evaluation is \(2\mathcal T_2\bmod4R\), and on the unresolved odd-\(n\) branch its quarter is \(q(t)\). All new calculations here are author derivations awaiting independent review. No unitarity, perfect seed, simple special fiber, or flat integral Zhu reduction is assumed.

## Arithmetic setting

Use the [arithmetic specialization](arithmetic-finite-presentation.md) and [global conformal model](conformal-dvr-seed.md) to replace the original eligible VOA by an eligible number-field representative with the same entire character. Localize its integral seed at a prime over two and apply the [even replacement](discriminant-quadratic.md#an-even-grade-two-seed-can-be-arranged) once. Write \(R\) for the resulting characteristic-zero DVR, \(K\) for its fraction field, and \(S\) for this replaced seed, with \(M=S_2\). Every grade is finite free, all modes and divided Möbius operators preserve \(S\), the conformal vector belongs to \(S\), and the normalized invariant form \(B\) is integral.

Set

\[
P=S_n,\qquad D=\operatorname{rank}_R P,\qquad
P^\#=\{x\in V_n:B(x,P)\subseteq R\},\qquad
E=P\otimes_RP^\#\simeq\operatorname{End}_R(P).
\tag{1}
\]

The last identification sends \(p\otimes\alpha\) to \(v\mapsto B(\alpha,v)p\). It uses the original invariant pairing to identify the dual module with the ordinary dual of \(P\); it does not assert \(P=P^\#\). The original complete coevaluation is

\[
\mathsf c=\sum_i e_i\otimes e^i\in E,
\qquad \mathsf c\longleftrightarrow I_P.
\tag{2}
\]

Retain the complete divided-descendant map \(\Phi:E\to M^\#\) from the [discriminant trace construction](discriminant-trace.md). Its actual OPE identity is

\[
\Phi(\mathsf c)=\tau=\frac D{12}\omega,
\qquad t=\tau+M,
\qquad nq(t)=\frac{n^2D^2}{24}\bmod R.
\tag{3}
\]

All the arithmetic scalars in this note transfer to the original VOA because \(n\) and \(D\) do. The source tensors belong to the arithmetic representative; equality of characters does not identify its OPE tensors with those of the original VOA.

## Genuine cyclic tensor operation

For a finite free \(R\)-module \(A\), let \(g=(1234)\) rotate the factors of \(A^{\otimes4}\), and put

\[
Q_4(A)=\widehat H^0(C_4,A^{\otimes4})
=\frac{(A^{\otimes4})^{C_4}}{N_4(A^{\otimes4})},
\qquad N_4=1+g+g^2+g^3.
\tag{4}
\]

This is Kaledin's \(Q_2\) at the prime two, with the subscript in (4) instead recording the group order. Its relation to polynomial Witt vectors is developed in [Kaledin, arXiv:1602.04254v3, §§2.1–2.3](https://arxiv.org/html/1602.04254v3). The more general cyclic tensor and ghost-map framework appears in [Dotto–Krause–Nikolaus–Patchkoria, arXiv:2312.12971v1, §1](https://arxiv.org/html/2312.12971v1). The elementary calculations below need neither a perfect residue field nor an unramified \(R\).

Choose a basis \(a_1,\ldots,a_d\) of \(A\). Its tensor words have cyclic orbit length one, two, or four. An orbit sum of length \(\ell\) is multiplied by \(4/\ell\) under the norm from a single word. Consequently

\[
\boxed{
Q_4(A)\simeq
\bigoplus_i (R/4R)\,d_i
\ \oplus\!
\bigoplus_{i<j}(R/2R)\,z_{ij},
}
\tag{5}
\]

where

\[
d_i=[a_i^{\otimes4}],\qquad
z_{ij}=[a_i\otimes a_j\otimes a_i\otimes a_j
+a_j\otimes a_i\otimes a_j\otimes a_i].
\tag{6}
\]

Length-four orbit sums are norms and vanish. The decomposition is a basis calculation, not a canonical splitting into functors. The same orbit calculation gives

\[
\widehat H^1(C_4,A^{\otimes4})=0.
\tag{7}
\]

Indeed on a transitive orbit lattice the norm kernel consists of coefficient vectors with zero sum, which are the image of \(1-g\). Thus odd Tate vanishing is automatic for this tensor-permutation source and imposes no new condition on \(d\).

The actual fourth-power map is nonlinear:

\[
\delta_4(a)=[a^{\otimes4}],\qquad
\delta_4(a+b)-\delta_4(a)-\delta_4(b)
=[a\otimes b\otimes a\otimes b
+b\otimes a\otimes b\otimes a].
\tag{8}
\]

To prove (8), expand the left side into the fourteen mixed words. Every mixed necklace has length four except the alternating necklace displayed on the right. Its class has order dividing two. Formula (8) retains the carry that is discarded by treating the fourth power as an additive mod-two operation.

## The relative order-two operation loses the extension

Put \(H=\langle g^2\rangle\simeq C_2\). In \(\widehat H^0(H,A^{\otimes4})\), only the words \(a_i a_j a_i a_j\) remain, with coefficients in \(R/2R\). The quotient \(C_4/H\) exchanges \(i,j\). Restriction from (4) sends

\[
d_i\longmapsto a_i a_i a_i a_i\bmod2,
\qquad z_{ij}\longmapsto a_i a_j a_i a_j+a_j a_i a_j a_i\bmod2.
\tag{9}
\]

It surjects onto the \(C_4/H\)-invariants and has kernel generated by the \(2d_i\). Corestriction sends the diagonal word to \(2d_i\) and sends one off-diagonal word to \(z_{ij}\). Passing further to the Tate quotient for \(C_4/H\) therefore gives

\[
Q_4(A)\longrightarrow
\widehat H^0\!\left(C_4/H,\widehat H^0(H,A^{\otimes4})\right)
\simeq(R/2R)^d,
\tag{10}
\]

whose kernel is generated by all \(2d_i\) and all \(z_{ij}\). In particular, the surviving order-four extension in (5) is not recovered by the two successive ordinary degree-zero Tate quotients in (10). This statement is about those quotients, not a claim about the full derived iterated Tate construction.

## An actual Tate vertex algebra

Apply the same construction grade by grade to the actual tensor VOA \(S^{\otimes4}\). Its invariant subalgebra has the norm image as a vertex ideal: for invariant \(a\), every mode obeys

\[
a_mN_4(b)=N_4(a_mb),\qquad
N_4(b)_ma=N_4(b_ma).
\tag{11}
\]

Thus

\[
\mathscr T_4(S)=(S^{\otimes4})^{C_4}/N_4(S^{\otimes4})
\tag{12}
\]

is an actual vertex algebra over \(R/4R\), with inherited divided-coordinate operations. Its vacuum has exact order four. The use of Tate cohomology to construct vertex algebras is also part of the modular-moonshine framework; see [Urano, arXiv:2002.08620v2, §§2–3](https://arxiv.org/html/2002.08620v2). No moonshine vanishing theorem is used here.

There is a specific conformal boundary. The tensor conformal vector is itself a norm:

\[
\Omega=\sum_{j=1}^4\omega^{(j)}
=N_4(\omega\otimes\mathbf1\otimes\mathbf1\otimes\mathbf1),
\qquad [\Omega]=0\text{ in }\mathscr T_4(S).
\tag{13}
\]

Hence its ordinary Virasoro modes, including \(L_0\), vanish on (12). This agrees with (5): diagonal classes have total weight divisible by four; period-two classes have even total weight and are killed by two. Some divided-coordinate operations can remain nonzero because factorial division cannot be inferred from a zero ordinary mode in characteristic four.

Consequently the formal existence of (12) does not provide a rescaled conformal operator whose trace contributes \(nD\bmod4\). Defining such an operator or a compatible marked OPE operation would be additional structure.

## The complete coevaluation has a canonical cyclic trace

Use \(A=E=\operatorname{End}_R(P)\) in (4). The actual cyclic contraction

\[
\chi_4(A_1\otimes A_2\otimes A_3\otimes A_4)
=\operatorname{Tr}_P(A_1A_2A_3A_4)
\tag{14}
\]

is invariant under \(g\) and sends \(N_4(x)\) to \(4\chi_4(x)\). Therefore it induces a canonical \(R\)-linear map

\[
\overline\chi_4:Q_4(E)\longrightarrow R/4R.
\tag{15}
\]

It is surjective when \(D>0\): for a rank-one matrix idempotent \(e_{11}\), the class \([e_{11}^{\otimes4}]\) maps to one. The induced trace quotient is exactly \(R/4R\).

The marked class

\[
\Gamma_P=\delta_4(\mathsf c)=[I_P^{\otimes4}]
\tag{16}
\]

comes from four copies of the original mixed coevaluation (2), so it has eight original primal-dual legs. It satisfies

\[
\boxed{\overline\chi_4(\Gamma_P)=D\bmod4R.}
\tag{17}
\]

This contraction uses the integral evaluation \(P^\#\otimes P\to R\) around the circle. No inverse Gram matrix is replaced by a perfect VOA pairing.

The bare class in (16) cannot universally be a norm. Choose any matrix coefficient \(\ell:E\to R\) with \(\ell(I_P)=1\). The equivariant map \(\ell^{\otimes4}\) induces \(Q_4(E)\to Q_4(R)=R/4R\) and sends \(\Gamma_P\) to one. Thus

\[
\boxed{\Gamma_P\text{ has exact additive order four for every }D>0.}
\tag{18}
\]

For integer \(n\), the stronger source statement \(n\Gamma_P=0\) would force \(4\mid n\), even when \(4\mid nD\) already holds. The relevant object is the selected cyclic trace class (17), not nullity of the entire power source.

## The full quadratic obstruction is recovered

There is a fixed quadratic linking function

\[
q_{\mathrm{cyc}}:R/4R\longrightarrow K/R,
\qquad q_{\mathrm{cyc}}(x)=\frac{x^2}{24}\bmod R.
\tag{19}
\]

It is well defined: changing \(x\) to \(x+4y\) changes its value by \((xy+2y^2)/3\in R\). Its polar form is \(xy/12\bmod R\). Combining (3), (17), and (19) gives the source comparison

\[
\boxed{
q_{\mathrm{cyc}}\!\left(n\overline\chi_4(\Gamma_P)\right)
=\frac{n^2D^2}{24}\bmod R
=nq(t).
}
\tag{20}
\]

No genus-two integrality premise is used in (20). For the marked rational integer \(nD\), its value is zero precisely when \(4\mid nD\), by the dyadic valuation calculation \(2v_2(nD)\ge3\iff v_2(nD)\ge2\). This assertion is about the rational marked scalar; it does not assert that (19) has no other isotropic elements over a ramified \(R\).

The order-eight value of \(q_{\mathrm{cyc}}(1)\) matters. Replacing (19) by the linear half-class before establishing the weaker premise would lose information. On the residual branch \(n\) odd and \(\mathcal T_2=nD^2/12\in R\), one has \(D\) even and

\[
\boxed{nq(t)=\frac D4\bmod R
=\frac{\overline\chi_4(\Gamma_P)}4\bmod R.}
\tag{21}
\]

For a direct check, write \(D=2d\). The difference between the first expression in (20) and \(D/4\) is \(d(n^2d-3)/6\), which is dyadically integral because \(n\) is odd and \(d(n^2d-3)\equiv d(d-1)\pmod2\).

Thus (21) identifies the missing half-class with an actual cyclic contraction of the complete original coevaluation. It does not itself impose a new relation on that contraction.

The [companion operation, equations (16)–(22)](dyadic-pontryagin-operation.md#evaluation-on-the-actual-ope-source), makes this more than an unmarked dimension comparison. On \(F=\{z\in E:2\Phi(z)\in M\}\), it uses the integral map \(2\Phi\) and the integral form \(B/2\) to define a doubled-norm quadratic evaluation. Its value at \(\mathsf c\) is \(2\mathcal T_2\bmod4R\). For odd \(n\) and even \(D\),

\[
2\mathcal T_2=\frac{nD^2}{6}\equiv D\pmod{4R}.
\tag{22}
\]

After its stated underlying-\(\mathbb Z_2\) fourfold comparison, the complete-\(\Phi\) operation and (15) therefore agree on the marked class. This does not identify them on the whole Tate module or identify the comparison with a geometric twist intertwiner.

## Why the four-leg orientation repair has only one bit

Two copies of the original coevaluation lie in the alternating lattice

\[
\mathcal A=P\otimes P^\#\otimes P\otimes P^\#\subset V_n^{\otimes4}.
\tag{23}
\]

The geometric \(g^2=(13)(24)\) preserves this lattice. The one-step rotation \(g\) takes it to the opposite orientation and need not preserve it. If \(P^\#=\bigoplus_iR\pi^{-d_i}e_i\) in a basis of \(P\), comparison of the coefficient ideals of a tensor word shows that \(g\mathcal A=\mathcal A\) holds exactly when all \(d_i\) are equal. Perfectness is one special case; equal nonzero conductors also suffice. No such equal-conductor statement is available for the full critical source.

The canonical two-orientation completion keeps the copies separate:

\[
\widetilde{\mathcal A}
=\operatorname{Ind}_{C_2}^{C_4}\mathcal A.
\tag{24}
\]

By Shapiro's identification, or directly by its two-coset norm calculation,

\[
\widehat H^0(C_4,\widetilde{\mathcal A})
\simeq\widehat H^0(C_2,\mathcal A),
\qquad
2\widehat H^0(C_4,\widetilde{\mathcal A})=0.
\tag{25}
\]

This repair cannot supply the missing \(R/4R\) extension. Taking a sum or saturation of the two orientations inside the rational tensor space is a different construction; the integrality of its selected OPE contraction would need proof. Likewise, the inflated \(C_4\) action on two \(E\)-blocks in the [companion construction](dyadic-pontryagin-operation.md) must not be confused with the geometric one-step rotation of the four individual factors in (23).

## The remaining holomorphic relation

The cyclic source (16), its selected trace (17), and the quadratic comparison (20) are now available for every original character. The same construction exists for any finite free module and cannot by itself distinguish holomorphic VOAs. The actual complete OPE map provides (3), but its image is in \(M^\#\); products and pairings of two arbitrary dual elements are not automatically integral.

In particular, applying the tensor operation functorially to \(\Phi:E\to M^\#\) produces an actual dual-lattice source. It does not make the selected contraction \(B(\tau,\tau)/2\) integral. The companion construction retains this contraction as a nonzero possible \(R/4R\)-valued evaluation instead of discarding its denominator.

A proof along this route must produce an additional relation involving holomorphic OPE or twisted-sector sewing that forces the selected class \(n\overline\chi_4(\Gamma_P)\) to vanish, or an equivalent relation killing the companion marked evaluation. A boundary in an actual equivariant OPE complex with trace-zero correction terms would suffice. The cyclic tensor identities, odd Tate vanishing, the canonical orientation induction, and the existence of the integral Tate vertex algebra do not supply that boundary. No such holomorphic relation has been established here.
