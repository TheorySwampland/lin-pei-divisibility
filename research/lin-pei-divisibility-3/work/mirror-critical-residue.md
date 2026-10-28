# Arithmetic control of the mirror critical residue

## Result

No eligible counterexample was obtained. There is, however, a general spectral obstruction for an actual mirror replacement

\[
Z_H=f^{\mathsf T}g
\quad\longmapsto\quad
Z_{H_A}=f^{\mathsf T}Q g,
\qquad Q=b^{\mathsf T}b,
\qquad c_H=c_{H_A}=24n.
\]

Put \(\Delta D=\dim(H_A)_n-\dim H_n\), and let \(c_U\) be the central charge of the left conformal factor. If \(N_\Delta\) clears the left module weights of every changed sector pair that can reach degree \(n\), then

\[
\boxed{
\operatorname{den}\!\left(\frac{N_\Delta c_U}{24}\right)
\mid\Delta D.
}
\tag{1}
\]

Here \(\operatorname{den}(x)\) is the positive denominator of a rational number in lowest terms, with \(\operatorname{den}(0)=1\). The modulus in (1) uses only central charge, the actual branching support and conformal weights. It does not require all critical graded multiplicities. If it is divisible by \(12/\gcd(12,n)\), the mirror replacement cannot change whether Lin–Pei holds.

Every endpoint separately obeys

\[
\boxed{
\operatorname{den}\!\left(\frac{N_Uc_U}{24}\right)
\mid\dim H_n,
}
\tag{2}
\]

where \(N_U\) is the order of the native twist on \(\operatorname{Rep}(U)\). Passing to the local category of an extension can decrease that twist order and therefore strengthen this divisor. These statements apply to complex, potentially nonunitary VOAs.

The complementary [simple-current analysis](simple-current-mirror-residue.md) realizes its coupling matrix as an actual cyclic orbifold and includes fixed-point multiplicities. It supplies the opposite-prime transfer; (1) or (2) can then supply the remaining prime. The new arguments here are author derivations awaiting independent review, with no novelty claim.

## Setup and finite support

Use the actual paired construction from [host character control](reverse-host-character-control.md). The factors \(U,R\) have conformal vectors \(e_U,e_R\), with

\[
\omega_H=e_U+e_R,
\qquad c_U+c_R=24n.
\]

The original host and the reconstructed mirror host both contain this full conformal pair. The [accepted completion theorem](../../lin-pei-divisibility-2/work/holomorphic-completion-cft.md) supplies CFT type in its stated scope. It is not replaced by a new zero-weight assumption.

Write

\[
f_i=q^{h_i-c_U/24}\sum_{r\ge0}d_i(r)q^r,
\qquad
g_j=q^{k_j-c_R/24}\sum_{s\ge0}e_j(s)q^s,
\]

and put \(M=Q-I\). All coefficients are actual module dimensions. The changed sector support that can contribute at the critical grade is contained in

\[
\mathcal S_\Delta(n)=
\{(i,j):M_{ij}\ne0,\quad n-h_i-k_j\in\mathbb Z_{\ge0}\}.
\tag{3}
\]

Let \(N_\Delta\) be the least common multiple of the denominators of the \(h_i\) occurring in this set. Empty support gives \(\Delta D=0\), so it requires no denominator test. Actual character gaps may remove further pairs from (3), strengthening the test; using the displayed upper bound on support is always valid.

Define two finite matrices:

\[
K_{ij}(n)=
\sum_{r+s=n-h_i-k_j}d_i(r)e_j(s),
\]

\[
E_{ij}(n)=
\sum_{r+s=n-h_i-k_j}(h_i+r)d_i(r)e_j(s).
\tag{4}
\]

The first records dimensions and the second left conformal energy. Thus

\[
\Delta D=\sum_{i,j}M_{ij}K_{ij}(n),
\qquad
\Delta E=\sum_{i,j}M_{ij}E_{ij}(n).
\tag{5}
\]

No formal modular invariant is substituted for a VOA here: \(Q\) comes from the realized extension, and both spaces whose traces are subtracted exist.

