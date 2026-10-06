# Sharp balanced prime-neighbor review

**PASS for the complete saved proof and its new certificate.** Lacia independently read equations (1)–(21) of [the sharp balanced neighbor](../work/order-nine-prime-neighbor.md) and the complete [new checker](../work/order_nine_prime_neighbor_check.py). The construction produces the claimed actual lattice and chamber-preserving action, its shell enumeration determines the stated complete character polynomial, and the canonical sector calculation gives the stated critical dimension. No correction is required.

This review follows the full [entry](../ENTRY.md), the [resumption instruction](resume-2026-10-06.md), and the [balanced seed assignment](order-nine-seed-assignment-2026-10-06.md). It applies the Markdown style skill. The frozen balanced proof and its canonical phase calculation are reused as established inputs. No predecessor certificate was rerun and no work or canonical file was edited.

## Actual construction

The tetracode in equation (6) has nine distinct words. Its two displayed generators are isotropic and orthogonal over $\mathbb F_3$, so the code is self-dual; every nonzero word has weight three. In the $A_2^4$ model its glue cosets have integral quadratic norm and give the claimed even unimodular rank-eight lattice. The vector $X=(e,e,0,0)$ has $Q(X)=2$.

For $R=A_2^3+\mathbb Z(\omega,\omega,\omega)$, the perpendicular of the diagonal line in the discriminant module is spanned by that line and $(1,-1,0)$. Consequently the three cosets in equation (8) give each class of $R^*/R$ once, with the surviving generator having quadratic value $2/3$. Gluing four copies by the tetracode is even and unimodular. Each nonzero tetracode word uses three nonzero $E_6$ dual cosets of minimum quadratic norm $2/3$, so the extension introduces no roots and has root system $E_6^4$.

The action $\alpha(x_0,x_1,x_2)=(cx_2,x_0,x_1)$ has cube $(c,c,c)$ and characteristic polynomial $\Phi_9$. Since $c$ acts trivially on $A_2^*/A_2$, the induced motion of $(1,-1,0)$ is $(0,1,-1)$; the difference is diagonal modulo three. Thus $\alpha$ acts trivially on $R^*/R$ and preserves the actual rank-24 glue extension. Together with the nine-cycle on $E_8^9$, this gives the seed profile $(r,s,t)=(8,8,12)$, fixed lattice $E_8(9)$, and cube-fixed lattice $E_8(3)^3$.

The vector in equation (10) is an actual root-coordinate vector. The three sums $a_i+a_{i+3}+a_{i+6}$ vanish, so its regular projection to the cube-fixed space is zero; the four remaining components are already purely ninth-cyclotomic. Its exact norm is

\[
Q(v)=2\cdot418+4(57+19+76)=1444=4\cdot19^2.
\]

The displayed relations $a_{i-1}=4a_i\pmod{19}$ and $\alpha w=4w\pmod{19A_2^3}$ hold. The element $4$ has order nine modulo 19. Also $v\notin19L_0$, since its first $E_8$ coordinate is $X$ and $Q(X)=2$. Unimodularity therefore makes the charge map surjective and gives $[L_0:M]=19$.

The added vector $v/19$ has integral quadratic norm four, pairs integrally with $M$, and has order 19 modulo $M$. Thus the determinant and parity argument in equation (13) proves that this particular neighbor is positive even unimodular. The stability step retains the required kernel condition: writing $\nu v=4v+19u$, norm preservation gives

\[
15Q(v)+76B(v,u)+19^2Q(u)=0.
\]

As $19^2\mid Q(v)$, it follows that $19\mid B(v,u)$, so $u\in M$. Hence both the kernel and the chosen extension are $\nu$-stable.

The fixed-lattice argument proves equality inside the common rational quadratic space. Because $v\perp F$, one has $F\subset M$. If $\lambda+av/19$ is fixed by $\nu^3$, reduction modulo $19L_0$ gives $a(4^3-1)v=0$. Here $4^3-1\equiv6$ is a unit, so $19\mid a$ and the vector was already in $L_0$. This proves $L_1^{\nu^3}=F$, and taking $\nu$-fixed vectors gives $L_1^\nu=K$.

The index-19 change is invisible after tensoring with $\mathbb Z_3$. The regular part remains $\mathbb Z_3[C_9]^8$. The other summand is finite torsion-free over the DVR $\mathbb Z_3[\zeta_9]$ and therefore free of rank four. This establishes the precise module in equation (2), not just the same rational character.

## Certificate and root system

The [finite-certificate review](rank120-prime-neighbor-certificate-review-2026-10-06.md) independently executed the new script once and separately executed the subsequently added root routine. Both passed. Lacia read the complete code and checked its interpretation without repeating those executions.

The coordinate bounds cover every contributing vector. In the shifted enumeration the root-coordinate numerator is centered modulo 19, while the discriminant representative contributes at most $4/3$ to a coordinate. Thus each total offset has absolute value less than two. From $Q(z_1,z_2)\ge(z_1^2+z_2^2)/2$ and $Q\le4$, every actual coordinate has absolute value less than three; the integer coordinates therefore have absolute value less than five. The inclusive range $[-5,5]$ is more than sufficient. Every orthogonal factor has nonnegative norm, so truncation of intermediate products cannot remove a later contribution below the cutoff.

