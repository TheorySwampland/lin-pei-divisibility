# Quadratic refinement of the four-state Tate carrier

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full. The open \(C_4\) trace-two homotopy in [collision-finite-trace.md](collision-finite-trace.md) is retained without reconstruction.

A canonical quadratic refinement does exist on a finite alternating four-state carrier. It works over every supplied characteristic-zero DVR at two, needs no perfect invariant VOA pairing, and assigns the canonical coevaluation class the value \(\dim V_n/4\). Weighting the quadratic value by \(n\) gives the required quarter-phase. Over \(\mathbb Z_2\), its doubled weighted Witt class has precisely the required Gauss phase.

This is a construction of the quadratic carrier, its distinguished class and its normalization. It is not yet a descent from the actual open OPE collision complex. No argument below makes the distinguished quadratic value vanish from holomorphicity.

## Coefficient and trace form

Let \(R\) be one of the supplied characteristic-zero DVRs with residue characteristic two, let \(K=\operatorname{Frac}(R)\), and put

\[
k=R/2R,\qquad M=B_n,\qquad
D=\operatorname{rank}_R M=\dim_{\mathbb C}V_n,\qquad
E=\operatorname{End}_R(M).
\tag{1}
\]

The ring \(k\) need not be a field or a finite set. Finite modules below mean finite over the indicated coefficient ring.

The canonical trace pairing

\[
b_E(A,B)=\operatorname{Tr}(AB)
\tag{2}
\]

is perfect. In matrix units it pairs \(E_{ij}\) with \(E_{ji}\). This uses the perfect evaluation \(M^\vee\otimes M\to R\), not an identification \(M\simeq M^\vee\) through the invariant VOA form.

For any finite free \(k\)-module \(P\), there is a canonical quadratic function

\[
q_P:\operatorname{End}_k(P)\longrightarrow(\tfrac14R)/R,
\qquad
q_P(X)=\frac{\operatorname{Tr}(\widetilde X^2)}4\pmod R,
\tag{3}
\]

where a basis and a matrix lift \(\widetilde X\) over \(R\) are used to write the formula.

**Proof of independence.** Replacing the lift by \(\widetilde X+2Y\) changes its trace square by

\[
\operatorname{Tr}\bigl((\widetilde X+2Y)^2-\widetilde X^2\bigr)
=4\operatorname{Tr}(\widetilde XY)+4\operatorname{Tr}(Y^2).
\tag{4}
\]

Every matrix in \(\operatorname{GL}_D(k)\) lifts to an invertible matrix over \(R\), since \(2R\) lies in its maximal ideal. Lift a change of basis and use exact conjugation invariance of trace. Equation (4) then removes the remaining lift choice. ∎

Its polarization is

\[
q_P(X+Y)-q_P(X)-q_P(Y)
=\frac{\operatorname{Tr}(XY)}2\pmod R.
\tag{5}
\]

Under \((\tfrac12R)/R\simeq k\), this is the perfect trace pairing. In particular, no nondegeneracy defect of the invariant VOA pairing enters (3).

## Actual four-tensor action

Let \(C_4=\langle g\rangle\), with subgroup \(C_2=\langle g^2\rangle\), and let \(C_2\) act on

\[
U=E\otimes_R E
\]

by the exchange \(\tau(A\otimes B)=B\otimes A\). Define

\[
\mathcal T(M)=\operatorname{Ind}_{C_2}^{C_4}U.
\tag{6}
\]

This is a finite free \(R\)-module. It is the direct sum of the two alternating tensor types

\[
M\otimes M^\vee\otimes M\otimes M^\vee,
\qquad
M^\vee\otimes M\otimes M^\vee\otimes M,
\tag{7}
\]

with the cyclic rotation between them. No self-dual lattice identification is used.

In the coordinates \(\mathcal T(M)=U\oplus U\), choose

\[
g(u,v)=(\tau v,u).
\tag{8}
\]

Then \(g^2(u,v)=(\tau u,\tau v)\), and a direct invariant-and-norm calculation gives

