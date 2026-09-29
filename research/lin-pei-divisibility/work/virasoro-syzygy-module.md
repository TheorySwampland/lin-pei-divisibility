# The filtered module of Virasoro corrections

Status: for every allowed central charge, the genuine independent-jet syzygies of the fixed ten contractions \(p[1]b_i\) form a free \(\mathbb C[j]\)-module with generator pole orders \(4,4,5,5\). Their dimension at pole bound \(R\ge4\) is exactly \(4R-14\). This classifies the universal trace identities among these contractions and gives a necessary pole bound for their full grade redistribution. A precise four-dimensional trace test controls propagation of full redistribution. Its nonvanishing on arbitrary actual VOAs is not proved, and neither redistribution nor this module theorem establishes the parity of the total moment. Independent review passed.

The full [entry](../ENTRY.md) was read. This note continues the [universal complex normalization](virasoro-character-normalization.md) and [fixed-profile failure and repair](virasoro-profile.md), in new files. The word “formal” refers to keeping Serre jets independent when proving a state-trace identity. Such a syzygy gives an actual identity on every VOA at the stated charge. It does not mean that a formal character is being treated as an actual VOA.

## The filtered space

Fix \(c=24n\), \(n\ge1\), and retain

\[
p=b_1=w_{(3,2,2,2)},\qquad A_i=Z_V(p[1]b_i),
\qquad w_i=9+\operatorname{wt}[b_i]-2.
\]

The ten contraction weights are

\[
(w_i)=(16,18,18,20,20,20,22,22,22,22).
\]

The audited PBW and Ward recurrences give universal trace operators

\[
\Phi_c(p[1]b_i)=\sum_{r=0}^{5}a_{ri}(c,E_4,E_6)f_r,
\qquad \operatorname{wt}(a_{ri})=w_i-2r,
\tag{1}
\]

where the \(f_r\) are independent symbols of weights \(2r\). Some of the displayed coefficients are zero. Their actual orders are \(3,4,4,5,5,5,3,5,4,4\).

Let \(\mathcal K_R(c)\) consist of multiplier vectors \(h=(h_i)\) satisfying

\[
h_i\in M_{-w_i}^{!}\cap q^{-R}\mathbb C[[q]],\qquad
\sum_i h_i\Phi_c(p[1]b_i)=0
\tag{2}
\]

as an identity in the independent jets. Put \(\mathcal K(c)=\bigcup_R\mathcal K_R(c)\). Multiplication by \(j=E_4^3/\Delta\) sends \(\mathcal K_R\) into \(\mathcal K_{R+1}\).

The corresponding multiplier matrices are supported on the \(p=b_1\) row and column. This note does not classify arbitrary symmetric matrices on the same ten states: those may also use the contractions \(b_i[1]b_j\) with \(i,j\ge2\). These spaces are also smaller than the possible kernel obtained after substituting a particular character in (1). Character-specific differential relations can create additional corrections, which are not classified here.

Multiplying each entry by \(\Delta^R\) identifies its multiplier space with \(M_{12R-w_i}\). Consequently (2) is the kernel of a finite map

\[
K_R(c):\bigoplus_{i=1}^{10}M_{12R-w_i}
\longrightarrow\bigoplus_{r=0}^{5}M_{12R-2r}.
\tag{3}
\]

Use the monomial basis in \(E_4,E_6\) on every summand. The modular ring description and Serre derivative normalization are the standard ones in [Kaneko–Zagier, §1](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/genjacobi.pdf); the state-trace map itself is recomputed from the actual bracket products, using the primary-source Ward identity cited in the preceding certificate.

## The cusp constraint

Define the six-by-ten rational matrix

\[
\mathsf A_\infty(c)=\bigl(a_{ri}(c,1,1)\bigr)_{0\le r\le5,\ 1\le i\le10}.
\tag{4}
\]

Its first six columns have determinant

\[
\boxed{\frac{603c(2c-1)^3(2c+87)(5c+22)^2}
{343127153344898949679152500}.}
\tag{5}
\]

It is nonzero at every allowed charge. Thus

\[
L_c:=\ker\mathsf A_\infty(c),\qquad \dim L_c=4.
\]

For \(h\in\mathcal K_R\), define its leading vector by

\[
\ell_R(h)=([q^{-R}]h_i)_{i=1}^{10}.
\]

Taking the leading coefficient of each modular coefficient in (2) gives \(\ell_R(h)\in L_c\). Its kernel is exactly \(\mathcal K_{R-1}\), because vanishing of all ten leading coefficients lowers the pole of every entry. Therefore

