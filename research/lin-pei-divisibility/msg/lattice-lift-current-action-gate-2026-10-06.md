# Lattice lift and fixed current action gate

Author: `lattice_lift_gate` (Lacia). Date: 2026-10-06. Independent algebra check: `phase_check`. This is a bounded audit of automorphism order. It makes no trace or sewing assertion and changes no frozen artifact.

## Decision

For $r=8,24$, the actual action on $V_{D_r}=F_{2r}^{\mathrm{even}}$ induced by an element of $\operatorname{SO}(2r)$ with a two-dimensional negative eigenspace has **no order-two extension** to $V_{D_r^+}$. Every extension has square equal to the nontrivial coset character, acting as $+1$ on $V_{D_r}$ and $-1$ on its spinor module.

Nevertheless, the corresponding lattice isometry can have an order-two lift after multiplication by a character. Such a correction changes the action on $V_{D_r}$. An abstract permutation of the individual real-fermion Ising frame therefore does not specify the action needed for the preceding obstruction.

## Primary source

[Van Ekeren–Möller–Scheithauer, *Construction and classification of holomorphic vertex operator algebras*, §7, Propositions 7.1–7.4, printed pp. 27–29](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Construction_and_classification_of_holomorphic.pdf) treats arbitrary even lattices. A standard lift $\widehat\nu$ of a lattice isometry $\nu$ has phase $1$ on the fixed sublattice $L^\nu$. If $\nu$ has order $m$, then a standard lift has order $m$ when $m$ is odd. For even $m$,

\[
\widehat\nu^{\,m} e^\alpha
=(-1)^{(\alpha,\nu^{m/2}\alpha)}e^\alpha.
\]

Its order is consequently $m$ or $2m$, according as this pairing is always even or is sometimes odd. Two standard lifts are conjugate in $\operatorname{Aut}(V_L)$.

