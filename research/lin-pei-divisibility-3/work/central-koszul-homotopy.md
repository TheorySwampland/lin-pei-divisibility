# Central Koszul homotopy over the original DVR

Let \(R\) be a characteristic-zero DVR, and let \(\mathfrak g\) be an \(R\)-Lie algebra. No flatness or projectivity of \(\mathfrak g\) is assumed. Let \(M\) be an \(R\)-module with operators \(\rho(x)\) satisfying

\[
[\rho(x),\rho(y)]-\rho([x,y])
=12n\,\kappa(x,y)I_M,
\tag{1}
\]

where \(\kappa:\Lambda^2_R\mathfrak g\to R\) is an actual alternating Chevalley–Eilenberg two-cocycle. Its cocycle identity is an input; without a torsion-free action, it cannot be inferred by cancelling \(12n\) from the operator Jacobi identity.

Introduce the exterior Koszul algebra

\[
K=R[\epsilon]/(\epsilon^2),
\qquad|\epsilon|=-1,
\qquad d\epsilon=12.
\tag{2}
\]

The central defect admits the explicit coherent homotopy \(n\epsilon\kappa\). This produces a genuine differential, but leaves the vacuum reduction \(R/12R\), possible central annihilator torsion, and the actual Bockstein class intact. The construction does not divide the original scalar evaluation by twelve.

