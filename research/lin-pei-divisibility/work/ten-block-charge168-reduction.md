# Ten charge-sixteen blocks at charge 168

The full [entry](../ENTRY.md), fixed problem, actual module coordinates, the [seven-block proof](seven-block-charge120.md), and Markdown skill were read for this continuation. This note gives the precise paired correction at $(n,M,N)=(7,1,10)$ and proves the odd-dimensional summation formula it requires. The subsequent [symmetric certificate](ten-block-charge168-certificate.md) removes every correction whose support has dimension at least sixty. The remaining support and conditional theorem below isolate the still-open dimension-fifty-nine case; the full Lin–Pei target for this presentation is not yet established.

## Critical reduction

Let $V$ be an actual holomorphic simple-current extension of $U_8\otimes U_{16}^{10}$, with maximal totally singular module space

\[
L\subset A_8\perp A_{16}^{10},\qquad \dim L=95.
\]

Use the actual local functions $B=B_{16}$, $S=S_{16}$, $v=Qh=h-16B$, and $E=P^\perp$ from the preceding proof. Write $C_{abc}$ for the critical ground counts, including all choices of positions, and let $p=10-a-b$. The exact [ground reduction](maximal-singular-parity.md) gives

\[
\begin{aligned}
\dim V_7\equiv{}&C_{460}+C_{540}+C_{620}+C_{700}\\
&+C_{371}+C_{451}+C_{531}+C_{611}\pmod4.
\end{aligned}
\tag{1}
\]

The four terms in each row have $p=0,1,2,3$, respectively. The [uniform-boundary estimates](uniform-boundary-mixed.md), used at $\sigma=\lceil(7-10)/2\rceil=-1$, give valuation at least $p+k$ for an expanded term with $k\ge1$ copies of $J$ in $S\equiv J+v$, and at least $p$ for a fully weighted term with $p\ge1$ vacua after one $v$ is removed. Every feasible pattern has a $v$ available. Consequently the terms with $p\ge2$ vanish modulo four.

The [sole charge-eight trace](ground-trace-cancellation.md) gives three times the second row of (1) congruent to $2\dim V_7$. The [unrestricted mixed theorem](transverse-plane.md) makes that dimension even. Thus the entire second row is zero modulo four, without assuming that its separate counts are even, and

\[
\dim V_7\equiv C_{460}+C_{540}\pmod4.
\tag{2}
\]

The fully nonvacuum core in $C_{460}$ is

\[
F_0=\delta_8\sum_{|I|=6}\prod_{i\in I}B_i\prod_{j\notin I}v_j.
\]

It has zero sum modulo four on $L$. Here is the comparison argument, retaining the separate charge-eight sector needed for that conclusion. The [weighted quotient transfer](weighted-quotient-transfer.md) supplies $L_0=\overline S\oplus P^*$ with $\dim\overline S=75$ and $\dim P^*=20$. On $L_0$, every term containing $J$ has a free four-element local $P_i^*$ fiber after one $J$ is removed. A weighted pattern with $p\ge1$ vacua has support dimension at least

\[
75-14p-10(1-c),
\]

which is $2p$ larger than the generic estimate. Removing one $v$ then gives valuation at least $2p\ge2$. These statements apply separately at $c=0$ and $c=1$. The full weighted core on $L_0$ is therefore congruent to $\dim V(L_0)_7$, which is divisible by twelve because $L_0$ has a transverse plane. Its $c=1$ part is congruent to the actual charge-eight ground sector, which vanishes modulo four by the same trace identity. Subtracting kills the $c=0$ core on $L_0$. Since that core is supported on $P^\perp$ and invariant under $P$, exact quotient transfer kills its sum on $L$ as well.

For each fixed charge-sixteen coordinate $f$, order the other nine coordinates as $1,\ldots,9$ and put

\[
T_f=\sum_{x\in L}\delta_8(x)
\sum_{|I|=3}\prod_{i\in I}v_i(x)\prod_{j\notin I}B_j(x),
\]

\[
W_f=\sum_{x\in L}\delta_8(x)\delta_f(x)
\sum_{|I|=4}\prod_{i\in I}B_i(x)\prod_{j\notin I}v_j(x).
\tag{3}
\]

There is no factor at $f$ in $T_f$. In $C_{460}$, only the one-$J$ correction survives beyond the core; in $C_{540}$, only the term with no $J$ survives. Therefore

