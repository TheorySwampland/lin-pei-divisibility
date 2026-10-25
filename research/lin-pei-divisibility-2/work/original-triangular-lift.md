# Original triangular lift

Author derivation, 2026-10-25, continuing from clean `47c991a`. The [entry](../ENTRY.md), the current next step, and the [actual divided-kernel witness](actual-divided-kernel-witness.md) were read in full. The known projected triple has a concrete complementary relation vector: all three components are divided-coordinate descendants of one actual weight-eight glue class. This vector is killed by \(\varpi^s\), the same power that kills the nonzero source. Consequently clearing this conductor alone loses the source.

The complete original lifting criterion below retains actual integral preimages, every finite supplied divided translation relation, the actual lattice \(A+C\), and the vacuum component of the third output. The explicit complementary vector computes one part of this criterion for the known triple; it computes the entire connecting class when the projected preimages have literal \(U\)-representatives supported in the vacuum summand. Neither that input lifting condition nor vanishing of the complementary class is asserted.

## The full target includes its vacuum value

Use the standing conformal-line branch above three, with

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I=A\cap3U,\qquad C=L\cap3U,
\qquad \mathcal R=A+C.
\tag{1}
\]

Let \(\mathcal W\) be the rational vacuum Virasoro summand, \(Z=\mathcal W^\perp\), and \(\pi\) its rational orthogonal projection. Put

\[
\mathcal U=\pi U,
\qquad\overline{\mathcal K}=\pi\mathcal R,
\qquad U_Z=U\cap Z,
\qquad \mathcal R_Z=\mathcal R\cap Z.
\tag{2}
\]

These definitions do not assume that \(\pi\) preserves either original lattice. The exact projected sequence is

\[
0\longrightarrow U_Z/\mathcal R_Z
\longrightarrow U/\mathcal R
\longrightarrow\mathcal U/\overline{\mathcal K}
\longrightarrow0.
\tag{3}
\]

For the kernel assertion, if \(\pi u\in\pi\mathcal R\), choose \(r\in\mathcal R\) with the same projection. Then \(u-r\in U_Z\). This retains the actual gluing lattice rather than replacing it by a direct sum.

Let \((v,w,k)\) be the positive projected witness, with

\[
Pv=0,\qquad Pw+Dv=0,\qquad Pk+Dw+Gv=0,
\qquad \alpha(v)=\nu\mathcal E(v)\ne0,
\tag{4}
\]

where \(\nu=n/12\) and \(\operatorname{Ann}_S\alpha(v)=\varpi^sS\). Its literal target for the ordinary current coefficients is

\[
\boxed{\mathbf y=(v,w,k-\mathcal E(v)\mathbf1).}
\tag{5}
\]

Indeed a triangular presentation has raw third vacuum component
\(\operatorname{pr}_0P_2(2a_0+b_0)=-\mathcal E(v)\).
The accepted actual bound makes this scalar integral, so every component of (5) belongs to \(\overline{\mathcal K}\). Omitting it changes the original source equation.

## Actual preimages and finite translation fillers

For six inputs \(x=(a_0,b_0,a_1,b_1,a_2,b_2)\), define the actual coefficient map

\[
\begin{aligned}
(\mathfrak Cx)_0&=\mathsf Aa_0+\mathsf Bb_0,\\
(\mathfrak Cx)_1&=\mathsf Aa_1+\mathsf Bb_1+L_1a_0,\\
(\mathfrak Cx)_2&=\mathsf Aa_2+\mathsf Bb_2
+L_1(a_1+a_0)+P_2(2a_0+b_0).
\end{aligned}
\tag{6}
\]

The omitted holomorphic-current terms are retained below as actual translation fillers. In particular \(H=T+L_0\) is the first divided translation relation, but higher divided relations are not replaced by rational divisions of \(H\).

For any graded row \(M\) preserved by divided translation, introduce the finite direct-sum relation module

\[
\mathscr D(M)=\bigoplus_{d\ge0,\ j\ge1}M_d,
\]

with map

\[
\partial_M((t_{d,j}))
=\sum_{d,j}\left(
T^{[j]}t_{d,j}
-(-1)^j\binom{d+j-1}{j}t_{d,j}\right).
\tag{7}
\]

