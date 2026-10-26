# Stress excursion carrier

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) was reread in full. The actual seed Virasoro ladder gives an all-length countertest to a proposed finite carrier for the [common seed transfer](charged-seed-transfer.md): a constant matrix carrier reproducing every unscaled return through length \(2r\) must have dimension at least \(r+1\). This strengthens the earlier single-excursion countertest without introducing a hypothetical VOA.

There is a positive finite-precision result. All these returns modulo \(p^s\) have a carrier of dimension at most \(p^s\), retaining every excursion that can affect that modulus. Nevertheless, the actual stress-coevaluation contraction has an exactly growing selected trace conductor at three when \(3\nmid nm\). Clearing that source before using the finite carrier changes the arithmetic question. Neither statement determines the conductor or cancellation of the complete original charged defect.

## Actual seed ladder

Let \(V\) be an eligible VOA with central charge \(24n\), \(n>0\). Put

\[
H=V_n,\qquad D=\dim H,
\qquad m>\max(n,3),\qquad h=nm,
\tag{1}
\]

where \(m\) may in particular be an allowed auxiliary prime. All conclusions concerning a nonzero trace or a carrier lower bound assume \(H\ne0\). If \(H=0\), the selected operators and traces below are zero, and no such lower bound is asserted.

Define the actual seed operators

\[
E_+=\frac{L_m}{m},\qquad E_-=\frac{L_{-m}}m,
\qquad H_m=\frac{L_0}{m}+n\left(m-\frac1m\right),
\qquad T_m=E_++E_-.
\tag{2}
\]

The Virasoro relation gives

\[
[E_+,E_-]=2H_m,
\qquad [H_m,E_\pm]=\mp E_\pm,
\qquad E_+H=0,
\qquad H_m|_H=hI.
\tag{3}
\]

For \(u\in H\), set \(u_j=E_-^ju\). Then

\[
\boxed{
E_+u_j=a_j(h)u_{j-1},\qquad
a_j(h)=j(2h+j-1),\qquad
T_mu_j=u_{j+1}+a_j(h)u_{j-1}.}
\tag{4}
\]

The term with \(j=0\) in the lowering expression is zero. The original top need not be Virasoro primary: \(m>n\) supplies the only annihilation condition used in (3).

Let \(P_n\) be the seed grading projector. Equation (4) proves

\[
\boxed{P_nT_m^kP_n=\mu_k(h)I_H,}
\qquad
\mu_0=1,\quad \mu_{2r+1}=0,
\tag{5}
\]

where \(\mu_k(h)\in\mathbb Z[h]\). These are actual mode returns. They are not obtained by inserting \(P_n\) between adjacent factors.

There is an exact recurrence that retains all intermediate levels. If
\(T_m^ku=\sum_jb_{k,j}u_j\), then

\[
\boxed{
b_{0,j}=\delta_{0j},\qquad
b_{k+1,j}=b_{k,j-1}+(j+1)(2h+j)b_{k,j+1},
\qquad \mu_k=b_{k,0}.}
\tag{6}
\]

Coefficients outside \(0\le j\le k\) are zero. A closed path of length \(2r\) has height at most \(r\); its highest possible seed grade is \(n+mr\). Equivalently, \(\mu_{2r}\) is the sum over Dyck paths of length \(2r\), with a downward step from height \(j\) weighted by \(a_j(h)\). The first values are

\[
\mu_2=2h,\qquad
\mu_4=4h(3h+1),\qquad
\mu_6=8h(15h^2+15h+4).
\tag{7}
\]

Thus finite recurrences are available, but the exact recurrence (6) uses a growing set of heights.

## Exact carrier lower bound

By a constant matrix carrier for these scalar returns through length \(K\), mean a finite-dimensional vector space \(C\), one endomorphism \(A\), a vector \(v\in C\), and a linear functional \(\lambda\in C^*\), such that

\[
\lambda(A^kv)=\mu_k(h),\qquad 0\le k\le K.
\tag{8}
\]