\[
\widehat H^0(C_4,\mathcal T(M))
\cong
\frac{U^\tau}{(1+\tau)U}.
\tag{9}
\]

Indeed, invariant vectors are \((w,w)\) with \(\tau w=w\), while

\[
N_4(u,v)=
\bigl((1+\tau)(u+v),(1+\tau)(u+v)\bigr).
\]

Every group in (9) is killed by two. Nevertheless it admits quarter-valued quadratic information.

## Tate diagonal and Frobenius

Write \(F:k\to k\), \(a\mapsto a^2\), for Frobenius. There is a canonical isomorphism

\[
\delta:F^*(E_k)=k\otimes_{F,k}E_k
\xrightarrow{\;\cong\;}
\widehat H^0(C_4,\mathcal T(M)),
\qquad
r\otimes A\longmapsto r[A\otimes A].
\tag{10}
\]

The formula is additive because

\[
(A+B)\otimes(A+B)-A\otimes A-B\otimes B
=(1+\tau)(A\otimes B).
\tag{11}
\]

It is Frobenius-semilinear in \(A\), which explains exactly the base change in (10). Changes of integral lift do not affect the Tate class. For a basis \(e_i\) of \(E\), the invariant tensors have basis

\[
e_i\otimes e_i,\qquad
e_i\otimes e_j+e_j\otimes e_i\quad(i<j).
\]

The second type is a norm and the norm of the first is twice that tensor. Thus the diagonal classes form a \(k\)-basis, proving (10).

Put

\[
P=F^*(M_k).
\tag{12}
\]

Finite-free base change gives

\[
F^*(E_k)\cong\operatorname{End}_k(P).
\tag{13}
\]

This does not require Frobenius to be invertible or flat. In particular, neither a perfect residue field nor an unramified DVR is a hidden premise.

Transport (3) through (10)–(13):

\[
\boxed{\quad
Q_M=q_P\circ\delta^{-1}:
\widehat H^0(C_4,\mathcal T(M))
\longrightarrow(\tfrac14R)/R.
\quad}
\tag{14}
\]

The notation \(\delta^{-1}\) in (14) includes the identification (13).

This construction is canonical for the supplied \(R\)-module \(M\), functorial under its isomorphisms, and independent of all bases. Its marked isomorphism type depends only on \(R\) and \(D\). It is not a claim that a complex VOA determines a preferred DVR or integral model.

### Distinguished coevaluation

Both canonical coevaluation patterns select the same Tate class:

\[
c_\parallel=[I\otimes I],\qquad
c_\times=\left[\sum_{i,j}E_{ij}\otimes E_{ji}\right],
\qquad
c_\parallel=c_\times=:c_M.
\tag{15}
\]

For the first tensor, off-diagonal terms in \(I\otimes I\) are exchange norms. For the second, the terms with \(i\ne j\) are exchange norms. Both leave \(\sum_i[E_{ii}\otimes E_{ii}]\), which is the image of \(I_P\) under (10).

Consequently

\[
\boxed{\quad Q_M(c_M)=\frac D4\pmod R.\quad}
\tag{16}
\]

The externally weighted quadratic function \(Q_{M,n}=nQ_M\) therefore has

\[
\boxed{\quad Q_{M,n}(c_M)=\frac{n\dim V_n}{4}\pmod R.\quad}
\tag{17}
\]

The rational subgroup generated by \(1/4+R\) is canonically cyclic of order four: a rational number \(a/4\) belongs to \(R\) exactly when \(4\mid a\). Thus vanishing of the particular value (17) has the desired arithmetic meaning over every supplied DVR, without any scalar trace on \(R\).

The Euler factor must be applied as in (17). Applying it to the Tate class first gives

\[
Q_M(nc_M)=n^2Q_M(c_M),
\tag{18}
\]

not \(nQ_M(c_M)\). For \(n\equiv2\pmod4\), the class \(nc_M\) is zero, although the desired value would be \(1/2\) when \(D\) is odd. Accordingly, (17) concerns the raw coevaluation class with a weighted quadratic form. It is not an identification with the already Euler-weighted additive collision class.