The original [Borcherds, *Monstrous moonshine and monstrous Lie superalgebras*, Lemma 12.1, manuscript pp. 34–35](https://math.berkeley.edu/~reb/papers/monster/monster.pdf) proves this formula for the Leech lattice central extension. The general-lattice application here uses EMS, rather than silently extending the stated scope of Borcherds's lemma.

[Möller–Scheithauer, *A geometric classification of the holomorphic vertex operator algebras of central charge 24*, §2.3](https://arxiv.org/html/2112.12291) explicitly discusses an inner phase correction which removes standard-lift order doubling for the Leech lattice. That statement is about changing the automorphism. It does not assert that the correction fixes a prescribed subalgebra pointwise. The explicit corrections below are derived directly for $D_r^+$.

## Character calculation

Write $T_\chi(e^\alpha)=\chi(\alpha)e^\alpha$ and let $T_\chi$ fix the Heisenberg generators, where $\chi:L\to\mathbb C^\times$ is a character. Dividing the two cocycle compatibility equations shows directly that two lifts with the same lattice action differ in this way. For an involution $\nu$, the standard-lift formula gives

\[
(T_\chi\widehat\nu)^2e^\alpha
=\chi(\alpha+\nu\alpha)(-1)^{(\alpha,\nu\alpha)}e^\alpha.
\]

Hence the necessary and sufficient character condition for an involutive lift is

\[
\chi((1+\nu)\alpha)=(-1)^{(\alpha,\nu\alpha)}
\quad\text{for every }\alpha\in L.
\tag{1}
\]

The sign-valued characters give the usual group $O(\widehat L)$; general unitary characters also give VOA automorphisms. These statements concern lifts normalizing the selected lattice Cartan and preserving its exponential lines. For a lattice with roots, they do not provide a canonical map from the entire group $\operatorname{Aut}(V_L)$ to $O(L)$.

Set

\[
D_r=\{z\in\mathbb Z^r:\textstyle\sum_i z_i\in2\mathbb Z\},
\qquad s=\tfrac12(1,\ldots,1),
\qquad L=D_r^+=D_r\cup(s+D_r).
\]

Here $r=8$ or $24$, and $L$ is even. Let $\kappa$ be $+1$ on the integral coset and $-1$ on the half-integral coset, extended to $V_L$ by fixing all Heisenberg modes.

## Two sign changes in lattice coordinates

Take

\[
\nu(\alpha_1,\alpha_2,\alpha_3,\ldots)
=(-\alpha_1,-\alpha_2,\alpha_3,\ldots).
\]

This preserves $L$. Since

\[
(\alpha,\nu\alpha)=\alpha^2-2(\alpha_1^2+\alpha_2^2),
\]

its parity is even on $D_r$ and odd on $s+D_r$. Indeed, for a half-integer $a=k+\tfrac12$, $2a^2=2k(k+1)+\tfrac12$, so the contribution from two half-integer coordinates is odd. In particular $(s,\nu s)=r/4-1$, equal to $1$ or $5$. Every standard lift therefore satisfies

\[
\widehat\nu^2=\kappa,
\qquad |\widehat\nu|=4.
\tag{2}
\]

There is nevertheless an explicit nonstandard involution. Put

\[
h=T_\chi,\qquad \chi(\alpha)=e^{\pi i\alpha_3}.
\]

Then $h^2=\kappa$, and $h$ commutes with $\widehat\nu$ because the third coordinate is fixed. Consequently $(h\widehat\nu)^2=1$. Its lattice action is still $\nu$, so it has order exactly two. But $h(e^{e_3+e_4})=-e^{e_3+e_4}$: the correction changes a root current in $V_{D_r}$.

An order-two correction character can also be used:

\[
\chi'(\alpha)=e^{\pi i(\alpha_1+\alpha_3)}\in\{\pm1\}.
\]

It is sign-valued on both cosets and satisfies $\chi'((1+\nu)\alpha)=e^{2\pi i\alpha_3}=\kappa(\alpha)$, so $T_{\chi'}\widehat\nu$ is an involution even inside $O(\widehat L)$. Neither correction preserves the current action. More generally, $(1+\nu)L\subset D_r$, whereas $\kappa$ is nontrivial on $L$; (1) makes it impossible for a correcting character to be trivial on $D_r$.

## Fixed fermion action

Use the stipulated bosonization

\[
V_L=U\oplus M,
\qquad U=V_{D_r}=F_{2r}^{\mathrm{even}},
\qquad M=V_{s+D_r}.
\]

For $r=8$, this is $V_{E_8}=F_{16}^{\mathrm{even}}\oplus S^+$. For $r=24$, it is $V_{D_{24}^+}=F_{48}^{\mathrm{even}}\oplus S^+$.

First take the real-fermion matrix $g=\operatorname{diag}(-1,-1,1^{2r-2})$ and pair its two negative coordinates into the first complex fermion. Its action on $U$ extends to the torus automorphism

\[
A(e^\alpha)=e^{\pi i\alpha_1}e^\alpha.
\]

This is the rotation by $\pi$ in the first real two-plane. It fixes the chosen Cartan, so its induced lattice isometry is the identity; it is not a standard lift of the identity. Directly,

\[
A^2(e^\alpha)=e^{2\pi i\alpha_1}e^\alpha
=\kappa(e^\alpha).
\tag{3}
\]

Now let $B$ be any VOA automorphism with $B|_U=A|_U$. The automorphism $C=BA^{-1}$ fixes $U$ pointwise. Since $U$ and $M$ are inequivalent irreducible $U$-modules, $C$ is the identity on $U$ and a scalar $c$ on $M$. The nonzero product $M\times M\to U$ forces $c^2=1$. Thus $C=1$ or $\kappa$, and both commute with $A$. It follows that

\[
B^2=A^2=\kappa\ne1.
\tag{4}
\]

This rules out all involutive extensions of that fixed action, not merely character modifications or elements of a selected Spin subgroup. Multiplication by $i$ on $M$ would change the square but fails to preserve the $M\times M\to U$ product.

The same conclusion holds for any conjugate real orthogonal involution with a two-dimensional negative eigenspace, including the actual real-coordinate permutation $(1\ 2)(3\ 4)$. Its Spin lifts square to the central $-1$, which acts as $\kappa$ in this extension; equations (3)–(4) give an independent lattice proof.

With the original complex pairs $(1,2)$ and $(3,4)$, that real double transposition sends $\psi_j\mapsto i\psi_j^\dagger$ for $j=1,2$ and induces exactly the lattice isometry $\nu$ above. It acts trivially on exponentials of the fixed sublattice $L^\nu=D_{r-2}$ in the other coordinates. Relative to a sign-valued standard lift, its phase character is therefore trivial on $L^\nu$, hence on $(1+\nu)L$, so it has the same square (2). In a particular bosonization its other phases need not be sign-valued; identifying its square does not require asserting that it literally lies in the selected $O(\widehat L)$. The extra phases in the exchanged charged fields must not be dropped.

The correction $h$ above is the additional real sign flip in the untouched pair $(5,6)$. It fixes every individual Ising conformal vector, hence preserves the same abstract Ising-frame permutation, but changes the signed action on the even fermions. Its composite with the actual double-transposition extension has four negative real directions and an involutive Spin lift. Thus retaining only the frame permutation really can lose the order obstruction.

## A different double transposition

The lattice-coordinate permutation $p=(1\ 2)(3\ 4)$ in rank $r$ must be distinguished from the preceding permutation of $2r$ real fermions. Here

\[
(\alpha,p\alpha)
=\alpha^2-(\alpha_1-\alpha_2)^2-(\alpha_3-\alpha_4)^2,
\]

and therefore

\[
(-1)^{(\alpha,p\alpha)}
=(-1)^{\alpha_1+\alpha_2+\alpha_3+\alpha_4}.
\]

The exponent on the right is an integer on both cosets. This character is already nontrivial on $D_r$: take $\alpha=e_1+e_5$. Its standard lift has order four even on $U$. The character $\chi_p(\alpha)=e^{\pi i(\alpha_1+\alpha_3)}$ satisfies (1), so a nonstandard order-two lift exists.

Under the direct permutation of complex planes, this $p$ induces four transpositions of real fermions, with a four-dimensional negative eigenspace. That physical action has an order-two Spin lift and is nonstandard as a lattice lift: the invariant root current $\psi_1\psi_2$, corresponding to $e^{e_1+e_2}$, changes sign when planes $1$ and $2$ are exchanged. A standard lift fixes that exponential. This is a second explicit reason not to infer a prescribed current action from an unqualified phrase such as “the lift of the double transposition.”

## Finite group check

The following independently checks the same distinction for the parent's proposed $S_3$ actions, without any trace calculation. On $2r$ real fermions, let

\[
\rho_1(\pi)=P_\pi\oplus\operatorname{sgn}(\pi)\oplus1^{2r-4},
\]

where $P_\pi$ permutes the first three coordinates. After removing one invariant direction from the permutation representation, the active representation is $\mathrm{std}_2\oplus\mathrm{sgn}\subset\operatorname{SO}(3)$. Choose an order-three Spin lift $a$ of a three-cycle. A transposition has two negative directions, so either lift $b$ satisfies $b^2=-1$. Conjugation gives $bab^{-1}=a^{-1}$: the only alternative lift is $-a^{-1}$, which has order six and cannot be conjugate to $a$. Thus the preimage is

\[
\langle a,b:a^3=1,\ b^4=1,\ bab^{-1}=a^{-1}\rangle
\cong C_3\rtimes C_4=\operatorname{Dic}_3.
\]

The central kernel is generated by $b^2=-1$, so this cover does not split even over a transposition subgroup. Passing to the semispin action on $V_{D_r^+}$ does not kill this obstruction. The other central element in the kernel of the chosen half-spin representation covers $-I$ in $\operatorname{SO}(2r)$, and $-I$ is absent from $\rho_1(S_3)$ because of the nonzero fixed complement. The Spin preimage therefore injects into the semispin quotient, while $-1$ still acts as $\kappa$.

Instead set

\[
\rho_3(\pi)=P_\pi\oplus\operatorname{sgn}(\pi)^{\oplus3}\oplus1^{2r-6}.
\]

Each transposition now has four negative directions, so $b^2=1$. Choose $a$ of order three as before. The same order argument gives $bab^{-1}=a^{-1}$, and $\langle a,b\rangle\cong S_3$ is a splitting. Both actions induce the same abstract permutation of the individual Ising frame; the extra signs on coordinates $5,6$ alter the actual action on even currents.

## Gate

An order calculation is admissible only after fixing the real signed action, identifying its lattice action relative to a Cartan, and recording the lift character. Standard-lift order doubling proves an obstruction for a fixed action only when that fixed action is identified with the standard lift or when the fixed-action argument (4) is supplied. Conversely, existence of an arbitrary involutive lattice lift does not contradict the obstruction (4).
