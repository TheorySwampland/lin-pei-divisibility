# The physical separating cap through its first elliptic deformation

Twelfth-batch construction, 2026-10-28. Actual one-point modularity reduces the physical grade-two contraction on the specified finite separating base to the stress line, with its original norm \(12n\). The unknown discriminant of the remaining grade-two Gram matrix drops out of this contraction. The resulting first elliptic deformation has a genuine one-\(\beta\) defect. After the actual component-coordinate change and smoothing scale supplied by the [lifted separating family](lifted-genus-two-overlap.md#the-original-plumbing-coordinate), its fractional class agrees with the selected geometric jet. Their exact scalar rows still differ by an explicit integral term, so the cap is not identified with the scalar genus-two section.

The [entry](../ENTRY.md) was reread in full. The actual genus-one primal evaluator, normalized invariant form, and one-point modularity are the accepted inputs. The calculations below are new author derivations awaiting independent review; no old cap example or proof is audited.

## Original coefficient and finite base

Let \(R\) be the retained characteristic-zero DVR above three, with fraction field \(K\), and retain

\[
\beta^2=-3,\qquad c=24n,\qquad
a=P_V(0),\qquad f=\Delta^n Z_V.
\tag{1}
\]

All invariant pairings use the original normalized form \(B\), with \(B(\mathbf1,\mathbf1)=1\) and
\(B(\omega,\omega)=12n\). The physical grade-two propagator is the original coevaluation

\[
\Omega_2=\sum_j e_j\otimes e^j,
\qquad e^j=\Gamma_2^{-1}e_j^\vee,
\tag{2}
\]

for any basis of the original seed grade \(S_2\). No inverse Gram matrix is assumed integral.

Fix the left curve \(E_\beta\), and deform the right curve by

\[
E_t:\quad y^2=x^3+t x^2-x,\qquad
\eta_t=\frac{dx}{2y},\qquad q_t=-x/y.
\tag{3}
\]

The symbol \(q_t\) is the marked local coordinate, also denoted \(z_i=-x_i/y_i\); it is not a Fourier parameter. Put

\[
\delta=t^2+4,\qquad d^2=\delta,\quad d(\beta)=1,\qquad
\alpha_{\rm geom}=t/d,\qquad\xi=\alpha_{\rm geom}-\beta.
\tag{4}
\]

The selected mixed-characteristic base is

\[
A_R=R[\xi,z]/(\xi^3,z^3,\xi^2z^2).
\tag{5}
\]

It has rank eight. Its \(z^2\) coefficient retains only the constant and first \(\xi\) terms. The parameter \(z\) in (5) is the normalized geometric smoothing parameter; it is kept distinct from the two marked coordinates in (3).

The actual Weierstrass invariants are

\[
b_2=4t,\qquad c_4=16(t^2+3),\qquad
c_6=-32t(2t^2+9),\qquad \Delta=16\delta.
\tag{6}
\]

In particular, \(c_4(E_\beta)=0\), \(c_6(E_\beta)=-96\beta\), and \(\Delta(E_\beta)=16\). Direct inversion of (4) gives

\[
\boxed{
t=\beta+\frac\xi4+\frac{3\beta}{32}\xi^2+O(\xi^3),
\qquad
\delta=1+\frac\beta2\xi-\frac12\xi^2+O(\xi^3).
}
\tag{7}
\]

Only powers of two were inverted in this coordinate change. Further ramification is allowed; \(\beta\) need not be a uniformizer.

## Actual low-weight one-point covector

Let \(\Psi_t\) be the actual genus-one one-point functional in the standard Hodge frame \(\eta_t\) and the good marked coordinate \(q_t\), with
\(\Psi_t(\mathbf1)=f(E_t,\eta_t)\). Multiplying the original trace by \(\Delta^n\) removes its cusp pole. For a true primary \(v\) of weight \(h\), its actual one-point function is therefore a scalar holomorphic modular form of weight \(12n+h\). This is a statement about the trace of that state, not an arbitrary choice from the modular-form space.

Every current \(x\in V_1\) is a true primary. Its actual form has odd weight \(12n+1\), so the action of \(-I\) makes it zero. Hence

\[
\boxed{\Psi_t(x)=0\quad(x\in V_1).}
\tag{8}
\]

The same holds for \(Tx\). In a translation coordinate its insertion is the position derivative of the identically zero current block; changing the marked coordinate adds only a current contact, also zero by (8). Equivalently, the original trace identity \(o(Tx)=-o(x)\) gives the same zero before coordinate transport. Thus

\[
\boxed{\Psi_t(TV_1)=0.}
\tag{9}
\]

For a true primary \(p\in V_2\), write its actual form over \(K\) in the usual characteristic-zero ring \(K[c_4,c_6]\). Every monomial has

\[
4r+6s=12n+2.
\]

Modulo three, this forces \(r\equiv2\pmod3\), so every monomial contains \(c_4^2\). Consequently

\[
\boxed{
\Psi_t(p)=c_4(E_t)^2G_p(E_t),\qquad
\Psi_t(p)=O(\xi^2),\qquad \Psi_\beta(p)=0.
}
\tag{10}
\]

The coefficient form \(G_p\) is the actual form obtained from this state's trace. No surjectivity of a primary trace map or integrality of a primary projection is used. The order assertion follows because \(c_4=16(t-\beta)(t+\beta)\) vanishes at \(\xi=0\). Possible denominators of coefficients of \(G_p\) do not create a constant or linear \(\xi\) term over \(K\).

The vacuum form itself is

\[
f=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i.
\]

All terms except \(i=n\) contain \(c_4^3\). Therefore, putting \(F=16^n a\),

\[
\boxed{
f_t:=f(E_t)=16^n a\delta^n+O(\xi^3),\qquad
f_\beta=F,
}
\tag{11}
\]

and explicitly

\[
f_t=F\left(1+\frac{n\beta}{2}\xi
-\frac{n(3n+1)}8\xi^2\right)+O(\xi^3).
\tag{12}
\]

Use the geometric Serre derivative \(\mathscr D\), with
\(\mathscr D c_4=c_6/3\) and \(\mathscr D\Delta=0\). Differentiating the actual polynomial for \(f\) shows that every term of \(\mathscr Df\) contains \(c_4^2\). Thus \(\mathscr D f(E_t)=O(\xi^2)\). The full stress map in the good marked coordinate is

\[
\boxed{
\Psi_t(\omega)=n b_2 f_t+\mathscr Df(E_t)
=4nt f_t+O(\xi^2).
}
\tag{13}
\]

Its first two actual values are

\[
\boxed{
\Psi_\beta(\omega)=4n\beta F,\qquad
\left.\partial_\xi\Psi_t(\omega)\right|_0
=n(1-6n)F.
}
\tag{14}
\]

The \(\mathscr D f\) term was retained and shown to have zero constant and first derivative; it was not replaced by the ordinary derivative \(\partial_t f_t\).

## Original Gram contraction

Over \(K\), the original grade-two space has the orthogonal decomposition

\[
V_2=K\omega\ \perp\ TV_1\ \perp\mathcal P_2.
\tag{15}
\]

Indeed, subtracting \(\tfrac12 TL_1v\) from \(v\in V_2\) removes its \(L_1\) image, and subtracting \(B(\omega,v)\omega/(12n)\) removes its \(L_2\) image. The remainder is a true primary. Adjointness gives the orthogonality and
\(B(Tx,Ty)=2B(x,y)\). This is a characteristic-zero identity for the original invariant form; it is not an integral splitting of \(S_2\).

Equations (8)–(10) imply, modulo \(\xi^2\), the identity of actual covectors on \(V_2\)

\[
\Psi_t(v)=\frac{\Psi_t(\omega)}{12n}B(\omega,v),
\qquad
\Psi_\beta(v)=\frac{\Psi_\beta(\omega)}{12n}B(\omega,v).
\tag{16}
\]

The second equality is exact. Apply these covectors to the original tensor (2). Its actual physical contraction is

\[
\boxed{
C_2^{q}(\xi)
=(\Psi_\beta\otimes\Psi_t)(\Omega_2)
=\frac{\Psi_\beta(\omega)\Psi_t(\omega)}{12n}
=\frac{4n}{3}\beta t f_\beta f_t\pmod{\xi^2}.
}
\tag{17}
\]

Thus no elementary divisor of the complementary Gram blocks enters this selected finite row. The stress norm \(12n\) remains. The calculation applies to the original physical coevaluation even if none of the physical dual basis vectors is primal.

Substituting (7) and (12) gives its exact good-coordinate jet:

\[
\boxed{
C_2^{q}(\xi)
=-4nF^2-\frac{n(1-6n)F^2}{\beta}\xi
\pmod{\xi^2}.
}
\tag{18}
\]

For \(n\) and \(a\) units above three, the second coefficient has valuation \(-v_R(\beta)\). This is the actual one-\(\beta\) defect of the finite physical cap. Current and primary covectors cannot change it on (5).

At this stage the formal node series in a plumbing parameter \(\epsilon\) would have vacuum term \(f_\beta f_t\), no grade-one term, and term \(\epsilon^2C_2^q\) if \(\epsilon\) plumbed the two good \(q_i\) coordinates. The geometric parameter \(z\) has not yet been substituted for \(\epsilon\).

## Actual component-coordinate contact

The companion [geometric construction](lifted-genus-two-overlap.md#the-original-plumbing-coordinate) supplies more than a boundary isomorphism. Its actual component parameters satisfy

\[
r_1r_2=s,\qquad
q_i=\frac{r_i}{\sqrt{1+a_i r_i^2-r_i^4}}
=r_i-\frac{a_i}{2}r_i^3+O(r_i^5),
\qquad a_1=\beta,\ a_2=t.
\tag{19}
\]

The second component has first been translated by its specified two-torsion point, preserving its invariant differential. Its fixed pointed modulus remains \(t\); no hidden order-\(s^2\) deformation of that modulus is assumed.

The full coordinate action on the stress state in (19) is

\[
\omega\longmapsto\omega-\frac{a_i}{2}L_2\omega
=\omega-6na_i\mathbf1.
\tag{20}
\]

Equivalently, the Schwarzian at the origin is \(S(q_i,r_i)(0)=-3a_i\), and its central contact is \((c/12)S=-6na_i\). Current blocks remain zero, and true primary-two blocks keep their order in (10). Hence the actual \(r_i\)-frame stress covector is

\[
\boxed{
\Psi_t^r(\omega)=\Psi_t^q(\omega)-6nt f_t
=-2nt f_t+\mathscr Df(E_t).
}
\tag{21}
\]

Contracting the same original Gram tensor now gives

\[
\boxed{
C_2^r(\xi)=\frac n3\beta t f_\beta f_t\pmod{\xi^2}.
}
\tag{22}
\]

This includes both single vacuum contacts and their double contact. Explicitly, their coefficients relative to \(\beta t f_\beta f_t\) are
\(4n/3,-2n,-2n,3n\), whose sum is \(n/3\). Thus
\(C_2^r-C_2^q=-n\beta t f_\beta f_t\) is integral; the original fractional class was not discarded by the coordinate change.

## Canonical Hodge and smoothing factor

The actual geometric Hodge basis is

\[
\omega_1=dx/y,\qquad\omega_2=sx\,dx/y,
\qquad\lambda=\omega_1\wedge\omega_2.
\]

At the separating fiber these are \(2\eta_1\) and \(-2\eta_2\). The coefficient of the vacuum boundary in the \(\lambda^{12n}\) frame is consequently
\(2^{-24n}f_\beta f_t\). The supplied equivariant frame is

\[
\rho_0=2^{-16n}\delta^{9n}\lambda^{12n}.
\tag{23}
\]

Therefore the exact boundary gauge from the standard elliptic product coefficient to the \(\rho_0\) coefficient is

\[
\boxed{G_0=2^{-8n}\delta^{-9n}=16^{-2n}\delta^{-9n}.}
\tag{24}
\]

This explains the two different powers of two in (23) and (24); neither normalization is dropped. It gives the prescribed boundary

\[
\boxed{
F_0=G_0 f_\beta f_t
=a^2\delta^{-8n}
=a^2\left(1-4n\beta\xi+n(1-24n)\xi^2\right)
\pmod{\xi^3}.
}
\tag{25}
\]

The actual plumbing parameter is \(\epsilon=s\) in (19), while the normalized geometric parameter satisfies

\[
\epsilon^2=s^2=d(t)z^2,\qquad
d=\sqrt\delta=1+\frac\beta4\xi+O(\xi^2).
\tag{26}
\]

Applying the supplied factor (26) and boundary gauge (24) to the actual grade-two row (22) yields the following precisely specified contribution to the \(z^2\) coefficient:

\[
\boxed{
H_{\rm cap}(\xi)
=G_0d\,C_2^r
=\frac n3\beta t a^2\delta^{1/2-8n}
=-na^2+\frac{n(1-24n)a^2}{2\beta}\xi
\pmod{\xi^2}.
}
\tag{27}
\]

Only the boundary value of the sewing-to-Hodge gauge has been applied in (27). Any genuine off-boundary vacuum or determinant-line correction belongs to the full sewing evaluator; it has not been set to zero.

## The exact one-\(\beta\) comparison

The actual overlap in the companion construction is

\[
g\xi=\xi+2\zeta z^2,\qquad gz=\zeta z,
\qquad \zeta^2-1=\zeta\beta.
\tag{28}
\]

For the boundary (25), the unique generic equivariant scalar extension has normal row

\[
H_{\rm geom}(\xi)
=-\frac2\beta\partial_\xi F_0
=8na^2-\frac{4n(1-24n)a^2}{\beta}\xi.
\tag{29}
\]

This is the scalar geometric row, supplied by its actual overlap. The physical contribution (27) is not equal to it. Their exact difference is nevertheless integral:

\[
\boxed{
H_{\rm geom}-H_{\rm cap}
=9na^2+\frac{3\beta}{2}n(1-24n)a^2\xi.
}
\tag{30}
\]

In particular, for the selected mixed coefficient,

\[
\boxed{
\left[[\xi]H_{\rm cap}\right]
=\left[[\xi]H_{\rm geom}\right]
=\left[\frac{n(1-24n)a^2}{2\beta}\right]
\quad\text{in }K/R.
}
\tag{31}
\]

This equality follows from the original physical contraction and the actual supplied coordinate/Hodge factors. It does not construct a scalar genus-two evaluator.

Retain \(D=\dim V_n\), so \(D-a\in24\mathbb Z\). With the original selected cap \(\mathcal T_2=nD^2/12\), the exact fractional-class comparison is

\[
\boxed{
\left[[\xi]H_{\rm cap}\right]
=-2\beta(1-24n)[\mathcal T_2]
=16\beta(1-24n)[\mathcal T_2]
\quad\text{in }K/R.
}
\tag{32}
\]

The two displayed factors differ by \(18\beta\), whose product with this original cap is integral. The \(\beta\) factor is essential: the original physical linking target has denominator \(\beta^2\), whereas this finite geometric deformation observes one \(\beta\)-layer. For ordinary integer character data, integrality of (31) is equivalent to the ternary integrality of \(\mathcal T_2\). That arithmetic equivalence is not an identification of the whole physical linking module with its \(\beta\)-multiple.

## Remaining two-marked evaluator

The calculation establishes the actual finite physical row, including all original grade-two states, their Gram pairing, the two component-coordinate vacuum contacts, the smoothing scale, and the fixed boundary Hodge gauge. Its current and primary suppression comes from the actual one-point trace. It does not require a perfect integral order or an integral primary decomposition.

To identify the full scalar genus-two coefficient, one still needs the actual sewing-to-Hodge evaluator through this normal order, including its vacuum/determinant-line correction. If that evaluator has the prescribed boundary and overlap, its total extra normal contribution must be exactly (30). The present calculation identifies that required contribution and proves it is integral; it does not construct it as an actual current or vacuum sewing homotopy.

The independent two-marked current and derived node relations also remain part of the source. A generic physical contraction or a scalar equality modulo \(R\) does not show that this evaluator exists integrally, nor that the nonzero class (31) vanishes. The result gives an explicit original-cap realization of the same one-\(\beta\) obstruction detected by the finite geometric overlap.
