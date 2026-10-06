# Prime-to-three neighbor probe

This is the next bounded actual-lattice test, not a divisibility claim. The purpose is to avoid the automatic $j^3$ factor in the existing tensor examples and test gluing that mixes their regular and pure-ninth constituents.

Start from the actual rank-96 lattice

\[
L_0=E_8^9\perp N(E_6^4).
\]

On its first factor use the nine-cycle, and on each $E_6$ use the frozen Weyl element $\alpha(x_1,x_2,x_3)=(cx_3,x_1,x_2)$ in the $A_2^3$ glue model. Weyl action preserves the usual tetracode gluing of $E_6^4$. This gives profile $(8,8,12)$, fixed lattice $E_8(9)$, and unshifted vacuum energy four, so its standard lift is type zero. This initial seed has $P_{L_0}(0)=0$ for the uninformative tensor reason.

At the prime 19, choose a primitive ninth root $\xi\in\mathbb F_{19}$ and a $\xi$-eigenline in $L_0/19L_0$ whose vector has both a regular and a pure-ninth component. It is automatically isotropic since $\xi^2\ne1$. The ordinary 19-neighbor attached to this line is an actual even unimodular lattice preserved by $\nu$. A representative in the rational moving space keeps the fixed lattice exactly $E_8(9)$; at three, the lattice and its integral module are unchanged.

The proposed finite calculation will construct one such line using root coordinates, calculate the neighbor's first four shell coefficients exactly, and apply the newly reviewed filter $N_4/9+2N_1/9\pmod3$. It will also check whether the surviving root components certify genuine outer order nine. No previous script inventory will be rerun.

There is a useful simplification for the calculation. Multiplication by $\xi$ and negation act transitively on the 18 nonzero scalars in $\mathbb F_{19}$. Thus all nonzero shifted cosets have identical theta series, and all nonzero charge classes in the original lattice have identical norm counts. If $T_1$ counts original vectors of charge one, and $T_{\mathrm{shift,int}}$ counts integral-norm vectors in one nonzero shifted coset, then

\[
\Theta_{L_1}-\Theta_{L_0}
=18\bigl(T_{\mathrm{shift,int}}-T_1\bigr).
\]

Every term is retained here. This equality reduces the proposed test to one shifted-coset theta calculation and one charge distribution. It does not imply that the parenthesized series has the extra factor three.

## First exact probe

The first exact integer calculation completed in about 0.01 seconds. It gives a new neighbor with shell coefficients

\[
(N_1,N_2,N_3,N_4)
=(1350,908496,471880584,249531703488)
\]

and theta polynomial

\[
P_{L_1}(j)=j^4-1530j^3+349056j^2-373248j+322486272.
\]

Thus $P_{L_1}(0)=2^{14}3^9$ is nonzero, and the required residue vanishes. This removes the automatic tensor $j^3$ factor in this actual example. The calculation has not yet had independent review and is not promoted as a frozen result.

The eigenline uses $\xi=4\in\mathbb F_{19}$. In each of the nine $E_8$ blocks, only one $A_2$ root coordinate is used, with coefficients

\[
(1,5,6,-8,-2,9,7,-3,4).
\]

In one $E_6=A_2^3+\mathbb Z(\omega,\omega,\omega)$ block, the three root-coordinate pairs are

\[
((1,-7),(5,3),(6,-4)).
\]

These are directly checked $\xi$-eigenvectors modulo 19. Subtracting 19 from the third regular coefficient makes all three sums $a_i+a_{i+3}+a_{i+6}$ zero, without changing the neighbor line or any shifted coset. Thus the line has a lift in the rational pure $\Phi_9$ space. The construction can therefore preserve both $K=E_8(9)$ and $F=E_8(3)^3$ exactly, not just their three-adic forms.

The new shifted coset has no roots. The surviving root system is exactly $E_7^9E_6^3$: the root charge calculation gives 126 retained roots in each $E_8$, none in the modified $E_6$, and all 72 roots in each remaining $E_6$. Its nine $E_7$ components are cyclically permuted, so this certifies genuine outer order nine once the finite root calculation is independently checked.

There is an important scope qualification: the remaining three $E_6$ actions are Weyl. Removing them in the chamber-preserving normal form changes the profile to $(26,8,9)$, which is already in the covered excess-fixed-rank branch. Thus the first probe tests nontrivial seed arithmetic and the machinery, but it does not exhibit a new uncovered chamber-preserving balanced action. The next probe places nonzero eigenvector components in all four $E_6$ factors, removing this particular escape to the covered branch if no new roots appear.

Because both fixed lattices and the rational profile are unchanged, both nonidentity standard-lift twining functions are unchanged. Canonical modular covariance should then give the exact full orbifold difference $(Z_{L_1}-Z_{L_0})/9$. This last transfer is being written with its precise assumptions before being used beyond the seed check.

## Sharp balanced candidate

The next probe removes all Weyl-only root components and gives a sharper result. In each regular $E_8=A_2^4[\mathrm{tetracode}]$, use the vector $X=(\alpha,\alpha,0,0)$ with $Q(X)=2$. Use the same displayed pure-ninth eigenvector in all four $E_6$ components. Choose the regular coefficients

\[
(1,5,-13,-8,-2,9,7,-3,4).
\]

Their three sums along positions modulo three vanish, and their square sum is 418. Each pure $E_6$ vector has quadratic norm 152. Thus the full vector $v$ lies in the rational $\Phi_9$ space and has

\[
Q(v)=2\cdot418+4\cdot152=1444=4\cdot19^2.
\]

No unspecified norm correction is required. The explicit lattice

\[
L_1=\{x\in L_0:B(v,x)\equiv0\pmod{19}\}+\mathbb Z v/19
\]

is therefore immediately even and unimodular, and is $\nu$-stable. The first four shells from the exact calculation are

\[
(756,307836,134903088,71988422112),
\]

with

\[
P_{L_1}(j)=j^4-2124j^3+1017180j^2-54756864j+14155776,
\]

\[
\boxed{P_{L_1}(0)=14155776=27\cdot2^{19},\qquad81\nmid P_{L_1}(0).}
\]

All roots lie in the nine untouched hyperplane root systems $D_7\subset E_8$; each contributes 84 roots. The four modified $E_6$ factors retain no roots and the outside cosets add no roots. Thus the complete root system is $D_7^9$, and $\nu$ cyclically permutes a compatible set of simple roots. Unlike the first test, this is an actual chamber-preserving balanced action, with $K=E_8(9)$ and $F=E_8(3)^3$ unchanged.

The exact critical character calculation gives the candidate value

\[
\dim W_4=9614243496=24\cdot400593479.
\]

This also has only one factor three. The construction, full shell certificate and the canonical sector calculation are now being assembled for independent review. They do not prove the general residual theorem; they show, once reviewed, that replacing the target 27 by 81 is impossible even within the genuine balanced class.
