# Joint fractional source carrier

Author derivation, batch 45. The [entry](../ENTRY.md) and current next step were read in full. The single-exponent extraction in [the fractional circle tail](fractional-circle-tail.md) extends to a complete sum of tame fractional phases. The extension gives an explicit integral left inverse, rather than separate tests on the summands. It applies to actual states, finite cutoff operators, and coupled target/source tuples. Every cancellation is performed in that tuple before extraction.

For the lower-deck state/operator compilation of the fixed common-shift extension of the complete magnetic witness, this gives a finite collection of actual original-coevaluation rows whose integral span is exactly the span of the whole compiled extension. It does not identify that span with the span of the single original value at shift zero, or with the span of the uncompiled magnetic states. Nor does it identify the primitive magnetic source with the complete physical-square and secondary source. Those comparisons require their actual retained rows.

## Joint coefficient span

Let \(R\) be a mixed-characteristic discrete valuation ring of residue characteristic \(p\), with uniformizer \(\pi\) and residue field \(k\). Let \(m\ge2\), \(p\nmid m\), and let \(a\ne0\) satisfy \(\gcd(a,m)=1\). Put

\[
f(x)=(1+x)^{a/m}\in R[[x]],\qquad
f(x)^m=(1+x)^a,
\tag{1}
\]

using the canonical copy of the prime-local coefficients. Let \(Y\) be any \(R\)-module. For \(0\le j\le L<m\), take actual polynomials

\[
P_j(x)=\sum_{v=0}^{d_j}p_{jv}x^v\in Y[x],
\qquad
Q(x)=\sum_{j=0}^{L}P_j(x)f(x)^j.
\tag{2}
\]

Zero polynomials may be omitted; the displayed \(d_j\) may also be upper bounds. Suppose that, for an integral scalar unit \(u(x)\in R[[x]]^\times\) and \(K\ge0\),

\[
X(x)=x^{-K}u(x)^{-1}Q(x)\in Y[[x]].
\tag{3}
\]

Thus regularity in (3) is an equality for the complete actual tuple. Define

\[
\begin{aligned}
a_-&=\max(-a,0),\\
D&=\max_j(md_j+aj)+a_-L,\\
B&=\max(1,D-K+1).
\end{aligned}
\tag{4}
\]

Then there is an exact equality of integral submodules of \(Y\):

\[
\boxed{
\sum_{n\ge0}R[x^n]X
=\sum_{0\le n<B}R[x^n]X
=\sum_{j,v}Rp_{jv}.
}
\tag{5}
\]

In particular, no saturation, trace pairing, or new source denominator is needed in (5).

The coefficient-span statement allows an arbitrary scalar unit \(u\). For the finite-formula witness and recurrence statements below, its scalar formula is retained as part of the supplied data. In the actual application it is the explicit algebraic unit in (22).

Here is a finite scalar construction of the inverse. Index the columns by the pairs \((j,v)\) in (2), and form

\[
\boxed{
C_{n;(j,v)}
=\binom{aj/m}{n-v},\qquad 0\le n\le D,
}
\tag{6}
\]

where a binomial coefficient with negative lower index is zero. This matrix has full column rank after reduction modulo \(\pi\). Choose a square maximal minor \(C_I\) with determinant

\[
\Delta=\det C_I\in R^\times.
\tag{7}
\]

Writing \(q_n=[x^n]Q\), one has the literal tuple identity

\[
\boxed{
(p_{jv})_{j,v}
=\Delta^{-1}\operatorname{adj}(C_I)(q_n)_{n\in I}.
}
\tag{8}
\]

The required numerator coefficients use only the first \(B\) coefficients of \(X\):

\[
q_n=
\begin{cases}
0,&n<K,\\[2pt]
\displaystyle\sum_{b=0}^{n-K}u_{n-K-b}[x^b]X,&n\ge K.
\end{cases}
\tag{9}
\]

Equations (6)–(9) give an explicit extraction procedure using only a unit inverse. If \(D<K\), they force every numerator coefficient, and hence \(X\), to be zero.

There is also one inverse valid simultaneously at every prime not dividing \(m\). All entries of \(C\) lie in \(\mathbb Z[1/m]\). The rank proof below works modulo every such prime, so the maximal minors generate the unit ideal in this ring. For each maximal row set \(I\), let \(E_I\) select those rows and choose finite Bézout coefficients \(b_I\in\mathbb Z[1/m]\) satisfying \(\sum_I b_I\det C_I=1\). Then

