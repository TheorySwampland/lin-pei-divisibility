# Excluding two lattice seed families

The full entry, current status, fixed problem, and [square-parity criterion](lattice-square-parity.md) were read on 2026-09-29. The Markdown skill is applied. This note excludes two actual construction families from the proposed order-four counterexample search. It does not prove the seed condition for every indecomposable lattice.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\), and write its character as

\[
\frac{\theta_L}{\eta^{24n}}=P_L(j),\qquad P_L\in\mathbb Z[j].
\]

Two independently reviewed conclusions hold.

* If \(L\) contains an orthogonal basis of norm-two lattice vectors, then \(48\mid P_L(0)\). This includes every binary Construction-A lattice, with no decomposability or isometry hypothesis.
* Suppose \(n\) is odd and the order-four isometry \(\nu\) preserves a full-rank root sublattice that is an orthogonal sum of \(A_{2k}\) components. Then \(\nu\) cannot satisfy all the hypotheses of the square-parity criterion: \(K=L^\nu\) is zero or has full pairing content four, \(N=L\cap\ker(\nu+1)\) has only even pairings, and an actual order-four type-zero lift with fixed rational shift exists.

The first conclusion supplies the required arithmetic. The second excludes the action itself, including its possible internal root reflections. Neither conclusion treats an arbitrary isometry that fails to preserve the specified root sublattice.

## Binary construction

Let \(C\) be a binary doubly even self-dual code of length \(R=24n\), and use the actual lattice

\[
L=A_2(C)=\frac1{\sqrt2}\{z\in\mathbb Z^R:z\bmod2\in C\}.
\tag{1}
\]

