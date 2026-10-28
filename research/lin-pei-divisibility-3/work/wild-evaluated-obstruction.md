# The evaluated wild class and the full current source

The order-independent target is the evaluated class \(nf_V\nu\), or its ternary CM value \([8nP_V(0)]\). The integral norm-one selector and its polar transgression are available, but a new full-current relation must act after the actual VOA evaluator is applied. A vacuum-preserving map into a primal state bundle is not assumed.

This eighth-batch note retains the full integral current source, the physical dual where it occurs, the original node scale \((2u^3)^2=-3\beta\), and the completed central determinant. The [entry](../ENTRY.md) was reread in full. These are author derivations; the universal divisibility assertion remains open.

## The actual evaluated target

Write
\[
a=P_V(0),\qquad f_V=\Delta^n Z_V,\qquad \beta^2=-3.
\]
The accepted [modular stress extension](modular-stress-extension.md) identifies the obstruction to an integral evaluated rank-two lift as
\[
nf_V\nu=na_n\Delta^n\nu,\qquad
\operatorname{Ann}_R(\Delta^n\nu)=12R,\qquad
a_n\equiv\dim V_n\pmod{24R}.
\tag{1}
\]
At the good equianharmonic curve, the corresponding marked coefficient is \([8na]\in R/3R\). This value is independent of a choice of conformal order or an augmented shrinking of the primal seed.

