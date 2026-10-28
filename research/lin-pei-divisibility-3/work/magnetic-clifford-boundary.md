# Clifford normalization in the actual magnetic algebra

The natural magnetic grading has nonzero superdimension on the actual critical negative space. This gives an exact obstruction to a nondegenerate Clifford relation among magnetic odd degree-zero operations, including complete returned words: their anticommutators have zero graded trace, whereas a nonzero scalar Clifford norm does not. Consequently a scalar vacuum term in such an attempted relation must be accompanied by a nonvanishing graded trace of the remaining OPE terms.

This does not exclude the diagonal skew commutators already constructed. It distinguishes their possible use from a Clifford collapse of the odd magnetic generators. All traces and adjoints below use the original VOA form and actual mode maps. The deductions are author arguments awaiting independent review.

## The actual grading and its index

Let \(n\) be odd and retain the holomorphic orbifold \(B\) and its involution \(\chi\) from [the dyadic source](dyadic-jacobi-source.md). At its critical grade put

\[
E=(B^-)_{4n}=X\oplus Y,
\qquad
X=U_{(0,2)}[4n],\quad Y=U_{(2,0)}[4n].
\tag{1}
\]

The character of the extension grading

\[
\eta|_{U_{(a,j)}}=(-1)^{a/2}I
\tag{2}
\]

is an actual involutive automorphism of \(B\), commuting with \(\chi\). It acts by \(+1\) on \(X\) and \(-1\) on \(Y\). Its eigenspaces are orthogonal and nondegenerate for the original normalized invariant form.

