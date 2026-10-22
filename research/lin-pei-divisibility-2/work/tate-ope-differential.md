# Tate collision and the moving origin

Status: an explicit integral OPE collision chain map and an explicit cancellation after adjoining a moving origin. The relative obstruction and the missing finite Euler comparison are retained. This does not prove Lin–Pei. Written 2026-10-22.

## Hypothesis and target

The [specified target](../input/01-lin-pei-divisibility.md) is \(12\mid n\dim V_n\), for every strongly rational holomorphic complex VOA of central charge \(24n\). The preceding [actual sewing calculation](sewing-symmetry-prime.md) isolated the critical moment in a cyclically fixed sector. The present note constructs a differential mechanism which uses the nonvacuum OPE.

The arithmetic construction below uses an integral vertex algebra \(A\) over a commutative ring \(R\), with nonnegative integer grading, finite free graded pieces, and the usual iterative translations

\[
E(t)=\sum_{j\geq0}D^{(j)}t^j,\qquad
D^{(j)}a=a_{-j-1}\mathbf1,\qquad
E(s)E(t)=E(s+t).
\tag{1}
\]

For every target VOA and each of the primes 2 and 3, the accepted [genus-zero coordinate-hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) already supplies such a model over a mixed-characteristic DVR \(R\), with graded ranks \(\dim_{\mathbb C}V_h\), the original vacuum and conformal vector, and all coordinate distributions. Its DVR need not be \(\mathbb Z_{(p)}\). The construction therefore applies to the full target class through these existing models. It needs neither a perfect invariant pairing nor cofinite reduction; neither stronger property is assumed. Formal completions are taken in output conformal weight, so (1) and its inverse \(E(-t)\) are defined without dividing by factorials.

## Integral nonvacuum collision

The [cyclic collision construction](cyclic-collision-complex.md) proves the following formulas directly from vertex locality, creation, and translation covariance.

For three inputs, use the points \((0,x,y)\) and the ring

\[
S_3=R[x,y,(xy(x-y))^{-1}].
\]

Let

\[
\sigma_3(x)=y-x,\qquad \sigma_3(y)=-x,\qquad
G_3=E(x)\sigma_3.
\tag{2}
\]

Then \(G_3^3=1\). For four inputs, use \((0,x,x+y,y)\) and

\[
S_4=R[x,y,(xy(x+y)(x-y))^{-1}],
\]

with

\[
\sigma_4(x)=y,\qquad \sigma_4(y)=-x,\qquad
G_4=E(x)\sigma_4.
\tag{3}
\]

Here \(G_4^2=E(x+y)\sigma_4^2\) and \(G_4^4=1\). The state-valued rational OPE at the indicated points gives maps

\[
\mu_r:A^{\otimes r}\longrightarrow\mathscr M_r,
\qquad
\mu_r g_r=G_r\mu_r,
\qquad r=3,4,
\tag{4}
\]

where \(g_r\) rotates the tensor factors and \(\mathscr M_r\) is the homogeneous rational completion specified in the companion note. Therefore (4) is a map of the periodic Tate complexes, whose consecutive differentials are \(1-g_r,N_r\), respectively \(1-G_r,N_r\), with \(N_r=1+g_r+\cdots+g_r^{r-1}\) or its target analogue.

The construction in (3) avoids the invalid one-variable orbit \((0,z,2z,3z)\) over \(\mathbb Z/4\): only \(x,y,x+y,x-y\) are inverted, never the integer 2.

The total Euler operator

\[
\mathcal E=L_0-x\partial_x-y\partial_y
\tag{5}
\]

commutes with \(G_r\), and \(\mu_r\) carries total input conformal weight to its \(\mathcal E\)-eigenvalue. Thus it is the total weight \(rh\), not \(h\), on \(v^{\otimes r}\) for \(v\in A_h\). Nevertheless the integer-valued operator

\[
\mathcal B_r=\binom{\mathcal E}{r}
\tag{6}
\]

is defined on homogeneous pieces and preserves the integral coefficient module. On these diagonal tensors,

\[
\binom{3h}{3}\equiv h\pmod3,\qquad
\binom{4h}{4}\equiv h\pmod4.
\tag{7}
\]

The second identity follows by extracting the coefficient of \(z^4\) from
\((1+z)^{4h}\equiv(1+2z^2+z^4)^h\pmod4\).
Thus the collision map has a genuine integral operation retaining the required energy factor modulo three and four. This does not yet identify a finite trace of (6) with \(h\dim V_h\).

## Explicit trace-one cancellation

Adjoin a variable \(t\) and extend the coefficient action by

\[
\sigma_r(t)=t+x.
\tag{8}
\]

For \(r=3\), its orbit is \(t,t+x,t+y\). For \(r=4\), its orbit is \(t,t+x,t+x+y,t+y\). The pairwise differences are already units in \(S_r\). Extend \(G_r=E(x)\sigma_r\) semilinearly to the output-weight completion

