# Charged neutral circle product

Author derivation, batch 45. The [entry](../ENTRY.md) and current next step were reread. An explicit integer right-product formula, together with the accepted left-circle transport, compiles the complete first-placement correction of the full transfer state into a finite sum of single neutral circles. The resulting state identity uses the same full \(E/m\) source and retains its second endpoint.

This application is distinct from the primitive source \(F_h-X_h-Y_h\). No comparison between those different contractions is supplied by this product formula.

## Ordinary product and finite input

For a homogeneous state \(a\) of weight \(A\), use the actual level-zero product and full circle
\[
a*b=\operatorname{Res}_z\frac{(1+z)^A}{z}Y(a,z)b,
\qquad
C_q(a,b)=\operatorname{Res}_z
\frac{(1+z)^A}{z^{q+2}}Y(a,z)b,
\quad q\geq0.
\tag{1}
\]
Inhomogeneous first inputs are split by their actual weights. Every formula below is an equality of states. The full circle family is used without saturation.

Let \(a,b,c\) have weights \(A,B,C\). Define the actual finite states
\[
\begin{aligned}
D_i^{\,q}(b,c)
&=\operatorname{Res}_z(1+z)^{B+q+1}z^{i-1}Y(b,z)c\\
&=\sum_{\ell=0}^{B+q+1}\binom{B+q+1}{\ell}
b_{\ell+i-1}c,
&&0\leq i\leq B+C,\\
E_i(a,c)
&=\operatorname{Res}_z(1+z)^Az^iY(a,z)c\\
&=\sum_{\ell=0}^{A}\binom A\ell a_{\ell+i}c,
&&0\leq i\leq A+C-1.
\end{aligned}
\tag{2}
\]
A negative upper limit gives an empty sum. All regular products in the first line, and all nonprimary components in both lines, are retained.

## Literal right-circle closure

The exact right-product compiler is
\[
\boxed{
\begin{aligned}
\mathcal R_q(a,b;c)
:={}&
\sum_{i=0}^{B+C}
\binom{q+i+1}{i}\,
C_{q+i}(a,D_i^{\,q}(b,c))\\
&+(-1)^{q+1}
\sum_{i=0}^{A+C-1}
\binom{q+i+1}{i}
\sum_{e=0}^{q+1}\binom{q+1}{e}
C_{q+i+1-e}(b,E_i(a,c)),\\
C_q(a,b)*c={}&\mathcal R_q(a,b;c).
\end{aligned}}
\tag{3}
\]
Every circle index is nonnegative. No coefficient of the original product has been multiplied by a scalar.

For the proof, substitute the homogeneous components of the circle into the outer product. The actual iterate residue is
\[
\operatorname{Res}_y\operatorname{Res}_x
\frac{(1+x+y)^A(1+y)^{B+q+1}}
{x^{q+2}y}\,
Y(Y(a,x)b,y)c.
\tag{4}
\]
After Jacobi, the kernel of the two ordered products is
\[
(1+z_1)^A(1+z_2)^{B+q+1}
(z_1-z_2)^{-q-2}z_2^{-1}.
\]
The forward expansion is
\[
\sum_{i\geq0}\binom{q+i+1}{i}
z_1^{-q-i-2}z_2^{i-1},
\]
giving the first line of (3). In the reverse expansion, Jacobi contributes the sign \((-1)^{q+1}\); the powers are
\(z_1^iz_2^{-q-i-3}\).
The first residue is \(E_i(a,c)\), while expanding the remaining factor \((1+z_2)^{q+1}\) gives the second line of (3). The actual weight bounds in (2) make both sums finite.

The normalization check \(c=\mathbf1\) reduces the first line to \(C_q(a,b)\) and kills the reverse line. When \(b=\mathbf1\), it gives the useful exact special case
\(C_q(a,\mathbf1)*c=C_q(a,c)\).
Both follow directly from the creation identity.

## Literal left-circle closure

