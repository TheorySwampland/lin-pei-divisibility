# Collision residue pushforward

Status: an explicit finite pushforward in the moving-origin variable, together with its perfect residue dual and exact relative class. A cross-ratio identity makes multiplication by two null-homotopic on every ordinary semilinear four-point Tate complex after the indicated collision divisors are inverted. This is a precise limitation of the localized linear construction, not a proof that every modulus-four argument is impossible. Written 2026-10-22.

## Input

Use the accepted [collision and moving-origin construction](tate-ope-differential.md), without changing its integral DVR models or formal OPE convention. For $r=3,4$, its coefficient rings are

\[
S_3=R[x,y,(xy(x-y))^{-1}],\qquad
S_4=R[x,y,(xy(x+y)(x-y))^{-1}].
\]

Write $G_r$ for the semilinear action on the collision module $\mathscr M_r$, and $\sigma_r$ for its coefficient action. On the moving-origin variable $\sigma_r(t)=t+x$, with orbit

\[
(t_i)_{i=0}^{r-1}
=
\begin{cases}
(t,t+x,t+y),&r=3,\\
(t,t+x,t+x+y,t+y),&r=4.
\end{cases}
\]

Put $t_i=t+a_i$. All pairwise differences $a_i-a_j$ are units. The accepted trace-one elements are

\[
u_3=\frac{t^2}{xy},\qquad
u_4=-\frac{t^3}{xy(x+y)},\qquad N_r u_r=1.
\tag{1}
\]

For invariant $m\in\mathscr M_r$, the relative class $[u_rm]$ in

\[
\mathscr Q_r=\mathscr M_r[t]/\mathscr M_r
\]

is a norm cycle. Its Tate connecting homomorphism is the original class $[m]$. The same output-weight completion as in the accepted construction is understood.

## Compactification and finite representation

Compactify the moving-origin line to $\mathbb P^1_{S_r}$ and define

\[
F_r(t)=\prod_{i=0}^{r-1}(t+a_i),\qquad
D_r=(F_r=0),\qquad
B_r=S_r[t]/(F_r).
\tag{2}
\]

The divisor $D_r$ is a disjoint union of $r$ sections, since its root differences are units. It is invariant because $\sigma_r$ cyclically permutes the factors of $F_r$. The affine action extends to the projective line and fixes infinity. Chinese remainders give

\[
B_r\simeq\bigoplus_{i=0}^{r-1}S_r.
\tag{3}
\]

The short exact sequence
$0\to\mathcal O(-D_r)\to\mathcal O\to\mathcal O_{D_r}\to0$
and the cohomology of the projective line give

\[
J_r:=H^1(\mathbb P^1_{S_r},\mathcal O(-D_r))
\simeq B_r/S_r\mathbf1.
\tag{4}
\]

This is finite free of rank $r-1$. The relevant projective-space cohomology formula is [Stacks Project, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS); it holds over an arbitrary base ring, so no field or semisimplicity assumption is used here.

Evaluation along $D_r$ defines the equivariant map

\[
\operatorname{ev}_{D_r}:
\mathscr Q_r\longrightarrow
\mathscr M_r\otimes_{S_r}J_r,
\qquad
[f(t)]\longmapsto[f|_{D_r}].
\tag{5}
\]

It is well-defined modulo the constant submodule. Thus the auxiliary line has been replaced by a rank-two or rank-three module over the collision base. The action on $J_r$ is the quotient of the actual semilinear cyclic permutation action on (3), not a semisimple decomposition over a field.

This pushforward preserves the Tate obstruction exactly. Indeed,

\[
0\longrightarrow\mathscr M_r
\longrightarrow\mathscr M_r\otimes B_r
\longrightarrow\mathscr M_r\otimes J_r
\longrightarrow0
\tag{6}
\]

is exact because its scalar sequence splits as $S_r$-modules. The middle term is induced for $C_r$: its summands correspond to a free transitive orbit of sections, and the state action can be removed from successive summands by $G_r^{-i}$. Its Tate cohomology is therefore zero. The analogous middle term $\mathscr M_r[t]$ is Tate-acyclic by the accepted trace-one argument. Naturality of connecting homomorphisms now gives

