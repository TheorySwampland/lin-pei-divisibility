# An unequal-current circle cycle and its selected period

There is a nonzero labelled circle cycle built from unequal current inputs and their actual normal products. Its first-energy sphere image is not zero as a formal one-chain, but it has an explicit integral chiral two-chain primitive when the third current is the bracket of the first two. Its cubic period in that selected sphere source is therefore zero at the fixed original normalization.

The calculation retains the original dual frames, every current contact, and the vacuum correction. A general-energy collision identity is also given; it leaves an explicit endpoint and vacuum-path source at higher grades. No general vanishing of that higher-grade period, and no proof of Lin–Pei, is claimed. These are author derivations awaiting independent review.

## An actual unequal-input circle cycle

Use the conformal integral seed \(S\) over the DVR \(R\) above three. Put \(J=S_1\), and write

\[
[a,b]=a_0b,\qquad
a_1b=\kappa(a,b)\mathbf1,\qquad
q_{ab}=a_{-1}b.
\tag{1}
\]

All currents are quasiprimary. The current form \(\kappa=-B|_{V_1}\) is integral and invariant, and \(a_jb=0\) for \(j\ge2\).

Take actual currents \(a,b,c\in J\) satisfying

\[
\kappa(a,c)=\kappa(b,c)=0.
\tag{2}
\]

In the labelled ordinary-circle presentation define

\[
\begin{aligned}
\zeta(a,b;c)={}&
2[q_{ab},c]-2[a,q_{bc}]-2[b,q_{ac}]\\
&-[T[a,b],c]-[Ta,[b,c]]-[Tb,[a,c]]\\
&-2[a,[b,c]]-2[b,[a,c]].
\end{aligned}
\tag{3}
\]

This is a literal integral chain with nonvacuum inputs. Its state boundary is zero:

\[
\boxed{d_\circ\zeta(a,b;c)=0.}
\tag{4}
\]

To prove this, expand the normal-product modes using the actual iterate formula. Under (2), the central terms vanish and one obtains

\[
\begin{aligned}
q_{ab}\circ c-a\circ q_{bc}-b\circ q_{ac}
={}&([a,b]_{-3}+[a,b]_{-2})c\\
&+(a_{-3}+2a_{-2}+a_{-1})[b,c]\\
&+(b_{-3}+2b_{-2}+b_{-1})[a,c].
\end{aligned}
\tag{5}
\]

For example,

\[
(q_{ab})_m
=\sum_{j\ge0}a_{-1-j}b_{m+j}
+\sum_{j\ge0}b_{m-1-j}a_j.
\]

Apply this for \(m=-2,-1,0\), with coefficients \(1,2,1\). Commuting \(b_{-2}\) and \(b_{-1}\) past \(a_{-1}\) produces the first line of (5). The terms \(a_0c,b_0c\) produce the other two lines. The omitted central contributions before imposing (2) are exactly

\[
\kappa(b,c)(T^{[3]}+2T^{[2]}+T)a
+\kappa(a,c)(T^{[3]}+2T^{[2]}+T)b,
\]

so no nonzero current contraction has been dropped.

For currents \(x,y\),

\[
x\circ y=(x_{-2}+x_{-1})y,\qquad
(Tx)\circ y=2(x_{-3}+x_{-2})y.
\]

Multiplying (5) by two now gives exactly (4).

A useful choice is

\[
c=[a,b].
\tag{6}
\]

Invariance of \(\kappa\) makes (2) automatic. If \(c\ne0\) and \(\kappa(a,b)\ne0\), the labelled cycle (3) is nonzero. Indeed, in its label bidegree \((2,1)\), pairing the first slot with \(\omega\) leaves

\[
2B(\omega,q_{ab})c=2\kappa(a,b)c\ne0.
\]

Every derivative-current term in that bidegree pairs trivially with \(\omega\), since \(L_1\omega=0\). Such a pair exists in any simple current factor, and may be scaled into the original seed. This is a structural test of the cycle, not a VOA-family divisibility calculation.

## Exact first-energy sphere image

