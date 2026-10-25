# Ordered stress conductor ideal

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read for batch 36 from `47c991a`. On the free **ordered** two-field cover, the scalar constant ideal of all integral old stress syzygies is exactly \((\Delta^2)=(Q^2)\) at two. A universal Fourier argument gives the lower bound; the [ordered unit relation](ordered-stress-unit-relation.md) gives the matching generator. The full product family also has an exact modulo-two Cartier-image calculation, with the same base ideal.

These are ordered-cover statements. The accepted signed-permutation source kills a symmetric cell used in the unit repair, while its normalized scalar image has a nonzero unary class. The final section computes that obstruction and its actual label factor explicitly. Consequently the result is not a conductor theorem or a unit-conductor filler for the signed native source.

## The full ordered constant ideal

Work over the dyadic coefficient DVR \(R\), and put \(S=R[[Q]]\). Let \(A\) be the actual old integral Tate function algebra, with its established coefficientwise completion. Use

\[
Y^2+XY=X^3+aX+b,
\qquad DX=-X-2Y,
\qquad DY=Y-3X^2-a,
\tag{1}
\]

where \(a=a_4\), \(b=a_6\), and \(D=z\partial_z\). Put

\[
L=\frac{D^3-D}{6}=\binom{D+1}{3}.
\tag{2}
\]

The fraction in (2) denotes the existing integral Hasse operator. For an ordered tensor \(t=\sum_i f_i\boxtimes g_i\), define its stress and scalar functions by

\[
\mathscr W(t)=\sum_i\bigl((Df_i)g_i-f_iDg_i\bigr),
\qquad
\mathscr H(t)=\sum_i(Lf_i)g_i.
\tag{3}
\]

All tensors are integral in the actual completed ordered \(A\otimes_S A\) lattice. This includes a rationally displayed combination only when its collected ordered coefficients lie in that lattice. No exterior-power saturation or division of a signed diagonal is used in the definition.

Define

\[
\mathfrak c_{\rm ord}
=\{c\in S:\ \exists t\in\ker\mathscr W,\ G\in A,
\ \mathscr H(t)=DG+c\}.
\tag{4}
\]

This is an \(S\)-ideal. The raw state-translation term of such an ordered tensor is the actual unary image with kernel \(\sum_i f_ig_i\), and is retained in the state-labelled identity. Definition (4) isolates only its normalized scalar coefficient; the original stress and scalar labels are not divided away in an attachment.

## A universal positive-sewing bound

For \(k\ge1\), the actual Tate Fourier coefficients have

\[
X_k=\frac{k}{1-Q^k},\qquad
X_{-k}=\frac{kQ^k}{1-Q^k},
\]
\[
Y_k=-\frac{k(k+1)}{2(1-Q^k)},\qquad
Y_{-k}=\frac{k(k-1)Q^k}{2(1-Q^k)}.
\tag{5}
\]

The halves in (5) are integer binomial coefficients. The constant coefficients are integral and do not affect the following argument. Every \(f\in A\) consequently satisfies

\[
f_k\in S,\qquad f_{-k}\in Q^kS\quad(k>0).
\tag{6}
\]

The property is stable under products: to obtain exponent \(-k\), the sum of the magnitudes of negative exponents in a product is at least \(k\). It is also stable under the specified \(Q\)-adic completion. At a fixed sewing order the negative exponents are bounded, so all constant-term products below are finite at that coefficient.

The operator \(L\) acts on exponent \(k\) by the integer \(\binom{k+1}{3}\). This integer is zero for \(k=-1,0,1\). Hence for **every** actual ordered pair, without assuming a stress syzygy,

\[
\begin{aligned}
\operatorname{CT}_z((Lf)g)
&=\sum_{|k|\ge2}\binom{k+1}{3}f_k g_{-k}\\
&\in Q^2S.
\end{aligned}
\tag{7}
\]

