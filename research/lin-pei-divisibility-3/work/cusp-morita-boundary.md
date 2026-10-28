# The cusp boundary of the restricted logarithmic carrier

The restricted characteristic-three logarithmic algebra is a matrix algebra after puncturing the cusp, but its integral cusp lattice is a proper order. Its projective modules retain three residue classes. Even a projective generator with a perfect compatible symmetric pairing, normalized vacuum, and isotropic conformal mark permits an arbitrary value of the selected coefficient. Consequently these module-theoretic properties alone cannot prove the ternary part of Lin–Pei divisibility.

This note supplies an elementary calculation for the [Azumaya carrier branch](azumaya-selected-carrier.md). It uses the actual carrier only through the source data recorded in [the differential construction](cofinite-logarithmic-operator.md). The explicit modules below are formal comparison models, not VOAs and not replacements for the original physical pairing. All algebraic conclusions are author derivations awaiting independent review.

## The restricted cusp order

Let \(k\) be a field of characteristic three and put

\[
A=k[[q]],\qquad C=k[[t]],\quad t=q^3,\qquad
B=A[\delta;\Theta]/(\delta^3-\delta),\quad \Theta=q\partial_q.
\tag{1}
\]

The relation \(\delta^3-\delta\) is central because \(\Theta^3=\Theta\) on \(A\). In the ordered \(C\)-basis \((1,q,q^2)\) of \(A\), the scalar action is

\[
q\longmapsto Q=
\begin{pmatrix}0&0&t\\1&0&0\\0&1&0\end{pmatrix},
\qquad
\delta\longmapsto\operatorname{diag}(0,1,2).
\tag{2}
\]

For \(r\in\mathbb F_3\), define

\[
e_r=1-(\delta-r)^2.
\tag{3}
\]

These are orthogonal idempotents with sum one. They project onto the three \(\delta\)-eigenvalues, and

\[
q e_r=e_{r+1}q,
\tag{4}
\]

with indices modulo three. The nine elements \(q^a e_r\), \(0\leq a,r\leq2\), form a \(C\)-basis of \(B\). Their matrices have one nonzero entry each, equal to either one or \(t\), and occupy distinct positions. Thus the scalar action is faithful and identifies

\[
\boxed{
B=
\begin{pmatrix}
C&tC&tC\\
C&C&tC\\
C&C&C
\end{pmatrix}
\subset\operatorname{End}_C(A).
}
\tag{5}
\]

In particular,

\[
\operatorname{End}_C(A)/B\simeq (C/tC)^3,
\qquad
B[1/t]\simeq M_3(k((t))).
\tag{6}
\]

The non-Azumaya behavior at the cusp is explicit. The ideal \(qB=Bq\) satisfies \((qB)^3=tB\), and

\[
B/qB\simeq k^3.
\tag{7}
\]

Because \(B\) is complete over the local ring \(C\), \(tB\) lies in its Jacobson radical. The image of \(qB\) in \(B/tB\) is nilpotent, and the quotient (7) is semisimple. Hence \(qB\) is precisely the Jacobson radical. In particular, the special fiber has three distinct simple modules and cannot be a matrix algebra over \(k\).

One must not identify \(B/tB\) with its matrix image modulo \(t\). The three upper entries \(tC\) in (5) survive modulo \(tB\), even though their images in \(M_3(k)\) vanish.

## The cusp residue data

A \(B\)-module \(M\) decomposes as

\[
M=M_0\oplus M_1\oplus M_2,\qquad M_r=e_rM.
\tag{8}
\]

Multiplication by \(q\) gives a cyclic diagram

\[
M_0\xrightarrow{q}M_1\xrightarrow{q}M_2\xrightarrow{q}M_0,
\tag{9}
\]

whose three cyclic composites are multiplication by \(t\). Conversely this datum determines the action of the generators \(q,\delta\), hence the \(B\)-module. After inverting \(t\), every arrow is an isomorphism. At the cusp, the locations and lengths of their cokernels remain part of the module.

Write \(A(r)\) for the rank-one \(A\)-module on which

