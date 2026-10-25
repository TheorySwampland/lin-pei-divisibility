# Tate deck cyclic lift

The prime-torsion Tate differential from the preceding batch has an actual normalized negative cyclic lift with an explicit deck homotopy. The construction uses only one-variable and two-variable bar primitives and the integral cyclic shuffle product. Its nodal specialization is homotopic to the previously constructed strict branch-kernel cycle. The moving conformal coefficient also lifts in the original scalar mixed complex at even dyadic weights. At residue characteristic three, its varying residue gives a concrete obstruction unless a coefficient connection is changed or supplied.

The subsequent [prime-power theta lift](tate-prime-power-cyclic-lift.md) extends the constant-coefficient construction to every prime power and matches the earlier quarter-order node by an explicit elliptic correction. The [native connection calculation](native-mark-connection.md) gives the exact single-coefficient moving-residue obstruction and the horizontal paired alternative. These results supersede the outstanding scalar quarter-lift question, while leaving native attachment and arithmetic cancellation open.

## Scope and convention

The [entry](../ENTRY.md) was reread in full. Fix a residue prime \(p\), put \(k=R/pR\), and let \(M_0\) be a constant \(k\)-module. The coefficient ring \(k\) need not be a field. All differentials in the Tate calculation are relative to \(R[[Q]]\), or its indicated torsion reduction: \(Q\) is fixed, while the marked parameter \(t\) varies.

Write \(C^-(A)\) for the normalized negative cyclic complex of a commutative algebra over the stated base, with

\[
D=b+uB,\qquad |u|=-2.
\tag{1}
\]

The universal chain construction is first made over \(k\), then extended coefficientwise in \(Q\). Constant-module coefficients are inserted componentwise after the universal choices. This does not interchange an arbitrary tensor product with an infinite completion.

The actual Tate functions used below are the theta ratio \(G\), normalized to specialize to \((z-t)/(z-1)\), and the integral Tate zeta function \(Z\). Their deck identities are

\[
\boxed{T(G)=tG,\qquad T(Z)=Z-1,\qquad T(t)=t.}
\tag{2}
\]

The universal algebra

\[
\mathcal U=k[t,t^{-1},(t-1)^{-1},G,G^{-1},Z]
\tag{3}
\]

has the actual algebra automorphism (2). Sending its generators to the corresponding theta functions gives an equivariant algebra map on the deck-cover function diagram wherever those functions and their permitted marked poles are defined. Every chain and homotopy below therefore evaluates functorially in that diagram. No identification of this scalar deck diagram with native chiral sewing is assumed.

## The integral product and two small primitives

Normalized negative cyclic chains have a natural product

