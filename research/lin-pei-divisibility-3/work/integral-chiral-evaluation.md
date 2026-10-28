# Integral Tate trace evaluation and the marked dual insertion

The original conformal seed now has an explicit integral genus-one trace evaluator on finite Tate jets. It respects the actual mode identities, Hasse translation relations, and the paired node sections at \(xy=q\). Its vacuum value is a unit. For the full current quotient whose characteristic-zero fiber is the canonical rational holomorphic coinvariant, the evaluator identifies the quotient by \(R\)-torsion with \(R[q]/(q^{N+1})\).

This constructs an arithmetic evaluation for seed insertions. It does not extend that evaluation to the selected invariant-form dual insertion or its quadratic sewing operation. The latter has an explicit finite fractional ideal of trace values. The target \(n\dim V_n/12\) reappears as the vacuum contact when the actual critical dual state is changed to a logarithmic coordinate. That coordinate change is not being treated as an integral formal coordinate.

These are author derivations awaiting independent review. The universal proposition remains unresolved.

## Coefficient and finite source

Use the [same-character arithmetic representative](arithmetic-finite-presentation.md) and the [full integral coordinate seed](integral-coordinate-action.md). Let \(R\) be a DVR over two or three, with fraction field \(K\), and let
\[
S=\bigoplus_{m\ge0}S_m,\qquad S_0=R\mathbf1,\qquad c=24n.
\]
Every \(S_m\) is finite free; the seed is mode-closed and carries the integral formal-coordinate action, divided translations, and integral normalized invariant form.

Fix
\[
A_N=R[q]/(q^{N+1}),\qquad K_N=K[q]/(q^{N+1}).
\]
The starting trace window consists of \(S_0,\ldots,S_N\). Modes are multiplied before taking this trace; intermediate grades can exceed \(N\). The exact commutator below eliminates those returns rather than projecting each mode separately. State inputs retain finite support in conformal weight. No completion by arbitrary state-valued Hasse antiderivatives is used.

Write
\[
P(q)=\sum_{m\ge0}d_mq^m,\qquad d_m=\operatorname{rank}_R S_m,
\]
and for a homogeneous state \(a\),
\[
\mathsf Z(a;q)=\sum_{m\ge0}\operatorname{Tr}_{S_m}(o(a))q^m.
\tag{1}
\]
Both series are integral, and \(P(0)=1\). The usual VOA character is \(q^{-n}P(q)\); the vacuum shift is restored by that monomial and is not absorbed into an untracked normalization.

## An integral Tate two-point kernel

For \(a\in S_h\), \(b\in S_k\), set
\[
A_d=a_{h-1-d},\qquad B_d=b_{k-1-d}.
\]
Thus \(A_d\) and \(B_d\) raise conformal degree by \(d\). Let
\[
T_d(q)=\operatorname{Tr}_S(A_dB_{-d}q^{L_0}),\qquad
C_j(q)=\mathsf Z(a_jb;q).
\]
Every coefficient is a trace between finite free grades. Cyclicity between these grades gives
\[
T_d(q)=q^d\operatorname{Tr}_S(B_{-d}A_dq^{L_0}).
\tag{2}
\]
The literal mode commutator is
\[
[A_d,B_{-d}]
=\sum_{j\ge0}\binom{h-1-d}{j}\,o(a_jb).
\tag{3}
\]
Only finitely many \(j\) occur. For \(r>0\), equations (2)–(3) give
\[
T_{-r}
=\frac{\sum_j\binom{h-1+r}{j}C_j}{1-q^r},
\qquad
T_r
=-\frac{q^r\sum_j\binom{h-1-r}{j}C_j}{1-q^r}.
\tag{4}
\]

Let \(\mathcal Y(a,x)=x^hY(a,x)\). For the ordered annular trace
\[
F_{a,b}(t,q)
=\operatorname{Tr}_S\bigl(\mathcal Y(a,1)\mathcal Y(b,t)q^{L_0}\bigr)
=\sum_{d\in\mathbb Z}T_d(q)t^{-d},
\]
one obtains
\[
\boxed{
F_{a,b}(t,q)=T_0(q)+\sum_{j\ge0}K_{h,j}(t,q)C_j(q),
}
\tag{5}
\]
where
\[
K_{h,j}(t,q)=
\sum_{r\ge1}
\frac{\binom{h-1+r}{j}t^r
-\binom{h-1-r}{j}(q/t)^r}{1-q^r}.
\tag{6}
\]
This is an integral expansion in the annulus represented by \(t\) and \(q/t\). The only denominators \(1-q^r\) are units in \(R[[q]]\). There is no division by two, three, or a factorial.

