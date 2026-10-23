# Quartic Frobenius conformal quotient

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The fourth-power quotient of the [quartic vacuum model](quartic-vacuum-model.md) is a conformal vertex algebra after reindexing. Its conformal vector is the actual fourth coordinate coefficient \(\bar v_4\), and every field mode agrees with the descended coordinate generator. The integral central parameter divides from \(24n\) to \(6n\); its half-central parameter \(3n\) remains visible in characteristic two.

An even self-dual hyperbolic lattice supplies the required integral scalar root. Positive definiteness is unnecessary for its vacuum-sector calculation. Thus the missing scalar normalization and the all-mode identification are both resolved. The original quarter-phase and invariant lift are not resolved: their characteristic-four quotient is larger than the characteristic-two quotient constructed here. In that original quotient, \(v_4\) retains an exact order-four linking summand when \(n\) is odd.

Continuation: the [characteristic-four square deformation](dyadic-square-deformation.md) constructs a conformal square descent of that larger quotient, with stress state \(u_2\) and half-central parameter \(6n\). Its nonzero middle linking module measures an actual obstruction to dividing a half-correction by two inside the allowed quarter-corrections; a specified obstruction survives midpoint enlargement. The selected quarter-phase cancellation remains unproved.

## The actual quotient and its coordinate action

Let \(R\) be the coefficient DVR above two, with residue field \(k=R/\pi R\). Use an accepted full-coordinate lattice \(L\) at central charge \(24n\), with integral invariant form \(B\), satisfying

\[
L_mL\subseteq L\cap4L^\#
\qquad(m\in\mathbb Z).
\tag{1}
\]

