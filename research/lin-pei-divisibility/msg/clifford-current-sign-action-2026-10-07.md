# Actual current group and finite sign action

Lacia read the entire [entry](../ENTRY.md) and the complete [real-sixteen](../work/extraspecial-sixteen-unframed-orbifold.md) and [real-thirty-two](../work/extraspecial-thirty-two-unframed-orbifold.md) family proofs. Write the real fermion space as $R\otimes E$, with $D=\dim R\in\{16,32\}$, $k=\dim E$, and $Dk=48n$. Thus $k=3n$ or $3n/2$, respectively, and $n>0$ is even. Let $W_c$ be any of the established actual magnetic extensions.

**The connected current group on every $W_c$ is $SO(k)$ for odd $k$ and $PSO(k)=SO(k)/\{\pm I\}$ for even $k$.** Its determinant-positive diagonal signs give a faithful elementary abelian subgroup

$$
B_{\mathrm{cur}}\cong
\begin{cases}
C_2^{k-1},&k\text{ odd},\\
C_2^{k-2},&k\text{ even},
\end{cases}
\qquad ((W_c)_1)^{B_{\mathrm{cur}}}=0.
\tag{1}
$$

These statements concern the actual magnetic constituents, independently of their coherent labels. They establish a finite action with zero invariant currents; an assertion about the current space of a further holomorphic orbifold also requires its anomaly and added sectors.

## Integration on the actual extension

The established current algebra is $\mathfrak{so}(k)$, at level $D$, except for $k=3$, where the normalized $A_1$ level is $2D=64$. The normalization exception does not change the underlying finite-dimensional Lie algebra or its simply connected group.