\[
\boxed{\dim V_7\equiv\sum_{f=1}^{10}(T_f+W_f)\pmod4.}
\tag{4}
\]

## Common numerator

For fixed $f$, use the actual linear support

\[
K=\{x\in L:x_f=0,\ x_i\in E_i\ (i\ne f)\},
\qquad r=\dim K\ge95-18-18=59.
\tag{5}
\]

For a four-element subset $I\subset\{1,\ldots,9\}$, let $o(I)$ be its least omitted index. Define

\[
A_T=\sum_{|I|=3}\prod_{i\in I}(2v_i)\prod_{j\notin I}(2h_j),
\]

\[
A_W=(32\delta_8)\sum_{|I|=4}\prod_{i\in I}(32B_i)
\prod_{j\notin I\cup\{o(I)\}}(2v_j).
\tag{6}
\]

Poisson summation gives the exact equality

\[
T_f=-2^{-29}\sum_K A_T.
\tag{7}
\]

Indeed, the free coordinate, charge-eight vacuum, and six $B$ factors supply $512/(32\cdot16^6)=2^{-20}$. The three transformed $v$ factors supply a minus sign, and normalizing the remaining nine factors contributes $2^{-9}$.

On the support of a term in $W_f$, total singularity permits $v_{o(I)}$ to be replaced by $-1$ modulo four while retaining its $E$ condition. The four $B$ charges have even total charge; if any remaining $v$ is nonsingular, both expressions already vanish modulo four. The normalization is $2^{5+4\cdot5+4}=2^{29}$, so

\[
W_f\equiv-2^{-29}\sum_K A_W\pmod4.
\tag{8}
\]

Both $A_T$ and $A_W$ belong to the integral Boolean filtration $\mathcal F$, whose degree-$d$ coefficients are divisible by $2^{\lceil d/2\rceil}$. The common numerator is

\[
A=A_T+A_W,
\qquad T_f+W_f\equiv-2^{-29}\sum_K A\pmod4.
\tag{9}
\]

The sums and quotients in (7)–(9) are integers. Filtration gives at least $2^{\lceil r/2\rceil}$ in the numerator. Thus $r\ge61$ already settles the fixed-$f$ correction. Both $r=59$ and $r=60$ require further work; there is no parity restriction on $r$ in this reduction.

## Universal summation formula

Write an arbitrary $A\in\mathcal F$ on $\mathbb F_2^r$ uniquely as

\[
A(x)=\sum_{I\subseteq\{1,\ldots,r\}}
2^{\lceil|I|/2\rceil}a_Ix_I,
\qquad a_I\in\mathbb Z.
\]

Since $x_I$ sums to $2^{r-|I|}$, one has the exact identity

\[
\boxed{
2^{-\lceil r/2\rceil}\sum_x A(x)
=\sum_I 2^{\lfloor r/2\rfloor-\lfloor|I|/2\rfloor}a_I.}
\tag{10}
\]

In particular,

\[
\begin{array}{c|c|c}
r&\text{normalized sum modulo two}&\text{additional term modulo four}\\ \hline
59&a_{[59]}+\displaystyle\sum_{|I|=58}a_I
&2\displaystyle\sum_{|I|\in\{56,57\}}a_I\\
60&a_{[60]}&2\displaystyle\sum_{|I|\in\{58,59\}}a_I
\end{array}
\tag{11}
\]

In the last column, the middle-column expression is retained with its integer $a_I$ values modulo four; the listed term is then added. Formula (11) requires no assumption on $A$ beyond membership in $\mathcal F$.

For (9), the extra factor needed is precisely the vanishing modulo two of the middle column. At dimension 59 the degree-58 and degree-59 coefficients both matter. The even-dimensional top-form argument used at dimension 38 cannot omit the latter contribution.

## Algebra for the odd coefficient

There is an exact algebra that retains the required data. Let

\[
\mathscr R_r=\mathbb F_2[t,X_1,\ldots,X_r]
/(t^2,\ X_i^2-tX_i\ (1\le i\le r)).
\tag{12}
\]

The monomials $t^\epsilon X_I$, $\epsilon\in\{0,1\}$, form a basis. Give $t$ and every $X_i$ odd parity, and let $\mathscr R_r^{\mathrm{even}}$ be the even-parity subalgebra. Define

\[
\widehat A=
\sum_{|I|\text{ even}}(a_I\bmod2)X_I
+t\sum_{|I|\text{ odd}}(a_I\bmod2)X_I
=\lambda(A)+t\mu(A).
\tag{13}
\]

