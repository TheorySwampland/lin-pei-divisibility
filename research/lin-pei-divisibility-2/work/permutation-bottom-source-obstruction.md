# Permutation bottom and full source obstruction

Author derivation, 2026-10-27, from clean commit \(\mathtt{de5b177}\). The [entry](../ENTRY.md) and current next step were read in full. Canonical permutation twisting supplies genuine new bottoms for the invariant tensor algebra, but it does not turn the known seed detectors into a jointly faithful detector of the original coordinate algebra. The complete mode return recovers every seed state and preserves the original bottom action exactly.

There are two concrete obstructions to extracting the desired finite carrier from this construction. At three, an actual invariant state in the complete twisted-circle source acts with a unit on a charge-selected orbifold bottom. Thus that genuine finite bottom does not descend through the full permutation-circle quotient. On a true twisted bottom, the original divided Möbius operators instead have infinitely many unit returns, excluding any finite quotient that preserves that bottom and the full divided torus. These statements concern this specific actual source construction; they do not exclude a different faithful finite carrier.

## Actual twisted mode return

Let \(A\) be the supplied fully coordinate-stable order at \(c=24n\), over the DVR \(R\) with residue field \(k\) of characteristic \(p\in\{2,3\}\). Let \(m>1\) be prime to \(p\), and make the unramified extension containing \(\zeta_m\). Put

\[
\mathcal T=A^{\otimes m},\qquad
U=\mathcal T^{\langle g\rangle},\qquad
\kappa_m=n(m^2-1),
\tag{1}
\]

