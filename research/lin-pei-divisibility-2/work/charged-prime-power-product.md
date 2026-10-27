# Prime-power kernel for the charged source

Author derivation, batch 45, from synchronized commit \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) and current next step were read in full. A simultaneous change of every higher-Zhu product in the particular complete source \(F_h-X_h\) has an actual factor \(p\), with exactly the original two top coevaluations. The change is a finite integer combination of actual modes. It preserves the subtraction, every regular component, and the subsequent literal reflection and singular-return construction.

The simpler complete source that remains need not vanish. Thus the result gives a relative valuation gain and a concrete replacement for the next calculation, not the required absolute canonical normalization or a full physical-circle witness.

## Integral product kernel

Let \(p\) be the residue prime. Fix \(h\ge1\) and a power \(Q=p^r\), \(r\ge1\), such that

\[
h<Q\le2h+1,
\qquad
b=Q-1-h\in\{0,\ldots,h\}.
\tag{1}
\]

Use the actual product from the [primitive charged source](charged-primitive-state-source.md), extended componentwise in the first input:

\[
\begin{aligned}
\mu_h(a,y)=a*_h y
&=\operatorname{Res}_z
\frac{(1+z)^{d+h}}{z^{h+1}}
B_h(z^{-1})Y(a,z)y,
\qquad \operatorname{wt}a=d,\\
B_h(x)&=\sum_{s=0}^{h}(-1)^s\binom{h+s}{s}x^s.
\end{aligned}
\tag{2}
\]

The exact integer polynomial

\[
\boxed{
J_{h,Q}(x)=\frac{B_h(x)-(1+x)^b}{p}\in\mathbb Z[x]
}
\tag{3}
\]

is well-defined. Indeed, \(B_h\) is the Taylor truncation through degree \(h\) of \((1+x)^{-h-1}\). In characteristic \(p\),

\[
(1+x)^{-h-1}
=\frac{(1+x)^b}{1+x^Q}
\equiv(1+x)^b\pmod{x^{h+1}}.
\tag{4}
\]

Since \(b\le h\), the right side is its entire polynomial, proving (3). This proof does not divide a state or a circle class by \(p\).

Define two actual bilinear state operations by finite residues:

\[
\boxed{
\begin{aligned}
\nu_Q(a,y)
&=\operatorname{Res}_z
\frac{(1+z)^{d+Q-1}}{z^Q}Y(a,z)y,\\
\Delta_{h,Q}(a,y)
&=\operatorname{Res}_z
\frac{(1+z)^{d+h}}{z^{h+1}}
J_{h,Q}(z^{-1})Y(a,z)y.
\end{aligned}}
\tag{5}
\]

Equation (3), including every coefficient, gives the exact state identity

\[
\boxed{\mu_h=\nu_Q+p\Delta_{h,Q}.}
\tag{6}
\]

All coefficients in \(\Delta_{h,Q}\) are integers. Its modes lie between \(-2h-1\) and \(d-1\); the mode \(d-1\) has zero coefficient because \(J_{h,Q}(0)=0\). The modes in \(\nu_Q\) lie between \(-Q\) and \(d-1\), within the same interval by (1). Therefore the replacement introduces no new unbounded mode family.

In particular \(*_h\equiv*_{Q-1}\equiv\nu_Q\pmod p\) as actual state operations. Only the kernels are compared: the original charged top weight is still \(h\), and its original singular commutator is not replaced by one of weight \(Q-1\).

For later calculations one may also use the coefficient-finite characteristic-\(p\) form

\[
\nu_Q(a,y)
\equiv\operatorname{Res}_z
(1+z)^{d-1}(z^{-Q}+1)Y(a,z)y
\pmod p.
\tag{7}
\]

For \(d=0\), the power \((1+z)^{-1}\) is expanded at zero; truncation makes the residue finite. For a charged top label of weight \(h<Q\), the \(z^{-Q}\) part consists entirely of modes at most \(-2\), while the second part is its full singular commutator. Both parts remain in the source.

## Choice of the auxiliary prime

At \(p=2\), the least power \(Q>h\) always satisfies (1). At \(p=3\), (1) is a condition on the chosen auxiliary length, not a property of every \(h\).

It is compatible with the standing choice \(h=nm\), where \(m>\max(2n,3)\) is prime and a unit at \(p\). For an arbitrarily large power \(Q=p^r\), put

\[
M=\left\lfloor\frac{Q-1}{2n}\right\rfloor.
\tag{8}
\]

