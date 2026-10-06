# Even fixed-form neighbor question

The old [companion handoff](../work/order-eight-companion-handoff.md) rejected a fixed-vector neighbor for odd \(P\): the new vector had phase \(\pm i\), so the surviving fixed kernel did not improve. The remaining even-\(P\) branch has a different phase. The following construction is a candidate reduction, not a completed divisor transfer.

## Candidate

Write \(K=(P,8C)\), with \(P\) even unimodular, and take the characteristic shift \(h=w/16\), \(w=2u\in2K\). Choose a primitive \(v\in K\) such that \(C(u,v)\) is even. Since \(r\ge8\), a primitive local choice in this hyperplane is available and can be approximated globally. Put

\[
L_0=\{x\in L:B(v,x)\equiv0\pmod2\},\qquad
L'=L_0+\mathbb Z v/2.
\]

The proposed full fixed lattice is \(K'=K+\mathbb Zv/2\). Since \(v^2=8C(v,v)\) and \(C(v,v)\) is even, \(L'\) is an even unimodular two-neighbor preserved by \(\nu\). The fixed shift on its new vector is

\[
\exp(2\pi iB(h,v/2))
=\exp(\pi iC(u,v))=1.
\]

Thus the surviving fixed kernel should acquire bilinear content four, unlike the odd-\(P\) neighbor. The actual eighth-power cancellation should persist on the added fixed vector, and the new primitive momentum coset is a subset of the old one, retaining the type-zero fractional grading. These actual-lift and fixed-kernel statements still need a full check.

## Missing divisor and comparison

The endpoint reviewer identified an additional limit: full surviving fixed content four gives divisor six here, not the desired divisor twelve at odd \(n\). Thus this neighbor does not itself reach a completed case. Moreover, the ordinary nonzero twining traces now change because \(K\) changes. The natural relation is that \(L'\) is the inner orbifold by \(a=\exp(\pi iv_0)\), which commutes with \(g\). A simultaneous orbifold comparison would identify the new cyclic result with an inner neighbor of \(W=V_L^{\operatorname{orb}(g)}\), subject to the actual mixed anomaly and choices.

For even \(P\), both allowed fixed shifts lie in their respective fixed dual lattices, so both actions are torus-conjugate to standard lifts. This removes the nontrivial shift partition used by the order-nine endpoint proof. No known statement here transfers an additional critical divisor from such an inner neighbor back to \(W\). The endpoint reviewer is recording this bounded obstruction; no covered-neighbor or Lin–Pei conclusion is asserted.
