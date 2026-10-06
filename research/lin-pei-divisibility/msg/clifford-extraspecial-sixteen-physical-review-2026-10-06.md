# Review of the sixteen-dimensional Pauli anomaly and extension

**PASS, without correction.** Lacia read the entire designated [physical source](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md), all thirty numbered displays, and the final actual-centralizer normalization paragraphs added after (22) and (24). This review covers the actual Spin signs, complete anomaly, extension for every coherent choice, current normalization, weight-two statement, and exact scope of the affine divisor criterion. The String and spectral questions remain outside the result.

## Actual Spin sign

The group description, trace-zero statement, squaring form, and nondegenerate commutator form are correct. The specified generator volumes square to one. Distinct-factor lifts commute because the common negative eigenspace has dimension four. The same-factor commutator is positive volume, so the displayed lift is an actual single-block homomorphism and repeats on $3n$ blocks for all $n$, including odd $n$. Its parity image is the product of the positive ordered block volumes, with no scalar correction. The $256$ character modifications all kill $t$.

The basis counts in the two source proofs are consistent. The [Spin-parity source](modular-extraspecial-sixteen-spin-parity-gate-2026-10-06.md) counts the permutation placing the entire zero-coordinate block before its partner block in the stated lexicographic order; these counts are $0,16,24,28$. The [Clifford constituent](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md) counts an interleaving into individual pairs in its explicitly specified integer-coordinate order; those counts are $0,4,12,28$. They are different permutations, all even. Reversing the tensor-coordinate names is an even permutation on sixteen points and induces even affine permutations on the ordered eight-point hyperplanes. Hence the two constructions specify the same lifts after that relabeling.

The general word calculation also passes. Walsh conjugation sends each chosen diagonal negative volume to its chosen $X$ volume with positive determinant on the eight-dimensional eigenspace. Ordered Clifford multiplication has exactly the sign (9), including the repeated-vector contribution. In degree eight an ordered monomial squares to $+1$, so the scalar coefficient in (10) has no further sign.

The saved exact checker was read and run in the constituent audit. All fifteen nontrivial diagonal words have positive ordered volume, and all $120$ anisotropic Walsh minors are $+4096$. Dividing by $4^8$ gives $+1/16$, distinguishing the positive quarter branch from its scalar negative. The separate closed proof establishes the same conclusion: affine hyperplane orientation is invariant under the relevant $\operatorname{AGL}(3,2)$ permutations, positive diagonal blades are multiplicative, and exact $GL(4,2)$ covariance conjugates every $x\cdot z=1$ Spin word to the same positive generator pair.

Its square is positive volume. Thus an oriented rotation chart has an even number of negative quarter angles and is Spin-conjugate to the all-positive chart. Repetition preserves this exact branch, so (12) is valid for odd as well as even $n$. The singular case in (13) correctly retains both possible signs; both give the same minimum. If desired, an actual negative-eigenspace orientation selected by the lift, with an appropriately oriented positive complement, gives an exact half-angle chart directly. No special-unitary pairing of an odd number of real blocks is required.

The semispin kernel and quantum involution are those of the full GSO VOA. Every nonzero quotient label acts nontrivially on the adjoint current space, so each of the $256$ actions is faithful on the full seed.

## Cyclic minimum and full anomaly

The positive Li-shift convention is legitimate because each actual quotient action is an involution with twice its parameter in $L$. Equation (14) is exact: the positive spinor coset changes the quarter vector to its negative by an all-one integer vector of even sum. Odd integer parity in the quantum branch forces, and permits, the additional squared norm $1/2$. For the half-angle chart, exactly half of the coordinates are half-integral, and a sign change supplies either old-label parity at the same lower bound. This gives every value in (15), hence the actual cyclic function (16). The label counts $120$ and $135$ follow from the hyperbolic Gauss sum.

The full detector is correct. Split integral homological Künneth gives exponent two and degree-three rank $r+\binom r2+\binom r3$. Universal coefficients therefore give rank $92$ in degree four at $r=8$. The square, pair, and triple-Bockstein classes in (18) are independent: reduction modulo two is injective, and their nonzero reductions have distinct variable supports. They exhaust the rank. Naturality gives the squarefree line functions of degrees one, two, and three, including the nonzero cubic restriction $\beta(t^3)$. Values on Hamming weights one, two, and three recover every coefficient. Thus the detector includes the whole integral class, not merely its quadratic part.

Expanding $(\bar n+\ell)q$ gives exactly (19). Each cubic has a unique complete hyperbolic pair, so for each coefficient of $\ell$ a choice of a different pair isolates that coefficient. The cubic part is therefore an injective linear function of $\ell$. All noncanonical characters have nonzero anomaly, and all $256$ classes at a fixed parity are distinct. With $\ell=0$, the four independent pair classes vanish precisely when $n$ is even. The zero-anomaly classification (20) is consequently complete and concerns the actual quotient class, without using inflation to the extraspecial group.