\[
\boxed{\mathcal K_R/\mathcal K_{R-1}\hookrightarrow L_c,
\qquad \dim\mathcal K_R-\dim\mathcal K_{R-1}\le4.}
\tag{6}
\]

This bound does not use a character or any positivity assumption.

## Two finite rank certificates

The exact matrices in (3) have sizes \(18\times16\) at \(R=3\) and \(24\times26\) at \(R=4\). The [verification script](virasoro_syzygy_module_check.py) recomputes them with symbolic \(c\). In its specified monomial ordering, the first sixteen rows and columns of \(K_3\), and the first twenty-four columns of \(K_4\), give nonzero square minors for all \(c\ge24\).

Up to nonzero rational constants, their determinants are

\[
\begin{aligned}
D_3(c)={}&c^4(c+3)(2c-1)^8(5c+3)(5c+22)^5\\
&\quad\cdot(7c+68)(193c+2521)R_8(c),\\
D_4(c)={}&c^5(2c-1)^{13}(5c+3)(5c+22)^9Q_7(c),
\end{aligned}
\tag{7}
\]

where \(Q_7\) is the positive charge polynomial in the universal character certificate, and

\[
\begin{aligned}
R_8(c)={}&17942773c^8+512329227c^7+5573124988c^6\\
&+27475683773c^5+42235160870c^4-134189552352c^3\\
&-548022171616c^2-422512310528c+197889060864.
\end{aligned}
\tag{8}
\]

For every irreducible factor of the computed determinants, its monic normalization has nonnegative coefficients after \(c=24(t+1)\), with strictly positive constant coefficient. The checker verifies this exact polynomial positivity certificate. It evaluates actual determinants, rather than inferring specialized rank merely from a generic rational row reduction.

Hence

\[
\boxed{\mathcal K_3=0,\qquad\dim\mathcal K_4=2}
\tag{9}
\]

at every allowed charge. All smaller nonnegative pole spaces vanish as well, by inclusion in \(\mathcal K_3\).

## All-pole theorem

**Theorem.** For every \(c=24n\), the filtered syzygy module satisfies

\[
\boxed{\dim\mathcal K_R=4R-14\quad(R\ge4).}
\tag{10}
\]

For every \(R\ge5\), the leading map induces an isomorphism

\[
\mathcal K_R/\mathcal K_{R-1}\cong L_c.
\tag{11}
\]

Moreover, \(\mathcal K(c)\) has a free \(\mathbb C[j]\)-basis with pole orders \(4,4,5,5\).

**Proof.** The dimension formula for holomorphic modular forms gives, for \(R\ge4\),

\[
\begin{aligned}
\sum_i\dim M_{12R-w_i}&=6(R-1)+4(R-2)=10R-14,\\
\sum_{r=0}^5\dim M_{12R-2r}&=(R+1)+4R+(R-1)=6R.
\end{aligned}
\]

The kernel in (3) thus has dimension at least \(4R-14\). On the other hand, (6) and (9) give

\[
\dim\mathcal K_R\le2+4(R-4)=4R-14.
\]

Equality proves (10), and every increment after pole four has dimension four. This proves (11). In particular, every map (3) at \(R\ge4\) is onto its entire formal-jet target.

Choose a basis \(g_1,g_2\) of \(\mathcal K_4\). Their leading vectors are independent because \(\mathcal K_3=0\). By (11), choose \(g_3,g_4\in\mathcal K_5\) whose leading vectors complete them to a basis of \(L_c\). Given \(h\in\mathcal K_R\), \(R\ge5\), subtract a linear combination of

\[
j^{R-4}g_1,\quad j^{R-4}g_2,\quad
j^{R-5}g_3,\quad j^{R-5}g_4
\]

to cancel its leading vector. The remainder lies in \(\mathcal K_{R-1}\). Descending induction proves generation over \(\mathbb C[j]\). A polynomial relation among the four generators has a highest pole; its leading term is a relation among their four independent leading vectors, which is impossible. The basis is therefore free. ∎

The theorem supplies a basis at each allowed charge; it does not choose one rational formula for a basis simultaneously at every charge. At rational charges the finite linear systems permit bases with rational coefficients.

## A necessary pole bound for full redistribution

Now let \(V\) be an actual target VOA with \(V_1=0\), and define

\[
t_i(s)=\operatorname{Tr}_{V_s}o(p)o(b_i),\qquad
\Gamma_R(h)_s=2n\sum_i[q^{n-s}]h_i\,t_i(s).
\tag{12}
\]