Each current zero mode is a derivation preserving the finite-dimensional conformal grades. This is [Dong–Griess, Lemma 3.1 and the introduction](https://arxiv.org/html/math/0106051#S3). Integrating each finite-dimensional $\mathfrak{so}(k,\mathbb C)$-module gives a compatible action of $\operatorname{Spin}(k,\mathbb C)$. The derivation identity makes every vertex product equivariant, so this is an actual VOA action; restricting its compact form gives $\operatorname{Spin}(k)$.

This construction starts on $W_c$, not merely on the seed. Its restriction to a selected $U=V^A$-module agrees with that module's current action. On an actual twisted seed module $M_v$, the coherent centralizer operators commute with every multiplicity current: their covariance sends a current to itself because the Pauli group fixes it. Thus every centralizer eigenspace $M_{(v,\chi)}$ is stable. It suffices to compute the central kernel on the full $M_v$, which simultaneously covers every coherent selection.

## Paired multiplicity chart

The following exact lift observation fixes the sign needed for that computation. On two copies of $R$, the product of the two specified Spin lifts descends to a homomorphism

$$
SO(D)\longrightarrow\operatorname{Spin}(2D):
$$

the two copies of scalar Spin $-1$ multiply to $+1$. Identify those two copies with $R_{\mathbb C}$ using the oriented multiplicity plane. The lift through $SO(D)\subset SU(D)\to\operatorname{Spin}(2D)$ is the same homomorphism, since both have the same derivative on the connected group $SO(D)$. The complex orientation agrees with the two-block real orientation: the interleaving sign is $(-1)^{D(D-1)/2}=1$.

Consequently, for any actual Pauli representative $g$, the paired canonical action can be diagonalized inside $SU(D)$ and described by a rational logarithm $(a_1,\ldots,a_D)$ with

$$
\sum_{r=1}^D a_r=0.
\tag{2}
$$

For example, an anisotropic representative has $D/2$ angles $1/4$ and $D/2$ angles $-1/4$. A nonzero singular representative has $D/2$ zero angles and $D/4$ angles of each sign $1/2$. The general determinant-one statement also covers the two central representatives. Because the paired lift equality holds before quotienting, (2) represents the actual canonical automorphism with no unspecified scalar Spin correction.

Put $N=Dk/2=24n$ and $L=D_N^+$. In any such oriented chart, Li's actual twisted construction has charges $m-a$, $m\in L$. Its Heisenberg zero mode for a vector $H$ has eigenvalue $(H,m-a)$; this follows immediately by applying the displayed $\Delta$-operator to $H(-1)\mathbf1$ in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1). The Heisenberg oscillators are neutral. Opposite shift convention does not affect the following vanishing pairings.

## Central element on every twisted module

First pair any two multiplicity coordinates, leaving all remaining copies as an orthogonal complement. The standard torus generator for this plane is

$$
H=(1^D,0^{N-D}).
$$

By (2), $(H,a)=0$. Every lattice vector has all its coordinates integral or all half-integral. Since $D$ is even, $(H,m)\in\mathbb Z$. A full $2\pi$ rotation in this multiplicity plane therefore acts trivially on the entire $M_v$:

$$
\exp(2\pi iH_0)|_{M_v}=1.
\tag{3}
$$

This rotation is scalar $-1$ in $\operatorname{Spin}(k)$. Equation (3) proves descent to $SO(k)$ on every actual constituent, including when $k$ is odd. No assertion about an untwisted seed kernel alone is being used.

If $k$ is even, pair all its coordinates. The exact paired lift gives a concatenation of traceless logarithms, so their total sum is zero. The lift $\omega_k$ of $-I_E$ is represented by a $\pi$ rotation in every multiplicity plane. Its current generator is $H_{\mathrm{tot}}=(1^N)$. For every $m\in D_N^+$,

$$
(H_{\mathrm{tot}},m)\in2\mathbb Z:
$$

this is the defining even sum on $D_N$, while the spinor coset adds $N/2=12n$, also even. Hence

$$
\omega_k|_{M_v}
=\exp(\pi i(H_{\mathrm{tot}})_0)|_{M_v}=1
\qquad(k\text{ even}).
\tag{4}
$$

This includes both shifted-lattice branches and all conformal grades. The canonical repeated Pauli lift is essential to the paired chart; no arbitrary twisted intertwiner phase has been assigned.

The action on the current algebra itself is the adjoint representation. Thus its total kernel is contained in the center of $\operatorname{Spin}(k)$. Equations (3) and (4) kill that entire center: $\{\pm1\}$ for odd $k$, and $\{\pm1,\pm\omega_k\}$ for even $k$. They prove the exact connected images asserted above, even when $\omega_k$ has order four.

## Finite subgroup and stabilization

Let

$$
S=\{\operatorname{diag}(\epsilon_1,\ldots,\epsilon_k):
\epsilon_i=\pm1,\ \prod_i\epsilon_i=1\}\subset SO(k).
$$

Its Spin inverse image is the signed even-coordinate-blade group

$$
\widetilde S=\{\pm e_I:|I|\text{ even}\},
\qquad
e_I^2=(-1)^{|I|/2},\quad
[e_I,e_J]=(-1)^{|I\cap J|}.
\tag{5}
$$

It has order $2^k$. Its actual kernel on $W_c$ is $\{\pm1\}$ for odd $k$, or $\{\pm1,\pm\omega_k\}$ for even $k$. Its image is therefore exactly (1). The order-four lifts and nontrivial Spin commutators cause no obstruction to an elementary abelian action, since all their central values act trivially on the entire extension.

The matrix current $E_{ij}-E_{ji}$ has sign character $\epsilon_i\epsilon_j$. For every $i\ne j$, choose a third index and negate it and $i$; this makes that character negative. Hence no current is fixed. When $k$ is even these characters descend through $\{\pm I\}$, giving the same conclusion for the faithful quotient.

Every element here acts inside each selected magnetic constituent and preserves the actual extension products by its current integration. It therefore stabilizes every $W_c$ without needing an orthogonally invariant coherent reference.

## Combined block sign check

For the separately proposed direct seed construction, let $\Omega_j$ be the positive Clifford volume of the $j$th $D$-dimensional block. Since $D$ is divisible by sixteen, $\Omega_j^2=1$; all block volumes commute with each other and with the repeated canonical Pauli lift. Their full product is $s_0(t)=\omega_{48n}$. Thus any binary mask code $K\subset\mathbb F_2^k$ containing the all-one word gives an exact faithful seed action

$$
A\times(K/\langle\mathbf1\rangle).
\tag{6}
$$

For faithfulness, a Pauli matrix times a block sign can be scalar only if the Pauli element is central and the mask is constant. The exact lifts then give identity or positive total volume, precisely the two identifications already removed in (6); scalar Spin $-1$ is not an additional hidden word.

There is no scalar correction in these word lifts. For even masks this seed action agrees with the current action: a multiplicity plane half-turn lifts to $\Omega_i\Omega_j$, with interleaving sign $(-1)^{D(D-1)/2}=1$. Odd masks are additional disconnected multiplicity operations. Their seed action (6) alone does not prove stabilization of an arbitrarily chosen $W_c$; that requires the proposed joint construction or its coherence analysis.

If a mask has weight $r$, its pure positive-volume twist has minimum

$$
\rho_{\mathrm{pure}}=\frac D{16}\min(r,k-r).
\tag{7}
$$

Indeed the integer and spinor lattice cosets respectively give squared minima $Dr/8$ and $D(k-r)/8$; the parity conditions can be attained because $D/2$ is even. Multiplication by a mask does not change a nonzero singular Pauli minimum $3n/2$, since each block still has $D/2$ negative directions and both scalar Spin signs have that minimum. In an anisotropic block, multiplying its canonical lift $h$ by $\Omega_j$ gives $h^{-1}$ because $h^2=\Omega_j$; both branches have the positive quarter scalar. Thus every mixed anisotropic minimum remains $3n/4$.

These checks identify the exact actions and minima needed by the joint-code proposal. In particular a weight-one pure mask has minimum one for $D=16$, so absence of new currents would require a code restriction or a further projection argument. This note does not assert the anomaly or extension conclusion for the new joint group.
