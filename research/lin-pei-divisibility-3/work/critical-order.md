# Obstruction to a universal critical self-dual order

The critical-grade self-duality route is strictly stronger than Lin–Pei divisibility. There are actual strongly rational holomorphic VOAs of central charge \(24n\), satisfying the stronger congruence \(24\mid\dim V_n\), for which **no integral seed order with the specified divided Möbius stability can be self-dual in grade \(n\)**. The obstruction occurs at both relevant primes on the branches \(p\nmid n\), and its depth is unbounded among these VOAs.

This is a counterexample to a proposed universal intermediate construction, not to Lin–Pei. The proof uses one symbolic permutation-orbifold construction to test that construction; it is not a scan of VOA families. A second result identifies an intrinsic scalar contraction whose integrality is exactly the desired divisibility, without choosing an integral order. Its integrality remains unproved in general. These are author derivations, not independently reviewed results.

## The precise integral premise

Let \(R\) be a characteristic-zero DVR with fraction field \(K\), uniformizer \(\pi\), and residue characteristic \(p\in\{2,3\}\). Assume the VOA and its normalized invariant bilinear form \(B\), with \(B(\mathbf1,\mathbf1)=1\), are defined over \(K\). A seed order here means a graded \(R\)-lattice \(S=\bigoplus S_r\) that contains the vacuum, is closed under all modes, has \(B(S,S)\subset R\), and is preserved by

\[
T^{[a]}=L_{-1}^{a}/a!,\qquad L_1^{[a]}=L_1^a/a!.
\tag{1}
\]

The divided positive operators in (1) are an explicit premise. Ordinary mode closure alone is not substituted for it. This is the same coordinate-stability premise as the [pinned seed comparison](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0001-lin-pei-divisibility/attempt/20261027-selected-source/work/seed-critical-gram-transfer.md), reached from the supplied [continuation result](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0001-lin-pei-divisibility/attempt/20261027-selected-source/output/result.md).

For \(P=S_n\), write