Throughout this note, \(\eta\) denotes this magnetic grading automorphism. It is distinct from the weight-two collision state also denoted \(\eta\) in [the dyadic source](dyadic-jacobi-source.md#the-collision-state-is-explicit).

Write \(f=Z_V\), \(D=\dim V_n\), \(A_2=\operatorname{CT}f^2\), and \(A_4=\operatorname{CT}f^4\). The exact cyclic character projections give

\[
\dim X=\frac{A_4+A_2-2D}{4},\qquad
\dim Y=\frac{A_2+D}{2}.
\]

In particular

\[
\boxed{\Delta_E:=\operatorname{Tr}_E\eta
=\dim X-\dim Y
=\frac{A_4-A_2-4D}{4}>0.}
\tag{3}
\]

For positivity, nonnegative graded dimensions and the nonzero vacuum Virasoro state in degree \(2n\) give \(A_2\ge D^2+2\), while the square of the central coefficient gives \(A_4\ge A_2^2\). Thus

\[
A_4-A_2-4D\ge D^4+3D^2-4D+2>0
\]

for every integer \(D\ge0\). No target divisibility is used in this inequality.

Every mode of a magnetic state in \(U_{(2,2)}\) anticommutes with \(\eta\) and preserves \(\chi\). Therefore a full degree-zero word with an odd number of magnetic insertions, with all intermediate energy spaces retained, is odd for the decomposition (1). Neutral insertions and contractions of two magnetic fields have even degree. This applies to \(b\), the independent primary \(p\), and the other magnetic primary states, not just to their zero modes.

## A scalar Clifford norm is impossible on this grading

For an actual degree-zero endomorphism of \(E\), define

\[
\operatorname{str}_\eta(T)=\operatorname{Tr}_E(\eta T).
\]

If \(A,B\) are odd for \(\eta\), ordinary finite-dimensional trace cyclicity gives

\[
\boxed{\operatorname{str}_\eta(AB+BA)=0.}
\tag{4}
\]

This identity applies to the completed mode words themselves. There is no replacement by arbitrary matrix generators.

Suppose an attempted Clifford relation for these actual operations has the form

\[
AB+BA=2q(A,B)I_E+R_{A,B}.
\tag{5}
\]

Here \(R_{A,B}\) denotes the complete remaining operator, including all retained nonvacuum OPE states, descendant contacts, and returned paths. Then

\[
\boxed{
\operatorname{str}_\eta R_{A,B}
=-2q(A,B)\Delta_E.
}
\tag{6}
\]

In particular, a literal Clifford relation with \(R_{A,B}=0\) forces \(q(A,B)=0\) for every pair. No nonzero quadratic norm is available in such a collapse. This conclusion does not depend on how many independent magnetic primaries are included or how complicated their complete degree-zero words are.

The same statement holds on any nondegenerate, \(\eta\)-stable common invariant subspace with nonzero graded dimension. If an actual orthogonal decomposition into such invariant blocks is supplied, the positive total value (3) forces at least one block with nonzero graded dimension. On that block a scalar odd Clifford norm necessarily vanishes or retains the defect (6). Neither existence of that decomposition nor semisimplicity of the actual returned algebra is assumed here.

The auxiliary graded trace is only bookkeeping for the actual extension automorphism. It does not declare the magnetic states to be physical fermions or modify their original OPE commutativity and invariant form.

## Complete nonzero-mode trace identity

Let \(b\) be the original magnetic primary of odd weight \(h=3n\), and set

\[
a_r=b_{h-1+r},\qquad
U_r=a_ra_{-r},\qquad D_r=a_{-r}a_r,
\qquad r>0.
\tag{7}
\]

The adjoints are \(a_r^\dagger=-a_{-r}\), and both returns are selfadjoint. The full VOA commutator is

\[
\boxed{
C_r:=U_r-D_r
=\sum_{j\ge0}\binom{h-1+r}{j}o(b_jb).
}
\tag{8}
\]

The sum is finite by weight. It is the actual relation used in [the complete return calculation](dyadic-primary-kernel-operation.md); no vacuum-only approximation is made.

For a degree-zero operator \(T\) preserving \(B^-\), write

\[
\mathscr F_\eta(T;q)
=\operatorname{Tr}_{B^-}\!\left(\eta Tq^{L_0-4n}\right).
\]

Moving the lowering mode around this trace gives

\[
\mathscr F_\eta(U_r;q)=-q^{-r}\mathscr F_\eta(D_r;q).
\]

Consequently

\[
\boxed{
\mathscr F_\eta(U_r;q)
=\frac{\mathscr F_\eta(C_r;q)}{1+q^r}.
}
\tag{9}
\]

The plus sign in the denominator comes from the actual automorphism (2), which reverses every magnetic mode. This differs from the untwined denominator \(1-q^r\). Expanding (9) at the cusp gives the finite critical identity

\[
\boxed{
\operatorname{Tr}_{E}(\eta U_r)
=\sum_{k\ge0}(-1)^k
\operatorname{Tr}_{(B^-)_{4n-kr}}(\eta C_r).
}
\tag{10}
\]

Only nonnegative physical grades contribute. Thus (10) keeps the entire OPE sum (8), while its coefficient extraction involves only a finite set of lower actual grades. It is an identity of original normalized traces; it neither asserts their arithmetic integrality nor removes the nonvacuum part of (8).

For example, the vacuum contribution to (8) is

\[
\binom{h-1+r}{2h-1}\,\kappa_b I,
\qquad b_{2h-1}b=\kappa_b\mathbf1.
\tag{11}
\]

The remaining products \(b_jb\), including their complete descendant parts, are separate actual terms. Equation (10) gives their precise grading-twined trace together with the vacuum term. No scalar Clifford relation follows by selecting (11). In particular the vacuum term in the zero-mode commutator itself is zero, because \(\binom{h-1}{2h-1}=0\).

## The even commutator boundary

An even word for \(\eta\) preserves \(X\) and \(Y\). Thus a skew operator obtained solely from even commutators has the literal decomposition

\[
K=K_X\oplus K_Y,
\qquad K_X^\dagger=-K_X,\quad K_Y^\dagger=-K_Y.
\tag{12}
\]

Nondegeneracy would require each summand to have even dimension. The established [constant-term lemma](../../lin-pei-divisibility/work/modular-route.md#constant-term-lemma) states that constant-term extraction modulo 24 on \(\mathbb Z[j]\) is evaluation at \(j=0\). Applying it to \(f\), \(f^2\), and \(f^4\) gives \(A_2\equiv D^2\pmod{24}\) and \(A_4\equiv D^4\pmod{24}\). Thus write

\[
A_2=D^2+24\gamma,\qquad A_4=D^4+24\alpha,
\qquad \alpha,\gamma\in\mathbb Z.
\]

If the weaker genus-two condition is available, then \(D\) is even because \(n\) is odd. Put \(D=2d\). The dimensions in (3) become

\[
\boxed{
\dim X=4d^4+d^2-d+6(\alpha+\gamma)\equiv0\pmod2,
\qquad
\dim Y=2d^2+d+12\gamma\equiv d\pmod2.
}
\tag{13}
\]

Thus, on that branch, an even-commutator Pfaffian would have to remove exactly the parity of the actual magnetic block \(Y\). This is not an additional automatic parity supplied by the commutator construction.

There is a concrete seed realization of that block. The original \(g^2\)-twisted module is \(V\otimes V\), with energy \(3n+(r+s)/2\) on seed bidegree \((r,s)\). The retained action is

\[
g(a\otimes b)=(-1)^{n+r}b\otimes a
\quad(a\in V_r,b\in V_s).
\]

At physical grade \(4n\), the selected \(g=+1\) space is therefore the actual vector-space sum

\[
\boxed{
Y\simeq
\bigoplus_{r=0}^{n-1}(V_r\otimes V_{2n-r})
\ \oplus\ \operatorname{Sym}^2V_n.
}
\tag{14}
\]

The first summand uses the literal embedding
\(a\otimes b\mapsto a\otimes b+(-1)^{r+1}b\otimes a\);
at \(r=s=n\), odd \(n\) makes the selector ordinary symmetry. The off-critical sum has dimension

\[
\sum_{r<n}d_rd_{2n-r}=\frac{A_2-D^2}{2}=12\gamma.
\tag{15}
\]

Consequently

\[
\boxed{
\dim Y\equiv\dim\operatorname{Sym}^2V_n
=\frac{D(D+1)}2\pmod2.
}
\tag{16}
\]

Equations (14)–(16) identify an actual coefficient-space source for the remaining parity. They are not a decomposition invariant under all returned OPE operators: those operators can mix different seed bidegrees. Also the displayed embeddings do not replace the original twisted invariant form by a separately normalized tensor form. In particular the even dimension in (15) does not construct a canonical alternating form on that summand or authorize its removal from a sewing calculation.

## What a Pfaffian statement would need to evaluate

For an actual skew operator \(K\), let \(G\) be the matrix of the original invariant form on the chosen physical grade. The alternating matrix is \(GK\). If the grade has dimension \(2m\), its Pfaffian is the coefficient of the original top exterior line in

\[
\frac1{m!}\left(\frac12\sum_{i,j}(GK)_{ij}e_i^*\wedge e_j^*\right)^m.
\tag{17}
\]

For an even operator (12), this expression factors into the two actual exterior factors from \(X\) and \(Y\), when both dimensions are even. A nonzero evaluation would prove the required nondegeneracy; the preceding OPE identities do not give that evaluation. If one dimension is odd, the corresponding alternating top component is zero. One cannot infer the absence of that alternative merely from the existence of a formal exterior or Pfaffian presentation.

The actual grading also fixes the parity of any mixed Pfaffian polynomial. If \(A\) is odd and \(K\) is even for \(\eta\), then

\[
\eta^{\mathsf T}G(K+A)\eta=G(K-A).
\]

Whenever the total dimension is even, the exterior transformation law gives

\[
\boxed{
\operatorname{Pf}\bigl(G(K-A)\bigr)
=(-1)^{\dim Y}\operatorname{Pf}\bigl(G(K+A)\bigr).
}
\tag{18}
\]

This is a constraint on an actual supplied OPE family, not a proof that its Pfaffian is nonzero. For a purely odd family the unequal dimensions (3) force its determinant, and hence any defined top Pfaffian, to vanish identically. Even commutators can escape that off-diagonal rank bound, but must still supply a nonzero top contraction on the remaining block in (14).

Every scalar in these comparisons retains its original normalization. Rescaling a magnetic field rescales its vacuum product, its nonvacuum OPE products, and the relevant complete returns together. It cannot erase the right side of (6) while keeping a nonzero Clifford norm. Similarly a complex normalization of a Pfaffian to one, if its value is nonzero, would not prove that the original value or any Gram conversion is integral over a local integer ring.

## Research consequence

The complete magnetic source has an exact nonzero grading index (3). That index rules out a scalar odd Clifford collapse even after arbitrary complete magnetic words are allowed. The retained nonzero-mode identity (9) identifies the required OPE correction to a proposed collapse. Even commutators remain possible and already have verified partial kernel action, but their Pfaffian task is the actual magnetic-block parity (16) and a nonzero normalized top contraction, not the existence of a formal Clifford or exterior construction.

No independent numerical rank check, family survey, or generic replacement of the actual mode algebra by a full matrix algebra is used. The universal target remains unresolved.