## Actual extension and normalization

The extension argument has all its required hypotheses. The actual fixed-point algebra is strongly rational by the solvable fixed-point theorem. Its vacuum line is inherited from the seed. The actual twisted-category and restriction theorem then gives all $65536$ invertible simple modules of the untwisted double. The sector counts in the source sum correctly: one vacuum, $255$ other electric modules, $30720$ anisotropic modules, and $34560$ nonzero singular modules. Every nonvacuum module has the stated positive weight bound.

This positivity permits the self-braiding computation in the proof of van Ekeren–Möller–Scheithauer Theorem 4.1. Its scalar agrees with the actual conformal twist, giving (22). The magnetic subgroup is consequently isotropic for that conformal grading and Lagrangian by the character pairing. Theorem 4.2 supplies a genuine strongly rational holomorphic conformal extension, as claimed in (23). The source does not use an already existing extension to establish its necessary integral grading.

The final centralizer paragraph passes as an actual-action statement. The coherent trivialization linearizes the projective stabilizer operators from the actual twisted category. Through its actual fixed-point restriction, $\phi_v(h)$ acts by $\chi(h)$ on $M_{(v,\chi)}$ and implements $g_h$ on the vertex operators. Each such simple $U$-module has a single weight class modulo $\mathbb Z$. Equation (22) therefore identifies the two operators on each complete summand and hence on their direct sum:

$$
\phi_v(v)=e^{2\pi iL_0}=e^{2\pi i(L_0-n)}.
$$

The last equality uses the integer $n$, and the inverse convention is immaterial for this elementary two-group. This establishes coherent self-insertion without evaluating a numerical ground-space character or any independent-pair trace. The source preserves that distinction explicitly.

The discrete-torsion group is $H^2(A,U(1))=(C_2)^{28}$. The alternating commutator is complete because triangular cocycles realize all alternating forms and symmetric cocycles split over the divisible coefficient group. The positive-real part of complex coefficients has no positive-degree finite-group cohomology, so it contributes no extra classes.

Changing the trivialization by $b$ multiplies the actual operator at $(v,h)$ by $\gamma_b(v,h)$. Its diagonal value is one, preserving the self-insertion just proved. The corresponding graph (25) is isotropic, has order $256$, and is self-orthogonal in the nondegenerate group of order $65536$. Thus every one of the $2^{28}$ coherent cohomology choices gives the stated extension. No pairwise nonisomorphism or character equality follows from this count, and neither is asserted.

## Current, weight two, and divisor

The complete current calculation is correct. The Pauli commutant is the scalar algebra over both $\mathbb R$ and $\mathbb C$. On $3n$ copies its fixed skew-adjoint algebra is $I_{16}\otimes\mathfrak{so}(3n)$. The GSO spinor starts at weight $3n>1$, so this accounts for all seed fixed currents. For even $n\ge2$, the normalized orthogonal form is the half-vector-trace, whose restriction multiplies it by sixteen. This gives $D_{3n/2}$ at level $16$, including $A_3$ at level $16$ for $n=2$.

Each magnetic graph has only the vacuum at zero flux. Every other selected summand has lowest weight at least $3n/4$, so no nonidentity sector adds a weight-one state for the allowed even parameters. The extension preserves current products, proving (27) for every coherent choice. At even $n\ge4$, that lower bound is at least three, so the same reasoning proves the exact inherited-product equality (28). At $n=2$, the bound $3/2$ does not exclude a weight-two contribution, and the source correctly leaves this unresolved.

The all-parameter current qualifications are also right. Odd $n\ge3$ gives $B_{(3n-1)/2}$ with the same level sixteen, although its quotient anomaly is nonzero. At $n=1$, the vector three-space is the adjoint of $A_1$ and its basic form is one quarter of the vector trace, giving level $32$ rather than $16$.

Finally, the actual even-parameter extensions meet the hypotheses of the frozen affine-level criterion. With $k=16$ it gives $24\mid16d_n$, equivalently $3\mid d_n$. The target $12/\gcd(12,n)$ divides three exactly when $4\mid n$. Thus this factor proves the full target exactly on that arithmetic branch; for $n\equiv2\pmod4$ it supplies no required factor two. At the first such parameter, $n=2$, the current algebra is $A_{3,16}$ of dimension $15$, while the target concerns the different coefficient $d_2=\dim(W_b)_2$ and requires divisibility by six. No contradiction or counterexample is inferred.

The weight-two equality is a valid input to the separately reviewed structural frame obstruction. It does not by itself classify Ising vectors. The source's final boundary accurately separates this physical theorem from a String trivialization, a spectral comparison, and the unresolved divisor branch.