The [quartic model construction](quartic-vacuum-model.md#an-allowed-model-with-a-fourth-power-quotient) supplies such an allowed model for every target. In the conformal-line branch \(V_2=K\omega\), every accepted model satisfies (1). The [odd-rank deduction](dyadic-radical-descent.md#an-odd-critical-rank) supplies another sufficient premise for a previously selected model. No hypothesis on the critical rank is used below once (1) holds.

Set

\[
I_\pi=L\cap\pi L^\#,
\qquad
\mathcal Q=L/I_\pi.
\tag{2}
\]

This is the nondegenerate form quotient of \(L/\pi L\). It is an actual graded vertex algebra over \(k\), and all supplied coordinate distributions descend because their integral adjoints preserve the radical. Its vacuum has norm one. The established model calculation gives

\[
L_m=0,\qquad Q_{m,2}=0
\quad\text{on }\mathcal Q,
\qquad m\in\mathbb Z,
\tag{3}
\]

where the integral second coordinate coefficient is defined by

\[
U(z+a z^{m+1})
=1-aL_m+a^2Q_{m,2}+\cdots,
\qquad
Q_{m,2}=\frac{L_m^2+(m+1)L_{2m}}2.
\tag{4}
\]

The fraction in (4) is an identity of the integral coordinate operator before reduction, not a definition by division in \(k\). The model calculation proves the stronger integral bound

\[
Q_{m,2}L\subseteq L\cap2L^\#.
\tag{5}
\]

It also proves

\[
\mathcal Q_h=0\quad(4\nmid h),
\qquad
Y_{\mathcal Q}(a,z)\in\operatorname{End}_k(\mathcal Q)[[z^4,z^{-4}]],
\tag{6}
\]

and vanishing of the divided translation and positive Möbius coefficients whose indices are not multiples of four. Hence

\[
\mathcal W_r=\mathcal Q_{4r},\qquad
\widetilde Y(a,t)=\sum_{j\in\mathbb Z}a_{4j+3}t^{-j-1},
\qquad t=z^4,
\tag{7}
\]

is already a graded vertex algebra with

\[
\widetilde T^{(j)}=T^{(4j)},
\qquad
\widetilde E^{(j)}=L_1^{(4j)}.
\tag{8}
\]

It retains the normalized nondegenerate invariant form. The new assertion will identify its conformal field and the complete coordinate action.

## Two successive Frobenius descents

First consider either split coordinate group: the positive origin-fixing group, or the negative group over universal nilpotent parameter rings. Its ordinary infinitesimal generators on \(\mathcal Q\) are all zero by (3). Differentiating its action in a translated tangent direction therefore gives zero.

For completeness, this is a finite-coefficient assertion. Fix input grade, output grade, and parameter order, and calculate in a larger universal nilpotent parameter ring before differentiating. In characteristic two, a polynomial or series annihilated by every parameter derivative contains only even parameter exponents. The compatible finite calculations factor the split action through relative Frobenius. Translation of tangent directions uses the group law; it introduces no central term inside either split group.

The ordinary generators of this first descended action are precisely the old second coefficients \(Q_{m,2}\). Indeed, the curve \(z+a z^{m+1}\) becomes the same coordinate curve with parameter \(a^2\) after relative Frobenius, and its first descended coefficient is the coefficient of \(a^2\) in (4). These coefficients vanish by (3). Apply the same finite derivative argument once more. Consequently each split coordinate action factors through the relative fourth Frobenius.

The scaling action has the same property, directly from (6): its characters have exponents divisible by four. The resulting descended action uses the coordinate with variable \(t=z^4\). No inverse Frobenius on \(k\) is involved; the coordinate groups are defined over the prime ring, and their relative Frobenius changes coordinate parameters to fourth powers while keeping the base fixed.

This argument establishes the split actions. Their mixed central composition law requires the integral scalar root constructed next.

## The integral scalar root and the half-central parameter

The [scalar-root construction](quartic-scalar-root.md) gives full details. Its auxiliary lattice is

\[
H^{\oplus3n},\qquad
H=\mathbb Ze\oplus\mathbb Zf,
\quad B(e,e)=B(f,f)=0,
\quad B(e,f)=1.
\tag{9}
\]

It is even and self-dual of rank \(6n\), with indefinite form. [Borcherds, *The fake monster formal group*, Lemma 5.6 and Theorem 5.7, pp. 18–19](https://arxiv.org/pdf/math/9805123), supplies the integral positive and negative coordinate distributions for even self-dual lattices without a positive-definiteness hypothesis. In particular, the theorem retains the primitive central generator \(c/2\).

Only the lattice-charge-zero sector is used. It is nonnegatively graded, finite free in each grade, and preserved by every Virasoro coordinate operator. Its conformal vector is

\[
\omega_H=\sum_{i=1}^{3n}(e_i)_{-1}(f_i)_{-1}\mathbf1,
\qquad c=6n.
\tag{10}
\]

Thus every coordinate transform of the vacuum, and every pairing or vacuum correlation used to compute the central scalar, stays in an integral sector with the required finite-grade bounds. No strongly rational or holomorphic assertion about the indefinite lattice algebra is needed.

Let \(C_c\) denote the mixed coordinate cocycle with the fixed split sections, and \(\mu_c\) the multipoint scalar of the accepted coordinate hull. Universality of Virasoro vacuum coefficients and tensor multiplicativity give exact normalized identities

\[
\boxed{
C_{24n}=C_{6n}^{\,4},\qquad
\mu_{24n}=\mu_{6n}^{\,4},
\qquad C_{6n},\mu_{6n}\text{ integral}.
}
\tag{11}
\]

These are actual roots for the fixed splittings, not roots after an unspecified change by a coboundary. The normalized root is unique over the characteristic-zero formal parameter ring. Its integrality is proved by the hyperbolic lattice calculation, rather than by formally dividing a logarithm by four.

The universal coefficients reduce to the prime field. Thus (11) modulo two is exactly fourth-Frobenius pullback of the scalar at central charge \(6n\). The insertion variables in a multipoint formula are reindexed by \(t_i=z_i^4\) as well. The two descended split actions consequently assemble with this descended mixed central extension.

Write \(D_j\) for its infinitesimal generators, with the original convention that the first coefficient of the coordinate curve is \(-D_j\). The integral central relation is

\[
\boxed{
[D_r,D_s]=(r-s)D_{r+s}
+\delta_{r+s,0}\,3n\binom{r+1}{3}\operatorname{id}.
}
\tag{12}
\]

All integer coefficients in (12) are reduced in \(k\); the binomial coefficient is integral also for negative \(r\). The designation “central charge \(6n\)” refers to this descended integral normalization. Setting the scalar \(6n\) to zero in characteristic two and then discarding the half-central parameter would give the wrong relation. In particular,

\[
\boxed{[D_2,D_{-2}]=n\operatorname{id}.}
\tag{13}
\]

Scaling and the two Möbius directions give

\[
D_0|_{\mathcal W_r}=r,
\qquad D_{-1}=T^{(4)},
\qquad D_1=L_1^{(4)}.
\tag{14}
\]

These conclusions come from the descended coordinate coefficients and do not require division by four in \(k\).

## Descent of state-field covariance

The supplied coordinate action is compatible with the actual original vertex fields. Its centered local coordinate is \(g(z+X)-g(z)\). In characteristic two,

\[
\bigl(g(z+X)-g(z)\bigr)^4
=g^{(4)}(t+X^4)-g^{(4)}(t),
\qquad t=z^4,
\tag{15}
\]

where \(g^{(4)}\) has the fourth powers of the coordinate coefficients. Thus the centered coordinate after descent is exactly the centered coordinate for the state-field map (7).

Apply the original covariance formula to finite universal parameter coefficients, use (6), and substitute (15). Fourth-Frobenius substitution on the universal variables is injective, so comparison after that substitution proves the descended covariance identity itself. The scalar cancels in conjugation, while its composition law remains the one fixed in (11).

This produces a coordinate action compatible with \(\widetilde Y\) on every state of \(\mathcal W\). It is stronger than an abstract projective coordinate representation on the underlying graded vector space.

## The quartic state supplies every coordinate mode

Use the integral negative coordinate curve

\[
g_a(z)=z+a/z,
\qquad
U(g_a)=\sum_{j\ge0}a^jQ_j.
\tag{16}
\]

Its fourth vacuum coefficient is the established state

\[
v_4=Q_4\mathbf1
=\left(
\frac{L_{-2}^4}{24}
-\frac{L_{-4}L_{-2}^2}{4}
+\frac{L_{-4}^2}{8}
-\frac{L_{-8}}4
\right)\mathbf1\in L_8.
\tag{17}
\]

After descent, (16) is the curve \(t+b/t\) with \(b=a^4\). Its first coefficient identifies

\[
\boxed{D_{-2}\mathbf1=\bar v_4.}
\tag{18}
\]

The sign from the convention \(-D_{-2}\) disappears in characteristic two. The lower-order corrections in (17) are essential to this argument: the state is the fourth coefficient of an integral coordinate curve, not merely the divided fourth power of one Lie generator.

We now determine its field on an arbitrary state. Put

\[
E(t)=\sum_{j\ge0}\widetilde T^{(j)}t^j.
\]

Infinitesimal negative-coordinate covariance gives

\[
[D_{-2},\widetilde Y(a,t)]
=\sum_{j\ge-1}(-1)^{j+1}t^{-j-2}
\widetilde Y(D_ja,t).
\tag{19}
\]

For a fixed homogeneous \(a\), its positive-index direction is finite by grading. Apply (19) to the vacuum, use creation, and substitute (18):

\[
\widetilde Y(a,t)\bar v_4
=D_{-2}E(t)a
-\sum_{j\ge-1}(-1)^{j+1}t^{-j-2}E(t)D_ja.
\tag{20}
\]

The Hasse coordinate action also supplies the translated vector-field identity

\[
E(t)D_{-2}E(-t)
=\sum_{q\ge0}t^qD_{-2-q}.
\tag{21}
\]

This is the expansion of the translated negative vector field; it uses no factorial division. Skew symmetry, (20), (21), and \(E(t)E(-t)=1\) now yield

\[
\boxed{
\widetilde Y(\bar v_4,t)a
=\sum_{j\in\mathbb Z}D_ja\,t^{-j-2}
\quad\text{for every }a\in\mathcal W.
}
\tag{22}
\]

Every coefficient in this calculation is finite on a homogeneous input. Returning to the original indexing gives the all-mode statement

\[
\boxed{(v_4)_{4j+7}=D_j\quad\text{on }\mathcal Q
\qquad(j\in\mathbb Z).}
\tag{23}
\]

In particular, the previously open identities become

\[
\boxed{
(v_4)_3=T^{(4)},\qquad
(v_4)_7=\binom{L_0}{4},\qquad
(v_4)_{11}=L_1^{(4)}
\quad\text{on }\mathcal Q.
}
\tag{24}
\]

For the middle equality, both sides act on old grade \(4r\) by \(r\) in \(k\), since \(\binom{4r}{4}\equiv r\pmod2\). The binomial denotes the integral grading distribution; it is not obtained by substituting the zero operator \(L_0\) into a polynomial with denominator \(24\) over \(k\).

Equations (12), (14), and (22) prove that \(\bar v_4\) is a conformal vector for \(\mathcal W\), with the half-central parameter \(3n\). Its established norm is compatible with this identification:

\[
B(v_4,v_4)
=3n(4n+1)(6n+7)(12n+1),
\qquad
B(\bar v_4,\bar v_4)=n\text{ in }k.
\tag{25}
\]

For odd \(n\), this is a unit-norm conformal vector. The proof of conformality used all-state covariance, not this norm or a self-OPE calculation alone.

## The characteristic-four quotient retains another layer

Now impose the conformal-line hypothesis and use the actual original-row notation

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad \nu=n/12,
\qquad n\text{ odd}.
\tag{26}
\]

Here the coordinate-stable vertex order \(A\) can be used in place of \(L\) in the preceding construction. Its degree-two line is \(R\omega\), so it satisfies (1). Define

\[
I_4=A\cap4U,
\qquad I_2=A\cap2U,
\qquad I_\pi=A\cap\pi U.
\tag{27}
\]

Since \(\nu^{-1}U=4U\), the quotient in the original invariant-lift problem is

\[
\mathcal N_4=A/I_4,
\qquad
\mathcal N_4\twoheadrightarrow\mathcal Q=A/I_\pi.
\tag{28}
\]

The conformal reconstruction above concerns the right-hand quotient. The left-hand quotient is an \(R/4R\)-module and does not have characteristic two. A fourth-Frobenius argument cannot simply be applied to it: the mixed coefficient \(6X^2Y^2\) in \((X+Y)^4\) does not vanish modulo four.

Every ordinary Virasoro mode is zero on \(\mathcal N_4\), because \(\omega\in I_4\). But (5) proves only

\[
Q_{m,2}(\mathcal N_4)\subseteq I_2/I_4,
\qquad 2(I_2/I_4)=0.
\tag{29}
\]

It does not prove that these second coordinate coefficients are zero there. Thus a potentially nontrivial order-two layer is retained inside the full order-four problem, even though it disappears in \(\mathcal Q\).

There is also an exact order-four summand that is visible without any unknown lifting choice. Put \(b=B(v_4,v_4)\in R^\times\). The integral projection

\[
p_8:A_8\longrightarrow Rv_4,
\qquad p_8(x)=b^{-1}B(x,v_4)v_4
\tag{30}
\]

splits \(A_8=Rv_4\oplus(v_4^\perp\cap A_8)\). The defining pairing condition for \(I_4\) respects this split, giving

\[
\boxed{
(\mathcal N_4)_8
\cong (R/4R)[v_4]
\oplus
\frac{v_4^\perp\cap A_8}{v_4^\perp\cap(I_4)_8}.
}
\tag{31}
\]

In particular, the annihilator of \([v_4]\) is exactly \(4R\). On the canonical original-row linking pairing, its self-value is

\[
\boxed{
\nu B(v_4,v_4)
=\frac{n^2(4n+1)(6n+7)(12n+1)}4
\pmod R.
}
\tag{32}
\]

The numerator is odd, so (32) has exact order four. This is an actual retained quarter-valued vacuum-sector pairing. It is not the selected critical trace and does not imply that the latter is nonzero.

## Consequence for the selected lift

For odd \(n\), equation (13) implies that the descended local operators \(D_2,D_{-2}\) have no common nonzero invariant vector: if both kill \(x\), then their commutator gives \(x=0\). In particular, \(\mathcal W\) cannot be treated as a trivial full-coordinate vacuum module. This is a local-coordinate statement; outgoing global-current combinations can cancel central terms, so it is not a nonexistence theorem for the required global invariant correction.

The smaller sufficient lifting sequence at the dyadic prime is

\[
0\longrightarrow I_4/4A
\longrightarrow A/4A
\longrightarrow A/I_4
\longrightarrow0.
\tag{33}
\]

Multiplication by \(\nu\) identifies its kernel with \(\nu I_4/A\), because \(4\nu=n/3\) is a unit. As in the [original-row construction](original-row-invariant.md), an invariant lift in this smaller module would address the corresponding current restriction; the full permitted correction module also includes the contribution from \(L/A\). Neither (22) nor the scalar root (11) supplies an equivariant section of (33).

The selected phase remains

\[
\ell_g(\sigma_n)=\frac{n\dim V_n}{12}\pmod R,
\tag{34}
\]

which has a possible denominator four for odd \(n\). The critical grade of \(\mathcal Q\) is zero in this case, and the quartic model exists independently of that phase. Consequently neither its existence nor its new conformal interpretation forces a congruence on the original graded rank. In particular, it does not settle the case \(\dim V_n\equiv2\pmod4\).

What is now explicit is the nontrivial conformal quotient, its complete field-coordinate correspondence, its integral mixed scalar, and the exact order-four summand (31) that the original lift must respect. Establishing the selected vanishing still requires a lift with the correct nonvacuum pairing in the characteristic-four module, rather than only its characteristic-two Frobenius quotient.