The calculations below are author derivations awaiting independent review. The exterior-algebra convention for a Koszul complex is the one in the [Stacks Project, Section 15.29](https://stacks.math.columbia.edu/tag/0621). In particular, \(\epsilon^2=0\) is imposed explicitly, including at two.

## Binary homotopy and Jacobi coherence

On \(C=K\otimes_RM\), put \(d_C=d_K\otimes1\), and extend every \(\rho(x)\) \(K\)-linearly. For a homogeneous endomorphism \(A\), use

\[
d_{\mathrm{End}}A=d_CA-(-1)^{|A|}Ad_C.
\]

Define

\[
H(x,y)=n\epsilon\kappa(x,y)I_M.
\tag{3}
\]

Then

\[
\boxed{
d_{\mathrm{End}}H(x,y)
=[\rho(x),\rho(y)]-\rho([x,y]).
}
\tag{4}
\]

This fixes the sign convention for the binary homotopy.

The arity-three identity is

\[
\begin{aligned}
0={}&[\rho(x),H(y,z)]-[\rho(y),H(x,z)]
+[\rho(z),H(x,y)]\\
&-H([x,y],z)+H([x,z],y)-H([y,z],x).
\end{aligned}
\tag{5}
\]

The commutator terms vanish because \(H\) is scalar, and the remaining sum is \(n\epsilon(d_{\mathrm{CE}}\kappa)(x,y,z)=0\). Every arity-four expression involving a product of two \(H\)'s vanishes by \(\epsilon^2=0\); all higher homotopies may therefore be taken to be zero. No factor \(1/2\) is used.

These formulas are the explicit representation-up-to-homotopy identities needed here. If the Lie algebra is not projective, they remain valid formulas on alternating cochains; one must not infer that the ordinary Chevalley–Eilenberg cochains compute derived coinvariants or derived cohomology.

## An honest total differential with fixed signs

Let
\[
C^p(\mathfrak g,M)=\operatorname{Hom}_R(\Lambda^p_R\mathfrak g,M),
\]
and let \(d_\rho\) be the usual Chevalley–Eilenberg expression formed with the projective operators \(\rho\). Formula (1) gives

\[
d_\rho^2=12n\,\kappa\wedge(-).
\tag{6}
\]

All wedge products here are alternating shuffle sums; there are no factorial denominators.

Place \(K\) on the left, and extend \(d_\rho\) with the Koszul sign. Then

\[
\boxed{
D=d_K+d_\rho-n\epsilon\,\kappa\wedge(-)
}
\tag{7}
\]

satisfies \(D^2=0\). Explicitly, in total degree \(r\), write an element as
\(\alpha+\epsilon\beta\), with
\(\alpha\in C^r(\mathfrak g,M)\) and
\(\beta\in C^{r+1}(\mathfrak g,M)\). The differential is

\[
\boxed{
D(\alpha+\epsilon\beta)
=d_\rho\alpha+12\beta
+\epsilon\bigl(-d_\rho\beta-n\kappa\wedge\alpha\bigr).
}
\tag{8}
\]

Applying (8) twice, the component without \(\epsilon\) is
\[
d_\rho^2\alpha-12n\kappa\wedge\alpha=0.
\]
The component with \(\epsilon\) is
\[
d_\rho^2\beta-12n\kappa\wedge\beta
+n(d_{\mathrm{CE}}\kappa)\wedge\alpha=0.
\]
This is a direct integral calculation of the full coherence.

The same computation works for a curved Lie-algebroid connection when \(d_\rho\) has its usual Leibniz rule on scalar forms and the scalar curvature form is closed. Its use requires those actual connection and cocycle data.

## A strict differential graded carrier without PBW

Form the central extension

\[
\widehat{\mathfrak g}=\mathfrak g\oplus Rz,
\qquad
[x,y]_{\widehat{\mathfrak g}}
=[x,y]_{\mathfrak g}+\kappa(x,y)z.
\tag{9}
\]

Adjoin a central element \(h\) of degree \(-1\), with \(dh=z\). The resulting differential graded Lie algebra acts strictly on \(K\otimes_RM\) by

\[
x\longmapsto\rho(x),
\qquad
z\longmapsto12nI,
\qquad
h\longmapsto n\epsilon I.
\tag{10}
\]

Its differential compatibility is \(d_{\mathrm{End}}(n\epsilon I)=12nI\). The central pair \((h,z)\) is contractible as a complex, so projection to \(\mathfrak g\) is a quasi-isomorphism of underlying Lie complexes. This assertion does not use a PBW theorem.

For an associative bar construction, use the explicit differential graded algebra

\[
\mathcal B
=U_R(\widehat{\mathfrak g})\otimes_R\Lambda_R(h),
\qquad dh=z,
\tag{11}
\]

where \(h\) is graded central and \(h^2=0\) is explicitly imposed. The action (10) defines a strict differential graded \(\mathcal B\)-module structure.

The non-flatness issue is visible rather than discarded. Write \(U=U_R(\widehat{\mathfrak g})\). As an underlying complex,

\[
\mathcal B=[\,Uh\xrightarrow{\ z\ }U\,]
\simeq U\otimes^{\mathbf L}_{R[z]}R,
\tag{12}
\]

because the one-element Koszul complex on the polynomial variable \(z\) is a free \(R[z]\)-resolution of \(R\). Hence

\[
\boxed{
H^0(\mathcal B)=U/(z)=U_R(\mathfrak g),
\qquad
H^{-1}(\mathcal B)=\operatorname{Ann}_U(z)\,h.
}
\tag{13}
\]

Thus replacing \(\mathcal B\) by \(U_R(\mathfrak g)\) requires control of the displayed annihilator. It is not justified by the contractibility of the central pair at the Lie-complex level. Formula (11), or a genuinely free bar resolution of it when computing derived functors, retains the necessary information without assuming \(R\)-flatness of the current algebra.

## Exact condition for ordinary tangent factorization

Suppose a separate tangent construction provides a central envelope \(U_T\) in which \(z\) is regular, and put
\[
\mathcal B_T=U_T\otimes\Lambda(h),\qquad dh=z,
\qquad A_T=U_T/(z).
\]
Then \(\mathcal B_T\to A_T\) is a quasi-isomorphism. In that special case, an action of \(\mathcal B_T\) can be transported to an ordinary \(A_T\)-action in the derived category by
\[
C_T\longmapsto A_T\otimes^{\mathbf L}_{\mathcal B_T}C_T.
\tag{14}
\]
The derived tensor uses a semi-free module resolution. Strict factorization on the original complex would instead require both \(z\) and \(h\) to act as zero. Their actions \(12nI\) and \(n\epsilon I\) in (10) are nullhomotopic data, not strict zero actions, so they do not give strict factorization.

To apply (14) to a full current carrier, one needs an actual morphism
\(\phi:\mathcal B_{\mathrm{cur}}\to\mathcal B_T\) and a specified
\(\mathcal B_{\mathrm{cur}}\)-linear quasi-isomorphism
\[
C_{\mathrm{cur}}\simeq\operatorname{Res}_\phi C_T.
\tag{15}
\]
One sufficient concrete criterion for the canonical induced candidate is that the unit
\[
C_{\mathrm{cur}}\longrightarrow
\operatorname{Res}_\phi\left(
\mathcal B_T\otimes^{\mathbf L}_{\mathcal B_{\mathrm{cur}}}
C_{\mathrm{cur}}\right)
\tag{16}
\]
be a quasi-isomorphism. Regularity of \(z\) in \(U_T\) does not prove (15) or (16), and does not prove that \(\operatorname{Ann}_{U_{\mathrm{cur}}}(z)\) vanishes. The actual vacuum evaluation must also be transported through this comparison as part of the data; replacing only the abstract carrier does not identify its evaluated secondary class.

There is a second normalization issue. If \(M\) is an ordinary \(U\)-module with \(z=12nI\), then
\[
\mathcal B\otimes_U^{\mathbf L}M
=[\,Mh\xrightarrow{\,12n\,}M\,].
\tag{17}
\]
The two-term complex \(\mathcal B\) is degreewise free as a right \(U\)-module, so this computation requires no \(R\)-flatness of \(U\). The map to the carrier used in (2),
\[
[\,Mh\xrightarrow{\,12n\,}M\,]
\longrightarrow
[\,M\epsilon\xrightarrow{\,12\,}M\,],
\qquad h\longmapsto n\epsilon,
\tag{18}
\]
is a chain isomorphism when \(n\in R^\times\). Without that hypothesis, its cone has
\[
H^{-2}=M[n],\qquad H^{-1}=M/nM,\qquad H^0=0.
\tag{19}
\]
For flat \(M\), the first term vanishes, but \(M/nM\) generally remains. Thus changing the central Koszul parameter from \(12n\) to \(12\) is not automatically a derived equivalence.

## Change of splitting and coordinate transition

Suppose a second splitting changes the operators and cocycle by

\[
\rho'=\rho+12n\lambda I,
\qquad
\kappa'=\kappa+d_{\mathrm{CE}}\lambda,
\tag{20}
\]

where \(\lambda:\mathfrak g\to R\) is a scalar one-cochain. The sign in (20) follows from
\(d_{\mathrm{CE}}\lambda(x,y)=-\lambda([x,y])\) for trivial scalar coefficients.

Let \(D,D'\) be the differentials (7) for these two data. Define

\[
T_\lambda=1+n\epsilon\,\lambda\wedge(-),
\qquad
T_\lambda^{-1}=1-n\epsilon\,\lambda\wedge(-).
\tag{21}
\]

Then

\[
\boxed{D'=T_\lambda^{-1}DT_\lambda.}
\tag{22}
\]

Indeed, with \(N=n\epsilon\lambda\wedge(-)\),
\[
[D,N]=12n\lambda\wedge(-)-n\epsilon\,d_{\mathrm{CE}}\lambda\wedge(-).
\]
The second conjugation term \(N[D,N]\) is zero: its possible contribution is a multiple of \(\epsilon\lambda\wedge\lambda\), and \(\lambda\wedge\lambda=0\). This proves (22).

On coordinate overlaps, first transport the Lie algebra arguments and module frames by the actual coordinate maps. If the resulting splitting differences satisfy
\[
\lambda_{ij}+\lambda_{jk}=\lambda_{ik},
\tag{23}
\]
then
\[
T_{\lambda_{ij}}T_{\lambda_{jk}}=T_{\lambda_{ik}}
\]
exactly, since products with two \(\epsilon\)'s vanish. This gives strict triple-overlap coherence for the corrected complexes.

If only the cocycle comparison in (20) is known, put
\[
\ell_{ijk}=\lambda_{ij}+\lambda_{jk}-\lambda_{ik}.
\]
The residual triple-overlap operator is
\[
\boxed{1+n\epsilon\,\ell_{ijk}\wedge(-).}
\tag{24}
\]
The curvature comparison gives \(d_{\mathrm{CE}}\ell_{ijk}=0\), but does not by itself make (24) the identity. Actual compatibility of the projective operator transitions must also be retained. Likewise, a multiplicative scalar cocycle in coordinate transition maps is not automatically removed by the additive relation \(d\epsilon=12\).

For transition one-forms of the form \(\lambda_{ij}=d\log g_{ij}\) coming from an actual root line bundle with \(g_{ij}g_{jk}=g_{ik}\), condition (23) holds. This is a sufficient concrete source of coherence, not an assertion that every central coordinate defect has such a chosen root trivialization.

## What remains on the vacuum

The Koszul algebra does not contract the unit:

\[
\boxed{H^0(K)=R/12R,\qquad [\mathbf1]\ne0}
\tag{25}
\]

at the relevant primes. On a free vacuum line \(R\nu\),
\[
a\nu=0\text{ in }H^0(K\otimes R\nu)
\quad\Longleftrightarrow\quad a\in12R.
\tag{26}
\]

The homotopy \(n\epsilon\kappa\) gives a primitive for \(12n\kappa\), not for \(n\kappa\). Pairing its coefficients with an actual scalar evaluation does not change that factor of twelve.

There is an exact secondary-cycle formula. Let \(C^\bullet\) be an honest complex in which a closed vacuum representative \(\nu\in C^0\) and a chain \(u\in C^{-1}\) satisfy

\[
d_Cu=12a\nu.
\tag{27}
\]

Then in \(K\otimes_R C^\bullet\),

\[
\boxed{u-a\epsilon\nu\text{ is closed}.}
\tag{28}
\]

Under the Koszul augmentation to \(C^\bullet/12C^\bullet\), this cycle maps to \(\bar u\). Whenever the usual termwise short exact sequence by multiplication by twelve is available, the connecting homomorphism is

\[
\boxed{\beta([\bar u])=a[\nu].}
\tag{29}
\]

Thus replacing the \(12a\nu\) boundary by the formal Koszul primitive produces the secondary cycle (28), which records the original Bockstein instead of eliminating it. Without termwise flatness, the derived tensor still exists and retains the corresponding torsion terms; one may not substitute the naive quotient complex without checking them.

Even for a module \(M\) in degree zero,
\[
H^{-1}(K\otimes_RM)=M[12],
\qquad
H^0(K\otimes_RM)=M/12M.
\tag{30}
\]
These terms are additional to the possible central annihilator in (13).

No global vacuum invariant is assumed in this discussion. If a torsion-free module had a primitive vector annihilated by every \(\rho(x)\), equation (1) would already force the central cocycle to vanish on that vector. In the VOA application the relevant vacuum normally lives in an actual quotient or derived current complex; its cycle and evaluation must be supplied there.

The coherent construction therefore handles the central defect at its original multiple \(12n\). The remaining mathematical input is the actual comparison that kills the evaluated vacuum class in (26), or equivalently the relevant secondary/Bockstein class. Formal central cancellation alone does not provide that comparison.
