# Actual divided-kernel witness

Author derivation, 2026-10-25, continuing from clean synchronized commit 0cfd4caa6b31d81c70f3b108437cbf8b618c0e67. The [entry](../ENTRY.md) was reread in full. The explicit higher pair from the preceding batch has an actual final compensator and a nonzero source. Hence the full three-character polynomial stress construction fails whenever the actual exceptional glue exponent is positive. The earlier self-duality bound forces this failure on the branch \(n\equiv2\pmod9\), conditional on a target satisfying the standing conformal-line hypotheses.

This is a failure of the specified character construction, not a counterexample to Lin–Pei divisibility. The theorem retains the actual projected lattice, the unknown glue exponent, arbitrary ramification, and all three actual states. It does not supply an actual-input presentation for the unrestricted stress relation map.

The accepted inputs are the [weight-eight actual glue theorem](weight-eight-coordinate-glue.md), [divided-descendant pair](divided-descendant-glue.md), [coordinate-pair source cancellation](nodal-homogeneous-saturation.md#the-coordinate-pair), [all-order coordinate integrality](all-order-verma-integrality.md), and [full three-character criterion](full-nodal-character-lift.md#the-actual-three-character-criterion). The companion [final-filler calculation](divided-string-final-filler.md) proves the new level-two trace congruence. No VOA family is enumerated.

## Standing actual lattice

Work over the coefficient DVR \(S\) above three, with fraction field \(F\), uniformizer \(\varpi\), and

\[
c=24n,\qquad \kappa=12n,\qquad
\nu=\frac n{12},\qquad 3\nmid n,\qquad
e=v_\varpi(3).
\tag{1}
\]

Keep the standing conformal-line branch \(V_2=F\omega\), its rational vacuum summand \(\mathcal W\), and the actual projected row

\[
\mathcal K=\pi(A+C)_{>0},\qquad
A\subseteq L=L^\#\subseteq U=A^\#,\qquad C=L\cap3U.
\tag{2}
\]

Write \(\mathcal B=(\mathcal B_c)_{>0}\). Full coordinate statements use the full rows
\(S\mathbf1\oplus\mathcal B\subseteq S\mathbf1\oplus\mathcal K\), so no vacuum output is dropped.

Let \(z\in\mathcal B[8]\) be the established primitive discriminant vector. Put

\[
a=40n+1,\qquad t=v_\varpi(a).
\]

The actual lattice supplies an exponent \(r\) satisfying

\[
\boxed{
\mathcal K[8]=\Lambda_8^0\perp\varpi^{-r}Sz,\qquad
\max\{0,\lceil(t-e)/2\rceil\}\le r\le t.
}
\tag{3}
\]

No equality with either endpoint is assumed. In the theorem below assume \(r>0\), and choose

\[
0<s\le\min(r,e).
\tag{4}
\]

Then \(z/\varpi^s\) is an actual projected state.

## Three coordinate congruences

The integral negative \(L_{-2}\) flow supplies the operators

\[
\mathsf F_j=\frac{L_{-2}^j}{j!}.
\]

Define actual coordinate states

\[
u=(\mathsf F_6+\mathsf F_3)z,\qquad
q=\mathsf F_4z,\qquad
a_6=\mathsf F_6z.
\tag{5}
\]

Their divisions by \(\varpi^s\) are actual projected states because these operators preserve the full projected row and are applied to \(z/\varpi^s\).

Let \(\mathscr D=\operatorname{Bin}_S^0(x)\), and write \(b_j(x)=\binom{x}{j}\). The preceding batch proved

\[
P_u\equiv0,\qquad
D_u\equiv-b_5-b_8,\qquad
P_q\equiv b_5+b_8
\pmod{3\mathscr D}.
\tag{6}
\]

The new final-filler calculation gives

\[
\boxed{
G_u+D_q\equiv-b_5+b_7
\equiv P_{a_6}\pmod{3\mathscr D}.
}
\tag{7}
\]

These are coefficientwise congruences in the binomial lattice, valid modulo \(3S\) also over ramified \(S\). In particular, (4), (6) and (7) give three integral polynomials

\[
p=\frac{P_u}{\varpi^s}\in\mathscr D,\qquad
\frac{D_u+P_q}{\varpi^s}\in\mathscr D,\qquad
\xi=\frac{G_u+D_q-P_{a_6}}{\varpi^s}\in\mathscr D.
\tag{8}
\]

The polynomial in the last position has an actual filler: \(a_6/\varpi^s\) is actual. Thus (7) supplies more than a rational polynomial identity.

## One explicit actual secondary triple

Choose an actual coordinate section

\[
\sigma:\mathscr D\longrightarrow\mathcal B,\qquad P\sigma=\operatorname{id}.
\tag{9}
\]

All-order coordinate integrality gives \(D\sigma(\mathscr D),G\sigma(\mathscr D)\subseteq\mathscr D\). Define

\[
\boxed{
\begin{aligned}
v&=\frac u{\varpi^s}-\sigma p,\\
\rho&=Dv+\frac{P_q}{\varpi^s}\in\mathscr D,\\
w&=\frac q{\varpi^s}-\sigma\rho,\\
\tau&=\xi-G\sigma p-D\sigma\rho\in\mathscr D,\\
k&=-\frac{a_6}{\varpi^s}-\sigma\tau.
\end{aligned}}
\tag{10}
\]

Every state \(v,w,k\) belongs to \(\mathcal K\). All section inputs are finite polynomials with zero constant term, so the section produces finite positive coordinate states. The relations are exact:

\[
\boxed{
Pv=0,\qquad Pw+Dv=0,\qquad Pk+Dw+Gv=0.
}
\tag{11}
\]

Indeed the first two follow from (8)–(10), and the final expression is

\[
Gv+Dw=\frac{G_u+D_q}{\varpi^s}-G\sigma p-D\sigma\rho
=P\!\left(\frac{a_6}{\varpi^s}\right)+\tau=-Pk.
\]

Thus \(v\in\mathcal K_2\) for the full secondary criterion. In particular its formerly retained obstruction

\[
\left[\frac{G_u+D_q}{\varpi^s}\right]
\in\mathscr P/(P(\mathcal K)+D\mathcal K_0)
\]

is zero already because the displayed polynomial belongs to \(P(\mathcal K)\). No change to a different first compensator is needed.

## Exact source

For an explicit source value, use the actual divided-flow section

\[
w_m=\frac{L_{-2}^m\mathbf1}{m!},\qquad
\phi_m(x)=P_{w_m}(x)=(-2)^m\binom{-x/2}{m},\qquad
\sigma(\phi_m)=w_m.
\tag{12}
\]

The \(\phi_m\) form an \(S\)-basis of the binomial polynomial lattice above three. The accepted [section-source formula](nodal-mahler-measure.md#the-descendant-map-preserves-this-order) is

\[
\nu(\mathcal E-P_2)\sigma(f)
=\frac{n^2}{8}\bigl(f(4)-f(2)+f(-2)-f(0)\bigr),
\tag{13}
\]

where \(P_2(f)=f(2)\). Equivalently,

\[
\mathcal E(\sigma f)
=f(2)+\frac{\kappa}{8}
\bigl(f(4)-f(2)+f(-2)-f(0)\bigr).
\tag{14}
\]

Every negative-coordinate translate of \(z\) has physical source zero. Hence \(\mathcal E(u)=0\), and (10) gives

\[
\mathcal E(v)=-\mathcal E(\sigma p).
\tag{15}
\]

Put

\[
R=4200\kappa^2+6610\kappa-251,\qquad
J=108380124\kappa^2+156555151\kappa+24898045.
\tag{16}
\]

Both are units in \(S\): their reductions at \(\kappa=12n\) are one modulo three. The highest-weight recurrence gives

\[
P_u(x)=
\left(
\frac{\prod_{i=0}^{5}(x+8+2i)}{6!}
+\frac{\prod_{i=0}^{2}(x+8+2i)}{3!}
\right)P_z(x).
\tag{17}
\]

Its needed values are

\[
\begin{aligned}
P_u(2)&=\frac{1125040\kappa(60\kappa+47)}R,\\
P_u(4)&=\frac{90048(19976\kappa^2+22314\kappa-261)}R,\\
P_u(-2)&=\frac{1872(1488\kappa^2+4492\kappa-611)}R,\qquad
P_u(0)=0.
\end{aligned}
\tag{18}
\]

Substitution in (14)–(15) proves the exact source formula for this section:

\[
\boxed{
\mathcal E(v)=-\frac{2\kappa J}{R\varpi^s},
\qquad
\alpha(v):=\nu\mathcal E(v)\pmod S
=-\frac{2n^2J}{R\varpi^s}\pmod S.
}
\tag{19}
\]

The coefficient \(2n^2J/R\) is a unit. Therefore

\[
\boxed{
v_\varpi(\mathcal E(v))=e-s,\qquad
\operatorname{Ann}_S\alpha(v)=\varpi^sS,\qquad
\alpha(v)\ne0.
}
\tag{20}
\]

One may also obtain the nonzero class directly from (13): its right side is integral for \(p\in\mathscr D\), so

\[
\alpha(v)\equiv-\nu p(2)
=-\frac{1125040n^2(720n+47)}{R\varpi^s}\pmod S.
\tag{21}
\]

Equations (19) and (21) agree; their numerators differ by a multiple of three, and \(s\le e\).

## Independence of the coordinate section

The exact representative in (19) uses (12), but its class modulo \(S\) does not depend on the actual section. If \(\sigma'\) is another such section, let

\[
b=(\sigma-\sigma')p\in\mathcal B.
\]

Then \(Pb=0\), and \(Db\in\mathscr D\). The coordinate state \(-\sigma(Db)\) is an actual first compensator for \(b\). Coordinate-pair cancellation therefore gives \(\mathcal E(b)\in3S\), hence \(\nu\mathcal E(b)\in S\). The source classes of the two corrected inputs are equal.

Their secondary obstruction classes agree as well. The coordinate first compensator just displayed has \(Gb+D(-\sigma Db)\in\mathscr D\), so an actual coordinate final compensator exists by (9). Thus the section difference is an actual source-zero secondary triple. The conclusion does not depend on a preferred rational splitting of the projected lattice.

## Consequence for stress corrections

The full three-character criterion says that arbitrary \(S\)-linear characters
\(\chi_0,\chi_1,\chi_2:\mathscr P\to F/S\) give descended coefficients

\[
\ell_0=\chi_0P,\qquad
\ell_1=\chi_0D+\chi_1P,\qquad
\ell_2=\chi_0G+\chi_1D+\chi_2P-\alpha
\tag{22}
\]

on the actual projected row if and only if
\(\nu\mathcal E(\mathcal K_2)\subseteq S\). The actual triple (10) violates that necessary condition. Consequently

\[
\boxed{
r>0\quad\Longrightarrow\quad
\text{no descending three-character correction of the form (22) exists.}
}
\tag{23}
\]

This includes arbitrary completed moment characters in that construction; no finite-support, boundedness, or zero-constant-correction restriction is being imposed. A compatible higher-order correction in the same construction is also excluded, since it would restrict to (22).

The forced lower bound (3) makes \(r>0\) whenever \(t>e\), in particular when \(n\equiv2\pmod9\). Thus (23) holds for every actual target on that arithmetic branch satisfying the standing conformal-line hypotheses. It does not require knowing the actual exponent \(r\). Taking \(s=\min(r,e)\), the sources of scalar multiples of the constructed witness fill the subgroup
\(\varpi^{-\min(r,e)}S/S\subseteq(1/3)S/S\); when \(r\ge e\), this is the entire order-three source module.

The conclusion concerns the full polynomial-character stress ansatz on \(\mathcal K\). It does not exhibit an actual-\(U\) input presentation for the unrestricted stress relation map, exclude torsion-valued corrections outside that character description, or rule out corrections involving nonvacuum Virasoro summands. It supplies no VOA violating the original divisibility proposition. An identification with an unrestricted native obstruction requires those additional comparisons.

The [source certificate](actual-divided-kernel-witness.py) verifies the exact polynomial (19), the values (18), the unit reductions and the comparison (21). The companion certificate verifies the new final-filler congruence (7). Actual membership, the complete triple, section independence and the scope of (23) are proved above.
