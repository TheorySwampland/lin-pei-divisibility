# Critical pair trace and the Zhu return

Research date: 2026-10-25. Status: exact localization of the selected pair trace to a critical-grade operator, an explicit ordinary state, and the full finite return discarded by a top-level Zhu-product replacement. The arithmetic improvement itself remains unproved.

The [primary-pair relation](primary-pair-constant-relation.md) leaves a selected bound on \(D_C=\mathcal D_C(1728)\), where \(\mathcal D_C\) is the completed two-point trace polynomial. This note identifies the actual critical-grade state and operator behind that bound. It retains the distinction between ordinary and bracket products and the tensor conductor. The complementary [vacuum-residue calculation](primary-pair-vacuum-residue.md) treats the resulting arithmetic class.

## Constant-term localization

Retain \(c=24n\), \(Z=P(j)\), and the symmetric primary-weight-four tensor \(C=\sum_i u_i\otimes v_i\), with contraction \(r=\sum_i\langle u_i,v_i\rangle\). Write

\[
K_d=\sum_i u_i[7-d]v_i,\qquad
T_C=\sum_i\operatorname{Tr}_V o(u_i)o(v_i)q^{L_0-n},
\]

and

\[
\mathcal M_C=F_{K_8}-T_C+\frac{E_2}{12}F_{K_6},
\qquad
\mathcal D_C(j)=\frac{\mathcal M_C}{E_4^2}.
\tag{1}
\]

The preceding calculation proves \(\deg\mathcal D_C\le n\). Put

\[
h(q)=\frac{E_6}{E_4^3}=\sum_{a\ge0}h_aq^a,
\qquad
g(q)=E_2h=\sum_{a\ge0}g_aq^a.
\tag{2}
\]

For every polynomial \(A(j)\),

\[
A(0)=-\operatorname{CT}_q\!\left(\frac{Dj}{j}A(j)\right).
\tag{3}
\]

Indeed, the constant term of \(Dj/j\) is \(-1\), whereas for \(k>0\), \((Dj/j)j^k=D(j^k)/k\) has zero constant term. Since \(Dj=-E_4^2E_6/\Delta\), (3) gives the exact finite formula

\[
\boxed{
\begin{aligned}
\mathcal D_C(0)
={}&\sum_{m=0}^{n}h_{n-m}
\operatorname{Tr}_{V_m}
\left(o(K_8)-\sum_i o(u_i)o(v_i)\right)\\
&+\frac1{12}\sum_{m=0}^{n}g_{n-m}
\operatorname{Tr}_{V_m}o(K_6).
\end{aligned}}
\tag{4}
\]

Thus the polynomial constant is an actual finite sum of graded traces, rather than an unspecified modular functional.

The scalar coefficients have useful integral congruences:

\[
h_0=g_0=1,\qquad
h_a\in72\mathbb Z,\quad g_a\in24\mathbb Z
\quad(a>0).
\tag{5}
\]

To see the first divisibility, use \(E_4\equiv1\pmod{16}\), \(E_6\equiv1\pmod8\), \(E_4^3\equiv1\pmod9\), and \(E_6\equiv1\pmod9\). The second follows from \(E_2\equiv1\pmod{24}\) and \(h\equiv1\pmod{72}\).

## The selected critical operator

Suppose \(p^sC\) is integral in an ordinary graded OPE lattice \(\Lambda\), with \(\omega\in\Lambda\) and primitive vacuum. Here \(s\ge0\) is retained, not absorbed into a unit-pair assumption. Ordinary products and their zero modes are integral on \(\Lambda\).

The finite coordinate coefficients recorded in the preceding note give

\[
\begin{array}{c|cc}
&o(K_8)&o(K_6)\\ \hline
v_2&\ge-8-s&\ge-2-s\\
v_3&\ge-4-s&\ge-1-s.
\end{array}
\tag{6}
\]

The two-zero-mode product has valuation at least \(-s\). Combining (4)–(6) shows that the difference between \(\mathcal D_C(0)\) and the single critical-grade trace \(\operatorname{Tr}_{V_n}o(K_8)\) has valuations at least \(-5-s\) at two and \(-2-s\) at three.

