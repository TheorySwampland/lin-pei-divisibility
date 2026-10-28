# Jacobi extraction of the divisibility obstruction

Research date: 2026-10-28. The universal VOA assertion remains unresolved. This note proves an exact Jacobi reformulation and extracts the relevant dual Weil forms from the actual genus-three partition function. It also identifies actual order-four and order-three twist constructions that retain the dyadic and ternary obstructions, respectively, while leaving precise normalization and polar-integrality tasks. Imposing unscaled integrality on the selected genus-three theta coefficients is too strong: the existing central-charge-72 example already contradicts that premise.

The new arguments are author derivations awaiting independent review. The source boundary is [input/README.md](../input/README.md). No unitarity, integral VOA form, or auxiliary tensor factor is assumed.

## Exact specialization theorem

Let \(J^{!,\mathbb Z}_{0,m}\) denote the weight-zero, integral-index-\(m\), weakly holomorphic Jacobi forms for the full Jacobi group, with trivial character and integral Fourier coefficients. Set

\[
d_m=\frac{12}{\gcd(12,m)},\qquad m\ge1.
\]

**Theorem.** Specialization at the elliptic variable zero has image

\[
\boxed{
\operatorname{ev}_0J^{!,\mathbb Z}_{0,m}
=(j,d_m)\subseteq\mathbb Z[j].
}
\tag{1}
\]

Consequently, for \(P\in\mathbb Z[j]\), the following are equivalent:

* \(12\mid mP(0)\).
* An integral \(\phi\in J^!_{0,m}\) exists with \(\phi(\tau,0)=P(j(\tau))\).
* Such a Jacobi form exists with only its strictly negative-discriminant coefficients required to be integral.
* Such a Jacobi form exists with only its coefficients \([q^0\zeta^r]\phi\), \(r\ne0\), required to be integral.

For the original VOA character \(Z_V=P_V(j)\), the inherited congruence \(D\equiv P_V(0)\pmod{24}\) therefore gives

\[
\boxed{
12\mid nD
\quad\Longleftrightarrow\quad
Z_V\text{ admits an integral weight-zero index-}n
\text{ Jacobi refinement}.
}
\tag{2}
\]

The refinement in the forward implication can retain the original pole order and its uncharged leading vacuum term \(q^{-n}\). This existence statement is exactly as strong as the desired arithmetic; it does not construct the refinement from VOA operations.

### The selected Jacobi moment

Write

\[
\phi(\tau,z)=\sum_{a,r}c(a,r)q^a\zeta^r,
\qquad f(\tau)=\phi(\tau,0),
\qquad B_f=\operatorname{CT}(E_2f).
\]

The Jacobi transformation law and the transformation of \(E_2\) show that

\[
\sum_{a,r}r^2c(a,r)q^a-\frac m6 E_2f
\]

is a weakly holomorphic elliptic modular form of weight two. Its constant term vanishes. Since weight zero gives \(c(a,r)=c(a,-r)\), this proves

\[
\boxed{
mB_f=6\sum_r r^2c(0,r)
=12\sum_{r>0}r^2c(0,r).
}
\tag{3}
\]

