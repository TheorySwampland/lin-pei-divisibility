# Coordinate stabilizer on the linear Zhu presentation

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. A negative coordinate fixing the point \(-1\) preserves the actual generalized-circle relation module. Its action on the linear Zhu presentation equals multiplication on either side by its vacuum state. This is an integral full-state statement for every homogeneous input, including nonprimary states and targets with \(V_1=0\). It uses neither a rational Virasoro projection nor cancellation of torsion in the target.

For the fixed coordinate defining \(Z(t)\), the theorem makes its multiplier an actual operator on the entire presentation at both two and three. An explicit circle-ideal identity then gives a binomial-algebra action on the whole presentation; its coordinate image acts faithfully. The state product descends bilinearly, but full associativity of the target presentation is not asserted. A rational-matrix closure with the vacuum among its families gives a primitive scalar relation by an operator identity; its entries may have parameter denominators that are formal units.

## Actual relation module

Let \(A=\bigoplus_{d\ge0}A_d\) be an actual normalized conformal vertex order over the selected characteristic-zero DVR \(R\). Its divided translations and positive and negative coordinate actions are integral. For the coordinate-image consequences below, \(A\) lies in the actual target at \(c=24n\), so it contains the minimal universal Virasoro coordinate hull. Put

\[
\begin{aligned}
a\circ_s b&=\operatorname{Res}_z\frac{(1+z)^d}{z^{s+2}}Y(a,z)b,
&&a\in A_d,\quad s\ge0,\\
a*b&=\operatorname{Res}_z\frac{(1+z)^d}{z}Y(a,z)b,\\
O&=O^{\mathrm{pres}}_0(A),
\qquad Q=A/O.
\end{aligned}
\tag{1}
\]

Thus \(O\) is the span of all the circles in (1) and the divided-translation relations \(T^{[r]}a-\binom{-d}{r}a\). All state products are extended bilinearly from homogeneous inputs. At this point \(Q\) is only an \(R\)-module.

In fact the divided-translation relations already lie in the circle span. For \(r\ge1\),

\[
a\circ_{r-1}\mathbf1
=\sum_{j=0}^{\min(d,r)}\binom dj T^{[r-j]}a.
\tag{2}
\]

Its leading coefficient is one. Induction on \(r\), using the coefficient identity \((1+x)^d(1+x)^{-d}=1\), proves the assertion over \(R\), without division. It will therefore suffice to preserve the circles.

The following right-product formula is also integral:

\[
[b*a]=\left[\operatorname{Res}_z\frac{(1+z)^{d-1}}zY(a,z)b\right],
\qquad a\in A_d.
\tag{3}
\]

To check it directly, suppose \(b\in A_e\), apply Hasse skew symmetry to each \(b_{i-1}a\), and reduce the resulting translations by (2). The coefficient of \([a_{k-1}b]\) is

\[
(-1)^k\sum_i\binom ei\binom{k-d-e}{k-i}
=(-1)^k\binom{k-d}{k}
=\binom{d-1}{k}.
\tag{4}
\]

The sum is finite by mode truncation. Formula (3) remains valid for \(d=0\), using the usual expansion at zero. It does not require a quotient multiplication.

## Circle ideal

Both slots of the state product preserve the relation module. The following finite integral formulas prove this without an associativity assumption. Write \(u\in A_r\), \(a\in A_s\), and use \(\mathsf C_q(a,b)=a\circ_qb\). The mode commutator gives the actual state identity

\[
\begin{aligned}
u*\mathsf C_q(a,b)-\mathsf C_q(a,u*b)
={}&\sum_{k\ge0}\sum_{\ell=0}^{\min(r,k)}
\sum_{v=0}^{k+1-\ell}
(-1)^{k-\ell}\binom r\ell\binom{k+1-\ell}v\\
&\hspace{12mm}\cdot
\mathsf C_{q+1+k-\ell-v}(u_ka,b).
\end{aligned}
\]

Every circle index on the right is at least \(q\), and \(u_ka=0\) for sufficiently large \(k\). To obtain the formula, sum the commutators \([u_{i-1},a_{j-q-2}]\) and use

\[
\sum_{i=0}^{r}\binom ri\binom{i-1}k z^i
=\sum_{\ell=0}^{\min(r,k)}
(-1)^{k-\ell}\binom r\ell z^\ell(1+z)^{r-\ell}.
\]

The weight of \(u_ka\) is \(r+s-k-1\). Factoring its circle weight leaves exactly \((1+z)^{k+1-\ell}\), whose expansion gives the displayed sum. Thus \(u*O\subseteq O\).

