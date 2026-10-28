# Integral genus two factorization and the Lin–Pei divisor

The integral image of the genus-two Witt operator contains exactly the integers \(12/\gcd(12,i)\) appearing in the target. This gives a general arithmetic criterion for an integral genus-two lift of an elliptic character. It proves a square version of the target under an additional integrality premise, and also gives formal countermodels showing that this premise and genus-two factorization still miss the second factor of two for odd \(n\).

The universal VOA proposition remains unresolved. The derivation below concerns arbitrary characters symbolically; it is not a scan of VOA families. The new argument has not received an independent proof review.

**Seventh-batch update.** Universal Fourier integrality of the actual normalized genus-two vacuum form is now disproved by [the exact low-order period moment](genus-two-selected-integrality.md#full-genus-two-fourier-integrality-is-false). In the existing eligible permutation-orbifold construction, that moment is \(41712+48m+44640/m\), with denominators at two and three. The integral Witt-image theorem and its exact conditional lifting criterion below are unchanged. Integrality of the separate critical contraction \(\mathcal T_2=nD^2/12\) remains an unresolved, weaker question; it does not follow from the new counterexample or from an independently chosen integral form with the same elliptic boundary.

## Geometric input and its arithmetic boundary

Let \(V\) satisfy the specified hypotheses, let \(c=24n\), and write

\[
Z_V=P_V(j),\qquad
f_V=\Delta^n Z_V\in M_{12n}(\mathrm{SL}_2(\mathbb Z))_{\mathbb Z}.
\]

Carpi–Codogni, [arXiv:2605.26972v1](https://arxiv.org/html/2605.26972v1), Theorem 1.1 and §§7–10, constructs normalized vacuum sections in \(\lambda_g^{12n}\) for every genus, without assuming unitarity. Their separating restrictions are group-like. These are complex geometric sections. The theorem supplies no integral descent at two or three.

Their §10 also rules out universal replacement by stable Siegel modular forms: the stable Siegel subalgebra is proper, and non-lattice holomorphic partition functions furnish elements outside it. Thus the stable theta-series theorem cannot be applied to every VOA partition function. This is an obstruction to that proposed bridge, rather than a missing proof of the same bridge.

At a sewing node, the inserted propagator in grade \(r\) is

\[
\Omega_r=\sum_{a,b}(G_r^{-1})_{ab}v_a\otimes v_b,
\]

where \(G_r\) is the invariant Gram matrix. A multiloop coefficient contracts several such tensors with OPE coefficients. It is generally not a dimension or the rank of a projection. An integral mode-stable lattice only places the OPE matrices in the coefficient ring; it does not make \(G_r^{-1}\) integral. Vacuum normalization fixes an overall scalar but does not remove these denominators. Conversion between plumbing coordinates and the period coordinates used by Siegel Fourier expansions is a further arithmetic interface.

## Integral Witt image

Put \(R=\mathbb Z_{(p)}\), for \(p=2\) or \(3\). Let \(W\) denote restriction of a scalar genus-two Siegel modular form to a block diagonal period matrix. Use the elliptic forms

\[
A=E_4^3,\qquad B=\Delta,
\]

and the symmetric biforms

\[
u=A\otimes A,\qquad
v=A\otimes B+B\otimes A,\qquad
w=B\otimes B.
\]

The degree-\(n\) homogeneous part \(R[u,v,w]_n\) identifies with

\[
\operatorname{Sym}^2M_{12n}(\mathrm{SL}_2(\mathbb Z))_R.
\]

Here \(\operatorname{Sym}^2\) denotes the module of symmetric biforms, equivalently the invariant tensors under interchange of the two factors. It does not denote the symmetric-square quotient; this distinction matters over \(\mathbb Z_{(2)}\).

Let \(d_i=12/\gcd(12,i)\), including \(d_0=1\). Igusa's integral Witt-image calculation gives

\[
\boxed{
W\bigl(M_{12n}(\mathrm{Sp}_4(\mathbb Z))_R\bigr)
=uR[u,v,w]_{n-1}
\;\oplus\;
\bigoplus_{i=0}^{n}d_iR\,w^iv^{n-i}.
}
\tag{1}
\]

Here the direct sum is the decomposition by the exponent of \(u\), not an assertion that every displayed summand is a ring ideal. A primary reference with the formula written out is Kikuta–Takemori, [arXiv:1508.01610v1](https://arxiv.org/html/1508.01610v1), §4.3 and the proof of Proposition 4.10, using Igusa's 1979 Lemma 13. That source also records \(W(X_{12i})=d_iw^i\) for \(1\le i\le4\), and integral surjectivity when the even weight is not divisible by twelve. Away from two and three the Witt map is surjective, so (1) determines the rational-prime obstruction completely.

## Exact factorization criterion

**Proposition.** Let

\[
f=\sum_{i=0}^{n}a_iA^{n-i}B^i,
\qquad a_i\in R.
\]

There is an integral genus-two Siegel form \(F\in M_{12n}(\mathrm{Sp}_4(\mathbb Z))_R\) with \(W(F)=f\otimes f\) if and only if

\[
\boxed{a_na_i\in d_iR\quad(0\le i\le n).}
\tag{2}
\]

**Proof.** Write \(A_1,A_2,B_1,B_2\) for the two elliptic factors. Define

\[
s_0=2,\quad s_1=v,\quad
s_r=vs_{r-1}-uws_{r-2}\quad(r\ge2).
\]

Then

\[
s_r=(A_1B_2)^r+(A_2B_1)^r.
\]

Multiplying the two copies of \(f\) gives the integral homogeneous polynomial

\[
Q_f(u,v,w)=
\sum_{i=0}^{n}a_i^2u^{n-i}w^i
+\sum_{0\le i<j\le n}
a_ia_j u^{n-j}w^i s_{j-i}(u,v,w).
\tag{3}
\]

The identity \(s_r(0,v,w)=v^r\), for \(r>0\), yields

\[
\boxed{Q_f(0,v,w)=\sum_{i=0}^{n}a_na_iw^iv^{n-i}.}
\tag{4}
\]

Every term divisible by \(u\) is unrestricted by (1). Its remaining monomials are independent and have coefficient ideals \(d_iR\). This proves (2). ∎

Over \(\mathbb C\), the same calculation has no divisibility conditions because all \(d_i\) are units. Equivalently, \(u,v,w\) have genus-two lifts \(X_4^3,Y_{12},X_{12}/12\). Thus every elliptic form \(f\), with no arithmetic condition on its coefficient \(a_n\), has a complex genus-two lift with the required separating factorization. If \(a_0=1\), the lift also has Siegel boundary \(\Phi(F)=f\): take the constant term in the second elliptic variable of \(W(F)=f\otimes f\).

## Consequence for the specified coefficient

For \(f=f_V\), the coefficient \(a_n=P_V(0)\), and the inherited genus-one identity gives

\[
a_n\equiv D\pmod{24},\qquad D=\dim V_n.
\]

If the actual normalized genus-two partition function has Fourier coefficients integral at two and three, (2), with \(i=n\), implies

\[
\boxed{12\mid n a_n^2\quad\Longleftrightarrow\quad12\mid nD^2.}
\tag{5}
\]

The arithmetic consequences are precise:

* If \(3\nmid n\), then \(3\mid D\).
* If \(n\equiv2\pmod4\), then \(2\mid D\).
* If \(n\) is odd, then \(2\mid D\); the further factor of two required by Lin–Pei does not follow from (5).

The entire criterion (2), rather than only (5), can occasionally retain the last bit. For odd \(n\), if \(a_i\) is odd for some odd \(i\), then \(d_i\) is divisible by four and (2) forces \(4\mid a_n\). Conversely, if \(v_2(a_n)=1\) and (2) holds, every odd-index \(a_i\) is even. In that residual case

\[
f\bmod2=A\,G(A,B)^2
\tag{6}
\]

for a homogeneous polynomial \(G\in\mathbb F_2[A,B]\) of degree \((n-1)/2\). Indeed, only even powers of \(B\) remain, and the exponent of \(A\) is then odd. Equation (6) is a necessary structure for the residual genus-two arithmetic countermodel, not a claimed contradiction to the VOA axioms.

## An integral genus two countermodel for the missing bit

For every odd \(n\ge1\), consider the formal character and its normalized elliptic form

\[
Z=j^n+6,\qquad f=A^n+6B^n.
\tag{7}
\]

The \(q\)-expansion of \(Z\) is integral and has the normalized vacuum pole \(q^{-n}\). Its constant coefficient is \(6\pmod{24}\), so it fails the odd-\(n\) Lin–Pei condition at two. Nevertheless, (2) holds: all products with \(0<i<n\) vanish, the \(i=0\) ideal is \(R\), and \(d_n\mid36\). Therefore (7) has an integral genus-two Siegel lift with separating restriction \(f\otimes f\), as well as the correct nonseparating boundary.

For \(n=1\), one such lift is particularly explicit:

\[
F=X_4^3+6Y_{12}+3X_{12},
\qquad
W(F)=u+6v+36w=(A+6B)\otimes(A+6B).
\tag{8}
\]

These are countermodels to an inference from the stated modular and genus-two data. No VOA realizing (7) is asserted.

## Stabilization and the next arithmetic question

Tensoring by the \(E_8\) lattice VOA multiplies \(f_V\) by \(E_4\); two copies multiply it by \(E_4^2\). The weights become \(12n+4\) or \(12n+8\). At both weights the integral Witt map is surjective. Thus this stabilization removes the genus-two obstruction rather than strengthening (2). Returning to a multiple of twelve by three copies multiplies \(f_V\) by \(A\), so its last coefficient becomes zero and again gives no constraint on the original \(a_n\).

The useful remaining task is arithmetic descent of a canonically normalized selected sewing contraction. A generic genus-three integral model would be stronger than necessary, but a mere complex genus-three realization is insufficient. In particular, the separate critical-order route's scalar

\[
\operatorname{Tr}_{V_n}(A_n^2)=\frac{n^2D^3}{144},
\qquad A_n=\frac{nD}{12}I,
\]

has enough valuation sensitivity to detect the missing dyadic bit. Giving that scalar a geometric sewing interpretation would locate its source; its integrality still requires an additional argument. The genus-two analysis explains why a squared dimension alone has already lost the necessary information.
