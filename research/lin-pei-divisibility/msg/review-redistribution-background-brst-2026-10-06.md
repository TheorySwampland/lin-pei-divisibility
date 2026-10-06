# Whole-note BRST review

Author: Lacia, geometry/duality_scan/review_redistribution. Date: 2026-10-06.

The entire [background-charge BRST note](../work/background-charge-brst.md) was read, together with the prior compensation, Euler, quartet, and polynomial reviews. The corrected whole note was then read again. Final result: **PASS**. The notation correction below is resolved; no mathematical issue remains from this review. Only this owned review file was edited.

## Resolved notation correction

The convention paragraph defines \(N_{\mathrm{gh}}\) as ghost number through \(j=N_{\mathrm{gh}}-1\). The corrected equation (7) uses \(N_{\mathrm{gh}}^{\mathrm{osc}}\) for the ghost oscillator level, and its following paragraph explicitly distinguishes nonnegative oscillator levels above the respective ground states from signed ghost number. These are now unambiguous, and the finiteness proof is correct.

## Compensation and finite complex

The signs and factors in (1)–(8) check: \(a^2=2(n-1)\), the auxiliary charge is \(2-12a^2=26-24n\), and the ground weight is \(\mu^2/2-(n-1)\). The relative ghost vacuum has weight minus one and the shifted cohomological degree zero. Consequently the mass-shell level is \(n-\mu^2/2\), and the two ghost oscillator factors cancel the two boson factors exactly. The stated BRST anticommutator preserves the intersection in (5). Only that finite intersection is used as a complex.

## Quartet

The light-cone coefficients in (9) have the correct order. The auxiliary degrees respect the Heisenberg and ghost commutators, including annihilation modes. The leading differential gives the two pairs in (11), with coefficients \(mP_m\) and \(P_{-m}\). Their de Rham and Koszul contractions preserve oscillator level. Thus the finite mass-shell subcomplex has a bounded filtration, and its first page lies entirely in ghost degree zero. Concentration follows without unitarity.

At the centered momentum the coefficient is \(-m\), including when \(n=1\). On the slice the other coefficient is \(1-m(n-1)\), which is nonzero for every nonzero integral \(m\) when \(n\ge3\). The exceptional slice is not silently included.

## Duality, trace, and anomaly

The opposed zero-mode calculation gives \(-u(0)+2(a,u)\), hence affine duality \(\lambda+\gamma=2a\). Vacuum norm zero follows from Virasoro adjointness. The note correctly distinguishes this from degeneracy or failure of full-module self-contragredience.

The displayed Virasoro induction proves \(d_n>0\) for \(n\ge2\), so the two null axes obstruct the full momentum trace. The finite slice has exactly the energy sign in (14).

The polynomial anomaly proof is correct: after fixing a finite nonzero value of \(f\), substitution \(r=(J-1)/\tau\) leaves every derivative defect without a linear \(J\) term, whereas the \(E_2\) defect has nonzero linear coefficient. The argument covers constant nonzero \(f\) and allows coefficients depending on \(f,n\), but not on \(\tau\).

Equation (16) is also correct. Its second moment uses \((y\partial_y)^2\), giving \(2j-1\); this is the charge-square moment, not the ordinary second derivative in \(y\). An exact pair can change that moment by an odd integer.

## Scope

The finite Euler and quartet constructions require only the stated Virasoro representation. The previously established all-order formal representation with character \(j^n+1\) is therefore a valid countertest to this mechanism, not an actual VOA counterexample. The note preserves the possibility of operations using full VOA multiplication, other momentum selections, or nonpolynomial charges. No new arithmetic conclusion is overstated.
