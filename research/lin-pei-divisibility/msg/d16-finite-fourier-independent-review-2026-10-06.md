# D16 finite Fourier review

Author: Lacia, geometry/duality_scan/frobenius_spanning_audit. Date: 2026-10-06. This is an independent finite-space audit of the [D16 pair-cusp prospect](root-d16-pair-cusp-prospect-2026-10-06.md), under the full [research entry](../ENTRY.md).

**Verdict: PASS for the proposed finite quadratic space, root and norm-four class counts, and the two finite Fourier formulas.** The derivation below proves the counts analytically and checks representative invariance explicitly. The final section additionally records a complete independent saved-file **PASS** for the main note's root cusp argument and exact residual singular boundary, using the previously proved cusp basis. The prospect's D16 modular coset-theta formulas and lattice contraction remain outside this audit. No finite shell agreement is used as proof, and no numerical test was needed.

## Lattice and quotient

Put

\[
D=\{z\in\mathbb Z^{16}:\textstyle\sum_i z_i\equiv0\pmod2\},
\qquad h=(\tfrac12)^{16},
\qquad U=D\cup(h+D).
\tag{1}
\]

The union is a lattice because \(2h=\mathbf1\in D\). It is integral: \((h,z)=\frac12\sum_i z_i\in\mathbb Z\) for \(z\in D\), and \((h,h)=4\). It is even, since integer vectors in \(D\) have even norm and

\[
\|h+z\|^2=4+\sum_i z_i(z_i+1)\in2\mathbb Z.
\tag{2}
\]

The covolume of \(D\) is two and \([U:D]=2\), so \(U\) has covolume one. Integrality therefore makes it unimodular. Its minimum nonzero norm is two: the integer sector contains roots, and the half-integral sector has norm at least \(16/4=4\).

The exact doubled lattice is

\[
\boxed{
2U=\{z\in\mathbb Z^{16}:
z_i\text{ all have the same parity},\quad
\textstyle\sum_i z_i\equiv0\pmod4\}.
}
\tag{3}
\]

Indeed, \(2D\) consists of the all-even vectors with coordinate sum divisible by four, and \(2h+2D=\mathbf1+2D\) consists of the all-odd vectors with the same sum condition. Conversely, either parity condition in (3) recovers the corresponding one of these two sets.

Set \(E=U/2U\), and use the conventions

\[
q([x])=\frac{(x,x)}2\pmod2,
\qquad b([x],[y])=(x,y)\pmod2.
\tag{4}
\]

Both expressions are independent of representatives: replacing \(x\) by \(x+2u\) changes the first expression by \(2(x,u)+2(u,u)\) and the second by \(2(u,y)\). The polar identity is \(q(a+c)=q(a)+q(c)+b(a,c)\). The space has dimension sixteen over \(\mathbb F_2\), hence \(|E|=2^{16}\). The form \(b\) is nondegenerate: if \((x,U)\subset2\mathbb Z\), then \(x/2\in U^*=U\), so \([x]=0\).

The class

\[
v=[2e_1]
\tag{5}
\]

is nonzero and singular. Nonzero follows either from \(e_1\notin U\) or from (3); singular follows from \(\|2e_1\|^2/2=2\). Moreover,

\[
b(v,[x])=2x_1\pmod2
=\begin{cases}
0,&x\in D,\\
1,&x\in h+D.
\end{cases}
\tag{6}
\]

Thus the integer classes are exactly \(v^\perp\), and the half-integral classes are its other affine coset. Each set has \(2^{15}\) elements. Changes by \(2U\) preserve these two sectors.

## Binary class description

Every vector in either sector has a unique expression

\[
x=t h+c+2z,
\qquad t\in\{0,1\},\quad
c\in\{0,1\}^{16},\quad |c|\text{ even},\quad z\in\mathbb Z^{16}.
\tag{7}
\]

Write \(u=\sum_i z_i\pmod2\). Within a fixed sector, two such expressions represent the same class exactly when their binary data satisfy