For the other slot, define \(\mathsf R_u(b)=\operatorname{Res}_z(1+z)^{r-1}Y(u,z)b/z\), with \(r\ge1\). The same computation, using \(r-1\) in the binomial polynomial but the unchanged weight of \(u_ka\), gives

\[
\begin{aligned}
\mathsf R_u\mathsf C_q(a,b)-\mathsf C_q(a,\mathsf R_u b)
={}&\sum_{k\ge0}\sum_{\ell=0}^{\min(r-1,k)}
\sum_{v=0}^{k-\ell}
(-1)^{k-\ell}\binom{r-1}\ell\binom{k-\ell}v\\
&\hspace{12mm}\cdot
\mathsf C_{q+1+k-\ell-v}(u_ka,b).
\end{aligned}
\]

Here every resulting circle index is at least \(q+1\). Hence \(\mathsf R_uO\subseteq O\), and (3) gives \(O*u\subseteq O\). Weight zero is handled by \(A_0=R\mathbf1\). Together with (2), these formulas prove that the actual state product descends to a bilinear product on \(Q\), at both primes. They do not claim that this product is associative.

## Fixed-point coordinate theorem

Work first over a coefficient algebra \(S\) with a nilpotent ideal \(I\). Take a finite negative Laurent coordinate

\[
g(w)=w+c_0+\sum_{r=1}^{M}c_rw^{-r},
\qquad c_r\in I,
\qquad g(-1)=-1.
\tag{5}
\]

All statements are coefficientwise and therefore pass to formal parameter families by nilpotent truncation. The inverse coordinate is of the same type and fixes \(-1\). Define

\[
H_g(w)=\frac{1+g(w)}{1+w}.
\tag{6}
\]

The fixed-point condition says precisely that (6) is a finite Laurent polynomial in \(w^{-1}\). Its constant at infinity is one, it is a nilpotent perturbation of one, and

\[
H_g(-1)=g'(-1).
\tag{7}
\]

