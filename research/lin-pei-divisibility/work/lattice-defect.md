# Lattice orbifold with fixed vector

The full [entry](../ENTRY.md) and [problem](../input/problem.md) have been read. This note extends the [fixed-point-free prime family](lattice-prime-orbifold.md) to all prime-order lattice isometries whose standard lift has type zero, including order-doubled involutions. The new order-three argument combines integral fixed currents with an invariant Heisenberg projection and the twisted-module multiplicity. It proves a family theorem, not the universal VOA conjecture.

## Result

Let \(L\) be a positive-definite even unimodular lattice of rank \(24n\), and let \(\nu\) have prime order \(p\). Suppose its standard lift \(g\) has order \(p\) and type zero. Then the standard orbifold \(W=V_L^{\operatorname{orb}(g)}\) is an actual strongly rational holomorphic VOA of central charge \(24n\), and

\[
\boxed{12\mid n\dim W_n.}
\tag{1}
\]

More precisely, the proof gives \(12\mid\dim W_n\) for \(p=2\), \(24\mid\dim W_n\) for \(p\ge5\), and \(24\mid\dim W_n\) for \(p=3\) when \(3\nmid n\). For \(p=3\) it always gives divisibility by eight; the only numerical branch where the argument does not give the extra three necessarily has \(3\mid n\), when the target does not require that factor.

An odd-order standard lift automatically has the same order as its lattice isometry. The order-doubled involution corollary below also covers standard lifts of order four. Together, the results prove (1) for every prime-order lattice isometry whose standard lift has type zero, whether or not its order doubles. No shifted lift, composite-order lattice isometry, or arbitrary generation theorem is included.

## Actual extension and fixed lattice

