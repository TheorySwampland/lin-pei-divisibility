# Conformal tail and coordinate-hull defect

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The new [rescaled strong-generator construction](rescaled-strong-generator.md) isolates the possible failure of special-fiber \(C_2\)-cofiniteness in one conformal variable. This note gives its exact arithmetic support, proves that further rescaling cannot repair a failure, and identifies the different finite-generation defect after taking the full negative-coordinate hull. These are statements about actual lattices and their actual \(C_2\)-quotients. They do not supply the missing vanishing theorem.

The integral normalized form is retained throughout, without assuming it perfect. Changing the rescaling exponent generally changes the lattice discriminant; no invariance of the finite module \(M^\vee/M\) under that change is claimed. The hull defect below is bounded grade by grade by the discriminant of the particular model selected there.

## The finite conformal presentation

Let \(R\) be the supplied DVR, \(\pi\) a uniformizer, \(K\) its fraction field, and \(k=R/\pi R\). Fix one sufficiently large exponent \(N\) from the rescaled construction. Write \(M=M_N\), and use the all-negative definition

\[
C_2(M)=\operatorname{span}_R\{a_{-r}b:r\ge2\},
\qquad A=M/C_2(M).
\tag{1}
\]

The construction gives the actual graded algebra surjection

\[
R[t,y_1,\ldots,y_s]/(y_1^{L_1},\ldots,y_s^{L_s})
\twoheadrightarrow A,
\qquad t\longmapsto[\omega].
\tag{2}
\]

Here \(\deg t=2\), and \(\deg y_i=h_i>0\). Put

\[
I=([y_1],\ldots,[y_s])\subseteq A,
\qquad r=1+\sum_i(L_i-1),
\qquad W=\sum_i(L_i-1)h_i.
\tag{3}
\]

Then \(I^r=0\), and \(A\) is generated over \(R[t]\) by at most \(\prod_iL_i\) homogeneous elements of weights at most \(W\). Consequently

\[
A/I\cong R[t]/J
\tag{4}
\]

for a homogeneous ideal \(J\). Generic \(C_2\)-cofiniteness implies that \((A/I)\otimes_RK\) is finite-dimensional. Thus \(J\) contains \(\pi^a t^d\) for some finite \(a,d\ge0\). This conclusion allows \(a>0\); clearing a denominator does not make the coefficient a unit.

## The eventual conformal coefficient

For \(d\ge0\), define the coefficient ideal

\[
J_d=\{b\in R:bt^d\in J\}.
\tag{5}
\]

Write \(J_d=(\pi^{a_d})\), allowing \(a_d=\infty\) when \(J_d=0\). Since \(tJ\subseteq J\),

\[
a_{d+1}\le a_d.
\tag{6}
\]

The sequence is eventually finite by generic cofiniteness, and a nonincreasing sequence of nonnegative integers stabilizes. Hence there are \(D\ge0\) and \(e\ge0\) such that

\[
J_d=(\pi^e)\quad(d\ge D),
\qquad
(J:t^\infty)=(\pi^e)R[t].
\tag{7}
\]

The second equality follows directly: every coefficient of every element of \(J\) is divisible by \(\pi^e\), while \(\pi^et^D\in J\). In particular, the high homogeneous pieces of the quotient in (4) are exactly

\[
(A/I)_{2d}\cong R/\pi^eR\quad(d\ge D).
\tag{8}
\]

The exponent \(e\) is attached to this model and its specified ideal \(I\). Its vanishing, rather than its numerical value, has an intrinsic interpretation for the special fiber of this model.

**Proposition.** The following conditions are equivalent:

1. \(M\otimes_Rk\) is \(C_2\)-cofinite.
2. \([\omega]\) is nilpotent in \(A/\pi A\).
3. \(e=0\).
4. \(A\) is a finite \(R\)-module.

**Proof.** Reduction of the explicit span in (1) commutes with the quotient, so \(A/\pi A\) is the all-negative \(C_2\)-algebra of the special fiber. Condition 2 gives finite dimension by (2); condition 1 gives nilpotence of every positive-degree element, including \([\omega]\).

The image of \(I\) after reduction is nilpotent. Thus \([\omega]\) is nilpotent in \(A/\pi A\) precisely when it is nilpotent in

