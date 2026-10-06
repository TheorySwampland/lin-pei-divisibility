# Residual involution of the quartic fermion lift

**Verdict: PASS.** For the specified action $q=\exp(2\pi i(a+e_1)(0))$ on $V_{D_{24}^+}$, the actual type-zero involution orbifold is the lattice VOA of

\[
L_G=K+\mathbb Zc,
\qquad
K=\{z\in\mathbb Z^{24}:\textstyle\sum_i z_i\equiv0\pmod4\},
\qquad c=a-e_1,
\]

where $a=(1/4)^{24}$. Its root system is $A_{24}$ and its weight-one dimension is $624$. The proposed integral twisted-sector selection is correct. Six Hadamard blocks give a full Ising frame, so this example remains framed.

This is the bounded lattice gate conditional on the supplied identification of the second normalized fermion lift with $q$. The residual bosonic automorphism has order two; the cyclic orbifold theorem below is applied with that order, regardless of the order of the preceding fermionic lift. The completed cubic calculation is unchanged.

## Exact involution and fixed lattice

Write

\[
L=D_{24}\cup(h+D_{24}),
\quad D_{24}=\{z\in\mathbb Z^{24}:\textstyle\sum_i z_i\in2\mathbb Z\},
\quad h=(1/2)^{24},
\quad \alpha=a+e_1.
\]

Then $2\alpha=h+2e_1\in L$, so the inner automorphism $q$ has order dividing two. It is nontrivial because $(\alpha,e_2+e_3)=1/2$. Thus $q$ has exact order two and equals its inverse.

For $z\in D_{24}$,

\[
(\alpha,z)=\frac14\sum_i z_i+z_1,
\]

so its fixed integer momenta are exactly $K$. For $h+z\in h+D_{24}$,

\[
(\alpha,h+z)=\frac72+\frac14\sum_i z_i+z_1,
\]

which is integral precisely when $\sum_i z_i\equiv2\pmod4$. Since $2c=h-2e_1$, these fixed half-integer momenta are $2c+K$. Therefore

\[
L_0=\{x\in L:(\alpha,x)\in\mathbb Z\}
=K\cup(2c+K),
\qquad V_L^{\langle q\rangle}=V_{L_0}.
\tag{1}
\]

All Heisenberg generators are fixed. The indices are $[\mathbb Z^{24}:K]=4$, $[L:K]=4$, and $[L_0:K]=2$, giving $\det K=16$ and $\det L_0=4$.

## Even unimodular extension

The proposed glue vector satisfies

\[
c^2=24/16-1/2+1=2,
\qquad (c,z)=\frac14\sum_i z_i-z_1\in\mathbb Z\quad(z\in K).
\]

Also

\[
4c=(1^{24})-4e_1\in K,
\]

while $c,2c,3c$ are not integral vectors and hence are not in $K$. Its class modulo $K$ has order four. The lattice $K$ is even because $\sum_i z_i^2\equiv\sum_i z_i\equiv0\pmod2$. It follows that

\[
L_G=K\cup(c+K)\cup(2c+K)\cup(3c+K)
\tag{2}
\]

is an even integral lattice of determinant $16/4^2=1$. Equivalently, it is an index-two even unimodular overlattice of the actual fixed lattice $L_0$.

## Twisted module and selected part

Use $q=\exp(-2\pi i\alpha(0))$, the same involution. Li's construction then gives the twisted momentum set $L+\alpha$, with ordinary integer-moded oscillators. This sign convention is [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5).

Put $\delta=2e_1$. Since $\alpha=c+\delta$ and $\delta\in L$, the momentum set is also $c+L$. The four cosets of $K$ in it are

\[
c+K,\quad 3c+K,\quad c+\delta+K,\quad3c+\delta+K.
\tag{3}
\]

Indeed $D_{24}=K\cup(\delta+K)$ and $h=2c+\delta$. The first two cosets in (3) have even norms. The last two have odd norms, since

\[
(c+\delta)^2=3,
\qquad(3c+\delta)^2=13,
\]

and adding a vector of $K$ preserves those norm parities. Thus the integral-weight part of the twisted module has exactly the momenta

\[
(c+K)\cup(3c+K)=c+L_0.
\tag{4}
\]

There is also an explicit check of the action normalization. On the original Fock summand labeled by $\lambda\in L$, the twisted energy is

\[
L_0^{\mathrm{tw}}=rac{\lambda^2}{2}+(\alpha,\lambda)+\frac{\alpha^2}{2}+N,
\qquad \frac{\alpha^2}{2}=\frac32,
\quad N\in\mathbb Z_{\ge0}.
\]

The bare action on that old vector space is $q_{\mathrm{old}}=\exp(2\pi i(\alpha,\lambda))$. The normalized twisted action is

\[
\Phi(q)=-q_{\mathrm{old}}
=\exp(2\pi iL_0^{\mathrm{tw}}).
\tag{5}
\]

It still satisfies covariance and has square one. Its fixed space is precisely the integral-weight space (4). Thus using the uncorrected action on the original Fock labels would select the wrong piece; the scalar in (5) fixes the normalization explicitly.

## Minimum and orbifold identification

The integer part of $L+\alpha$ can be written $a+w$ with $w\in\mathbb Z^{24}$ of odd coordinate sum. The unconstrained coordinate minimum is $a$, of norm $3/2$, but it has even shift parity and is excluded. The cheapest admissible change replaces one $1/4$ by $-3/4$, increasing squared norm by $1/2$. Thus its minimum norm is two, attained exactly at