Also, the coefficientwise bounds \(v_2(\mathcal D_C)\ge-8-s\) and \(v_3(\mathcal D_C)\ge-4-s\) imply

\[
v_2\!\left(\mathcal D_C(1728)-\mathcal D_C(0)\right)\ge-2-s,
\qquad
v_3\!\left(\mathcal D_C(1728)-\mathcal D_C(0)\right)\ge-1-s.
\]

Consequently,

\[
\boxed{
D_C=\operatorname{Tr}_{V_n}o(K_8)+\mathcal R_C,
\qquad
\begin{cases}
v_2(\mathcal R_C)\ge-5-s,\\
v_3(\mathcal R_C)\ge-2-s.
\end{cases}}
\tag{7}
\]

At two, if \(s\le1+v_2(n)\), the selected requirement \(v_2(D_C)\ge-6-v_2(n)\) is therefore equivalent to the same requirement on \(\operatorname{Tr}_{V_n}o(K_8)\). At three, the analogous equivalence holds when \(s\le v_3(n)\), with required bound \(-2-v_3(n)\). In particular, integral tensors qualify at both primes, and a dyadic half-symmetrized tensor qualifies when \(n\) is odd.

Equation (7) removes all lower-grade traces and the \(K_6\) completion from the remaining test at these conductors. It does not prove the improved bound on the critical operator.

## Ordinary Zhu product and its full return

For ordinary weight-four states define

\[
u*v=\sum_{j=0}^{4}\binom4j u_{j-1}v,
\qquad
S_C=\sum_i u_i*v_i.
\tag{8}
\]

The zero mode of this state equals \(o(u)o(v)\) on a module's top space. On a positive grade there is an exact additional operator. Ordinary iteration gives

\[
\boxed{
o(u*v)-o(u)o(v)
=\sum_{k\ge1}
\left(u_{3-k}v_{3+k}+v_{3-k}u_{3+k}\right).
}
\tag{9}
\]

For example, inserting the iterate formula for \((u_{j-1}v)_{7-j}\) into (8) gives coefficient one for each term in (9). On \(V_m\), the sum ends at \(k=m\): the rightmost mode lowers the grade by \(k\), so each term factors through \(V_{m-k}\).

For symmetric \(C\), symmetry itself gives

\[
\boxed{
\mathcal E_C|_{V_m}
:=\left(o(S_C)-\sum_i o(u_i)o(v_i)\right)\Big|_{V_m}
=2\sum_{k=1}^{m}\sum_i
(u_i)_{3-k}(v_i)_{3+k}.
}
\tag{10}
\]

No division by two is used to obtain (10). Under the lattice premise above,

\[
\mathcal E_C|_{\Lambda_m}
\in2p^{-s}\operatorname{End}_{\mathcal O}(\Lambda_m).
\tag{11}
\]

Thus a half-symmetrized integral pair has an integral discrepancy, although its guaranteed factor two is lost. The operator is not zero merely because the Zhu algebra of a holomorphic VOA acts on a one-dimensional vacuum top space. That statement controls grade zero; (10) retains every positive-grade return.

There is an actual vacuum return among those terms. For \(m\ge4\), the \(k=m\) term before the factor two is

\[
\sum_i
\left|T^{(m-4)}u_i\right\rangle
\left\langle T^{(m-4)}v_i\right|,
\qquad T^{(a)}=\frac{L_{-1}^a}{a!}.
\tag{12}
\]

Its trace is \(r\binom{m+3}{7}\), so its contribution to \(\mathcal E_C\) is \(2r\binom{m+3}{7}\). At grade four a dual-primary coevaluation gives \(2\Pi_{P_4}\). For \(m<4\) this channel is zero. Other intermediate-grade returns may cancel it; no noncancellation statement is inferred from this individual channel.

## An explicit selected state

Let \(W_j=\sum_i(u_i)_jv_i\) in ordinary modes, so \(W_7=r\mathbf1\). Subtracting the ordinary Zhu product from the bracket product gives the actual mixed-weight state