\[
\boxed{
C^\dagger=\sum_I b_I\operatorname{adj}(C_I)E_I,
\qquad C^\dagger C=I,
\qquad C^\dagger\in\operatorname{Mat}(\mathbb Z[1/m]).
}
\tag{9a}
\]

This is a finite extended-gcd and adjugate construction. It inverts only powers of \(m\). For the auxiliary primes \(m\ge5\) used below, the same scalar formula is therefore integral at both two and three. A single maximal minor need not itself be a unit at every prime; the finite combination (9a) supplies the simultaneous inverse.

To prove the rank assertion, work over \(k\), or over a finite extension containing the \(m\)-th roots of unity. The field element \(\bar f\) has degree exactly \(m\) over \(k(x)\). Indeed, at the place \(x=-1\), its valuation is \(a/m\); since \(\gcd(a,m)=1\), any field containing it has ramification index divisible by \(m\). Its defining equation has degree \(m\).

For scalar polynomials \(A_j(x)\), not all zero, with the degree bounds in (2), the element \(A=\sum_jA_j\bar f^j\) is therefore nonzero. Its cleared norm is the nonzero polynomial

\[
\boxed{
\mathcal N_A(x)
=(1+x)^{a_-L}
\prod_{\zeta^m=1}\left(\sum_jA_j(x)\zeta^j\bar f(x)^j\right),
\qquad \deg\mathcal N_A\le D.
}
\tag{10}
\]

Only powers \(\bar f^{m\ell}=(1+x)^{a\ell}\) survive the product. The clearing factor in (10) removes every negative exponent when \(a<0\). A product term has degree at most

\[
\sum_{r=1}^{m}d_{j_r}
+\frac a m\sum_{r=1}^{m}j_r+a_-L
\le D,
\tag{11}
\]

which proves the bound. Every conjugate factor is regular at \(x=0\). If the first \(D+1\) coefficients of \(A\) vanished, then \(\mathcal N_A\) would have order greater than its degree, a contradiction. This proves that (6) has full column rank modulo \(\pi\), and proves (7)–(8). Conversely every coefficient of (3) is an integral scalar combination of the \(p_{jv}\), so (5) follows.

For (9a), the same proof applies at each prime not dividing \(m\), including primes dividing \(a\); the valuation \(a/m\) at \(x=-1\) still has denominator \(m\). Since \(\mathbb Z[1/m]\) is a principal ideal domain, an ideal of maximal minors contained in no maximal ideal is the unit ideal. This proves the claimed finite Bézout construction.

If a supplied expression contains powers \(f^j\) with \(j\ge m\), first reduce them by (1), combine the actual equal-basis coefficients, and clear any resulting powers of \(1+x\). These are integral scalar units at \(x=0\). The same construction then applies with degree less than \(m\). Distinct displayed phases must not be declared independent before this reduction.

## Retained source and conductor

Let \(G\subseteq Y\) be any prescribed integral relation module. It can be the actual full-circle module, its sum with \(\pi Y\), an original conductor lattice, or a module of coupled target/source columns. Equation (5) gives

\[
\boxed{
X\in G[[x]]
\quad\Longleftrightarrow\quad
[x^n]X\in G\ (0\le n<B)
\quad\Longleftrightarrow\quad
p_{jv}\in G\ \text{for every }(j,v).
}
\tag{12}
\]

The same statement holds for a finite tuple \(Y=Y_0\oplus T_1\oplus\cdots\oplus T_r\), including torsion source rows. If an allowed relation column has both a state output and a prescribed source output, take \(G\) to be its coupled image in this direct sum. Projecting to \(Y_0\) before (12) would change the assertion.

The statement also preserves a uniform full-circle witness. Given finite witnesses for the finitely many \(p_{jv}\), write

\[
\begin{aligned}
X(x)&=\sum_{j,v}A_{jv}(x)p_{jv},\\
A_{jv}(x)&=\sum_{n\ge0}
\bigl[x^{n+K-v}\bigr](u(x)^{-1}f(x)^j)\,x^n.
\end{aligned}
\tag{13}
\]

