# The first Tate deck Bockstein layer

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. For the prescribed scalar cycles at orders two, three, and four, the cyclic-order-zero deck component of the coefficient Bockstein can be removed by an explicit integral change of lift. The change preserves the exact old nodal leading chain. Consequently the full arithmetic connecting class has a representative divisible by the cyclic parameter \(u\), including its deck component. The resulting quotient is an actual old-cover deck cycle; descent to the global old algebra is a separate comparison.

This strengthens the earlier caution in [the arithmetic connecting map](arithmetic-cyclic-connecting-map.md), which retained a possibly nonzero cyclic-order-zero deck discrepancy for an arbitrary lift. It does not make the arithmetic class zero. Its detected nodal first cyclic layer remains present.

## The prescribed scalar pair

Use the coefficient-flat scalar cover presentation and conventions of [the prime-power construction](tate-prime-power-cyclic-lift.md). All scalar differentials fix \(Q\). Let

\[
m\in\{2,3,4\},\qquad D=b+uB,\qquad |u|=-2.
\tag{1}
\]

The actual prescribed modulo-\(m\) pair is

\[
\begin{aligned}
x_m&=\chi(G)+F_m\star\chi(t),\\
j_m&=A-P_m\star\chi(t),\\
DF_m&=0,\qquad
(T-1)F_m=-1-DP_m.
\end{aligned}
\tag{2}
\]

Here \(P_m\) has total degree one and begins with \(uP_{m,3}\). At \(m=4\), \(F_m\) includes the already specified correction

\[
-C_Y=-2Y^2-2u(1|Y|Y).
\tag{3}
\]

The integral Chern primitive has

\[
DA=\chi(tG)-\chi(t)-\chi(G),
\qquad
A_2=-(tG)^{-1}|t|G.
\tag{4}
\]

In particular, the degree-two, cyclic-order-zero part of \(j_m\) is \(A_2\). The higher nodal homotopy from the prime-power construction is retained, not replaced by its residue.

## Elementary integral lifts and their deck discrepancy

For a variable \(x\), put

\[
w=(x-1)^{-1},\qquad
P_0(x)=w+w^2=\frac{x}{(x-1)^2},\qquad
Y_0(x)=w^2+w^3=\frac{x}{(x-1)^3}.
\tag{5}
\]

Choose the following integral lifts of the elementary leading functions used in the modulo-\(m\) construction:

\[
\begin{array}{c|c|c}
m&\widehat C_m(x)&h_m(x)\\ \hline
2&(1+w)^2&P_0(x)\\
3&(1+w)^3&P_0(x)\\
4&1+w^4-2w^6&-P_0(x)^3-4P_0(x)^2-2P_0(x).
\end{array}
\tag{6}
\]

Each \(\widehat C_m\) has exact values zero and one at \(x=0,\infty\), respectively. Since inversion is \(w\mapsto-1-w\), a direct integral polynomial calculation gives

\[
\boxed{
\widehat C_m(x)+\widehat C_m(x^{-1})-1=m h_m(x).
}
\tag{7}
\]

All \(h_m\) vanish at zero and infinity and are invariant under inversion. The fourth entry follows, for example, from

\[
\frac{\widehat C_4(w)+\widehat C_4(-1-w)-1}{4}
=-w(w+1)(w^4+2w^3+5w^2+4w+2)
=-P_0^3-4P_0^2-2P_0.
\tag{8}
\]

For a rational function \(C\) with \(C(0)=0\), define the convergent integral theta sum

\[
\mathcal T(C)(z,Q)
=C(z)+\sum_{s\ge1}\bigl(C(Q^sz)-C(Q^s/z)\bigr).
\tag{9}
\]

Every coefficient of \(Q\) is a finite sum. As in the original chain construction, the deck equation is proved by reindexing this series, rather than assuming that \(z\mapsto Qz\) acts on every element of a naive completed coordinate ring. Equation (7) gives

\[
\boxed{
(T-1)\mathcal T(\widehat C_m)=-1-m h_m(z).
}
\tag{10}
\]

The normalized integral Tate functions

\[
P=-z\partial_zZ,
\qquad
Y=-\frac{z\partial_zP+P}{2}
\tag{11}
\]

are deck invariant. The second expression denotes its integral expansion

