# Socle bosonization

Research date: 2026-10-23. The entry was reread for the continuation from `9e0a74f`. This note gives a complete actual-field argument from a first-order socle equation to an integral semisimple current. It also derives that equation from the first nonzero self-product of the Frobenius socle. The argument uses the full normal-product null relations, not just their action on the Zhu top. These are author deductions; no independent review is claimed.

## Setting and conclusion

Let $H=\bigoplus_{n\ge0}H_n$ be a simple self-contragredient VOA over $\mathbb C$, with finite-dimensional homogeneous pieces. Assume that

$$
B=H_0
$$

is a nontrivial finite local commutative Frobenius algebra. Let $\mathfrak m$ be its maximal ideal, $\varepsilon:B\to\mathbb C$ its residue character, and $\lambda(x)=\langle x,1\rangle$ its invariant Frobenius functional. Normalize its socle generator $b$ by

$$
\operatorname{Soc}(B)=\mathbb Cb,
\qquad
\lambda(b)=1,
\qquad
bx=\varepsilon(x)b.
\tag{1}
$$

In particular $b\in\mathfrak m$ and $b^2=0$. Write $T=L_{-1}$.

The conclusion proved below is the existence of a positive even integer $N$ and an actual current $J\in H_1$ such that

$$
J_1J=N1,
\qquad
D=J_0\text{ is semisimple on }H,
\qquad
\operatorname{Spec}(D)\subseteq\mathbb Z,
\qquad
Db=Nb.
\tag{2}
$$

Moreover $D$ is positive on $\mathfrak m$, and a grading-preserving conformal deformation gives

$$
\widetilde L_1J=-N1.
\tag{3}
$$

The proof has a reusable intermediate statement: if an actual current $h$ already satisfies

$$
h_{-1}b=Tb,
\qquad h_0b=Nb,
\qquad N\ne0,
\tag{4}
$$

then the argument starting with the jet recurrence below gives (2), with this same $N$. In particular it forces $N$ to be a positive integer. The first-self-product construction supplies an even $N$ and establishes (4) without assuming a weight-two detector.

The current in (2)–(3) supplies the real-spectrum input of the established [holomorphic current obstruction](background-current-spectral-flow.md). The present note establishes the current construction; its use in the original divisibility problem also uses the standing completion and obstruction results.

## Two elementary facts

### No zero divisor

In a simple vertex algebra,

$$
c\ne0,\quad u\ne0
\quad\Longrightarrow\quad
Y(c,z)u\ne0.
\tag{5}
$$

For completeness, fix $c$ and let $K=\{u:Y(c,z)u=0\}$. Locality with any $Y(v,w)$ gives

$$
(z-w)^M Y(c,z)Y(v,w)u=0\qquad(u\in K).
$$

Multiplication by $(z-w)^M$ is injective in the relevant iterated Laurent-series space. Comparing coefficients shows that every $v_nu$ belongs to $K$. Thus $K$ is a submodule of the adjoint module. If it contains a nonzero vector, simplicity gives $K=H$; then $Y(c,z)1=e^{zT}c=0$, so $c=0$.

This use of simplicity concerns two fixed states. It does not assert injectivity for arbitrary inputs depending on the same formal variable.

### A derivative annihilates the socle

For every $c\in B$,

$$
(Tc)_{-1}b=c_{-2}b=0.
\tag{6}
$$

Indeed, for $u\in H_1$, adjointness of the primary weight-zero state $c$ gives

$$
\langle u,c_{-2}b\rangle
=\langle c_0u,b\rangle
=\varepsilon(c_0u)
=-\varepsilon(u_0c)=0.
$$

Here $u_0$ is a derivation of $B$ and preserves $\mathfrak m$. Nondegeneracy on $H_1$ proves (6). Differentiating $cb=\varepsilon(c)b$ consequently gives

$$
c_{-1}Tb=\varepsilon(c)Tb,
\qquad
b_{-2}c=\varepsilon(c)Tb.
\tag{7}
$$

The two distinct identities $c_{-2}b=0$ and $b_{-2}c=\varepsilon(c)Tb$ will both be used. They must not be interchanged.

## The first socle self-product

All modes of weight-zero states commute, because their nonnegative products have negative conformal weight. By (5), $Y(b,z)b$ is nonzero. Let $N$ be its least nonzero power:

$$
b_{-j-1}b=0\quad(0\le j<N),
\qquad
w=b_{-N-1}b\ne0.
\tag{8}
$$

