# An integral binary overlap with moving boundary

Thirteenth-batch exploration, 2026-10-28. This note lifts the actual characteristic-two quaternion overlap to an integral deformation groupoid. The maps move the first elliptic parameter; no characteristic-zero fixed CM fiber is assumed. The construction supplies integral curve isomorphisms, exact old/new node units, and the Hodge multiplier. It does not construct a VOA scalar genus-two evaluator or prove selected cap integrality. New derivations await independent review.

The governing source is [ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md). The established residue-field family and its rank-sixty-four scalar criterion in [binary-genus-two-overlap.md](binary-genus-two-overlap.md) are inputs, not re-audit targets. The parent branch handles the integral stable-model and physical-cap comparison; this note constructs the lifted overlap.

## The integral coefficient ring and family

Let
\[
\mathcal O=W(\mathbb F_4),\qquad
\mathscr B=\mathcal O[[a,b,s]],\qquad
\mathfrak m=(2,a,b,s).
\]
A larger complete DVR above two may be used by base change. Retain the same integral equation
\[
y^2+h(x)y=x^3,\qquad
h(x)=1+a x+b s x^2+s^3x^3.
\tag{1}
\]
The new calculation concerns its actual coordinate maps. In particular, the coefficient \(2Q\) below is retained before reduction.