This is a finite formula in scalar tails and the supplied actual witnesses. The negative Laurent coefficients have already canceled in (3); formula (13) never asks for their cancellation inside a free witness module. Conversely a uniform witness for \(X\) supplies witnesses for its first \(B\) coefficients, and (8)–(9) extract finite witnesses for every \(p_{jv}\). Thus the equivalence is between actual witness formulas, not merely their scalar evaluations.

For conductor statements, take \(Y\) to be the actual torsion-free state/operator lattice; any retained torsion records still obey (12). Suppose \(\pi^{-b}X\) is the rational source and the prescribed clearing scalar is \(c^2\), with \(v_\pi(c)=\delta\). Then its exact integral threshold is

\[
\boxed{
c^2\pi^{-b}X\in Y[[x]]
\quad\Longleftrightarrow\quad
p_{jv}\in\pi^{b-2\delta}Y
\quad\text{for every }(j,v),
}
\tag{14}
\]

where multiplication by the unit part of \(c^2\) is harmless. This remains meaningful in \(Y\otimes_R\operatorname{Frac}(R)\) when \(b-2\delta<0\). Membership in a prescribed relation module, or membership modulo \(\pi\), is tested by replacing the lattice on the right with the correspondingly scaled module. The inverse (8) introduces no nonunit scalar factor. The simultaneous version (9a) uses only the already allowed unit powers of \(m\).

This is a statement about the complete family in (3). Its single value \(X(0)\) can have further cancellations, and (5) makes no assertion that the conductor of that one value equals the family conductor.

## Simultaneous finite recurrence

The same finite phase carrier admits an actual contractive recurrence. Choose \(q=p^e\equiv1\pmod m\), and put

\[
\delta_j=\frac{aj}{m},\qquad
k_j=(q-1)\delta_j\in\mathbb Z,\qquad
A_j(x)=(1+x)^{-k_j}.
\tag{15}
\]

For \(f_j=(1+x)^{\delta_j}\), define the integral prime-local scalar series

\[
E_j(x)=\frac{f_j(x)-A_j(x)f_j(x^q)}p.
\tag{16}
\]

Its integrality follows from \(f_j=A_jf_j^q\) and the characteristic-\(p\) identity \(\bar f_j^q=\bar f_j(x^q)\). Formula (16) divides only a known integral scalar difference. It does not divide a state or a source witness.

Write \(c_{j,r}=\binom{\delta_j}{r}\), and set

\[
\begin{aligned}
T_sF&=\frac{F-\sum_{r=0}^{s}[x^r]F\,x^r}{x^{s+1}},\\
h_{j,s}&=T_sf_j,\qquad
z_{j,s}=h_{j,s}-c_{j,s+1},\\
M_s&=\lfloor s/q\rfloor,\qquad
b_s=q(M_s+1)-s-1\in\{0,\ldots,q-1\},\\
\partial F&=F-F(0).
\end{aligned}
\tag{17}
\]

For any fixed actual retained tuple \(v\in Y\), put \(H_{v,j,s}=v z_{j,s}\in xY[[x]]\). There is a literal identity

\[
\boxed{
\begin{aligned}
H_{v,j,s}(x)
={}&v\,\partial\!\left(
T_s\left[A_j(x)\sum_{r=0}^{M_s}c_{j,r}x^{qr}\right]
+c_{j,M_s+1}x^{b_s}A_j(x)\right)\\
&+x^{b_s}A_j(x)H_{v,j,M_s}(x^q)
+p\,v\,\partial T_sE_j(x).
\end{aligned}
}
\tag{18}
\]

To verify it, subtract the Taylor polynomial in (16), use
\(f_j(x^q)=\sum_{r=0}^{M_s}c_{j,r}x^{qr}+x^{q(M_s+1)}h_{j,M_s}(x^q)\), and then subtract the constant term. All displayed scalar operations preserve the actual coupled relation module \(G\).

Only finitely many \((j,s)\) are needed. Indeed regularity gives the exact identity

\[
u(x)X(x)
=\sum_{j,\,v<K}p_{jv}h_{j,K-v-1}(x)
+\sum_{j,\,v\ge K}p_{jv}x^{v-K}f_j(x),
\tag{18a}
\]

and \(f_j=1+xh_{j,0}\). The canceled negative Laurent polynomial contributes no term in (18a). Thus the recursive core uses only tails with bounded \(s\); multiplication by the supplied unit \(u^{-1}\) is a final scalar operation. The index \(s\) never increases in (18), and every recursive edge substitutes \(x^q\) into a series of positive order. Consequently its path expansion is coefficient-finite, with depth at most \(\lfloor\log_q n\rfloor\) for coefficient \(x^n\). This is a primitive state recurrence with scalar leading coefficient one.

