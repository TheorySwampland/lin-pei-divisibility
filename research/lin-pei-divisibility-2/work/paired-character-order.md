# Paired character order

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for this new task. This note replaces the character-basis integrality assumption in [dyadic pairing lattice](dyadic-pairing-lattice.md) by an automatic invariant arithmetic order. It then identifies the finite obstruction to descending a certificate from a chosen tensor lattice to that order. A separate bounded-denominator theorem can retain the full modulus four even when the chosen lattice does not make the character vector integral. These statements do not prove that the obstruction vanishes or that the denominator bound holds for every actual base.

## Characteristic-zero pairing datum

Retain the actual conformal base and eligible pairing endpoints from [nonunitary rectangular transfer](nonunitary-rectangular-transfer.md). In particular, the actual base has a specified factorization

\[
\operatorname{Rep}(U)\simeq
\mathcal C^{\boxtimes m}\boxtimes
(\mathcal C^{\mathrm{rev}})^{\boxtimes m},
\qquad c(U)=24n,
\tag{1}
\]

and its actual pairing extensions are \(V_\pi\), \(\pi\in S_m\). The author completion theorem supplies endpoint eligibility in its recorded scope. One may instead assume those endpoints directly.

Choose a number field \(K\) containing the actual finite modular representation and a prime \(\mathfrak p\mid2\). Write

\[
R=(\mathcal O_K)_{\mathfrak p},\qquad
\varpi R=\mathfrak pR,\qquad e=v_\varpi(2).
\tag{2}
\]

All valuations below are normalized by \(v_\varpi(\varpi)=1\). Retain the characteristic-zero paired identification, with the same native character normalization and dual labeling as in the previous note:

\[
E=\operatorname{End}_K(F),\qquad F=H_K^{\otimes m},
\qquad
\sigma(\gamma)=\operatorname{Ad}_{\rho(\gamma)^{\otimes m}}.
\tag{3}
\]

Let \(\Gamma\) be the finite image of this conjugation action. Scalar ambiguity in the factor matrices does not affect (3). The character column becomes an \(E\)-valued function

\[
X(\tau)=\sum_r C_r q^r,
\qquad
X(\gamma\tau)=\sigma(\gamma)X(\tau),
\qquad
Z_{V_\pi}(\tau)=\operatorname{Tr}(P_\pi X(\tau)).
\tag{4}
\]

The exponents have a common denominator and only finitely many are negative. In the original factor-label basis, let \(H_0\) be the free \(R\)-lattice, \(F_0=H_0^{\otimes m}\), and

\[
M_0=\operatorname{End}_R(F_0).
\tag{5}
\]

The actual integral character coefficients imply \(C_r\in M_0\). No assertion that \(\sigma(\Gamma)M_0=M_0\) is made. The purpose of this note is to dispense with that assertion.

## Canonical invariant arithmetic order

Define

\[
\mathcal B=\bigcap_{\gamma\in\Gamma}\sigma(\gamma)M_0,
\qquad
\mathcal B^\#=\{x\in E:\operatorname{Tr}(bx)\in R
\text{ for every }b\in\mathcal B\}.
\tag{6}
\]

The finite intersection \(\mathcal B\) is a full \(R\)-order, stable under \(\Gamma\). The trace form is preserved by conjugation, and every matrix order \(M_0\) is trace-self-dual. Dualizing the finite lattice intersection therefore gives

\[
\boxed{\mathcal B^\#=
\sum_{\gamma\in\Gamma}\sigma(\gamma)M_0.}
\tag{7}
\]

