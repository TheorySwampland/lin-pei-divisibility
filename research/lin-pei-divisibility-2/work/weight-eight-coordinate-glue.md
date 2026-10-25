# Weight-eight coordinate glue

Author derivation, 2026-10-25, continuing from commit 2e9d65c. The [entry](../ENTRY.md) and current next step were read in full. The actual coordinate-generated Virasoro algebra has exactly the displayed divided PBW lattice in weight eight, also on the resonant branch. Consequently the previously forced enlargement is genuine glue beyond the coordinate algebra. Its single direction has a unit Zhu evaluation at highest weight one. That evaluation excludes a nonzero-source secondary-kernel witness whenever its first two states are supported through weight eight, independently of the last compensator and of the actual glue exponent.

The accepted inputs are the [low-grade actual lattice theorem](low-grade-vacuum-lattice.md), [negative orbit closure](negative-coordinate-c2-character.md), [full nodal character criterion](full-nodal-character-lift.md), and [coordinate-pair cancellation](nodal-homogeneous-saturation.md#the-coordinate-pair). This is a new coordinate and state calculation, not an independent review or a scan of VOA families.

## The vacuum orbit is already the coordinate algebra

Retain the coefficient DVR \(S\) above three, its fraction field \(F\), and the actual coordinate representation at

\[
c=24n,\qquad \kappa=12n,\qquad 3\nmid n.
\tag{1}
\]

Let \(\mathcal W=L(c,0)\) be the rational vacuum Virasoro summand. Define

\[
N_{\mathrm{vac}}
=\operatorname{span}_S\{D\mathbf1:D\in\operatorname{Dist}(G_-)\}
\subseteq\mathcal W.
\tag{2}
\]

This uses the ambient actual coordinate representation. It does not regard \(S\mathbf1\) as a conformal subalgebra with central charge \(c\).

The [integral negative-distribution construction](../../lin-pei-divisibility/msg/construction-negative-coordinate-distribution-gate-2026-10-07.md) provides, in finite universal nilpotent parameter rings, integral Gauss factorization with its retained central scalar:

\[
U(p_+)U(g_-)=\mu\,U(g_-')U(p_+'),
\qquad \mu\in R^\times.
\tag{3}
\]

Positive coordinate operators fix the vacuum. Acting on \(\mathbf1\) and extracting parameter coefficients in (3) proves positive-coordinate stability of \(N_{\mathrm{vac}}\). Negative stability follows from the split negative-group law, and includes divided translations. The integral central scalar in (3) is needed; it is the one already supplied at charge \(24n\).

For \(a\in N_{\mathrm{vac}}\), actual coordinate covariance and the creation identity give

\[
Y(a,z)U(g)\mathbf1
=U(g)Y(A_g(z)a,f_g(z))\mathbf1
=U(g)\sum_{r\ge0}f_g(z)^rT^{[r]}A_g(z)a.
\tag{4}
\]

Every extracted state coefficient on the right lies in \(N_{\mathrm{vac}}\). The finite nilpotent Laurent bound in the orbit-closure theorem makes each fixed Laurent and parameter coefficient a finite sum. Therefore \(N_{\mathrm{vac}}\) is mode closed.

The actual coordinate-generated Virasoro algebra \(\mathcal B_c\) contains (2), while (2) contains \(\omega\) and is preserved by all the operations used to generate \(\mathcal B_c\). Hence

\[
\boxed{\mathcal B_c=N_{\mathrm{vac}}.}
\tag{5}
\]

This observation excludes contributions to weight eight from an additional mode hull or from positive operations applied to arbitrarily high coordinate states.

## An integral coordinate chart through weight eight

Give the negative coordinate coefficient of \(z^{1-m}\) weight \(m\). Through total coordinate weight eight, use the ordered flow chart

\[
f_m(s;z)=z(1+msz^{-m})^{1/m},
\qquad 2\le m\le8,
\tag{6}
\]

together with translation. Choose the order of factors so that the translation operator is rightmost and the remaining operators have descending negative-mode PBW order. Reversing the coordinate-composition convention only reverses the chosen factor order.

Every coefficient needed in this truncated chart belongs to \(\mathbb Z_{(3)}\). For \(m=2\), the relevant expansion is

\[
f_2(s;z)=z+sz^{-1}-\frac{s^2}{2}z^{-3}
+\frac{s^3}{2}z^{-5}-\frac{5s^4}{8}z^{-7}
\pmod{\text{coordinate weight}>8}.
\tag{7}
\]

For \(m\ge3\), only powers at most two can contribute; their coefficients are \(1\) and \((1-m)/2\). The first problematic third power of the \(m=3\) flow has weight nine and is not used.

The map from the flow parameters to ordinary coordinate coefficients is weighted triangular with diagonal coefficient one. Recursively solving for each next parameter therefore gives an integral inverse through weight eight. No division by three occurs in this coordinate change. Higher-coordinate terms cannot contribute to an output of weight eight.

In the characteristic-zero representation, each flow acts by \(\exp(\pm sL_{-m})\). The signs and composition convention do not change the coefficient lattice. Translation fixes the vacuum on the right. Consequently the weight-eight vacuum coefficient lattice is spanned by the ordered divided PBW words

\[
\prod_{m=2}^{8}\frac{L_{-m}^{r_m}}{r_m!}\mathbf1,
\qquad \sum_m mr_m=8.
\tag{8}
\]

The only factorial in (8) divisible by three is \(4!\), from four copies of \(L_{-2}\). Since two is a unit in \(S\), equations (5)–(8) prove

\[
\boxed{
(\mathcal B_c)_8=\Lambda_8
=O_8+S\,w_4,\qquad
w_4=\frac{L_{-2}^4\mathbf1}{24},
}
\tag{9}
\]

where \(O_8\) is the ordinary vacuum PBW lattice. The proof is independent of the residue of \(n\), and remains valid over ramified coefficient DVRs.

## The actual enlargement

Retain

\[
\mathcal K=(\pi(A+C))_{>0},
\qquad C=L\cap3U,
\qquad L=L^\#,
\]

from the actual conformal-line setup. The preceding low-grade theorem gives

\[
\Lambda_8=\Lambda_8^0\perp Sz,\qquad
B(z,z)=\kappa(40n+1)u_8,\qquad u_8\in S^\times,
\tag{10}
\]

where \(\Lambda_8^0\) is the span of the first six ordinary PBW rows and \(z\) is obtained by orthogonalizing \(w_4\) against those rows. It also gives

\[
\mathcal K_8=\Lambda_8^0\perp\varpi^{-r}Sz,
\]
\[
\boxed{
\max\left\{0,\left\lceil\frac{t-e}{2}\right\rceil\right\}
\le r\le t,\qquad
t=v_\varpi(40n+1),\quad e=v_\varpi(3).
}
\tag{11}
\]

Combining this actual result with (9) identifies the quotient exactly:

\[
\boxed{\mathcal K_8/(\mathcal B_c)_8\simeq S/\varpi^rS.}
\tag{12}
\]

In particular it is nonzero when \(n\equiv2\pmod9\). The unknown exponent \(r\) records actual target-lattice information; the coordinate algebra does not absorb the forced direction.

## The state generator

Here is an explicit uniform generator for (10). Put

\[
R=4200\kappa^2+6610\kappa-251\in S^\times.
\tag{13}
\]

With a vacuum vector understood after every mode word,

\[
\begin{aligned}
8Rz={}&8R w_4
-2(2520\kappa^2+4630\kappa-543)L_{-8}\mathbf1\\
&-8(600\kappa^2+1138\kappa+67)L_{-6}L_{-2}\mathbf1\\
&-4(252\kappa-487)L_{-5}L_{-3}\mathbf1\\
&+9(168\kappa^2+530\kappa-167)L_{-4}^2\mathbf1\\
&-2(2520\kappa^2+6942\kappa-557)L_{-4}L_{-2}^2\mathbf1\\
&+4(930\kappa-127)L_{-3}^2L_{-2}\mathbf1.
\end{aligned}
\tag{14}
\]

All denominators implicit in this formula are units in \(S\), apart from the already actual state \(w_4\). Pairing (14) with each of the six ordinary rows gives zero.

The same orthogonality also proves

\[
\boxed{L_1z=0,\qquad L_jz=0\quad(j\ge3).}
\tag{15}
\]

Indeed, the adjoints of these operators send every relevant lower-weight vacuum state into the span of the first six rows. For \(L_1\), translation cannot create the pure \(L_{-2}^4\) monomial. Nondegeneracy of the rational vacuum form then proves (15).

In particular, the physical bottom trace and vacuum return both vanish:

\[
\boxed{\mathcal E(z)=0,\qquad r(z)=0.}
\tag{16}
\]

The symbol \(r(z)\) in (16) is the vacuum-return functional of the bottom-trace note, distinct from the integer glue exponent in (11).

## Universal trace polynomial

Use the normalized maps \(P,D,G\) of the full nodal character theorem. Define

\[
\begin{aligned}
A&=5040\kappa^2-996\kappa+918,\\
B&=2424\kappa^2-1402\kappa-829,\\
C&=432\kappa^2+156\kappa-6,\\
J&=4200\kappa^3+146050\kappa^2+98673\kappa+8126,\\
K&=840\kappa^3+98498\kappa^2-42689\kappa-14893.
\end{aligned}
\tag{17}
\]

These scalar polynomial symbols are local to this display and the next formula. Direct mode calculation gives

\[
\boxed{
\begin{aligned}
P_z(x)&=\frac{x(Rx^3+Ax^2+Bx+C)}{24R},\\
D_z(x)&=\frac{7x(Rx^2+Ax+B)}{6R},\\
G_z(x)&=\frac{x(7Rx^2+Jx+K)}{2R}.
\end{aligned}}
\tag{18}
\]

One derivation uses \(L_1z=0\) to get \(T_1(z)(x)=(1+28/x)P_z(x)\). For the second trace, put \(p=P_z\), \(p_2=P_{L_2z}\), \(p_{22}=P_{L_2^2z}\). The Verma level-two Gram matrix and its return matrix are

\[
H_x=\begin{pmatrix}
4x+\kappa&6x\\
6x&4x(2x+1)
\end{pmatrix},
\]
\[
N_x=\begin{pmatrix}
(4x+\kappa+224)p+26p_2+p_{22}&(6x+1008)p+42p_2\\
(6x+1008)p+42p_2&(8x^2+452x+3248)p
\end{pmatrix}.
\tag{19}
\]

These follow by commuting \(L_1,L_2\) past the zero mode, using (15). Thus \(T_2(z)=\operatorname{Tr}(H_x^{-1}N_x)\); its apparent highest-weight denominators cancel. Subtracting \(T_1+P\) and its constant term gives \(G\) in (18). These are polynomial identities, including singular specializations of \(x\).

The evaluations relevant to the actual glue are especially simple:

\[
\boxed{
P_z(1)=\frac{7(72\kappa^2+26\kappa-1)}R\in S^\times,
\qquad D_z(1)=27P_z(1),
}
\tag{20}
\]
\[
P_z(2)=\frac{82\kappa(60\kappa+47)}R,
\qquad v_\varpi(P_z(2))=e.
\tag{21}
\]

Also \(G_z\in S[x]\). Thus the actual source-zero glue vector is detected by its highest-weight-one value even when its other evaluations have positive valuation.

## The low-weight secondary source vanishes

Both \(P_a(1)\) and \(D_a(1)\) belong to \(S\) for every

\[
a\in(\mathcal B_c)_{>0,\le8}.
\tag{22}
\]

To see this directly, the low-grade lattice theorem and (9) say that this module is spanned by ordinary PBW states, the divided cubic \(w_3\), and the divided quartic \(w_4\). Ordinary PBW states have \(P_a\in S[x]\). For a homogeneous such state of weight \(b\), the exact first-descendant formula is

\[
T_1(a)(x)
=P_a(x)+\frac{b-1}{2x}
\bigl(P_{L_1a}(x)+bP_a(x)\bigr).
\tag{23}
\]

Both numerator polynomials are divisible by \(x\), and \(L_1a\) is an integral PBW combination. Therefore \(T_1(a),D_a\in S[x]\). For \(w_m=L_{-2}^m\mathbf1/m!\), \(m=3,4\), the [divided-state trace formula](nodal-mahler-measure.md#the-descendant-map-preserves-this-order) gives

\[
P_{w_m}(1)\in S,\qquad
D_{w_m}(1)=2(m-1)P_{w_m}(1)\in S.
\tag{24}
\]

Now suppose

\[
v,w\in\mathcal K_{>0,\le8},\qquad
Pv=0,\qquad Pw=-Dv.
\tag{25}
\]

Every such \(v\) has a unique decomposition into a coordinate vector away from the weight-eight \(z\)-line and a coefficient \(\alpha z\), with \(\alpha\in\varpi^{-r}S\). Equation (20) and the integrality in (22) imply

\[
P_v(1)\in S\quad\Longrightarrow\quad \alpha\in S.
\]

Thus \(Pv=0\) forces \(v\in\mathcal B_c\). Then \(D_v(1)\in S\), so \(P_w(1)=-D_v(1)\in S\) forces \(w\in\mathcal B_c\) by the same argument.

The accepted coordinate-pair theorem now applies:

\[
\boxed{
v,w\in\mathcal K_{>0,\le8},\quad
Pv=0,\quad Pw=-Dv
\quad\Longrightarrow\quad
\mathcal E(v)\in3S.
}
\tag{26}
\]

In particular, every full secondary-kernel triple with these first two states has zero source. No bound on the last compensator is needed, and no hypothesis about \(Gv+Dw\) was used to prove (26). The conclusion holds for every actual exponent \(r\) allowed in (11), including all ramified cases.

Equivalently, evaluation \(P(\,\cdot\,)(1)\bmod S\) detects the entire first projected enlargement:

\[
\mathcal K_{\le8}/(\mathcal B_c)_{>0,\le8}
\hookrightarrow F/S.
\tag{27}
\]

Consequently the forced weight-eight coordinate glue alone does not produce a nonzero-source witness. The remaining problem concerns higher-weight independent directions or compensators, where this single evaluation need not remain injective.

## Coordinate transport of the glue state

There is a useful distinction between ordinary and divided positive transport. Put \(a=40n+1\), and take the actual generator \(z/\varpi^r\) in (11). Every integral word \(W\) in ordinary Virasoro modes, with positive-weight output, satisfies

\[
\boxed{
\mathcal E(Wz/\varpi^r)\in3(a/\varpi^r)S\subseteq3S.
}
\tag{28}
\]

Indeed, the physical trace pairs with \(q_b=(-1)^bL_{2-b}\omega\) and divides by \(\kappa\). Moving the adjoint word onto \(q_b\) gives an ordinary integral vacuum PBW combination in weight eight. The first six rows pair to zero with \(z\); the last ordinary PBW row is \(24w_4\), with pairing \(24B(z,z)\). Thus the trace is a multiple of \(24a u_8\), proving (28). The bound \(r\le t\) ensures \(a/\varpi^r\in S\).

Pure negative-coordinate transport has the stronger property

\[
\boxed{\mathcal E(Dz)=0\qquad(D\in\operatorname{Dist}(G_-)).}
\tag{29}
\]

For a state \(v\) of weight \(b>2\), invariance gives

\[
\begin{aligned}
\mathcal E(L_{-m}v)
&=(-1)^m\bigl((b+2m-2)\mathcal E(v)
+\delta_{m,2}\,r(v)\bigr),\\
r(L_{-m}v)&=(-1)^m(b+2m)r(v)
\qquad(m\ge1).
\end{aligned}
\tag{30}
\]

Starting from (16), every negative-mode word has both values zero. Every fixed negative-coordinate distribution is a finite rational combination of these words in its output grade, proving (29) without cancelling an integral denominator.

The full positive coordinate action retains an additional division. Its actual third divided \(L_2\)-operator obeys

\[
\boxed{
L_2^{[3]}z=4a u_8\omega,\qquad
L_2^{[3]}=\frac{L_2^3}{6}.
}
\tag{31}
\]

This follows directly by pairing \(L_2^3z\) with \(\omega\), or from the state polynomial calculation. For \(z/\varpi^r\), its trace is \(8(a/\varpi^r)u_8\), which need not lie in \(3S\) if \(t-r<e\). The resulting conformal state has nonzero Zhu polynomial, so (31) is not a secondary-kernel witness. It explains why (28)–(29) must not be promoted to a source-zero claim for the full positive divided-coordinate orbit.

The [symbolic certificate](weight-eight-coordinate-glue.py) verifies the truncated flow coefficients, the orthogonal state, its positive modes, the polynomial identities (18)–(21), and (31). The orbit closure, chart inversion, actual glue identification, and source cancellation are the arguments above.