\[
\widehat H^i(C_r,\mathscr Q_r)
\xrightarrow[\operatorname{ev}_{D_r}]{\ \simeq\ }
\widehat H^i(C_r,\mathscr M_r\otimes J_r)
\xrightarrow{\ \simeq\ }
\widehat H^{i+1}(C_r,\mathscr M_r).
\tag{7}
\]

In particular, the image of $[u_rm]$ still has connecting class $[m]$. Compactification has not silently set the origin to zero or discarded the relative obstruction.

## Residue dual and explicit coordinate

The residue dual of $J_r$ is

\[
L_r=H^0(\mathbb P^1_{S_r},\omega(D_r))
\simeq
\ker\!\left(B_r\xrightarrow{\ \sum\ }S_r\right).
\tag{8}
\]

The map to $B_r$ records residues at the $r$ sections. Their sum is zero. This also follows directly from partial fractions; the usual identification $\omega_{\mathbb P^1/S_r}=\mathcal O(-2)$ and its cohomology are recorded in [Stacks Project, Section 50.11](https://stacks.math.columbia.edu/tag/0FMG).

An integral basis is

\[
\eta_i=\frac{dt}{t+a_i}-\frac{dt}{t},
\qquad 1\leq i\leq r-1.
\tag{9}
\]

With $\eta_0=\eta_r=0$, its exact cyclic transformation is

\[
\sigma_r(\eta_i)=\eta_{i+1}-\eta_1.
\tag{10}
\]

For a polynomial $f$ representing a class in $J_r$, the perfect pairing is

\[
\langle[f],\eta_i\rangle
=f(-a_i)-f(0).
\tag{11}
\]

Constants cancel, so this pairing is well-defined. In the residue description it is simply $\sum_i f(-a_i)\rho_i$ with $\sum_i\rho_i=0$. Its perfectness is visible without dividing by $r$: differences of the coordinate vectors in $S_r^r$ form a basis of the augmentation kernel, dual to the quotient by the diagonal constants.

Applying (11) to the actual primitives (1), the finite coordinate vectors are

\[
\operatorname{ev}_{D_3}[u_3]
\longleftrightarrow
\left(\frac{x}{y},\frac{y}{x}\right)
\tag{12}
\]

and

\[
\operatorname{ev}_{D_4}[u_4]
\longleftrightarrow
\left(
\frac{x^2}{y(x+y)},
\frac{(x+y)^2}{xy},
\frac{y^2}{x(x+y)}
\right).
\tag{13}
\]

For $[u_rm]$, multiply every entry by $m$. Equations (10)–(13) retain the complete integral cyclic representation and require no distinguished equivariant evaluation section.

Every $\eta_i$ has scaling degree zero when $x,y,t$ have degree one. Evaluation (5) and the vector residue pairing therefore preserve total Euler weight, with the dual action in (10) included. In particular the divided Euler moments from the collision construction pass to this finite representation.

This is finite pushforward in the moving-origin direction. It is not yet an identification with $V_h$ or an endomorphism of rank $\dim V_h$. The vector (12) or (13) still carries the collision state $m$ and the shape-dependent coefficients. A scalar residue selection must be compatible with the action (10); selecting one coordinate alone does not supply that compatibility.

## Cross-ratio trace two

The order-four coefficient ring has an additional exact identity. Put

\[
q=\frac{x^2}{x^2-y^2}\in S_4.
\tag{14}
\]

For $\sigma_4(x)=y$ and $\sigma_4(y)=-x$,

\[
\sigma_4q=1-q,\qquad
\sigma_4^2q=q,\qquad
N_4q=2.
\tag{15}
\]

The denominator in (14) is already inverted in $S_4$. Thus this identity is available before adjoining the moving origin.

It holds for an arbitrary configuration of four distinct points, not only the parallelogram. If $g$ rotates $(a_0,a_1,a_2,a_3)$, set

\[
q=
\frac{(a_0-a_1)(a_2-a_3)}
     {(a_0-a_2)(a_1-a_3)}.
\tag{16}
\]

The elementary Plücker identity gives $q+gq=1$, and $g^2q=q$. Hence $N_4q=2$ throughout the full pairwise-diagonal localization. Merely replacing the parallelogram by a generic four-point configuration cannot remove this trace-two element.

For any semilinear $S_4[C_4]$-module $M$ and invariant $m$,

\[
N_4(qm)=2m.
\tag{17}
\]

The conclusion extends to every Tate degree and is stronger than an observation about vacuum scalar projection.

## Chain homotopy and pushforward limitation

Write $G$ for the generator acting on $M$, $N=1+G+G^2+G^3$, $q_i=\sigma_4^i(q)$, and let $M_f$ denote scalar multiplication by $f$. Define

\[
P_i=\sum_{j=0}^{i-1}G^j,\qquad P_0=0,\qquad
H=\sum_{i=0}^{3}M_{q_i}P_i.
\tag{18}
\]

Semilinearity and (15) give the two exact operator identities

\[
NM_q+H(1-G)=2\,\operatorname{Id},
\qquad
(1-G)H+M_qN=2\,\operatorname{Id}.
\tag{19}
\]

For the first, use $P_i(1-G)=1-G^i$ and
$NM_q=\sum_iM_{q_i}G^i$.
For the second, use $GP_i=P_{i+1}-1$ and $P_4=N$. Thus (18)–(19) are a chain homotopy between multiplication by two and zero on the entire two-periodic Tate complex.

The construction is natural for every $S_4$-linear equivariant map. It therefore commutes with evaluation on the orbit divisor, residue maps, and equivariant internal differentials. Since $q$ has degree zero, it also commutes with the total and divided Euler operators. Consequently the corresponding homotopy persists in an equivariant residue complex or finite derived pushforward over the moving-origin line.

In particular,

\[
2\,\widehat H^i(C_4,\mathscr M_4)=
2\,\widehat H^i(C_4,\mathscr Q_4)=
2\,\widehat H^i(C_4,\mathscr M_4\otimes J_4)=0
\tag{20}
\]

for every $i$. This strengthens the earlier vacuum-scalar calculation: the entire localized ordinary Tate theory has exponent at most two.

The scalar relative generators make the distinction between the two primes explicit. The class corresponding to $1$ has exact order three for $r=3$. To see it is nonzero, reduce to characteristic three and evaluate at $x=1,y=-1$; all denominators remain units and this point is fixed by $\sigma_3$, so a norm cannot evaluate to $1$. Its order divides three because $N_3(1)=3$. For $r=4$, (17) makes $2$ a norm; projection to the vacuum and reduction modulo two show that $1$ is not a norm, as in the [collision norm calculation](cyclic-collision-complex.md#vacuum-norm-at-order-four). Thus the corresponding scalar relative class has exact order two. The finite pushforward (7) preserves these orders.

## Scope and next mechanism

Equations (5)–(13) provide the requested concrete residue pushforward and exact integral $C_3/C_4$ representation. Equations (18)–(20) show why an ordinary additive pushforward inside the same four-point localization cannot carry an arbitrary order-four generator: multiplication by two is already null-homotopic before that pushforward.

This statement has two important limits. A two-torsion target could still detect the value $2\pmod4$ after a separate parity theorem and a correct trace comparison. A quadratic refinement can also contain information not represented by an additive homomorphism of the complexes studied here. Neither mechanism is ruled out by (20).

The trace-two homotopy has poles on the opposite-point collision divisors in (16). Thus a linear construction seeking an order-four relative class must retain the relevant collision-boundary principal parts, or use a coefficient theory to which this homotopy does not extend. Compactifying only the moving-origin line leaves the homotopy intact. The remaining task is to connect such boundary or refined data to the actual OPE class and a finite Euler trace equal to $h\dim V_h$; no such comparison is asserted here.
