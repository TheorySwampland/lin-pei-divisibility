# Nonunitary diagonal obstruction

Status: proved, independently reviewed, and frozen. The [sole whole-proof and primary-source review](../msg/literature-nonunitary-diagonal-review-2026-10-07.md) passes all thirteen equations and the stated scope without correction. Author readback also passed.

This note closes the proposed construction from a nonunitary Virasoro minimal model and an actual ribbon-reverse partner. More generally, any actual full diagonal extension of CFT type forces both constituent strongly rational VOAs to have nonnegative simple-module conformal weights and positive canonical categorical dimensions. No assumption that the least-weight module is unique is needed. The conclusion is a restriction on this construction route, not a proof of unitarity or of the universal Lin–Pei conjecture.

Subsequent strengthening: the independently reviewed [holomorphic-extension theorem](holomorphic-extension-positivity.md) removes the diagonal and ribbon-mirror hypotheses when the ambient extension is strongly rational and holomorphic. The proof below remains useful under its original, weaker ambient hypotheses and supplies the least-weight lemma used in the strengthening.

## Hypothesis

Here strongly rational means simple, self-contragredient, of CFT type, rational, and \(C_2\)-cofinite. No positivity of nonvacuum module weights is included.

Let \(A\) and \(B\) be strongly rational VOAs, with simple modules \(A_i,B_i\) indexed by a common finite set \(I\), where \(0\) denotes the vacuum. Assume an actual ribbon-reverse equivalence matches the two full module categories and an actual conformal VOA extension has the complete diagonal decomposition

\[
V\cong\bigoplus_{i\in I}A_i\otimes B_i,
\qquad
V_m=0\ (m<0),
\qquad
\dim V_0=1.
\tag{1}
\]

The conventional dual on one factor can be absorbed into the matching labels. This does not change the \(S\)-matrix relation below. In the intended application \(V\) is strongly rational and holomorphic, but the proof only uses the stated decomposition and its CFT grading.

Write \(S_A,S_B\) for the actual character modular matrices after matching labels. The source facts needed are

\[
S_X^T=S_X,\qquad S_X^2=C,\qquad
(S_X^{-1})_{ij}=(S_X)_{i^*,j}=(S_X)_{i,j^*},
\qquad
S_B=\varepsilon S_A^{-1},\quad \varepsilon\in\{1,-1\}.
\tag{2}
\]

