# Divided-string final filler

Author derivation, 2026-10-25, continuing from clean commit 0cfd4caa. The [entry](../ENTRY.md) was read in full, together with the current next step. The actual divided-string pair from the preceding batch has an actual final compensator. Its last polynomial obstruction is congruent modulo three to the highest-weight polynomial of an actual descendant of the original glue state.

The inputs are the [actual divided-string pair](divided-descendant-glue.md#the-actual-first-pair-and-its-retained-final-test), the [coordinate binomial section](coordinate-binomial-zhu.md), and [all-order coordinate trace integrality](all-order-verma-integrality.md). The new [certificate](divided-string-final-filler.py) computes only the specified two second traces and one first trace using the reusable PBW trace engine; no earlier certificate or full-grade enumeration is executed.

## Parameter and state

Keep the coefficient DVR \(S\) above three, its fraction field \(F\), uniformizer \(\varpi\), and

\[
c=24n=2\kappa,\qquad 3\nmid n,\qquad
e=v_\varpi(3),\qquad a=40n+1.
\tag{1}
\]

Write \(\mathcal B=(\mathcal B_c)_{>0}\) for the actual coordinate vacuum lattice and \(\mathcal K=\pi(A+C)_{>0}\) for the actual projected row. The accepted weight-eight vector satisfies

\[
\mathcal B[8]=\Lambda_8^0\perp Sz,
\qquad
\mathcal K[8]=\Lambda_8^0\perp\varpi^{-r}Sz,
\qquad 0\le r\le v_\varpi(a).
\tag{2}
\]

Use the actual divided coefficients of the integral negative \(L_{-2}\) flow,

\[
\mathsf F_j=\frac{L_{-2}^j}{j!},
\qquad
u=(\mathsf F_6+\mathsf F_3)z,
\qquad q=\mathsf F_4z,
\qquad a_6=\mathsf F_6z.
\tag{3}
\]

For a homogeneous state \(b\), let \(T_\ell(b)\) be its universal Verma trace at descendant level \(\ell\). The normalized polynomials used here are

\[
P_b=T_0(b),
\qquad D_b=T_1(b)-P_b-\left(T_1(b)-P_b\right)(0),
\]
\[
G_b=T_2(b)-T_1(b)-P_b
-\left(T_2(b)-T_1(b)-P_b\right)(0).
\tag{4}
\]

Extend them linearly to the two-weight state \(u\). Set

\[
H=G_u+D_q,
\qquad R=4200\kappa^2+6610\kappa-251.
\tag{5}
\]

The exact polynomial \(H\) has degree nine. The needed arithmetic statement concerns its complete Newton expansion, rather than evaluations at selected central charges.

## Uniform Newton calculation

Let \(b_j(x)=\binom{x}{j}\), and write \(\operatorname{Bin}_S^0=\bigoplus_{j\ge1}Sb_j\). The new calculation gives

\[
\boxed{
H\equiv-b_5+b_7
\equiv P_{a_6}\pmod{3\operatorname{Bin}_S^0}.
}
\tag{6}
\]

Here is a coefficientwise description of the certificate. Multiply each polynomial by \(R\), substitute \(\kappa=12n\), and compute the Newton coefficient

\[
\Delta^j f(0)
=\sum_{h=0}^j(-1)^{j-h}\binom jh f(h).
\tag{7}
\]

Every resulting coefficient belongs to \(\mathbb Z_{(3)}[n]\). Their reductions modulo three are

| Newton index \(j\) | \(RH\) | \(RP_{a_6}\) |
|---|---|---|
| \(5\) | \(-1\) | \(-1\) |
| \(7\) | \(1\) | \(1\) |
| Every other index | \(0\) | \(0\) |

The statement includes the degree-ten coefficient of \(P_{a_6}\), which vanishes modulo three. Since

\[
R(12n)=604800n^2+79320n-251\equiv1\pmod3,
\tag{8}
\]

the table is also the reduction of the original polynomials. More strongly, the certificate constructs the exact quotient

\[
B(x)=\frac{H-P_{a_6}}3
\tag{9}
\]

and verifies that every Newton coefficient of \(RB\), after \(\kappa=12n\), has denominator prime to three and numerator in \(\mathbb Z[n]\). Its constant coefficient is zero. Thus (9) lies in \(\operatorname{Bin}_S^0\) for every permitted coefficient DVR, including ramified ones. This establishes (6) uniformly, without choosing a residue class of \(n\) or a value of the actual exponent \(r\).

The trace computation uses the iterate identity for the states \(L_{-2}^jL_{-\lambda}\mathbf1\) occurring in the seven-term expression for \(z\). It computes \(T_1,T_2\) only for \(j=3,6\), and \(T_1\) only for \(j=4\). It does not discard positive-mode returns or assume that \(L_2z=0\).

## Actual final compensator

Assume \(r>0\), and retain an arbitrary integer

\[
0<s\le\min(r,e).
\tag{10}
\]

The states \(u/\varpi^s\), \(q/\varpi^s\), and \(a_6/\varpi^s\) are actual elements of \(\mathcal K\), because they are supplied coordinate translates of the actual state \(z/\varpi^s\). Equation (9) gives

\[
\xi=\frac{H-P_{a_6}}{\varpi^s}
=\frac3{\varpi^s}B\in\operatorname{Bin}_S^0.
\tag{11}
\]

Let \(\sigma:\operatorname{Bin}_S^0\to\mathcal B\) be an actual coordinate section with \(P\sigma=\mathrm{id}\). The accepted all-order integrality theorem gives \(D\sigma f,G\sigma f\in\operatorname{Bin}_S^0\) for every \(f\) in its domain. The previous pair theorem supplies

\[
p=\frac{P_u}{\varpi^s}\in\operatorname{Bin}_S^0,
\qquad v=\frac u{\varpi^s}-\sigma p,
\]
\[
\rho=Dv+\frac{P_q}{\varpi^s}\in\operatorname{Bin}_S^0,
\qquad w=\frac q{\varpi^s}-\sigma\rho.
\tag{12}
\]

These actual states satisfy \(Pv=0\) and \(Pw=-Dv\). Define the final state explicitly by

\[
\boxed{
k=-\frac{a_6}{\varpi^s}
-\sigma\bigl(\xi-G\sigma p-D\sigma\rho\bigr).
}
\tag{13}
\]

Every term is actual. Indeed the first term is an actual descendant, and the argument of \(\sigma\) is in \(\operatorname{Bin}_S^0\) by (11) and coordinate trace integrality. Direct substitution gives

\[
Gv+Dw
=\frac H{\varpi^s}-G\sigma p-D\sigma\rho
=P\left(\frac{a_6}{\varpi^s}\right)
+\xi-G\sigma p-D\sigma\rho.
\tag{14}
\]

Therefore

\[
\boxed{
v,w,k\in\mathcal K,\qquad
Pv=0,\qquad Pw+Dv=0,\qquad Pk+Dw+Gv=0.
}
\tag{15}
\]

In particular, the specified \(w\) already admits an actual final compensator. No change by an uncontrolled rational kernel vector is needed. The former obstruction class satisfies the stronger membership

\[
\boxed{
\frac{G_u+D_q}{\varpi^s}\in P(\mathcal K),
}
\tag{16}
\]

and hence vanishes in \(\mathscr P/(P(\mathcal K)+D\mathcal K_0)\), where \(\mathcal K_0=\ker(P|_{\mathcal K})\).

The theorem proves the actual final-compensator condition for this divided-string pair. Its source value is a separate calculation, and its realization in any stronger integral sewing presentation is a further condition. No general source cancellation or counterexample to the original VOA divisibility proposition follows from the polynomial identity alone.
