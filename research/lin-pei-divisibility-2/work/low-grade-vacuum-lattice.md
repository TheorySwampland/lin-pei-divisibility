# Low-grade vacuum lattice

Author derivation, 2026-10-25, continuing from commit 564cb86. The [entry](../ENTRY.md) was read in full. The actual vacuum Virasoro projection has no extra lattice glue through weight seven. At weight six the divided cubic enlarges the projected \(A\)-row by one factor of three, while the projected \(C\)-row remains the ordinary PBW lattice. In weight eight every possible extra projected class lies in one explicitly bounded cyclic quotient. Self-duality forces part of that glue when \(40n+1\) has sufficiently large valuation.

These are statements about the actual projected lattices, for every target in the standing conformal-line branch. The symbolic calculation uses the universal Virasoro commutator; it does not enumerate VOAs or test divisibility on a family. The inputs are the [bottom trace setup](nodal-bottom-trace.md), the [coordinate-stable radical quotient](saturated-virasoro-invariant.md), and [projected lattice duality](stress-projection-glue.md).

## Actual row bound

Work over the coefficient DVR \(S\) above three, with fraction field \(F\), uniformizer \(\varpi\), and

\[
c=24n,\qquad \kappa=12n,\qquad 3\nmid n,
\]
\[
A\subseteq L=L^\#\subseteq U=A^\#,\qquad
I=A\cap3U,\qquad C=L\cap3U.
\tag{1}
\]

The rational vacuum Virasoro summand is \(\mathcal W\), its orthogonal projection is \(\pi\), and \(\mathcal K=(\pi(A+C))_{>0}\). Assume \(V_2=F\omega\). Thus \(V_1=0\), and

\[
A_2=I_2=C_2=S\omega,\qquad B(\omega,\omega)=\kappa.
\tag{2}
\]

Let \(J\) be the integral orbit span of \(\omega\) under negative Virasoro modes and the supplied divided translations, including their finite compositions. All these operators preserve \(A\) and \(C\). Their invariant adjoints preserve \(A\) as well. Consequently

\[
\boxed{
J\subseteq A\cap C\cap\mathcal W,\qquad
B(J,\pi A)\subseteq\kappa S,\qquad
B(J,\pi C)\subseteq\kappa S.
}
\tag{3}
\]

For the \(A\)-bound, move the adjoint of a row-creating word onto the other state. Its degree-two output belongs to \(A_2=S\omega\). For the \(C\)-bound, use \(J\subseteq A\), \(C\subseteq3U\), and \(3S=\kappa S\). These arguments retain actual lattice membership and make no prior assumption that \(\pi\) preserves either row.

Every positive-weight ordinary vacuum PBW state belongs to \(J\). In fact,

\[
L_{-r}\mathbf1=T^{[r-2]}\omega\qquad(r\ge2),
\tag{4}
\]

and one can then apply the remaining negative modes. The divided translation in (4) is an actual supplied operation, rather than division of an arbitrary state by a factorial.

Write \(O_m\) for the \(S\)-span of the ordinary PBW basis of \(\mathcal W_m\), using partitions with all parts at least two. If its Gram matrix is \(\kappa H_m\) with \(H_m\in\operatorname{GL}(S)\), equation (3) and \(O_m\subseteq A_m\cap C_m\) immediately give

\[
\boxed{\pi A_m=\pi C_m=O_m.}
\tag{5}
\]

This deduction uses the actual row bound, not only a determinant calculation.

## Weight five

In the basis

\[
e_1=L_{-5}\mathbf1,\qquad e_2=L_{-3}L_{-2}\mathbf1,
\]

the scaled Gram matrix is

\[
H_5=\begin{pmatrix}
20&8\\
8&4(\kappa+3)
\end{pmatrix},
\qquad
\det H_5=16(5\kappa+11)\in S^\times.
\tag{6}
\]

Hence (5) holds in weight five. The same argument in weights two, three and four uses \(\omega,T\omega\), and the basis \(L_{-2}\omega,T^2\omega\). Their scaled Gram matrices are \(1\), \(4\), and

\[
\begin{pmatrix}
8+2\kappa&12\\
12&40
\end{pmatrix},
\qquad
\det=16(5\kappa+11).
\tag{7}
\]

All are unimodular at three.

## The unit line in weight six

Put

\[
j_1=L_{-6}\mathbf1,\quad
j_2=L_{-4}L_{-2}\mathbf1,\quad
j_3=L_{-3}^2\mathbf1,\quad
w=\frac{L_{-2}^3\mathbf1}{6}.
\tag{8}
\]

The negative coordinate flow supplies \(w\in A\). Define the actual lattice

\[
\Lambda_6=Sj_1+Sj_2+Sj_3+Sw.
\tag{9}
\]

Its Gram matrix is

