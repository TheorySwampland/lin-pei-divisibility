# Review of the complex cubical phase

**PASS for the globally complex case stated in the candidate.** Lacia independently checked [the theta-carry calculation](modular-complex-cubical-phase-2026-10-06.md), the half-period factors, and all its finite laws. The passage to a general real representation is not included in this review.

## Frame direction

The ideal-line frame at a lifted point $z$ maps under the ideal inclusion to the odd theta function $\theta(z)$. Its frame therefore changes by the same nonzero automorphy factor as $\theta$. The cubical section, expressed first using the actual sums of lifted arguments, has coefficient one in the resulting tensor of these frames: the quadratic exponential relating sigma and theta cancels in the third difference. Replacing those sums by reduced half-period representatives multiplies its coefficient by the product of the three pair carry factors divided by the triple carry factor. This is the direction used in the candidate, rather than its inverse. The statement is an identity of line frames and remains valid when the ideal inclusion is zero at the selected point.

For a subset with integer sums $A=\sum a$ and $B=\sum b$, put $M=\lfloor A/2\rfloor$, $N=\lfloor B/2\rfloor$, $a_0=A-2M$, and $b_0=B-2N$. Its factor is

\[
(-1)^{M+N+Na_0}\exp[-\pi i\tau(N^2+Nb_0)].
\]

In the pair-over-triple ratio, the pure $M,N$ parities vanish. The remaining parity is the three terms of the stated $\kappa$. For the exponential, $N^2+Nb_0=\lfloor B^2/4\rfloor$; its three pair contributions minus its triple contribution are one exactly when all three $b$ values are one. This proves the candidate's cube scalar, including its sign and exponential direction.

## Half-period factor

With the convention used in the candidate,

\[
\theta(1/2)=\theta_2(0),\quad
\theta(\tau/2)=i e^{-\pi i\tau/4}\theta_4(0),\quad
\theta((1+\tau)/2)=e^{-\pi i\tau/4}\theta_3(0).
\]

The complex negative weight of $(1-\alpha)(1-\beta)(1-\gamma)$ is $-4b_\alpha b_\beta b_\gamma$. Thus the cubical exponential cancels the half-period exponential for $W$ with the asserted direction. On a nonzero Euler pair, each of the three nontrivial complex multiplicities is the total dimension $N\equiv0\pmod8$ minus one complex sign weight divisible by four. Each multiplicity is therefore divisible by four, so the residual $i$ factor is one. This establishes the scalar phase $(-1)^k$ for the specified cube lift on nonzero terms.

## Finite law

Each cube contribution to $k$ is linear in the first variable and quadratic in the second. Its second-variable polarization is the full six-term trilinear polarization of the product of its three characters. This equals the third character moment of that virtual cube; addition over the presentation gives equation (5).

On the diagonal, the three terms of $\kappa$ coincide, yielding $k(g,g)=Q(g)$. Exchanging the variables and adding gives the polarization of this same cubic diagonal, yielding equation (7). For the actual complex representation, $M(x,x,y)$ is its pair-intersection parity and vanishes, while $M(t,x,y)$ is the same parity. Thus $M$ is alternating and annihilates $t$.

It follows that $k(t,u)$ is linear. Symmetry with $k(u,t)$ follows from $Q(t+u)=Q(u)$ and $Q(t)=0$, using $N\equiv0\pmod8$. Its value at $t$ is zero. The proposed alternating form $A$ therefore exists, and its change of the specified lift gives the exact affine-shift identity (8).

Finally, with the real coordinates ordered by equal-character two-planes, the internal Clifford coefficient is $\binom{2q_p}{2}\equiv q_p$, and all cross-block coefficients are even. This gives the claimed row polarization and makes the full overlap correction identically zero. The adjusted $k$ is linear in its first variable, so it satisfies that fusion law. Its diagonal and $t$ values give the integral-weight condition. Thus it is an actual singular section for the faithful effective coordinate code, with normalized vacuum.

## Limit and next observation

No correction is required. The proof compares the actual cubical frame, unlike the uncorrected flat-cocycle commutator in [the cochain diagnostic](clifford-c2-cochain-2026-10-06.md).

One part of the general-real gluing may already follow locally: the numerical vacuum phase is defined for every pair $(t,u)$ because that Euler factor never vanishes. The restriction to $\langle t,u,v\rangle$ is complex, and the candidate's law makes this vacuum phase linear on that subgroup. Provided the common scalar theta normalization is transported through the fixed Spin identification, these restrictions therefore give one global linear vacuum functional, removable by one global alternating torsion form. This observation still does not glue the full rows at vanishing Euler pairs or prove the global overlap comparison; those require the frame/Spin transport to be specified.
