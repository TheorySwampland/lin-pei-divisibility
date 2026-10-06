# Reciprocal phase in a binary ten-space

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result. The Markdown style skill is applied. This note proves a finite classification, using an explicitly reproducible exact calculation over \(\mathbb F_2\), and derives its parity consequence. Its actual Pauli-orbifold application uses the separately proved reciprocal ground-character identity. That physical identity is not replaced by a choice of convenient numerical phases.

## Finite statement

Let \(A=\mathbb F_2^5\oplus\mathbb F_2^5\), write \(v=(x,z)\), and put

\[
q(x,z)=x\cdot z,\qquad
B(v,w)=q(v+w)+q(v)+q(w),\qquad
\mathcal V=\{v:q(v)=1\}.
\tag{1}
\]

There are \(31\cdot16=496\) elements of \(\mathcal V\). For each \(v\in\mathcal V\), let \(H_v=v^\perp\). Suppose a family of linear functionals \(\ell_v:H_v\to\mathbb F_2\) satisfies

\[
\ell_v(v)=1,
\qquad
\ell_v(w)=\ell_w(v)
\quad(v,w\in\mathcal V,\ B(v,w)=0).
\tag{2}
\]

Let \(P(x,z)=(x,0)\), and define \(\kappa(v,w)=B(Pv,w)=x\cdot z'\). Then there exists an alternating bilinear form \(\beta\) on \(A\) such that

\[
\boxed{\ell_v(w)=\kappa(v,w)+\beta(v,w)
\quad(v\in\mathcal V,\ w\in H_v).}
\tag{3}
\]

The form \(\beta\) is unique modulo the span of \(B\). Thus the affine solution space in (2) has dimension \(44\), although the space of alternating forms has dimension \(45\).

For each \(v\), the function \(q|_{H_v}+\ell_v\) descends to a nonsingular quadratic refinement on \(H_v/\langle v\rangle\), of dimension eight. Let \(N_-\) count the \(496\) refinements with negative Gauss sum. Then

\[
\boxed{N_-\equiv0\pmod2.}
\tag{4}
\]

Both conclusions concern every family satisfying (2). The particular \(\kappa\) is an algebraic origin for that affine space; it need not be physically realized as an orbifold ground-character reference.

## Homogeneous system

The family \(\kappa(v,-)|_{H_v}\) satisfies (2): its diagonal is \(q(v)=1\), and

\[
\kappa(v,w)+\kappa(w,v)=B(v,w).
\]

Subtract it and write \(h_v=\ell_v+\kappa(v,-)\). The homogeneous system is

\[
h_v\in H_v^*,\qquad h_v(v)=0,\qquad
h_v(w)+h_w(v)=0
\quad(v\ne w\in\mathcal V,\ B(v,w)=0).
\tag{5}
\]

Each local functional has dimension \(9-1=8\), giving \(496\cdot8=3968\) variables. The hyperplane \(H_v\) contains \(256\) anisotropic vectors: translation by \(v\) interchanges its two quadratic values. Excluding \(v\) itself and counting each unordered pair once gives

\[
\frac{496\cdot255}{2}=63240
\tag{6}
\]

reciprocity equations. No pair in (5) is omitted.

Every alternating form maps into this solution space by \(\beta\mapsto(h_v=\beta(v,-)|_{H_v})\). In characteristic two, alternation implies symmetry, so all reciprocity equations hold. The polar form \(B\) itself maps to zero. The exact calculation below proves that this image and the full solution space both have dimension \(44\). Their equality proves (3), and the one-dimensional kernel of the \(45\)-dimensional map is consequently exactly \(\langle B\rangle\).

## Exact certificate

The complete [certificate program](computation/extraspecial_thirty_two_reciprocity.py) uses only Python integers and the standard library. Its [saved output](computation/extraspecial_thirty_two_reciprocity.json) records all dimensions and a digest of the entire generated matrix. This is a fixed finite computation over \(\mathbb F_2\), not a numerical approximation or extrapolation across dimensions.

Here is a reconstruction of its matrix convention. Encode \((x,z)\) as the integer whose five low bits are \(x\) and five high bits are \(z\), and enumerate the anisotropic vectors in increasing integer order. For each \(v\), write \(Jv\) for the coordinate swap, so \(B(v,w)=(Jv)\cdot w\). Choose the least position \(p\) at which \(Jv\) is one. The nine vectors

\[
e_j+(Jv)_j e_p\qquad(j\ne p)
\tag{7}
\]

form a basis of \(H_v\). Begin instead with \(v\), then scan (7) in increasing \(j\), retaining a vector exactly when it is independent of the preceding retained vectors. This gives an ordered basis \((v,b_{v,1},\ldots,b_{v,8})\). Gaussian elimination retains the exact change-of-basis masks, so the coordinates of every \(w\in H_v\) are recovered without a search or a choice of phase. The variables are the eight values \(h_v(b_{v,i})\); the coefficient of \(v\) is discarded because \(h_v(v)=0\).

For anisotropic-vector indices \(i>j\) with \(B(v_i,v_j)=0\), the corresponding row is the eight-coordinate evaluation mask of \(v_j\) in block \(i\), plus that of \(v_i\) in block \(j\). All other blocks are zero. Rows are processed in increasing \(i\), then increasing \(j<i\). Binary row reduction repeatedly eliminates the largest nonzero bit using its stored pivot; a previously unused leading bit adds exactly one independent row. Each operation is an elementary exact row addition, so the number of stored pivots is the matrix rank.

Independently of this row reduction, the program constructs the images of all \(\binom{10}{2}=45\) coordinate alternating forms. It checks their pairing with every one of the \(63240\) rows before reducing those image vectors. The exact results are

\[
\begin{array}{c|r}
\text{local variables}&3968\\
\text{reciprocity rows}&63240\\
\text{reciprocity rank}&3924\\
\text{solution dimension}&44\\
\text{alternating generators}&45\\
\text{alternating-image dimension}&44.
\end{array}
\tag{8}
\]

The sum of the five generators with coordinate pairs \((i,i+5)\) has zero image, verifying the indicated polar-form kernel. Every equality and every generator's membership in the kernel is asserted by the executable certificate.

For a compact check on the exact matrix, each row is encoded in \(496\) little-endian bytes and concatenated in the stated order. Its SHA-256 digest is

~~~text
4575cd64f7a226f07436dd9a4c42a6f5977b2e0320dea871d58edb8fbf83c07a
~~~

Run the full calculation from the repository root with

~~~sh
uv run python research/lin-pei-divisibility/work/computation/extraspecial_thirty_two_reciprocity.py
~~~

The author also reconstructed (5) in a different coordinate model: represent \(h_v(w)=B(y_v,w)\) with \(y_v\in H_v/\langle v\rangle\), set one coordinate to zero using the freedom to add \(v\), and eliminate a second coordinate with \(B(y_v,v)=0\). The resulting eight coordinates per vector give the same rank \(3924\). This separate calculation checks the primary character-basis encoding; the saved executable is the complete reproducible certificate used for (8).

## Gauss sign and parity

By nondegeneracy of \(B\), write \(\beta(v,w)=B(Tv,w)\) for a linear operator \(T\). Alternation gives \(B(Tv,v)=0\). Formula (3) then gives the representatives

\[
z_v=(P+T)v,\qquad
B(z_v,v)=1,\qquad
\ell_v(w)=B(z_v,w)\quad(w\in H_v).
\tag{9}
\]

The ambient plus-type Gauss sum is
\(\sum_{w\in A}(-1)^{q(w)+B(z,w)}=32(-1)^{q(z)}\).
Restricting it to \(H_v\) gives one half the sum with parameters \(z_v\) and \(z_v+v\). Since \(q(v)=B(z_v,v)=1\), these parameters have equal quadratic value. Thus the sum on \(H_v\) is \(32(-1)^{q(z_v)}\), and the quotient Gauss sum is \(16(-1)^{q(z_v)}\). The negative sign occurs exactly when \(q(z_v)=1\).

Consequently its count has parity

\[
N_-\equiv
\sum_{q(v)=1}q((P+T)v)
=\sum_{v\in A}q(v)q((P+T)v)
=0\pmod2.
\tag{10}
\]

The last equality is elementary: the summand is a Boolean polynomial of degree at most four in ten coordinates. After using \(v_i^2=v_i\), each monomial involves fewer than ten variables, so summing it over \(\mathbb F_2^{10}\) gives an even integer. This proves (4) for every alternating \(\beta\), with no independent choice of the \(496\) local signs.

## Actual application

For the actual real-thirty-two Pauli family, the coherent ground characters on \(H_v\) have the form \(\lambda_v=(-1)^{\ell_v}\). The actual self-insertion and half-integral anisotropic minimum at \(n\equiv2\pmod4\) give the first condition in (2). The independently reviewed [actual reciprocal-character proof](../msg/modular-extraspecial-thirty-two-ground-reciprocity-review-2026-10-06.md) supplies the second condition. Thus (3) applies to the actual family itself, even though no physical representative of \(\kappa\) was selected beforehand. Symmetry of the relative alternating bicharacter preserves both conditions for every coherent magnetic choice.

In particular, in the [actual critical projection](extraspecial-thirty-two-character-divisibility.md) at \(n=2\), the larger multiplicity \(6\) corresponds to the negative quotient Gauss sign, whereas the other multiplicity is \(3\). Thus its \(N_+\) equals \(N_-\), and (4) makes the exact total \(5868+3N_+\) even. The proof does not assume an actual numerical reference, all independently assigned flux signs, or the physical reciprocity identity merely from equal dimensions. The [earlier relative-parity gate](../msg/2026-10-06-square-thirty-two-parity-gate.md) separately records what follows without that identity.

## Review

The author read the entire saved program, ran the exact certificate, and checked the separate quotient-vector reconstruction. The [independent full review](../msg/2026-10-06-beta-thirty-two-finite-phase-review.md) reconstructed the system with ten ambient covector variables per label and separate gauge equations; its [complete program](computation/extraspecial_thirty_two_reciprocity_independent.py) and [saved output](computation/extraspecial_thirty_two_reciprocity_independent.json) give the same solution dimension and reciprocity rank. The [research-lead whole review](../msg/root-extraspecial-thirty-two-finite-review-2026-10-06.md) also read and reran the complete primary certificate. Both reviews pass all ten equations without correction. The author then read both saved reviews and the full independent reconstruction. The separately reviewed actual reciprocity proof discharges the physical hypothesis; only application-status prose and source links changed after the completed finite gates. No frozen real-sixteen or balanced result was changed.
