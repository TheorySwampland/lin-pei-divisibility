# A finite mode operation for the selected twist coefficient

The selected eight-twist coefficient from [the cover derivation](cover-descent.md) has a finite operator realization with two complete corrected critical trace states and one denominator-free oscillator insertion. The central insertion is the energy of the odd Heisenberg modes. Its integer spectrum gives an exact source for the level-two correction, but it does not cancel the two original critical coevaluations. A genuine symmetric-group polarization of this source supplies integer contact identities; those identities retain the missing divisor.

These are author derivations. The universal Lin–Pei proposition remains unresolved. The accompanying [twisted-fusion normalization](twist-associative-order.md) supplies an actual magnetic \(S_3\) action and fixes the reciprocal scale of opposite same-charge intertwiners; neither that finite group action nor the operation below is asserted to make the selected scalar integral.

## Exact selected scalar

Let \(V\) be a target VOA with \(c=24n\), and write

\[
D=\dim V_n,\qquad
S=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},\qquad
S_{\mathrm{even}}=\sum_{r=1}^{\lfloor n/2\rfloor}
\sigma_1(r)\dim V_{n-2r}.
\tag{1}
\]

Put

\[
\beta=D-24S,\qquad
E=D+24S-48S_{\mathrm{even}}.
\tag{2}
\]

The complete actual trace state and its Hodge correction are

\[
\tau_n=\frac D{12}\omega,\qquad
\widehat\tau_n=\tau_n-2S\omega=\frac\beta{12}\omega.
\tag{3}
\]

The [triangle comparison](triangle-sewing.md) retains the complete expression for \(\tau_n\) in three pieces of actual data: the original grade-\(n\) coevaluation, divided \(L_1\) operators, and VOA products. In particular no uncorrected leading Casimir is substituted for \(\tau_n\).

The cover result defines the actual finite branch functional

\[
\mathcal K_n
=\frac n8\operatorname{CT}
\frac{q_3^{-1/2}U(q_3)^{-1}(A_3-A_4)}
{\Delta(\tau_1)^n\Delta(\tau_2)^n\Delta(\tau_3)^n},
\qquad
U(q)=\sum_{r\geq0}\sigma_1(2r+1)q^r.
\tag{4}
\]

Here \(A_3,A_4\) are the two specified quartic coefficients of the canonically normalized genus-three form on the local hyperelliptic branches. Their raw twist-block realization must retain the period-coordinate and determinant-line conversion recorded in that note. The proven comparison is

\[
\boxed{\mathcal K_n=-\frac{n^2\beta^2E}{144}.}
\tag{5}
\]

Its integrality is equivalent to \(12\mid nD\). This section uses (4)–(5) with that exact normalization; it does not claim that a raw coefficient of eight bare twist fields is already \(A_e\).

## The odd oscillator insertion

Use the same auxiliary finite superspace as in the triangle comparison. Let \(\mathcal F\) be the rank-one Heisenberg Fock representation with

\[
[a_r,a_s]=r\delta_{r+s,0},\qquad
N=\sum_{r\geq1}a_{-r}a_r.
\]

Let \(U_0\) have one odd generator \(\psi_r\) of weight \(r\) for each \(r\geq1\), and set

\[
\mathcal M_n=(V\otimes\mathcal F\otimes\Lambda U_0)_n.
\tag{6}
\]

Every space in (6) is finite-dimensional. In the creation-monomial and exterior basis, both the total oscillator energy \(N\) and the odd-mode energy

\[
\boxed{O=\sum_{\substack{r\geq1\\r\ \mathrm{odd}}}a_{-r}a_r}
\tag{7}
\]

have nonnegative integer eigenvalues. The sums act finitely on every homogeneous vector.

Write \(P(q)=\prod_{r\geq1}(1-q^r)^{-1}\). The exterior supercharacter is \(P(q)^{-1}\), so the oscillator factors cancel in the superdimension. The occupation-number trace gives