The accepted [left-circle transport](charged-higher-associator-source.md#literal-left-product), specialized to \(h=0\), is
\[
\boxed{
\begin{aligned}
\mathcal L_q(u;a,b)
:={}&C_q(a,u*b)\\
&+\sum_{\substack{j,k\geq0\\j\leq U,\ j+k\leq U+A-1}}
\binom Uj(-1)^k
\sum_{e=0}^{k+1}\binom{k+1}{e}
C_{q+k+1-e}(u_{j+k}a,b),\\
u*C_q(a,b)={}&\mathcal L_q(u;a,b),
\end{aligned}}
\tag{5}
\]
where \(U=\operatorname{wt}u\), \(A=\operatorname{wt}a\). Thus a circle on either side of the ordinary product has a literal single-circle expansion. For a product of two circle states, apply (3) with the third input equal to the second circle, splitting its finite homogeneous components. The inner circle remains an actual state label inside (2); it is not discarded by an ideal-membership argument.

These compilers preserve the full multilinear input normalization. In (3), every displayed circle has maximal state weight at most
\[
A+B+C+q+1,
\tag{6}
\]
the maximal weight of the original product. In the forward term this bound decreases by \(\ell\); in the reverse term it decreases by \(\ell+e\). The same bound holds in (5), with its correction decreasing by \(j+e\). All intermediate state products in these formulas stay within that finite bound. No extra pairing, coevaluation, quasiprimary projection, factorial division or increased output range is introduced.

## Complete first-placement source

Use the actual full-transfer notation of [the second endpoint boundary](charged-second-endpoint-boundary.md):
\[
U=(V^{\otimes m})^{C_m},\qquad
h=nm,\qquad N=2h,\qquad m>\max(2n,3).
\]
Its finite correction \(\mathscr C_{\mathrm{first}}\), equations (17)–(19), consists of precisely three finite types of evaluated state products:
\[
f*C_q(a,b),\qquad
C_q(a,b)*f,\qquad
-C_q(a,b)*C_p(c,d).
\]
All \(f,a,b,c,d\) are actual neutral states, with the original two coevaluation sums and the stated integer coefficient for each row.

Define \(\mathscr J_{\mathrm{first}}\) by the following literal replacement in those same finite sums:
\[
\boxed{
\begin{aligned}
f*C_q(a,b)&\longmapsto\mathcal L_q(f;a,b),\\
C_q(a,b)*f&\longmapsto\mathcal R_q(a,b;f),\\
-C_q(a,b)*C_p(c,d)
&\longmapsto-\mathcal R_q(a,b;C_p(c,d)),\\
\mathscr J_{\mathrm{first}}&=\mathscr C_{\mathrm{first}}.
\end{aligned}}
\tag{7}
\]
Equations (2), (3), and (5), together with the coefficients and bounds in the cited source, are a finite formula for every resulting single-circle input and coefficient. In particular, the last line of (7) is equality of actual states, not equality only on a bottom space.

For an exterior/circle row of source weights \(r;C,D\), the given bound
\(r+p\leq2N-C-D-2\)
puts its maximal state weight at most \(2N-1\).
For a two-circle row, the bound
\(q+p\leq2N-A-B-C-D-3\)
gives the same maximum. By (6), the entire compiled source and its actual intermediate state operations stay through weight \(2N-1\). The compiler does not enlarge the finite state range of this first placement.

All final labels lie in the actual invariant tensor algebra \(U\). At the physical level \(n/m<1\), an invariant-label full twisted circle is exactly
\[
\operatorname{Res}_z
(1+z)^{\operatorname{wt}a}z^{-q-2}Y(a,z)b=C_q(a,b).
\]
Thus (7) is a literal physical tensor-circle witness using those actual invariant inputs. It makes no claim that arbitrary magnetic charged labels are physical tensor labels.

The full same-source identity is consequently
\[
\boxed{
\begin{aligned}
\mathfrak e_m
&=\mathscr E_{\mathrm{first}}
-\sum_{a+b=2N}\mathcal B^0_{a,0}*\mathcal B^1_{b,0}
-\mathscr J_{\mathrm{first}},\\
\mathfrak e_m
-\left(
\mathscr E_{\mathrm{first}}
-\sum_{a+b=2N}\mathcal B^0_{a,0}*\mathcal B^1_{b,0}
\right)
&=-\mathscr J_{\mathrm{first}}.
\end{aligned}}
\tag{8}
\]
Here
\[
\mathscr E_{\mathrm{first}}
=\sum_{a+b=N}\sum_{r+s<2N}
\binom{2N-1}{r+s}f^0_{a,r}*f^1_{b,s}
\]
and each \(\mathcal B^\epsilon_{a,0}\) is the original finite second-endpoint state from equation (11) of the cited source. That second term has not been replaced by its infinite exterior tail. Equation (8) therefore retains both original placements while isolating an explicitly compiled finite physical-circle difference.

## Normalization and remaining source

If the actual source inputs and the state products in their supplied finite range have a common clearing scalar, (2), (3), (5), and (7) use only integer coefficients and preserve that same clearing. Each output is multilinear in exactly the original input labels. In particular, the complete first-placement source retains the original two coevaluations and their prescribed combined cost. This assertion requires their actual state maps; a bound only for selected scalar traces does not supply it.

The canonical tensor-input normalization remains the one of the complete transfer. It is not identified with the charged-top clearing for the primitive source without the additional actual contraction comparison. Likewise, compiling \(\mathscr C_{\mathrm{first}}\) does not prove that the retained finite expression in parentheses in (8) is a physical circle. Its second endpoint, positive partners and full dyadic secondary comparison remain.

The new right-product formula is (3), and its application to the complete same-source correction is (7)–(8). No completion at \(\xi=(1-y)/y\), generic integral ideal theorem, or selected-action argument is used to obtain this finite witness.

Author check: 108 new exact free-mode comparisons match the direct Borcherds expansion of \(C_q(a,b)*c\) with (3), for input weights \(1,2,3\) and \(q=0,1,2,3\). These check the new coefficient identity, not any VOA-family divisibility claim.
