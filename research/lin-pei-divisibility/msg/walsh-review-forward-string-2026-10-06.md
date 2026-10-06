# Forward String section review

**Verdict: PASS for the current corrected note.** Lacia independently audited [the forward construction](clifford-forward-string-section-2026-10-06.md), the [parity construction](clifford-parity-deequivariantization-2026-10-06.md), and the [module-convention repair](pfaffian-reverse-braiding-repair-2026-10-06.md). Equations (4)–(12) are correct. The current choice of $\mathcal E^-$ and its explicit pointed model also establish compatibility with the actual free functor; the earlier argument from metric-group isometry alone did not establish that additional compatibility. No frozen file was changed.

## Tensor convention and provenance

The convention matters even though all quadratic values are signs. EGNO distinguishes the two left actions associated to a right action in equations (8.23) and (8.24). Proposition 8.8.10, with the convention specified immediately before it, supplies a central lift of the free functor using the second choice, $r\circ c_{M,A}^{-1}$. Its forgetful composite is the free functor as a tensor functor. These are printed pages 212–213 of [EGNO, Tensor Categories](https://math.mit.edu/~etingof/egnobookfinal.pdf).

The current note explicitly uses this choice relative to the original VOA braiding. In the notation of the repair, it is $\mathcal E^-$. If instead one uses $r\circ c_{A,M}$, the corresponding central source must be reversed. An isometry of quadratic forms cannot detect this difference, since it preserves twists but does not prescribe the free functor's tensorator.

Here is a finite check that fixes the relevant central-half-braiding convention and establishes the required compatibility directly. In the note's $J\oplus S$ coordinates, write a simple as $z=(\lambda,\beta,e)$ and choose the strict pointed model

\[
c(z,w)=(-1)^{\lambda(\gamma)+ed},
\qquad w=(\mu,\gamma,d).
\]

Its diagonal is the required quadratic form. The reference subgroup $S$ has its usual super sign, and $J$ has trivial restricted braiding. The regular algebra on $J$ has multiplication one. Under the left-action convention $r\circ c_{M,A}^{-1}$, sliding an algebra label $j\in J$ past the second free factor contributes $c(w,j)^{-1}=1$. Thus the free functor, in the reference quotient gauge, is exactly the tensor quotient

\[
F(\lambda,\beta,e)=(\beta,e)
\]

with trivial tensorator. Its outgoing central half-braiding against $(\gamma,d)$ is

\[
h_z(\gamma,d)=(-1)^{\lambda(\gamma)+ed}.
\tag{R1}
\]

This is a character, so it obeys the half-braiding hexagon. It is multiplicative in $z$, and the induced center braiding is the displayed source braiding. Therefore (R1) defines a braided central lift whose forgetful composite is $F$ on objects, arrows, and tensorators, throughout the whole source category.

For contrast, with $r\circ c_{A,M}$ the same skeletal calculation gives the free tensorator $(-1)^{\lambda(\gamma)}$. Its commutator is $(-1)^{\lambda(\gamma)+\mu(\beta)}$, which is generally nontrivial despite being trivial on $S\times S$. This is a concrete reason why normalization on $S$ alone cannot prove global forgetful compatibility. The corrected convention removes this issue.

## Reference gauge and central fermion

The strict pointed model can be normalized to the actual multiplication on $L_0$. A braided equivalence carrying $L_0$ to pure flux carries its actual associative **commutative** multiplication to a symmetric two-cocycle. Such a cocycle is a coboundary for a finite abelian group with complex scalar coefficients. Rescaling the simple-object identifications removes it. The corresponding normalizations on $J$ and $S$ can be made simultaneously because their intersection is the unit. Associativity alone, without commutativity or an equivalent braiding check, would not justify this normalization.

More intrinsically, use the actual tensor equivalence $F|_S$ to set the reference coordinates. The descended external fermion's central structure pulls back to its original braiding with $S$. It is trivial on $L_0$ and equals $(-1)^e$ on parity $e$. Thus $\eta(\gamma,e)=(-1)^e$ is justified by the specified functor, rather than by identifying the object $f$ alone. Equation (R1) gives the same check directly.

The centralizer condition in the reference center is $\xi=e$: its monodromy with $(0,1;0,1)$ is $(-1)^{\xi+e}$. Its twist is therefore $(-1)^{\lambda(\beta)+e}$. Returning from $J\oplus S$ coordinates to $(k_\lambda+\ell_\beta)\boxtimes f^d$ gives $e=d+\lambda(t)$, proving equation (4) including its central character. Hence the current canonical construction realizes the desired relative-center equivalence with its actual forgetful tensor functor.

## Section transport

A coherent section has $\sigma_\beta=(\beta,a(\beta))$ with $a$ linear. Its normalized multiplication coefficients form a two-cocycle $b$, whose commutator is an alternating bilinear form $A$. The proposed extension $T_\sigma$ is a tensor equivalence because its object map is a group automorphism and its tensorator is the two-cocycle $b$ inflated from $D$.

Since $b(0,\gamma)=b(\gamma,0)=1$, transporting the central fermion introduces no tensorator commutator at its own degree zero. Its half-braiding becomes exactly $(-1)^{a(\gamma)+e}$, proving (6). In the new coordinates the centralizer condition is

\[
\xi=a(\beta)+e.
\]

The labels $(\beta,0;0,a(\beta))$ satisfy this condition, form a subgroup, and have both trivial twist and trivial mutual braiding. Thus they give the claimed bosonic flux subgroup with its ordinary coherent multiplication.

For its element of degree $\beta$, apply its character to $T_\sigma^{-1}(\gamma,e)=(\gamma,e+a(\gamma))$ and include the tensorator commutator. The result is

\[
(-1)^{A(\beta,\gamma)+a(\beta)a(\gamma)+a(\beta)e},
\]

proving (8). The possible inverse convention for the tensorator commutator makes no difference here, since the commutator takes values in $\{\pm1\}$.

## Actual row and normalization

Set $B=A+a\otimes a$. Inverting (4) gives the actual object

\[
\bigl(k_{B(\beta,-)}+\ell_\beta\bigr)\boxtimes f^{\epsilon(\beta)},
\qquad
\epsilon(\beta)=a(\beta)+B(\beta,t).
\]

This proves (9) and makes the external parity discarded by projection explicit. The form $B$ is symmetric bilinear, so it defines an actual fusion section relative to $L_0$. Its projected twist is

\[
B(\beta,t+\beta)
=A(t,\beta)+(1+a(t))a(\beta)
=\epsilon(\beta),
\]

which is linear and vanishes at $t$.

For an explicit global correction, choose $\alpha\in D^*$ with $\alpha(t)=1$ and put

\[
A_0(x,y)=\alpha(x)\epsilon(y)+\epsilon(x)\alpha(y).
\]

It is alternating, and $A_0(t,y)=\epsilon(y)$. Choosing a two-cocycle with this commutator changes the coherent multiplication globally and kills the entire twist defect. This proves the existence assertion without any pointwise normalization or cancellation of Euler values.

Conversely, the diagonal of a symmetric bilinear form $B$ is linear. Taking $a(\beta)=B(\beta,\beta)$ makes $A=B+a\otimes a$ alternating and uniquely recovers the pair of forms. The singularity condition $B(\beta,t+\beta)=0$ is exactly (12). Uniqueness here concerns $(a,A)$, or the two-cocycle class, not a particular cocycle representative.

## Consequence and limit

Because the corrected central functor satisfies $U\Phi\cong F$ monoidally, transporting the bosonic flux multiplication through its inverse really does condense back to the specified coherent section in $\mathcal E$. Before normalization this statement concerns the section in $\mathcal C\boxtimes\mathrm{sVec}$, including the factor $f^{\epsilon(\beta)}$. After changing the products by the global torsion correction, $\epsilon=0$, and the resulting actual singular section in $\mathcal C$ condenses to that **normalized** coherent section. It need not preserve the original unnormalized multiplication class.

This settles the finite categorical provenance and the global row construction in the corrected note. It does not identify the resulting rows with a spectral Euler phase, establish the CAR comparison afresh, or remove the separate cubical/rotation normalization requirement. No numerical test is required for these exact finite calculations.
