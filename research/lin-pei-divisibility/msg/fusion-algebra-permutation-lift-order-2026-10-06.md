# Order doubling over a specified code involution

Author: Lacia (`fusion_algebra`). Date: 2026-10-06. Status: explicit finite example, with the framed lift criterion checked against its primary source. The main example is a signed Majorana-coordinate involution. A lattice-coordinate transposition is included separately to distinguish standard-lift doubling from unavoidable doubling over a prescribed base automorphism.

**Result:** for an actual two-octad framed realization of $V_{E_8}$, the code-VOA involution that changes the signs of two Majoranas in the first octad has only order-four lifts. Every lift has the same nontrivial square. The inverse image of this one prescribed involution and the identity is $C_4\times C_2$, not the split group $C_2^3$.

## Explicit holomorphic extension

Let

\[
Q=D_4=\{z\in\mathbb Z^4:\textstyle\sum_i z_i\in2\mathbb Z\},
\qquad
v=(1,0,0,0),\quad s=\tfrac12(1,1,1,1),\quad c=s-v.
\]

The four classes of $Q^*/Q$ are $0,v,s,c$. Define the rank-eight lattice

\[
\begin{aligned}
L={}&(Q\oplus Q)
\ \cup\ ((s+Q)\oplus(v+Q))\\
&\cup\ ((v+Q)\oplus(s+Q))
\ \cup\ ((c+Q)\oplus(c+Q)).
\end{aligned}
\tag{1}
\]

The glue subgroup is the graph of the discriminant-form isometry exchanging $v$ and $s$ and fixing $c$. Each nonzero $D_4$ discriminant class has squared norm $1$ modulo $2\mathbb Z$, so every glue vector has even norm. Hence $L$ is even. Its index over $Q^2$ is four and its determinant is $4^2/4^2=1$. It is the positive definite even unimodular rank-eight lattice $E_8$. Thus (1) gives the actual holomorphic lattice VOA extension

\[
V_L=V_{Q^2}
\oplus(V_{s+Q}\otimes V_{v+Q})
\oplus(V_{v+Q}\otimes V_{s+Q})
\oplus(V_{c+Q}\otimes V_{c+Q}).
\tag{2}
\]

Bosonizing eight Majoranas identifies their even VOA with $V_{D_4}$. Its vacuum and vector modules have $1/16$-word $0^8$, while its two spinor modules have $1/16$-word $1^8$. Therefore the frame in (2) has structure codes

\[
b_1=(1^8,0^8),\qquad b_2=(0^8,1^8),\qquad
D=\langle b_1,b_2\rangle,
\qquad C=D^\perp=\mathrm{Even}_8\oplus\mathrm{Even}_8.
\]

The nonzero summands in (2) have degrees $b_1,b_2,b_1+b_2$, respectively. This makes the holomorphic extension concrete; existence is not inferred just from an abstract invariant set of module labels.

## Prescribed involution and its square

Let $\xi=e_1+e_2\in\mathbb F_2^{16}$, supported on the first two Majoranas in the first octad. Its sign action restricts to the nontrivial code-VOA involution $\sigma_\xi$ on $V_C$. It fixes every Ising vector. For $\beta,u\in D$, one also has $\langle\xi,\beta u\rangle=0$, because the product $\beta u$ is constant on each octad and $\xi$ has two entries in the first one.

There is a completely explicit lift in the lattice model. Pair the selected two real Majoranas into the first complex fermion, and let the first coordinate of $x\in Q^*$ be its bosonic charge. Define $\theta$ to be the identity on Heisenberg oscillators and

\[
\theta(e^{(x,y)})=e^{\pi i x_1}e^{(x,y)}.
\tag{3}
\]

The multiplier is a character of $L$, so (3) is an actual VOA automorphism: its multiplicativity preserves all lattice vertex products. On $Q^2$, it acts by $(-1)^{x_1}$, which is precisely the sign change of the selected complex fermion and hence restricts to $\sigma_\xi$.

Its square is $e^{2\pi i x_1}$. The first coordinate is integral in the $0$ and $b_2$ summands of (2), and half-integral in the $b_1$ and $b_1+b_2$ summands. Consequently

\[
\boxed{\quad
\theta^2\big|_{V^{a b_1+b b_2}}=(-1)^a,
\qquad a,b\in\mathbb F_2.
\quad}
\tag{4}
\]