\[
\widetilde{\mathscr M}_r=\mathscr M_r[t].
\]

The brackets here allow the same completion as before; each scalar polynomial needed below has finite \(t\)-degree. The original collision map embeds in this enlarged target as the part independent of \(t\).

**Trace-one lemma.** In the enlarged coefficient rings,

\[
u_3=\frac{t^2}{xy},\qquad
u_4=-\frac{t^3}{xy(x+y)}
\tag{9}
\]

satisfy

\[
N_r u_r=\sum_{i=0}^{r-1}\sigma_r^i(u_r)=1.
\tag{10}
\]

**Proof.** Put \(t_i=\sigma_r^i(t)\). Lagrange interpolation of \(X^{r-1}\) at the \(r\) points \(t_i\) gives

\[
\sum_{i=0}^{r-1}
\frac{t_i^{r-1}}{\prod_{j\ne i}(t_i-t_j)}=1.
\]

The summands are the \(\sigma_r\)-translates of the \(i=0\) summand, which equals (9). All denominators are products of the explicitly inverted collision differences. ∎

Consequently the entire Tate complex of \(\widetilde{\mathscr M}_r\) is exact, including the nonvacuum OPE images. Here is the explicit cancellation, valid for any semilinear module over a coefficient ring with a trace-one element \(u\).

If \(Gm=m\), then

\[
N(um)=m.
\tag{11}
\]

If \(Nm=0\), set \(s_i=\sum_{j=0}^{i-1}G^jm\), with \(s_0=s_r=0\), and

\[
v=\sum_{i=0}^{r-1}\sigma^i(u)s_i.
\]

Since \(Gs_i=s_{i+1}-m\), one obtains

\[
Gv=v-m,\qquad (1-G)v=m.
\tag{12}
\]

Equations (11)–(12) give primitives for both alternating Tate differentials, without an inverse to 3 or 4.

This auxiliary extension also has a geometric coordinate interpretation. Multiplication by \(E(t)\) gauges the translation-twisted action into the coefficient action:

\[
E(t)G_rE(-t)=\sigma_r,
\tag{13}
\]

because \(\sigma_r(t)=t+x\). In this presentation \(E(t)\mu_r\) is the OPE with a moving origin and is equivariant for the coefficient action. Thus the cancellation is compatible with the actual nonvacuum vertex products, rather than being an arbitrary differential placed on the state space.

Assigning degree one to \(x,y,t\), both elements (9) have degree zero. The operator

\[
\widetilde{\mathcal E}
=L_0-x\partial_x-y\partial_y-t\partial_t
\]

commutes with the action and with the gauge change (13). The cancellation above preserves its homogeneous weight.

## The relative cycle retains the obstruction

The exact cancellation after adjoining \(t\) must not be confused with cancellation in the fixed-origin target. Evaluation at \(t=0\) is not equivariant:

\[
\left.\sigma_r(t)\right|_{t=0}=x,\qquad
\sigma_r\!\left(\left.t\right|_{t=0}\right)=0.
\tag{14}
\]

There is a stronger exact statement. Let

\[
\mathscr Q_r=\widetilde{\mathscr M}_r/\mathscr M_r,
\]

where \(\mathscr M_r\) is the \(t\)-independent submodule. The short exact sequence is equivariant. Since the enlarged module has vanishing Tate cohomology, its connecting maps give

\[
\widehat H^i(C_r,\mathscr Q_r)
\simeq
\widehat H^{i+1}(C_r,\mathscr M_r).
\tag{15}
\]

For an invariant \(m\in\mathscr M_r\), the relative element

\[
\overline{u_rm}\in\mathscr Q_r
\tag{16}
\]

is a norm cycle, since its norm is \(m=0\) in the quotient. The connecting homomorphism sends its class to \([m]\). In particular, for a homogeneous state \(a\), one can take

\[
m=\mathcal B_r\mu_r(a^{\otimes r}).
\tag{17}
\]

This constructs an actual relative cycle from the nonvacuum collision, with divided Euler weight (7). The moving-origin procedure transfers the fixed-origin obstruction into a relative class; it does not make that class disappear.

Neither target has an established finite Euler characteristic equal to \(n\dim V_n\). Homogeneous coefficient spaces already contain infinitely many independent degree-zero functions such as powers of \(t/x\), together with the shape ratios from \(S_r\). Output conformal weights are also completed. Weight-preservation of the primitives therefore does not justify a finite supertrace or a rank-divisibility argument. Removing the extra coordinate by (14) would discard equivariance exactly where the relative class (16) records the obstruction.

## Nonvacuum Frobenius and Cartier support