\[
\delta(a u_r)=(\Theta a+r a)u_r.
\tag{10}
\]

Since \(\delta e_r=r e_r\), the map \(a u_r\mapsto a e_r\) gives

\[
A(r)\simeq B e_r.
\tag{11}
\]

Thus all three \(A(r)\) are projective, and their direct sum is the regular module \(B\). Under the scalar matrix representation, \(B e_r\) is identified with the lattice \(q^rA\) by \(b e_r\mapsto b(q^r)\). The module \(A=A(0)\) is projective but is not a generator at the cusp: \(e_0\) is not a full idempotent in \(B\). It becomes full after inverting \(t\).

Taking horizontal sections alone does not recover these cusp lattices. For \(r=1,2\),

\[
A(r)^{\delta=0}=q^{3-r}C u_r,
\]

and the natural map

\[
A\otimes_C A(r)^{\delta=0}\longrightarrow A(r)
\tag{12}
\]

has image \(q^{3-r}A u_r\), with nonzero cokernel \(A/q^{3-r}A\). It is an isomorphism after puncturing. This is the elementary reason that zero logarithmic \(p\)-curvature alone does not justify ordinary Cartier descent across the cusp without residue or indexed lattice data.

The usual smooth Azumaya result is consistent with (6); it does not make the ordinary logarithmic algebra (5) Azumaya at the boundary. Bezrukavnikov–Mirković–Rumynin identify the Frobenius center and the zero-section scalar action for ordinary crystalline differential operators in §§1.3–2.2 of [their published paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n3-p05.pdf). In the logarithmic setting, Schepler's [indexed construction](https://arxiv.org/abs/0802.1977) and Hablicsek's [Lemma 3.2 and following Morita equivalence](https://link.springer.com/article/10.1007/s40687-020-00222-7) retain additional indexed or parabolic data. The calculation here does not assume those extra structures on the VOA carrier.

## A paired projective carrier with arbitrary marked value

There is a formal model satisfying more than projectivity and zero \(p\)-curvature while leaving the selected coefficient unconstrained. Let

\[
M=A(0)x_0\oplus A(1)x_1\oplus A(2)x_2
\oplus A(2)y_1\oplus A(1)y_2.
\tag{13}
\]

Here the notation means that the displayed basis vectors have respective \(\delta\)-eigenvalues \(0,1,2,2,1\). By (11),

\[
M\simeq B\oplus B e_1\oplus B e_2,
\tag{14}
\]

so \(M\) is a projective generator over the complete cusp order.

Equip \(M\) with the symmetric \(A\)-bilinear form \(b\) whose only nonzero basis entries are

\[
b(x_0,x_0)=1,\qquad b(x_1,y_1)=b(y_1,x_1)=1,
\qquad b(x_2,y_2)=b(y_2,x_2)=1.
\tag{15}
\]

Its Gram determinant is one, so it is perfect over \(A\). It is compatible with the logarithmic connection:

\[
\Theta b(m,m')=b(\delta m,m')+b(m,\delta m').
\tag{16}
\]

Indeed, each nonzero Gram entry pairs residues summing to zero in \(k\). Define the fixed sections

\[
v=x_0+x_1+x_2,\qquad
w=\delta v=x_1+2x_2.
\tag{17}
\]

They satisfy

\[
b(v,v)=1,\qquad b(v,w)=0,\qquad b(w,w)=0.
\tag{18}
\]

Thus the model includes the reductions modulo three of the vacuum normalization and the conformal Gram identities \((\mathbf1,\omega)=0\), \((\omega,\omega)=12n\). Both \(v\) and \(w\) are primitive as \(A\)-module sections.

Now let \(P(q)\in A\) be arbitrary with \(P(0)=1\). Write its unique residue decomposition

\[
P(q)=H(t)+qF(t)+q^2G(t),\qquad H,F,G\in C.
\tag{19}
\]

Define an \(A\)-linear evaluator \(\phi:M\to A\) by

\[
\phi(x_0)=H(t),\quad
\phi(x_1)=qF(t),\quad
\phi(x_2)=q^2G(t),\quad
\phi(y_1)=\phi(y_2)=0.
\tag{20}
\]

It is \(B\)-linear: the five displayed scalar values have the corresponding \(\Theta\)-eigenvalues. Since \(H(0)=1\), it is surjective. Equations (17) and (20) give

\[
\boxed{\phi(v)=P(q),\qquad\phi(w)=\Theta P(q).}
\tag{21}
\]

For any \(m\geq1\) with \(3\nmid m\) and any \(a\in k\), taking

\[
P(q)=1+\frac{a}{m}q^m
\tag{22}
\]

gives \([q^m]\phi(w)=a\). When \(3\mid m\), that coefficient is automatically zero for every scalar series, exactly as expected from \(\Theta\).

Consequently the conjunction of the following properties does not imply the needed ternary vanishing:

* A finite projective generator over the full restricted cusp order.
* Zero logarithmic \(p\)-curvature.
* A perfect symmetric pairing compatible with the connection.
* A primitive vacuum of norm one and primitive conformal mark satisfying (18).
* A surjective differential evaluator with the raw normalization (21).

This is a limitation theorem about these algebraic premises. It does not establish these premises for the actual VOA source and does not identify (15) with the physical state pairing. The model also does not encode the mixed-characteristic generic-rank-one holomorphic comparison. The full current relations, the mode adjoint identities, the state-weight filtration, and the sewing origin of \(\phi\) are absent from the comparison model. A successful argument must use some such extra relation in a way that survives the marked evaluation.

## Why a Frobenius projection loses the selected coefficient

The \(C\)-linear map

\[
\lambda_0:A\longrightarrow C,\qquad
H(t)+qF(t)+q^2G(t)\longmapsto H(t)
\tag{23}
\]

satisfies

\[
\lambda_0(\Theta P)=0
\tag{24}
\]

for every \(P\). The relevant coefficients at exponents prime to three lie precisely in the two discarded residue components. Therefore (24) supplies no relation on \([q^n]\Theta P\) when \(3\nmid n\).

Likewise, the ordinary algebra trace \(\operatorname{Tr}_{A/C}(m_f)\) of multiplication by any \(f\in A\) is zero. Its three diagonal entries are all \(\lambda_0(f)\), so its trace is \(3\lambda_0(f)=0\). Neither this zero trace nor the projection (23) may replace the selected coefficient map.

The associated logarithmic residue pairing also displays a cusp defect. Put

\[
\beta(f,g)=\lambda_0(fg).
\tag{25}
\]

Then multiplication by \(q\) is self-adjoint, and \(\Theta\) is skew-adjoint. In the basis \((1,q,q^2)\), its Gram matrix is

\[
\begin{pmatrix}
1&0&0\\
0&0&t\\
0&t&0
\end{pmatrix},\qquad \det\beta=-t^2.
\tag{26}
\]

Its dual lattice inside \(k((q))\) is

\[
A^{\#}=C\cdot1+C\cdot q^{-2}+C\cdot q^{-1}=q^{-2}A.
\tag{27}
\]

Thus the perfect pairing visible on the punctured disc requires a nontrivial change of cusp lattice when dualized. Replacing the original physical pairing by (25), or replacing its lattice by (27), is an additional mathematical operation and needs its own source-compatible comparison.

## The remaining source requirement

The exact order (5), the residue diagram (9), and the formal paired model (13)–(22) isolate the boundary of a Morita argument. Morita equivalence after puncturing gives no selected coefficient relation; retaining the entire cusp order and imposing projectivity still gives none. Adding ordinary perfect duality and the displayed vacuum/conformal Gram entries still gives none.

For the actual VOA carrier, the useful extra input would be an identity tying the selected evaluator to the original graded physical pairing and to actual current boundaries, strong enough to exclude the formal freedom in (20). A relation merely annihilated by \(\lambda_0\), an ordinary trace, or a punctured duality functor cannot do this. The coefficient functional \([q^n]\) and the physical cusp lattice must remain in that identity.
