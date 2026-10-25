# Coordinate character and Frobenius tower

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. At every prescribed prime, including two and three, the actual coordinate-hull \(C_2\)-algebra is finite over the image of one divided-power algebra. Its only possible infinite special-fiber contribution is an explicit tower of integral coordinate states. This follows from the new [orbit-closure and character theorem](negative-coordinate-c2-character.md), together with an integral translation-commutator calculation in the completed negative coordinate group. No assertion of finite support for that tower is made.

The theorem concerns the full target VOA and its selected actual integral model. The annihilator of the divided-power algebra below is computed in the full target's \(C_2\)-quotient; it is not the \(C_2\)-ideal of an auxiliary Virasoro algebra. Generic \(C_2\)-cofiniteness supplies a useful torsion bound on the tower, but does not make its special-fiber classes vanish.

## The actual character

Let \(R\) be the supplied characteristic-zero DVR of residue characteristic \(p\), with uniformizer \(\pi\), fraction field \(K\), and residue field \(k\). Fix the model \(M=M_N\) of [rescaled strong-generator construction](rescaled-strong-generator.md), and its full coordinate hull \(H\). In particular, the nonconformal strong-generator classes of this selected \(M\) are integrally nilpotent. Write

\[
A_H=H/C_2(H),
\qquad A_M=M/C_2(M),
\qquad C_2(L)=\operatorname{span}_R\{a_{-j}b:j\ge2\}.
\tag{1}
\]

The orbit-closure theorem proves that \(H\) is already the span of all negative coordinate distribution coefficients on \(M\). Its character theorem proves, for every such distribution \(D\),

\[
D C_2(H)\subseteq C_2(H),
\qquad [Da]=[D\mathbf1]\,[a]
\quad(a\in H).
\tag{2}
\]

Thus the negative coordinate action on \(A_H\) is multiplication by its vacuum value. For a coordinate family \(g\), put \(\chi(g)=[U(g)\mathbf1]\). The canonical splitting over the negative group gives

\[
\chi(gh)=\chi(g)\chi(h).
\tag{3}
\]

We will use (3) on a completion. This is needed to make a fixed coefficient equal to one in a commutator; substituting a unit directly into a nilpotent test ring would be invalid.

## Extension to the weight completion

Set

\[
\widehat H=\prod_{d\ge0}H_d,
\qquad
\widehat A_H=\prod_{d\ge0}(A_H)_d.
\tag{4}
\]

Consider the full group of formal coordinates at infinity

\[
\mathcal G(R)=
\left\{g(z)=z+a_0+a_1z^{-1}+a_2z^{-2}+\cdots:
a_j\in R\right\}.
\tag{5}
\]

Substitution and inverse are integral formal operations. This is the inverse-coordinate form of the group of formal power series \(t+O(t^2)\) at the origin. Unlike a finite nilpotent test family, (5) allows arbitrary coefficients and an infinite Laurent tail.

Give \(a_j\) weight \(j+1\). A distribution coefficient of total parameter weight \(b\) raises conformal weight by exactly \(b\). Therefore its action from an input grade \(d\) to a fixed output grade \(d+b\) uses finitely many parameter monomials and finitely many coordinate jets. The accepted integral distribution action consequently defines a continuous action of (5) on \(\widehat H\): each output component is a finite sum of integral expressions. No convergence in the \(\pi\)-adic topology is being assumed.

The group law follows componentwise from the already established laws in nilpotent parameter rings. To determine an output of weight at most \(B\), it suffices to discard every parameter monomial of ordinary degree greater than \(B\); all parameter weights are positive. The same argument gives the action after adjoining arbitrary universal coefficient variables over \(R\).

By (2), the completed submodule \(\prod_d C_2(H)_d\) is preserved. Thus

\[
\chi:\mathcal G(R)\longrightarrow\widehat A_H^\times
\tag{6}
\]

is a continuous character, and remains so over universal coefficient rings. Its constant component is one. A coordinate that begins to differ from the identity in coordinate weight \(m\) has character congruent to one in conformal weights below \(m\).

Translations have trivial character. In fact