Use the actual transport \(\mathcal Z_m\) in [ternary-conformal-transgression.md, equations (40)–(42)](ternary-conformal-transgression.md#a-focused-actual-circle-cycle-calculation). Its definition retains a basis of \(P_m\), its original functional dual, and all lower-grade terms \(h_{m-s}(K_s)\).

For \(x\in J\), let

\[
\varphi_x=\kappa(x,-)\in P_1^*,
\]

extended by zero on the other grades. Let \(\varphi_0\) be the vacuum functional with \(\varphi_0(\mathbf1)=1\). Write

\[
\mathcal N_{ab;c}
=z^0q_{ab}\otimes\varphi_c\otimes\mathbf1,
\qquad
\mathcal L_{x;y}
=z^{-1}x\otimes\varphi_y\otimes\mathbf1.
\tag{7}
\]

The contractions defining \(\varphi_x\) come from the literal original dual frame:

\[
\sum_i\kappa(x,e_i)\varphi_i=\kappa(x,-).
\]

No replacement of the original coevaluation is made.

At \(m=s=1\), the current normal product has

\[
(q_{ab})_0\mathbf1=0,\qquad
(q_{ab})_2x=-\kappa([a,b],x)\mathbf1.
\tag{8}
\]

The second identity follows from the iterate formula: only \(b_1a_0x\) survives. Consequently the selected one-chains satisfy

\[
\begin{aligned}
\mathcal G_{1,1}(q_{ab},c)
&=\mathcal N_{ab;c}+\mathcal L_{c;[a,b]},\\
\mathcal G_{1,1}(a,q_{bc})
&=-\mathcal L_{a;[b,c]}-\mathcal N_{bc;a},\\
\mathcal G_{1,1}(b,q_{ac})
&=-\mathcal L_{b;[a,c]}-\mathcal N_{ac;b}.
\end{aligned}
\tag{9}
\]

The translation quotient in the sphere source also gives

\[
\mathcal G_{1,1}(Tx,y)=2\mathcal L_{y;x},\qquad
\mathcal G_{1,1}(x,y)=\mathcal L_{x;y}-\mathcal L_{y;x}.
\tag{10}
\]

Substitute every row of (3) into (9)–(10). All \(\mathcal L\)-terms cancel. The retained \(h_0(K)\) terms sum to zero as well: each \(K\) acts on the one-dimensional vacuum, and their sum is the trace of \(o(d_\circ\zeta)\) on \(V_1\), which vanishes by the actual state equality (4). Thus

\[
\boxed{
\mathcal Z_1(\zeta(a,b;c))
=2\bigl(
\mathcal N_{ab;c}+\mathcal N_{bc;a}+\mathcal N_{ac;b}
\bigr).
}
\tag{11}
\]

The remaining normal-product cycle is genuine. Its vanishing in homology requires the collision calculation below; it is not the immediate symmetric-label cancellation of the stress cycle.

## A literal chiral collision primitive

Use the sign convention of Cardoso–van Ekeren–Guzman–Heluani, [arXiv:2408.06444v1, equation (4.2)](https://arxiv.org/html/2408.06444v1#S4). In that convention the collision part of \(d_2\) has a minus sign and the two infinity contacts below have plus signs.

Define the actual two-chain

\[
\mathcal B(a,b;c)
=\frac1{z_1-z_2}\,
a\otimes b\otimes\varphi_c\otimes\mathbf1.
\tag{12}
\]

The rational kernel belongs to the integral two-point configuration ring. The current modes and functionals are those of the original seed. The explicit differential is

\[
\boxed{
d_2\mathcal B(a,b;c)
=-\mathcal N_{ab;c}
+\kappa(c,a)\mathcal C_b
+\kappa(c,b)\mathcal C_a,
}
\tag{13}
\]

where

\[
\mathcal C_x=z^0x\otimes\varphi_0\otimes\mathbf1.
\tag{14}
\]

For the collision, \((z_1-z_2)^{-1}Y(a,z_1-z_2)b\) has residue \(a_{-1}b\), giving the first term of (13). Both finite-zero endpoint residues vanish by vacuum creation. At infinity,

\[
\frac1{z_1-z_2}
=\sum_{j\ge0}z_2^jz_1^{-j-1},
\qquad
\frac1{z_1-z_2}
=-\sum_{j\ge0}z_1^jz_2^{-j-1},
\]

in the respective expansion regions. Only \(j=0\) survives against the weight-one functional \(\varphi_c\). Combining these expansions with the contragredient sign and the differential signs in equation (4.2) gives the two positive contacts in (13).

Sum (13) for \((a,b;c)\), \((b,c;a)\), and \((a,c;b)\). Equation (11) yields the homology identity

\[
\boxed{
[\mathcal Z_1(\zeta)]
=4\bigl[
\kappa(a,b)\mathcal C_c
+\kappa(a,c)\mathcal C_b
+\kappa(b,c)\mathcal C_a
\bigr].
}
\tag{15}
\]

Under (2), the residual is exactly \(4\kappa(a,b)[\mathcal C_c]\). This is the full current contact; it has not been suppressed.

For the choice \(c=[a,b]\), take

\[
\mathcal A(a,b)
=1\cdot a\otimes b\otimes\varphi_0\otimes\mathbf1.
\]

Both endpoint residues vanish, and the collision residue is \(a_0b\). Hence

\[
d_2\mathcal A(a,b)=-\mathcal C_{[a,b]}.
\tag{16}
\]

Combining (13) and (16) gives a complete integral primitive:

\[
\boxed{
\begin{aligned}
\mathcal H(a,b)
={}&-2\bigl(
\mathcal B(a,b;c)+\mathcal B(b,c;a)+\mathcal B(a,c;b)
\bigr)\\
&-4\kappa(a,b)\mathcal A(a,b),
\qquad c=[a,b],\\
d_2\mathcal H(a,b)
={}&\mathcal Z_1(\zeta(a,b;[a,b])).
\end{aligned}
}
\tag{17}
\]

Every coefficient is integral. No inverse of two or three, no new dual pairing, and no change of the clearing scalar \(\alpha\) occurs. More generally, (15) is killed by this kind of explicit current primitive whenever the displayed residual current belongs to the integral bracket module \([J,J]\).

The source paper identifies its full complex with chiral homology over \(\mathbb C\). Only its explicit differential and contragredient formulas are used here: (12)–(17) are literal residue identities over \(R\), not an invocation of a mixed-characteristic geometric comparison theorem.

## The selected cubic period is zero at this grade

Let \(z=\mathcal Z_1(\zeta(a,b;[a,b]))\) and \(b=\mathcal H(a,b)\), so \(db=z\). The boundary formula for the signed cyclic cube in [ternary-conformal-transgression.md, equation (38)](ternary-conformal-transgression.md#primitive-variation-retains-a-nonlinear-period) supplies the integral total chain

\[
(bzz)_{(2,4)}+(bbz)_{(3,5)}+(bbb)_{(4,6)}
\]

whose total differential is \(z^{\otimes3}\). Therefore

\[
\boxed{\gamma([\mathcal Z_1(\zeta)])=0.}
\tag{18}
\]

This genuinely nonzero circle variation cannot change the comparison through its first-energy selected sphere period, at the fixed original primitive normalization. The statement concerns the sphere transport (40)–(42); it does not identify every higher relation in the labelled circle presentation with a geometric chiral relation.

## A finite collision reduction at arbitrary energy

The same collision kernel has a useful complete form in higher grade. For currents \(a,b\), a homogeneous functional \(\varphi\in P_m^*\), a state \(v\in P_r\), and \(s=m-r\ge1\), put

\[
\mathcal B_s(a,b;\varphi,v)
=\frac{z_2^{\,1-s}}{z_1-z_2}
a\otimes b\otimes\varphi\otimes v.
\tag{19}
\]

Write \(J_{x,t}=z^{-t}x\) for a current and \(J_{q_{ab},s}=z^{1-s}q_{ab}\). The exact endpoint expansion is

\[
\begin{aligned}
d_2\mathcal B_s(a,b;\varphi,v)
={}&-J_{q_{ab},s}\otimes\varphi\otimes v\\
&+\sum_{j=0}^{r}J_{b,s+j}\otimes\varphi\otimes a_jv\\
&+\sum_{j=0}^{m-1}J_{b,s-j-1}\otimes(\varphi\circ a_{-j-1})\otimes v\\
&+\sum_{j=0}^{m-1}J_{a,j+1}\otimes\varphi\otimes b_{j+1-s}v\\
&+\sum_{j=0}^{r}J_{a,-j}\otimes(\varphi\circ b_{-s-j})\otimes v.
\end{aligned}
\tag{20}
\]

This follows by the four expansions of the kernel at zero and infinity. The displayed bounds are forced by the actual endpoint grades, so all sums are finite. No endpoint action has been replaced by a rank.

For the complete sphere cycle \(\mathcal Z_m(\zeta)\), define

\[
\begin{aligned}
\mathcal B_m
=2\sum_{s=1}^{m}s\sum_i\bigl(
&\mathcal B_s(a,b;\varphi_i,c_se_i)\\
+&\mathcal B_s(b,c;\varphi_i,a_se_i)\\
+&\mathcal B_s(a,c;\varphi_i,b_se_i)
\bigr),
\end{aligned}
\tag{21}
\]

using the original dual frame of \(P_m\). Let \(\mathcal N_m\) be the positive sum of the three normal-product insertion terms obtained from the first line of (20), with the coefficients in (21), and let \(\mathcal E_m\) be the sum of all four endpoint lines of (20) with those coefficients. Then

\[
\boxed{
d_2\mathcal B_m=-\mathcal N_m+\mathcal E_m,\qquad
[\mathcal Z_m(\zeta)]
=[\mathcal Z_m(\zeta)-\mathcal N_m+\mathcal E_m].
}
\tag{22}
\]

Thus every normal-product insertion has a specified integral collision replacement. The right side retains all current endpoint sums and the original \(h_{m-s}(K_s)\) contributions from (42). At \(m=1\) it reduces to (15), and (17) closes it. At \(m>1\), those endpoint and vacuum-path terms have not been proved to cancel or to have zero cubic period.

The original critical grade is \(m=n\). Consequently (18) is a completed first-energy source calculation, not a universal assertion about the critical period for arbitrary \(n\). Equation (22) is the explicit higher-grade residual available for further work. Any extension of the vanishing argument must control that complete source and its Ward observation while keeping the fixed \(\alpha\); generic rational vanishing over \(K\) would not provide the integral primitive required at three.