The same finiteness and invertibility assertions hold for \(g(w)/w\) and \(g'(w)\). Their inverses are finite geometric series over \(S\).

**Theorem.** With the supplied pullback coordinate convention,

\[
\boxed{U(g)O_S=O_S,\qquad
[U(g)a]=[a*U(g)\mathbf1]=[U(g)\mathbf1*a].}
\tag{8}
\]

More precisely, for arbitrary actual states \(a,b\),

\[
\begin{aligned}
[U(g)(a*b)]&=[a*U(g)b],\\
[U(g)(b*a)]&=[U(g)b*a].
\end{aligned}
\tag{9}
\]

Every equality is in the actual linear presentation \(Q_S\).

To prove the theorem, let \(a\in A_d\) and use full coordinate covariance in the form

\[
U(g)Y(a,g(w))b
=Y(B_g(w)a,w)U(g)b.
\tag{10}
\]

Here \(B_g(w)\) is the inverse positive-coordinate coaction for the centered coordinate \(u\mapsto g(w+u)-g(w)\). Write its component of weight \(d-j\) as \(B_{g,j}(w)a\). The integral coordinate coaction gives

\[
\begin{aligned}
B_{g,0}(w)a&=g'(w)^{-d}a,\\
B_{g,j}(w)a&\in w^{-j-2}(A_{d-j}\otimes S)[w^{-1}]
\qquad(j>0).
\end{aligned}
\tag{11}
\]

For the second assertion, the coefficient of \(u^{r+1}\) in the centered coordinate, with \(r\ge1\), is of order at least \(w^{-r-2}\). A positive-coordinate monomial lowering weight by \(j\) has total positive index \(j\); every nonempty monomial has at least the displayed excess order two. Taking its inverse and multiplying by powers of the linear coefficient preserves the bound. This uses the integral coordinate distributions themselves, not an exponential with factorial denominators. All terms with \(j>d\) vanish.

Change variables \(z=g(w)\) in a circle. After extracting its ordinary circle kernel of weight \(d-j\), the remaining state-valued Laurent factor is

\[
C^{\circ}_{j,s}(w)
=(1+w)^jH_g(w)^d
\left(\frac{g(w)}w\right)^{-s-2}
g'(w)B_{g,j}(w)a.
\tag{12}
\]

By (11), this belongs to \((A_{d-j}\otimes S)[w^{-1}]\): it has no positive powers of \(w\). If \(C^{\circ}_{j,s}=\sum_{i\ge0}c_{j,s,i}w^{-i}\), the transformed circle is the finite sum

\[
U(g)(a\circ_s b)
=\sum_{j,i}c_{j,s,i}\circ_{s+i}U(g)b.
\tag{13}
\]

This is an actual expression in the full circle module, with every nonconformal output retained. The same proof for \(g^{-1}\) gives equality \(U(g)O_S=O_S\).

For the ordinary left product, replace the exponent \(-s-2\) in (12) by \(-1\). Its Laurent constant is \(a\) when \(j=0\), and zero when \(j>0\). Every other term is a circle, since it adds at least one inverse power of \(w\) to the left-product kernel. This proves the first identity in (9).

For the right product use (3). The remaining Laurent factor is now

\[
C^{\mathrm{right}}_j(w)
=(1+w)^jH_g(w)^{d-1}
\left(\frac{g(w)}w\right)^{-1}
g'(w)B_{g,j}(w)a.
\tag{14}
\]

Its constant at infinity is again \(\delta_{j0}a\). Its value at \(-1\) is also \(\delta_{j0}a\): for \(j>0\), use the factor \((1+w)^j\); for \(j=0\), use (7), (11), and \(g(-1)/(-1)=1\). Consequently

\[
\frac{C^{\mathrm{right}}_j(w)-\delta_{j0}a}{1+w}
\in w^{-2}(A_{d-j}\otimes S)[w^{-1}].
\tag{15}
\]

The factor \(1+w\) converts the right-product kernel of weight \(d-j\) into an ordinary circle kernel; the inverse powers in (15) give circle indices at least one. Apply (3) once more to obtain the second identity in (9). Taking \(b=\mathbf1\) in the two identities proves (8).

The hypothesis \(g(-1)=-1\) is essential to this proof. Without it, (6) need not be a finite Laurent polynomial at a fixed parameter degree, and (15) need not hold. The theorem does not claim that every negative coordinate preserves \(O\).

## Coordinate multiplier and actual spectrum

For the fixed family used by the [formal bottom certificate](formal-coordinate-bottom-certificate.md), put

\[
f_t(w)=w+t(w^{-1}+w^{-2}),
\qquad
Z(t)=U(f_t)\mathbf1=\sum_{m\ge0}E_mt^m.
\tag{16}
\]

It satisfies \(f_t(-1)=-1\), and in this case the finite Laurent factor is especially simple:

\[
H_{f_t}(w)=1+tw^{-2},\qquad
f_t'(-1)=1+t.
\tag{17}
\]

The theorem therefore defines operators on the entire linear presentation,

\[
\mathsf E_m:Q\longrightarrow Q,
\qquad
\mathsf E_m[a]=[E_m*a]=[a*E_m],
\qquad
\mathsf Z(t)=\sum_{m\ge0}\mathsf E_mt^m.
\tag{18}
\]

They preserve every actual relation, including mixed circles. If \(L_a[b]=[a*b]\), the circle-ideal result makes \(L_a\) an operator on \(Q\), and (9) says that every fixed-point coordinate operator commutes with every \(L_a\). In particular the operators induced by any two fixed-point coordinates commute.

Let \(W_R\) be the universal integral coordinate Virasoro hull inside \(A\). Its [torsionfree Zhu presentation](coordinate-binomial-zhu.md) is

\[
B_R=\bigoplus_{m\ge0}R\binom Xm,
\qquad [q_m]=\binom Xm.
\tag{19}
\]

The [universal coordinate identification](formal-coordinate-spectrum.md#coordinate-identification-before-specialization) gives \(E_m-q_m\in O^{\mathrm{pres}}_0(W_R)\), at both primes. Define the linear map

\[
\sigma:B_R\longrightarrow Q,
\qquad \binom Xm\longmapsto[E_m].
\tag{20}
\]

Its kernel is an ideal. In fact, for every \(b\in B_R\), the source product law and (18) give

\[
\sigma\!\left(\binom Xm b\right)=\mathsf E_m\sigma(b).
\tag{21}
\]

The same argument after reduction shows that the image of \(B_R/\pi B_R\) in \(Q/\pi Q\) is an algebra quotient. It follows that the actual coordinate image has the exact description

\[
\boxed{C_p\cong\operatorname{LC}(S_A,k),
\qquad S_A\subseteq\mathbb Z_p\text{ closed},
\qquad 0\in S_A,}
\tag{22}
\]

at both two and three, without an associative full native target. Here \(C_p\) is the image inside \(Q/\pi Q\), which need not equal the reduction of the integral image. The identification \(B_R/\pi B_R\cong\operatorname{LC}(\mathbb Z_p,k)\) and the description of its ideal quotients are the elementary locally constant function argument in the [coordinate spectrum note](coordinate-native-spectrum.md#the-actual-closed-spectral-set). The physical vacuum augmentation gives the point zero. Its kernel contains \(O\), since every nonzero circle has positive conformal weight.

There is a full \(B_R\)-module structure on \(Q\), not just on its coordinate image. Any binomial-product relation among the \(\mathsf E_m\) holds on \([\mathbf1]\), by the associative source (19). Its operator difference commutes with every \(L_a\), and every class is \([a]=L_a[\mathbf1]\). Therefore the relation holds on every class. Explicitly,

\[
\mathsf E_i\mathsf E_j
=\sum_{r=0}^{\min(i,j)}
\frac{(i+j-r)!}{r!(i-r)!(j-r)!}\,
\mathsf E_{i+j-r}.
\tag{23}
\]

All coefficients in this formula are integers. The same cyclic-vacuum argument shows that \(\ker\sigma\) annihilates all of \(Q\), so the integral coordinate image \(C_R=\operatorname{im}\sigma\) acts faithfully on \(Q\). After reduction, the actual image \(C_p\) likewise acts faithfully on \(Q/\pi Q\). The two-sided circle-ideal result also makes the equality \([E_m]=[q_m]\) valid as equality of their left and right multipliers on arbitrary target classes. No full target associativity has been used.

More generally, the [universal first-jet calculation](primary-coordinate-zhu-return.md#translation-to-the-fixed-point) gives \([U(g)\mathbf1]=g'(-1)^X\) in (19). Thus the action of the whole fixed-point coordinate group on \(Q\) factors through \(g\mapsto g'(-1)\): it is the binomial action of the formal unit \(g'(-1)\). A fixed-point coordinate with derivative one acts identically on \(Q\).

For the selected coordinate hull, the unconditional [finite presentation-level span](coordinate-binomial-zhu.md#finite-binomial-spanning-for-the-actual-target) by finitely many families \([q_m*u_e]\) is consequently a finite \(B_R\)-module presentation at two as well as three. If there are \(s\) state representatives \(u_e\), then

\[
\dim_k C_p\le\dim_k(Q/\pi Q)\le s\dim_k C_p.
\tag{24}
\]

In particular that selected linear presentation has finite special fiber exactly when its actual coordinate spectrum \(S_A\) is finite. This statement does not add a native completion or native associativity theorem at two.

The [formal spectrum classification](formal-coordinate-spectrum.md) consequently applies to (22) at both primes. A primitive polynomial relation for the whole series exists exactly when \(S_A\) is finite and rational. A polynomial matrix closure containing the vacuum exists exactly when all those rational points are nonnegative. Neither finiteness nor rationality of the target spectrum follows merely from the fixed-point theorem.

## Rational parameter matrix

Parameter denominators that are units at zero can be retained in a closure certificate. Suppose actual formal state families and a scalar matrix satisfy

\[
\begin{gathered}
W_1(t)=\mathbf1,\qquad W_i(t)\in A[[t]],\\
P(t)\in\operatorname{Mat}_e\bigl(R[t,D(t)^{-1}]\bigr),
\qquad D(0)\in R^\times,\\
Z(t)*W_i(t)-\sum_jP_{ij}(t)W_j(t)
\in O[[t]]+\pi A[[t]].
\end{gathered}
\tag{25}
\]

Increasing the power of \(D\), if necessary, makes \(D P\) polynomial. Since (18) is an actual operator on \(Q[[t]]\), the adjugate identity applied to \(\mathsf Z(t)I-P(t)\) is valid. Its first component gives

\[
F(t,Z(t))\in O[[t]]+\pi A[[t]],
\qquad
F(t,Y)=\det\bigl(D(t)YI-D(t)P(t)\bigr).
\tag{26}
\]

The powers in (26) are iterated left multiplication by \(Z(t)\) starting at the vacuum. They coincide with the source powers in (19), so no arbitrary-target associativity is used. The leading coefficient of \(F\) in \(Y\) is \(D^e\), whose reduction is nonzero. Thus (26) is a primitive polynomial relation. Clearing this parameter denominator introduces no power of \(\pi\).

Conversely, every finite rational spectrum in (22) has a closure of the form (25). Use the digit-indicator state and balanced companion construction in the [formal spectrum classification](formal-coordinate-spectrum.md#polynomial-matrix-classification), now allowing negative transition exponents. For a point \(\lambda=a/b\), its companion transition exponents are \(\lfloor(r+1)\lambda\rfloor-\lfloor r\lambda\rfloor\); these are integers, and the resulting powers of \(1+t\) belong to \(R[t,(1+t)^{-1}]\). The same construction retains the literal vacuum as one family. Consequently a rational-parameter matrix closure and a primitive scalar relation have the same existence criterion: finite rational actual coordinate spectrum. As in the polynomial case, an effective finite certificate must additionally supply finite uniform witnesses for the coefficientwise memberships in (25).

## Degree bound from a matrix cycle

The rational matrix gives a sharper bottom bound than simply clearing all its denominators. Reduce \(P\) modulo \(\pi\). For every nonzero entry set

\[
d_{ij}=\deg_\infty\overline P_{ij}
=\deg(\text{numerator})-\deg(\text{denominator}).
\tag{27}
\]

Form the directed graph with an edge \(i\to j\) of weight \(d_{ij}\) for each such entry. Let \(\rho\) be the maximum mean weight of a directed cycle, including loops. A closure containing the vacuum has at least one cycle, and \(\rho\ge0\).

For any actual absolute integer bottom weight \(h\), the [bottom-action identity](formal-coordinate-bottom-certificate.md#actual-lowest-action) makes \(Z(t)\) act by \((1+t)^h\). Apply it to (25), whose first family is the identity on that bottom. The determinant identity gives

\[
\det\bigl((1+t)^h I-\overline P(t)\bigr)=0.
\tag{28}
\]

The coefficient of \(Y^{e-r}\) in \(\det(YI-\overline P)\) is a sum of principal minors. Each nonzero permutation term is a union of disjoint directed cycles on \(r\) vertices, so its degree at infinity is at most \(r\rho\). If \(h>\rho\), the leading term \((1+t)^{eh}\) in (28) has strictly larger degree at infinity than every other term. It cannot cancel. Hence

\[
\boxed{h\le\lfloor\rho\rfloor.}
\tag{29}
\]

The vacuum itself supplies the allowed weight zero, which also proves the assertions that a cycle exists and \(\rho\ge0\). The same valuation argument bounds every rational spectral point \(\lambda\in S_A\) above by \(\rho\).

This bound is unchanged by an integral formal-unit diagonal change of families \(W_i\mapsto(1+t)^{s_i}W_i\), with integers \(s_i\) and \(s_1=0\). Its matrix entries change to \((1+t)^{s_i-s_j}P_{ij}\), so the edge weights change by \(s_i-s_j\); every cycle sum is unchanged. For a polynomial matrix of entry degree at most \(B\), (29) recovers \(h\le B\).

For the companion matrix constructed from a finite rational spectrum, the only cycles are the vacuum loop of weight zero and one cycle of mean weight \(\lambda\) for each nonzero \(\lambda\in S_A\). It attains \(\rho=\max S_A\). The preceding necessity bound \(\lambda\le\rho\) shows that this value is optimal among rational-parameter closures of that spectrum.

## Remaining target input

The new mechanism is actual preservation of the full relation module, together with a usable coordinate multiplier on it. It makes matrix elimination valid for mixed formal state families, removes the residue-two qualification from the coordinate-image spectral classification, and permits formal-unit parameter denominators without losing primitivity. The [general-primary companion](primary-coordinate-zhu-return.md) applies the same theorem to a complete primary field kernel and records its resulting circle identities.

A target-specific finite closure (25), or an identified finite rational spectrum with effective relation witnesses, is still required. Applying the stabilizer to an existing circle produces further actual circles by (13); it does not make the coordinate image finite. The accepted actual tensor countermodel with an infinite binomial coordinate image remains compatible with every identity above. Full \(C_2\)-finiteness and the selected arithmetic trace are separate remaining steps.

There is now a stronger actual boundary: the [irrational-charge maximal order](irrational-charge-maximal-order.md) in \(V_{E_8^{\oplus3}}\) has residual subquotients with bottoms \(h_r=\lceil r^2/4\rceil\), as proved in the [residual-bottom companion](irrational-charge-residual-bottom.md#an-explicit-residual-layer-for-every-nonzero-integer). Their bottom characters put every \(h_r\) in its actual spectrum (22). The values \(h_{2s+1}=s^2+s+1\), with \(s\equiv0\pmod p\), are dense in \(1+p\mathbb Z_p\): their digit lifting has derivative \(2s+1\equiv1\pmod p\). Closedness therefore gives

\[
1+p\mathbb Z_p\subseteq S_A
\qquad(p=2,3).
\]

This conclusion holds directly in the actual linear presentation at both primes, without a native-associativity or completion hypothesis. It excludes a primitive scalar relation and either matrix closure for that maximal order. Its pairing conductor is nevertheless one, and the same generic target has the standard good maximal selfdual order. The missing conclusion is therefore a suitable model-selection theorem, not a consequence of arbitrary maximality.