\[
\begin{aligned}
J_C:=K_8-S_C
={}&-\frac12W_0-\frac{19}{12}W_1-\frac{41}{24}W_2
-\frac{469}{720}W_3-\frac3{160}W_4\\
&+\frac{271}{60480}W_5-\frac{191}{120960}W_6
+\frac{2497}{3628800}r\mathbf1.
\end{aligned}
\tag{13}
\]

The ordinary weight-eight term cancels. Thus \(J_C\) is supported in ordinary weights at most seven, with the displayed vacuum conductor retained.

The exact trace decomposition is

\[
\mathcal M_C
=F_{J_C}
+\operatorname{Tr}_V\mathcal E_Cq^{L_0-n}
+\frac{E_2}{12}F_{K_6}.
\tag{14}
\]

Within the conductor ranges of (7), the critical trace of \(o(S_C)\) already lies inside the selected tolerance. Hence the remaining bound may equally be tested on \(\operatorname{Tr}_{V_n}o(J_C)\). This identifies a concrete state behind the selected defect; it does not make its fractional zero-mode trace integral.

The return operator also has a precise arithmetic visibility threshold. In the dyadic observable \(256nD_C\bmod4\), a critical trace of \(\mathcal E_C\) with the bound (11) can contribute only if

\[
s\ge8+v_2(n).
\tag{15}
\]

In the triadic observable \(27nD_C\bmod3\), it can contribute only if \(s\ge3+v_3(n)\). For the integral and half-symmetrized conductors used above, it is below the selected arithmetic resolution. Thus replacing the product trace by the Zhu-product trace retains a genuine operator, but cannot by itself improve the selected fractional class at these conductors.

## Collision form of the return

The operator in (10) also has an exact ordinary collision expansion. Put

\[
A_k=\sum_i(u_i)_{3-k}(v_i)_{3+k}.
\]

Rectangular trace cyclicity between \(V_m\) and \(V_{m-k}\), followed by the mode commutator, gives

\[
\operatorname{Tr}_V A_kq^{L_0-n}
=\frac{q^k}{1-q^k}
\sum_{j=0}^{7}\binom{k+3}{j}F_{W_j}.
\tag{16}
\]

Therefore

\[
\boxed{
F_{S_C}-T_C
=2\sum_{k\ge1}\frac{q^k}{1-q^k}
\sum_{j=0}^{7}\binom{k+3}{j}F_{W_j}.
}
\tag{17}
\]

Each Fourier coefficient uses finitely many \(k\), and every coefficient on the right is integral for an ordinary integral pair tensor. All nonvacuum collision states \(W_0,\ldots,W_6\) remain.

The vacuum OPE channel \(W_7=r\mathbf1\) in (17) is

\[
rZ\,2\sum_{k\ge1}\binom{k+3}{7}\frac{q^k}{1-q^k}.
\tag{18}
\]

This channel is different from selecting the single intermediate-grade-zero return in (12). Using
\(\binom{k+3}{7}=(k^7-14k^5+49k^3-36k)/5040\), its scalar factor is exactly

\[
\boxed{
\frac{E_8}{1209600}
+\frac{E_6}{90720}
+\frac{7E_4}{86400}
+\frac{E_2}{1680}
-\frac{2497}{3628800}.
}
\tag{19}
\]

The Lambert series in (18) has even integral coefficients and zero constant term. Thus the previously visible cylinder coefficient \(2497/3628800\) occurs inside an actual integral return formula, together with all its Eisenstein terms. Keeping only the vacuum constant, or only a selected modular summand, changes that return.

The new reduction is consequently concrete: the finite CM condition localizes to \(o_n(J_C)\); the difference between a Zhu-product state and two zero modes is the full return (10), equivalently (17); and its low-conductor contribution cannot alter the selected fractional class. A successful continuation must impose an additional actual relation on this critical state trace or use higher-conductor data with quantitatively better outputs. No such relation, universal unit contraction, or generic perfect primary pairing is proved here.
