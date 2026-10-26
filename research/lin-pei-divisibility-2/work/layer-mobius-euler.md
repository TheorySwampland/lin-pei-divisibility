# Möbius Euler complex of the pairing layer

Author derivation, 2026-10-27, from clean commit \(\mathtt{5d22ba2}\). The [entry](../ENTRY.md) was read in full. This construction acts on the actual higher [pairing layers](primary-radical-filtration.md#the-pairing-filtration), including the layers carrying \(\dim V_n\). It does not make them modules for the form-radical quotient.

A canonical self-adjoint Möbius Casimir projector splits an explicit finite translation complex into pairs with actual inverses. Two adjacent truncations give a finite filtered Euler carrier with Euler characteristic exactly the critical rank. Its surviving boundary is identified, not cancelled. Both boundary parts admit actual Frobenius deflations of all divided Möbius operations, with integer grading on the Steinberg part and half-integer grading on the regular part. The regular part retains its square-zero Casimir.

## Actual filtration and operator

Let \(M\) be the coordinate-stable order over the DVR \(R\) above three, with uniformizer \(\pi\), residue field \(k\), pairing dual \(N\), and
\[
F^s=M\cap\pi^sN,\qquad G_s=F^s/(F^{s+1}+\pi F^{s-1}).
\tag{1}
\]
Set \(\bar M=M/\pi M\) and \(J^s=(F^s+\pi M)/\pi M\). Since \(F^s\cap\pi M=\pi F^{s-1}\),
\[
\operatorname{gr}_{J}^{s}\bar M=G_s.
\tag{2}
\]
Every finite block of grades has a finite filtration \(J\), because its Gram matrix has finitely many elementary divisors. No uniform all-grade conductor is needed below.

On \(\bar M\), each \(J^s\), and each \(G_s\), retain the actual operators
\[
T=L_{-1},\quad E=L_1,\quad H=L_0,\qquad
T^{(a)}=\frac{T^a}{a!},\quad E^{(a)}=\frac{E^a}{a!}.
\tag{3}
\]
The fractions denote supplied integral coordinate operators before reduction. They preserve (1), with \((T^{(a)})^\dagger=E^{(a)}\). In characteristic three,
\[
[E,T]=2H,\quad [H,T]=T,\quad [H,E]=-E,\qquad
T^3=E^3=0,\quad H|_{(G_s)_h}=hI.
\tag{4}
\]
The cubes follow from \(T^3=6T^{(3)}\) and \(E^3=6E^{(3)}\). No ordinary Virasoro mode has been set to zero.

Write \(G\) for \(\bar M\), a filtered subquotient, or one \(G_s\), with \(G_h=0\) for \(h<0\). Each \(G_s\) carries its accepted nondegenerate graded form \(b_s\).

## A canonical Casimir projector

The integral Möbius Casimir
\[
C_R=ET+TE-2H^2
\tag{5}
\]
commutes with \(E,T,H\) in characteristic zero, hence with all supplied divided powers and scaling distributions. Its reduction is
\[
C=ET+TE+H^2=H^2-H-TE,\qquad C^\dagger=C.
\tag{6}
\]
On grade \(h\), commutator induction gives
\[
E^3T^3=\prod_{j=0}^{2}\bigl((h+j)^2+(h+j)-C\bigr).
\tag{7}
\]
The values of \(x^2+x\) on \(\mathbb F_3\) are \(0,2,0\). Equations (4) and (7) give \(C^2(C+1)=0\), and therefore
\[
\boxed{P=C^2=P^2,\qquad
G=R_G\oplus S_G,\qquad R_G=\ker P,\quad S_G=\operatorname{im}P.}
\tag{8}
\]
This is an actual filtered direct sum, orthogonal on each \(G_s\). Both summands have nondegenerate graded forms. On \(R_G\), \(C^2=0\); on \(S_G\), \(C=2I\). The names regular block and Steinberg block refer to these explicit summands and require no semisimplicity assumption. The projector commutes with every divided Möbius operation.

The return formulas are
\[
TE=h^2-h-C,\qquad ET=h^2+h-C\quad\text{on }G_h,
\tag{9}
\]
and hence
\[
\boxed{
P|_{G_h}=
\begin{cases}
T^2E^2,&h\equiv1\pmod3,\\
E^2T^2,&h\equiv2\pmod3.
\end{cases}}
\tag{10}
\]
For instance \(E^2T^2=\prod_{j=0}^{1}((h+j)^2+(h+j)-C)\); at \(h\equiv2\) this is \(C^2\). The other formula follows similarly.

## Exact edge and its inverse

The regular block has the actual isomorphism
\[
\boxed{T:(R_G)_{3r+1}\xrightarrow{\cong}(R_G)_{3r+2},
\qquad T^{-1}=(2+C)E.}
\tag{11}
\]
Indeed the relevant returns are \(ET=TE=2-C\), and \((2-C)(2+C)=1\) on \(R_G\). This retains the square-zero part of \(C\).

The Steinberg block has the actual isometry
\[
\boxed{T^2:(S_G)_{3r+2}\xrightarrow{\cong}(S_G)_{3r+4},
\qquad (T^2)^{-1}=E^2.}
\tag{12}
\]
Both compositions are the identity by (10), and adjointness proves the isometry. Moreover
\[
T(S_G)_{3r+1}=0,\qquad T^2(R_G)_{3r+2}=0.
\tag{13}
\]
The first follows from (12) and \(T^3=0\). For the second, \(T^2v\) is \(T\)-closed of grade \(1\pmod3\). The commutator relations give \(T^2E^2(T^2v)=T^2v\), while (10) and \(P(R_G)=0\) make that vector zero.

Consequently the alternating sequence
\[
0\longrightarrow G_1\xrightarrow{T}G_2\xrightarrow{T^2}G_4
\xrightarrow{T}G_5\xrightarrow{T^2}G_7\xrightarrow{T}\cdots
\tag{14}
\]
is exact. The initial Steinberg space \(S_{G,1}\) is zero by \(P=T^2E^2\) and \(G_{-1}=0\). On the regular block the nonzero arrows are precisely (11), and on the Steinberg block they are precisely (12). Their inverses preserve \(J\). Thus the sequence is split with respect to the actual pairing filtration, and its associated graded is (14) on the \(G_s\).

Equivalently, the two specified slash quotients vanish:
\[
\frac{\ker(T:G_h\to G_{h+1})}
{\operatorname{im}(T^2:G_{h-2}\to G_h)}=0
\quad(h\equiv1),
\qquad
\frac{\ker(T^2:G_h\to G_{h+2})}
{\operatorname{im}(T:G_{h-1}\to G_h)}=0
\quad(h\equiv2).
\tag{15}
\]
This does not assert acyclicity of the translation three-complex in every residue class.

## Finite Euler carrier at the critical grade

Write \(w_{2r}=3r+1\) and \(w_{2r+1}=3r+2\). For \(n=w_N\), let \(\mathsf C_{\le n}(G)\) be (14) truncated after \(G_n\), with \(G_{w_i}\) in cohomological degree \(i\). Its only cohomology is at the last term:
\[
H^N\mathsf C_{\le n}(G)=
\begin{cases}
(R_G)_n,&n\equiv1,\\
(S_G)_n,&n\equiv2.
\end{cases}
\tag{16}
\]
The split pairs prove this assertion and retain its nonzero endpoint.

Let \(\operatorname{prev}(n)=w_{N-1}\), with the preceding complex zero if \(N=0\). Place the last term of each of \(\mathsf C_{\le n}\) and \(\mathsf C_{\le\operatorname{prev}(n)}\) in degree zero and take their direct sum, denoted \(\mathsf K_n(G)\). All state inputs have actual grades at most \(n\). Its two top boundaries identify with the two summands of \(G_n\): use \(T^2\) on the preceding boundary when \(n\equiv1\), and \(T\) when \(n\equiv2\). Hence
\[
\boxed{H^i\mathsf K_n(G)=0\ (i\ne0),\qquad
H^0\mathsf K_n(G)\cong G_n,\qquad
\chi_{\mathbb Z}(\mathsf K_n(G))=\dim_kG_n.}
\tag{17}
\]
The split contractions preserve \(J\). Therefore the filtration spectral sequence has no hidden differentials: its associated graded consists precisely of the complexes (17) for the \(G_s\). The contractions are not asserted to commute with every coordinate operator; this is an actual filtered carrier, not a full-coordinate-equivariant replacement.

Under the hypothetical failure \(3\nmid nD\), the accepted identity is
\[
D=\dim V_n=\sum_{s\ge e}\dim_k(G_s)_n,\qquad e=v_\pi(3).
\tag{18}
\]
Only finitely many \(s\) occur in grades at most \(n\). Summing (17) gives a genuine finite Euler characteristic \(D\), with homology the original critical layers. It does not make \(D\) the Euler characteristic of an acyclic complex.

The surviving boundary has an exact integer dimension formula. Set
\[
d_h=\dim G_h,\qquad s_h=\dim(S_G)_h,\qquad r_h=\dim(R_G)_h.
\]
Then (11)–(13) imply
\[
r_{3r+1}=r_{3r+2},\qquad s_{3r+1}=s_{3r-1},\qquad s_1=0,
\]
so
\[
\boxed{s_{3r+2}=\sum_{j=0}^{r}(d_{3j+2}-d_{3j+1})
=\operatorname{rank}_k(T^2:G_{3r+2}\to G_{3r+4}).}
\tag{19}
\]
The actual critical term is \(d_n=r_n+s_n\). Neither summand is forced to be divisible by three. Formula (19) identifies the endpoint lost by treating a truncated version of (14) as acyclic.

## Actual Steinberg deflation

For one actual layer put
\[
A_{s,q}=(S_{G_s})_{3q-1}\quad(q\ge1),\qquad A_{s,q}=0\quad(q\le0).
\tag{20}
\]
Ordinary \(E\) annihilates this subspace. Indeed \(E^3=0\), whereas \(E^2:(S_{G_s})_{3q-2}\to(S_{G_s})_{3q-4}\) is an isomorphism by (12); thus \(E^2(Ea)=0\) forces \(Ea=0\). The three spaces of old grades \(3q-1,3q,3q+1\) are isometric via \(T,T^2\), using (9) with \(C=2\). Thus (20) retains exactly one copy of each actual Steinberg multiplicity.

Define supplied operators
\[
\widetilde T^{(j)}=T^{(3j)},\qquad
\widetilde E^{(j)}=E^{(3j)},\qquad
\widetilde H|_{A_{s,q}}=qI.
\tag{21}
\]
They preserve \(A_s\). Positive divided powers preserve \(\ker E\). For the negative powers use the integral identity
\[
[E,T^{(b)}]=T^{(b-1)}(2H+b-1).
\tag{22}
\]
At \(b=3j\) and old weight \(h=3q-1\), its coefficient is \(3(2q+j-1)\), so it vanishes after reduction. The Casimir projector already commutes with these operators. Their new degree shifts are \(j\) and \(-j\).

All mixed divided Möbius relations descend as well. The integral formula is
\[
E^{(a)}T^{(b)}
=\sum_{j=0}^{\min(a,b)}
T^{(b-j)}
\binom{2H+a+b-j-1}{j}
E^{(a-j)}.
\tag{23}
\]
On \(A_s\), \(E^{(r)}=0\) if \(3\nmid r\), since \(E E^{(r-1)}=rE^{(r)}\) and \(Ea=0\). Thus for \(a=3A,b=3B\), only \(j=3J\) survives. After the rightmost positive operator acts on an input of old weight \(3q-1\), the binomial upper entry is \(3(2q-A+B+J-1)\). Lucas reduction gives exactly
\[
\boxed{\widetilde E^{(A)}\widetilde T^{(B)}
=\sum_{J=0}^{\min(A,B)}
\widetilde T^{(B-J)}
\binom{2\widetilde H+A+B-J-1}{J}
\widetilde E^{(A-J)}.}
\tag{24}
\]
The separate divided composition laws follow from Lucas too. In particular
\[
[\widetilde E,\widetilde T]=2\widetilde H,\qquad
\widetilde T^3=\widetilde E^3=0.
\tag{25}
\]
The cubes use \(T^{(3)3}=1680T^{(9)}\) and its positive counterpart. The inherited form is nondegenerate in every new grade and satisfies
\((\widetilde T^{(j)})^\dagger=\widetilde E^{(j)}\).

This is an actual divided Möbius module on a specified part of each higher pairing layer. It is not a vertex algebra and has no supplied vacuum. Modes outside the Möbius algebra can fail to preserve \(P\), so no full Virasoro action on (20) is inferred.

For \(B_{s,r}=(R_{G_s})_{3r+1}\), the critical rank decomposes exactly as
\[
\boxed{\begin{aligned}
\dim_k(G_s)_{3r+1}&=\dim_k B_{s,r}+\dim_k A_{s,r},\\
\dim_k(G_s)_{3r+2}&=\dim_k B_{s,r}+\dim_k A_{s,r+1}.
\end{aligned}}
\tag{26}
\]
Unlike the form-radical quotient, this calculation has retained the complementary regular contribution.

## Actual regular deflation

The whole regular space \(B_{s,r}=(R_{G_s})_{3r+1}\), including its square-zero \(C\), also admits full divided Möbius deflation. Retain
\[
\widehat T^{(j)}=T^{(3j)},\qquad
\widehat E^{(j)}=E^{(3j)},\qquad
\widehat H|_{B_{s,r}}=(r+\tfrac12)I.
\tag{26a}
\]
These operators preserve the actual regular block and the weight residue. Its new absolute grading is \(r+\tfrac12\), not \(r\); \(2\widehat H\) has the integral weight \(2r+1\). The original form remains nondegenerate with \((\widehat T^{(j)})^\dagger=\widehat E^{(j)}\), and \(C^2=0\) still acts as a commuting self-adjoint endomorphism.

To prove the full mixed relation, use (23) with \(a=3A,b=3B\) on a vector of old weight \(3r+1\), and separate its terms by \(j\bmod3\).

* For \(j=3J\), the binomial upper entry, after the rightmost positive operator acts, is \(3(2r-A+B+J)+1\). Lucas reduction gives \(\binom{2r-A+B+J}{J}\), exactly the coefficient for the new weight \(r+\tfrac12\).
* For \(j=3J+1\), write \(a'=A-J-1\), \(b'=B-J-1\). The remaining divided exponents are \(3a'+2,3b'+2\). Their Lucas-unit factorizations reduce the return to \(T^{(2)}E^{(2)}=T^2E^2=P=0\) on an intermediate regular vector of grade \(1\pmod3\).
* For \(j=3J+2\), the binomial upper entry is \(3(2r-A+B+J+1)\). Its last ternary digit is zero while the lower entry has last digit two, so this coefficient vanishes.

Only the first class survives. Thus
\[
\boxed{\widehat E^{(A)}\widehat T^{(B)}
=\sum_{J=0}^{\min(A,B)}
\widehat T^{(B-J)}
\binom{2\widehat H+A+B-J-1}{J}
\widehat E^{(A-J)}.}
\tag{26b}
\]
The separate divided laws follow as before. In particular
\[
[\widehat E,\widehat T]|_{B_{s,r}}=(2r+1)I,
\qquad \widehat T^3=\widehat E^3=0.
\tag{26c}
\]
This is a statement on the entire regular block at the specified grades, not just its semisimple quotient.

The edge \(T:B_{s,r}\to(R_{G_s})_{3r+2}\) also intertwines every retained third-index divided operation. Negative operators commute with \(T\). In the positive commutator \([E^{(3a)},T]\), its scalar factor after the rightmost operator acts is \(2h-3a+1\), which is zero in \(k\) for old \(h\equiv1\). Thus the paired critical grade \(3r+2\) carries the same half-integer grading \(r+\tfrac12\).

Equations (24) and (26b) give full divided Möbius modules for both boundary terms in (26). They do not supply compatibility with \(L_{\pm2}\), other Virasoro modes, or arbitrary state modes: those operators may exchange the old Casimir blocks. That exchange is not removed by either contraction.

## Actual critical contraction and remaining extension

The projector splits the actual layer Casimir. Contract the accepted bilinear OPE map \(\widetilde K_s\) separately with the nondegenerate coevaluations of \((R_{G_s})_n\) and \((S_{G_s})_n\), obtaining \(c_{s,R}\) and \(c_{s,S}\). Then
\[
c_s=c_{s,R}+c_{s,S},
\tag{27}
\]
\[
\langle c_{s,R},\bar w\rangle
=\operatorname{Tr}_{(G_s)_n}((1-P)o_n(w)),
\qquad
\langle c_{s,S},\bar w\rangle
=\operatorname{Tr}_{(G_s)_n}(Po_n(w)).
\tag{28}
\]
These are the traces of the two diagonal compressions; \(o_n(w)\) need not preserve the blocks. The full holomorphic relation remains
\[
\sum_s(c_{s,R}+c_{s,S})=\bar\kappa_n.
\tag{29}
\]
For the old conformal vector, \(o_n(\omega)=nI\), so the two contributions are exactly \(nr_n\) and \(ns_n\). Neither (14) nor (24) kills them.

A finite Euler carrier and actual divided deflations of both boundary parts are therefore available without a better model. The required congruence still needs control of the operations exchanging the two old Casimir blocks, or cancellation of their combined contraction in (29). Factoring the critical modules through the form-radical quotient, or dropping the endpoint of (14), would erase that unresolved contribution.

The new finite check covered 1417 operator or coefficient comparisons, including the Casimir and boundary identities on three nine-dimensional restricted \(\mathfrak{sl}_2\) projectives with a nonzero nilpotent regular Casimir, and the Steinberg divided identities on integral divided-module coefficients. A further 9009 coefficient comparisons for (26b) covered all three ternary classes of its summation index, including negative upper binomial entries. All passed. These are checks of the new algebraic formulas, not VOA-family divisibility tests or an audit of unchanged results.