## Partial energy trace

For any eligible endpoint \(X\) of central charge \(24n\), let \(D_X=\dim X_n\). The accepted [critical trace-state identity](../output/result.md#comparison-with-the-critical-trace) says

\[
\operatorname{Tr}_{X_n}o(a)=\frac{D_X}{12}B_X(\omega_X,a)
\qquad(a\in X_2).
\]

The two commuting conformal vectors are orthogonal for the normalized invariant form, so

\[
B_X(\omega_X,e_U)=B_X(e_U,e_U)=\frac{c_U}{2}.
\]

Since \(o(e_U)=L_0^U\), this gives the exact identity

\[
\boxed{
\operatorname{Tr}_{X_n}L_0^U=\frac{c_U D_X}{24}.
}
\tag{6}
\]

Alternatively, in the paired character description, \((q\partial_q f)^{\mathsf T}Qg\) is a meromorphic weight-two modular form with no upper-half-plane pole. Its constant term vanishes by the residue theorem. Expanding it gives precisely (6). This alternative uses the actual branching characters and their modular covariance, not any extra integrality premise.

The spectrum of \(L_0^U\) on a simple \(U\)-module is \(h_i+\mathbb Z_{\ge0}\). Consequently \(N_UL_0^U\) has integer spectrum on the finite-dimensional space \(X_n\). Taking its trace in (6) proves (2).

Subtract (6) for the two endpoints. Equations (4) and (5) give

\[
\Delta E=\frac{c_U\Delta D}{24}.
\]

Every term in \(N_\Delta\Delta E\) is an integer: the changed pairs outside (3) contribute nothing, while \(N_\Delta(h_i+r)\in\mathbb Z\) for the remaining pairs. Therefore

\[
\frac{N_\Delta c_U\Delta D}{24}\in\mathbb Z,
\]

which proves (1). Negative entries of the virtual difference \(M\) cause no problem; they subtract integer traces.

The right conformal factor gives the same scalar denominator for a paired support. Twist matching makes the denominators of \(h_i\) and \(k_j\) agree on every supported pair, and

\[
\frac{Nc_R}{24}=Nn-\frac{Nc_U}{24}.
\]

Thus simply repeating the calculation with the other factor does not add a second independent congruence.

## Condensation strengthens the available divisor

Let \(A\) be the left conformal extension and \(N_A\) the twist order on its local module category. Every simple \(A\)-module restricts to \(U\)-modules with the same twist, hence

\[
N_A\mid N_U.
\]

Its central charge is still \(c_U\). Applying (2) to the conformal factor \(A\) of the new host gives

\[
q_A\mid D_{H_A},
\qquad
q_A:=\operatorname{den}\left(\frac{N_Ac_U}{24}\right).
\tag{7}
\]

If \(N_U=sN_A\), multiplication by \(s\) can only reduce a rational denominator, so

\[
q_U\mid q_A.
\tag{8}
\]

This is a monotonic arithmetic obstruction under mirror condensation. It does not assert that the endpoint coefficient itself is conserved. The critical support version (1) can be sharper than either global twist-order test.

For example, an actual factor with central charge \(14/5\) and simple-module weights \(0,2/5\pmod1\) has \(N_U=5\) and

\[
\frac{N_Uc_U}{24}=\frac7{12}.
\]

Every eligible holomorphic endpoint containing that factor has \(12\mid D_X\), whatever its total central charge and whatever actual mirror replacement is made over the base. The affine VOA \(G_{2,1}\) supplies such a factor; its central charge and module weights are recorded in Grady–Lam–Tener–Yamauchi, [arXiv:1811.02180v2, Table 1](https://arxiv.org/html/1811.02180v2). More generally the same conclusion holds for an actual realization with those twist residues and \(c_U\equiv14/5\pmod{24}\). No unitarity or extremality assumption on that realization is needed for the trace argument.

This illustrates a construction obstruction based on the conformal factor, not a survey of endpoint dimensions. In contrast, a single Ising factor has \(N_U=16\), \(c_U=1/2\), and only forces \(3\mid D_X\). The criterion is therefore not a universal substitute for the original problem.

## Several commuting factors

There is a joint form that retains correlations between conformal weights. Suppose a common full rational conformal base factors as \(U_1\otimes\cdots\otimes U_r\), with central-charge vector \(\mathbf c\). For every changed joint sector that can reach degree \(n\), take its weight vector

\[
\mathbf h_\alpha\pmod{\mathbb Z^r}\in(\mathbb Q/\mathbb Z)^r,
\]

and let \(G_\Delta\) be the finite subgroup generated by these vectors. Applying (6) to each factor and reducing the actual virtual energy traces modulo integers gives

\[
\boxed{
\Delta D\,\frac{\mathbf c}{24}
\pmod{\mathbb Z^r}\in G_\Delta.
}
\tag{9}
\]

Choose a common denominator \(L\) for the displayed vectors and \(\mathbf c/24\). If \(d_\Delta\) is the order of \(\mathbf c/24+G_\Delta\) in

\[
\bigl((L^{-1}\mathbb Z)/\mathbb Z\bigr)^r/G_\Delta,
\]

then \(d_\Delta\mid\Delta D\). This finite abelian-group calculation can be implemented by Smith normal form. It is the joint linear trace constraint furnished by the stated spectral support; it is not an assertion that every vector satisfying it is realizable.

Equivalently, every integer vector \(\mathbf a\) with \(\mathbf a\cdot\mathbf h_\alpha\in\mathbb Z\) on that support gives

\[
\operatorname{den}\left(\frac{\mathbf a\cdot\mathbf c}{24}\right)
\mid\Delta D.
\]

This can improve the separate-factor tests when the extension support correlates their twists.

## Actual simple-current replacement

The [companion derivation](simple-current-mirror-residue.md) supplies the branching matrix in terms of an actual bosonic simple-current subgroup \(J\):

\[
Q_{ik}
=\mathbf1_{Q_J(i)=0}\sum_{a\in J}\delta_{k,a\cdot i}.
\tag{10}
\]

This formula includes fixed-point resolution. If a stabilizer acts projectively, its irreducible projective representations contribute branching multiplicities \(\dim\pi\), and \(\sum_\pi(\dim\pi)^2=|J_i|\) yields exactly (10). Resolution choices do not provide an adjustable critical coefficient.

For cyclic order two or three, the same note identifies the realized mirror host with the corresponding cyclic orbifold, including its genuine twisted modules and phase-free trace covariance. The accepted elliptic transfer theorem then gives

\[
p=2:\quad2D_{H_A}\equiv D_H\pmod3,
\qquad
p=3:\quad3D_{H_A}\equiv D_H\pmod4.
\tag{11}
\]

These are opposite-prime controls. The remaining same-prime change is exactly \(t-u\) at order two and \(2(t-u)\) at order three, for actual critical untwisted and twisted multiplicities defined in that note. The finite support theorem (1), the endpoint theorem (7), or the joint condition (9) can constrain precisely this remainder.

For example, assume the old host satisfies Lin–Pei. For an order-two replacement, (11) supplies the ternary component, so it is sufficient that

\[
v_2(q_A)\ge\max(0,2-v_2(n)).
\]

For an order-three replacement, (11) supplies the dyadic component; it is sufficient that \(3\mid n\) or \(3\mid q_A\). Analogous conditions using the divisor of \(\Delta D\) in (1) transfer the old endpoint's congruence directly.

## Remaining construction problem

This batch rules out every actual mirror construction whose cleared energy spectrum supplies the required denominator, and makes the test depend on finite branching support rather than an uncontrolled character constant. It also removes fixed-point resolution as a possible free parameter in the simple-current mechanism.

No actual minimum-zero nonunitary seed and extension were found whose remaining critical trace violates Lin–Pei. When the spectral divisor is too small, neither the trace argument nor opposite-prime transfer forces the remaining congruence. The unspecified quantity is still an actual low-energy multiplicity difference, not a freely chosen modular constant. No hypothetical modular invariant or character vector is reported as a VOA.
