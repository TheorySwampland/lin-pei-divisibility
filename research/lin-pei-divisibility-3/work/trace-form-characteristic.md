# An integral operator source for the corrected critical trace form

Research date: 2026-10-28. The critical trace-form operator has a canonical correction that kills the derivative-current sector while retaining the dyadic conformal eigenvalue. On a specified lattice of quasiprimary states, that corrected form is the supertrace of an explicit finite integral operator-valued bilinear operation. Its source includes an actual integral symmetrized half-product, both zero-mode insertions, and the lower-grade vacuum contacts.

The construction supplies an integral map to the algebraic dual. It does not make the corresponding state endomorphism integral across the physical Gram map. The distinction is essential: the uncorrected full trace-form operator already has eigenvalue \(-1/2\) on an actual eligible central-charge-24 VOA whose target scalar is integral. A characteristic-polynomial proof must therefore preserve the selected conformal component rather than asserting integrality of the whole original operator.

These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full. The actual integral Tate evaluator and elliptic Gram cone are used as accepted source constructions, not re-audited.

## The complete trace-form source

Work with an eligible arithmetic representative of the original character and its conformal seed \(S\) over a DVR \(R\), with fraction field \(K\). Put

\[
c=24n,\qquad P=S_n,\qquad D=\operatorname{rank}_R P,
\qquad \rho_n(a)=a_1|_{V_n}\quad(a\in V_2).
\tag{1}
\]

For \(A\in\operatorname{End}_K(V_n)\), retain the complete state

