# A partial sign model without fusion

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note gives an exact limitation of the [partial sign relations](framed-sign.md#absolute-partial-relation). The example retains actual individual code-VOA modules, their exact multiplicities and outside cosets, integral conformal weights, and complete Ising modular covariance. Their sum has character $j+15$ and weight-one dimension $759$. It therefore cannot be made into a holomorphic VOA extension. The missing condition is simultaneous compatibility with fusion.

## Code and outside kernel

Let $G$ be the extended binary Golay code and use the doubled code from the [actual odd-sector construction](code-triangle-sector-counterexample.md):

\[
D=d(G)+\langle a\rangle\subset\mathbb F_2^{48},
\qquad a=(10)^{24},\qquad C=D^\perp.
\tag{1}
\]

Here $d$ repeats each coordinate. The code $D$ has dimension $13$, contains the all-one word, and is triply even. Its weight distribution is

\[
(N_0,N_{16},N_{24},N_{32},N_{48})
=(1,759,6672,759,1).
\tag{2}
\]

Indeed, $G$ has distribution $(1,759,2576,759,1)$ at weights $0,8,12,16,24$, and the $4096$ words in $a+d(G)$ all have weight $24$. The companion check verifies these code facts from an explicit generator, rather than assuming a classification of framed VOAs.

For $\beta\in D$, let

\[
H_\beta=\{\delta\in D:\operatorname{supp}\delta\subseteq\beta^c\},
\qquad w=|\beta|,
\qquad u_\beta=\operatorname{rank}(D|_\beta).
\]

Then $\dim H_\beta=13-u_\beta$. The outside kernels and exact module multiplicities are as follows.

| $w$ | $\dim H_\beta$ | Outside-kernel weight distribution | $u_\beta$ | $2^{w/2-u_\beta}$ |
| --- | --- | --- | --- | --- |
| $0$ | $13$ | Distribution (2) | $0$ | $1$ |
| $16$ | $5$ | $1+30t^{16}+t^{32}$ | $8$ | $1$ |
| $24$ | $1$ | $1+t^{24}$ | $12$ | $1$ |
| $32$ | $1$ | $1+t^{16}$ | $12$ | $16$ |
| $48$ | $0$ | $1$ | $13$ | $2048$ |

For weight $16$, write $\beta=d(O)$ with $O$ an octad. No alternating word is disjoint from $\beta$, so $H_\beta$ is the double of the Golay subcode supported on $O^c$. The restriction of $G$ to $O$ has dimension seven: its orthogonal complement consists of the Golay words supported on $O$, namely $0,O$. Thus the subcode on $O^c$ has dimension five. Its nonzero weights can only be eight and sixteen, since a disjoint dodecad would sum with $O$ to a forbidden weight-$20$ Golay word. This gives the displayed distribution. For weight $24$, a disjoint weight-$16$ word would produce a forbidden weight-$40$ word of $D$, so the only nonzero word in $H_\beta$ is $\mathbf1+\beta$. The weight-$32$ case follows from the minimum weight $16$ of $D$.

## Individually valid sector choice

Define a sign on disjoint pairs by

\[
\epsilon(\beta,\delta)=
\begin{cases}
-1,&|\beta|=|\delta|=24,
\\
+1,&\text{otherwise}.
\end{cases}
\tag{3}
\]

The negative case necessarily has $\delta=\mathbf1+\beta$. For a fixed $\beta$, this is a linear character of $H_\beta$: it is trivial unless $w=24$, when $H_\beta$ is one-dimensional and the character is nontrivial. The sign is symmetric. Moreover,

\[
\epsilon(\beta,\mathbf1+\beta)=(-1)^{|\beta|/8}.
\tag{4}
\]

Consequently (3) satisfies every partial relation in [the sign note](framed-sign.md#absolute-partial-relation), including additivity whenever the relevant codewords are disjoint.

Each row of the preceding table also determines an individually valid outside coset. Choose $H_\beta^\perp$ for $w=0,16,32$; choose the odd-weight coset of $\operatorname{Even}_{24}$ for $w=24$; and use the sole empty outside word for $w=48$. At $w=0$ this is the vacuum module $V_C$ itself. Their Fourier signs are exactly (3).

These are characters of actual irreducible $V_C$-modules, not arbitrary Ising polynomials. To see this without making a simultaneous extension assumption, start with any actual realization of the codes (1), whose existence is already established in the [realization discussion](frame-rigidity.md#an-actual-frame-where-all-code-voa-moves-stop). For each support separately, fuse its actual module with an ordinary code-coset module to shift its outside coset to the specified one. Such shifts realize every outside coset and preserve the exact multiplicity. The [pointed module theorem](framed-sign.md#complete-relative-family) makes every resulting module a self-dual simple current. Equation (4) ensures integral conformal weights. This construction chooses modules one support at a time and imposes no compatibility on their products.

## Exact character

Let $a,b,c$ denote the normalized Ising characters, and put

\[
x=a+b,\qquad y=a-b,\qquad z=\sqrt2c.
\]

Write $W_{\mathrm{form}}$ for the direct sum of the selected actual modules, regarded only as a $V_C$-module, and $Z_{\mathrm{form}}$ for its normalized character. The [exact Fourier normalization](framed-parity.md#fourier-expansion-of-an-actual-sector) gives

\[
2^{13}Z_{\mathrm{form}}
=\sum_{\substack{\beta,\delta\in D\\\beta\cap\delta=\varnothing}}
\epsilon(\beta,\delta)
x^{48-|\beta|-|\delta|}y^{|\delta|}z^{|\beta|}.
\tag{5}
\]

Set $X=x^8$, $Y=y^8$, and $Z=z^8$. Counting the pairs using the outside-kernel table gives the homogeneous polynomial

\[
\begin{aligned}
F(X,Y,Z)={}&X^6+Y^6+Z^6
+759\sum_{\mathrm{sym}}X^4Y^2
+22770X^2Y^2Z^2
\\
&+6672(X^3Y^3+X^3Z^3-Y^3Z^3),
\end{aligned}
\tag{6}
\]

where the symmetric sum has all six ordered monomials. Thus $2^{13}Z_{\mathrm{form}}=F(X,Y,Z)$. The elementary polynomial identity

\[
F(Y+Z,Y,Z)
=8192(Y^2+YZ+Z^2)^3
+480(Y+Z)^2Y^2Z^2
\tag{7}
\]

together with $X=Y+Z$, $XYZ=16$, and $j=(Y^2+YZ+Z^2)^3$ yields

\[
\boxed{Z_{\mathrm{form}}=j+15.}
\tag{8}
\]

There is no cancellation needed to obtain positive integral Ising multiplicities: those were supplied by the actual individual modules. The unique vacuum is in $V_C$. There is no weight-one vector in $V_C$, since the $48$ coordinate columns of $D$ are distinct, so $C$ has no weight-two word. Each weight-$16$ support contributes its unique ground vector at weight one. All other nonzero supports have lowest weight at least two. Hence the direct count agrees with (8):

\[
\boxed{\dim (W_{\mathrm{form}})_1=759.}
\tag{9}
\]

The model also has complete Ising modular covariance. In the complete version of (5), with separate variables at every coordinate, the Ising $S$-transformation fixes each $x_i$ and swaps $y_i,z_i$; symmetry of (3) preserves the sum. The $T$-transformation uses the complement change $\delta\mapsto\mathbf1+\beta+\delta$, and (4) supplies its required sign. Equivalently, integral weights give the trivial total $T$-multiplier. Thus replacing scalar modular invariance by these complete branching constraints does not remove this example.

## Missing compatibility

The selected module characters cannot admit a fusion-compatible choice of module labels. If they did, their labels, one for every support in $D$, would form a $13$-dimensional maximal singular subspace in the actual $26$-dimensional pointed module space. The actual extension theorem would then produce a strongly rational holomorphic framed VOA of central charge $24$ with weight-one dimension $759$. This contradicts the established charge-$24$ divisor $12$.

The conclusion applies to every possible choice among inequivalent modules having these same outside-coset characters. It does not assert that the individual modules fail to exist. It identifies precisely the condition omitted from the direct sum: the chosen modules do not simultaneously satisfy $M_\beta\boxtimes M_\delta\cong M_{\beta+\delta}$. The argument does not yet exhibit a smallest set of failed fusion relations.

Accordingly, symmetry, conditional linearity, complement grading, exact sector multiplicity, valid outside cosets, and complete Ising modular covariance together do not prove framed divisibility. A global sign formula must retain actual fusion compatibility, rather than treating these necessary constraints as a sufficient realization theorem. This formal object is not a counterexample to Lin--Pei or to any actual framed-VOA theorem.

## Verification

The companion [exact check](code_partial_sign_barrier_check.py) verifies the Golay and doubled-code data, every octad's outside-kernel distribution, the multiplicity table, distinct coordinate columns, the signed polynomial, and the polynomial identity (7). The author and an independent reader ran all three checks successfully. The independent reader also checked the complete saved proof, including the existence of every individual module, complete modular covariance, the character identity, and the impossibility of any fusion-compatible choice within the character fibers. Its full review passed. These are finite exact calculations for the specified example, not samples used to infer an unrestricted theorem.
