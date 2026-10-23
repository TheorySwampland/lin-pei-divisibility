# Möbius residue comparison

Status: an integral weighted sum of the canonical resonant currents transforms exactly to the first selected smoothing coefficient together with a specified Cauchy pole at the exchanged node. The coordinate map changes the sewing channel and retains both node contributions. It does not identify the resonant class with the full periodized Ward chain or prove its vanishing. Written 2026-10-23.

## The weighted canonical current

The [entry](../ENTRY.md) was read in full. Use the actual canonical residue chains \(\mathcal R_{n,k}\) from [derived node comparison](derived-node-comparison.md#opposite-euler-and-the-surviving-residue), with

\[
v=x-1,\qquad Q=ab,
\qquad 0\le k<n.
\]

For each homogeneous \(p\in A_n\), take the integral weighted combination

\[
\mathcal R_n^{\mathrm{diag}}
=(-1)^n\sum_{k=0}^{n-1}b^k\mathcal R_{n,k}.
\tag{1}
\]

Every summand remains an actual regular-node current chain. Its state-valued current coefficient is

\[
\boxed{
\mathscr J_p(x)
=(-1)^nQ^n x^{-1}v^{2n}
e^{L_1/v}p\,dx.
}
\tag{2}
\]

The exponential is the finite sum of the supplied divided operators \(L_1^{(k)}\). Its apparent negative powers clear because \(L_1^np=0\). The identity (2) takes place over \(R[a,b]\); it does not specialize \(b\) to a unit or divide by a smoothing parameter.

The same weighting makes each selected node endpoint exactly \(Q^nd_n\) after canonical coevaluation. Indeed, the \(k\)-th endpoint before weighting has coefficient \(a^nb^{n-k}\lambda_{ik}\), and the accepted annihilator identity is \((-1)^n\sum_{i,k}\lambda_{ik}=d_n\).

## Exact change of coordinate

Set

\[
z=\phi(x)=\frac{x}{x-1},
\qquad \phi'(x)=-v^{-2}.
\tag{3}
\]

For a state-valued current coefficient, the Möbius pushforward on the overlap has the operator

\[
\boxed{
\mathcal U_\phi(x)
=(\phi'(x))^{L_0-1}e^{-L_1/v}.
}
\tag{4}
\]

This is the ordinary field-coordinate transformation followed by the differential factor \(dx/dz\). One can derive it from the Möbius field identity, or check it on a primary state and its translation descendants. The factor \((-1)^{L_0}\) is integral because conformal weights are integers, and the positive-coordinate exponential uses divided powers already present in the coordinate model. Thus (4) introduces no integer denominators.

Applying (4) to (2) cancels the two finite positive-coordinate exponentials before the grading factor acts. Since \(p\) has weight \(n\),

\[
\begin{aligned}
\mathcal U_\phi(x)
\bigl((-1)^nQ^n x^{-1}v^{2n}e^{L_1/v}p\bigr)
&=(-1)^nQ^n x^{-1}v^{2n}
(-v^{-2})^{n-1}p\\
&=-Q^n x^{-1}v^2p.
\end{aligned}
\]

Using \(v=(z-1)^{-1}\) and \(x=z/(z-1)\), this is the exact current identity

\[
\boxed{
\phi_*\mathscr J_p
=-\frac{Q^n}{z(z-1)}p\,dz
=Q^n\left(\frac pz-\frac p{z-1}\right)dz.
}
\tag{5}
\]

The first term in (5) is precisely the selected first smoothing coefficient of the actual periodized current \(J_n(p)\): the [periodization formula](ward-linking-comparison.md#an-actual-global-current-for-the-selected-collision) gives \([Q^n]J_n(p)=z^{-1}p\,dz\). The second term is an actual polar current at the exchanged mark. It cannot be dropped when comparing current chains or their scalar functionals.

For a coefficient module with local coordinate \(t=z-1\), the two terms in (5) have the explicit combined action

\[
Q^n\left(
\sum_{j\ge0}(-1)^j p_j-p_{-1}
\right).
\tag{6}
\]

The sum is finite on each homogeneous input. At \(z=0\), the same current has expansion \(Q^n(z^{-1}+1+z+\cdots)p\,dz\); on an input vacuum its residue creates \(Q^np\). These are actual creation and singular-product terms, not scalar corrections assigned after tracing.

## The sewing channel changes

The three distinguished points transform as

\[
(x=0,x=\infty,x=1)
\longmapsto(z=0,z=1,z=\infty).
\tag{7}
\]

Thus the old origin becomes the outgoing point at infinity, while the old output node becomes the new mark at one. The local coordinate maps are explicit:

\[
\begin{array}{c|c}
\text{old local coordinate}&\text{new local coordinate}\\
\hline
x\text{ at }0&z=-x/(1-x)\\
u=1/x\text{ at }\infty&z-1=u/(1-u)\\
t=x-1\text{ at }1&1/z=t/(1+t).
\end{array}
\tag{8}
\]

Every map has unit linear coefficient and integral Taylor coefficients. Their positive-coordinate state operations are finite on every selected state. Passing between the incoming and outgoing module at infinity also uses the existing contragredient pairing; it is not an identification of two incoming vacuum labels.

In particular, (3) is not an automorphism of the old Tate normalization preserving its paired nodes \(\{0,\infty\}\). It sends that pair to \(\{0,1\}\). Equation (5) is an actual genus-zero coordinate comparison, but extending it across a fixed genus-one sewing must include the exchanged node and the corresponding module-coordinate transport. The explicit state comparison in [resonant Ward comparison](resonant-ward-comparison.md) retains those terms.

The full periodized seed is also not obtained merely by (3). Its highest-weight coefficient is \(z^{2n}(z-1)^{-2n-1}p\), whereas (5) has highest-weight coefficient \(-p/(z(z-1))\). As sections of the highest-weight density line, the latter has two simple poles; the former has a pole of order \(2n+1\). A Möbius change preserves these pole multiplicities. Thus no direct coordinate equality with that full seed can hold before introducing additional current relations or sewing terms. This does not obstruct the first-smoothing comparison (5).

## The unweighted correction is also integral

For completeness, applying the same coordinate map to the unweighted canonical current gives

\[
\boxed{
\phi_*\left((-1)^na^nb^nx^{-1}v^{2n}
e^{L_1/(bv)}p\,dx\right)
=-a^n\sum_{k=0}^{n-1}
\frac{b^{n-k}(b-1)^k}{z(z-1)^{k+1}}
L_1^{(k)}p\,dz.
}
\tag{9}
\]

To prove it, combine the exponentials in (4) to \(e^{(b^{-1}-1)L_1/v}\), apply the grading factor separately to each descendant, and cancel the apparent powers of \(b^{-1}\). All coefficients in the final finite expression belong to \(R[a,b]\).

Its pole at \(z=0\) has residue state

\[
a^n\sum_{k=0}^{n-1}
(-1)^k b^{n-k}(b-1)^k L_1^{(k)}p,
\tag{10}
\]

and the remaining polar terms are at \(z=1\). The partial-fraction identity

\[
-\frac1{z(z-1)^{k+1}}
=\frac{(-1)^k}{z}
+\sum_{j=1}^{k+1}\frac{(-1)^{k-j}}{(z-1)^j}
\tag{11}
\]

gives each correction explicitly. Formula (9) explains why an unweighted comparison retains descendant terms. The integral weighting (1) removes them in the transformed current and yields the simpler exact comparison (5).

The new positive result is the actual coordinate identity (5), with its exchanged module channel and retained second pole. It supplies a concrete bridge to the first periodized smoothing term. Identifying the full derived sewing classes, or proving the selected fractional value vanishes, requires the additional state and scalar comparison; neither follows from the coordinate identity alone.
