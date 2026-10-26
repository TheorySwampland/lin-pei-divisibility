# Charged cover stabilizer

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. This note computes actual geometric stabilizer constraints on the higher-genus covers in [the charged sewing reduction](charged-sewing-reduction.md). It uses complex conformal blocks and their Hodge line; it assumes neither integral sewing coefficients nor a perfect integral VOA pairing.

There is a universal vanishing at the unmarked three-charge curve. Its critical marked tensor escapes that vanishing for an exact reason: the branch-state character cancels the Hodge character. The cancellation holds for every fully ramified cyclic cover and every level of the charge-zero constituents. The four-charge cover has a larger explicit symmetry group, but its crossed contraction lies in a permitted trivial representation. These are general selection rules and a boundary of the stabilizer route, not a proof or counterexample to Lin–Pei.

## Actual carrier

Let \(V\) satisfy the full target hypotheses, with \(c=24n\), and retain the auxiliary prime

\[
m>\max(2n,3).
\tag{1}
\]

The charged interface has \(U=(V^{\otimes m})^{C_m}\), \(B=U\otimes U\), \(N=2nm\), and the exact selected defect

\[
\frac{E_0}{m}
=\operatorname{Tr}_{V_n}\rho_+(\kappa_N).
\tag{2}
\]

The [complete Möbius contraction](charged-mobius-row-contraction.md#complete-charged-formula) expresses the same trace using every quasiprimary row. Nothing below drops its nonvacuum returns or either base coevaluation.

For the geometric input, [Carpi–Codogni, Definition 7.1 and Theorem 1.1](https://arxiv.org/html/2605.26972v1#S7) identify the holomorphic covacua line with \(\lambda^{c/2}\), equivariantly for the mapping class group, and the vacuum image is a global section. Propagation of vacua identifies the marked covacua line with the pullback of the unmarked one. The inverse weight character of the state-coordinate bundle is described in their [§5.2](https://arxiv.org/html/2605.26972v1#S5.SS2). Thus a marked curve with homogeneous inputs has a covacua evaluation into \(\lambda^{12n}\). At a stabilizer-linearized coordinate, a cotangent eigenvalue \(\alpha\) acts on a grade-\(s\) input by \(\alpha^{-s}\). No primary assumption is needed when the coordinate change is exactly linear.

[Gui, Theorems 2.25, 3.4 and 3.6](https://arxiv.org/html/2111.04662v4) identify the permutation-twisted blocks and their sewing with seed blocks on the covers. Applying this identification and then restricting to the chosen charge-zero constituents retains the actual extension normalization. The following computations concern these seed blocks. They do not assume that the seed's higher-genus section extends from the Jacobian locus to a scalar Siegel modular form.

## General cyclic selection rule

Let \(C\to\mathbb P^1\) be a connected degree-\(m\) cyclic cover, fully ramified at \(r\) points, with nonzero monodromies

\[
a_1,\ldots,a_r\in\mathbb Z/m,
\qquad \sum_i a_i=0.
\tag{3}
\]

Fix the deck generator \(\sigma\) acting on a Kummer coordinate by \(y\mapsto\zeta y\), where \(\zeta\) is a primitive \(m\)-th root. Put

\[
b_i=a_i^{-1}\pmod m.
\tag{4}
\]

An eigenparameter at the ramification point over the \(i\)-th branch point has cotangent eigenvalue \(\zeta^{b_i}\): locally \(y=t_i^{a_i}\) times a unit depending on \(t_i^m\).

Write the deck character on the Hodge line as

\[
\det(\sigma^*|H^0(C,\omega_C))=\zeta^S.
\tag{5}
\]

**Theorem.** The exponent satisfies

\[
\boxed{12S\equiv-\sum_i b_i\pmod m.}
\tag{6}
\]

Consequently, if \(\mathcal T_C\) denotes the actual marked covacua evaluation, then

\[
\boxed{
\mathcal T_C(V_{s_1}\otimes\cdots\otimes V_{s_r})=0
\quad\text{unless}\quad
\sum_i b_i(s_i-n)\equiv0\pmod m.
}
\tag{7}
\]

In particular, deck equivariance places no further restriction on any tensor whose branch grades all satisfy \(s_i\equiv n\pmod m\).

**Proof of the Hodge character.** Move infinity away from the branch set, choose representatives \(1\le a_i<m\), and write

\[
y^m=\prod_i(x-x_i)^{a_i},\qquad
\sum_i a_i=mA.
\tag{8}
\]

For \(1\le j<m\), let \(r_{a,j}\) be the residue of \(aj\) in \(\{1,\ldots,m-1\}\). The \(\zeta^j\)-eigenforms are polynomial multiples of

\[
\eta_j=
\frac{y^j\,dx}
{\prod_i(x-x_i)^{\lceil ja_i/m\rceil}}.
\tag{9}
\]

At the \(i\)-th ramification point its order is \(r_{a_i,j}-1\), between zero and \(m-2\). Thus a rational multiplier regularizing (9) can have no finite pole. At each point over infinity, the order of (9) is \(d_j-1\), where

\[
d_j=r-1-\frac1m\sum_i r_{a_i,j}.
\tag{10}
\]

This is a nonnegative integer. Polynomial multipliers of degree at most \(d_j-1\) give the complete eigenspace, of dimension \(d_j\); the space is zero when \(d_j=0\). Therefore

\[
S=\sum_{j=1}^{m-1}j d_j
=(r-1)\frac{m(m-1)}2-\sum_i B(a_i),
\qquad
B(a)=\frac1m\sum_{j=1}^{m-1}j r_{a,j}.
\tag{11}
\]

Here \(B(a)\) is an integer. To compute it modulo \(m\), write \(r_{a,j}=aj-mq_j\) and

\[
Q=\frac{(m-1)(2m-1)}6,\qquad
\sum_jj^2=mQ.
\tag{12}
\]

The residues \(r_{a,j}\) permute \(1,\ldots,m-1\). Comparing their sums of squares modulo \(m^2\) gives

\[
2a\sum_jj q_j\equiv(a^2-1)Q\pmod m.
\tag{13}
\]

Since \(m>3\), both six and twelve are invertible modulo \(m\), and \(Q\equiv1/6\). It follows that

\[
\sum_jj q_j\equiv\frac{a-a^{-1}}{12},
\qquad
B(a)=aQ-\sum_jj q_j
\equiv\frac{a+a^{-1}}{12}\pmod m.
\tag{14}
\]

Substitute this into (11), and use \(\sum_i a_i=0\) modulo \(m\), to obtain (6). This proof also works for composite \(m\) prime to six when every \(a_i\) is a unit modulo \(m\).

**Proof of the state selection.** The Hodge target has character

\[
\zeta^{12nS}=\zeta^{-n\sum_i b_i}.
\tag{15}
\]

In the eigenparameters, the homogeneous source has character \(\zeta^{-\sum_i b_i s_i}\). Equivariance of the quotient to covacua, followed by its Hodge identification, implies that its evaluation is zero unless these characters agree. This gives (7). \(\square\)

The permutation-twisted energy formula is

\[
n\left(m-\frac1m\right)+\frac{s}{m}
=nm+\frac{s-n}{m}.
\tag{16}
\]

Hence \(s\equiv n\pmod m\) is exactly the charge-zero constituent used in the actual construction. The character cancellation in (7) holds at every one of its levels, not only at the first grade \(s=n\). It is not a statement that an arbitrary marked block is nonzero; it says that this stabilizer does not force its vanishing.

## Three-charge vacuum zero

For the actual flux pattern \((1,1,-2)\), use

\[
C_m:\quad y^m=x(x-1),\qquad m=2g+1.
\tag{17}
\]

Equivalently, \(w=2x-1\) gives \(w^2=1+4y^m\). A basis of holomorphic differentials is

\[
\omega_j=\frac{y^{j-1}dy}{w},
\qquad 1\le j\le g.
\tag{18}
\]

Thus

\[
S=\frac{g(g+1)}2=\frac{m^2-1}{8},
\qquad
12nS\equiv-\frac{3n}{2}\pmod m.
\tag{19}
\]

The normalized vacuum section \(s_{V,g}\in H^0(\overline{\mathcal M}_g,\lambda^{12n})\) therefore satisfies

\[
\boxed{s_{V,g}(C_m)=0.}
\tag{20}
\]

Indeed \(m>2n\) and \(m>3\) make the character in (19) nontrivial, while the all-vacuum input is fixed. This is a zero at the specified smooth curve, not an identically zero partition function. The underlying one-dimensional conformal-block space remains nonzero.

For the three critical inputs, the cotangent exponents are

\[
b_0=1,\qquad b_1=1,\qquad
b_\infty=-\frac12\equiv g\pmod m.
\tag{21}
\]

Their total is \(3/2\) modulo \(m\), and their grade-\(n\) state character is exactly the Hodge character in (19). Consequently (20) cannot be substituted for vanishing of the charged top product.

The smooth arithmetic model of (17) supplied in [the earlier reduction](charged-sewing-reduction.md#a-smooth-arithmetic-carrier) remains useful, but its good reduction does not change this equality of characters.

## Branch exchange

There is a further actual symmetry at (17):

\[
\iota:(x,y)\longmapsto(1-x,y),
\qquad w\longmapsto-w.
\tag{22}
\]

It exchanges the ramification points over zero and one and fixes the point over infinity. Its Hodge determinant is \((-1)^g\), hence its action on \(\lambda^{12n}\) is one.

Use \(y\) as local coordinate at the first two points and

\[
t_\infty=\frac{y^g}{w}
\tag{23}
\]

at infinity. The latter is a uniformizer since its order is \(m-2g=1\). These coordinates make the exchange exactly linear: the first two coordinates agree under the exchange and \(t_\infty\mapsto-t_\infty\). They also linearize the deck action. Therefore the actual three-point evaluation on critical seed spaces obeys

\[
\boxed{
\mathcal T_m(v,u,z)=(-1)^n\mathcal T_m(u,v,z),
\qquad u,v,z\in V_n.
}
\tag{24}
\]

For odd \(n\), this is an alternating bilinear form in its first two arguments for every fixed third input. Its contraction with any symmetric coevaluation on those first two copies of \(V_n\) is zero. That exact zero uses no integral pairing.

There is no hidden lower-grade correction when comparing these parameters with the usual cover parameters on the critical space. Two parameters with the same nontrivial deck eigencharacter differ by \(t\mapsto ct(1+O(t^m))\). Their positive coordinate operators have indices divisible by \(m\), hence annihilate \(V_n\) because \(n<m\); only the stated constant dilation remains. At higher levels they can mix grades differing by \(m\), which still preserves the selection class in (16).

Equation (24) gives no rank or nondegeneracy statement about the resulting bilinear form. A nonzero conformal block need not have a nonzero, let alone nondegenerate, restriction to this finite multigrade.

The extension in (2) has two physical cover components with inverse fluxes. The same exchange sign occurs on both seed components, so the combined critical tensor has sign \((-1)^{2n}=1\). This recovers the symmetry of the weight-\(N\) charged product, where \(N=2nm\) is even. It supplies no extra alternating form on the full selected space \(V_n\otimes V_n\).

## Four-charge symmetry

The retained normal-product pairing in the shifted return is carried by

\[
D_{m,t}:\quad y^m=\frac{x(x-1)}{x-t},
\qquad t\notin\{0,1\}.
\tag{25}
\]

It has genus \(m-1\). Put \(w=2x-1-y^m\); then

\[
\boxed{w^2=y^{2m}+2(1-2t)y^m+1.}
\tag{26}
\]

This presents the cover as a hyperelliptic curve. Its holomorphic differential basis is

\[
\omega_j=\frac{y^{j-1}dy}{w},
\qquad 1\le j\le m-1.
\tag{27}
\]

The deck determinant is

\[
\det(\sigma^*|H^0(\omega))
=\zeta^{m(m-1)/2}=1.
\tag{28}
\]

This also follows from (6), since the cotangent exponents are \((1,1,-1,-1)\).

Two involutions are visible in (26):

\[
h:(y,w)\longmapsto(y,-w),
\qquad
j:(y,w)\longmapsto(y^{-1},w/y^m).
\tag{29}
\]

They commute; \(j\sigma j=\sigma^{-1}\), while \(h\) commutes with the deck group. Their Hodge actions are

\[
h^*\omega_k=-\omega_k,
\qquad
j^*\omega_k=-\omega_{m-k}.
\tag{30}
\]

Thus their determinants are respectively \(1\) and \((-1)^{(m-1)/2}\). The entire subgroup generated by \(\sigma,h,j\) acts trivially on \(\lambda^{12n}\).

Label the points above \(y=0\) by \(P_+,P_-\), according to \(w=\pm1\), and the two points above \(y=\infty\) by \(Q_+,Q_-\), according to \(w/y^m=\pm1\). Use local coordinate \(y\) at the \(P\)'s and \(1/y\) at the \(Q\)'s. Then \(h\) simultaneously exchanges the two \(P\)'s and the two \(Q\)'s, and \(j\) exchanges \(P_\pm\) with \(Q_\pm\), with no coordinate scalar. On the critical marked tensor these act as the corresponding ordinary double transpositions. Deck equivariance is automatic because

\[
n+n-n-n=0.
\tag{31}
\]

There is an exact finite tensor witness that these symmetries do not force the crossed scalar to be zero or divisible. Let \(H\) be any complex vector space of dimension \(D\), with a nondegenerate symmetric form \(\beta\), and put

\[
T(u_1,u_2;v_1,v_2)
=\beta(u_1,v_1)\beta(u_2,v_2).
\tag{32}
\]

It is invariant under both double transpositions just described. For dual bases \(e_i,e^i\), its crossed contraction is

\[
\boxed{
\sum_{i,j}T(e_i,e_j;e^j,e^i)=D.
}
\tag{33}
\]

It has the same finite interchange pattern that selects \(d_n\) in the charged trace. Equation (33) is a representation-theoretic witness for every \(D\); it is not a claim that (32) is the actual VOA four-point block or that it satisfies all OPE and factorization constraints. It isolates exactly what the computed geometric stabilizers fail to distinguish.

## Arithmetic consequence and remaining input

At a residue prime \(p\in\{2,3\}\), the deck group has order prime to \(p\). After adjoining \(\zeta\), its character projectors

\[
e_a=\frac1m\sum_{k=0}^{m-1}\zeta^{-ak}\sigma^k
\tag{34}
\]

are integral operators on any supplied deck-stable lattice. Equivalently, nontrivial \(m\)-th roots remain distinct in the residue field. The forbidden characters in (7) therefore give actual zero maps, but the critical marked evaluation belongs to the allowed character. Tame projection cannot supply a factor of two or three on that component. This statement does not manufacture a lattice of conformal blocks from a smooth cover.

The accepted [current-theta obstruction](module-multiplication-descent.md#a-coordinate-free-current-obstruction) and [higher-genus Fourier nonintegrality](../../lin-pei-divisibility/work/genus-two-nonintegrality.md) are unchanged inputs. They prohibit replacing the missing information by universal perfect pairings or universal integral modular forms. Their example and coefficients have not been recomputed here.

The new general identity (7) says that the critical sector was selected precisely to cancel the deck Hodge character. The vacuum zero (20) and the odd exchange zero (24) are valid additional relations, but neither is a vanishing of the complete selected operator (2). Its four-point carrier has the explicitly permitted scalar (33). A useful further realizability input must therefore constrain the **value or sewing relations in this permitted component**, with the actual OPE normalization and base pairings retained. Scalar vanishing of the unmarked section, smooth reduction of the curve, or the displayed deck and branch symmetries does not provide that input.

This determines the deck test and the displayed branch-symmetry tests for these covers, while supplying exact geometric relations available to a subsequent calculation of their marked blocks. Additional symmetries at special four-branch moduli are not classified here. The universal arithmetic proposition remains unresolved.
