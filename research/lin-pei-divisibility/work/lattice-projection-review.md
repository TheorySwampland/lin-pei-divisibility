# Lattice projection review

The proposed order-three projection argument passes independent review. Under the precise hypotheses and orbifold construction already established in [lattice-prime-orbifold.md](lattice-prime-orbifold.md), it proves

\[
\boxed{24\mid\dim W_n}
\]

for every \(n\geq1\) when the lattice isometry is fixed-point-free of order 3. The new ingredient supplies the factor 3 missing from that note's earlier divisibility-by-eight proof.

This review reread the complete unit entry and fixed problem. It uses the independently verified [conformal-factor trace lemma](framed-trace-review.md), whose hypothesis concerns the spectrum on the single grade \(W_n\). No rationality assumption on the auxiliary Heisenberg subalgebra is needed.

## Integral subspace

Let \(B\) be the lattice bilinear form, extended to \(L_{\mathbb Q}=L\otimes_{\mathbb Z}\mathbb Q\). Fixed-point-freeness and order 3 imply

\[
\nu^2+\nu+1=0.
\]

Set \(N=\nu-\nu^2\). Then

\[
N^2=\nu^2-2+\nu=-3\,\mathrm{id}.
\tag{1}
\]

The reduction of \(N\) modulo 3 cannot vanish. Otherwise \(N(L)\subseteq3L\) would imply \(N^2(L)\subseteq9L\), whereas (1) gives \(N^2(L)=3L\), a contradiction for the nonzero free abelian group \(L\). Choose \(v\in L\) with \(Nv\notin3L\). Unimodularity makes \(B\) nondegenerate modulo 3, so there is \(u\in L\) with

\[
B(u,Nv)\not\equiv0\pmod3.
\tag{2}
\]

Write \(B(u,u)=2a\), \(B(v,v)=2b\), \(x=B(u,v)\), and \(y=B(u,\nu v)\), with \(a,b,x,y\in\mathbb Z\). In the ordered list \(u,\nu u,v,\nu v\), the Gram matrix is

\[
G=
\begin{pmatrix}
2a&-a&x&y\\
-a&2a&-x-y&x\\
x&-x-y&2b&-b\\
y&x&-b&2b
\end{pmatrix}.
\tag{3}
\]

For example, \(B(u,\nu u)=-a\) follows by pairing \(u\) with \(u+\nu u+\nu^2u=0\) and using invariance and symmetry of \(B\). Also \(B(\nu u,v)=B(u,\nu^2v)=-x-y\). Thus neither off-diagonal sign in (3) depends on an unrecorded convention.

The exact determinant is

\[
\det G=(x^2+xy+y^2-3ab)^2.
\tag{4}
\]

For a direct algebraic verification, put

\[
C=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
\qquad
R=\begin{pmatrix}x&y\\-x-y&x\end{pmatrix}.
\]

The identity \(R^TC^{-1}R=(x^2+xy+y^2)C/3\), inserted in the Schur complement of \(G=\begin{pmatrix}aC&R\\R^T&bC\end{pmatrix}\), gives (4). Here \(a>0\), since \(u\neq0\) and the lattice is positive definite.

Now \(B(u,Nv)=x+2y\equiv x-y\pmod3\). Reducing (4) gives

\[
\det G\equiv(x-y)^4\not\equiv0\pmod3.
\tag{5}
\]

In particular the four vectors are linearly independent. Their rational span \(S\) is positive definite of dimension 4 and is \(\nu\)-stable, because \(\nu^2u=-u-\nu u\) and likewise for \(v\). The integral sublattice they generate need not be primitive; all subsequent denominator statements use the displayed integral basis and remain valid without primitivity.

## Conformal vector

Let \(s_1,\ldots,s_4\) denote the four basis vectors in (3). The Heisenberg conformal vector of \(S\) is

\[
e_S=\frac12\sum_{i,j=1}^4(G^{-1})_{ij}
s_i(-1)s_j(-1)\mathbf1.
\tag{6}
\]