In particular, \(\mathcal B^\#\) is invariant and contains every actual Fourier coefficient \(C_r\).

Every pairing permutation is retained without changing its normalization:

\[
\boxed{P_\pi\in\mathcal B.}
\tag{8}
\]

Indeed, \(P_\pi\) preserves \(F_0\), and it commutes with every diagonal tensor action \(\rho(\gamma)^{\otimes m}\). It thus belongs to every order in the intersection (6). The ordinary trace pairing between \(\mathcal B\) and \(\mathcal B^\#\) is perfect; no rescaled trace or global-dimension denominator is introduced.

**Arithmetic theorem.** For every \(b\in\mathcal B\), the scalar function

\[
f_b(\tau)=\operatorname{Tr}(bX(\tau))
\tag{9}
\]

is integral over \(R[j]\). In particular, for \(\tau_0=i\) or \(\rho\), all values \(f_b(\tau_0)\) are integral over \(R\), and

\[
\boxed{X(\tau_0)\in
\mathcal B^\#\otimes_R\widetilde R}
\tag{10}
\]

for the integral closure \(\widetilde R\) in a finite field extension containing these values.

To prove this, every modular translate of (9) has \(R\)-integral Fourier coefficients: its row is \(\sigma(\gamma)^{-1}b\in\mathcal B\subset M_0\), while the coefficients \(C_r\) lie in \(M_0\). Take the monic product over the finite orbit of \(f_b\). Its symmetric coefficients are full modular functions, holomorphic on the upper half-plane with finite cusp poles, and have \(R\)-integral Fourier expansions. Subtracting leading Laurent terms times powers of \(j\) puts those coefficients in \(R[j]\). Evaluation at \(j(i)=1728\) or \(j(\rho)=0\) proves scalar integrality. Apply this to an \(R\)-basis of \(\mathcal B\) and use its trace-dual basis to obtain (10).

This proof does not require ordinary characters to be linearly independent. The original simple-label lattice need not be modularly invariant. The automatic replacement is the dual pair \((\mathcal B,\mathcal B^\#)\), rather than a claim that an arbitrary invariant lattice has integral character coordinates.

## A tensor lattice and its denominator

Choose a lattice \(H\subset H_K\) invariant under a finite linear lift of the factor modular image. Its projective image is finite: the homomorphism from the projective linear group of \(H_K\) to the conjugation group on \(\operatorname{End}(H_K^{\otimes m})\) is injective, since a tensor power is scalar only when the original operator is scalar. A finite projective image admits a finite linear lift after a finite extension: choose determinant-one representatives of its finitely many elements; products differ by roots of unity of order dividing \(\dim H_K\). One may enlarge this finite central group to include the specified finite-order elliptic normalization. Scalar roots of unity are local units, so they do not affect lattice stability. Summing the finitely many translates of \(H_0\) now constructs \(H\).

Put

\[
F_H=H^{\otimes m},\qquad
M=\operatorname{End}_R(F_H).
\tag{11}
\]

This is an invariant, trace-self-dual matrix order, and \(P_\pi\in M\) for every permutation. In particular, the integral factor lattice needed for the representation calculation exists. What is not automatic is the integrality of \(X(\tau_0)\) in this chosen order.

The relevant actual-coefficient defect is

\[
\delta_H=
\min\{d\in\mathbb Z_{\ge0}:
\varpi^d C_r\in M\text{ for every Fourier coefficient }C_r\}.
\tag{12}
\]

It is finite, since \(M_0\) and \(M\) are commensurable. It uses the actual coefficient matrices, and can be smaller than a bound obtained from all of \(M_0\).

Because \(M\) is modularly invariant and trace-self-dual, the same finite-orbit proof applied to \(\varpi^{\delta_H}X\) gives

\[
\boxed{\varpi^{\delta_H}X(\tau_0)
\in M\otimes_R\widetilde R.}
\tag{13}
\]

Thus a bounded denominator, rather than exact character-coordinate integrality, is sufficient for a quantitative descent statement.

Let \(t=\sigma(S)\), acting on \(M\). Suppose a pairing combination

\[
Y=\sum_\pi c_\pi P_\pi,\qquad c_\pi\in\mathbb Z,
\tag{14}
\]

has a modulus-four certificate in the chosen tensor order:

\[
Y\in(t-1)M+4M.
\tag{15}
\]

This is the output of the previous exterior or rectangular theorem when its representation-theoretic hypotheses hold for \(H/4H\). No additional Young identity is used here.

Since \(X(i)\) is \(t\)-fixed, (13) and (15) imply

\[
v_\varpi\!\left(\sum_\pi c_\pi P_{V_\pi}(1728)\right)
\ge 2e-\delta_H.
\tag{16}
\]

The displayed sum is a rational integer. Consequently

\[
v_2\!\left(\sum_\pi c_\pi P_{V_\pi}(1728)\right)
\ge
\max\!\left\{0,\left\lceil 2-\frac{\delta_H}{e}\right\rceil\right\}.
\tag{17}
\]

In particular,

\[
\boxed{\delta_H<e
\quad\Longrightarrow\quad
\sum_\pi c_\pi\dim(V_\pi)_n\equiv0\pmod4.}
\tag{18}
\]

Here the inherited identity \(\dim(V_\pi)_n\equiv P_{V_\pi}(0)\pmod{24}\), together with \(1728\equiv0\pmod4\), makes (17) a statement about the desired critical dimensions. The strict inequality in (18) permits a nonzero denominator of valuation less than that of \(2\). It follows from rationality of the final integer, not from incorrectly contracting a residue-field congruence to modulus four. If \(\delta_H=e\), the general bound gives parity; if \(\delta_H\ge2e\), it gives no positive dyadic divisibility.

For base change of a fixed lattice, the normalized ratio \(\delta_H/e\) does not improve merely by extending the coefficient field: both valuations scale by the ramification degree. Choosing a different lattice after extension is a separate operation and can change the defect and residual block type. The same argument applies to any certificate modulo \(p^s\), with lower bound \(\lceil s-\delta/e\rceil\) for the rational integer's \(p\)-valuation.

## Exact finite descent defect

The automatic arithmetic order and the chosen tensor order need not contain one another. In particular, if \(H\) is the orbit-sum factor lattice, its tensor power involves independent modular translates in each slot. The order \(\mathcal B\) in (6) only tests simultaneous diagonal translates. One must not infer \(\mathcal B\subset M\) from that construction.

Use their intersection:

\[
\mathcal O=\mathcal B\cap M,\qquad D=M/\mathcal O.
\tag{19}
\]

It is an invariant full order, contains all \(P_\pi\), and has finite index in \(M\). Every row in \(\mathcal O\) has an integral elliptic value by (9). The exact obstruction to descending a chosen certificate (15) to this arithmetic order is

\[
\boxed{
\mathcal D_4(\mathcal O,M)=
\frac{\mathcal O\cap((t-1)M+4M)}
{(t-1)\mathcal O+4\mathcal O}.
}
\tag{20}
\]

Equivalently, it is the kernel of the natural map

\[
\operatorname{coker}\!\left(t-1:\mathcal O/4\mathcal O
\to\mathcal O/4\mathcal O\right)
\longrightarrow
\operatorname{coker}\!\left(t-1:M/4M\to M/4M\right).
\tag{21}
\]

This is a finite module killed by four. For a pairing combination already satisfying (15), its class in (20) vanishes exactly when it has a full modulus-four certificate with both rows in \(\mathcal O\). Such vanishing proves the desired congruence by (9). This is exact for the specified arithmetic order; it is not asserted to characterize every possible identity of the actual characters.

There is a simpler norm formulation for these invariant pairing combinations. Write

\[
N=1+t+t^2+t^3.
\tag{22}
\]

Because \(tY=Y\) and \(R\) has characteristic zero,

\[
Y\in(t-1)M+4M
\quad\Longleftrightarrow\quad
Y\in NM.
\tag{23}
\]

For the forward implication, write \(Y=(t-1)x+4y\) and apply \(N\): \(4Y=4Ny\), hence \(Y=Ny\). The reverse implication is the integral identity \(N=(t-1)(t^2+2t+3)+4\). The same equivalence holds with \(M\) replaced by \(\mathcal O\).

Therefore the obstruction for an invariant \(Y\) is precisely

\[
[Y]\in
\ker\!\left(
\mathcal O^{C_4}/N\mathcal O
\longrightarrow M^{C_4}/NM
\right).
\tag{24}
\]

If \(Y=Nh\) with \(h\in M\), the class of \(h\) in \(D\) has norm zero. Its class in

\[
\widehat H^{-1}(C_4,D)=\ker(N:D\to D)/(t-1)D
\tag{25}
\]

maps to (24) by the connecting homomorphism for \(0\to\mathcal O\to M\to D\to0\). Concretely, take any lift of the class to \(M\), apply \(N\), and reduce modulo \(N\mathcal O\). Changing the lift adds a norm from \(\mathcal O\), so this is well-defined. This exhibits the obstruction inside the finite conductor quotient.

One can also retain a selected numerical defect

\[
\delta_Y=
\min\{d\ge0:\varpi^dY\in N\mathcal O\}.
\tag{26}
\]

It is the annihilation exponent of the specific class (24), rather than the size of the entire quotient. It is finite and at most \(2e\), because \(4Y=NY\) and \(Y\in\mathcal O\). Equation (17) remains valid with \(\delta_H\) replaced by \(\delta_Y\). In particular \(\delta_Y<e\) suffices for full divisibility by four even when the chosen certificate does not descend without a multiplier.

## Conductor bound and scope

The conductor cost has a direct lattice interpretation:

\[
\begin{aligned}
\mathfrak c(\mathcal O,M)
&=\{a\in R:aM\subset\mathcal O\}\\
&=\{a\in R:aM\subset M_0\}.
\end{aligned}
\tag{27}
\]

Indeed, if \(aM\subset M_0\), invariance of \(M\) implies \(aM\subset\sigma(\gamma)M_0\) for every \(\gamma\), hence \(aM\subset\mathcal B\cap M\). The reverse implication follows from \(\mathcal O\subset M_0\).

Let the elementary-divisor exponents of \(H\) relative to \(H_0\) have width

\[
w=\alpha_{\max}-\alpha_{\min}.
\tag{28}
\]

The tensor lattice \(H^{\otimes m}\) has relative width \(mw\). In elementary-divisor coordinates, a matrix unit from the \(j\)-th to the \(i\)-th basis vector acquires valuation \(\alpha_i-\alpha_j\). Consequently

\[
\boxed{\mathfrak c(\mathcal O,M)=\varpi^{mw}R,\qquad
\delta_H\le mw,\qquad
\delta_Y\le\min\{mw,2e\}.}
\tag{29}
\]

The bound for \(\delta_H\) uses trace-self-duality: \(\varpi^{mw}M\subset M_0\) is equivalent to \(\varpi^{mw}M_0\subset M\). The bound for \(\delta_Y\) follows from \(Y=Nh\) and \(\varpi^{mw}h\in\mathcal O\).

Thus no separate guessed discriminant or global-dimension denominator is needed for the lattice comparison: its full-order cost is exactly the relative width. Actual Fourier coefficients, or the selected norm class, can lower that cost.

This changes the remaining premise in a concrete way. The existence of an invariant lattice and an arithmetic normalization for every pairing row is automatic from the finite paired representation and actual integral character coefficients. A useful modulus-four certificate still has to survive the finite defect (20), or meet one of the bounds \(\delta_H<e\) or \(\delta_Y<e\). Neither arbitrary choice of a stable tensor lattice nor mere existence of all pairing endpoints forces those conditions. A lattice change can change the residual elliptic block type that made the original certificate useful.

The conclusions concern all-cusp arithmetic of the actual character vector. They neither construct the common conformal base nor assert an integral categorical model for every VOA. No family scan, independent proof audit, status/result edit, or commit was performed.