For a projective change put
\[
X=Ax+B,\qquad D=Cx+1,\qquad
x_{\rm old}=X/D,\qquad
y_{\rm old}=(E y+Q(x))/D^3,
\tag{2}
\]
where \(Q=Q_0+Q_1x+Q_2x^2+Q_3x^3\). Define
\[
H=D^3+aXD^2+bsX^2D+s^3X^3.
\tag{3}
\]
Direct substitution in (1) gives
\[
E^2y^2+E(2Q+H)y+Q^2+HQ-X^3D^3=0.
\tag{4}
\]
Thus the exact normalization equations are
\[
\boxed{
E=H_0+2Q_0,\qquad
Q^2+HQ-X^3D^3+E^2x^3=0,
}
\tag{5}
\]
where \(H_i=[x^i]H\). Once these equations hold, the target parameters satisfy
\[
\boxed{
a'=\frac{H_1+2Q_1}{E},\qquad
b's'=\frac{H_2+2Q_2}{E},\qquad
(s')^3=\frac{H_3+2Q_3}{E}.
}
\tag{6}
\]
The \(2Q_i\) terms are actual mixed-characteristic contacts. Omitting them changes the curve.

## The actual elliptic boundary lift

At \(s=0\), fix
\[
A=u^2,\quad E=u^3,\quad C=Q_2=Q_3=0.
\]
The boundary map is
\[
x_{\rm old}=u^2x+B,\qquad
y_{\rm old}=u^3y+Q_0+Q_1x.
\]
The four normalization equations are
\[
\begin{aligned}
u^3&=1+aB+2Q_0,\\
Q_1^2+a u^2Q_1-3u^4B&=0,\\
2Q_0Q_1+(1+aB)Q_1+a u^2Q_0-3u^2B^2&=0,\\
Q_0^2+(1+aB)Q_0-B^3&=0.
\end{aligned}
\tag{7}
\]
Choose residue values
\[
(u,B,Q_0,Q_1)\equiv(1,r,\eta,r^2),
\qquad
r\in\mathbb F_4^\times,\quad
\eta^2+\eta+1=0.
\tag{8}
\]
The Jacobian in these four variables has unit pivots after reordering. Hence (7) has a unique lift over \(\mathcal O[[a]]\).

Equivalently set \(Q_1=u^2v\), \(Q_0=t\), and \(B=r_a\). The last three equations reduce to
\[
\begin{aligned}
3r_a-v^2-av&=0,\\
3r_a^2-2vt-a(t+r_av)-v&=0,\\
r_a^3-t^2-ar_at-t&=0.
\end{aligned}
\tag{9}
\]
At the residue point, their Jacobian has diagonal unit pivots in \(r_a,v,t\). Then \(u\) is the unit cube root of \(1+ar_a+2t\). This also gives a direct constructive proof of the lifting assertion. The argument is the ordinary multivariable Newton lift with an invertible Jacobian; completeness and uniqueness are the Hensel mechanism of [Stacks, §10.153](https://stacks.math.columbia.edu/tag/04GE).

The new elliptic parameter is
\[
\boxed{a'_{\partial}=(a u^2+2Q_1)/u^3=(a+2v)/u.}
\tag{10}
\]
In particular it need not equal \(a\).

## An explicit lift of the supersingular boundary chart

At \(a=0\), all boundary constants have a useful exact description. Choose the Teichmüller lift, again denoted \(r\), with \(r^3=1\), and put
\[
\zeta^2+\zeta+1=0,\qquad
\theta=1+2\zeta,\qquad \theta^2=-3.
\]
Let \(c\in\mathbb Z_2\) be the unique cube root of three congruent to one modulo two. Then
\[
\boxed{
u=-\theta/c,\quad
A=u^2=-c,\quad
B=-r,\quad
Q_0=\zeta,\quad
Q_1=c\theta r^2,\quad E=\theta.
}
\tag{11}
\]
These satisfy (7) by direct substitution. Their residue is the original order-four map, and
\[
\boxed{a'_{\partial}=2cr^2.}
\tag{12}
\]
The lift therefore moves \(a=0\). Indeed \(a'^3=24\), while
\[
c_4(E_a)=a^4-24a,\qquad \Delta(E_a)=a^3-27.
\]
Both boundary curves have \(j=0\), but they are different framed points of the deformation chart. The original and new discriminants are \(-27\) and \(-3\), respectively. This is a moving chart isomorphism, not an order-four automorphism of one fixed characteristic-zero elliptic curve.

The two residue lifts differing by the central involution correspond to the two choices of \(\zeta\). They give the same value (12). The lifted central boundary is the actual negation map
\[
x_{\rm old}=x,\qquad y_{\rm old}=-y-a x-1,
\]
with \(a'=a\), \(u=-1\), and boundary smoothing multiplier \(-1\).

## The seven-equation integral normalization

Use the boundary solution (7), denoting its entries by \(u,B_\partial,Q_{0,\partial},Q_{1,\partial}\). Set
\[
\begin{aligned}
A&=u^2+sA_1,& B&=B_\partial+sB_1,& C&=s^3C_1,\\
Q_0&=Q_{0,\partial}+sU_0,&
Q_1&=Q_{1,\partial}+sU_1,&
Q_2&=s^2U_2,& Q_3&=s^4U_3.
\end{aligned}
\tag{13}
\]
Eliminate \(E\) by (5). The seven coefficients of the second equation in (5) are divisible, respectively, by
\[
s,\ s,\ s,\ s,\ s^3,\ s^5,\ s^7.
\tag{14}
\]
This is a polynomial divisibility statement before solving the equations. The first four use the exact boundary equations (7); the last three follow from the displayed weights in (13).

For the \(r=1\) branch, reduction modulo \((2,a,s)\) of the normalized system is the already constructed system
\[
\begin{array}{c|c}
x^0&B_1+U_0+b\eta\\
x^1&A_1+U_1+b\\
x^2&B_1+b\eta\\
x^3&A_1+b\\
x^4&C_1+bU_2+1\\
x^5&U_2+bU_3\\
x^6&U_3.
\end{array}
\tag{15}
\]
Its Jacobian determinant is a unit. Therefore the seven unknowns in (13) have a unique integral formal solution over \(\mathscr B\). The other branches follow by the actual order-three scaling or by the same Jacobian calculation.

Put
\[
T=\frac{s'}s
=\left(\frac{H_3+2Q_3}{s^3E}\right)^{1/3},
\tag{16}
\]
choosing the unit root with \(T|_{s=0}=u\). The numerator is divisible by \(s^3\), and its quotient has boundary value \(u^3\). Thus \(T\) is integral and a unit. Equations (6) then define integral \(a',b'\), and \(b'|_{s=0}=b\). No power of two is divided in constructing the overlap.

These normalized branches lift the quaternion groupoid: compositions remain in the same weighted projective normalization, and their residue branches compose as the original boundary automorphisms. Uniqueness of the normalized solution supplies the relations. The first elliptic parameter moves according to (10); the opposite boundary component remains the original \(E_b\).

## The exact old and new node germs

The distinction between old and new smoothing parameters is required for the physical comparison. In the target node chart put
\[
u_{\rm n}v_{\rm n}=s',\qquad
x=1/(u_{\rm n}^2R),\qquad
y=1/(u_{\rm n}^3R).
\]
Here \(R\) is the actual unit from the target stable model, and the coefficients in (13) are measured using the old \(s=s'/T\). Define
\[
D_{\rm n}
=1+\frac{u_{\rm n}v_{\rm n}^3C_1}{T^3R},
\]
\[
N_{\rm n}
=E+Q_0u_{\rm n}^3R+Q_1u_{\rm n}
+\frac{u_{\rm n}v_{\rm n}^2U_2}{T^2R}
+\frac{u_{\rm n}v_{\rm n}^4U_3}{T^4R^2}.
\tag{17}
\]
Both are units. The literal node-coordinate changes are
\[
\boxed{
u_{\rm old}
=u_{\rm n}\frac{(A+B u_{\rm n}^2R)D_{\rm n}^2}{N_{\rm n}},
\qquad
v_{\rm old}
=\frac{v_{\rm n}N_{\rm n}}
{T(A+B u_{\rm n}^2R)D_{\rm n}^2}.
}
\tag{18}
\]
Their product is the old \(s\). In particular, the \(T^{-2},T^{-3},T^{-4}\) factors must be retained when comparing coordinate columns. The coarser statement that each branch coordinate is multiplied by a unit is insufficient for a selected higher-jet calculation.

## The original Hodge multiplier

Use the integral invariant differential denominator \(2y+h\). In the original Hodge frame
\[
\lambda=s\left(
\frac{dx}{2y+h}\wedge\frac{x\,dx}{2y+h}
\right),
\]
put \(J=A-BC\). Since \(2Q+H=E h_{\rm new}\), the same direct differential calculation gives
\[
\boxed{\gamma^*\lambda_{\rm old}
=M\lambda_{\rm new},\qquad
M=T^{-1}J^3E^{-2}.}
\tag{19}
\]
The minus sign in \(J=A-BC\) is essential before reduction. At the elliptic boundary \(M=u^{-1}\). In the explicit chart (11),
\[
\boxed{M_{\partial}^{12n}=9^{-n}\equiv1\pmod8.}
\tag{20}
\]
The complete multiplier is still retained; (20) is only its boundary value.

## The first integral normal jet

The first normal coefficients at \(a=0,r=1\) already distinguish the mixed-characteristic overlap from its reduction. With notation (11), solving the coefficient of \(s\) in the first four equations and the constant terms in the last three normalized equations gives
\[
\boxed{
A_1|_{s=0}=\frac{5\theta b}{3c^2},\quad
B_1|_{s=0}=\frac{\zeta b}{3},\quad
U_0|_{s=0}=0,\quad
U_1|_{s=0}=\frac{2b}{c^2},
}
\]
\[
\boxed{
C_1|_{s=0}=\frac{c\theta}{3},\qquad
U_2|_{s=0}=U_3|_{s=0}=0.
}
\tag{21}
\]
Every denominator is a unit. Substitution into (6), (16) and (19) yields
\[
\boxed{
\begin{aligned}
a'&=2c+\frac{4b}{c^2\theta}s+O(s^2),\\
b'&=b+\frac{2b^2}{3\theta}s+O(s^2),\\
s'&=u s-\frac{5b}{3c}s^2+O(s^3),\\
M&=u^{-1}\left(1+\frac{4b}{3\theta}s+O(s^2)\right).
\end{aligned}}
\tag{22}
\]
Consequently
\[
M^{12n}=9^{-n}
\left(1+\frac{16nb}{\theta}s+O(s^2)\right).
\tag{23}
\]
The opposite elliptic motion has a genuine \(2s\) term, the first elliptic transverse motion a \(4s\) term, and the first weight-\(12n\) Hodge correction a \(16n\,s\) term. These valuations are exact geometric interface data; none is discarded because it disappears modulo two.

For traceability, the linear system producing (21) can be written with \(A_1=b\alpha\), \(B_1=b\beta_1\), \(U_0=b\gamma\), \(U_1=b\delta\), \(A=-c\), \(B_\partial=-1\), \(E=\theta\), \(q=Q_{1,\partial}=c\theta\):
\[
\begin{aligned}
\theta\gamma-3\beta_1+\zeta&=0,\\
2q\gamma+\theta\delta-6c\beta_1-3\alpha+q+2c\zeta&=0,\\
2q\delta-6c\alpha-3c^2\beta_1+2c q+c^2\zeta&=0,\\
-3c^2\alpha+2\theta(1+2\gamma)+c^2q&=0.
\end{aligned}
\tag{24}
\]
Its solution is \(\alpha=5\theta/(3c^2)\), \(\beta_1=\zeta/3\), \(\gamma=0\), \(\delta=2/c^2\), using \(\theta^2=-3\), \(c^3=3\).

## The central first normal coefficient

The lifted central involution gives a separate, bounded calibration of the actual scalar normal coefficient. Work at \(a=0\). Its boundary normalization is
\[
u=-1,\quad A=1,\quad B=0,\quad E=-1,\quad
Q_0=-1,\quad Q_1=0.
\tag{24a}
\]
Use the same weighted unknowns (13). In normal degree one, the first four normalized coefficient equations in (5) are
\[
-U_0=0,\qquad
-U_1=0,\qquad
-b-3B_1=0,\qquad
-3A_1-4U_0=0.
\]
The constant terms of the last three normalized equations then give
\[
C_1|_{s=0}=U_2|_{s=0}=U_3|_{s=0}=0.
\]
Consequently the actual coordinate isomorphism has
\[
\boxed{
x_{\rm old}=x-\frac b3s+O(s^2),\qquad
y_{\rm old}=-y-1+O(s^2).
}
\tag{24b}
\]
This can also be checked directly: substituting (24b) into
\(y_{\rm old}^2+(1+bsx_{\rm old}^2)y_{\rm old}=x_{\rm old}^3\)
gives
\[
y^2+(1-bsx^2)y=x^3\pmod{s^2}.
\]
The cancellation of the two scalar \(bsx^2\) terms is retained.

Equations (6), (16) and (19), together with the vanishing constants of \(U_2,U_3,C_1\), give
\[
\boxed{
a'=O(s^2),\qquad b'=b+O(s^2),\qquad
s'=-s+O(s^3),\qquad
M=-1+O(s^2).
}
\tag{24c}
\]
In particular \(M^{12n}=1+O(s^2)\). These formulas are only the first normal comparison; they are not assertions that the central base map is exactly \(s\mapsto-s\) in higher order.

Let an actual characteristic-zero vacuum scalar in the original Hodge frame be
\[
F(a,b,s)=F_0(a,b)+sF_1(a,b)+O(s^2),
\qquad
F_0(a,b)=f(E_a)f(E_b).
\]
The geometric equivariance equation is
\[
F(a',b',s')=M^{12n}F(a,b,s).
\]
At \(a=0\), (24c) therefore gives
\[
\boxed{2F_1(0,b)=0.}
\tag{24d}
\]
Over the original characteristic-zero coefficient field, this proves the actual identity
\[
\boxed{F_1(0,b)=0.}
\tag{24e}
\]
No integrality of the complete genus-two form was assumed. Since the original boundary \(F_0(0,b)\) is integral in this frame, its scalar normal jet modulo \(s^2\) is consequently the integral jet \(F_0(0,b)\). This is a statement about the scalar restriction of the actual vacuum section, not an integral evaluator on the full current source.

Over an isolated ring with two-torsion, equation (24d) alone would only show that \(F_1\) is killed by two. The stronger vanishing (24e) uses the actual characteristic-zero vacuum section. It does not kill the quadratic normal coefficient or the fractional selected physical cap.

The same first-order system can be solved without setting \(a=0\). The central boundary is
\[
A=1,\quad B=0,\quad E=-1,\quad Q_0=-1,\quad Q_1=-a.
\]
The first four normalized equations give
\[
\boxed{
B_1=-\frac b3,\quad U_0=\frac{ab}{3},\quad
A_1=-\frac{5ab}{9},\quad U_1=\frac{5a^2b}{9}.
}
\tag{24f}
\]
The last three give \(C_1|_{s=0}=-a/3\) and \(U_2|_{s=0}=U_3|_{s=0}=0\). In particular \(E=-1+(ab/3)s+O(s^2)\). Substitution in the exact formulas (6), (16) and (19) yields the complete first normal comparison
\[
\boxed{
\begin{aligned}
a'&=a-\frac{2a^2b}{9}s+O(s^2),\\
b'&=b-\frac{2ab^2}{9}s+O(s^2),\\
s'&=-s+\frac{5ab}{9}s^2+O(s^3),\\
M&=-1+\frac{4ab}{9}s+O(s^2),\\
M^{12n}&=1-\frac{16nab}{3}s+O(s^2).
\end{aligned}}
\tag{24g}
\]
Both elliptic boundary derivatives therefore occur in the scalar normal equation. For the actual characteristic-zero vacuum section, equivariance gives
\[
2F_1
=-\frac{2a^2b}{9}\partial_aF_0
-\frac{2ab^2}{9}\partial_bF_0
+\frac{16nab}{3}F_0.
\]
Thus
\[
\boxed{
F_1(a,b)
=-\frac{ab}{9}\left(a\partial_a+b\partial_b\right)F_0(a,b)
+\frac{8nab}{3}F_0(a,b).
}
\tag{24h}
\]
Every denominator here is a unit at two. Since the original boundary \(F_0=f(E_a)f(E_b)\) is integral in the retained frame, (24h) proves that the actual scalar first normal coefficient is integral throughout this chart. This does not assert an integral scalar evaluator on all inserted states.

This moving-modulus correction also prevents an unchanged CM smoothing slice from being used. In the boundary order defined by \(a^4-24a=0\), (24g) gives
\[
c_4(E_{a'})=-16a^2b\,s+O(s^2).
\tag{24i}
\]
The CM order is therefore a boundary coefficient carrier; it is not preserved as the same full smoothing family. No second or third normal coefficient is computed in this bounded refinement.

## The finite carrier and its two-torsion warning

The residue-field ideal
\[
I_{\rm bin}=(a^2,as,b^8,s^7)
\]
cannot simply be carried unchanged to \(\mathcal O/4\). At \(a=b=0\), (12) and (16) give
\[
\boxed{
g_r(as)=2cr^2u\,s+O(s^2),
}
\tag{25}
\]
which is nonzero modulo four in the unchanged quotient. This is a concrete failure of ideal stability on the actual family. Killing \(2s\) to repair that quotient would remove mixed-characteristic normal data and is not performed here.

Instead the full formal base is preserved. Since the maps preserve \(\mathfrak m=(2,a,b,s)\) and \(s'=sT\), one may use the honest finite quotients
\[
\boxed{
\mathscr B/(2^q,\mathfrak m^N,s^{d+1})
}
\tag{26}
\]
with \(q,N\) chosen to retain the desired coefficient range. Taking \(d=4\) suffices for the quartic transport column; it does not retain the central normal-order-six relation used to eliminate \(F_3\) in the full residual parity criterion. That relation requires \(d=6\). In particular \(N\ge10\) retains the selected \(b^4s^4\) coefficient together with its \(b^3s^6\) central correction. These quotients are not asserted to be flat lifts of the rank-sixty-four residue carrier.

On such a base, geometric Taylor transport is an actual integral substitution, so its second coefficient is the Hasse coefficient, not an unjustified division of a current operator by two. Identifying that geometric coefficient with the original bounded \(H_2\) and \(\mathcal C_4\) columns remains the current/physical-source comparison. The exact \(2Q\) contacts, the node factors (17)–(18), the moving first elliptic parameter and the multiplier (19) all belong to that comparison.

No integral actual genus-two Fourier series, perfect cap, fixed characteristic-zero quaternion fiber, or scalar VOA evaluator is inferred from this lifted groupoid.
