# Nonvacuum relation and critical trace

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The preceding [model construction and finite criterion](frobenius-holomorphic-descent.md) are accepted. The scope remains the full strongly rational holomorphic class without unitarity; no family calculation or independent review is undertaken.

The degree-nine criterion has an exact finite connecting-map formulation, but it cannot be a universal model-selection target. On the conformal-line branch \(V_2=K\omega\), it fails in every admissible model when \(3\nmid n\). That branch is already known to occur in the target class. The useful new construction on this branch is instead a transition through the conformal line: actual integral OPE and Hasse-coordinate operations produce the critical rank-one operators \(uB(v,-)/12\), annihilating every preceding grade. This removes one factor twelve from the pairing order while retaining its exact trace and remaining discriminant.

A partial conformal-channel transition also has an explicit integral state representative. It covers the image of \(x\mapsto x_1\omega\), including primary states; membership of the full rescaled pairing ideal in the ordinary mode or state order is not proved. The existing high-depth insertion obstructions vanish automatically on this branch, leaving the critical trace at its first nonzero pairing depth. No relation killing that trace has been obtained.

## A finite nonvacuum connecting map

Let \(R\) be the supplied DVR at three, with fraction field \(K\), uniformizer \(\pi\), and residue field \(k\). Let \(M\) be an admissible coordinate model with normalized integral form \(B\), and put

\[
P=M\cap\langle\omega\rangle_{\mathrm{VA},K},
\qquad
u=\frac{L_{-2}^3\mathbf1}{3},
\qquad x=T^{(3)}u\in P_9.
\tag{1}
\]

The lattice \(P\) is saturated in \(M\), mode closed, and stable under the supplied coordinate operators. Its generic weight-two space is \(K\omega\). The same rank-one mode-closure argument used in the preceding note gives \(P_2=R\omega\): if \(P_2=Ra\omega\), then \(a^{-1}\in R\) and \((a\omega)_1(a\omega)=2a(a\omega)\) forces \(a\in R\).

Consequently \(B(\omega,P)\subseteq3R\). The pairing annihilator modulo \(3R\) is a vertex ideal, by integral adjoints and skew symmetry, so every ordinary Virasoro image in \(P\), and every literal \((-2)\)-product in \(P\), pairs into \(3R\). The coordinate state \(u\) is present. For \(3\nmid n\), the already proved norm and translation calculation therefore yields

\[
\operatorname{Ann}_R[x]=3R
\quad\text{in}\quad P_9/C^{(-2)}(P)_9,
\tag{2}
\]

with a splitting supplied by \(B(-,x)/B(x,x)\bmod3R\). This conclusion is independent of \(D=\dim V_n\).

For a graded lattice \(L\), form the two-term finite complex, in degrees one and zero,

\[
\mathsf C_9(L)=
\left[
\bigoplus_{r=1}^{8}L_r\otimes_RL_{8-r}
\xrightarrow{D_9}L_9
\right],
\qquad D_9(a\otimes b)=a_{-2}b.
\tag{3}
\]

Its zeroth homology is \(L_9/C^{(-2)}(L)_9\). Saturation of \(P_r\subseteq M_r\) implies saturation of the tensor inclusions in (3); over a DVR one may check this using free complements. Define the quotient complex

\[
\mathsf C_9^{\mathrm{rel}}=\mathsf C_9(M)/\mathsf C_9(P).
\tag{4}
\]

This is a quotient of finite complexes, not a vertex algebra structure on \(M/P\). The short exact sequence of complexes gives

\[
H_1(\mathsf C_9(M))
\longrightarrow H_1(\mathsf C_9^{\mathrm{rel}})
\xrightarrow{\partial}
H_0(\mathsf C_9(P))
\longrightarrow H_0(\mathsf C_9(M)).
\tag{5}
\]

It follows that

\[
\boxed{x\in C^{(-2)}(M)_9
\quad\Longleftrightarrow\quad
[x]\in\operatorname{im}\partial.}
\tag{6}
\]

Explicitly, a relative cycle is represented by a sum of input pairs in (3) whose OPE output lies in \(P_9\), modulo pairs wholly in \(P\). Its connecting image is that output modulo \(C^{(-2)}(P)_9\). If the image equals \([x]\), subtracting a pure-Virasoro input pair gives an actual integral expression for \(x\) as a sum of \((-2)\)-products.

