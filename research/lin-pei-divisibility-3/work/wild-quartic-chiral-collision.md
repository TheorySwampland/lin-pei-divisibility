# Wild quartic chiral collision source

Research date: 2026-10-28. This note constructs finite-flat principal-part and rational-lift sources for \(D_4=\mu_4\), with actual integral VOA collision maps and explicit descendant bounds. The original four-creator mark has a concrete derived coefficient image, and its normal-jet lift is an explicit Hasse boundary. The prescribed evaluator has a fourth-order pole contact restoring exactly the marked half-class.

A complete chiral map identifying the four-insertion collision with the constant-\(C_4\) ladder remains unconstructed. No marked vanishing is asserted. These are author derivations awaiting independent review. [ENTRY.md](../ENTRY.md) was reread in full. The accepted integral seed, coordinate action, primal node evaluator and sphere ladder retain their source restrictions.

## Finite-flat principal part

Let \(R\) be the dyadic DVR, and put \(f=x^4-1\). For a positive cutoff \(m\), define

\[
\Lambda_m=R[x,x^{-1}]/(f^m),\qquad
\mathcal P_m=f^{-m}R[x,x^{-1}]/R[x,x^{-1}].
\tag{1}
\]

Both are finite free of rank \(4m\). The class of \(g/f^m\) identifies \(\mathcal P_m\) with \(\Lambda_m\). Their collective residue pairing is integral and perfect:

\[
\operatorname{Res}_{D_4}\frac{pg\,dx}{f^m}
=[x^{4m-1}](pg\bmod f^m).
\tag{2}
\]

The pairing matrix has entries zero below its anti-diagonal and one on that anti-diagonal, so its determinant is a unit. Laurent powers cause no denominator because \(x\) is invertible modulo \(f^m\).

For finite state height \(H\), put \(\mathcal J_{H,m}=S_{\le H}\otimes_R\Lambda_m\). Its literal dual pairs with the principal-part source by (2). Identifying that dual with physical states still uses the original invariant form; the perfect scalar residue does not make the VOA Gram pairing perfect.

The Hasse maps retain finite cutoffs:

\[
\partial_x^{[a]}:\Lambda_{m+a}\longrightarrow\Lambda_m,\qquad
\partial_x^{[a]}:\mathcal P_m\longrightarrow\mathcal P_{m+a}.
\tag{3}
\]

In the first map, at least \(m\) of the \(m+a\) factors of \(f\) remain undifferentiated. The second follows by taking the \(t^a\) coefficient of \(f(x+t)^{-m}\). Divided state translation raises the state-height cutoff by the same finite amount.

## Actual finite OPE collision

Principal parts alone are not the insertion source, because regular terms contribute to collisions. Retain rational lifts

\[
\mathcal L_{B,M,C}=x^{-C}f^{-M}R[x]_{\le B}.
\tag{4}
\]

Modulo \(q^{N+1}\), the collective Tate kernels \(k_r\) belong to such a source with \(C=N\), \(M=1\), and finite numerator bound. The exact Hasse bound is

\[
\partial_x^{[a]}\mathcal L_{B,M,C}
\subseteq\mathcal L_{B+4a,M+a,C+a}.
\tag{5}
\]

It follows by expanding \((x+t)^{-C}f(x+t)^{-M}p(x+t)\), then clearing \(x^{C+a}f(x)^{M+a}\). All coefficients are integer binomials.

For homogeneous \(u,v\in S\), the literal collision with diagonal test pole \(k\ge0\) is

\[
\begin{aligned}
\mathcal C_k(Fu,Gv)
&=\operatorname{Res}_{t=0}t^{-k}F(x+t)G(x)Y(u,t)v\,dt\\
&=\sum_{a=0}^{\operatorname{wt}u+\operatorname{wt}v+k-1}
(\partial_x^{[a]}F)G\,u_{a-k}v.
\end{aligned}
\tag{6}
\]

This is an integral map using actual modes. The negative modes at \(a<k\) retain descendants. The [companion OPE construction](quartic-ope-confluence.md) gives the complete common-denominator and state-height bounds. For polynomial numerators, four initial weights at most \(H\), numerator bounds \(B\), and pole bounds \(M\), three ordinary current collisions fit within