Only finitely many entries occur in an element of this module. Every summand has zero vacuum coefficient. These are the supplied relations with their actual input lattices.

The first integral preimage problem for (5) is therefore

\[
\boxed{
\mathfrak C\bar x-\partial_{\mathcal U}\bar d
=\mathbf y,
\qquad
\bar x\in\mathcal U^6,
\quad\bar d\in\mathscr D(\mathcal U)^3.
}
\tag{8}
\]

The rational polynomial equations (4) provide rational presentations, not a solution of (8) in the displayed lattices. The divided-string preimage calculation addresses this separate integral problem. When (8) holds, the original source value of its six current inputs is

\[
\varepsilon_2(\bar x)
=\nu\operatorname{pr}_0P_2(2\bar a_0+\bar b_0)
=-\nu\mathcal E(v)=-\alpha(v)\pmod S.
\tag{9}
\]

The sign in (9) is the difference between the original current-source convention and the projected correction-source convention. Its annihilator is unchanged.

## The complete complementary obstruction

Package all actual original output constraints in the two-term map

\[
\begin{aligned}
\mathfrak F_U:
U^6\oplus\mathscr D(U)^3\oplus\mathcal R^3
&\longrightarrow U^3,\\
(x,d,r)&\longmapsto\mathfrak Cx-\partial_Ud-r.
\end{aligned}
\tag{10}
\]

Its kernel is precisely a six-input original relation with explicit integral divided translation fillers and explicit \(A+C\)-fillers for all three outputs. The projected map \(\mathfrak F_\pi\) uses \(\mathcal U,\overline{\mathcal K}\); the complementary map \(\mathfrak F_Z\) uses \(U_Z,\mathcal R_Z\).

Projection gives a short exact sequence of these two-term complexes. Exactness holds separately for the six input copies, the graded direct sums in (7), the three relation-lattice copies, and the output copies. Every map commutes with projection because it is formed from Virasoro operations. Thus a projected certificate

\[
\bar c=(\bar x,\bar d,\bar r)\in\ker\mathfrak F_\pi
\]

has a specified connecting class

\[
\boxed{
\mathfrak o(\bar c)
=[\mathfrak F_U(c)]
\in\operatorname{coker}\mathfrak F_Z,
}
\tag{11}
\]

where \(c\) is any finite actual original lift of its three kinds of data. Its residual output lies in \(U_Z^3\); changing those lifts changes it by \(\operatorname{im}\mathfrak F_Z\). Therefore

\[
\boxed{
\mathfrak o(\bar c)=0
\quad\Longleftrightarrow\quad
\bar c\text{ lifts to an original actual kernel certificate.}
}
\tag{12}
\]

All complementary input changes have source zero: Virasoro operations preserve \(Z\), and \(Z_0=0\). An original lift in (12) therefore has exactly the value (9), not merely the same torsion order.

This criterion concerns a specified projected integral certificate. Different solutions of (8) can have different complementary classes; existence of an original lift requires vanishing for at least one such solution. The next calculation specifies the relation-lattice contribution for the fixed witness, rather than leaving (11) as only a formal connecting construction.

## One actual weight-eight glue class supplies all relation differences

Retain the primitive coordinate state \(z\in\mathcal B[8]\), the actual exponent \(r>0\), and \(0<s\le\min(r,e)\), with \(e=v_\varpi(3)\). Put

\[
y=\frac z{\varpi^s},\qquad
\mathsf F_j=L_{-2}^{[j]}.
\tag{13}
\]

There is a useful original membership fact. Since eight is a unit, \(A_8\subseteq I\), and in particular \(z\in I\). Hence

\[
y\in\left(\frac13I\right)\cap\mathcal W\subseteq U\cap\mathcal W.
\tag{14}
\]

Here (14) means \(y=(3/\varpi^s)(z/3)\), whose coefficient is integral. Coordinate stability gives the same original \(U\)-membership to every divided descendant used in the witness. Its coordinate correction terms lie in \(A\). Thus all three states of (5) themselves belong to \(U\cap\mathcal W\), although their \(A+C\)-membership has only been established after projection.

Also \(A_8\subseteq I\subseteq C\), so

