# Nodal top lift ceiling

Author derivation, 2026-10-25, continuing from commit 4863939. The [entry](../ENTRY.md) was reread in full. The actual first divided nodal normalizer preserves the grade-two trace character modulo three. Consequently every rational polynomial relation within its orbit of one actual state with nonzero Zhu polynomial has zero source. The same bottom-module construction cannot thicken that character to order nine. An accepted auxiliary trace theorem also excludes every coordinate-generated witness with both nodal polynomials zero, at all weights. These results delimit particular saturation mechanisms; the full projected-kernel criterion remains open.

The inputs are the [actual divided normalizer](ternary-nodal-normalizer.md), [bottom trace and exact return formula](nodal-bottom-trace.md), [nodal character criterion](nodal-functional-extension.md), and [all-state auxiliary trace](ternary-trace-cartier-support.md). No family scan, numerical search, or independent review is undertaken.

## The actual normalizer action

Retain the standing coefficient DVR above three, \(3\nmid n\), \(V_2=F\omega\), and

\[
\kappa=12n,\qquad \nu=n/12,\qquad
I=A\cap3U,\qquad C=L\cap3U,\qquad
\mathcal K=\pi(A+C)_{>0}.
\tag{1}
\]

The [bottom trace theorem](nodal-bottom-trace.md) gives \(V_1=0\), \(\mathcal E(\mathcal K)\subseteq S\), and the exact order-three character

\[
\tau(v)=\mathcal E(v)\pmod{3S},\qquad
\alpha(v)=\nu\mathcal E(v)\pmod S.
\tag{2}
\]

For a positive homogeneous state \(v\) of weight \(b\), write

\[
r(v)=(-1)^b\operatorname{pr}_0L_bv,\qquad
s(v)=
\begin{cases}
\operatorname{coeff}_{\omega}(v),&b=2,\\
0,&b>2.
\end{cases}
\tag{3}
\]

Extend these functionals additively to finite sums of positive homogeneous states. All three functionals \(\mathcal E,r,s\) factor through the vacuum Virasoro projection. The actual row estimates are

\[
\mathcal E(\mathcal K),s(\mathcal K)\subseteq S,\qquad
r(\mathcal K)\subseteq3S.
\tag{4}
\]

Use the actual operators

\[
X=L_{-2}+2T+L_0,\qquad
Y=L_{-5}+2L_{-4}+L_{-3},\qquad
Z=\frac{X^3-X-Y}{3}.
\tag{5}
\]

The divided normalizer theorem proves that \(Z\) preserves \(A,L,U,I,C\), and the nodal stress boundary. Its displayed quotient by three is an actual operator on these lattices. Both \(X\) and \(Z\) commute with \(\pi\), preserve positive degree, and therefore act on \(\mathcal K\). No division of a torsion relation is being made here.

**Exact normalizer formula.** On every positive characteristic-zero input,

\[
\boxed{
\begin{array}{c|ccc}
 &\mathcal E&r&s\\ \hline
X&2\mathcal E+r+\kappa s&0&2s\\
Y&-4\kappa s&0&0\\
Z&2\mathcal E+r+5\kappa s&0&2s
\end{array}}
\tag{6}
\]

An entry in the \(X,\mathcal E\) position, for example, means \(\mathcal E X=2\mathcal E+r+\kappa s\).

For the first row, \(Xv=\omega*v\), so the exact binary return formula gives \(\mathcal E X=2\mathcal E+r+\kappa s\). For \(m\ge1\), the Virasoro commutator and positive weight give

\[
r(L_{-m}v)=(-1)^m(b+2m)r(v).
\tag{7}
\]

This proves \(rX=rY=0\); the weight-two components give \(sX=2s\) and \(sY=0\). The exact stress trace formula

\[
\begin{aligned}
\mathcal E(L_{-m}v)
={}&(-1)^m(b+2m-2)\mathcal E(v)\\
&+\delta_{b,2}(-1)^m\kappa\binom{m+1}{3}s(v)
+\delta_{m,2}r(v)
\end{aligned}
\tag{8}
\]

