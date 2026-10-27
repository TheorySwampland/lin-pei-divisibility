# Contractive circle certificate

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. A finite exact state recursion can produce a uniform witness for infinitely many generalized-circle relations when every recursion cycle increases formal-parameter order. The proof is an explicit coefficient-finite path expansion. It uses actual operators preserving the full circle module, including mixed and nonprimary outputs, and requires no completion or division in the uniformizer.

Two consequences refine the certificate problem. First, a primitive whole-series polynomial certificate over a finite ramified base change of the same order descends to the original order without increasing either polynomial degree. Second, one such certificate yields a uniformly witnessed local nilpotence identity on an explicitly determined vacuum cylinder. Neither result supplies the initial target-specific state recursion. In particular, the existing cyclic charged trace relation is not such a recursion.

## Uniform relation datum

Let \(R\) be the selected characteristic-zero DVR, with uniformizer \(\pi\), residue field \(k\) of characteristic \(p\), and actual normalized conformal vertex order \(A\). Retain the full integral Hasse and coordinate actions. For homogeneous \(a\in A_h\), put

\[
\begin{aligned}
\mathsf C_q(a,b)
&=\operatorname{Res}_z
  \frac{(1+z)^h}{z^{q+2}}Y(a,z)b,
&&q\ge0,\\
a*b
&=\operatorname{Res}_z
  \frac{(1+z)^h}{z}Y(a,z)b,\\
\mathsf S_j(a)
&=T^{(j)}a-\binom{-h}{j}a,
&&j\ge1,\\
O&=O^{\mathrm{pres}}_0(A),\qquad
Q=A/O,\qquad
\mathcal R=O[[t]]+\pi A[[t]].
\end{aligned}
\tag{1}
\]

Operations on nonhomogeneous states use their full finite weight decomposition. Every formal state series is coefficient-finite: its coefficient of \(t^n\) is an actual finite state, even when its weights are unbounded as \(n\) varies.

A *uniform relation witness* means a finite formula for a series of actual circles and Hasse relations, together with a proof covering every parameter coefficient. Finite formal residue kernels, integral coordinate operations, finite convolution, and a recurrence satisfying the theorem below are allowed descriptions. An unspecified choice of a relation witness separately at each coefficient is not such data.

Hasse relations can be replaced by circles with no division. Writing \(\mathsf T(t)a=\sum_{j\ge0}T^{(j)}a\,t^j\), the creation identity gives

\[
\boxed{
\mathsf T(t)a-(1+t)^{-h}a
=(1+t)^{-h}
 \sum_{q\ge0}t^{q+1}\mathsf C_q(a,\mathbf1).
}
\tag{2}
\]

Indeed, the series on the right before multiplication by \((1+t)^{-h}\) is \((1+t)^h\mathsf T(t)a-a\). Formula (2) is one uniform source witness. It does not assert that every individual Hasse operator preserves \(O\).

## Admissible edge

The recursion will use \(R[[t]]\)-linear formal operators \(\Phi(t)\) on \(A[[t]]\) given by finite formulas. They must preserve \(O[[t]]\), and that preservation must itself have a uniform circle formula. Integral scalar multiplication, left multiplication by specified actual formal states, fixed-point negative coordinates, and finite compositions provide such operators. Parameter substitution will be recorded separately.

Here are the full formulas needed for the last two kinds of edge. They are the integral formulas of the [coordinate stabilizer theorem](coordinate-stabilizer-zhu.md), displayed here to specify the retained outputs. If \(u\in A_r\), \(a\in A_s\), and \(q\ge0\), then

\[
\begin{aligned}
u*\mathsf C_q(a,b)-\mathsf C_q(a,u*b)
={}&
\sum_{k\ge0}\sum_{\ell=0}^{\min(r,k)}
\sum_{v=0}^{k+1-\ell}
(-1)^{k-\ell}
\binom r\ell\binom{k+1-\ell}v\\
&\hspace{9mm}\cdot
\mathsf C_{q+1+k-\ell-v}(u_ka,b).
\end{aligned}
\tag{3}
\]

