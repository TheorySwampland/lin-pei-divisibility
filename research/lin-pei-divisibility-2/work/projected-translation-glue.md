# Projected translation glue

Author derivation, 2026-10-25, continuing from clean commit ad4ed3f. The [entry](../ENTRY.md) was reread in full. Weight nine adds no independent projected glue: its entire noncoordinate quotient is the translate of the weight-eight line, with exactly the same actual exponent. The source consequently vanishes for every actual secondary pair supported through weight nine, with unrestricted final compensator. More generally, divided translation preserves the glue exponent in infinitely many grades, with an explicit bound in every grade. Actual translation relations already give noncoordinate secondary-kernel states on which every universal Verma trace vanishes. The correct remaining comparison therefore uses the projection quotient modulo actual translation relations and retains the actual second compensator.

The accepted inputs are the [weight-eight coordinate/glue theorem](weight-eight-coordinate-glue.md), [actual low-grade row estimate](low-grade-vacuum-lattice.md#actual-row-bound), [coordinate-pair cancellation](nodal-homogeneous-saturation.md#the-coordinate-pair), and [full secondary criterion](full-nodal-character-lift.md#the-actual-three-character-criterion). The new coordinate calculation in the companion [cubic distribution note](cubic-coordinate-distribution.md) supplies the weight-nine basis and Gram split used below. No family scan or unchanged review is undertaken.

## Actual setting

Work over the coefficient DVR \(S\) above three, with uniformizer \(\varpi\), fraction field \(F\), and

\[
c=24n,\qquad \kappa=12n,\qquad 3\nmid n,\qquad V_2=F\omega.
\tag{1}
\]

Retain \(A\subseteq L=L^\#\subseteq U=A^\#\), \(C=L\cap3U\), the rational vacuum summand \(\mathcal W\), its orthogonal projection \(\pi\), and

\[
\mathcal K=\pi(A+C)_{>0},\qquad
\mathcal B=(\mathcal B_c)_{>0}\subseteq\mathcal K.
\tag{2}
\]

All states have finite conformal support. For coordinate-module statements use the full rows \(S\mathbf1\oplus\mathcal K\) and \(S\mathbf1\oplus\mathcal B\). Their quotient is canonically \(\mathcal K/\mathcal B\); any vacuum output is coordinate. The actual coordinate action preserves the full projected row because it preserves \(A+C\) and commutes with \(\pi\).

Put \(a=40n+1\), \(t=v_\varpi(a)\), and \(e=v_\varpi(3)\). The accepted weight-eight theorem gives

\[
\mathcal B[8]=\Lambda_8^0\perp Sz,\qquad
\mathcal K[8]=\Lambda_8^0\perp\varpi^{-r}Sz,
\tag{3}
\]

\[
B(z,z)=\kappa a u_8,\qquad
u_8\in S^\times,\qquad
L_1z=0,\qquad \mathcal E(z)=r_{\rm vac}(z)=0,
\tag{4}
\]

where

\[
\max\{0,\lceil(t-e)/2\rceil\}\le r\le t.
\tag{5}
\]

The integer \(r\) remains the actual model-dependent exponent. In particular \(r>0\) is forced when \(n\equiv2\pmod9\).

## Weight nine is transported glue

Let

\[
v_9=\frac{L_{-3}^3+2L_{-9}}6\mathbf1,
\qquad
u_9=\frac{L_{-3}L_{-2}^3}6\mathbf1.
\tag{6}
\]

The correction in \(v_9\) is essential: the isolated divided cube \(L_{-3}^3/6\) is not supplied by an integral flow at three. The companion coordinate chart proves that \(\mathcal B[9]\) has basis

\[
\begin{gathered}
j_1=L_{-9}\mathbf1,\quad
j_2=L_{-7}L_{-2}\mathbf1,\quad
j_3=L_{-6}L_{-3}\mathbf1,\quad
j_4=L_{-5}L_{-4}\mathbf1,\\
j_5=L_{-5}L_{-2}^2\mathbf1,\quad
j_6=L_{-4}L_{-3}L_{-2}\mathbf1,\quad
v_9,\quad u_9.
\end{gathered}
\tag{7}
\]

Write

\[
Q=8\kappa^2+54\kappa+127,\qquad
R=4200\kappa^2+6610\kappa-251.
\]

Both are units. The new Gram calculation gives

\[
B(v_9,v_9)=\frac{4\kappa Q}{3}\in S^\times,
\qquad
B(j_i,v_9)\in\kappa S.
\tag{8}
\]

Orthogonalize \(j_1,\ldots,j_6\) against \(v_9\), and call their span \(M_9\). Every correction coefficient is in \(\kappa S\). Since

\[
\kappa v_9=2n(L_{-3}^3+2L_{-9})\mathbf1
\]

is an ordinary PBW state, \(M_9\) belongs to the actual ordinary-row module \(J\) of the low-grade theorem. Its scaled Gram determinant is

\[
\det\bigl(\kappa^{-1}B|_{M_9}\bigr)
=\frac{8192(4\kappa-1)^2(5\kappa+11)^4
(7\kappa+34)R}{Q}\in S^\times.
\tag{9}
\]

Finally the orthogonalization of \(u_9\) against \(M_9\perp Sv_9\) is exactly \(Tz\), not a new line. Its \(u_9\)-coefficient is one, and

\[
\boxed{
\mathcal B[9]=M_9\perp Sv_9\perp S\,Tz,\qquad
B(Tz,Tz)=16\kappa a u_8.
}
\tag{10}
\]

One can identify the last vector before evaluating its norm: the \(L_1\)-images of the six \(j_i\) and \(v_9\) lie in \(\Lambda_8^0\), hence pair trivially with \(z\). Also \(Tw_4\) has \(u_9\)-coefficient one. The norm follows from \(L_1Tz=16z\).

Now take an actual \(x\in\mathcal K[9]\). The original row estimate gives \(B(M_9,x)\subseteq\kappa S\), and (9) makes its \(M_9\)-coordinates integral. Pairing with \(v_9\in A\), using \(A+C\subseteq L=L^\#\), makes its coefficient along the unit line \(Sv_9\) integral. Consequently

\[
x=m+s v_9+\beta Tz,\qquad m\in M_9,\ s\in S,\ \beta\in F.
\]

The coordinate part \(m+s v_9\) is actual. Apply the actual \(L_1\)-operator to the remainder:

\[
16\beta z=L_1(\beta Tz)\in\mathcal K[8].
\]

Equation (3) and the unit \(16\) give \(\beta\in\varpi^{-r}S\). Conversely \(T(\varpi^{-r}z)\) is actual. This proves

\[
\boxed{
\mathcal K[9]=M_9\perp Sv_9\perp\varpi^{-r}S\,Tz.
}
\tag{11}
\]

Thus translation induces an isomorphism, with inverse induced by \(L_1/16\),

\[
\boxed{
T:\mathcal K[8]/\mathcal B[8]
\xrightarrow{\ \sim\ }
\mathcal K[9]/\mathcal B[9]
\simeq S/\varpi^rS.
}
\tag{12}
\]

This is an actual all-target lattice statement. A determinant alone would not imply (11); the actual row bounds and the actual lowering operator are both used.

## Divided translation controls an infinite sequence of grades

Set \(z_j=T^{[j]}z=T^jz/j!\) and

\[
C_j=\binom{15+j}{j}.
\]

The supplied divided translations and positive Möbius distributions are integral operations. The \(\mathfrak{sl}_2\) identities at weight eight give

\[
\boxed{
L_1^{[j]}z_j=C_jz,\qquad
B(z_j,z_j)=C_jB(z,z).
}
\tag{13}
\]

Here \(L_1^{[j]}=L_1^j/j!\) is the actual coefficient of the positive Möbius flow; no division of an arbitrary actual state is being assumed.

There are uniquely determined integers \(r_j,s_j\ge0\) such that

\[
\mathcal K[8+j]\cap Fz_j=\varpi^{-r_j}Sz_j,\qquad
\mathcal B[8+j]\cap Fz_j=\varpi^{-s_j}Sz_j.
\]

Applying \(T^{[j]}\) to (3), and \(L_1^{[j]}\) in the reverse direction, proves the bounds

\[
\boxed{
r\le r_j\le r+v_\varpi(C_j),\qquad
0\le s_j\le v_\varpi(C_j).
}
\tag{14}
\]

In particular, whenever \(3\nmid C_j\),

\[
\boxed{
\mathcal K[8+j]\cap Fz_j=\varpi^{-r}Sz_j,\qquad
\mathcal B[8+j]\cap Fz_j=Sz_j.
}
\tag{15}
\]

The unit condition holds exactly when adding \(j\) and \(15=(120)_3\) in base three has no carry. Equivalently,

\[
j\bmod27\in\{0,1,2,9,10,11\}.
\tag{16}
\]

This gives infinitely many grades with exactly the original exponent, without computing their complete Gram matrices. In the other grades, (14) measures the only additional depth that this lowering test permits. It does not assert that the bound is attained or describe independent nontranslation directions.

## Positive propagation modulo the coordinate algebra

The class of \(y=\varpi^{-r}z\) in \(\mathcal Q=\mathcal K/\mathcal B\) is killed by every strictly lowering positive coordinate coefficient. Indeed its output has weight below eight, where \(\mathcal K=\mathcal B\). Integral Gauss factorization of a positive and a negative coordinate action, with the retained central scalar, therefore proves

\[
\boxed{
\text{the full coordinate submodule of }\mathcal Q
\text{ generated by }[y]
=\operatorname{Dist}(G_-)[y].
}
\tag{17}
\]

Every class on the right has a lift that is an \(S\)-linear combination of negative-coordinate translates of \(y\). The accepted negative-orbit calculation gives

\[
\mathcal E(Dy)=0\qquad(D\in\operatorname{Dist}(G_-)).
\tag{18}
\]

This is a statement about specified lifts. The source does not descend to \(\mathcal Q\), since a coordinate state can have nonzero source. For example

\[
L_2^{[3]}y=4(a/\varpi^r)u_8\omega
\tag{19}
\]

is coordinate, and its trace need not lie in \(3S\). Thus (17) supplies an exact propagation reduction modulo coordinates; it does not assert source vanishing on the entire full coordinate orbit.

## Translation glue is invisible to every Verma trace

For a homogeneous state \(b\) of weight \(d>0\), its zero mode on every module obeys

\[
o(T^{[j]}b)
=(-1)^j\binom{d+j-1}{j}\,o(b).
\tag{20}
\]

Let \(\mathscr R_{\mathcal K}\subseteq\mathcal K\) be the \(S\)-span of the actual relations

\[
T^{[j]}b-(-1)^j\binom{d+j-1}{j}b,
\qquad b\in\mathcal K[d],\quad j\ge1.
\tag{21}
\]

All universal Verma traces \(T_\ell\), all normalized maps \(L_\ell\), and the physical functional \(\mathcal E\) vanish identically on \(\mathscr R_{\mathcal K}\). In particular

\[
H\mathcal K\subseteq\mathscr R_{\mathcal K}
\subseteq\mathcal K_2,\qquad H=T+L_0,
\tag{22}
\]

where the secondary-kernel witnesses in the second inclusion have actual compensators \(w=k=0\).

For the actual glue generator,

\[
\boxed{v=Hy=(T+8)z/\varpi^r\in\mathcal K_2,\qquad
P(v)=D(v)=G(v)=\mathcal E(v)=0.}
\tag{23}
\]

If \(r>0\), this state is noncoordinate: its weight-eight component is \(8z/\varpi^r\), and eight is a unit. More precisely, the map

\[
\varpi^{-r}Sz/Sz\longrightarrow\mathcal K_2/(\mathcal K_2\cap\mathcal B),
\qquad [u]\longmapsto[Hu]
\tag{24}
\]

is injective. It is well defined because \(H(Sz)\subseteq\mathcal B\), and injective by its weight-eight component.

Thus even all Verma evaluations together cannot detect every actual secondary-pair glue class. The obstruction is already forced on the resonant branch, is supported in weights eight and nine, and has zero source. It is not a nonzero-source witness.

## The secondary source through weight nine

Despite (23), one evaluation detects the entire new quotient after actual translation is removed. Every actual state in \(\mathcal K\) supported in positive weights at most nine has the form

\[
v=b+\alpha z+\beta Tz,\qquad
b\in\mathcal B_{\le9},\quad
\alpha,\beta\in\varpi^{-r}S.
\tag{24a}
\]

The [all-order coordinate integrality theorem](all-order-verma-integrality.md) gives \(P_b(1),D_b(1)\in S\), while the weight-eight calculation gives \(P_z(1)\in S^\times\). Therefore

\[
P_v(1)\in S
\quad\Longleftrightarrow\quad
\alpha-8\beta\in S
\quad\Longleftrightarrow\quad
v\in\mathcal B_{\le9}+H(\varpi^{-r}Sz).
\tag{24b}
\]

The last equivalence uses
\(\alpha z+\beta Tz=(\alpha-8\beta)z+H(\beta z)\), and the input \(\beta z\) is actual by (3). Thus it does not replace an actual translation relation by one with an uncontrolled rational input.

If actual \(v,w\) are supported through nine and satisfy \(Pv=0\), \(Pw=-Dv\), first apply (24b) to \(v\). The translation term has \(D=0\), so \(D_v(1)\in S\). Apply (24b) again to \(w\), using \(P_w(1)=-D_v(1)\). Removing these actual translation terms leaves a coordinate pair with the same source. Coordinate-pair cancellation proves

\[
\boxed{
v,w\in\mathcal K_{\le9},\quad
Pv=0,\quad Pw=-Dv
\quad\Longrightarrow\quad \mathcal E(v)\in3S.
}
\tag{24c}
\]

As before, this applies to every full secondary triple with these first two supports and imposes no support bound on the final compensator. The argument now uses coordinate membership modulo actual translations, rather than coordinate membership of the original pair.

## The exact remaining projection quotient

Set

\[
\overline{\mathcal Q}
=\mathcal K/(\mathcal B+\mathscr R_{\mathcal K}),
\tag{25}
\]

or use the weaker quotient \(\mathcal K/(\mathcal B+H\mathcal K)\) throughout. The following reduction holds for either choice.

Keep the actual triple module

\[
\mathcal Z_2(\mathcal K)=
\{(v,w,k)\in\mathcal K^3:
Pv=0,\quad Pw+Dv=0,\quad Pk+Dw+Gv=0\}.
\tag{26}
\]

Define its actual image

\[
\mathcal J_2=
\operatorname{im}\left(
\mathcal Z_2(\mathcal K)\longrightarrow\overline{\mathcal Q}^{\,2},
\quad(v,w,k)\longmapsto([v],[w])
\right).
\tag{27}
\]

In particular the last compensator \(k\) is still required to exist in \(\mathcal K\). The image is not replaced by a kernel of tests on the abstract quotient.

There is a well-defined source character

\[
\boxed{
\beta:\mathcal J_2\longrightarrow F/S,\qquad
([v],[w])\longmapsto\nu\mathcal E(v)\pmod S.
}
\tag{28}
\]

To prove well-definedness, subtract two actual triples with the same image. Their first two entries have the form

\[
v=b+r,\qquad w=b'+r',
\qquad b,b'\in\mathcal B,\quad
r,r'\in\mathscr R_{\mathcal K}.
\]

All polynomial maps and \(\mathcal E\) kill \(r,r'\). Thus \(Pb=0\), \(Pb'=-Db\), and the accepted coordinate-pair theorem gives \(\mathcal E(v)=\mathcal E(b)\in3S\). Since \(\nu\) is a unit times \(1/3\), the source difference vanishes. No assumption on the coordinate membership or support of \(k\) is used.

Consequently the full three-character condition is exactly

\[
\boxed{\nu\mathcal E(\mathcal K_2)\subseteq S
\quad\Longleftrightarrow\quad \beta=0\text{ on }\mathcal J_2.}
\tag{29}
\]

The all-order coordinate integrality theorem also makes the normalized Verma maps well defined from \(\overline{\mathcal Q}\) to
\(xF[x]/\operatorname{Bin}_S^0(x)\). These give necessary evaluation tests on \(\mathcal J_2\), but no injectivity of their collection is asserted. Equation (24) shows why quotienting by actual translation relations is necessary before pursuing such a detector.

In this quotient, (12) and \(H[z]=[Tz]+8[z]\) identify the entire degree-nine glue with \(-8\) times the degree-eight glue. Hence weight nine contributes no independent generator to (25). Higher independent projected directions and their actual triple image in (27) remain to be controlled. The theorem does not identify \(\mathcal J_2\) from polynomial data alone and does not establish \(\beta=0\).

The companion certificate verifies the new cubic-coordinate and weight-nine Gram identities. Equations (11)–(29) are the actual membership, divided-translation and quotient arguments above.
