# Charged inserted modular transform

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) was reread in full, together with the current Next step. This note treats the actual inserted states from [the complete charge-averaged return](charged-average-state-return.md). It does not repeat the completed [vacuum-character comparison](charged-dihedral-character.md).

The main new result is a transfer of the same-charge return to an ordinary module one-point function on \(U\otimes A^R\), with its original coevaluation and **no division by two**. The inserted functions have an explicit modular representation of dimension \(3m^2\). Its reflection factor admits an integral permutation realization, but the original trace lattice sits in it with a retained dyadic index. The exact Ward residual is one specified coefficient of this inserted representation, not a vacuum character or an invariant sum.

## Actual state and polynomial coupling

Retain

\[
h=nm,\qquad N=2h,\qquad
U=(V^{\otimes m})^{C_m},\qquad
A=\bigoplus_{a\in\mathbb Z/m}M_a,\qquad M_a=U_{a,0},
\tag{1}
\]

where \(m>\max(2n,3)\) is prime. Let \(\gamma|_{M_a}=\zeta_m^a\), let \(R\) be the genuine involutive reflection of \(A\), and put

\[
\mathcal T=A\otimes A,\qquad r=1\otimes R,\qquad
J=(R\otimes R)\tau,\qquad Q=rJ=(R\otimes1)\tau.
\tag{2}
\]

Here \(\tau\) in (2) is the factor swap; the modular parameter below is also denoted \(\tau\) in the customary trace notation. The total central-charge shift of \(\mathcal T\) is \(N\).

Use the original invariant-form dual top bases

\[
x_I\in(M_1)_h\otimes(M_{-1})_h,\qquad
y^I\in(M_{-1})_h\otimes(M_1)_h,\qquad
B(x_I,y^J)=\delta_{IJ}.
\tag{3}
\]

These are primary states of even weight \(N\). For \(P=J,Q\), define the finite polynomial of actual states

\[
\begin{aligned}
\mathcal C_P(t)
&=\sum_I\operatorname{Res}_z
(1+z)^{N+t-1}Y(Px_I,z)y^I\\
&=\sum_{a=0}^{2N-1}\binom{N+t-1}{a}K_{P,a},
\qquad K_{P,a}=\sum_I(Px_I)_a y^I.
\end{aligned}
\tag{4}
\]

In particular,

\[
\mathcal C_J(N)=Z_J=Z_0,\qquad
\mathcal C_Q(N)=Z_Q=Z_2.
\tag{5}
\]

The charges of these polynomials are respectively \((0,0)\) and \((0,2)\). The second polynomial has degree at most \(3h-1\): its output has second-factor weight at least \(h\), so \(K_{Q,a}=0\) for \(a\geq3h\). No positive-weight component of either state has been discarded.

Define the actual selected functions

\[
\begin{aligned}
\Phi_{b,P}(\tau;t)
&=\frac1m\sum_{j=0}^{m-1}\zeta_m^{-bj}
\operatorname{Tr}_{\mathcal T}
\left((\gamma^j\otimes R)o(\mathcal C_P(t))
q^{L_0-N}\right),\\
e_b&=\frac1m\sum_j\zeta_m^{-bj}\gamma^j.
\end{aligned}
\tag{6}
\]

The zero mode of an inhomogeneous state is defined componentwise in its ordinary conformal grading. The earlier complete return identity is exactly

\[
\boxed{\frac{E_0}{m}
=[q^0]\left(\Phi_{0,J}(\tau;N)-\Phi_{1,Q}(\tau;N)\right).}
\tag{7}
\]

The same original top coevaluation occurs in every function in (4)–(7).

## Transfer without a half

Set

\[
\boxed{\mathcal W_Q(t)=\mathcal C_Q(t)+r\mathcal C_Q(t)
\in U\otimes A^R.}
\tag{8}
\]

For every \(b\in\mathbb Z/m\), the selected function is an ordinary module one-point function:

\[
\boxed{\Phi_{b,Q}(\tau;t)
=\operatorname{Tr}_{M_b\otimes A^R}
o(\mathcal W_Q(t))q^{L_0-N}.}
\tag{9}
\]

This includes the original insertion \(\mathcal W_Q(N)\) and the Ward insertion \(\mathcal W_Q(0)\).

**Proof.** Since both states in (8) have first charge zero, the first projector in (6) selects \(M_b\). Their second charges are \(2\) and \(-2\). Each ordinary trace on the full second factor \(A\) is zero, grade by grade, because \(m>3\). On the other hand, conjugation by \(r\) gives