Thus a successful certificate must use non-Virasoro inputs to hit the specific split \(R/3R\) class (2). The generic fiber cannot detect the issue: \(3x=T(T^{(2)}u)\) is already an integral boundary, so \([x]\) becomes zero over \(K\). Generic \(C_2\)-cofiniteness and generic semisimplicity alone do not give the required integral connecting image.

## The conformal-line branch excludes this certificate

Assume

\[
V_2=K\omega,\qquad 3\nmid n.
\tag{7}
\]

For every admissible model, the preceding rank-one argument now applies to its entire weight-two space, giving

\[
M_2=R\omega,\qquad
M_2^\vee=\frac1{12n}R\omega.
\tag{8}
\]

In particular, \(\omega/3\in M^\vee\), independently of \(D\). The opposite OPE gives

\[
L_jM\subseteq M\cap3M^\vee,\qquad
C^{(-2)}(M)\subseteq M\cap3M^\vee.
\tag{9}
\]

Since \(B(x,x)\) is a unit at three, (9) proves

\[
\boxed{x\notin C^{(-2)}(M)_9
\quad\text{for every admissible model on (7).}}
\tag{10}
\]

Equivalently, the class in (2) is never hit by (5) in this branch. Adding states, changing an admissible lattice, or replacing the full relation by a finite-model saturation assertion does not avoid (10).