\[
a-e_i,\qquad i=1,\ldots,24.
\tag{6}
\]

The half-integer part can be written $(3/4)^{24}+w$ with the same odd parity condition on $w$. Its unconstrained nearest vector is $-a$, obtained with the even shift $w=-(1^{24})$, so it too is excluded. Changing one coordinate to $3/4$ gives the only norm-two possibilities,

\[
-a+e_i,\qquad i=1,\ldots,24.
\tag{7}
\]

Hence the twisted conformal weight is $\rho=1$, with forty-eight ground vectors. For this order-two automorphism, the cyclic type is $2^2\rho=0\pmod2$. All nonvacuum twisted or untwisted eigenspaces have positive conformal weight.

In the type-zero labeling of [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142#S5), the nontrivial twisted eigenspaces have conformal weights $j/2$ modulo one. Therefore the selected eigenspace is exactly (4), in agreement with (5). Their theorem constructs the holomorphic extension

\[
V_L^{\operatorname{orb}(\langle q\rangle)}
=V_{L_0}\oplus V_{c+L_0}.
\]

The even lattice $L_G$ supplies the extension products. Any other nonzero coherent products on these same simple-current summands differ by a scalar two-cocycle on $C_2$. It is a coboundary because $H^2(C_2;\mathbb C^\times)=0$: rescale a lift of the generator by a square root of the inverse of its square. Thus the actual cyclic orbifold is $V_{L_G}$ as an extension of $V_{L_0}$.

## Root system and dimension

The roots of $L$ are the $D_{24}$ roots $\pm e_i\pm e_j$; its spinor coset has minimum norm six. A root is fixed by $q$ precisely when it is a difference root. Hence $L_0$ has the $24\cdot23=552$ roots of $A_{23}$ and

\[
\dim(V_{L_0})_1=24+552=576.
\]

All forty-eight shifted roots (6)–(7) have integral weight and are selected. There is no extra oscillator contribution to twisted weight one, since the twisted minimum already equals one. Thus

\[
\boxed{\dim(V_{L_G})_1=24+552+24+24=624.}
\tag{8}
\]

The root-system identification follows directly. Set $w_i=a-e_i$. Their Gram matrix is

\[
(w_i,w_j)=1+\delta_{ij}.
\]

This is the Gram matrix of the basis $E_i-E_{25}$ of the $A_{24}$ root lattice in the sum-zero subspace of $\mathbb R^{25}$. The differences $w_i-w_j=e_j-e_i$ are the fixed roots, and $\pm w_i$ are the new roots. Together they are exactly the six hundred roots of $A_{24}$. Since $L_G$ is even unimodular of rank twenty-four, it is the Niemeier lattice of that root type.

## Full frame

On each of six disjoint four-coordinate blocks, use the four rows of

\[
H_4=
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}.
\]

Every row has coordinate sum zero or four, hence lies in $K$. The rows have norm four and satisfy $H_4H_4^{\mathsf T}=4I_4$. Across all six blocks they give twenty-four mutually orthogonal norm-four lattice vectors in $L_G$. Each rank-one factor gives two Ising vectors, yielding a full forty-eight-vector Ising frame. This checks the proposed frame directly inside $K$ and establishes the framed scope without any assumption about the original fermion frame.

The independent shell and frame check is recorded in [the quartic shell review](walsh-review-quartic-lattice-shell-2026-10-06.md). This bounded lattice audit is complete; it does not identify a new nonframed VOA or assert a sigma Euler trace comparison.

## Final saved-file review

The lattice, type, selection, extension, and frame sections of the saved [combined quartic construction](fusion-quartic-gso-orbifold-2026-10-06.md) have now been read in full and **PASS without correction**. The independent shell reviewer also passed the shifted minimum, all forty-eight roots, the exact selected lattice, and the Hadamard frame, and has stopped this gate.

The additional type-one comparison in that note is correct. For $q_0=\exp(2\pi i a(0))$, one has $L+a=(a+D_{24})\cup(-a+D_{24})$. Each half has a unique minimum of norm $3/2$, so $\rho(q_0)=3/4$ and the residual involution has type one. Since $z^2/2\in\mathbb Z$ and $\sum z_i/4\in\tfrac12\mathbb Z$ for $z\in D_{24}$, every twisted weight lies in $3/4+\tfrac12\mathbb Z$. There is no integral-weight twisted piece. The saved note correctly limits the failure to the ordinary holomorphic cyclic extension using a nontrivial twisted sector.

Its use of $\Delta(-\alpha,z)$ rather than $\Delta(+\alpha,z)$ does not alter the selected involution sector: $2\alpha\in L$, and $\exp(-2\pi i(\alpha,x))=\exp(2\pi i(\alpha,x))$ for $x\in L$. Thus its displayed formula $\Phi(q_1)=-q_{\mathrm{bare}}$ agrees exactly with (5). The claimed $C_2$ extension uniqueness is the scalar two-cocycle argument above. The $A_{24}$ root lattice determinant $25$ gives index five in $L_G$, and the full Hadamard frame is already contained in the fixed lattice $K\subset L_0$.

The separate group reviewer retains the Spin/String and direct full-fermion paragraph audit. No additional claim about that paragraph is needed for this lattice result. All work in this bounded lane is now complete and frozen.
