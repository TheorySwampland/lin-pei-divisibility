# Eight-dimensional extraspecial current and level gate

Reviewer: pfaffian_bridge. Date: 2026-10-06. **Result: PASS.** For the canonical action at every positive even $n$,

\[
(V_{D_{24n}^+}^{\,A})_1
\cong\mathfrak{so}(6n,\mathbb C)
\quad\text{of type }D_{3n},
\]

and its induced affine level is exactly $8$ in the convention that long roots have squared length $2$. The seed spinor summand and every nontrivial twisted module have no weight-one states.

This is a current and conformal-weight calculation. It makes no assertion that a full holomorphic quotient extension has been constructed.

## Real commutant

Let $R=(\mathbb R^2)^{\otimes3}$, with orthonormal tensor basis $e_u$ indexed by $u\in\mathbb F_2^3$. The real Pauli matrices act as

\[
Z_i e_u=(-1)^{u_i}e_u,\qquad
X_i e_u=e_{u+e_i}.
\]

Suppose $T\in\operatorname{End}_{\mathbb R}(R)$ commutes with $G$. Commutation with all $Z_i$ preserves each simultaneous eigenspace, and these eight eigenspaces are the individual real coordinate lines. Therefore

\[
Te_u=c_u e_u.
\]

Commutation with $X_i$ gives $c_{u+e_i}=c_u$ for every $u,i$. The coordinate translations act transitively on $\mathbb F_2^3$, so all $c_u$ are the same real number. Thus

\[
\boxed{\operatorname{End}_G(R)=\mathbb R\,I_R.}
\tag{1}
\]

This explicitly identifies the real commutant, rather than leaving its real, complex, or quaternionic type undetermined.

## Fixed orthogonal Lie algebra

Write the real fermion space as

\[
H=R^{\oplus6n}\cong R\otimes U,\qquad
U=\mathbb R^{6n},
\]

with its product Euclidean metric and with $G$ acting only on $R$.

The same calculation works with matrix coefficients on $U$. Commutation with every $Z_i$ forces an endomorphism of $H=\bigoplus_u(e_u\otimes U)$ to have diagonal blocks, and commutation with every $X_i$ forces all eight blocks to coincide. Hence

\[
\operatorname{End}_G(H)=I_R\otimes\operatorname{End}_{\mathbb R}(U).
\]

For the product metric, $(I_R\otimes B)^{\mathsf T}=I_R\otimes B^{\mathsf T}$. Its intersection with the skew-adjoint endomorphisms is therefore exactly

\[
\boxed{\mathfrak{so}(48n,\mathbb R)^G
=I_R\otimes\mathfrak{so}(6n,\mathbb R).}
\tag{2}
\]

Complexifying gives $\mathfrak{so}(6n,\mathbb C)$, of type $D_{3n}$. In particular, no extra abelian current factor occurs.

The canonical quotient $A=G/\langle t\rangle$ acts on the current algebra by the adjoint action of the stated orthogonal representation. The scalar parity $t$ acts trivially there, so the $A$-fixed and $G$-fixed Lie algebras coincide.

## Seed weight-one space

Put $M=24n$. The seed decomposes as

\[
V_{D_M^+}=V_{D_M}\oplus V_{\sigma+D_M},
\qquad \sigma=(1/2)^M.
\]

Every momentum in the half-integral coset has squared norm at least $M/4$, attained by a permitted sign choice of half-integer coordinates. The spinor summand therefore begins at

\[
h_{\mathrm{spinor}}=\frac{M}{8}=3n.
\tag{3}
\]

For positive even $n$, this is at least $6$. It contributes no weight-one vector. Thus the complete seed current space is

\[
(V_{D_M^+})_1=(V_{D_M})_1
\cong\mathfrak{so}(2M,\mathbb C)
=\mathfrak{so}(48n,\mathbb C).
\tag{4}
\]

It is the usual root-lattice current algebra at level one: its Cartan two-point form is the lattice form, and every $D_M$ root has squared length two. Combining (2) and (4) proves the claimed identification of the full invariant weight-one space.

## Exact affine level

For $\mathfrak{so}(2r,\mathbb C)$ in its standard vector representation, the invariant form normalized by long-root squared length two is

\[
(X,Y)_{\mathrm{bas}}
=\frac12\operatorname{Tr}_{\mathbb C^{2r}}(XY).
\tag{5}
\]

To verify the convention explicitly, take a Cartan element with eigenvalues

\[
z_1,\ldots,z_r,-z_1,\ldots,-z_r.
\]

