# Graded extension mode relation

For the actual case-IIb endpoint, the lattice charge-translation zero modes are nilpotent and annihilate an explicit commutant contribution to the critical quantum sector. Their commutator contains no identity term. The complete nonzero-mode calculation gives the finite lower-grade recurrence (13) below; it retains the vacuum contraction together with every other OPE term.

These facts obstruct the proposed replacement of categorical simple-current invertibility by an invertible operator on the critical weight space. They do not prove that all possible OPE arguments fail. No relation forcing \(3\mid nt\) or \(4\mid nt\) is obtained here. The companion [graded commutant note](graded-commutant-residue.md) addresses the full critical higher-Zhu image.

## Actual setup

Use the established [case-IIb construction](inner-neighbor-realization.md). Write

\[
X=\bigoplus_{i\in\mathbb Z/p}\mathcal X_i,\qquad
\mathcal X_i=\bigoplus_{a\in J^\perp}
C_a\otimes V_{a+i\delta+L},
\]

where \(p=2\) or \(3\), \(\delta\in L^*\setminus L\), \(R=q(\delta)\in\mathbb Z_{>0}\), and \(J=\langle\delta+L\rangle\). The actual inverse quantum symmetry \(\gamma\) acts on \(\mathcal X_i\) as \(\zeta_p^i\). Define

\[
E_i(m)=(\mathcal X_i)_m,\qquad
t=\dim E_1(n),\qquad c_X=24n.
\]

The conformal pair \(C_J\otimes V_{L_J}\) inside \(X\), where \(C_J=\bigoplus_{j\in J}C_j\) and \(L_J=L+\mathbb Z\delta\), has the grading

\[
\gamma|_{C_J\otimes V_{L_J}}
=\sigma_C^{-1}\otimes\sigma_L.
\tag{1}
\]

Every operator below is an actual mode of a state in \(X\), acting on actual finite-dimensional homogeneous spaces. No modular invariant or abstract fusion rule is treated as an operator realization.

