# Incidence with the complementary-support cutoff

This is a separate follow-up to the reviewed [incidence note](isotropic-incidence.md). It imposes the additional necessary condition that no two complementary nonzero Ising supports can both contribute at grade \(n\). The resulting coefficient constraints still admit failures of parity and divisibility by four. These are arithmetic witnesses, not VOAs or full characters.

The full entry and the Markdown skill were read. No additional classification or modularity assumption is introduced: the actual extension space and coordinate trace identities are those already source-audited in [framed-sign.md](framed-sign.md), [framed-arithmetic.md](framed-arithmetic.md), and the incidence note.

## Constraint

Use \(\mathcal A=D\oplus D^*\), \(t=\mathbf1\), and \(Q(I,\lambda)=\lambda(t+I)\), with \(s=\dim D\). For every maximal totally singular subgroup \(L\), write \(S\) for its support image and \(k=s-\dim S\). Then \(t\in S\) and each support in \(S\) has \(2^k\) representatives in \(L\).

At grade \(n\), a nonzero actual coefficient requires \(|I|\le16n\). Since \(|I|+|t+I|=48n\), the allowed support set contains at most one member of every pair \(\{I,t+I\}\). We impose that restriction, including vanishing on the full support \(t\), while allowing zero as a support.

For each actual frame column \(\ell\in D^*\), one has \(\ell(t)=1\), and the exact trace constraint is

\[
d_L-3b_{L,\ell}\in24\mathbb Z,
\qquad b_{L,\ell}=\sum_{(I,\lambda)\in L}\ell(I)a_{I,\lambda}.
\tag{1}
\]

Only the coordinate columns are justified in (1); an arbitrary functional with \(\ell(t)=1\) need not occur as a column. The columns span \(D^*\), so any frame supplies a basis among them. An abstract test using only such a basis is a necessary-condition test. The modulus-four witness below satisfies the stronger condition for every \(\ell(t)=1\), so this distinction does not limit that witness.

The ineffective fusion equalities are also retained: whenever \(\ell\) is a coordinate column and \(\ell(I)=1\),

\[
a_{I,\lambda}=a_{I,\lambda+\ell}.
\tag{2}
\]

This is the character equality from fusing by the corresponding coordinate word inside the \(1/16\)-support. Such a shift preserves singularity because \(\ell(t+I)=0\).

## Modulus-four witness in every dimension

Assume \(s\ge4\), choose a complement \(D=\langle t\rangle\oplus H\), and choose \(0\ne b\in H\). Put \(a=t+b\). Define nonnegative integer coefficient data on the singular vectors by

\[
c_{I,\lambda}=
\begin{cases}
4\lambda(b),&I=0,\\
6,&I=a,\\
2,&I\in H\setminus\{0,b\},\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
\]

Here \(\lambda(b)\) is interpreted as zero or one. The positive nonzero supports belong to

\[
\bigl(H\setminus\{0,b\}\bigr)\cup\{t+b\},
\]

which contains no complementary pair. The data are constant along every nonzero singular support fiber, so (2) holds for every possible coordinate column. At support zero (2) imposes no shift.

For a maximal singular \(L\), let \(d_L^c=\sum_Lc\). If \(b\in S\), its support-zero fiber \(\operatorname{Ann}(S)\) has \(\lambda(b)=0\), and the other contributions give

\[
d_L^c=2^k\left(2(2^{\dim S-1}-2)+6\right)
=2^s+2^{k+1}.
\]

If \(b\notin S\), neither \(b\) nor \(t+b\) contributes. The nonzero supports give \(2^s-2^{k+1}\); half of \(\operatorname{Ann}(S)\) has \(\lambda(b)=1\), giving \(2^{k+1}\) at support zero. Thus in all cases

\[
\boxed{d_L^c=2^s+2^{k+1}\mathbf1_{b\in S}.}
\tag{4}
\]

It follows immediately that every proper-support extension sum is divisible by four, each lattice-endpoint sum is divisible by eight, and every full-support sum equals \(2^s+2\), which is two modulo four.

To check all trace constraints modulo eight, fix any \(\ell(t)=1\) and put

\[
M=\#\{I\in H\cap S:\ell(I)=1\}.
\]

The restriction to \(H\cap S\) is either zero, giving \(M=0\), or nonzero, giving \(M=2^{\dim S-2}\). If \(b\notin S\), then

\[
d_L^c-3b_{L,\ell}^c=2^s-6\cdot2^kM.
\tag{5}
\]

If \(b\in S\), put \(\epsilon=\ell(b)\). The negative sum is \(2^k(2M+6-8\epsilon)\), so

\[
d_L^c-3b_{L,\ell}^c
=2^s-6\cdot2^kM-16\cdot2^k+24\cdot2^k\epsilon.
\tag{6}
\]