\[
(A/I)\otimes_Rk\cong k[t]/\overline J.
\tag{9}
\]

The homogeneous ideal \(\overline J\) is nonzero exactly when some \(J_d\) has a unit, equivalently \(e=0\). In that case \(t^D\in J\), so \(t^D\in I\) inside \(A\); hence \(t^{Dr}=0\) there. Equation (2) then makes \(A\) finite over \(R\). Conversely a finite graded \(R\)-module has a finite-dimensional special fiber. \(\square\)

There is a sharper description of the bad case. If \(e>0\), all coefficients of \(J\) vanish modulo \(\pi\), so (9) is exactly \(k[t]\). Its kernel from \(A/\pi A\) is nilpotent. Therefore

\[
\boxed{
(A/\pi A)_{\mathrm{red}}\cong
\begin{cases}
k,&e=0,\\
k[t],&e>0.
\end{cases}}
\tag{10}
\]

Thus this construction leaves a precise alternative: a finite special-fiber \(C_2\)-algebra, or a nilpotent thickening of the conformal affine line. Generic cofiniteness alone does not distinguish them.

Even the bad integral tail has a uniform torsion bound. By (7), \(\pi^et^D\in I\), so

\[
\pi^{er}t^{Dr}=0\quad\text{in }A.
\tag{11}
\]

The generators in (2) have weight at most \(W\). It follows that

\[
\pi^{er}A_h=0\qquad(h\ge W+2Dr).
\tag{12}
\]

This bounded torsion need not have finite total rank or finite support: (8) exhibits one surviving copy of \(R/\pi^eR\) in every sufficiently large even weight when \(e>0\).

## Increasing the exponent cannot repair the conformal class

Use the same original strong generators for two rescaling exponents \(N'\ge N\). Every rescaled word at exponent \(N'\) is an integral multiple of the corresponding word at exponent \(N\). Thus