The two levels of glue sum disjoint cosets with the correct multiplicities. The charge numerator is integral and the rescaling by each nonzero regular coefficient is injective modulo 19. Replacing a shift coordinate by its centered representative changes the ambient shifted coset by an original lattice vector and does not change its integral-norm subset.

For $a\ne0\pmod{19}$,

\[
Q(\lambda+av/19)=Q(\lambda)+aB(v,\lambda)/19+4a^2.
\]

Thus integral norm is exactly the condition $\lambda\in M$. The group generated by $4$ and $-1$ is all of $\mathbb F_{19}^{\times}$, so the actual symmetries identify all eighteen nonzero charge distributions and all eighteen outside coset distributions. This validates equation (15), including its factor eighteen. The script additionally checks the equality of nonzero charge counts at every computed degree.

The resulting shell vector is

\[
(1,756,307836,134903088,71988422112).
\]

At weight 48 the five forms $E_4^{12-3i}\Delta^i$, for $0\le i\le4$, form the triangular basis with successive leading powers $q^i$. Therefore these five shells determine the complete character polynomial, and the exact conversion gives

\[
P_{L_1}(j)=j^4-2124j^3+1017180j^2-54756864j+14155776,
\qquad P_{L_1}(0)=27\cdot2^{19}.
\]

The root certificate is consequential because the initial $E_6$ action is a Weyl action. It finds all 240 roots in each original $E_8$ factor and retains exactly 84 roots orthogonal to $X$. For such roots $y$, $|B(X,y)|\le\sqrt8<3$, so charge zero modulo 19 is precisely orthogonality to $X$. The extracted seven simple roots have a connected Dynkin graph with arm lengths $1,1,4$, proving type $D_7$. The modified $E_6$ factors retain no root and the outside cosets add no root. Hence the entire root system is $D_7^9$.

The action permutes these nine factors cyclically and carries identical choices of simple roots to one another. It therefore preserves a chamber. Its permutation on the irreducible root components has exact order nine, so its image modulo the Weyl group also has exact order nine. The claimed balanced outer-action hypothesis survives the neighbor construction.

## Canonical critical coefficient

The [independent sector review](triple-leech-prime-neighbor-critical-review-2026-10-06.md) checks the actual neighbor, fixed lattices, type, and canonical ground-state selection. Its targeted execution covers only the new `critical_dimension` function. Lacia also checked equations (17)–(21) against the frozen smallest-defect calculation.

The odd-order standard lift has exact order nine. Its powers have trivial lift phase on their fixed lattices: the relevant phases are signs, whereas the powers have odd order. The zero momentum belongs to each unshifted twisted momentum set. Thus both the primitive and cube minima are actually four, and the lift is type zero with positive nonidentity twisted sectors.

The retained fixed lattices give $\det K=3^{16}$ and $\det F=3^{24}$. Consequently the primitive defect is $\sqrt{3^{20}/3^{16}}=9$, and the cube defect is $\sqrt{3^{36}/3^{24}}=729$. The ordinary untwisted traces are exactly equation (18), with no new fixed-momentum phase.

The primitive untwisted series is $q^{-4}$ times a series supported in degrees divisible by three, so its constant coefficient is zero. For the cube series, the factors through the required degree are

\[
\varphi(q)^{12}=1-12q+54q^2-88q^3-99q^4+O(q^5),
\qquad
\Theta_F(q)\varphi(q^3)^{-36}=1+756q^3+O(q^6).
\]

Their degree-four coefficient is $-99-12\cdot756=-9171$. The exact seed critical coefficient is $86528205000$, so invariant averaging gives $9614242962$.

At weight four only twisted ground states contribute. The six primitive sectors contribute $54$, because their integer-weight states are entirely selected in the canonical normalization. For the cube sector, the $z=0$ specialization of equation (20) of the frozen balanced proof gives $9\zeta^{-1}$ and $9\zeta$ as the two insertion traces. Hence the selected dimension is

\[
(729+9\zeta+9\zeta^{-1})/3=240.
\]

Contragredience gives the same value for the sixth sector. Therefore

\[
\dim W_4=9614242962+54+480
=9614243496=24\cdot400593479.
\]

Since $400593479$ is not divisible by three, the critical dimension has exactly one factor of three. This uses the canonical selected sectors; it does not divide the cube defect by three without its insertion traces.

## Scope

The sharpness conclusion is justified for the actual family required by the assignment. The example has balanced profile, the precise regular-plus-pure three-adic module, a chamber-preserving order-nine action, type zero, and $3\nmid n$. Its seed constant is nonzero and divisible by 27 but not 81. Its actual orbifold critical dimension has exactly one factor of three.

The note correctly stops there. This example establishes neither the general balanced seed congruence nor the universal conjecture, and it is not a counterexample to the desired divisibility. The complete new proof and certificate pass their independent review gates.
