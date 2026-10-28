# Finite node sewing and the twisted trace

The canonical tensor in \(S_m\otimes S_m^*\) gives an integral sewing tensor through every finite \(q\)-order, without a perfect invariant pairing or an integral strong vacuum-transition identity. The two node branches satisfy explicit residue relations with nonnegative powers of \(q\). They define an integral current quotient whose generic fiber is the canonical genus-one coinvariant source. The ordinary sewing trace gives an explicit free rank-one quotient while retaining its torsion kernel. A weighted cyclic-bar complex of the actual mode category also admits an integral trace evaluator and an absolute-energy connection.

This constructs a local node source and its ordinary trace normalization. The trace-state insertion has a nonzero Ward coboundary; converting its functional to a physical state still retains the marked discriminant. The construction does not identify the ordinary bar complex with derived chiral homology or prove the required quadratic vanishing.

## Integral module dual

Let \(S=\bigoplus_{m\ge0}S_m\) be the full-coordinate conformal DVR seed from [integral-coordinate-action.md](integral-coordinate-action.md), with \(S_0=R\mathbf1\). Put
\[
S^\vee=\bigoplus_{m\ge0}S_m^*,
\qquad S_m^*=\operatorname{Hom}_R(S_m,R).
\]
This is the ordinary module dual. It is defined independently of the integral invariant form, which need not be perfect.

