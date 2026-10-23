# Two mark current lift

Status: one explicit scalar interpolant lifts every finite reflected resonant current to an actual two-mark Tate current. It uses only the units separating the two marks and integral Hasse derivatives. Its auxiliary action on the genuine vertex-algebra vacuum is an explicit finite creation state in the same label ideal; that state is retained. The construction does not remove the auxiliary point or prove a change-of-channel isomorphism. Written 2026-10-23.

## Scope and selected jet

The [entry](../ENTRY.md) was read in full. Let \(R\) be the coefficient DVR and put

\[
S=R[t,t^{-1},(t-1)^{-1}],\qquad x=z-1.
\tag{1}
\]

The main mark is \(z=1\), the auxiliary mark is \(z=t\), and the node is the usual pair \(0,\infty\). The inverted factors in (1) express that both marks are smooth and disjoint; no residue-characteristic integer is inverted.

For a label \(\alpha\in A_h\), the reflected finite resonant mode operator has local coefficient

\[
Q^n x^{-1}(1+x)^{n+h}.
\tag{2}
\]

Its input states have weights at most \(3n-1\). In the accepted logarithmic state frame, division by \((1+x)^{h-1}\) leaves the scalar target

\[
\boxed{F_n^{\rm tar}(z)=\frac{z^{n+1}}{z-1},}
\tag{3}
\]

which is independent of \(h\). Choose a jet length

\[
L\ge h+3n-1.
\tag{4}
\]

A scalar error in \(x^L S[[x]]\) changes the current by modes of index at least \(L\). Such a mode acts on weight \(m\le3n-1\) with output weight \(h+m-L-1<0\), so its action is zero. The single choice \(L=4n-1\) works for every descendant label with \(1\le h\le n\).

Because the current carries \(Q^n\) and the selected comparison is modulo \(Q^{n+1}\), it is enough to match the \(Q^0\) jet of (3). The current itself will nevertheless have a full integral Tate lift.

## Explicit interpolation on the nodal normalization

Set

\[
s=\frac{z-1}{z-t},\qquad
x=\frac{(1-t)s}{1-s},\qquad
z=\frac{1-ts}{1-s}.
\tag{5}
\]

The change from \(x\) to \(s\) has a unit linear coefficient over \(S\). Begin with the rational Cauchy difference

\[
C_0(z)=\frac z{z-1}-\frac z{z-t}.
\tag{6}
\]

It has principal coefficient \(1/x\) at the main mark and value zero at both nodes. The regular difference from (3), expressed in \(s\), is

\[
G_n(s)=\frac{1-ts}{(1-t)s}
\left(\frac{(1-ts)^n}{(1-s)^n}-(1-s)\right)
\in S[[s]].
\tag{7}
\]

The apparent pole at \(s=0\) cancels. Let \(P(s)\in S[s]\) be its truncation modulo \(s^L\). Define

\[
\delta=P(1)-P(t^{-1}),\qquad
B_L(s)=s^L(s-t^{-1}),
\]
\[
\boxed{
F_0(z)=C_0(z)+P(s)
-\frac{\delta}{1-t^{-1}}B_L(s).
}
\tag{8}
\]

The final denominator is a unit of \(S\). Since \(B_L\) vanishes to order \(L\) at the main mark, (8) satisfies

\[
F_0(z)-F_n^{\rm tar}(z)\in x^L S[[x]].
\tag{9}
\]

At the two nodes, \(s(0)=t^{-1}\) and \(s(\infty)=1\). Thus

\[
F_0(0)=F_0(\infty)=P(t^{-1}).
\tag{10}
\]

This is exactly the nodal matching condition for a regular scalar function. Its only poles are the simple pole at \(1\) and a pole of order at most \(L+1\) at \(t\).

The use of \(B_L=s^L(s-t^{-1})\) matters integrally. A single correcting monomial \(s^L\) would require division by \(1-t^{-L}\), which need not be a unit on the separated-mark base. The two consecutive powers in (8) require only \(1-t^{-1}\), already a geometric unit.

## A full integral Tate lift

Let \(Z(z,Q)\) be the accepted integral Tate zeta kernel, with \(Q^0\)-term \(z/(z-1)\) and quasiperiod independent of the marked parameter. Write

\[
C(z,t,Q)=Z(z,Q)-Z(z/t,Q),
\]
\[
E_j(z,t,Q)=\partial_t^{(j)}Z(z/t,Q),
\qquad j\ge1,
\tag{11}
\]

where \(\partial_t^{(j)}\) is the Hasse derivative. Both expressions are elliptic: the quasiperiod cancels in the first and differentiates to zero in the second. Their constant terms are

