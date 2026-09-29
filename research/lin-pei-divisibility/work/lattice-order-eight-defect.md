# Order-eight defect and projection

## Result and scope

Let \(L\) be positive definite even unimodular of rank \(24n\), and let

\[
g=\widehat\nu e^{2\pi i h_0},
\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

have actual order eight and type zero, with \(\nu\) of order eight. The standard lift may have order sixteen; the order and type hypotheses refer to \(g\). Write the rational eigenvalue multiplicities as

\[
r\ (1),\qquad t\ (-1),\qquad
s\text{ for each of }i,-i,\qquad
\text{multiplicity }u\text{ for each primitive eighth root}.
\]

Thus \(u>0\) and \(r+t+2s+4u=24n\). Set

\[
\det K=2^a,\qquad
D=2^{(t+s+u-a)/2}.
\tag{1}
\]

The quantity \(D\) is the common positive integer factor in the four odd twisted-character formulas (4). The number of shortest vectors in the shifted momentum coset can enlarge the actual lowest-weight multiplicity.

If the full nonzero fixed lattice \(K\) has pairing content eight, then

\[
\boxed{4\nmid n\quad\Longrightarrow\quad D\ge4.}
\tag{2}
\]

All four odd twisted characters agree in this family. If \(X_{ij}\), \(i,j\in\mathbb Z/8\), are the canonical type-zero modules, put

\[
E=\sum_{i\in\{1,3,5,7\}}\dim(X_{i0})_n.
\]

Then \(4D\mid E\). The bound is sharp: an actual \(E_8^9\) example at \(n=3\) has \(D=4\) and \(E=16\).

Let \(U=V_L^{\operatorname{orb}(g^2)}\) and \(W=V_L^{\operatorname{orb}(g)}\). At odd \(n\), the full-content-eight family satisfies

\[
\boxed{12\mid\dim W_n\quad\Longleftrightarrow\quad24\mid\dim U_n.}
\tag{3}
\]

This records an exact remaining obstruction; it does not settle the right side in general.

There is a sufficient geometric hypothesis. If \(N=L\cap\ker(\nu+1)\) has an odd pairing, then \(24\mid\dim U_n\). Under this hypothesis, \(D\ge4\) or absence of all odd twisted states at grade \(n\) gives \(12\mid\dim W_n\). In particular, full fixed-lattice content eight together with an odd pairing on \(N\) proves Lin–Pei for every \(n\), with the stronger divisor twelve whenever \(4\nmid n\).

No claim is made here for all order-eight actions, for a condition only on a surviving shift kernel, or for arbitrary composite order.

## Exact odd character

Define

\[
\theta_{K,jh}(\tau)=\sum_{x\in K}
e^{2\pi i B(jh,x)}q^{B(x,x)/2}.
\]

For odd \(j\), the fixed lattice of \(\nu^j\) is \(K\), and its moving frame is unchanged. The standard lift \(\widehat\nu^j\) is standard on this same fixed lattice. The ordinary twining and twisted characters are therefore

\[
G_j(\tau)=
\frac{\theta_{K,jh}(\tau)}
{\eta(\tau)^{r-t}\eta(2\tau)^{t-s}
\eta(4\tau)^{s-u}\eta(8\tau)^u},
\]

\[
H_j(\tau)=
D\,\frac{\theta_{K^*-jh}(\tau)}
{\eta(\tau)^{r-t}\eta(\tau/2)^{t-s}
\eta(\tau/4)^{s-u}\eta(\tau/8)^u}.
\tag{4}
\]

These follow from the standard-lift character formula and Poisson summation with the exact type-zero \(S\)-normalization; the lift conventions are those of [Gemünden–Keller, Section 3](https://arxiv.org/html/1802.10581v1#S3.SS2). The scalar from the eta transformations is \(2^{(t+s+u)/2}\), while the theta transform contributes \(2^{-a/2}\), giving (1).

The determinant bound \(a\le t+s+u\) follows from

\[
L/(K\perp K^\perp)\hookrightarrow
K^\perp/(1-\nu)K^\perp,
\qquad [\lambda]\longmapsto[(1-\nu)\lambda].
\]

The target has order \(2^{t+s+u}\), and the source has order \(\det K\). The exact twisted character has an integral leading multiplicity; (4) then excludes a half-integral exponent of two in (1). Thus \(D\) is an integral power of two. All coefficients after dividing \(H_j\) by \(D\) are integers, including when some eta exponents in (4) are negative.

The odd moving vacuum energy is

\[
\rho_{\mathrm{osc}}=
\frac{t}{16}+\frac{3s}{32}+\frac{11u}{64}
=\frac{4t+6s+11u}{64}.
\tag{5}
\]

All shifted momentum energies are nonnegative. Consequently

\[
\rho_{g^j}\ge\frac{11(24n-r)}{256}
\qquad(j\text{ odd}).
\tag{6}
\]

In particular every odd grade-\(n\) sector vanishes if \(11r<8n\), including the fixed-point-free case.

## Order-eight Smith factor

Let \(q_8\) be the number of invariant factors equal to eight in \(K^*/K\). The fixed discriminant exponent divides eight. The following simultaneous bounds hold without a content hypothesis:

\[
\boxed{q_8\le\min(r,t,s,u).}
\tag{7}
\]

For the proof, unimodularity and primitiveness give

\[
\mathcal N_8(L)=(1+\nu+\cdots+\nu^7)L=8K^*.
\]

Reduction of \(K\) modulo two embeds into \(L/2L\). In a Smith basis, the image of \(8K^*\) in \(K/2K\) has dimension \(q_8\): only an invariant factor eight contributes a nonzero diagonal entry to \(8G_K^{-1}\bmod2\).

On \(L/2L\), put \(T=\nu-1\). Then \(T^8=0\) and \(\mathcal N_8=T^7\). Thus its nilpotent Jordan form has exactly \(q_8\) blocks of size eight. The following integral operators have the displayed rational ranks and reductions:

| Operator | Rank over \(\mathbb Q\) | Reduction modulo two |
| --- | ---: | --- |
| \(\nu^4-1\) | \(4u\) | \(T^4\) |
| \((\nu^2-1)(\nu^4+1)\) | \(2s\) | \(T^6\) |
| \((\nu-1)(\nu^2+1)(\nu^4+1)\) | \(t\) | \(T^7\) |

Each size-eight block contributes respectively four, two and one to those reduced ranks. A matrix's rank modulo two is at most its rational rank. This proves the three nontrivial inequalities in (7).

## Full-content-eight shift

Assume now \(K\ne0\) and \(\operatorname{content}(K)=8\). All its Smith invariants are eight, so

\[
K=(P,8C),\qquad P\text{ integral unimodular},\qquad
a=3r,\quad q_8=r,\quad t,s,u\ge r.
\tag{8}
\]

The lattice \(P\) may be odd. Write \(\chi(v)=e^{2\pi iB(h,v)}\). For \(v=\mathcal N_8\lambda\), direct expansion gives

\[
\frac{B(v,v)}8
=B(\lambda,\lambda)
+2\sum_{j=1}^3B(\lambda,\nu^j\lambda)
+B(\lambda,\nu^4\lambda).
\]

The standard lift's eighth-power sign is \((-1)^{B(\lambda,\nu^4\lambda)}\), by [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2). Hence actual order eight is equivalent to

\[
\chi(v)=(-1)^{B(v,v)/8}
\qquad(v\in8K^*).
\]

In (8), \(8K^*=K\), so this becomes \(\chi(v)=(-1)^{C(v,v)}\). Choose a characteristic vector \(w\in P\). Then

\[
\boxed{h\equiv w/16\pmod{K^*},\qquad
K^*=P/8.}
\tag{9}
\]

This equation incorporates cancellation of an order-sixteen standard lift.

Twisted momenta are \((2z-w)/16\), with \(z\in P\), and their energies in the original lattice form are

\[
\frac{C(2z-w,2z-w)}{64}.
\]

Every \(2z-w\) is characteristic. Its norm is congruent to \(r\) modulo eight, by the characteristic-vector congruence used in the [order-four shift calculation](lattice-order-four-shift.md#lift-cancellation-fixes-the-characteristic-coset). The actual type-zero condition is consequently

\[
\boxed{r+4t+6s+11u\equiv0\pmod8.}
\tag{10}
\]

Moreover \(2h\in K^*\), so \(jh\equiv h\pmod{K^*}\) for every odd \(j\). Equation (4) gives equality of all four odd twisted characters. Their integer-weight subspaces are exactly \(X_{j0}\), since \(q(j,k)=jk/8\) is integral with odd \(j\) only for \(k=0\). Therefore

\[
\boxed{4D\mid E.}
\tag{11}
\]

If \(P\) is odd, its characteristic class is nonzero modulo \(2P\). The coset \(K^*-h\) is then inversion-stable and excludes zero, so all its theta coefficients are even. In this case \(8D\mid E\).

## Small multiplicity

Put

\[
\alpha=t-r,\qquad \beta=s-r,\qquad\gamma=u-r.
\]

By (7)–(8), these are nonnegative integers, and

\[
D=2^{(\alpha+\beta+\gamma)/2},
\qquad
8r+\alpha+2\beta+4\gamma=24n.
\tag{12}
\]

If \(D=1\), all three are zero. Then \(r=3n\), and the type numerator in (10) is \(22r=66n\). Its divisibility by eight forces \(4\mid n\).

If \(D=2\), their sum is two. The rank equation modulo eight leaves only

\[
(\alpha,\beta,\gamma)=(0,0,2).
\]

It gives \(r+1=3n\), and the type numerator is \(22(r+1)=66n\). Again \(4\mid n\). This proves (2).

Thus odd \(n\) gives \(D\ge4\) and \(16\mid E\). These conclusions use the full fixed-lattice content. A bound based only on \(a\le3r\), without (7), would not exclude spurious small-multiplicity parameter tuples.

## Actual sharp example

Let \(L=E_8^9\). On its first eight factors, let \(\nu\) be an eight-cycle; on its last factor, use

\[
J(x_1,x_2,\ldots,x_7,x_8)
=(-x_2,x_1,\ldots,-x_8,x_7).
\]

This preserves \(E_8=D_8\cup(D_8+(1/2)^8)\): it preserves the even coordinate-sum condition on \(D_8\), and sends the spinor representative to itself plus an integer vector of even sum. Also \(J^2=-1\). The product of the ordinary tensor permutation lift and a standard lift of \(J\) has actual order eight and is standard for this displayed lattice presentation.

Its parameters are

\[
n=3,\qquad r=t=u=8,\quad s=12,\qquad
K=\sqrt8E_8,\quad a=24,\quad D=4,\quad\rho_g=3.
\tag{13}
\]

Thus it has type zero. Its common odd twisted character is

\[
H_j(\tau)=
4\,\theta_{E_8}(\tau/8)
\frac{\eta(\tau/2)^4}
{\eta(\tau/4)^4\eta(\tau/8)^8}
\qquad(j\text{ odd}).
\tag{14}
\]

The leading exponent is zero and its coefficient is four. Hence each \((X_{j0})_3\) has dimension four, and \(E=16=4D\). This proves sharpness of the multiplicity bound and of (11). The statement concerns the displayed lattice presentation; no assertion about a chamber-preserving representative is needed.

## Exact intermediate obstruction

For the canonical type-zero module labels modulo eight,

\[
U=\bigoplus_{i\ {\rm even}}(X_{i0}\oplus X_{i4}).
\]

The residual involution \(k\) acts by \((-1)^{j/4}\) on the summand with second index \(j=0,4\). This specific choice has type zero: condensation by \(\langle(2,0)\rangle\) leaves representatives \(00,04,10,14\) of weights \(0,0,0,1/2\). Its integer twisted part and its orbifold are

\[
U(k)_{\mathbb Z}=\bigoplus_{i\ {\rm odd}}X_{i0},
\qquad
U^{\operatorname{orb}(k)}=W=\bigoplus_iX_{i0}.
\tag{15}
\]

The moving lattice directions give positive twisted lowest weights for every nonidentity power, so the usual type-zero cyclic extensions apply. These are the canonical labels and phase, as in the [order-four tower calculation](lattice-order-four.md#canonical-extension-and-its-intermediate-involution).

Write \(d_U=\dim U_n\), \(d_W=\dim W_n\). The exact dimension formula and the [internal involution congruence](involution-route.md) give

\[
2d_W=d_U+\operatorname{Tr}_{U_n}k+2E,
\qquad
\operatorname{Tr}_{U_n}k\equiv E\pmod{24},
\]

and hence

\[
\boxed{2d_W\equiv d_U+3E\pmod{24}.}
\tag{16}
\]

The [completed order-four lattice theorem](even-charge-orbit.md#completion-of-the-order-four-lattice-case) applies to \(g^2\). In particular \(3\mid d_U\) for every \(n\), and \(12\mid d_U\) for odd \(n\). Equation (16) gives \(3\mid d_W\) for every \(n\).

For odd \(n\), whenever \(8\mid E\), equation (16) reduces to

\[
2d_W\equiv d_U\pmod{24},
\qquad
6\mid d_W,\qquad
12\mid d_W\Longleftrightarrow24\mid d_U.
\tag{17}
\]

Full fixed-lattice content eight supplies \(16\mid E\), proving (3). More generally inverse-sector equality gives \(E=2D(A+B)\) for integers \(A,B\), so \(D\ge4\) already suffices for \(8\mid E\). It is unnecessary to require multiplicity eight in each odd sector.

## Minus-one projection

Suppose \(N=L\cap\ker(\nu+1)\) contains an odd pairing. The actual automorphism \(g^2\) fixes \(V_N\) pointwise: its shift is perpendicular to \(N\), and the restriction of its standard-lift square is the square of a lift of inversion. Integral currents from \(V_N\subset U\), together with the power-of-two determinant of \(N\), give

\[
24\mid d_U.
\]

The odd total \(E\) is even by contragredience. Dividing (16) by two gives the exact congruence

\[
\boxed{d_W\equiv\frac{3E}{2}\pmod{12},
\qquad
12\mid n d_W\Longleftrightarrow8\mid nE.}
\tag{18}
\]

In particular \(8\mid E\) proves \(12\mid d_W\), for any \(n\). This holds if \(D\ge4\), or if the odd grade is empty, or if the four odd characters agree and \(D\ge2\). If \(2h\in K^*\) but \(h\notin K^*\), the inversion-stable nonzero shifted coset gives \(8D\mid E\), so no additional lower bound on \(D\) is needed.

For completeness, the same condition has a partial-Heisenberg interpretation. An odd pairing in \(N\) supplies a rank-two Gram matrix of odd determinant. Its partial conformal vector \(e_S\) is fixed by \(g\), and has two-adically integral spectrum on each selected even sector. The insertion in an odd twisted module is

\[
\operatorname{Tr}_{V_L(g^j)}L_S(0)q^{L_0-n}
=H_j(\tau)
\left(\frac18-2\sum_{m\ge1}\sigma_1(m)q^m
+\sum_{m\ge1}\sigma_1(m)q^{m/2}\right).
\tag{19}
\]

Inverse pairs give the total odd trace in \((D/4)\mathbb Z\). This directly supplies the same sufficient condition \(D\ge4\). Equality between the \(g\)- and \(g^3\)-twisted characters is not automatic for a general shift; it does hold under (9), or more generally when \(4h\in K^*\).

Combining (2), (11), and (18) proves the announced full-content-eight result with an odd pairing on \(N\): if \(4\nmid n\), then \(12\mid d_W\); if \(4\mid n\), the already established divisor three gives \(12\mid n d_W\).

The selected sectors matter. For example, the integer part of the \(g^2\)-twisted module is \(X_{20}\oplus X_{24}\), and that of the \(g^4\)-twisted module has four summands. Divisibility of their full twisted traces cannot be transferred to \(X_{20}\) or \(X_{40}\) by an unexamined averaging operation. The minus-one projection avoids that issue through the spectrum of the invariant partial conformal vector on each selected sector.

## Review

The order_eight_projection agent independently checked the minus-one insertion and its exact sector boundary, and separately passed the Jordan bound and small-multiplicity arithmetic. The square_fixed_orbit_review agent independently passed the Jordan argument, exact characteristic-shift condition, actual type congruence including lift cancellation, odd-character equality, and the sharp \(E_8^9\) example, with a separate example audit. The square_fixed_orbit_review agent subsequently passed the entire assembled note, including the canonical tower and its exact selected sectors; the order_eight_projection agent separately passed both final sections. The supervising arithmetic agent independently passed the whole note. Final review status: **PASS**.