\[
\frac{\operatorname{Tr}_{\mathcal F}(Oq^N)}{P(q)}
=\sum_{r\ \mathrm{odd}}\frac{rq^r}{1-q^r}
=\sum_{s\geq1}\sigma_1(s)q^s
-2\sum_{s\geq1}\sigma_1(s)q^{2s}.
\tag{8}
\]

For the last identity, the even divisors of an integer contribute twice the divisor sum of half that integer. Extracting weight \(n\) after tensoring by \(V\) proves

\[
\boxed{
\operatorname{sdim}\mathcal M_n=D,\qquad
\operatorname{str}_{\mathcal M_n}N=S,\qquad
\operatorname{str}_{\mathcal M_n}O=S-2S_{\mathrm{even}}.}
\tag{9}
\]

Thus the two commuting integer-spectrum endomorphisms

\[
\boxed{A=I-24N,\qquad B=I+24O}
\tag{10}
\]

satisfy

\[
\boxed{\operatorname{str}A=\beta,\qquad\operatorname{str}B=E.}
\tag{11}
\]

No inverse state pairing occurs in (7)–(11). This realizes the level-two factor in (5) on actual finite energy spaces built functorially from the original graded VOA and a Heisenberg representation. It is not a claim that \(\mathcal M_n\) itself is a VOA or a module over a holomorphic extension.

## Two complete critical states and an integral central trace

Let \(N_\Lambda\) be the exterior weight operator. The total grading operator on (6) is

\[
L_0^V+N+N_\Lambda=nI_{\mathcal M_n}.
\tag{12}
\]

Define the following linear assignment on the conformal line:

\[
\rho_n(t\omega)=t(L_0^V+N+N_\Lambda)=tnI.
\tag{13}
\]

Only the conformal line is used. This assignment records total energy; it is not asserted to preserve the Griess product or to extend to all vertex products on \(V_2\). Its generator \(\omega\) acts by an integer-spectrum operator. Apply it to the actual corrected state in (3):

\[
\widehat K_n=\rho_n(\widehat\tau_n)
=\frac{n\beta}{12}I_{\mathcal M_n}.
\tag{14}
\]

Equations (5), (11), and (14) give the exact finite source

\[
\boxed{
\mathcal K_n
=-\operatorname{str}_{\mathcal M_n}
\bigl(\widehat K_n^2 B\bigr).}
\tag{15}
\]

Each of the two copies of \(\widehat K_n\) contains one complete original critical trace state, including its descendant corrections and subtraction \(-2S\omega\). The central factor \(B\) and the final supertrace introduce no new inverse-Gram denominator. Formula (15) therefore makes the same two-return arithmetic cost visible at the selected hyperelliptic coefficient, rather than demanding coefficientwise integrality of the genus-three form.

The qualification in (14) is essential. The state \(\widehat\tau_n\) is an actual rational multiple of \(\omega\), but it is not known to act integrally on the specified lattice. Integer energy in (12) does not make its scalar multiple integral. Formula (15) preserves that issue exactly. In particular \(\widehat K_n^2B\) is not represented as an element of a finite group, and no cyclotomic-integrality theorem is applied to it.

## A genuine symmetric-group polarization

One can nevertheless impose honest finite-group trace identities on the integer operators (10). This supplies a useful exact distinction between the integral contact identities and the rational normalization in (5).

For an even endomorphism \(T\) of a finite superspace \(M\), graded permutation of tensor factors satisfies

\[
\operatorname{str}_{M^{\otimes r}}
\bigl(T^{\otimes r}\pi\bigr)
=\prod_{c\ \mathrm{a\ cycle\ of}\ \pi}
\operatorname{str}_M(T^{|c|}).
\tag{16}
\]

The formula follows by tracing in a homogeneous basis: the cycle forces one basis label around that cycle, and its Koszul sign combines with the tensor supertrace to leave one copy of the original parity sign. The transposition and three-cycle in (16) are genuine finite-order operators, independent of \(T\).