Bertrand's theorem supplies a prime \(M<m<2M\) once \(M>1\); a primary proof is [Erdős, *Beweis eines Satzes von Tschebyschef*, pp. 194–198](https://users.renyi.hu/~p_erdos/1932-01.pdf). Since \(m\) is an integer greater than \(M\),

\[
\frac{Q-1}{2}<nm<Q-1<Q.
\tag{9}
\]

Taking \(Q\) sufficiently large ensures the stated size and unit restrictions. Thus the kernel reduction is available along arbitrarily large allowed auxiliary primes; it is not a divisibility check of any VOA family.

## Complete four-top source

Retain the original actual charged tops \(u_i,v^i\), their two coevaluations, \(\epsilon=(-1)^h\), and

\[
K_{ij}=\sum_{\ell=0}^{h-1}
\binom{h-1}{\ell}(u_i)_\ell v^j.
\tag{10}
\]

In particular, \(K_{ij}\) is unchanged. Write \(\nu=\nu_Q\), \(\Delta=\Delta_{h,Q}\), and introduce an indeterminate \(s\). The following operations and states are literal finite expressions:

\[
\begin{aligned}
\mu_s&=\nu+s\Delta,\\
\theta_s&=\epsilon\sum_i\mu_s(v^i,u_i)=A+sB,\\
A&=\epsilon\sum_i\nu(v^i,u_i),
\qquad B=\epsilon\sum_i\Delta(v^i,u_i),\\
\mathscr Y(s)
&=\mu_s(\theta_s,\theta_s)
-\sum_{i,j}\mu_s\bigl(v^i,\mu_s(K_{ij},u_j)\bigr).
\end{aligned}
\tag{11}
\]

Every product has its displayed bracketing. Equation (6) gives

\[
\boxed{
F_h-X_h=\mathscr Y(p)
=Y_0+pY_1+p^2Y_2+p^3Y_3,}
\tag{12}
\]

with actual integer-mode state labels

\[
\boxed{
\begin{aligned}
Y_0={}&\nu(A,A)
-\sum_{i,j}\nu\bigl(v^i,\nu(K_{ij},u_j)\bigr),\\
Y_1={}&\nu(B,A)+\nu(A,B)+\Delta(A,A)\\
&-\sum_{i,j}\left[
\Delta\bigl(v^i,\nu(K_{ij},u_j)\bigr)
+\nu\bigl(v^i,\Delta(K_{ij},u_j)\bigr)\right],\\
Y_2={}&\nu(B,B)+\Delta(B,A)+\Delta(A,B)
-\sum_{i,j}\Delta\bigl(v^i,\Delta(K_{ij},u_j)\bigr),\\
Y_3={}&\Delta(B,B).
\end{aligned}}
\tag{13}
\]

No commutativity or associativity is used to combine the cross terms. Each \(Y_j\) has exactly the two original opposite-top dual insertions. There is no new pairing or coevaluation.

The mode bounds after (6) preserve the original finite ranges: \(A,B\) have weights between \(h\) and \(4h\); the first part of (11) has weights through \(10h\), and its nested second part has weights through \(8h-1\). The latter uses only opposite charged labels and neutral intermediate labels, with charged intermediate weight at most \(5h-1\). Thus the source assumptions used for the actual three-sector \(F_h-X_h\) construction suffice for these same expressions.

Suppose the prescribed scalar \(c=\pi^\delta\) clears each original negative top label and the stated finite three-sector state operations are integral. Then

\[
c^2Y_j\in M_0\quad(0\le j\le3),
\qquad
\boxed{c^2(F_h-X_h-Y_0)\in pM_0,}
\tag{14}
\]

where \(M_0\) is that actual magnetic neutral lattice. This is an actual relative gain at the original two-dual clearing. It does not identify \(M_0\) with the canonical seed tensor lattice.

## Complete canonical numerator

The same gain has an exact canonical numerator form. For a homogeneous first input of weight \(a\), define the integer weight coefficients

\[
\begin{aligned}
\eta_{a,k}&=\binom{a+Q-1}{k},\\
\xi_{a,k}&=[x^k](1+x)^{a+h}J_{h,Q}(x),\\
C_{a,k}(s)&=\eta_{a,k}+s\xi_{a,k},
\qquad
\beta_a(s)=C_{h,a-h}(s).
\end{aligned}
\tag{15}
\]

Then

\[
\bigl(\mu_s(x_a,y_t)\bigr)_{[d]}
=C_{a,d-t}(s)(x_a)_{a+t-d-1}y_t,
\qquad
C_{a,k}(p)=p_{a,k},
\tag{16}
\]