The actual wild cover has
\[
B_\infty=R[[s]][z]/(z^3-\beta sz^2-s^2z+s),\qquad
d=s(s^2+3\beta).
\]
With \(M=B_\infty[d^{-1}]\) and \(\mathcal P=M/B_\infty\), the [polar calculation](wild-boundary-holomorphic-relation.md#exact-wild-transgression) gives
\[
H^1(C_3,\mathcal P)\xrightarrow[\sim]{\delta}
H^2(C_3,B_\infty)
=R[[s]]/(\beta,s)^2,\qquad
\delta[\overline h]=[1].
\tag{2}
\]
Here \(h\) is the actual integral norm-one coefficient on the punctured cover, constructed from the good-CM collision kernel. Multiplication by \(8na\) represents the marked constant class. The \(s\)-component, killed by \(\beta\), is retained; it is not identified with the constant \(R/3R\) summand.

The stress component of the full current comparison is already explicit:
\[
NW_{\mathrm{CM}}
=-3\beta\left(\sum_j\omega_j^{(q)}-8n\mathbf1\right).
\tag{3}
\]
Its ramification and central contacts are inputs. Replacing its selector or changing its stress normalization supplies no new relation for (1).

## Integral evaluation of every primal collision block

There is a positive extension of the accepted good-curve one-point evaluator. Let \(E/R\) be the fixed smooth elliptic curve, let \(\eta\) be its integral invariant differential, and choose an integral parameter \(t\) at its origin with \(\eta/dt|_0=1\). Translation of this formal parameter trivializes the full finite state bundles along \(E\). The accepted integral positive-coordinate action supplies all transition and Hasse coefficients in this trivialization.

**Primal collision proposition.** Suppose the actual generic-fiber vacuum correlators are normalized by the same Hodge frame and satisfy their algebraic geometric OPE. If every primal one-point value belongs to \(R\), then every finite primal multipoint correlator extends integrally over the separated configuration space, with its full allowed collision pole divisor. Its finite current and collision residues are integral in the corresponding relative principal-part modules.

The generic-fiber correlation and OPE input is the actual VOA construction, as described in [Frenkel, *Vertex algebras and algebraic curves*, §5](https://www.numdam.org/article/SB_1999-2000__42__299_0.pdf) and [Huang, arXiv:math/0303049v4](https://arxiv.org/abs/math/0303049v4). The argument below extends those given functions integrally; it does not construct a different block or change its vacuum normalization.

For two insertions, fix the second at the origin. In the translated state frames the correlator is a scalar meromorphic function \(F\) on \(E_K\), with a finite pole at the origin. Its geometric OPE has the form
\[
F(t)=\sum_{r\ge-r_0}
\epsilon_{\mathrm{CM}}\bigl(c_r(a,b)\bigr)t^r,
\qquad c_r(a,b)\in S.
\tag{10}
\]
The \(c_r\) are the actual coordinate-corrected OPE coefficients. Every fixed Laurent coefficient uses finitely many integral modes and Hasse coordinate terms. In particular, the principal part and the regular coefficient of \(t^0\) are integral.

For a positive pole divisor \(D\), the exact relative principal-part sequence is
\[
0\longrightarrow R
\longrightarrow H^0(E,\mathcal O_E(D))
\longrightarrow\operatorname{PP}_D
\xrightarrow{\operatorname{Res}(-\eta)}R
\longrightarrow0.
\tag{11}
\]
The residue of the principal part in (10) is zero over \(K\), since the actual correlator has no further pole. It is therefore zero over \(R\). Sequence (11) supplies an integral meromorphic lift \(G\) of that principal part. The difference \(F-G\) is constant, and its constant is integral because the \(t^0\) coefficients of both \(F\) and \(G\) are integral. Hence \(F\) is the required integral section.

For \(m\) insertions, work over the base \(B\) of the \(m-1\) separated stationary points and let \(P_1\) vary on \(E_B\). The polar divisor is
\[
D=\sum_{j=2}^m N_jP_j.
\]
Its relative principal-part sequence is
\[
0\longrightarrow\mathcal O_B
\longrightarrow\pi_*\mathcal O_{E_B}(D)
\longrightarrow\operatorname{PP}_D
\xrightarrow{\operatorname{Res}(-\eta)}
\mathcal O_B\longrightarrow0.
\tag{12}
\]
The vanishing \(R^1\pi_*\mathcal O(D)=0\) follows from the positive degree of \(D\) on every fiber, so the sequence is compatible with base change. The OPE at each \(P_j\) expresses both the polar coefficients and one regular coefficient through actual \((m-1)\)-point functions. Induction makes them integral. Their total residue vanishes generically and hence integrally. Locally on \(B\), lift the polar part by (12) and fix the remaining constant with the regular OPE coefficient at \(P_2\). These local extensions agree on overlaps because their generic fibers are the same actual correlator. This proves the proposition.

This argument preserves the finite current differential: expanding an actual two-current collision produces the same OPE coefficients before or after evaluation, and the full residue theorem retains all endpoints. It uses primal state modes only and no inverse physical Gram matrix.

The pole divisor is essential. If marked sections collide in the special fiber, a pullback of the integral meromorphic section can have fractional separate-disc expansions. Thus this theorem applies directly to the three separated good attachment nodes, but does not make the coalescing ramification discs or the original \(q=2u^3Y\) coordinate integral. The collective pole module in (12) must remain in that comparison.

For the same reason, a literal-dual endpoint or a selected fractional state does not fall under the proposition merely because its generic-fiber OPE exists. The theorem supplies an actual evaluated map on every primal face of the finite collision source. A comparison of its remaining mixed faces with the relative evaluator is still required.

## A strict evaluated summand on the unit branch

Let \(\mathsf C_{\mathrm{CM}}(S)\) be the actual homological current complex of primal insertions on the good elliptic curve with its marked origin. It includes the full Hasse current relations and the non-Virasoro generators. The elliptic automorphism acts on this complex by the actual coordinate action.

After removing the unit Hodge factor \(2^{4n}\), the accepted primal section gives a chain map
\[
\epsilon_a:\mathsf C_{\mathrm{CM}}(S)\longrightarrow R[0],
\qquad \epsilon_a(\mathbf1)=a.
\tag{4}
\]
It is \(C_3\)-equivariant: the vacuum Hodge character is \(\zeta^{12n}=1\). The fixed vacuum is a chain map
\[
\iota:R[0]\longrightarrow\mathsf C_{\mathrm{CM}}(S).
\]
Thus \(\epsilon_a\iota=a\), as an identity of equivariant complexes, before taking any state quotient or cohomology.

On the hypothetical forbidden branch \(3\nmid n,a\), \(a\) is a unit. Therefore
\[
\epsilon=a^{-1}\epsilon_a,\qquad
\epsilon\iota=1,\qquad
\mathsf C_{\mathrm{CM}}(S)
\cong R[0]\oplus\ker\epsilon
\tag{5}
\]
as equivariant complexes. This is a strict splitting; it does not use perfect physical pairing or an integral semisimplicity theorem.

Any retained cyclic totalization consequently has the split summand
\[
H^2(C_3,R)=R/3R
\hookrightarrow
\mathbb H^2(C_3,\mathsf C_{\mathrm{CM}}(S)).
\tag{6}
\]
Without assuming \(a\) a unit, the actual evaluated composition on this constant summand is still
\[
(\epsilon_a)_*\iota_*([8n])=[8na].
\tag{7}
\]
Thus the full primal current source already carries the evaluated constant class with its actual vacuum value.

Equation (6) is a conditional obstruction, not a theorem excluding a new holomorphic OPE proof. A universal source boundary for the marked class would contradict (6) on the forbidden branch and prove that this branch cannot occur. What does not follow is such a boundary merely from a finite presentation, a bounded torsion conductor, or normalization of the primal vacuum.

## The finite differential carrier does not change the value

The [constructed logarithmic carrier](cofinite-logarithmic-operator.md) uses
\[
\mathscr D_A=A[\delta;q\partial_q],\qquad
G(\delta)=\delta(\delta-1)(\delta-2)(\delta-3),
\qquad A=R[[q]],
\]
and the actual derived quotient
\[
\mathsf Q_{12}
=\bigl(\mathscr D_A/(12,G(\delta))\bigr)
\otimes_{\mathscr D_A}^{\mathbf L}\mathsf C_A(S).
\tag{8}
\]
Its zeroth homology is finite over \(A/12A\), with a state-weight generator bound independent of the jet order. The full selected relative map factors through it, and the actual stress column evaluates as
\[
[q^n]\overline{\mathsf Z}(\omega)
=[q^n](q\partial_q)P(q)=n\dim V_n\pmod{12R}.
\tag{9}
\]
The polynomial rows are evaluation relations; they are not additional global Ward boundaries. Accordingly, (8) is a finite location for the desired identity, not its vanishing.

There is also no integral substitution of the good CM point into a formal Tate \(q\)-series. The geometric comparison must pass through the algebraic state-to-Hodge section or the full algebraic current family. The ordinary Tate chart has \(b_2=1\), whereas the good CM chart has \(b_2=4\beta\). The good-CM norm-one kernel was constructed separately precisely to retain this transition.

## An actual non-Virasoro evaluated relation

The companion [primary CM calculation](cm-primary-evaluation-ideal.md) gives a concrete relation on actual evaluated descendants. Let \(b\in S_4\) be an actual integral Virasoro-primary state and write its integral one-point form as
\[
F_b=c_4G,\qquad
G=\lambda\Delta^n+c_4^3H,\qquad
G_0=G(E,\eta),\quad H_0=H(E,\eta).
\tag{13}
\]
Here \(G\in M_{12n}(R)\), \(H\in M_{12n-12}(R)\), and \(G_0,H_0\in R\). These subscripts denote CM evaluation.

The geometric convention is essential:
\[
c_4(E,\eta)=0,\qquad c_6(E,\eta)=-96\beta,\qquad
c_6=-E_6^{\mathrm{an}},\qquad
\mathcal D c_4=\frac{c_6}{3}.
\tag{14}
\]
The usual Fourier-normalized analytic Eisenstein series and the geometric \(c_6\) have opposite signs. The companion computation uses (14) throughout.

In the original integral coordinate \(z=-X/Y\), the complete Ward and coordinate calculation gives

| Actual primal state | Good-CM value |
| --- | --- |
| \(L_{-2}b\) | \(-32\beta G_0\) |
| \(L_{-2}^2b\) | \(256(3n+5)G_0\) |
| \(L_{-2}^3b\) | \(384\beta(12n^2+53n+54)G_0\) |
| \(L_{-2}^4b\) | \(-6144(12n^3+99n^2+254n+201)G_0+2^{23}\cdot27H_0\) |

The derivation retains every positive-Virasoro Ward term, the finite coordinate transport through weight twelve, and the derivative of \(G\). It computes the original integral states using rational auxiliary coordinates; it does not declare an Abel logarithm or square-bracket state lattice integral.

Thus there is a positive unit channel:
\[
\ell_z(L_{-2}^2b)\in R^\times
\quad\Longleftrightarrow\quad G_0\in R^\times.
\tag{15}
\]
There is also a genuine evaluated saturation for the fourth descendant:
\[
\boxed{
\ell_z(L_{-2}^4b)\in3R,\qquad
\ell_z\left(\frac{L_{-2}^4b}{3}\right)\in R,\qquad
\ell_z\left(\frac{L_{-2}^4b}{3}\right)
\equiv2nG_0\pmod{3R}.
}
\tag{16}
\]
Equation (16) asserts integrality of one actual CM evaluation. It does not assert that \(L_{-2}^4b/3\) belongs to \(S\), that its full coordinate orbit is evaluated integrally, or that a physical-dual cap has become integral.

This is new evaluated VOA data, but it has not been related universally to \(a=P_V(0)\). Existence of an actual primary \(b\) with \(G_0\) a unit is not assumed. In particular, (16) cannot be substituted for the desired vanishing of \([8na]\).

## The surviving finite channel

The same companion note starts with an actual integral primary state, rather than a rational primary projection. The ambient modular-form space has exact CM image ideal \(R\) for weights divisible by twelve, \(3\beta R\) for weights congruent to six modulo twelve, and zero otherwise. This is an upper bound for the actual VOA primary evaluations; surjectivity of the primary-to-modular-form map is not asserted. Position/Hasse descendants remain in the ideal of their actual primary value. The table above shows why arbitrary negative Virasoro descendants require their complete additional contacts.

For the sphere carrier \(Q(g,j;\varphi)\), the surviving ternary indices satisfy \(j\equiv2\pmod3\), but the dual grade is \(\operatorname{wt}(g)-j-1\). Its contribution is part of the source. A closed sphere generator has total global degree zero: the state energy is canceled by the literal dual grade. The Cartan homotopy therefore does not supply an additional factor \(\operatorname{wt}(g)-j-1\). The actual translation relation retains the factor \(j+1\), which is already divisible by three in these channels.

For \(L_{-2}^2b\), the vacuum-dual index is \(j=7\), which the actual integral translation residue eliminates. Its surviving modes \(j=2,5\) retain dual grades five and two. The weight-twelve state \(L_{-2}^4b\) has resonant vacuum-dual index \(j=11\), but its completed evaluation vanishes modulo three by (16). If \(b\) is itself a strong generator, the accepted strong-word reduction returns these descendants to its original \(j=2\), dual-grade-one channel and the retained stress/current channels.

The primal collision proposition supplies the integral evaluated map on the primal parts of these finite residues. The remaining step is the actual mixed OPE and physical-dual endpoint comparison with (2), or a holomorphic relation identifying its evaluated image with a boundary. The divided-descendant relation (16) gives a concrete test value for that comparison, while the target \(nf_V\nu\) remains unproved.
