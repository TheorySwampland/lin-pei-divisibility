# A finite source for the ternary Jacobi moment

Research date: 2026-10-28. The symmetric order-three twist construction now has an explicit finite charged moment, a fixed arithmetic anomaly normalization, and a complete Ward cancellation into one actual weight-two state. These give a bounded three-primary source rather than an all-order denominator question. Its remaining integrality is not proved.

The original target remains unresolved. This note uses the actual intertwining operators and the original graded pairings of an eligible VOA, without unitarity. Its new arguments are author derivations awaiting independent review. The [source hierarchy](../input/README.md) and the [full task entry](../ENTRY.md) were reread for this batch.

## Arithmetic setting and normalization

Write

\[
f=Z_V=P_V(j),\qquad a=P_V(0),\qquad D=\dim V_n,
\qquad a\equiv D\pmod{24}.
\]

For the ternary part, the case \(3\mid n\) is automatic. The remaining case is \(3\nmid n\).

The [arithmetic specialization theorem](arithmetic-finite-presentation.md) permits replacing \(V\) by an eligible number-field VOA with the same entire character. The [global seed theorem](conformal-dvr-seed.md), and its [full coordinate enhancement](integral-coordinate-action.md), then give a conformal integral seed \(S\) with finite projective grades, all modes, integral normalized invariant form, and integral coordinate action. Localize at a prime over three and write \(R\) for the resulting DVR. Neither a perfect pairing nor an integral sewing trivialization is asserted.

The replacement can change the actual higher-genus amplitudes. The selected scalar below is unchanged because its complete evaluation depends only on \(f\). Thus choosing this arithmetic representative does not narrow the character-level target.

Put \(W=V^{\otimes3}\), \(U=W^{C_3}\), and use the type-zero labels

\[
(i,j)\in(\mathbb Z/3)^2,\qquad
q(i,j)=ij/3,
\qquad A=(1,-n),\qquad A^2=(2,n).
\]

The bare \(A\)-state \(u\) has weight

\[
h=\frac{8n}{3},\qquad A^3=0.
\]