For a homogeneous state \(a\in S_h\), the contragredient mode formula is
\[
\left\langle a_k^\vee f,v\right\rangle
=(-1)^h\sum_{j\ge0}
\left\langle f,(L_1^{[j]}a)_{2h-k-j-2}v\right\rangle.
\tag{1}
\]
Every term is integral, and the sum is finite. This is the integral Möbius construction in [Griffin, arXiv:2609.38376v1, §3.1](https://arxiv.org/html/2609.38376v1). The positive divided operators, rather than termwise factorial division, are used in (1).

For every \(m\), let
\[
c_m=\sum_i e_{m,i}\otimes e_m^i\in S_m\otimes_R S_m^*
\tag{2}
\]
be the canonical coevaluation. It is independent of a basis. Define
\[
R_N=R[q]/(q^{N+1}),\qquad
\Delta_N(q)=\sum_{m=0}^N q^m c_m.
\tag{3}
\]
This is an actual integral tensor. Its ordinary evaluation is
\[
\operatorname{ev}(\Delta_N(q))
=\sum_{m=0}^N(\operatorname{rank}S_m)q^m\in R_N.
\tag{4}
\]
No invariant-form dual state is required to define (2)–(4). If one identifies \(S^\vee_K\) with \(V_K\) using the invariant form, the second factor becomes \(S^\#\), not necessarily \(S\).

## Literal branch transport at a node

Take the formal plumbing equation
\[
xy=q.
\tag{5}
\]
The relative dualizing differential has branch descriptions
\[
\frac{dx}{x}=-\frac{dy}{y}.
\tag{6}
\]
For the inversion \(x\mapsto q/x\), the centered coordinate at \(x\) is
\[
f_x(t)=\frac{q}{x+t}-\frac qx
=-\frac q{x^2}\frac{t}{1+t/x}.
\]
Its state transport has the explicit expression
\[
\Theta_{q,x}
=q^{L_0}e^{xL_1}(-x^{-2})^{L_0}.
\]
For \(a\in S_h\),
\[
\boxed{
\Theta_{q,x}a
=(-1)^h\sum_{j\ge0}
q^{h-j}x^{j-2h}L_1^{[j]}a.
}
\tag{7}
\]
All powers of \(q\) are nonnegative because \(L_1^{[j]}a=0\) for \(j>h\). Thus the formula extends integrally to the node, although the linear coefficient \(-q/x^2\) is not a unit at \(q=0\). No assertion that this noninvertible specialization is an element of \(\operatorname{Aut}\mathcal O(R_N)\) is needed. The map is Möbius, so there is no Schwarzian correction.

Here is a concrete family of matched node sections. For \(i,j\ge0\), their two state components are
\[
\left(
q^j a\,x^{h+i-j},
\quad
q^i(-1)^h\sum_{k\ge0}
L_1^{[k]}a\,y^{h-k+j-i}
\right).
\tag{8}
\]
These are the paired smoothing sections appearing in [Griffin, §6.2.3](https://arxiv.org/html/2609.38376v1). Formula (8) can also be obtained directly by multiplying a matched state frame by the monomial \(x^iy^j\) and applying (7).

Taking residues after multiplication by (6), the first branch acts by
\[
q^jT,\qquad T=a_{h+i-j-1},
\qquad \deg T=j-i.
\]
The second branch acts by minus \(q^iT^{\mathsf t}\) on the ordinary dual, with its opposite-coordinate action supplied by (1). Hence the literal paired residue operator is
\[
q^j(T\otimes1)-q^i(1\otimes T^{\mathsf t}).
\tag{9}
\]
Here \(T^{\mathsf t}\) is the ordinary transpose between the corresponding finite graded pieces. The descendant sum in (8) is exactly what identifies it with the opposite-branch module action.

These paired sections generate the local node current module after multiplication by the dualizing differential. Global currents are obtained by the Čech matching construction below, rather than by treating independent branch residues as global sections.

## The integral sewing identity and the finite cutoff

Let \(T\) be any actual homogeneous mode word of degree \(d\), so \(T:S_m\to S_{m+d}\). Write
\[
d_+=\max(d,0),\qquad d_-=\max(-d,0).
\]
The canonical tensor identity between successive grades is
\[
(T\otimes1)c_m=(1\otimes T^{\mathsf t})c_{m+d}.
\tag{10}
\]
Consequently
\[
\boxed{
q^{d_+}(T\otimes1)\Delta_N(q)
=q^{d_-}(1\otimes T^{\mathsf t})\Delta_N(q)
\pmod{q^{N+1}}.
}
\tag{11}
\]
When \(d\ge0\), the omitted upper-tail term has exponent \(m+d>N\); when \(d<0\), the analogous term has exponent \(m>N\). Thus (11) is exact at the finite cutoff. It is not an identity obtained by ignoring boundary grades.

Taking \(d=j-i\), equation (11) proves that every residue operator (9) kills the sewing tensor. The common extra factor is \(q^{\min(i,j)}\). This is an integral local sewing relation on the fixed plumbing model.

The relations also close under commutators. If
\[
D_T=q^{d_+}(T\otimes1)-q^{d_-}(1\otimes T^{\mathsf t}),
\]
and \(U\) has degree \(e\), then
\[
[D_T,D_U]
=q^{\,d_++e_+-(d+e)_+}D_{[T,U]}.
\tag{12}
\]
The exponent is nonnegative. Transposition reverses composition, supplying the minus sign on the second branch. Thus the paired residue actions form an integral Lie action and \(\Delta_N\) is an invariant tensor for it.

## Coordinate transport within a retained window

All centered branch-coordinate substitutions use the integral Hasse coefficients and full state action already constructed for \(S\). On a finite energy window \(F_HS\), the matrices \(U(f)\), their inverses, and their ordinary dual frame matrices are integral. Their centered-coordinate composition obeys the actual Čech cocycle identity. Transporting the states, functionals, and residue relations together therefore preserves (10)–(11) in these finite windows.

There are two qualifications. An arbitrary branch jet can mix the grades inside \(F_HS\), so the transported expression need not remain diagonal as in (3). Also, the ordinary inverse-transpose action on the completed or finite-window dual is not an assertion that the invariant dual lattice \(S^\#\) is stable under the same positive-coordinate representation as \(S\). The opposite-mode formula (1) and the dual frame transport are kept distinct.

No ordinary or Hasse derivative in the smoothing parameter is inferred from the branch-coordinate action. The parameter \(q\) remains the specified parameter in (5).

## An actual integral current quotient

The local-sheaf comparison can be made before invoking any smoothing theorem. [Damiolini–Gibney–Krashen, arXiv:2307.03767v2, §4.4, equations (9) and (12)](https://arxiv.org/html/2307.03767v2#S4.SS4) describes the full characteristic-zero current sheaf at the node as the free module with weight-\(h\) frames
\[
a\,x^{h-1}(d/dx)^{h-1}.
\]
Its branch residue expansions are exactly \(q^jJ_{i-j}(a)\) and \(q^i\theta(J_{i-j}(a))\). The explicit opposite-coordinate formula in their equation (5) agrees with (8), including its descendant signs. Thus the paired-frame module here is an integral model of that canonical generic current sheaf, not merely a submodule selected for convenience.

More explicitly, set
\[
\mathcal O_{\mathrm{nd},N}
=R[[x,y]][q]/(xy-q,q^{N+1}).
\]
On the node patch take the \(\mathcal O_{\mathrm{nd},N}\)-span of
\[
E_a=
\left(a x^h,\;
(-1)^h\sum_{k\ge0}L_1^{[k]}a\,y^{h-k}\right),
\qquad a\in S_h,
\tag{C1}
\]
and then multiply by \(dx/x=-dy/y\). Each finite weight filtration is finite free on this patch. On its two punctured overlaps, (7) identifies it with the ordinary smooth current sheaf supplied by the full coordinate action. These are isomorphisms there because \(x\), respectively \(y\), is invertible. They therefore glue the current sheaf on the fixed formal plumbing family.

The free frames and their overlap matrices are already defined on the corresponding étale algebraic node chart \(R_N[x,y]/(xy-q)\), before completion. Thus one can perform finite-filtration descent on the finite-jet curve itself; the completed formula is a description of that descent, not a requirement to commute scalar localization with an infinite formal-power-series product.

Let \(\mathscr C_N\) be the one-node formal plumbing of \(\mathbb P^1\) at \(0,\infty\), with one retained smooth marking \(p\) and its coordinate; at the nodal fiber put \(p=1\). Write \(U_N=\mathscr C_N\setminus p\), which is affine. Define \(\mathscr W_N\) by the smooth current bundle and the node module (C1). Its sections are literal Čech-compatible pairs: a section on the smooth complement and a node section must have equal expansions on both punctured overlaps.

Keep the full integral translation relation sheaf. In a smooth coordinate its residue relations include
\[
(T^{[r]}a)\otimes f(z)\,dz
-(-1)^r a\otimes \partial_z^{[r]}f(z)\,dz,
\qquad r\ge1,
\tag{C2}
\]
where \(\partial^{[r]}\) is a Hasse derivative. The residue of (C2) acts as zero by divided translation and integral integration by parts. The coordinate-compatible relation sheaf is generated using the full Hasse stratification, not by dividing an ordinary connection equation by \(r!\).

Let \(\mathscr L_N\) be the quotient current sheaf by these full translation relations, and let
\[
\mathfrak g_N=\Gamma(U_N,\mathscr L_N).
\]
Its action at \(p\) is given by actual Laurent residues. Define the ordinary integral coinvariant quotient
\[
\boxed{
M_N=
(S\otimes_RR_N)\big/
\operatorname{span}_{R_N}\{\rho_p(\xi)v:
\xi\in\mathfrak g_N,\;v\in S\otimes_RR_N\}.
}
\tag{C3}
\]
No saturation or removal of torsion is part of this definition.

The sewn functional is
\[
F_N(v)=\sum_{m=0}^Nq^m\operatorname{Tr}_{S_m}o(v),
\qquad v\in S,
\tag{C4}
\]
extended \(R_N\)-linearly. It is integral and annihilates every relation in (C3). To see this, use the rational-normalization matrix coefficient
\[
\Lambda(v;u,f)=\langle f,Y(v,1)u\rangle
\]
with \(u\in S_m\), \(f\in S_m^*\). The Jacobi identity and contragredient formula give the sphere residue identity at \(p,0,\infty\), over \(R\). After summing against \(\Delta_N\), the two node residues cancel by (9)–(11). The remaining residue is \(F_N(\rho_p(\xi)v)\), hence zero. At a fixed \(q\)-order, finite state weight, and pole bound, truncation leaves only finitely many effective mode terms, so no analytic convergence or inversion of a residue characteristic is used.

Flat localization \(R\to K\) commutes with sections of the descended quasi-coherent sheaves on the affine \(U_N\), their filtered colimits, and the quotient relation spans. Affineness also lets every global quotient-current class be represented by a global raw current section for the residue argument. Over \(K\), the full Hasse relation sheaf equals the usual connection relation sheaf, because all factorials are invertible. The local description above is the canonical generic node current sheaf. Therefore \(M_N\otimes_RK\) is the ordinary characteristic-zero coinvariant module for this family. This is an identification of the **ordinary current quotient**, not of a derived chiral complex.

For the rational holomorphic generic VOA, characteristic-zero factorization and smoothing give a free rank-one module over \(K[q]/(q^{N+1})\): the nodal normalization has only the vacuum simple-module channel. These theorems are used only after localization. Integral strong transition identities are not assumed.

Put \(P_N(q)=F_N(\mathbf1)=\sum_{m=0}^N(\dim V_m)q^m\). Its constant coefficient is one, so it is a unit in \(R_N\). Hence
\[
\pi_N=P_N(q)^{-1}F_N:M_N\longrightarrow R_N,
\qquad \pi_N([\mathbf1])=1.
\tag{C5}
\]
The vacuum gives an explicit splitting, and generic rank one makes its kernel \(R\)-torsion:
\[
\boxed{
M_N=R_N[\mathbf1]\oplus T_N,
\qquad T_N=\operatorname{Tor}_R(M_N).
}
\tag{C6}
\]
The torsion module \(T_N\) is retained; no finiteness or uniform annihilator is asserted for it. This proves a free integral quotient for this ordinary genus-one trace normalization. It does not make an invariant-form insertion integral or give an integral sewing isomorphism for arbitrary coefficient modules.

## A weighted cyclic-bar complex of the actual mode category

Use the integral algebraic mode category whose objects are nonnegative energy grades and whose morphisms are the full bimodules \(A_{r,s}(S)\). Composition is actual mode composition through the indicated grade. Its physical functor is
\[
A_{r,s}(S)\longrightarrow\operatorname{Hom}_R(S_s,S_r).
\tag{13}
\]
The kernel of this functor is not discarded. In particular, torsion in the mode quotients remains in the source.

For a cyclic path with vertices \(\boldsymbol m=(m_0,\ldots,m_r)\), put
\[
M(\boldsymbol m)=\max_i m_i,
\]
and let \(B(\boldsymbol m)\) be the tensor over \(R\) of its cyclically composable mode morphisms. Define the finite-\(q\) chain module
\[
\mathcal B_r^{\le N}
=
\bigoplus_{\substack{m_0,\ldots,m_r\ge0\\M(\boldsymbol m)\le N}}
B(\boldsymbol m)\otimes_R
R[q]/(q^{N+1-M(\boldsymbol m)}).
\tag{14}
\]
A generator is understood to have absolute filtration weight \(q^{M(\boldsymbol m)}\). The coefficient \(q\)-torsion in (14) is retained.

Let \(d_i\) be the usual cyclic-bar face that composes two adjacent morphisms and deletes their common vertex. Give that face the coefficient
\[
q^{M(\boldsymbol m)-M(d_i\boldsymbol m)}.
\]
Then
\[
d=\sum_i(-1)^i
q^{M(\boldsymbol m)-M(d_i\boldsymbol m)}d_i.
\tag{15}
\]
This is well defined on the truncated coefficient modules: multiplying a source by \(q^{N+1-M(\boldsymbol m)}\) produces exactly \(q^{N+1-M(d_i\boldsymbol m)}\) on the face. Moreover \(d^2=0\). For each pair of faces, the exponents telescope to the initial maximum minus the final maximum, so the ordinary cyclic-bar cancellation remains valid.

For two actual morphisms \(X:S_s\to S_r\) and \(Y:S_r\to S_s\), the physical image of (15) is
\[
\boxed{
d(X\otimes Y)
=q^{M-r}XY-q^{M-s}YX,
\qquad M=\max(r,s).
}
\tag{16}
\]
Thus the twist records the change in absolute grade of the cut.

The source (14) has finitely many grade labels at each chain degree, but the full integral mode quotients are not claimed finite over \(R\). Its physical matrix image is finite over \(R\) at each chain degree. Selected finite lists of paths give finite presentations of the relations used here.

The construction is an actual relative cyclic-bar complex. If an absolute derived tensor product is required over a nonflat mode algebra, semifree resolutions as in [derived-node-bar.md](derived-node-bar.md) must be retained. No identification with derived chiral homology is asserted.

## Integral twisted trace evaluator

For \(a\in A_{m,m}(S)\), define
\[
\operatorname{tr}_N([a]_m)
=q^m\operatorname{Tr}_{S_m}\rho(a)\in R_N.
\tag{17}
\]
The notation \([a]_m\) is a normalized zero-chain in (14); its \(q^m\) weight is already included in (17). Therefore the sewing tensor (3) uses ordinary evaluation, while the unweighted normalized zero-chain uses (17). The two descriptions must not be combined by inserting \(q^m\) twice.

Rectangular trace cyclicity gives
\[
\operatorname{tr}_N d(X\otimes Y)
=q^M\bigl(\operatorname{Tr}_{S_r}(XY)
-\operatorname{Tr}_{S_s}(YX)\bigr)=0.
\tag{18}
\]
Together with zero maps in positive degrees, this is a chain map
\[
\operatorname{tr}_N:\mathcal B_\bullet^{\le N}\longrightarrow R_N[0].
\tag{19}
\]
It is defined on the original mode source, not only after taking its matrix image.

Let \(1_m\in A_{m,m}(S)\) be its ordinary higher-Zhu identity. The zero-cycle
\[
\gamma_N=\sum_{m=0}^N[1_m]_m
\]
has physical tensor realization (3), and
\[
\operatorname{tr}_N(\gamma_N)
=\sum_{m=0}^N(\dim V_m)q^m.
\tag{20}
\]
This uses ordinary higher-Zhu identities, not a factorization of each identity through the original integral vacuum transition module. It therefore requires no perfect invariant pairing.

For a fixed degree-zero word \(W=T_\ell\cdots T_1\), the coefficient through \(q^N\) is
\[
\sum_{m=0}^Nq^m\operatorname{Tr}_{S_m}(W|_{S_m}).
\tag{21}
\]
Every coefficient is integral when the word uses integral states. Each coefficient is computed before truncating the intermediate energy spaces.

## Absolute energy is not the net degree of a loop

If \(T_j\) has degree \(d_j\), the intermediate energy of a word starting at \(m\) is
\[
m,\quad m+d_1,\quad m+d_1+d_2,\quad\ldots.
\]
A closed word has \(\sum_jd_j=0\), but its trace in (21) still has weight \(q^m\). To compute it through \(q^N\), one may need grades up to
\[
N+\max\bigl(0,d_1,d_1+d_2,\ldots\bigr).
\tag{22}
\]
Thus one must not project each mode separately to \(F_NS\) before multiplying. For example, \(L_2L_{-2}\mathbf1=12n\,\mathbf1\) has a nonzero vacuum return even when the initial \(q\)-cutoff is \(N=0\).

In (14), a cyclic path whose maximum grade exceeds \(N\) supplies no nonzero **weighted cut-changing relation** through \(q^N\). Its composed operator at a lower starting grade may nevertheless contribute to (21). This is consistent: (16) permits moving the cut only after the displayed power of \(q\) has been included.

There is also an actual absolute-energy chain operator. On a path summand with maximum \(M\), put
\[
\mathcal E=q\partial_q+M.
\tag{23}
\]
Equation (15) gives \(\mathcal E d=d\mathcal E\), since differentiating its face coefficient contributes \(M-M_{\mathrm{face}}\). On zero-chains,
\[
\operatorname{tr}_N\mathcal E
=q\partial_q\,\operatorname{tr}_N.
\tag{24}
\]
Hence \(\mathcal E[1_n]_n=n[1_n]_n\). This supplies the absolute energy that a net-degree commutator misses. It does not make \(\mathcal E\) null-homotopic: its ordinary character trace is generally nonzero.

## The first inserted Ward obstruction

Let \(B_m\) be an actual degree-preserving insertion on each retained \(S_m\), initially assumed integral, and define
\[
\operatorname{tr}_N^B([X]_m)
=q^m\operatorname{Tr}_{S_m}(B_mX).
\]
For (16),
\[
\boxed{
\operatorname{tr}_N^B d(X\otimes Y)
=q^M\operatorname{Tr}_{S_s}
\bigl(Y(B_rX-XB_s)\bigr).
}
\tag{25}
\]
Thus an insertion is not automatically a twisted trace cocycle. Its coboundary is the full Ward commutator, with no discarded return.

For the conformal insertion \(B_m=L_0|_{S_m}=mI\),
\[
\operatorname{tr}_N^{L_0}d(X\otimes Y)
=(r-s)q^M\operatorname{Tr}_{S_s}(YX).
\tag{26}
\]
This is the same energy difference compensated by differentiating the \(q\)-weight in (23)–(24). Keeping only the insertion and dropping that contact would change the node normalization.

There is a separate arithmetic obstruction when the complete trace functional is converted to a state. At the critical grade,
\[
a\longmapsto\operatorname{Tr}_{S_n}o(a)
\]
is an integral element of \(S_2^*\), but its invariant-form representative is
\[
\tau_n=\frac{\dim V_n}{12}\omega\in S_2^\#.
\tag{27}
\]
Its residual class is exactly \(t_n\). The integral module-dual tensor (3) therefore does not establish \(\tau_n\in S_2\), nor the vanishing of its marked quadratic value
\[
nq(t_n)=\frac{n^2(\dim V_n)^2}{24}\bmod R.
\tag{28}
\]
The complete OPE chain map and the original quadratic carrier are retained in [integral-nodal-source.md](integral-nodal-source.md). The specific twisted vacuum-return chain and its quadratic sphere contact are developed in [elliptic-sphere-contact.md](elliptic-sphere-contact.md).

## Established comparison and remaining gap

Equations (7)–(11) realize the local opposite-branch matching by actual integral Hasse/Möbius transport and residues on \(xy=q\). Equations (C1)–(C6) give the ordinary integral geometric current quotient and its explicit free trace quotient, with torsion retained. Equations (14)–(20) give a finite-\(q\) source retaining the full mode quotients, with an integral twisted trace evaluator. Equation (23) records absolute energy at the chain level. These constructions use the module dual and do not assume strong physical unity.

A derived geometric comparison must still identify the marked node complex, its torsion, and its insertion with this ordinary source. In particular it must retain (25), the invariant-form conversion in (27), and the quadratic value (28). The free ordinary trace quotient (C6) does not force that value to vanish. The Lin–Pei proposition remains unresolved.