For homogeneous \(u\) of weight \(d\), use \(Y(u,z)=\sum_m u_mz^{-m-1}\) and \(o(u)=u_{d-1}\). The grading and commutator formulas used below are recorded in [Mason–Tuite, *Vertex operators and modular forms*, Sections 2.3 and 4.1](https://library.slmath.org/books/Book57/files/40mason.pdf). They are consequences of the VOA Jacobi identity and hold on every homogeneous grade, not just a module's lowest grade.

## Exact lattice commutator

Choose

\[
e=e^\delta,\qquad f\in\mathbb C^\times e^{-\delta}
\]

with the scalar normalized so that \(e_{2R-1}f=\mathbf1\). Define the complete Schur states by

\[
\exp\left(\sum_{r\ge1}\frac{\delta_{-r}}r z^r\right)\mathbf1
=\sum_{s\ge0}S_s(\delta)z^s.
\]

The standard lattice vertex operator formula gives

\[
Y(e,z)f=z^{-2R}\sum_{s\ge0}S_s(\delta)z^s,
\qquad
e_jf=S_{2R-1-j}(\delta)\quad(0\le j\le2R-1).
\tag{2}
\]

The lattice construction, including its exponential and normal-ordering conventions, is given in [Huang–Jing, arXiv:2104.05223v4, Section 2, equations (2.3)–(2.7)](https://arxiv.org/html/2104.05223v4).

Put \(E=o(e)=e_{R-1}\) and \(F=o(f)=f_{R-1}\). The actual commutator is

\[
\boxed{
[E,F]=
\sum_{j=0}^{R-1}\binom{R-1}{j}
o\!\left(S_{2R-1-j}(\delta)\right).
}
\tag{3}
\]

All Schur states on the right have positive weight, between \(R\) and \(2R-1\). The identity term in (2) would be \(j=2R-1\), but its coefficient is

\[
\binom{R-1}{2R-1}=0.
\tag{4}
\]

Thus the leading vacuum pole of the OPE gives no Weyl relation \([E,F]=\mathbf1\) on \(X_n\).

For \(R=1\), (3) is the usual \([E,F]=\delta_0\). Already for \(R=2\), the complete relation is

\[
[E,F]=\frac16\bigl(o(\delta_{-1}^3\mathbf1)-\delta_0\bigr).
\tag{5}
\]

It is not legitimate to replace \(o(\delta_{-1}^3\mathbf1)\) by \(\delta_0^3\). On \(X_n\), normal ordering gives the finite operator

\[
\begin{aligned}
o(\delta_{-1}^3\mathbf1)
={}&\delta_0^3
+6\delta_0\sum_{r=1}^n\delta_{-r}\delta_r\\
&+3\sum_{\substack{r,s\ge1\\r+s\le n}}
\left(
\delta_{-r}\delta_{-s}\delta_{r+s}
+\delta_{-r-s}\delta_r\delta_s
\right).
\end{aligned}
\tag{6}
\]

The displayed sums are the oscillator return terms. Formula (5) follows by retaining the derivative pieces in \(S_2,S_3\) before taking zero modes; those derivative terms cancel the quadratic term, while (6) remains.

## Sector trace at fixed grade

The operators \(E,F\) map \(E_i(m)\) to \(E_{i+1}(m)\) and \(E_{i-1}(m)\), respectively. Define

\[
A_i(m)=\operatorname{Tr}_{E_i(m)}FE.
\]

Cyclicity between the two finite-dimensional spaces gives the exact equation

\[
\operatorname{Tr}_{E_i(m)}[E,F]
=A_{i-1}(m)-A_i(m).
\tag{7}
\]

Equivalently, on the whole grade,

\[
\operatorname{Tr}_{X_m}\!\left(\gamma^b[E,F]\right)
=(\zeta_p^b-1)
\operatorname{Tr}_{X_m}\!\left(\gamma^bFE\right).
\tag{8}
\]

The right side involves the actual return \(FE\), not \(\dim E_i(m)\). Neither a nonzero fusion-to-vacuum morphism nor the leading pole in (2) permits replacing that return by an identity map.

## All lower-grade return

There is a uniform formula retaining the other modes. Let \(u,v\in X_d\), \(d>0\), have quantum grades \(+1,-1\), and normalize their vacuum coefficient as

\[
u_{2d-1}v=\kappa\mathbf1.
\]

This applies to the lattice pair with \(d=R,\kappa=1\). It also applies to homogeneous paired fields from \(C_{\pm\delta}\) whenever their nonzero evaluation is chosen, with the order of the two fields adjusted to the grading in (1).

For an integer \(r\ge0\), set

\[
A_r=u_{d+r-1},\qquad B_r=v_{d-r-1}.
\]

Thus \(A_r\) lowers conformal degree by \(r\) and increases quantum degree by one; \(B_r\) reverses those changes. Their complete commutator is

\[
\begin{aligned}
Q_r=[A_r,B_r]
&=\sum_{j=0}^{2d-1}
\binom{d+r-1}{j}\,o(u_jv)\\
&=\kappa\binom{d+r-1}{2d-1}I
+\sum_{j=0}^{2d-2}
\binom{d+r-1}{j}\,o(u_jv).
\end{aligned}
\tag{9}
\]

Terms vanish beyond \(j=2d-1\) by CFT grading. For \(r=0\), (9) has no identity contribution. For \(r\ge d\), the identity contribution is present, together with the other OPE states in the second line.

Define the actual finite traces

\[
a_{r,i}(m)=\operatorname{Tr}_{E_i(m)}B_rA_r,\qquad
q_{r,i}(m)=\operatorname{Tr}_{E_i(m)}Q_r.
\tag{10}
\]

The first return factors through \(E_{i+1}(m-r)\), so \(a_{r,i}(m)=0\) for \(m<r\). Cyclicity, with the intermediate quantum and conformal degrees retained, gives

\[
q_{r,i}(m)=a_{r,i-1}(m+r)-a_{r,i}(m).
\tag{11}
\]

For \(r>0\), rewrite this at quantum degree \(i+1\) and conformal degree \(m-r\):

\[
a_{r,i}(m)=q_{r,i+1}(m-r)+a_{r,i+1}(m-r).
\tag{12}
\]

Iteration terminates below grade \(r\), and hence

\[
\boxed{
a_{r,i}(m)=
\sum_{s=1}^{\lfloor m/r\rfloor}
q_{r,i+s}(m-sr).
}
\tag{13}
\]

Combining (9) and (13) gives, without an omitted contact term,

\[
\begin{aligned}
a_{r,i}(m)
=\sum_{s=1}^{\lfloor m/r\rfloor}
\bigg(&
\kappa\binom{d+r-1}{2d-1}
\dim E_{i+s}(m-sr)\\
&+\sum_{j=0}^{2d-2}
\binom{d+r-1}{j}
\operatorname{Tr}_{E_{i+s}(m-sr)}o(u_jv)
\bigg).
\end{aligned}
\tag{14}
\]

All quantum indices are modulo \(p\). This is an exact recurrence in actual finite-dimensional spaces. It includes both the vacuum contraction and the traces of every remaining singular OPE coefficient.

For comparison, the complete iterate identity recovering the vacuum coefficient is

\[
\kappa I=
\sum_{j=0}^{2d-1}(-1)^j\binom{2d-1}{j}
\left(
u_{2d-1-j}v_{j-1}
+v_{2d-2-j}u_j
\right).
\tag{15}
\]

Each summand preserves total degree, but its intermediate degree varies. The two degree-preserving products occur at different values of \(j\), and the remaining terms do not disappear. Equation (15) is another exact way to see why retaining only \(o(u)o(v)\) does not recover \(\kappa I\).

## Actual block missed by lattice zero modes

The literal sector decomposition contains

\[
K_i(n)=(C_{-i\delta})_n\otimes\mathbf1_{V_{L_J}}
\subseteq E_i(n).
\tag{16}
\]

In particular, \(\dim(C_{-\delta})_n\) is an actual contribution to \(t\). It may be zero in a particular degree; its vanishing or divisibility is not assumed.

For every positive-weight lattice state \(a\),

\[
o(a)\mathbf1=0
\]

by the VOA creation property. Thus every such lattice zero mode, including \(E,F\), annihilates (16). The lattice zero-mode algebra acts on this block through its vacuum character, with multiplicity given by the actual commutant coefficient.

Separate zero modes from \(C_J\) preserve this block and act there as their ordinary zero modes on \((C_J)_n\). More generally, separate zero modes from the two conformal factors preserve their two individual conformal energies. Therefore adding those separate coset zero modes reduces the question on (16) to a graded multiplicity question in the actual \(C_J\)-module; it does not remove that question by a lattice identity.

A zero mode of a tensor-product state is different from the product of its two zero modes. For \(u\in(C_J)_d\),

\[
o(u\otimes e^\delta)
=\sum_{r\in\mathbb Z}
u_r\otimes e^\delta_{\,d+R-2-r}.
\tag{17}
\]

The sum is finite on each vector. On a vector \(v\otimes\mathbf1\), with \(v\in(C_J)_n\), the creation property makes (17) exactly

\[
o(u\otimes e^\delta)(v\otimes\mathbf1)
=
\sum_{s=0}^{n-R}
\left(u_{d+R-1+s}v\right)
\otimes\frac{L_{-1}^{\,s}e^\delta}{s!},
\tag{18}
\]

where the sum is empty if \(n<R\). The coset vectors on the right have weights \(n-R-s\). This formula retains the mixed lower-grade contribution instead of treating an intertwiner as an invertible map. Any useful constraint from (18) must control those actual lower coset modes and the corresponding return through the opposite field.

## Nilpotence and the representative

Every degree-preserving mode carrying nonzero lattice charge \(\delta\) increases the Heisenberg momentum by \(\delta\). Only finitely many momenta occur in \(X_n\). Consequently \(E\), and likewise a mixed zero mode of charge \(\delta\), is nilpotent on \(X_n\).

The accepted nonnegative old commutant gradings give a quantitative bound. A nonzero \(m\)-fold charge shift within \(X_n\) would connect momenta \(\lambda\) and \(\lambda+m\delta\), both with

\[
q(\lambda)\le n,\qquad q(\lambda+m\delta)\le n.
\]

The triangle inequality implies

\[
m^2R\le4n.
\tag{19}
\]

In particular,

\[
E^m=0\quad\text{if }m>2\sqrt{n/R},
\qquad
E=0\quad\text{if }R>4n.
\tag{20}
\]

The same one-step bound applies to every degree-preserving mixed field of lattice charge \(\delta\).

Replacing \(\delta\) by \(\delta+\ell\), \(\ell\in L\), preserves the actual automorphism on the original VOA, the isotropic class, the endpoint and its quantum-sector labeling. Such representatives can have arbitrarily large norm. Thus the selected exponential zero mode can vanish identically on the critical grade while the actual coefficient \(t\) stays unchanged. Choosing a shorter representative may provide nonzero operators, but never an invertible charge-translation operator on the finite grade.

## Remaining input

Equations (3), (13)–(15), and (18) provide the requested finite mode relations with all grade changes retained. They do not close to a scalar multiple of \(nt\). At degree zero shift, the identity OPE pole is absent; with a nonzero shift, the exact return includes lower quantum-sector dimensions and traces of other OPE coefficients. The actual zero-charge commutant block (16) remains outside the control of the pure lattice zero-mode algebra.

This is a precise obstruction to the proposed charge-translation shortcut. A further argument could still use additional relations among the actual commutant OPE coefficients or the mixed elliptic grading described in the construction note. No divisibility of \(nt\), and no VOA counterexample to that divisibility, follows from the mode identities alone as used here.