The \(k\)-sum is finite by truncation, and every resulting circle index is at least \(q\). Thus (3), followed by finite convolution, is an actual uniform formula for the left-product edge on a circle family. The finite triangular expansion underlying (2) handles Hasse inputs.

For a negative coordinate \(g(w)\) fixing \(-1\), work modulo a parameter power so that its coefficients away from the identity are nilpotent and it has finite Laurent support. Let \(S\) be that parameter coefficient algebra, and put

\[
H_g(w)=\frac{1+g(w)}{1+w},
\qquad
U(g)Y(a,g(w))b
=Y(B_g(w)a,w)U(g)b.
\tag{4}
\]

For \(a\in A_h\), write \(B_{g,j}(w)a\) for the component of weight \(h-j\). The full integral coaction satisfies

\[
B_{g,0}(w)a=g'(w)^{-h}a,
\qquad
B_{g,j}(w)a\in
w^{-j-2}(A_{h-j}\otimes_RS)[w^{-1}]
\quad(j>0)
\tag{5}
\]

over the parameter coefficient algebra. Define the finite Laurent expansion

\[
\begin{aligned}
&(1+w)^jH_g(w)^h
\left(\frac{g(w)}w\right)^{-q-2}
g'(w)B_{g,j}(w)a\\
&\hspace{25mm}
=\sum_{\ell\ge0}c_{j,q,\ell}w^{-\ell}.
\end{aligned}
\tag{6}
\]

The fixed-point condition and (5) ensure that there are no positive powers of \(w\). The exact transformed circle is

\[
\boxed{
U(g)\mathsf C_q(a,b)
=\sum_{j,\ell}
\mathsf C_{q+\ell}(c_{j,q,\ell},U(g)b).
}
\tag{7}
\]

At every parameter degree this is a finite sum of actual target circles. Passing through all parameter truncations gives a uniform formal formula. The inverse coordinate also fixes \(-1\), so it preserves the same module. The corresponding product-kernel calculation gives

\[
[U(g)(a*b)]=[a*U(g)b],
\qquad
[U(g)a]=[a*U(g)\mathbf1]=[U(g)\mathbf1*a].
\tag{8}
\]

For the first equality and the first vacuum specialization, replace the circle exponent \(-q-2\) in (6) by the product exponent \(-1\); the nonconstant Laurent terms are circles. The equality with left multiplication by \(U(g)\mathbf1\) uses the right-product reduction \([b*a]=[\operatorname{Res}_z(1+z)^{h-1}Y(a,z)b/z]\), whose integral witness follows from Hasse skew symmetry and (2). Its full transformed factor is

\[
\begin{aligned}
D_j(w)
&=(1+w)^jH_g(w)^{h-1}
\left(\frac{g(w)}w\right)^{-1}
g'(w)B_{g,j}(w)a,\\
\frac{D_j(w)-\delta_{j0}a}{1+w}
&\in w^{-2}(A_{h-j}\otimes_RS)[w^{-1}].
\end{aligned}
\tag{8a}
\]

The second line holds because \(D_j\) has constant \(\delta_{j0}a\) at infinity and value \(\delta_{j0}a\) at \(-1\); the fixed-point condition is used in both evaluations. It turns every difference into an actual circle, proving \([U(g)(b*a)]=[U(g)b*a]\). Its vacuum specialization supplies the last equality in (8). These full kernels show that coordinate coefficients equal left multipliers and commute with every left multiplier on \(Q\); they also supply the uniform commutation witnesses used below.

Ordinary modes are not admissible merely because the order is mode-stable. For example, \(T\omega+2\omega\in O\), but

\[
L_2(T\omega+2\omega)=c\mathbf1.
\tag{9}
\]

For nonzero characteristic-zero central charge this is not in \(O\), since the vacuum augmentation kills \(O\). Equation (9) makes no claim that its reduction is nonzero at \(p=2\) or \(3\). A proposed edge built from modes therefore needs its own actual circle-preservation identity.

## Contractive recursion