Take \(M=\mathcal M_n\) and \(T(t)=A+tB\). These commute and are diagonal with integral eigenvalues in the occupation basis. Let

\[
a_2=\operatorname{str}A^2,\qquad
a_B=\operatorname{str}(AB),\qquad
a_{2B}=\operatorname{str}(A^2B).
\]

All three are integers. The coefficient of \(t\) in the supertrace of \(T(t)^{\otimes3}\) on the super symmetric or exterior cube is an integer, denoted \(P_+\) or \(P_-\). This is coefficientwise integrality: the basis consists of symmetric and exterior monomials in an integral eigenbasis, so the induced eigenvalues are polynomials in \(\mathbb Z[t]\). Using the three conjugacy classes of \(S_3\) in (16) gives

\[
\boxed{
P_\pm
=\frac12\left(
\beta^2E
+2a_{2B}
\vphantom{\frac11}\pm(a_2E+2\beta a_B)
\right)\in\mathbb Z.}
\tag{17}
\]

Indeed the identity trace contributes the coefficient \(3\beta^2E\), a transposition contributes \(a_2E+2\beta a_B\), and a three-cycle contributes \(3a_{2B}\). The factor \(3\) in this polarization cancels the factor \(3\) in \(|S_3|\). Consequently the genuine symmetric-group identity does not add a new factor of three to \(\beta^2E\).

Equation (17) also shows exactly what happens at two. It asserts only the parity identity

\[
\beta^2E\equiv a_2E\pmod2,
\tag{18}
\]

because the other terms in the numerator are even. This already follows from \(a_2\equiv\beta\pmod2\) for integral eigenvalues and from \(\beta^2\equiv\beta\pmod2\). It is not the required divisibility by sixteen of \(n^2\beta^2E\).

For example, on the unresolved odd-\(n\) branch with \(D\equiv2\pmod4\), equation (2) gives

\[
v_2(\beta)=v_2(E)=1,
\qquad
v_2(n^2\beta^2E)=3.
\tag{19}
\]

All the integer identities (9)–(18) still make sense and hold, while (5) would have a half-integral value. This is a conditional analysis of the unresolved arithmetic branch, not the construction of a VOA on that branch. It proves that these finite-group identities by themselves do not rule the branch out.

## The odd-mode Ward identity retains its source

The exterior cancellation in (6) is a Koszul complex, not a disappearance of the insertion. Write \(x_r=a_{-r}\), and define

\[
d=\sum_{r\geq1}x_r\partial_{\psi_r},\qquad
h_{\mathrm{odd}}=\sum_{r\ \mathrm{odd}}\psi_r a_r,
\qquad
O_\Lambda=\sum_{r\ \mathrm{odd}}r\psi_r\partial_{\psi_r}.
\]

At each finite grade,

\[
\boxed{dh_{\mathrm{odd}}+h_{\mathrm{odd}}d=O+O_\Lambda.}
\tag{20}
\]

Taking the supertrace proves \(\operatorname{str}O=-\operatorname{str}O_\Lambda\). It does not set either trace to zero. In fact

\[
[O,d]=\sum_{r\ \mathrm{odd}}r x_r\partial_{\psi_r}\ne0,
\tag{21}
\]

so the odd-mode energy is not itself a chain map. The physical VOA degree is retained throughout, and the auxiliary complex has vacuum cohomology, but this does not turn \(B\) into an insertion whose trace can be replaced by its action on cohomology.

## What the actual twisted symmetry supplies

The separate [twisted-fusion note](twist-associative-order.md) constructs an actual involution of the magnetic \(C_3\) permutation orbifold exchanging its two charged sectors. On their critical degree it gives \(D\) copies of the standard \(S_3\) representation. The transported opposite pairing is symmetric, so that representation itself does not impose evenness on \(D\).

Its stronger normalization result is useful for a future calculation: after fixing the actual inverter and opposite-charge products, the reciprocal rescaling of the two same-charge intertwiner lines is reduced to roots of unity. Thus one cannot move an arbitrary denominator from one actual same-charge OPE tensor to the other while keeping all those markings fixed. The residual arithmetic is the finite coefficient tensor in that fixed normalization and its original inverse-Gram contraction.

