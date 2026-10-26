# Charged positive-level reciprocity

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was reread in full for this continuation. The actual opposite-field maps satisfy an integer-binomial relation reflecting the charged intermediate level. It gives a palindromic matrix polynomial for every neutral base grade, and an exact finite expression for the complete first charged contraction. Every surviving term in that expression contains a singular opposite-charge OPE return; products of two regular parts contribute zero.

There is also a new arithmetic reduction. On one actual dihedrally stable vertex lattice, a single charged-top pairing conductor controls every matrix kernel at every neutral and charged grade. Growing neutral Gram and quasiprimary projection conductors are unnecessary for this bound. Such a model can be chosen for each auxiliary prime using the accepted integral model theorem and a finite intersection. The top conductor can still depend on that auxiliary prime. No uniform bound, required full-trace cancellation, or Lin–Pei conclusion is proved.

## Actual trace of two charged modes

Use the notation of the [contraction bridge](charged-cover-contraction-bridge.md):

\[
h=nm,\qquad N=2h,\qquad
P^\pm=U_{\pm1,0},\qquad H=P^+_h.
\tag{1}
\]

Choose invariant-form dual top bases \(u_k\in H\), \(v^j\in P^-_h\), with \(B(u_k,v^j)=\delta_{kj}\). They are primary of weight \(h\). Let \(\sigma\) be the actual involution on the cyclic extension \(\mathcal A_m=\bigoplus_cU_{c,0}\) supplied by the [reflection lift](charged-reflection-lift.md), with \(\sigma|_U=r_0\). For this derivation take \(f=\sigma|_{P^+}\). The original selected interchange \(J\) is unchanged by the allowed scalar change of \(f\); no assertion about an old lattice normalization is made.

For \(\epsilon=0,1\), write

\[
M^0_{a,i}=\mathcal C_{a,i},\qquad
M^1_{a,i}=\mathcal R_{a,i}
\tag{2}
\]

for the two actual kernels defined by the opposite-field maps in the bridge. Extend the convention by \(M^\epsilon_{a,i}=0\) when \(i<0\).

**Trace identity.** For every integer \(i\), set

\[
p=N-a+i-1,\qquad q=a-i-1,
\qquad p+q=N-2.
\tag{3}
\]

Then

\[
\boxed{
(M^\epsilon_{a,i})_{jk}
=(-1)^h\operatorname{Tr}_{U_a}
\left(r_0^\epsilon(v^j)_p(u_k)_q\right).}
\tag{4}
\]

All operations in this formula are actual modes in \(\mathcal A_m\). The rightmost charged field maps \(U_a\) into \(P^+_{h+i}\), so it vanishes for \(i<0\).

For \(\epsilon=0\), expand the original Gram contraction on \(U_a\) and pair its matrix entry with \(v^j\). It is

\[
\sum_\alpha
B\left((v^j)_q d_\alpha,(u_k)_q d^\alpha\right).
\]

The primary adjoint formula moves the first charged mode across the pairing, giving \((-1)^h(v^j)_p\). The actual base coevaluation then becomes the ordinary trace in (4).

For \(\epsilon=1\), the original reflected Gram contraction gives

\[
(-1)^h\operatorname{Tr}_{U_a}
\left((\sigma v^j)_p(\sigma u_k)_q r_0\right).
\]

The actual automorphism \(\sigma\), its involutivity, and finite-dimensional cyclicity identify this with (4). This identifies the correct reflected kernel; it does not replace \(r_0\) by a commuting action on a charged module. The later commutator calculation keeps \(r_0\) at its displayed position.

## Reflection of the charged level

Define the actual singular-return matrices

\[
\boxed{
(Z^\epsilon_{a,\ell})_{jk}
=(-1)^h\operatorname{Tr}_{U_a}
\left(r_0^\epsilon o((v^j)_\ell u_k)\right),
\qquad 0\leq\ell\leq N-1.}
\tag{5}
\]

The state \((v^j)_\ell u_k\) lies in \(U_{N-\ell-1}\). Thus these are ordinary or reflected traces of explicit neutral OPE states, including every nonvacuum singular return.

Put

\[
d_a=2a-N,\qquad i^*=d_a-i.
\tag{6}
\]

**Reciprocity theorem.** For every \(a\geq0\), every integer \(i\), and \(\epsilon=0,1\),