\[
(c',u')=(c,u)
\quad\text{or}\quad
(c',u')=(\mathbf1-c,u).
\tag{8}
\]

For equal parity vectors this is the \(2D\) condition. For complementary parity vectors, their difference is \(\mathbf1+2(z'-z-c)\); membership in \(2U\) again requires \(u'=u\), since \(|c|\) is even. Consequently each sector is parametrized, as a set, by an even binary support modulo complementation and one lift bit \(u\). There are \((2^{15}/2)\cdot2=2^{15}\) classes in each sector. This is a set parametrization; no coordinatewise rule for vector-space addition is presumed.

The quadratic values are especially simple:

\[
q([c+2z])=|c|/2\pmod2,
\qquad
q([h+c+2z])=u.
\tag{9}
\]

For the second identity, the norm divided by two is
\(2+|c|+\sum_i z_i+2(c,z)+2(z,z)\), which reduces to \(u\). Complementation preserves both formulas because \(16-|c|\) and \(|c|\) have equal half-weight parity, and the lift bit in (8) is unchanged.

## Gauss sum and type

The integer-sector Gauss sum is

\[
\begin{aligned}
G_{\mathrm{int}}
&=\sum_{\substack{0\le j\le16\\j\text{ even}}}
\binom{16}{j}(-1)^{j/2}\\
&=\operatorname{Re}(1+i)^{16}=256.
\end{aligned}
\tag{10}
\]

The factor of two from the two lift bits cancels the factor of two from identifying complementary supports; this is why no additional normalization appears in (10).

In the half-integral sector the two lift bits have opposite quadratic values, so their contributions cancel. Equivalently, translation by \(v\) pairs classes without fixed points and reverses \(q\), since \(q(v)=0\) and \(b(v,x)=1\) there. Hence

\[
\boxed{\sum_{a\in E}(-1)^{q(a)}=256=2^8.}
\tag{11}
\]

Thus \(E\) is the plus sixteen-space, with Arf invariant zero. This conclusion uses the explicit finite sum, not a lattice signature formula. Equivalently, the usual hyperbolic-plane decomposition of a nonsingular binary quadratic space gives Gauss sign \(+\) in the plus case and \(-\) in the minus case; (11) fixes that sign unambiguously.

The exact singular and anisotropic counts are

\[
\#\{q=0\}=\frac{2^{16}+2^8}{2}=32896,
\qquad
\#\{q=1\}=\frac{2^{16}-2^8}{2}=32640.
\tag{12}
\]

The half-integral sector contributes \(16384\) to each count. The integer sector contributes \(16512\) singular and \(16256\) anisotropic classes.

## Root class

The norm-two vectors of \(U\) are precisely

\[
\Phi=\{\pm e_i\pm e_j:1\le i<j\le16\},
\qquad |\Phi|=4\binom{16}{2}=480.
\tag{13}
\]

There is no half-integral root because that sector has minimum norm four. If two distinct roots \(\alpha,\beta\) have the same class, then \((\alpha-\beta)/2\in U\) is nonzero. The minimum norm condition implies

\[
2\le\left\|\frac{\alpha-\beta}{2}\right\|^2
=1-\frac{(\alpha,\beta)}2,
\]

while Cauchy gives \((\alpha,\beta)\ge-2\). Equality is forced and \(\beta=-\alpha\). Conversely, opposite roots always have the same class. Therefore

\[
R=\{[\alpha]:\alpha\in\Phi\},
\qquad |R|=240,
\qquad j_1(a)=2\quad(a\in R).
\tag{14}
\]

All root classes are anisotropic, and every other class has \(j_1=0\). In the binary description they are exactly the integer classes of parity weight two or fourteen, with either lift bit. A fixed two-element support has two classes, distinguished by the parity of the number of negative signs, and each class has two roots. This separately confirms the normalization in (14).

## Norm-four class

An integer vector of norm four has either one coordinate \(\pm2\) or four coordinates \(\pm1\). A half-integral vector of norm four must have every coordinate equal to \(\pm1/2\). These exhaust all possibilities by the coordinatewise norm bound.

The vectors \(\pm2e_i\) all represent \(v\): their pairwise differences are twice vectors of \(D\). There are exactly thirty-two of them. None is equivalent to a four-support vector by (3), so

\[
j_2(v)=32.
\tag{15}
\]

For four-support integer vectors, equivalence requires identical supports: two supports of size four cannot be complements in a sixteen-element set. On a fixed support, (8) identifies precisely the sign patterns with equal minus-sign parity. Thus there are two classes per support, eight vectors per class, and

\[
\#\{\text{four-support norm-four classes}\}
=2\binom{16}{4}=3640,
\qquad j_2=8.
\tag{16}
\]

A half-sign vector belongs to \(U\) exactly when it has an even number of negative coordinates, giving \(2^{15}=32768\) vectors. If two half-sign vectors are equivalent, their difference has coordinates in \(\{0,\pm1\}\). Equation (3) forces this difference either to vanish everywhere or to be odd everywhere. The latter case means that the vectors are opposite. Hence there are \(16384\) such classes with two norm-four vectors each.

These are exactly the intrinsically defined set

\[
\boxed{S=\{a\in E:q(a)=0,\ b(v,a)=1\}.}
\tag{17}
\]

For a direct surjectivity proof, a singular half-integral class in (7) has \(u=0\), so \(z\in D\) and it is equivalent to \(h+c\). It is also equivalent to \(h-c\), since \(c\in D\) and their difference is \(2c\). The latter vector is a half-sign vector with even minus-sign parity. Thus (17) is proved independently of merely matching the two cardinalities.

The complete low-shell table is:

| Class family | Number of classes | \(q\) | \(j_1\) | \(j_2\) |
| --- | ---: | ---: | ---: | ---: |
| Zero | \(1\) | \(0\) | \(0\) | \(0\) |
| \(v\) | \(1\) | \(0\) | \(0\) | \(32\) |
| Integer support weight \(2\) or \(14\), namely \(R\) | \(240\) | \(1\) | \(2\) | \(0\) |
| Integer support weight \(4\) or \(12\) | \(3640\) | \(0\) | \(0\) | \(8\) |
| Integer support weight \(6\) or \(10\) | \(16016\) | \(1\) | \(0\) | \(0\) |
| Integer support weight \(8\) | \(12870\) | \(0\) | \(0\) | \(0\) |
| Half-integral singular class, namely \(S\) | \(16384\) | \(0\) | \(0\) | \(2\) |
| Half-integral anisotropic class | \(16384\) | \(1\) | \(0\) | \(0\) |

The integer counts use the two lift bits and support complementation: \(2\binom{16}{6}=16016\), while the weight-eight count is \(2\binom{16}{8}/2=12870\). In particular, exactly \(20025\) nonzero singular classes contain norm-four vectors; the remaining \(12870\) nonzero singular classes have parity weight eight. The total shell sizes are

\[
\#\{x\in U:\|x\|^2=2\}=480,
\qquad
\#\{x\in U:\|x\|^2=4\}
=32+8(3640)+2(16384)=61920.
\tag{18}
\]

The zero class has no vector of either norm because the minimum nonzero norm of \(2U\) is eight.

## Root Fourier transform

Use the raw finite transform

\[
T_X(y)=\sum_{a\in X}(-1)^{b(a,y)}.
\tag{19}
\]

This has no factor \(|E|^{-1/2}\). Since every root class has exactly its two opposite roots and their characters agree,

\[
T_R([y])
=\frac12\sum_{\alpha\in\Phi}e^{\pi i(\alpha,y)}
=2\sum_{i<j}\cos(\pi y_i)\cos(\pi y_j).
\tag{20}
\]

Therefore

\[
\boxed{
T_R([y])=
\begin{cases}
\left(\sum_{i=1}^{16}(-1)^{y_i}\right)^2-16,&y\in D,\\
0,&y\in h+D.
\end{cases}}
\tag{21}
\]

This is exactly the prospect's formula. In particular, \(T_R(0)=240\), not \(480\). The half-integral cancellation in (20) holds for every representative because all the coordinate cosines vanish.

Representative invariance of the integer formula is also visible directly. By (3), adding a vector of \(2U\) either preserves all sixteen signs \((-1)^{y_i}\) or negates all of them. Either operation preserves the squared sum. No coordinatewise choice of representative is hidden in (21).

If the parity support has even weight \(w\), then

\[
T_R([y])=(16-2w)^2-16
=16\bigl((4-w/2)^2-1\bigr).
\tag{22}
\]

The exact integer-sector values for minimum support weight \(0,2,4,6,8\) are respectively

\[
240,\quad128,\quad48,\quad0,\quad-16.
\tag{23}
\]

In particular,

\[
\boxed{
\frac{T_R(y)}{16}
\equiv\mathbf1_{\{q(y)=0,\ b(v,y)=0\}}\pmod2.
}
\tag{24}
\]

For integer classes this follows from \(q(y)=w/2\pmod2\); for half-integral classes both sides vanish.

## Singular half-sector Fourier transform

Character orthogonality and nondegeneracy give

\[
\sum_{a\in E}(-1)^{b(a,y)}=2^{16}\delta_{y,0}.
\tag{25}
\]

For \(y\ne0\), one can prove the vanishing simply by pairing \(a\) with \(a+z\), where \(b(z,y)=1\). The completed quadratic sum is

\[
G(y)=\sum_{a\in E}(-1)^{q(a)+b(a,y)}
=256(-1)^{q(y)},
\tag{26}
\]

by translation by \(y\) and (11). Since

\[
\mathbf1_S(a)
=\frac14\bigl(1+(-1)^{q(a)}\bigr)
\bigl(1-(-1)^{b(v,a)}\bigr),
\tag{27}
\]

its transform is

\[
\begin{aligned}
T_S(y)
&=2^{14}(\delta_{y,0}-\delta_{y,v})
+\frac14\bigl(G(y)-G(y+v)\bigr)\\
&=\boxed{
16384(\delta_{y,0}-\delta_{y,v})
+128(-1)^{q(y)}\mathbf1_{\{b(v,y)=1\}}}.
\end{aligned}
\tag{28}
\]

The last step uses \(q(v)=0\). Every expression on the last line is intrinsic to the quotient, so representative invariance is automatic. The values are \(16384\) at zero, \(-16384\) at \(v\), zero at all other integer classes, and \(128(-1)^{q(y)}\) on the half-integral sector. Consequently

\[
\boxed{
\frac{T_S(y)}{128}
\equiv\mathbf1_{\{b(v,y)=1\}}\pmod2.
}
\tag{29}
\]

Here the two delta contributions, after division by \(128\), are \(\pm128\) and vanish modulo two.

## Normalization and scope

Three normalizations must be kept separate:

* The raw class transform is \(T_X\) from (19).
* For roots alone, \(T_R\) is half the character sum over all \(480\) root vectors, because there are exactly two roots per root class.
* The unitary finite Fourier operator on this sixteen-space is \(2^{-8}T_X\), since \(|E|^{1/2}=256\).

In particular, the root unitary transform has values \(15/16,1/2,3/16,0,-1/16\) on the five integer parity-support families and zero on the half-integral sector. The singular half-sector unitary transform has values \(64,-64,0\) on the specified integer classes and \(\pm1/2\) on the half-integral sector. These denominators should not be lost when passing to a cusp transformation.

The finite-space assertions and the parity identities (24), (29) are established here. Any use of them to prove a modular coset formula or the desired combined opposite-cusp parity still needs the separate analytic and lattice-contraction argument. An independent subcheck derived the Gauss sum, every displayed low-shell count, both Fourier transforms, and both parity identities without numerical shell tests; it agreed with this derivation. The subsequent [complete independent saved-file audit](duality-d16-finite-independent-audit-2026-10-06.md) also returned **PASS without correction** for this finite-space proof.

## Main cusp proof review

The complete saved [main D16 Fourier and cusp note](duality-d16-finite-fourier-cusp-2026-10-06.md) was read independently, together with the complete frozen [rank-eight cusp proof](../work/order-eight-even-rank-eight.md) supplying the established coset modularity, integral basis, and transformations of \(C,B,K_0\). **Final verdict: PASS, with no correction required.** This review includes all finite-space assertions and both cusp sections; it does not promote the remaining singular parity to a theorem.

The finite-space proof in the main note agrees with the independent derivation above. In particular, its additional shell expression for the root transform holds on every class, including the half-integral singular classes: their \(j_2=2\) cancels the \(-16\) term. The roots are counted as classes, with the required factor one half relative to the \(480\) vectors.

The actual Poisson normalization in main equation (18) is correct. The lattice \(2J\) has covolume \(2^{24m}\), its dual is \(J/2\), and the dual theta exponent is therefore \(y^2/8\). The phase \((-i)^{12m}\) is one. Summing labels in the prescribed \(E_1\) gives the raw finite transform on the projected class, and dividing by two to form \(\beta_X\) gives

\[
2^{24m+1}(\beta_X|_{12m}S)=T_X(\tau/4).
\tag{30}
\]

Here \(T_X\) denotes the actual weighted \(J\)-theta series, as in the main note. There is no additional unitary \(2^{-8}\) factor from the sixteen-space. Dividing the root weights by sixteen consequently gives exactly the main normalization \(2^{24m-3}\), with constant coefficient fifteen.

Every nonzero momentum \(y\in J\) pairs with \(-y\), which has the same norm and the same class modulo \(2J\). The integer-valued root weights therefore give \(\mathcal R_R\in15+2q'\mathbb Z[[q']]\). This argument does not require a fourvolution, invariance of an individual root-labelled coset, or a decomposition of the positive definite lattice \(J\).