\[
\operatorname{Tr}_{M_b\otimes A}r\,o(r\mathcal C_Q(t))q^{L_0-N}
=\operatorname{Tr}_{M_b\otimes A}r\,o(\mathcal C_Q(t))q^{L_0-N}.
\tag{10}
\]

The state \(\mathcal W_Q(t)\) is \(r\)-invariant. Taking its trace on the \(r\)-fixed subspace therefore gives

\[
\begin{aligned}
\operatorname{Tr}_{M_b\otimes A^R}o(\mathcal W_Q(t))q^{L_0-N}
&=\frac12\operatorname{Tr}_{M_b\otimes A}
(1+r)o(\mathcal W_Q(t))q^{L_0-N}\\
&=\frac12(0+2\Phi_{b,Q}(\tau;t)),
\end{aligned}
\tag{11}
\]

which proves (9). The two halves cancel in the exact trace identity; the inserted state used in (9) is the integral sum (8), not \((\mathcal C_Q+r\mathcal C_Q)/2\). \(\square\)

The source charge selection remains visible. In the unsymmetrized trace, a second-factor charge \(a\) is sent to \(-a-2\), so a diagonal contribution requires \(a=-1\). Consequently, for \(b\ne0\), both selected factors have weight at least \(h\), and

\[
\boxed{\Phi_{b,Q}(\tau;t)\text{ has no negative powers of }q
\quad(b\ne0).}
\tag{12}
\]

This is stronger than the lowest-weight bound of the module \(M_b\otimes A^R\) alone; it uses the actual insertion. At \(q^0\), it recovers precisely the original two charged tops. Although \(\mathcal W_Q\) can also map between other magnetic pairs, those off-diagonal blocks have zero trace and have not been removed from its state-field action.

The common physical dihedral fixed algebra does not supply (9) by character relabeling. Averaging \(\mathcal W_Q\) over the second magnetic grading kills it, since its charges are \(\pm2\). Thus projection to the common fixed algebra discards this insertion. Formula (9) instead uses the larger actual algebra \(U\otimes A^R\), in which the symmetrized state is present.

## Integral scope

The complex identity (9) has no lattice premise. Any conductor already proved for its original selected trace is unchanged by this equality.

