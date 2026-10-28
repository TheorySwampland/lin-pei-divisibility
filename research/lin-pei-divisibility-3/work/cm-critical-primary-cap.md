# The critical weight-four functional and its CM cap

For every actual integral weight-four primary \(b\), the good-CM coefficient from the preceding calculation satisfies
\[
\boxed{G_b(E,\eta)\equiv\operatorname{Tr}_{V_n}o(b)\pmod{3R}.}
\tag{1}
\]
The evaluated divided descendant consequently recovers twice the critical energy times this trace, modulo three. This is an equality of integral functionals on the primal primary lattice. Its physical representing state is generally dual, and the equality does not extend the evaluator to that dual state.

The complete weight-four trace state is computed below. Besides its vacuum Virasoro component, it contains a specified descendant of lower-grade weight-two trace states and an actual weight-four primary component. Both divided \(L_1\) corrections in its original critical coevaluation are retained. The accepted weight-two trace identity is used without re-audit.

## Integral constant-term comparison

Work with the original conformal seed over a DVR \(R\) above three, and assume \(n\ge1\). For an integral weight-four primary \(b\), the accepted [primary modular calculation](cm-primary-evaluation-ideal.md) gives
\[
F_b=\Delta^n Z_b=c_4G_b,\qquad
G_b\in M_{12n}(R).
\]
Since the vacuum coefficient of \(Z_b\) is zero, \(G_b\) vanishes at the cusp. Therefore
\[
\frac{G_b}{\Delta^n}=P_b(j)
=\sum_{m=0}^{n-1}p_m(b)j^m,\qquad p_m(b)\in R.
\tag{2}
\]
The integral coefficients follow either from the integral modular-form basis or by subtracting the leading terms of powers of \(j=q^{-1}+744+\cdots\). Thus
\[
Z_b=c_4P_b(j),\qquad
t_b:=\operatorname{Tr}_{V_n}o(b)=\operatorname{CT}_q(c_4P_b(j)).
\]

For every \(m>0\), define the fixed integer
\[
C_m=\frac13\operatorname{CT}_q(c_4j^m).
\tag{3}
\]
It is an integer. Indeed, \(c_4\equiv1\pmod3\), and
\[
\Delta\equiv q\prod_{\ell\ge1}(1-q^{3\ell})^8\pmod3.
\]
Consequently \(j\equiv q^{-1}A(q^3)\), with \(A\in\mathbb F_3[[q]]\). If \(3\nmid m\), the constant term of \(j^m\) is zero modulo three by its exponent support. If \(m=3r\), Frobenius gives
\(\operatorname{CT}(j^{3r})=\operatorname{CT}(j^r)\) modulo three. Induction proves (3). This argument works modulo the full ideal \(3R\), without replacing it by the residue field of \(R\).

There is therefore an exact finite correction:
\[
\boxed{
t_b=p_0(b)+3\sum_{m=1}^{n-1}C_m p_m(b),\qquad
G_b(E,\eta)
=16^n\left(t_b-3\sum_{m=1}^{n-1}C_m p_m(b)\right).
}
\tag{4}
\]
Here \(j(E)=0\) and \(\Delta(E,\eta)=16\). Since \(16^n\equiv1\pmod3\), (4) proves (1). No surjectivity of the VOA's primary-to-modular-form map is used. The geometric convention remains \(c_6(E,\eta)=-96\beta\), \(\beta^2=-3\), as fixed in the preceding note.

## Complete physical trace state

