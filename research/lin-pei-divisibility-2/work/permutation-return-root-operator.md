# Permutation return root operator

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was read in full. For the fixed nonperfect seed order in [the permutation top construction](permutation-top-lattice.md), the selected neutral-discriminant return has an explicit finite seed calculation. Its creation and adjoint-annihilation maps are finite sums of ordinary seed fields evaluated at the \(m\)-th roots of unity, together with divided \(L_{-m}/m\) and \(L_m/m\). A pole-clearing formula makes each root evaluation a finite sum of ordinary mode words, with an explicit seed-weight cutoff.

The only inverse Gram matrix in the resulting return formula is the actual neutral Gram matrix. Its selected image test and its ordinary or reflected trace test are different contractions of the same explicitly computed matrix. No uniform bound on their conductors is inferred.

## Fixed setup

Use the normalized fully coordinate-stable seed order \(S\subset V_K\) over the DVR \(\mathcal O\) of [the preceding construction](permutation-top-lattice.md#canonical-top), with residue characteristic two or three. The seed form may be nonperfect. Adjoin \(\zeta_m\) unramifiedly, where \(m>\max(2n,3)\) is prime, and set

\[
U=(S^{\otimes m})^{C_m},\qquad h=nm,
\qquad M^+_{h+i}=S_{n+mi},\qquad L=S_n.
\tag{1}
\]

The opposite charged lattice \(M^-\) is the literal graded dual of \(M^+\), embedded with the actual evaluation-pairing normalization. For \(u\in L\), \(v\in L^\vee\), and a neutral grade \(a\), put

\[
q=a-i-1,\qquad p=2h-a+i-1.
\tag{2}
\]

The actual map to be calculated is

\[
U_a\xrightarrow{u_q}M^+_{h+i}
\xrightarrow{v_p}U_a^\#
\longrightarrow U_a^\#/U_a.
\tag{3}
\]

All seed projections below are ordinary grade projections. They preserve the prescribed graded lattice; no finite-rank zero-mode realization is required.

## Root evaluation of the neutral action

Define the Barron–Dong–Mason coordinate operator

\[
D_m=\exp\left(\sum_{k\ge1}a_kL_k\right)m^{-L_0},
\quad
\exp\left(-\sum_{k\ge1}a_kx^{k+1}\partial_x\right)x
=\frac{(1+x)^m-1}{m}.
\tag{4}
\]

Each expression is finite on a bounded seed weight space. The individual exponential coefficients need not be integral; the complete coordinate operation preserves \(S\) by the stated premise. No coefficient denominator from that presentation is discarded.

Choose the tensor-position convention in which the \(j\)-th one-factor twisted field uses the branch \(z^{1/m}\mapsto\zeta_m^jz^{1/m}\), for \(0\le j<m\). For a pure tensor \(b=b_0\otimes\cdots\otimes b_{m-1}\) of total weight \(a\), define

\[
\boxed{
\mathscr Y_m(b;r,s)
=P_r\operatorname{Rat}_{z_j=\zeta_m^j}
\left[
Y(\zeta_m^{0L_0}D_mb_0,z_0)\cdots
Y(\zeta_m^{(m-1)L_0}D_mb_{m-1},z_{m-1})
\right]P_s.
}
\tag{5}
\]

Here \(\operatorname{Rat}\) denotes the common rational matrix coefficient of the ordered product, evaluated at the displayed distinct points. Equation (10) below makes this a finite ordinary-mode formula, rather than an unevaluated analytic operation. Extend (5) linearly to arbitrary tensor states.

The one-factor formula in [Barron–Dong–Mason, §2 and Theorem 3.9](https://arxiv.org/html/math/9803118#S2) is

\[
Y_g(b_j^{(j)},z)
=Y(\Delta_{m,j}(z)b_j,\zeta_m^jz^{1/m}).
\tag{6}
\]

Writing \(z=x^m\), its coordinate operator on a homogeneous state of weight \(a_j\) is

\[
\Delta_{m,j}(x^m)b_j
=x^{-ma_j}(\zeta_m^jx)^{L_0}D_mb_j.
\tag{7}
\]

For different tensor positions the untwisted product has no diagonal OPE pole. Their twisted product is consequently the regular limit at a common base point, with distinct cover points \(\zeta_m^jx\). The tensor-field construction, equivalently the permutation-cover correspondence, gives (5). Scaling all cover points by \(x\) now proves the exact mode formula

\[
\boxed{
b_t^{\rm tw}\big|_{V_s}
=\mathscr Y_m\bigl(b;s+m(a-t-1),s\bigr).
}
\tag{8}
\]

This applies to invariant \(b\in U_a\), whose action has integral mode indices on the charge-zero constituent. It also describes the corresponding fractional modes before restriction. A reversed convention for the physical cycle reverses the root ordering throughout and makes no change to the calculation.

## Finite ordinary-mode formula

The following construction specifies \(\operatorname{Rat}\) in (5). Decompose the finite transformed states into homogeneous components and work first with one term \(c_j\in S_{d_j}\), where \(c_j\) includes its phase \(\zeta_m^{jL_0}\). Put \(d=\sum_jd_j\) and

\[
Q_{\mathbf d,s}(\mathbf z)
=\prod_j z_j^{d_j+s}
\prod_{j<k}(z_j-z_k)^{d_j+d_k}
=\sum_\mu q_\mu\mathbf z^\mu.
\tag{9}
\]

The order at a collision of two inserted seed fields is at most \(d_j+d_k\); the order at the input point zero is at most \(d_j+s\). Ordinary VOA rationality therefore makes
\(Q_{\mathbf d,s}P_rY(c_0,z_0)\cdots Y(c_{m-1},z_{m-1})P_s\)
a polynomial. Homogeneity gives its total degree

\[
B=r+(m-1)(s+d).
\]

It follows that the contribution of this homogeneous tuple to (5) is exactly

\[
\boxed{
\frac{1}{Q_{\mathbf d,s}(\boldsymbol\zeta)}
\sum_{\substack{\nu\ge0\\|\nu|=B}}
\boldsymbol\zeta^\nu
\sum_\mu q_\mu\,
P_r(c_0)_{\mu_0-\nu_0-1}\cdots
(c_{m-1})_{\mu_{m-1}-\nu_{m-1}-1}P_s,
}
\tag{10}
\]

where \(\boldsymbol\zeta=(1,\zeta_m,\ldots,\zeta_m^{m-1})\). Every sum is finite. Formula (10) follows by extracting the coefficient \(\mathbf z^\nu\) after multiplying the ordered Laurent expansion by (9). It uses actual finite mode words, not numerical interpolation or an infinite sum of intermediate states.

The scalar denominator in (10) is a unit: the roots are units, and every difference of two distinct \(m\)-th roots is a unit at the residue primes. Its numerator coefficients are integral. Thus

\[
\mathscr Y_m(b;r,s)\in\operatorname{Hom}_{\mathcal O}(S_s,S_r)
\qquad(b\in S^{\otimes m}).
\tag{11}
\]

This is an explicit version of the neutral-action integrality in the preceding note, with all coordinate and evaluation factors retained.

There is also a finite cutoff for the seed operations required by (10). In a partial product of one of its mode words, the intermediate weight is at most

\[
s+d+|\nu|=r+m(s+d)\le r+m(s+a).
\tag{12}
\]

Indeed, a partial weight equals \(s+\sum(d_j-\mu_j+\nu_j)\) over the relevant suffix, and every \(\mu_j\ge0\). Negative intermediate weights give zero. Thus (10) can be calculated from a finite block of the actual seed operations, with the explicit bound (12). The bound grows with the supplied indices and with \(m\); no uniform all-height statement follows from it.

## Creation map on the seed

Define the divided twisted translations on the seed by

\[
E_-^{[j]}=\frac{(L_{-m}/m)^j}{j!},
\qquad
E_+^{[j]}=\frac{(L_m/m)^j}{j!}.
\tag{13}
\]

Their integrality is part of the full coordinate premise on \(S\), including its negative-coordinate operations. For \(b\in U_a\), set

\[
\boxed{
\mathscr C_{a,i}(b)
=\sum_{j=0}^{i}(-1)^{i-j-a}
E_-^{[j]}
\mathscr Y_m(b;n+m(i-j),n).
}
\tag{14}
\]

Then

\[
\boxed{u_qb=\mathscr C_{a,i}(b)u,
\qquad u\in L,\quad q=a-i-1.}
\tag{15}
\]

To prove this, take the coefficient of \(z^{i-a}\) in the actual skew-symmetry identity

\[
Y(u,z)b=e^{zL_{-1}^{\rm tw}}Y^{\rm tw}(b,-z)u.
\tag{16}
\]

The term from charged level \(i-j\) has sign \((-1)^{i-j-a}\). Negative charged levels vanish, so exactly \(0\le j\le i\) occur. Formula (8), together with \(L_{-1}^{\rm tw}=L_{-m}/m\), gives (14). Thus \(\mathscr C_{a,i}(b)\) is an explicit integral map \(L\to S_{n+mi}\).

## Adjoint annihilation on the seed

Write \((L_1^U)^{[k]}=(L_1^U)^k/k!\). On tensor states this divided operator is the finite sum of the products of the factorwise divided \(L_1\)'s whose indices add to \(k\); there is no additional multinomial denominator. Define

\[
\boxed{
\mathscr A_{a,i}(b)
=\sum_{j=0}^{i}\sum_{k=0}^{a}
(-1)^{i-j}
\mathscr Y_m\left((L_1^U)^{[k]}b;
n,n+m(i-j)\right)E_+^{[j]}.
}
\tag{17}
\]

This is an explicit integral map \(S_{n+mi}\to L\). For \(v\in L^\vee\), \(w\in S_{n+mi}\), and \(b\in U_a\), it satisfies

\[
\boxed{
B_U(b,v_pw)
=(-1)^h\langle v,\mathscr A_{a,i}(b)w\rangle.
}
\tag{18}
\]

Here \(B_U\) is the actual neutral form; the value on the right is literal seed-lattice evaluation, not its invariant Gram contraction.

For the proof, primary adjointness for the charged top state gives

\[
B_U(b,v_pw)=(-1)^h\langle v_qb,w\rangle.
\tag{19}
\]

Apply skew symmetry on the dual charged module to \(v_qb\). Its divided translations transpose to \(E_+^{[j]}\). For a neutral state of weight \(a\), the contragredient mode formula is

\[
(b_t^-)^\dagger
=(-1)^a\sum_{k=0}^a
\bigl((L_1^U)^{[k]}b\bigr)^+_{2a-k-t-2}.
\tag{20}
\]

In the skew term indexed by \(j\), \(t=a-i+j-1\). Combining its sign \((-1)^{i-j-a}\) with (20) gives \((-1)^{i-j}\), and the mode in (20) returns seed grade \(n+m(i-j)\) to grade \(n\). Equation (8) now gives (17)–(18).

The mode \(L_1^{\rm tw}\) is \(L_m/m\); its central-charge shift occurs only in \(L_0^{\rm tw}\) and is not lost in this step. The literal dual module is essential to (20); no identification of it with a nonperfect invariant seed lattice has been made.

Combining the two explicit maps gives the complete selected bilinear return:

\[
\boxed{
B_U(b',v_pu_qb)
=(-1)^h\langle v,
\mathscr A_{a,i}(b')\mathscr C_{a,i}(b)u\rangle.
}
\tag{21}
\]

For fixed \(a,i,m\), all operators in (21) are computable using seed weights at most

\[
\boxed{H_{a,i,m}=n+m(n+a)+m^2i.}
\tag{22}
\]

This follows from (12), with the larger input grade \(n+m(i-j)\) in (17), together with the finite divided translations. The actual neutral Gram matrix uses only seed weights at most \(a\). Equation (22) is an explicit fixed-index cutoff, not a bound uniform in \(m\) or a finite-generation theorem for \(S\).

## Image and trace

Choose an \(\mathcal O\)-basis \(b_\alpha\) of \(U_a\) and write

\[
G_{\alpha\beta}=B_U(b_\alpha,b_\beta),
\qquad
F_{\alpha\beta}(v,u)
=\langle v,
\mathscr A_{a,i}(b_\alpha)\mathscr C_{a,i}(b_\beta)u\rangle.
\tag{23}
\]

The matrix \(F(v,u)\) is integral by the actual seed formulas above. The coordinate matrix of the neutral return in (3), before taking its discriminant class, is exactly

\[
\boxed{K_{a,i}(v,u)=(-1)^hG^{-1}F(v,u).}
\tag{24}
\]

Thus the selected image is zero precisely when every column of \(F(v,u)\) lies in the Gram-image lattice \(G\mathcal O^{\dim U_a}\). A common annihilator \(\pi^d\) of the selected images is equivalent to

\[
\pi^dG^{-1}F(v,u)\in\operatorname{Mat}_{\dim U_a}(\mathcal O)
\tag{25}
\]

for the chosen top basis and its literal dual. This is the original selected discriminant test, now with every entry of its numerator given by finite seed words (10), (14), and (17).

Let \(R\) be the matrix of the actual neutral reflection \(r_0\). The two scalar trace tests are weaker:

\[
\boxed{
(-1)^h\operatorname{Tr}_{U_a}(r_0^\epsilon v_pu_q)
=\operatorname{Tr}(R^\epsilon G^{-1}F(v,u)),
\qquad \epsilon=0,1.
}
\tag{26}
\]

Equivalently, for the actual neutral Gram-dual basis \(b^\alpha\), the entire top matrix from [positive-level reciprocity](charged-positive-level-reciprocity.md#actual-trace-of-two-charged-modes) is

\[
\boxed{
M^\epsilon_{a,i}
=\sum_\alpha
\mathscr A_{a,i}(r_0^\epsilon b^\alpha)
\mathscr C_{a,i}(b_\alpha)
\in\operatorname{End}_K(L_K).
}
\tag{27}
\]

In the root calculation, \(r_0\) simply permutes the tensor inputs by the physical reflection \(j\mapsto-j\). It has not been moved past a charged field. The projectors onto the displayed seed intermediate grades are retained throughout; removing them would replace the selected two-mode return by a different product.

Equations (24)–(27) make the distinction concrete. Image integrality asks for every column of a selected matrix to lie in a specified Gram lattice. Trace integrality asks only for one contraction of that same matrix, and can hold by cancellation without (25). The finite root formula does not identify either test with integrality of the full neutral dual or of every sewing coefficient.

## Normalization check and remaining bound

At \(i=0\), let \(\rho_m(b)=\mathscr Y_m(b;n,n)\). The exact formulas specialize to

\[
\mathscr C_{a,0}(b)=(-1)^a\rho_m(b),
\qquad
\mathscr A_{a,0}(b)=\rho_m(e^{L_1^U}b),
\tag{28}
\]

where the inhomogeneous zero mode is summed by weight. Hence (27) recovers the full adjoint zero-mode contraction with its actual sign and neutral inverse Gram, rather than a contraction in a self-dual replacement lattice.

The companion [low neutral return calculation](charged-low-neutral-return.md) evaluates the original neutral grades one and two by a much smaller fixed seed family. Its diagonal weight-two factor \(m^{-3}\), when \(V_1=0\), consists of the neutral Gram factor \(m^{-1}\) and the two action factors \(m^{-1}\) in (28). That specialization retains the same neutral pairing and coordinate normalization as the general formula here.

For the neutral vacuum, (14) and (17) give \(\mathscr C_{0,i}(\mathbf1)=E_-^{[i]}\) and \(\mathscr A_{0,i}(\mathbf1)=E_+^{[i]}\). The twisted \(\mathfrak{sl}_2\) relations on its lowest weight \(h\) therefore give

\[
M^\epsilon_{0,i}=\binom{2h+i-1}{i}I_L.
\tag{29}
\]

This fixes the translation and duality normalization of the general formula without a VOA-family calculation.

The forward result is the finite seed numerator (21), the explicit cutoff (22), and the two different contractions (24) and (26). A uniform selected conductor would require a bound on the Gram-image obstruction for these finite numerators as \(m\) varies, or a direct cancellation in their trace contractions. Root separation and coordinate stability give integral numerators and unit evaluation denominators; they do not by themselves provide that missing bound.