then yields \(\mathcal E Y=-4\kappa s\). The three central coefficients are \(-20+20-4=-4\); the coefficients multiplying \(\mathcal E(v)\) cancel. Finally

\[
\mathcal E X^3=8\mathcal E+4r+12\kappa s,
\]

and substituting (5) proves the last row of (6). This uses a characteristic-zero identity for an already established actual operator.

Equations (4) and (6) prove the all-input conclusion

\[
\boxed{\tau X=2\tau,\qquad \tau Z=2\tau
\quad\text{on }\mathcal K.}
\tag{9}
\]

Thus the first divided normalizer retains the same residue character as the ordinary nodal normalizer. The exact correction is visible: \(\mathcal E(Z-X)=4\kappa s\), while \(r(Z-X)=s(Z-X)=0\).

## The cyclic orbit relation

The ordinary Zhu polynomial satisfies

\[
PX=xP,\qquad PY=0,\qquad
PZ=\frac{x^3-x}{3}P.
\tag{10}
\]

The last identity follows from the first two and (5) over \(F[x]\). Its denominator does not claim that multiplication by \((x^3-x)/3\) is an ordinary scalar division on a torsion quotient.

**Cyclic orbit theorem.** Fix an actual \(u\in\mathcal K\) with \(P(u)\ne0\), and let

\[
\mathcal M_u=S\langle X,Z\rangle u\subseteq\mathcal K
\tag{11}
\]

be its actual operator orbit, consisting of finite \(S\)-linear combinations of finite words. Then

\[
\boxed{\mathcal E(\mathcal M_u\cap\ker P)\subseteq3S.}
\tag{12}
\]

In particular, every state in this cyclic orbit satisfying the stronger two-polynomial kernel test has zero source as well.

Indeed, write \(v=f(X,Z)u\) for a noncommutative polynomial \(f\) over \(S\), and let \(f_{\mathrm{ab}}(x,z)\) be its commutative image. Equations (9) and (10) give

\[
\tau(v)=f_{\mathrm{ab}}(2,2)\tau(u),\qquad
P(v)=f_{\mathrm{ab}}\!\left(x,\frac{x^3-x}{3}\right)P(u).
\tag{13}
\]

If \(P(v)=0\), the polynomial domain \(F[x]\) and \(P(u)\ne0\) force the first factor on the right to vanish identically. Evaluation at \(x=2\) gives \(f_{\mathrm{ab}}(2,2)=0\), proving (12). No commutativity of \(X,Z\) on the actual state space is required: only their scalar actions on the two displayed functionals are used.

This is a relation theorem within a specified actual lattice orbit, not an identification of \(\mathcal K\) with a cyclic module. Relations between distinct seeds need not belong to one orbit (11). If a seed already has \(P(u)=0\), the cancellation argument in \(F[x]\) is unavailable. These are precisely the limitations of (12); it is not the full saturation theorem.

## The bottom-module ceiling

The actual modules \(I/3A\) and \(C/3A\) have zero grade zero and bottom grade two \((S/3S)\omega\). Their scalar action is the character \(\tau_2(a)=\mathcal E(\pi a)\pmod{3S}\) for labels \(a\in A\).

There is an obstruction to thickening this particular bottom line by keeping the same actual state modules.

**Ceiling theorem.** For \(r\ge2\), let \(M\) be either \(I/3^rA\) or \(C/3^rA\). Any actual \(A\)-module quotient of \(M\) whose grade zero vanishes has its image of \(\omega\) annihilated by three.

Both choices of \(M\) have

\[
M_0=3S\mathbf1/3^rS\mathbf1.
\tag{14}
\]

A quotient with zero grade zero must kill \(3\mathbf1\). The \(A\)-submodule it generates is exactly

\[
3A/3^rA,
\tag{15}
\]