\[
\delta_n=\min\{d\ge0:\pi^dP^\#\subset P\}.
\]

Similarly let \(\delta_1\) be the inverse-Gram conductor of \(J=S_1\). These numbers refer to the seed pairing. They are not the magnetic top conductor of the inherited charged construction.

## An intrinsic lower bound from the current algebra

Write \(\kappa(x,y)\mathbf1=x_1y\) on \(V_1\); thus \(\kappa=-B|_{V_1}\). Suppose a simple ideal \(\mathfrak g_i\subset V_1\) has level \(k_i\) and dual Coxeter number \(h_i^\vee\), in the normalization in which long roots have squared length two. Then every seed order satisfying (1) obeys

\[
\boxed{
\delta_n\ge
\max\left(0,\ \max_i\left\{-v_\pi\!\left(\frac{2h_i^\vee}{k_i}\right)\right\}-v_\pi(n)\right).
}
\tag{2}
\]

In particular, if \(p\nmid n\), critical self-duality requires \(2h_i^\vee/k_i\in R\) for every simple Lie ideal of the current algebra.

To prove the current part of (2), choose a basis of \(J\). Mode closure makes every adjoint matrix integral, so the matrix \(H\) of the Killing form is integral. If \(G\) is the matrix of \(\kappa\), then

\[
C=G^{-1}H,\qquad \pi^{\delta_1}C\in\operatorname{Mat}(R).
\tag{3}
\]

On \(\mathfrak g_i\), the operator \(C\) is the scalar \(2h_i^\vee/k_i\): the Killing form is \(2h_i^\vee\) times the normalized form, whereas \(\kappa\) is \(k_i\) times that form. See the normalization at the start of Section 6 of [van Ekeren–Möller–Scheithauer](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/orbifolds.pdf). Thus \(\pi^{\delta_1}2h_i^\vee/k_i\) is an eigenvalue of an integral matrix. It belongs to \(K\) and is integral over the integrally closed ring \(R\), so it belongs to \(R\). Consequently

\[
\delta_1\ge -v_\pi(2h_i^\vee/k_i).
\tag{4}
\]

This argument does not require the chosen lattice to split along the simple ideals.

For the passage from grade one to grade \(n\), the actual integral maps are

\[
E=T^{[n-1]}:J\longrightarrow P,\qquad
F=L_1^{[n-1]}:P\longrightarrow J.
\]

Every current is quasiprimary. The Möbius relation and invariant-form adjunction give

\[
FE=nI_J,\qquad E^\dagger=F.
\tag{5}
\]

If \(G_1,G_n\) are the matrices of \(B\) on the two original lattices, then

\[
G_1^{-1}=\frac1n F G_n^{-1}F^{\mathsf T},\qquad
\delta_1\le\delta_n+v_\pi(n).
\tag{6}
\]

These are the inherited Hasse comparison identities, with their original integral maps and scalar \(n\). Combining (4) and (6) proves (2). When \(p\nmid n\), \(EF/n\) is an integral self-adjoint idempotent and \(P=EJ\perp\ker F\); thus a perfect \(P\) really would force a perfect current lattice. No perfectness in other grades has been assumed.

## An actual construction with arbitrarily deep obstruction

Let

\[
W=V_{E_8}^{\otimes3},\qquad c_W=24,\qquad Z_W=j,
\]

and let \(g\) cyclically permute the \(m\) tensor factors of \(W^{\otimes m}\), where \(m\ge2\). If \(d=\gcd(i,m)\), the permutation \(g^i\) has \(d\) cycles of length \(\ell=m/d\). The [Barron–Dong–Mason construction](https://arxiv.org/html/math/9803118v1), Theorem 3.8 and its \(L_g(0)\) formula, together with Theorem 5.4 for disjoint cycles, gives the lowest twisted weight

\[
\rho_i=d\frac{24}{24}\left(\ell-\ell^{-1}\right)
=m-\frac{d^2}{m}.
\tag{7}
\]

For \(0<i<m\), \(d\le m/2\), so

\[
\rho_i\ge3m/4>1.
\tag{8}
\]

For the generator, the cyclic type is

\[
t=m^2\rho_1=m^3-m\equiv0\pmod m.
\tag{9}
\]

The type convention and the cyclic extension theorem are those of [van Ekeren–Möller–Scheithauer, Section 5 and Theorem 5.16](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/orbifolds.pdf). All their positivity hypotheses hold: nontrivial twisted sectors satisfy (8), and a nontrivial eigenspace in the untwisted sector cannot contain the unique weight-zero vacuum. Hence the magnetic cyclic extension

\[
B_m=(W^{\otimes m})^{\operatorname{orb}(\langle g\rangle)}
\]

is a simple, rational, \(C_2\)-cofinite, self-contragredient, holomorphic VOA of CFT type and central charge \(24m\). The term “magnetic” specifies the isotropic subgroup \(\{(i,0)\}\) in the type-zero labeling; it does not impose an arithmetic lattice.

Equation (8) also proves that no added twisted summand contributes to weight one. Consequently

\[
(B_m)_1=(W^{\otimes m})_1^{\langle g\rangle}
\cong (E_8)_m^{\oplus3}.
\tag{10}
\]

Indeed the fixed current is \(Jx=\sum_{r=1}^m x^{(r)}\), and its literal products are

\[
(Jx)_0(Jy)=J[x,y],\qquad
(Jx)_1(Jy)=m\kappa_W(x,y)\mathbf1.
\tag{11}
\]

The first formula identifies the diagonal Lie algebra without rescaling the bracket; the second makes its affine level exactly \(m\).

Now put

\[
V^{(m)}=B_m\otimes W,\qquad n=m+1.
\tag{12}
\]

This is again in the exact target class, and

\[
V^{(m)}_1\cong (E_8)_m^{\oplus3}\oplus(E_8)_1^{\oplus3}.
\tag{13}
\]

Since \(h^\vee(E_8)=30\), the intrinsic operator \(\kappa^{-1}\operatorname{Kill}\) has eigenvalue \(60/m\). Choose \(m=p^a\), and write \(e=v_\pi(p)\). Then \(p\nmid n\), and (2) gives

\[
\boxed{
\delta_n\ge e\max\{0,a-v_p(60)\}.
}
\tag{14}
\]

Thus the minimum possible critical conductor among all seed orders with (1), if such orders exist, is unbounded. The lower bound persists after ramified extension, with the displayed factor \(e\). For \(m=8\), \(n=9\) it forbids critical self-duality at two; for \(m=9\), \(n=10\) it forbids critical self-duality at three. These are both branches where the corresponding Lin–Pei prime condition is nontrivial.

Nevertheless, the original target holds uniformly for every \(V^{(m)}\). The integral modular character of \(B_m\) is \(P_m(j)\) with \(P_m\in\mathbb Z[j]\), so

\[
Z_{V^{(m)}}=jP_m(j),\qquad
\dim V^{(m)}_{m+1}\equiv(jP_m(j))\big|_{j=0}=0\pmod{24}.
\tag{15}
\]

The character congruence in (15) is the inherited reduction, also recorded in [Lin–Pei, Section 3.1](https://arxiv.org/html/2112.10724v2#S3.SS1). No coefficient computation or orbifold-family divisibility check is used.

This proves that even when the desired divisibility is already true, changing the integral seed cannot always make its critical Gram perfect while retaining (1). In particular, the missing universal argument should not be replaced by a theorem asserting that such a perfect seed can always be chosen. The result does not exclude weaker integral structures lacking (1), or scalar cancellation in the complete inherited source.

## A scalar substitute with the exact arithmetic strength

Return to an arbitrary target \(V\), and put \(D=\dim V_n\). Let \(\tau_n\in V_2\) be the basis-independent trace state defined by

\[
B(\tau_n,a)=\operatorname{Tr}_{V_n}o(a)\qquad(a\in V_2).
\tag{16}
\]

The inherited complete trace-Casimir identity is

\[
\tau_n=\frac D{12}\omega.
\tag{17}
\]

Its proof and full descendant formula are supplied in [the original trace-state note](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility/work/full-grade-trace-casimir.md), and used in the pinned continuation. Define the actual operator \(A_n=o(\tau_n)|_{V_n}\). Equation (17) immediately gives

\[
A_n=\frac{nD}{12}I,\qquad
\mathcal T_2=\operatorname{Tr}_{V_n}A_n=\frac{nD^2}{12},\qquad
\mathcal T_3=\operatorname{Tr}_{V_n}A_n^2=\frac{n^2D^3}{144}.
\tag{18}
\]

The second scalar has exactly the arithmetic strength of the full target:

\[
\boxed{\mathcal T_3\in\mathbb Z\quad\Longleftrightarrow\quad12\mid nD.}
\tag{19}
\]

For \(D=0\), this is immediate. Otherwise let \(a=v_p(n),b=v_p(D)\). At three, integrality of \(\mathcal T_3\) says \(2a+3b\ge2\), equivalent to \(a+b\ge1\). At two it says \(2a+3b\ge4\). If \(a+b\le1\), the left side is at most three; if \(a+b\ge2\), its minimum is four. Thus it is equivalent to \(a+b\ge2\). There are no other denominator primes.

By contrast, integrality of \(\mathcal T_2\) only says \(12\mid nD^2\). Its sole loss relative to the target occurs at two when \(n\) is odd and \(v_2(D)=1\). The scalar example \(n=1,D=6\) has \(\mathcal T_2=3\) and \(\mathcal T_3=3/2\); it illustrates the arithmetic distinction and is not asserted to be a VOA.

### The finite contraction to control

For actual dual bases \(u_i,u^i\) of \(V_n\), the complete descendant formula is

\[
\tau_n=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i.
\tag{20}
\]

The sums in \(j,k\) are finite. Substituting (20) twice into

\[
\mathcal T_3=\sum_c B\bigl(u^c,(\tau_n)_1(\tau_n)_1u_c\bigr)
\tag{21}
\]

gives a closed finite contraction of three grade-\(n\) coevaluations, actual mode products, and the specified divided Möbius operators. It is independent of all choices of bases and integral orders. The displayed descendant corrections and both Casimir factors must remain.

The contraction has the combinatorial pattern of a genus-three sewing graph: two pairs are contracted into trace states, and the remaining pair closes the outer trace. This observation identifies a precise potential arithmetic sewing input; it does **not** identify (21) with an integral Siegel Fourier coefficient without controlling the sewing coordinates and determinant-line normalization. An integral formal sewing construction in a compatible trivialization, with (21) obtained by integral coefficient and residue operations, would establish (19). Complex analytic sewing or modularity alone does not establish that premise.

A perfect critical seed is one sufficient way to make all three coevaluations integral. Equations (12)–(15) show why that sufficient condition cannot be universal. The more promising remaining question is integrality of the complete scalar (21), allowing cancellation of the individual coevaluation denominators. No such general cancellation theorem is proved here.