## Linking pairing and the necessary correction

Give \(U\) the tensor trace pairing

\[
b_U(A\otimes B,C\otimes D)
=\operatorname{Tr}(AC)\operatorname{Tr}(BD),
\]

and give \(\mathcal T(M)=U\oplus U\) the orthogonal sum pairing \(B_{\mathcal T}\). The usual invariant-to-norm calculation makes

\[
\lambda([x],[y])
=\frac{B_{\mathcal T}(x,y)}4\pmod R
\tag{19}
\]

well defined on its degree-zero Tate group. On the diagonal classes in (10), it is

\[
\lambda(\delta A,\delta B)
=\frac{\operatorname{Tr}(AB)^2}{2}\pmod R,
\tag{20}
\]

which is exactly the polarization (5) after Frobenius base change. Thus (14) refines the actual Tate linking pairing.

However, the naive expression \(B_{\mathcal T}(x,x)/8\) is not this refinement and need not descend. For \(D\ge2\), put

\[
u=E_{11}\otimes E_{22},\qquad
w=u+\tau u,\qquad x=(w,w)=N_4(u,0).
\tag{21}
\]

This is a Tate boundary, but

\[
b_U(w,w)=2,\qquad
\frac{B_{\mathcal T}(x,x)}8=\frac12\pmod R.
\tag{22}
\]

By contrast \(Q_M([x])=0\), as required. The endomorphism algebra and Tate diagonal supply additional quadratic structure; division of the invariant symmetric pairing alone does not.

### Why a linear contraction loses the even-rank case

The nonlinear diagonal in (10) cannot be replaced by an arbitrary natural symmetric bilinear contraction into \(E\).

**Lemma.** If \(D\) is even and
\[
\Phi:E\times E\to E
\]
is integral, symmetric, bilinear, and equivariant under conjugation by every \(\operatorname{GL}(M)\)-automorphism, then
\[
\Phi(I,I)\in2E,\qquad
\sum_{i,j}\Phi(E_{ij},E_{ji})\in2E.
\tag{23}
\]

**Proof.** The assertion is trivial for \(D=0\), so assume \(D\ge2\). The stabilizer of \(E_{11}\) forces
\[
\Phi(E_{11},E_{11})=aE_{11}+b(I-E_{11}).
\]
Diagonal conjugations force \(\Phi(E_{12},E_{12})=0\). Since \(E_{11}+E_{12}\) is conjugate to \(E_{11}\), bilinearity then gives
\[
2\Phi(E_{11},E_{12})=(a-b)E_{12},
\]
so \(a\equiv b\pmod2\). Expand either expression in (23). Symmetry puts all off-diagonal terms in \(2E\), and the diagonal terms sum to
\[
(a+(D-1)b)I\equiv DbI=0\pmod2.
\]
∎

For an alternating four-tensor contraction to the simpler carrier \(\operatorname{Ind}_{C_2}^{C_4}E\), the half-turn exchanges the two \(E\)-inputs but acts trivially on the target; hence this symmetry condition is forced. The lemma applies to contractions using only canonical evaluation and coevaluation. It does not apply to a tensor depending on additional VOA multiplication, whose symmetry group can be smaller. The refinement (14) avoids this obstruction through the Tate diagonal.

## Correct doubled Gauss normalization

For this section only, take \(R=\mathbb Z_2\), so \(k=\mathbb F_2\). Choose a basis of \(P\). Formula (3) becomes

\[
q_P(X)
=\sum_i\frac{x_{ii}}4
+\sum_{i<j}\frac{x_{ij}x_{ji}}2
\pmod{\mathbb Z}.
\tag{24}
\]

The diagonal coordinates are \(D\) copies of \(q_+\) on \(\mathbb Z/2\), where \(q_+(1)=1/4\). Every off-diagonal pair is hyperbolic, with values \(0,0,1/2\) on its three nonzero vectors.