because \(a_{-1}(3\mathbf1)=3a\) and \(A\) is mode closed. It therefore kills \(3\omega\). In particular this construction cannot provide an order-nine bottom line carrying the same distinguished conformal state. The theorem concerns these actual quotient constructions; it does not exclude every abstract deformation or a different integral module.

The low-mode identity \(L_2\omega=\kappa\mathbf1\), with \(\kappa/3\) a unit, exhibits the vacuum channel retained before that quotient. Killing the channel does not leave an independent order-nine conformal line.

Nor do ordinary vertex-ideal powers of \(I\) improve this situation. Since

\[
\omega_1\omega=2\omega,\qquad 2\in S^\times,
\tag{16}
\]

the conformal state lies in every positive mode-product power of \(I\), while \(\mathcal E(\omega)=2\) remains a unit.

## A circle that cannot be divided

The unchanged trace is not a Zhu functional modulo nine. The exact return formula gives

\[
\boxed{\mathcal E(\omega\circ T\omega)=-8\kappa
\in3S\setminus9S.}
\tag{17}
\]

Here \(r(T\omega)=-4\kappa\), \(s(\omega)=1\), and \(s(T\omega)=0\). The failure in (17) is not a first-saturation witness: the actual circle state is not divisible by three in \(A\).

Indeed,

\[
\omega\circ T\omega
=L_{-3}T\omega+2L_{-2}T\omega+T^2\omega.
\tag{18}
\]

Its grade-four component is \(T^2\omega=2L_{-4}\mathbf1\), and

\[
L_1^2T^2\omega=40\omega.
\tag{19}
\]

If (18) belonged to \(3A\), grading and stability under \(L_1\) would put \(40\omega\) in \(3A_2=3S\omega\), impossible. Thus neither dividing (18) formally by three nor the failure of an order-nine bottom lift proves a nonzero-source element of the actual projected kernel.

## The coordinate witness exclusion

Let \(\mathcal B_c\subseteq A\cap\mathcal W\) be the actual coordinate-generated Virasoro algebra, including all supplied divided coordinate states and their mode products. The accepted [Cartier support theorem](ternary-trace-cartier-support.md#the-all-state-trace-formula) gives, for every positive state \(v\in\mathcal B_c\),

\[
[Q^2]F_c(v;Q)\in3S,
\tag{20}
\]

where \(F_c\) is the vacuum-normalized trace of the integral tensor-cube Heisenberg auxiliary.

The exact [two-jet trace formula](stress-trace-two-jet.md#the-normalized-trace-formula) expresses this coefficient as \(\mathcal E(v)\) plus a linear combination of \(P_v(1)\), \(P_v(2)\), and \(\mathcal F_1(v)\). Since

\[
D(v)=\mathcal F(v)-P(v)-P_v(1),
\tag{21}
\]

the simultaneous identities \(P(v)=D(v)=0\) make all those extra terms zero. Therefore

\[
\boxed{
v\in(\mathcal B_c)_{>0},\quad P(v)=D(v)=0
\quad\Longrightarrow\quad
\mathcal E(v)\in3S.
}
\tag{22}
\]

This excludes a witness with \(P=D=0\) obtained solely from allowed coordinate states and mode closure, in every conformal weight. In particular a rational quasiprimary kernel vector cannot become such a witness merely by finding a presentation inside \(\mathcal B_c\). An attempted witness produced by further division must establish membership in the larger actual projected lattice rather than cite coordinate closure alone.

The conclusion does not cover the general condition \(D(v)\in P(\mathcal K)\) with nonzero \(D(v)\). It also does not identify \(\mathcal B_c\) with \(\mathcal K\). The remaining question still concerns actual relations between independent projected lattice states beyond the cyclic orbit theorem and the coordinate-generated subalgebra.

The [full nodal character lift](full-nodal-character-lift.md) additionally permits a nonzero constant correction and supplies a weaker secondary-kernel test through \(Q^2\). None of the exclusions above establishes failure of that larger construction. Its [three-measure formulation](full-nodal-mahler-measure.md) retains arbitrary bounded integral measures, beyond the cyclic normalizer orbit considered here.
