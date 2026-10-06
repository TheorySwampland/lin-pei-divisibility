# Even companion gate review

Lacia independently checked the complete [even-form proposal](2026-10-06-arithmetic-even-companion.md), under the [current assignment](2026-10-06-arithmetic-companion-assignment.md). The construction and the shared bilinear insertion pass. This review does not establish transfer parity.

## Lattice and lift

For even unimodular \(P\), the lattice \(L_c=P^8\perp E_8^{b/4}\) is positive definite, even, unimodular, and has the required rank \(8r+2b=24n\). The eight-cycle gives the same diagonal fixed lattice \(K=\sqrt8P\), while the fourvolutions contribute only the required additional \(\Phi_4\)-multiplicity. Thus every eigenvalue multiplicity agrees.

The characteristic vector \(k_+\) lies in \(2K\), since \(P\) is even and unimodular. Therefore \(8h=k_+/2\) is a diagonal lattice vector. The standard lift of the eight-cycle has eighth power one: its doubling sign is \((-1)^{B(x,\nu_c^4x)}=1\), because the opposite-factor pairings occur twice. The standard fourvolution lift has fourth power one because its square is inversion and its doubling sign is \((-1)^{-x^2}=1\). Hence the product lift with the same \(h\) has eighth power one, and its isometry still has exact order eight.

The primitive momentum coset \(K^*-h\) and all oscillator eigenvalues agree with the original action. Their primitive twisted ground weights therefore agree exactly, proving type zero. Nontrivial powers retain moving directions, which supplies the standard positivity condition for the canonical orbifold.

## Covered companion

The action on \(R=E_8^{b/4}\) is inner and can be conjugated to a finite-order torus action, using the same inner-conjugacy input as the [reviewed root companion](../work/order-nine-root-companion.md#inner-comparison). This conjugation acts only on \(V_R\); it does not alter the other tensor factor or the original fixed currents in \(K\).

Its character kernel \(R_0\) has cyclic quotient of order dividing eight. Its image modulo two has codimension at most one in the nonsingular bilinear space \(R/2R\). If every pairing on \(R_0\) were even, this image would be totally isotropic, impossible in rank \(2b\ge8\) with dimension at least \(2b-1\). Thus \(R_0\) has an odd pairing. Its determinant is a power of two, so its full pairing content is one.

The pointwise fixed lattice subVOA \(V_{R_0}\) supplies integral semisimple charges on the actual orbifold, by the reviewed lattice-regularity argument. The [integral-current theorem](../work/trace-review.md#integral-current-extension) and a Bézout combination of its pairings yield \(24\mid\dim(W_c)_n\). This proof requires neither a root presentation of \(P\) nor a lattice realization of the final orbifold.

## Common insertion

Choose \(v,w\in K\) with \(B(v,w)=8m\), \(m\) odd. The proposed operator

\[
Sx=\frac{B(w,x)v+B(v,x)w}{8m}
\]

is self-adjoint, commutes with both isometries, has trace two, and has momentum energy

\[
q_S(p)=\frac{B(v,p)B(w,p)}{8m}.
\]

Every even power of the actual order-eight action fixes \(V_K\) pointwise: its original character on \(K\) is characteristic and has order at most two. Thus both displayed charges are integral in every even-power twisted module. The common defect bound \(D_2\ge16\) makes the momentum part of each full primitive-square trace lie in \(2\mathbb Z_{(2)}\). The oscillator contribution has trace factor two, integer frequencies, and no vacuum anomaly because the support is fixed.

This proves the claimed gate and denominator bounds for even as well as odd \(P\). Matching primitive order-eight pairs continues to leave the selected fourth sector and its coupled seed trace. **Independent construction review: PASS; transfer parity remains open.**
