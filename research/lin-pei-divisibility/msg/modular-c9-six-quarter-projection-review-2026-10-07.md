# Independent review of the length-nine quarter projection

**Verdict: PASS.** The reviewer independently derived the physical projection and then read the entire saved [ten-display proof](modular-c9-six-quarter-projection-2026-10-07.md). All normalization, ground-character, flux-mask, and two-branch statements agree. No correction is required. This is a review of the physical formula; coefficient congruences and final parity remain separate inputs.

## Actual ground and excitation

For flux $x=(v,c)$, the blockwise complex structures $(-1)^{c_j}J_v$ have the exact positive quarter normalization from the code gate. The two grounds have weight $9/2$ and charges $\pm36$. The subgroup $H_v\times B$ preserves both lines, while an outside Pauli label reverses the complex structure and exchanges them. Since the actual coherent operators commute, their two ground characters on this subgroup coincide. Actual self-insertion fixes $\lambda(v,c)=-1$, and does not separately fix $\lambda(v,0)$.

The critical excess is degree six in quarter units. All contributing occupations are even, so the excitation action descends through both central fermion parity and the all-one codeword to a genuine $H_v\times B$ representation. The actual intertwiner is its exterior second quantization times the ground character: covariance on the generating even bilinear currents and irreducibility of each shifted branch justify this comparison. The bound of six creators makes the two charge intervals disjoint from zero, proving the outside-insertion trace vanishing.

Pure code signs have identical actions on a creation space and its dual. Thus the code trace and its character multiplicities $m_a$ are independent of both the flux mask and the anisotropic label. In the flux excitation action, the degree-six scalar is $i^6=-1$; equivalently each creation degree determines its complex-structure eigenvalue modulo four. The opposite branch gives the same sign. Therefore the original Pauli element $(v,0)$ acts by $-a(c)$ on the code-$a$ component.

## Balanced insertion and self cancellation

For $w\in H_v\setminus\{0,v\}$, the traces of both $J_w$ and $J_vJ_w$ vanish separately on every real thirty-two block. Changing the flux mask or insertion code sign preserves these identities. Complex multiplicities are therefore balanced eight-to-eight on every block, for both the representation and its dual. The degree-six excitation trace is exactly $-A_6(-1)^{q(w)}$ for every code insertion. There is no additional flux-mask phase in this excitation trace; the actual ground character remains explicit.

If the selected magnetic character is $\chi$ and $\lambda\chi^{-1}=h\otimes a$ on $H_v\times B$, then $\chi(v,c)=1$ forces $h(v)=-a(c)$. The $w=v$ projection term is consequently the same as the identity term: the two signs $-a(c)$ cancel. The source retains both Fock branches and the full denominator $1024\cdot16$ before making this cancellation.

For nontrivial $a$, Fourier orthogonality on the sixteen-element code quotient kills every remaining Pauli trace, leaving $m_a/256$. For trivial $a$, the corrected quadratic form has zero value on the radical $\langle v\rangle$ and a nonsingular eight-dimensional quotient, giving the sum $\pm32$. The final multiplicity is therefore exactly

\[
d_x=\begin{cases}
m_a/256,&a\ne1,\\
(m_1+A_6)/256\ \pm\ A_6/16,&a=1.
\end{cases}
\]

The multiplicative trivial character $1$ is the additive label $0$ used in the proposed arithmetic formula. No reciprocity assumption, independently assigned local phase, or classification of coherent characters is required. The proof's boundary correctly separates this physical identity from the remaining arithmetic verification.

The reviewer read this entire saved review back and found no correction. No additional arithmetic check or branch was opened.
