# Split vacuum model obstruction

Author derivation, 2026-10-27, continuing from clean commit `0a06e63`. The [entry](../ENTRY.md) was reread in full. For every target with \(n\equiv2\pmod3\), one can select a genuine fully coordinate-stable vertex order for which the known six-input stress witness is an original, unprojected kernel witness. Its source has exact annihilator \(3S\). No hypothesis \(V_2=F\omega\) is needed for this selected-model result.

The construction changes the integral model before taking its canonical midpoint. It splits the vacuum projection in just two finite grades, making the weight-eight relation lift literal and its complementary class zero. It does not determine the complementary class of a previously fixed model. The conclusion excludes an ordinary full stress Ward correction through \(Q^2\) for the selected model, even without additional divided-translation normalization; it neither proves nor disproves Lin–Pei divisibility.

The accepted inputs are the [coordinate vacuum algebra](weight-eight-coordinate-glue.md#the-vacuum-orbit-is-already-the-coordinate-algebra), [canonical midpoint](self-dual-module-interpolation.md#canonical-midpoint), [actual secondary witness](actual-divided-kernel-witness.md), and [nine-input nodal syzygy](original-nodal-syzygy.md). Their unchanged symbolic certificates are not rerun. The new points are finite-grade model selection, its exact midpoint calculation, and the removal of the conformal-line premise from the dependencies needed by this witness.

## Finite-grade model selection

Let \(R\) be a coefficient DVR above three with uniformizer \(\pi_R\), and let \(M\) be a supplied normalized, fully coordinate-stable vertex order of the actual target. Its grades are finite free, \(M_0=R\mathbf1\), and its invariant form \(B\) is integral. Set

\[
c=24n,\qquad \kappa=12n,\qquad 3\nmid n.
\tag{1}
\]

Let \(\mathcal W=U(\mathrm{Vir})\mathbf1\), let \(Z=\mathcal W^\perp\), and write \(\pi_{\mathcal W}\) for the rational graded orthogonal projection to \(\mathcal W\). The characteristic-zero vacuum Virasoro form is nondegenerate at these central charges, independently of the dimension of \(V_2\); the accepted [Virasoro decomposition](unitarity-reduction.md#virasoro-positivity) therefore gives \(V=\mathcal W\oplus Z\). All supplied coordinate distributions preserve both summands.

Write \(\mathcal B_c\subseteq M\cap\mathcal W\) for the actual coordinate vacuum algebra over \(R\). It is mode closed and fully coordinate stable by the accepted orbit-closure theorem. For an integer \(N\ge0\), define

\[
\boxed{A^{(N)}=\mathcal B_c+\pi_R^N M.}
\tag{2}
\]

This is a genuine vertex order. Indeed it contains the vacuum and conformal vector and has the same generic fiber as \(M\). Each grade is a full-rank submodule of the finite free module \(M_h\), and hence is finite free. The pairing is integral because \(A^{(N)}\subseteq M\). Products of two coordinate-algebra states stay in \(\mathcal B_c\); the two mixed products belong to \(\pi_R^NM\); products of two scaled states belong to \(\pi_R^{2N}M\subseteq\pi_R^NM\). All supplied coordinate distributions preserve the two summands in (2), so they preserve the order. Its grade zero is exactly \(R\mathbf1\).

For any finite set of grades \(H\), choose \(N\) such that

\[
\pi_R^N\pi_{\mathcal W}(M_h)\subseteq(\mathcal B_c)_h
\qquad(h\in H).
\tag{3}
\]

Such an \(N\) exists because both sides are finite lattices in the same finite-dimensional vacuum summand. Then

\[
\boxed{
\pi_{\mathcal W}(A^{(N)}_h)=(\mathcal B_c)_h,
\qquad
A^{(N)}_h=(\mathcal B_c)_h\perp(A^{(N)}_h\cap Z_h)
\quad(h\in H).
}
\tag{4}
\]

For the second equality, the projection of any vector in \(A^{(N)}_h\) belongs to the actual sublattice \((\mathcal B_c)_h\subseteq A^{(N)}_h\); subtract it. No integral projection assertion in other grades is used.

From now on take \(H=\{2,8\}\) and fix one such \(N\). Make the single quadratic ramified extension

\[
S=R[\varpi]/(\varpi^2-\pi_R),\qquad F=\operatorname{Frac}(S),
\qquad A=A^{(N)}\otimes_RS,
\tag{5}
\]

and use the canonical midpoint of the actual lattice pair:

\[
U=A^\#,\qquad
L_h=\sum_{j\ge0}\varpi^{-j}(A_h\cap\varpi^{2j}U_h),
\qquad A\subseteq L=L^\#\subseteq U.
\tag{6}
\]

The midpoint proof applies to (2): it uses precisely finite free grades, normalized integral pairing, mode closure, and full coordinate stability. No minimality of a coordinate hull or finite ordinary strong-generation assumption is needed. The resulting \(L\) is an \(A\)-module stable under the supplied coordinate distributions.

## The conformal radical without a conformal line

Define the actual rows

\[
\nu=\frac n{12},\qquad
I=A\cap3U,\qquad C=L\cap3U,\qquad \mathcal R=A+C.
\tag{7}
\]

The finite-grade choice gives \(\pi_{\mathcal W}(A_2)=S\omega\), because \((\mathcal B_c)_2=S\omega\). Therefore

\[
\boxed{B(\omega,A_2)=\kappa S\subseteq3S,
\qquad \omega\in I.}
\tag{8}
\]

This does not require \(A_2=S\omega\). Weight-one states, weight-two primaries, and their actual lattice components may all be present.

The row \(I\) is a fully coordinate-stable vertex ideal. The dual \(U\) is an actual \(A\)-module by the integral adjoint identity, so left modes preserve \(I=A\cap3U\). Skew symmetry, using the supplied divided translations, gives right ideal stability as well. Thus (8) implies

\[
\boxed{L_jA\subseteq I\quad(j\in\mathbb Z),
\qquad 3A\subseteq I.}
\tag{9}
\]

No division by a factorial or by three occurs in this deduction. The ordinary modes vanish on \(A/I\), while every supplied coordinate distribution preserves that quotient.

These are exactly the radical properties used by the [nodal syzygy's coordinate membership test](original-nodal-syzygy.md#a-sufficient-coordinate-test-for-the-ideal). Its operator syzygies, coordinate recurrences, finite numerator expansions, and source calculation take place in the universal vacuum summand. In particular, the functional \(\mathcal E(v)\) there measures \(o(v)\) on the internal line \(\mathcal W_2=F\omega\) for \(v\in\mathcal W\). It does not assert that \(o(v)\) is scalar on the entire ambient \(V_2\).

For completeness, the earlier low-grade row argument also survives with (8): after moving a row-creating adjoint to weight two, only its vacuum projection pairs with \(\omega\). The \(C\)-row bound still follows from \(C\subseteq3U\). The present construction needs no unproved generalization of that theorem, since (4) directly supplies the two lattice splittings used below.

## Exact weight-eight midpoint

The accepted coordinate theorem identifies

\[
(\mathcal B_c)_8=\Lambda_8=\Lambda_8^0\perp Sz,
\tag{10}
\]

where \(z\) is the explicit primitive coordinate state from [the weight-eight calculation](weight-eight-coordinate-glue.md#the-state-generator). Its Gram data are

\[
\operatorname{Gram}(\Lambda_8^0)=\kappa H_8^0,
\qquad H_8^0\in\operatorname{GL}_6(S),
\qquad B(z,z)=\kappa(40n+1)u_8,
\quad u_8\in S^\times.
\tag{11}
\]

Put

\[
e=v_\varpi(3),\qquad t=v_\varpi(40n+1).
\tag{12}
\]

Both integers are even because (5) was made after selecting the order over \(R\). Equation (4) makes \(A_8\) split orthogonally along \(\mathcal W_8\oplus Z_8\), with vacuum part exactly \(\Lambda_8\). Its dual \(U_8\) splits too. The midpoint uses only sums and intersections of those two split lattices, so \(L_8\), and then \(C_8=L_8\cap3U_8\), split along the same decomposition.

In the vacuum summand, (11) gives the literal lattices

\[
\begin{aligned}
U_8\cap\mathcal W_8
&=\varpi^{-e}\Lambda_8^0\perp\varpi^{-(e+t)}Sz,\\
L_8\cap\mathcal W_8
&=\varpi^{-e/2}\Lambda_8^0\perp\varpi^{-(e+t)/2}Sz,\\
C_8\cap\mathcal W_8
&=\Lambda_8^0\perp\varpi^{-r}Sz,
\qquad r=\min\left\{t,\frac{e+t}{2}\right\}.
\end{aligned}
\tag{13}
\]

Unit factors do not change these lattices. The middle equality follows directly from (6) on each scalar lattice pair; it does not assume a congruence diagonalization of \(H_8^0\).

Now assume \(n\equiv2\pmod3\). Then \(t\ge e\), so

\[
\boxed{r=\frac{e+t}{2}\ge e,
\qquad y=\frac z{\varpi^e}\in C_8\cap\mathcal W_8.}
\tag{14}
\]

Thus the actual relation-lattice lift of the projected exceptional state can be chosen to be that state itself. In the notation of the [complementary lift problem](original-triangular-lift.md), choose \(c=y\); then

\[
\delta=c-y=0,
\qquad
\boxed{\mathfrak o=0}
\tag{15}
\]

in the original complementary cokernel for this selected model. This is an exact zero before taking a quotient. No multiple of the witness is taken.

## Literal original kernel and source

Apply the accepted witness with \(s=e\). Write

\[
\mathsf F_j=\frac{L_{-2}^j}{j!},\qquad
R_z=4200\kappa^2+6610\kappa-251,
\]
\[
J_z=108380124\kappa^2+156555151\kappa+24898045.
\tag{16}
\]

The scalars \(R_z,J_z\) are the units denoted by \(R,J\) in the preceding witness. With the same actual divided-flow section \(\sigma\), the witness has the form

\[
v=(\mathsf F_6+\mathsf F_3)y-\sigma p,
\qquad
w=\mathsf F_4y-\sigma\rho,
\qquad
k=-\mathsf F_6y-\sigma\tau,
\tag{17}
\]

where \(p,\rho,\tau\) are the finite integral binomial polynomials defined in the [secondary construction](actual-divided-kernel-witness.md#one-explicit-actual-secondary-triple). Every displayed coordinate descendant of \(y\) lies in \(C\), and all section corrections lie in \(\mathcal B_c\subseteq A\). Consequently

\[
v,w,k\in\mathcal R\cap\mathcal W.
\tag{18}
\]

Its exact source calculation is

\[
\mathcal E(v)=-\frac{2\kappa J_z}{R_z\varpi^e}\in S^\times,
\qquad
\alpha(v)=\nu\mathcal E(v)\bmod S.
\tag{19}
\]

Thus the third full target \(k-\mathcal E(v)\mathbf1\) also belongs to the original row \(\mathcal R\). Its vacuum term has not been dropped.

Let \((a_i',b_i',t_i')\), \(0\le i\le2\), be the explicit nine coordinate numerators of the [nodal construction](original-nodal-syzygy.md#constructive-simultaneous-input), with its same second syzygy and three specified repairs. Equation (9) makes the unchanged sufficient coordinate test apply to this order. Hence

\[
a_i',b_i',t_i'\in I\cap\mathcal W,
\qquad
(a_i,b_i,t_i)=\frac{(a_i',b_i',t_i')}{R_z\varpi^e}
\in(U\cap\mathcal W)^3.
\tag{20}
\]

The passage to \(U\) uses \(I\subseteq3U=\varpi^eU\). The maximum weight supports remain \((17,15,19)\), \((14,12,16)\), and \((17,15,19)\) for the three respective columns.

For the actual original operators

\[
\mathsf A=L_{-3}+2L_{-2}+T,
\qquad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\]
\[
H=T+L_0,
\qquad
P_2=4L_1+\sum_{m\ge3}(-1)^{m+1}L_m,
\tag{21}
\]

their literal outputs are

\[
\begin{aligned}
\mathsf Aa_0+\mathsf Bb_0+Ht_0&=v,\\
\mathsf Aa_1+\mathsf Bb_1+Ht_1+L_1a_0&=w,\\
\mathsf Aa_2+\mathsf Bb_2+Ht_2
+L_1(a_1+a_0)+P_2(2a_0+b_0)
&=k-\mathcal E(v)\mathbf1.
\end{aligned}
\tag{22}
\]

All three right sides belong to \(A+C\) by (18)–(19), while \(Ht_i\) are actual first divided-translation relations with inputs in \(U\). Therefore the six current inputs in (20) lie in the kernel of the original map

\[
M_2:U^6\longrightarrow
\left(U/(A+C+\partial_U\mathscr D(U))\right)^3
\tag{23}
\]

from the [complete stress criterion](simultaneous-virasoro-relation.md#an-exact-finite-certificate-criterion). The full actual divided-translation domain is retained in (23); this particular witness needs only its ordinary first relations.

Its original source is

\[
\boxed{
e_2(a_\bullet,b_\bullet)
=\nu\operatorname{pr}_0P_2(2a_0+b_0)
=-\alpha(v)
=\frac{2n^2J_z}{R_z\varpi^e}\bmod S\ne0,
\qquad \operatorname{Ann}_S(e_2)=\varpi^eS=3S.
}
\tag{24}
\]

The source has its full permitted order. In particular, killing the complementary class in (15) has cost no source conductor.

## Scope of the obstruction

The exact kernel criterion applied to (23)–(24) proves that this selected model admits no three completed functionals, annihilating the full actual divided-translation relations, that solve the original all-input stress Ward equations through sewing order two. Complementary Virasoro corrections are included in this nonexistence statement: the kernel is now in the original carrier, not only in its vacuum projection.

In fact the certificate excludes an ordinary stress Ward lift even without that additional normalization. Such a lift would have coefficient functionals \(\ell_0,\ell_1,\ell_2\) on \(U/(A+C)\). Write \(\varepsilon(x)=\nu\operatorname{pr}_0(x)\bmod S\). The actual holomorphic stress current is \(R_1=H\) on the full input domain \(U\), and \(\varepsilon H=0\), so the ordinary Ward equations themselves require \(\ell_jH=0\) on every actual input. Let \(y_0,y_1,y_2\) be the three literal outputs in (22). Pairing the ordinary current equations at orders zero, one, and two with the six inputs gives

\[
\ell_2(y_0)+\ell_1(y_1)+\ell_0(y_2)
=e_2(a_\bullet,b_\bullet).
\tag{25}
\]

The three \(Ht_i\) terms vanish using only \(\ell_jH=0\). Explicitly, the \(a_0\) coefficient on the left is \(\ell_2\mathsf A+\ell_1L_1+\ell_0(L_1+2P_2)=2\varepsilon P_2\), and its \(b_0\) coefficient is \(\ell_2\mathsf B+\ell_0P_2=\varepsilon P_2\); the four later-input coefficients vanish by the lower-order equations. This proves (25). But every \(y_j\) belongs to \(A+C\), making its left side zero, contrary to (24). No higher divided-translation relation is needed for this stronger exclusion.

The result applies to every actual target at \(c=24n\) with \(n\equiv2\pmod3\), with arbitrary weight-one and weight-two spaces. Its quantifier is existence of the constructed obstructed model. It does not say that every compatible model is obstructed, exclude a method that makes a different justified model choice, or determine the fixed-model class retained in the preceding batch. The selection uses only the two finite grades \(2,8\); it does not assert a globally split vacuum order or a universal bound on all Gram conductors.

For \(n\equiv1\pmod3\), the exceptional factor in (11) is a unit, so (13) gives \(r=0\); this particular witness supplies no analogous conclusion. The arithmetic conjecture for the target VOA is unchanged by all of these choices and remains unresolved.
