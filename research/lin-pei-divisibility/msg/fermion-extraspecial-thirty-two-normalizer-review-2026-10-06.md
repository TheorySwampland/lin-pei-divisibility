# Whole-file review of the real-thirty-two normalizer bridge

**PASS, without correction.** Lacia read the entire saved [actual normalizer proof](modular-extraspecial-thirty-two-actual-normalizer-2026-10-06.md), together with the complete [specified Spin-sign source](modular-extraspecial-thirty-two-spin-sign-gate-2026-10-06.md). The canonical action used in the linked family has the same ordered generator lifts. This verdict concerns the normalizer bridge and its stated transport scope.

## Orthogonal generator and generation

For an anisotropic Pauli matrix $J$, one has $J^2=-I$ and $J^T=-J$. Thus $U=(I+J)/\sqrt2=\exp(\pi J/4)$ lies in $SO(32)$ and satisfies $U^2=J$. Expanding $UKU^{-1}$ gives $K$ in the commuting case and $JK$ in the anticommuting case, with the displayed order and sign. The induced square is indeed $\operatorname{Ad}(p_v)$ on $G$. Only the quotient symmetry has order two.

The complete dimension-six base and the induction to dimensions eight and ten pass. The saved proof uses the corrected rank-three singular subspace represented by $1234,1256,1357$. The pair-class graph has exactly eight maximal stars of size at least four; its spanning pair classes make the isometry action faithful. Coordinate transpositions are precisely the corresponding anisotropic symmetries.

The singular-vector construction $z=a+q(a)x$ has both required pairings and zero quadratic value. The hyperbolic-partner formulas satisfy, with rightmost action first,

\[
T_w=\sigma_w\sigma_{e+w}\quad(q(w)=1),
\qquad T_wT_z=T_{w+z}.
\]

The anisotropic spanning argument works in the stated complement dimensions, and left multiplication by $T_w$ fixes the chosen partner because $T_w^2=1$. The induction begins at six and never invokes the false dimension-four assertion. The [separate direct generation audit](fermion-orthogonal-ten-symmetry-generation-2026-10-06.md) also explicitly exhibits that exception.

This proves the stated surjection onto $O_{10}^+(2)$ without supplying a group section.

## Exact Spin comparison

The specified one-block lift has scalar $1/256$ on every canonical anisotropic word. For such a word $h$, the actual group relation gives

\[
h^2=\omega_{32},\qquad h^4=1,\qquad
s_R(tp_v)=\omega_{32}h=h^{-1}.
\]

Spin inversion is Clifford reversion and preserves the scalar coefficient. Therefore the negative representative also has positive scalar $1/256$. This handles the possibility that normalizer conjugation sends a chosen Pauli word to the negative of another chosen word.

Clifford conjugation by a Spin lift of a real special-orthogonal normalizer preserves scalar degree. The conjugated canonical lift and the canonical lift of the conjugated actual matrix are consequently the unique positive-scalar preimage of that same matrix. They agree exactly on every anisotropic group element.

Those elements generate the whole extraspecial group: their labels span $A$, and their squares supply $t$. Thus equality extends between the two homomorphisms on all of $G$. This proves the claimed absence of a residual Spin character for every real special-orthogonal normalizer, including the constructed generator subgroup.

## Repetition and transport

Ordered block repetition preserves the exact equality because even Clifford elements in distinct blocks commute. It introduces no sign when $k=3n/2$ is odd. The repeated Spin element gives a genuine conformal seed automorphism, and positive volume is killed by the fixed positive GSO action. Hence the displayed conjugation relation holds on the actual quotient action.

Changing the single-block Spin lift changes its repeated image by $(-1)^k$, so its seed action changes by $\tau^k$. This is exactly the central quantum-involution factor allowed in the proof and leaves the quotient conjugation identity unchanged.

For the module transport, the stated convention

\[
Y_{\mathrm{new}}(v,z)=Y_M(F_U^{-1}v,z)
\]

sends the twist label $a$ to $T_Ua$. If a centralizer operator has old label $b$, that same linear operator has label $T_Ub$ after transport. Conformality fixes $L_0$, so its trace is preserved for the transported action. Pulling back all intertwining operators and multiplication maps by the same change of variables preserves their identities and transports actual extension data over $V^A$.

These assertions compare transported data. They do not identify a transported reference with a previously chosen reference, fix that reference under the orthogonal group, or determine a ground character. The note explicitly retains each of these distinctions. No arithmetic covariance or absolute phase conclusion is inferred by this review.

The whole-file proof passes with its existing scope. No frozen source or canonical output was modified.