Every original odd vacuum Virasoro zero mode vanishes through grade three, by the argument in the profile note. Consider the full potential coordinate set \(4\le s\le n+R\). Its zero-sum hyperplane \(H_R\) has dimension \(n+R-4\). Zhu recursion and the weight-two residue identity give \(\Gamma_R(\mathcal K_R)\subset H_R\).

**Corollary.** Full redistribution by independent-jet syzygies among these ten contractions at pole \(R\ge4\) requires

\[
\boxed{R\ge\left\lceil\frac{n+10}{3}\right\rceil.}
\tag{13}
\]

Indeed, the dimension of the image is at most \(4R-14\), whereas the required hyperplane has dimension \(n+R-4\). If some potential coordinate vanishes for every correction, this only adds an obstruction to filling that full hyperplane.

In particular, pole four can fill this space only for \(n\le2\). The earlier profiles for \(J\) and \(J^2\) attain precisely those cases. The actual Moonshine tensor cube already shows why that full-redistribution statement cannot extend to all charges at the same pole: its required hyperplane has dimension three, while \(\mathcal K_4\) has dimension two.

This is not an obstruction to repairing a particular normalization profile. It also does not exclude additional pairings among the same ten states, character-specific syzygies, a larger state family, or another proof of arithmetic. No divisibility counterexample follows.

## Exact propagation criterion

The structural theorem removes the need to compute new syzygies when testing the next grade. For \(R\ge5\), the new coordinate at \(s=n+R\) is

\[
\Gamma_R(h)_{n+R}=2n\,t(n+R)\cdot\ell_R(h),
\qquad t(s)=(t_i(s))_{i=1}^{10}.
\tag{14}
\]

Because (11) is onto, a correction with nonzero new coordinate exists exactly when

\[
\boxed{t(n+R)\notin\operatorname{rowspan}\mathsf A_\infty(c).}
\tag{15}
\]

Equivalently, adjoining the row \(t(n+R)\) to (4) raises its rank from six to seven. Four rational linear functionals, obtained from any basis of \(L_c\), give the same test.

**Proposition.** If \(\Gamma_{R-1}(\mathcal K_{R-1})=H_{R-1}\), then \(\Gamma_R(\mathcal K_R)=H_R\) if and only if (15) holds.

**Proof.** Old profiles embed with their new coordinate zero. They already span that codimension-one subspace of \(H_R\). A vector with nonzero new coordinate supplies the remaining dimension. If (15) fails, every correction has new coordinate zero, so surjectivity is impossible. ∎

For a fixed generator \(h\) of pole \(R_0\), multiplication by \(j^{R-R_0}\) preserves its leading vector. This gives a sufficient test using one fixed vector whose pairing with \(t(s)\) never vanishes in the required tail. The other coordinates do not simply shift: they involve traces evaluated on different grades. No such all-grade nonvanishing statement is established here.

The criterion (15) uses actual traces, all of which are determined by the character through the universal Virasoro trace operators. It does not by itself supply new VOA realizability information. A full-rank starting pole and the required nonvanishing tail remain to be proved for general characters.

## The arithmetic still needed

Even complete redistribution preserves the total

\[
S=\frac n6\operatorname{CT}(E_2Z_V)
=\frac n6\dim V_n-4n\sum_{m=1}^{n}\sigma_1(m)\dim V_{n-m}.
\tag{16}
\]

Thus \(S\in2\mathbb Z\) is exactly the desired \(12\mid n\dim V_n\). After higher-Zhu augmentation, even scalar profiles yield the finite arithmetic decompositions except for the additional Pfaffian condition at a grade of dimension four. The earlier [redistribution criterion](anomaly-redistribution.md) therefore still applies: full profile span would not prove the unknown total parity.

The established advance is the complete filtered module of identities among the ten fixed contractions, its uniform pole restriction, and the explicit next-grade trace test. The remaining input must establish the needed arithmetic for actual VOAs, or rule out formal violating character data by further structure. Rational syzygies and character fitting alone do neither.

## Verification

Run

```sh
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_syzygy_module_check.py
```

The checker recomputes the ten actual symbolic contractions, their formal-jet orders, the cusp determinant (5), and the two fixed square minors giving (9). It certifies absence of exceptional allowed charges by exact polynomial positivity after shifting \(c\). The displayed all-pole dimensions and free basis follow from the written argument, rather than extrapolation of finite-pole ranks.

Independent review by `trace_audit` passed the symbolic checker and the written argument, including the leading-vector induction, free basis, necessary pole bound, exact propagation criterion, and arithmetic limitation. The review prompted the explicit restriction to the ten contractions \(p[1]b_i\); the result does not classify all pairings among their ten underlying states.
