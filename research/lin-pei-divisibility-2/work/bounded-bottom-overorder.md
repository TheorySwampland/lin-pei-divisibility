# Bounded bottom and finite overorder

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. The finite-block pairing conductor does not require a cofinite conformal base. A bound on the absolute lowest weights of the relevant coordinate-compatible residual modules is sufficient. Under this weaker hypothesis, every normalized coordinate-stable vertex overorder is determined by one finite lattice block. Actual returning mode words and actual returned products give finite matrix and bilinear tables characterizing exactly which blocks are vertex overorders.

The table has a bound on its number of entries, but no bound on the intermediate weights or word lengths needed to produce those entries is proved. Thus the result is a finite reconstruction and admissibility theorem, not an assertion that a chosen finite cutoff already computes the whole table. The required bottom bound is not supplied universally by generic holomorphy. Full integral \(C_2\)-finiteness and the selected arithmetic trace remain separate.

## Exact residual hypothesis

Let \(R\) be a characteristic-zero DVR with uniformizer \(\pi\), fraction field \(K\), and residue field \(k\). Let \(H\subset V_K\) be an actual nonnegatively integer-graded conformal vertex lattice of the target, with finite free grades, \(H_0=R\mathbf1\), the original conformal vector, and all the supplied positive and negative coordinate distributions. Its normalized invariant form \(B\) is integral and generically nondegenerate. Put

\[
N=H^\#=\bigoplus_{h\ge0}\{x\in(V_K)_h:B(x,H_h)\subseteq R\}.
\tag{1}
\]

The actual adjoint-mode and coordinate identities make \(N\) a compatible \(H\)-module; in particular \(H\subseteq N\) and \(N_0=R\mathbf1\).

Use the following category \(\mathcal C_H\): nonnegative absolutely integer-graded residual \(H\)-modules with finite-dimensional grades and the supplied coefficientwise coordinate identities, with scaling on grade \(h\) equal to its actual integer-weight character. It is closed under graded coordinate-stable submodules and quotients. In particular it contains the reductions of compatible integral \(H\)-lattices, their actual graded duals, and the reductions and subquotients occurring below. One may instead use any subquotient-closed category containing all these objects; the hypothesis must then be imposed on that entire category, not only on simple generic modules.

The hypothesis is

\[
\boxed{
\text{There is }b\ge0\text{ such that every nonzero }M\in\mathcal C_H
\text{ has its first nonzero grade at most }b.
}
\tag{2}
\]

No residual simplicity, semisimplicity, or rationality is assumed. Relative admissible grading is insufficient: the absolute weight in (2) is the weight read by the coordinate action.

## A weaker sufficient source for the bound