The data may depend on \(m,n\). For each fixed \(m,n\), the same \(A,v,\lambda\) must serve all indicated lengths. A coefficient-dependent matrix, a nonconstant recurrence, or a carrier that preserves only the final combined charged coefficient is a different assertion.

For every \(r\ge0\), the moment Hankel determinant is

\[
\boxed{
\det\bigl(\mu_{i+j}(h)\bigr)_{0\le i,j\le r}
=\prod_{k=0}^{r} k!(2h)_k\ne0,}
\tag{9}
\]

where \((2h)_k=(2h)(2h+1)\cdots(2h+k-1)\).

To prove (9), choose \(u\in H\) with \(B(u,u)\ne0\), possible because the normalized invariant form is symmetric and nondegenerate on \(H\) in characteristic zero. Virasoro adjointness gives \(E_+^\dagger=E_-\), and the distinct seed grades are orthogonal. Hence

\[
\frac{B(u_i,u_j)}{B(u,u)}
=\delta_{ij}j!(2h)_j.
\tag{10}
\]

Each \(T_m^ku\) is \(u_k\) plus a linear combination of lower \(u_j\), by (4). The change of basis through level \(r\) is triangular with diagonal one. Its Gram matrix is precisely the Hankel matrix in (9), because \(T_m\) is self-adjoint. This proves (9) and uses no positive form or unitarity.

On the other hand, a carrier (8) factors its Hankel matrix as

\[
\bigl(\lambda A^i\bigr)_{0\le i\le r}
\bigl(A^jv\bigr)_{0\le j\le r},
\]

so its rank is at most \(\dim C\). Therefore

\[
\boxed{K\ge2r\quad\Longrightarrow\quad\dim C\ge r+1.}
\tag{11}
\]

In particular, no fixed finite matrix carrier reproduces every actual stress-ladder return, even at one fixed auxiliary prime. Taking \(r=m\) also excludes a dimension bound independent of \(m\) for a carrier preserving all these words through length \(2m\). This does not exclude a special carrier after the original selected coefficients have been combined.

## Finite precision carrier

There is nevertheless an exact integral reduction at any prescribed precision. On the free ladder with basis \(u_0,u_1,\ldots\), work modulo \(p^s\), with \(h\in\mathbb Z\). Since

\[
a_{p^s}(h)=p^s(2h+p^s-1)\equiv0\pmod{p^s},
\tag{12}
\]

the span of \(u_j\) for \(j\ge p^s\) is stable under both ladder operators modulo \(p^s\). The quotient on \(u_0,\ldots,u_{p^s-1}\) therefore gives

\[
\boxed{\text{a carrier of rank }p^s\text{ for all }\mu_k(h)\pmod{p^s}.}
\tag{13}
\]

This is also immediate from the path formula: every return that crosses the boundary must later use the downward edge at that boundary, whose coefficient is divisible by \(p^s\). Thus (13) retains every excursion relevant to the specified precision; it is not an unjustified top projection. It is uniform in the length and in the integer parameter \(h\).

At three and precision one the first zero edge gives a sharper explicit calculation. If \(h\equiv0\), it is \(a_1\); if \(h\equiv1\), it is \(a_2\); if \(h\equiv2\), it is \(a_3\). In the second case the two-dimensional quotient satisfies \(T_m^2=2I\). In the third case its three-dimensional quotient satisfies \(T_m^3=2T_m\). Consequently

\[
\boxed{\mu_{2r}(h)\equiv2^rh\pmod3\qquad(r\ge1).}
\tag{14}
\]

In particular, every positive even moment is a three-adic unit when \(3\nmid h\).

The quotient (13) concerns ordinary ladder words, not the full divided coordinate operators. Writing \(E_\pm^{[r]}=E_\pm^r/r!\), their actual return is

\[
P_nE_+^{[r]}E_-^{[r]}P_n
=\binom{2h+r-1}{r}I_H.
\]

For every \(r=p^k>2h-1\), Lucas's formula makes this scalar congruent to one modulo \(p\). Thus arbitrarily high divided excursions can return nontrivially even at precision one; the ordinary-word stable tail cannot be promoted to a full divided-operator quotient without a separate argument. This is a scope restriction on (13), not a surviving term in the complete selected charged coefficient.