Fix finitely many series \(H_1(t),\ldots,H_d(t)\in tA[[t]]\), each given by a finite formula. A constant term can first be subtracted if its finite witness in \(O+\pi A\) is supplied. Suppose there are finitely many directed edges \(e:i\to j(e)\), nonnegative integers \(b_e,a_e\), and admissible operators \(\Phi_e(t)\), such that the following are **exact state identities**:

\[
\boxed{
H_i(t)
=R_i(t)+\pi P_i(t)
+\sum_{e:i\to j(e)}
t^{b_e}\Phi_e(t)
H_{j(e)}\bigl(t^{p^{a_e}}\bigr).
}
\tag{10}
\]

Here \(R_i(t)\in tO[[t]]\) has a supplied uniform witness, and \(P_i(t)\in tA[[t]]\) has a finite formula. Assume that the directed subgraph consisting of edges with \(b_e=a_e=0\) is acyclic. Equivalently, every directed cycle contains an edge with \(b_e>0\) or \(a_e>0\).

**Contractive compiler.** Under these hypotheses, each \(H_i(t)\) has a uniform witness in \(\mathcal R\). For its coefficient of degree \(n\ge1\), the witness uses paths of length strictly less than \(dn\).

To prove this, let \(\mathcal K\) denote the finite operator on the right of (10) that contains the edge terms. Each edge sends parameter order \(v\ge1\) to at least

\[
v\longmapsto b_e+p^{a_e}v.
\tag{11}
\]

A zero-gain edge does not lower this order; any other edge raises it by at least one. Every directed path of length \(d\) contains a nonzero-gain edge, because a length-\(d\) path in the zero-gain subgraph would repeat a vertex and give a cycle. Consequently

\[
\mathcal K^r\bigl(tA[[t]]^d\bigr)
\subseteq
t^{1+\lfloor r/d\rfloor}A[[t]]^d.
\tag{12}
\]

Iteration of (10) now gives the exact coefficient-finite expansion

\[
\boxed{
H
=\sum_{r\ge0}\mathcal K^rR
+\pi\sum_{r\ge0}\mathcal K^rP.
}
\tag{13}
\]

For degree \(n\), every term with \(r\ge dn\) vanishes. There are finitely many shorter paths, and each edge transforms the source witness using (3), (7), scalar multiplication, and parameter substitution. Every resulting coefficient is therefore a finite sum of actual circles. The finite graph, the finitely many source formulas, and the path rule (13) constitute one uniform witness.

This construction takes place entirely in the formal parameter. It uses neither a \(\pi\)-adic limit of states nor division by \(\pi\). A supplied source multiplied by a nonunit scalar remains multiplied by that scalar throughout the construction.

A constant zero-gain block can sometimes be removed first. If it is an actual scalar matrix \(M_0\in\operatorname{Mat}_d(R)\) and \(\det(I-M_0)\in R^\times\), its adjugate inverse is integral and gives a finite elimination. A general operator block has no such inverse merely because its generic trace or rational action is invertible.

## Whole-series source