The coordinate states \(E_m\) constructed in the [coordinate-module theorem](cofinite-coordinate-module.md#a-coordinate-state-reading-the-absolute-weight) satisfy

\[
o(E_m)|_{M_h}=\binom hm I
\tag{3}
\]

on every genuine lowest space in \(\mathcal C_H\). This identity uses the actual coefficientwise coordinate comparison and survives residual subquotients.

Let \(A_0^{\mathrm{pres}}(H)\) be the linear level-zero presentation by the generalized circles and divided-translation relations in that theorem. It need not be an associative algebra. The weaker finite-dimensional condition

\[
C_E=\operatorname{span}_k\{[E_m]:m\ge0\}
\subseteq A_0^{\mathrm{pres}}(H)\otimes_Rk,
\qquad \dim_k C_E<\infty
\tag{4}
\]

already implies (2), even when the rest of that presentation is not finite. Indeed, for any finite set of distinct absolute bottom weights, digit interpolation gives finite integral linear combinations of the binomial polynomials taking independently prescribed values on those weights modulo \(p\). By (3), the corresponding combinations of the \(E_m\) are linearly independent in the space in (4). Thus there are at most its dimension many bottom weights. Their maximum is a finite ordinary integer \(b\). The dimension bounds their number, not their magnitude.

There is another sufficient formulation where the associative native spectrum from [the native-spectrum theorem](coordinate-native-spectrum.md) is available. Every compatible lowest space of weight \(h\ge0\) has coordinate character \(\lambda=h\), because the actual binomial coordinate states act by \(\binom hm\). Consequently

\[
\{\text{absolute bottom weights in }\mathcal C_H\}
\subseteq S_H\cap\mathbb Z_{\ge0}.
\tag{5}
\]

Finiteness of the right side is sufficient for (2). Finiteness of all of \(S_H\) is stronger than needed. For example, the abstract closed subset \(\{0\}\cup\{-p^r:r\ge0\}\subset\mathbb Z_p\) has infinitely many points and only one nonnegative integer; this is a distinction between the conditions, not a claimed VOA spectrum. At two, use of an associative native spectrum retains its existing qualification. The linear sufficient criterion (4) has no such qualification.

Generic holomorphy kills torsion after inverting \(\pi\), and therefore proves neither (2) nor (4). The accepted bad-hull construction is not being assigned a finite bottom spectrum.

## Generation and the exact conductor

Let \(M\) be any nonnegative compatible integral \(H\)-module lattice with finite free grades. Let \(P\) be the submodule generated by \(M_{\le b}\) under all ordinary modes and all coordinate distributions. The corresponding quotient of \(M/\pi M\) has zero grades through \(b\). If nonzero, it would contradict (2). Hence \(M=P+\pi M\).

Each \(M_h/P_h\) is finite over the DVR. Applying Nakayama in each individual grade gives

\[
\boxed{M=\langle M_{\le b}\rangle_{H\text{-mode},\,\mathrm{coordinate}}.}
\tag{6}
\]

This argument does not complete an infinite sum or assume that an infinite module is finitely generated over \(R\). Positive-coordinate covariance and the automatic negative-stability theorem also reduce the generating operations in (6) to ordinary modes and Hasse translations, as in the earlier coordinate-module proof. Full \(C_2(H)\)-finiteness is not used in (6).

In particular, apply (6) to \(N\). If \(\delta_h\) is the largest Smith exponent of the actual grade-\(h\) Gram matrix of \(H\), set

\[
\delta=\max_{0\le h\le b}\delta_h.
\tag{7}
\]

Both lattices are stable under the generating operations. Therefore

\[
\boxed{
\operatorname{Ann}_R(N/H)
=\operatorname{Ann}_R(N_{\le b}/H_{\le b})
=\pi^\delta R,
\qquad \pi^\delta N\subseteq H.
}
\tag{8}
\]

This proves the exact conductor conclusion of [the uniform-pairing theorem](uniform-pairing-conductor.md) under (2), without constructing a good cofinite base. The same proof gives an exact finite-block annihilator for every quotient \(M_2/M_1\) of compatible lattices with \(M_1\subseteq M_2\), whenever the two finite blocks are commensurable. Any two such lattices in the same rational module are uniformly commensurable, by applying (6) in both directions.

The actual critical states and all critical transition-cokernel bounds from the uniform-pairing theorem now follow with the same \(\delta\). This does not prove finite relative \(C_2\)-quotients: that later step in the earlier module theorem used cofiniteness of the base separately.

## Finite reconstruction of a module lattice

Write

\[
H_b=H_{\le b},\qquad N_b=N_{\le b},\qquad
d=\operatorname{rank}_R N_b.
\tag{9}
\]

A path means a finite word in homogeneous actual \(H\)-modes, homogeneous coordinate distributions, and the grading projections. Intermediate weights are not bounded. Every path preserves \(H\) and \(N\).

For a path \(w\), restrict its input to \(N_b\) and project its output to \(N_b\). Let \(\mathscr R_b\) be the \(R\)-span of all these returned operators. They form an algebra inside \(\operatorname{End}_R(N_b)\): composition concatenates paths, with the intervening grading projection included. It contains the grading projections and the identity. Since the ambient matrix module is finite free over a DVR, \(\mathscr R_b\) is finite free of rank at most \(d^2\).

Moreover it can be generated as an \(R\)-module by at most \(d^2\) actual returned paths. To see this, first choose a finite spanning subfamily using Noetherianity. Select a basis from its images in \(\mathscr R_b/\pi\mathscr R_b\); Nakayama shows that the selected returned paths generate \(\mathscr R_b\). This counts table entries, not their path lengths.

For a finite lattice block \(E\) with

\[
H_b\subseteq E\subseteq N_b,
\tag{10}
\]

define \(L(E)\) to be the full \(H\)-mode and coordinate span of \(E\) inside \(N\). Then

\[
\boxed{
L(E)_{\le b}=E
\quad\Longleftrightarrow\quad
\mathscr R_bE\subseteq E.
}
\tag{11}
\]

The forward implication applies every returned path to \(E\). The reverse implication follows because the low part of the generated span consists exactly of their values. Stability under grading projections makes \(E\) graded. Every grade of \(L(E)\) is finite free because it lies in \(N_h\), and \(L(E)\) contains \(H\). Formula (6) gives the converse reconstruction of every compatible intermediate lattice.

Thus (10)–(11) are a finite matrix criterion, and

\[
\boxed{
\{\text{compatible }H\text{-lattices }H\subseteq L\subseteq N\}
\longleftrightarrow
\{E\text{ satisfying (10) and (11)}\}
}
\tag{12}
\]

is a bijection. In particular two such lattices with the same block through \(b\) are equal. The integral pairing also has a finite test:

\[
B(L(E),L(E))\subseteq R
\quad\Longleftrightarrow\quad B(E,E)\subseteq R.
\tag{13}
\]

For sufficiency, move a path from one input to the other by the actual adjoint identities. Its adjoint is an integral combination of allowed paths. Pairing two generated vectors therefore reduces to pairing one low seed with a returned path on the other low seed. Equation (11) puts that return back in \(E\), where the right side of (13) applies.

## A finite actual product table

The exact conductor (8) gives an all-mode output bound before any closure assumption on a candidate:

\[
Y(N,z)N\subseteq \pi^{-2\delta}H((z)).
\tag{14}
\]

Indeed, multiplying both inputs by \(\pi^\delta\) puts them in \(H\). Put \(W_b=\pi^{-2\delta}H_b\), another finite free lattice of rank \(d\).

For every pair of paths \(u,v\) and every integer mode index \(m\), form the actual bilinear map

\[
F_{u,v,m}:N_b\otimes_RN_b\longrightarrow W_b,
\qquad
F_{u,v,m}(x,y)
=\operatorname{pr}_{\le b}\bigl((ux)_m(vy)\bigr).
\tag{15}
\]

Let \(\mathscr M_b\) be their \(R\)-span. Equation (14) supplies one fixed target for all these maps, including paths through arbitrarily high weights. Hence

\[
\mathscr M_b\subseteq
\operatorname{Hom}_R(N_b\otimes_RN_b,W_b)
\tag{16}
\]

is finite free of rank at most \(d^3\). The same finite-subfamily and Nakayama argument gives at most \(d^3\) actual maps (15) generating it. No scalar division is used to adjoin a state.

**Finite overorder criterion.** Suppose \(E\) satisfies (10)–(11). Then

\[
\boxed{
L(E)\text{ is an actual vertex overorder of }H
\quad\Longleftrightarrow\quad
F(E,E)\subseteq E
\text{ for every }F\text{ in one generating table of }\mathscr M_b.
}
\tag{17}
\]

Here an overorder retains \(R\mathbf1\), the original conformal vector, full coordinate stability, and the original generic vertex products. Necessity is immediate. For sufficiency, let

\[
P(E)=\operatorname{span}_R\{x_my:x,y\in L(E),\ m\in\mathbb Z\}.
\tag{18}
\]

The vacuum gives \(L(E)\subseteq P(E)\). Actual commutator and coordinate covariance identities make \(P(E)\) a compatible \(H\)-module. Equation (14) bounds it inside \(\pi^{-2\delta}H\), so its grades are finite free. Expanding its two inputs as path words on \(E\) identifies its low block with the span of the values in (15). The right side of (17) therefore gives \(P(E)_{\le b}\subseteq E\). Apply (6) to \(P(E)\): it is generated by this block, hence is contained in \(L(E)\). Thus \(P(E)=L(E)\), proving closure under every mode.

This argument retains paths that leave the finite block and return. Checking only the modes acting entirely within weights at most \(b\) is not a substitute for (15). Nor does temporary stabilization while enumerating paths certify that a generating table has been found. The theorem supplies finite tables and cardinality bounds; an effective computation needs a certified global reduction to them. When a good cofinite base and differential strong generators of the actual duals are available, the [finite three-point theorem](finite-threepoint-conductor.md) supplies an additional direct finite coefficient reduction. It is not assumed in (17).

## Finite height of integral model improvement

Every normalized coordinate-stable vertex overorder \(A\supseteq H\) has integral normalized pairing, by the opposite-field/vacuum-coefficient identity. Therefore \(B(A,H)\subseteq R\), and

\[
H\subseteq A\subseteq N.
\tag{19}
\]

It belongs to (12) and is characterized by (17). Let

\[
\ell_b=\operatorname{length}_R(N_b/H_b).
\tag{20}
\]

Every strict inclusion of overorders gives a strict inclusion of their finite blocks, by (12). Hence

\[
\boxed{
H=A^{(0)}\subsetneq A^{(1)}\subsetneq\cdots\subsetneq A^{(s)}
\quad\Longrightarrow\quad s\le\ell_b.
}
\tag{21}
\]

Maximal normalized coordinate-stable overorders therefore exist after finitely many strict improvements. They need not be unique or perfect. If \(k\) is finite, the whole set of such overorders is finite, since each is determined by a submodule of the finite set \(N_b/H_b\). With the two certified tables supplied, their admissibility and product closure are finite lattice calculations.

For the self-dual midpoint \(L\), the product lattice \(P=\operatorname{span}Y(L)L\) and the canonical overorder \(\mathcal A(L)=P^\#\) from [module multiplication descent](module-multiplication-descent.md) are compatible. After the same quadratic extension, provided (2) is imposed on the resulting residual category, their actual defects satisfy

\[
\operatorname{Ann}(P/L)
=\operatorname{Ann}((P/L)_{\le b}).
\tag{22}
\]

The same holds for \(L/\mathcal A(L)\), and the perfect linking pairing identifies their grade-wise elementary divisors. Thus the previously potentially unbounded multiplication defect has one exact finite-block conductor under (2). This does not make its conductor a unit: the accepted current-theta and conformal-line obstructions to perfect vertex lattices remain in force.

## Remaining universal step

The new model-selection datum is the bound (2), with (4) or (5) as sufficient sources. It is weaker than a fully cofinite integral base and already controls all actual pairing denominators, individual critical transition states, finite-block reconstruction, and the possible finite-height improvements of the model.

No assertion here supplies (2) for every target or every allowed hull. No finite list of ordinary nilpotence witnesses is substituted for it. Even if (2) holds and every overorder has been found, full \(C_2\)-finiteness and the selected divided trace do not follow from the reconstruction theorem. A general proof still must construct the required residual bound or a different arithmetic mechanism and then cancel the actual selected trace class. The universal Lin–Pei proposition remains unresolved.
