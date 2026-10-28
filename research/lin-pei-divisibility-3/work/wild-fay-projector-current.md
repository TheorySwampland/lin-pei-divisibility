# Wild contact of the Fay selector

The new Fay selector gives an explicit completed stress current. Its cyclic norm is exactly
\[
\boxed{
N W_{\mathrm{new}}
=\sum_{j=0}^{2}\omega_j^{(Y)}+24n\beta\,\mathbf1
=-3\beta\left(\sum_{j=0}^{2}\omega_j^{(q)}-8n\mathbf1\right).
}
\tag{1}
\]
Thus it recovers the original CM stress relation. The selector does not remove its arithmetic normalization: its separate principal parts at the colliding ramification sections contain \(1/3\), while the original node scale satisfies \(a_{\mathrm{node}}^2=-3\beta\).

## Coordinate and selector

Use the accepted good model and differential
\[
Y^2=Q(X)=X^3+\beta X^2-X,\qquad
\beta^2=-3,\qquad
\zeta=\frac{-1+\beta}{2},\qquad
\eta=\frac{dX}{2Y}.
\]
The deck transformation is \(\sigma(X)=\zeta X+\zeta^2\), \(\sigma(Y)=Y\), and \(\sigma^*\eta=\zeta\eta\). The three attachment nodes are
\[
A_j=(r_j,0),\qquad
(r_0,r_1,r_2)=(0,\zeta^2,-\zeta).
\]
The supplied Fay identity gives the orbit-restricted selector
\[
h=-\frac{4XQ(X)}{Q'(X)}-\zeta^2X^2+\zeta X,\qquad
Nh=1,\qquad
\bigl(h(A_0),h(A_1),h(A_2)\bigr)=(0,0,1).
\tag{2}
\]
Its translates form a normal basis near this attachment fiber. They are not literal formal idempotents away from \(Y=0\).

Put \(b=U/\alpha=1-\beta X\), so \(Q'=-b^2\). The requested vector field is
\[
\mathcal V=-\frac{b h}{Y}\eta^{-1}.
\tag{3}
\]
The factor \(-b\,\eta^{-1}/Y\) is deck invariant. Consequently,
\[
N\mathcal V=\mathcal V_{\mathrm{tot}}
=-\frac{b}{Y}\eta^{-1}.
\tag{4}
\]
Equations (2) and (3) are integral meromorphic expressions on the good curve with their allowed Cartier pole divisor. Separating their colliding poles into individual generic-fiber Laurent expansions introduces denominators.

## Principal part at infinity

Use
\[
z=-X/Y,\quad s=1/Y,\quad
F=z^3-\beta sz^2-s^2z+s=0,\quad
F_s=1-\beta z^2-2sz.
\]
Then \(\eta=dz/F_s\), \(s=-z^3-\beta z^5+4z^7+O(z^9)\), and, with \(d=\beta z+s\),
\[
h=-\frac{4z}{sd^2}-\frac{\zeta^2z^2}{s^2}-\frac{\zeta z}{s},
\qquad
\mathcal V=v(z)\partial_z,
\]
\[
v=F_s\left(\frac{4z}{sd}
 +\frac{\zeta^2z^2d}{s^2}
 +\frac{\zeta zd}{s}\right).
\tag{5}
\]
At the infinity section \(O\),
\[
h=\frac{3\beta-5}{6}z^{-4}
 +\frac{45+31\beta}{18}z^{-2}
 +1+O(z^2),
\tag{6}
\]
\[
v=A_4z^{-3}+A_2z^{-1}+O(z),\qquad
A_4=\frac{9+5\beta}{6},\quad
A_2=\frac{41-21\beta}{6}.
\tag{7}
\]
The regular constant in (6) is one, but \(h\) is not regular at \(O\). Its pole terms cannot be discarded before applying the deck action.

Let \(\gamma^2=\beta\). The other two fixed sections have
\[
P_\pm:\quad z=\pm\gamma,\quad s=-\beta z.
\]
At either section, \(d=0\), \(F_s=-2\), \(s'=0\), and \(d'=\beta\). Formula (5) therefore gives
\[
v=-\frac{8}{3}\frac1{t_\pm}+O(1),
\qquad t_\pm=z\mp\gamma.
\tag{8}
\]
The function \(h\) has a double pole at each \(P_\pm\); multiplication by \(b\) in (3) reduces the vector-field pole to a simple pole.

At the attachment nodes, \(Q'(r_j)=-\zeta^{2j}\) and \(b(r_j)=\zeta^j\). Thus
\[
\mathcal V(Y)=-\frac{bQ'h}{Y}
=
\begin{cases}
O(Y),&j=0,1,\\
Y^{-1}+O(Y),&j=2.
\end{cases}
\tag{9}
\]
The finite nonvacuum source consists only of
\[
A_4L_{-4}\mathbf1_O+A_2\omega_O
-\frac83(\omega_++\omega_-)+\omega_{A_2}^{(Y)}.
\tag{10}
\]
These are primal Virasoro descendants, but their displayed coefficients are not integral: \(v_3(A_4)=-1/2\), \(v_3(A_2)=-1\), and \(v_3(8/3)=-1\). Multiplication by three clears all these coefficients. This reflects the collision of \(O,P_+,P_-\), rather than a failure of the combined Cartier-pole expression to be integral.

## Completed current

A stress current needs its projective-connection component; see [Frenkel, “Vertex algebras and algebraic curves,” §§4.3 and 5.2–5.3](https://www.numdam.org/article/SB_1999-2000__42__299_0.pdf). Use the projective connection determined by the invariant differential. If \(\eta=e_t\,dt\), put
\[
\mathcal P_t
=\frac{e_t''}{e_t}
 -\frac32\left(\frac{e_t'}{e_t}\right)^2
=S\left(\int\eta,t\right).
\tag{11}
\]
The formula uses only \(\eta\) and its derivatives; no integral Abel logarithm is assumed. The expression \(T_t-(c/12)\mathcal P_t\) transforms as a quadratic differential.

The required local residues are

| Place | Projective connection | \(\operatorname{Res}(v\mathcal P_t\,dt)\) |
| --- | --- | --- |
| \(O\) | \(2\beta-36z^2+O(z^4)\) | \(-33-49\beta/3\) |
| Each \(P_\pm\) | \(\mathcal P_{t_\pm}(0)=-\beta\) | \(8\beta/3\) |
| Selected attachment \(A_2\) | \(\mathcal P_Y(0)=-4\beta\) | \(-4\beta\) |

For the middle row, differentiating \(s'=d^2/F_s\) gives \(s''(P_\pm)=0\); hence \(F_s'(P_\pm)=0\), \(F_s''(P_\pm)=-2\beta\), and (11) gives \(-\beta\). For the last row,
\[
\mathcal P_Y(0)
=-\frac{2Q''(r_j)}{Q'(r_j)^2}=-4\beta
\]
at every attachment node. The residue sum is \(-33-15\beta\).

Since \(c/12=2n\), the completed source, with all unmentioned insertions equal to the vacuum, is therefore
\[
\boxed{
W_{\mathrm{new}}
=A_4L_{-4}\mathbf1_O+A_2\omega_O
-\frac83(\omega_++\omega_-)
+\omega_{A_2}^{(Y)}
+6n(11+5\beta)\mathbf1.
}
\tag{12}
\]
This is the explicit generic-fiber Ward source. In the separated coordinate presentation, \(3W_{\mathrm{new}}\) is a finite integral primal Virasoro source. Equation (12) does not identify \(W_{\mathrm{new}}\) itself with an element of the original integral sheet source.

## Cyclic contact and original node scale

For completeness, the local Schwarzian terms can be retained individually. Write \(H_f=S(f)/6\), as in [the primal Virasoro calculation](virasoro-wild-norm.md). At \(O\),
\[
H_\sigma+H_{\sigma^2}=\beta-18z^2+O(z^4),
\]
so the vacuum term in the norm of its principal state is
\[
12n(A_2\beta-18A_4)=-2n(99+49\beta).
\]
At each \(P_\pm\), the local coordinate maps satisfy
\[
H_\sigma(0)=-\zeta/2,\qquad
H_{\sigma^2}(0)=\zeta^2/2.
\]
The norm of \(-8\omega_\pm/3\) consequently contributes \(16n\beta\). The total fixed-section Schwarzian contact is
\[
-66n(3+\beta).
\tag{13}
\]
The attachment coordinates \(Y\) are permuted identically and contribute no Schwarzian. Adding three times the vacuum term in (12) to (13) gives \(24n\beta\), proving the first equality in (1). Equivalently, (4) has principal state \(\sum_j\omega_j^{(Y)}\), and its projective-connection residue is \(3(-4\beta)\), giving the same completed current.

Finally retain the original coordinate
\[
q=a_{\mathrm{node}}Y,\qquad a_{\mathrm{node}}^2=-3\beta.
\]
The simple-pole state transforms as
\[
\omega_j^{(Y)}=a_{\mathrm{node}}^2\omega_j^{(q)},\qquad
\mathcal P_q(0)=\frac{-4\beta}{a_{\mathrm{node}}^2}=\frac43.
\tag{14}
\]
This proves the second equality in (1). For a deck-invariant conformal block with vacuum value \(a\), the resulting relation is precisely
\[
\boxed{3\,\ell(\omega^{(q)})=8na.}
\tag{15}
\]
The Fay selector supplies a concrete current and all its finite contact terms. It supplies no unit scalar relation beyond (15): the factor \(-3\beta\), the \(1/3\) in the separated fixed-point source, and the original-coordinate value \(\mathcal P_q(0)=4/3\) remain explicit. Establishing integrality of the original evaluator would be additional input. No unitarity hypothesis is used.