In both cases the first two terms equal either \(2^s\) or \(-2^{s-1}\), both divisible by eight for \(s\ge4\). All remaining terms in (6) are divisible by eight. Consequently, setting \(a_{I,\lambda}=3c_{I,\lambda}\) gives

* Nonnegative integral coefficients with no complementary positive supports.
* Every ineffective fusion equality.
* Every coordinate trace congruence (1), even for all possible \(\ell(t)=1\).
* Proper-support extension sums divisible by 12 and lattice-endpoint sums divisible by 24.
* Full-support extension sums \(3(2^s+2)\equiv2\pmod4\).

Thus adding the complementary-support cutoff to all the preceding incidence constraints still does not prove divisibility by four.

## Exact parity witness in every dimension

For \(s\ge3\), choose independent \(a,b,c\in D\) with \(t=a+b+c\), and put \(R=\langle a,b,c\rangle\). Suppose the coordinate columns evaluate to one on exactly one of \(a,b,c\). This is exactly the condition that these three supports form a partition of the frame coordinates. Define the following nonnegative data on singular pairs:

\[
c_{a,\lambda}=4+3(-1)^{\lambda(b)},
\qquad
c_{b,\lambda}=c_{c,\lambda}=4+3(-1)^{\lambda(a)},
\tag{7}
\]

with all other coefficients zero. Each displayed coefficient is either one or seven. There is no complementary positive pair. A coordinate column selecting the given support vanishes on its chosen other support, so the fusion equalities (2) hold.

If \(R\not\subset S\), at most one of \(a,b,c\) belongs to \(S\): two of them together with \(t\) would generate \(R\). If one belongs to \(S\), its chosen other support is outside \(S\), so the corresponding character \((-1)^{\lambda(b)}\) or \((-1)^{\lambda(a)}\) sums to zero over each coset of \(\operatorname{Ann}(S)\). Its sector sum is therefore \(4\cdot2^k\). Since \(S\ne D\), \(k\ge1\). Thus the total and each negative coordinate sum are zero modulo eight.

If \(R\subset S\), the fiber \(\operatorname{Ann}(S)\) kills \(R\). The induced graph map \(S\to S^*\) has a symmetric bilinear form \(B\), and singularity gives

\[
B(a,b)=B(a,c),\qquad
B(b,a)=B(b,c),\qquad
B(c,a)=B(c,b).
\]

All three off-diagonal values are therefore equal. Each of the three positive sectors has the same sum \(2^ku\), with \(u\in\{1,7\}\). Every coordinate selects exactly one sector, so

\[
d_L^c=3\cdot2^ku=3b_{L,\ell}^c.
\tag{8}
\]

In either case all coordinate traces vanish modulo eight. Every proper-support sum is even, every lattice-endpoint sum is zero, and every full-support sum is three or 21, hence odd. Scaling by three gives trace congruences modulo 24 and preserves the odd parity. This proves an all-dimensional parity obstruction under the stated shape of the actual coordinate columns.

For the finite verification, use binary integer coordinates with \(t=1\), \((a,b,c)=(2,4,7)\), and coordinate basis \(\ell\in\{1,3,5\}\) when \(s=3\). Formula (7) becomes

\[
c_{2,\lambda}=\begin{cases}1,&\lambda\mathbin{\&}4\ne0,\\7,&\lambda\mathbin{\&}4=0,\end{cases}
\qquad
c_{I,\lambda}=\begin{cases}1,&\lambda\mathbin{\&}2\ne0,\\7,&\lambda\mathbin{\&}2=0,\end{cases}
\quad(I=4,7),
\tag{9}
\]

with all other coefficients zero. Here \(\mathbin{\&}\) is bitwise conjunction, so the displayed conditions simply read a specified binary coordinate. The zero graph has sum 21.

The same formula works in dimension four, with coordinate basis \(\{1,3,5,9\}\), and ignores the additional label bit. Direct exact enumeration checks all assertions for all 30 maximal singular subgroups at \(s=3\), and all 270 at \(s=4\).

The parity witness does not satisfy traces for a functional evaluating to one on all three positive supports. Such a functional is absent from the actual coordinate set of a three-part support partition. Imposing its trace would add a hypothesis that is not available for that frame.

## Realization limit

The abstract support cutoff is strictly weaker than the genuine module-dimension condition. The modulus-four witness need not fail even at the level of possible binary support weights. For \(s=4\), take a block of length \(16n\), and on the remaining \(32n\) coordinates take \(\operatorname{RM}(1,2)\) with each of its four coordinates repeated \(8n\) times. Let \(a\) be the first block indicator, let \(H\) be that repeated three-dimensional Reed–Muller code, and let \(b\) be the full indicator of the second block. Then

\[
D=\langle a\rangle\oplus H,
\qquad t=a+b,
\]

