# Stress block norm obstruction

Author derivation, 2026-10-25, continuing from `463b0d9`. The [entry](../ENTRY.md) was read in full. This note gives a lattice-independent obstruction to descending the specified auxiliary Heisenberg stress block. If \(3\nmid n\) and \(n\equiv2\pmod9\), its first sewing coefficient cannot be an actual \(H_I\)-valued correction for **any** admissible self-dual midpoint or coordinate hull. The obstruction is an exact self-pairing in state weight eight. It does not exclude a different stress block, corrections in other Virasoro summands, or a solution of the full six-input criterion.

This is not another auxiliary trace-integrality check. The preceding [Tate trace theorem](ternary-trace-cartier-support.md) already proves that every such test on the auxiliary coordinate-Virasoro algebra passes through sewing degree two. The present test uses the perfect pairing of the actual midpoint and therefore detects the intrinsic descent condition left open there.

## A necessary pairing condition independent of the model

Keep the actual lattices

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\quad I=A\cap\nu^{-1}U,
\quad H_I=(\nu I+L)/A,
\quad \nu=n/12,
\quad3\nmid n.
\tag{1}
\]

If a specified rational state \(h\) represents an element of \(H_I\), then

\[
h\in\nu I+L,
\qquad
3h\in(3\nu)I+3L\subseteq L.
\tag{2}
\]

Adding an \(A\)-valued representative cannot change this membership, since \(A\subseteq L\). Therefore

\[
\boxed{B(3h,3h)\in S.}
\tag{3}
\]

The statement applies separately to every conformal grade of every sewing coefficient. More generally the pairings of any two vectors obtained in this way must be integral, as must pairings after the actual coordinate distributions preserving \(L\). Only the diagonal instance (3) is needed below.

Let \(\psi_H(Q)\) be the rational vacuum-Virasoro representing vector of the normalized rank-\(c\) Heisenberg trace, with \(c=24n\). Its vacuum component is one. The candidate is

\[
h(Q)=\nu(\mathbf1-\psi_H(Q)),
\qquad
h_1=-\nu\psi_1,
\quad\psi_1=[Q]\psi_H(Q).
\tag{4}
\]

Since \(3\nu=n/4\) is a unit of \(S\), (3) implies

\[
\boxed{B(\psi_{1,b},\psi_{1,b})\in S
\quad\text{for every state weight }b.}
\tag{5}
\]

This criterion depends only on the rational block and the normalized VOA pairing. A different integral model, a different self-dual midpoint, or a ramified coefficient extension cannot turn a rational number of negative three-adic valuation into an integral number.

## The first sewing coefficient is a highest-weight-one functional

The rank-\(c\) Heisenberg grade-one space has dimension \(c\), and every one of its states is a Virasoro highest-weight vector of weight one. Every positive-weight state has zero zero-mode action on the vacuum. Consequently normalization by the Heisenberg character does not alter the positive-state coefficient of \(Q\), and

\[
\boxed{B(a,\psi_1)=c\,P_a(1).}
\tag{6}
\]

Here \(P_a(h)\) is the zero-mode eigenvalue of the vacuum Virasoro state \(a\) on a highest-weight vector of weight \(h\). For a homogeneous vacuum descendant \(u\), the ordinary Zhu relation gives

\[
P_{L_{-m}u}(h)
=(-1)^m\bigl((m-1)h+\operatorname{wt}(u)\bigr)P_u(h),
\qquad m\ge2,
\tag{7}
\]

with \(P_{\mathbf1}=1\). The identity follows by the circle-residue relation together with \([Tu]= -\operatorname{wt}(u)[u]\); it is a characteristic-zero identity used to compute the rational functional, not a division in the torsion coefficient module.

Choose the weight-eight PBW basis

\[
\begin{aligned}
e_1&=L_{-8}\mathbf1,&
e_2&=L_{-6}L_{-2}\mathbf1,&
e_3&=L_{-5}L_{-3}\mathbf1,\\
e_4&=L_{-4}^2\mathbf1,&
e_5&=L_{-4}L_{-2}^2\mathbf1,&
e_6&=L_{-3}^2L_{-2}\mathbf1,\\
e_7&=L_{-2}^4\mathbf1.
\end{aligned}
\tag{8}
\]

Equation (7) gives

\[
t=(P_{e_i}(1))_i
=(7,7,14,21,21,28,105)^T.
\tag{9}
\]

Let \(G_c=(B(e_i,e_j))\). The Virasoro commutator and \(L_m^\dagger=L_{-m}\) determine it exactly. The matrix divided by \(c\) is

\[
\frac{G_c}{c}=\begin{pmatrix}
42&7&26&60&36&44&240\\
7&35c/4+12&22&30&5c+40&9c+54&48c+192\\
26&22&20c+60&90&54&16c+80&210\\
60&30&90&50c+160&30c+96&84&54c+576\\
36&5c+40&54&30c+96&5c^2/2+45c+128&14c+112&9c^2+168c+768\\
44&9c+54&16c+80&84&14c+112&4c^2+66c+252&60c+540\\
240&48c+192&210&54c+576&9c^2+168c+768&60c+540&3c^3/2+72c^2+1056c+4608
\end{pmatrix}.
\tag{10}
\]

The vacuum Virasoro form is nondegenerate at \(c=24n\). If \(x\) is the coordinate column of \(\psi_{1,8}\), (6) says

\[
G_cx=ct,
\qquad
B(\psi_{1,8},\psi_{1,8})=c^2t^TG_c^{-1}t.
\tag{11}
\]

Thus the calculation involves one universal seven-dimensional rational system. It does not use character coefficients or a list of VOA examples.

## Exact norm and valuation

Solving (11) gives