where \(p_{a,k}\) is the coefficient of the [complete neutral reconstruction](charged-neutral-source-reconstruction.md#exact-weight-coefficient).

Retain its paired canonical bases, actual fused state \(Q_{a,t,d}\), full two-field return \(\mathcal L_{a,t,d}\), fixed singular coefficient \(\gamma_a\), and original root-action traces. In its complete numerator, make only the replacements

\[
\beta_a\longmapsto\beta_a(s),
\qquad p_{a,k}\longmapsto C_{a,k}(s).
\tag{17}
\]

This defines the explicit integral polynomial

\[
\begin{aligned}
\mathcal N_{a,O;d}(b;s)
={}&\beta_a(s)\sum_{t=h}^{4h}
\beta_t(s)C_{a,d-t}(s)
\operatorname{Tr}_H\rho(\mathsf Ee)\,
\operatorname{Tr}_H\rho(\mathsf E Q_{a,t,d}(f,b))\\
&-\gamma_a\epsilon(-1)^a
\sum_{t=h}^{a+3h}
C_{a,t-h}(s)C_{h,d-t}(s)
\operatorname{Tr}_H\bigl(\rho(e)\mathcal L_{a,t,d}(b,f)\bigr)
\in R[s],
\end{aligned}
\tag{18}
\]

of degree at most three. The original numerator is its value at \(s=p\). All internal grades and actual singular or regular outputs are the ones in the displayed labels; none is replaced by compressed multiplication on the top.

With the same common internal depth \(L_*\), set

\[
Z_{d,\Lambda}(s)
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal N_{a,O;d}(e_{d,\Lambda};s).
\tag{19}
\]

The actual state \(\mathscr Y(s)\) has coefficients
\(\pi^{-L_*-D_{d,\Lambda}}Z_{d,\Lambda}(s)\) in the same output basis. In particular,

\[
\boxed{Z_{d,\Lambda}(p)-Z_{d,\Lambda}(0)\in pR.}
\tag{20}
\]

Finally fix the actual finite occupied-slot, reflection and reorientation construction on those basis states. Its full integral matrix \(R_{P,d\Lambda}\) includes the singular tail of the [reflected-circle source](charged-reflection-circle-source.md#complete-orientation-correction). With \(D_*\) and \(B_*=L_*+D_*\) as in the complete reconstruction, form

\[
\boxed{
\begin{aligned}
W_P(s)
&=\sum_{d,\Lambda}
\pi^{D_*-D_{d,\Lambda}}
R_{P,d\Lambda}Z_{d,\Lambda}(s),\\
\mathcal R\mathscr Y(s)
&=\pi^{-B_*}\sum_P W_P(s)u_P,\\
W_P(p)-W_P(0)&\in pR.
\end{aligned}}
\tag{21}
\]

This collects all internal and output rows before taking valuations. If the declared input is the separately formed reflection difference, replace the test state in (19) by \(e_{d,\Lambda}-r_0e_{d,\Lambda}\); if reflection is already included in \(R\), do not apply it again. Every phase and both orientations remain in either convention.

## Scope of the gain

Equations (12), (14), (20) and (21) are simultaneous statements about the complete source. Over a ramified DVR their factor \(p\) has valuation \(v_\pi(p)\). They do not say that \(Y_0\), \(Z(0)\), or \(W(0)\) vanishes, or that the discarded difference can be divided in the desired quotient.

The original canonical requirement remains
\(v_\pi Z_{d,\Lambda}(p)\ge L_*+D_{d,\Lambda}-2\delta\), and the returned-source requirement remains
\(v_\pi W_P(p)\ge B_*-2\delta\). A unit primitive circle relation requires its own actual labels. The new reduction makes the leading complete state and the first three correction states explicit at the original two-dual normalization; it does not prove those absolute bounds or erase the leading source.

## Verification

The author checked the truncation argument (3)–(4), the Laurent and weight forms of the same product, the unchanged original commutator and two coevaluations, all four noncommutative coefficients in (13), and the retained mode and weight bounds. The [new coefficient check](charged-prime-power-product.py), run with `uv run`, passes 693 exact Laurent/weight kernel cases, 61 excluded half-interval cases and six complete nonassociative four-top expansions. Its free expressions retain both dual leaves and every ordered bracket. The accepted state-transpose and circle-source constructions are used with their stated premises and are not independently reaudited.