\[
\begin{pmatrix}
35\kappa&10\kappa&36\kappa&8\kappa\\
10\kappa&2\kappa(5\kappa+8)&28\kappa&\kappa(3\kappa+8)\\
36\kappa&28\kappa&8\kappa(4\kappa+9)&10\kappa\\
8\kappa&\kappa(3\kappa+8)&10\kappa&
\kappa(\kappa+4)(\kappa+8)/6
\end{pmatrix}.
\tag{10}
\]

The last diagonal entry is the unit

\[
u=B(w,w)
=\frac{\kappa(\kappa+4)(\kappa+8)}6
=32n(3n+1)(3n+2)\in S^\times.
\tag{11}
\]

Orthogonalize the first three vectors against \(w\):

\[
j_i^\perp=j_i-\frac{B(j_i,w)}u\,w.
\tag{12}
\]

The coefficient in (12) belongs to \(\kappa S\), and

\[
\kappa w=2nL_{-2}^3\mathbf1\in J.
\]

Thus \(j_i^\perp\in J\), so their \(\kappa S\)-pairing bound against both projected rows survives the orthogonalization.

Let \(H_6^\perp\) be their Gram matrix divided by \(\kappa\). It has entries in \(S\), and its determinant is

\[
\det H_6^\perp
=\frac{16(4\kappa-1)(5\kappa+11)^2(7\kappa+34)}
{(\kappa+4)(\kappa+8)}
\in S^\times.
\tag{13}
\]

Every \(a\in\pi A_6\) pairs integrally with \(w\), since \(w\in A\) and \(A\subseteq U\). Its coordinates along \(j_i^\perp\) are integral by (3) and (13). Hence \(a\in\Lambda_6\). The reverse inclusion is actual, from (8). For \(a\in\pi C_6\), its \(w\)-coordinate instead belongs to \(3S\), because \(C\subseteq3U\).

Finally, \(\kappa/6=2n\) is a unit and the changes in (12) are multiples of \(3w\). Therefore

\[
O_6=\sum_i Sj_i^\perp+3Sw.
\]

We have proved the exact identities

\[
\boxed{
\pi A_6=\Lambda_6,\qquad
\pi C_6=O_6,\qquad
J_6=O_6.
}
\tag{14}
\]

In particular, the unit cubic line is already an actual coordinate state. It is not additional nonconformal projection glue.

## Weight seven

Use the ordinary PBW basis

\[
L_{-7}\mathbf1,\quad
L_{-5}L_{-2}\mathbf1,\quad
L_{-4}L_{-3}\mathbf1,\quad
L_{-3}L_{-2}^2\mathbf1.
\tag{15}
\]

Its scaled Gram matrix is

\[
H_7=
\begin{pmatrix}
56&12&44&60\\
12&20(\kappa+1)&36&16(\kappa+4)\\
44&36&8(5\kappa+12)&12(2\kappa+7)\\
60&16(\kappa+4)&12(2\kappa+7)&8(\kappa+4)(\kappa+6)
\end{pmatrix}.
\tag{16}
\]

It satisfies

\[
\det H_7
=512(4\kappa-1)(5\kappa+11)^2(7\kappa+34)
\in S^\times.
\tag{17}
\]

Thus

\[
\boxed{\pi A_7=\pi C_7=O_7.}
\tag{18}
\]

The first translated divided cubic does not enlarge this lattice:

\[
Tw=\frac12\left(
L_{-3}L_{-2}^2\mathbf1+
L_{-5}L_{-2}\mathbf1+
L_{-7}\mathbf1\right)\in O_7.
\tag{19}
\]

Equations (5), (14), and (18) show that \(\pi\) actually preserves both rows through weight seven, despite not doing so in general.

## The single possible glue direction in weight eight

Let \(\Lambda_8\) have the ordered basis

\[
\begin{gathered}
L_{-8}\mathbf1,\quad L_{-6}L_{-2}\mathbf1,\quad
L_{-5}L_{-3}\mathbf1,\quad L_{-4}^2\mathbf1,\\
L_{-4}L_{-2}^2\mathbf1,\quad
L_{-3}^2L_{-2}\mathbf1,\quad
w_4=\frac{L_{-2}^4\mathbf1}{24}.
\end{gathered}
\tag{20}
\]

All its vectors are actual \(A\)-states. Since \(\omega\in I\), \(I\) is an actual vertex ideal, and \(8\) is a unit in \(S\),

\[
8a=\omega_1a\in I_8\quad(a\in A_8),
\qquad A_8=I_8\subseteq C_8.
\tag{21}
\]

Therefore \(\Lambda_8\subseteq C_8\), and the projected positive row in this grade is

\[
\mathcal K_8=\pi(A_8+C_8)=\pi C_8.
\]

Pairing against the actual basis (20), using \(C\subseteq3U\), gives

