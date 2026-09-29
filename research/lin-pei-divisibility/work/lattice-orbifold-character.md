# Cyclic character parity obstruction

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note tests whether exact scalar cyclic-trace covariance and positive ordinary-character coefficients can force the remaining seed parity. They cannot, even after fixing every nontrivial trace to one from an actual lattice action.

## Result and scope

There is an actual rank-72 lattice and type-zero order-four action with multiplicities

\[
(r,t,s)=(0,24,24),\qquad N=\sqrt2E_8^3.
\]

Starting with its exact sixteen cyclic traces, a constant perturbation of the untwisted identity trace preserves:

* Every exact \(\mathrm{SL}_2(\mathbb Z)\) trace transformation and all nontrivial traces.
* Nonnegative integral coefficients of all sixteen formal ordinary-character series.
* The unit vacuum, positive lowest weights of the other components, canonical grade congruences, and contragredience.
* The same modular matrices, associated Verlinde fusion rules, and quantum-dimension ratios equal to one.
* The known divisibility by twenty-four of the seed's distinguished coefficient.

Nevertheless its formal canonical orbifold coefficient at weight three is two modulo four, violating the divisor required at \(n=3\).

This is an obstruction to deriving the missing parity from the listed character constraints. The perturbed datum is not asserted to come from a lattice or VOA. No preservation of operator products, Heisenberg charge refinements, or Virasoro-primary positivity is claimed.

## Actual baseline

Use the reviewed Leech construction in [the order-four example](lattice-order-four-shift.md#actual-example-without-an-odd-minus-one-pairing). The Leech lattice contains primitive orthogonal complementary lattices \(\sqrt2E_8\) and \(BW_{16}\), as recorded in [Höhn–Mason, Section 4](https://arxiv.org/html/1505.06420v3#S4). A fourvolution \(J_{16}\) of \(BW_{16}\), with \(J_{16}^2=-1\), acts trivially on its discriminant group by [Chen–Lam, Section 4.2.2](https://arxiv.org/html/2103.07035v1#S4.SS2.SSS2). Thus

\[
\nu_0=(-1,J_{16})
\]

preserves the glue and acts on the Leech lattice with \((r,t,s)=(0,8,8)\). Its standard lift has order four and twisted lowest weight \(5/4\), hence type zero.

Take the tensor product of three copies:

\[
L=\Lambda_{24}^{\perp3},\qquad
g=\widehat\nu_0^{\otimes3},\qquad c=72,
\qquad \rho_g=15/4.
\]

The square has fixed lattice \(\sqrt2E_8^3\), moving rank 48, twisted multiplicity \(2^{12}=4096\), and twisted lowest weight three. All nontrivial twists have positive lowest weight, so the standard canonical extensions are actual VOAs in the problem's class.

Write \(T(i,j)\), with indices modulo four, for the exact canonical cyclic traces, and \(\chi_{ij}\) for the sixteen ordinary characters of the fixed VOA. The Fourier relation is

\[
\chi_{ij}=\frac14\sum_{b=0}^3e^{-2\pi ijb/4}T(i,b).
\tag{1}
\]

The seed and two untwisted twining functions are

\[
Z=T(0,0)=(j-720)^3,
\]

\[
G_1=T(0,1)=T(0,3)
=\left(\frac{\eta(\tau)}{\eta(4\tau)}\right)^{24},
\]

\[
G_2=T(0,2)=E_4(2\tau)^3
\frac{\eta(\tau)^{24}}{\eta(2\tau)^{48}}.
\tag{2}
\]

The other traces are their exact modular transforms. For a concrete \(\Gamma_0(4)\) coordinate, put

\[
t=\left(\frac{\eta(\tau)}{\eta(4\tau)}\right)^8,
\qquad u=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24}.
\]

Then \(G_1=t^3\), \(u=t^2/(t+16)\), and \(G_2=(u+16)^3\). Thus the proposed obstruction keeps these entire functions fixed, not merely their polar terms or constant coefficients.

## Constant perturbation

Define sixteen formal traces by

\[
\widetilde T(0,0)=T(0,0)+24,
\qquad
\widetilde T(i,j)=T(i,j)\quad((i,j)\ne(0,0)).
\tag{3}
\]

[EMS, the formulas following Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5), gives exact covariance

\[
T(i,j)|\gamma=T((i,j)\gamma)
\]

in this type-zero, central-charge-72 normalization. The index \((0,0)\) is a singleton orbit under the modular group, and the added constant is modular invariant. Therefore (3) preserves covariance for every matrix and every trace, including all stabilizer relations.

Applying (1) gives

\[
\boxed{\widetilde\chi_{ij}-\chi_{ij}
=6\,\delta_{i,0}.}
\tag{4}
\]