The available result is therefore a complete finite source (15), a denominator-free central oscillator operation (7), and integer symmetric-group contact identities (17). A proof of the conjecture still needs an additional identity involving the actual corrected trace-state insertions, or an arithmetic descent theorem for the full selected eight-twist coefficient (4). Neither an unmarked fusion category nor the finite-group trace identities above supply that missing assertion.

## A surviving order-four scalar line

The final calculation in [the twisted-fusion note](twist-associative-order.md) examines a different actual operation: two order-four permutation twists and the pullback of their elliptic separation by \(z\mapsto2z\). It retains the prime-form framing, which is essential because a bare Heisenberg commutator would give the wrong modular-stability test. For odd \(n\), the surviving scalar line is supported on even-even cyclic holonomies. Its collision is the actual \(C_2\) orbifold of \((V\otimes V)^{\otimes2}\) under the interchange of the two blocks, rather than a linear Hecke trace of \(Z_V\).

That nonlinear collision still retains the desired dyadic information. Put \(f=Z_V\), and write its normalized character as

\[
f_H(\tau)=\frac12\left(
f(\tau)^4+f(2\tau)^2+f(\tau/2)^2+f((\tau+1)/2)^2
\right).
\tag{22}
\]

If \(C=\operatorname{CT}f_H\), then

\[
C=\frac{\operatorname{CT}f^4+3\operatorname{CT}f^2}{2}.
\tag{23}
\]

The inherited constant-term congruence for integer polynomials in \(j\), applied modulo eight, gives

\[
\boxed{
C\equiv\frac{D^4+3D^2}{2}\pmod4,
\qquad
4\mid C\ \Longleftrightarrow\ 4\mid D.}
\tag{24}
\]

Indeed the right side is \(2\pmod4\) for \(D\) odd or \(D\equiv2\pmod4\), and is zero when \(4\mid D\). Thus an index-\(15n\), weight-zero scalar Jacobi refinement with collision (22) and the required integral charged coefficient would force \(4\mid D\) for odd \(n\), by the Jacobi divisibility criterion. The scalar-line calculation and the exact collision formula establish a potentially useful candidate for that refinement; they do not establish its charged Fourier integrality. The missing normalization and coefficient comparison must remain part of any subsequent proof.

## The first surviving product tensor

The [selected Jacobi extraction](jacobi-extraction.md) now keeps the full paired-intertwiner trace for this candidate. Put \(h=15n/4\), \(\nu=2h=15n/2\), and let \(u,v\) be its two opposite bare twist ground states, with their opposite product normalized to give the vacuum coefficient one. The twist gap makes the selected coefficients vanish for \(|r|>8n\). In the fixed radial and prime-form convention, the boundary coefficient is the finite sum

\[
c(0,-8n)=\sum_{w=0}^{4n}
(-1)^{4n-w}\binom{\nu}{4n-w}\,S_w,
\tag{25}
\]

\[
S_w=\sum_{x\in\{(0,0),(2,2)\}}
\operatorname{Tr}_{(M_x)_w}
\left(v_{2h-w-1}u_{w-1}\right).
\tag{26}
\]

Only the primitive twisted ground spaces occur between the two maps in (26). The source spaces, their original forms, and the half-integral binomial coefficients remain. In particular the surviving source is not a finite-order operator trace. Formula (25) and the vanishing statement are established in the Jacobi extraction; the following calculation identifies a specific genuine product tensor inside (26).

Let \(g=(1234)\), let \(\sigma_g\) be the canonical vacuum ground state in the \(g\)-twisted \(V^{\otimes4}\)-module, and normalize its dual ground state by pairing one. For an invariant state \(b\in(V^{\otimes4})^{\langle g\rangle}\), write

\[
\ell_g(b)=
\langle\sigma_g^*,o_g(b)\sigma_g\rangle.
\tag{27}
\]