\[
\boxed{
M^\epsilon_{a,i}-M^\epsilon_{a,i^*}
=\sum_{\ell=0}^{N-1}
\binom{N-a+i-1}{\ell}Z^\epsilon_{a,\ell}.}
\tag{7}
\]

Generalized binomial coefficients at negative integer upper arguments are used. Every coefficient in (7) is an integer.

**Proof.** The mode commutator gives

\[
[(v^j)_p,(u_k)_q]
=\sum_{\ell=0}^{N-1}\binom p\ell
o((v^j)_\ell u_k).
\tag{8}
\]

The upper bound follows from the nonnegative grading. The other ordering has the same base trace as the kernel with reflected level. Indeed, take the bilinear adjoint of the entire degree-zero base operator:

\[
\begin{aligned}
\operatorname{Tr}_{U_a}(r_0^\epsilon(u_k)_q(v^j)_p)
&=\operatorname{Tr}_{U_a}((v^j)_q(u_k)_p r_0^\epsilon)\\
&=\operatorname{Tr}_{U_a}(r_0^\epsilon(v^j)_q(u_k)_p).
\end{aligned}
\tag{9}
\]

The two primary adjoint signs multiply to one, and \(r_0\) is self-adjoint on the base. The mode indices in the last line are exactly those in (3) for \(i^*\). Combining (4), (8), and (9) proves (7). No reflection is moved past an individual charged field in this step. \(\square\)

The vacuum return is particularly simple:

\[
\boxed{
Z^\epsilon_{a,N-1}
=\operatorname{Tr}_{U_a}(r_0^\epsilon)I_H.}
\tag{10}
\]

If \(i>2a-N\), the reflected charged level is negative, so (7) evaluates the entire kernel by the displayed singular returns. In the original first convolution, \(a+b=N\) and \(i+j=N\), while

\[
i^*+j^*=-N.
\tag{11}
\]

Consequently the product of both reflected kernels is zero. This is a genuine cancellation in the actual charged range, not an arithmetic truncation.

## Palindromic generating polynomial

Set

\[
M^\epsilon_a(y)=\sum_{i\geq0}M^\epsilon_{a,i}y^i,
\qquad
P^\epsilon_a(y)=(1-y)^NM^\epsilon_a(y).
\tag{12}
\]

**Polynomial theorem.** The second expression is an endomorphism-valued polynomial with

\[
\boxed{
\deg P^\epsilon_a\leq2a,
\qquad
P^\epsilon_a(y)=y^{2a}P^\epsilon_a(y^{-1}).}
\tag{13}
\]

For a direct proof, the right side of (7), as a function of the integer \(i\), is a polynomial of degree at most \(N-1\). Its \(N\)-th finite difference is zero. If \(P_{a,r}^\epsilon\) is the coefficient of \(y^r\) in (12), that difference gives

\[
P_{a,r}^\epsilon=P_{a,2a-r}^\epsilon.
\tag{14}
\]

Here one changes the finite-difference index from \(k\) to \(N-k\); its sign is unchanged because \(N=2h\) is even. The convention of zero kernels at negative levels gives \(P_{a,r}^\epsilon=0\) for \(r<0\), and (14) then gives vanishing for \(r>2a\). This proves both assertions without an analytic continuation or an integral sewing premise.

There is a unique expansion

\[
\boxed{
P^\epsilon_a(y)
=\sum_{k=0}^{a}A^\epsilon_{a,k}
y^{a-k}(1-y)^{2k}.}
\tag{15}
\]

The change between the palindromic coefficients in (13) and the matrices in (15) is integral in both directions. To see this, order the basis in (15) by its lowest power \(y^{a-k}\). Its matrix on the lower half of the palindromic coefficients is triangular with diagonal entries one.

The two endpoints are

\[
\boxed{
A^\epsilon_{a,a}=M^\epsilon_{a,0},
\qquad
A^\epsilon_{a,0}=\operatorname{Tr}_{U_a}(r_0^\epsilon)I_H.}
\tag{16}
\]

The first equality is the constant coefficient at \(y=0\). For the second, take \(y=1\) in (15). For large \(i\), equation (7) is a polynomial evaluation with leading term
\(\binom{N-a+i-1}{N-1}Z^\epsilon_{a,N-1}\).
Multiplication of its generating function by \((1-y)^N\) gives the value \(Z^\epsilon_{a,N-1}\) at \(y=1\). The finite initial segment does not change this value. Equation (10) completes the proof.

