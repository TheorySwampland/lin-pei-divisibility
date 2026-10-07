# Actual quarter-sector projection for the length-nine code

The full [entry](../ENTRY.md), the actual [code extension gate](modular-current-free-code-gate-2026-10-07.md), and the frozen [Pauli Fock proof](../work/extraspecial-thirty-two-character-divisibility.md#actual-ground-character-and-fock-trace) govern this bounded calculation. Let $n=6$, $d=32$, $k=9$, $N=24n=144$, and let $C$ be the displayed length-nine code. Put

\[
B=C/\langle\mathbf1\rangle,\qquad |B|=16,
\qquad K=A\times B,\qquad |A|=1024.
\]

Fix a mixed anisotropic flux $x=(v,c)$, with $q(v)=1$, and put $H=v^\perp\le A$, so $|H|=512$. The calculation proves the proposed physical projection, with no numerical assignment of a coherent ground character or Gauss sign.

## Actual ground and excitation representation

Choose a representative of $c$ in $C$. On its $j$th real block the flux complex structure is $J_x=(-1)^{c_j}J_v$. Its actual Spin lift has the positive principal quarter branch by the code gate. The shifted lattice module has two one-dimensional ground spaces of weight $9/2$, with charges $+36$ and $-36$ for the current associated with $J_x$.

Every element of $H\times B$ commutes with $J_x$ and preserves these two lines. Every Pauli label outside $H$ anticommutes with $J_x$, even after any code sign insertion, and exchanges the lines. The actual coherent operators form an ordinary commuting representation of $K$. Commutation with an outside operator therefore makes the two ground characters equal. Denote their common character by

\[
\lambda:H\times B\longrightarrow\{\pm1\}.
\tag{1}
\]

Actual self-insertion on the ground gives $\lambda(v,c)=e^{2\pi i(9/2)}=-1$. This does not fix $\lambda(v,0)$ separately.

Each branch is an irreducible shifted module for $V_{D_N}$. Its fermion model has creation spaces $S_x$ at energies $j+1/4$ and $S_x^*$ at energies $j+3/4$, with the two spaces interchanged in the other branch. Critical weight six has excess $3/2$, hence degree six in quarter units. Every creation degree is odd, so all contributing states have even creation number. There is no additional parity projection.

Exterior second quantization of a commuting orthogonal insertion implements its actual action on the bilinear currents generating $V_{D_N}$. Irreducibility then identifies the actual operator on each branch with this excitation action multiplied by its ground scalar (1). Scalar Spin ambiguities are absorbed in that scalar. The excitation action is itself a genuine $H\times B$ representation on the even branch: both the Pauli central matrix $-I$ and the all-ones code matrix act by $(-1)^{\text{creation number}}=1$. Thus the Pauli multiplication signs and the quotient relation defining $B$ introduce no projective multiplier here.

At the critical excess there are at most six creators, so the two current-charge ranges lie in $[30,42]$ and $[-42,-30]$. Every insertion outside $H\times B$ reverses the current and has zero critical trace. This vanishing retains the actual coherent operators and does not replace them by chosen phases.

## Pure-code decomposition and the self element

Let $\Delta$ denote the one-branch degree-six excitation representation. For $b\in B$, write

\[
P(b)=\operatorname{Tr}\Delta(0,b),\qquad
m_a=\frac1{16}\sum_{b\in B}a(b)P(b),\qquad a\in\widehat B.
\tag{2}
\]

Thus $m_a$ is the dimension of the pure-code character-$a$ part of one branch, before Pauli projection. If a representative of $b$ has weight $h$, its eigenvalues on every creation copy have multiplicities $16(9-h)$ and $16h$. Consequently

\[
P(b)=[y^6]\prod_{j\ge0}
(1+y^{2j+1})^{16(9-h)}(1-y^{2j+1})^{16h}.
\tag{3}
\]

The even degree makes this invariant under replacing $b$ by its complement. Reversing the flux complex structure in any block interchanges that block's creation space and its dual, on which a pure code sign has the same eigenvalue. Therefore $P(b)$ and every $m_a$ are independent of the flux mask $c$ and of the anisotropic label $v$.

The flux matrix acts on a degree-six excitation by $i^6=-1$; on the opposite branch the value is $(-i)^6=-1$. Equivalently this is its relative self-insertion $e^{2\pi i(3/2)}$. Since $x=(v,c)$ and $\Delta$ is genuine,

\[
\Delta(v,c)=-I,
\qquad \Delta(v,0)=-\Delta(0,c),
\qquad
\operatorname{Tr}\Delta(v,b)=-P(c+b).
\tag{4}
\]

In particular $\Delta(v,0)$ acts on the code character-$a$ part as $-a(c)$, rather than as a universally fixed sign.

## Offcentral Pauli insertion

Take $w\in H\setminus\{0,v\}$. In each real thirty-two block,

\[
\operatorname{Tr}_{\mathbb R}(J_w)=0,
\qquad \operatorname{Tr}_{\mathbb R}(J_vJ_w)=0.
\]

Both are nonzero-label Pauli traces. Multiplying the complex structure by $(-1)^{c_j}$ or the insertion by $(-1)^{b_j}$ preserves these equalities. Hence the complex trace in every sixteen-dimensional block is zero. Since $J_w^2=(-1)^{q(w)}I$, its eigenvalues in that block are eight copies of each square root of $(-1)^{q(w)}$. This remains true in the dual space and after every code sign.

Put

\[
A_6=[t^3]\prod_{j\ge0}(1+t^{2j+1})^{72}.
\tag{5}
\]

The full one-branch excitation trace is therefore

\[
\operatorname{Tr}\Delta(w,b)
=[y^6]\prod_{j\ge0}
\bigl(1-(-1)^{q(w)}y^{2(2j+1)}\bigr)^{72}
=-A_6(-1)^{q(w)}.
\tag{6}
\]

It is independent of both $b$ and $c$. This statement concerns the excitation action; the actual ground scalar $\lambda(w,b)$ is still retained. The other Fock branch has the same traces in (2), (4), and (6), because pure-code signs are real and every offcentral spectrum is balanced.

## Coherent magnetic projection

Let $\chi\in\widehat K$ be the character selected at flux $x$ by an actual coherent magnetic graph. Alternation gives $\chi(x)=1$. Define the corrected ground character on the line-preserving subgroup by

\[
\alpha=\lambda\,\chi^{-1}|_{H\times B}=h\otimes a.
\]

The self condition is exactly

\[
\alpha(v,c)=-1,
\qquad h(v)=-a(c).
\tag{7}
\]

The code projection selects the character $a$ from (2), since signs equal their inverses. The full critical multiplicity, with both branches and the full group denominator retained, is

\[
d_x=\frac{2}{1024\cdot16}
\sum_{w\in H}\sum_{b\in B}h(w)a(b)
\operatorname{Tr}\Delta(w,b).
\tag{8}
\]

The $w=0$ term of the double sum is $16m_a$. By (4), the $w=v$ term is $-16h(v)a(c)m_a=16m_a$, where the last equality uses (7). Thus the flux-mask sign cancels against the corrected ground self-value exactly at this step.

For every other $w$, (6) is independent of $b$. Character orthogonality on $B$ therefore kills all those terms when $a\ne1$, where $1$ denotes the trivial code character. It follows that

\[
\boxed{d_x=\frac{m_a}{256}\qquad(a\ne1).}
\tag{9}
\]

When $a=1$, equation (7) says $h(v)=-1$. Write

\[
G(h)=\sum_{w\in H}h(w)(-1)^{q(w)}.
\]

The terms at $0,v$ are both one. The quadratic form corrected by $h$ descends through $\langle v\rangle$ to the nonsingular eight-dimensional quotient of $H$, so $G(h)=\pm32$. Equations (6)--(8) give

\[
\boxed{
d_x=\frac{m_1+A_6}{256}-\frac{A_6}{512}G(h)
=\frac{m_1+A_6}{256}\ \pm\ \frac{A_6}{16}.
}
\tag{10}
\]

In additive character notation, the trivial character $1$ here is the label $0$ in the proposed formula, so $m_1=m_0$. Equations (9)--(10) are exactly the claimed projection. No residual factor $a(c)$ or unaccounted orientation phase remains.

## Boundary

The argument uses the actual commuting coherent action, the actual selected magnetic character, irreducibility of the two shifted even-fermion branches, and the exact even excitation action. It neither assumes $\lambda(v,0)=-1$ nor assigns independent signs to different fluxes. The Gauss sign in (10) remains the one determined by the actual corrected ground character.

No coefficient congruence for $m_a$ or $A_6$, no aggregate parity statement, and no finite classification of coherent ground characters is proved here. Those are separate arithmetic tasks. The present result is the bounded physical projection formula.

## Review

The author read the entire saved ten-display proof. The [independent whole-file review](modular-c9-six-quarter-projection-review-2026-10-07.md) first derives the projection independently and then reads this complete source, including the shifted self-value, genuine excitation action, both ground branches, and the exact normalization. Both readings return **PASS**, with no correction. No further arithmetic check is included in this gate.
