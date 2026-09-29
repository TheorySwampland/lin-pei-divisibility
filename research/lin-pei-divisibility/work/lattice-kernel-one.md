# Content-one kernel and square parity

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note treats the remaining content-one case of the [cyclic-kernel theorem](lattice-kernel-jump.md), with even pairings in the minus-one eigenlattice. Its square has a different fixed lattice and phase from the full-content-four case. Nevertheless, the same seed-character criterion follows.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\) odd. Let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

have actual order four and type zero, with \(\nu\) of order four. Put

\[
\chi(k)=e^{2\pi iB(h,k)},\qquad K_0=\ker\chi,
\qquad N=L\cap\ker(\nu+1).
\]

Assume that \(K\) has pairing content one, \(K_0\) has pairing content four, and every pairing on \(N\) is even. Write

\[
Z_L(\tau)=P_L(j(\tau)),\qquad P_L\in\mathbb Z[j].
\]

For the actual canonical order-four orbifold \(W\),

\[
\boxed{12\mid\dim W_n
\quad\Longleftrightarrow\quad48\mid P_L(0).}
\tag{1}
\]

In particular the required divisibility holds for every nontrivially orthogonally decomposable seed in this family, even if \(\nu\) mixes its factors. The statement is a criterion, not an assertion that every actual indecomposable seed satisfies its right side.

## Kernel input and square phase

Write \((r,t,s,s)\) for the eigenvalue multiplicities of \(\nu\). The reviewed [content-one classification](lattice-kernel-jump.md) gives

\[
[K:K_0]=4,\quad 8\mid r,\quad
A_K\cong(\mathbb Z/4)^{r-2},\quad
v_2(\det K)=2r-4.
\tag{2}
\]

Over \(\mathbb Z_2\), the lattice \(K\) is \(H\perp4T_0\), where \(H\) is the even unimodular hyperbolic plane and \(T_0\) is unimodular. Put

\[
\mathcal T=4K^*=(1+\nu+\nu^2+\nu^3)L.
\]

The same classification gives

\[
\mathcal T\subset K_0,\qquad B(k,k)\in8\mathbb Z
\quad(k\in\mathcal T),
\qquad \kappa=16B(h,h)\equiv0\text{ or }4\pmod8.
\tag{3}
\]

The order-four type condition is

\[
2t+3s+\kappa\equiv0\pmod8.
\tag{4}
\]

Let \(F=L^{\nu^2}\), of rank \(R=r+t\). The exact square phase on \(e^f\), for \(f\in F\), is

\[
\psi(f)=(-1)^{B(f,\nu f)}e^{4\pi iB(h,f)}
=(-1)^{B(k,k)/2}\chi(k),\qquad k=f+\nu f.
\tag{5}
\]