## Explicit singular and regular return

The singular data in (5) determine the first half of the coefficients in (15). This can be made exact without dividing by a coordinate integer. Define

\[
\begin{aligned}
S^\epsilon_a(y)
={}&\sum_{\ell=0}^{N-1}Z^\epsilon_{a,\ell}
\sum_{t=0}^{\ell}
\binom{N-a-1}{\ell-t}
y^t(1-y)^{N-t-1},\\
L^\epsilon_a(y)
={}&\begin{cases}
\displaystyle\sum_{i=0}^{d_a}
M^\epsilon_{a,d_a-i}y^i,&d_a\geq0,\\
0,&d_a<0.
\end{cases}
\end{aligned}
\tag{17}
\]

Then

\[
\boxed{P^\epsilon_a(y)=S^\epsilon_a(y)+(1-y)^NL^\epsilon_a(y).}
\tag{18}
\]

Indeed, sum (7) over \(i\geq0\), and use Vandermonde's identity and
\(\sum_{i\geq0}\binom it y^i=y^t/(1-y)^{t+1}\).
Every coefficient in (17) is integral, including when \(N-a-1\) is negative.

In (15), the term with index \(k\) has order \(2k\) at \(y=1\). The regular correction in (18) has order at least \(N=2h\). Hence

\[
\boxed{
A^\epsilon_{a,k}\text{ for }k<h
\text{ is determined by the actual singular matrices }Z^\epsilon_{a,\ell}.}
\tag{19}
\]

One obtains it by the triangular coefficient extraction of (15) at \(y=1\), using only degrees through \(2k\). The remaining coefficients retain the explicit low charged-level polynomial \(L_a^\epsilon\). In particular, when \(a<h\), every coefficient comes from the singular OPE returns. No nonvacuum state in (5), and no regular correction in (17), has been declared zero.

## Complete first-contraction identity

The bridge proves

\[
\frac{F_0}{m}
=[y^N]\sum_{a+b=N}
\operatorname{Tr}_H(M^0_a(y)M^1_b(y)).
\tag{20}
\]

Insert (12) and (15). A pair of indices \(k,l\), with \(d=k+l\), contributes the coefficient

\[
[y^d](1-y)^{-2(N-d)}
=\begin{cases}
\displaystyle\binom{2N-d-1}{d},&d<N,\\
0,&d=N.
\end{cases}
\tag{21}
\]

The second line uses \(N>0\). Thus the **entire** first contraction is

\[
\boxed{
\frac{F_0}{m}
=\sum_{\substack{a+b=N\\0\leq k\leq a,\ 0\leq l\leq b\\k+l<N}}
\binom{2N-k-l-1}{k+l}
\operatorname{Tr}_H(A^0_{a,k}A^1_{b,l}).}
\tag{22}
\]

This is an equality of the original retained trace. The physical reflection is in \(A^1\), and matrix multiplication remains in its indicated order. All coefficients are integers before the actual state and pairing conductors.

If both \(k,l\geq h\), then \(k+l\geq N\), so that term is absent. Equations (19) and (22) therefore prove that **every surviving first-contraction term contains at least one singular opposite-charge OPE return**. The product of two regular parts contributes zero. The other factor can still contain the explicit low-level return in (17).

The \(k=l=0\) term is exactly

\[
\boxed{
(\dim H)\sum_{a+b=N}\dim U_a\operatorname{Tr}_{U_b}r_0
=(\dim H)\operatorname{Tr}_{B_N}r.}
\tag{23}
\]

This recovers the full first vacuum return before any quasiprimary decomposition. The second contraction remains

\[
\boxed{
\frac{G_{\mathrm{sh}}}{m}
=\sum_{a+b=2N}
\operatorname{Tr}_H(A^0_{a,a}A^1_{b,b}).}
\tag{24}
\]

Consequently (22) minus (24) is an exact singular/regular-return expression for \(E_0/m\). It compares two different total neutral degrees. The fixed-grade reciprocity (7) does not identify those degrees.

## One top conductor for every grade

The trace representation (4) gives a uniform bound in the two grading indices. Let \(R\) be a characteristic-zero DVR of residue characteristic two or three, and take an actual graded, mode-closed lattice \(M\subset\mathcal A_m\), with finite free grades, normalized integral invariant form, and stable under the charge automorphism and \(\sigma\). Put