\[
\Phi_n(A)=(-1)^n\sum_{i,j,k\geq0}(-1)^j
\bigl(L_1^{[k]}Au_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i,
\tag{2}
\]

where \(u_i,u^i\) are the original invariant-form dual bases in grade \(n\). The complete trace-Casimir formula gives

\[
B(\Phi_n(A),a)=\operatorname{Tr}_{V_n}(A\rho_n(a)).
\tag{3}
\]

Define the actual operator

\[
K_n=\Phi_n\circ\rho_n.
\]

It is self-adjoint for \(B\), and

\[
\boxed{
B(K_na,b)=\operatorname{Tr}_{V_n}(\rho_n(a)\rho_n(b)),
\qquad
K_n\omega=n\tau_n=\lambda\omega,\quad
\lambda=\frac{nD}{12}.
}
\tag{4}
\]

For \(a\in S_2\), formula (2) has integral primal inputs and original dual inputs and lands in \(S_2^\#\). Every divided descendant in (2) is retained. Thus the actual integral trace form is a map \(S_2\to S_2^*\); the state operator \(K_n\) also uses the inverse physical Gram map.

The [integral Tate two-point kernel](integral-chiral-evaluation.md#an-integral-tate-two-point-kernel) supplies precisely the integral trace evaluator for primal insertions and their full mode returns. Its vacuum normalization and generic holomorphic rank-one quotient do not identify the physical dual with \(S_2\). The [elliptic residue comparison](integral-elliptic-duality.md#the-physical-pairing-as-a-three-term-complex) retains that difference in its two marked discriminant degrees.

## The derivative-current eigenvalue is fixed by actual Ward relations

Write \(T=L_{-1}\), let

\[
\mathcal Q_2=\ker(L_1:V_2\to V_1),
\qquad
\kappa(x,y)\mathbf1=x_1y\quad(x,y\in V_1).
\]

Self-contragredience gives \(L_1V_1=0\). The actual orthogonal decomposition is

\[
V_2=TV_1\perp\mathcal Q_2,
\qquad
B(Tx,Ty)=2B(x,y)=-2\kappa(x,y).
\tag{5}
\]

On \(V_n\), \(\rho_n(Tx)=-x_0\) is skew-adjoint, whereas \(\rho_n(a)\) is self-adjoint for \(a\in\mathcal Q_2\). Hence

\[
\operatorname{Tr}_{V_n}\bigl(\rho_n(Tx)\rho_n(a)\bigr)=0.
\tag{6}
\]

This keeps the current and quasiprimary sectors separate for both \(B\) and the actual two-insertion form, without assuming that an integral seed splits orthogonally.

Let \(Z=\operatorname{Tr}_Vq^{L_0-n}\), and put

\[
\Sigma_n=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},
\qquad
\beta=\operatorname{CT}(E_2Z)=D-24\Sigma_n.
\tag{7}
\]

The two-current normal-order relation is

\[
\operatorname{Tr}_V(x_0y_0q^{L_0-n})
=F_{x_{-1}y}
+\frac{E_2-1}{12}\kappa(x,y)Z,
\tag{8}
\]

where \(F_a=\operatorname{Tr}_Vo(a)q^{L_0-n}\). To see the coefficient directly, the two nonzero-frequency returns each contribute
\(\kappa(x,y)\sum_{m\geq1}m q^m/(1-q^m)\,Z\); the current-bracket zero-mode trace vanishes. Since \(B(\omega,x_{-1}y)=\kappa(x,y)\), the complete critical trace identity gives

\[
\operatorname{Tr}_{V_n}x_0y_0
=\frac{\beta}{12}\kappa(x,y).
\tag{9}
\]

Combining (4)–(6) and (9) proves the actual spectral identity

\[
\boxed{K_n|_{TV_1}=-\frac{\beta}{24}I.}
\tag{10}
\]

The uncorrected full operator need not be integral even when Lin–Pei holds. Van Ekeren–Möller–Scheithauer construct a strongly rational holomorphic central-charge-24 VOA with weight-one Lie algebra \(C_{4,10}\) in [arXiv:1507.08142v2, Theorem 8.1](https://arxiv.org/html/1507.08142v2#S8). For that actual VOA,

\[
n=1,\qquad D=\dim C_4=36,\qquad
\Sigma_1=1,\qquad\beta=12.
\]

Thus \(K_1\) has the eigenvalue \(-1/2\) on the nonzero space \(TV_1\), while its conformal eigenvalue is \(\lambda=3\). A nonintegral rational eigenvalue prevents \(K_1\) from preserving any full finite free lattice. This single construction tests the proposed full-operator integrality mechanism; it is not a divisibility survey or a counterexample to the target.

## An integral current quotient retaining the conformal line

The actual integral operator

\[
J=2I-TL_1: S_2\longrightarrow S_2
\tag{11}
\]

vanishes on \(TV_1\) and is \(2I\) on \(\mathcal Q_2\). Its zero mode is

\[
\rho_n(Ja)=\rho_n(a)+\rho_n(a)^\dagger.
\tag{12}
\]

Here the weight-two adjoint formula is
\(\rho_n(a)^\dagger=\rho_n(a)+(L_1a)_0\), and \(o(TL_1a)=-(L_1a)_0\). Thus using \(J\) alone doubles the quasiprimary source at two.

There is a useful specified lattice quotient after the accepted bounded refinement. Set

\[
M=R\omega+12S_2,\qquad
Q=I-\frac12TL_1,\qquad
L=Q(M)=R\omega+6J(S_2)\subset S_2\cap\mathcal Q_2.
\tag{13}
\]

Although \(Q\) is defined over \(K\), its displayed restriction to \(M\) is integral into the original seed. It induces an isomorphism of \(R\)-lattices

\[
M/(M\cap TV_1)\xrightarrow{\sim}L.
\tag{14}
\]

The lattice \(L\) is full in \(\mathcal Q_2\), and it retains the saturated conformal line \(L\cap K\omega=R\omega\), because \(L\subset S_2\) and \(\omega\in L\). Moreover,

\[
\boxed{B(L,L)\subset12R.}
\tag{15}
\]

Indeed \(B(\omega,Jx)=2B(\omega,x)\); the conformal cross terms in (13) have a factor twelve, while the last pairing has a factor \(36\). No closure of \(L\) under all vertex products is asserted or needed: it is a source lattice of actual quasiprimary states inside the original mode-closed seed.

## The corrected operator and its integral half-product

Define

\[
H_n=2K_n+\frac{\beta}{12}I.
\tag{16}
\]

It kills \(TV_1\), preserves \(\mathcal Q_2\) over \(K\), and

\[
\boxed{
H_n\omega=\nu\omega,\qquad
\nu=\frac{(2n+1)D}{12}-2\Sigma_n.
}
\tag{17}
\]

At a dyadic prime with \(n\) odd, \(2n+1\) and \(n\) are units, so

\[
\nu\in R\quad\Longleftrightarrow\quad
\frac{nD}{12}\in R.
\tag{18}
\]

No corresponding all-prime equivalence is imposed: the correction here is aimed at the unresolved dyadic sector.

For \(a,b\in L\), define the symmetric actual state

\[
m(a,b)=\frac14(a_1b+b_1a).
\tag{19}
\]

This state is integral. In fact, write \(a=r\omega+6u\), \(b=t\omega+6v\), with \(u,v\in J(S_2)\subset S_2\cap\mathcal Q_2\). Then

\[
\boxed{
m(a,b)=rt\omega+6rv+6tu+9(u_1v+v_1u)\in S_2.
}
\tag{20}
\]

All currents are allowed. No identity \(u_1v=v_1u\) is used. The symmetric sum in (19) is essential when a derivative-current correction is present.

Invariant adjointness for quasiprimary \(a,b\) gives

\[
B(\omega,m(a,b))=B(a,b).
\]

Consequently the complete holomorphic trace-state identity evaluates this integral state as

\[
\operatorname{Tr}_{V_n}o(m(a,b))
=\frac D{12}B(a,b).
\tag{21}
\]

Thus the corrected two-insertion form has the exact integral source

\[
\boxed{
B(H_na,b)
=\operatorname{Tr}_{V_n}
\bigl(\rho_n(a)\rho_n(b)+\rho_n(b)\rho_n(a)+o(m(a,b))\bigr)
-2\Sigma_nB(a,b).
}
\tag{22}
\]

This formula retains both zero-mode insertions, the symmetrized half-product, and the lower-grade contact. Every input state and every mode in the first trace is integral on the original critical lattice \(P\).

## A finite integral operator-valued realization

The last term in (22) also has a literal finite source. Form the graded free module

\[
\mathscr W_n
=S_n\ \oplus\
\bigoplus_{r=1}^n
\left(S_{n-r}^{\oplus\,2\sigma_1(r)}\right)_{\mathrm{odd}},
\tag{23}
\]

with the first summand even. It is only an auxiliary finite superspace of actual VOA grades; no new vertex algebra or holomorphic extension is asserted.

For \(a,b\in L\), let \(\Omega_n(a,b)\) act on \(S_n\) by

\[
\rho_n(a)\rho_n(b)+\rho_n(b)\rho_n(a)+o(m(a,b)),
\]

and on every lower odd summand by \(B(a,b)I\). The latter scalar is the actual vacuum product \(a_3b\), since \(a,b\) are quasiprimary of weight two. All these blocks are integral, and

\[
\boxed{
\Omega_n(a,b)\in\operatorname{End}_R(\mathscr W_n),
\qquad
\operatorname{str}_{\mathscr W_n}\Omega_n(a,b)
=B(H_na,b).
}
\tag{24}
\]

This is a canonical operator-valued bilinear source, not merely an assertion that the numerical trace matrix has integral entries. Its ordinary characteristic polynomials on the two parity summands, and their exterior-power coefficients, are integral. It uses no invariant-form dualization in the construction of \(\Omega_n\).

## What the characteristic series evaluates on the selected state

At the conformal input, \(m(\omega,\omega)=\omega\), so the actual blocks are

\[
\Omega_n(\omega,\omega)|_{S_n}
=n(2n+1)I,\qquad
\Omega_n(\omega,\omega)|_{\mathrm{odd}}=12nI.
\tag{25}
\]

Their integral superdeterminant series is therefore

\[
\boxed{
\operatorname{sdet}\bigl(I+z\Omega_n(\omega,\omega)\bigr)
=
\frac{(1+n(2n+1)z)^D}
{(1+12nz)^{2\Sigma_n}}
\in R[[z]].
}
\tag{26}
\]

The linear coefficient is

\[
n(2n+1)D-24n\Sigma_n
=12n\,\nu
=B(H_n\omega,\omega).
\tag{27}
\]

Thus the constructed integral characteristic operation evaluates the physical pairing with the selected output. It has not divided by \(B(\omega,\omega)=12n\). Neither parity block in (25) has eigenvalue \(\nu\); their integral characteristic polynomials consequently do not yet supply a monic integral equation for that selected eigenvalue.

Rescaling \(z\) by \(1/(12n)\) would instead produce

\[
\frac{(1+(2n+1)z/12)^D}{(1+z)^{2\Sigma_n}},
\]

but its integrality is not supplied by (24). That rescaling restores exactly the physical normalization that must still be justified. No formal logarithmic coordinate is being treated as integral in making this distinction.

## The remaining Gram-cone map

Let \(b_L:L\to L^*\) be the physical Gram map. The finite operator source (24) defines an integral map

\[
h_L:L\longrightarrow L^*,\qquad
h_L(a)(b)=\operatorname{str}\Omega_n(a,b).
\tag{28}
\]

Over \(K\), this is precisely

\[
h_L=b_LH_n.
\tag{29}
\]

It therefore gives an actual degree-one map on the original Gram complex \([L\xrightarrow{b_L}L^*]\). Turning it into an integral state endomorphism requires an integral lift through \(b_L\), not only the primal two-insertion evaluator.

The selected output still has its bounded physical mark. By (15), \(e=[\omega/12]\) is defined in \(L^\#/L\), and (28) gives \(\nu\omega\in L^\#\). Its class is

\[
[\nu\omega]=(2n+1)[\tau_n]
\quad\text{in }L^\#/L,
\tag{30}
\]

because the subtraction \(2\Sigma_n\omega\) is integral. Its residue linking with the fixed divided stress state is

\[
B(\nu\omega,\omega/12)=n\nu\pmod R.
\tag{31}
\]

For odd \(n\) at two, these unit factors preserve the selected defect. The current quotient and the half-product construction have not erased it.

The [full elliptic Gram cone](integral-elliptic-duality.md#the-physical-pairing-as-a-three-term-complex) and the [integral primal evaluator](integral-chiral-evaluation.md#an-actual-derived-current-evaluator) therefore have a new explicit interface: (24)–(29). The remaining task is an actual holomorphic relation lifting this marked map, or otherwise obtaining a monic integral equation for \(\nu\) with its original normalization. No such lift or equation is proved here.