This is [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2), with the fixed shift retained, as derived in [the square-current note](lattice-square-current.md#the-square-fixes-the-full-fixed-lattice). In the present branch the phase is nontrivial: on \(K\), one has \(\psi=\chi^2\), of order two. Thus the lattice VOA fixed pointwise by the square is \(V_{F_0}\), where

\[
F_0=\ker(\psi:F\to\{\pm1\}),\qquad [F:F_0]=2.
\tag{6}
\]

In particular the square does not fix all of \(V_F\).

## Discriminant glue

Put \(q_4=r-2\), and let \(\Gamma\subset A_K\oplus A_N\) be the graph glue defining \(F\) over \(K\perp N\). Its projections are injective. The fixed lattice of the involution \(\nu^2\) has elementary two-primary discriminant, so \(2F^*\subset F\). Projection onto the primitive sublattice \(K\subset F\) gives \(\pi_KF^*=K^*\). Therefore

\[
K+2K^*\subset\pi_KF\subset K^*\cap\tfrac12K.
\]

Since \(A_K\) has only order-four cyclic factors, both bounds have image \(A_K[2]=2A_K\) modulo \(K\). Hence

\[
\Gamma_K=2A_K\cong(\mathbb Z/2)^{q_4}.
\tag{7}
\]

The two projections of \(\Gamma^\perp\) are surjective, by nondegeneracy of the discriminant pairings. The elementary discriminant of \(F\) gives \(2\Gamma^\perp\subset\Gamma\). Its projection onto \(A_K\) equals \(2A_K=\Gamma_K\), so injectivity of the projection of \(\Gamma\) forces \(2\Gamma^\perp=\Gamma\). Consequently \(\Gamma_N=2A_N\).

The exponent of \(A_N\) divides four because \(N\) is the fixed lattice of \(-\nu\). All its pairings are even, so its Smith invariants are two or four. Equation (7) now gives

\[
A_N\cong(\mathbb Z/2)^{t-q_4}\oplus(\mathbb Z/4)^{q_4},
\qquad \det F=2^{t+q_4}=2^{R-2}.
\tag{8}
\]

In particular \(F\), locally at two, has the form \(H\perp2T\) with \(T\) unimodular: the unimodular \(H\) already contained in \(K\) splits off in \(F\). The quotient \(F/2F^*\) is a nonsingular alternating plane over \(\mathbb F_2\).

For \(f=2x\in2F^*\), equation (5) has

\[
k=(1+\nu)f=4\pi_Kx\in4K^*=\mathcal T.
\]

Equation (3) gives \(\psi(f)=1\). Therefore the image of \(F_0\) in \(F/2F^*\) is a line. A line in an alternating plane is isotropic, so all pairings on \(F_0\) are even. Its determinant is

\[
\det F_0=[F:F_0]^2\det F=2^R.
\]

Scaling its form by one half therefore gives an integral unimodular lattice:

\[
\boxed{F_0=(J,2C),\qquad J\text{ integral unimodular of rank }R.}
\tag{9}
\]

It is \(F_0\), rather than \(F\), that has this scaled unimodular form.

## Square type forces evenness

Write the index-two extension as

\[
F=J\cup(J+u/2),\qquad u\in J\setminus2J,
\qquad C(u,u)\in4\mathbb Z.
\tag{10}
\]

The last condition is the evenness of \(F\) in its original form \(B=2C\). Choose \(w\in J\) with \(C(w,u)\) odd. Then the actual fixed-lattice character \(\psi\) is represented by \(w/2\pmod{F^*}\) in the original form, and

\[
F^*=\tfrac12\{y\in J:C(y,u)\text{ even}\},\qquad
F^*-w/2=\tfrac12\{y\in J:C(y,u)\text{ odd}\}.
\tag{11}
\]

From \(8\mid r\) and the rank equation, \(t+2s\equiv0\pmod8\). Combining this with (4) gives \(s\equiv\kappa\pmod8\). Thus

\[
4\mid s,\qquad 8\mid t,\qquad8\mid R.
\tag{12}
\]

The canonical square \(g^2\) has type zero, so every conformal weight of its twisted module lies in \(\tfrac12\mathbb Z\). Its moving rank is \(2s\), its oscillator vacuum energy is \(s/8\), and a momentum from (11) has energy \(C(y,y)/4\). Consequently

\[
s+2C(y,y)\equiv0\pmod4
\qquad\text{whenever }C(y,u)\text{ is odd}.
\]

By (12), every vector in that nonempty affine hyperplane has even norm in \(J\). Norm parity is a linear functional on \(J/2J\). A linear functional vanishing on an entire affine hyperplane not containing zero vanishes everywhere: differences give its kernel hyperplane, and one vector outside it gives the remaining value. Hence

\[
\boxed{J\text{ is even unimodular}.}
\tag{13}
\]

Set

\[
d=s-R/2=12n-R.
\]

The discriminant rank in (8) is at most the complementary moving rank \(2s\), giving \(d\ge-1\). Equations (12) and oddness of \(n\) give \(d\equiv4\pmod8\). Thus

\[
\boxed{d\ge4,\qquad d\equiv4\pmod8.}
\tag{14}
\]

## Exact square character

Let \(J_1=\{y\in J:C(y,u)\text{ odd}\}\). The exact twining and full twisted characters of the square are

\[
G_2=
\bigl(\theta_J(2\tau)-\theta_{J+u/2}(2\tau)\bigr)
\frac{\eta(\tau)^{2d}}{\eta(2\tau)^{R+2d}},
\tag{15}
\]

\[
H_2=2^{d+1}\theta_{J_1}(\tau/2)
\frac{\eta(\tau)^{2d}}{\eta(\tau/2)^{R+2d}}.
\tag{16}
\]

The square twisted multiplicity is \(2^{(2s-(R-2))/2}=2^{d+1}\). In particular

\[
32\mid\operatorname{CT}H_2.
\tag{17}
\]

All phases in (15) come from (5) and (6). The normalization in (16) is the canonical positive lattice twisted-module multiplicity, equivalently the exact \(+1\) modular \(S\)-transform of (15). The projection to \(X_{20}\) is not replaced by half of the full square-twisted space.

## Neighbor decomposition

Let \(J_0=\{y\in J:C(y,u)\text{ even}\}\). It is even of determinant four. Its three nontrivial discriminant cosets have representatives \(v\), \(u/2\), and \(u/2+v\), with \(v\in J_1\). The first has even norm; the latter two have integral norms of opposite parity, because \(C(u,v)\) is odd. Thus the two other unimodular extensions of \(J_0\) consist of one even lattice \(E\) and one odd lattice \(O\).

Their theta sums give the exact identity

\[
\theta_J(\tau)-\theta_{J+u/2}(\tau)
=\theta_J(\tau)-\theta_E(\tau)+\theta_O(\tau+1).
\tag{18}
\]

Put \(A=O\perp\mathbb Z^d\), an integral unimodular lattice of rank \(R+d=12n\). Using \(\theta_4(2\tau)=\eta(\tau)^2/\eta(2\tau)\), equation (15) becomes

\[
G_2=-Z_A(2\tau+1)+Q(\tau),
\tag{19}
\]

\[
Q(\tau)=
\frac{\bigl(\theta_J(2\tau)-\theta_E(2\tau)\bigr)
\theta_4(2\tau)^d}{\eta(2\tau)^{R+d}}.
\]

The minus sign uses \(\eta(2\tau+1)^{12n}=-\eta(2\tau)^{12n}\), since \(n\) is odd. Both \(J\) and \(E\) are even, so their theta difference is a series in \(q^2\), with even coefficients and zero constant term. Since \(4\mid d\), one has \(\theta_4(2\tau)^d\equiv1\pmod8\). The reciprocal denominator is \(q^{-n}\) times an integral series in \(q^2\). Its constant coefficient, with odd \(n\), therefore obeys

\[
\boxed{16\mid\operatorname{CT}Q.}
\tag{20}
\]

This step needs only even coefficients of the theta difference and the parity of its exponents; it does not require a stronger theta congruence between the two neighbors.

## Constant coefficient and criterion

Use the normalization and arithmetic of [the seed-character criterion](lattice-square-parity.md#theta-normalization). Write

\[
\Theta_A(q)=\sum_{\ell=0}^{\lfloor3n/2\rfloor}
a_\ell\vartheta_3(q)^{12n-8\ell}\delta(q)^\ell,
\qquad a_0=1,\qquad a_\ell\in2\mathbb Z\ (\ell>0),
\]

and put

\[
f(q)=q^{-1}\prod_{m\text{ odd}}(1+q^m)^{24}.
\]

The actual summand \(\mathbb Z^d\subset A\) gives free independent sign changes on the last \(d\) coordinates of its shadow. The triangular shadow expansion, exactly as in [the reviewed shadow argument](lattice-square-parity.md#shadow-divisibility), gives

\[
2^d\mid a_n,\qquad16\mid a_n.
\tag{21}
\]

Let \(z=\operatorname{CT}Z_L\), \(b=\operatorname{CT}G_2\), and \(c=\operatorname{CT}H_2\). By (19) and (20),

\[
b\equiv-\sum_\ell a_\ell\operatorname{CT}f^{n-\ell}\pmod{16}.
\]

Every positive-power constant \(\operatorname{CT}f^k\) is divisible by twenty-four, and negative powers have zero constant. Thus (21) and evenness of \(a_\ell\) for \(\ell>0\) give

\[
b\equiv-\operatorname{CT}f^n\pmod{16}.
\]

The seed theta expansion similarly gives

\[
z\equiv\operatorname{CT}j^n+P_L(0)\pmod{16}.
\]

The reviewed Laurent congruence \(f\equiv j\pmod{16}\) now yields

\[
\boxed{z+b\equiv P_L(0)\pmod{16}.}
\tag{22}
\]

Let \(U=V_L^{\operatorname{orb}(g^2)}\). Its exact character and (17) give

\[
\dim U_n=(z+b)/2+c,\qquad32\mid c.
\]

The lattice-involution theorem supplies \(12\mid\dim U_n\). The kernel-jump theorem supplies \(16\mid D\) for the odd order-four twist, so the [canonical tower reduction](lattice-square-current.md#reduction-of-the-remaining-odd-parameter-case) applies. Consequently

\[
12\mid\dim W_n
\quad\Longleftrightarrow\quad24\mid\dim U_n
\quad\Longleftrightarrow\quad16\mid z+b
\quad\Longleftrightarrow\quad16\mid P_L(0).
\]

Every even unimodular seed has \(24\mid P_L(0)\), by the lattice constant theorem and \(24\mid\operatorname{CT}j^k\) for \(k>0\). The last condition is therefore equivalent to \(48\mid P_L(0)\), proving (1).

The [decomposable-seed argument](lattice-square-parity.md#decomposable-seed) uses only its orthogonal factorization and the seed character. It proves \(48\mid P_L(0)\) whenever the seed decomposes nontrivially: either some factor has rank not divisible by twenty-four and the character acquires a positive factor of \(j\), or every factor has rank divisible by twenty-four and the constant factors are each divisible by twenty-four. This proves the stated corollary without requiring \(\nu\) to preserve the individual factors.

## Review and scope

The focused `jump_square_review` agent independently passed the complete assembled proof: the discriminant glue, actual square phase and kernel, scaled unimodular form and its forced evenness, square multiplicity and momentum normalization, neighbor identity, eta sign, constant-coefficient correction, shadow extraction, and final orbifold equivalence. It directly checked the standard-lift formula, Harada's two theta expansions, and the exact EMS normalization and canonical grade labels. The supervising arithmetic agent independently derived the same structure and neighbor reduction and read back the whole note without finding a gap.

The criterion leaves the actual indecomposable-seed question open. It does not identify \(U\) as a lattice VOA, and does not identify the full square-twisted character with one canonical eigencomponent. No old note was changed while developing this result.