\[
\boxed{
B(\psi_{1,8},\psi_{1,8})
=\frac{49c\bigl(25c^5+974c^4+12965c^3+60304c^2+2604c-17472\bigr)}
{(2c-1)(3c+46)(5c+3)(5c+22)(7c+68)}.
}
\tag{12}
\]

The [exact symbolic certificate](stress-block-norm-obstruction.py) constructs the Gram matrix directly from the commutator, constructs the vector from (7), verifies \(G_cx=ct\), and verifies the rational identity (12). It runs with

```sh
uv run research/lin-pei-divisibility-2/work/stress-block-norm-obstruction.py
```

At \(c=24n\), the same rational number is

\[
\boxed{
\frac{2352n\,P(n)}
{(36n+23)(40n+1)(42n+17)(48n-1)(60n+11)},
}
\tag{13}
\]

where

\[
P(n)=2073600n^5+3366144n^4+1866960n^3
+361824n^2+651n-182.
\tag{14}
\]

One has \(v_3(2352)=1\), \(P(n)\equiv1\pmod3\), and every denominator factor other than \(40n+1\) is a unit modulo three. Therefore, for \(3\nmid n\),

\[
\boxed{
v_3B(\psi_{1,8},\psi_{1,8})
=1-v_3(40n+1).
}
\tag{15}
\]

Since \(40\equiv4\pmod9\), the valuation is negative precisely on the branch

\[
\boxed{n\equiv2\pmod9.}
\tag{16}
\]

The conclusion includes every higher valuation of \(40n+1\), not only its first nonzero congruence. For illustration of the rational function, at \(n=2\) it is \(8567401472/128962557\), with three-adic valuation \(-3\). This is an evaluation of the universal block formula, not a claim that a VOA with additional specified low-weight properties exists at that central charge.

Combining (5) and (15) proves:

**Proposition.** Suppose an eligible target in the standing conformal-line setting has \(n\equiv2\pmod9\). For every admissible choice of its coordinate hull, self-dual midpoint and coefficient DVR, the rational Heisenberg correction (4) fails to belong to \(\widehat H_I\) already in sewing degree one and state weight eight. No choice of those integral data can make this particular auxiliary block solve the actual stress problem through \(Q^2\).

If the coefficient DVR has ramification index \(e\) over three, the valuation in (15) is multiplied by \(e\). Its sign is unchanged. The proposition therefore includes further finite ramification.

## Consequence for the finite glue character

The [Tate trace result](ternary-trace-cartier-support.md#the-intrinsic-descent-still-required) defines

\[
G_{H,8}=P_{\pi,8}/\mathcal B_{c,8},
\qquad P_\pi=\pi(A+C),
\]

and the well-defined character

\[
\gamma_{H,1,8}(p+\mathcal B_{c,8})
=-\nu[Q]F_c(p;Q)\pmod S.
\tag{17}
\]

The actual projected-lattice duality is

\[
P_{\pi,8}^{\#}=(L+\nu I)_8\cap\mathcal W_8.
\tag{18}
\]

If (17) vanished, the weight-eight candidate would belong to the right side of (18), contradicting (15). Thus

\[
\boxed{\gamma_{H,1,8}\ne0\quad\text{if }n\equiv2\pmod9.}
\tag{19}
\]

This proves nonvanishing of an actual finite glue character for every model in that parameter branch. It is stronger than finding an auxiliary trace with a denominator on an auxiliary state: all such low-sewing auxiliary tests pass, while the actual projected lattice necessarily contains a class detecting the failed descent.

The detector can be chosen in the projected midpoint row alone. Put \(r=3h_{1,8}\). Its nonintegral norm implies \(r\notin L_8\). Since \(L_8=L_8^\#\), choose \(\ell\in L_8\) with \(B(r,\ell)\notin S\); concretely, express \(r\) in an \(S\)-basis of \(L_8\) and pair it with a dual basis vector detecting a nonintegral coefficient. Then

\[
p=3\ell\in3L_8\subseteq L_8\cap3U_8=C_8,
\qquad
B(h_{1,8},p)=B(r,\ell)\notin S.
\tag{20}
\]

Thus \(\pi p+\mathcal B_{c,8}\) is an actual detecting class for (17). The construction is finite once the actual midpoint basis is given; its choice is not canonical. In particular the obstruction is already detected by \(3\pi L_8\subseteq\pi C_8\), without requiring a projected \(A\)-state with a denominator.

This is a finite detector of the specified block's descent failure. It does not produce a nonzero-source kernel of the original six-input relation map, which would rule out every allowed correction. Those are different objects.

## Scalar modification and remaining freedom

Multiplying the normalized block by a scalar while preserving its prescribed torsion vacuum cannot repair this obstruction. Such a scalar is \(\nu+g(Q)\) with \(g\in S[[Q]]\). Its first positive-state sewing coefficient is \((\nu+g_0)\psi_1\), since \(\psi_{H,0}=\mathbf1\); the \(g_1\)-term lies in the vacuum grade. The number \(3(\nu+g_0)\) remains a unit. Hence its weight-eight norm still has the negative valuation (15), up to multiplication by a unit square.

A different rational stress block may alter its first coefficient. A correction with components in other Virasoro summands may also change the pairing and the integral membership problem. Neither possibility is excluded. In particular this fixed-block obstruction is not an inconsistency theorem for the full \(H_I\) system and is not a Lin–Pei counterexample.

The universal conclusion relevant to model choice is exact: scaling generators or changing a self-dual midpoint cannot cure a negative intrinsic norm of a specified correction. For the explicit Heisenberg block this obstruction forces the nonzero glue character (19) on the branch (16), so a universal strategy cannot justify descent of that block by model flexibility alone without separately eliminating that target branch or changing the correction.