\[
L_+=M\cap P^+_h,\qquad L_-=M\cap P^-_h=\sigma L_+.
\tag{25}
\]

Choose \(u_i\) as a basis of \(L_+\), and let \(v^i\) be its actual invariant-form dual. Define the one finite top conductor

\[
\boxed{
\delta_{\mathrm{top}}(m)
=\min\{d\geq0:\pi^dv^i\in L_-\text{ for every }i\}.}
\tag{26}
\]

It is the largest Smith exponent of the actual paired top Gram matrix. If \(H=0\), all selected contractions vanish and the convention \(\delta_{\mathrm{top}}=0\) suffices.

**Uniform-grade conductor theorem.** With the fixed model (25), for every \(a,i\),

\[
\boxed{
\pi^{\delta_{\mathrm{top}}}M^\epsilon_{a,i},\quad
\pi^{\delta_{\mathrm{top}}}Z^\epsilon_{a,\ell},\quad
\pi^{\delta_{\mathrm{top}}}A^\epsilon_{a,k}
\in\operatorname{End}_R(L_+).}
\tag{27}
\]

In particular,

\[
\boxed{
\pi^{2\delta_{\mathrm{top}}}\frac{F_0}{m},\quad
\pi^{2\delta_{\mathrm{top}}}\frac{G_{\mathrm{sh}}}{m},\quad
\pi^{2\delta_{\mathrm{top}}}\frac{E_0}{m}\in R.}
\tag{28}
\]

**Proof.** Each entry in (4) contains exactly one \(u_k\) and one \(v^j\). After multiplication by \(\pi^{\delta_{\mathrm{top}}}\), it is the trace of an integral composition on the finite free neutral lattice \(M\cap U_a\). The reflected operator preserves that lattice. The same argument applies to the actual state traces in (5). Equations (12) and (15) are integer coefficient changes, so they preserve the bound. Products in (22) and (24) then give (28). \(\square\)

Thus the original inverse neutral Gram matrices, even at arbitrarily high grades, introduce no independent conductor in these particular complete contractions. Their cancellation uses actual charged modes and the ordinary trace in (4). No corresponding integrality is asserted for an isolated quasiprimary row or an arbitrary neutral sewing coefficient.

The proof needs only a specified three-sector operator package, which is weaker than a full integral extension. Namely, it is enough to have finite free neutral and charged lattices stable under the physical reflection, and integral maps

\[
U_a\xrightarrow{(u_k)_q}P^+_{h+i}
\xrightarrow{(w)_p}U_a
\quad\text{for every }u_k\in L_+,\ w\in L_-,
\]

together with the corresponding opposite orientations needed for the adjoint comparison. The individual \(Z\)-matrix bound then also follows by integer triangular inversion of (7) at \(p=0,\ldots,N-1\). The full model above supplies these maps automatically. Same-charge products \(P^\pm P^\pm\to P^{\pm2}\) are not required for the trace-conductor proof. If the creation map is integral and the annihilation map is known only to land in the neutral dual lattice, that weaker information does not justify (27); its selected return conductor must still be included.

## Existence and auxiliary-prime boundary

For each fixed auxiliary prime \(m\), the model used in (25) can be supplied without perfectness. Apply the accepted [coordinate-hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) to the actual strongly rational holomorphic cyclic extension \(\mathcal A_m\), over a coefficient field and DVR on which the finite charge and reflection actions are defined. Starting from one such model \(M_0\), take the finite intersection

\[
M=\bigcap_{g\in\langle\mathrm{charge},\sigma\rangle}gM_0.
\tag{29}
\]

Every grade remains a full finite free lattice. The intersection is mode closed, has integral form and normalized vacuum, and retains the coordinate operations because the automorphisms preserve the conformal vector. It is stable under the actual finite dihedral action. Since \(m>3\) is a unit at both arithmetic primes, the charge idempotents

\[
\frac1m\sum_{j=0}^{m-1}\zeta_m^{-cj}g^j
\tag{30}
\]

are integral after including the required roots of unity, so the charge decomposition of this lattice is integral. No averaging by two is used. These facts justify the lattice and trace premises of (25)–(28) for each fixed \(m\).

