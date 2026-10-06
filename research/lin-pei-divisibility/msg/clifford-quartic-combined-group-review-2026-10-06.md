# Quartic construction group and fermion-sector review

Reviewed the saved file [fusion-quartic-gso-orbifold-2026-10-06.md](fusion-quartic-gso-orbifold-2026-10-06.md), specifically its group, Spin, String, GSO-action, and direct full-fermion interpretation. **Verdict: PASS; no correction required.** The separate lattice review handles the remaining construction and root calculation.

The Clifford lifts square to the same positive volume element, and the two possibilities exhaust the characters $C_4\to C_2$. The stated determinant-one path changes one terminal angle by $-12\pi$, so its Spin endpoint changes by $(-1)^6=1$; the identification of $s_0$ with the canonical $SU(24)$ lift is correct.

The two actual Spin circle cocharacters have coefficients $12$ and $24$ for integral $\lambda$ before restriction, and both vanish modulo four. The uniqueness statement for equivalence classes of String lifts uses $H^3(BC_4;\mathbb Z)=0$ correctly. The explicit qualification about noncontractible choice spaces avoids promoting that statement to a stronger claim.

The zero-mode actions give exactly $q_0=\exp(2\pi i a(0))$ and $q_1=\tau q_0=\exp(2\pi i(a+e_1)(0))$ on the full lattice VOA. The original parity acts trivially in the chosen GSO extension, while the Spin kernel element $-1$ survives as the quantum involution $\tau$. Both quotient actions have exact order two. Thus the named quotient action agrees with the same Spin choice throughout the construction.

For the direct fermion paragraph, bosonization gives the odd lattice superalgebra $V_{\mathbb Z^{24}}$. Its charge-$z$ subspace has $h$ eigenvalue $i^{\sum z_i}$, and its Heisenberg oscillator part is fixed. Hence the fixed algebra is exactly $V_K$, with no missing oscillator or parity condition: $K$ already has even coordinate sum.

The actual $h^j$-twisted full-fermion module has shifted momenta $\mathbb Z^{24}-ja$ under the stated $\Delta$ convention. Since $c=a-e_1$, the piece $K+jc$ lies in $\mathbb Z^{24}+ja$ and therefore belongs to the actual $h^{-j}$-twisted sector. Reversing the holonomy generator labels them $j=0,1,2,3$ as in the note. This verifies the sign qualification in the saved text.

Each $K+jc$ is an actual charge-congruence piece under the centralizer action on its full fermion sector. Their restrictions to $V_K$ are the usual lattice modules $V_{K+jc}$. As $c\in K^*$ and has order four modulo $K$, their fusion is addition of these four cosets. The explicit lattice extension supplies coherent multiplication on the selected pieces. In particular, the even pair $K\cup(2c+K)$ agrees with the $q_1$-fixed positive GSO sector, and the odd pair agrees with the selected integral-weight twisted summand already identified in the saved construction.

This checks the full-fermion interpretation as an actual sector and extension statement. It does not identify the selected centralizer phases with a spectral String transgression or any sigma Euler trace, and the saved file correctly makes no such claim. The reviewed group and sector statements can be frozen.

## Explicit physical phase addendum

The proposed refinement also **passes**. Label the full fermion sector by momenta $p=z+ja$, with $z\in\mathbb Z^{24}$ and $0\le j<4$; this is the $h^{-j}$-twisted sector. Define its centralizer action by

$$
\Phi_j(h)|_p=\exp(2\pi i(c,p)),\qquad c=a-e_1.
$$

Since $(a,a)=3/2$ and $(e_1,a)=1/4$, one has

$$
(c,z+ja)=\frac{\sum z_i}{4}-z_1+\frac{5j}{4},
\qquad
\Phi_j(h)|_p=i^{\sum z_i+j}.
\tag{A1}
$$

This is a genuine order-dividing-four operator. An original fermion field of lattice charge $\ell\in\mathbb Z^{24}$ changes momentum by $\ell$, and the ratio of the two phases is $\exp(2\pi i(c,\ell))=i^{\sum\ell_i}$. Thus conjugation implements the specified original $h$ action. The phase is a character of total momentum, so it respects the momentum-additive intertwiners between sectors, including the carry when sector labels pass through four. Heisenberg oscillator states contribute no additional phase.

In the Ramond sector $j=2$, equation (A1) gives $-i^{\sum z_i}$. The $s_0$ action is $\exp(2\pi i(a,z+2a))=i^{\sum z_i}$, so this is exactly the $s_1$ action. Its parity square is $(-1)^{\sum z_i}$, selecting the positive-chirality Ramond piece when the sum is even.

There is a further check fixing the odd-sector sign relative to the already constructed bosonic orbifold. For $j=1,3$, parity invariance requires $\sum z_i$ odd. These two pieces together are the $q_1$-twisted momentum set $L-\alpha$, where $\alpha=a+e_1$. Write the old lattice momentum as $x=p+\alpha\in L$. Since $\alpha^2=3$, the bare lattice action on that realization is $q_{\mathrm{bare}}=\exp(2\pi i(\alpha,x))=\exp(2\pi i(\alpha,p))$. But $\alpha-c=2e_1$, and

$$
\exp(2\pi i(2e_1,p))=(-1)^j=-1.
$$

Therefore $\Phi_j(h)=-q_{\mathrm{bare}}$ on these parity-invariant odd sectors, exactly the normalized action selecting the integral-weight $q_1$-twisted summand. The proposed formula introduces no unaccounted sign or alternative projection.

Finally, the Fourier projector gives

$$
\frac14\sum_{k=0}^3 i^{k(j+\sum z_i)}
=\begin{cases}1,&\sum z_i\equiv-j\pmod4,\\0,&\text{otherwise}.
\end{cases}
$$

The surviving momenta satisfy $p=jc+(z+je_1)$ with $z+je_1\in K$, hence form exactly $jc+K$. It follows that the actual normalized physical trace sum is

$$
\frac{1}{4\eta(\tau)^{24}}
\sum_{j,k=0}^3\ \sum_{z\in\mathbb Z^{24}}
i^{k(j+\sum z_i)}q^{\lVert z+ja\rVert^2/2}
=\frac{\theta_{L_G}(\tau)}{\eta(\tau)^{24}}.
\tag{A2}
$$

This explicitly realizes the centralizer phases of the selected actual fermion extension, agrees with the $s_1$ action on the Ramond piece, and agrees with the normalized type-zero projection after positive GSO. Equation (A2) is a physical/lattice identity. It still makes no identification with a sigma Euler section or a phase obtained from a particular spectral String trivialization.