No bounded pole-order search enters this statement. The same bound applies to every integral ordered linear combination and its coefficientwise completion. Since \(\operatorname{CT}_z(DG)=0\), (4) gives

\[
\boxed{\mathfrak c_{\rm ord}\subseteq Q^2S.}
\tag{8}
\]

The [ordered unit construction](ordered-stress-unit-relation.md) supplies a literal integral ordered tensor and an integral old primitive satisfying

\[
\mathscr W(t_*)=0,
\qquad
\mathscr H(t_*)=DG_*+\Delta^2.
\tag{9}
\]

Its primitive uses only odd denominators. The discriminant

\[
\Delta=a^2-b-64a^3+72ab-432b^2
=Q+O(Q^2)
\tag{10}
\]

is \(Q\) times a coefficient unit. Combining (8)–(10) proves

\[
\boxed{\mathfrak c_{\rm ord}=(\Delta^2)=(Q^2).}
\tag{11}
\]

Multiplication by the inverse of the unit \(\Delta^2/Q^2\) is an ordinary operation in \(S\). Equation (11) does not invert \(Q\), and it does not make the resulting \(Q^2\)-multiple into the unscaled original source class.

## The full product Cartier image

There is a finite structural explanation for why the full product family can reach \(\Delta^2\) modulo two. Write \(\bar S=S/2S\), \(\bar A=A/2A\), and set

\[
u=X^2+Y+a,\qquad
v=X+X^2+Y+a,\qquad c=a^2+b.
\tag{12}
\]

The change of variables is invertible over \(\bar S\), with \(X=u+v\) and \(Y=u+(u+v)^2+a\). The actual equation (1) becomes

\[
\boxed{\bar A=\bar S[u,v]/(uv-u^4-v^4-c).}
\tag{13}
\]

The integral binomial operators \(\delta_j=\binom Dj\), for \(0\le j\le3\), give the multiplicative infinitesimal translation through order three. Here \(\delta_1=D\), \(\delta_2=(D^2-D)/2\), and \(\delta_3=L-\delta_2\). The needed integrality of \(\delta_2\) follows directly from

\[
\delta_2X=X+3X^2+Y+a,
\qquad \delta_2Y=3X^2+6XY,
\]

and its integral product rule; \(L\) is the established Hasse operation. Reduction modulo two gives an actual \(\mu_4\)-coaction, or equivalently a grading by \(\mathbb Z/4\). One checks

\[
Du=u,\quad\delta_2u=0,
\qquad Dv=v,\quad\delta_2v=v
\quad\pmod2.
\tag{14}
\]

Thus \(u\) has degree one and \(v\) degree three. The operator \(\bar L\) is projection onto degree two, since \(\binom{r+1}{3}\) modulo two is one exactly for \(r=2\pmod4\). This grading is a statement about the actual integral scalar function operations; it is not a grading imposed on the state lattice.

Write \(A_j\) for the degree-\(j\) summand. Put

\[
U=u^4,\qquad V=v^4,\qquad W=uv.
\]

Then

\[
A_0=\bar S[U,V,W]/(UV-W^4,\ W-U-V-c),
\tag{15}
\]
\[
A_1=A_0u+A_0v^3,
\quad A_2=A_0u^2+A_0v^2,
\quad A_3=A_0v+A_0u^3.
\tag{16}
\]

These presentations follow by reducing a monomial \(u^rv^s\) using \(uv=W\). They remain valid in the specified completion.

For all actual product tensors

\[
T(f,g,h)=f\boxtimes gh+g\boxtimes hf+h\boxtimes fg-1\boxtimes fgh,
\tag{17}
\]

let \(M\) be the \(\bar S\)-span of their scalar Cartier projections

\[
\Pi_2H_T=(1-D)\bigl((Lf)gh+(Lg)hf+(Lh)fg\bigr).
\tag{18}
\]

It is an \(A_0\)-module, since a degree-zero factor can be absorbed into an input. For homogeneous inputs, the coefficient in (18) is the parity of the number of degree-two inputs, and the projection removes odd total degree. Hence