This identity is also [Gritsenko–Wang, arXiv:1810.09392v2, equation (4.1)](https://arxiv.org/html/1810.09392v2#S4). The terms on its right all have strictly negative discriminant \(-r^2\). If they are integral and \(f=P(j)\), then \(B_f\equiv\operatorname{CT}f\equiv P(0)\pmod{12}\), which proves the necessity in (1). Here the first congruence uses the integral coefficients of \(f\); the second is the inherited character-polynomial congruence, which holds for every \(P\in\mathbb Z[j]\).

This proof identifies a smaller arithmetic premise than the full polar part. It also fixes the relevant meaning of “polar”: strictly negative Jacobi discriminant, rather than merely a negative power of \(q\).

### An explicit converse

[Gritsenko–Wang, Theorem 3.1(a)](https://arxiv.org/html/1810.09392v2#S3.SS1) provides an integral weak Jacobi form \(A_m\) whose constant \(q\)-coefficient is

\[
[q^0]A_m
=\frac{m(\zeta+\zeta^{-1})+12-2m}{\gcd(12,m)}.
\tag{4}
\]

Its specialization is a holomorphic weight-zero elliptic modular form, hence the constant \(d_m\).

For an explicit integral lift of \(j\), put

\[
H_0=j,\qquad
H_i=\frac{E_4^2E_{4,i}}{\Delta}\quad(1\le i\le3),
\]

and then

\[
H_m=H_{m-3}\phi_{0,3}-H_{m-4}\phi_{0,4},\qquad m\ge4.
\tag{5}
\]

The ingredients and their integrality are given in [Gritsenko–Wang, Corollary 3.3 and the proof of Theorem 4.1](https://arxiv.org/html/1810.09392v2#S4). Since \(\phi_{0,3}(\tau,0)=4\), \(\phi_{0,4}(\tau,0)=3\), and their \(q^0\)-coefficients differ by one, the recurrence gives

\[
H_m(\tau,0)=j(\tau),\qquad
H_m=q^{-1}+O(q^0),
\tag{6}
\]

with an uncharged leading coefficient.

If \(d_m\mid P(0)\), the form

\[
\boxed{
\Phi_{P,m}
=\frac{P(j)-P(0)}jH_m+\frac{P(0)}{d_m}A_m
}
\tag{7}
\]

has integral coefficients and specializes to \(P(j)\). This proves the sufficiency and therefore (1). For a monic degree-\(n\) polynomial, (6) shows that its leading term is exactly \(q^{-n}\).

Formula (7) remains a rational Jacobi form for every \(P\in\mathbb Z[j]\), regardless of the congruence. Its entire negative-\(q\) part is integral because \(A_m\) is weak. Nevertheless, (4) gives

\[
\boxed{
[q^0\zeta^{\pm1}]\Phi_{P,m}
\equiv\frac{mP(0)}{12}\pmod{\mathbb Z}.
}
\tag{8}
\]

All its other nonzero-charge \(q^0\)-coefficients are integral. Thus the original obstruction can be placed in precisely two opposite charged coefficients, while preserving the scalar character, the vacuum pole, and integrality of every negative power of \(q\). There is no positivity claim for this virtual Jacobi refinement.

If a weight-zero auxiliary Jacobi form specializes to \(1\) and has an integral selected polar slice, (3) forces its index to be divisible by twelve. Multiplication by an automatically integral auxiliary refinement of specialization one therefore cannot prove a nonvacuous Lin–Pei congruence.

## The actual genus-three Fourier–Jacobi form

Let \(F_{V,3}\) and \(F_{V,2}\) be the actual Hodge-normalized forms used in the [genus-three calculation](genus-three-arithmetic.md). Put \(k=12n\), \(f_V=\Delta^nZ_V\), and split the period matrix as

\[
\Omega=
\begin{pmatrix}
\tau&z_1&z_2\\
z_1&\tau_2&z_{23}\\
z_2&z_{23}&\tau_3
\end{pmatrix}.
\]

The cogenus-two Fourier–Jacobi expansion is

\[
F_{V,3}(\Omega)
=\sum_{M\ge0}\phi_M(\tau,z_1,z_2)
q_2^{m_2}q_3^{m_3}\exp(2\pi i r_{23}z_{23}),
\qquad
M=\begin{pmatrix}m_2&r_{23}/2\\r_{23}/2&m_3\end{pmatrix}.
\tag{9}
\]

Each \(\phi_M\) is a Jacobi form of weight \(12n\) and matrix index \(M\). This standard expansion, including its coefficient identification, is [Bruinier–Westerholt-Raum, arXiv:1409.4996v2, equations (0.1)–(0.3) and §1](https://arxiv.org/html/1409.4996v2).

Set

\[
\Psi_M=\frac{\phi_M}{\Delta(\tau)^n}
=\sum_{\substack{a\in\mathbb Z\\r\in\mathbb Z^2}}c_M(a,r)q^a
\exp\bigl(2\pi i(r_1z_1+r_2z_2)\bigr).
\tag{10}
\]

Here \(a\ge-n\). Thus \(\Psi_M\) has weight zero. Separating factorization of the actual normalized partition function gives

\[
\boxed{
\Psi_M(\tau,0,0)=A_MZ_V(\tau),
\qquad A_M=a_{F_{V,2}}(M).
}
\tag{11}
\]

This construction retains the original character, but multiplies it by an actual genus-two Fourier coefficient. Neither the integrality of \(A_M\) nor that of the Jacobi coefficients is supplied by analytic sewing.

### The precise dual Weil principal part

For \(M>0\), let \(K_M\) be the rank-two even lattice with Gram matrix \(2M\). Theta decomposition gives

\[
\phi_M=\sum_{\mu\in K_M^*/K_M}h_{M,\mu}\theta_{M,\mu},
\qquad
H_{M,\mu}=\Delta^{-n}h_{M,\mu}.
\tag{12}
\]

The vector \(H_M\) has weight \(-1\), the dual Weil representation of \(K_M\), and pole order at most \(n\). Its scalar theta pairing is exactly \(A_MZ_V\). For \(r\in\mathbb Z^2\), put

\[
Q_M(r)=\frac14r^{\mathsf T}M^{-1}r.
\]

The selected zero-\(q\) coefficient is

\[
\boxed{
c_M(0,r)
=[q^{-Q_M(r)}]H_{M,\bar r},
\qquad
\bar r\in\mathbb Z^2/(2M\mathbb Z^2).
}
\tag{13}
\]

For \(r\ne0\) this is strictly polar, and it vanishes unless \(Q_M(r)\le n\). These are selected principal coefficients corresponding to short vectors of the dual lattice, rather than every principal coefficient.

Writing \(\Delta^{-n}=q^{-n}\sum_{s\ge0}e_sq^s\), \(e_s\in\mathbb Z\), gives their exact expression in the original genus-three coefficients:

\[
\boxed{
c_M(0,r)=
\sum_{s=0}^{n}e_{n-s}
a_{F_{V,3}}\!\left(
\begin{pmatrix}s&r^{\mathsf T}/2\\r/2&M\end{pmatrix}
\right).
}
\tag{14}
\]

Only positive-semidefinite full matrices contribute. Formula (14) is finite and preserves all period-coordinate and Heisenberg-normalization corrections already present in \(F_{V,3}\).

For a nonzero rank-one matrix, write \(M=t vv^{\mathsf T}\), where \(t\in\mathbb Z_{>0}\) and \(v\in\mathbb Z^2\) is primitive. Positive semidefiniteness forces every nonzero Fourier charge to be \(r=\ell v\). The Jacobi function is then the pullback of a scalar-index-\(t\) form in the variable \(v_1z_1+v_2z_2\), and its theta coefficient has weight \(-1/2\). Thus the same selected-polar description holds on the rank-one quotient lattice. At \(M=0\), all charges vanish and the triangle moment receives no contribution.

### The content constraint

For a weight-zero lattice Jacobi form \(\Psi\) of index \(K\), specialization \(g=\Psi(\tau,0)\), and \(x,y\in K\), the same Jacobi anomaly computation as in (3) proves

\[
\boxed{
\sum_{\lambda\in K^*}
(\lambda,x)(\lambda,y)c(0,\lambda)
=\frac{(x,y)}{12}\operatorname{CT}(E_2g).
}
\tag{15}
\]

If all coefficients on the left with \(\lambda\ne0\) are integral, the symmetry \(\lambda\leftrightarrow-\lambda\) makes the left side an even integer. For \(N\mathbb Z=(K,K)\), it follows that

\[
\frac N{24}\operatorname{CT}(E_2g)\in\mathbb Z.
\tag{16}
\]

If the full strictly polar theta part is integral, the negative scalar coefficients are integral as well, allowing removal of \(E_2\) modulo 24. This is the arithmetic conclusion of [Borcherds, *Automorphic forms with singularities on Grassmannians*, corrected May 29, 1997, Theorem 11.2](https://math.berkeley.edu/~reb/papers/aut/aut.pdf).

For (12), the lattice content is

\[
N_M=\gcd(2m_2,r_{23},2m_3).
\]

Integral full principal part would imply \(A_M\in\mathbb Z\), because its coefficient \([q^{-n}]H_{M,0}\) is \(A_M\). The conclusion would then be

\[
24\mid N_MA_MD.
\tag{17}
\]

This is a conditional arithmetic statement about the actual VOA form, without replacing \(D\) by a tensor-stabilized dimension. It does not remove the unknown factor \(A_M\) or prove its principal-part premise.

For the off-diagonal pair of basis vectors of \(K_M\), (15) specializes without any arithmetic assumption to

\[
\boxed{
\mathfrak b_M:=\sum_{r\in\mathbb Z^2}r_1r_2c_M(0,r)
=\frac{r_{23}A_M\mathcal B_V}{12},
\qquad
\mathcal B_V=\operatorname{CT}(E_2Z_V).
}
\tag{18}
\]

The same identity holds for rank-one \(M\) by the scalar Jacobi formula. It identifies the precise selected principal-part moment entering the triangle.

## The complete triangle sum

For each \(M\), choose one element from every pair \(\{r,-r\}\) with \(r_1r_2\ne0\), and put

\[
L_M=\sum_{r\bmod\{\pm1\}}r_1r_2c_M(0,r).
\tag{19}
\]

This is a finite sum and \(\mathfrak b_M=2L_M\). Extracting the original triangle coefficient and pairing the indices \(r_{23}\) and \(-r_{23}\) gives

\[
\boxed{
\mathcal I_n(V)
=2n
\sum_{\substack{1\le m_2,m_3\le n\\0<r_{23}\le2\sqrt{m_2m_3}}}
e_{n-m_2}e_{n-m_3}\,r_{23}L_M.
}
\tag{20}
\]

The sum includes positive definite and rank-one matrices \(M\). This is exactly the selected Fourier moment from [genus-three-arithmetic.md](genus-three-arithmetic.md#finite-fourier-expression), rewritten entirely through bounded, strictly polar theta coefficients.

Substitution of (18), followed by the genus-two quadratic Jacobi moment, recovers

\[
\mathcal I_n(V)=\frac{n^2\mathcal B_V^3}{144}.
\tag{21}
\]

Equations (13), (14), and (20) identify a concrete finite principal-part functional. They do not prove its integrality.

### Why unscaled selected-polar integrality is still false

Suppose only that every coefficient \(c_M(0,r)\) used in (19)–(20) were integral. This is much less than full genus-three Fourier integrality: it involves just bounded matrix indices and charged zero-\(q\) Jacobi coefficients. Nevertheless, (20) would imply

\[
\mathcal I_n(V)\in2n\mathbb Z,
\qquad\text{equivalently}\qquad
\frac{n\mathcal B_V^3}{288}\in\mathbb Z.
\tag{22}
\]

The actual Gemünden–Keller central-charge-72 example already used in the [genus-three note](genus-three-arithmetic.md#why-full-fourier-integrality-is-false) has

\[
n=3,\qquad\mathcal B_V=-184,\qquad
\mathcal I_3(V)=-389344,
\qquad
\frac{\mathcal I_3(V)}6=-\frac{194672}{3}.
\tag{23}
\]

Thus at least one of these selected strictly polar coefficients is nonintegral for an actual eligible VOA. Passing from the full Fourier expansion to its relevant theta principal parts does not validate a universal unscaled integrality premise.

This conclusion does not exclude arithmetic cancellation in (20). It also does not contradict (2): that example admits an abstract integral index-three Jacobi refinement because its target congruence holds, even though the selected coefficients extracted from its actual genus-three form cannot all be integral.

## Boundary of an actual two-point construction

The analytic two-point route does have a conditional positive construction. Suppose \(u,v\in V_n\) are Virasoro-primary and their vacuum OPE coefficient is nonzero:

\[
Y(u,z)v=\kappa z^{-2n}\mathbf1+O(z^{-2n+1}),
\qquad\kappa\ne0.
\]

Let \(G_{u,v}(\tau,z)\) be their geometrically normalized torus two-point function, with the local coordinate convention for which this is the leading collision coefficient. Genus-one convergence, associativity, and modular covariance are supplied by [Huang, *Differential equations, duality and modular invariance*, arXiv:math/0303049](https://arxiv.org/abs/math/0303049). Holomorphy of the VOA and primary covariance give a scalar weight-\(2n\) function, with poles only at the elliptic lattice and of order at most \(2n\).

For the genus-one prime form \(E(\tau,z)\sim z\), its modular weight is \(-1\) and its Jacobi index is \(1/2\). Therefore

\[
\boxed{
\Phi_{u,v}(\tau,z)
=\kappa^{-1}E(\tau,z)^{2n}G_{u,v}(\tau,z)
\in J^!_{0,n}(\mathbb C),
\qquad
\Phi_{u,v}(\tau,0)=Z_V(\tau).
}
\tag{24}
\]

The even power removes the prime form's sign character. This construction uses the original VOA and has the correct index and unit specialization. Its stated primary-pair hypothesis is not known here for every critical grade, and no arithmetic statement follows from (24). Its charged coefficients contain normalized traces of mode products divided by \(\kappa\), rather than traces of finite-order operators or graded dimensions. Choosing \(\kappa=1\) over \(\mathbb C\) does not make those normalized contractions integral.

The full grade-\(n\) dual-basis contraction instead has leading collision coefficient \(D\). After the necessary descendant corrections, that channel still starts with \(D Z_V\); dividing by \(D\) reintroduces an uncontrolled arithmetic normalization. The factor \(D\) is present before any Jacobi theorem is applied.

For a pair of bare permutation twists of cycle length \(a\), the twist weight is

\[
h_a=n\left(a-\frac1a\right).
\tag{25}
\]

Prime-form collision removal naturally produces index \(h_a\). For a swap this is \(3n/2\). Trivial torus holonomy gives the separating collision \(Z_V^2\); connected unramified holonomy gives \(Z_V\) at an isogenous modulus, such as \(2\tau\), \(\tau/2\), or \((\tau+1)/2\). Thus the normalized twist vacuum does not immediately supply the same-\(\tau\), index-\(n\) refinement in (2). This is a property of the actual covering geometry, independently of Fourier integrality.

An integral linear combination of the nonzero-index Fourier–Jacobi coefficients in (9) also has no universal unit-specialization argument. For example, for a lattice VOA the actual genus-two form is a lattice theta series. Simultaneous negation of a nonzero lattice pair acts freely, so every \(A_M\) with \(M\ne0\) is even. Hence no integer linear combination of these specialization factors can equal one. This elementary test rules out that precise linear recipe; it does not rule out a normalized projection with a separate proof of its arithmetic.

## A surviving order-four construction

The order-four construction has a useful scalar channel even though its collision is disconnected. The following uses the type-zero cyclic orbifold block convention and prime-form framing derived in [the order-four holonomy calculation](twist-associative-order.md#order-four-holonomy-and-half-period-descent). Assume \(n\) is odd, and set

\[
h=\frac{15n}{4},\qquad \nu=2h=\frac{15n}{2}.
\]

The bare twist is the simple object \(A=(1,-n)\) of the pointed category \(D(C_4)\). In the flat holonomy basis, the corrected point-push actions can be written

\[
P f_{a,b}=i^{-na}f_{a,b+1},\qquad
Q f_{a,b}=i^{nb}f_{a+1,b},\qquad
PQ=(-1)^nQP.
\tag{26}
\]

After replacing the insertion separation by \(2z\), one needs invariance under \(P^2,Q^2\). On primitive holonomy sectors, meaning at least one of \(a,b\) is odd, every such invariant functional has alternating coefficients and zero augmentation. There is no scalar modular line on that primitive part. In particular, the tentative connected collision constants \(7D\) or \(3D\) do not survive this projection.

The surviving scalar line has \(a,b\) both even. Its normalization \(\frac12\sum_{a,b\text{ even}}f_{a,b}\) has collision character

\[
f_H(\tau)=\frac12\left(
Z_V(\tau)^4+Z_V(2\tau)^2+
Z_V(\tau/2)^2+Z_V((\tau+1)/2)^2
\right).
\tag{27}
\]

This is the actual holomorphic \(C_2\) permutation orbifold of the seed \(V^{\otimes2}\), of central charge \(96n\). Let \(C=\operatorname{CT}f_H\). Then

\[
C=\frac{\operatorname{CT}Z_V^4+3\operatorname{CT}Z_V^2}{2}
\equiv\frac{D^4+3D^2}{2}\pmod4,
\]

and therefore

\[
\boxed{4\mid C\quad\Longleftrightarrow\quad4\mid D.}
\tag{28}
\]

Thus disconnected collision does not erase the dyadic obstruction. The scalar half-period two-point refinement has index \(15n\) and specialization \(f_H\); if its nonzero-charge \(q^0\)-coefficients were integral, (3) would imply \(4\mid C\) and hence \(4\mid D\). The index is divisible by three, so this construction addresses the dyadic part only.

### One exact charged coefficient

Let \(U=(V^{\otimes4})^{C_4}\), write its simple modules as \(U_x\), and put

\[
H=\{(0,0),(0,2),(2,0),(2,2)\}.
\]

The normalized scalar line is the sum of four simple-module traces, \(\sum_{x\in H}\), with no additional factor \(1/2\) in that basis. Choose bare opposite twist vectors \(u\in A\), \(v\in A^*\), and their paired intertwining operators so that the vacuum OPE coefficient is one. In the radial convention with vacuum leading term \(q^{-4n}\), set

\[
T_x(w,s)=
\operatorname{Tr}_{U_x[w]}
\left(v_{h+s-1}u_{h-s-1}\right).
\tag{29}
\]

Here \(u_{h-s-1}\) maps outer conformal weight \(w\) to intermediate weight \(w+s\) in \(U_{x+A}\). The [propagating-module calculation](twist-associative-order.md#the-propagating-module-and-the-retained-ope-source) gives intermediate lowest weights

\[
h,\quad h+\tfrac12,\quad h+\tfrac12,\quad h
\]

for \(x=(0,0),(0,2),(2,0),(2,2)\), respectively. The two intermediate spaces at weight \(h\) are one-dimensional.

Write \(t=\exp(2\pi i\cdot2z)=\zeta^2\), and define

\[
\mathcal P(q,t)=
\prod_{a\ge1}
\left(\frac{(1-tq^a)(1-t^{-1}q^a)}{(1-q^a)^2}\right)^\nu
=\sum_{a\ge0}P_a(t)q^a.
\tag{30}
\]

The prime-form-corrected trace is obtained by multiplying its cylindrical spectral sum by \(t^{-h}(1-t)^\nu\mathcal P(q,t)\). The radial branch and overall constant are fixed by the uncharged vacuum coefficient one. Each \(P_a(t)\) is a finite Laurent polynomial supported in exponents between \(-a\) and \(a\), with

\[
[t^{-a}]P_a(t)=(-1)^a\binom{\nu}{a}.
\]

Let \(c_H(b,r)\) be the scalar refinement's Jacobi coefficients. In its \(q^0\)-term, the outer conformal weight is \(w=4n-a\). The intermediate lower bound \(s\ge h-w\), together with (30), gives charge \(r\ge-8n\). Jacobi inversion gives the opposite bound, so \(c_H(0,r)=0\) for \(|r|>8n\).

At the boundary charge \(-8n\), every inequality is an equality. Consequently, only the two intermediate bare ground lines contribute. Put

\[
S_w=
\sum_{x\in\{(0,0),(2,2)\}}
\operatorname{Tr}_{U_x[w]}
\left(v_{\nu-w-1}u_{w-1}\right).
\tag{31}
\]

Then the exact charged principal coefficient is

\[
\boxed{
c_H(0,-8n)=
\sum_{w=0}^{4n}
(-1)^{4n-w}\binom{15n/2}{4n-w}\,S_w.
}
\tag{32}
\]

The coefficient at \(+8n\) is the same. Its Jacobi discriminant is \(-64n^2\), so it lies strictly in the polar part needed by the index theorem. Formula (32) is finite, retains the actual intertwiner normalization, and has \(S_0=1\). In particular, \(S_{4n}\) occurs with coefficient one.

Each return operator in (31) has rank at most one, but it need not be idempotent. Its trace is the eigenvalue of the return through a twist ground line, rather than that line's dimension. Vacuum normalization fixes \(S_0\); it does not fix the other eigenvalues. In addition, the binomial coefficients in (32) have dyadic denominators because \(\nu\) is a half-integer. Thus this is not an integer-rank argument.

The retained source can already be seen in the untwisted \(x=(0,0)\) summand. The opposite-twist OPE state pairs with a seed tensor by lifting its four entries to \(1,i,-1,-i\) on the cover \(z=t^4\). For a cyclic orbit sum of three currents and one vacuum, the ground-line functional is

\[
\ell\!\left(\sum_{C_4}a\otimes b\otimes c\otimes\mathbf1\right)
=-\frac{i}{64}B(a,[b,c]).
\tag{33}
\]

The return \(S_3\) closes this functional with its opposite orientation using the original current Gram matrix. When \(V_1=0\), the analogous triple of weight-two primaries first appears in \(S_6\), with cyclic-orbit functional \(-2^{-14}B(a,b_1c)\). The covering-coordinate derivation and orientation convention are recorded in [the permutation calculation](twist-cubic-operation.md). These statements exhibit an actual seed OPE tensor; they do not assert that it is nonzero for every VOA.

More generally, these return coefficients belong to the four-order-four-twist sphere block. Its connected degree-four cover has genus three, since \(2g-2=-8+4\cdot3=4\). Hence (32) retains a genuine genus-three seed amplitude, even though its intermediate channel is only a one-dimensional twist ground space. In the flux-two sector, the initial \(q^{-n}\)-coefficient already contains a genus-two seed vacuum block; at \(q^0\), its two propagated seed grades sum to \(2n\).

The first odd-charge coefficient has an equally explicit formula. Only \(x=(0,2),(2,0)\) contribute, because their intermediate weights lie in \(h+\frac12+\mathbb Z\). Their lowest intermediate spaces are copies of the original \(V_2\). Define

\[
R_w=
\sum_{x\in\{(0,2),(2,0)\}}
\operatorname{Tr}_{U_x[w]}
\left(v_{\nu-w-1/2}u_{w-3/2}\right).
\tag{34}
\]

The same lowest-charge extraction gives

\[
\boxed{
c_H(0,-8n+1)=
\sum_{w=0}^{4n}
(-1)^{4n-w}\binom{15n/2}{4n-w}\,R_w.
}
\tag{35}
\]

These returns have rank at most \(\dim V_2\), but retain the original \(V_2\) coevaluation. In particular, when \(V_1=0\), the map from two outer weight-two seed entries to this intermediate \(V_2\) already contains the cubic \(B(a,b_1c)\) in \(R_4\). Thus the odd-charge sector also retains actual OPE data; passing from (32) to the parity-sensitive sector does not turn the contraction into a rank.

For a concrete normalization, let \(a,b,c\) be weight-two seed primaries and use the charge-two orbit vector

\[
F_-(a,b)=\sum_{j=0}^3(-1)^jg^j
(a\otimes b\otimes\mathbf1\otimes\mathbf1).
\]

The canonical twisted-module cover formula at adjacent roots \(1,i\) gives the matrix element \(-i\,B(c,a_1b)/128\). Converting to the skew-creation operator \(u\) with the branch \(Y_g(b,e^{\pi i}z)\) multiplies it by \(i\) at outer weight four. Hence the corresponding component of \(u_{5/2}:U_{(0,2)}[4]\to V_2\) is

\[
\boxed{
B\!\left(c,u_{5/2}F_-(a,b)\right)
=\frac1{128}B(c,a_1b).
}
\tag{36}
\]

Here the intermediate twisted space is identified with the original seed \(V_2\); the opposite map and its original Gram pairing are retained in (34). There is no translation-descendant correction to (36), since the selected output lies only half a grade above the twisted vacuum. The full coordinate derivation is [the first odd charged coefficient](twist-cubic-operation.md#the-first-odd-charged-coefficient). This gives a specific actual OPE coefficient still present in the odd charged principal part, with its branch and normalization stated.

The new finite arithmetic task is therefore concrete: prove the appropriate cancellation in (32), (35), and the other charged \(q^0\)-coefficients, for the actual opposite-twist OPE return. Neither finite-dimensionality nor the categorical scalar projection proves it.

## A complementary order-three construction

The symmetric order-three triple gives a positive complex construction for the ternary part. Put \(W=V^{\otimes3}\). Its type-zero cyclic orbifold category has labels \((a,j)\in(\mathbb Z/3)^2\) and quadratic form \(q(a,j)=aj/3\). The bare twist has

\[
A=(1,-n),\qquad A^2=(2,n),\qquad A^3=0,
\qquad h=\frac{8n}{3}.
\]

Take three copies of the bare \(A\)-state at \(z,-z,0\). For its ordered torus block \(F_x\), define

\[
\Phi_x(\tau,z)=E(\tau,2z)^hE(\tau,z)^{2h}F_x(\tau;z,-z,0),
\tag{37}
\]

with the constant phase fixed consistently with the original product of the three pairwise prime forms. The correction has weight \(-3h=-8n\) and index \(3h=8n\). It cancels the pairwise and simultaneous collision singularities.

The two moving insertions have the same simple-current charge and opposite displacements. In the ordered trace convention, their bare point-push factors multiply to

\[
\theta_A^{-1}B(A,x)\,
\theta_A B(A,x-A)^{-1}
=B(A,A)=\theta_A^{-1}.
\tag{38}
\]

Here \(\theta_A^3=1\). Compatible continuation of the prime-form correction contributes \(\theta_A\), so the corrected translation is exactly the identity. Modular \(S\)-covariance gives the other elliptic translation, with only the usual index-\(8n\) exponential. The remaining finite modular action is the ordinary type-zero action

\[
S:Z_{a,b}\longmapsto Z_{b,-a},\qquad
T:Z_{a,b}\longmapsto Z_{a,a+b}.
\]

Consequently, both the trivial-holonomy row and the sum over the primitive holonomy orbit give scalar, weight-zero, index-\(8n\) weakly holomorphic Jacobi functions. This scalarization uses actual permutation blocks; it does not invoke an internal current of \(V\).

### The collision and its normalization

Riemann–Hurwitz gives genus four for the branched torus cover. The simultaneous collision produces an equianharmonic genus-one tail, attached at three unramified nodes to the main cover. The [permutation-cover correspondence](https://arxiv.org/abs/2111.04662) identifies its vacuum contribution with

\[
\kappa_V=C_n a,\qquad a=P_V(0),
\tag{39}
\]

where \(C_n\) is a nonzero universal coordinate and anomaly factor in a fixed complex normalization. Its arithmetic value has not been computed here.

The electric Lagrangian row, equivalently trivial flat holonomy, has the exact collision specialization

\[
\boxed{\Phi_{\mathrm e}(\tau,0)=\kappa_V Z_V(\tau)^3.}
\tag{40}
\]

For comparison, the primitive flat row \(\frac12\sum_{(a,b)\ne(0,0)}\Phi_{a,b}\) specializes to

\[
\kappa_V\left(
Z_V(3\tau)+\sum_{b=0}^2Z_V((\tau+b)/3)
\right),
\tag{41}
\]

whose constant coefficient is \(4\kappa_VD\). The connected channel therefore has an isogenous character sum rather than the original character at the same modulus.

After a complex rescaling by \(C_n^{-1}\), (40) becomes \(aZ_V^3\). If this normalized electric Jacobi form had an integral selected polar slice, (3) would give

\[
12\mid8n a^4
\quad\Longleftrightarrow\quad
3\mid na
\quad\Longleftrightarrow\quad
3\mid nD.
\tag{42}
\]

Only 3-integrality is needed for the corresponding local implication. Equivalently, one could retain \(C_n\) and prove that it is a 3-adic unit in an arithmetic model while proving 3-integrality of the selected coefficients. Neither premise is established here.

Opposite-pair normalization does not fix this cubic normalization. Rescaling the bare \(A\)-state by \(s\) and its opposite by \(s^{-1}\) preserves their two-point pairing but sends \(\kappa_V\) to \(s^3\kappa_V\). A complex choice setting \(C_n=1\) supplies no integral structure. The charged polar coefficients also retain a genus-four seed amplitude; they are not automatically graded dimensions.

The useful outcome is an actual complex index-\(8n\) construction whose electric collision detects precisely the ternary obstruction via \(a^4\). The next arithmetic work is to fix its cubic normalization and prove the required selected 3-integrality.

## Remaining arithmetic question

The Jacobi route now has four concrete interfaces:

* A rank-one refinement with index \(n\), specialization \(Z_V\), and integral nonzero-charge \(q^0\)-coefficients proves the target directly by (3). Abstract existence is already equivalent to the target by (1), so a proof requires an additional construction from actual VOA structure.
* The actual genus-three form canonically supplies rank-one and rank-two dual Weil forms whose selected principal parts give exactly (20). The needed statement is integrality of the combined \(2n\)-scaled sum. Unscaled coefficientwise integrality, even on this finite selected polar slice, is false by (23).
* The surviving order-four scalar channel has the actual collision character (27), which retains the dyadic defect by (28). Its charged boundary coefficient is the explicit finite return (32), with the original seed OPE tensor visible in (33). Selected polar integrality for this different Jacobi refinement remains an additional arithmetic assertion.
* The symmetric order-three triple has an actual scalar complex refinement of index \(8n\). Its electric collision is \(C_nP_V(0)Z_V^3\), so a controlled cubic normalization and selected 3-integrality would give the ternary target by (42).

The explicit rational refinement (7) shows where a universal purely modular construction fails: all negative powers of \(q\) may already be integral, while the two \(q^0\) charged coefficients retain the full fraction \(nP_V(0)/12\). Neither the theta decomposition nor Borcherds's content theorem supplies the missing arithmetic on those coefficients.
