# Quaternion twisted chart review

**Verdict: PASS for the bounded charge and trace gate, for every \(n\geq1\).** The pair swap has no fixed momentum in the quarter-shifted lattice. Consequently the twisted trace with the actual quaternion generator as insertion is zero coefficientwise, independently of the scalar normalization of its intertwiner. This gate does not depend on the even-\(n\) restriction in the separate anomaly problem.

## Lattice and quotient involution

Put \(N=24n\), \(r=12n\), and

\[
D_N=\{z\in\mathbb Z^N:\textstyle\sum_i z_i\equiv0\pmod2\},
\qquad h=\tfrac12(1,\ldots,1),
\qquad L=D_N\cup(h+D_N).
\]

Let \(a=(1/4,-1/4)^r\), and let \(w\) swap the two coordinates in each adjacent pair. Then \(wa=-a\), and

\[
2a=h+(0,-1)^r\in h+D_N,
\]

because the integer correction has sum \(-r=-12n\), which is even. This holds for every positive integer \(n\). Since \(L\) is unimodular, \(\exp(2\pi i(2a)(0))=1\) on \(V_L\). Thus \(g=\exp(2\pi ia(0))\) satisfies \(g=g^{-1}\). Its order is exactly two, since \(a\notin L=L^*\).

## Actual signed pair matrix

In each complex two-dimensional quaternion block, choose

\[
I=\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Direct multiplication gives \(J^2=-1\), \(JIJ^{-1}=I^{-1}\), and

\[
J\begin{pmatrix}t_1&0\\0&t_2\end{pmatrix}J^{-1}
=\begin{pmatrix}t_2&0\\0&t_1\end{pmatrix}.
\]

Thus the signed pair matrix acts on the Cartan by the ordinary coordinate swap \(w\). The minus sign in its matrix does not turn this into a signed action on Cartan coordinates. Accordingly the actual VOA automorphism satisfies \(JgJ^{-1}=g^{-1}=g\). This uses the actual signed matrix; no replacement of its full action by a bare permutation is needed.

## Twisted charge chart

Use the shifted-lattice realization of the unique \(g\)-twisted module,

\[
M_g=\bigoplus_{p\in L+a}\mathcal F_p.
\]

An intertwiner \(T_J\) implementing the actual \(J\)-action sends the Heisenberg zero mode for \(H\) to the zero mode for \(wH\). Therefore its action on simultaneous Heisenberg eigenspaces is forced:

\[
T_J\mathcal F_p=\mathcal F_{wp}.
\]

This follows directly from the intertwining relation: if \(H(0)v=(H,p)v\), then \(H(0)T_Jv=(H,wp)T_Jv\). Scalar choices in the intertwiner cannot alter these eigenvalues.

In the old lattice label \(\lambda\), where \(p=a+\lambda\), the action is

\[
\lambda\longmapsto w\lambda-2a,
\qquad
wp=-a+w\lambda=a+(w\lambda-2a).
\]

The correction \(-2a\) is essential. The map preserves \(L\), since \(2a\in L\), and exchanges its integer and half-integer cosets. Applying it twice returns \(\lambda\).

## Fixed momentum obstruction

In the integer coset \(p=a+z\), \(z\in D_N\), equality of the two coordinates in any pair would require

\[
\tfrac14+z_{2j-1}=-\tfrac14+z_{2j},
\qquad
z_{2j}-z_{2j-1}=\tfrac12,
\]

which is impossible.

In the half-integer coset \(p=a+h+z\), the same condition reads

\[
\tfrac34+z_{2j-1}=\tfrac14+z_{2j},
\qquad
z_{2j}-z_{2j-1}=\tfrac12,
\]

and is again impossible. Hence \((L+a)^w\) is empty. Equivalently, \(w\lambda-\lambda\) is integral in either old-label coset, whereas fixedness would require \(w\lambda-\lambda=2a\), whose coordinates are half-integral.

## Scalar independence of the zero trace

The intertwiner preserves conformal weight, and \(w\) preserves the momentum norm. On each finite-dimensional conformal grade, every charge block is sent to a distinct charge block. The matrix of \(T_J\) has zero diagonal blocks in this decomposition, so

\[
\operatorname{Tr}_{M_g}\!\left(T_Jq^{L_0-N/24}\right)=0
\]

coefficientwise. On each pair of exchanged charge summands its matrix has the form

\[
\begin{pmatrix}0&A\\B&0\end{pmatrix}.
\]

Neither a global scalar nor any phase multiplying the off-diagonal maps \(A,B\) can affect the zero trace. Oscillator states also retain their Heisenberg charge and cannot supply diagonal terms. Thus the canonical scalar does not need to be determined to establish this vanishing. The same conclusion applies to any insertion having the same Cartan action \(w\).

## Verification

The all-\(n\) argument above is algebraic. A focused exact check additionally verified the signed block conjugation, both charge residues, and the corrected chart identity; small \(n=1,2,3,4\) instances confirmed the \(2a\) membership formula. An independent reviewer passed the two-coset obstruction and phase-independent trace argument. This note completes only the requested quaternion chart gate. The C4 gate remains frozen.
