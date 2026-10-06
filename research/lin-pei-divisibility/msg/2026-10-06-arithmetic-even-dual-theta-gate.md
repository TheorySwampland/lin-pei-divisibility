# Dual theta form of the even residue

This exact reformulation of the [ordinary-lattice residue](../work/order-eight-even-fourth-residue.md) uses the completed even companion. It does not establish the required divisibility.

Write \(q=e^{2\pi i\tau}\), let \(L_c\) be the completed companion, and put

\[
f(\tau)=Z_{0,4}(\tau)
=\Theta_Q(\tau)
\frac{\eta(\tau)^{8r-24n}}{\eta(2\tau)^{4r}}.
\]

The actual type-zero involution makes \(f\) a weight-zero modular function on \(\Gamma_0(2)\). The [companion theta congruence](root-even-companion-theta-2026-10-06.md) and the eta quotient give

\[
f\equiv Z_{L_c}\pmod{16}.
\]

Indeed the quotient from \(\eta^{-24n}\Theta_Q\) to \(f\) is
\((\eta(\tau)^2/\eta(2\tau))^{4r}=\theta_4(2\tau)^{4r}\equiv1\pmod{32}\).

Poisson transformation and \(\det Q=2^{4r}\) give the exact opposite-cusp expansion

\[
f|S=\Theta_{Q^*}\,\eta^{-24m}\theta_4(\tau)^{-2r},
\qquad m=n-r/4.
\]

The powers of two cancel: the theta transform contributes \(2^{-2r}\), whereas the transformed eta quotient contributes \(2^{2r}\).

## Weight-two residue

The modular form \(D_2=E_2(\tau)-2E_2(2\tau)\) has weight two for \(\Gamma_0(2)\). The residue theorem, with cusp widths one and two, gives

\[
0=\operatorname{CT}(fD_2)
+\operatorname{CT}\!\left((f|S)
\bigl(2E_2(\tau)-E_2(\tau/2)\bigr)\right).
\tag{1}
\]

There is no interior pole, and a possible elliptic point gives no residue. In the first term, \(2E_2(2\tau)\equiv2\pmod{16}\), and \(24\mid\dim(V_{L_c})_n\). Consequently

\[
\operatorname{CT}(fD_2)\equiv C_{L_c}\pmod{16}.
\tag{2}
\]

For the second term, the theta quotient is one modulo 32. Write
\(S_1(\tau)=\sum_{k\ge1}\sigma_1(k)q^k\). Modulo sixteen,

\[
2E_2(\tau)-E_2(\tau/2)
\equiv1+8S_1(\tau/2),\qquad
E_2(\tau)\equiv1+8S_1(\tau).
\]

Both lattice theta series satisfy \(\Theta_{Q^*}\equiv\Theta_J\equiv1\pmod2\), by the free antipodal pairing of nonzero vectors. The series \(\eta^{-24m}\) has integral powers. Only the even-index terms of \(S_1(\tau/2)\) can contribute to its constant term, and
\(\sigma_1(2k)\equiv\sigma_1(k)\pmod2\). It follows that

\[
\operatorname{CT}\!\left((f|S)
\bigl(2E_2-E_2(\tau/2)\bigr)\right)
-C_J
\equiv
\operatorname{CT}\!\left(
\eta^{-24m}(\Theta_{Q^*}-\Theta_J)
\right)\pmod{16}.
\tag{3}
\]

Combining (1)–(3) gives

\[
\boxed{
C_{L_c}+C_J\equiv
-\operatorname{CT}\!\left(
\eta^{-24m}(\Theta_{Q^*}-\Theta_J)
\right)\pmod{16}.
}
\tag{4}
\]

Thus the remaining condition is equivalently sixteen-divisibility of this unweighted critical theta difference. The series counts the actual momenta in \(Q^*\) with nonzero \(F\)-component, because \(Q^*\cap A_{\mathbb Q}=J\).

The reformulation alone does not prove that divisor. Generic signed \(\nu\)-orbits in \(Q^*\) have eight vectors, and the pure-\(F\) part remains. No extra factor of two is inferred from the orbit size, from an abstract antipodal action on a twisted module, or from a global splitting of the binary coupling.

## Review and scalar limit

The [independent scalar audit](2026-10-06-kernel-even-residue-scalar-review.md) passes the complete corrected reformulation, including both cusp normalizations and the half-power parity cancellation in (3). It also constructs a formal constant deformation preserving the displayed scalar modular data while changing the required residue. Lacia freshly read and passed that complete saved audit. Thus a scalar \(\Gamma_0(2)\) argument using only these data cannot close the condition; an additional constraint from the actual binary fiber product is needed. No actual lattice counterexample is asserted. Review status: **PASS**.