\[
\begin{aligned}
M\cap A_0
&=A_2(A_1A_1+A_3A_3)=A_2^2\\
&=(U,V,W^2)=(U,V,c^2)\subset A_0,\\
M\cap A_2&=A_2.
\end{aligned}
\tag{19}
\]

The second equality uses \(T(f,1,1)\) for \(f\in A_2\). In particular this calculation uses actual nonzero ordered symmetric cells, which will matter below.

Setting \(U=V=0\), \(W=c\) in (15) now gives the exact quotient and base intersection

\[
\boxed{
(A_0\oplus A_2)/M\cong\bar S/(c^2),
\qquad M\cap\bar S=c^2\bar S=\Delta^2\bar S.
}
\tag{20}
\]

An explicit product combination attains the generator. Use the integral polynomial lifts of \(u,v\) in (12) and form

\[
T(u^2,v,v)+T(u^2,u^3,u^3)+T(v^2,v^3,v^3).
\tag{21}
\]

Its complete scalar function modulo two is

\[
W^2+U^2+V^2=c^2=\Delta^2\pmod2.
\tag{22}
\]

Thus the first Cartier obstruction permits the unit discriminant-square coefficient in the full ordered product span. The raw-family obstruction from [the earlier criterion](scalar-unary-cartier-criterion.md) cannot be extended to this full span. Equation (22) alone would still leave the integral and quarter-order primitive problem; the separate construction (9) solves that problem on the ordered cover.

## A nonzero signed-permutation descent defect

The accepted signed-permutation source imposes

\[
f\boxtimes g+g\boxtimes f=0.
\tag{23}
\]

Consequently a diagonal is two-torsion, and a symmetric pair is zero. A raw ordered collision formula must respect these relations in its target, including the actual unary homotopies, before (11) can be interpreted in that source.

The unit repair in (9) uses the symmetric pair \(1\boxtimes r+r\boxtimes1\), with integral polynomial

\[
\begin{aligned}
r={}&X^7+X^5Y+aX^4+aX^3Y+bX^3\\
&+(a^2+b)XY+(a^3+ab)X.
\end{aligned}
\tag{24}
\]

Its stress output is zero, its raw state-translation output has the integral primitive with kernel \(2r\), and its scalar output is \(Lr\). In the variables (12), reduction gives

\[
r=uX(X^4+aX^2+c)+aX^4,
\]
\[
\boxed{\bar Lr=W(u^2+aX^2).}
\tag{25}
\]

The right side has degree two, so \(D\bar Lr=0\). It is nonzero: in the normal \(X,Y\) presentation it equals

\[
(X^4+c)(X^4+X^3+aX^2+aX+XY+c),
\tag{26}
\]

whose \(X^8\)-coefficient is one. The exact scalar unary criterion modulo two therefore gives

\[
\boxed{\Pi_2(Lr)=Lr\ne0\pmod2.}
\tag{27}
\]

Thus this zero symmetric source cell has a nonzero image in the normalized scalar-function target modulo actual ordinary unary boundaries. Its rational primitive \((D^2r-r)/6\) cannot be substituted for an integral unary section. The failure is already visible modulo two, not merely in a chosen rational coefficient representation.

The original scalar label remains relevant. For stress label \(\lambda\omega\), the scalar output is labelled by \(\lambda^2\kappa\mathbf1\), \(\kappa=12n\). In the original scalar basis \(d\mathbf1\), write its existing coefficient as \(\rho=\lambda^2\kappa/d\). The detected defect in that coefficient is \(\rho Lr\); it is nonzero modulo two when \(\rho\) is a unit. No unit assumption is inferred on other conductor branches.

Equations (25)–(27) explain why the ordered unit relation does not automatically descend through (23). A larger target with the required permutation or fused-state homotopies may alter the conclusion, but those maps are additional data. The exact ordered ideal (11), the full product Cartier calculation (20), and the signed descent defect (27) must be retained together.
