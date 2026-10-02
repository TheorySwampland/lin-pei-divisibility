# An explicit octad fusion obstruction

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note identifies a concrete obstruction to the [partial sign model with character $j+15$](code-partial-sign-barrier.md). Twelve of its selected ground sectors would already require incompatible integral lattice pairings. The proof uses the actual pair-code enlargement and a small binary certificate; it does not use the charge-$24$ divisor or a classification of weight-one Lie algebras.

## Actual companion forced by fusion

Retain the extended Golay code $G\subset\mathbb F_2^{24}$ and

\[
D=d(G)+\langle(10)^{24}\rangle,
\qquad C=D^\perp,
\tag{1}
\]

with coordinates of $d(x)$ paired as $(2a,2a+1)$ for $0\le a<24$. The formal selection in the predecessor note chooses, for every octad $O\in G$, an actual irreducible $V_C$-module $M_{d(O)}$ having a unique weight-one ground vector $u_O$. Its Ising labels are $1/16$ on the $16$ coordinates of $d(O)$ and zero elsewhere.

Suppose that a simultaneous choice of modules with these characters were fusion compatible. The actual extension theorem would produce a holomorphic framed VOA $V$ with those selected sectors. Apply the [pair-code enlargement](extended-doubling.md#recognition-of-the-given-voa) using the ordinary coset of a pair word $(11)$ supported on one pair. Its support kernel is $d(G)$. Thus the resulting actual holomorphic extension $W$ retains the fixed subalgebra

\[
A=\bigoplus_{\beta\in d(G)}M_\beta
\tag{2}
\]

and in particular every vector $u_O$ under consideration.

The same enlargement contains the actual conformal lattice subalgebra

\[
V_{(2\mathbb Z)^{24}}.
\tag{3}
\]

Its $24$ Heisenberg currents force $W$ to be a positive-definite even unimodular lattice VOA $V_L$, with that Heisenberg space retained in the lattice identification. These are precisely the full-rank and actual-extension statements proved in [the extended-doubling theorem](extended-doubling.md). Use its standard Euclidean normalization, in which the generator $2e_a$ in each rank-one factor has norm four.

## Octad momentum

For $0\le a<24$, the conformal vector of the $a$th rank-one lattice factor in (3) is the sum of the two Ising conformal vectors in its coordinate pair. Consequently the surviving vector $u_O$ has simultaneous local conformal energies

\[
L_a(0)u_O=
\begin{cases}
\frac18u_O,&a\in O,
\\
0,&a\notin O.
\end{cases}
\tag{4}
\]

Expand $u_O$ in the Heisenberg momentum decomposition of $V_L$. Every nonzero component has some momentum $\lambda_O\in L$. The inclusion (3) gives $\lambda_{O,a}\in\frac12\mathbb Z$, and each local energy has the form

\[
\frac{\lambda_{O,a}^2}{2}+N_a,
\qquad N_a\in\mathbb Z_{\ge0}.
\]

Equation (4) therefore forces $N_a=0$ at every coordinate and

\[
\boxed{
\lambda_{O,a}=
\begin{cases}
(-1)^{x_{O,a}}/2,&a\in O,
\\
0,&a\notin O,
\end{cases}
\qquad x_{O,a}\in\mathbb F_2.}
\tag{5}
\]

In particular $\lambda_O$ has norm two. Choose any one nonzero momentum component for each of the selected octads. No assertion about the number of components, or about identifying modules from their characters, is needed.

Since all these momenta lie in the integral lattice $L$, any two octads $O,P$ obey

\[
(\lambda_O,\lambda_P)
=\frac14\sum_{a\in O\cap P}(-1)^{x_{O,a}+x_{P,a}}
\in\mathbb Z.
\]

Their intersection size is even, and this is equivalent to the binary equation

\[
\boxed{
\sum_{a\in O\cap P}(x_{O,a}+x_{P,a})
=\frac{|O\cap P|}{2}\pmod2.}
\tag{6}
\]

Thus actual fusion would impose one simultaneous system of polar-pairing constraints on the independently valid sector choices.

## Exact contradiction

The [witness data](code-octad-fusion-obstruction.json) lists twelve octads, as $24$-bit hexadecimal words in the Golay generator convention of the companion check, and $33$ unordered pairs of their indices. For every vertex $O$ in this list, the coordinatewise binary sum of its intersections with its listed neighbors is zero:

\[
\bigoplus_{P:\{O,P\}\text{ listed}}(O\cap P)=0.
\tag{7}
\]

Consequently each variable $x_{O,a}$ appears an even number of times when the $33$ instances of (6) are added. Their left-hand sides sum to zero. Of the listed pairs, seven have intersection size two and $26$ have intersection size four, so their right-hand sides sum to

\[
7+2\cdot26=59\equiv1\pmod2.
\tag{8}
\]

Equations (7)–(8) give $0=1$. This is a direct XOR certificate, with no search or elimination required to replay it.

Only the twelve displayed octad ground sectors are needed. Hence no actual holomorphic framed extension with codes (1) can simultaneously give those twelve supports the outside-vacuum characters selected by the partial sign model. In particular, no choice within its module-character fibers can make the entire $j+15$ selection fusion compatible. The certificate is small; no claim that twelve is the minimum possible number of octads is made.

This obstruction records actual information absent from disjoint-pair character signs. The required lattice pairings involve overlapping octads, and fusion permits the pair enlargement to place all their ground states in one integral lattice. The predecessor's partial sign relations check each outside coset and disjoint pair, but do not impose these simultaneous overlapping-sector constraints.

## Verification

The [companion check](code_octad_fusion_obstruction_check.py) verifies all twelve words against the explicit Golay generator, checks the distinctness and validity of every listed pair, and directly replays (7)–(8). The author and an independent reader ran both checks successfully. The reader also passed the complete saved proof and reconstructed the certificate separately without importing a saved checker: it enumerated Golay from the generating polynomial, counted each sign variable's multiplicity, and recovered the odd right-hand side $59$. Its earlier focused review independently checked the actual companion and momentum argument. All reviews passed.
