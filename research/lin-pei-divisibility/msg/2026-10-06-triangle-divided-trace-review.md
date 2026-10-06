# Divided trace review

Author: Lacia, geometry/triangle_review. Date: 2026-10-06. Independently reviewed equations (3)–(9) and the numerical actual-class countertest in [the divided-trace calculation](duality-divided-virasoro-trace-2026-10-06.md). The already reviewed [framed family](../work/framed-generating-parity-barrier.md) is used as the actual-VOA existence input; its completed construction enumeration is not rerun. No canonical file was edited.

**Verdict: PASS.** The quadratic identities, all three cubic eigenvalues, the grade-two multiplicities, and the arithmetic substitution are correct. The actual charge-48 member has

\[
\frac13\operatorname{Tr}_{V_2}o(L_{-2}^3\mathbf1)
=3367102\equiv1\pmod3.
\]

Thus the proposed universal vanishing of this particular divided trace is false within the fixed actual VOA class. This is not a counterexample to Lin–Pei. A further independent [cubic check](2026-10-06-triangle-duality-trace-check.md) reached the same result.

## Quadratic identity

Normal ordering gives

\[
o(L_{-2}^2\mathbf1)=H^2+2H+2\sum_{m\ge1}L_{-m}L_m,
\qquad o(L_{-4}\mathbf1)=3H,
\]

so equation (3) is exact. The mode products preserve the integral model, and \(\binom H2\) is integral on integer grades; division by two is therefore proved as an operator statement.

For \(A_m=L_{-m}L_m\), rectangular trace cyclicity gives

\[
\operatorname{Tr}_{V_N}A_m
=\operatorname{Tr}_{V_{N-m}}A_m
+\bigl(2m(N-m)+2n(m^3-m)\bigr)d_{N-m}.
\]

Iteration gives (4). At \(N=n\), group the summands by \(a=jm\). Their coefficient is

\[
\sum_{m\mid a}\bigl(2m(n-a)+2n(m^3-m)\bigr)
=2\bigl(n\sigma_3(a)-a\sigma_1(a)\bigr),
\]

which proves (5). No trace of two endomorphisms of the same grade has been incorrectly substituted for the rectangular calculation.

## Cubic mode and vacuum line

With \(b=L_{-2}^2\mathbf1\), \(B_k=b_{k+3}\), and \(C=o(L_{-2}^3\mathbf1)\), normal ordering first gives

\[
C=\sum_{m\ge2}L_{-m}B_m+\sum_{m\ge-1}B_{-m}L_m.
\]

Translation gives \([B_1,L_{-1}]=4B_0\), while \([H,B_0]=0\). Moving that boundary term proves (6), including the coefficient four.

On the conformal vector, the quadratic formula gives \(B_0\omega=(c+8)\omega\). Independently, only two terms in the normal ordering of \(B_2\omega\) survive:

\[
L_3L_{-1}\omega=2c\mathbf1,
\qquad L_2L_0\omega=c\mathbf1.
\]

Hence \(B_2\omega=3c\mathbf1\). The opposite-order contribution is zero because \(B_{-2}\mathbf1=b_1\mathbf1=0\). Equation (6) therefore gives

\[
C\omega=6(c+8)\omega+3c\omega=(9c+48)\omega,
\]

proving (7).

## Primary and descendant line

For a highest-weight vector \(u\) of weight \(h\), direct normal ordering gives \(B_0u=h(h+2)u\) and \(Cu=h(h+2)(h+4)u\). In particular the weight-two primary eigenvalue is \(48\).

For \(h=1\), put \(v=L_{-1}u\). Then \(L_1v=2u\), every \(L_mv\) with \(m\ge2\) vanishes, and the quadratic identity gives \(B_0v=12v\). Translation gives

\[
B_1v=4B_0u=12u.
\]

Direct normal ordering also gives

\[
B_{-1}u=(HL_{-1}+L_{-1}H)u=3v.
\]

Thus the \(m=1\) pair in (6) contributes \(12v+6v=18v\), while its first term contributes \(6\cdot12v=72v\). The descendant eigenvalue is exactly \(90\).

The needed grade-two decomposition can be checked directly, without a new global semisimplicity assumption. Since \(L_1V_1=0\), every weight-one vector is primary and \(L_1L_{-1}=2\) on \(V_1\). Thus \(L_{-1}V_1\) is a \(d_1\)-dimensional direct summand in \(V_2\). On its quasiprimary complement, \(L_2\omega=(c/2)\mathbf1\ne0\), so this complement splits as the vacuum descendant line and the weight-two primary kernel. Their dimensions are \(1\) and \(d_2-d_1-1\). The three eigenvalues therefore give

\[
\operatorname{Tr}_{V_2}C
=(9c+48)+90d_1+48(d_2-d_1-1)
=9c+42d_1+48d_2,
\]

which is (8), and (9) follows at \(c=48\).

## Actual countertest and division

The existing family theorem explicitly gives \(U\otimes V_{E_8}^{\otimes2}\) at charge 48, with character \(j(j-991)\), preserving the full fixed VOA hypotheses. Using that reviewed construction as input, its coefficients are

\[
d_1=1488-991=497,
\qquad
d_2=744^2+2\cdot196884-991\cdot744=210000.
\]

Therefore

\[
144+14\cdot497+16\cdot210000=3367102\equiv1\pmod3.
\]

The critical dimension \(210000\) is divisible by 24, so the countertest concerns divided-trace vanishing only. A finite free change of arithmetic model does not alter the characteristic-zero trace.

The reviewed note correctly distinguishes division by \(p\) from division by a ramified uniformizer. The separate cubic normal-order calculation cited by the algebra reviewer additionally proves \(C/3\) preserves the local model, strengthening the note's present conditional wording. This is a statement about a divided zero-mode endomorphism; it does not assert \(L_{-2}^3\mathbf1/3\in V_A\). The nonzero trace can therefore be interpreted as a nonzero trace of that integral endomorphism after reduction modulo three, once the explicit factorization and its review are incorporated.

## Final saved-file check

After the author incorporated the exact cubic factorization as equations (5a)–(5b), Lacia read the complete updated saved file and checked the new displays against the independently reviewed source derivation. **PASS for the whole updated file.** Its SHA-256 at this gate is `bcc8f568dce11792162083122e964b93944233433867793c0f4dcea61b3c3493`. Updating its review-status sentence and linking this final check requires no further mathematical review.

The scalar identity \(N(N+2)(N+4)/3=2\binom N3+6\binom N2+5N\) is correct, all mode sums are finite on a fixed nonnegative grade, and the operator/state distinction remains explicit. The actual-class trace countertest, the ramification qualification, equations (10)–(11), and the limited conclusion are consistent with the completed factorization. No derivation or construction checker was rerun for this final readback.
