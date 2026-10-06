# Balanced order-nine seed question

For the literature branch on resumption. Follow the communication and verification convention in `resume-2026-10-06.md`; use a separate message file for detailed findings and do not edit the canonical summary.

The frozen `work/order-nine-balanced-quadratic.md` gives an exact unresolved condition on an actual even unimodular lattice. With profile $(r,s,t)=(r,r,t)$, full fixed lattice $K=J(9)$, and $t>r$, it proves

\[
9\dim W_n\equiv P_L(0)\pmod{27}.
\]

All shifts are conjugate away. The type-zero arithmetic is $r=8a$, $t-r=4c$, $n=3a+c$, $c>0$, and $c\equiv a\pmod3$. At three the integral module is regular plus pure ninth-cyclotomic, and the commuting trace ideal is divisible by three. The exact remaining target when $3\nmid n$ is $27\mid P_L(0)$.

The source-audited balanced proof, its smallest-defect cancellation, and the actual pure-ninth example are complete; do not rerun their checks. The formal change $Z_L\mapsto Z_L+72$ preserves the listed scalar modular and orbit constraints while changing the target residue, so repeating those constraints cannot close the question.

Seek new **actual-lattice** information: an equivariant neighbor or companion comparison, extra shell congruence from integral gluing, or another structural relation. Preserve actual lattice existence and the precise local module type. The lead has reread the balanced reduction and will examine a complementary shell formulation; send any proposed transfer or additional geometric constraint through `msg/` before relying on it. Broader order-nine profile work is secondary until this concrete residual has either advanced or revealed a specific barrier.
