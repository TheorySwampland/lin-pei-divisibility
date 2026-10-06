# Sixteen-dimensional Pauli untwisted character

Author: Lacia, geometry/duality_scan. Date: 2026-10-06. The complete [research entry](../ENTRY.md) and [character-gate proposal](root-extraspecial-sixteen-character-gate-2026-10-06.md) were read before this calculation. The canonical action is the one specified in the [sixteen-dimensional Spin and current record](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md), read in full. This note independently proves the proposed untwisted trace formula and computes its critical coefficient at \(n=6\).

The exact result is

\[
\boxed{
d^{\mathrm{untw}}_6
=2142418583452017984
=24\cdot89267440977167416.
}
\tag{1}
\]

It is divisible by twenty-four, hence even and zero modulo twelve. This is the invariant contribution from the untwisted seed alone. No twisted-sector projection or full magnetic-extension character is computed here.

## Group and finite trace

Write \(u,v,w\in\mathbb F_2^4\), and choose the real Pauli operators on the sixteen basis vectors \(e_w\) by

\[
X^ue_w=e_{w+u},\qquad
Z^ve_w=(-1)^{v\cdot w}e_w,\qquad
T_{u,v}=X^uZ^v.
\tag{2}
\]

The group consists of the \(512\) matrices \(\pm T_{u,v}\), its center is \(\{1,t\}\) with \(t=-I_{16}\), and

\[
T_{u,v}^2=(-1)^{u\cdot v}I_{16}.
\tag{3}
\]

Thus the quadratic form on \(A=G/\langle t\rangle\) is \(q_A(u,v)=u\cdot v\). For \(u=0\), all sixteen values of \(v\) are singular. For each of the fifteen nonzero \(u\), eight \(v\)'s have either value of \(u\cdot v\). Consequently

\[
\#\{q_A=1\}=15\cdot8=120,\qquad
\#\{q_A=0\}=16+15\cdot8=136.
\tag{4}
\]

There are \(135\) nonzero singular labels. Each nonzero label has two lifts, giving \(240\) anisotropic lifts and \(270\) noncentral singular lifts.

Every noncentral Pauli matrix has trace zero. If \(u\ne0\), its permutation has no fixed basis vector; if \(u=0\), \(v\ne0\), the sum of the nontrivial character \((-1)^{v\cdot w}\) is zero. Together with (3), this determines its complex eigenvalues on one real block:

* For a nonzero singular label, the eigenvalues \(1,-1\) each occur eight times.
* For an anisotropic label, the eigenvalues \(i,-i\) each occur eight times.

Negating the lift interchanges the two eigenspaces and leaves each ensuing determinant unchanged. On \(3n\) copies of \(R_{16}\), each listed eigenvalue therefore has multiplicity \(24n\).

## Fock normalization

Let \(H=R_{16}^{\oplus3n}\otimes_{\mathbb R}\mathbb C\), with complex dimension \(48n\). The untwisted Neveu–Schwarz space is

\[
\mathcal F_{\mathrm{NS}}
=\bigotimes_{j\ge0}\Lambda^\bullet(Hq^{j+1/2}).
\tag{5}
\]

Its vacuum has \(L_0=0\). The exterior-algebra trace identity gives, directly on every finite conformal-weight space,

\[
\operatorname{Tr}_{\mathcal F_{\mathrm{NS}}}
\!\left(gq^{L_0}\right)
=\prod_{j\ge0}\det_H(1+\rho(g)q^{j+1/2}).
\tag{6}
\]

There is no extra vacuum phase in this untwisted action: the group acts on the creation space and fixes the exterior vacuum. The factor \(q^{-c/24}=q^{-n}\) belongs to the normalized VOA character, whereas (6) is the unshifted graded trace. Hence its coefficient at \(q^n\) is exactly the critical dimension under discussion.

The center \(t\) acts by \(-1\) on each creation operator, so its action on \(\mathcal F_{\mathrm{NS}}\) is fermion parity. Thus
\(\mathcal F_{\mathrm{NS}}^G=(\mathcal F_{\mathrm{NS}}^{\mathrm{even}})^A\).
The even fermion algebra is the \(D_{24n}\) lattice algebra in the specified seed. The positive spinor summand completes it to \(V_{D_{24n}^{+}}\). Its momentum coordinates are all half-integral, so their squared norms are at least \(24n/4=6n\), and the minimum conformal weight is \(3n\). Therefore it contributes nothing at grade \(n>0\). At \(n=6\), its first possible grade is eighteen.

These observations identify the \(G\)-invariants in (5) at the critical grade with the actual untwisted invariant seed contribution. They do not identify a twisted module or a magnetic choice.

## Reynolds formula

Define

\[
F_{\pm}(q)=\prod_{j\ge0}(1\pm q^{j+1/2})^{48n},
\qquad
H_{\pm}(q)=\prod_{j\ge0}(1\pm q^{2j+1})^{24n}.
\tag{7}
\]

The identity and central element give \(F_+\) and \(F_-\). For an anisotropic lift, each pair of eigenvalues contributes
\((1+iz)(1-iz)=1+z^2\), giving \(H_+\). For a noncentral singular lift, the corresponding factor is
\((1+z)(1-z)=1-z^2\), giving \(H_-\). Averaging over the actual group order proves

\[
\boxed{
d^{\mathrm{untw}}_n
=\frac1{512}[q^n]
\left(F_++F_-+240H_++270H_-\right).
}
\tag{8}
\]

This verifies proposal equation (1), including the group denominator, both signs, and all multiplicities. Equivalently, first projecting to even fermion parity and then averaging over the \(256\) quotient elements gives the same denominator \(2\cdot256\).