Since $b^2=0$ and $b_{-2}b=\tfrac12T(b^2)=0$, one has $N\ge2$. Skew symmetry at the first nonzero coefficient gives $w=(-1)^Nw$, so $N$ is even. Also $w\in H_N$.

Choose $v\in H_N$ with $\langle v,w\rangle=1$, and put

$$
q=b_{N-1}v\in B,
\qquad
h=b_{N-2}v\in H_1.
\tag{9}
$$

Adjointness gives

$$
\varepsilon(q)
=\langle b_{N-1}v,b\rangle
=\langle v,b_{-N-1}b\rangle=1.
\tag{10}
$$

Thus $q$ is a unit. We do not assume $q=1$, and do not require $v$ to be quasiprimary. This avoids any simultaneous normalization issue.

### The null moment identity

For $0\le r<N$, (8) gives the actual zero state

$$
(T^rb)_{-1}b=r!\,b_{-r-1}b=0.
\tag{11}
$$

Apply its mode $N+r-d-1$ to $v$, where $d$ is zero or one. Normal ordering and commutativity of the $b$-modes give

$$
\sum_p (-1)^r(p+1)(p+2)\cdots(p+r)
\,b_p b_{N-d-2-p}v=0.
$$

The coefficient polynomials, for $0\le r<N$, form a basis of the polynomials of degree less than $N$. Hence

$$
\sum_p P(p)\,b_p b_{N-d-2-p}v=0
\qquad(\deg P<N).
\tag{12}
$$

Only $-d-1\le p\le N-1$ contribute: a mode of index at least $N$ annihilates $v$, and the two $b$-modes can be interchanged.

For $d=0$, write $Y_p=b_p b_{N-2-p}v$. Its endpoints are

$$
Y_{-1}=Y_{N-1}=b_{-1}q=b,
\qquad Y_0=b_0h.
$$

Choose $P(p)=\prod_{j=1}^{N-2}(p-j)$, with the empty product interpreted as one when $N=2$. Only $p=-1,0,N-1$ remain in (12). Their coefficients are $(N-1)!,(N-2)!,(N-2)!$, respectively, because $N$ is even. Consequently

$$
b_0h=-Nb,
\qquad h_0b=Nb.
\tag{13}
$$

For $d=1$, write $X_p=b_p b_{N-3-p}v$. Then

$$
X_p=X_{N-3-p},
\qquad
X_{-2}=b_{-2}q=Tb,
\qquad
X_{-1}=b_{-1}h.
$$

Choose $P(p)=\prod_{j=0}^{N-3}(p-j)$, again using the empty product for $N=2$. Only the four endpoints $-2,-1,N-2,N-1$ remain. Their coefficients are $(N-1)!,(N-2)!,(N-2)!,(N-1)!$. Thus

$$
b_{-1}h=-(N-1)Tb.
$$

Skew symmetry, together with (13), now gives the exact state equation

$$
\boxed{\quad h_{-1}b=Tb.\quad}
\tag{14}
$$

This proves (4). The integer $N$ is the first self-product order of the normalized Frobenius socle; no projection to a separately chosen vacuum channel is involved.

## The jet recurrence

Set $D=h_0$ and, for $c\in B$, define

$$
U_j(c)=(T^jc)_{-1}b=j!\,c_{-j-1}b
\qquad(j\ge0).
\tag{15}
$$

Since $h_n c=0$ for $n\ge1$, the current commutator gives

$$
[h_{-1},(T^jc)_{-1}]
=j![h_{-1},c_{-j-1}]
=j!(Dc)_{-j-2}
=\frac1{j+1}(T^{j+1}Dc)_{-1}.
$$

Using $h_{-1}b=Tb$ and differentiating (15) yields

$$
\boxed{\quad
U_{j+1}\bigl((j+1-D)c\bigr)
=(j+1)(T-h_{-1})U_j(c).
\quad}
\tag{16}
$$

For $c\in\mathfrak m$, one has $U_0(c)=0$.

### Spectrum on the vacuum algebra

Let $E_\rho\subseteq\mathfrak m$ be a generalized eigenspace of $D$. If $\rho$ is not a positive integer, every $j+1-D$ is invertible on $E_\rho$. Equation (16) inductively implies $U_j(E_\rho)=0$ for every $j$. Nonnegative modes of $c\in B$ annihilate $b$ as well, so