This branch is nonempty in the target class. The accepted [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result), already used in [module multiplication descent](module-multiplication-descent.md#the-conformal-line-branch-retains-a-proper-critical-ideal), supplies \(n=2^{10414}\) and \(V_2=K\omega\). Its existence and its own divisibility conclusion are inherited, not rechecked. Here \(3\nmid n\). Therefore the assertion that every target admits a model satisfying (6) is false.

There is also a direct obstruction to the simplest proposed extension. The unique positive-weight translation primitive of \(x\) is

\[
a=\frac{T^{(2)}u}{3},\qquad Ta=x.
\tag{11}
\]

Injectivity of \(T\) on positive characteristic-zero grades follows from the \(\mathfrak{sl}_2\) relations and the absence of negative grades. With \(c=24n\), direct Virasoro commutation gives

\[
\begin{aligned}
B(T^{(2)}u,T^{(2)}u)
&=\frac{c(13c^2+564c+6152)}2\\
&=96n(936n^2+1692n+769).
\end{aligned}
\tag{12}
\]

For example, this follows from
\(E^{(2)}T^{(2)}u=T^{(2)}E^{(2)}u+12TEu+78u\),
where \(E=L_1\), the previously computed positive transforms of \(u\), and invariance. Thus the norm of \(a\) has valuation \(-v_\pi(3)\) when \(3\nmid n\). It cannot belong to any integral-pairing model.

The obstruction has an actual finite OPE form even without that restriction on \(n\). The corrected one-pair Casimir \(K_8(a,a)\), if \(a\) were in an admissible model, would be an integral state in its conformal line. Its value is

\[
K_8(a,a)
=\frac{8B(a,a)}{12n}\omega
=\frac{64}{9}(936n^2+1692n+769)\omega.
\tag{13}
\]

The parenthesis is a unit at three for every integer \(n\), contradicting the primitive conformal line. No one-state derivative extension can provide (6).

## An actual transition through the conformal line

Continue under (7). One has \(M_1=0\): \(L_1M_1=0\), while \(L_1Tv=2v\); an element \(Tv\in M_2=R\omega\) is killed by \(L_1\), forcing \(v=0\).

Put \(P_n=M_n\) in this section and define the rescaled critical pairing

\[
\beta(v,w)=\frac{B(v,w)}{12}.
\tag{14}
\]

It is integral. Indeed, the accepted corrected bilinear Casimir has the defining identity
\(B(K_n(v,w),z)=B(o_n(z)v,w)\), and (8) forces

\[
\boxed{K_n(v,w)=\beta(v,w)\omega\in M_2.}
\tag{15}
\]

This obtains an integral pairing without replacing the original VOA form by a perfect form.

For clarity, the actual finite expression for the Casimir row is

\[
\mathsf F_v(w)=K_n(v,w)
=(-1)^n\sum_{j,k\ge0}(-1)^j
(E^{(k)}v)_{2n-j-k-3}E^{(j)}w,
\qquad E^{(j)}=\frac{L_1^j}{j!}.
\tag{16}
\]

This is the accepted [full-grade correction](../../lin-pei-divisibility/work/full-grade-trace-casimir.md#exact-trace-state), applied bilinearly. The sum is finite on each fixed grade and has degree \(2-n\). The input operators \(E^{(j)}\) are supplied integral coordinate distributions; they have not been replaced by ordinary mode words.

For \(u\in M_n\), define the right OPE operation

\[
\mathsf R_u(y)=\frac1n y_1u
=\frac1n\sum_{j\ge0}(-1)^jT^{(j)}u_{j+1}y.
\tag{17}
\]

The second equality is skew symmetry. Division by \(n\) is allowed under (7). This is a finite actual coordinate-mode operator on each finite truncation, and

\[
\mathsf R_u(\omega)=u,\qquad \mathsf R_u(\mathbf1)=0.
\tag{18}
\]

Its composition with (16) therefore gives

\[
\boxed{
\mathsf R_u\mathsf F_v|_{M_n}
=u\otimes\beta(v,-)
=\frac1{12}u\otimes B(v,-).
}
\tag{19}
\]

There is no leakage into a preceding grade. On \(M_m\), the output of \(\mathsf F_v\) has weight \(m-n+2\). For \(m<n-2\) this is negative; for \(m=n-2\) it is a multiple of the vacuum, killed by \(\mathsf R_u\); for \(m=n-1\) it lies in \(M_1=0\). Hence

\[
\boxed{\mathsf R_u\mathsf F_v|_{M_m}=0\qquad(m<n).}
\tag{20}
\]

Equations (19)–(20) construct actual critical operators using nonvacuum inputs and the conformal channel. They apply precisely on the branch where the fixed-\((-2)\) certificate is impossible.

### The pairing order and its exact improvement

Let \(j(v)=B(v,-)\) and \(j_\beta(v)=\beta(v,-)\). In the finite operator order generated by the actual state modes and the supplied Hasse-coordinate operations, (19) realizes the ideal

\[
\widetilde{\mathcal T}_n
=M_n\otimes_Rj_\beta(M_n)
=\frac1{12}\mathcal T_n,
\qquad
\mathcal T_n=M_n\otimes_Rj(M_n).
\tag{21}
\]

The equality is inside the generic endomorphism algebra, and both sides of the first equality consist of integral operators. Adjoint stability makes it a two-sided ideal in the corresponding critical image: multiplication on the right moves an operator to its integral adjoint on the pairing row.

The channel relations are exact:

\[
\mathsf F_v\mathsf R_u
=\beta(v,u)I_{R\omega},
\qquad
(u\otimes\beta_v)(w\otimes\beta_z)
=\beta(v,w)\,u\otimes\beta_z.
\tag{22}
\]

Consequently repeated compositions remain in \(\widetilde{\mathcal T}_n\); they do not automatically produce \(\mathcal T_n/12^2\). If \(J_n=B(M_n,M_n)\), the trace-value ideal becomes \(J_n/12\). With \(e=v_\pi(3)\), every Gram exponent on the critical grade is at least \(e\), and the rescaled pairing lowers every exponent by exactly \(e\). Its first nondegenerate residue quotient therefore recovers the original pairing layer of depth \(e\). No perfectness of this rescaled pairing is asserted.

The scope of the operator order matters. Formula (16) contains divided coordinate operators on its input, and (17) contains them on its output. No integral elimination of those operators has been proved. Thus (21) is established in the coordinate-mode order, not in the ordinary balanced-mode order, the ordinary critical state image \(\mathcal C_n\), or the image of a native Zhu transition kernel. The accepted identification of state and ordinary mode images at three cannot be applied before that missing comparison.

### An integral state on a partial channel

There is nevertheless an explicit state construction on a specified image. For \(x,y\in M_n\), put

\[
p_x=x_1\omega,\qquad
\iota(y)=(-1)^n\sum_{k\ge0}E^{(k)}y,
\]

and define the integral state

\[
\mathcal R_n(x,y)=
\sum_{i=0}^{2}(-1)^i\binom{2n-2+i}{i}
\operatorname{Res}_z
\frac{(1+z)^{2n}}{z^{2n-1+i}}
Y(x,z)\iota(y).
\tag{22a}
\]

This is the generalized Zhu composition through grade two: the product formula and composition identity of [Dong–Jiang, Section 2 and Lemma 4.1](https://arxiv.org/pdf/math/0601626v2) identify its critical action with \(x_1(y_1)^\dagger\). The generic identity applies integrally because every displayed state and coefficient is integral. Since \(M_2=R\omega\), invariance gives

\[
(y_1)^\dagger z
=\frac{B(p_y,z)}{12n}\omega,\qquad
\boxed{o(\mathcal R_n(x,y))|_{M_n}
=\frac{p_xB(p_y,-)}{12n}.}
\tag{22b}
\]

On an old grade \(m<n\), the intermediate grade is \(m-n+2\). It is negative, \(M_1=0\), or the vacuum, killed by \(x_1\). Thus (22a) annihilates every old grade and has image in the actual critical transition ideal \(I_n\).

Let \(S_n(a,b)\) be the accepted [critical transition state](critical-transition-state.md), acting as \(aB(b,-)\) on \(M_n\) and zero below it. If \(\tau_n\) denotes the torsion kernel of the physical level-\(n\) presentation, then

\[
12n[\mathcal R_n(x,y)]_n-[S_n(p_x,p_y)]_n\in\tau_n.
\tag{22c}
\]

For Virasoro-primary \(x,y\), one has \(p_x=nx\), so the operator in (22b) is
\(n\,xB(y,-)/12\), and
\(12[\mathcal R_n(x,y)]_n-n[S_n(x,y)]_n\in\tau_n\).
This gives actual state representatives for the rescaled pairing operators on the primary image.

The limitation is explicit: \(p_x\) kills \(T^2V_{n-2}\), since \((T^2a)_1=0\). On a derivative \(Tv\) of a primary of weight \(n-1\), it acts as \((2-n)Tv\); this coefficient can be a nonunit at three. Therefore (22a) does not realize the entire ideal (21). Its old presentation class can also be torsion rather than zero; physical annihilation of old grades is not asserted to place it in the native transition kernel. Higher descendant channels or transport from lower grades would require their own integral formulas, retaining these nonunit \(\mathfrak{sl}_2\) coefficients; no such recursive coverage is claimed.

## Where the critical trace remains

The conformal-line branch makes the previous insertion obstruction completely explicit. For any \(A\in\operatorname{End}_R(M_n)\), its weight-two trace functional is represented by

\[
\boxed{\kappa_n(A)=\frac{\operatorname{Tr}(A)}{12}\omega.}
\tag{23}
\]

Indeed, pairing with \(\omega\) gives \(n\operatorname{Tr}(A)\), and \(B(\omega,\omega)=12n\).

For the increasing dual filtration used in [Frobenius holomorphic descent](frobenius-holomorphic-descent.md#a-noncentral-extension-of-the-layer-relation), equation (8) gives

\[
U_s=0\quad(s<e),\qquad
U_s=M_2^\vee/\pi M_2^\vee\quad(s\ge e).
\tag{24}
\]

Therefore every \(\delta_b\) with \(b>e\) has zero target in this branch. Its vanishing imposes no condition on \(D\bmod3\).

At the first nonzero depth, the trace remains. Since
\(\operatorname{Tr}(\mathcal T_n)\subseteq12R\subseteq\pi R\),
ordinary matrix trace induces

\[
\mathcal C_n/(\mathcal T_n+\pi\mathcal C_n)
\longrightarrow k,\qquad
[A]\longmapsto\operatorname{Tr}(A)\bmod\pi,
\qquad [I]\longmapsto D\bmod\pi.
\tag{25}
\]

It also annihilates commutators. The conformal-channel construction changes the rank-one ideal as in (21), but supplies no identity expressing \([I]\) as a trace-zero class in (25).

There is an exact torsion-extension version of this remaining issue. If \(M_n=0\), the target is already zero; assume otherwise here. Use the accepted ordinary critical transition ideal \(I_n\), containing \(\mathcal T_n\), and let \(J_n=gR\) with \(g\ne0\). The map

\[
\lambda=\frac{\operatorname{Tr}}g:\mathcal T_n\longrightarrow R
\]

has a connecting class for
\(0\to\mathcal T_n\to I_n\to I_n/\mathcal T_n\to0\).
Since the quotient is finite torsion over \(R\), its concrete representative is

\[
\ell_g:I_n/\mathcal T_n\longrightarrow K/R,
\qquad
[A]\longmapsto\frac{\operatorname{Tr}(A)}g\bmod R.
\tag{26}
\]

This is the standard identification with
\(\operatorname{Ext}^1_R(I_n/\mathcal T_n,R)\); it follows directly by comparing the rational extension \(\operatorname{Tr}/g\) with integral lifts. It factors through the corresponding cocenter. Its vanishing is equivalent to \(\operatorname{Tr}(I_n)=gR\), since the trace of \(\mathcal T_n\) already equals \(gR\).

Here \(J_n\subseteq12R\), so \(r=gn/12\) is integral. If the actual scalar operator \(rI\) belongs to \(I_n\), its class satisfies

\[
\ell_g([rI])=\frac{nD}{12}\bmod R.
\tag{27}
\]

Scalar membership and annihilation of this connecting class are separate finite requirements; neither is asserted. In particular, (26) is not a replacement proof obtained by simply adjoining energy projectors. It identifies the remaining trace with a particular extension of the actual pairing ideal.

## A restricted finite model-selection certificate

The finite connecting problem (6), for the original state \(x=T^{(3)}u\) from (1), remains useful away from the obstruction (10). Within a fixed diagonal scaling ansatz it has a finite exact test.

Choose finite homogeneous quasiprimary strong generators \(S\), including \(\omega\), and let \(e_s\in\mathbb Q\), with \(e_\omega=0\). Form the span of all negative words in \(\pi^{e_s}s\). After finite ramification, rational exponents can be realized as actual elements of the coefficient field.

The required tests are finite: every singular product of two scaled generators must belong to the appropriate graded word lattice; every positive-coordinate coefficient of a scaled generator must belong to its graded word lattice; and \(x\) must belong to the image of \(D_9\) formed from the scaled words of weights at most eight. Mode closure follows from the integral iterate and commutator identities, and quasiprimary adjoints then imply integrality of the normalized form. Positive-coordinate covariance propagates the generator test to words.

These tests need not fix a decomposition in advance. For fixed columns \(C_i\) spanning a rank-\(r\) \(K\)-space, with scaling weights \(w_i(e)\), put

\[
m(e)=\min_{|I|=r}
\left(v(\det C_I)+\sum_{i\in I}w_i(e)\right),
\tag{28}
\]

ignoring zero minors. The target \(\pi^{t(e)}y\) belongs to their column lattice precisely when

\[
m(e)\le
v(\det(C_J,y))+t(e)+\sum_{j\in J}w_j(e)
\quad\text{for every }|J|=r-1.
\tag{29}
\]

Indeed, adjoining the target enlarges the lattice, and equality of the full determinant ideals is equivalent to index one over a DVR. Choosing a minor attaining (28) makes (29), together with the comparisons defining that minimum, a finite list of linear inequalities. Applying this to each of the finite OPE, coordinate, and degree-nine tests gives a finite union of rational polyhedra. It accounts for cancellations and alternate decompositions in those fixed finite maps.

A feasible solution gives the positive-coordinate word model. The accepted negative-coordinate hull construction then supplies integrality of the enlarged model and preserves the already established relation \(x\in C^{(-2)}\). This last step relies on that construction; finite feasibility by itself is not a new proof of negative-coordinate integrality.

This is exact within the stated fixed-generator word-span ansatz with the relation present before taking the hull. It is not a necessity theorem for arbitrary admissible models or for relations first appearing after enlargement. No nonemptiness result for these polyhedra is claimed, and (10) proves emptiness of the relevant successful ansatz on the conformal-line branch.

The full-class problem therefore requires more than a universal degree-nine repair. The parallel [quartic vacuum model](quartic-vacuum-model.md) gives the corresponding caution about quotient-only descent at two. The new conformal-channel operators (19), and their partial integral state realization (22a), retain an actual rescaled critical pairing on the obstructed branch, while (23)–(27) locate the surviving trace. A full integral comparison with ordinary state relations, together with a relation annihilating the selected trace extension, remains missing. The divisibility theorem is not proved.