Its boundary tuples are exactly retained tuples from (2); the forcing term in the first line of (18) is not declared to be a circle. By (12), the recurrence cannot remove a nonzero boundary class in the prescribed augmented quotient. It supplies a finite recursive organization of the actual complete carrier, conditional only on finite boundary witnesses that are necessary as well as sufficient.

## Complete prescribed circle family

Apply the theorem to the actual contracted source in [the complete fractional carrier](charged-contracted-fractional-carrier.md). Keep its original tensor \(\sum_{i,j}v^i\otimes u_i\otimes v^j\otimes u_j\), and its fixed integer circle witness

\[
\mathfrak S_h[Q]
=\sum_\beta a_\beta
C_{h,q_\beta+Q}(a_\beta',b_\beta'),
\qquad
\mathfrak S_h[0]=F_h-X_h-Y_h.
\tag{19}
\]

The neutral-labelled part has the literal invariant tensor-circle return constructed there. The remaining first charges are \(-2,-1,+1\). Fix a nonzero lower seed block \(V_s\), \(0\le s<n\), put \(t=n-s\), and choose the auxiliary prime \(m>\max(2n,3)\). Thus \(m\ge5\), \(p\nmid m\), and

\[
f(x)=(1+x)^{-t/m},\qquad
K\le10h,\qquad h=nm.
\tag{20}
\]

Let \(\mathcal W_{\beta,r}^s\) be the actual pair consisting of a retained fractional path on \(V_s\) and an actual neutral singular state, as defined in that note. A path term and a state term are kept in their respective components; they are combined only by the specified map
\(\operatorname{ev}_s(T,w)=T+o(w)|_{V_s}\).
The complete tuple is

\[
\boxed{
\mathscr R_s[Q]
=\sum_{\beta:\,c_\beta\ne0}a_\beta
\sum_{r=0}^{R_\beta}\sum_{i=0}^{R_\beta-r}
\binom{2h-r}{i}
\binom{-\alpha_{c_\beta}}{Q+q_\beta+1+r+i}
\mathcal W_{\beta,r}^s,
}
\tag{21}
\]

where \(R_\beta=d_\beta+e_\beta+2h\) and \(\alpha_c=\{ct/m\}\). Its evaluation is exactly \(o(\mathfrak S_h[Q])|_{V_s}\). This is the actual fixed source after both original top coevaluations, not a free choice of separate circle inputs.

Write \(P_{s,-2},P_{s,-1},P_{s,+1},P_{s,\mathrm{rat}}\) for its already-summed polynomials, retaining the full Taylor subtraction. Their degrees are at most \(K-1\). Then

\[
\boxed{
\begin{aligned}
\mathscr X_s(x)&=\sum_{Q\ge0}x^Q\mathscr R_s[Q]
=x^{-K}u_s(x)^{-1}\sum_{j=0}^{3}C_j(x)f(x)^j,\\
u_s&=(1+x)f^2,\\
C_0&=P_{s,-2},\qquad C_1=P_{s,-1},\\
C_2&=(1+x)P_{s,\mathrm{rat}},\qquad
C_3=(1+x)P_{s,+1}.
\end{aligned}
}
\tag{22}
\]

The rational row \(C_2\) comes from charged-circle Taylor subtractions. It remains after the neutral-labelled circles have been returned. Removing it changes the complete source.

With the degree bounds
\(d_0,d_1\le K-1\), \(d_2,d_3\le K\), put \(B_s=\max(1,D_s-K+1)\). Omitting zero polynomials, the exact norm bound and a convenient uniform cutoff are

\[
\boxed{
D_s=\max_{0\le j\le3}(m\deg C_j-tj)+3t
\le mK+t,\qquad
B_s\le(m-1)K+t+1
\le10h(m-1)+(n-s)+1.
}
\tag{23}
\]

The first \(B_s\) complete tuples in (21) recover every coefficient of every \(C_j\) by the unit-minor formula (8). They therefore retain all cancellations between the original coevaluations. The theorem may instead be applied after \(\operatorname{ev}_s\), in which case cancellations between the path action and the singular zero mode are also retained. The two coefficient modules are different, and no faithfulness of that evaluation is assumed.