\[
\operatorname{wt}\le4H-3,\qquad
\operatorname{pole}_{D_4}\le4M+9H-6,\qquad
\deg\operatorname{numerator}\le4B+36H-24.
\tag{7}
\]

Laurent and test-pole variants retain their additional bounds from (5)–(6). Monic reduction modulo \(f^m\) is used for the final residue, not before all collisions.

For example, \(1\) is zero as a principal-part class, but

\[
\mathcal C_0(\omega,f^{-1}\omega)
=f^{-1}\omega_0\omega=f^{-1}L_{-1}\omega\ne0.
\tag{8}
\]

Thus prematurely quotienting away regular lifts destroys an actual OPE term. The final inequality follows from \(L_1L_{-1}\omega=4\omega\).

The companion also constructs the regularized four-field transition before \(D_4\)-pullback. If the diagonal clearing product is written as
\(\Delta^{2n}=t^{2n}G_{ij}\), the collision residue is the coefficient

\[
[t^{2n-1}]\,F\,\mathscr R/G_{ij}.
\tag{9}
\]

All derivatives of the test function, regularized vertex product \(\mathscr R\), and \(G_{ij}^{-1}\) remain. It is then rewritten by the actual OPE into fused states, and the new stratum is regularized. This avoids dividing by a diagonal already specialized to zero.

These are actual finite collision maps, with descendants, rather than an abstract cohomology comparison. The polynomial/localized Hasse conventions are those settled in [integral-hasse-residue.md](integral-hasse-residue.md); no unsupported identification of higher completed homology is used.

## The original endpoints remain

The top sphere source has four state legs in \(S_n\), four original dual endpoints in \(S_n^\vee\), and four vacuum endpoints. Applying (6) to the state legs while retaining the endpoint tensor gives an integral dual-tensor-valued source. Replacing it by an ordinary scalar four-point amplitude requires another map.

That distinction has an exact contact. For \(\varphi\in S_n^\vee\), set \(E_\varphi(w)=\varphi(w)\mathbf1\). Then

\[
[E_\varphi,Y(u,z)]w
=\varphi(Y(u,z)w)\mathbf1
-\varphi(w)\sum_{j\ge0}z^jL_{-1}^{[j]}u.
\tag{10}
\]

These are integral operations, with finitely many descendants in each pole window. Moving the endpoint maps past the fields must retain both terms. The companion calculates that their original cyclic endpoint contraction is \(D\); dropping them and tracing four positive-energy creation fields instead gives zero.

Separating the four roots has another definite cost. At \((1,i,-1,-i)\), the product of their six differences is \(-16i\). Locality clears the corresponding poles integrally before substitution, but recovering the unregularized value divides by the specified power. The companion's actual four-stress calculation has dyadic denominator sixteen when \(n\) is odd. Thus integral regularization is not integrality of the raw root-separated amplitude.