\[
\overline{\mathcal K}[8]=\pi C_8.
\]

Choose an actual \(c\in C_8\) with \(\pi c=y\), and define

\[
\boxed{
\delta=c-y\in U_Z,
\qquad
\varpi^s\delta=\varpi^s c-z\in C\cap Z.
}
\tag{15}
\]

This is one actual complementary vector, with a specified conductor. No integral orthogonal projection has been used.

Write the witness's coordinate corrections as \(b_v,b_w,b_k\in\mathcal B\), so that

\[
v=(\mathsf F_6+\mathsf F_3)y-b_v,
\qquad w=\mathsf F_4y-b_w,
\qquad k=-\mathsf F_6y-b_k.
\tag{16}
\]

Actual relation-lattice lifts of (5) are

\[
\begin{aligned}
r_v&=(\mathsf F_6+\mathsf F_3)c-b_v,\\
r_w&=\mathsf F_4c-b_w,\\
r_k&=-\mathsf F_6c-b_k-\mathcal E(v)\mathbf1.
\end{aligned}
\tag{17}
\]

Each belongs to \(A+C\): the divided operations preserve \(C\), the coordinate corrections belong to \(A\), and the displayed scalar is integral. Equations (15)–(17) give the exact difference

\[
\boxed{
(r_v,r_w,r_k)-\mathbf y
=\boldsymbol\Delta(\delta)
:=\bigl((\mathsf F_6+\mathsf F_3)\delta,
\mathsf F_4\delta,-\mathsf F_6\delta\bigr).
}
\tag{18}
\]

All coordinate corrections and the third vacuum value cancel in this comparison. The three complementary outputs are not independent unknown vectors.

Let \(Y=U_Z/\mathcal R_Z\). The class of \(\delta\) and its entire coordinate-generated submodule are annihilated by \(\varpi^s\). More specifically,

\[
\boxed{\varpi^s\boldsymbol\Delta(\delta)
\in(C\cap Z)^3\subseteq\mathcal R_Z^3.}
\tag{19}
\]

The generator \([\delta]\in Y\) has weight eight and is killed by every strictly lowering positive-coordinate coefficient. Indeed such a coefficient sends \(c\) into \(C\) and sends \(y\) into a projected grade below eight. In those grades the projected lattice equals the coordinate lattice, so the latter output lies in \(A\). Their difference is in \(\mathcal R_Z\). This identifies the complementary vector (18) inside one specified cyclic divided-coordinate module; it does not assert that this module is zero or free.

## What the conductor does and does not prove

Suppose a solution of (8) has all six inputs and its translation-filler inputs literally in \(U\cap\mathcal W\). Use these same original states as lifts and use (17) for the relation fillers. Then (11) is explicitly

\[
\boxed{
\mathfrak o(\bar c)
=[-\boldsymbol\Delta(\delta)]
\in\operatorname{coker}\mathfrak F_Z.
}
\tag{20}
\]

Equation (19) proves \(\varpi^s\mathfrak o(\bar c)=0\). If the actual preimages are known only in \(\pi U\), their original lifts can contribute additional complementary input terms to (11); those terms are not silently set to zero. In that case (18) still computes the exact relation-filler contribution.

The exponent in (19) is an upper bound, not a proof of nonvanishing. It is nevertheless quantitatively relevant: the known source (9) has exact annihilator \(\varpi^sS\). Multiplying a certificate by \(\varpi^s\) to clear the displayed complementary class also makes its source zero. A source-preserving original lift therefore needs actual vanishing of (20), a smaller proven conductor, or a complementary correction with the literal outputs in (10).

The companion [complement lattice theorem](complement-lattice-projector.md) gives finite actual pairing tests for the state representatives in (18), together with a normalized-Gram projection construction. Its generic weight-eight denominator has valuation at least \(s\), so that clearing construction also loses the source. Those state tests must be applied with any proposed translation corrections retained; they do not separately detect the translation-quotient class in (20).

The finite integral preimage problem (8) and the complementary problem (11) are separate. The explicit conductor (15)–(20) supplies information on the latter for this witness, including a coherent three-component formula and its actual cyclic module. It does not complete either remaining lift, and it does not convert the projected failure of the character ansatz into an unrestricted original stress obstruction.