If an additional reflected source is actually supplied, retain its own field labels and sum it before basis reduction. The general theorem then handles the combined phases. In the particular case where reflection adds precisely the missing first-charge \(+2\) tail, multiplication by the same unit \((1+x)f^2\) gives a degree-four numerator. Its bound is

\[
D_s^{\mathrm{ref}}\le mK+2t,
\qquad
B_s^{\mathrm{ref}}\le(m-1)K+2t+1,
\tag{24}
\]

provided all five phase polynomials have the same degree bounds before multiplication by \(1+x\). Equation (24) is an extraction formula for such a supplied combined source; it does not assert that the reflected physical-square correction has already been identified with it.

## Physical comparison and original row

The [physical Ward comparison](charged-physical-ward-comparison.md) supplies four actual neutral states and their canonical coefficient numerators:

\[
F_0,\quad F_-,\quad W=F_h-X_h,\quad Y=Y_h.
\tag{25}
\]

Its two physical placements are different: \(F_0\) acts on \(U_h\), and \(F_-\) acts on \(P^-_h\). Put

\[
S=W-Y,\qquad R_0=F_0-W,\qquad R_-=F_--Y.
\tag{26}
\]

The literal change of actual state rows is

\[
\boxed{
\begin{pmatrix}F_0\\F_-\\W\\Y\end{pmatrix}
=
\begin{pmatrix}
1&1&0&1\\
0&0&1&1\\
1&0&0&1\\
0&0&0&1
\end{pmatrix}
\begin{pmatrix}S\\R_0\\R_-\\Y\end{pmatrix}.
}
\tag{27}
\]

The matrix and its inverse have integer entries. Thus it preserves the integral span and conductor of the complete four-row tuple. It does not replace the two original appearances of \(Y\) by twice one selected trace; their different placement functionals remain part of the retained tuple.

More concretely, use the same paired canonical neutral bases and the internal numerator tables \(\mathcal N^0,\mathcal N^-,\mathcal N^W,\mathcal N^Y\) of that comparison. If \(L_*\) dominates the internal dual exponents \(D_{a,O}\), define

\[
N^A_{d,\Lambda}
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal N^A_{a,O;d}(e_{d,\Lambda}),
\qquad A\in\{0,-,W,Y\}.
\tag{28}
\]

The actual coefficients are \(\pi^{-L_*-D_{d,\Lambda}}N^A_{d,\Lambda}\). Apply (27) to the numerator tuple before any valuation. The required comparison rows are exactly

\[
\boxed{
N^W-N^Y,\qquad
N^0-N^W,\qquad
N^--N^Y,\qquad
N^Y.
}
\tag{29}
\]

This retains the two actual top coevaluations and their internal neutral reconstruction. A product of two scalar traces and a single crossed trace in those numerator tables are not interchanged. Formula (29) is an explicit original-dual row test; no selected-action equality replaces it.

The positive-level, exterior, vacuum, and marked records can be retained simultaneously. The [complete paired source](charged-paired-source-tuple.md) specifies this data using its actual marked neutral labels \(x_\lambda\), with \(\lambda=(a,i;j,k)\). Its divided-square element is exactly

\[
\boxed{
q=\bigl([X^NY^N]-[X^{2N}Y^0]\bigr)
\gamma_2\!\left(\sum_\lambda X^{a_\lambda}Y^{i_\lambda}x_\lambda\right).
}
\tag{29a}
\]

Here \(\gamma_2(v)\) records a diagonal and \(v\cdot w\) the polarized cross term, with \(v\cdot v=2\gamma_2(v)\). Thus both original coefficient placements, matrix units, and physical-grade marks remain, without division by two. If \(\rho-1=C+J\) is the actual full reflection source on these labels, its complete output is

\[
\begin{aligned}
q_C&=\bigl(\mathsf b(1,C)+\Gamma^2C+\mathsf b(C,J)\bigr)q,\\
q_J&=\bigl(\mathsf b(1,J)+\Gamma^2J\bigr)q,\\
T_{\mathrm{pair}}&=(\mathsf Q(q),q_C,q_J,q),
\qquad
(\rho_2-1)q=q_C+q_J.
\end{aligned}
\tag{29b}
\]