This normalization and the duality correspondence are given in [Elkies's authored notes, October 24](https://people.math.harvard.edu/~elkies/M256.13/index.html#oct24). They can also be checked directly: doubly evenness makes \(z^2/2\) even, and the determinant is \(2^{R-2\dim C}=1\).

Use \(q=e^{2\pi i\tau}\), so \(\theta_L=\sum_{v\in L}q^{(v,v)/2}\). For a nonzero \(c\in C\), changing signs independently on the odd coordinates of its preimage preserves that preimage. The action of the \(2^{\mathrm{wt}(c)}\) sign changes is free because no odd coordinate can vanish. Hence every coefficient of this coset's theta contribution is divisible by \(2^{\mathrm{wt}(c)}\).

The zero codeword contributes

\[
\vartheta(q)^R,\qquad
\vartheta(q)=\sum_{m\in\mathbb Z}q^{m^2}=1+2A(q),\quad A(q)\in q\mathbb Z[[q]].
\tag{2}
\]

If \(\delta\) is the minimum nonzero weight of \(C\), then

\[
\theta_L\equiv \vartheta(q)^R\pmod{2^\delta}.
\]

For \(1\le j\le R\),

\[
v_2\left(2^j\binom Rj\right)
\ge v_2(R)+j-v_2(j)
\ge1+v_2(R).
\]

The binomial theorem therefore proves the coefficientwise congruence

\[
\boxed{
\theta_L\equiv1\pmod{2^\mu},
\qquad
\mu=\min\{\delta,4+v_2(n)\}\ge4.
}
\tag{3}
\]

This uses actual sign orbits in the lattice. It does not assume that a formal weight enumerator is realized by a code.

## Polynomial coefficient

The integral modular-form expansion is

\[
\theta_L=\sum_{\ell=0}^{n}
c_\ell E_4^{3(n-\ell)}\Delta^\ell,
\qquad c_0=1,\quad c_\ell\in\mathbb Z,
\qquad P_L(0)=c_n.
\tag{4}
\]

Integrality follows by successive leading coefficients because \(\Delta=q+O(q^2)\). Since \(E_4=1+240B(q)\) with integral \(B\), the same binomial valuation argument gives

\[
E_4^{3n}\equiv1\pmod{2^{4+v_2(n)}}.
\]

Subtract this leading term from (4) and use (3). At the first nonzero remaining power of \(q\), its coefficient is \(c_\ell\) modulo the contributions already shown divisible by \(2^\mu\). Induction proves

\[
2^\mu\mid c_\ell\quad(1\le\ell\le n).
\]

The existing lattice constant-coefficient theorem gives \(24\mid P_L(0)\), as explained in the square-parity note. Thus

\[
\boxed{3\cdot2^\mu\mid P_L(0),\qquad48\mid P_L(0).}
\tag{5}
\]

In particular all the actual order-four orbifolds covered by the square-parity criterion satisfy \(12\mid\dim W_n\) when their seed is binary Construction A.

## Norm-two frame

The frame formulation is equivalent to (1). If \(L\) has \(R\) orthogonal norm-two vectors, their span is \(Q=\sqrt2\mathbb Z^R\), with

\[
Q\subset L\subset Q^*,\qquad Q^*/Q\cong\mathbb F_2^R.
\]

The glue subgroup \(C=L/Q\) is self-dual because \(L\) is unimodular. The norm modulo two of a glue word is its binary weight divided by two, so evenness of \(L\) makes \(C\) doubly even. This recovers (1). Conversely, (1) contains the coordinate norm-two frame.

A norm-four frame does not supply these independent sign changes on every glue coset. The assertion here is specifically about norm two.

## Even-rank \(A\)-component

Assume now the full hypotheses of the square-parity criterion, with \(n\) odd. Let

\[
R_0=\mathop{\perp}_{a}A_{2k_a}\subset L,\qquad k_a\ge1,
\qquad \nu R_0=R_0,
\qquad \operatorname{rank}R_0=\operatorname{rank}L.
\tag{6}
\]

The index of \(R_0\) in \(L\) may be nontrivial. Write \((r,t,s,s)\) for the eigenvalue multiplicities of \(\nu\) at \(1,-1,i,-i\). The reviewed type calculation gives

\[
t-r\equiv8n\pmod{16}.
\tag{7}
\]

The root calculation below instead forces \(r=t\), contradicting (7).

The automorphism description

\[
\mathrm O(A_m)=\{\pm1\}\times S_{m+1}\qquad(m\ge2)
\]

is stated in the primary research article [*Polarization of lattices: Stable cold spots and spherical designs*, discussion after Lemma 3.5](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/polarization-of-lattices-stable-cold-spots-and-spherical-designs/16B869EA8216480737BB2BD00B115F9D). The coordinate realization used below is \(A_m=\{z\in\mathbb Z^{m+1}:\sum z_i=0\}\), with its ordinary Euclidean pairing.

First consider an irreducible component fixed setwise by \(\nu\). On \(A_{2k}\), write \(\nu=\varepsilon\sigma\), where \(\varepsilon=\pm1\) and \(\sigma^4=1\). Let \(f,a,b\) count the coordinate cycles of lengths one, two, four. Since \(2k+1\) is odd, \(f\) is odd and positive.

For \(\varepsilon=+1\):

* If \(f\ge2\), the difference of two fixed coordinate vectors is a norm-two root in \(K\), impossible when \(K=0\) or all its pairings are divisible by four. Hence \(f=1\).
* If \(a>0\), put coefficient \(-2\) on that fixed coordinate and coefficient \(1\) on each coordinate of a two-cycle. This is a fixed vector in \(A_{2k}\) of norm six, again impossible. Hence \(a=0\).

The multiplicities on the sum-zero subspace are

\[
r=f+a+b-1,\qquad t=a+b,
\]

and therefore \(r=t=b\).

For \(\varepsilon=-1\):

* A two-cycle difference is a norm-two vector fixed by \(-\sigma\). Thus \(a=0\).
* If \(f\ge3\), the minus-one lattice contains the roots \(u=e_1-e_2\) and \(v=e_2-e_3\) on three fixed coordinates. Their pairing is \(-1\), contradicting the even pairing hypothesis on \(N\). Thus \(f=1\).

The two eigenvalue multiplicities are now interchanged, and again \(r=t=b\). All vectors used here belong to the actual root sublattice inside \(L\), so passing to its unimodular overlattice cannot remove the contradiction.

## Full root span

An automorphism of \(R_0\) permutes its irreducible components. A component orbit of length two or four has zero trace: the map has no diagonal component block. A setwise-fixed component has zero trace by the preceding calculation. Consequently

\[
\operatorname{Tr}(\nu\mid R_0\otimes\mathbb Q)=0.
\]

Full rank identifies this rational space with \(L\otimes\mathbb Q\), so \(r-t=0\). Equation (7) is then impossible for odd \(n\). This proves the second result.

In particular, if the entire root system of \(L\) is a full-rank sum of \(A_{2k}\) components, every lattice isometry preserves it and the obstruction applies automatically. For a construction using an \(A_2\) root frame, the result applies to actions preserving that frame, including internal reflections. No assumption that the action is merely a signed permutation on its ternary glue coordinates is needed.

## Remaining search

The companion [actual seed calculation](seed-theta-obstruction.md) constructs the indecomposable rank-120 lattice \(A_{120}+\mathbb Z\lambda_{11}\) and obtains \(P_L(0)=36558611902824\equiv24\pmod{48}\). Its root system is exactly \(A_{120}\), so the action obstruction above excludes it from the stated counterexample family. Thus the extra factor two is not an automatic property of actual odd-parameter lattice seeds; the isometry hypotheses matter.

The two exclusions leave actual indecomposable lattices without a norm-two frame and with no preserved full-rank even-\(A\) root sublattice of the above kind. An actual bad value of \(P_L(0)\) in a lattice without an admissible action is not a VOA counterexample. Conversely, an admissible action on a seed satisfying (5) cannot be one.

No actual counterexample or general proof of \(48\mid P_L(0)\) under the remaining isometry hypotheses is established here. Equivariant neighbors that remove the special root frame are a distinct construction question; the proof above supplies no invariance of \(P_L(0)\) modulo 48 under those neighbors.

## Independent review

The framed_chain_review agent independently approved both arguments on 2026-09-29. It checked the free sign actions, the strengthened binomial valuation, triangular extraction, the norm-two-frame equivalence, both signs of every stable \(A_{2k}\) action, full-rank passage through nontrivial glue, and the contradiction with the actual type condition. It independently located the cited primary automorphism-group statement. No gap was found within the stated scope.
