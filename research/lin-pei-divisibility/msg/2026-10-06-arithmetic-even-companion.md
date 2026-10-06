# Even fixed-form companion

This is a new construction proposal for independent review, not a divisibility transfer. It treats the even fixed form left outside the \(A_7\) proposal in the paused handoff.

## Setup

Retain the remaining branch \(n\) odd, \(e=0\), \(D_4=1\), and full \(K,N\) content eight. The reviewed structure gives

\[
K=\sqrt8P,\qquad u=r,\qquad
b=s-r\equiv12n\pmod{16},\qquad
8r+2b=24n,\qquad b\ge4.
\]

Suppose \(P\) is even. It is a positive definite even unimodular lattice, with its original global form retained.

## Construction

Set

\[
L_c=P^8\perp E_8^{\,b/4}.
\]

Let \(\nu_c\) cycle the eight \(P\)-factors and act by a fourvolution on each \(E_8\)-factor. Its fixed lattice is the diagonal copy of \(P\), with form \(8B_P\), so identify it with the given \(K\). Its eigenvalue multiplicities are exactly \((r,r,r+b,r+b,r,r,r,r)\), and its rank is \(24n\).

Use the same fixed shift \(h=k_+/16\) under this identification. Since \(P\) is even, its characteristic vector lies in \(2P\), and \(8h\) is a lattice vector in the diagonal \(P^8\). A standard lift of the eight-cycle has order eight: \(B(x,\nu_c^4x)\) is even on \(P^8\). A standard lift of a fourvolution on an even lattice has order four. Thus

\[
g_c=\widehat\nu_c e^{2\pi i h_0}
\]

has actual order eight. The fixed momentum lattice, fixed shift, and moving eigenvalues agree with the original action, so the primitive twisted ground weight and type agree. In particular \(g_c\) has type zero.

## Covered companion

The fourvolution on \(E_8\) is a Weyl action, and every lift is inner. Conjugate its action on the \(E_8^{b/4}\) factor to a finite-order torus element. This conjugation leaves the \(P^8\) factor and all its fixed currents unchanged.

After conjugation, the fixed Heisenberg space contains the entire lattice \(R=E_8^{b/4}\), of rank \(2b\ge8\). Let \(R_0\) be the kernel of the resulting torus character on \(R\). It has cyclic quotient of order dividing eight. Its pairing content is one: at two, a hypothetical vanishing pairing on the codimension-at-most-one reduction would contradict nondegeneracy in rank at least three; no odd prime divides its determinant. This is the cyclic-kernel argument already used in the reviewed inner-action theorem.

The currents from \(R_0\) have integral charges on every actual twisted sector. The integral-current theorem therefore gives

\[
24\mid\dim(W_c)_n,\qquad
W_c=V_{L_c}^{\operatorname{orb}(g_c)}.
\]

This needs the established inner-conjugacy and integral-current results; it does not require permutation closure or a lattice realization of \(W_c\).

## Shared insertion and remaining gap

Both original and companion have \(F^*\cap K_{\mathbb Q}=K/4\), but the whole \(F\)-lattice need not agree. For a common fixed insertion, choose \(v,w\in K\) with \(B(v,w)=8m\), \(m\) odd, and use the self-adjoint operator

\[
Sx=\frac{B(w,x)v+B(v,x)w}{8m}.
\]

It has trace two and momentum energy \(B(v,p)B(w,p)/(8m)\). Thus the fixed-\(K\) insertion does not require an odd norm in \(P\); an odd pairing suffices. All even-power twisted sectors have integral \(K\)-charges, and \(D_2\ge16\) clears this denominator to an even full primitive-square trace.

Matching the primitive order-eight inserted pairs still leaves the coupled untwisted and selected fourth comparison. No extra parity for that difference is asserted here.
