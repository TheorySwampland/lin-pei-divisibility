# Elementary two anomaly detection review

**Verdict: PASS.** For \(A=C_2^4\), restriction to its fifteen nontrivial cyclic subgroups is injective on \(H^3(A,U(1))\cong H^4(BA,\mathbb Z)\), including the four type-III classes. The group is elementary abelian of rank \(14\), and the proposed Bockstein classes form a basis. In fact, the restriction image is exactly the even-parity hyperplane in \(\mathbb F_2^{15}\).

## Integral group

Write \(X_s=(BC_2)^s=(\mathbb{RP}^{\infty})^s\). The integral cellular homology of \(BC_2\) is \(\mathbb Z\) in degree zero, \(\mathbb Z/2\) in positive odd degree, and zero in positive even degree. The split integral Künneth theorem therefore proves inductively that every positive-degree homology group of \(X_s\) is a finite direct sum of \(\mathbb Z/2\)'s. The splitting is important: it rules out hidden \(\mathbb Z/4\) extensions. The applicable theorem is [Hatcher, *Algebraic Topology*, Theorem 3B.6, printed p. 275](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=284).

In low degree the same formula gives

\[
H_1(X_s,\mathbb Z)\cong(\mathbb Z/2)^s,\qquad
H_2(X_s,\mathbb Z)\cong(\mathbb Z/2)^{\binom{s}{2}}.
\]

If \(d_s=\dim_{\mathbb F_2}H_3(X_s,\mathbb Z)\), the degree-three tensor summands for \(X_s\times BC_2\) contribute \(d_s+1+\binom{s}{2}\), and the Tor summand \(\operatorname{Tor}(H_1(X_s),H_1(BC_2))\) contributes \(s\). Thus

\[
d_{s+1}=d_s+1+s+\binom{s}{2},\qquad d_1=1,
\]

and hence

\[
d_s=s+\binom{s}{2}+\binom{s}{3},\qquad d_4=4+6+4=14.
\]

The integral universal coefficient theorem gives

\[
H^4(X_4,\mathbb Z)
\cong\operatorname{Ext}(H_3(X_4,\mathbb Z),\mathbb Z)
\cong(\mathbb Z/2)^{14},
\]

since \(\operatorname{Hom}(H_4(X_4,\mathbb Z),\mathbb Z)=0\). See [Hatcher, Theorem 3.2 and Corollary 3.3, printed pp. 195–196](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=204). Finally, the coefficient sequence \(0\to\mathbb Z\to\mathbb R\to U(1)\to0\), together with averaging for finite-group cohomology with real coefficients, identifies this group naturally with \(H^3(A,U(1))\).

## Bockstein basis

Use

\[
H^*(BA,\mathbb F_2)=\mathbb F_2[x_1,x_2,x_3,x_4],\qquad |x_i|=1.
\]

Let \(\beta:H^3(BA,\mathbb F_2)\to H^4(BA,\mathbb Z)\) be the integral Bockstein for \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\), and let \(r\) denote reduction modulo two. Since \(2H^4(BA,\mathbb Z)=0\), its coefficient exact sequence makes \(\beta\) surjective and \(r:H^4(BA,\mathbb Z)\to H^4(BA,\mathbb F_2)\) injective.

The composite \(r\beta=\mathrm{Sq}^1\) is the mod-two Bockstein. It is a derivation and sends \(x_i\) to \(x_i^2\). Hatcher gives the relation between integral and mod-two Bocksteins and the derivation rule in [Section 3.E, printed pp. 303–304](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=312); the identification with \(\mathrm{Sq}^1\) is recalled in Section 4.L.

The proposed classes have reductions

\[
\begin{aligned}
r\beta(x_i^3)&=x_i^4,\\
r\beta(x_i^2x_j)&=x_i^2x_j^2 &&(i<j),\\
r\beta(x_ix_jx_k)&=
x_i^2x_jx_k+x_ix_j^2x_k+x_ix_jx_k^2 &&(i<j<k).
\end{aligned}
\]

These fourteen polynomials are independent: the first four have one-variable support, the next six have distinct two-variable support, and the final four have distinct three-variable support. Their integral classes are therefore independent and, by the integral count above, form a basis of all \(H^4(BA,\mathbb Z)\).

## Cyclic restriction

Every nonzero \(v=(v_1,\ldots,v_4)\in\mathbb F_2^4\) specifies a distinct line inclusion \(\iota_v:C_2\hookrightarrow A\). If \(t\) generates \(H^1(BC_2,\mathbb F_2)\), then \(\iota_v^*x_i=v_it\). Put \(\eta=\beta(t^3)\), the nonzero generator of \(H^4(BC_2,\mathbb Z)\). Naturality gives

\[
\begin{aligned}
\iota_v^*\beta(x_i^3)&=v_i\,\eta,\\
\iota_v^*\beta(x_i^2x_j)&=v_iv_j\,\eta,\\
\iota_v^*\beta(x_ix_jx_k)&=v_iv_jv_k\,\eta.
\end{aligned}
\]

For type III, it is essential to retain all three terms in the displayed reduction. On a line each becomes \(v_iv_jv_kt^4\); their sum is again \(v_iv_jv_kt^4\), since three is odd. Thus a type-III class is detected on a diagonal line having the relevant three coordinates equal to one.

Suppose a linear combination of the fourteen restriction functions vanishes on every nonzero \(v\). Evaluation at \(e_i\) first forces all four linear coefficients to vanish. Evaluation at \(e_i+e_j\) then forces all six quadratic coefficients to vanish. Evaluation at \(e_i+e_j+e_k\) finally forces all four cubic coefficients to vanish. This proves injectivity. Already the fourteen lines of Hamming weight at most three suffice.

Each degree-\(d\) monomial above is one on exactly \(2^{4-d}\) of the fifteen nonzero vectors. This count is even for \(d=1,2,3\). Hence every restriction vector has even total parity. Injectivity and dimension \(14\) show that this is the unique relation among the fifteen restrictions.

## Verification and scope

A focused exact calculation constructed the \(15\times14\) evaluation matrix over \(\mathbb F_2\), obtained rank \(14\), and verified its even-parity relation. One independent child checked Boolean independence, the Bockstein reductions, and the type-III restriction; it found no obstruction. The result is solely the requested group-cohomology detection theorem. No actual \(A\)-action or separate anomaly calculation is asserted here.