The mixed circle-singular and quadratic singular terms are both present. Its fixed rows are
\((\operatorname{ev}_{\mathsf Q},\mathsf T,\mathsf T,2\mathsf T)\), giving exactly \(\mathcal P+\mathcal O+2\Psi=E_0/m\). In particular, the original first and secondary records are

\[
\boxed{
\sigma_1=c^2(\mathcal P+\mathcal O),\qquad
\sigma_2=c^2\Psi.
}
\tag{29c}
\]

Let \(T\) contain (29b), these two records, the state and canonical numerator rows (25)–(29), and every original positive partner, vacuum term, and marked transport correction of the physical Ward comparison. If the two actual state compilers give different representatives of a prescribed path, their labelled difference is an additional row. Every row keeps its given placement and conductor. In particular, the complete paired state map requires the actual finite state range through weight \(16h\); selected matrix integrality alone does not establish that premise.

There is a particularly simple finite extension of (22): append these rows as constants,

\[
\mathscr X_s^{\mathrm{aug}}(x)
=(\mathscr X_s(x),T).
\tag{30}
\]

Its complete Kummer numerator is

\[
\boxed{
C_j^{\mathrm{aug}}=(C_j,0)\ (j\ne2),
\qquad
C_2^{\mathrm{aug}}=(C_2,x^K(1+x)T).
}
\tag{31}
\]

Consequently the same unit inverse extracts the entire augmented tuple, with

\[
D_s^{\mathrm{aug}}\le m(K+1)+t,
\qquad
B_s^{\mathrm{aug}}\le(m-1)K+m+t+1.
\tag{32}
\]

This does not invent a shifted physical-square family. It keeps the actual physical and secondary rows fixed while the already-defined primitive common-shift family varies. Any actual comparison or source column is included in the coupled module \(G\) before using (12). In particular, the action identity following (21) is recorded with its actual evaluation map; it is not made into equality between its operator/state tuple and the original state \(S\).

Equations (29)–(32) give a finite complete boundary for an augmented Bockstein calculation. They do not prove that this boundary belongs to its required relation module. A primitive witness would require actual coupled witnesses for these extracted rows at the prescribed normalization. Conversely a functional on the original augmented quotient detecting one row in (29) or (31), combined with (8)–(9), detects a finite coefficient of (30). No nonzero value of such a complete quotient functional is inferred from an isolated phase, a local top-product coefficient, or a single coevaluation pair.

## Complete vacuum detector

The complete paired tuple provides a particular original source detector for a specified candidate relation module. Let \(D_H=\dim H\), to distinguish it from the norm degree in (4), and let \(\varepsilon_0\) be ordinary neutral vacuum augmentation. The actual two-mode compiler gives

\[
\varepsilon_0(\ell_{a,i}^{jk})
=\delta_{jk}\mathbf1_{i\ge a}
\binom{N+i-a-1}{i-a}.
\tag{33}
\]

The first placement in (29a) has a double-vacuum contribution only at \(i=a\) and its partner \(t=b\). The second placement contributes none. Consequently the projection to the physical-grade-\(h\) state component, followed by \(\varepsilon_0\), is the explicit functional

\[
\boxed{
\ell_{\mathrm{vac}}(T_{\mathrm{pair}})
=\varepsilon_0(\mathsf Q_h(q))=D_H^2.
}
\tag{34}
\]

This is the whole original coevaluation sum with both endpoints; it is not one atom or one singular mode. It is nonzero in characteristic zero when \(D_H\ne0\).

Let \(G_{\mathrm{ord}}\) be the candidate module whose contribution in that state component consists only of actual ordinary neutral higher circles and the corresponding divided-translation relations. These all have zero \(\varepsilon_0\). Thus \(\ell_{\mathrm{vac}}\) annihilates \(G_{\mathrm{ord}}\), while at the prescribed clearing it takes value

\[
\ell_{\mathrm{vac}}(c^2T_{\mathrm{pair}})=(cD_H)^2.
\tag{35}
\]

If \(cD_H\in R^\times\), this remains a nonzero residue detector after adjoining \(\pi Y\). Equations (8)–(9) preserve it under the complete fractional extraction, and (18) cannot erase it using scalar circle-preserving recursion. This is a concrete obstruction to that specified labelwise ordinary relation module.

The secondary vacuum row remains essential. The complete source calculation gives