There is a complementary exact local calculation for a vertex algebra \(A\) in characteristic \(p\). For notational simplicity the displayed coefficient formulas first use \(\mathbb F_p\); for a general residue field use the Frobenius twist, or extend scalars to its algebraic closure, which preserves each graded dimension. Define

\[
\Phi(a)=[a^{\otimes p}]
\in\widehat H^0(C_p,A^{\otimes p}).
\]

This is additive: in the expansion of \((a+b)^{\otimes p}\), every mixed tensor orbit has length \(p\) and is a norm. A basis gives a vector-space isomorphism with the Frobenius twist of \(A\). The quotient inherits vertex products because norms form an ideal in the fixed vertex algebra; the general Tate vertex-algebra construction is recalled in Urano, [*A Composite Order Generalization of Modular Moonshine*, Section 2](https://sigma-journal.com/2021/110/sigma21-110.pdf).

Expanding the tensor product of the actual vertex fields and discarding those same full orbits proves the full OPE formula

\[
Y(\Phi(a),z)\Phi(b)
=\sum_m\Phi(a_mb)\,z^{-p(m+1)}.
\tag{18}
\]

Thus nonvacuum products survive on the Tate diagonal; after \(w=z^p\), they are precisely the original products. Ordinary total translation and total \(L_0\) vanish there, whereas the actual divided operations obey

\[
D_{\mathrm{tot}}^{(p)}\Phi(a)=\Phi(Ta),
\qquad
\binom{L_{0,\mathrm{tot}}}{p}\Phi(a)=h\,\Phi(a)
\quad(a\in A_h).
\tag{19}
\]

The second identity is Lucas's congruence \(\binom{ph}{p}\equiv h\pmod p\). It is not an ordinary \(L_0\)-contraction of a weight-\(ph\) vector.

A local collision residue also has an exact Cartier description. For a Laurent one-form \(f(z)\,dz=\sum_jf_jz^j\,dz\), set

\[
\mathcal C(f(z)\,dz)
=\sum_m f_{p(m+1)-1}\,w^m\,dw
\]

over \(\mathbb F_p\). Then (18) gives

\[
\operatorname{Res}_z f(z)Y(\Phi(a),z)\Phi(b)\,dz
=\Phi\!\left(
\operatorname{Res}_w
Y(a,w)b\,\mathcal C(f(z)\,dz)
\right).
\tag{20}
\]

For \(f=1\), the residue is zero; for \(f=z^{p-1}\), it is \(\Phi(a_0b)\). Over a general perfect residue field, put \(f_{p(m+1)-1}^{1/p}\) in the Cartier expression and regard \(\Phi\) as Frobenius-semilinear; the same identity holds. Formula (20) is an explicit nonvacuum collision operation. Its vanishing or nonvanishing is governed by actual OPE products, not by the cyclic tensor dimension alone.

The [translation Cartier construction](translation-cartier.md) gives a further actual vertex algebra

\[
\ker T/\operatorname{im}T^{p-1},
\qquad
a'_mb=a_{p(m+1)-1}b,
\qquad
D'^{(r)}=D^{(pr)}.
\tag{21}
\]

It uses \(T^p=0\), the iterative translation identities, and a reindexing of the Borcherds identity. No assertion that this construction preserves the critical finite rank is made.

One genuine partial cancellation at \(p=3\) follows from the Virasoro action. If \(Ta=0\) and \(L_0a=ha\), then

\[
T^2L_1^2a=4h(2h-1)a.
\tag{22}
\]

For \(h\equiv1\pmod3\), the coefficient is 1, so \([a]=0\) in (21). In particular this applies to the characteristic-three reduction of every target's coordinate-hull model. It does not handle the residue classes \(h\equiv0,2\pmod3\), and it supplies no critical trace comparison. It is a concrete OPE/Virasoro cancellation which survives the total-weight correction, rather than a claim of universal acyclicity.

## Remaining comparison

The forward construction is now explicit: actual OPE collisions give integral \(C_3/C_4\) Tate-chain maps; divided Euler operators retain the energy factor modulo three and four; and a moving origin supplies integral primitives for their images. Equation (15) states exactly what remains after returning to fixed-origin data.

A proof of the target would still need to realize the critical finite trace in this relative theory, identify it with \(n\dim V_n\), and show the relative class vanishes or has the required integral index. The required local integral models are already available; the missing input is this finite relative comparison. It follows neither from the trace-one primitive, from the Cartier quotient, nor from complex holomorphicity.

The [finite pushforward continuation](collision-finite-trace.md) removes the unbounded origin variable while preserving the relative class. It also proves that every additive Tate pushforward remaining on the open four-point configuration is killed by two. Retaining a collision divisor gives a finite residue module with a full \(R/4R\) class. Its actual OPE comparison with the selected rank, including nondegenerate sewing, is the next missing construction; the [square-zero OPE model](square-zero-ope-model.md) shows that generic vertex-algebra identities alone cannot supply that comparison.