\[
\boxed{\Lambda_8\subseteq\mathcal K_8\subseteq\kappa\Lambda_8^\#.}
\tag{22}
\]

Put \(H_8=\kappa^{-1}\operatorname{Gram}(\Lambda_8)\). Its entries lie in \(S\), and the universal determinant is

\[
\det H_8
=1024(36n+23)(40n+1)(42n+17)^2
(48n-1)^2(60n+11)^4.
\tag{23}
\]

The principal minor \(H_8^0\) on the first six rows has determinant

\[
\begin{aligned}
\det H_8^0
={}&4096(42n+17)(48n-1)(60n+11)^3\\
&{}\cdot(604800n^2+79320n-251)
\equiv2\pmod{3S}.
\end{aligned}
\tag{24}
\]

In particular this six-dimensional block is unimodular for every \(n\) under consideration. Orthogonalize \(w_4\) against it, using \((H_8^0)^{-1}\), and call the resulting actual vector \(z\). If \(\Lambda_8^0\) denotes the span of the first six vectors, then

\[
\Lambda_8=\Lambda_8^0\perp Sz,\qquad
B(z,z)=\kappa(40n+1)u_8,\qquad u_8\in S^\times.
\tag{25}
\]

Here \(u_8=\det H_8/((40n+1)\det H_8^0)\); equations (23)–(24) prove it is a unit. There are no denominator factors hidden in the orthogonalization.

Set

\[
a=40n+1,\qquad t=v_\varpi(a),\qquad e=v_\varpi(3).
\]

The upper quotient in (22) is now explicit:

\[
\boxed{\kappa\Lambda_8^\#/\Lambda_8\simeq S/aS.}
\tag{26}
\]

Every intermediate lattice has one possible enlargement direction. Thus there is an integer \(r\), depending on the actual model, such that

\[
\boxed{
\mathcal K_8=\Lambda_8^0\perp\varpi^{-r}Sz,
\qquad 0\le r\le t.
}
\tag{27}
\]

Self-duality supplies a lower bound too. Since \(3L\subseteq C\), every \(x\in\mathcal K_8^\#\subseteq\mathcal W_8\) satisfies \(B(3x,L_8)\subseteq S\), hence \(3x\in L_8\). Taking

\[
x=\frac{\varpi^r}{\kappa a u_8}z
\in\mathcal K_8^\#
\]

and using integrality of the norm on \(L_8\) gives

\[
0\le v_\varpi B(3x,3x)=e+2r-t.
\]

Consequently

\[
\boxed{
\max\left\{0,\left\lceil\frac{t-e}{2}\right\rceil\right\}
\le r\le t.
}
\tag{28}
\]

For \(n\equiv1\pmod3\), \(t=0\), so \(\pi A_8=\pi C_8=\Lambda_8\). For \(n\equiv2\pmod9\), \(t\ge2e\), and (28) forces a nonzero actual enlargement of \(\Lambda_8\). At other values of \(n\equiv2\pmod3\), the upper cyclic quotient is nonzero, but the argument does not force \(r>0\). No particular value of \(r\), and no equality with the full upper lattice, is asserted. In the resonant case this argument alone does not identify \((\mathcal B_c)_8\) with \(\Lambda_8\).

This recovers the arithmetic location of the earlier [weight-eight norm obstruction](stress-block-norm-obstruction.md) while giving a structural description of the entire possible projected glue in that grade.

## Consequence for the secondary source

Let \(\mathcal B_c\) be the actual coordinate-generated Virasoro algebra. It contains each displayed basis through weight seven. Since \(\mathcal B_c\subseteq A\cap\mathcal W\), the exact projection results prove

\[
\boxed{
\mathcal K_{\le7}=(\mathcal B_c)_{>0,\le7}.
}
\tag{29}
\]

The [coordinate-pair cancellation](nodal-homogeneous-saturation.md) states that actual \(v,w\in\mathcal B_c\) satisfying \(Pv=0\), \(Pw=-Dv\) have \(\mathcal E(v)\in3S\). Therefore a nonzero-source witness for the [full secondary-kernel criterion](full-nodal-character-lift.md) cannot have both \(v\) and its first compensator \(w\) supported through weight seven. This conclusion does not constrain the weight of the last compensator, because the coordinate-pair theorem does not need it.

At weight eight, any additional projected input is confined to the single direction (27). Showing how that actual direction interacts with \(P,D,G\) and the source remains a separate task. The forced existence of projection glue is not a nonzero-source kernel witness and is not a VOA counterexample.

The [symbolic certificate](low-grade-vacuum-lattice.py) verifies the displayed Gram determinants, the weight-six unit-line split, (19), and the unit minor (24). The actual membership, row bounds, lattice equality and self-duality argument are the derivations above.