There is a direct all-grade lattice version under the full magnetic-model premise of [the state return](charged-average-state-return.md#conductor-and-selected-scope). Suppose a normalized graded vertex order of \(A\) is stable under \(\gamma,R\), the charged top coevaluation is supplied with its actual conductor, and the original products defining (4) are integral after multiplication by \(\pi^\delta\). The example there has \(\delta=2\delta_{\mathrm{top}}\), with the actual reflected top lattice retained. For every integer \(t\), all the binomial coefficients in (4) are integers, including at negative \(t\). Hence

\[
\pi^\delta\mathcal W_Q(t)
\quad\text{is integral for every }t\in\mathbb Z.
\tag{13}
\]

The first charge projector costs no factor at two or three because \(m\) is a unit. On the second factor use the actual invariant lattice

\[
L^+=L\cap A^R,
\tag{14}
\]

not the image of a purported integral projector \((1+R)/2\). Each finite weight piece of (14) is free and full in its invariant vector space, and the zero modes of the state in (13) preserve it. Thus the trace in (9) is integral after the same clearing factor. No additional dyadic factor is spent in this proof.

A three-sector map premise sufficient for one original critical trace does not automatically supply this all-grade vertex order. Conversely, no all-grade premise is needed merely to transport that already defined critical trace through (9). The modularly transformed \(R\)-twisted module traces below require their own actual integral modules or a retained joint conductor if one wants coefficientwise arithmetic assertions about them.

## Exact Zhu-coordinate decomposition

Use the convention

\[
Y[u,z]=Y(e^{zL_0}u,e^z-1)
=\sum_{a\in\mathbb Z}u[a]z^{-a-1}.
\tag{15}
\]

Because the top inputs in (3) are primary, their Zhu weights are still \(N\). Changing variable in (4) gives

\[
\boxed{
\mathcal C_P(t)=\sum_{a=0}^{2N-1}\frac{t^a}{a!}\mathcal C_{P,a},
\qquad
\mathcal C_{P,a}=\sum_I(Px_I)[a]y^I,
\qquad
\operatorname{wt}[\mathcal C_{P,a}]=2N-a-1.}
\tag{16}
\]

Indeed \(z=e^u-1\) changes the residue in (4) into
\(\operatorname{Res}_u e^{tu}Y[Px_I,u]y^I\). The corresponding coefficients

\[
\mathcal W_{Q,a}=\mathcal C_{Q,a}+r\mathcal C_{Q,a}
\tag{17}
\]

are genuine Zhu-homogeneous states in \(U\otimes A^R\). This accounts for all ordinary-weight vacuum corrections; treating the individual ordinary-weight pieces \(K_{P,a}\) as modular forms of those weights would omit them.

The finite rational change of basis is explicit:

\[
\frac{\mathcal C_{P,a}}{a!}
=\sum_{j=a}^{2N-1}
\left[t^a\right]\binom{N+t-1}{j}K_{P,j}.
\tag{18}
\]

Equation (13) asserts integer-valued dependence on \(t\), not integrality of every monomial coefficient in (16). The coefficient denominators in (18) divide \(j!\); their actual joint conductor must be kept when the square-bracket components are used arithmetically.

For modularity, [Dong–Li–Mason, arXiv:q-alg/9703016v2, Theorem 4 and §§2, 5](https://arxiv.org/html/q-alg/9703016v2) supplies the twisted one-point law with Zhu weight. [Van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3, Theorems 2.1, 2.3, 5.13 and Proposition 5.5](https://arxiv.org/html/1507.08142v3#S5) supplies the cyclic module matrices and fixes the twining-to-twisted \(S\)-scalar to one. The regularity hypotheses hold for the cyclic fixed algebras here. These are algebraic VOA results without a unitarity premise.

## Three-component inserted carrier

Write

\[
B_R=A^R,\qquad E_R=A^{-R},
\qquad D_R^+=A(R)^+,\qquad D_R^-=A(R)^-.
\tag{19}
\]

The last two labels use the canonical type-zero action: \(D_R^+\) has integral conformal weights and \(D_R^-\) has half-integral conformal weights. The shift of these one-factor characters is \(h\). The reflection's positive twisted lowest weight and its type zero were already established in the preceding character note.

Let \(v\) lie in magnetic charge \(2\), and let \(w=v+Rv\) be Zhu-homogeneous of weight \(k\). Define

\[
x=\operatorname{Tr}_{B_R}o(w)q^{L_0-h},\qquad
y=\operatorname{Tr}_{D_R^+}o(w)q^{L_0-h},\qquad
z=\operatorname{Tr}_{D_R^-}o(w)q^{L_0-h}.
\tag{20}
\]

The full \(A\)-trace of \(w\) is zero by charge. Therefore the four ordinary \(B_R\)-module one-point functions are exactly

\[
(x,-x,y,z).
\tag{21}
\]

Applying the actual type-zero \(C_2\) module matrices to (21) gives

\[
\boxed{
\begin{pmatrix}x\\y\\z\end{pmatrix}(-1/\tau)
=\tau^k
\underbrace{\begin{pmatrix}
0&1/2&1/2\\
1&1/2&-1/2\\
1&-1/2&1/2
\end{pmatrix}}_{S_{\mathrm{ins}}}
\begin{pmatrix}x\\y\\z\end{pmatrix}(\tau),\qquad
\begin{pmatrix}x\\y\\z\end{pmatrix}(\tau+1)
=\underbrace{\operatorname{diag}(1,1,-1)}_{T_{\mathrm{ins}}}
\begin{pmatrix}x\\y\\z\end{pmatrix}(\tau).}
\tag{22}
\]

This is an inserted relation, not an inference from equal vacuum characters. It follows because the same state \(w\) belongs to the fixed VOA and is inserted in its four actual modules. In particular \(S_{\mathrm{ins}}^2=1\), so every vector (20) of odd Zhu weight is zero. For a tensor insertion, this conclusion concerns each second-factor Zhu weight separately, not every odd total weight.

For the complete two-factor state, use the first-factor cyclic modules \(U_{a,b}\). Their matrices are

\[
(S_U)_{(a,b),(c,d)}
=\frac1m\zeta_m^{-(ad+bc)},\qquad
(T_U)_{(a,b),(a,b)}=\zeta_m^{ab}.
\tag{23}
\]

For each \(\mathcal W_{Q,j}\), take the three traces on
\(U_{a,b}\otimes B_R\), \(U_{a,b}\otimes D_R^+\), and \(U_{a,b}\otimes D_R^-\), for all \((a,b)\). Denote the resulting \(3m^2\)-component vector by \(\mathbf F_j\). Then

\[
\boxed{
\mathbf F_j(-1/\tau)
=\tau^{2N-j-1}(S_U\otimes S_{\mathrm{ins}})\mathbf F_j(\tau),
\qquad
\mathbf F_j(\tau+1)
=(T_U\otimes T_{\mathrm{ins}})\mathbf F_j(\tau).}
\tag{24}
\]

The original \(\Phi_{b,Q}\) is the \(((b,0),x)\) component of
\(\mathbf F(\tau;t)=\sum_jt^j\mathbf F_j(\tau)/j!\). In particular,

\[
\boxed{
\mathbf F(-1/\tau;t)
=\tau^{2N-1}(S_U\otimes S_{\mathrm{ins}})
\mathbf F(\tau;t/\tau).}
\tag{25}
\]

The prescribed value \(t=N\) is therefore transported to \(N/\tau\); a single specialization is not a homogeneous modular form. The same original top coevaluation remains inside \(\mathcal W_Q\) on the transformed modules. It is not replaced by a coevaluation on their twisted lowest spaces.

## Integral permutation lattice

The halves in (22) have an exact integral interpretation. Set

\[
\mathsf A=2x,\qquad \mathsf B=y+z,\qquad \mathsf C=y-z.
\tag{26}
\]

Then \(S\) swaps \(\mathsf A,\mathsf B\) and fixes \(\mathsf C\), while \(T\) swaps \(\mathsf B,\mathsf C\) and fixes \(\mathsf A\). The representation is the permutation action on three coordinates.

Let \(\mathcal O\) be a DVR above two. If a **joint actual conductor** has made the coefficients of \(x,y,z\) integral, their images in these coordinates lie in

\[
\begin{aligned}
L_0&=\{(\mathsf A,\mathsf B,\mathsf C):
\mathsf A\in2\mathcal O,\quad
\mathsf B-\mathsf C\in2\mathcal O\},\\
D&=\{(\mathsf A,\mathsf B,\mathsf C):
\mathsf A+\mathsf B+\mathsf C\in2\mathcal O\}.
\end{aligned}
\tag{27}
\]

The minimal permutation-stable lattice generated by \(L_0\) is \(D\), and

\[
\boxed{
\mathcal O^3/D\cong\mathcal O/2\mathcal O,\qquad
D/L_0\cong\mathcal O/2\mathcal O.}
\tag{28}
\]

The second quotient is detected by \(\mathsf A\bmod2\mathcal O\). Over \(\mathbb Z_2\), \(L_0\) has index four in the ambient permutation lattice, and index two in \(D\). The largest permutation-stable sublattice contained in \(L_0\) is \(2\mathcal O^3\).

To verify the stable enlargement, \(L_0\) contains \(2\mathcal O^3\) and \((0,1,1)\). Its permutation orbit adds \((1,0,1)\) and \((1,1,0)\), whose span is exactly \(D\). The intersection of the three conditions obtained by permuting \(L_0\) makes every coordinate even, giving the stable sublattice just stated. These arguments retain the ideal \(2\mathcal O\) and also apply over a ramified DVR.

Thus the permutation description does not turn the original factor \(x=\mathsf A/2\) into an integral coordinate on all of \(D\). Its modular closure can spend one dyadic step relative to the original trace lattice. Conversely, the no-half identity (9) spends no such step on the original \(x\)-component. If only the magnetic full order is supplied, its conductor controls that component; integral \(y,z\) and the joint conductor in (27) have not been manufactured by modular covariance. At three, two is a unit and the index issue disappears, but permutation symmetry still does not make the selected coefficient vanish.

After adjoining \(\zeta_m\), the first-factor matrices (23) and their inverses are integral at two and three because \(m\) is a unit. Thus \(\mathcal O^{m^2}\otimes D\) is an integral modular lattice for the complete carrier. This statement describes its matrix representation; it does not assert that the actual inserted Fourier coefficients lie in that lattice with the original conductor.

## Explicit transformed insertion

Equations (23)–(25) give the transformed original component in a particularly direct form:

\[
\boxed{
\Phi_{b,Q}(-1/\tau;t)
=\frac{\tau^{2N-1}}{2m}
\sum_{a,d\in\mathbb Z/m}\zeta_m^{-bd}
\operatorname{Tr}_{U_{a,d}\otimes A(R)}
o(\mathcal W_Q(t/\tau))q^{L_0-N}.}
\tag{29}
\]

Since \(A(\gamma^d)\) restricts to \(\bigoplus_aU_{a,d}\), this is equivalently the trace on \(A(\gamma^d)\otimes A(R)\), with the same Fourier weight. The factor \(1/2\) in (29) is the actual modular matrix coefficient in (22). It is not a denominator in the original transfer (9).

For comparison, put \(\mathcal C_P^+=(\mathcal C_P+r\mathcal C_P)/2\). The scalar-one twisted \(S\)-law gives for both \(P=J,Q\)

\[
\Phi_{b,P}(-1/\tau;t)
=\frac{\tau^{2N-1}}m
\sum_j\zeta_m^{-bj}
\operatorname{Tr}_{A(\gamma^j)\otimes A(R)}
o(\mathcal C_P^+(t/\tau))q^{L_0-N}.
\tag{30}
\]

The cyclic subgroup containing every \(\gamma^j\otimes R\) is generated by \(\gamma\otimes R\), so the scalar normalization is coherent. The invariant-state projection in (30) has been displayed, not treated as an integral division at two. Formula (29) is its no-half-source version for \(Q\).

Applying the modular central element \(-I\) gives

\[
\boxed{\Phi_{b,P}(\tau;t)=-\Phi_{-b,P}(\tau;-t).}
\tag{31}
\]

In particular the neutral function is odd in \(t\). Its actual leading vacuum term is

\[
\boxed{
[q^{-N}]\Phi_{0,J}(\tau;t)
=d\binom{N+t-1}{2N-1}
=\frac{d\,t\prod_{k=1}^{N-1}(t^2-k^2)}{(2N-1)!}.}
\tag{32}
\]

This is an odd integer-valued polynomial, but its value at \(t=N\) is \(d\). Therefore evenness of \(N\) and the oddness in (31) do not give an extra factor of two after the actual factorial normalization is retained. This is the original vacuum channel itself, not an artificial polynomial countermodel. The complementary finite integral Möbius normal form is developed in [the Casimir normal form](charged-integral-casimir-normal-form.md).

## Ward residual

The finite calculation in [the Casimir normal form](charged-integral-casimir-normal-form.md) identifies its retained endpoint coefficient as

\[
\boxed{
b_{N-1}
=[q^0]\Phi_{1,Q}(\tau;0)
=[q^0]\operatorname{Tr}_{M_1\otimes A^R}
o(\mathcal W_Q(0))q^{L_0-N}.}
\tag{33}
\]

The state \(\mathcal W_Q(0)=\mathcal W_{Q,0}\) is Zhu-homogeneous of odd weight \(2N-1\). Thus (33) is a specified component of the actual inserted modular representation (24). The odd weight forces antisymmetry in the first cyclic-module labels, not vanishing of this component:

\[
\Phi_{1,Q}(\tau;0)=-\Phi_{-1,Q}(\tau;0),\qquad
[q^0](\Phi_{1,Q}-\Phi_{-1,Q})(\tau;0)=2b_{N-1}.
\tag{34}
\]

The Ward residual remains the original \(x\)-component in (33). It is not the invariant sum of the three permutation coordinates, and (34) does not permit a free division by two.

More generally, the whole vector for \(\mathcal W_Q(0)\) lies in the first-factor charge-conjugation anti-invariant subrepresentation: the component at \((-a,-b)\) is the negative of the one at \((a,b)\). The \((0,0)\) component is zero. Since \(m\) is odd, this subrepresentation has dimension \(3(m^2-1)/2\). This locates the surviving odd-weight insertion without claiming that its remaining components vanish.

More generally the selector-antisymmetric function
\(\Delta_Q(\tau;t)=\Phi_{1,Q}(\tau;t)-\Phi_{-1,Q}(\tau;t)\)
is even in \(t\), and its \(S\)-transform has the exact coefficients

\[
\boxed{
\Delta_Q(-1/\tau;t)
=\frac{\tau^{2N-1}}{2m}
\sum_{a,d}(\zeta_m^{-d}-\zeta_m^d)
\operatorname{Tr}_{U_{a,d}\otimes A(R)}
o(\mathcal W_Q(t/\tau))q^{L_0-N}.}
\tag{35}
\]

The coefficient vanishes for \(d=0\). For every \(d\ne0\), it is a unit at primes above two or three after adjoining \(\zeta_m\): the reduction of a primitive \(m\)-th root still has order \(m\), and \(2d\ne0\bmod m\). Writing this difference as a sine expression cannot extract an additional factor of two. Thus the modular transform removes the neutral Fourier label but retains all nonzero labels with unit coefficients, together with the genuine reflection-matrix half.

The [all-grade return ladder](charged-graded-return-ladder.md) supplies complementary finite source identities before modular transformation. The present result supplies an actual ordinary one-point carrier and its exact modular and integral-coordinate behavior. It does not prove that (33) vanishes, compare its original conductor with a twisted-module conductor, or annihilate the complete positive-state difference in (7). Those remain substantive OPE and arithmetic inputs. The universal Lin–Pei proposition is unresolved.