This is an algebra isomorphism

\[
\mathcal F/2\mathcal F\cong\mathscr R_r^{\mathrm{even}}.
\tag{14}
\]

In fact it is the reduction of an exact integral model. Put

\[
\mathscr R_{r,\mathbb Z}=\mathbb Z[t,X_1,\ldots,X_r]
/(t^2-2,\ X_i^2-tX_i),\qquad
\widetilde A=\sum_I a_I t^{|I|\bmod2}X_I.
\]

Then

\[
\boxed{\mathcal F\cong\mathscr R_{r,\mathbb Z}^{\mathrm{even}},
\qquad A\longmapsto\widetilde A.}
\tag{14a}
\]

The quotient is free over $\mathbb Z$ with basis $t^\epsilon X_I$, $\epsilon=0,1$. In a product, each overlapping variable supplies one extra $t$, and $t^2=2$ gives exactly the coefficient gained by normalizing the Boolean union monomial. Thus the map preserves products integrally. Reducing (14a) modulo two gives (14), while reduction modulo four supplies an equally canonical model of $\mathcal F/4\mathcal F$.

To prove multiplication, use the basis $2^{\lceil|I|/2\rceil}x_I$ of $\mathcal F$. Two even-degree factors retain their minimal coefficient if their supports are disjoint or overlap in exactly one coordinate; the latter product has odd degree. Two odd-degree factors always gain an extra factor two. An even and an odd factor retain their minimal coefficient only when their supports are disjoint. These are exactly the relations $X_i^2=tX_i$ and $t^2=0$. The displayed bases then prove bijectivity.

Equivalently, in ordinary exterior notation the odd part of a product is

\[
\mu(AB)=\lambda(A)\mu(B)+\mu(A)\lambda(B)
+\sum_jX_j\bigl(\partial_j\lambda(A)\bigr)
\bigl(\partial_j\lambda(B)\bigr).
\tag{15}
\]

The last term records exactly one repeated variable between even leading monomials. It cannot be dropped.

The algebra also records binary-linear pullback. If a source coordinate is the parity $z_a=\bigoplus_{j\in S_a}x_j$, its induced substitution is

\[
\boxed{
X_a\longmapsto
\sum_{j\in S_a}X_j
+t\sum_{\substack{j<k\\j,k\in S_a}}X_jX_k,
\qquad t\longmapsto t.}
\tag{16}
\]

Indeed the integer parity polynomial is $\sum x_j-2\sum x_jx_k+4\sum x_jx_kx_\ell-\cdots$. The linear terms, their single overlaps, and one quadratic parity term are precisely the contributions that can retain minimal valuation at an even or odd degree; all other terms gain a further factor two. This gives (16) and proves compatibility with (13). The map respects $X_a^2=tX_a$ and composition of linear maps. Modulo $t$, it reduces to the usual exterior pullback of the even symbol.

The integral version of (16) is the finite exact polynomial

\[
X_a\longmapsto\sum_{s\ge1}(-t)^{s-1}e_s(X_j:j\in S_a),\qquad t\longmapsto t.
\tag{16a}
\]

Conceptually $X_j=tx_j$ and $t^2=2$, so (16a) is the integer parity polynomial multiplied by $t$. For two support sets its image $P$ satisfies $P(S\mathbin\triangle T)=P(S)+P(T)-tP(S)P(T)$ and $P(S)^2=tP(S)$, proving the composition rule. Modulo four, it becomes $e_1-te_2+2e_3-2te_4$; all higher terms vanish.

In this notation the needed functional is

\[
\begin{aligned}
r=59:\quad&[tX_1\cdots X_{59}]\,
\widehat A\left(1+t\sum_{j=1}^{59}X_j\right),\\
r=60:\quad&[X_1\cdots X_{60}]\,\widehat A.
\end{aligned}
\tag{17}
\]

The first expression is invariant under an invertible change of basis because it is the normalized sum in (10). It is not an ordinary top exterior form natural under arbitrary rank-dropping pullback.

There is also an exact integral coefficient formula. Put $\Omega=\prod_{j=1}^r(1-tX_j)$ in $\mathscr R_{r,\mathbb Z}$. Then

\[
\boxed{
2^{-\lceil r/2\rceil}\sum_xA(x)=
\begin{cases}
[X_1\cdots X_r](\widetilde A\Omega),&r\text{ even},\\
-[tX_1\cdots X_r](\widetilde A\Omega),&r\text{ odd}.
\end{cases}}
\tag{17a}
\]