\[
C(z,t,0)=C_0(z),\qquad
E_j(z,t,0)=\frac z{(z-t)^{j+1}}.
\tag{12}
\]

They are integral at every prime. For example, the positive \(Q\)-coefficients of the derivative use only the integer binomials \(\binom{-r}{j}\) and \(\binom rj\) differentiating \(t^{-r}\) and \(t^r\). No division by \(j!\) in the coefficient ring is involved.

There is a unique decomposition

\[
F_0-C_0=c_0+\sum_{j=1}^L e_j\frac z{(z-t)^{j+1}},
\qquad c_0=P(t^{-1}),\quad e_j\in S.
\tag{13}
\]

Indeed, subtracting \(c_0\) leaves a rational function with pole order at most \(L+1\) at \(t\), vanishing at \(0\) and \(\infty\). It has the form \(zR(z)/(z-t)^{L+1}\), with \(\deg R\le L-1\). Expanding \(R\) in powers of \(z-t\) gives exactly (13), integrally and uniquely.

Define

\[
\boxed{
F_n^{(L)}(z,t,Q)
=C(z,t,Q)+c_0+\sum_{j=1}^Le_jE_j(z,t,Q).
}
\tag{14}
\]

This is an actual integral elliptic function with poles only at the two marks. It is regular on the old node charts. For the latter assertion, use \(zw=Q\) in the accepted zeta expansion: terms \(Q^rz^{-r}\) become \(w^r\), the remaining terms are regular powers of \(z\), and the denominators \(z-t\) and \(1-tw\) are units at the node. Constants associated with the zeta quasiperiod cancel in \(C\) and disappear in each \(E_j\). Hasse differentiation preserves these regular expansions.

For every \(\alpha\in A_h\), the desired global current is

\[
\boxed{
\mathcal J_{n,h}^{(L)}(\alpha)
=Q^nF_n^{(L)}(z,t,Q)z^{h-1}\alpha\,dz.
}
\tag{15}
\]

The accepted current-coordinate extension includes the usual opposite-branch divided descendants. If \(\alpha\) lies in the actual coordinate-stable ideal \(I\), all those labels remain in \(I\).

Equations (4), (9), and (14) prove that the main-mark action of (15), on every input of weight at most \(3n-1\), is exactly (2) modulo \(Q^{n+1}\). Thus one interpolant with \(L=4n-1\) serves every label in the selected reflected resonant chain.

## The retained auxiliary creation state

Put a genuine \(A\)-vacuum at the auxiliary mark. In its multiplicative local coordinate \(v=z/t-1\), define

\[
\gamma_{n,h,L,r}(t)
=[v^{-r}]\left((1+v)^{h-1}F_0(t(1+v))\right),
\qquad 1\le r\le L+1.
\tag{16}
\]

This uses the same logarithmic state-frame convention as the main-mark current. The auxiliary residue of (15) on the vacuum is, modulo \(Q^{n+1}\), the explicit finite creation state

\[
\boxed{
Q^n\mathcal K_{n,h,L}(\alpha),\qquad
\mathcal K_{n,h,L}(\alpha)
=\sum_{r=1}^{L+1}
\gamma_{n,h,L,r}(t)\,T^{(r-1)}\alpha.
}
\tag{17}
\]

Every coefficient belongs to \(S\). The state has weights between \(h\) and \(h+L\). For the common length \(L=4n-1\), these are at most \(5n-1\). If \(\alpha\in I\), then \(\mathcal K_{n,h,L}(\alpha)\in I\) by divided-translation stability. It is not generally zero in the genuine vacuum module \(A\).

For a main-mark state \(u\) in the permitted range, the actual global Ward boundary is therefore

\[
\boxed{
d[\mathcal J_{n,h}^{(L)}(\alpha);u\otimes\mathbf1]
=Q^nP_\alpha(x^{-1}(1+x)^{n+h})u\otimes\mathbf1
+Q^nu\otimes\mathcal K_{n,h,L}(\alpha)
\pmod{Q^{n+1}}.
}
\tag{18}
\]

Both marks and their actual module fields occur in (18). Replacing the auxiliary vacuum by \(A/I\) would delete the second term, but would change the vacuum object and lose the comparison required for the original linking. The construction instead retains (17) for the subsequent collision, propagation, or relative-cone calculation.

This is an explicit integral two-mark lift of the finite selected current, with a controlled auxiliary compensator. It does not assert that forgetting the auxiliary mark is an isomorphism on the required integral derived Ward object. The remaining channel map must act on the actual creation term (17), rather than discard it.
