# Ramified finite-seed coordinate obstruction

Research date: 2026-10-27, continuing from synchronized commit `3e3b2d6`. The [entry](../ENTRY.md) and current next step were reread in full. Finite ramification gives a stronger obstruction to automatic coordinate-hull cofiniteness: an actual finitely strongly generated, positive-coordinate-stable order can have finite integral full \(C_2\), while its **least** full coordinate hull has the entire divided-power vacuum tower in its special fiber.

The new step is an actual conformal nilpotence witness inside the rescaled strong span. Ramification makes the valuation of \(N!\) exceed the total rescaling cost of every input in a high-weight \(C_2\)-witness from a good containing lattice. The negative-coordinate detector is the accepted one from the [minimal-hull countermodel](minimal-coordinate-countermodel.md), now applied to this stronger finite-seed input. The target still has a good full model. No failure of potential cofiniteness, no bound on \(H/M\), and no counterexample to Lin–Pei is asserted.

## Statement

Let

\[
R=\mathbb Z_3[\varpi],\qquad
\varpi^6=3,\qquad
F=\mathbb Q_3(\varpi),\qquad
k=R/\varpi R=\mathbb F_3.
\tag{1}
\]

Thus \(R\) is a DVR with \(v_\varpi(3)=6\). Work in the actual rational lattice target \(V_{E_8^{\oplus3}}\), extended to \(F\), with its original vacuum, conformal vector and normalized invariant form.

**Theorem.** There is an actual graded vertex order \(M\) in this target with all of the following properties:

* \(M\) has finite free full graded pieces, integral normalized pairing, Hasse translations, and the full positive-coordinate coaction.
* It is strongly generated over \(R\) by the original \(\omega\) and finitely many homogeneous states.
* Its integral full negative-product quotient \(M/C_2(M)\) is finite over \(R\).
* Its least fully coordinate-stable vertex hull \(H=H(M)\) has a split quotient

\[
\Gamma_k(x)\hookrightarrow
\bigl(H/C_2(H)\bigr)\otimes_R k
\twoheadrightarrow\Gamma_k(x),
\qquad \deg x^{[m]}=2m.
\tag{2}
\]

In particular, the full \(C_2\)-quotient of \(H\) is infinite, already after reduction. Both \(M\) and \(H\) lie in the same accepted good standard lattice order \(L\), which has finite integral full \(C_2\).

Throughout,

\[
C_2(A)=\operatorname{span}_R
\{a_{-r}b:a,b\in A,\ r\ge2\}.
\tag{3}
\]

Every negative index at most \(-2\) is retained. No quotient in the construction is saturated.

## Finite integral input