For a normalized basis element $t^{|I|\bmod2}X_I$, each coordinate in $I$ contributes $X_j(1-tX_j)=-X_j$, and each missing coordinate contributes $-tX_j$ to the requested top coefficient. The resulting power is exactly the coefficient in (10), with the displayed odd-dimensional sign. Modulo two, (17a) is (17); modulo four one may use $\Omega=1-te_1+2e_2-2te_3$. This retains both digits of the normalized sum in (11).

## Actual local symbol

Let $e_d$ denote the elementary squarefree polynomial of degree $d$ in the actual local residual coordinates. On a charge-sixteen block there are fourteen such coordinates, with quadratic function $q_R=e_1+e_2$. The complete local finite differences give

\[
\begin{aligned}
\widehat{2h}&=e_2+e_4+te_1,\\
\widehat{32B}&=e_{10}+e_{12}+te_9,\\
\widehat{2v}&=e_2+e_4+e_{10}+e_{12}+t(e_1+e_9).
\end{aligned}
\tag{18}
\]

On the ten-dimensional charge-eight module space,

\[
\widehat{32\delta_8}=e_{10}+te_9.
\tag{19}
\]

Thus (6), (16), and (18)–(19) give an explicit polynomial for $\widehat A$ in terms of the actual coordinate maps from $K$ into its nine residual spaces and the charge-eight space. Equations (17) are the precise remaining finite identities.

The odd part is not determined just by the local quadratic function. For example, in the actual fourteen-dimensional residual space let $a$ have its first five coordinates one, so $q_R(a)=1$, and use the orthogonal transvection

\[
\tau_a(z)=z+b_R(z,a)a.
\]

It preserves $q_R$. Nevertheless, the degree-five coefficient on coordinate set $\{1,2,6,7,8\}$ of $2h(\tau_a z)-2h(z)$ is $56$. Its normalization by $2^3$ is odd, so the odd symbol changes. This is a statement about the finite quadratic module and its weighted functions, not an assertion that $\tau_a$ lifts to a VOA automorphism. It rules out treating (18) as a function only of a polar rank bound or even of the full quadratic function. It does not rule out cancellation in the paired expression (6).

## Even boundary form

At $r=60$, the remaining coefficient can still be written using only alternating forms. Let $q_i$ be the nine residual polar two-forms on $K$, and put

\[
x_i=\gamma_1(q_i),\qquad y_i=\gamma_2(q_i),\qquad z_i=\gamma_4(q_i),\qquad
\Gamma_5=\gamma_5(q_1+\cdots+q_9).
\]

Each $q_i$ has rank at most fourteen, and their sum is the charge-eight form of rank at most ten. Locally $H_i=x_i+y_i$, $B_i^*=z_iH_i$, and $V_i=(1+z_i)H_i$. Therefore the weight-30 form whose top coefficient occurs in (17) is

\[
\boxed{
\left(\prod_{i=1}^9y_i\right)e_3(z_1,\ldots,z_9)
+\Gamma_5
\sum_{|I|=4}\left(\prod_{i\in I}z_i\right)
\sum_{j\ne o(I)}y_j
\prod_{k\notin\{o(I),j\}}x_k.}
\tag{20}
\]

For the first term, $\sum_{|I|=3}\prod_{i\in I}(1+z_i)=e_2(z)+e_3(z)$ in characteristic two, and only $e_3(z)\prod y_i$ reaches weight 30. For the second, the four $B_i^*$ and four remaining $V_i$ have minimal weight 24 before the factor $\Gamma_5$. To reach weight 30, exactly one of their eight factors $x_i+y_i$ supplies $y_i$, and no additional $z_i$ can occur. This proves (20), without an ideal-membership claim for it.

There is a useful symmetric version. Each summand of $W_f$ has five $v$ factors, and removing any one of them gives the same residue modulo four. Since $5\equiv1\pmod4$, one may sum all five omitted-index choices in (6), rather than selecting $o(I)$. This remains a universal congruence for the actual weighted correction. The resulting version of (20) replaces its second sum by

\[
\Gamma_5\sum_{|I|=4}\sum_{o\notin I}
\left(\prod_{i\in I}z_i\right)
\sum_{j\ne o}y_j\prod_{k\notin\{o,j\}}x_k.
\tag{21}
\]