\[
U(z+b)\mathbf1=\mathbf1,
\qquad
\chi(z+b)=1
\quad(b\in R).
\tag{7}
\]

This holds for an arbitrary coefficient \(b\) in the completed action, as well as for nilpotent \(b\).

## Translation commutator and integral inversion

Write

\[
T_t(z)=z+t,
\qquad F_a(z)=z+a/z,
\qquad
C_t(a)=T_t\circ F_a\circ T_{-t}\circ F_a^{-1}.
\tag{8}
\]

The two coefficients \((a_0,a_1)\) in (5) add under substitution. Thus every \(C_t(a)\) has both coefficients zero. It is a curve through the identity, and its derivative in \(a\), computed by ordinary formal substitution, is

\[
\left.\frac{\partial C_t(a)(z)}{\partial a}\right|_{a=0}
=\frac1{z-t}-\frac1z
=\sum_{j\ge2}t^{j-1}z^{-j}.
\tag{9}
\]

This equality uses ordinary integral coefficients. In particular, it retains the higher powers of the translation parameter that an ordinary Lie-bracket calculation would miss at two.

Fix a finite jet retaining \(z^{-2},\ldots,z^{-J}\), where \(J\ge2\), and put \(d=J-1\). Adjoin \(d\) auxiliary translation parameters and localize:

\[
R'=R[t_1,\ldots,t_d,\Delta^{-1}],
\qquad
\Delta=\left(\prod_i t_i\right)
\prod_{i<j}(t_j-t_i).
\tag{10}
\]

This extension is faithfully flat. It is a localization of a polynomial algebra, hence flat. For every residue field of \(R\), the polynomial \(\Delta\) is nonzero in the corresponding polynomial ring, so the localized fiber is nonzero. Thus the map on spectra is surjective. This remains true when the residue field has fewer than \(d\) nonzero elements: the construction uses a coefficient algebra, not a requirement to choose all the parameters in that finite field.

Consider the product \(\prod_{i=1}^d C_{t_i}(b_i)\), and let \(\Phi(b_1,\ldots,b_d)\) be its vector of coefficients of \(z^{-2},\ldots,z^{-J}\). Every finite-jet coefficient is an integral polynomial in the \(b_i,t_i\), and \(\Phi(0)=0\). By (9), its Jacobian at zero is

\[
\left(t_i^{j-1}\right)_{2\le j\le J,\ 1\le i\le d},
\qquad
\det D\Phi(0)=\Delta
\tag{11}
\]