Keep the opposite-pair, inverter, and cap conventions of the [actual Jacobi construction](jacobi-extraction.md#a-complementary-order-three-construction). The three insertions are at \(z,-z,0\), with prime-form correction \(E(2z)^hE(z)^{2h}\). Their electric row is a scalar weight-zero Jacobi function \(\Phi_{\mathrm e}\) of index \(8n\).

The [cover normalization calculation](ternary-cover-normalization.md) now fixes, in the stated geometric holomorphic cap normalization and ordered positive branch,

\[
\boxed{
\kappa_V=3^{-6n}a,
\qquad
\Phi_{\mathrm e}(\tau,0)=\kappa_V f(\tau)^3.
}
\tag{1}
\]

A residual coherent marked phase is a root of unity and hence a local unit; it must be transported consistently if another branch is used. The explicit arithmetic rescaling is

\[
\widehat\Phi_{\mathrm e}=3^{6n}\Phi_{\mathrm e},
\qquad
\widehat\Phi_{\mathrm e}(\tau,0)=af^3.
\tag{2}
\]

This is the computed integer anomaly multiplier. It does not assume that the unscaled cubic coupling is integral, and does not infer coefficient integrality from a complex rescaling.

## The finite triple return

Let

\[
U_j=M_{(0,j)},\qquad
P_j=M_{(1,j-n)},\qquad
Q_j=M_{(2,j+n)}.
\]

For the radial expansion, order the fields at cylinder positions \((-z,0,z)\), or plane positions \((y^{-1},1,y)\), where \(y=e^{2\pi iz}\). Initially use \(|q|^{1/2}<|y|<1\).

At outer weight \(w\), the three actual \(A\)-intertwiners give maps

\[
U_j[w]\xrightarrow{\;R\;}P_j[\alpha]
\xrightarrow{\;M\;}Q_j[\beta]
\xrightarrow{\;L\;}U_j[w],
\]

whose mode indices, in that order, are

\[
w+h-\alpha-1,\qquad
\alpha+h-\beta-1,\qquad
\beta+h-w-1.
\tag{3}
\]

Write

\[
\alpha=h+k/3,\qquad \beta=h+\ell/3,
\qquad k\equiv j,\quad\ell\equiv-j\pmod3.
\]

Thus \(\delta=(k+\ell)/3\) is a nonnegative integer. Define the complete return

\[
\boxed{
T_{w,\delta}
=\sum_j\ \sum_{\alpha+\beta=2h+\delta}
\operatorname{Tr}_{U_j[w]}
\left(
u_{\beta+h-w-1}
u_{\alpha+h-\beta-1}
u_{w+h-\alpha-1}
\right).
}
\tag{4}
\]

The three symbols \(u_r\) mean the intertwiners with the specified source and target modules. They are not three copies of a single ordinary endomorphism. Formula (4) retains both intermediate spaces and their original pairings when the trace is expanded in bases.

The bare cylinder power in this return is \(y^{\alpha+\beta-2w}\). Choose the prime-form phase so its leading factor is

\[
y^{-2h}(1-y^2)^h(1-y)^{2h}.
\]

It cancels the sphere-vacuum three-point function

\[
\kappa_Vy^{2h}(1-y^2)^{-h}(1-y)^{-2h}.
\]

Consequently \([q^{-3n}]\Phi_{\mathrm e}=\kappa_V\), with an uncharged leading term. No cubic normalization has been removed from (4).

## The complete charged kernel

Define the explicit rational kernel

\[
\begin{aligned}
\mathscr R_h(q,y)
={}&(1-y^2)^h(1-y)^{2h}\\
&\times\prod_{b\ge1}
\frac{
(1-q^by^2)^h(1-q^by^{-2})^h
(1-q^by)^{2h}(1-q^by^{-1})^{2h}
}{(1-q^b)^{6h}},\\
K_{N,t}={}&[q^Ny^t]\mathscr R_h.
\end{aligned}
\tag{5}
\]

The factors with negative powers of \(y\) have least degree \(-2N\) at order \(q^N\). The factors \((1-y^2)^h(1-y)^{2h}\) are expanded in nonnegative powers in the radial branch.

If \(c_{\mathrm e}(b,r)=[q^by^r]\Phi_{\mathrm e}\), direct coefficient extraction gives

\[
\boxed{
c_{\mathrm e}(0,r)
=\sum_{w=0}^{3n}
\sum_{\delta=0}^{r+6n}
K_{3n-w,r+2w-\delta}\,T_{w,\delta}.
}
\tag{6}
\]

The lower charge bound is \(r\ge-6n\). Weight-zero Jacobi inversion gives the upper bound, so

\[
c_{\mathrm e}(0,r)=0\quad\text{if }|r|>6n.
\tag{7}
\]

The selected moment is therefore the finite actual scalar

\[
\boxed{
\mathcal M_{\mathrm e}
=\sum_{r=1}^{6n}r^2
\sum_{w=0}^{3n}
\sum_{\delta=0}^{r+6n}
K_{3n-w,r+2w-\delta}\,T_{w,\delta}.
}
\tag{8}
\]

It only uses \(w\le3n\), \(\delta\le12n\), and intermediate original seed grades \(k+\ell\le36n\). Individual coefficients in (5), individual returns in (4), and individual charged coefficients in (6) need not be integral. The arithmetic problem concerns the complete sum (8).

### A visible OPE source

At the extreme charge, only the two bare intermediate ground lines occur:

\[
\boxed{
c_{\mathrm e}(0,-6n)
=\sum_{w=0}^{3n}(-1)^{3n-w}
\binom{h}{3n-w}S_w,
\qquad S_w=T_{w,0},\qquad S_0=\kappa_V.
}
\tag{9}
\]

Only \(j=0\) contributes to \(S_w\). The middle map is the actual cubic ground coupling \(\kappa_V\). The other two maps retain the original outer grade-\(w\) coevaluation; their composition is not a projector merely because its intermediate lines are one-dimensional.

For example, write \(\zeta=e^{2\pi i/3}\). The canonical twisted-module ground functional from the cover \(t^3=x\) satisfies

\[
\ell\!\left(\sum_{C_3}a\otimes b\otimes c\right)
=\frac{B(a,[b,c])}{27(\zeta-\zeta^2)}
\tag{10}
\]

for weight-one currents. For weight-two primaries it is

\[
\ell\!\left(\sum_{C_3}a\otimes b\otimes c\right)
=-3^{-8}B(a,b_1c).
\tag{11}
\]

These follow by placing the three lifted insertions at \(1,\zeta,\zeta^2\), multiplying their local factors \(\zeta^j/3\), and using the ordinary sphere three-point function. Translating \(\ell\) into the right skew-creation map contributes \((-1)^w\), for the branch \(Y_g(v,e^{\pi i}z)\). Both orientations and the middle coupling are retained in (9); there is no replacement by a positive norm square.

Thus \(S_3\), or \(S_6\) in the current-free case, already contains actual seed multiplication. The powers of three in (10)–(11) cannot be cleared by citing ordinary seed mode closure. The full moment nevertheless has a much stronger cancellation, as follows.

## Complete Ward cancellation

Define the actual fused weight-two state by the analytically continued opposite-point product

\[
v_2=[z^2]\left(
(-2)^hz^{3h}Y(u,z)Y(u,-z)u
\right)\in U_0[2],
\tag{12}
\]

with the fixed triple branch and vacuum coefficient \(v_0=\kappa_V\mathbf1\). This expression resums its local intermediate channel. Formula (8) supplies a finite actual-intertwiner realization of the scalar obtained from it.

The Virasoro commutator gives

\[
\boxed{
L_2v_2=3h\kappa_V\mathbf1=8n\kappa_V\mathbf1,
\qquad
B(\omega_W,v_2)=8n\kappa_V.
}
\tag{13}
\]

For completeness, the derivative part \(z_1^3\partial_{z_1}+z_2^3\partial_{z_2}\) of the Ward identity contributes \(-3hz^2\), while the primary-weight part \(3h(z_1^2+z_2^2)\) contributes \(6hz^2\), at \((z_1,z_2)=(z,-z)\). Their sum is \(3hz^2\).

Put

\[
C=\dim W_{3n}=\operatorname{CT}f^3,
\qquad
S=\sum_{b=1}^{3n}\sigma_1(b)\dim W_{3n-b},
\qquad
\mathcal B_3=C-24S=\operatorname{CT}(E_2f^3).
\]

The complete critical trace identity for the holomorphic VOA \(W\), at its original critical grade \(3n\), gives

\[
\operatorname{Tr}_{W_{3n}}o(v_2)
=\frac C{12}B(\omega_W,v_2)
=\frac{2n\kappa_V C}{3}.
\]

Keeping the prime-form contact gives the exact identity

\[
\boxed{
\mathcal M_{\mathrm e}
=\operatorname{Tr}_{W_{3n}}o(v_2)-16n\kappa_VS
=\frac{2n\kappa_V}{3}\mathcal B_3.
}
\tag{14}
\]

This also agrees with the weight-zero index-\(8n\) Jacobi moment formula. It cancels all larger denominators in the full kernel, relative to \(\kappa_V\), without asserting integrality of any separate term.

Now use the actual anomaly scale from (1), and put

\[
\widehat v_2=3^{6n}v_2,
\qquad
\mathcal J_n=3^{6n}\mathcal M_{\mathrm e}.
\]

Then

\[
\boxed{
\mathcal J_n
=\operatorname{Tr}_{W_{3n}}o(\widehat v_2)-16naS
=\frac{2n}{3}a\mathcal B_3.
}
\tag{15}
\]

The contact is an integer. Since \(\mathcal B_3\equiv a^3\pmod{24}\), the remaining condition is exactly

\[
\boxed{
\mathcal J_n\in R
\quad\Longleftrightarrow\quad
3\mid na
\quad\Longleftrightarrow\quad
3\mid nD.
}
\tag{16}
\]

This is an actual complete-source reduction with a computed normalization. It is not yet a proof of the integrality on the left.

## What the integral seed supplies

The global seed gives an integral order of ordinary mode operators and an honest ordinary trace on each finite grade. It does not supply integral lattices for the three individual twisted modules in (4). For \(3\nmid n\), a finite lattice containing the bare twisted ground cannot be stable under the unscaled conformal mode, because

\[
L_0u=\frac{8n}{3}u,
\qquad
L_1L_{-1}u=\frac{16n}{3}u.
\tag{17}
\]

Equivalently, the Barron–Dong–Mason coordinate operator has the conformal transformation

\[
\Delta_3(x)\omega
=\frac19x^{-4/3}\omega
+\frac{8n}{9}x^{-2}\mathbf1.
\tag{18}
\]

Thus applying the ordinary integral-seed theorem separately to each bare twisted sector would impose an impossible premise on the nontrivial ternary branch. Only the completed charge-zero triple or an explicit ramified-coordinate norm can remove this obstruction.

There is a sharper obstruction already in the fused state. Let \(\omega_i\) be the unscaled conformal vector in the \(i\)-th tensor factor. The state \(\widehat v_2\) is cyclically invariant. Equation (13) therefore gives

\[
\boxed{
B(\omega_i,\widehat v_2)=\frac{8na}{3}
\quad(i=1,2,3),
\qquad
B(\omega_W,\widehat v_2)=8na.
}
\tag{19}
\]

The three-leg sum is integral, but each leg retains exactly the possible denominator three. Since all \(\omega_i\) belong to the tensor seed, even the assertion

\[
\widehat v_2\in(S^{\otimes3})_2^\#
\]

would already imply the ternary target. It cannot be silently inserted as a consequence of integral coordinate action or good reduction of the tail curve.

The [good equianharmonic model](ternary-cover-normalization.md) has three distinct integral nonzero two-torsion attachment points. Their attachment coordinates nevertheless have nonunit tangent scale at three. Good reduction of the curve and tameness of the marked points therefore do not remove (19). The [derived node carrier](integral-nodal-source.md) can retain the evaluation and its nonzero coboundary together; a linking-pairing interpretation on the full weight-two discriminant complex would need that coboundary to vanish first.

### A weaker finite-mode evaluation criterion

Full dual-state membership is stronger than the closedness needed after restriction to the actual mode carrier. Let

\[
P=(S^{\otimes3})_{3n},\qquad b=\widehat v_2.
\]

For the finite carrier \(F_{3n}\) and its complete OPE map \(f_1\) from the [derived node construction](integral-nodal-source.md), evaluation by \(b\) is closed on that carrier precisely when

\[
\boxed{
B(b_1P,P)\subseteq R,
\quad\text{equivalently}\quad
b_1P\subseteq P^\#.
}
\tag{20}
\]

Indeed, the full evaluation has coboundary \(\psi_b(m)=B(m,b)\bmod R\); its restriction is closed when \(\psi_b\circ f_1=0\), and the complete adjoint identity identifies this with (20). This condition does not require the three individual stress pairings in (19) to be integral.

Consequently, (20) is a genuine weaker interface for the actual Jacobi state. It allows the evaluation to descend to the finite mode carrier while retaining the marked trace residue. It still does not make the trace integral: \(P\to P^\#\) is not an endomorphism of \(P\), and its original coevaluation can retain a denominator. Neither (20) nor a norm primitive annihilating its marked residue has been proved for \(b\) here.

## The cyclic norm test

One tempting characteristic-three mechanism uses the fact that the multiplicative configuration \((1,y,y^{-1})\) is cyclically permuted by translation by \(y\) on \(\mu_3\), where \((y-1)^3=0\). This is the same order of jet as the selected second moment. It does not give a scalar fixed-locus relation for the electric row.

Cyclic reordering of the actual triple-intertwiner trace shifts its outer simple-module label by \(A\):

\[
x\longmapsto x-A.
\tag{21}
\]

The electric set \(\{(0,j)\}\) is taken to the other two flux rows. Its cyclic trace norm is \(\sum_i Z_{i,0}\), which is not a scalar modular row.

More generally, for \(3\nmid n\), no nonzero vector in the type-zero character representation is both invariant under this label translation and trivial under modular \(T\). A \(T\)-trivial vector is supported on the isotropic labels \(q(x)=0\). On an affine \(A\)-orbit,

\[
q(x+tA)=q(x)+tB(x,A)+t^2q(A),
\qquad t\in\mathbb F_3,
\]

and \(q(A)=-n/3\ne0\). The resulting nonzero quadratic polynomial cannot vanish at all three values of \(t\). Hence each orbit leaves the \(T\)-trivial support, forcing an invariant vector on it to vanish.

This is distinct from the two oppositely moving point pushes used to construct \(\Phi_{\mathrm e}\); those do cancel after the prime-form correction. A proof using the characteristic-three cyclic collision must retain the three-sector relation rather than assume that the electric scalar row is fixed.

The [ternary Tate construction](ternary-tate-source.md) supplies a genuine complete-OPE discriminant class with the same scalar residue as (15). Its equality with the Jacobi residue is a scalar comparison; an intertwiner-chain identification or an integral norm primitive has not been established. The ordinary cyclic tensor trace preserves the fixed-diagonal obstruction instead of annihilating it.

## Remaining arithmetic task

The finite object to control is (8), with the explicit normalization \(3^{6n}\). Its complete OPE and descendant cancellation is already (15), so a proof need not make the individual principal coefficients, returns, or fused state integral.

A sufficient next result is an actual integral norm or trace identity for \(\operatorname{Tr}_{W_{3n}}o(\widehat v_2)\), retaining the three stress contacts (19) and the sector shift (21). The weaker finite-mode condition (20) gives an alternative entry into the marked carrier without imposing full dual-state membership. The original integral seed and holomorphic critical trace identity have reduced the problem to a single bounded residue. They have not yet supplied the required cancellation of that residue.
