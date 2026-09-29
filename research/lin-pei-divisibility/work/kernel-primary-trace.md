# The primary-grade trace controlling the kernel image

Status: at charge 48 with vanishing weight one, the two-dimensional contraction-rank question has an exact separation into the invariant form and a partial trace on the weight-two primary space. The conformal-line contribution is computed explicitly. If an actual VOA in this class has \(\dim V_2=1\), its kernel contraction image has dimension exactly one. No existence or nonexistence assertion for such a VOA is made. The new formula isolates a sufficient actual trace condition for rank two; it does not prove that condition universally. Independent review passed.

Read the [entry](../ENTRY.md), [charge-48 reduction](mixed-charge48.md), and [tensor realization](tensor-contraction-rank.md). Throughout, \(V\) satisfies the fixed VOA hypotheses, \(c=48\), and \(V_1=0\). Write

\[
V_2=\mathbb C\omega\ \perp\ P_2,\qquad
K=\ker\bigl(P_7\longrightarrow
\mathfrak{so}(V_2)\oplus\mathfrak{so}(V_3)\bigr).
\tag{1}
\]

The pairing is the normalized invariant complex bilinear form. The reviewed Virasoro decomposition makes both summands in (1) nondegenerate, so their orthogonal projections are defined. The existing primary-dimension and Witt argument proves that the restricted form on \(K\) is not identically zero.

## The conformal-line coefficient

Let \(a,b\) be ordinary primaries of the same weight \(h\), in a VOA of nonzero central charge \(c\), and put \(N=\langle a,b\rangle\). The vacuum two-point function is

\[
F_0(x,y)=(-1)^hN(x-y)^{-2h}.
\]

For a primary insertion, set

\[
\mathcal D_m=x^{m+1}\partial_x+y^{m+1}\partial_y
+(m+1)h(x^m+y^m).
\]

The Virasoro commutator and \(\langle\omega,\omega\rangle=c/2\) give

\[
\frac{\langle\omega,Y(a,x)Y(b,y)\omega\rangle}{c/2}
=\left(1-\frac2c\mathcal D_2\mathcal D_{-2}\right)F_0(x,y).
\tag{2}
\]

Indeed, commute \(L(2)\) from the left across the two fields. Its commutator is \(\mathcal D_2\), while \(L(2)L(-2)\mathbf1=(c/2)\mathbf1\). Commuting the remaining \(L(-2)\) toward the left vacuum gives \(-\mathcal D_{-2}\). This proves (2) without a positive-definite form.

Put \(x=e^z,y=1\), include the cylindrical factors \(x^hy^h\), and write \(t=2\sinh(z/2)\). Direct differentiation reduces (2) to

\[
\boxed{F_{\omega,h}(z)=(-1)^hN
\left(t^{-2h}+\frac{4h}{c}t^{-2h+2}
+\frac{2h^2}{c}t^{-2h+4}\right).}
\tag{3}
\]