where \(g\) is the cyclic permutation. Use the actual coordinate operator \(D_m=\Delta_m(1)\) of the [unit circle return](permutation-circle-return.md#actual-coordinate-map). Both \(D_m\) and \(D_m^{-1}\) preserve \(A\).

Take an actual graded seed module \(G\), including a coordinate-stable reduction or subquotient of a supplied lattice. The canonical permutation construction has underlying space \(G\) and one-slot field

\[
Y_g(u^{(0)},z)
=Y_G(\Delta_m(z)u,z^{1/m}).
\tag{2}
\]

Its characteristic-zero construction and inverse are in [Barron–Dong–Mason, Theorems 3.9 and 4.4](https://arxiv.org/html/math/9803118#S3). Here the integral coordinate and reconstruction statements of the [permutation top construction](permutation-top-lattice.md#canonical-top) are used: all branch differences are units, and the fractional binomial coefficients lie in \(R\). Thus (2), its inverse, and full tensor reconstruction preserve the actual lattices and pass to their subquotients.

For homogeneous \(u\in A_w\), write the complete finite decomposition

\[
D_mu=\sum_d u'_d,\qquad u'_d\in A_d.
\]

Then (2) reads

\[
\boxed{
Y_g(u^{(0)},z)
=\sum_{e\in\mathbb Z}\mathcal A_e(u)z^{e/m-w},
\qquad
\mathcal A_e(u)=\sum_d(u'_d)_{d-e-1}.}
\tag{3}
\]

The operator \(\mathcal A_e(u)\) shifts the seed grading by \(e\). No primary projection has been made. Conversely, if \(a\in A_d\) and \(D_m^{-1}a=\sum_w v_w\), its original mode is the finite sum

\[
\boxed{a_{d-e-1}=\sum_w\mathcal A_e(v_w).}
\tag{4}
\]

Thus all original state modes, including every nonconformal one, are recovered with their exact degree. A graded subspace is stable under all seed modes if and only if it is stable under all twisted tensor modes. For the reverse implication, (4) suffices. For the forward implication, twisted reconstruction expresses tensor fields through the one-slot fields, with integral normal-ordered products and singular-state corrections; their coefficients are locally finite on an input vector. Stability under all seed modes therefore retains every reconstructed coefficient.

In particular, full-mode generated submodules agree under (2). If

\[
N_{<h}(G)=\langle G_j:j<h\rangle_{\text{all seed modes}},
\tag{5}
\]

the full twisted-mode submodule generated below twisted weight \((h+\kappa_m)/m\) is the same underlying \(N_{<h}(G)\). The resulting ordinary full-mode quotient and its bottom are transported seed data, not a new seed detector. This comparison does not by itself make a newly formed quotient stable under extra divided coordinate operators; that stability must still be retained if the quotient is to lie in the original residual coordinate category.

For the regular module \(A/\pi A\), (5) is already the whole module whenever \(h>0\): it contains \(\mathbf1\), and \(a=a_{-1}\mathbf1\). Hence a full-mode quotient that discards the original vacuum cannot retain a selected positive seed grade. Higher pairing-layer subquotients avoid this particular vacuum argument, but twisting preserves their existing full-mode submodule problem as well.

## Exact bottom action and divided grading

Let \(\mathsf S(a)=\sum_{j=0}^{m-1}a^{(j)}\), extended linearly by weight. The invariant zero mode in (3) is

\[
o_g(\mathsf S(a))=m\,o_G(D_ma).
\]

Consequently the actual finite state lift

\[
\iota_m(a)=\frac1m\mathsf S(D_m^{-1}a)
\tag{6}
\]

satisfies, on every seed grade,

\[
\boxed{o_g(\iota_m(a))=o_G(a).}
\tag{7}
\]

The factor \(m^{-1}\) is a unit. Equation (7) is an operator identity for every actual state; it is not an assertion that (6) sends original circles into ordinary circles of \(U\).

If \(G_h\) is a genuine bottom of a coordinate-stable seed module, its twisted bottom is the same finite vector space, at absolute twisted weight

\[
\theta_h=\frac{h+\kappa_m}{m},
\qquad H^{\rm tw}=\frac{H+\kappa_m}{m}.
\tag{8}
\]

The full original presentation acts there through (7). All products and circles have exactly their seed bottom action. For the whole coordinate family this gives

\[
\boxed{
o_g(\iota_m(q_r))|_{G_h}
=\binom hr I
=\binom{mH^{\rm tw}-\kappa_m}{r}\bigg|_{G_h}
\quad(r\ge0).}
\tag{9}
\]

Equivalently, for the fixed-coordinate series \(Z(t)\),

\[
o_g(\iota_m(Z(t)))|_{G_h}=(1+t)^hI.
\tag{10}
\]

This is the complete divided torus match, obtained from the actual [bottom series identity](formal-coordinate-bottom-certificate.md#a-polynomial-certificate-for-the-full-coordinate-series). The affine change (8) cannot be inferred from an ordinary \(H\)-eigenvalue modulo \(p\) alone.

It follows directly from (7) that the annihilator of the original coordinate algebra on any collection of genuine bottoms is unchanged by canonical twisting and return. In particular, every such twist of the established pairing bottoms still detects exactly \(\lambda=2\); the vacuum still detects \(\lambda=0\). Varying \(m\), taking finite sums, or iterating this construction does not enlarge that detected subset of the original spectrum. This does not say that new seed subquotients cannot exist. They would have to be constructed before, or independently of, this canonical transport.

## A genuine orbifold bottom that does not descend

Now take \(A\) to be the order \(M\) in [the coordinate carrier calculation](pairing-layer-coordinate-carrier.md#actual-layer-and-retained-return), and work at three under its same hypothetical failure and pairing-layer assumptions. In this section assume \(V_1=0\), as in that calculation. Choose

\[
X=(G_s)_2\ne0,\qquad s\ge e,
\qquad m>8,\quad 3\nmid m.
\tag{11}
\]

The twisted module restricted to \(U\) splits by seed grade modulo \(m\). Its component

\[
\mathcal M^{[8]}=\bigoplus_{j\ge0}(G_s)_{8+mj}
\tag{12}
\]

is an actual \(U\)-module with genuine finite bottom \((G_s)_8\), at twisted weight \((8+\kappa_m)/m\). Invariant fields shift seed grade by a multiple of \(m\), and there is no lower nonnegative seed grade in this residue class. Therefore the full ordinary \(U\) generalized-circle presentation acts on this bottom.

Retain both actual maps

\[
i_R=TL_{-5}:X\longrightarrow(G_s)_8,
\qquad
i_S=B_-|_X-i_R,
\qquad B_-=L_{-2}^3/3.
\tag{13}
\]

Their adjoints satisfy \(i_R^\dagger i_R=I\), \(i_S^\dagger i_S=nI\), and \(i_R^\dagger i_S=0\). The already established complete return matrix is

\[
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
\mathcal J
\begin{pmatrix}i_R&i_S\end{pmatrix}
=\begin{pmatrix}I&I\\I&2I\end{pmatrix},
\qquad
\mathcal J=\sum_{j\ge1}j^2L_{-j}L_j.
\tag{14}
\]

To put this obstruction inside the already proved complete Fourier source, only an ordinary circle is needed. Set

\[
\mathfrak d=\omega\circ T\omega.
\tag{15}
\]

There is an exact integral identity

\[
\boxed{o(\mathfrak d)=-2\mathcal J.}
\tag{16}
\]

Indeed, write \(A_j=o(L_{-j-2}\omega)\). The normal-order formulas are

\[
A_0=H^2+2H+2\mathcal R,
\quad A_1=-2H^2-2H-4\mathcal R,
\quad A_2=3H^2+2H+6\mathcal R+\mathcal J,
\]

where \(\mathcal R=\sum_{j\ge1}L_{-j}L_j\). Moving \(T\) to the left in \(\omega\circ T\omega\), and using the zero mode of each actual weight component, gives

\[
o(\mathfrak d)=-2A_2-7A_1-8A_0+6H=-2\mathcal J.
\tag{17}
\]

The scalar \(-2\) is a unit at three.

Let \(\Theta_m(u,v)\) denote the complete Fourier-circle expression on the left of [the unit source identity](permutation-circle-return.md#complete-fourier-circle-at-the-constant-parameter): for homogeneous \(u\) of weight \(w\),

\[
\Theta_m(u,v)=
\mathsf S(u)\circ\mathsf S(v)
+\sum_{r=1}^{m-1}
\bigl(w\mathfrak C_r(u,v)+\mathfrak C_r(Tu,v)\bigr).
\tag{18}
\]

Extend this definition by the full homogeneous decomposition of \(u\), and linearly in \(v\). It is an actual invariant tensor state in the complete twisted-circle span. The established identities give

\[
\Theta_m(u,v)=\mathsf S(\mathcal H_m(u,v;0)),
\qquad
D_m\mathcal H_m(u,v;0)
=\sum_d (D_mu)_d\circ D_mv.
\tag{19}
\]

Choose the actual integral labels

\[
u=D_m^{-1}\omega,
\qquad v=D_m^{-1}T\omega,
\qquad
\boxed{\Psi_m=\frac1m\Theta_m(u,v).}
\tag{20}
\]

For an explicit expression that retains the scalar correction, they are

\[
u=m^2\omega-\kappa_m\mathbf1,
\qquad
v=m^3T\omega+2m^2(m-1)\omega+2\kappa_m\mathbf1.
\tag{21}
\]

The first equality follows from the stress transformation. To obtain the second, differentiate actual coordinate covariance on \(Y(\omega,z)\mathbf1\):

\[
D_mT\omega
=m^{-3}\bigl(T\omega-2(m-1)\omega-2m\kappa_m\mathbf1\bigr).
\]

Thus (21) does not discard a nonprimary or vacuum term.

Equations (7), (19), and (20) prove the full-state return and its action:

\[
\Psi_m=\iota_m(\mathfrak d)\in U\cap O_g^{\rm circ}(\mathcal T),
\qquad
\boxed{o_g(\Psi_m)=o_G(\mathfrak d)=-2\mathcal J.}
\tag{22}
\]

Here \(O_g^{\rm circ}\) denotes the actual twisted-circle span used in (18); any enlarged full twisted presentation still kills \(\Psi_m\). Reduction of (22) and (14) gives

\[
\boxed{
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
o_g(\Psi_m)
\begin{pmatrix}i_R&i_S\end{pmatrix}
=\begin{pmatrix}I&I\\I&2I\end{pmatrix},
\qquad i_R^\dagger o_g(\Psi_m)i_R=I.}
\tag{23}
\]

This is a unit source obstruction with both channels retained. Since \((G_s)_8\) is a genuine ordinary \(U\)-bottom, (23) implies

\[
\boxed{\Psi_m\notin O^{\rm pres}_0(U)+\pi U,}
\tag{24}
\]

although \(\Psi_m\) is an actual complete twisted circle. Therefore this finite charge-selected bottom is a valid detector for the invariant tensor algebra, but not for the full twisted-circle quotient returning to the original seed presentation. The single-slot lift (6) consequently does not send all original circles into ordinary \(U\) circles. The obstruction is not cured by having all ordinary invariant-field outputs present; the missing relations are the noninvariant Fourier-field circles in (18).

## Infinite divided return on the true twisted bottom

The other natural candidate is the genuine bottom of the whole twisted module, rather than one selected charge component. It retains (9), but its actual divided Möbius action cannot have a finite quotient retaining that bottom.

On the twisted module put

\[
\mathsf T=L_{-1}^{\rm tw}=m^{-1}L_{-m},
\qquad
\mathsf E=L_1^{\rm tw}=m^{-1}L_m,
\qquad
\mathsf H=H^{\rm tw}=(H+\kappa_m)/m.
\tag{25}
\]

The supplied divided operators \(\mathsf T^{(r)},\mathsf E^{(r)}\) are integral. For example, the negative flow is the actual coordinate \(w\mapsto(w^m+t)^{1/m}\); its coefficients are integral because \(m\) is a unit. The positive flow and full scaling distributions have the same property. The ordinary commutator is \([\mathsf E,\mathsf T]=2\mathsf H\), including the original central term through \(\kappa_m\).

Let \(0\ne x\in G_h\) be in a true bottom, with \(h\ge0\). Its twisted weight \(\theta=\theta_h\) is a positive rational number in \(\mathbb Z_p\), since \(n>0\) and \(m>1\). Every positive divided \(\mathsf E^{(r)}\) kills \(x\). The integral divided Möbius identity gives the actual return

\[
\boxed{
\mathsf E^{(r)}\mathsf T^{(r)}x
=\binom{2\theta+r-1}{r}x,
\qquad
\sum_{r\ge0}\binom{2\theta+r-1}{r}t^r=(1-t)^{-2\theta}.}
\tag{26}
\]

The \(p\)-adic expansion of \(-2\theta\) has infinitely many nonzero digits: a finite expansion would be a nonnegative ordinary integer, contrary to \(-2\theta<0\). At every nonzero digit position \(j\), Lucas reduction and

\[
\binom{2\theta+p^j-1}{p^j}
=(-1)^{p^j}\binom{-2\theta}{p^j}
\tag{27}
\]

give a unit return in (26). Therefore infinitely many vectors \(\mathsf T^{(p^j)}x\) are nonzero. Their full divided torus characters are the distinct parameters \(\theta+p^j\). Finite collections of these characters are separated by binomial digit idempotents, so these vectors remain linearly independent in any quotient preserving the full divided torus and all maps in (26), provided the image of \(x\) remains nonzero.

Hence no such quotient can be finite-dimensional. This is an explicit infinite family of actual unit returns, rather than an appeal to the earlier abstract finite-module criterion. It applies already to the twisted seed vacuum, as well as to each true higher-layer bottom.

The first unit can occur arbitrarily late in this source family. On the twisted vacuum put

\[
a=v_p\bigl(2n(m^2-1)\bigr).
\]

All coefficients in (26) with \(0<r<p^a\) vanish modulo \(p\), while the coefficient at \(r=p^a\) is a unit. For instance \(m=1+p^b\) makes \(a\) unbounded as \(b\) grows. Thus a fixed finite range of divided returns cannot establish finite closure even on these actual permutation sources.

## Remaining construction

The exact new finite object in (12) is an ordinary invariant-algebra bottom with a complete state action. The explicit full twisted circle (20) prevents its descent to the original level-zero presentation. The genuine full twisted bottom does descend after (6), but preserves precisely the seed detector and has the infinite divided-return family (26).

A new jointly faithful detector must therefore add a new actual seed subquotient or a different action that changes these source facts while retaining every required relation. Neither canonical unit permutation transport, full-mode truncation of the regular vacuum module, nor selection of a higher charge bottom provides it. No global impossibility of a faithful finite carrier is asserted.

The new algebraic check verified (16) from the three displayed normal-order formulas and checked (21) by applying the coordinate transformation. The previous return matrix (14) was used as an accepted result, without reauditing it. No family divisibility test or unchanged-result audit was performed.