\[
Y=\frac z{(z-1)^3}
-\sum_{r\ge1}\frac{Q^r}{1-Q^r}
\left(\binom{r+1}{2}z^r-\binom r2 z^{-r}\right),
\tag{12}
\]

so it introduces no division by two in the lattice. Their nodes are \(P_0,Y_0\).

Set

\[
W=P^3+P^2-2PY-Y.
\tag{13}
\]

Its node is \(w^5+w^6\), as follows directly from (5). The following integral leading coefficients already have the exact old nodal value:

\[
\begin{aligned}
f_2^{\mathrm{pre}}&=\mathcal T(\widehat C_2)-1-2P,\\
f_3^{\mathrm{pre}}&=\mathcal T(\widehat C_3)-1-3P,\\
f_4^{\mathrm{pre}}&=\mathcal T(\widehat C_4)-1-2Y^2+4W.
\end{aligned}
\tag{14}
\]

Writing \(e=-w=(g-1)/(t-1)\), their nodal values are precisely

\[
f_m^{\mathrm{pre}}(z,0)=-e^m.
\tag{15}
\]

Every extra term in (14) is deck invariant, so the discrepancy in (10) is unchanged.

Choose an integral lift of (2) whose leading one-bar is

\[
\widetilde x_1=G^{-1}|G+(f_m^{\mathrm{pre}}/t)|t,
\qquad \widetilde j_2=A_2.
\tag{16}
\]

The explicit leading deck component of its coefficient Bockstein is therefore

\[
\boxed{
\left[\frac{(T-1)\widetilde x-D\widetilde j}{m}\right]_{u^0}
=-(h_m(z)/t)|t.
}
\tag{17}
\]

This is an actual one-bar identity. It is not inferred from a nodal two-form or from a de Rham representative of a different class.

## An integral deck coboundary preserving the node

Define the one-sided sum

\[
q_m(z,Q)=\sum_{s\ge0}h_m(Q^sz).
\tag{18}
\]

It converges integrally because \(h_m(0)=0\). Direct reindexing gives

\[
(T-1)q_m=-h_m(z),\qquad q_m(z,0)=h_m(z).
\tag{19}
\]

No inverse of \(m\), negative \(Q\)-power, or existence theorem for a global lift is used. This is an old-cover function with the permitted deck orbit of the main marked pole. It is generally not a deck-invariant global function.

There is an explicit global function with the same node:

\[
H_2=H_3=P,
\qquad H_4=-P^3-4P^2-2P.
\tag{20}
\]

Put

\[
v_m=H_m-q_m,
\qquad
f_m^{\sharp}=f_m^{\mathrm{pre}}+m v_m.
\tag{21}
\]

Equations (10), (19), and (20) prove the exact integral identities

\[
\boxed{
(T-1)f_m^{\sharp}=-1,
\qquad f_m^{\sharp}(z,0)=-e^m,
\qquad f_m^{\sharp}\equiv f_m^{\mathrm{pre}}\pmod m.
}
\tag{22}
\]

At the one-bar level, the change of lift is \(m(v_m/t)|t\). Thus its change of Bockstein is the full scalar-deck boundary of \(((v_m/t)|t,0)\). Its deck part cancels (17) because \((T-1)v_m=h_m\); its scalar part contributes at order \(u\). The operation moves this discrepancy into the first cyclic layer. It does not erase the coefficient Bockstein.

At orders two and three, the completed formulas simplify to

\[
\boxed{
f_2^{\sharp}=Z-1-P,
\qquad f_3^{\sharp}=Z-1+Y-P.
}
\tag{23}
\]

For completeness, use \(C(x)=x/(x-1)\), so that

\[
\widehat C_2-C=P_0,
\qquad \widehat C_3-C=2P_0+Y_0.
\]

The integral Tate expansions give

\[
P=q_2+\sum_{s\ge1}P_0(Q^s/z),
\qquad
\mathcal T(Y_0)=Y+\sum_{s\ge1}P_0(Q^s/z).
\]

Substitution in (14)–(21) proves (23). At order four, the already explicit formula is

\[
f_4^{\sharp}
=\mathcal T(\widehat C_4)-1-2Y^2+4W+4H_4-4q_4.
\tag{24}
\]

