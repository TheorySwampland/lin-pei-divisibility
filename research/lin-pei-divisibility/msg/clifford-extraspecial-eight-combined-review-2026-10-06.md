# Review of the eight-dimensional extraspecial action and anomaly gate

**PASS.** Lacia read the complete saved [combined gate](fusion-extraspecial-eight-spin-anomaly-gate-2026-10-06.md), including every equation through (9), its cohomology detector, and its scope boundary. No mathematical correction is required. The exact order of $p_1(R)$ and all later construction or comparison gates remain outside this review.

## Actual action check

The tensor Pauli description gives the claimed group, nondegenerate commutator form, and squaring function $q=\sum_i x_i z_i$. Each noncentral element has trace zero. Its two spectral possibilities and the counts $28$ anisotropic and $35$ nonzero singular labels follow directly. The real generators are oriented.

Pairing real copies gives an actual determinant-one complex representation of dimension $24n$. The real interleaving sign is positive because $8\cdot7/2=28$. The connected $SO(8)$ description is also valid: the diagonal $\operatorname{Spin}(8)$ map into the Spin group of $6n$ copies kills its covering kernel, and the resulting lift agrees with the paired-complexification lift by connectedness. Both descriptions therefore specify the same canonical finite lift.

The special-unitary lift sends $-I$ to the positive volume. The half-angle path correction has even winding $12n$, equivalently $-I$ acts positively on even exterior spinors. All other lifts are the $64$ characters of $A$ and all kill the central commutator $t$. The actual GSO Spin kernel is $\{1,\omega\}$, whereas scalar Spin $-1$ is the nontrivial quantum involution. Consequently each displayed quotient map is an actual faithful action on the full lattice VOA, with commuting involutions; it is not merely an action on its currents.

The potentially delicate quarter-angle sign is correct. In the special-unitary chart, the equal positive and negative quarter angles form a traceless path. Reversing $12n$ negative planes is an even Weyl operation, and conjugates the Spin endpoint exactly to the positive-quarter branch. For a singular label, correcting the half-angle chart to a traceless path changes the endpoint by $(-1)^{6n}=1$. Thus neither chart hides a quantum modification.

The exact shifted-lattice minima are

$$
\rho_\ell(v)=\frac{3n+\ell(v)}4\quad(q(v)=1),
\qquad
\rho_\ell(v)=\frac{3n}{2}\quad(v\ne0,\ q(v)=0).
$$

For the quarter shift, the canonical two lattice cosets minimize at the positive and negative quarter vector. The quantum shift imposes odd integer parity and increases squared norm by $1/2$. For a half shift, half of all coordinates are half-integral; choosing their signs repairs either old-label parity at the unchanged minimum. These are the actual Li-module minima. The combined note's positive-shift convention is legitimate because every quotient action is an involution and twice the shift lies in $L$. Therefore the cyclic-type function is exactly $T_\ell=(n+\ell)q$.

The independent constituent [actual-action gate](clifford-extraspecial-eight-actual-action-gate-2026-10-06.md) records the full path and lattice calculation without using the combined note's anomaly conclusion.

## Complete detector check

The stated integral cohomology rank is correct. Integral homological Künneth splits as an abelian-group sequence for products of $BC_2$; every positive-degree summand is $C_2$. In degree three, the new factors in passing from rank $r$ to $r+1$ are the new $H_3(BC_2)$, the $r$ Tor terms from $H_1$, and the $\binom r2$ tensor terms from $H_2$. Thus

$$
\dim_{\mathbb F_2}H_3(BC_2^r;\mathbb Z)
=r+\binom r2+\binom r3.
$$

Universal coefficients give $H^4(BC_2^6;\mathbb Z)=(C_2)^{41}$. Exponent two makes reduction modulo two injective. The reductions of the six squares, fifteen pair products, and twenty triple Bocksteins in the main note have respectively distinct one-, two-, and three-variable supports, so all forty-one classes are independent and form a basis.

On a cyclic line, naturality of the Bockstein sends a triple to $v_i v_j v_k\beta(z^3)$. The equality $\beta(z^3)=u^2$ follows by reduction: $\operatorname{Sq}^1(z^3)=z^4$, which is the nonzero reduction of $u^2$. The restrictions of this complete integral basis are therefore exactly the squarefree Boolean monomials of degrees one through three. Evaluating successively at the vectors of Hamming weights one, two, and three proves their independence. All vanish at zero, so the restriction map to all sixty-three nonzero lines is injective. In particular there is no undetected type-III summand.

## Full anomaly check

The full formula (8) is the correct squarefree expansion of the actual cyclic function. Multiplying $\ell=\sum_j(a_jx_j+b_jz_j)$ by $q=\sum_i x_i z_i$ gives coefficient $\bar n+a_i+b_i$ on $x_i z_i$, while every $i\ne j$ gives the triples $a_jx_i z_i x_j$ and $b_jx_i z_i z_j$. Repeated-variable terms have already been reduced using $x_i^2=x_i$ and $z_i^2=z_i$. No degree-one term appears.

Under the proved detector, pair monomials give the classes $u_iv_i$, and triple monomials give their integral Bocksteins, exactly as in (8). A triple arising from $a_j$ or $b_j$ contains a unique complete hyperbolic pair, so no other term in that expression can cancel it. Therefore every nonzero character produces a nonzero anomaly for either parity of $n$. For the zero character the three pair products are independent, so the anomaly is zero precisely for even $n$.

As a finite cross-check, a separate exact Python calculation run through `uv` formed all sixty-three evaluations of the forty-one basis monomials and found rank $41$. It compared (8) with $(n+\ell)q$ for both parities of $n$, all $64$ characters, and all $63$ nonzero labels: all $8064$ values agreed. The zero lists were exactly $\ell=0$ for even $n$ and empty for odd $n$. This check supplements the cohomological and polynomial proofs above.

The use of cyclic types as restrictions of the actual twisted-module associator is the previously reviewed anomaly framework from the [order-32 gate](fusion-extraspecial-spin-and-anomaly-gate-2026-10-06.md). The present seed is again a holomorphic lattice VOA, and the acting quotient is again finite solvable. No new extension-existence assertion is introduced in applying that framework here.

The combined note correctly separates the full bosonic quotient anomaly from the inflated integral String class. The former passes at $n\equiv2\pmod4$ for the canonical lift; the latter still requires the parent's separate exact-order calculation. This review does not bypass that pending gate.