For the normalized Gauss sum
\[
\gamma(q)=|A|^{-1/2}\sum_{x\in A}e^{2\pi i q(x)},
\]
direct calculation gives
\[
\gamma(q_+)=e^{\pi i/4},\qquad
\gamma(q_{\rm hyp})=1,\qquad
\gamma(Q_M)=e^{\pi iD/4}.
\tag{25}
\]

These are the standard Brown–Gauss conventions; see [Taylor, *Gauss Sums in Algebra and Topology*, §2](https://arxiv.org/pdf/2208.06319). The calculations here fix the normalization without using a VOA example.

The appropriate nondegenerate Witt candidate for every \(n\) is

\[
\mathfrak Q_{V,n}=Q_M^{\perp\,2n},
\qquad
\boxed{\quad
\gamma(\mathfrak Q_{V,n})
=\exp\left(2\pi i\,\frac{nD}{4}\right).
\quad}
\tag{26}
\]

For odd \(n\), one can equivalently double \(nQ_M\): its diagonal pieces are \(q_+\) for \(n\equiv1\pmod4\) and \(q_-\) for \(n\equiv3\pmod4\), and the squared Gauss phase is again (26). For even \(n\), \(nQ_M\) has zero polarization, so it should not be treated as a nondegenerate Witt form; (26) avoids this problem.

In fact

\[
\mathfrak Q_{V,n}\text{ is metabolic}
\quad\Longleftrightarrow\quad
4\mid nD.
\tag{27}
\]

Here metabolic means that it has a half-dimensional subspace on which the quadratic function is zero. Necessity follows from its Gauss sum. For sufficiency, remove the hyperbolic off-diagonal summands. The remaining \(2nD\) copies of \(q_+\) split into blocks of eight when \(4\mid nD\). In each block, the binary vectors

\[
11110000,\quad11001100,\quad10101010,\quad11111111
\tag{28}
\]

span a four-dimensional totally isotropic subspace on which the weight-divided-by-four function is zero. These subspaces and the hyperbolic Lagrangians prove sufficiency.

Requiring \(Q_M\) itself to be metabolic would instead demand \(8\mid D\). That is a strictly stronger assertion and is not the Lin–Pei target.

### General DVR scope

Equations (14)–(17) remain valid for every supplied \(R\). Equations (24)–(28) use the finite binary coefficient ring \(\mathbb F_2\). They must not be silently transferred to a possibly ramified \(R\) or an infinite residue field.

For example, the ordinary trace from an unramified extension of \(\mathbb Z_2\) of residue degree \(s\) sends the selected value \(nD/4\) to \(snD/4\). If \(s\) is odd one may normalize this scalar trace by \(s^{-1}\); if \(s\) is even that normalization is unavailable integrally. In a ramified extension, the ordinary trace pairing can also be degenerate modulo two. A different integral additive functional or inverse-different normalization would be additional data and needs its own phase calculation.

Moreover, over general \(k\),
\[
\operatorname{Tr}(X^2)=\operatorname{Tr}(X)^2,
\]
which need not equal \(\operatorname{Tr}(X)\). Thus \(I_P\) is not automatically the characteristic vector of a scalar binary form. The rational selected value (17) avoids all these scalar-descent issues.

## Restriction on ordinary open-pairing descent

The preceding positive construction does not yet define a quadratic operation on the existing open OPE complex. There are two exact restrictions on a direct use of its coefficient pairing.

Let \(\mathscr M\) be an open semilinear collision module, with \(G\) its cyclic generator and cross ratio \(z\) satisfying
\[
z+gz=1,\qquad g^2z=z.
\tag{29}
\]
Suppose \(B:\mathscr M\times\mathscr M\to R\) is an integral \(G\)-invariant symmetric bilinear pairing.

For an invariant \(x\), the trace-two relation gives
\[
2B(x,x)=B(N_4(zx),x)=4B(zx,x).
\tag{30}
\]
Thus \(B(x,x)\in2R\). The direct norm \(B(x,x)/4\) can only give half-values.

There is also a restriction after the natural Bockstein correction. Let \(C^\bullet\) be its periodic Tate complex and \(h\) the accepted homotopy
\[
dh+hd=2.
\tag{31}
\]
For an odd cocycle \(x\), the even class \([hx\bmod2]\) is well defined: replacing \(x\) by \(x+dv\) changes \(hx\) modulo two by \(-d(hv)\). After periodicity, view it in degree two. If the ordinary equivariant cup-\(i\) construction is paired through \(B\), its Pontryagin square is represented, for \(a=hx\), by
\[
\mathcal P_B(\bar a)
=a\smile_B a+a\smile_{1,B}da
=a\smile_B a+2a\smile_{1,B}x
\pmod4.
\tag{32}
\]

This is the usual integral-lift correction, as in [Rovi, §2](https://msp.org/agt/2018/18-3/agt-v18-n3-p02-p.pdf), not merely the square of an odd cycle. Nevertheless \(\bar a\) is \(G\)-invariant and (29) gives
\[
\overline B(\bar a,\bar a)
=\overline B(z\bar a,\bar a)
+\overline B(G(z\bar a),G\bar a)=0.
\tag{33}
\]
The reduction of (32) modulo two is the even cyclic cup product represented by (33). Hence
\[
\mathcal P_B(\bar a)\in2R/4R.
\tag{34}
\]
The ordinary coefficient-pairing Pontryagin construction therefore still has only half-values. This does not exclude a shifted quadratic duality or a refinement using extra algebra structure such as (14); it identifies a specific route that cannot supply an odd quarter-value.

## What the invariant form and parity do not supply

The direct lattice formula \(B(v,v)/4\) is well defined on \(L/2L\) when the invariant pairing is integral, even if it is not perfect. Its polarization is then degenerate when the pairing is nonperfect. It also need not be independent of the allowed model.

For instance, from an accepted hull \(B\), let \(U=B\cap\mathrm{Vir}_K\). The lattices
\[
B^{(s)}=U+2^sB,\qquad s\ge1,
\tag{35}
\]
retain the vacuum, conformal vector, coordinate operations, mode closure, finite free grades and generic VOA. Their pairings remain integral. In each grade \(U\) is saturated, so the complementary lattice is scaled by \(2^s\); its norm-divided-by-four contribution and its polarization with \(U\) vanish in (35). The trace construction on \(\operatorname{End}(B_n^{(s)})\) still has the same marked rank value (17).

Pfaffian parity alone is also too small. A nontrivial bilinear form on \(\mathbb Z/2\) with value \(1/2\) has two refinements, taking \(1\) to \(1/4\) or \(3/4\). The Koszul sign of superlines does not select either: their double braiding is trivial, and ribbon balancing only permits twists \(\pm1\). In addition, a function of the single parity cannot distinguish \(D\) from \(D+2\), although the desired quarter-values differ by \(1/2\) for odd \(n\). The construction (14) retains the whole endomorphism Tate module rather than that single parity.

## An actual translation-invariant bridge

There are finite maps using the VOA operations that do respect the translation part of the collision action. Let \(P_2\) be projection to \(B_2\), and write \(o_n\) for the ordinary zero mode acting on \(M=B_n\). Define

\[
\begin{aligned}
f_{2,n}(a)&=\operatorname{Tr}_{M}o_n(P_2a),\\
F_{2,n}(a)&=2o_n(P_2a)+o_n(L_1P_2a).
\end{aligned}
\tag{36}
\]

Both are integral on the state lattice \(B\). For \(v\in B_1\), the strong CFT-type identities give

\[
o_n(Tv)=-v_0|_M,\qquad L_1Tv=2v.
\tag{37}
\]

The generic invariant VOA form makes \(v_0|_{V_n}\) skew-adjoint, so its trace is zero in characteristic zero. This does not require the integral form to be perfect.

Since the only contribution to \(P_2E(t)a-P_2a\) is \(tTP_1a\), equations (36)–(37) imply

\[
f_{2,n}E(t)=f_{2,n},\qquad F_{2,n}E(t)=F_{2,n}.
\tag{38}
\]

Their values on the conformal vector are

\[
\boxed{\quad
f_{2,n}(\omega)=nD,\qquad
F_{2,n}(\omega)=2nI.
\quad}
\tag{39}
\]

Extend these maps coefficientwise and give their targets output conformal weight two. Equation (38) makes them equivariant for the collision action \(G=E(x)\sigma\), with coefficientwise \(\sigma\)-action on the target. They also send the fixed-origin submodule to the fixed-origin target, so they induce actual maps of the original relative-origin quotients and their Tate complexes.

The endomorphism bridge retains a factor of two at the prime in question. If \(V_1=0\), then \(o_nP_2\) itself is translation-invariant and sends \(\omega\) to \(nI\). More generally, test a universal weight-two correction

\[
\Phi(w)=\alpha o_n(w)+\beta o_n(L_1w)
+\gamma\,\ell_2(w)I,\qquad
L_2w=\ell_2(w)\mathbf1,
\tag{40}
\]

where \(\alpha,\beta,\gamma\in R\). On \(Tv\), its value is \((-\alpha+2\beta)v_0|_M\). Whenever that zero mode is nonzero, translation-invariance forces \(\alpha=2\beta\). Since \(L_1\omega=0\) and \(L_2\omega=12n\mathbf1\),

\[
\Phi(\omega)=n(\alpha+12\gamma)I\in2nR\,I.
\tag{41}
\]

Thus this universal integral correction cannot remove the factor of two by adding the \(L_2\)-vacuum term. The current-free exception is not being excluded by that test.

The domain restriction matters. These maps are integral for states in \(B\), not for every state in the pairing-dual lattice \(B^\#\simeq B^\vee\). If a sewing coefficient \(\kappa_n\) is known only to lie in \(B^\#\), identifying it with a generic VOA state and applying (36) can introduce denominators from the discriminant of \(B\to B^\vee\). Transposing an integral operator to \(M^\vee\) does not enlarge the integral state domain. Consequently (38) supplies a genuine equivariant bridge, but neither an invariant collision cycle with the selected value nor its quadratic vanishing has been constructed.

## Remaining VOA comparison

The algebraic part is now explicit: the canonical dual, endomorphism multiplication and Tate diagonal supply a quarter-valued refinement on a finite four-state carrier, with selected value (17). Over \(\mathbb Z_2\), the doubled quadratic class (26) gives the exact full quarter-phase and the correctly normalized metabolic target (27).

What has not been constructed is a quadratic comparison identifying the actual raw OPE collision or its finite residue pushforward with this marked carrier. The existing all-\(V\) collision formula is written using VOA states, while (7) keeps state and dual-state slots distinct; the available integral form does not identify those slots perfectly. The maps (36) repair translation equivariance in weight two, with the stated normalization and state-domain restrictions, but do not yet identify the requisite collision cycle.

Holomorphicity has not been shown to produce an isotropic half-module for (26), or to force (17) to vanish over the general DVR. The finite construction applies to every finite free \(M\), so its existence alone imposes no restriction on \(D\). The next necessary input is an actual nondegenerate OPE sewing operation that respects this quadratic refinement and yields the requisite isotropic or boundary data. No claim of universal divisibility or a counterexample is made.

The subsequent [quadratic OPE descent](quadratic-ope-descent.md) constructs the pullback through the actual critical higher-Zhu action and computes the separate half-adjoint integrality and descent defects. It proves that full matrix commutator descent holds exactly for even \(n\), and gives a length-two Witt characteristic target retaining the lost second coordinate for odd \(n\). It also removes the coefficient-degree sign twist by a quadratic Tate isometry, while retaining the Frobenius distinction between the finite diagonal and the direct endomorphism form. The [critical transition residue](critical-transition-state.md) realizes the pairing rank-one operators by actual integral states. None of these comparisons supplies the required quadratic null-homotopy.