The form (5) on two such elements is $\sum_i z_iw_i$. Thus the dual coordinate weights $\varepsilon_i$ have squared length one, and the roots $\pm\varepsilon_i\pm\varepsilon_j$ have squared length two.

The Lie embedding in (2) is

\[
\iota:\mathfrak{so}(6n,\mathbb C)
\longrightarrow\mathfrak{so}(48n,\mathbb C),
\qquad X\longmapsto I_8\otimes X.
\]

It preserves the Lie bracket with no scalar factor. Applying (5) on both sides,

\[
\begin{aligned}
(\iota X,\iota Y)_{\mathrm{bas},\,48n}
&=\frac12\operatorname{Tr}_{\mathbb C^8\otimes\mathbb C^{6n}}
       (I_8\otimes XY)\\
&=8\,\frac12\operatorname{Tr}_{\mathbb C^{6n}}(XY)\\
&=8(X,Y)_{\mathrm{bas},\,6n}.
\end{aligned}
\tag{6}
\]

The seed current algebra has level one, so its central term is its ambient basic form. Restricting this central term by (6) gives level exactly eight on $\mathfrak{so}(6n)$:

\[
\boxed{(V^A)_1\text{ is }D_{3n}\text{ at affine level }8.}
\tag{7}
\]

Equivalently, in the decomposition $H=\bigoplus_{u\in\mathbb F_2^3}U$, the fixed algebra is diagonal across eight mutually commuting level-one orthogonal current algebras. Their central terms add to eight. This agrees with the trace calculation and uses the same long-root normalization.

## Exclusion of twisted weight one

The frozen [first gate](../work/extraspecial-eight-first-gate.md), equations (6)–(7), gives the actual conformal minima of the canonical nontrivial twisted modules:

\[
\rho(v)=
\begin{cases}
\dfrac{3n}{4},&q(v)=1,\\[4pt]
\dfrac{3n}{2},&q(v)=0,\ v\ne0.
\end{cases}
\tag{8}
\]

At positive even $n$, one has $n\ge2$, so these bounds are respectively at least $3/2$ and $3$. Every oscillator excitation has nonnegative energy. Therefore

\[
\boxed{M_v[1]=0\qquad(v\ne0).}
\tag{9}
\]

Any selected eigenspace or constituent inside these same twisted modules inherits this absence of weight one; selecting a sector does not alter its conformal grading.

Equations (3), (7), and (9) settle the requested physical current gate. They concern the existing fixed VOA and its actual twisted modules and do not supply a full extension construction.

## Whole-file review

Independently read the complete saved [clifford-extraspecial-eight-current-trace-gate-2026-10-06.md](clifford-extraspecial-eight-current-trace-gate-2026-10-06.md), including its final two TeX corrections. **Verdict: PASS; no mathematical correction required.**

The assigned real-commutant, current-space, affine-level, and no-weight-one sections agree with the independent calculation above. In particular, the vector-representation trace gives the basic orthogonal form with coefficient $1/2$, and its restriction multiplies it by exactly eight. The displayed dimension $3n(6n-1)$ is correct. The statement about the currents of a future full quotient orbifold is explicitly conditional on assembling it from the invariant untwisted space and subspaces of the stated twisted modules; it does not assert existence of that extension.

The later anticommuting-pair argument also passes independently. In its paired complex representation, an element $h$ anticommuting with $g$ exchanges the two equal eigenspaces of $g$. The basis consisting of $u_i$ and $hu_i$ gives the stated block matrix for either sign of $h^2$. Multiplying the entire basis by a scalar corrects its determinant without changing those matrices, so the chart can indeed be chosen special unitary.

Writing $\pi$ for the coordinate swap, the actual Cartan-current intertwining relation sends physical charge $p$ to $\pi p$. In old lattice labels the map is

\[
x\longmapsto \pi x+a-\pi a.
\]

For each of the two canonical shifts, $a-\pi a$ lies in $D_{24n}^+$: its coordinates are half-integral, and subtracting the all-positive half-vector leaves an integer vector with even coordinate sum. Thus the permutation acts on the actual shifted momentum set. Fixedness would require an old-coordinate difference $+1/2$ in the quarter-angle case or $-1/2$ in the half-angle case, impossible for either seed lattice coset.

Therefore each finite-dimensional conformal-weight space has zero trace for this insertion, independently of its scalar normalization. Projection by the self-twisting operator preserves the charge decomposition, so the same vanishing holds there. The note correctly excludes a claim of vanishing after projection onto eigenspaces of the insertion itself. Nondegeneracy of the alternating form gives $63\cdot32=2016$ ordered pairs, covering all four choices of the two square signs. No further trace comparison or extension assertion is needed for this review.