Each finite \(q\)-jet has a rational expression with integral coefficients. Indeed,
\[
\sum_{r\ge0}\binom{h-1+r}{j}t^r
=\sum_{\ell=0}^j
\binom{h-1}{j-\ell}\frac{t^\ell}{(1-t)^{\ell+1}},
\]
and for \(m>0\),
\[
[q^m]K_{h,j}
=\sum_{r\mid m}
\left(\binom{h-1+r}{j}t^r
-\binom{h-1-r}{j}t^{-r}\right).
\tag{7}
\]
Thus (5) modulo \(q^{N+1}\) is determined by finitely many integral mode traces and rational functions with poles only at the retained diagonals and node branches.

The additive period is also explicit:
\[
K_{h,j}(qt,q)-K_{h,j}(t,q)=\binom{h-1}{j}.
\tag{8}
\]
To check it, subtract the two geometric expansions and use the rational continuation of the two polynomial power sums. The resulting contact in (5) is
\[
\sum_j\binom{h-1}{j}C_j(q)
=\operatorname{Tr}_S([A_0,B_0]q^{L_0})=0.
\tag{9}
\]
Hence the complete two-point trace is periodic. This proves the period cancellation from actual finite-grade traces; it is not an assumed analytic or arithmetic continuation of an arbitrary character.

## Residue and Hasse compatibility

Use the multiplicative Tate coordinate \(x\), with invariant differential \(dx/x\), and put \(z=x-1\) at the marked identity. Associativity gives the local expansion
\[
\operatorname{Tr}_S\bigl(\mathcal Y(a,1+z)\mathcal Y(b,1)q^{L_0}\bigr)
=(1+z)^h\sum_m z^{-m-1}\mathsf Z(a_mb;q).
\tag{10}
\]
For an integral global Tate function \(f\) regular away from the marked identity, its current residue acts by
\[
\mathcal R_f(a,b)
=\operatorname{Res}_{z=0}
f(1+z)(1+z)^{h-1}Y(a,z)b\,dz.
\tag{11}
\]
The scalar obtained by applying (1) is the corresponding global residue of the periodic two-point function (5). Its branch residues cancel by (2), or equivalently by (8)–(9), so
\[
\boxed{\mathsf Z(\mathcal R_f(a,b);q)=0.}
\tag{12}
\]
All residue extractions are coefficientwise finite. A fixed Laurent pole order and fixed state inputs bound the modes that can contribute.

For example, the integral Tate coordinate has expansion
\[
X(x,q)=\frac{x}{(1-x)^2}
+\sum_{m\ge1}q^m\sum_{r\mid m}r(x^r+x^{-r}-2).
\tag{13}
\]
Its nodal term makes (11) precisely the ordinary circle relation
\[
\mathcal R_X(a,b)\big|_{q=0}
=\operatorname{Res}_{z=0}\frac{(1+z)^h}{z^2}Y(a,z)b.
\tag{14}
\]
The constant function gives the zero-mode commutator residue. The integral Weierstrass Tate coordinates and their differential are described in [Silverman, *The Arithmetic of Elliptic Curves*, Appendix C, §14](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf). Equations (5)–(12) are the mode calculation used here, rather than a claim of an integral square-bracket change of coordinate.

The evaluator also kills every finite Hasse translation relation. Locally,
\[
D^{[r]}(a\otimes f)
=\sum_{i=0}^r T^{[i]}a\otimes\partial_z^{[r-i]}f.
\]
Applying the residue action gives
\[
\operatorname{Res}_z
\sum_{i=0}^r
\partial_z^{[r-i]}f\,
Y(T^{[i]}a,z)
=
\operatorname{Res}_z\partial_z^{[r]}(fY(a,z))
=0
\quad(r>0).
\tag{15}
\]
This uses the Hasse product rule and the creation derivative identity, without dividing by \(r!\). These derivatives concern the state coordinate \(z\), not the smoothing parameter \(q\).

The algebraic current source and its alternating Lie bracket at two and three are proved in [integral-hasse-residue.md](integral-hasse-residue.md). Its finite-state-support convention is retained here. The complementary [elliptic residue complex](integral-elliptic-duality.md) supplies the integral principal-part and Serre-dual normalization.

## The node model at the full nilpotent jet

The normalization has branch coordinates \(x,y\) with \(xy=q\). For a state \(a\in S_h\), the local node frame is the matched pair
\[
\left(
a x^h,\
(-1)^h\sum_{j\ge0}L_1^{[j]}a\,y^{h-j}
\right).
\tag{16}
\]
Its \(R[[x,y,q]]/(xy-q)\)-span, with the two opposite \(d\log\) differentials, is the integral current-sheaf model at the node. Multiplication by \(x^iy^j\) gives the paired \(q^j\) and \(q^i\) branch powers. This retains the full equation \(xy=q\), including nilpotent \(q\)-jets.