## Actual stress pairing contraction

The conformal line has its actual normalized form

\[
B(\omega,\omega)=12n,\qquad
\Gamma_\omega=\frac1{12n}\omega\otimes\omega.
\tag{15}
\]

For a weight-two label \(a\), use the linear actual mode operation

\[
\mathcal L_m(a)=\frac{a_{m+1}+a_{1-m}}m,
\qquad \mathcal L_m(\omega)=T_m.
\tag{16}
\]

Evaluate the \(2r\) legs of \(\Gamma_\omega^{\otimes r}\), in their displayed order, by the product of these operations followed by the ordinary trace on \(H\). The result is the literal finite scalar

\[
\boxed{
\mathcal J_{r,m}
=\frac1{(12n)^r}\operatorname{Tr}_H(P_nT_m^{2r}P_n)
=\frac{D\mu_{2r}(nm)}{(12n)^r}.}
\tag{17}
\]

All intermediate seed levels are those in (6); no independent dual basis is inserted along the ladder. If \(V_2=\mathbb C\omega\), (15) is the **full actual weight-two seed coevaluation**. Otherwise (17) is the specified conformal-line contraction only, and no integral orthogonal projection from all of \(V_2\) is claimed. The accepted [conformal-line existence result](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result) supplies an eligible example with \(n=2^{10414}\); its existence alone is used, without a new family calculation.

Assume now \(D>0\), \(3\nmid n\), and \(3\nmid m\). Equation (14) proves the exact valuation

\[
\boxed{v_3(\mathcal J_{r,m})=v_3(D)-r\qquad(r\ge1).}
\tag{18}
\]

The factors \(m^{-1}\) in the actual modes are units at three. For a DVR with \(e=v_\pi(3)\), the valuation in (18) becomes \(e(v_3(D)-r)\). In particular, choosing \(r=m\) gives an unbounded selected trace conductor as the allowed auxiliary primes grow, for this explicitly specified mode evaluation.

The distinction between source clearing and selected clearing is exact here. On the rank-one source lattice \(R\omega\), the tensor \(\Gamma_\omega^{\otimes r}\) has conductor \(re\). Its evaluated scalar has conductor

\[
\boxed{\delta_{\mathrm{trace}}(r)=e\max(0,r-v_3(D)).}
\tag{19}
\]

Multiplication by the full source clearing scalar gives an integral moment, to which the finite-precision carrier (13) applies. It does not give a bounded conductor for the unscaled scalar (17). Computing that scalar modulo \(3^s\) after division requires the unscaled moment at precision \(3^{r+s}\), together with its actual divisibility. The rank bound supplied by (13) then grows with \(r\).

## Consequence for the selected transfer

Equations (9)–(14) distinguish an exact finite recurrence from a fixed finite characteristic-zero carrier and from a finite carrier at a prescribed arithmetic precision. Generic finiteness of seed data cannot identify these three statements. Equation (18) further shows that a fixed external grade and an actual mode recurrence do not, by themselves, give a uniform trace conductor after repeated seed coevaluations.

The scalar (17) is **not** identified with \(\tau_{\mathrm{rel}}\), either complete original contraction, or the charge-averaged difference of \(Z_0\) and \(Z_2\). The root specialization, full coordinate transformation, other seed grades, and the specified coefficient extractions in the common transfer can cancel the displayed mode contributions. No surviving pole in the complete selected trace follows from (18). Likewise the scalar source conductor in (19) is not substituted for an original neutral or charged-top conductor.

The new concrete restriction is on a termwise carrier or termwise tensor-norm argument that promises to preserve every seed excursion before that cancellation. Such an argument must accommodate the growing Hankel rank and the explicit pairing poles above. A recurrence or Cartier construction for the **combined** selected coefficients remains a separate possible route, as does the inserted modular comparison of the actual fused states. The universal Lin–Pei assertion remains unresolved.
