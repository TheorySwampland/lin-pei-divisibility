# Actual odd triangle sector

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note tests the termwise arithmetic suggested by the [triangle character difference](code-triangle-character-difference.md). It constructs actual holomorphic framed extensions for which one critical support-sector difference is exactly one, for every positive charge parameter. This is not a counterexample to the full character difference or to Lin–Pei divisibility: the other sectors must be retained.

## Result

For every integer $n\ge1$, there are actual strongly rational holomorphic framed VOAs $V,V'$ of central charge $24n$, with the same structure codes, a generating triangle transvection relating their extension labels, and a support word $\beta$ such that

\[
|\beta|=16n,\qquad
\operatorname{rank}(D|_\beta)=8n,\qquad
\boxed{\dim(V^\beta)_n-\dim((V')^\beta)_n=1.}
\tag{1}
\]

Thus the exact multiplicity-one sectors surviving the triangle reduction need not be even individually. Any uniform congruence for the entire relative character family must use cancellation between distinct support sectors, or other collective information.

## Prescribing one actual sector

Use the actual pointed module coordinates from [the complete relative family](framed-sign.md#complete-relative-family):

\[
A=L\oplus S,\qquad
q(\lambda_\alpha+\psi_\gamma)
=\langle\mathbf1+\alpha,\gamma\rangle,
\qquad L=\{\lambda_\alpha:\alpha\in D\}.
\]

Every singular module label with nonzero support $\alpha$ belongs to an actual holomorphic extension transverse to $S$. Here is a direct proof that retains the chosen code algebra.

Write that label as $\lambda_\alpha+\psi_\gamma$. Singularity says

\[
\langle\alpha,\gamma\rangle
=\langle\mathbf1,\gamma\rangle.
\tag{2}
\]

If the right side is one, the orthogonal transvection in the nonsingular vector $\psi_\gamma$ maps $\lambda_\alpha$ to the prescribed label. If both sides are zero, choose a coset $\eta\in D^*$ with

\[
\langle\mathbf1,\eta\rangle
=\langle\alpha,\eta\rangle=1.
\]

Such an $\eta$ exists: the two nonzero functionals agree when $\alpha=\mathbf1$, and are independent otherwise. The vectors $\psi_\eta$ and $\psi_{\eta+\gamma}$ are nonsingular. Their commuting transvections together send $\lambda_\alpha$ to $\lambda_\alpha+\psi_\gamma$. The zero shift can simply be omitted.

Each transvection fixes $S$ pointwise and preserves the support projection. It therefore takes $L$ to a maximal singular space still transverse to $S$. The reviewed extension theorem realizes its module sum as an actual strongly rational holomorphic framed VOA with the same codes $(C,D)$. This uses actual module labels; it asserts no lift of a quadratic-space isometry to a VOA automorphism.

## Doubled Golay code

Let $G$ be the extended binary Golay code, of length $24$, dimension $12$, and minimum weight eight. It is doubly even and self-dual. For a length-$24$ word $x$, let $d(x)$ repeat each coordinate twice, and let $a=(10)^{24}$. Put

\[
D=d(G)+\langle a\rangle\subset\mathbb F_2^{48},
\qquad C=D^\perp.
\tag{3}
\]

The code $D$ is triply even, contains the all-one word, and has dimension $13$. These facts give actual holomorphic framed realizations by the [source-checked realization theorem](frame-rigidity.md#an-actual-frame-where-all-code-voa-moves-stop). They also follow directly in the finite code: doubled words have weights twice the Golay weights, and every word in $a+d(G)$ has weight $24$.

Choose an octad $O\in G$, and set $\beta_0=d(O)$. Then $|\beta_0|=16$. The only Golay words supported on $O$ are $0,O$, by minimum weight eight. Self-duality therefore implies that the restriction of $G$ to $O$ is the full even-weight code of length eight. Its rank is seven. Adding the alternating row $a|_{\beta_0}$ gives

\[
\operatorname{rank}(D|_{\beta_0})=8.
\tag{4}
\]

In particular, this restriction is a doubly even self-dual length-$16$ code. The exact module-character formula supplies an actual irreducible $V_C$-module $M$ with support $\beta_0$ and outside-label coset

\[
R=\operatorname{proj}_{\beta_0^c}C,
\]

the coset containing zero. Its multiplicity is $2^{16/2-8}=1$. The Ising support ground weight is $16/16=1$, and the outside zero word contributes one ground vector. Hence

\[
\operatorname{wt}_{\min}(M)=1,
\qquad \dim M_1=1.
\tag{5}
\]

In the standard code-module construction, this is the module induced from the tensor product with sixteen $1/16$ labels and zero labels outside; the doubly even self-dual support subcode makes its multiplicity one. Its conformal weight is integral, so its module label is singular. The preceding prescription argument places it in an actual holomorphic extension $V_0$ with the same codes.

## Triangle shift

Let

\[
K=\{\delta\in D:\operatorname{supp}\delta\subseteq\beta_0^c\}.
\]

Equation (4) gives $\dim K=5$. It contains the word equal to one on all $32$ outside coordinates. Consequently $R=K^\perp$ on those coordinates is even.

Choose two outside coordinates $j,k$ with distinct evaluation columns on $K$. Such a pair exists because $K$ has dimension five. Equivalently,

\[
e_j+e_k\notin R.
\tag{6}
\]

Choose any $i\in\beta_0$. The three frame-coordinate columns $p_i,p_j,p_k\in D^*$ are independent. Indeed, $\beta_0$ distinguishes $p_i$ from the other two, $K$ distinguishes $p_j,p_k$, and their sum cannot be zero because each has parity one. Thus they can be included in the independent-column basis used for triangle generation.

Apply the triangle transvection in $\psi_{e_i+e_j+e_k}$ to the actual extension $V_0$. It acts on the support-$\beta_0$ sector, since the triangle meets that support once. The inside shift changes no character, and the outside coset becomes

\[
e_j+e_k+R.
\]

This coset is nonzero and even by (6), and it contains the weight-two word $e_j+e_k$. Its minimum weight is therefore exactly two. The shifted support sector has lowest conformal weight two, whereas (5) gives a unique weight-one state before the shift. This proves (1) for $n=1$.

## Every charge parameter

For arbitrary $n\ge1$, take $V=V_0^{\otimes n}$ with the tensor-product Ising frame, and take $\beta$ to be $\beta_0$ in every factor. The sector is $M^{\otimes n}$, so it has lowest weight $n$ and a one-dimensional ground space. Its support length is $16n$, its restriction rank is $8n$, and its exact multiplicity remains one.

Use the same triangle in the first factor. The resulting actual extension is $V'=V_0'\otimes V_0^{\otimes(n-1)}$. Its selected support sector has lowest weight $n+1$. This proves (1) for every $n$ without a coefficient approximation or an extrapolation from small charges.

## Verification and boundary

The companion [exact code check](code_triangle_sector_counterexample_check.py) constructs the Golay code from an explicit cyclic generator, verifies its weight distribution and self-duality, constructs (3), and checks the rank, multiplicity, outside-kernel dimension, and an explicit independent triangle. It also verifies directly that the shifted coset has minimum weight two by its parity and its weight-two representative.

The proof does not assert that the entire critical character difference is odd. In fact, both charge-$24$ factors $V_0,V_0'$ lie in the extended-doubling family already covered by the [lattice or inversion theorem](extended-doubling.md). Write their characters as $j+a,j+a'$, with $a,a'\in12\mathbb Z$. The full tensor character difference is $(a-a')(j+a)^{n-1}$, which is coefficientwise divisible by twelve. This example isolates precisely why the individual support sectors cannot replace the coupled sum in the proposed unrestricted transfer argument.

An independent reader checked the complete saved proof, including the prescribed-sector extension argument, actual module realization, independent triangle, exact outside-coset minimum, tensor construction, and distinction from the full character difference. The reader also ran all three finite code checks. The review and checks passed.