The complete polar target is now symmetric in the nine residual forms. Before multiplication by $\Gamma_5$, (21) consists of the two monomial orbits with local divided-power exponents

\[
(0,1,1,1,1,5,5,5,6),\qquad
(0,1,1,1,2,5,5,5,5),
\]

each of size 2,520. Its first term remains the 84-element orbit $(2,2,2,2,2,2,6,6,6)$. This symmetrization is available because the number of removable factors is five; it does not justify summing an even number of choices in the earlier six-form case.

The [explicit sixteen-orbit certificate](ten-block-charge168-certificate.md) proves that this symmetric weight-thirty target belongs to the ideal $(\Gamma_6,\Gamma_8,\Gamma_{16})$. Those generators vanish because the sum of the nine residual forms has rank at most ten. It follows that every correction with $r=60$ vanishes modulo four. Together with the filtration result at $r\ge61$, only $r=59$ remains.

## Remaining support

The dimension bound (5) has an exact geometric form. In the ambient actual module space let

\[
\mathcal D_f=A_{16,f}\oplus\bigoplus_{i\ne f}P_i,
\qquad \dim\mathcal D_f=18+9\cdot2=36.
\]

The space imposing the support conditions in (5) is $\mathcal D_f^\perp$. Since $L=L^\perp$, the pairing map from $L$ to $\mathcal D_f^*$ has rank $36-\dim(L\cap\mathcal D_f)$. Hence

\[
\boxed{\dim K_f=59+\dim(L\cap\mathcal D_f).}
\tag{22}
\]

In particular the remaining minimal support $r=59$ forces $L\cap\mathcal D_f=0$. Its intersection with the radical $\bigoplus_{i\ne f}P_i$ is therefore also zero. A translation fiber from that radical cannot supply another factor two in this minimal case.

Equations (4), (22), and the even-boundary certificate give the conditional theorem

\[
\boxed{
L\cap\mathcal D_f\ne0\text{ for every }f
\quad\Longrightarrow\quad12\mid\dim V_7.}
\tag{23}
\]

Indeed every fixed-$f$ correction then has support dimension at least sixty and is divisible by four. The framed factor three supplies the remaining divisor. Put $P_{\rm tot}=\bigoplus_{i=1}^{10}P_i$. Since $P_{\rm tot}\subset\mathcal D_f$ for every $f$, a particularly simple sufficient condition is

\[
\boxed{L\cap P_{\rm tot}\ne0\quad\Longrightarrow\quad12\mid\dim V_7.}
\tag{24}
\]

For a general extension, (4) may now be restricted to those $f$ with $L\cap\mathcal D_f=0$. If $\Phi_f\in\mathbb F_2$ denotes the odd functional in the first line of (17), the corresponding correction is $T_f+W_f\equiv2\Phi_f\pmod4$, with the actual local symbols and pullback maps retained. Thus that correction vanishes modulo four exactly when $\Phi_f=0$. Neither (23) nor (24) asserts that these intersections must be nonzero for every extension.

## Check and limitation

The [companion program](ten_block_charge168_reduction_check.py) checks every pattern and normalization above, the universal summation formula and integral trace kernel on 254 filtration basis elements, all 1,024 basis products in five variables, 384 integral and reduced XOR pullbacks, all local finite differences, the explicit transvection coefficient, the extraction of (20), and the five-choice symmetrization. These checks support exact proofs (10), (14a), (16a), and (17a); they do not sample or construct a counterexample to the VOA divisibility statement. Run

```sh
uv run research/lin-pei-divisibility/work/ten_block_charge168_reduction_check.py
```

The [certificate replay](ten_block_charge168_certificate_check.py) separately checks all 464 weight-thirty output orbits against the saved sixteen-orbit identity. Its three checks pass. The unresolved task is now only to prove that the dimension-fifty-nine functional in (17), or its sum over the choices of $f$ surviving (22), vanishes for every actual extension. It requires the additional coordinate data in (18).

The `u16_pair_review` agent independently derived the odd-sum formula, the full integral algebra and trace kernel, then read the complete saved reduction and ran all five checks successfully. The research lead also independently passed the complete reduction, integral model, and checker. The `reed_muller_review` agent and research lead passed the later certificate pointer, exact support dimension, and conditional coverage in (22)–(24). The review clarified the table's reference to its middle column and the factor two converting the remaining odd functional to its correction modulo four. The unresolved dimension-fifty-nine case is retained.