\[
x\star y=\mu_*\bigl(\operatorname{sh}(x,y)
+u\operatorname{sh}'(x,y)\bigr),
\tag{4}
\]

where \(\mu:A\otimes A\to A\) is multiplication. The first map is the signed shuffle; the second is the cyclic shuffle with its degree sign. These are finite signed sums in each component, defined over any commutative base ring. They satisfy

\[
D(x\star y)=Dx\star y+(-1)^{|x|}x\star Dy,
\qquad 1\star y=y,
\tag{5}
\]

and are natural for algebra maps. No strict associativity is needed below. The normalized length-two coextension and the corrected cyclic-shuffle convention are given in [Bauval, §I.1 and §I.5](https://arxiv.org/pdf/1611.08437). In her notation the cyclic shuffle on degrees \(a,b\) is \((-1)^a\) times the signed cyclic shuffles of the two lists with their leading entries included. Thus (4) uses neither averaging nor factorial division.

For a unit \(a\), use the integral odd Chern cycle

\[
\chi(a)=\sum_{j\ge0}(-1)^j j!u^j
\bigl(a^{-1}|a|a^{-1}|a|\cdots|a^{-1}|a\bigr).
\tag{6}
\]

The bar in the \(j\)-th term has degree \(2j+1\). Its differential vanishes by the previously checked identities \(Bc_{2j-1}=jbc_{2j+1}\). Over \(k\), the terms with \(j\ge p\) vanish; formula (6) can therefore be used as a finite cycle there.

First work in \(k[Z]\). Choose a negative cyclic degree-zero lift

\[
F=Z^p-1+uF_2+u^2F_4+\cdots.
\tag{7}
\]

This is an actual bar lift. One can start with

\[
F_2=H_p(Z)=\sum_{i=1}^{p-1}Z^{p-1-i}|Z|Z^i,
\qquad bF_2=-B(Z^p-1),
\tag{8}
\]

then fill recursively. The remaining obstructions vanish because the one-coordinate diagonal Koszul calculation gives \(HH_j(k[Z]/k)=0\) for \(j\ge2\).

Let \(\tau(Z)=Z-1\). The cycle \(\tau F-F+1\) has zero degree-zero component, since \((Z-1)^p=Z^p-1\). The same one-variable calculation supplies an actual degree-one primitive

\[
\boxed{DH=\tau F-F+1,\qquad H=uH_3+u^2H_5+\cdots.}
\tag{9}
\]

Indeed, its first equation is filled in \(HH_2\), and every subsequent equation in a higher even Hochschild group, all zero. The choices are made successively and hence are compatible under every finite \(u\)-truncation.

Second, in \(k[t,t^{-1},G,G^{-1}]\), the cycle

\[
\chi(tG)-\chi(t)-\chi(G)
\]

has the explicit leading primitive

\[
A_2=-(tG)^{-1}|t|G,
\qquad
bA_2=(tG)^{-1}|tG-t^{-1}|t-G^{-1}|G.
\tag{10}
\]

After this equation, every remaining obstruction lies in \(HH_{2j+1}\), \(j\ge1\), which vanishes for the two-coordinate Laurent algebra. Thus there is an actual completed degree-two chain

\[
\boxed{DA=\chi(tG)-\chi(t)-\chi(G),\qquad
A=A_2+uA_4+u^2A_6+\cdots.}
\tag{11}
\]

The primitive can be chosen to vanish under \(G\mapsto1\) in every component. That evaluation has a mixed-complex section, its relative kernel has zero Hochschild homology in degrees at least three, and both the target cycle and the displayed \(A_2\) vanish under the evaluation. Make every later boundary choice inside that kernel.

Equations (9) and (11) are recursive normalized-bar constructions. Neither requires a characteristic-zero de Rham comparison.

At the two relevant primes, the Frobenius part is even more explicit:

\[
\begin{array}{c|c}
p&F_2\\ \hline
2&1|Z|Z\\
3&Z|Z|Z+1|Z|Z^2.
\end{array}
\tag{11a}
\]

In both cases

\[
\boxed{F=Z^p-1+uF_2,\qquad DF=0,\qquad \tau F-F=-1.}
\tag{11b}
\]

For \(p=2\), \(BF_2=0\) because its leading unit becomes a barred unit in every Connes summand. For \(p=3\), the first term contributes \(3(1|Z|Z|Z)\), and the second contributes zero. Translation fixes the displayed \(F_2\) modulo \(p\): in the cubic case the difference is \(-3(1|Z|Z)\). Thus one may take \(H=0\) in (9) at both primes, with no higher Frobenius or translation filler.

## A complete deck homotopy

In the normalized bar complex of (3), define

\[
\boxed{
X=\chi(G)+F\star\chi(t),\qquad
J=A+H\star\chi(t).
}
\tag{12}
\]

The degrees are \(|X|=1\), \(|J|=2\). Product compatibility gives \(DX=0\). Naturality, strict unitality, and (9)–(11) give the exact calculation

\[
\begin{aligned}
(T-1)X
&=\chi(tG)-\chi(G)+(\tau F-F)\star\chi(t)\\
&=DA+\chi(t)+(DH-1)\star\chi(t)\\
&=D\bigl(A+H\star\chi(t)\bigr).
\end{aligned}
\tag{13}
\]

Thus the deck compatibility has been lifted from differential forms to actual normalized negative cyclic chains.

With the explicit choices (11a), the deck homotopy at \(p=2,3\) is simply \(J=A\).

For precision, use the explicit homotopy-fixed-point complex for the infinite cyclic deck group:

\[
E_k=C^-_k(\mathcal U)\oplus C^-_{k+1}(\mathcal U),
\qquad
\partial(x,j)=\bigl(Dx,(T-1)x-Dj\bigr).
\tag{14}
\]

Then

\[
\boxed{(X,J)\in Z_1(E).}
\tag{15}
\]

For \(r>0\), the chain \(J_r=\sum_{i=0}^{r-1}T^iJ\) satisfies \(DJ_r=(T^r-1)X\) and \(J_{r+s}=J_r+T^rJ_s\); negative powers are treated by the same identity. The deck group is infinite cyclic, so no unprovided finite-order relation is being imposed.

The leading Hochschild component of \(X\) is

\[
G^{-1}|G+\frac{Z^p-1}{t}|t,
\tag{16}
\]

whose differential form is exactly

\[
\alpha=d\log G+(Z^p-1)d\log t.
\tag{17}
\]

Equivariant evaluation of (12) in the actual theta-cover function diagram carries (15) to a normalized scalar deck cycle there. This advances the previous differential-only construction. It does not prove that the deck homotopy-fixed-point model computes the required native integral chiral object.

## Nodal comparison and retained residue

At \(Q=0\), let

\[
g=\frac{z-t}{z-1},\qquad e=\frac{g-1}{t-1},\qquad
G=g,\qquad Z=1-e.
\tag{18}
\]

The leading component of the evaluated cycle \(X_0\) is

\[
g^{-1}|g-\frac{e^p}{t}|t.
\tag{19}
\]

At \(p=2,3\), the finite Frobenius cycle (11a) has the exact values \(F(0)=-1\), \(F(1)=0\) in normalized bars. The two branches of (18) give \((G,Z)=(t,0)\) and \((1,1)\). Consequently the full cycle \(X_0\), including every higher component, restricts respectively to \(\chi(t)-\chi(t)=0\) and \(\chi(1)=0\). It already lies in the strict two-branch kernel.

The deck action takes the branch values \((1,1)\) to \((t,0)\). With the relative choice \(A(t,1)=0\) above, its homotopy \(J=A\) also evaluates to zero on that branch. Thus the deck-to-node gluing relation is compatible with these strict branch normalizations; no extra unspecified scalar period is inserted at that comparison.

Equation (19) is the exact leading chain used in the [torsion node lift](torsion-cyclic-node-lift.md), so the present \(X_0\) can be used as that note's choice. If \(X_K\) denotes an already chosen strict branch-kernel lift, the difference \(X_0-X_K\) is a negative cyclic degree-one cycle with zero leading component. The two-coordinate Koszul calculation also fills their difference:

\[
\boxed{X_0-X_K=DV,\qquad V=uV_4+u^2V_6+\cdots.}
\tag{20}
\]

Indeed, \(V\) can be chosen in the strict branch kernel, whose Hochschild homology vanishes in degrees at least three. This gives a comparison with the existing strict branch cycle, rather than merely another class with the same residue. The nodal relation (18) is used for this specialization; it is not declared invariant under the cover's deck automorphism as a relation on the whole normalization.

The leading residue at the auxiliary marked divisor is one. The correction in (17) is a multiple of \(dt\), so it has no vertical logarithmic residue. The normalized residue cochain therefore gives

\[
\rho(X)=1,\qquad \rho(X_0)=\rho(X_K)=1.
\tag{21}
\]

After coefficientwise tensoring the universal construction with \(v\in M_0\), the value is \(v\). All displayed primitives and comparisons can be chosen once over \(k\), giving coefficient-natural linear maps. A linking functional can be applied when its previously established domain and normalization permit it. The cycle retains the period; it does not annihilate it.

## The obstruction for a moving coefficient

Keep the ordinary scalar mixed complex and its constant coefficient connection. Suppose a desired leading class has vertical residue \(f(t,Q)v\), where \(v\in M_0\) is constant. Any negative cyclic lift has closed leading differential form. Taking the residue of that closedness equation gives the necessary condition

\[
\boxed{(\partial_t f)v=0.}
\tag{22}
\]

For the proposed leading form \(f\alpha\), the actual first Connes obstruction is

\[
d(f\alpha)=(df)\wedge\alpha,
\tag{23}
\]

whose logarithmic residue is \((df)v\). Higher bar components cannot remove a nonzero class (23). A rational \(dt\)-correction with the same prescribed residue cannot remove it either: the residue of an exact derivative in the vertical variable is zero.

When (22) holds on the universal coefficient quotient being used, it is also sufficient for this scalar construction. In the one-variable base algebra for \(t\), choose a normalized negative cyclic degree-zero cycle \(L_f\) with leading component \(f\). The first obstruction is \(df=0\); all subsequent odd Hochschild obstructions vanish in degrees at least three. Since \(T\) fixes the base algebra, \(L_f\) is deck invariant. Therefore

\[
\boxed{
X_f=L_f\star X,\qquad J_f=L_f\star J,
\qquad DX_f=0,\quad(T-1)X_f=DJ_f.
}
\tag{24}
\]

Its leading form is \(f\alpha\) and its residue is \(fv\). For a formal \(Q\)-series with \(Q\) fixed by the differential, choose the one-variable lifts of its coefficients once and assemble them coefficientwise. This supplies compatible finite sewing truncations without an unsupported inverse-limit choice.

## The selected even dyadic coefficient passes this test

For the actual selected endpoint, set \(f=f_{2,n+1}(t,Q)\). Its [established expansion](moving-mark-transgression.md), with \(m=n+1\), is

\[
\begin{aligned}
f_{2,m}(t,Q)
={}&A_m(Q)+(-1)^{m-1}\frac{t^{m-1}}{(t-1)^{m+1}}\\
&+\sum_{r\ge1}\frac{Q^r}{1-Q^r}
\left(\binom{r+1}{m}t^r-\binom{1-r}{m}t^{-r}\right).
\end{aligned}
\tag{25}
\]

If \(p=2\) and \(n\) is even, then \(m\) is odd and

\[
\boxed{\partial_t f_{2,n+1}(t,Q)\in2S[[Q]].}
\tag{26}
\]

For the nodal term this follows from

\[
\frac{\partial_t f(t,0)}{f(t,0)}
=-\frac{2t+n}{t(t-1)}.
\tag{27}
\]

For the positive-sewing terms, differentiating introduces \(r\). If \(r\) is even, the coefficient is even. If \(r\) is odd, both upper binomial indices \(r+1\) and \(1-r\) are even and the lower index \(m\) is odd, so both binomial coefficients are even. The assertion for negative upper indices follows equally from \((1+x)^{2a}=(1+x^2)^a\) modulo two.

Consequently (24) applies to the actual moving state

\[
v_n=f_{2,n+1}(t,Q)v_0
\]

whenever \(2v_0=0\) and \(n\) is even. This includes the critical even dyadic coefficient regime, with its existing conformal-label and lattice premises retained. The normalized pairing with \(h_t=f^{-1}h_0\) then has the same scalar value as the constant pairing with \(v_0\), provided that linking functional exists on the stated coefficient domain.

At \(p=3\), the numerator \(2t+n\) in (27) has a unit leading coefficient. It cannot annihilate a nonzero constant three-torsion coefficient after localization at \(t\) and \(t-1\). Thus the nodal term already violates (22) for nonzero \(v_0\). At \(p=2\) with \(n\) odd, the same numerator is a unit modulo two, again giving an obstruction. These statements concern the ordinary scalar coefficient connection; they do not exclude a specified coefficient-valued connection in a larger model.

## An explicit gauge model for the coefficient connection

For completeness, a unit \(f\in S[[Q]]^\times\) gives an exact alternative if the coefficient connection is allowed to change. On unnormalized bars let \(M_f\) multiply the leading entry by \(f\). It commutes with every Hochschild face and ordinary degeneracy. Conjugate the cyclic rotation by \(M_f\); explicitly,

\[
r_f(a_0,\ldots,a_j)
=(f a_j,f^{-1}a_0,a_1,\ldots,a_{j-1})\quad(j\ge1),
\qquad r_{f,0}=\operatorname{id}.
\tag{28}
\]

This is an actual cyclic module, isomorphic to the original by \(M_f\), with the same normalized Hochschild differential. Its normalized Connes operator is

\[
\boxed{B_f=M_fBM_f^{-1},\qquad D_f=b+uB_f.}
\tag{29}
\]

Since the deck action fixes \(f\), the pair \((M_fX,M_fJ)\) is a cycle in the corresponding deck homotopy-fixed-point complex. On Hochschild differential forms, (29) induces the flat connection

\[
\boxed{\nabla_f\beta=f\,d(f^{-1}\beta)
=d\beta-d\log f\wedge\beta.}
\tag{30}
\]

It makes \(fv_0\) horizontal. The dual pairing is transformed by \(f^{-1}\), matching the already specified inverse-factor normalization. This construction preserves normalized unit degeneracies and introduces no arithmetic denominator, since \(f\) is an established geometric unit.

Equations (28)–(30) specify a genuine gauge-equivalent scalar cyclic model. They do not identify its connection with the given native current or sewing connection. In the even dyadic situation, (24) already works in the original scalar model and does not need this change. In the obstructed varying-residue situation, identifying the physical coefficient comparison with (29), or supplying another actual compensating connection, is a remaining requirement.

The new actual data are the deck cycle (15), its nodal comparison (20), and the selected even-dyadic moving-coefficient lift (24)–(26). The retained residue is explicit throughout. The construction allows higher marked poles, fixes \(Q\), and concerns a specified scalar cover diagram; logarithmic-pole restrictions, variation of \(Q\), and the native chiral identification are not inferred.

## Prime-power continuation

The [universal deck obstruction](prime-power-deck-obstruction.md) proves that the same free three-variable scalar model cannot carry a prime-power unit logarithmic residue of order greater than one. It allows arbitrary scalar bar corrections and all differential components, so it is stronger than the earlier zeta-only ansatz obstruction. This does not exclude a lift using relations in the actual theta-function algebra or a different native coefficient connection.
