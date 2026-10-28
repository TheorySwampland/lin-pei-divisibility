# The Cartier interface at the fourfold collision

Research date: 2026-10-28. The integral Fourier comparison between the finite flat collision algebra and its Cartier dual has a nonzero torsion cone. Its invariant factors, after a faithfully flat DVR extension containing \(i\), are \(1,1-i,2(1-i),4\). The corresponding derived base change contains explicit periodic \(2\)- and \(4\)-torsion. In particular the nonsplit extension between the top sign module and the trivial module does not become a split graded object on the original lattice.

There is also an actual current obstruction to a naive collision quotient. The full fourth Hasse translation sends \(\mathbf1\otimes(x^4-1)\) to \(\mathbf1\otimes1\). A quotient by the collision equation carrying that entire translation family would therefore kill the vacuum. A chiral collision construction must retain normal or pole-order information.

The [global sphere descent](holomorphic-sphere-descent.md) supplies the collective residue, finite current action and original source normalization. The calculations here supply a derived algebraic interface, not the missing selected evaluator or a holomorphic vanishing theorem. They do not split the original lattice into generic characters or take a field trace. These are author derivations awaiting independent review. The unit entry was reread in full for this batch.

## The two Hopf algebras and the residue identification

Let \(R\) be the chosen dyadic DVR, and set

\[
\Lambda=R[x]/(x^4-1),\qquad
\Delta(x)=x\otimes x,\qquad
\Gamma=\operatorname{Hom}_R(\Lambda,R).
\tag{1}
\]

Write \(p_j\in\Gamma\), \(j\in\mathbb Z/4\), for the functional extracting the coefficient of \(x^j\). Dualizing the Hopf operations gives

\[
p_jp_k=\delta_{jk}p_j,\qquad
1_\Gamma=\sum_jp_j,\qquad
\Delta(p_j)=\sum_{a+b=j}p_a\otimes p_b.
\tag{2}
\]

Thus \(\Lambda=\mathcal O(\mu_4)=R[C_4]\), whereas \(\Gamma\cong R^4=\mathcal O((C_4)_R)\). Cartier duality exchanges the group schemes; it does not identify their representations over \(R\).

A right \(\Lambda\)-comodule \(A\) is exactly a graded module

\[
A=\bigoplus_{j\in\mathbb Z/4}A_j,\qquad
\rho(a)=a\otimes x^j\quad(a\in A_j).
\tag{3}
\]