The standard-lift and twisted-weight formulas are [Gemünden–Keller, §3, Corollary 3.4 and Theorems 3.7–3.8](https://arxiv.org/abs/1802.10581v1). Every nonidentity power of a prime-order isometry has the same eigenvalue multiplicities. Its twisted vacuum anomaly is positive because its moving subspace is nonzero, while the fixed-momentum coset for a standard lift contains zero. Thus all nontrivial twisted modules have positive lowest weight. The other nonvacuum fixed-point modules also have positive weight, since the untwisted vacuum is unique. With the assumed type zero, [EMS, Theorem 5.16](https://arxiv.org/abs/1507.08142v3) therefore produces the stated strongly rational holomorphic extension with the unchanged central charge. These facts verify VOA existence and all premises of the target class independently of the character arithmetic below.

Write

\[
K=L^\nu,\qquad M=L\cap(K\otimes\mathbb Q)^\perp,
\qquad \pi=\frac1p\sum_{j=0}^{p-1}\nu^j.
\]

Both lattices are primitive in \(L\). Since \(L\) is unimodular, every integral functional on the primitive sublattice \(K\) is induced by an element of \(L\). Hence

\[
\pi L=K^*,\qquad pK^*\subset K.
\tag{2}
\]

Projection also identifies the glue group \(L/(K\oplus M)\) with each of \(K^*/K\) and \(M^*/M\). Consequently

\[
\det K=\det M=p^a
\tag{3}
\]

for an integer \(a\ge0\), and the two discriminant groups are elementary abelian \(p\)-groups. For the zero lattice, use determinant one and rank zero.

## Fixed current criterion

Suppose \(K\ne0\), and let

\[
b=\gcd\{B(u,v):u,v\in K\}>0
\]

be its pairing content. Equation (2) implies \(b\mid p\): if \(k_i\) is a basis vector and \(k_i^*\) its dual, then \(pk_i^*\in K\) and \(B(pk_i^*,k_i)=p\).

A standard lift fixes the lattice subVOA \(V_K\) pointwise. For \(u\in K\), the surviving Heisenberg current has integral zero-mode eigenvalues on all of \(W\). One can see this directly in the lattice twisted construction: the momentum space of a standard-lift twisted module is \(\pi L=K^*\), so its charges pair integrally with \(K\). The construction and charge action are recorded in [Möller–Scheithauer, §2.2 and §4.1](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). Alternatively, the grading-preserving embedding of the rational lattice VOA \(V_K\) makes \(W\) an admissible module, decomposing into irreducibles indexed by \(K^*/K\), with the same integral charges.

The [integral-charge torus criterion](voa-route.md#integral-charge-torus-criterion), followed by Bézout, gives

\[
24\mid B(u,v)\dim W_n\quad(u,v\in K),
\qquad 24\mid b\dim W_n,
\quad b\in\{1,p\}.
\tag{4}
\]

For \(p=2\), this gives divisibility by 12. For \(p\ge5\), it gives divisibility by 24. For \(p=3\), it gives divisibility by 24 if \(b=1\), and by eight if \(b=3\). If \(K=0\), the earlier fixed-point-free theorem supplies 12 for \(p=2\), 24 for \(p\ge5\), and eight for \(p=3\). Therefore only the three-primary part for \(p=3\), with \(B(K,K)\subset3\mathbb Z\), remains. This last notation also includes \(K=0\).

## Order-three multiplicity

From now on \(p=3\). Put

\[
r=\operatorname{rank}K,\quad \operatorname{rank}M=2m,
\quad r+2m=24n,\quad \det K=\det M=3^a.
\]

The eigenvalues \(\zeta_3\) and \(\zeta_3^2\) each have multiplicity \(m\). The standard-lift twining character and its exact modular transform are

\[
G(\tau)=\frac{\theta_K(\tau)}{\eta(\tau)^{r-m}\eta(3\tau)^m},
\qquad
H(\tau)=\operatorname{ch}V_L(g)(\tau)
=D\frac{\theta_{K^*}(\tau)}{\eta(\tau)^{r-m}\eta(\tau/3)^m},
\quad D=3^{(m-a)/2}.
\tag{5}
\]

The coefficient in \(H=G|_0S\) is exactly \(+1\) before applying the theta and eta transformations, by [EMS, Proposition 5.5](https://arxiv.org/abs/1507.08142v3). Theta transformation contributes \(3^{-a/2}\), and the \(\eta(3\tau)^m\) denominator contributes \(3^{m/2}\), giving (5). The lowest coefficient of the remaining quotient is one. Thus \(D\) is the positive integral dimension of the twisted top, and

\[
D=3^t,\quad t=(m-a)/2\in\mathbb Z_{\ge0}.
\tag{6}
\]

The twisted lowest conformal weight is \(\rho=m/9\). Type zero is therefore equivalent to \(3\mid m\). Both nontrivial twists have the same character (5).

### Projection when the multiplicity is large

We first prove

\[
D\ge9\quad\Longrightarrow\quad3\mid\dim W_n.
\tag{7}
\]

On \(M\), set \(A=\nu-\nu^2\), so \(A^2=-3\) and \(|\det A|=3^m\). If \(B(M,AM)\subset3\mathbb Z\), then \(AM\subset3M^*\). Comparing covolumes gives

\[
3^m\operatorname{covol}(M)
\ge3^{2m-a}\operatorname{covol}(M),
\]

so \(a\ge m\), contrary to \(D>1\). Hence there exist \(u,v\in M\) with \(B(u,Av)\not\equiv0\pmod3\). Exactly as in [the projection note](lattice-projection.md#an-invariant-subspace-at-three), their orbit span

\[
S=\operatorname{span}_{\mathbb Q}\{u,\nu u,v,\nu v\}
\]

has rank four and an integral Gram matrix \(Q\) with \(3\nmid\det Q\). In detail, if \(B(u,u)=2\alpha\), \(B(v,v)=2\beta\), \(x=B(u,v)\), and \(y=B(u,\nu v)\), then

\[
\det Q=(3\alpha\beta-x^2-xy-y^2)^2
\equiv(x-y)^4\not\equiv0\pmod3.
\tag{8}
\]

Let \(e=e_S\) be the corresponding partial Heisenberg conformal vector. It is \(g\)-invariant, has central charge four, and has a commuting complement to the full conformal vector. On the untwisted lattice space its zero mode \(L_S(0)\) has eigenvalues in \((2\det Q)^{-1}\mathbb Z\). The same holds on the fixed subspace, since \(L_S(0)\) commutes with \(g\). Thus its trace on \((V_L^g)_n\) belongs to \(\mathbb Z_{(3)}\), the rational numbers with denominator prime to three. This restriction argument avoids introducing a denominator through averaging over \(g\).

The twisted part needs a separate calculation. Let \(E_2=1-24\sum_{j\ge1}\sigma_1(j)q^j\). The oscillator trace for the two pairs of moving eigenvectors in \(S\) gives

\[
\operatorname{Tr}_{V_L}\bigl(L_S(0)-1/6\bigr)gq^{L_0-n}
=G(\tau)\frac{E_2(\tau)-3E_2(3\tau)}{12}.
\tag{9}
\]

The fixed momenta have no projection to \(S\), so they add no term to (9). The inserted state \(e-\tfrac16\mathbf1\) has square-bracket weight two. Twisted one-point modularity, with the same normalization as in (5), and cancellation of the two \(E_2\) anomaly terms yield

\[
\operatorname{Tr}_{V_L(g)}L_S(0)q^{L_0-n}
=H(\tau)\left(\frac16+\frac{E_2(\tau)-\tfrac13E_2(\tau/3)}{12}\right)
=H(\tau)\left(\frac29-2\sum_{j\ge1}\sigma_1(j)q^j
+\frac23\sum_{j\ge1}\sigma_1(j)q^{j/3}\right).
\tag{10}
\]

The same equation holds for the \(g^2\)-twisted module. The series \(H/D\) has integral coefficients: it is the theta series in (5) times products of integer powers of \(1-q^j\) and \(1-q^{j/3}\), with an overall rational power of \(q\). Hence every coefficient of (10) lies in \((D/9)\mathbb Z\), which is integral if \(D\ge9\).

For a prime-order type-zero orbifold, the irreducible fixed-point modules \(W^{(i,j)}\) have weights \(ij/3\pmod1\), by [EMS, Theorem 5.13(ii)](https://arxiv.org/abs/1507.08142v3). For \(i=1,2\), the entire weight-\(n\) part of the twisted module therefore belongs to \(W^{(i,0)}\). There is no further division by three when using (10) in the orbifold grade. Adding these two integral twisted traces to the untwisted trace shows

\[
\operatorname{Tr}_{W_n}L_S(0)\in\mathbb Z_{(3)}.
\]

The [conformal projection trace identity](lattice-projection.md#projection-criterion) gives

\[
\operatorname{Tr}_{W_n}L_S(0)=\frac4{24}\dim W_n=\frac16\dim W_n.
\tag{11}
\]

Thus (11) implies \(3\mid\dim W_n\), proving (7). Equivalently, the partial twisted spectrum has vacuum contribution \(2/9\) and oscillator steps in \((1/3)\mathbb Z\); equation (10) verifies the needed trace multiplicity without assuming its persistence under an extra projection.

### Remaining numerical branch

It remains to combine (7) with the condition \(B(K,K)\subset3\mathbb Z\). If \(r>0\), a Gram matrix of \(K\) is divisible by three, so \(a\ge r\). Equation (2) makes its discriminant group elementary of rank at most \(r\), so \(a\le r\). Hence \(a=r\). This also holds when \(K=0\). From (6),

\[
24n=r+2m=3a+4t,
\qquad 3\mid t.
\tag{12}
\]

If \(t>0\), then \(t\ge3\), so \(D\ge27\) and (7) applies. If \(t=0\), then \(m=a=r=8n\). Type zero requires \(3\mid m\), forcing \(3\mid n\). In that branch, the already proven divisor eight supplies the entire target. This completes the proof of (1).

## Order-doubled involution

Suppose instead that \(\nu\) has order two and its standard lift \(g\) has order four and type zero. Then its standard holomorphic orbifold also satisfies

\[
12\mid\dim W_n.
\tag{13}
\]

Indeed, \(K\ne0\), since a fixed-point-free involution is \(-1\), whose standard lift has order two on an even lattice. The lattice argument still gives \(2K^*\subset K\) and pairing content \(b\mid2\). The standard lift still fixes \(V_K\) pointwise. Thus the admissible-module proof above supplies integral charges on the entire extension, and (4) gives (13) independently of the order of the extension group.

To verify the extension's existence, \(g\) and \(g^3\) have nonzero moving space and therefore positive oscillator vacuum anomaly. The square \(g^2\ne1\) lies in the kernel of the lift group mapping to \(O(L)\). This kernel is \(\operatorname{Hom}(L,\{\pm1\})\); unimodularity writes its nontrivial character as \(e^{2\pi i h_0}\) with \(h\in\tfrac12L\setminus L\). Its twisted module has momenta in \(-h+L\) and lowest weight

\[
\min_{\alpha\in-h+L}\frac{B(\alpha,\alpha)}2>0.
\]

The lift-group exact sequence, inner realization, and shifted-momentum formula are in [Möller–Scheithauer, §2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). Thus every nontrivial twist has positive lowest weight; the untwisted nonvacuum eigenspaces are also positive. The assumed order-four type zero now permits EMS Theorem 5.16, giving an actual strongly rational holomorphic extension. This verifies every hypothesis needed for (13).

## Example with a nonzero twisted contribution

Take \(L=E_8^{12}\), of rank 96, so \(n=4\). On its first nine factors let \(\nu\) act by three disjoint three-cycles of factors. On each of the remaining three factors use a fixed-point-free order-three isometry \(\sigma\). One explicit \(\sigma\) is the tenth power of the product of the eight simple-root reflections; the [exact check](lattice_defect_check.py) constructs an even unimodular rank-eight Gram matrix and verifies \(\sigma^3=1\), \(1+\sigma+\sigma^2=0\), and preservation of that matrix.

Here

\[
K\cong\sqrt3E_8^3,\quad r=a=24,\quad 2m=72,
\quad D=3^{(36-24)/2}=729,\quad\rho=m/9=4.
\]

The standard lift has order three and type zero. Its two nontrivial twisted modules both contribute their entire top at grade four. Their top multiplicity also follows independently by tensoring: each permutation twist contributes one top state, and each fixed-point-free rank-eight twist contributes nine, giving \(9^3=729\).

The characters needed for the grade-four count are

\[
Z_{V_L}=j^4,\qquad
G=\frac{E_4(3\tau)^3\eta(\tau)^{12}}{\eta(3\tau)^{36}}.
\]

Exact expansion gives \(\operatorname{CT}j^4=2042124031080\) and \(\operatorname{CT}G=-9171\). Therefore

\[
\dim W_4=\frac{2042124031080+2(-9171)}3+2\cdot729
=680708005704=24\cdot28362833571.
\]

The nonzero twisted contribution is 1,458 states. This example checks the regime absent from the earlier fixed-point-free proof. An independent arithmetic review checked the fixed lattice, the type, both coefficient expansions, and the twisted multiplicity by the two methods above.

## Boundary and verification

The order-three proof uses the standard-lift hypothesis at three concrete points: the fixed lattice VOA survives pointwise, the twisted momentum coset is unshifted, and the type is determined by \(m/9\). An arbitrary inner shift must be analyzed separately. Iterating covered lattice orbifolds does not automatically stay in this lattice-input family.

That separate analysis is now complete for prime-order automorphisms: [the odd-prime proof](lattice-shift.md), [shifted involution proof](lattice-involution.md), and [normal-form audit](lattice-normal-form.md) together cover every type-zero prime-order automorphism of the lattice VOA. The order-four standard-lift corollary in this note remains additional coverage beyond that prime-order theorem. General composite order and arbitrary iteration are not inferred.

The determinant identity was checked symbolically and modulo three in the earlier projection audit. Run `uv run research/lin-pei-divisibility/work/lattice_defect_check.py` to reproduce the new checks. It enumerates all 4,920 admissible integer tuples in (12) through \(n=120\): every tuple with \(a=r\), \(m-a\) nonnegative even, and \(3\mid m\) has either \(3\mid n\) or \(t\ge3\). The 40 defect-one tuples all have \(3\mid n\). The constant and first 120 fractional-power coefficients of the factor in (10) also have denominator dividing nine. It then verifies the rank-eight isometry and the actual \(E_8^{12}\) example above. The tuple enumeration makes no claim of lattice existence for every tuple. Independent review of the fixed-current, multiplicity, modular-insertion, and extension steps is recorded in [the defect review](lattice-defect-review.md).
