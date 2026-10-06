# Actual fermion action and the semispin lift obstruction

This note addresses the actual-group gate in `root-fermion-orbifold-next-2026-10-06.md`. The completed framed and categorical comparison proof is not revisited. There is an explicit obstruction before any physical-trace comparison: preserving the actual simple-current extension guarantees individual lifts, but need not give an action of the original finite group. In the holomorphic lattice VOA $V_{D_{24}^{+}}$, a specified double-transposition action on the even fermions has only order-four lifts.

## General extension gate

Let $A$ be a strongly rational VOA and let an actual simple-current extension be given:

$$
V=\bigoplus_{d\in D}M_d,\qquad M_0=A.
$$

Here the $M_d$ are mutually inequivalent, all products $M_d\cdot M_e\to M_{d+e}$ are nonzero, and the VOA multiplication is part of the data. Suppose a finite subgroup $P\subset\operatorname{Aut}(A)$ preserves the set of actual modules $\{M_d\}$ under twisting. Then every $p\in P$ extends individually to $V$. Indeed, choose its module isomorphisms and transport the multiplication. The transported and original products differ by nonzero scalars because each simple-current intertwining space is one dimensional. Associativity makes their ratio a $2$-cocycle on $D$, and skew symmetry makes it symmetric. A symmetric $\mathbb C^\times$-valued cocycle on a finite abelian group is a coboundary, so rescaling the chosen module isomorphisms produces a VOA automorphism. In the framed case, this lifting criterion and the warning that binary code preservation alone does not determine module preservation are stated at the end of §6 of [Lam–Yamauchi, *On the structure of framed vertex operator algebras and their pointwise frame stabilizers*](https://arxiv.org/html/math/0605176#S6).

Let $\widehat P$ be the group of all these lifts. There is an exact sequence

$$
1\longrightarrow D^*\longrightarrow\widehat P
\longrightarrow P\longrightarrow1,
\qquad D^*=\operatorname{Hom}(D,\mathbb C^\times).
\tag{1}
$$

Indeed, an automorphism fixing $A$ pointwise is an $A$-module map and therefore acts on each $M_d$ by a scalar $c_d$. The nonzero products force $c_dc_e=c_{d+e}$, and conversely each such character is an automorphism. Surjectivity is the individual lifting criterion. The conjugation action on $D^*$ is the one induced by $P$ acting on the module labels.

Choose lifts $\widehat p$ and write $\kappa(p,q)=\widehat p\widehat q\widehat{pq}^{-1}\in D^*$. Associativity gives a group-cohomology class

$$
[\kappa]\in H^2(P,D^*).
\tag{2}
$$

An action of the prescribed group $P$ extending its prescribed action on $A$ exists exactly when this class vanishes. Changing the lift of an element of order $m$ changes its $m$th power by the corresponding norm on $D^*$. Thus preservation of an actual singular section settles existence of individual lifts, while (2) is the remaining coherence and order obstruction.

## Concrete holomorphic model

Put $N=48n$ and $r=N/2=24n$. The even unimodular lattice

$$
D_r^+=D_r\cup(D_r+s),\qquad
D_r=\{x\in\mathbb Z^r:\textstyle\sum_i x_i\equiv0\pmod2\},
\qquad s=(\tfrac12,\ldots,\tfrac12)
$$

gives a holomorphic bosonic lattice VOA of central charge $r$. Its decomposition is

$$
V=V_{D_r^+}=A\oplus S^+,
\qquad
A=V_{D_r}\cong\operatorname{Fer}(N)^{\mathrm{even}}
\cong L_{\mathfrak{so}(N)}(1,0).
\tag{3}
$$

The half-spin sector $S^+=V_{D_r+s}$ has lowest weight $r/8=N/16=3n$. Formula (3) can be read directly from bosonizing each pair of real fermions: even total fermion charge is the lattice $D_r$, and the selected Ramond chirality is its spinor coset. The standard coordinate Ising frame has $N$ members; its structure code is the even-weight code, and its $1/16$ code is $\{0,\mathbf1\}$. Its actual singular extension section chooses $S^+$.

The $\mathfrak{so}(N)$ zero modes are derivations of the whole VOA. On each finite conformal-weight space they integrate to $\operatorname{Spin}(N)$, and the integrated actions preserve the vertex products because the zero modes do. This gives an actual Spin action on (3), without positing an orbifold from a formal trace.

Choose the oriented Clifford volume element $\omega$ so that

$$
\pi(\omega)=-I_N,
\qquad\omega|_{S^+}=+1.
$$

For $N\equiv0\pmod8$, the center is $\{1,-1,\omega,-\omega\}$ and $\omega^2=1$. On the vacuum affine module $A$, both $-1$ and $\omega$ act trivially. On $S^+$, $-1$ acts by $-1$ and $\omega$ acts by $+1$. These scalars hold on each full affine module because it is generated from its lowest finite-dimensional representation. The Spin action therefore has kernel $\langle\omega\rangle$, and it induces an injective action of

$$
\operatorname{Semispin}(N)
:=\operatorname{Spin}(N)/\langle\omega\rangle
$$

on $V$. There is an exact sequence

$$
1\longrightarrow\langle\tau\rangle
\longrightarrow\operatorname{Semispin}(N)
\longrightarrow\operatorname{PSO}(N)
\longrightarrow1,
\qquad
\tau|_A=1,\quad \tau|_{S^+}=-1,
\tag{4}
$$

where $\tau$ is the image of the Spin central element $-1$. The original fermion parity $t=-I_N$ is lifted by $\omega$ and becomes trivial in the selected bosonic GSO extension. The residual quantum involution $\tau$ is a different central element.

For a finite orthogonal group $K\subset\operatorname{SO}(N)$ containing $t$, the actual finite group of all lifts of its fixed action on $A$ is

$$
\widehat{K/\langle t\rangle}
=\pi^{-1}(K)/\langle\omega\rangle,
\qquad
1\longrightarrow\langle\tau\rangle
\longrightarrow\widehat{K/\langle t\rangle}
\longrightarrow K/\langle t\rangle
\longrightarrow1.
\tag{5}
$$

To check that these are all the lifts, compare any lift with one provided by Spin. Their ratio fixes $A$ and so, by (1), is either $1$ or $\tau$.

Sequence (5) splits if and only if there is a homomorphism

$$
s:K\longrightarrow\operatorname{Spin}(N),
\qquad \pi\circ s=\operatorname{id}_K,
\qquad s(t)=\omega.
\tag{6}
$$

For the reverse implication, given a splitting of (5), take for each $g\in K$ the unique representative $s(g)$ of its selected semispin class with $\pi(s(g))=g$. The two representatives differ by $\omega$ and project to $g$ and $tg$, respectively. Uniqueness makes this choice multiplicative and forces $s(t)=\omega$. Thus the parity normalization in (6) is essential; an unspecified Spin lift is weaker data.

## Double-transposition obstruction

Let $g=(12)(34)$ act literally by coordinate permutation on the real fermions and fix the other $N-4$ coordinates. It is orientation preserving, preserves $S^+$, and acts on $A$ with order two. Its negative eigenspace is spanned by

$$
u=(e_1-e_2)/\sqrt2,\qquad
v=(e_3-e_4)/\sqrt2.
$$

Using the convention $u^2=v^2=-1$, a Spin lift is $a=uv$, and

$$
a^2=uvuv=-1.
\tag{7}
$$

Its actual VOA image $h$ therefore satisfies $h^2=\tau$ and has order four. Every other VOA lift of the same fixed action on $A$ is $h$ or $h\tau$, and

$$
(h\tau)^2=h^2=\tau.
$$

Consequently no order-two action on $V$ extends this specified action on the even fermions. For $K=\langle t,g\rangle\cong C_2^2$, equation (5) is exactly

$$
1\longrightarrow C_2\longrightarrow C_4\longrightarrow C_2\longrightarrow1.
\tag{8}
$$

This already occurs for $n=1$, namely $V_{D_{24}^+}$ at central charge $24$. The same calculation applies to the $E_8$ lattice VOA with $N=16$.

More generally, an orthogonal involution with even negative-eigenspace dimension $d$ has Spin-lift square $(-1)^{d/2}$. Within this model, its fixed even-fermion action has involutory VOA lifts exactly when $d\equiv0\pmod4$; when $d\equiv2\pmod4$ both lifts have square $\tau$. Replacing $g$ by $tg$ preserves this criterion since $N\equiv0\pmod8$.

The qualification “fixed action on $A$” matters. Multiplying the displayed double transposition by the sign change on coordinates $5$ and $6$ gives the same permutation of the Ising frame but negative-eigenspace dimension four, hence an involutory Spin and VOA lift. This changes the action on $A$. Thus (8) is not a claim that the bare abstract frame permutation lacks every possible order-two lift.

## Nonabelian obstruction

There is also a small explicit nonabelian example. Let $P=S_3$ permute the first three fermion coordinates and act on the fourth by the sign of the permutation, fixing the rest. This is an orthogonal orientation-preserving action. Let $K=\langle t\rangle\times P$.

The active four-dimensional representation decomposes as

$$
\mathbb R\oplus(\mathrm{Std}_{S_3}\oplus\mathrm{sgn}),
$$

where the parenthesized three-dimensional summand is the rotation representation of a dihedral triangle. A transposition has two negative eigenvalues, so each lift $b$ satisfies $b^2=-1$. A three-cycle has a Spin lift $a$ of order three: choose the sign of a usual half-angle lift so that $a^3=1$. The rotation relation gives

$$
bab^{-1}=a^{-1}.
$$

There is no extra sign in this relation because both sides have order three and project to the same three-cycle. Thus the actual group in (5) has presentation

$$
\langle a,b\mid a^3=1,\ b^4=1,\ bab^{-1}=a^{-1}\rangle
\cong C_3\rtimes C_4,
\tag{9}
$$

of order twelve, with $b^2=\tau$ in its VOA action. Its quotient by $\tau$ is $S_3$. This is the binary dihedral group of order twelve. Every actual lift of the fixed transposition action has order four, so the extension cannot split. Preservation of the actual spinor section therefore does not supply the guessed $S_3$ action.

## Scope

These examples supply the requested finite actual-group obstruction, not a counterexample to a comparison theorem that already assumes a parity-normalized global Spin lift and String trivialization. For the GSO family (3), a supplied normalized Spin lift (6) resolves the actual-group extension gate exactly. The integral String condition and the equality of the normalized physical trace with the spectral Euler section remain separate questions. In particular, no conclusion about a new nonframed orbifold or its character follows from (1)–(9) alone.