Normalize the invariant form by \(B(\mathbf1,\mathbf1)=1\), write \(D=\dim V_n\), and define
\[
B(\tau_4,x)=\operatorname{Tr}_{V_n}o(x)\qquad(x\in V_4).
\tag{5}
\]
Let \(u_i,u^i\) be physically \(B\)-dual bases of the full critical grade \(V_n\), and set \(E^{[j]}=L_1^j/j!\). The weight-four version of the accepted [complete trace-Casimir construction](../../lin-pei-divisibility/work/full-grade-trace-casimir.md#exact-trace-state) is
\[
\boxed{
\tau_4=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(E^{[k]}u_i\bigr)_{\,2n-j-k-5}E^{[j]}u^i.
}
\tag{6}
\]
To derive it, apply skew symmetry to \(x_3u_i\), move each divided translation across \(B\) as \(E^{[j]}\), and use the invariant adjoint formula on the resulting \(u_{j+3}\). Every term has weight four. Both Möbius corrections are needed unless the entire critical grade is quasiprimary.

For a basis of \(S_n\), the original coevaluation belongs to
\[
S_n\otimes_R S_n^\#,\qquad
S_h^\#=\{v\in V_{h,K}:B(v,S_h)\subset R\}.
\]
Consequently \(\tau_4\in S_4^\#\), because it represents traces of integral primal mode operators. Equation (6) does not put \(\tau_4\) in \(S_4\).

The first descendant correction can be checked without projecting any state. If \(\tau_3\) represents the same critical trace on \(V_3\), zero-mode adjointness and vanishing of current traces give
\[
\tau_3=-\frac12T\tau_2=-\frac{D}{24}T\omega,
\qquad
\boxed{L_1\tau_4=-3\tau_3=\frac D8T\omega.}
\tag{7}
\]
Here \(T=L_{-1}\), and the accepted identity is \(\tau_2=(D/12)\omega\).

## Lower-primary descendant

For each physical grade \(m\), let \(\kappa_m\in V_2\) represent its complete weight-two trace:
\[
B(\kappa_m,x)=\operatorname{Tr}_{V_m}o(x).
\]
Write \(d_m=\dim V_m\). Current traces vanish, so \(L_1\kappa_m=0\), while \(L_2\kappa_m=md_m\mathbf1\). Hence the actual characteristic-zero primary state
\[
p_m^{(2)}=\kappa_m-\frac{md_m}{12n}\omega
\tag{8}
\]
is well defined. Its integrality is not asserted.

For a weight-two primary \(p\), ordinary mode ordering gives the exact trace formula
\[
\operatorname{Tr}_{V_n}o(L_{-2}p)
=(n+2)\operatorname{Tr}_{V_n}o(p)
+4\sum_{r=1}^n\sigma_1(r)
\operatorname{Tr}_{V_{n-r}}o(p).
\tag{9}
\]
For example, the two terms
\(\operatorname{Tr}_{V_n}(L_{-m}p_{m+1})\) and
\(\operatorname{Tr}_{V_n}(p_{1-m}L_m)\)
each reduce by cyclicity to \(2m\sum_{a\ge1}\operatorname{Tr}_{V_{n-am}}o(p)\). Summing over \(m\) yields (9).

The first term in (9) vanishes at the critical grade by the accepted weight-two trace identity. Define the primary state
\[
\rho_2=4\sum_{r=1}^n\sigma_1(r)p_{n-r}^{(2)},
\qquad
Q(p)=L_{-2}p-\frac3{10}T^2p.
\tag{10}
\]
The two-state Gram calculation is
\[
\begin{pmatrix}
B(L_{-2}p,L_{-2}q)&B(L_{-2}p,T^2q)\\
B(T^2p,L_{-2}q)&B(T^2p,T^2q)
\end{pmatrix}
=
\begin{pmatrix}12n+8&12\\12&40\end{pmatrix}B(p,q).
\]
Thus \(L_1Q(p)=0\), \(Q(p)\) is orthogonal to \(T^2q\), and
\[
B(Q(p),L_{-2}q)
=\frac{2(30n+11)}5 B(p,q).
\tag{11}
\]
It follows that the complete weight-two-primary descendant component of \(\tau_4\) is
\[
\boxed{\frac5{2(30n+11)}Q(\rho_2).}
\tag{12}
\]
The factor \(30n+11\) is a unit above three. The fraction in (8) and the physical duals inside each \(\kappa_m\) remain present.

## Vacuum component and primary remainder

Put
\[
U=L_{-2}^2\mathbf1,\qquad W=L_{-4}\mathbf1,\qquad
\mathcal C_n=\sum_{r=1}^n
\bigl(n\sigma_3(r)-r\sigma_1(r)\bigr)d_{n-r}.
\]
The ordinary normal-order formula
\[
o(U)=L_0^2+2L_0+2\sum_{m\ge1}L_{-m}L_m
\]
gives
\[
\operatorname{Tr}_{V_n}o(U)=n(n+2)D+4\mathcal C_n,\qquad
\operatorname{Tr}_{V_n}o(W)=3nD.
\tag{13}
\]
The lower-grade correction in the first equality follows from
\[
\operatorname{Tr}_{V_n}L_{-m}L_m
=2\sum_{\substack{a\ge1\\am\le n}}
(nm^3-am^2)d_{n-am}.
\]
For \(c=24n\), the physical vacuum Gram matrix is
\[
\begin{pmatrix}
c(c+8)/2&3c\\3c&5c
\end{pmatrix},
\qquad
\det=576n^2(60n+11).
\]
Solving its two actual trace equations gives
\[
\alpha=
\frac{n(5n+1)D+20\mathcal C_n}
{24n(60n+11)},\qquad
\delta=
\frac{n(11n+2)D-4\mathcal C_n}
{8n(60n+11)}.
\tag{14}
\]
Consequently the full decomposition is
\[
\boxed{
\tau_4=
\alpha U+\delta W
+\frac5{2(30n+11)}Q(\rho_2)+t_4,
\qquad t_4\in\mathcal P_4.
}
\tag{15}
\]
The positive-mode checks are explicit. One has \(3\alpha+5\delta=D/8\), giving (7); (9)–(12) supply exactly the primary part of \(L_2\tau_4\); and (13) supplies \(L_4\tau_4=3nD\,\mathbf1\). The remaining \(L_3\) component vanishes because the one-point trace of a current primary is zero, and the Virasoro Ward recursion makes the traces of its descendants zero as well. The same observation removes descendants of weight-three primaries. Thus the remainder in (15) is truly primary, with no suppressed current term.

Formula (15) is over \(K\). In particular, the Gram denominators and the projection (8) are displayed rather than assumed to define integral state operations.

## Evaluated divided descendant and mixed cap

Let \(\mathcal P=\mathcal P_4\cap S_4\). For \(b\in\mathcal P\), all descendant components in (15) pair to zero, so
\[
B(t_4,b)=t_b.
\tag{16}
\]
Thus \(t_4\) represents an integral functional on \(\mathcal P\), and belongs to its physical dual lattice \(\mathcal P^\#\). It need not belong to \(\mathcal P\), or even be an integral projection of \(\tau_4\) inside \(S_4^\#\).

Define the actual evaluated functional
\[
\Psi(b)=
\ell_z\left(\frac13L_{-2}^4b\right).
\]
The [completed descendant calculation](cm-primary-evaluation-ideal.md#good-coordinate-correction), including the geometric \(c_6\) sign and all Ward contacts, proves
\[
\Psi(b)\in R,\qquad
\Psi(b)\equiv2nG_b(E,\eta)\pmod{3R}.
\]
Combining this with (4) gives the precise primal cap comparison
\[
\boxed{
\Psi(b)\equiv2n\,B(t_4,b)
=2n\,\operatorname{Tr}_{V_n}o(b)\pmod{3R}
\qquad(b\in\mathcal P).
}
\tag{17}
\]
Equivalently, the two functionals differ by an element of
\(3\operatorname{Hom}_R(\mathcal P,R)\). This retains the full \(R/3R\) class.

Equation (17) is not an evaluated physical self-cap. Such a cap would require applying the functional to \(t_4\) or to the original physical-dual basis vectors. The available integrality theorem and (17) have domain \(\mathcal P\), whereas those vectors lie in \(\mathcal P^\#\). Contracting a primal functional with the canonical mixed coevaluation merely produces its physical-dual representing vector; closing a second physical leg is the missing operation.

In particular, substituting \(b=t_4\) into (17), or asserting integrality of \(\Psi(t_4)\), would add the unproved dual-evaluation premise. The corrected trace state (6), its lower-grade component (12), and the primary Gram lattice in (16) make that premise explicit. The result identifies the actual critical primary functional carried by the CM descendant; it does not annihilate that functional or prove the Lin–Pei divisibility. No unitarity assumption is used.