The two integral odd bases used in main (21) are correctly related by a unit triangular change whose off-diagonal coefficients contain \(64\). Substituting the established cusp transformations gives precisely

\[
d_{R,k}=2^{12(k-m)}c_{R,3m-1-k},
\qquad 0\le k\le3m-1.
\tag{31}
\]

The scalar exponent follows from \(24m-3-3-6(2a+1)\) with \(k=3m-1-a\), and all transformed signs multiply to positive. The displayed prefactor \(\mathcal U_R\) is an integral unit congruent to one modulo eight; the auxiliary series \(z\) is integral with leading term \(q'\). Thus dividing by \(\mathcal U_R\) preserves the constant fifteen and the even positive coefficients. Successive coefficient comparison in powers of \(z\) proves integrality of the initially rational \(d_{R,k}\), with \(d_{R,0}=15\) and \(d_{R,k}\) even for \(k>0\). It does not assume integral coefficients at the opposite cusp. The index \(k=m\) is allowed for every \(m\ge1\), and gives

\[
c_{R,2m-1}=d_{R,m}\in2\mathbb Z,
\qquad b_{R,4m-1}\in2\mathbb Z.
\tag{32}
\]

The singular normalization and its boundary are also correct. Dividing the raw weights by \(128\) in (30) gives \(2^{24m-6}\), with constant coefficient \(128\), and antipodal pairing again makes positive coefficients even. The even basis begins at \(a=1\), since the original \(\beta_S\) has zero constant coefficient. Its transformed coefficients are exactly

\[
d_{S,k}=2^{12(k-m)-6}c_{S,3m-k},
\qquad
d_{S,m+1}=64c_{S,2m-1}.
\tag{33}
\]

The index \(m+1\) is in range \(0\le k\le3m-1\) for every \(m\ge1\). The basis change gives \(c_{S,2m-1}\equiv b_{S,4m-2}\pmod2\), so the required singular parity is precisely \(128\mid d_{S,m+1}\). The direct Fourier-weight integrality and antipodal estimate establish evenness, not that additional factor at the critical index. The main note correctly records this boundary without asserting a counterexample or failure of further actual-lattice constraints.

The full finite-space proof and the main root cusp argument therefore pass. Only review-status links may be updated after this gate; no mathematical amendment is required.