This is a matrix element of the actual twisted module action. A reciprocal rescaling of the two ground states cancels in (27).

For three seed Virasoro primaries \(a,b,c\) of the same integral weight \(d>0\), put

\[
\mathfrak s(a,b,c)
=\sum_{j=0}^3g^j(a\otimes b\otimes c\otimes\mathbf1).
\tag{28}
\]

Define their physical sphere three-point coefficient \(C_d(a,b,c)\) by

\[
\langle Y(a,t_1)Y(b,t_2)Y(c,t_3)\rangle
=\frac{C_d(a,b,c)}
{(t_1-t_2)^d(t_1-t_3)^d(t_2-t_3)^d}.
\tag{29}
\]

The doublet of opposite twist vacua has covering map \(z=t^4\). The first three sheets above \(z=1\) are \(1,i,-1\). A primary of weight \(d\) acquires \((dt/dz)^d=(t/4)^d\). Therefore its single-placement contribution is

\[
\frac{(1\cdot i\cdot(-1))^d}{4^{3d}}
\frac{C_d(a,b,c)}
{(1-i)^d(1-(-1))^d(i-(-1))^d}
=(-i)^d2^{-8d}C_d(a,b,c).
\tag{30}
\]

Rotating all four sheets leaves the primary coordinate factors and sphere denominator invariant together. Hence the actual invariant-state matrix element is

\[
\boxed{
\ell_g(\mathfrak s(a,b,c))
=(-i)^d2^{2-8d}C_d(a,b,c).}
\tag{31}
\]