Its central charge is 4. It is independent of the choice of basis, and \(\nu\) acts orthogonally on \(S\), so the standard lift \(g\) fixes \(e_S\). Lattice-lift phases do not enter this statement: (6) involves only Heisenberg modes and the vacuum, on which the lift acts by the isometry and trivially, respectively.

The perpendicular decomposition \(L_{\mathbb C}=S_{\mathbb C}\oplus S_{\mathbb C}^{\perp}\) splits the lattice VOA conformal vector as

\[
\omega=e_S+e_{S^\perp}.
\]

The two Virasoro fields commute. Both vectors belong to \((V_L^{\langle g\rangle})_2\), and this fixed-point VOA embeds conformally in the orbifold \(W\). The product identities establishing their central charges and commutation are preserved under this inclusion. Hence they give the commuting conformal decomposition required for the trace lemma inside \(W\).

There is no need for \(S\cap L\) to be unimodular, for the associated Heisenberg VOA to be rational, or for the vectors \(s_i(-1)\mathbf1\) themselves to survive the fixed-point projection.

## Spectrum at the required grade

The preceding lattice-orbifold construction establishes twisted lowest conformal weight

\[
\rho=\frac{4n}{3}>n
\]

for both nontrivial twists. Thus the orbifold's distinguished grade is exactly

\[
W_n=((V_L)_n)^{\langle g\rangle}.
\tag{7}
\]

This is why denominators from twisted oscillators do not enter the present argument. No claim about the corresponding spectrum on all higher grades of \(W\) is needed.

For momentum \(\lambda\in L\), put \(q_i=B(s_i,\lambda)\in\mathbb Z\). Orthogonal projection \(P_S\lambda\) has coefficient vector \(G^{-1}q\), so

\[
\frac12B(P_S\lambda,P_S\lambda)
=\frac12q^TG^{-1}q.
\tag{8}
\]

On the lattice Fock space of momentum \(\lambda\), the eigenvalues of \(L_{e_S}(0)\) are (8) plus nonnegative integers from the \(S\)-oscillators. Consequently

\[
M=2\det G
\]

clears every such eigenvalue denominator. Positivity gives \(\det G>0\), and (5) gives \(3\nmid M\).

The operator \(L_{e_S}(0)\) preserves each ordinary lattice grade and commutes with \(g\), since \(e_S\) is invariant. Its restriction to the invariant space in (7) therefore has eigenvalues in \((1/M)\mathbb Z\) as well. This verifies the trace lemma's spectral hypothesis on all of \(W_n\), not only on individual momentum summands that may be permuted by \(g\).

## Divisibility

Put \(d=\dim W_n\). Apply the conformal-factor trace lemma to the strongly rational holomorphic VOA \(W\), the conformal vector \(e_S\), and its central charge 4. It gives

\[
\operatorname{Tr}_{W_n}L_{e_S}(0)=\frac{4d}{24}=\frac d6.
\]

The preceding spectrum computation makes \(M\operatorname{Tr}_{W_n}L_{e_S}(0)\) an integer. Thus

\[
\frac{Md}{6}\in\mathbb Z.
\]

Since \(3\nmid M\), this proves \(3\mid d\). The existing order-three orbifold result gives \(8\mid d\); together these imply \(24\mid d\), for every positive \(n\).

The restriction to fixed-point-free order 3 remains substantive: it supplies the quadratic identity (1), the invariant rank-four subspace, and the strict twisted-weight inequality in (7). This proof does not establish the same conclusion for arbitrary order-three lattice orbifolds with nonzero fixed lattice.

## Verification

An independent exact computation with SymPy, executed through `uv run --with sympy python`, returned \(\det G=(x^2+xy+y^2-3ab)^2\) and verified that \(\det G-(x-y)^4\) is zero as a polynomial over \(\mathbb F_3\). The Schur-complement calculation above establishes the determinant identity without reliance on that computation. The conformal-vector and spectral arguments were checked directly against the lattice Fock-space decomposition and the already audited orbifold grade truncation.
