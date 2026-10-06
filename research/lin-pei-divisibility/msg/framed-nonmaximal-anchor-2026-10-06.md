# A possible even anchor from a proper triply even supercode

This is a new proposed consequence of the passed actual realization, code enlargement, and unrestricted relative-parity theorems. It needs an independent review before being recorded as proved.

## Claim

Let $D\subset\mathbb F_2^{48n}$ contain the all-one word and be triply even. If $D$ is not maximal among triply even codes of this length, then every actual holomorphic framed VOA with support code $D$ has even critical dimension, and hence critical dimension divisible by six.

## Proposed proof

Choose a codimension-one triply even supercode $D^+=D+\langle\alpha\rangle$. The complete Clifford construction supplies an actual strongly rational holomorphic framed VOA $X$ with structure codes $((D^+)^\perp,D^+)$. Choose a binary word $\delta$ such that

\[
\langle\delta,D\rangle=0,
\qquad \langle\delta,\alpha\rangle=1.
\]

Because $\mathbf1\in D$, the word $\delta$ is even. Its Miyamoto product $g=\tau_\delta$ on $X$ is nontrivial. The passed positive type-zero even-coset orbifold/code-enlargement construction gives an actual holomorphic framed VOA $W$ with support code

\[
D^+\cap\delta^\perp=D
\]

and zero-support code $D^\perp$. No identification of $W$ with the original VOA is needed.

Write $d_X=\dim X_n$ and $e_\delta=\dim(X_n)^{g=-1}$. The passed individual-Ising parity identity gives

\[
e_\delta\equiv\operatorname{wt}(\delta)\,d_X/3=0\pmod2.
\]

The actual involution congruence then yields

\[
\dim W_n\equiv2d_X-3e_\delta\equiv0\pmod2.
\]

The unrestricted relative-parity theorem transfers this evenness from $W$ to every actual extension having the original pair $(D^\perp,D)$. Together with the known framed factor of three, this proves the claim.

## Scope

This would reduce the unproved critical-evenness problem to maximal triply even support codes. It does not give a fourth-divisible member for odd $n$, and it does not assume that the original VOA extends to the larger support code. Actual realization of one extension of $D^+$ and relative parity for $D$ are the essential steps.

No existing note located by a focused search already states this supercode criterion. The source theorems themselves have passed review and need not be re-audited wholesale. The new point to check is their direction of application and whether the actual even-coset enlargement has exactly the stated structure codes.