The [permutation formal source](permutation-formal-circle-source.md#actual-return-and-remaining-comparison) supplies another uniform input to (10). For an integer \(m\ge2\) with \(m\in R^\times\), write

\[
F_m(x)=(1+x)^m-1,\qquad
f_m=F_m^{-1},\qquad
D_m=\Delta_m(1).
\tag{14}
\]

For homogeneous \(u\in A_h\) and actual \(v\), its source kernel is

\[
\begin{aligned}
\mathcal H_m(u,v;t)
&=\operatorname{Res}_z
\frac{(1+z)^hY(u,z)v}
{m(1+z)^{(m-1)/m}f_m(z)(f_m(z)-t)},\\
D_mu&=\sum_d u'_d,\qquad v'=D_mv.
\end{aligned}
\tag{15}
\]

The complete Fourier tensor source in that note returns to

\[
\boxed{
mD_m\mathcal H_m(u,v;t)
=m\sum_{q\ge0}t^q\sum_d\mathsf C_q(u'_d,v').
}
\tag{16}
\]

The unit \(m\) and all homogeneous components of \(D_mu\) are retained. The kernel cancellation is the exact identity

\[
\frac{F'_m(x)}
{m(1+F_m(x))^{(m-1)/m}
 f_m(F_m(x))(f_m(F_m(x))-t)}
=\frac1{x(x-t)}.
\tag{17}
\]

Thus a specified complete source of this form provides a uniform \(R_i\), with no successive clearing of denominators. The [tensor normal form](permutation-tensor-normal-form.md) is a finite acyclic source reduction: each step decreases the occupied-slot count, and at most \(m-1\) steps are needed. It may be performed before applying (16).

Neither \(D_m\) by itself nor an arbitrary charged magnetic state is an admissible target edge on the evidence of (16). That formula is a return on its complete identified source. A proposed magnetic remainder still needs an actual representation by that source, with unit normalization and every additional output retained.

## Polynomial certificate

Put

\[
\mathsf U(t)=U(f_t),
\qquad
f_t(w)=w+t(w^{-1}+w^{-2}),
\qquad
Z(t)=\mathsf U(t)\mathbf1.
\tag{18}
\]

This coordinate fixes \(-1\), so (7) applies. Its operator on \(Q[[t]]\) is multiplication by \(Z(t)\). For a polynomial \(F(t,Y)\in R[t,Y]\), define the actual state series \(F(t,\mathsf U(t))\mathbf1\) by operator composition. Formula (8), iterated only finitely many times, gives a uniform circle witness for its difference from the explicitly bracketed state-polynomial \(F(t,Z(t))\).

Consequently, if one component of a recursion (10), after adding back its finitely witnessed constant term, is

\[
H_1(t)=F(t,\mathsf U(t))\mathbf1,
\qquad
\overline F\ne0,
\tag{19}
\]

then (13) produces the primitive whole-series relation required by the [formal bottom certificate](formal-coordinate-bottom-certificate.md#a-polynomial-certificate-for-the-full-coordinate-series). The polynomial degree gives its stated finite absolute-bottom bound. This implication uses a finite state identity and its uniform source formulas; a finite table of scalar coefficient vanishings does not provide (10).

The same compiler can certify the finitely many rows of a matrix closure. The coordinate operator and the usual finite adjugate calculation then give the scalar polynomial certificate described in the [stabilizer note](coordinate-stabilizer-zhu.md#rational-parameter-matrix).

## Ramified descent

Let \(S/R\) be a finite free extension of DVRs, with uniformizer \(\varpi\) and residue extension \(k_S/k\). Consider exactly the base-changed order \(A_S=A\otimes_RS\). A uniform relation over this order can be descended constructively.

Choose a \(k\)-linear map \(\bar\ell:k_S\to k\). The composite \(S\to k_S\to k\) is \(R\)-linear, and a choice of finite \(R\)-basis of \(S\) lifts it to an \(R\)-linear map \(\ell:S\to R\). It satisfies

\[
\ell(\varpi S)\subseteq\pi R.
\tag{20}
\]

If desired for a relation already defined over \(R\), choose \(\bar\ell(1)=1\). Then \(\ell(1)\) is a unit, and rescaling \(\ell\) makes \(\ell(1)=1\).

To see explicitly what this does to a circle, write \(a=\sum_\alpha a_\alpha\otimes s_\alpha\) and \(b=\sum_\beta b_\beta\otimes s_\beta\) in the fixed finite basis. Bilinearity gives

\[
(\mathrm{id}_A\otimes\ell)\mathsf C_q(a,b)
=\sum_{\alpha,\beta}
\ell(s_\alpha s_\beta)
\mathsf C_q(a_\alpha,b_\beta).
\tag{21}
\]

Hasse relations are handled linearly. Formula (21), the finite multiplication table of \(S\), and (20) transform a finite uniform witness over \(S\) into one over \(R\). They preserve coefficient-finiteness even for formal state labels.

In particular, suppose a primitive polynomial \(F(t,Y)\in S[t,Y]\) has a uniform circle witness for \(F(t,Z(t))\) modulo \(\varpi\). Choose \(\bar\ell\) nonzero on one nonzero coefficient of \(\overline F\), and put

\[
F_\ell(t,Y)=\sum_{i,j}\ell(F_{ij})t^iY^j.
\tag{22}
\]

Then \(F_\ell\in R[t,Y]\), its reduction modulo \(\pi\) is nonzero, and (21) provides a uniform witness for \(F_\ell(t,Z(t))\) modulo \(\pi\). Moreover,

\[
\deg_t F_\ell\le\deg_tF,
\qquad
\deg_Y F_\ell\le\deg_YF.
\tag{23}
\]

No field trace, division by \([S:R]\), or division by a ramification index occurs. Conversely a primitive certificate over \(R\) stays primitive after this base change. Existence of such an effective scalar certificate is therefore invariant under finite free ramified base change of the same order.

This statement does not descend witnesses from a larger repaired order \(C\supsetneq A_S\): its circle labels may lie outside \(A_S\), so (21) cannot be applied to them. The conductor factors in the [ramified model-source bound](ramified-model-source-bound.md) remain relevant in that situation.

## Vacuum-cylinder extraction

One primitive uniform relation gives a local uniform nilpotence certificate with an explicit cylinder size. Use the actual coordinate spectrum and faithful binomial action supplied by the [stabilizer theorem](coordinate-stabilizer-zhu.md#coordinate-multiplier-and-actual-spectrum):

\[
C_p\cong\operatorname{LC}(S_A,k),
\qquad
0\in S_A\subseteq\mathbb Z_p,
\qquad
[\mathsf U(t)]=(1+t)^X.
\tag{24}
\]

Suppose a uniform witness for \(F(t,\mathsf U(t))\mathbf1\in\mathcal R\) is given. Since the vacuum has weight zero, \(\overline F(t,1)=0\). Factor in \(k[t,Y]\)

\[
\overline F(t,Y)=(Y-1)^r\overline G(t,Y),
\quad
r\ge1,
\quad
\overline G(t,1)\ne0.
\tag{25}
\]

Let \(b=\operatorname{ord}_t\overline G(t,1)\), and choose \(L\ge0\) with \(N=p^L>b\). The finite binomial polynomial

\[
e_L(X)=
\prod_{j=0}^{L-1}
\left(1-\binom X{p^j}^{\,p-1}\right)
\tag{26}
\]

reduces to the indicator of \(p^L\mathbb Z_p\). The empty product is one. Let \(\mathsf P_L\) be an actual finite operator polynomial representing (26), formed from the coefficients of \(\mathsf U(t)\). These coefficients preserve \(O\) by (7).

Only finitely many static source relations are needed:

\[
e_L^2=e_L,
\qquad
e_L\binom Xm=0
\quad(1\le m<N)
\tag{27}
\]

in the reduced binomial source. Each has a finite actual source circle witness modulo \(\pi\): expand its finite expression in the torsionfree binomial basis, move the resulting \(\pi\)-multiple to the other side, and choose the finite circle expression in that source presentation. These witnesses may be included as auxiliary data. This is a finite list. It does not assume a whole-series Frobenius witness. By the cyclic-vacuum argument and the full product-kernel formulas (8), these finite source witnesses act on arbitrary actual state labels. Those same formulas give uniform commutation witnesses between \(\mathsf P_L\) and \(\mathsf U(t)\).

Write \(e\) for the induced idempotent on \(Q/\pi Q\), and \(\delta(t)=\mathsf U(t)-I\). On \(e(Q/\pi Q)[[t]]\), (27) gives

\[
\delta(t)=t^N K(t).
\tag{28}
\]

This operator \(K(t)\) has an explicit actual lift: take the coefficient tail of \(\mathsf P_L\delta(t)\mathsf P_L\) from degree \(N\) onward and shift it by \(t^{-N}\). The discarded coefficients are exactly the finitely witnessed relations (27). Thus (28) has a uniform lifting recipe using the given coordinate series and finitely many source witnesses.

Choose a lift \(G(t,Y)\in R[t,Y]\), and write

\[
\begin{aligned}
G(t,Y)&=G(t,1)+(Y-1)J(t,Y),\\
G(t,1)&=t^b u(t)+\pi v(t),
\qquad u(0)\in R^\times.
\end{aligned}
\tag{29}
\]

On the same idempotent summand, reduction of this operator is

\[
G(t,\mathsf U(t))
=t^b\left(
u(t)I+t^{N-b}K(t)J(t,\mathsf U(t))
\right).
\tag{30}
\]

The operator in parentheses has the coefficient-finite inverse

\[
\sum_{a\ge0}
\left(
-t^{N-b}u(t)^{-1}K(t)J(t,\mathsf U(t))
\right)^a u(t)^{-1}.
\tag{31}
\]

Its gain \(N-b\) is strictly positive. Formula (31) is the one-vertex case of (13), and every factor has the actual circle-preserving lift already specified. Finite idempotent and commutation defects are handled by (27) and (8); their path sums are coefficient-finite as well.

Apply this inverse to the \(\mathsf P_L\)-part of the given relation, using (25) and the finite polynomial congruence modulo \(\pi\). Shifting the resulting witness down by \(t^b\) gives the uniform identity

\[
\boxed{
\mathsf P_L
\bigl(\mathsf U(t)-I\bigr)^r\mathbf1
\in O[[t]]+\pi A[[t]].
}
\tag{32}
\]

The shift is only a shift of formal coefficients. It divides by no scalar in \(R\). Thus (32) is constructed from the initial whole-series witness, finitely many static coordinate-source witnesses, the explicit stabilizer formulas, and one contractive inverse.

Evaluating its coordinate image at \(\lambda\in S_A\cap p^L\mathbb Z_p\) gives

\[
\bigl((1+t)^\lambda-1\bigr)^r=0
\quad\text{in }k[[t]].
\tag{33}
\]

This ring is a domain, and the binomial series distinguishes \(p\)-adic integers: the first nonzero \(p\)-adic digit of \(\lambda\) appears as a nonzero coefficient at the corresponding power \(t^{p^j}\). Hence

\[
\boxed{S_A\cap p^L\mathbb Z_p=\{0\}.}
\tag{34}
\]

The estimate on \(L\) reflects an actual collision order. For the scalar certificate

\[
\overline F(t,Y)
=(Y-1)\bigl(Y-(1+t)^{p^M}\bigr),
\tag{35}
\]

one has \(b=p^M\), and \(L=M+1\) separates the two possible points \(0\) and \(p^M\). This is a certificate calculation, not a claim that a particular target realizes that spectrum.

Equation (32) retains the power \(r\). Turning it into a uniform *linear* state relation would require an additional actual source argument; reducedness of the coordinate image alone does not supply a uniform circle primitive. No such radical-extraction claim is used here.

## Target input still required

The finite static obstruction in the [presentation model](finite-presentation-model.md) leaves a vacuum cylinder because a finite list of binomial relations cannot distinguish arbitrarily many digits. Equations (10)–(13) specify how finite **recursive formal** data can cross that boundary: the finite recipe generates a different finite circle witness at every parameter degree, with a proved uniform path bound. Equations (25)–(32) then use one primitive relation to eliminate a whole vacuum cylinder except for zero.

The existing [charged return ladder](charged-graded-return-ladder.md) does not yet supply (10). Its \(2m\)-step recursion compares traces of products on different charged or physical blocks. Trace cyclicity does not identify the corresponding actual states, and its mode operations have not been shown to preserve the level-zero circle module. Lifting that cycle would require an exact state identity with the full charged remainder and circle-preserving return operators, or a separate complete-source representation to which (16) applies.

The positive output is therefore a finite compiler, a same-order ramified descent theorem, and an effective local extraction from a supplied primitive certificate. The missing universal input remains an actual target-specific primitive whole-series relation, or exact state recursion that produces it. These results do not prove finite residual bottom spectrum, a good integral model, or the universal Lin–Pei divisibility statement.
