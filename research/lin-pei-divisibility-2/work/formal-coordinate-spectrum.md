# Formal coordinate spectrum

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. The whole-series criterion in the [formal coordinate bottom theorem](formal-coordinate-bottom-certificate.md) has a precise arithmetic meaning on the actual coordinate spectrum. A primitive polynomial relation exists exactly when that spectrum is finite and rational. A finite polynomial matrix closure containing the vacuum exists exactly when the spectrum is finite and consists of nonnegative rational numbers. The converses give explicit state families, although a finite uniform generalized-circle witness remains additional certificate data.

The statements concern actual coefficientwise membership in the full relation module and hold at both two and three. The [fixed-point coordinate theorem](coordinate-stabilizer-zhu.md#fixed-point-coordinate-theorem) supplies the necessary action on the linear presentation. The proof below uses only that action and the associative universal coordinate source; full native associativity is not assumed. No assertion here proves that the spectrum of every target has the required form.

## Coordinate identification before specialization

Let \(A\) be an actual normalized fully coordinate-stable conformal vertex order, over the selected characteristic-zero DVR \(R\), with uniformizer \(\pi\) and residue field \(k\) of characteristic \(p\). Write \(O=O^{\mathrm{pres}}_0(A)\) for the actual generalized-circle and divided-translation span of the [formal certificate note](formal-coordinate-bottom-certificate.md#actual-lowest-action). Let \(*\) denote its actual state product, with explicit bracketing whenever a quotient product has not been supplied.

There are two previously constructed integral coordinate families:

\[
q_m=(-1)^m[u^m]U(x+u/x)\mathbf1,
\qquad
Z(t)=U\bigl(x+t(x^{-1}+x^{-2})\bigr)\mathbf1
=\sum_{m\ge0}E_mt^m.
\tag{1}
\]

Let \(W_R\subseteq A\) be the minimal full coordinate hull of the ordinary integral Virasoro vacuum model. The [universal binomial theorem](coordinate-binomial-zhu.md) gives the torsionfree presentation

\[
A^{\mathrm{pres}}_0(W_R)
\cong B_R:=\bigoplus_{m\ge0}R\binom Xm,
\qquad [q_m]=\binom Xm.
\tag{2}
\]

This source algebra is associative even at two, by the torsionfreeness argument in that theorem. Each \(E_m\) belongs to \(W_R\). Over \(K\), its Zhu class is a polynomial in \(X\). On a universal Virasoro Verma highest-weight line of every nonnegative integral weight \(h\), the fixed-coordinate calculation gives \(o(E_m)=\binom hm\). Consequently its polynomial class in \(K[X]\) is \(\binom Xm\): these evaluations agree at infinitely many distinct characteristic-zero scalars. Torsionfreeness in (2) now proves the integral state congruence

\[
\boxed{E_m-q_m\in O^{\mathrm{pres}}_0(W_R)\subseteq O
\qquad(m\ge0).}
\tag{3}
\]

No integer is cancelled in the target presentation. More generally, the image of every explicitly bracketed state expression built from these coefficients is computed in the associative source (2), and its resulting universal relation maps into \(O\). In particular the image of the full series is

\[
\mathcal B_X(t)=\sum_{m\ge0}\binom Xm t^m.
\tag{4}
\]

## Actual coordinate algebra

Put \(Q=A/O\), using its linear presentation. The fixed coordinate in (1) fixes \(-1\). The [coordinate stabilizer theorem](coordinate-stabilizer-zhu.md#coordinate-multiplier-and-actual-spectrum) therefore gives well-defined operators at both primes:

\[
\mathsf E_m:Q\longrightarrow Q,
\qquad
\mathsf E_m[a]=[E_m*a],
\qquad
\sigma:B_R\longrightarrow Q,
\quad \binom Xm\longmapsto[E_m].
\tag{5}
\]

Here is the exact ideal consequence needed below. For \(b\in B_R\), choose its canonical finite representative \(s(b)\), a linear combination of the \(E_j\). The product in the universal source (2) gives

\[
\sigma\!\left(\binom Xm b\right)
=[E_m*s(b)]=\mathsf E_m\sigma(b).
\]

If \(\sigma(b)=0\), the right side vanishes because \(\mathsf E_m\) is well-defined on \(Q\). Since the binomial coefficients span \(B_R\), this proves that \(\ker\sigma\) is an ideal. The same argument after reduction proves directly that

\[
I_p=\ker\bigl(B_R/\pi B_R\longrightarrow Q/\pi Q\bigr)
\]

is an ideal. Consequently its quotient \(C_p=(B_R/\pi B_R)/I_p\) is a genuine commutative algebra whose underlying vector space is the actual coordinate image in \(Q/\pi Q\). Its multiplication agrees with source state products of coordinate representatives. This construction does not replace that image by the potentially different reduction of the integral image.

Apply the [locally constant function argument](coordinate-native-spectrum.md#the-actual-closed-spectral-set) to this ideal. Since \(B_R/\pi B_R\cong\operatorname{LC}(\mathbb Z_p,k)\), it gives

\[
C_p\cong\operatorname{LC}(S_A,k),
\qquad S_A\subseteq\mathbb Z_p\text{ closed},
\qquad 0\in S_A,
\tag{6}
\]

with \(\binom Xm\) evaluated at \(\lambda\in S_A\). The physical vacuum augmentation supplies the point zero. The ideal proof used only preservation of \(O\) by the \(E_m\) multipliers and multiplication in the universal source; it used no product of arbitrary classes in \(Q\). The stabilizer note also proves a faithful action of this coordinate algebra on the whole presentation, but that stronger conclusion is not needed here. Equations (3)–(6) show that evaluation of the image of \(Z(t)\) at a point \(\lambda\) is

\[
f_\lambda(t):=
\sum_{m\ge0}\overline{\binom\lambda m}t^m
=(1+t)^\lambda\in\mathbb F_p[[t]]\subseteq k[[t]].
\tag{7}
\]

The right side denotes the reduction of the \(p\)-adic binomial series, including when \(\lambda\) is not an ordinary integer. Each coefficient of (7), as a function on \(S_A\), is locally constant. Two such series are equal only when their parameters agree: their coefficients at \(t^{p^r}\) recover all base-\(p\) digits of their parameters.

## Algebraicity of a binomial series

**Lemma.** For \(\lambda\in\mathbb Z_p\),

\[
\boxed{
f_\lambda(t)\text{ is algebraic over }k(t)
\quad\Longleftrightarrow\quad
\lambda\in\mathbb Q\cap\mathbb Z_p.}
\tag{8}
\]

Here is the precise reduction to the finite-automaton theorem of Christol, Kamae, Mendès France and Rauzy. Write

\[
\lambda=\sum_{j\ge0}\lambda_jp^j,
\qquad
\sigma^e\lambda=\sum_{j\ge0}\lambda_{e+j}p^j,
\qquad
a_n(\lambda)=\overline{\binom\lambda n}\in\mathbb F_p.
\tag{9}
\]

Lucas reduction gives, for \(0\le r<p^e\),

\[
a_{p^e n+r}(\lambda)
=a_r(\lambda)\,a_n(\sigma^e\lambda).
\tag{10}
\]

Thus the \(p\)-kernel of the coefficient sequence, namely all sequences \((a_{p^e n+r}(\lambda))_{n\ge0}\), is finite if and only if the digit-shift tails \(\sigma^e\lambda\) take only finitely many values. One direction follows from (10), since there are only \(p\) possible scalar factors. For the other direction choose \(r=0\), so every tail sequence occurs in the kernel, and use \(a_{p^j}(\mu)=\mu_j\) to recover its parameter. Finitely many digit-shift tails are equivalent to eventual periodicity of the digit string, hence to \(\lambda\in\mathbb Q\cap\mathbb Z_p\).

For completeness, a digit string with a periodic tail sums to a rational number by a geometric series with denominator \(1-p^d\), where \(d\) is the period. Conversely, if \(\lambda=a/b\) with \(p\nmid b\), let \(r_e\in\{0,\ldots,p^e-1\}\) be its first \(e\) digits. Then \(\sigma^e\lambda=(a-br_e)/(bp^e)\), with integer numerator \((a-br_e)/p^e\) in a fixed bounded real interval. Only finitely many such tails occur.

The finite-automaton theorem identifies algebraic power series over \(\mathbb F_p(t)\) with coefficient sequences having finite \(p\)-kernel. In the original paper, Theorem 1 gives the algebraic/automaton equivalence, and Sections 6–7 use exactly the finiteness of the orbit under coefficient-section operators. This proves (8) over the prime field. See [Christol–Kamae–Mendès France–Rauzy, *Suites algébriques, automates et substitutions*, Bulletin de la Société Mathématique de France **108** (1980), 401–419, Theorem 1 and Sections 6–7](https://www.numdam.org/article/BSMF_1980__108__401_0.pdf).

Passing from \(\mathbb F_p\) to an arbitrary residue field \(k\) does not change algebraicity here. A polynomial relation over \(k(t)\), after clearing its parameter denominators, is a linear dependence over \(k\) among finitely many series \(t^i f_\lambda^j\) with coefficients in \(\mathbb F_p\). Their coefficient matrix has finitely many columns, so its rank is preserved by field extension; the dependence already exists over \(\mathbb F_p\). The converse is immediate.

For later construction, write a rational point uniquely as

\[
\lambda=\frac ab,
\qquad a\in\mathbb Z,\quad b\in\mathbb Z_{>0},
\quad\gcd(a,b)=1,\quad p\nmid b.
\tag{11}
\]

The binomial multiplication identity gives \(f_\lambda^b=(1+t)^a\). Define an integer polynomial

\[
G_\lambda(t,Y)=
\begin{cases}
Y^b-(1+t)^a,&a\ge0,\\
(1+t)^{-a}Y^b-1,&a<0.
\end{cases}
\tag{12}
\]

Its reduction is nonzero and it annihilates \(f_\lambda\). In particular, algebraicity is constructive once the rational point is known.

The minimal polynomial of \(f_\lambda\) over \(k(t)\) is exactly

\[
\mu_\lambda(t,Y)=Y^b-(1+t)^a,
\qquad \deg_Y\mu_\lambda=b.
\]

To verify minimality, extend the valuation at \(t=-1\) to \(k(t,f_\lambda)\), normalized by \(v(1+t)=1\). Then \(v(f_\lambda)=a/b\). In a proposed relation \(\sum_{i=0}^{b-1}c_i(t)f_\lambda^i=0\), the valuations of the nonzero terms have distinct fractional parts \(ia/b\) modulo \(\mathbb Z\). The uniquely smallest term cannot cancel, so no such relation exists. For distinct rational points, these monic irreducible polynomials are distinct, since their degree and constant coefficient recover \(b\) and \(a\).

## Primitive polynomial classification

**Theorem.** For the actual linear presentation above, at both primes, the following conditions are equivalent:

* There is \(F(t,Y)\in R[t,Y]\) with \(\overline F\ne0\) such that, with the explicitly bracketed powers of the formal certificate note,

    \[
    F(t,Z(t))\in O[[t]]+\pi A[[t]].
    \tag{13}
    \]

* The actual coordinate spectrum \(S_A\) is a finite subset of \(\mathbb Q\cap\mathbb Z_p\).

Suppose (13) holds. Evaluation at every point of (6) gives \(\overline F(t,f_\lambda(t))=0\). A nonzero polynomial over the field \(k(t)\) has at most \(\deg_Y\overline F\) distinct roots in the extension field \(k((t))\). The distinctness following (7) therefore shows

\[
|S_A|\le\deg_Y\overline F<\infty.
\tag{14}
\]

Each root is algebraic, so (8) makes every point rational.

The distinct minimal polynomials just established are pairwise coprime in \(k(t)[Y]\), and each divides \(\overline F\). Consequently every primitive relation satisfies the sharper degree lower bound \(\deg_Y\overline F\ge\sum_{\lambda\in S_A}b_\lambda\), with the reduced denominators from (11).

Conversely, for finite rational \(S_A\), take the finite integer polynomial

\[
\boxed{F_S(t,Y)=\prod_{\lambda\in S_A}G_\lambda(t,Y).}
\tag{15}
\]

Its reduction is nonzero because \(\mathbb F_p[t,Y]\) is a domain and each factor in (12) is nonzero. Every coefficient of \(\overline F_S(t,Z(t))\) vanishes as a function on \(S_A\). By the faithful identification (6), it is zero in \(C_p\), and hence in \(Q/\pi Q\). This is exactly the coefficientwise actual membership (13). The argument retains the full target relation space: it does not project any relation to its Virasoro component or cancel target torsion.

In fact (15) generates the entire formal polynomial relation ideal:

\[
\ker\bigl(k[t,Y]\longrightarrow C_p[[t]],\quad
Y\longmapsto[Z(t)]\bigr)
=(\overline F_S).
\]

Each \(G_\lambda\) is primitive as a polynomial in \(Y\) over \(k[t]\), because either its leading coefficient or its constant coefficient is a unit. Its scalar multiple in \(k(t)[Y]\) is the irreducible polynomial \(\mu_\lambda\). Gauss's lemma therefore identifies the kernel of evaluation at \(f_\lambda\) with \((\overline G_\lambda)\) inside \(k[t,Y]\). These are distinct irreducible factors in a unique factorization domain, so the intersection of their principal ideals is generated by their product. Thus the two minimum degrees among nonzero formal polynomial relations are

\[
\min\deg_Y\overline F=\sum_{\lambda\in S_A}b_\lambda,
\qquad
\min\deg_t\overline F=\sum_{\lambda\in S_A}|a_\lambda|,
\]

and the single polynomial (15) attains both. If \(S_A\) is infinite or contains an irrational point, this relation ideal is zero by the preceding necessity argument.

For this particular polynomial, its allowed nonnegative integer bottom weights are exactly

\[
\{h\in\mathbb Z_{\ge0}:\overline F_S(t,(1+t)^h)=0\}
=S_A\cap\mathbb Z_{\ge0}.
\tag{16}
\]

Indeed, a product of rational functions vanishes only when one factor does. For \(\lambda=a/b\), that factor vanishes exactly when \((1+t)^{bh}=(1+t)^a\), and distinct integral powers of \(1+t\) are distinct rational functions in any characteristic. Thus the finite rational classification supplies an explicit arithmetic bottom list once the actual spectrum has been identified.

## Polynomial matrix classification

**Theorem.** For the actual linear presentation above, at both primes, the following conditions are equivalent:

* There are finitely many actual formal state families \(W_i(t)\in A[[t]]\), with \(W_1(t)=\mathbf1\), and \(P(t)\in\operatorname{Mat}_e(R[t])\), such that

    \[
    Z(t)*W_i(t)-\sum_{j=1}^eP_{ij}(t)W_j(t)
    \in O[[t]]+\pi A[[t]]
    \qquad(1\le i\le e).
    \tag{17}
    \]

* The actual coordinate spectrum \(S_A\) is a finite subset of \(\mathbb Q_{\ge0}\cap\mathbb Z_p\).

The necessity allows the families in (17) to contain arbitrary nonconformal coefficients. On the linear space \((Q/\pi Q)[[t]]\), let \(L_Z=\sum_m\overline{\mathsf E}_m t^m\) be the well-defined operator from (5). Its action is the actual state operation \(Z(t)*(-)\), and it commutes with the scalar matrix \(\overline P(t)\). Apply the polynomial adjugate identity to the vector equation \((L_ZI-\overline P)W=0\). Its first entry is the literal vacuum, so it gives \(\chi_P(t,L_Z)\mathbf1=0\).

The orbit of the vacuum under \(L_Z\) lies in \(C_p[[t]]\). On that subspace, \(L_Z\) is multiplication by the coordinate series, by the universal source product law used in (5). Thus \(L_Z^j\mathbf1\) agrees with every explicitly bracketed source power \(Z^{*j}\). The resulting equality is

\[
\chi_P(t,Z(t))=0,
\qquad
\chi_P(t,Y)=\det(YI-\overline P(t))\in k[t,Y].
\tag{18}
\]

No associativity of arbitrary target classes is involved in this elimination. The polynomial (18) is monic in \(Y\). The preceding theorem makes \(S_A\) finite and rational. Moreover every \(f_\lambda\) is integral over \(k[t]\). For \(\lambda=a/b\) as in (11), extend the valuation of \(k(t)\) at \(t=-1\) to \(k(t,f_\lambda)\), normalized to assign value one to \(1+t\). The identity \(f_\lambda^b=(1+t)^a\) gives

\[
v(f_\lambda)=a/b.
\tag{19}
\]

An element satisfying a monic equation over \(k[t]\) has nonnegative value at this valuation: otherwise its highest power in the equation has strictly smaller valuation than every other term. Hence \(a\ge0\).

For the converse, choose \(s\) so that distinct points of the finite set \(S_A\) have distinct residues modulo \(p^s\). If \(\lambda_j\) are the first \(s\) digits of \(\lambda\), the finite integer binomial polynomial

\[
e_\lambda(X)=
\prod_{j=0}^{s-1}
\left(1-\left(\binom X{p^j}-\lambda_j\right)^{p-1}\right)
\tag{20}
\]

reduces on \(S_A\) to its point indicator. For a singleton spectrum one may take \(s=0\) and the empty product one. Replace the binomial coefficients in this finite expression by their actual states \(q_{p^j}\), using \(*\) with any fixed bracketing inside the universal source, to obtain an actual finite state \(\varepsilon_\lambda\in W_R\). Only these source state representatives are used; no idempotent lifting inside a possibly noncommutative target is required.

For each nonzero \(\lambda=a_\lambda/b_\lambda\in S_A\), put \(c_{\lambda,r}=\lfloor r\lambda\rfloor\) for \(0\le r\le b_\lambda\), and \(\delta_{\lambda,r}=c_{\lambda,r+1}-c_{\lambda,r}\) for \(0\le r<b_\lambda\). Every \(\delta_{\lambda,r}\) is either \(\lfloor\lambda\rfloor\) or \(\lceil\lambda\rceil\), and their sum is \(a_\lambda\). Define the finite list of formal families

\[
W_{\lambda,r}(t)=(1+t)^{-c_{\lambda,r}}
\bigl(\varepsilon_\lambda*Z^{*r}(t)\bigr),
\qquad 0\le r<b_\lambda.
\tag{21}
\]

Every integer power of the formal unit \(1+t\) has integral coefficients, so (21) is an actual integral state family given by a finite formula, including \(W_{\lambda,0}=\varepsilon_\lambda*\mathbf1\). In the actual reduced target, its class has values \((1+t)^{-c_{\lambda,r}}e_\lambda f_\lambda^r\). Therefore

\[
\begin{aligned}
Z*W_{\lambda,r}&\equiv(1+t)^{\delta_{\lambda,r}}W_{\lambda,r+1},
&&0\le r<b_\lambda-1,\\
Z*W_{\lambda,b_\lambda-1}
&\equiv(1+t)^{\delta_{\lambda,b_\lambda-1}}W_{\lambda,0},
\end{aligned}
\quad\pmod{O[[t]]+\pi A[[t]]}.
\tag{22}
\]

Use the literal vacuum as the remaining family. Put

\[
R_\lambda(t)=
\begin{cases}
(1+t)^{\delta_{\lambda,0}}W_{\lambda,1}(t),&b_\lambda>1,\\
(1+t)^{a_\lambda}W_{\lambda,0}(t),&b_\lambda=1.
\end{cases}
\tag{23}
\]

Since \(0\in S_A\), its point indicator is \(1-\sum_{\lambda\ne0}e_\lambda\) and its value of \(f_0\) is one. Thus the final row is

\[
Z*\mathbf1
\equiv\mathbf1+
\sum_{\lambda\in S_A\setminus\{0\}}
\bigl(R_\lambda-W_{\lambda,0}\bigr)
\pmod{O[[t]]+\pi A[[t]]}.
\tag{24}
\]

Equations (22) and (24) are the required polynomial matrix: every transition exponent is nonnegative. Its size and degree bound are

\[
e=1+\sum_{\lambda\in S_A\setminus\{0\}}b_\lambda
=\sum_{\lambda\in S_A}b_\lambda,
\qquad
\deg_tP_{ij}\le B_S:=\max_{\lambda\in S_A}\lceil\lambda\rceil,
\tag{25}
\]

where \(0=0/1\). If \(S_A=\{0\}\), the construction is the one-family relation \(Z*\mathbf1\equiv\mathbf1\). All families and matrix entries in this construction are finite uniform formulas. The coefficientwise membership proof uses the exact identification of the actual spectrum in (6).

Both bounds in (25) are optimal. Any matrix of size \(e\) gives the scalar polynomial (18) of degree \(e\), so the preceding minimal-polynomial bound forces \(e\ge\sum b_\lambda\). For entry degree at most \(B\), the coefficient of \(Y^{e-r}\) in its characteristic polynomial has degree at most \(rB\). At the valuation over infinity, normalized by \(v_\infty(1+t)=-1\), one has \(v_\infty(f_\lambda)=-\lambda\). If \(\lambda>B\), the leading term \(f_\lambda^e\) in the characteristic equation has strictly smaller valuation than every other term, which is impossible. Thus \(B\ge\lceil\lambda\rceil\) for every point. With the indicated family ordering, the constructed matrix is block triangular with one vacuum block and the weighted companion blocks in (22); its characteristic polynomial is exactly \(\overline F_S\), since the product of each block's transition factors is \((1+t)^{a_\lambda}\).

## Certificate scope

Finite-dimensional span of the coordinate coefficients means only that \(S_A\) is finite. The polynomial condition also requires every point to be rational, and the polynomial matrix condition further requires nonnegative rational points. As a distinction between the algebraic conditions, the abstract function algebra on \(\{0,\alpha\}\), with an irrational \(\alpha\in\mathbb Z_p\), is finite but admits no primitive relation (13). The abstract spectrum \(\{0,-1\}\) admits \((Y-1)((1+t)Y-1)\) and admits no polynomial matrix (17). Neither illustration is asserted to occur for a target VOA or its selected order.

The [rational-parameter matrix extension](coordinate-stabilizer-zhu.md#rational-parameter-matrix) permits entries in \(R[t,(1+t)^{-1}]\). The same families (21) then allow negative transition exponents and cover every finite rational spectrum. Such a closure has the same existence criterion as a primitive scalar relation. Clearing its formal-unit parameter denominator preserves primitivity and requires no division by \(\pi\).

The classification does not by itself supply the additional finite uniform generalized-circle expressions required by the [certificate convention](formal-coordinate-bottom-certificate.md#a-finite-matrix-format). The implication from an identified finite rational \(S_A\) to (13), and the companion construction (21)–(24), prove actual membership for every coefficient. An effective certificate must additionally give finite uniform witnesses for that membership, or a finite target calculation proving the spectral identification with the required uniform control. Separate existence of circle witnesses for each coefficient is not a finite formal witness.

The new target-dependent question is therefore twofold: whether the actual spectrum is finite and rational, and whether the resulting full-series relations can be witnessed uniformly by actual generalized-circle or Hasse formulas. Generic holomorphic collapse and finite native completion do not establish the rationality condition. Every classification here now applies to the actual linear presentation at two as well as three. Full native associativity at two, and comparison with a completed native algebra, remain separate statements not asserted by these proofs. The universal Lin–Pei proposition remains unresolved.