This uses the actual coordinate transformation in the permutation-twisted construction, not a change of normalization of a one-dimensional fusion space. It is the primary-state specialization of [Barron–Dong–Mason's permutation-twisted vertex operators](https://arxiv.org/abs/math/9803118); the block-cover interpretation is also included in [Gui, §§2.2 and 2.3](https://arxiv.org/html/2111.04662v3). The calculation (30) records the phase explicitly, so changing the orientation cannot silently change the coefficient.

For currents \(a,b,c\in V_1\), write \(\kappa(a,b)\mathbf1=a_1b\). The ordinary current OPE gives

\[
C_1(a,b,c)=\kappa([a,b],c),
\qquad
\boxed{\ell_g(\mathfrak s(a,b,c))
=-\frac{i}{64}\kappa([a,b],c).}
\tag{32}
\]

Thus a genuine Lie bracket tensor enters already at source weight three when that tensor is nonzero. The opposite orientation replaces \(-i\) by \(+i\). In (26), the outgoing map has its fixed opposite-intertwiner adjunction phase; it is not replaced by a guessed positive norm. The block with tensor weight distribution \((1,1,1,0)\) has original pairing

\[
B_{V^{\otimes4}}(\mathfrak s(a,b,c),\mathfrak s(a',b',c'))
=4B_V(a,a')B_V(b,b')B_V(c,c').
\tag{33}
\]

Its return therefore contracts the two actual functionals through this Gram matrix. The inverse pairing in (33) and the fixed phases remain part of the selected coefficient; the nonzero scalar in (32) is not an integrality theorem.

If \(V_1=0\), the corresponding first possible triple of nonvacuum weight-two primaries occurs at source weight six. For \(a,b,c\in\mathcal P_2\),

\[
C_2(a,b,c)=B_V(a,b_1c),
\qquad
\boxed{\ell_g(\mathfrak s(a,b,c))
=-2^{-14}B_V(a,b_1c).}
\tag{34}
\]

The primary condition removes all Schwarzian and lower-state terms from this particular matrix element. It does not remove them from the complete sum (25). If the indicated primary space or trilinear tensor vanishes, this contribution is absent; no claim of a nonzero tensor in every VOA is made.

Equations (32) and (34) identify the first possible genuine three-point product tensor in these two general branches. Its contraction is additional information beyond the character, the twisted fusion dimensions, and the bare-swap four-point positivity theorem. The charge-gap vanishing is proved, while integrality of the first surviving boundary coefficient (25), including these complete returns, is still an open arithmetic step.

### The first odd charged coefficient

The odd charged coefficient is more directly relevant to the missing dyadic bit. The Jacobi extraction gives

\[
c(0,-8n+1)=\sum_{w=0}^{4n}
(-1)^{4n-w}\binom\nu{4n-w}R_w,
\tag{35}
\]

\[
R_w=\sum_{x\in\{(0,2),(2,0)\}}
\operatorname{Tr}_{(M_x)_w}
\left(v_{\nu-w-1/2}u_{w-3/2}\right).
\tag{36}
\]

The intermediate space is the original seed \(V_2\), at twisted energy \(h+1/2\). Its full original pairing is retained. Suppose \(V_1=0\), and take \(a,b,c\in\mathcal P_2\). Define the electric \(-1\) state

\[
\mathfrak s_-(a,b)
=\sum_{j=0}^3(-1)^j g^j(a\otimes b\otimes\mathbf1\otimes\mathbf1).
\tag{37}
\]

Using the canonical Barron–Dong–Mason vector-space identification of the twisted module with the seed, pair the output with \(c\) using the seed form. The two insertion points on the cover are \(t_1=1,t_2=i\), and \(c\) is at infinity. Thus the single-placement matrix element from the seed vacuum to \(c\) is

\[
\frac{(t_1t_2)^2}{4^4(t_1-t_2)^2}
B_V(c,a_1b)
=-\frac{i}{512}B_V(c,a_1b).
\tag{38}
\]

Rotation of both sheets by \(i\) changes this matrix element by \(-1\); the character signs in (37) therefore add all four contributions. The actual twisted-module coefficient is

\[
\boxed{
B_V\!\left(c,
\left.Y_g(\mathfrak s_-(a,b),z)\mathbf1\right|_{V_2}
\right)
=-\frac{i}{128}z^{-7/2}B_V(c,a_1b).}
\tag{39}
\]

For the opposite-sheet state \(\sum_j(-1)^jg^j(a\otimes\mathbf1\otimes b\otimes\mathbf1)\), the coefficient in (39) is instead \(1/256\). These are statements in the canonical twisted-module coordinates. They do not identify a separately chosen perfect form on the intermediate space with its actual opposite-sector pairing.

For comparison with a skew-creation intertwiner, use the explicit branch

\[
\mathcal Y(u,z)b=e^{zL_{-1}^{\mathrm{tw}}}
Y_g(b,e^{\pi i}z)u.
\tag{40}
\]

At output energy \(h+1/2\), the exponential in (40) contributes only its constant term: every positive power raises twisted energy by an integer, while the full twisted module has lowest energy \(h\). The exponent \(-w+1/2\) contributes \(i(-1)^w\) under the chosen branch. At \(w=4\), the adjacent-sheet coefficient of the skew-creation map is therefore \(1/128\) times \(B_V(c,a_1b)\), and the opposite-sheet coefficient is \(i/256\). Changing the branch or the opposite-sector marking must change the paired return in (36) coherently; no phase is discarded when taking that return.

When \(V_1=0\), source weights below four contain at most one nonvacuum seed factor. Their maps to seed \(V_2\) use two-point pairings and Virasoro coordinate changes. Weight four first permits two weight-two factors, and (39) exposes their genuine Griess product. If the primary trilinear form is nonzero, \(R_4\) therefore contains this product tensor and its original inverse pairing. The coefficient multiplying \(R_4\) in (35) is nonzero for odd \(n\). Contributions at larger \(w\) can contain descendants of the same tensor, so a cancellation in the complete sum (35) remains possible; no such cancellation or integrality has been proved here.

The result of the selected-coefficient test is consequently precise: the twist gap proves the outer charged coefficients vanish, and the first remaining odd charged source is a finite, normalized OPE return. Even in the current-free case it reaches the actual Griess multiplication at source weight four. Finite holonomy and fusion data alone do not evaluate that return.