\[
M_{N'}\subseteq M_N,
\qquad
C_2(M_{N'})+\pi M_{N'}
\subseteq C_2(M_N)+\pi M_N.
\tag{13}
\]

The conformal vector itself is unchanged. Its nilpotence at exponent \(N'\) means that the actual state \(\omega^{(-1)d}\) lies in the left side of (13) for some \(d\). The same state then lies in the right side. Therefore

\[
\boxed{
[\omega]\text{ nilpotent for }M_{N'}\otimes k
\ \Longrightarrow\
[\omega]\text{ nilpotent for }M_N\otimes k.}
\tag{14}
\]

Once both exponents satisfy the nonconformal nilpotence bound, special-fiber \(C_2\)-cofiniteness has the same implication. A failure at one such exponent persists at every larger exponent. When finite, the least nilpotence order of \([\omega]\) is nondecreasing with \(N\).

Thus “increase the rescaling exponent again” is not a repair of the remaining finiteness gap. The positive scaling margin in the nonconformal witnesses and the conformal relation have genuinely different behavior.

## What the full coordinate hull kills

Take the actual [genus-zero coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md) of the selected \(M\), and denote it by \(H\). Its accepted construction gives

\[
M\subseteq H\subseteq M^\vee,
\tag{15}
\]

finite free pieces of the original ranks, integral pairing, mode closure, and the full positive and negative coordinate structures. Put

\[
A_H=H/C_2(H),
\qquad \overline A_H=A_H/\pi A_H.
\tag{16}
\]

At two and three, the original conformal class is indeed nilpotent in \(\overline A_H\). This follows from actual states, not merely from divided endomorphisms on a fixed grade. The accepted [negative-coordinate calculation](../../lin-pei-divisibility/msg/construction-negative-coordinate-distribution-gate-2026-10-07.md#calculation) supplies

\[
q_2=\frac{L_{-2}^2\mathbf1-L_{-4}\mathbf1}{2}\in H,
\qquad
u_3=\frac{L_{-2}^3\mathbf1}{3}\in H.
\tag{17}
\]

For the second state, the supplied distribution is \(Q_3=-L_{-2}^3/6+L_{-4}L_{-2}/2\); the equality \(u_3=-2Q_3\mathbf1+L_{-4}L_{-2}\mathbf1\) proves membership. In the first identity, \(L_{-4}\mathbf1=\omega_{-3}\mathbf1\in C_2(H)\). Hence

\[
\boxed{
[\omega]^2=0\text{ in }\overline A_H\quad(p=2),
\qquad
[\omega]^3=0\text{ in }\overline A_H\quad(p=3).}
\tag{18}
\]

Here \(p\) denotes the residue characteristic, and \(p\in\pi R\); ramification causes no change to the argument.

The map \(A\to A_H\) is an algebra homomorphism. Equations (2) and (18) show that its special-fiber image has dimension at most

\[
\boxed{p\prod_iL_i.}
\tag{19}
\]

This bound applies to the image of the old strong-word model. It does not bound the whole quotient of the enlarged hull.

## The exact new-state defect

Define the actual graded module

\[
E=H/(M+C_2(H)).
\tag{20}
\]

Each \(E_h\) is a finite torsion \(R\)-module. Finiteness follows from finite generation of \(H_h\); torsion follows from \(M\otimes K=H\otimes K\). The quotient map \(H/M\twoheadrightarrow E\) and (15) show that every \(E_h\) is a quotient of a submodule of the actual discriminant module \(M_h^\vee/M_h\). In particular, an exponent annihilating that discriminant piece annihilates \(E_h\).

Reducing the cokernel defining (20) gives the right-exact sequence

\[
A/\pi A\longrightarrow\overline A_H
\longrightarrow E/\pi E\longrightarrow0.
\tag{21}
\]

Its first image is finite-dimensional by (19). Consequently, at either prescribed prime,

\[
\boxed{
H\otimes_Rk\text{ is }C_2\text{-cofinite}
\ \Longleftrightarrow\
E/\pi E\text{ is finite-dimensional}.}
\tag{22}
\]

Since every \(E_h\) is finite over the local ring \(R\), Nakayama gives \(E_h/\pi E_h=0\) if and only if \(E_h=0\). All grades are nonnegative and finite. Thus (22) is also equivalent to each of the following concrete conditions:

\[
\boxed{
\begin{aligned}
&E\text{ is a finite }R\text{-module};\\
&E_h=0\text{ for all sufficiently large }h;\\
&H_h\subseteq M_h+C_2(H)_h\text{ for all sufficiently large }h.
\end{aligned}}
\tag{23}
\]

No saturation of \(C_2(H)\) is present in these formulas. The defect records precisely the new classes introduced by the actual coordinate hull that remain outside the image of the original model. Its generic fiber is zero, so generic \(C_2\)-cofiniteness does not see this defect.

There is also a useful integral consequence if (22) holds. For every graded lattice \(L\) with finite free grades, each \(L_h/C_2(L)_h\) is a finite \(R\)-module. If the reduced quotient vanishes in all large weights, graded Nakayama makes the integral quotient vanish there as well. Hence special-fiber \(C_2\)-cofiniteness of \(H\) would make \(A_H\) finite over \(R\). This does not by itself assert an unrestricted base-ring higher-Zhu finiteness theorem; the relevant higher-Zhu hypotheses must still be used in their proved scope.

## What remains for the native completion route

The [native completion theorem](native-completion-defect.md) requires special-fiber finiteness of the actual presentation. The present construction does not establish that premise. It replaces two possible imprecise shortcuts by exact alternatives.

* On the original positive-coordinate strong-word lattice, only the conformal tail remains, and its vanishing is exactly \(e=0\). Further rescaling cannot turn a failure into success.
* On the full negative-coordinate hull, the conformal class is nilpotent at two and three and the old-model image is explicitly finite. The entire remaining \(C_2\)-finiteness obstruction is the finite-support condition (23) on the actual discriminant-controlled module \(E\).

The auxiliary pure-Virasoro boundary in the [rescaling note](rescaled-strong-generator.md#negative-coordinate-enlargement-needs-a-separate-argument) explains why the second condition cannot be discarded: a divided-coordinate enlargement can kill the original conformal class while necessarily retaining infinitely many other reduced \(C_2\)-classes. That auxiliary generic fiber is not \(C_2\)-cofinite, so it is not a counterexample in the target class.

A next positive theorem could prove finite support of (20) using generic holomorphicity together with the actual mode relations, or construct a different model with a unit conformal annihilator in (7). Neither conclusion follows from integral pairing, Hasse closure, or the already proved finite rescaling witnesses alone. The Lin–Pei divisibility problem and the required special-fiber finiteness remain unresolved.