Dong–Lin–Ng, [*Congruence Property in Conformal Field Theory*, Theorem 3.4 and Theorem 3.10](https://arxiv.org/pdf/1201.6644), supply the modular identities and identify the character \(S\)-matrix with normalized categorical \(S\) up to sign under exactly the stated strong rationality hypotheses. For the reverse relation, Lacabanne, [*Slightly degenerate categories and \(\mathbb Z\)-modular data*, Proposition 2.6 in arXiv v3](https://arxiv.org/pdf/1807.00766v3), identifies the reverse Hopf-link matrix with the original matrix with one label dualized. The unnormalized square identity in Etingof–Gelaki–Nikshych–Ostrik, [*Tensor Categories*, Proposition 8.14.2](https://math.mit.edu/~etingof/egnobookfinal.pdf), then gives normalized reverse matrix \(S^{-1}\); the choices of square root leave precisely the sign in (2). Neither assertion requires VOA unitarity.

## Least-weight lemma

For any strongly rational VOA \(X\), let \(h_i\) be the lowest conformal weight of its simple module \(X_i\), and put

\[
h_*=\min_i h_i,\qquad
u_i=
\begin{cases}
\dim (X_i)_{h_i},&h_i=h_*,\\
0,&h_i>h_*.
\end{cases}
\tag{3}
\]

Thus \(u\) is a nonzero vector of nonnegative integers. Character modularity gives, as \(t\downarrow0\),

\[
\chi_i(it)
=e^{2\pi(c_X/24-h_*)/t}\bigl(v_i+o(1)\bigr),
\qquad v=S_Xu.
\tag{4}
\]

Every \(\chi_i(it)\) is positive, since it is a convergent graded trace with nonnegative dimensions and real rational conformal weights. Consequently \(v\ge0\) entrywise. Also \(v\ne0\), because \(S_X\) is invertible. A vanishing entry of \(v\) causes no problem: its character simply has a smaller leading exponential.

By the Verlinde diagonalization of the fusion algebra, its Frobenius–Perron dimension character is represented by a unique column \(o\):

\[
p_i:=\operatorname{FPdim}(X_i)
=\frac{(S_X)_{io}}{(S_X)_{0o}}>0.
\tag{5}
\]

Indeed the columns of \(S_X\), divided by their nonzero vacuum entries, give all distinct complex fusion-ring characters, and the positive Frobenius–Perron character is one of them. Since \(p_{i^*}=p_i\), equation (2) gives

\[
(S_X)_{i,o^*}=(S_X)_{i^*,o}
=(S_X)_{0o}p_{i^*}
=(S_X)_{io}.
\tag{6}
\]

Invertibility implies \(o=o^*\). Symmetry and \(S_X^2=C\) now give the crucial positive scalar identity

\[
0<p^Tv
=\frac{e_o^TS_X^TS_Xu}{(S_X)_{0o}}
=\frac{e_o^TCu}{(S_X)_{0o}}
=\frac{u_o}{(S_X)_{0o}}.
\tag{7}
\]

Therefore \(u_o>0\) and \((S_X)_{0o}>0\). In particular, the Frobenius–Perron label \(o\) occurs among the least-weight modules, and its entire \(S\)-column is strictly positive. This argument permits any number of least-weight modules and does not require linear independence of their scalar characters.

## Diagonal consequence

Apply the lemma to \(A\). The reverse relation and self-duality of \(o\) show that

\[
(S_B)_{io}
=\varepsilon(S_A)_{i^*,o}
=\varepsilon(S_A)_{0o}p_i.
\tag{8}
\]

Thus the same matched label \(o\) represents the Frobenius–Perron character for \(B\). Applying the lemma to \(B\) shows that \(B_o\) is also least-weight and that \((S_B)_{0o}>0\). Hence \(\varepsilon=1\).

Because both vacuum modules have lowest weight zero,

\[
h_A(o)=\min_i h_A(i)\le0,\qquad
h_B(o)=\min_i h_B(i)\le0.
\tag{9}
\]

The actual summand \(A_o\otimes B_o\) in (1) has a nonzero top space of weight \(h_A(o)+h_B(o)\). Nonnegative grading of \(V\) forces this sum to be nonnegative, so both summands in (9) are zero. If \(o\ne0\), this summand contributes a nonzero space to \(V_0\) in addition to the vacuum in \(A_0\otimes B_0\), contradicting \(\dim V_0=1\). Consequently

\[
o=0,\qquad
h_A(i)\ge0,\quad h_B(i)\ge0\quad(i\in I),
\qquad
\frac{(S_A)_{i0}}{(S_A)_{00}}
=\frac{(S_B)_{i0}}{(S_B)_{00}}
=p_i>0.
\tag{10}
\]

The ratios in (10) are the dimensions for the canonical ribbon structures. They equal Frobenius–Perron dimensions, so both canonical modular categories are pseudounitary.

This proves nonnegativity, not strict positivity of every nonvacuum weight. It also does not construct positive-definite Hermitian forms on either VOA. Neither stronger conclusion is needed for the obstruction.

## Minimal-model application

For the rational Virasoro minimal model \(M(p,q)\), with coprime \(p,q\ge2\), the Kac-table weights are

\[
h_{r,s}=
\frac{(pr-qs)^2-(p-q)^2}{4pq},
\qquad
1\le r\le q-1,\quad 1\le s\le p-1.
\tag{11}
\]

These are the simple-module weights in Huang, [*Virasoro vertex operator algebras, the (nonmeromorphic) operator product expansion and the tensor product theory*, Theorem 2.1](https://arxiv.org/html/q-alg/9505020v1). Coprimality supplies a Kac-table pair with \(pr-qs=1\), while no pair has \(pr-qs=0\). Thus

\[
h_*=\frac{1-(p-q)^2}{4pq}.
\tag{12}
\]

Every nonunitary minimal model, namely \(|p-q|>1\), has \(h_*<0\), contradicting (10). It cannot be a factor in (1) for any actual strongly rational ribbon-reverse partner. In particular, the Yang–Lee model \(M(2,5)\), with \(c=-22/5\) and \(h_*=-1/5\), cannot produce an admissible holomorphic VOA by this full diagonal route.

The same obstruction applies to a strongly rational \(W\)-algebra whenever it has a negative lowest module weight or a canonical categorical dimension differing from the corresponding Frobenius–Perron dimension. For admissible \(k\) and nilpotent \(f\) admitting an even good grading, Arakawa–van Ekeren–Moreau, [*Singularities of nilpotent Slodowy slices and collapsing levels of \(W\)-algebras*, Theorem 4.11](https://arxiv.org/pdf/2102.13462v3), identifies the minimum \(h_{\lambda^\circ}\) when \(f\in\overline{\mathbb O_k}\); for \(f\in\mathbb O_k\), it additionally proves uniqueness of the minimum. Rationality and the remaining strong rationality hypotheses must still be checked for the proposed input. The general obstruction above does not need that uniqueness assertion, and does not assert that every nonunitary \(W\)-algebra has negative minimum.

## Galois boundary

Actual semilinear conjugation of a graded VOA preserves every graded dimension. If \(\sigma\) is a field automorphism and \(V^\sigma\) is obtained by conjugating the structure constants and conformal vector, the integral \(L_0\)-eigenvalues are fixed and

\[
\dim (V^\sigma)_m=\dim V_m
\quad(m\in\mathbb Z),\qquad
\operatorname{ch}_{V^\sigma}=\operatorname{ch}_V
\quad\text{when }c_V\in\mathbb Q.
\tag{13}
\]

The equality is elementary semilinear linear algebra: the conjugate of a homogeneous basis is again a basis of the same dimension, and rational \(c_V\) is fixed. In particular, for \(c_V=24n\), the critical dimension \(\dim V_n\) is unchanged. Such a construction may change the VOA isomorphism class but cannot create new critical-dimension arithmetic.

This operation must be distinguished from Galois conjugating abstract modular data. Johnson-Freyd, [*Galois action on VOA gauge anomalies*, Section 2.1 and Section 4.4](https://arxiv.org/html/1811.06495v2), treats algebraic VOA conjugation and separately discusses the comparison of the resulting modular structures. An entrywise-conjugated modular category is not by itself an actual VOA, nor an identification with a semilinear conjugate of a known VOA.

No claim is made that every proposed nonunitary diagonal construction is a Galois conjugate. The two conclusions are separate: negative module weight or failure of canonical dimension positivity obstructs an actual full diagonal CFT extension; a construction that is merely actual semilinear conjugation preserves the character.

## Scope

The earlier [conformal-shift obstruction](conformal-shift.md) rules out a different way of changing the conformal structure of a known admissible VOA. The present argument instead uses actual characters of two rational factors and their full ribbon-mirror pairing.

This assessment produces a class obstruction, not an uncovered holomorphic example. It leaves open potential constructions using nonunitary factors with positive canonical categorical dimensions and nonnegative module weights. The subsequent holomorphic-extension theorem now excludes negative-weight or nonpositive-dimension factors even with partial branching and an arbitrary strongly rational partner, provided the actual finite conformal extension is strongly rational, holomorphic, and of CFT type. Nonrational commutants and nonconformal embeddings remain outside both results. Existence of a diagonal algebra in an abstract category does not supply the required VOA and grading hypotheses.