is a length-\(48n\) triply even code containing \(t\). Every positive nonzero support in (3) has weight exactly \(16n\). Thus the numerical cutoff can hold for a genuine triply even binary code.

Nevertheless, for such a support the actual Ising-sector multiplicity is \(2^{8n-u_I}\), where \(u_I\le s-1=3\). Every actual coefficient in that support is therefore divisible by \(2^{8n-3}\), at least 32. The assigned coefficients \(3\cdot2\) and \(3\cdot6\) fail this requirement. No actual VOA realization is claimed. The smaller parity examples are likewise excluded by the already proved exact low-dimensional multiplicity theorem.

### Uniform exclusion

Both scaled coefficient witnesses are excluded in every stated dimension, without a bound on \(s\). Put \(N=48n\), and suppose first that the modulus-four witness has actual binary support weights satisfying the necessary cutoff. Its positive support \(a=t+b\) has weight at most \(N/3\), so \(|b|\ge2N/3\). For any \(I\in H\setminus\{0,b\}\), both \(I\) and \(I+b\) are positive supports. Therefore

\[
\frac{2N}{3}\le |b|
\le |I|+|I+b|
\le\frac{2N}{3}.
\tag{10}
\]

Equality forces \(|b|=2N/3\) and \(|I|=|I+b|=N/3\). The equality in the binary-weight triangle inequality also says that \(I\) and \(I+b\) have disjoint supports, so both are supported inside \(b\). This applies to every \(I\in H\setminus\{0,b\}\); consequently every word of \(H\) is supported inside \(b\), and every positive nonzero support of the witness, including \(a\), has weight exactly \(N/3=16n\).

For the parity witness, the actual-column hypothesis already says that \(a,b,c\) partition the frame coordinates. Their weights sum to \(N\), and each positive support must have weight at most \(N/3\). Hence all three weights are exactly \(16n\).

At this threshold the \(1/16\) factors alone have total ground weight \(n\). A constituent can contribute at grade \(n\) only if every outside Ising factor has vacuum label and all factors are in their highest-weight spaces. There are no descendants at that grade and only one possible complete Ising label. The exact multiplicity formula in [framed-arithmetic.md](framed-arithmetic.md) therefore gives, for each actual support sector of weight \(16n\),

\[
\boxed{\dim(V^I)_n\in\{0,\;2^{8n-u_I}\},}
\qquad u_I=\operatorname{rank}(D\longrightarrow\mathbb F_2^I).
\tag{11}
\]

The nonzero alternative is a power of two, including one; its exponent is nonnegative because it is the actual constituent multiplicity. No low-dimensional estimate on that exponent is needed. Code-coset twists have the same multiplicity and only change the outside-label coset, so the same zero-or-power-of-two conclusion holds for their grade-\(n\) dimensions. Already the untwisted sectors \(W_{I,0}=V^I\) suffice for the exclusion.

The scaled modulus-four data assign six or 18 to every positive nonzero support, while the scaled parity data assign three or 21. None is a power of two. In particular, their \(\lambda=0\) coefficients contradict (11). Thus neither scaled all-dimensional witness can be the grade-\(n\) coefficient table of an actual holomorphic framed VOA, even if its support sizes satisfy the full numerical cutoff. This exclusion concerns the displayed coefficient tables; it does not exclude different tables satisfying the same incidence congruences.

The conclusion is limited but precise: full incidence, coordinate traces, ineffective fusion, complementary-support vanishing, and even feasible support sizes do not by themselves remove the final residue. A successful argument must retain additional Ising multiplicity or branching-character information.

## Verification and review

The new [cutoff check](isotropic_cutoff_check.py) solves the congruence systems exactly over \(\mathbb Z/8\mathbb Z\), reusing the reviewed incidence enumerator. It considers all maximal allowed support orientations containing zero and choosing one word from each other complementary pair; smaller allowed sets are included by setting extra coefficients to zero. The searches stop on a witness, so no exhaustive exclusion is claimed unless explicitly reported.

The `--closed` and `--parity-witness` modes directly verify the displayed data against every maximal singular subgroup, independently of solving the congruence system. They passed at \(s=4\), and the parity mode also passed at \(s=3\). Equations (3)–(8) prove the stated all-dimensional witnesses without a dimension-limited enumeration.

The focused reviewer independently derived both all-dimensional witnesses, checked the distinction between actual columns and arbitrary functionals, verified the triply even support-code example and the multiplicity exclusion, and reran all three direct checks successfully on 2026-09-29. No actual VOA counterexample or universal divisibility theorem is asserted.

The subsequent integration review and its focused reviewer independently checked the uniform exclusion (10)–(11): the cutoff forces every positive support to have weight \(16n\), and the exact-threshold coefficient must be zero or a power of two. This extends the explicit realization exclusion from the low-dimensional examples to both complete witness families.