Call this square $\kappa_1$. In the usual coordinate Miyamoto notation, $\kappa_1=\tau_{e_1}$. It should not be written $\tau_{b_1}$: that operator is trivial because $b_1\in D^\perp$. Equation (4) proves that $\theta$ has exact order four.

## Why every lift doubles

Let $\theta'$ be any VOA automorphism whose restriction to $V_C$ is the same prescribed $\sigma_\xi$. Then $\theta'\theta^{-1}$ fixes $V_C$ pointwise. The four summands in (2) are inequivalent irreducible $V_C$-modules, so this difference acts by a scalar on each. The nonzero extension products force the scalars to form a character of $D$. Thus

\[
\theta'=\tau_\chi\theta,
\qquad \chi\in D^*.
\]

Every $\tau_\chi$ has order at most two. Moreover, $\theta$ preserves each $D$-graded summand, so it commutes with every $\tau_\chi$. Therefore

\[
(\theta')^2=(\tau_\chi\theta)^2=\theta^2=\kappa_1\ne1.
\tag{5}
\]

This includes every lift with the specified restriction, without a standard-lift normalization. Such a lift automatically fixes the Ising frame pointwise, since that frame lies inside $V_C$.

The primary-source check agrees exactly. [Lam–Yamauchi, Theorem 6.7](https://arxiv.org/html/math/0605176v3) states that a nontrivial $\sigma_\xi$ lifts precisely when $\beta\xi\in C$ for every $\beta\in D$; its lifts have order two precisely when all $|\beta\xi|$ are divisible by four, and otherwise order four. Here $\beta\xi$ is either $0$ or $\xi\in C$, while $|b_1\xi|=2$. Lemma 6.10 and the central extension immediately following it identify the ambiguity between lifts with the commuting Miyamoto characters. These statements confirm both existence and unavoidable order doubling over the prescribed base action.

Let $E$ be the inverse image of $\langle\sigma_\xi\rangle$ under restriction to $V_C$. Its kernel is $D^*\cong C_2^2$. Let $\kappa_2$ be the character acting by $(-1)^b$ on degree $a b_1+b b_2$. Equations (4) and (5) give

\[
E=\langle\theta,\kappa_2\rangle\cong C_4\times C_2,
\qquad
1\longrightarrow D^*\longrightarrow E\longrightarrow C_2\longrightarrow1.
\tag{6}
\]

The sequence does not split: every element above the nontrivial quotient element has order four. Since the quotient acts trivially on the grading-character kernel, the corresponding split semidirect product would be $C_2^3$. Preserving the extension labels therefore does not justify replacing its actual automorphism extension by that abstract split group.

## Distinction from a standard lattice lift

For comparison, the usual even-lattice criterion applies to a **standard** lift $\widehat g$ of an isometry $g$ of even order $n$:

\[
\widehat g^{\,n}(e^\alpha)
=(-1)^{\langle\alpha,g^{n/2}\alpha\rangle}e^\alpha.
\tag{7}
\]

Thus its order is $n$ if every pairing in (7) is even, and $2n$ otherwise. A standard lift fixes the momentum states of the fixed sublattice. The criterion and the distinction from nonstandard lifts are recorded in [Anagiannis–Cheng–Duncan–Volpato, Appendix B](https://arxiv.org/html/2009.00186) and [the lattice-lift review, Lemma 3.5](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2086-08.pdf).

In the conventional realization $E_8=D_8\cup(\tfrac12\mathbf1+D_8)$, let $g$ interchange coordinates 1 and 2. It preserves both cosets and the holomorphic extension. For $a=e_1+e_3$, one has $\langle a,ga\rangle=1$, so every standard lift has order four.

This alone would not prove unavoidable doubling. The lattice character

\[
\chi(x)=(-1)^{\langle a,x\rangle}=(-1)^{x_1+x_3}
\]

is well-defined even on the half-integral coset. With $r=e_1-e_2$ and $m=\langle x,r\rangle$, one has $gx=x-mr$ and

\[
\langle x,gx\rangle\equiv m\pmod2,
\qquad
\langle a,x+gx\rangle\equiv m\pmod2.
\]

It follows that $(\chi\widehat g)^2=1$. This lift is nonstandard; for example, $e_3+e_4$ is fixed by $g$ but its momentum state receives the character $-1$.

The transposition example establishes only standard-lift doubling. The signed-coordinate example (2)–(6) establishes the stronger relative statement: after fixing the actual action on the code sub-VOA, every allowed lift doubles. No claim about a global Spin/String obstruction or spectral invariant is used here.