$$
Y(c,z)b=0\qquad(c\in E_\rho).
$$

By (5), $E_\rho=0$.

Now let $\rho=n\in\mathbb Z_{>0}$. The same induction gives $U_j(E_n)=0$ for $j<n$. At the resonant step, (16) gives

$$
U_n((D-n)E_n)=0.
$$

The subspace $(D-n)E_n$ is $D$-stable. On it, all subsequent operators $j-D$ for $j>n$ are invertible. Applying (16) to this subspace proves that every $U_j$ vanishes there. Equation (5) therefore forces $(D-n)E_n=0$.

We have proved

$$
D|_{\mathfrak m}\text{ is semisimple},
\qquad
\operatorname{Spec}(D|_{\mathfrak m})\subseteq\mathbb Z_{>0},
\qquad
\ker(D|_B)=\mathbb C1.
\tag{17}
$$

In fact eigenvalue one is also excluded by (6), which says $U_1(B)=0$. The weaker conclusion (17) is sufficient below. In particular $D$ is invertible on $\mathfrak m$.

## Scalar level without changing the equation

Write $\kappa=h_1h\in B$. Skew symmetry gives $h_0h=\tfrac12T\kappa$, hence $(h_0h)_0=0$. Apply $h_1$ to (14). Since $h_1b=0$ by weights,

$$
\kappa_{-1}b
=[h_1,h_{-1}]b
=h_1Tb
=h_0b
=Nb.
$$

It follows that

$$
\varepsilon(\kappa)=N.
\tag{18}
$$

By (17), the actual state

$$
f=-\frac12(D|_{\mathfrak m})^{-1}(\kappa-N1)\in\mathfrak m
$$

is defined. Put

$$
J=h+Tf.
\tag{19}
$$

The standard mode identities give

$$
J_0=D,
\qquad
J_1J=\kappa+2Df=N1.
\tag{20}
$$

For example, $h_1Tf=Df$, $(Tf)_1h=Df$, and $(Tf)_1Tf=0$. Equation (6) shows that the correction preserves the essential state equation:

$$
J_{-1}b=Tb,
\qquad
J_0b=Nb,
\qquad
J_nb=0\quad(n\ge1).
\tag{21}
$$

Since $J_1J=N1$, skew symmetry gives $J_0J=0$, and all higher nonnegative products vanish by weights. Thus the modes satisfy the scalar Heisenberg relations

$$
[J_m,J_n]=mN\,\delta_{m+n,0}\operatorname{id}.
\tag{22}
$$

No semisimplicity on positive conformal grades has been assumed in this normalization.

## Dressing the actual field

Put $B(z)=Y(b,z)$. Equations (21) give

$$
\partial_zB(z)=:J(z)B(z):,
\qquad
[J_n,B(z)]=Nz^nB(z)\quad(n\in\mathbb Z).
\tag{23}
$$

Define

$$
L(z)=\exp\!\left(-\sum_{n>0}\frac{J_{-n}}n z^n\right),
\qquad
R(z)=\exp\!\left(\sum_{n>0}\frac{J_n}n z^{-n}\right),
$$

$$
A(z)=L(z)B(z)R(z).
\tag{24}
$$

These expressions are interpreted on fixed homogeneous input states. Every positive mode $J_n$, $n>0$, lowers the original conformal weight by $n$. Therefore $R(z)u$ and $R(z)^{-1}u$ are finite Laurent polynomials for each $u\in H$. The series $L(z)$ and $L(z)^{-1}$ contain only nonnegative powers. Lower truncation of $B(z)$ makes each coefficient in (24) finite. More precisely, for $u\in H_d$,

$$
A(z)u\in\bigoplus_{r\ge-d} H_{d+r}z^r.
\tag{25}
$$

Differentiating (24) and using the normal-ordering convention in (23), the negative oscillator terms cancel on the left and the strictly positive oscillator terms cancel on the right. The remaining zero-mode term is

$$
\boxed{\quad z\partial_zA(z)=A(z)D.\quad}
\tag{26}
$$

The scalar Heisenberg commutators similarly give

$$
[J_n,A(z)]=0\qquad(n\ne0).
\tag{27}
$$

For $n>0$, the commutator with $L(z)$ is $-Nz^nL(z)$ and cancels the commutator with $B(z)$. For $n<0$, the corresponding cancelling term comes from $R(z)$.

### Injectivity on fixed states