\[
\mathcal P_{\mathrm{vac}}+2\Psi_{\mathrm{vac}}
=D_H\sum_{a+b=N}(\dim U_a)\operatorname{Tr}_{U_b}r,
\qquad \mathcal O_{\mathrm{vac}}=0.
\tag{36}
\]

Equation (34) does not assert nonvanishing of the full scalar (36) modulo the residue prime. A mixed relation between physical and exterior components, or a nonfixed Fourier-circle column with a nonzero ordinary vacuum return, need not lie in the kernel of \(\ell_{\mathrm{vac}}\). Such a column must be evaluated in the same first and secondary rows (29c); the detector does not exclude it. No replacement of the returned seed-vacuum functional by ordinary tensor-vacuum augmentation is made.

## Original state family detector

There is a separate exact criterion for when the uncompiled state family (19) itself has finite span. Work over the characteristic-zero field of the actual simple magnetic VOA \(A\), and form the finite actual input tensor

\[
\begin{aligned}
\mathcal D(z)
&=\sum_\beta a_\beta z^{-q_\beta}(1+z)^{d_\beta+h}
a_\beta'\otimes b_\beta',\\
\mathcal D_+(z)
&=(\operatorname{pr}_{A/\mathbb C\mathbf1}\otimes1)\mathcal D(z).
\end{aligned}
\tag{37}
\]

All original coevaluations and all cancellations between equal actual input tensors are performed in (37). It is a finite Laurent polynomial in a finite sum of actual input grades. Then

\[
\boxed{
\begin{aligned}
\dim_{\mathbb C}\operatorname{span}\{\mathfrak S_h[Q]:Q\ge0\}<\infty
&\quad\Longleftrightarrow\quad\mathcal D_+(z)=0\\
&\quad\Longleftrightarrow\quad
\mathfrak S_h[Q]=0\ \text{for every }Q\ge0.
\end{aligned}}
\tag{38}
\]

To prove this, let

\[
F(z)=\sum_\beta a_\beta z^{-q_\beta}(1+z)^{d_\beta+h}
Y(a_\beta',z)b_\beta',
\qquad
\mathfrak S_h[Q]=[z^{2h+Q+1}]F(z).
\tag{39}
\]

Every output of its \(\beta\)-th circle has weight at least
\(Q+q_\beta+e_\beta+h+1\). A finite-dimensional span of the actual states therefore forces eventual vanishing as \(Q\to\infty\). Since \(F\) has a finite lower Laurent bound, eventual vanishing makes \(F\) a finite Laurent polynomial with actual state coefficients.

For a simple VOA, the map

\[
A\otimes A\otimes\mathbb C((z))\longrightarrow A((z)),
\qquad a\otimes b\otimes g\longmapsto gY(a,z)b,
\tag{40}
\]

is injective. This is the \(n=1\) case of [Li, *Simple vertex operator algebras are nondegenerate*, Corollary 2.15](https://arxiv.org/pdf/math/0204309#page=10). Apply it to the finite tensor \(\mathcal D(z)-\mathbf1\otimes F(z)\). It follows that \(\mathcal D_+(z)=0\). Conversely, if that projection is zero, the vacuum-first-input part alone remains. Its polynomial degree is at most \(h\), because \(q_\beta\ge0\) and a vacuum first input has \(d_\beta=0\). It contributes no coefficient indexed \(2h+Q+1\). This proves (38).

Equivalently, the finite original-input scalar polynomials

\[
\boxed{
D_{\lambda,\mu}(z)
=\sum_\beta a_\beta z^{-q_\beta}(1+z)^{d_\beta+h}
\lambda(a_\beta')\mu(b_\beta'),
\qquad\lambda(\mathbf1)=0,
}
\tag{41}
\]

test \(\mathcal D_+\), using dual functionals on its finite actual input grades. If one is nonzero after the complete source sum, the original state family has infinite span. Any denominator in the chosen actual dual table remains in this test. No nonzero value of (41) is assumed merely from a nonzero labelled coefficient before the input tensors are evaluated.

Thus the finite carrier (21) is an exact lower-deck compilation, while (37)–(41) specify the additional original-state test. The nondegeneracy argument is characteristic zero; it supplies neither residue nonvanishing nor physical-circle membership. The complete augmented relation still requires its actual circle and source columns at the original conductor. The joint extraction and recurrence now reduce that supplied relation to the displayed finite boundary, while the complete vacuum row gives the stated obstruction for the ordinary labelwise candidate.
