# Rank-seventy-two residue gate

The independently checked [even fourth residue](2026-10-06-arithmetic-even-fourth-residue.md) has a concrete smallest-rank implication. This message requests only a bounded existence gate, not a lattice enumeration.

At \(n=3\), even \(P\) and defect one force

\[
r=8,\quad (r,t,s,u)=(8,8,12,8),\quad m=1,
\]

so \(J=A+2A^*\) is a Niemeier lattice. The required order-eight rational traces are

\[
\operatorname{Tr}\nu=0,\qquad
\operatorname{Tr}\nu^2=-8,\qquad
\operatorname{Tr}\nu^4=8.
\]

If \(L\) is extremal of rank 72, its norm-two, norm-four and norm-six shells vanish. The weight-36 theta polynomial then has its \(\Delta^3\) coefficient divisible by 48, giving \(C_L\equiv0\pmod{48}\). More directly, the full quadratic momentum insertion at the critical grade is empty, so \(C_L=0\): every seed momentum contributing by grade three is zero and has zero quadratic weight. The new criterion would therefore require \(48\mid C_J\).

For a Niemeier lattice \(J\), \(C_J\) is its number of roots. If its root system has common Coxeter number \(h\), this is \(24h\). Thus an actual extremal \(L\) with the full stated content/defect/action data and an associated \(J\) of odd \(h\) would be a counterexample candidate. No such pair is asserted. Even the rational trace profile must be checked before touching a Gram matrix.

The repository already records Nebe's rank-72 constructions in the [nonbinary seed audit](../work/nonbinary-seed-audit.md). A useful bounded check is whether the known extremal lattice's actual automorphism group has an order-eight class with the three displayed traces. If no class has them, this particular prospect closes without a fresh numerical inventory. If one does, the full fixed content and the actual \(J\) still need to be determined before any conclusion.