The map $u\mapsto A(z)u$ is injective. To prove this without an invalid formal-series interchange, suppose $A(z)u=0$. Expand the finite expression

$$
R(z)^{-1}u=\sum_s z^{-s}P_su,
$$

where each $P_s$ is a finite sum of words in positive oscillator modes. By (27),

$$
A(z)P_su=P_sA(z)u=0.
$$

Thus $A(z)R(z)^{-1}u=0$ as a finite sum. Using the factorization from (24),

$$
B(z)u=L(z)^{-1}A(z)R(z)^{-1}u=0.
$$

Equation (5) gives $u=0$.

This proof only commutes $A(z)$ past finite words on a fixed input. It never applies a positive-mode exponential to an arbitrary infinite series $A(z)u$, which could cause an unjustified infinite mixing of coefficients.

### Integral semisimplicity on every grade

Write $A(z)=\sum_{r\in\mathbb Z}A_rz^r$. Equation (26) is

$$
A_r(D-r)=0\qquad(r\in\mathbb Z).
\tag{28}
$$

The operator $D$ preserves each finite-dimensional original conformal grade. On a generalized eigenspace of eigenvalue $\rho$, (28) implies $A_r=0$ whenever $r\ne\rho$, since $D-r$ is invertible there.

If $\rho\notin\mathbb Z$, every coefficient vanishes on that generalized eigenspace, contradicting injectivity of $A(z)$. If $\rho\in\mathbb Z$, equation (28) at $r=\rho$ shows that $A(z)$ annihilates every vector in the image of $D-\rho$ on that block. Injectivity forces this image to be zero.

Therefore

$$
\boxed{\quad
D\text{ is semisimple on }H,
\qquad \operatorname{Spec}(D)\subseteq\mathbb Z.
\quad}
\tag{29}
$$

No opposite exponential field, lattice inverse, charge-coset finiteness, or Heisenberg Fock decomposition is needed.

## Scalar conformal anomaly

Let $\ell=L_1J\in B$. The zero-mode adjoint identity is

$$
D^\dagger=-D-M_\ell.
$$

Since $D$ preserves $\mathfrak m$, $D^\dagger b$ belongs to the socle. Its pairing with $1$ is $\langle b,D1\rangle=0$, so $D^\dagger b=0$. Using $Db=Nb$ gives

$$
\varepsilon(\ell)=-N.
\tag{30}
$$

By (17), define

$$
c=\frac12(D|_{\mathfrak m})^{-1}(\ell+N1)\in\mathfrak m,
\qquad
\widetilde\omega=\omega+T^2c.
\tag{31}
$$

The [grading-preserving conformal-deformation calculation](socle-mode-current.md#arbitrary-square-zero-state) gives

$$
\widetilde T=T,
\qquad \widetilde L_0=L_0,
\qquad
\widetilde L_1J=\ell-2Dc=-N1.
\tag{32}
$$

The central charge is unchanged. Explicitly, $\widetilde L_n=L_n+n(n+1)c_{n-1}$; the primary weight-zero commutators and the commuting modes of $c$ verify the Virasoro relations with the same central term. The established deformation result retains the regularity, holomorphicity, and self-contragredience assumptions when those are present.

The actual current $J$ and its scalar level (20) are unchanged by this last step. Together, (20), (29), and (32) prove (2)–(3). Equivalently, $u=-J/N$ has scalar anomaly one, rational semisimple spectrum, and scalar level $1/N$.

## Scope of the deduction

The first-order equation (14) is the decisive extra consequence of the full self-product null relations. The earlier highest multiplication commutator calculation loses the socle character and does not imply it. Once the equation is available, the jet recurrence eliminates both nonintegral vacuum charges and their Jordan parts, permits an actual scalar-level correction, and the dressed-field equation quantizes the current on all of $H$.

The Frobenius socle $b$ in (1) is fixed throughout. No identification with a particular extension-channel projector is made. The proof depends on simplicity, the nonnegative finite grading, and the nondegenerate invariant form exactly where stated.

## Ordinary module continuation

The [charge-translation argument](socle-charge-translation.md) extends the dressed-field calculation to every irreducible ordinary module. Contragredient duality makes its charge shift invertible and gives an explicit square-root energy bound without a spanning-set theorem. For the holomorphic completion the single parameter \(t=1/2\) produces a twist of order at most two with vacuum weight \(-N/8\), which already gives the contradiction.
