# Order-four transgression of the actual sphere primitive

Research date: 2026-10-28. The actual integral sphere relation \(dh_n=c_n-Dc_0\) admits a genuine \(C_4\) fourth-power homotopy with four explicit correction chains. Its final correction is \(h_n^{\otimes4}\). On the remaining odd-\(n\), even-\(D\) branch, the selected cyclic trace extends through the first three rotation equations, while the fourth equation has the exact obstruction
\[
a_n=nq(t)=\frac{n^2D^2}{24}=\frac D4\pmod R.
\]
The endpoint tensor difference is already an integral boundary. The obstruction is the failure of the selected evaluator to extend across that boundary; it is not a nonzero source homology class that characteristic-zero holomorphicity can kill. The [companion reflection and Wu calculation](dyadic-sphere-wu.md) shows that integral characteristic choices, including the conformal vector, cannot remove the residual half-class.

These are author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. The arithmetic seed and source conventions are those of [the sphere construction](holomorphic-vacuum-nullhomotopy.md) and [the genuine Tate operation](dyadic-tate-source.md). No perfect seed, simple reduction, integral smoothing theorem, or universal unitarity is assumed.

## The retained sphere source

Work at a dyadic prime of the character-preserving arithmetic representative. Let \(R\) be the DVR, \(K\) its fraction field, and \(S\) the conformal seed after its even replacement. Put \(P=S_n\), \(D=\operatorname{rank}_R P\), and \(M=S_2\). The two-point sphere chain has
\[
C_0=S^\vee\otimes_R S,\qquad
d(z^m u\otimes\varphi\otimes w)
=\varphi\otimes u_mw-(\varphi\circ u_m)\otimes w.
\tag{1}
\]
This is the integral residue formula used in [the sphere note](holomorphic-vacuum-nullhomotopy.md#a-finite-sphere-primitive-with-the-original-dual). The underlying complex chiral construction is described by [Cardoso–van Ekeren–Guzman–Heluani, arXiv:2408.06444v1, §4](https://arxiv.org/html/2408.06444v1#S4). Their rationality vanishing theorem concerns complex chiral homology, not an arithmetic quadratic evaluator.

For a basis \(u_i\) of \(P\) and its literal linear dual \(\varphi_i\), retain
\[
c=\sum_i\varphi_i\otimes u_i,\qquad
v=Dc_0=D(\varphi_0\otimes\mathbf1),\qquad
h=\sum_i z^{-1}u_i\otimes\varphi_i\otimes\mathbf1,\qquad dh=c-v.
\tag{2}
\]
The homological degrees of \(c,v,h\) are \(0,0,1\). Under the original invariant pairing, the \(\varphi_i\) correspond to the original dual-lattice states \(u^i\). Thus (2) retains the inverse-Gram coevaluation. Each term of \(h\) has total global degree zero; \(n\) below is an insertion normalization, not its Euler eigenvalue.

Let \(I\) denote the small free chain complex on these symbols with differential (2). Sending its symbols to the actual expressions is a chain map into the sphere complex. The tensor calculations below are integral calculations on \(I^{\otimes4}\), followed by this chain map. They do not assert that the entire arithmetic sphere complex is freely contractible.

## Four explicit rotation corrections

Write a tensor word by concatenation. Let \(g\) be left cyclic permutation with the Koszul sign:
\[
g(x_1x_2x_3x_4)
=(-1)^{|x_1|(|x_2|+|x_3|+|x_4|)}x_2x_3x_4x_1,\qquad
N=1+g+g^2+g^3.
\tag{3}
\]
The complete correction chains are
\[
\begin{aligned}
K_1&=hccc+vhcc+vvhc+vvvh,\\
K_2&=hcch+vhch+vvhh,\\
K_3&=hchh+hhhc+hhvh+vhhh,\\
K_4&=hhhh.
\end{aligned}
\tag{4}
\]
Their internal degrees are \(1,2,3,4\). Expansion using \(dh=c-v\) gives
\[
\boxed{
\begin{aligned}
dK_1&=c^{\otimes4}-v^{\otimes4},\\
dK_2&=(g-1)K_1,\\
dK_3&=-NK_2,\\
dK_4&=(g-1)K_3,\\
NK_4&=0.
\end{aligned}}
\tag{5}
\]
The final line retains \(g(hhhh)=-hhhh\): the first odd factor crosses three odd factors.

These formulas can be constructed by the ordinary contraction of the tensor interval toward \(v^{\otimes4}\). On one factor put \(\pi(c)=\pi(v)=v\), \(\pi(h)=0\), and \(H(c)=h\), \(H(v)=H(h)=0\). On four factors use
\[
H_4=\sum_{i=0}^3\pi^{\otimes i}\otimes H\otimes1^{\otimes(3-i)},
\qquad dH_4+H_4d=1-\pi^{\otimes4}.
\tag{6}
\]
Then
\[
K_1=H_4(c^{\otimes4}),\quad
K_2=H_4((g-1)K_1),\quad
K_3=-H_4(NK_2),\quad
K_4=H_4((g-1)K_3).
\tag{7}
\]
No averaging or division by two or four occurs. The contraction is defined on the small free interval source; the identities (5) map to the actual sphere chains.

For precision, use the cyclic resolution with group degree \(p\), internal homological degree \(q\), total degree \(q-p\), and differential
\[
\mathscr D=d+(-1)^q\delta,\qquad
\delta=
\begin{cases}
g-1,&p\text{ even},\\
N,&p\text{ odd}.
\end{cases}
\tag{8}
\]
Place \(K_j\) in bidegree \((j-1,j)\). Then (5) is exactly
\[
\boxed{\mathscr D(K_1+K_2+K_3+K_4)
=c^{\otimes4}-v^{\otimes4}.}
\tag{9}
\]
This is a genuine \(C_4\) homotopy-fixed chain, using the nonnegative part of its periodic resolution; it also maps into the complete Tate total complex. It is not the inflated order-two action on two blocks. Symmetry-coherent chains and quadratic evaluators are distinct objects in the symmetric and quadratic construction; compare [Ranicki, *The algebraic theory of surgery II*, §1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ats12.pdf). Here every correction is explicit.

## The cyclic trace retains a vacuum endpoint contact

The equal-grade degree-zero source maps to \(\bigoplus_r\operatorname{End}_R(S_r)\), by \(\varphi\otimes u\mapsto(w\mapsto\varphi(w)u)\). On grades zero and \(n\), take the actual cyclic contraction
\[
\chi_4(X_1\otimes X_2\otimes X_3\otimes X_4)
=\operatorname{Tr}_{S_0\oplus P}(X_1X_2X_3X_4).
\tag{10}
\]
Its endpoint values are
\[
\boxed{
\chi_4(c^{\otimes4})=D,\qquad
\chi_4(v^{\otimes4})=D^4,\qquad
\chi_4(\text{mixed }c,v\text{ word})=0.}
\tag{11}
\]
Mixed products vanish because the vacuum and critical projectors have disjoint support. The sphere relation is \(c\simeq Dc_0\), so the vacuum value \(D^4\) must be retained.

The contraction (10) is integral and cyclically invariant. Its quarter defines the selected degree-zero functional
\[
F_0=\frac n4\chi_4\pmod R.
\tag{12}
\]
Its value on (9) is
\[
\boxed{\Delta_n=\frac{n(D-D^4)}4\bmod R
=-\frac n2\binom D2\bmod R.}
\tag{13}
\]
The second equality uses \(4\mid D^4-D^2\). Thus \(\Delta_n\) is always a half-class. It is the rank contact of the actual cyclic contraction.

Now restrict to the remaining branch
\[
n\text{ odd},\qquad D\text{ even}.
\tag{14}
\]
This includes the odd-\(n\) branch left after \(\mathcal T_2=nD^2/12\in R\). Then \(nD^4/4\in R\), and [the Tate comparison](dyadic-tate-source.md#the-full-quadratic-obstruction-is-recovered) gives
\[
\boxed{
F_0(c^{\otimes4})=\Delta_n=\frac{nD}4
=\frac D4=\frac{n^2D^2}{24}=a_n=nq(t)\pmod R.}
\tag{15}
\]
The original fixed quadratic operation remains \(q_{\mathrm{cyc}}(x)=x^2/24\), evaluated at \(x=nD\). Equation (15) identifies its selected value with (12) only under (14). Outside that branch it can have order eight, and (13) does not replace the full obstruction.

## The obstruction survives the complete fourth relation

A degree-zero cocycle extending (12) would require functionals \(F_j\) on internal degree \(j\) satisfying the equations below. In the complete Tate totalization, the additional incoming norm equation is already satisfied: \(F_0N=n\chi_4=0\) in \(K/R\), because the cyclic contraction is integral.
\[
\begin{aligned}
F_0d&=F_1(g-1),\\
F_1d&=-F_2N,\\
F_2d&=F_3(g-1),\\
F_3d&=-F_4N.
\end{aligned}
\tag{16}
\]
Under (14), write \(a=a_n\), so \(2a=0\). The first three equations are solvable on the small source. One explicit choice is:

| Functional | Words assigned \(a\) |
| --- | --- |
| \(F_1\) | \(hccc,\ cchc\) |
| \(F_2\) | \(hhcc\) |
| \(F_3\) | \(hhch\) |

Assign zero to every other basis word in the relevant degree, including every word containing \(v\). Expanding \(dh=c-v\) and the Koszul action verifies the first three equations of (16). Reversing a sign does not change a value because \(2a=0\). These are correction functionals on the small source; their existence is not an assertion of descent to a global arithmetic sewing evaluator.

For every solution of those three equations, the complete ladder gives
\[
\begin{aligned}
a&=F_0(c^{\otimes4}-v^{\otimes4})=F_0dK_1\\
 &=F_1(g-1)K_1=F_1dK_2\\
 &=-F_2NK_2=F_2dK_3\\
 &=F_3(g-1)K_3=F_3dK_4.
\end{aligned}
\tag{17}
\]
But \(NK_4=0\), so the fourth equation requires
\[
\boxed{a=F_3d(h^{\otimes4})=-F_4N(h^{\otimes4})=0.}
\tag{18}
\]
For the displayed correction functionals, the value comes from the \(hhch\) term of \(d(hhhh)\). Conversely, if \(a=0\), all the functionals can be zero on this small source. Therefore, under (14),
\[
\boxed{\text{the selected evaluator extends over the complete small }C_4
\text{ source}\quad\Longleftrightarrow\quad a_n=0.}
\tag{19}
\]
This is a higher rotation realization of the earlier secondary obstruction at \(h\otimes h\). It constructs the correction chain while retaining the obstruction. It does not establish the existence required on the left of (19).

## Boundary and evaluator are distinct

Equation (9) already makes the endpoint difference zero in homology of the actual homotopy-fixed sphere source. The chain \(h^{\otimes4}\) is not itself a cycle: its differential is the fourth line of (5). There is no nonzero class represented by those endpoints or by \(h^{\otimes4}\) to which complex rationality can simply be applied.

The possible value (18) instead prevents the prescribed \(F_0\) from extending to a cocycle. Vanishing of generic chiral homology and existence of an integral primitive do not make an externally specified \(K/R\)-valued functional a cocycle. Extending scalars to \(K\) also loses the \(K/R\) observation.

Changing \(h\) to another integral primitive with the same endpoints leaves (13) unchanged. Any full compatible evaluator would still have to annihilate the boundary with those endpoints. The bare class \([I_P^{\otimes4}]\) in \(\widehat H^0(C_4,\operatorname{End}(P)^{\otimes4})\) still has exact order four, as proved in [the preceding Tate note](dyadic-tate-source.md#the-complete-coevaluation-has-a-canonical-cyclic-trace). The present construction adds actual creation chains and a nonzero vacuum endpoint; it never asserts bare norm-nullity.

## Reflection and the conformal characteristic term

The [companion note](dyadic-sphere-wu.md) constructs a reflection correction for \(K_1\). For Koszul reversal \(\rho\), its two-\(h\) chain \(Q_\rho\) satisfies
\[
dQ_\rho=(\rho-1)K_1,\qquad(\rho+1)Q_\rho=0.
\tag{20}
\]
A dihedral evaluator would restrict to (16), so reflection does not remove (18). Pure tensor reversal is distinct from inherited \(B\)-adjoint reflection on \(\operatorname{End}(P)\), which need not preserve this integral order.

The even replacement has
\[
M=R\omega+2S_{\mathrm{old},2},\qquad
B(M,M)\subseteq2R,\qquad B(m,m)\in4R.
\tag{21}
\]
Every \(w\in M\) is therefore an integral characteristic vector. Write \(w=r\omega+2s\). The actual critical trace gives
\[
\frac n2\operatorname{Tr}_{V_n}o(w)
=\frac{r n^2D}{2}+n\operatorname{Tr}_{V_n}o(s)\in R
\qquad\text{if }2\mid nD.
\tag{22}
\]
The last trace is integral on the old critical seed. The conformal choice \(w=\omega\) contributes \(n^2D/2\), integral on the residual branch. Thus integral characteristic refinements do not change the selected half-class once the primary parity condition holds.

Choosing the dual characteristic covector \(w=\tau\) can formally set its quadratic value at \(t\) to zero. Its mandatory Ward contact is
\[
\frac n2\operatorname{Tr}_{V_n}o(\tau)
=\frac{n^2D^2}{24}=a_n\pmod R.
\tag{23}
\]
It restores the deleted value. The companion realizes this shift as an evaluator on the actual square source plus the linear sphere chain, rather than only changing an abstract quadratic form.

## The cleared holomorphic recursion retains its scalar

The [finite holomorphic relation](holomorphic-trace-source.md) supplies actual integral operators \(X_{i,s}=s(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s})\) on \(P\), with
\[
\sum_{i,s}X_{i,s}=\alpha nI_P,\qquad0\ne\alpha\in R.
\tag{24}
\]
Its cyclic fourth power has selected contraction
\[
\chi_4\left[\left(\sum_{i,s}X_{i,s}\right)^{\otimes4}\right]
=\operatorname{Tr}_P\left(\sum_{i,s}X_{i,s}\right)^4
=\alpha^4n^4D.
\tag{25}
\]
All mixed mode products are retained. If \(\alpha\) is even, this residue modulo four is zero irrespective of \(D\bmod4\). Actual unbounded conformal Zhu torsion prevents assuming that \(\alpha\) is a dyadic unit. Direct fourth powering of (24) therefore does not divide back to the desired class.

A finer comparison with the lower-grade transfer chains could still be useful. It must provide the missing correction in (16), retaining the Ward commutator and clearing scalar. Replacing the whole interval source by an \(\alpha\)-multiple multiplies its fourth-power ladder by \(\alpha^4\), losing rather than determining the half-class when \(\alpha\) is even.

## The finite-flat sign contact

There is a precise interface with a collective residue at the unsplit divisor \(\mu_4\). Put
\[
\Lambda=R[x]/(x^4-1)=R[C_4],\qquad
\lambda_4(f)=\text{the coefficient of }x^3
\text{ in }f\bmod(x^4-1).
\tag{26}
\]
The pairing \(\lambda_4(fg)\) is perfect: in the basis \(1,x,x^2,x^3\), its matrix is the anti-diagonal identity. This is the integral collective residue for the monic divisor \(x^4-1\), without splitting it into four generic points.

Perfectness of that residue does not split its character modules. Let \(R_+\) and \(R_-\) denote the modules on which \(x\) acts by \(+1\) and \(-1\). The top source \(h^{\otimes4}\) has the latter action. Applying the standard periodic resolution of \(R_+\) to \(R_-\) gives alternate maps \(-2\) and zero, since \(N(-1)=0\). Hence
\[
\boxed{\operatorname{Ext}^1_\Lambda(R_+,R_-)
\cong\operatorname{Ext}^3_\Lambda(R_+,R_-)
\cong R/2R.}
\tag{27}
\]
This identifies the group-cohomological sign term available at the last rotation equation. It is not a claim that this term survives in total sphere homology: (9) explicitly supplies the transgression to the endpoint boundary.

An actual finite-flat representative of the first extension is
\[
0\longrightarrow R_-
\xrightarrow{\ 1\mapsto x-1\ }
R[x]/(x^2-1)
\xrightarrow{\ x\mapsto1\ }R_+
\longrightarrow0.
\tag{28}
\]
An equivariant section would have to send \(1\) to \(a(1+x)\), whose augmentation is \(2a\). It cannot equal one over the dyadic DVR. Nevertheless the coefficient-of-\(x\) residue pairing on the middle algebra has matrix
\[
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\tag{29}
\]
so it is perfect. This is the integral collision of the \(+1\) and \(-1\) characters inside \(\mu_4\). It exhibits directly why a perfect collective residue does not by itself remove the marked sign extension.

On the residual branch, (15) evaluates the sign term by \((D/2)\) times the canonical half-class in \(K/R\). The missing global operation must control this marked evaluation at the collision. Replacing the integral divisor by generic character idempotents inserts denominators; retaining the entire finite-flat algebra avoids those denominators but leaves the extension (28).

## Remaining source relation

The positive result is the finite actual cyclic homotopy (4)–(9), its exact trace contact (13), and the complete transgression (17)–(18). The quadratic observation and genuine \(C_4\) observation now meet on the same original sphere creation source. Integral characteristic corrections cannot cancel the residual value.

The missing holomorphic input is a global, integrally normalized selected sewing evaluator restricting to all four equations (16). Such a theorem would force \(a_n=0\). Cyclic and dihedral coherence alone does not supply that evaluator, and no relation proving its existence has been established.