The local frame (16) is the integral form of the characteristic-zero node sheaf in [Damiolini–Gibney–Krashen, arXiv:2307.03767v2, §4.4, equations (9) and (12)](https://arxiv.org/html/2307.03767v2#S4.SS4). The same local description appears in Griffin's equation (6.4). The comparison is of the explicit local sheaves, not an import of an integral smoothing isomorphism.

The [matched node trace construction](nodal-twisted-trace.md) supplies the actual propagator
\[
\Delta_N(q)=\sum_{m=0}^N q^m\operatorname{coev}(S_m,S_m^*)
\tag{17}
\]
and proves that all the paired residues in (16) cancel on it modulo \(q^{N+1}\). It uses ordinary functional duals and the complete opposite-mode formula. Converting the second factor in (17) into another physical copy of \(S_m\) is not part of the construction and would restore the original inverse-Gram conductor.

Use the integral smooth state sheaf away from the node and (16) at the node, and glue finite state-height pieces by the accepted integral coordinate action. Their filtered union defines the state-current source. Global Čech sections on the punctured curve retain finite state support; take the algebraic Hasse current quotient and its external residue action. This defines a Lie algebra \(\mathfrak l_N\) acting on \(S\otimes_R A_N\). The local Hasse bracket and residue identities, together with (16), are used over the original ring; no rationality of the special fiber is asserted.

## An actual derived current evaluator

Let
\[
M_N=(S\otimes_R A_N)/\mathfrak l_N(S\otimes_R A_N)
\tag{18}
\]
be the resulting current coinvariant. Equations (12), (15), and (17) give an \(A_N\)-linear map
\[
\mathsf Z_N:M_N\longrightarrow A_N.
\]
Its vacuum value is \(P(q)\bmod q^{N+1}\), a unit. Therefore
\[
\pi_N=P(q)^{-1}\mathsf Z_N,\qquad
\pi_N([\mathbf1])=1
\tag{19}
\]
is an explicitly normalized integral evaluator.

This also defines a morphism on the genuine derived current coinvariants
\[
\mathsf C_N=
A_N\otimes^{\mathbf L}_{U_{A_N}(\mathfrak l_N)}
(S\otimes_R A_N)
\longrightarrow A_N.
\tag{20}
\]
When necessary, use semifree differential graded algebra and module resolutions over \(A_N\). An uncorrected bar tensor over a nonflat coefficient algebra is not being substituted for the derived tensor product. The morphism is induced by the actual residue-invariant functional (19); it exists because the Ward action is annihilated before any homology is taken.

No assertion that (20) is a perfect complex, an Euler index, or the full derived chiral homology complex is needed. Its zeroth homology is precisely (18). A comparison with a richer derived factorization complex must preserve the evaluator and the actual node frames.

## Holomorphicity determines the torsionfree vacuum quotient

For the full current source just specified, flat extension \(R\to K\) recovers the canonical characteristic-zero current sheaf on the same family \(xy=q\). At every finite state height and finite \(q\)-jet, the Čech gluing kernels and algebraic Hasse quotients commute with this flat extension. Passing to finite-state-support filtered unions preserves that statement.

The generic rational and \(C_2\)-cofinite VOA has locally free coinvariants on this formal smoothing: this is [DGK, Example 3.3.2 and Corollary 5.2.6](https://arxiv.org/html/2307.03767v2#S5.SS2). Holomorphicity leaves the single vacuum channel, so
\[
M_N\otimes_RK\simeq K_N.
\tag{21}
\]
This theorem is used only after the integral evaluation (19) and the explicit local-sheaf comparison have been constructed. It is not used to infer integral sewing.

The vacuum class defines an \(A_N\)-linear section of \(\pi_N\). Since (21) has rank one and \(\pi_N\) is nonzero on the vacuum, its kernel becomes zero over \(K\). Every element of the kernel is therefore annihilated by some nonzero element of \(R\). Conversely, every \(R\)-torsion element maps to zero because \(A_N\) is \(R\)-free. Hence
\[
\boxed{
\ker\pi_N=\operatorname{tors}_R M_N,\qquad
M_N\simeq A_N[\mathbf1]\oplus\operatorname{tors}_R M_N,
\qquad
M_N/\operatorname{tors}_R M_N\simeq A_N.
}
\tag{22}
\]
The isomorphism is normalized by the actual vacuum and is compatible with reduction from \(N\) to \(N-1\). No uniform torsion exponent, finite generation of the arithmetic coinvariant, or flatness of its special fiber has been assumed.

Holomorphicity enters through the full generic current quotient in (21). For a rational nonholomorphic VOA, other module channels remain, and the vacuum trace need not have torsion kernel. Replacing this source by finitely many observations on the vacuum grades would lose that distinction, as shown in [marked-derived-saturation.md](marked-derived-saturation.md). All literal state relations and nonvacuum channels are retained until the use of holomorphicity.

## The actual finite ideal of dual trace values

The construction above applies to original seed states. There is a concrete finite fractional module measuring the additional values from the grade-two invariant dual.

Put \(M=S_2\), choose a basis \(a_1,\ldots,a_s\), and let \(G\) be its Gram matrix. Define the actual integral trace rows
\[
r_m=\bigl(\operatorname{Tr}_{S_m}((a_1)_1),\ldots,
\operatorname{Tr}_{S_m}((a_s)_1)\bigr).
\]
For \(b=\sum_i x_i a_i\in M_K\),
\[
\pi_N(b)=P(q)^{-1}\sum_{m=0}^N q^m r_m x.
\tag{23}
\]
The condition \(b\in M^\#\) is \(x\in G^{-1}R^s\). Thus the actual finite fractional \(A_N\)-module generated by the vacuum and all weight-two dual trace values is
\[
\boxed{
I_{N,2}
=A_N+\sum_{i=1}^s A_N g_i(q)
\subset K_N,\qquad
(g_1,\ldots,g_s)
=P(q)^{-1}\sum_{m=1}^Nq^m r_mG^{-1}.
}
\tag{24}
\]
This is basis independent and uses only finite original Gram data and actual zero-mode matrices through grade \(N\). It is not a freely chosen ideal consistent with a rank-one generic line. Its degree-zero coefficient ideal is exactly \(R\), since every positive-weight zero mode kills the vacuum.

Original seed integrality gives a well-defined map
\[
M^\#/M\longrightarrow K_N/A_N,\qquad
[b]\longmapsto\pi_N(b)\bmod A_N.
\tag{25}
\]
In particular, for the actual critical state
\[
\tau_n=\frac D{12}\omega,\qquad D=d_n,
\]
equation (23) gives
\[
\boxed{
\pi_N(\tau_n)
=\frac D{12}\frac{qP'(q)}{P(q)}
\pmod{q^{N+1}}.
}
\tag{26}
\]
The series on the right need not be integral. Its coefficient ideal and the original discriminant class, rather than the primal vacuum quotient (22), contain the remaining arithmetic.

The seed refinement in [integral-elliptic-duality.md](integral-elliptic-duality.md) also makes \(e=\omega/12\) an actual element of \(M^\#\), with its original physical normalization. For that bounded dual state,
\[
\mathsf Z(e;q)=\frac1{12}qP'(q),
\qquad
[q^n]\mathsf Z(e;q)=\frac{nD}{12},
\qquad
\pi_N(e)=\frac1{12}\frac{qP'}P.
\tag{26a}
\]
Thus the target is a specified coefficient of an actual dual-state trace in (24). The construction of the primal evaluator does not prove that coefficient integral. The two-dual residue pairing in the companion note is \(b(t_n,[e])=nD/12\bmod R\), with the same normalization.

## The logarithmic contact and the marked quadratic

The formal logarithmic coordinate \(\ell(z)=\log(1+z)\) belongs to \(K[[z]]\), not generally to \(R[[z]]\). On the stress vector its actual finite coordinate action is nevertheless
\[
U(\ell)\omega=\omega+n\mathbf1.
\]
Indeed the first coefficients \(1,-1/2,1/3\) give the central correction
\((c/2)(1/3-1/4)=n\). For the critical dual state, the same characteristic-zero identity is
\[
U(\ell)\tau_n=\tau_n+\frac{nD}{12}\mathbf1.
\tag{27}
\]
Consequently
\[
\pi_N(U(\ell)\tau_n)
=\frac D{12}\frac{qP'(q)}{P(q)}
+\frac{nD}{12}.
\tag{28}
\]
The constant contact is exactly the target scalar. Nothing in (22) applies to the new term unless an integral source for this dual coordinate change is proved. In particular, the full integral \(\operatorname{Aut}\mathcal O\) action cannot be applied to \(\ell\) as if its coefficients were integral.

The earlier [finite derived source](integral-nodal-source.md) and [quadratic sphere homotopy](holomorphic-vacuum-nullhomotopy.md) retain the class \(t_n=[\tau_n]\), its conductor, and the quadratic value \(nq(t_n)\). Equations (19)–(22) now provide an actual integral genus-one evaluation on their primal state-current terms. Extending it across the original dual insertion, the logarithmic contact (27), or the coherent quadratic primitive still requires a new compatibility identity. The holomorphic circle recursion must keep its nonunit clearing scalar and complete Ward correction in making that comparison.

Thus the integral primal genus-one evaluator and its normalized torsionfree vacuum quotient are constructed. The selected dual and quadratic extension, and therefore universal Lin–Pei divisibility, remain unresolved.