Equations (22) and (24) are integral completed-cover identities. In particular, their difference from \(Z-1\) is an explicitly constructed deck-invariant scalar function with only the old marked pole. This function-level statement is not a quasi-isomorphism between the full old global bar and its cover-deck presentation.

## The full connecting class is divisible by the cyclic parameter

Choose an integral lift \(\widetilde F_m\) of the full prescribed cycle \(F_m\), with leading coefficient \(f_m^{\sharp}\). Choose an integral lift \(\widetilde P_m\) of its specified deck primitive, still starting with \(u\widetilde P_{m,3}\). These choices exist componentwise in the polynomial elementary bar construction: lift the coefficients of its finite polynomial bars, form the same convergent theta sums, include the integral correction (3), and change only the leading coefficient by the multiples of \(m\) in (14), (21).

The resulting modulo-\(m\) chains and the prescribed node/deck comparison are unchanged. Equation (22) gives the stronger exact condition on the integral leading coefficient.

Define the following integral old-cover chains:

\[
\boxed{
Z_m^{\mathrm{old}}=\frac{D\widetilde F_m}{m u},
\qquad
K_m^{\mathrm{old}}
=\frac{(T-1)\widetilde F_m+1+D\widetilde P_m}{m u}.
}
\tag{25}
\]

The divisions are legitimate inside the coefficient-flat chain modules. Both numerators are divisible by \(m\), since (2) holds after reduction. The first is divisible by \(u\) because the Hochschild boundary of a degree-zero scalar is zero. The second is divisible by \(u\) because its leading coefficient is zero by (22), and \(\widetilde P_m\) starts with \(u\). The independent formal parameters and coefficient-flat componentwise presentation imply divisibility by their product \(mu\).

The degrees are one and two, respectively. Direct differentiation proves

\[
\boxed{
DZ_m^{\mathrm{old}}=0,
\qquad (T-1)Z_m^{\mathrm{old}}=DK_m^{\mathrm{old}}.
}
\tag{26}
\]

Thus \((Z_m^{\mathrm{old}},K_m^{\mathrm{old}})\) is an actual degree-one cycle in the old-cover scalar deck complex, retaining every higher cyclic component. The word “old-cover” is essential: these chains use only the old marked coordinate and its cover transition, but no global-bar descent theorem is asserted here.

Use the integral lifts

\[
\widetilde x=\chi(G)+\widetilde F_m\star\chi(t),
\qquad
\widetilde j=A-\widetilde P_m\star\chi(t).
\tag{27}
\]

Equations (4), (25) give the full coefficient Bockstein, including its deck component, in the form

\[
\boxed{
U_m=\frac1mD_{\mathrm{deck}}(\widetilde x,\widetilde j)
=u\bigl(Z_m^{\mathrm{old}}\star\chi(t),
K_m^{\mathrm{old}}\star\chi(t)\bigr).
}
\tag{28}
\]

No part of the pair on the right is replaced by its nodal first jet. Formula (28) proves the existence of a globally \(u\)-divisible representative in this scalar cover-deck presentation; an arbitrary integral lift can still have the nonzero first component (17).

At the node, the leading differential form of \(Z_m^{\mathrm{old}}\) is

\[
\frac1m d(-e^m)=-e^{m-1}de.
\tag{29}
\]

Consequently (28) retains the previously detected nodal two-form \(-e^{m-1}de\wedge d\log t\). Its arithmetic order and the selected secondary trace are unchanged. The new result is a full deck normalization and factorization through an old-cover cyclic class, not an arithmetic nullhomotopy.

## Scope of the remaining comparison

The cyclic-order-zero deck term is now explicitly known and removable by a node-preserving integral coboundary. Comparing the entire old-cover cycle (26), including its higher \(u\)-components and deck primitive, with the global old scalar object is a separate mixed-complex step. The [global first jet](global-old-tate-first-jet.md) and its [full continuation](global-old-tate-continuation.md) now supply that step while retaining the prescribed modulo-\(m\) primitive. Function-level deck invariance in (22)–(24) alone does not provide it. Identification with the actual state-labelled old current remains additional.

Likewise, (28) does not identify the coefficient Bockstein with a primary Connes generator, supply the native root operation, change the physical coefficient connection, or annul the selected linking value. It supplies exact integral identities for the actual prescribed scalar class, which a full old-source comparison can now use without an unresolved cyclic-order-zero deck term.