The coefficient of \(z^{-2}\) is the conformal-line partial trace of \(o(a[1]b)\). The cylinder-to-bracket two-point identity is the primary-source [Mason–Mertens Theorem 9](https://arxiv.org/html/2204.08318), applied before taking the full graded trace; the same associativity calculation applies to each diagonal matrix coefficient.

At \(h=7,c=48\), the three required Laurent coefficients are

\[
[z^{-2}]t^{-14}=\frac1{12012},\quad
[z^{-2}]t^{-12}=-\frac1{2772},\quad
[z^{-2}]t^{-10}=\frac1{630}.
\]

Hence the exact conformal-line contribution is

\[
\boxed{\operatorname{Tr}_{\mathbb C\omega}
\bigl(\Pi_{\omega}o(a[1]b)|_{\mathbb C\omega}\bigr)
=-\frac{17}{5460}\langle a,b\rangle.}
\tag{4}
\]

The trace is a compression; the insertion need not preserve the conformal line separately.

## The full kernel formula

For \(a,b\in K\), define the symmetric bilinear form

\[
H(a,b)=\operatorname{Tr}_{P_2}
\bigl(\Pi_{P_2}o(a[1]b)|_{P_2}\bigr).
\tag{5}
\]

Bracket skew symmetry makes the zero modes of \(a[1]b\) and \(b[1]a\) equal: their difference is a sum of square-bracket derivatives, all with zero zero mode. Thus the compression in (5) is symmetric as asserted.

Set

\[
F_{\mathrm{gap}}(j)=j^3-2208j^2
+\frac{5173027}{5}j-33290928.
\tag{6}
\]

**Theorem.** For every \(a,b\in K\),

\[
\boxed{
Z_V(a[1]b)
=-\frac{\langle a,b\rangle}{12012}\Delta F_{\mathrm{gap}}(j)
+H(a,b)\Delta(j-720).}
\tag{7}
\]

**Proof.** The reviewed modular calculation gives

\[
Z_V(a[1]b)=\Delta\bigl(\alpha(j^3-2208j^2)+\gamma j+\delta\bigr),
\]

with \(\alpha=-\langle a,b\rangle/12012\). Since both zero modes vanish on \(V_2,V_3\), the residue identity gives

\[
\delta=711624960\alpha-720\gamma.
\]

On the other hand, \([q^0]\Delta(j^3-2208j^2)=-1034568\). The coefficient of \(q^0\) in the contraction is its full grade-two trace, which is the sum of (4) and (5). Therefore

\[
\gamma=-\frac{5173027}{60060}\langle a,b\rangle+H(a,b).
\]

Substituting this into the residue relation gives (7). Polarization supplies the same computation for distinct \(a,b\). ∎

This formula contains no unknown modular coefficient. Its remaining input is the specific finite compression trace (5) on the actual VOA.

## The rank criterion and the gap obstruction

Let the contraction image mean the image of the linear map from \(\operatorname{Sym}^2K\) spanned by \(a\mathbin\odot b\mapsto Z_V(a[1]b)\). The two displayed modular forms in (7) are independent, and the restricted invariant form is nonzero. Thus

\[
\boxed{\dim\operatorname{im}A=2
\quad\Longleftrightarrow\quad
H\text{ is not a scalar multiple of }\langle\ ,\ \rangle|_K.}
\tag{8}
\]

For example, choose \(a\in K\) with \(\langle a,a\rangle=1\). If an actual \(b\in K\) satisfies

\[
H(b,b)\ne\langle b,b\rangle H(a,a),
\]

then \(A_{bb}-\langle b,b\rangle A_{aa}\) is a nonzero multiple of \(\Delta(j-720)\). Together with \(A_{aa}\), this supplies both required directions. The existence of such \(b\) is equivalent to the nonproportionality in (8), not a consequence of the dimension of \(K\).

**Corollary.** If \(\dim V_2=1\), the contraction image of \(K\) has dimension exactly one and equals

\[
\mathbb C\Delta F_{\mathrm{gap}}(j).
\tag{9}
\]

**Proof.** In this case \(P_2=0\), so \(H=0\). The existing nonisotropic kernel vector ensures that (7) is not identically zero. ∎

Consequently a theorem asserting rank two for every current-free charge-48 VOA would also rule out every such VOA with first positive primary weight at least three. This is a limitation of that proposed universal rank target. It does not establish that these gap VOAs exist, and it does not obstruct a construction using other bracket weights or a different normalization.

For comparison, the actual tensor primaries in [the tensor-rank theorem](tensor-contraction-rank.md) have norm one and

\[
H(a_{25},a_{25})=-\frac{809}{16380},\qquad
H(a_{34},a_{34})=\frac{43}{1820}.
\]

Their difference is \(-23/315\), exactly as required by the independently established tensor contraction identity. This is a consistency check and an actual example of (8); it does not force the same variation outside the tensor class.

## Verification

The companion script `kernel_primary_trace_check.py` verifies the Ward differentiation, all Laurent coefficients, the modular split, the rank-one gap polynomial, and the two tensor partial traces in exact arithmetic. The rank criterion and the absence of an existence claim for gap VOAs are logical parts of the proof, not conclusions inferred from finite Fourier checks.

## Review

An independent focused review passed the Virasoro Ward sign and derivative order, the cylinder associativity for the individual conformal-line matrix coefficient, and the exact coefficient \(-17/5460\). It checked the modular split, the two tensor partial traces, and the rank-one implication at \(d=1\), including the existing nonisotropic kernel input. The exact script passed. No correction was requested; neither VOA unitarity nor existence of a gap VOA is used.