The difference is a constant in the normalized variable \(q^{L_0-3}\). Thus it adds six to the weight-three coefficient of each of \(\chi_{00},\chi_{01},\chi_{02},\chi_{03}\) and changes no other coefficient. Every ordinary coefficient is therefore nonnegative and integral for all weights, directly from the actual baseline. At the level of graded cyclic representations, this adds six copies of the regular representation of \(\mathbb Z_4\) at weight three; all nonidentity untwisted traces remain fixed.

The vacuum coefficient at \(q^{-3}\) remains one. All lowest weights remain unchanged. The added weights are integral, as required by the grade condition \(ij/4\pmod1\) when \(i=0\), and (4) is invariant under \((i,j)\mapsto(-i,-j)\).

## Full modular character datum

Write \(e(x)=e^{2\pi ix}\). The exact matrices on the sixteen character components are

\[
S_{ij,ab}=\frac14 e(-(ib+ja)/4),
\qquad
T_{ij,ij}=e(ij/4).
\tag{5}
\]

Let \(v_{ij}=6\delta_{i,0}\). Directly,

\[
(Sv)_{ij}=\frac64\sum_{b=0}^3e(-ib/4)
=6\delta_{i,0}=v_{ij},\qquad Tv=v.
\tag{6}
\]

Thus the full character-vector transformation law survives, not only the scalar seed relation. The numerical Verlinde coefficients computed from (5), corresponding to addition in \(\mathbb Z_4^2\), and the quadratic conformal-weight data are unchanged. This refers to the associated numerical fusion rules; it does not construct fusion products realizing the modified series.

For \(y\downarrow0\), positivity of all nonvacuum baseline lowest weights and the first column of (5) give

\[
\chi_{ij}(iy)\sim\frac14e^{6\pi/y}.
\]

The bounded additions in (4) do not affect that asymptotic. Hence every ratio \(\widetilde\chi_{ij}(iy)/\widetilde\chi_{00}(iy)\) still tends to one. These formal quantum-dimension limits therefore provide no additional restriction on the perturbation.

## Distinguished coefficient

The exact baseline constants are

| Trace | Constant coefficient |
| --- | ---: |
| \(Z\) | 92846400 |
| \(G_1\) | -1472 |
| \(G_2\) | -19904 |
| \(T(2,0)\) | 4096 |
| \(T(2,1)\) | -4096 |

For the last row, the exact transformation used in the reviewed order-four example gives

\[
t\big|\begin{pmatrix}1&0\\2&1\end{pmatrix}
=\frac{-16t}{t+16},\qquad
T(2,1)=\left(\frac{-16t}{t+16}\right)^3.
\]

Consequently the canonical square component has weight-three dimension

\[
\dim(X_{20})_3=(4096-4096)/2=0.
\]

Both odd twisted components are also zero at that weight, since \(\rho_g=15/4>3\). The actual canonical orbifold therefore has

\[
\dim W_3
=\frac{92846400+2(-1472)-19904}{4}
=23205888.
\tag{7}
\]

It is divisible by twenty-four. The formal canonical orbifold character is the same isotropic sum \(\sum_{i=0}^3\widetilde\chi_{i0}\), so (4) adds exactly six:

\[
\boxed{\operatorname{CT}\widetilde Z_W
=23205894\equiv2\pmod4.}
\tag{8}
\]

The Lin–Pei divisor at \(n=3\) is four. The formal seed still has distinguished coefficient \(92846424\), divisible by twenty-four, while its polynomial constant changes from \((-720)^3\) to \((-720)^3+24\), changing its residue modulo forty-eight. The formal intermediate involution coefficient similarly increases by twelve, from 46417344 to 46417356.

This identifies the missing information precisely: scalar modular covariance, the full modular character-vector constraints, positive coefficients, and quantum-dimension limits permit the wrong seed parity. A successful argument needs an additional realization constraint. The perturbed expression \(\theta_L+24\Delta^3\) has not been realized as a lattice theta series, and no VOA with seed character \(Z+24\) or extension realizing the modified ordinary-character series has been constructed.

## Independent review

The focused `formal_orbifold_review` agent checked the actual Leech action in the primary lattice sources, the exact EMS matrices and trace phases, all sixteen Fourier perturbations, the vacuum and grading conditions, and the quantum-dimension asymptotics. It independently reproduced every displayed constant and the canonical square projection. The review passed within the stated formal scope.

The companion [exact check](lattice_orbifold_character_check.py) reproduces the distinguished coefficients. Run `uv run research/lin-pei-divisibility/work/lattice_orbifold_character_check.py`. Positivity for every coefficient follows from (4) and the actual baseline, rather than from a finite truncation check.