The accepted [primal node evaluator](integral-chiral-evaluation.md) applies to the primal states produced by (6), but it does not contract arbitrary remaining dual endpoints. The allowed mixed intertwiner into \(S^\#\) is retained; closure under products of two dual states is not assumed.

## The collective coevaluation and different

For \(\Lambda=\Lambda_1\) and \(\lambda(g)=[x^3](g\bmod f)\), the exact scalar Casimir is

\[
C_\Lambda=\sum_{j=0}^3x^j\otimes x^{3-j},\qquad
\mu(C_\Lambda)=4x^3=f'(x).
\tag{11}
\]

For the original critical lattice \(P=S_n\), the literal mixed coevaluation of \(P\otimes\Lambda\) is \(c_P\otimes C_\Lambda\). Its closed residue is \(4D\), not \(D\). Generically the separability tensor divides (11) by \(4x^3\); this division is unavailable over the dyadic seed. The [derived collision note](dyadic-collision-evaluator.md#the-collective-mixed-coevaluation-has-a-different-factor) gives the full original-source calculation.

The coefficient diagonal has the actual different complex

\[
\mathcal D_\Lambda=[\Lambda\xrightarrow{4x^3}\Lambda]
\tag{12}
\]

in degrees two and three. Put \(b=x^3-x^2+x-1=f/(x+1)\). The sign-resolution comparison is the integral chain map

\[
\begin{array}{ccc}
R_-&\xrightarrow{-2}&R_-\\
\downarrow b&&\downarrow 2b\\
\Lambda&\xrightarrow{4x^3}&\Lambda.
\end{array}
\tag{13}
\]

It is verified by \(x^3b=-b\). It retains the nonsplit sign extension and injects its order-two observation into \(\Lambda/4\Lambda\).

The same note attaches (13) to the actual creator map
\[
z^{-1}u\otimes\varphi\otimes\mathbf1
\longmapsto(w\mapsto\varphi(w)u)
\]
and its fourfold cyclic contraction with the original \(L_0\). On \(h_n^{\otimes4}\), that integral contraction is \(nD\). Its half is used only on the specified even-trace lattice containing the canonical chain on the residual odd-\(n\), even-\(D\) branch. The resulting marked image is

\[
\xi=nD\,b+4\Lambda.
\tag{14}
\]

The normalized residue evaluates it as

\[
\boxed{\epsilon(\xi)=\frac{\lambda(nDb)}4
=\frac{nD}{4}=nq(t)\pmod R.}
\tag{15}
\]

This is an actual derived coefficient map tied to the physical source. It is not yet the full chiral map from all lower sphere chains and OPE collisions.

## A finite Hasse lift and its fourth contact

Normal jets give an explicit further lift. Set

\[
\begin{aligned}
p_1&=-x^4+3x^3-x^2-x,&
p_2&=-3x^5+x^3,\\
p_3&=-x^5,&p_4&=x^7.
\end{aligned}
\]

Direct differentiation proves

\[
\boxed{b=\sum_{j=1}^4\partial_x^{[j]}p_j.}
\tag{16}
\]

On the vacuum, the full state Hasse operator is the coefficient derivative because every positive divided translation kills \(\mathbf1\). Thus (16) is a literal finite Hasse boundary. It uses degrees at most seven and normal orders at most four; \(\Lambda_5\) retains enough source jets for its image in \(\Lambda_1\).

The prescribed secondary residue does not annihilate this boundary:

| Term | \(\lambda(\partial^{[j]}p_j)/4\) |
| --- | --- |
| \(j=1\) | \(-1\) |
| \(j=2\) | \(-15/2\) |
| \(j=3\) | \(0\) |
| \(j=4\) | \(35/4\) |

The sum is \(1/4\). Multiplication by the actual even mark \(nD\) makes the first three entries integral. The fourth retains exactly

\[
\frac{35nD}{4}=\frac{nD}{4}\pmod R.
\tag{17}
\]

Its Hasse-adjoint kernel is explicit:

\[
\boxed{
\partial_x^{[4]}\frac1{x^4-1}
=\frac{35x^{12}+155x^8+65x^4+1}{(x^4-1)^5}.
}
\tag{18}
\]

Take the \(t^4\) coefficient of the inverse of
\(f(x)+4x^3t+6x^2t^2+4xt^3+t^4\) to obtain (18), with no factorial denominator. Collective integration by parts gives

\[
\operatorname{Res}_{D_4}\frac{(\partial_x^{[4]}x^7)\,dx}{f}
=\operatorname{Res}_{D_4}x^7
\left(\partial_x^{[4]}\frac1f\right)dx=35.
\tag{19}
\]

The fourth normal translation may therefore be moved from the source to the test kernel, but its normalized value cannot be dropped. Every term of (18) lies in the finite rational-lift source of (4)–(6).

Equation (16) is not asserted to be a full constant-\(C_4\)-equivariant chiral nullhomotopy. Multiplication by the group-algebra generator and coordinate Hasse translation are different operations. The calculation proves that adjoining actual normal jets can supply a boundary while the fixed marked evaluator has a definite fourth-order contact on that boundary.

## Remaining chiral map

The finite-flat scalar jets, genuine integral OPE collision maps, endpoint commutators, derived different map and normal Hasse contact are all explicit. They give a finite target for the complete four-insertion comparison. In particular, collective residue perfectness and adjoining normal jets do not themselves remove (15); the pole-five term (18) restores it.

The unresolved map must carry the full constant-\(C_4\) sphere ladder into this collision source, including (10), the elliptic stress return and the original duality, and extend the fixed marked evaluator across its fourth coherence. The current construction does not supply that extension. Its extra holomorphic input must retain full module-channel exhaustion or literal state relations, rather than only finite vacuum-grade operator observations. No relation canceling the displayed top contact has been established.