Put \(x=q^{1/2}\). All mode exponents in the defining product for \(F_+\) are odd powers of \(x\), so \(F_-(x)=F_+(-x)\); their \(x^{2n}\) coefficients agree. Similarly \([q^n]H_-=(-1)^n[q^n]H_+\). At the even parameter \(n=6\), all corresponding plus and minus coefficients agree, so (8) reduces to

\[
d^{\mathrm{untw}}_6=\frac{A+255B}{256},
\qquad
A=[x^{12}]\prod_{\substack{s\ge1\\s\text{ odd}}}(1+x^s)^{288},
\qquad
B=[q^6]\prod_{\substack{s\ge1\\s\text{ odd}}}(1+q^s)^{144}.
\tag{9}
\]

Only \(s\le11\) enters \(A\), and only \(s\le5\) enters \(B\); factors above these cutoffs cannot contribute. Truncation is therefore exact.

## Exact arithmetic

The [reproducible Python script](../work/computation/extraspecial_sixteen_untwisted.py) computes all four series by two separate algorithms: truncated multiplication using integer binomial coefficients, and the logarithmic-derivative recurrence below. Let

\[
P_{\varepsilon,M}(z)=
\prod_{\substack{s\ge1\\s\text{ odd}}}(1+\varepsilon z^s)^M
=\sum_{j\ge0}a_jz^j,
\qquad
\sigma_{\mathrm{odd}}(j)=\sum_{\substack{s\mid j\\s\text{ odd}}}s.
\]

Expanding its logarithmic derivative gives

\[
\frac{zP'_{\varepsilon,M}}{P_{\varepsilon,M}}
=\sum_{j\ge1}\lambda_jz^j,
\qquad
\lambda_j=
\begin{cases}
M(-1)^{j+1}\sigma_{\mathrm{odd}}(j),&\varepsilon=1,\\
-M\sigma_{\mathrm{odd}}(j),&\varepsilon=-1.
\end{cases}
\tag{10}
\]

Indeed the contribution from an odd divisor \(s\mid j\) is
\(Ms(-1)^{j/s+1}\varepsilon^{j/s}\); since \(s\) is odd, \(j/s\) has the same parity as \(j\). Comparing coefficients proves the independent recurrence

\[
a_0=1,\qquad
ja_j=\sum_{i=1}^{j}\lambda_i a_{j-i}.
\tag{11}
\]

The script checks every division in (11) exactly and compares every retained coefficient with the binomial-product result. It then checks that the Reynolds numerator is divisible by \(512\) in every retained grade, with zero at all half-integral grades.

An independent reviewer also summed the complete odd-part occupation tuples. With \(M=288\) and \(C_j=\binom{M}{j}\), the fifteen partitions of twelve into odd parts give

\[
\begin{aligned}
A={}&C_{12}+M(C_9+C_7+C_5+C_3)
+C_2C_6+C_3^2+C_4\\
&+M^2C_4+2M^2C_2+C_2^2+3M^2.
\end{aligned}
\tag{12}
\]

For \(B\), the four occupation tuples of total degree six give

\[
B=\binom{144}{6}
+144\binom{144}{3}
+\binom{144}{2}
+144^2.
\tag{13}
\]

The script also evaluates these independently derived expressions at \(n=6\). All three methods agree:

| Critical trace | Exact coefficient |
| --- | ---: |
| \([q^6]F_+\) | \(548459154504255539904\) |
| \([q^6]F_-\) | \(548459154504255539904\) |
| \([q^6]H_+\) | \(11213572800\) |
| \([q^6]H_-\) | \(11213572800\) |

Consequently

\[
\begin{aligned}
2A+510B&=1096918314727433207808,\\
\frac{2A+510B}{512}&=2142418583452017984,\\
d^{\mathrm{untw}}_6\bmod24&=0,\qquad
d^{\mathrm{untw}}_6\bmod12=0,\qquad
d^{\mathrm{untw}}_6\bmod2=0.
\end{aligned}
\tag{14}
\]

The numerator is zero modulo \(512\cdot12=6144\). Divisibility is checked before passing to the quotient, so no division of a residue class is being presumed.

For additional reproducibility, the invariant dimensions in the same seed at integral grades zero through six are

\[
1,\quad153,\quad1107144,\quad2942172996,\quad
4175013828348,\quad3642465359626074,\quad
2142418583452017984.
\tag{15}
\]

The value \(153\) at grade one agrees with the dimension of \(\mathfrak{so}(18)\), the commutant current algebra of eighteen real Pauli blocks.

Run the saved calculation from the repository root with

~~~sh
uv run python research/lin-pei-divisibility/work/computation/extraspecial_sixteen_untwisted.py --n 6
~~~

The script uses only Python's standard library and exact integers. Its general positive-\(n\) option computes this untwisted representation invariant; it does not assert magnetic-extension existence at every parameter.

## Scope and review

At \(n=6\), the untwisted contribution is a multiple of twenty-four. Therefore, in any actual magnetic extension at this parameter with the specified untwisted seed action, its full critical coefficient modulo twenty-four, and hence modulo twelve, is determined entirely by the additional twisted contributions. This note establishes no vanishing or projection formula for those contributions and selects no coherent extension phase.

The author independently verified the finite trace formula, read the entire saved proof and script, and ran the saved product/recurrence calculation at \(n=6\). A separate reviewer obtained the same integers from odd-part occupations before receiving this script. The [final independent whole-proof and script review](extraspecial-sixteen-untwisted-independent-review-2026-10-06.md) passed without correction, including all fifteen displays, the exact twenty-four-divisibility, and one final execution of the saved script. The author read that entire saved review, and the parent independently read and passed the complete proof and script. Only this review-status paragraph changed after the final gate. This proof, script, and independent review are now frozen.
