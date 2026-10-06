# Proposed ordinary-lattice residue for even defect one

This is a concrete new arithmetic gate after the completed companion and single-block-neighbor audit. It is not a proved divisor and needs independent checking of every projection and factor.

## New lattice

Retain odd \(n\), full \(K,N\) content eight, \(e=0\), \(D_4=1\), and even \(P\). Put

\[
F=L^{\nu^2},\qquad A=L\cap\ker(\nu^2+1),\qquad
J=A+2A^*.
\]

The known second graph has

\[
A_A\cong(\mathbb Z/4)^{2r},\qquad
\pi_FQ=F/2,\qquad H_A=2A_A,
\]

so it appears that \(\pi_AQ=J\). Since \(F=2P_F\) with \(P_F\) even unimodular, the glue classes in \(F/2\) have even norm. The anti-isometry therefore makes \(H_A\) isotropic, proving that \(J\) is even. Its index over \(A\) is \(2^{2r}\), whereas \(\det A=2^{4r}\), so \(J\) is unimodular. In particular

\[
Q^*\cap A_{\mathbb Q}=J^*=J.
\tag{1}
\]

The even \(P\) has \(8\mid r\), and defect one gives \(s=12n-3r\). Thus

\[
\operatorname{rank}J=2s=24m,\qquad m=n-r/4>0,
\qquad m\text{ odd}.
\tag{2}
\]

The same \(\nu\) acts on \(J\) as a fourvolution. This is an actual lower-central-charge even unimodular lattice, not a formal theta variable.

## Proposed critical congruence

Write

\[
Z_X=\Theta_X/\eta^{\operatorname{rank}X},
\qquad C_X=\operatorname{CT}(E_2Z_X),
\qquad d_U=\dim(V_L^{\operatorname{orb}(g^2)})_n.
\]

The prospective formula is

\[
\boxed{2d_U\equiv C_L+C_J\pmod{48}.}
\tag{3}
\]

Since both \(C_L,C_J\) are divisible by 24 and the existing actual tower applies, (3) would replace the remaining selected-sector condition by

\[
12\mid\dim(V_L^{\operatorname{orb}(g)})_n
\quad\Longleftrightarrow\quad
48\mid C_L+C_J.
\tag{4}
\]

Equation (4), if proved, is only a reduction until the ordinary-lattice residue is settled.

## Insertion route to audit

Use the same exact binary projector \(E\) in the unimodular fourth-root summand, and \(S=E+\nu E\nu^{-1}\), with trace four and two-integral \(q_S=\tfrac12B(p,Sp)\) on \(A^*\). The actual critical identity on \(U\) is \(\operatorname{Tr}_{U_n}o(a_S)=d_U/6\).

For the untwisted projected sector, the established signed-orbit and oscillator estimates should give

\[
\operatorname{Tr}_{Y_{0,0,n}}o(a_S)
\equiv C_L/12\pmod4.
\tag{5}
\]

Here \(g^4\) fixes \(V_Q\) pointwise, so the weighted \(0\)- and \(4\)-twines agree modulo sixteen; dividing their sum by four gives one half of the ordinary momentum insertion, whose critical coefficient is \(C_L/6\). The oscillator average is already four-divisible. The inserted traces of the primitive \(g^2,g^6\)-twisted sectors are four-divisible because their full defect is at least sixteen. The untwisted \(g^2,g^6\) twines instead have zero momentum insertion and occur in the oscillator average.

For the selected fourth sector, nonzero \(F\)-component and nonzero \(A\)-component give signed \(\nu\)-orbits of size eight. Quotienting the \(g^2\)-momentum pairs leaves four equal weights. Those momenta should therefore vanish modulo four. The only remaining momenta lie in \(J\) by (1).

On a nonzero pure-\(A\) momentum, the selected \(g^2\)-eigenspace takes exactly one half of the full momentum trace because the momentum pair is exchanged. The zero momentum has \(q_S=0\). All selected oscillator insertions are already four-divisible by the trace-four symmetric-power argument. Hence this contribution is one half of the full pure-\(J\) momentum insertion.

Its oscillator quotient differs from the ordinary \(J\)-lattice quotient by

\[
\frac{\eta(\tau)^{2r}}{\eta(\tau/2)^{4r}}
=\theta_4(\tau)^{-2r}
\equiv1\pmod{32},
\tag{6}
\]

because \(8\mid r\) and \(\theta_4(\tau)=1+2\sum_{k\ge1}(-1)^kq^{k^2/2}\). The vacuum powers agree by (2). Thus the pure fourth contribution should be \(C_J/12\pmod4\). Combining this with (5) would give (3).

The points most needing scrutiny are the precise graph identity \(\pi_AQ=J\), the antipodal selected-sector pairing when \(F\ne0\), and every factor of two in the passage from the full fourth trace to the selected canonical sector. The statement is deliberately in terms of \(C_X\), not merely the seed dimension.