Let \(L\) be the standard integral lattice vertex algebra for \(E_8^{\oplus3}\), extended to \(R\). Its normalized pairing, finite free grades and full coordinate action are the accepted lattice input of the [minimal-hull construction](minimal-coordinate-countermodel.md#the-actual-lattice-and-every-integer-primary-weight). The [primitive lattice theorem](primitive-lattice-c2-model.md) supplies a finite integer \(B\) such that

\[
L_h=C_2(L)_h\qquad(h>B).
\tag{4}
\]

These existing inputs are used unchanged.

Choose finitely many homogeneous integral strong generators

\[
S=\{\omega,x_1,\ldots,x_t\},
\qquad h_i=\operatorname{wt}(x_i)>0.
\tag{5}
\]

Such a set is obtained by lifting homogeneous generators of the finite quotient in (4) and inducting on weight. The vacuum is not a positive-weight generator, and adding \(\omega\) to the set is allowed. The other generators may be redundant; they need not all lie outside the rational Virasoro subalgebra. Charge-homogeneous lifts can be chosen, and specified root states can be added when the charge comparison is wanted.

For a negative-mode strong word \(w\) in (5), let

\[
e(w)=\sum_{x_i\text{ occurrences in }w}h_i.
\tag{6}
\]

Occurrences of \(\omega\) have cost zero. Since every index in a strong word is negative,

\[
0\le e(w)\le\operatorname{wt}(w).
\tag{7}
\]

Every state of \(L\) is a finite integral linear combination of these words. All witness expansions below are made in this actual strong span; no rational projection to a Virasoro component is used.

## Actual rescaled order

Put

\[
y_i=\varpi^{h_i}x_i,
\qquad
M=\operatorname{span}_R
\{\text{negative-mode words in }\omega,y_1,\ldots,y_t\}.
\tag{8}
\]

For an original word \(w\), denote its rescaled word by \(\widetilde w\). Then

\[
\widetilde w=\varpi^{e(w)}w.
\tag{9}
\]

The span lies in \(L\), contains the original vacuum and conformal vector, and has full generic fiber. In each grade it is a submodule of the finite free \(L_h\) containing a full lattice, so it is finite free of the original rank.

The finite singular-product tests from the accepted [strong-generator construction](rescaled-strong-generator.md#the-hasse-and-coordinate-structures-are-unchanged) are integral here with no additional denominator clearing. Indeed, for \(n\ge0\), expand an actual product \((x_i)_n x_j\) in homogeneous strong words of \(L\). A word in this expansion has weight \(h_i+h_j-n-1\), and hence

\[
(y_i)_n y_j
=\sum_w c_w\varpi^{h_i+h_j-e(w)}\widetilde w,
\qquad c_w\in R,
\qquad h_i+h_j-e(w)\ge n+1.
\tag{10}
\]

For the conformal generator, \(\omega_0y_i=Ty_i\) and \(\omega_1y_i=h_i y_i\) are already in the span. For \(n\ge2\), the output of \(\omega_nx_i\) has weight \(h_i+1-n\), so the corresponding rescaling margin is at least \(n-1\). The products of two conformal generators are the original integral Virasoro products. Skew symmetry handles the reversed mixed products. The accepted integral mode induction therefore proves closure of (8) under every ordinary mode.

Hasse translations preserve the same strong span, by the integral identity

\[
T^{(a)}(s_{-r}u)
=\sum_{b=0}^{a}\binom{r+b-1}{b}
s_{-r-b}T^{(a-b)}u
\qquad(r\ge1).
\tag{11}
\]

For a positive-coordinate coefficient of positive degree \(b\), the image of \(x_i\) has weight \(h_i-b\). Its integral strong-word expansion in \(L\) therefore has rescaling margin at least \(b\) after multiplication by \(\varpi^{h_i}\). Degree-zero scaling acts by the original integral weight character. The positive-coordinate image of \(\omega\) lies in the span of \(\omega\) and the vacuum and is integral in \(L\). The accepted finite-generator covariance argument extends these checks to the full positive coaction on \(M\).

Thus (8) is the actual positive-coordinate order required in the theorem. The invariant form is integral because \(M\subseteq L\). Negative-coordinate stability has not been inferred from these positive tests.

## Primitive ordinary nilpotence witness

For each \(i\), choose an integer \(N_i\ge1\) with \(N_i h_i>B\). Equation (4) gives an actual finite homogeneous witness, whose inputs can be expanded into individual integral strong words:

\[
x_i^{(-1)N_i}
=\sum_\lambda c_{i\lambda}
(a_{i\lambda})_{-r_{i\lambda}}b_{i\lambda},
\qquad c_{i\lambda}\in R,\quad r_{i\lambda}\ge2.
\tag{12}
\]

Here \(x_i^{(-1)N_i}\) denotes the iterated \((-1)\)-word on the vacuum. Homogeneity and (7) give

\[
e(a_{i\lambda})+e(b_{i\lambda})
\le N_i h_i-r_{i\lambda}+1
\le N_i h_i-1.
\tag{13}
\]

Consequently the exact rescaled equality

\[
y_i^{(-1)N_i}
=\sum_\lambda c_{i\lambda}
\varpi^{N_i h_i-e(a_{i\lambda})-e(b_{i\lambda})}
(\widetilde a_{i\lambda})_{-r_{i\lambda}}
\widetilde b_{i\lambda}
\tag{14}
\]

is an integral \(C_2(M)\)-witness. This is the already accepted positive-margin mechanism, used with integral witnesses from \(L\).

The conformal generator has cost zero, so it needs a different argument. At the prime three, the formal negative flow for \(L_{-2}\) is integral: its coordinate is \(z(1\pm2t z^{-2})^{1/2}\), with the sign chosen for the coordinate-action convention, and its coefficients belong to \(\mathbb Z[1/2]\). Truncating \(t\) at any finite order gives an allowed integral negative-coordinate family. Since \(L\) is fully stable, every state

\[
\eta_N=\frac{L_{-2}^{N}}{N!}\mathbf1
\tag{15}
\]

belongs to \(L_{2N}\). The division in this formula specifies the characteristic-zero coefficient of that integral coordinate family. It is not a division operation in \(M\).

Choose

\[
N=3^s\ge3,
\qquad 2N>B.
\tag{16}
\]

By (4), there is an actual finite homogeneous expansion

\[
\eta_N
=\sum_\lambda c_\lambda
(a_\lambda)_{-r_\lambda}b_\lambda,
\qquad c_\lambda\in R,\quad r_\lambda\ge2,
\tag{17}
\]

where again both inputs in each term are individual integral strong words. Each such term satisfies

\[
e(a_\lambda)+e(b_\lambda)
\le\operatorname{wt}(a_\lambda)+\operatorname{wt}(b_\lambda)
=2N-r_\lambda+1
\le2N-1.
\tag{18}
\]

Legendre's factorial formula gives the exact valuation

\[
v_\varpi(N!)
=6v_3(N!)
=3(N-1)
\ge2N-1.
\tag{19}
\]

Now \(\omega_{-1}=L_{-2}\), so multiplying the actual state identity (17) by \(N!\) gives

\[
\boxed{
\omega^{(-1)N}
=\sum_\lambda
c_\lambda\frac{N!}{\varpi^{e(a_\lambda)+e(b_\lambda)}}
(\widetilde a_\lambda)_{-r_\lambda}\widetilde b_\lambda
\ \in C_2(M).
}
\tag{20}
\]

Every coefficient on the right belongs to \(R\), by (18)–(19), and every displayed input belongs to the actual rescaled strong span (8). The leading coefficient of the left side is one. This is the new primitive conformal relation, rather than a nonunit multiple of \(\omega^{(-1)N}\), a generic relation, or a relation available only after forming \(H\).

The integral commutative algebra structure on the full quotient and strong spanning now give

\[
\boxed{
\frac{R[z,Y_1,\ldots,Y_t]}
{(z^N,Y_1^{N_1},\ldots,Y_t^{N_t})}
\twoheadrightarrow M/C_2(M),
\quad z\mapsto[\omega],\quad Y_i\mapsto[y_i].
}
\tag{21}
\]

In particular, \(M/C_2(M)\) is generated by at most \(N\prod_iN_i\) elements, and it is zero in weights above

\[
2(N-1)+\sum_i(N_i-1)h_i.
\tag{22}
\]

This finiteness holds integrally, before reduction. The ramification is doing more than extending an unchanged order: the rescaling in (8) is chosen using the new uniformizer.

## Least full coordinate hull

Let \(W_F\) be the rational Virasoro vacuum subalgebra generated by the original \(\omega\), and set

\[
U=L\cap W_F,
\qquad A=U+\varpi L.
\tag{23}
\]

These are actual mode-closed, fully coordinate-stable submodules of \(L\). Saturation of the rational intersection gives \(U\cap\varpi L=\varpi U\). The submodule \(\varpi L\) is a vertex ideal of \(A\), and

\[
A/\varpi L\cong U/\varpi U.
\tag{24}
\]

Each \(h_i\ge1\), so every \(y_i\) belongs to \(\varpi L\), while \(\omega\in U\). Thus \(M\subseteq A\). The accepted [negative-orbit closure theorem](negative-coordinate-c2-character.md#orbit-closure) identifies the least full hull with its orbit span, and minimality gives

\[
\boxed{
H=\operatorname{span}_R
\{Dm:D\in\operatorname{Dist}(G_-),\ m\in M\},
\qquad M\subseteq H\subseteq A\subseteq L.
}
\tag{25}
\]

The inclusion in (25) retains every negative-coordinate distribution, not a finite jet test.

For clarity, the detector used next is the accepted [full coordinate detector](minimal-coordinate-countermodel.md#a-detector-for-every-coordinate-c2-class), with coefficient ring (1). Its proof continues to apply over this DVR. The saturated intersection is as in (23); the primitive exponential lines of \(L\) give Virasoro primaries at every nonnegative integer weight; and Newton finite differences of their integral eigenvalues are integral over \(R\). In particular, if \(\ell_m\) extracts the coefficient of \(L_{-2}^m\mathbf1\) in weight \(2m\), then

\[
\lambda_m=m!\ell_m:U_{2m}\longrightarrow R,
\qquad
\lambda_m(C_2(U)_{2m})=0.
\tag{26}
\]

The canonical actual coordinate states

\[
q_m=(-1)^m[a^m]U(z+a/z)\mathbf1
\tag{27}
\]

belong to \(H\cap U\) and satisfy \(\lambda_m(q_m)=1\). The \(q_m\) in (27) are kept distinct from the flow states \(\eta_N\) used in (15); no equality of those states is needed.

Equations (24)–(25) give an actual graded vertex map

\[
H/\varpi H\longrightarrow A/\varpi L
\cong U/\varpi U.
\tag{28}
\]

It need not be surjective. Passing to full \(C_2\) and applying the accepted detector gives

\[
\Psi:
\bigl(H/C_2(H)\bigr)\otimes_R k
\longrightarrow\Gamma_k(x),
\qquad [q_m]\longmapsto x^{[m]}.
\tag{29}
\]

The integral coordinate-character theorem supplies the map in the other direction, whose composition with \(\Psi\) is the identity. This proves (2). In particular,

\[
\boxed{
q_{3^r}\notin C_2(H)+\varpi H
\qquad(r\ge0).
}
\tag{30}
\]

All nonconformal inputs of a putative \(C_2(H)\)-relation are included in (28). Thus (30) is a statement about the full actual relation space, not its Virasoro-only subspace.

## Consequence for saturation and source

The finite nilpotence witnesses (14) and (20), the finite strong generating set, and the positive-coordinate action coexist in one actual order. They therefore cannot by themselves imply cofiniteness of its least full coordinate hull. In particular, adding the missing primitive conformal power witness to the finite feasibility problem does not close the all-height problem.

The [exact divided-product criterion](residual-divided-product-quotient.md) remains applicable whenever a uniform inclusion \(\varpi^dH\subseteq M\) is supplied. For this example it gives the precise alternative:

\[
\boxed{
\varpi^dH\subseteq M\text{ for some fixed }d>0
\quad\Longrightarrow\quad
Q(I)/\Delta(I)\text{ is infinite over }R,
\quad I=\varpi^dH/\varpi^dM.
}
\tag{31}
\]

Indeed, (21) makes the old \(C_2\)-quotient finite while (30) makes the new one infinite. Equation (31) does not assert that such a uniform \(d\) exists. The present construction establishes neither boundedness nor unboundedness of \(H/M\).

The old normalized bilinear form \(B\) and every original rational coevaluation are unchanged. Both inclusions \(M\subseteq H\subseteq L\) are literal inclusions in that fixed state space. Consequently any fixed tensor already integral in primal copies of \(M\) remains integral in the corresponding copies of \(H\), and the exact grade conductor satisfies

\[
\delta_h(H)\le\delta_h(M),
\qquad
\delta_h(X)=\min\{d\ge0:\varpi^dX_h^\#\subseteq X_h\}.
\tag{32}
\]

This does not replace an original \(M_h^\#\)-leg by \(H_h^\#\) for free. Original old-dual inputs remain the same rational vectors and retain their inclusion costs. The standard lattice \(L\) is still an available good full model, so reoptimization can repair the model; it does not erase the prescribed old source normalization.

The companion [charge calculation](ramified-charge-source-growth.md) makes this cost explicit after choosing charge-homogeneous generators and including two opposite root states. In grade \(n^2\), their charge-ground lattices in both \(M\) and \(H\) are exactly \(\varpi^nR e^{\pm n\alpha}\). The same original dual vectors have a pairing pole of order \(2n\), so \(\delta_{n^2}(M),\delta_{n^2}(H)\ge2n\). Thus neither order has a uniform Gram conductor. Those charge-ground inclusions themselves have \(H/M=0\), so this separate source obstruction still does not settle boundedness of the whole relative quotient.

## Author check

The new derivation is the statewise identity (20). Its inputs were kept as integral strong words, its valuation bound was checked using \(v_3((3^s)!)=(3^s-1)/2\), and the original conformal vector was never rescaled. The mode and positive-coordinate margins in (10) and the conformal exceptional indices \(0,1\) were retained separately. The accepted lattice cofiniteness, orbit closure and full detector were applied in their stated scope without rerunning their certificates. The construction is an obstruction to an integral-model implication, not a VOA-family divisibility calculation or an independent review of unchanged work.