Indeed, writing \(\rho(a)=\sum a_j\otimes x^j\), the two coaction identities say \(a=\sum a_j\) and \(\rho(a_j)=a_j\otimes x^j\). Consequently the degree-zero invariant projection is exact. This is the elementary diagonalizable-group argument; compare [Milne, *Algebraic Groups*, 2022, §12d](https://www.jmilne.org/math/Books/iAG2022.pdf).

A constant-\(C_4\) representation is instead a \(\Lambda\)-module: it has an operator \(g\) satisfying \(g^4=1\). Its invariant projection would require the normalized norm

\[
\frac14N,\qquad N=1+g+g^2+g^3,
\tag{4}
\]

which is not supplied integrally.

The perfect collective residue makes a different identification. In the logarithmic frame,

\[
\lambda_0(a)=\operatorname{Res}_{x^4=1}
\frac{a(x)\,dx}{x(x^4-1)}=[x^0]a,\qquad
\alpha_0(a)(b)=\lambda_0(ab).
\tag{5}
\]

It gives an integral isomorphism \(\alpha_0:\Lambda\to\Gamma\) with \(\alpha_0(x^a)=p_{-a}\). This is a \(\Lambda\)-module isomorphism for the coregular action on the dual. It is not a Hopf-algebra isomorphism: already \(\alpha_0(1)=p_0\ne1_\Gamma\). The normalized comodule projector \(p_0\) and the group norm \(N\), whose augmentation is four, have different roles. Perfectness of (5) does not supply (4).

## An integral Fourier cone

For the explicit Fourier comparison, pass faithfully flatly to a DVR \(R'\) containing a primitive fourth root \(\zeta=i\). Completion followed, if necessary, by a finite extension provides such a ring. This step preserves nonzero \(R/2R\) and \(R/4R\) modules. Put \(\delta=1-i\); then

\[
\delta^2=-2i,\qquad 2R'=\delta^2R'.
\tag{6}
\]

No unramified hypothesis is made.

There is an integral Hopf map

\[
\mathcal F:\Lambda_{R'}\longrightarrow\Gamma_{R'},\qquad
x\longmapsto\sum_{j=0}^3 i^jp_j.
\tag{7}
\]

Its matrix in the specified bases is

\[
\mathcal F=
\begin{pmatrix}
1&1&1&1\\
1&i&-1&-i\\
1&-1&1&-1\\
1&-i&-1&i
\end{pmatrix}.
\tag{8}
\]

The conjugate Fourier matrix composes with (8) to \(4I\). In particular \(\mathcal F\) is injective on these free lattices, and its cokernel is killed by four.

The determinantal ideals of sizes one through four are

\[
R',\qquad \delta R',\qquad 4R',\qquad16R'.
\tag{9}
\]

For size two, every minor is a unit times a difference of fourth roots, and a minor equal to \(i-1\) occurs. The determinant is a unit times sixteen. Every size-three cofactor is a unit times four, as follows from the explicit inverse over the fraction field; that computation determines the integral minors rather than replacing the lattice by eigenspaces. Therefore Smith reduction over the DVR gives

\[
\boxed{
\operatorname{coker}\mathcal F
\cong R'/\delta R'
\oplus R'/(2\delta)R'
\oplus R'/4R'.
}
\tag{10}
\]

The two-term complex \([\Lambda_{R'}\xrightarrow{\mathcal F}\Gamma_{R'}]\), in degrees zero and one, is an explicit derived Fourier cone with precisely (10) as its only cohomology. Ramification is retained through the actual ideals in (6) and (10).

## The comparison for an actual cyclic module

Let \(A\) be a finite free \(R'\)-module with the specified operator \(g^4=1\). Define integral sublattices and integral norm operators

\[
A_j=\ker(g-i^j),\qquad
N_j=\sum_{a=0}^3i^{-ja}g^a.
\tag{11}
\]

The exact character-sum identities over \(R'\) imply

\[
N_j(A)\subseteq A_j,\qquad
\sum_jN_j=4I,\qquad
N_j|_{A_k}=4\delta_{jk}.
\tag{12}
\]

Consequently the sum map and norm map fit into

\[
\iota_A:\bigoplus_jA_j\longrightarrow A,\qquad
\nu_A:A\longrightarrow\bigoplus_jA_j,
\qquad
\iota_A\nu_A=4I,\quad \nu_A\iota_A=4I.
\tag{13}
\]

Because \(A\) is torsion-free, applying \(N_j\) proves that \(\iota_A\) is injective. Its cokernel \(C_A\) is killed by four:

\[
\boxed{
0\longrightarrow\bigoplus_jA_j
\xrightarrow{\iota_A}A\longrightarrow C_A\longrightarrow0,
\qquad4C_A=0.
}
\tag{14}
\]

No generic decomposition was used to prove (14).

There exists a \(\mu_4\)-comodule grading on this same lattice whose action at the point \(i\in\mu_4(R')\) is the given \(g\) if and only if \(C_A=0\). One direction follows from (3), since multiplication by \(i^j-i^k\) is injective on a free lattice when \(j\ne k\); the other follows by using the summands in (14) as the grading.

A simple necessary condition is already decisive for permutation blocks:

\[
g-1\in\delta\,\operatorname{End}_{R'}(A).
\tag{15}
\]

Indeed \(g=\sum i^jp_j\) in any such grading and every \(i^j-1\) is divisible by \(\delta\). A nontrivial permutation cycle has a unit entry in \(g-1\), so it violates (15). Extending the DVR does not turn that unit into a multiple of \(\delta\).

For the actual two-branch extension module

\[
B=R'[x]/(x^2-1),
\tag{16}
\]

the two nonzero eigenlattices are \(R'(1+x)\) and \(R'(x-1)\). Their inclusion matrix has determinant two, so

\[
C_B\cong R'/2R'.
\tag{17}
\]

The endpoints \(R_+\) and \(R_-\) separately admit weights zero and two. Their nonsplit extension (16) does not admit that grading on its original lattice. For the regular four-cycle module \(A=\Lambda_{R'}\), the inclusion in (14) is a Fourier matrix up to permutations and units, so its cone is (10).

These computations apply directly to integral permutation blocks in the constant-\(C_4\) tensor source. The Koszul top line \(Rh^{\otimes4}\) is itself the sign module and individually admits weight two. That fact does not lift the intervening extensions or their coherence maps.

## Derived base change retains the missing extension

The restriction functor along (7) sends a graded \(\Gamma_{R'}\)-module to a \(\Lambda_{R'}\)-module. Its derived left adjoint is

\[
\Gamma_{R'}\otimes^{\mathbf L}_{\Lambda_{R'}}(-).
\tag{18}
\]

The original trivial cyclic module has its integral periodic resolution

\[
\cdots\xrightarrow{x-1}\Lambda
\xrightarrow{N}\Lambda
\xrightarrow{x-1}\Lambda
\longrightarrow R_+\longrightarrow0,
\qquad N=1+x+x^2+x^3.
\tag{19}
\]

After (18), its weight-\(j\) component is the explicit chain with differentials

\[
d_{\mathrm{odd}}=i^j-1,\qquad
d_{\mathrm{even}}=N(i^j).
\tag{20}
\]

Thus the homology is:

| Weight \(j\) | \(H_0\) | \(H_{2r+1}\), \(r\ge0\) | \(H_{2r}\), \(r\ge1\) |
| --- | --- | --- | --- |
| \(0\) | \(R'\) | \(R'/4R'\) | \(0\) |
| \(2\) | \(R'/2R'\) | \(0\) | \(R'/2R'\) |
| \(1,3\) | \(R'/\delta R'\) | \(0\) | \(R'/\delta R'\) |

This is a derived comparison with explicit torsion, rather than replacement of the cyclic resolution by exact graded invariants. Even the trivial cyclic module, which individually has a grading, develops these extra terms under derived induction.

For the required top sign contact, applying \(\operatorname{Hom}_\Lambda(-,R_-)\) to (19) gives cochain differentials alternating \(-2\) and zero. Hence

\[
\operatorname{Ext}^{2r+1}_\Lambda(R_+,R_-)\cong R/2R,
\qquad
\operatorname{Ext}^{2r}_\Lambda(R_+,R_-)=0\quad(r\ge0).
\tag{21}
\]

In contrast, distinct weights have no extensions in the graded category. Forgetting the distinction between (18) and an exact weight projection would delete the specific class in \(\operatorname{Ext}^3_\Lambda(R_+,R_-)\).

## A positive Hopf-module interface has a different compatibility

There is an integral way to place a cyclic shift and a grading on the same source, but it does not identify their actions. On \(\Lambda\), let \(X\) multiply by \(x\), and let \(p_j\) project onto the monomial of degree \(j\). Then

\[
p_jX=Xp_{j-1},\qquad
X^{i-j}p_j(x^k)=\delta_{jk}x^i.
\tag{22}
\]

Thus the shift and the grading generate the full matrix algebra \(\operatorname{End}_R(\Lambda)\), integrally.

For a general module, the Hopf compatibility condition is

\[
\rho(ga)=(g\otimes x)\rho(a).
\tag{23}
\]

It says \(g:A_j\to A_{j+1}\). Therefore all four grades are isomorphic, and the explicit map

\[
\Lambda\otimes_R A_0\xrightarrow{\sim}A,
\qquad x^j\otimes a\longmapsto g^ja
\tag{24}
\]

is an isomorphism of the compatible module and comodule structures. This direct calculation is the group-algebra case of the Hopf-module theorem and works over the DVR without division.

Such a module is free over \(\Lambda\) when \(A\) is finite free over \(R\), so its cyclic Tate cohomology vanishes. Free four-element permutation orbits carry (23), after choosing an origin of each orbit. Short orbits, and in particular the rank-one sign line at the top of the sphere ladder, cannot carry (23). The positive interface (22) consequently does not absorb the selected extension from (21). It differs from a grading whose \(i\)-point is \(g\), which was the condition tested by (14).

## The Hasse carry and the normal direction

The coordinate translation \(x\mapsto x+t\) gives

\[
(x+t)^4-1
=(x^4-1)+4x^3t+6x^2t^2+4xt^3+t^4.
\tag{25}
\]

Hence geometric Hasse derivatives do not preserve the collision ideal. In particular,

\[
\partial_x^{[1]}(x^4-1)=4x^3,\quad
\partial_x^{[2]}(x^4-1)=6x^2,\quad
\partial_x^{[3]}(x^4-1)=4x,\quad
\partial_x^{[4]}(x^4-1)=1.
\tag{26}
\]

This is an actual VOA-current obstruction. The full translation operator from [the Hasse-current construction](integral-hasse-residue.md) satisfies

\[
\mathcal D^{[a]}=\sum_{b=0}^aT^{[b]}\otimes\partial_x^{[a-b]},
\qquad
\boxed{\mathcal D^{[4]}(\mathbf1\otimes(x^4-1))
=\mathbf1\otimes1.}
\tag{27}
\]

All positive divided translations of the vacuum vanish. Thus quotienting \(S\otimes R[x,x^{-1}]\) by \(x^4-1\) and retaining this whole Hasse family would force the vacuum to vanish. This rules out that naive current quotient, not a collision construction that retains normal jets or principal parts.

The grading operators are different. Define integral diagonal operators on \(\Lambda\) by

\[
\mathsf D_r=\sum_{j=0}^3\binom jr p_j.
\tag{28}
\]

On the chosen representatives of degree at most three they agree with \(x^r\partial_x^{[r]}\). They do not satisfy the geometric Hasse product rule after multiplication is reduced modulo \(x^4-1\). The single product \(x^2x^2=1\) gives the exact defects

\[
\mathsf D_r(1)
-\sum_{a+b=r}\mathsf D_a(x^2)\mathsf D_b(x^2)
=-\binom4r,
\qquad r=1,2,3,4.
\tag{29}
\]

The defects are \(-4,-6,-4,-1\). In particular the second divided operation retains a nonzero two modulo four, while the fourth defect is a unit. Exact weight projection cannot substitute for the current's divided-coordinate identities.

At first order the same normal obstruction is measured by the cotangent complex. Since \(x^4-1\) is a regular hypersurface equation, the [cotangent-complex comparison for a local complete intersection](https://stacks.math.columbia.edu/tag/08SH) gives, in the logarithmic frame,

\[
L_{\Lambda/R}\simeq
[\Lambda\xrightarrow{\,4\,}\Lambda],
\qquad
\Omega^1_{\Lambda/R}\cong\Lambda/4\Lambda,
\tag{30}
\]

with the first term in degree \(-1\). Here \(d(x^4-1)=4x^4\,d\log x=4\,d\log x\) in the quotient. This is the same different ideal generated by \(4x^3\) in the parent branch's Frobenius and diagonal-bimodule calculation. The perfect residue pairing does not make that ideal a unit. The dual constant-group algebra \(\Gamma=R^4\) is étale and has zero cotangent complex over \(R\).

## What the comparison supplies

The collective residue identifies an integral module with its linear dual. The Fourier map, which is the relevant Hopf comparison, instead has the nonzero cone (10). On a cyclic source the concrete obstruction to a grading lift is the integral cone (14); its derived version retains the periodic classes (20)–(21). A compatible Hopf-module construction exists on free orbit blocks but has a different action law and excludes the short top sign source.

The geometric current comparison also has to account for the explicit Hasse carry (29), or retain the normal data responsible for (27). These requirements are independent of the numerical rewriting \(a_n=D/4\) on the residual branch. They locate actual torsion and actual failed chain operations at the Cartier interface.

No construction here makes the selected chiral collision map or its fourth evaluator integral. A successful map must carry these Fourier and normal-direction corrections together with the original mixed coevaluation and stress return, rather than replacing them by the exact invariant projection of a graded comodule.