This construction does not bound \(\delta_{\mathrm{top}}(m)\) as \(m\) varies. Its top lattice can shrink under the actual intersection and under the choice of the initial extension model. The identification \(H\cong V_n\) as a vector space does not identify these top lattices for different \(m\). If the coefficient DVR also varies, a uniform arithmetic bound means a bound for the normalized quantity \(\delta_{\mathrm{top}}(m)/v_\pi(p)\), or a bound after fixing a common valuation convention.

A fixed seed lattice can supply permutation-module actions, but (4) also uses the normalized opposite-charge product returning to the neutral algebra. Integral base-module actions alone do not put that intertwiner's output into a prescribed neutral order; the dual-valued pairing construction is weaker. A uniform auxiliary-prime argument must retain a prescribed top lattice through the actual charged multiplication, or prove a conductor bound by another means. Neither a self-dual module nor a nonintegral change to a self-dual top basis supplies that step.

## Dyadic sparsity of the full first coefficient

The weights in (22) have an additional universal arithmetic pattern. Let \(\mathcal F_0(z)=0\), \(\mathcal F_1(z)=1\), and

\[
\mathcal F_{r+1}(z)=\mathcal F_r(z)+z\mathcal F_{r-1}(z).
\]

Then

\[
\boxed{
\sum_{d=0}^{N-1}\binom{2N-d-1}{d}z^d
=\mathcal F_{2N}(z).}
\tag{31}
\]

The standard addition recurrence, or direct induction, gives the integer identity

\[
\mathcal F_{2r}(z)
=\mathcal F_r(z)^2
+2z\mathcal F_r(z)\mathcal F_{r-1}(z).
\tag{32}
\]

Write \(N=2^\nu q\), with \(q\) odd. Reduction of (32) modulo two and iteration give

\[
\boxed{
\mathcal F_{2N}(z)
\equiv\mathcal F_q(z)^{2^{\nu+1}}\pmod2.}
\tag{33}
\]

In particular the coefficient in (22) is even unless
\(k+l\) is divisible by \(2^{\nu+1}\). Since \(N=2nm\) is even, every positive surviving total index is at least four. The odd factor \(q\) still contains \(m\), so (33) does not collapse universally to its vacuum term.

For a finite statement, put

\[
T_d=\sum_{\substack{a+b=N\\k+l=d}}
\operatorname{Tr}_H(A^0_{a,k}A^1_{b,l}),
\qquad 0\leq d<N,
\tag{34}
\]

where the index ranges from (22) are understood. With \(\delta=\delta_{\mathrm{top}}(m)\), every \(\pi^{2\delta}T_d\) and every scaled summand of (24) is integral. Therefore

\[
\boxed{
\pi^{2\delta}\frac{E_0}{m}
\equiv
\sum_{\substack{0\leq d<N\\2^{\nu+1}\mid d}}
\binom{2N-d-1}{d}\pi^{2\delta}T_d
-\pi^{2\delta}\sum_{a+b=2N}
\operatorname{Tr}_H(A^0_{a,a}A^1_{b,b})
\pmod{2R}.}
\tag{35}
\]

The coefficient parity among the remaining indices is still given exactly by (33). The reflected crossing and harmonic matrix identities may be applied to the retained second sum with their actual products and normalization. Equation (35) itself does not make that sum equal to the sparse first sum.

The [exact coefficient certificate](charged-positive-level-reciprocity.py) starts from free noncommuting two-by-two matrix coefficients in (15). It checks 2,532 reflected-level polynomial comparisons, six complete matrix convolutions against (22), and 64 independent Fibonacci-recurrence/parity comparisons. All pass. These are checks of the new coefficient transformations, not examples of eligible VOAs; the actual mode proofs are (4)–(9).

## Remaining relation

The new identities are actual VOA statements: the mode trace (4), the singular-return reciprocity (7), the finite palindromic form (13), the complete first contraction (22), and the single-top conductor bound (27). They eliminate independent growing neutral Gram costs and make every nonvacuum contribution to the first contraction contain an explicit singular OPE factor.

What is still missing is a relation between the mixed singular/regular terms at total neutral grade \(N\) and the zero-level matrix convolution at total grade \(2N\), including its actual reflected and same-charge returns. The binomial reciprocity acts within a fixed neutral grade and does not supply that further equality. The conductor is uniform in grading for a fixed extension model, not proved uniform in the auxiliary prime. No selected congruence or universal Lin–Pei divisibility is inferred from those stronger premises without proving them.
