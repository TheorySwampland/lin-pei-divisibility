# Divided curvature on a pairing layer

Author derivation, 2026-10-27, continuing from clean commit \(\mathtt{5d22ba2}\). The [entry](../ENTRY.md) was read in full. The accepted inputs are the [pairing layer](primary-radical-filtration.md#the-pairing-filtration), the actual [restricted coordinate action](tate-restricted-curvature.md#the-restricted-coordinate-action), and the preceding [residual conformal calculation](residual-restricted-virasoro.md). No ordinary stress functional or family divisibility scan is used.

The first divided restricted-power operators act on every actual higher pairing layer. Their mixed commutators retain the old ordinary Virasoro action. The modes with indices \(2,-2\) supply an integral divided \(\mathfrak{sl}_2\) action and a second actual restricted \(\mathfrak{sl}_2\) action on the whole layer. An explicit Casimir projector gives the secondary Cartan correction and retains the full original critical rank in two actual sectors. A finite stable radical filtration additionally supplies a complete divided action on their highest multiplicity spaces, including the length-two strings omitted by a selected \(3\)-homology.

No divisibility conclusion is asserted. The resulting decomposition and filtration are stable under this divided \(\mathfrak{sl}_2\), not under every old state mode. The exact critical-rank formula below involves regular and Steinberg sectors in neighboring deflated grades.

## Integral operator and layer action

Let \(M\subset V_K\) be the supplied coordinate-stable order over a DVR \(R\) above three, with uniformizer \(\pi\), normalized invariant form \(B\), dual \(N=M^\#\), and residue field \(k\). Write

\[
F^s=M\cap\pi^sN,\qquad
G_s=F^s/(F^{s+1}+\pi F^{s-1}),\qquad
F^{-1}=M.
\tag{1}
\]

Under the hypothetical failure \(3\nmid n\dim V_n\), the accepted trace-Casimir argument gives

\[
(G_s)_n=0\quad(s<e),\qquad
\dim V_n=\sum_{s\ge e}\dim_k(G_s)_n,
\qquad e=v_\pi(3).
\tag{2}
\]

Each individual grade has only finitely many nonzero \(G_s\). No global bound on the pairing conductor is needed for (2).

Put

\[
\delta_m=
\begin{cases}
1,&3\mid m,\\
0,&3\nmid m,
\end{cases}
\qquad
B_m=\frac{L_m^3-\delta_mL_{3m}}3.
\tag{3}
\]

The accepted coordinate theorem proves
\(L_m^3-\delta_mL_{3m}\in3\operatorname{End}_R(M)\), modulo the rational prime even over a ramified DVR. Thus (3) is an actual integral operator. Its adjoint is

\[
B_m^\dagger=B_{-m}.
\tag{4}
\]

Consequently it preserves both \(M\) and \(N\), hence every \(F^s\) and the denominator in (1). The \(B_m\) therefore act on every \(G_s\), with degree \(-3m\), and are adjoint under the perfect layer form \(b_s=\pi^{-s}B\bmod\pi\). This descent does not divide a residue-field operator by three.

In particular, with \(H=L_0\),

\[
B_0|_{(G_s)_a}=\frac{a^3-a}{3}I.
\tag{5}
\]

This reads more than the ordinary conformal eigenvalue \(a\bmod3\). The ordinary \(H\) itself still acts by \(a\), and acts by the unit \(n\) on the critical grade.

For \(3\nmid m\), the integral coordinate flow also gives \(L_m^j/j!\). It follows that

\[
B_m^3=\frac{9!}{27}\frac{L_m^9}{9!}
=13440\frac{L_m^9}{9!}=0
\quad\text{on }G_s.
\tag{6}
\]

This is an operator identity on the layer, with the ninth distribution supplied before reduction.

## Mixed ordinary commutator

Write the original central term as

\[
C_m=2n(m^3-m),\qquad
[L_m,L_r]=(m-r)L_{m+r}+C_m\delta_{m+r,0}I.
\tag{7}
\]

Every \(C_m\) is divisible by three. Define integral integers and scalars

\[
\alpha_{m,r}
=\frac{r(m^2-r^2)-\delta_m(3m-r)}3,
\qquad
\beta_{m,r}
=\frac{-r(m-r)C_m-\delta_m C_{3m}}3
\,\delta_{3m+r,0}.
\tag{8}
\]

The numerator of \(\alpha_{m,r}\) is divisible by three: when \(3\nmid m\), reduce \(m^2\) to one; when \(3\mid m\), reduce it to zero and retain the second summand. The integrality of \(\beta_{m,r}\) follows directly from \(3\mid C_m,C_{3m}\).

The identity
\([A^3,Y]=3[A,Y]A^2+3[A,[A,Y]]A+[A,[A,[A,Y]]]\)
gives the exact characteristic-zero formula

\[
\begin{aligned}
[B_m,L_r]
={}&(m-r)L_{m+r}L_m^2
-r(m-r)L_{2m+r}L_m
+\alpha_{m,r}L_{3m+r}\\
&+C_m\delta_{m+r,0}L_m^2
+(m-r)C_m\delta_{2m+r,0}L_m
+\beta_{m,r}I .
\end{aligned}
\tag{9}
\]

All terms act on the same actual lattice. The scalar \(\beta_{m,r}\) is zero modulo three. Indeed it is supported at \(r=-3m\), where it equals

\[
4m^2C_m-\delta_mC_{3m}/3.
\]

The first term is divisible by three, and
\(C_{3m}/3=2n(9m^3-m)\); the second term is divisible by three whenever \(\delta_m=1\). Thus on each \(G_s\),

\[
\boxed{
[B_m,L_r]
=(m-r)L_{m+r}L_m^2
-r(m-r)L_{2m+r}L_m
+\alpha_{m,r}L_{3m+r}.
}
\tag{10}
\]

This is generally nonzero. It is an explicit polynomial in the retained ordinary operators, rather than an assertion that the \(B_m\) commute with the radical action. The first secondary central term occurs in a divided–divided commutator.

## An actual divided sl2 algebra

Use the modes

\[
E=L_2,\qquad F=L_{-2},\qquad H=L_0,
\qquad
e_0=E/2,\quad f_0=-F/2,\quad h_0=-H-3n.
\tag{11}
\]

The original characteristic-zero Virasoro brackets give exactly

\[
[e_0,f_0]=h_0,\qquad
[h_0,e_0]=2e_0,\qquad
[h_0,f_0]=-2f_0.
\tag{12}
\]

Both root divided sequences \(e_0^{(j)}=e_0^j/j!\) and \(f_0^{(j)}=f_0^j/j!\) are actual coordinate operators. The Cartan distributions \(\binom{h_0}{j}\) act on old grade \(a\) by the integral integer \(\binom{-a-3n}{j}\). They and their adjoints preserve (1). The characteristic-zero divided \(\mathfrak{sl}_2\) identities consequently give an action of the integral Kostant divided-power algebra on \(M\), and its reduction on every \(G_s\).

This formulation uses supplied operators and their identities. It does not assert that the infinite positive-energy space is a rational, locally finite representation of the full algebraic group \(\mathrm{SL}_2\).

The first ordinary restricted algebra acting on \(G_s\) is

\[
u=
k\langle e_0,f_0,h_0\rangle/
\bigl(\text{relations (12)},\ e_0^3,\ f_0^3,\ h_0^3-h_0\bigr).
\tag{13}
\]

It has its usual \(27\)-element PBW basis
\(f_0^a h_0^b e_0^c\), \(0\le a,b,c<3\). The degree shifts of \(e_0,f_0,h_0\) are \(-2,+2,0\), respectively. In this first restricted algebra \(h_0=-H\). The summand \(-3n\), invisible there, is retained by the higher Cartan distributions.

Let

\[
b_+=B_2=E^3/3,\qquad b_-=B_{-2}=F^3/3.
\tag{14}
\]

The exact divided \(\mathfrak{sl}_2\) commutator is

\[
[b_+,b_-]
=-256\left(
f_0^{(2)}(h_0-4)e_0^{(2)}
+f_0\binom{h_0-2}{2}e_0
+\binom{h_0}{3}
\right).
\tag{15}
\]

It follows either by expanding (12), or by the three terms with \(j=1,2,3\) in

\[
e_0^{(3)}f_0^{(3)}
=\sum_{j=0}^3
f_0^{(3-j)}
\binom{h_0-6+2j}{j}
e_0^{(3-j)}.
\]

Every distribution in (15) is integral. Reducing it and using
\(\binom{-H-3n}{3}\equiv\binom{-H}{3}-n\pmod3\) gives the useful full-layer identity

\[
\boxed{
[b_+,b_-]
=F^2(H+1)E^2
+2F H(H+2)E
-\binom{-H}{3}+nI .
}
\tag{16}
\]

The binomial is the diagonal integer-valued operator, not a residue-field factorial expression. The two ordinary return operators in (16) remain on an arbitrary layer. Its scalar \(n\) is the retained secondary central contribution.

## Secondary action on the whole layer

Set \(A=FE\) and

\[
\Omega=H^2+H-A,\qquad P=\Omega^2.
\tag{16a}
\]

This is the reduction of the integral Casimir
\(h_0^2+2h_0+4f_0e_0\), so it commutes with every supplied divided \(\mathfrak{sl}_2\) operator. The restricted relations give

\[
0=F^3E^3=A(A-H-1)(A+H).
\]

On the three \(H\)-eigenspaces this proves
\(\Omega^2(\Omega+1)=0\), and hence \(P^2=P\). The operator is self-adjoint. Thus

\[
G_s=R_s\perp S_s,\qquad
R_s=(1-P)G_s,\quad S_s=PG_s
\tag{16b}
\]

is an actual orthogonal decomposition into nondegenerate graded spaces, preserved by every divided operator in (11). The projector \(P\) selects the restricted type \(L_2\); \(R_s\) is the regular block containing types \(L_0,L_1\).

Let \(\epsilon_r=1-(H-r)^2\), \(r=0,1,2\), be the old weight-residue projectors, and set \(X=[b_+,-b_-]\). In (16), move the intermediate \(H\)'s to the right and use
\(F^2E^2=A^2-(H+1)A\).
The two ordinary return terms equal
\(\epsilon_1(P-1)-\epsilon_2P\). Consequently

\[
\boxed{
X=\binom{-H}{3}-n
+\epsilon_1(1-P)+\epsilon_2P .
}
\tag{16c}
\]

The ordinary radical action has become the explicit Casimir correction in (16c); it has not been set to zero.

Since \(b_\pm\) shift the old grade by \(\mp6\), they commute with \(\epsilon_r\) and \(P\). The diagonal binomial shifts by \(+2\) or \(-2\), respectively. Therefore

\[
[X,b_+]=2b_+,\qquad
[X,-b_-]=-2(-b_-),\qquad
X^3=X,\qquad b_\pm^3=0.
\tag{16d}
\]

The cubic identity for \(X\) also follows directly from (16c): its diagonal part is \(\mathbb F_3\)-valued and its remaining commuting summands are idempotents. This proves a second restricted \(\mathfrak{sl}_2\) action on the entire layer.

Its actual energy \(J\), characterized by \(X=-J-n\), is as follows:

| Old grade \(h\) | On \(R_s\) | On \(S_s\) |
| --- | --- | --- |
| \(h\equiv0\pmod3\) | \(J=h/3\) | \(J=h/3\) |
| \(h\equiv1\pmod3\) | \(J=(h-1)/3\) | \(J=(h+2)/3\) |
| \(h\equiv2\pmod3\) | \(J=(h+1)/3\) | \(J=(h-2)/3\) |

Each row and sector is stable under \(b_\pm\), which shift \(J\) by \(\mp2\). In particular, the critical space itself is retained as the literal direct sum \(R_{s,n}\oplus S_{s,n}\).

There is also an established unital extension to the whole distribution algebra: [Lonergan, *A strong splitting of the Frobenius morphism on the algebra of distributions of SL2*, Theorem 1](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2019/0026/0006/MRL-2019-0026-0006-a009.pdf) gives, in odd characteristic, an algebra section sending \(e_0^{(3^j)},f_0^{(3^j)}\) to \(e_0^{(3^{j+1})},f_0^{(3^{j+1})}\). Its first Cartan image is exactly \(X\). These algebra identities act on our supplied module without a rational-representation hypothesis. The section is not a toral map: its higher Cartan images must not be replaced automatically by the naive diagonal binomials. The direct whole-sector conclusion used here is (16c)–(16d). The highest-space construction below separately proves a full divided action with its stated Cartan weights.

## Selected homology and its omitted string

The ordinary operator \(E\) satisfies \(E^3=0\). At old weight \(a\), define

\[
\mathsf H_E^1(a)=
\frac{\ker(E:G_a\to G_{a-2})}
{\operatorname{im}(E^2:G_{a+4}\to G_a)},
\qquad
\mathsf H_E^2(a)=
\frac{\ker(E^2:G_a\to G_{a-4})}
{\operatorname{im}(E:G_{a+2}\to G_a)}.
\tag{17}
\]

Here \(G=G_s\) is fixed. Direct reduction of the divided brackets gives

\[
[E,b_-]=F^2(H+2),\qquad
[E^2,b_-]=2F^2HE+2F(H+1)(H+2).
\tag{18}
\]

Thus \(b_\pm\) descend to \(\mathsf H_E^1(a)\) when \(a\equiv1\pmod3\), and to \(\mathsf H_E^2(a)\) when \(a\equiv2\pmod3\). For the first claim, the first commutator is zero on the numerator and the second is zero on the old-weight-\(a+4\equiv2\) preimages of the denominator. The second claim uses these same two statements in the opposite order.

On those carriers, the two ordinary terms in (16) are zero, so

\[
[b_+,b_-]=n+\lceil a/3\rceil.
\tag{19}
\]

This alone does not retain the critical rank. A concrete omitted string already occurs in \(G_e\). The class \(\bar\omega\) at weight two is nonzero and satisfies

\[
E\bar\omega=0,\qquad
E(F\bar\omega)=2\bar\omega,\qquad
F^2\bar\omega=0.
\tag{20}
\]

The first equality uses \((G_e)_0=0\). The second is the actual integral identity
\(L_2L_{-2}^2\mathbf1=(c+8)\omega\).
For the third,
\(L_{-2}^3\mathbf1=3u\), and \(3u\) has zero class in \(G_e\):
if \(3=\varepsilon\pi^e\), then
\(3u=\pi(\varepsilon\pi^{e-1}u)\in\pi F^{e-1}\).
In particular \(F\bar\omega\ne0\).

This length-two string has its bottom at weight two. It disappears from \(\mathsf H_E^2(2)\), since \(\bar\omega\) is an \(E\)-image. It survives in \(\mathsf H_E^1(2)\): its layer norm is a unit, whereas \(F^2\bar\omega=0\) makes it orthogonal to every \(E^2\)-image. This is outside the selected stable residue class. There is therefore no replacement of (2) by only the two selected homologies in (19).

For completeness, the canonical maps

\[
\mathsf H_E^1(a)\longrightarrow\mathsf H_E^2(a)
\xrightarrow{\,E\,}\mathsf H_E^1(a-2)
\tag{21}
\]

form an exact sequence continuing in both directions. A length-one \(E\)-string is paired by the first map, a length-two string by the second map, and a length-three string contributes to neither homology. Thus omitted and projective strings both require additional bookkeeping.

## Finite filtration retaining every string

The three simple \(u\)-modules are

\[
L_\lambda=\operatorname{Sym}^{\lambda}(k^2),
\qquad \lambda=0,1,2,
\tag{22}
\]

of dimensions \(1,2,3\). This elementary classification is valid over \(k\) itself. The operator \(h_0\) is diagonalizable with eigenvalues in \(\mathbb F_3\), and \(e_0\) is nilpotent. A highest vector has one of the three weights; the relation
\(e_0 f_0^jv=j(\lambda-j+1)f_0^{j-1}v\)
then gives the corresponding simple quotient. Each is absolutely simple and has a one-dimensional highest line.

Let

\[
\mathfrak j=\operatorname{rad}u
=\bigcap_{\lambda=0}^2\operatorname{Ann}_u L_\lambda.
\tag{23}
\]

It is a homogeneous nilpotent ideal; \(\mathfrak j^{27}=0\) is a sufficient bound. Importantly, it is stable under every divided adjoint operation of the Kostant algebra. Indeed each module (22) is an actual polynomial \(\mathrm{SL}_2\)-module. Conjugation by either root group and by the torus preserves its annihilator in \(u\); comparison of coefficients gives stability under the divided adjoint distributions. This proves the same for their intersection and every ideal power. It avoids the false general assertion that every derivation of a finite-dimensional algebra preserves its Jacobson radical in characteristic three.

The Hopf identity

\[
D a=\sum_{(D)}(\operatorname{ad}D_{(1)})(a)\,D_{(2)}
\tag{24}
\]

now shows that every divided operator \(D\) preserves \(\mathfrak j^jG_s\). Consequently

\[
G_s\supseteq\mathfrak jG_s\supseteq\cdots
\supseteq\mathfrak j^{27}G_s=0
\tag{25}
\]

is an actual, finite, graded filtration stable under the full divided \(\mathfrak{sl}_2\) action, including \(b_\pm\) and the Cartan distributions. Its quotients

\[
Q_{s,j}=\mathfrak j^jG_s/\mathfrak j^{j+1}G_s
\tag{26}
\]

are semisimple \(u\)-modules. They need not be semisimple for the larger divided algebra. No stability of (25) under all other old Virasoro or VOA modes is asserted.

For any such \(Q\), identify its highest multiplicity space for \(L_\lambda\) with

\[
P_\lambda
=\{v\in Q:e_0v=0,\ h_0v=\lambda v,\
f_0^{\lambda+1}v=0\}.
\tag{27}
\]

The same formula makes sense before passing to (26), as
\(\operatorname{Hom}_u(L_\lambda,G_s)\). In (27), a vector of old weight \(a\) necessarily has

\[
a\equiv-\lambda\pmod3.
\tag{28}
\]

Both \(b_\pm\) preserve every \(P_\lambda\). For \(b_-\), use (18): when \(\lambda=0,1\), its right side vanishes because \(F^2v=0\); when \(\lambda=2\), the scalar \(a+2\) vanishes. The operator \(b_-\) commutes with \(F\). The operator \(b_+\) commutes with \(E\); its preservation of the extra \(F\)-kernel follows by the opposite bracket and \(Ev=0\). For \(\lambda=2\), the condition is the already valid \(F^3=0\).

This retains the omitted state in (20): \(\bar\omega\) is a highest vector of type \(\lambda=1\). The \(\lambda=2\) multiplicity retains the length-three simple strings that (17) discards.

## Actual secondary divided action

Regrade (27) by

\[
J=\frac{a+\lambda}{3}.
\tag{29}
\]

The grade is a nonnegative integer. Define operators on \(P_\lambda\) by restriction:

\[
\widehat e^{(r)}=e_0^{(3r)},\qquad
\widehat f^{(r)}=f_0^{(3r)},\qquad
\binom{\widehat h}{r}\big|_{(P_\lambda)_J}
=\binom{-J-n}{r}I.
\tag{30}
\]

These are actual operators. The high root divided powers preserve (27). For example,
\(e_0 f_0^{(3r)}v=f_0^{(3r-1)}(h_0-3r+1)v\).
For \(\lambda=2\), its scalar coefficient is zero; for \(\lambda=0,1\), the divided power \(f_0^{(3r-1)}\) factors, with a unit binomial coefficient, through \(f_0^{\lambda+1}v=0\). The opposite root condition is proved in the same divided identities, or directly in the two cases \(\lambda=0,1\); the case \(\lambda=2\) uses \(f_0^3=0\).

They satisfy the full divided \(\mathfrak{sl}_2\) relations. To verify the mixed relation on \(v\in P_\lambda\), expand

\[
e_0^{(3a)}f_0^{(3b)}v
=\sum_t
f_0^{(3b-t)}
\binom{h_0-3a-3b+2t}{t}
e_0^{(3a-t)}v.
\tag{31}
\]

Every term with \(3\nmid t\) vanishes because the last factor contains an ordinary positive power of \(e_0\). For \(t=3r\), Lucas reduction of the binomial coefficient gives exactly the mixed relation for (30), since the actual Cartan weight before deflation is

\[
-a_{\rm old}-3n=\lambda+3(-J-n).
\tag{32}
\]

The same Lucas calculation proves both root composition laws. Thus (30) is a genuine secondary divided action, not merely a scalar commutator.

Its first operators are particularly simple:

\[
\widehat e^{(1)}=b_+,\qquad
\widehat f^{(1)}=-b_-,\qquad
\widehat h=-J-n.
\tag{33}
\]

Indeed \(b_+=16e_0^{(3)}\) and \(b_-=-16f_0^{(3)}\) before reduction. The first restricted relations therefore include

\[
[b_+,b_-]=J+n,\qquad
b_\pm^3=0,\qquad
(-J-n)^3=-J-n.
\tag{34}
\]

Alternatively, (34) follows immediately from (16), since \(Ev=0\), and
\(\binom{-a}{3}\equiv-J\pmod3\) whenever \(a=3J-\lambda\), \(0\le\lambda\le2\). The ordinary return terms have vanished here for the proved highest-vector condition; they were not erased on \(G_s\).

## Exact critical-rank reconstruction

A simple \(L_\lambda\)-string with highest old weight \(a\) has weights
\(a,a+2,\ldots,a+2\lambda\). Thus (26)–(29) give the literal integer character identity

\[
\operatorname{ch}_{\mathbb Z}Q_{s,j}(z)
=\sum_{\lambda=0}^2
z^{-\lambda}(1+z^2+\cdots+z^{2\lambda})
\operatorname{ch}_{\mathbb Z}P_{s,j,\lambda}(z^3).
\tag{35}
\]

The negative powers in the displayed factors cause no negative state grade: for \(\lambda>0\), the corresponding multiplicity begins at \(J\ge1\). Every graded piece is finite.

Write the original critical parameter as \(n=3a+r\), \(r=1,2\). Applying (2), (25), and (35) at that exact grade gives

\[
\boxed{
\begin{aligned}
n=3a+1:\quad
\dim V_n
&=\sum_{s,j}\left(
\dim_k(P_{s,j,1})_a
+\dim_k(P_{s,j,2})_{a+1}
\right),\\
n=3a+2:\quad
\dim V_n
&=\sum_{s,j}\left(
\dim_k(P_{s,j,1})_{a+1}
+\dim_k(P_{s,j,2})_a
\right).
\end{aligned}
}
\tag{36}
\]

Only \(s\ge e\) contribute, and at the original grade \(n\) only finitely many \(s\) occur. There are at most \(27\) radical levels. The \(\lambda=0\) multiplicity contributes no critical rank. Formula (36) retains both short and length-three strings; it does not replace the rank by a quotient that has lost the conformal line.

There is an even more direct version using (16b)–(16d). Write \(\mathcal R_{s,r}\) and \(\mathcal S_{s,r}\) for the old residue-\(r\) parts of \(R_s,S_s\), regraded by the table following (16d). Then the same critical rank is

\[
\boxed{
\begin{aligned}
n=3a+1:\quad \dim V_n
&=\sum_s\left(
\dim_k(\mathcal R_{s,1})_a+
\dim_k(\mathcal S_{s,1})_{a+1}\right),\\
n=3a+2:\quad \dim V_n
&=\sum_s\left(
\dim_k(\mathcal R_{s,2})_{a+1}+
\dim_k(\mathcal S_{s,2})_a\right).
\end{aligned}
}
\tag{37}
\]

These are actual orthogonal sectors of the original layer, not homology quotients. They carry the secondary restricted action with Cartan \(-J-n\); (36) supplies a compatible sufficient refinement with a full divided action on highest multiplicities.

This is the achieved extension of the residual route. The actual higher pairing layers retain their ordinary radical action, acquire a secondary action with an explicit Casimir correction, and reconstruct the full selected rank through (37). Neither (34) nor (37) forces either selected sector dimension to be a multiple of three. The two summands occur at neighboring secondary grades and belong to different restricted blocks. A further operation relating those actual summands, or a compatible use of the remaining VOA modes, is needed for a universal contradiction.

The new finite checks compared (9) with 1815 direct Laurent-Witt operator calculations at zero central parameter, and compared (16), (16a), and (16c) with 2450 exact calculations in divided \(\mathfrak{sl}_2\) Verma bases. All comparisons passed. These are coefficient checks of the new universal identities; no VOA-family divisibility calculation or unchanged certificate was rerun.