up to the fixed row/column orientation sign. It is a unit in \(R'\).

Consequently \(\Phi\) has an inverse as a formal map at zero over \(R'\). Here the integral inverse-function argument is elementary: solve the linear term using \(D\Phi(0)^{-1}\), then at each total degree solve for the next homogeneous term using that same inverse matrix. All remaining expressions use sums and products of already known coefficients. No factorial or prime is divided out. For inputs in any nilpotent ideal, this inverse is a finite expression.

It follows that every nilpotent finite-jet coordinate with \(a_0=a_1=0\), after this faithfully flat base change, is a product of the translation commutators (8), modulo the omitted higher coordinate terms. The auxiliary \(t_i\) need not be nilpotent; they are legitimate because the action was extended to the weight completion before this construction.

## Descent of the character identity

Every commutator in (8) has character one, by (3), or directly by (7). For a nilpotent coordinate \(g\) with \(a_0=a_1=0\), the finite-jet factorization therefore gives \(\chi(g)=1\) through every conformal weight at most \(J+1\) after extension to \(R'\). Coordinate coefficients omitted beyond \(z^{-J}\) have weights at least \(J+2\), so they cannot change this assertion.

One can take the original nilpotent coordinate coefficients to be independent variables in a finite polynomial quotient. Flat base change to \(R'\) is still faithful on that ring and on each module of graded coefficients. Equality after base change hence descends for every individual conformal-weight and distribution coefficient. Increasing \(J\), and then the nilpotence order, proves

\[
\boxed{
\chi(g)=1\quad\text{whenever }a_0(g)=a_1(g)=0,
}
\tag{12}
\]

as a universal identity on nilpotent coordinate families, in every residue characteristic.

Together with (7), this says that the actual coordinate character depends only on \(a_1\). It is a statement about the integral formal action and its distributions. It is not a claim about the abstract abelianization of the Nottingham group of points over a fixed finite field; the faithfully flat coefficient extension and the higher divided translations are essential to the proof.

## One actual divided-power algebra

Define integral states and their classes by

\[
q_m=(-1)^m[a^m]U(F_a)\mathbf1\in H_{2m},
\qquad \gamma_m=[q_m]\in A_H.
\tag{13}
\]

Thus \(q_0=\mathbf1\), \(q_1=\omega\), and

\[
q_2=\frac{L_{-2}^2\mathbf1-L_{-4}\mathbf1}{2}.
\tag{14}
\]

The integral state in (14) is a coordinate coefficient. Its displayed expression does not assert separate divisibility of its two summands at two.

The character factorization (12) gives

\[
\boxed{
\chi(g)=\sum_{m\ge0}(-a_1(g))^m\gamma_m.
}
\tag{15}
\]

Both \(F_a\circ F_b\) and \(F_{a+b}\) have residue coefficient \(a_1=a+b\). Thus (3) and (15) show that the series on the right is an additive-group character. Comparing coefficients of \(a^ib^j\) gives

\[
\gamma_i\gamma_j=\binom{i+j}{i}\gamma_{i+j}.
\tag{16}
\]

Let \(\Gamma_R(x)\) be the divided-power algebra with \(R\)-basis \(x^{[m]}\), multiplication as in (16), and \(\deg x^{[m]}=2m\). We have the actual graded algebra map

\[
\Gamma_R(x)\longrightarrow A_H,
\qquad x^{[m]}\longmapsto\gamma_m.
\tag{17}
\]

When two is invertible, the integral flow \(G_t(z)=\sqrt{z^2+2t}\) satisfies \(a_1(G_t)=t\) and \(U(G_t)=\exp(-tL_{-2})\). Equation (15) then identifies \(\gamma_m\) with the class of the actual state \(L_{-2}^m\mathbf1/m!\). At two, we retain the actual coordinate states (13); no integrality of these pure divided powers is asserted.

The orbit theorem says that \(A_H\) is spanned over the image of \(A_M\) by negative-coordinate vacuum coefficients. For the selected rescaled model, every nonconformal class satisfies \(y_i^{L_i}=0\) already over \(R\), and its conformal class is \(\gamma_1\). Combining these facts with (15) proves

\[
\boxed{
\Gamma_R(x)[y_1,\ldots,y_s]/(y_1^{L_1},\ldots,y_s^{L_s})
\twoheadrightarrow A_H.}
\tag{18}
\]

Thus \(A_H\) is generated by at most \(\prod_iL_i\) elements as a module over the actual image of \(\Gamma_R(x)\). This is a finite-generation statement for the full coordinate hull, not only for the old-model image.

## The exact special-fiber tower

Over a field of characteristic \(p\), the divided-power algebra has the presentation

\[
\Gamma_k(x)\cong
k[z_0,z_1,z_2,\ldots]/(z_0^p,z_1^p,z_2^p,\ldots),
\qquad z_r=x^{[p^r]}.
\tag{19}
\]

Indeed the coefficient of \(x^{[p^{r+1}]}\) in \((x^{[p^r]})^p\) has \(p\)-valuation one. For the base-\(p\) expansion \(m=\sum_rm_rp^r\), the coefficient of \(x^{[m]}\) in \(\prod_r(x^{[p^r]})^{m_r}\) is a \(p\)-adic unit. These digit monomials form a basis, proving (19).

Write \(\overline\gamma_m\) for the image of \(\gamma_m\) in \(A_H/\pi A_H\). Reducing (18) gives

\[
\boxed{
\frac{k[z_0,z_1,\ldots,y_1,\ldots,y_s]}
{(z_r^p\ (r\ge0),\ y_i^{L_i}\ (1\le i\le s))}
\twoheadrightarrow A_H/\pi A_H,
\qquad z_r\longmapsto\overline\gamma_{p^r}.}
\tag{20}
\]

Every positive-degree element in the algebra on the left belongs to a finite-variable nilpotent augmentation ideal. Hence all positive-degree elements of the special-fiber target are nilpotent, and

\[
\boxed{(A_H/\pi A_H)_{\mathrm{red}}=k.}
\tag{21}
\]

This is stronger than nilpotence of the original conformal class, but still permits an infinite-dimensional nil algebra.

Let \(C_p\subseteq A_H/\pi A_H\) be the image of \(\Gamma_k(x)\). It is the image after reduction; it need not equal the reduction of the integral image without a saturation check. By (18), the special-fiber quotient is finite as a \(C_p\)-module. Therefore the following are equivalent:

\[
\boxed{
\begin{aligned}
&H\otimes_Rk\text{ is }C_2\text{-cofinite};\\
&C_p\text{ is finite-dimensional};\\
&\overline\gamma_{p^r}=0\text{ for all sufficiently large }r;\\
&q_{p^r}\in C_2(H)+\pi H\text{ for all sufficiently large }r.
\end{aligned}}
\tag{22}
\]

For the forward implication to the third condition, use the increasing weights \(2p^r\) in a finite-dimensional graded algebra. Conversely, vanishing of all \(z_r\) above some index leaves only finitely many variables in (20), with explicit nilpotence bounds. If \(\overline\gamma_{p^r}=0\) for every \(r\ge R_0\), then

\[
\dim_k(A_H/\pi A_H)\le p^{R_0}\prod_iL_i.
\tag{23}
\]

At two and three, the equivalent finite-support criterion for the actual defect \(E=H/(M+C_2(H))\) from [conformal tail and coordinate-hull defect](conformal-tail-defect.md#the-exact-new-state-defect) can consequently be replaced by (22). The new classes requiring control are the single explicit sequence \(q_{p^r}\); at three they are the classes of the pure divided conformal powers just described.

The kernel of (17) depends on the entire target VOA. In particular, the witnesses in the last line of (22) may use arbitrary states of \(H\), including its nonconformal states. Replacing that kernel by the one obtained using only Virasoro inputs would discard exactly the relations that generic target cofiniteness supplies.

## What generic cofiniteness gives along this tower

The earlier integral conformal-tail argument supplies finite \(b\ge0\) and \(D\ge1\) with

\[
\pi^b[\omega]^D=0\quad\text{in }A_M,
\quad\text{hence also in }A_H.
\tag{24}
\]

For example, equation (11) of the cited tail note supplies such a pair. Since \([\omega]^D=D!\gamma_D\), multiplying (24) by \(\gamma_{m-D}\) gives, for every \(m\ge D\),

\[
\boxed{
\pi^b m(m-1)\cdots(m-D+1)\gamma_m=0.}
\tag{25}
\]

Let \(e_p=v_\pi(p)\). If \(p^r>D\), then

\[
v_p\bigl(p^r(p^r-1)\cdots(p^r-D+1)\bigr)
=r+v_p((D-1)!).
\tag{26}
\]

After removing a unit, (25) therefore gives the explicit bound

\[
\boxed{
\pi^{\,b+e_p(r+v_p((D-1)!))}\gamma_{p^r}=0
\quad(p^r>D).}
\tag{27}
\]

The generic vanishing of high conformal powers thus controls the integral torsion along the Frobenius tower at most linearly in its height. It does not imply the actual mod-\(\pi\) vanishing required in (22). A nonzero torsion class may remain nonzero after reduction even when its exponent is bounded, and the bound here grows with \(r\).

Nor does killing a single \(\overline\gamma_{p^R}\) automatically kill the next one: the divided-power multiplication coefficient that could pass from height \(R\) to \(R+1\) is divisible by \(p\). Formula (19) records this exact obstruction. An additional Frobenius-compatible relation from the actual nonconformal OPE, or a uniform statement proving the high states lie in \(C_2(H)+\pi H\), is still needed.

The result of this batch is the actual finite divided-power presentation (18), its special-fiber presentation (20), and the sharp target-dependent test (22). These remove the uncontrolled mode-hull and coordinate-direction gaps at both prescribed primes. They do not yet prove finite support of \(E\), and no Lin–Pei divisibility conclusion is inferred.
