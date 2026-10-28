# A balanced elliptic collision kernel and its cyclic remainder

The balanced kernel is globally periodic in both insertion variables. Its antisymmetric normalization satisfies an exact ternary tree relation whose remainder has only marked-identity poles and a constant. The remainder is not zero:

\[
\boxed{
H(x,y)H(y,z)+H(y,z)H(z,x)+H(z,x)H(x,y)
=-X(x)-X(y)-X(z)-\frac14.
}
\tag{1}
\]

All coefficients are integral over the original ring above three. No averaging by three enters. These are author derivations without an independent-review claim; the [entry](../ENTRY.md) was read in full, and the local collision source and original node evaluator are retained from [ternary-chiral-frobenius.md](ternary-chiral-frobenius.md#local-normal-product-collision).

## Kernel and normalization

Write
\[
K(t,q)=-\sum_{r\ge1}\frac{t^r}{1-q^r}
+\sum_{r\ge1}\frac{q^rt^{-r}}{1-q^r},
\qquad
s_1(q)=\sum_{r\ge1}\frac{r q^r}{1-q^r}.
\tag{2}
\]
The rational continuation of the \(q^0\) coefficient is \(K(t,0)=t/(t-1)\). Let
\[
X(t,q)=-(t\partial_t)K(t,q)-2s_1(q)
=\frac{t}{(t-1)^2}
+\sum_{r\ge1}\frac{r q^r}{1-q^r}(t^r+t^{-r}-2).
\tag{3}
\]
This is the original integral Tate coordinate. Put
\[
P(x,y)=K(x/y)-K(x)+K(y),
\qquad H(x,y)=P(x,y)-\frac12.
\tag{4}
\]
The accepted period \(K(qt)=K(t)-1\) and the direct identity \(K(t^{-1})=1-K(t)\) give
\[
P(qx,y)=P(x,qy)=P(x,y),\qquad
P(y,x)=1-P(x,y),\qquad H(y,x)=-H(x,y).
\tag{5}
\]
At a finite \(q\)-jet, (2)–(4) have explicit rational coefficients:
\[
[q^m]K(t,q)=\sum_{r\mid m}(t^{-r}-t^r)\quad(m>0),
\]
\[
[q^m]X(t,q)=\sum_{r\mid m}r(t^r+t^{-r}-2).
\tag{6}
\]
Thus only \(1/2\), a unit at three, is used in the balanced normalization. Periodicity is interpreted through the matched Tate annuli before truncation, not by treating nilpotent \(q\) as a unit.

## Exact square and tree identity

The two-variable addition identity is
\[
\boxed{
H(x,y)^2=X(x/y)+X(x)+X(y)+\frac14.
}
\tag{7}
\]
A proof preserving the constant is supplied below. Put
\[
A=H(x,y),\qquad B=H(y,z),\qquad C=H(z,x).
\]
Their sum is
\[
A+B+C=E(x/y)+E(y/z)+E(z/x),
\qquad E(t)=K(t)-\frac12.
\tag{8}
\]
Applying (7) with arguments \(x/z,y/z\) shows
\[
(A+B+C)^2=X(x/y)+X(y/z)+X(z/x)+\frac14.
\tag{9}
\]
Subtracting the three copies of (7) from (9), then dividing by the unit two, proves (1). Equivalently,
\[
\boxed{
\sum_{\mathrm{cyc}}P(x,y)P(y,z)-\sum_{\mathrm{cyc}}P(x,y)
=-X(x)-X(y)-X(z)-1.
}
\tag{10}
\]
The identity retains every marked-identity pole and its constant term. It does not reproduce the zero remainder of the sphere Cauchy partial-fraction identity.

## Proof with the constant retained

Let \(D=t\partial_t\). Directly from (2)–(3),
\[
X(t^{-1})=X(t),\qquad
X(1+s)=s^{-2}+s^{-1}+O(s^2).
\tag{11}
\]
The constant and linear coefficients in the second expansion are zero. The subtraction of \(2s_1(q)\) in (3) is needed for this normalization.

At the collision \(x=y(1+s)\), and at the marking \(x=1+s\), respectively,
\[
H(y(1+s),y)=s^{-1}+\frac12+X(y)s+O(s^2),
\]
\[
H(1+s,y)=-s^{-1}-\frac12-X(y)s+O(s^2).
\tag{12}
\]
For fixed \(y\), the function
\[
H(x,y)^2-X(x/y)-X(x)-X(y)
\]
is elliptic in \(x\). Its only possible poles are \(x=y\) and \(x=1\). Equations (11)–(12) cancel their full principal parts. Its constant value is \(1/4\), obtained at either of those points. This proves (7). One can first make this meromorphic argument on a complex Tate curve and then compare the explicit integral rational \(q\)-coefficients in (6); it proves every finite-jet identity over the original \(R\), with no division by three.

This is the present normalization of a degenerate Fay addition identity. For the general theta-function Fay relation, see [Matthes, arXiv:1806.04948v4, Proposition 2.3](https://arxiv.org/html/1806.04948v4#S2.SS1). The calculation above fixes the marked terms and constant directly, instead of importing a Weierstrass normalization involving \(1/12\).

## Differential coherence

The first logarithmic derivatives are exact:
\[
\boxed{
D_xH(x,y)=X(x)-X(x/y),\qquad
D_yH(x,y)=X(x/y)-X(y).
}
\tag{13}
\]
In particular, differentiation of the square identity gives
\[
2H(x,y)(X(x)-X(x/y))=DX(x/y)+DX(x),
\]
\[
2H(x,y)(X(x/y)-X(y))=-DX(x/y)+DX(y).
\tag{14}
\]
Adding them gives the algebraic chord identity
\[
\boxed{
2H(x,y)(X(x)-X(y))=DX(x)+DX(y).
}
\tag{15}
\]
It uses only the unit two. Thus the balanced function is an algebraic Tate function, with the apparent extra zero of \(X(x)-X(y)\) cancelled as expressed by (4); no logarithmic coordinate change is assumed.

For \(A=H(x,y)\), \(B=H(y,z)\), \(C=H(z,x)\), differentiating the tree relation in \(x\) gives
\[
\boxed{
(X(x)-X(x/y))(B+C)
+(X(z/x)-X(x))(A+B)
=-DX(x).
}
\tag{16}
\]
Its cyclic rotations supply the other two identities. Equation (16) retains the marked derivative contact; setting the right side to zero would change the higher-pole collision relation.

## An integral function with cyclic norm one

Let \(g\) act by \((x,y,z)\mapsto(y,z,x)\), and put \(N=1+g+g^2\). Define
\[
\boxed{
h_{\mathrm{tr}}(x,y,z)
=-4\bigl(H(x,y)H(y,z)+X(x)\bigr).
}
\tag{17}
\]
The tree identity gives the literal function identity
\[
\boxed{Nh_{\mathrm{tr}}=1.}
\tag{18}
\]
Thus there is an integral cyclic norm-one coefficient on the open three-point configuration away from the marked identity and pairwise collisions. It is available at every finite \(q\)-jet without averaging by three.

The action here permutes the point coordinates. The external VOA-sheet action initially fixes those coefficients, so its norm is not the norm in (18). The [global source note](global-ternary-collision.md#global-coefficient-trace-one-element) retains the point-permutation bar needed to compare those actions.

Equation (18) is not a nullhomotopy of the chiral complex. Multiplication by \(h_{\mathrm{tr}}\) does not commute with the chiral residue differential. Its poles produce the collision and marking terms below. In particular the coefficient-ring identity must not be used to declare the full marked complex acyclic.

## Full local expansion

For \(\ell\ge1\), define the integral coefficient
\[
\kappa_\ell(q)=
\sum_{m\ge1}q^m\sum_{r\mid m}
\left(\binom{-r}{\ell}-\binom r\ell\right).
\tag{19}
\]
Then
\[
K(1+s)=s^{-1}+1+\sum_{\ell\ge1}\kappa_\ell(q)s^\ell.
\tag{20}
\]
For a retained rational Tate coefficient \(f\), define its multiplicative Hasse coefficient by
\[
\mathsf D_\ell f(t)=[s^\ell]f(t(1+s)).
\tag{21}
\]
On \(t^r\), this is \(\binom r\ell t^r\). Definition (21), rather than division by \(\ell!\) in \(R\), is used.

Put
\[
a_\ell(y)=\kappa_\ell-\mathsf D_\ell K(y),
\qquad
b_\ell(y)=\mathsf D_\ell K(y^{-1})-\kappa_\ell.
\tag{22}
\]
The complete expansions are
\[
\boxed{
H(y(1+s),y)=s^{-1}+\frac12+\sum_{\ell\ge1}a_\ell(y)s^\ell,
}
\]
\[
\boxed{
H(1+s,y)=-s^{-1}-\frac12+\sum_{\ell\ge1}b_\ell(y)s^\ell.
}
\tag{23}
\]
Their first terms are
\[
a_1=X,\quad b_1=-X,\qquad
a_2=\frac{DX-X}{2},\quad b_2=\frac{DX+X}{2}.
\tag{24}
\]
Equations (19)–(23) provide every regular Taylor coefficient needed when the original endpoint OPE is singular. Fixed state support and a retained pole bound make the corresponding residue sums finite.

## Principal part of the norm-one coefficient

The following table gives the complete expansion through its constant term in a transverse variable \(s\). All other coordinates are held fixed and avoid the remaining divisors. Write \(H_{ab}=H(a,b)\), \(X_a=X(a)\).

| Divisor and coordinate | \(h_{\mathrm{tr}}\) through the constant term |
| --- | --- |
| \(x=y(1+s)\) | \(-4H_{yz}s^{-1}-2H_{yz}-4X_y+O(s)\) |
| \(y=z(1+s)\) | \(-4H_{xz}s^{-1}-2H_{xz}-4X_{x/z}+4X_z-4X_x+O(s)\) |
| \(z=x\) | No pole; restriction \(1+4X_{x/y}+4X_y\) |
| \(x=1+s\) | \(-4s^{-2}-4(1-H_{yz})s^{-1}+2H_{yz}+O(s)\) |
| \(y=1+s\) | \(4s^{-2}+4s^{-1}+1+4X_z+O(s)\) |
| \(z=1+s\) | \(-4H_{xy}s^{-1}-2H_{xy}-4X_x+O(s)\) |

Multiplication by the corresponding logarithmic differential \(ds/(1+s)\) changes the marking residues. Its principal coefficients are

| Divisor | Principal part of \(h_{\mathrm{tr}}\,d\log(\text{moving coordinate})\) |
| --- | --- |
| \(x=y\) | \(-4H_{yz}s^{-1}\,ds\) |
| \(y=z\) | \(-4H_{xz}s^{-1}\,ds\) |
| \(z=x\) | Zero |
| \(x=1\) | \((-4s^{-2}+4H_{yz}s^{-1})\,ds\) |
| \(y=1\) | \(4s^{-2}\,ds\) |
| \(z=1\) | \(-4H_{xy}s^{-1}\,ds\) |

These are literal kernel contacts. For a regular test section \(G(s)=G_0+sG_1+\cdots\), the associated residues are therefore
\[
\begin{array}{c|c}
\text{divisor}&\operatorname{Res}(h_{\mathrm{tr}}G\,d\log)\\\hline
x=y&-4H_{yz}G_0\\
y=z&-4H_{xz}G_0\\
z=x&0\\
x=1&-4G_1+4H_{yz}G_0\\
y=1&4G_1\\
z=1&-4H_{xy}G_0.
\end{array}
\tag{25}
\]
The \(G_1\) terms are first Hasse/translation contacts; the marked double poles cannot be treated as simple evaluation at the identity.

For a singular actual OPE, (25) is not the complete formula. If
\[
\frac{h_{\mathrm{tr}}(s)}{1+s}=\sum_{\ell\ge-2}h_\ell s^\ell,
\]
then the corresponding local residue with \(Y(a,s)b\) is
\[
\boxed{
\operatorname{Res}_s h_{\mathrm{tr}}(s)Y(a,s)b\,\frac{ds}{1+s}
=\sum_{\ell\ge-2}h_\ell\,a_\ell b.
}
\tag{26}
\]
Every nonzero singular OPE mode is retained. The full coefficients in (23), together with their products, supply the \(h_\ell\). Any state-frame factor is incorporated before this residue extraction. The separate-sheet regular-OPE case reduces to the principal-part contacts in (25).

## Simultaneous collision away from the marking

Keep \(z=t\ne1\), and choose
\[
y=t(1+v),\qquad x=t(1+v)(1+u).
\tag{27}
\]
The first two collision divisors are \(u=0\) and \(v=0\). Modulo functions regular in both \(u,v\), the complete principal part is
\[
\boxed{
h_{\mathrm{tr}}
\equiv-4\left[
\frac{H(t(1+v),t)}u
+\frac{H(t(1+u),t)-u^{-1}}v
\right].
}
\tag{28}
\]
Equivalently, using (23),
\[
h_{\mathrm{tr}}
\equiv-\frac4{uv}-\frac2u-\frac2v
-4\sum_{\ell\ge1}a_\ell(t)
\left(\frac{v^\ell}u+\frac{u^\ell}v\right).
\tag{29}
\]
The transverse logarithmic two-form is
\[
d\log x\wedge d\log y
=\frac{du\wedge dv}{(1+u)(1+v)}
\quad(z\text{ fixed}),
\]
so the iterated double residue of \(h_{\mathrm{tr}}\) is exactly \(-4\). The third pairwise diagonal is \(u+v+uv=0\); it has no separate pole for this chosen cyclic tree. The cyclic rotations supply the other two trees, and their full pole cancellation is (18).

## Collision at the marking

There is also a useful simultaneous scaling description at \(x=y=z=1\). Write \(a=x-1\), \(b=y-1\), \(c=z-1\). The exact nodal kernel is
\[
H_0(x,y)
=\frac{1+a}{a-b}-\frac1a+\frac1b-\frac12.
\tag{30}
\]
For every positive \(q\)-coefficient, the correction \(H_m(x,y)\) is a Laurent polynomial divisible by
\[
(x-1)(y-1)(x-y).
\tag{31}
\]
Indeed each divisor-sum summand from (6) vanishes on all three indicated divisors. Likewise \(X_m(x)\) is divisible by \((x-1)^2\).

Under the simultaneous scaling \(a=\varepsilon a_0,b=\varepsilon b_0,c=\varepsilon c_0\), with fixed distinct nonzero directions, every positive-\(q\) correction to \(h_{\mathrm{tr}}\) is \(O(\varepsilon^2)\). Thus all negative-degree and constant terms at this deepest collision come from the exact rational expression
\[
\boxed{
h_{\mathrm{tr},0}
=-4\left[
\left(\frac{1+a}{a-b}-\frac1a+\frac1b-\frac12\right)
\left(\frac{1+b}{b-c}-\frac1b+\frac1c-\frac12\right)
+\frac{1+a}{a^2}
\right].
}
\tag{32}
\]
For example, with
\[
L(a,b)=\frac1{a-b}-\frac1a+\frac1b,
\]
its homogeneous degree \(-2\) part is
\[
-4\left(L(a,b)L(b,c)+a^{-2}\right).
\tag{33}
\]
Equation (32), not only (33), retains the lower-pole and constant contacts. Statements (31)–(33) describe the exceptional scaling chart; they do not suppress the proper transforms of the individual collision divisors.

## Source implication

The established new kernel data are the periodic balance (5), exact Fay remainder (1), differential coherence (13)–(16), norm-one coefficient (17)–(18), and complete residue data (23)–(33). They hold before any use of holomorphicity and use the original \(q\)-jet and marked identity.

A global chiral comparison may multiply the actual source by \(h_{\mathrm{tr}}\), but its differential must include every collision and marking contact listed above, with the original state and literal functional-dual endpoints. The norm-one identity localizes that comparison to explicit boundary strata; it does not annihilate the selected dual residue by itself. The full actual global chain and endpoint source are constructed separately by the parent branch. No general divisibility statement is proved here.
