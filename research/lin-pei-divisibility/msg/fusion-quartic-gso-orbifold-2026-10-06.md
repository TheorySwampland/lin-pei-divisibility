# Two normalized Spin lifts and the quartic fermion orbifold

The same real signed-permutation action of $C_4$ on forty-eight fermions has two parity-normalized Spin lifts. Both admit String trivializations, but they induce different involutions on the positive GSO extension. One involution has cyclic type one. The other has a genuine holomorphic cyclic orbifold, explicitly the Niemeier lattice VOA with root system $A_{24}$ and weight-one dimension $624$.

This note establishes the actual group, anomaly, and bosonic-construction gate. It does not identify a spectral sigma Euler section with any physical trace.

## Actual group and Spin choice

Let $U=\mathbb C^{24}$ and let $G=\langle h\rangle\cong C_4$ act by $h=iI_U$. Its underlying real action is a signed coordinate permutation, with a quarter-turn in each of twenty-four oriented coordinate planes. The central element $t=h^2$ is fermion parity, acting as $-I_{48}$.

Let $B_j$ be the positive oriented Clifford bivector of plane $j$, with $B_j^2=-1$, and put $\omega=\prod_{j=1}^{24}B_j$. The two lifts of $h$ to $\operatorname{Spin}(48)$ are

\[
s_0(h)=\prod_{j=1}^{24}\exp(\pi B_j/4),
\qquad s_1(h)=-s_0(h).
\]

Each satisfies

\[
s_\epsilon(h)^2=\omega,
\qquad \omega^2=1,
\]

so both define actual homomorphisms $s_\epsilon:G\to\operatorname{Spin}(48)$ and both have the required normalization $t\mapsto+\omega$. There are exactly two: any two lifts of this fixed orthogonal representation differ by a character in $\operatorname{Hom}(C_4,C_2)$.

The element $h$ lies in $SU(24)$ because $i^{24}=1$, and $s_0(h)$ agrees with its canonical $SU(24)$ lift. For example, adjust one angle in the path with terminal plane angles $(\pi/2)^{24}$ by $-12\pi$ to obtain a determinant-one path; this changes the corresponding Spin factor by $(-1)^6=1$. Thus no chirality convention is hidden in the designation of $s_0$.

## Integral String obstruction

Both lifts have vanishing integral $\lambda=p_1/2$ on $BG$. This can be computed before restricting to the torsion cohomology of $BC_4$.

For a circle action with plane weights $k_1,\ldots,k_{24}$, the map $S^1\to SO(48)$ lifts to Spin when $\sum k_j$ is even. On the torsion-free group $H^4(BS^1;\mathbb Z)$, its characteristic class is

\[
\lambda=\frac12\sum_{j=1}^{24}k_j^2\,u^2.
\]

The circle weights

\[
k=(1^{24}),
\qquad k'=(5,1^{23})
\]

have even sums. Their restrictions to the fourth roots of unity give $s_0$ and $s_1$, respectively: the extra full rotation in the first plane changes the lift of $h$ by $-1$. Their coefficients of $u^2$ are $12$ and $24$. Under restriction to

\[
H^4(BC_4;\mathbb Z)=\mathbb Z/4\{x^2\},
\]

both classes vanish. Consequently both normalized Spin bundles admit String lifts. Each has a unique equivalence class of String lifts because $H^3(BC_4;\mathbb Z)=0$. This is a statement about equivalence classes, not a preferred cochain representative or a contractible choice space.

This computation uses integral $\lambda$ on a Spin circle and then restricts; it does not infer $\lambda=0$ merely from $p_1=0$ over a torsion base.

## Positive GSO extension and its two involutions

Write

\[
D=D_{24}=\{z\in\mathbb Z^{24}:\textstyle\sum z_i\in2\mathbb Z\},
\quad s=\tfrac12(1^{24}),
\quad L=D^+_{24}=D\cup(s+D).
\]

The actual positive GSO extension is

\[
V_L=\operatorname{Fer}(48)^{\mathrm{even}}\oplus S^+
   =V_D\oplus V_{s+D}.
\]

The Spin zero-mode action on this VOA kills $+\omega$. Therefore either lift descends to an action of $G/\langle t\rangle\cong C_2$ on $V_L$. The central kernel element $-1\in\operatorname{Spin}(48)$ acts as the quantum involution $\tau$: it fixes $V_D$ and negates $V_{s+D}$.

Put

\[
a=\tfrac14(1^{24}),
\qquad \alpha=a+e_1.
\]

The two resulting automorphisms are exactly

\[
q_0=\exp(2\pi i a(0)),
\qquad
q_1=\tau q_0=\exp(2\pi i\alpha(0)).
\]

Indeed, the extra $e_1$ has integral pairing with $D$ and half-integral pairing with $s+D$, producing exactly $\tau$. Also $2a=s\in L$ and $2\alpha=s+2e_1\in L$, so both automorphisms have order dividing two on the entire $V_L$. Their restrictions to $V_D$ are nontrivial, so both have exact order two. These are actual actions on the full extension, not merely automorphisms of its root Lie algebra or structure code.

For an inner automorphism $\exp(2\pi i\beta(0))$, Li's $\Delta$-operator gives twisted momenta $L-\beta$, with conformal energy $(x-\beta)^2/2$ and integer Heisenberg oscillator increments. See [Chigira–Lam–Miyamoto, Proposition 3.1, PDF p. 5](https://arxiv.org/pdf/2104.03098#page=5). In our involutive cases $2\beta\in L$, hence $L-\beta=L+\beta$ as sets; either sign computes the same spectrum.

## Type-one lift

Let $O=D+e_1$ be the odd-sum integer coset. The exact shifted-set identities are

\[
L+a=(a+D)\cup(-a+D),
\qquad
L+\alpha=(a+O)\cup(-a+O).
\tag{1}
\]

For the first identity, $s+a=3a=-a+(1^{24})$ and $(1^{24})\in D$. The second follows by adding $e_1$.

In $a+D$, every coordinate is closest to zero at $1/4$, so the unique minimum is $a$, with squared norm $24/16=3/2$. The other half gives the minimum $-a$. Thus

\[
\rho(q_0)=\frac34,
\qquad 2^2\rho(q_0)\equiv1\pmod2.
\]

More strongly, every vector of $L+a$ has conformal energy in $\frac34+\frac12\mathbb Z$, so there is no integral-weight subspace in the $q_0$-twisted module. This lift does not produce the ordinary type-zero cyclic orbifold extending the fixed algebra by a nontrivial twisted sector. Its failure is compatible with the vanishing of $\lambda$ on the original parity extension $BC_4$.

## Type-zero lift and selected sector

In $a+O$, a nearest integer correction must have odd coordinate sum. The cheapest correction changes one coordinate from $1/4$ to $-3/4$, increasing the squared norm by $1/2$. Thus the minimum squared norm is $2$, attained exactly at

\[
w_j=a-e_j,
\qquad 1\le j\le24.
\]

The other half of (1) gives the twenty-four minima $-w_j$. Consequently

\[
\rho(q_1)=1,
\qquad 2^2\rho(q_1)\equiv0\pmod2.
\]

This involution has type zero. The type-zero labeling of its twisted eigenspaces has conformal weight $ij/2\bmod1$, so its unique integral-weight twisted eigenspace is $W^{(1,0)}$. The positivity and extension statements are [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16 and the subsequent type-zero construction](https://arxiv.org/html/1507.08142#S5). Positivity holds: the twisted minimum is one and the nontrivial untwisted eigenspace has positive integral weight.

The projection includes a necessary sign. In the $\Delta(-\alpha,z)$ realization on the old lattice Fock space, let $q_{\mathrm{bare}}$ act on momentum $x\in L$ by $e^{2\pi i(\alpha,x)}$. Since $\alpha^2/2=3/2$ and $x^2/2$ is integral,

\[
e^{2\pi iL_0^{\mathrm{tw}}}
 =e^{2\pi i(- (\alpha,x)+3/2)}
 =-q_{\mathrm{bare}}.
\]

The normalized centralizer action that selects the integral-weight piece is therefore $\Phi(q_1)=-q_{\mathrm{bare}}$. The invariant twisted summand consists of old Fock momenta with $(\alpha,x)\in\mathbb Z+1/2$. This removes any ambiguity between the bare lattice action and the action used by the actual cyclic orbifold.

## Explicit even unimodular lattice

Define

\[
K=\{z\in\mathbb Z^{24}:\textstyle\sum_i z_i\equiv0\pmod4\},
\qquad c=a-e_1.
\]

The lattice $K$ is even, has index four in $\mathbb Z^{24}$, and has determinant $16$. Moreover,

\[
c^2=2,
\qquad (c,K)\subset\mathbb Z,
\qquad 4c=(1^{24})-4e_1\in K.
\]

The class of $c$ modulo $K$ has exact order four, since $c$ has quarter-integral coordinates and $2c$ has half-integral coordinates. It follows that

\[
L_G=K+\mathbb Zc
   =K\cup(c+K)\cup(2c+K)\cup(3c+K)
\tag{2}
\]

is positive definite, even and unimodular of rank $24$.

The fixed lattice for $q_1$ is

\[
L_0=\{x\in L:(\alpha,x)\in\mathbb Z\}
   =K\cup(2c+K).
\tag{3}
\]

For $x=z\in D$, fixedness means $\sum z_i\equiv0\pmod4$. For $x=s+z$, it means $\sum z_i\equiv2\pmod4$, and $2c=s-2e_1$ is a representative of that coset. Thus $V_L^{q_1}=V_{L_0}$.

In the first half $a+O$ of the twisted momentum set, a vector $a+z$ has integral energy precisely when

\[
\frac{z^2}{2}+\frac{\sum z_i}{4}+\frac34\in\mathbb Z
\iff \sum z_i\equiv3\pmod4.
\]

These momenta form $c+K$. In the other half $-a+O$, integral energy instead requires $\sum z_i\equiv1\pmod4$, yielding $-c+K=3c+K$. Hence the selected twisted $V_{L_0}$-module is exactly

\[
V_{c+L_0}=V_{c+K}\oplus V_{3c+K}.
\]

The lattice VOA $V_{L_G}$ supplies the extension products, proving

\[
\boxed{V_L^{\operatorname{orb}(\langle q_1\rangle)}\cong V_{L_G}.}
\]

The identification is as an extension of $V_{L_0}$: simple-current intertwiner spaces are one-dimensional, and two coherent nonzero extension products differ by a scalar two-cocycle on $C_2$. Its class vanishes in $H^2(C_2;\mathbb C^\times)$, so rescaling the nontrivial summand identifies the products.

There is also a direct full-fermion interpretation of (2). Bosonization identifies the complex fermion superalgebra with the odd lattice superalgebra for $\mathbb Z^{24}$. The generator $h$ acts on a momentum $z$ by $i^{\sum z_i}$. Consequently

\[
\operatorname{Fer}(48)^G=V_K.
\]

The four summands in (2) have momentum shifts $0,a,2a,3a$ modulo $\mathbb Z^{24}$; they are selected pieces of the four actual fermion twisted sectors, up to inversion of the chosen holonomy generator. Their fusion is addition modulo $K$, a cyclic group of order four. Thus the VOA above is an explicit actual bosonic extension of the full fermion fixed algebra, compatible with the $s_1$ GSO action in (3).

## Explicit physical trace

The selected centralizer action can be written without an unspecified phase. Label the sector with momenta $p=z+ja$, $z\in\mathbb Z^{24}$, by $j\in\{0,1,2,3\}$; with the stated $\Delta$ convention, it is the $h^{-j}$-twisted sector. Define

\[
\Phi_j(h)|_p=\exp(2\pi i(c,p))
             =i^{\,j+\sum z_i}.
\tag{4}
\]

The oscillator part is fixed. Since $c-a=-e_1$ pairs integrally with the original fermion lattice, this operator implements the original automorphism $h$ on its vertex operators. It has order dividing four on every sector, and its scalar on a product is the product of its scalars, because $(c,p+p')=(c,p)+(c,p')$. Thus (4) is an explicit compatible centralizer system in the lattice realization.

On the untwisted sector it is the original fermion action. On the parity-twisted sector, $j=2$, it gives $-i^{\sum z_i}$. The canonical $SU$ Spin lift instead gives $i^{\sum z_i}$ there, since $(a,s)=3$. Hence (4) restricts to exactly the second Spin lift $s_1$ on that sector. Invariants under (4) satisfy $\sum z_i\equiv-j\pmod4$ and have momenta $jc+K$.

Writing $Q=e^{2\pi i\tau}$ to distinguish the modular parameter from the two involutions, the actual character is therefore the explicit projection

\[
\begin{aligned}
\operatorname{ch}_{V_{L_G}}(\tau)
&=\frac{1}{4\eta(\tau)^{24}}
  \sum_{j,k=0}^{3}\ \sum_{z\in\mathbb Z^{24}}
  i^{\,k(j+\sum z_i)}
  Q^{\|z+ja\|^2/2}\\
&=\frac{\Theta_{L_G}(\tau)}{\eta(\tau)^{24}}.
\end{aligned}
\tag{5}
\]

The factor $1/4$ is the invariant projection in each of the four sectors. Equation (5) follows directly by the finite geometric sum in $k$ and the disjoint momentum decomposition (2). It specifies the physical target and its Spin-compatible phase; comparison with a spectral String trivialization remains a separate problem.

## Root and frame

The norm-two vectors of $K$ are exactly the $552$ difference roots $e_i-e_j$ with $i\ne j$. The half-integral coset $2c+K$ has minimum norm at least $24/4=6$. The two other cosets contribute precisely the $24$ roots $w_j$ and the $24$ roots $-w_j$ already counted. A twisted oscillator adds at least one to the positive ground energy and contributes no further weight-one state. Therefore

\[
\boxed{\dim(V_{L_G})_1=24+552+24+24=624.}
\]

For $i\ne j$,

\[
(w_i,w_i)=2,
\qquad (w_i,w_j)=1,
\qquad w_i-w_j=e_j-e_i.
\]

Thus these $600$ roots form $A_{24}$. The Gram matrix of the $24$ vectors $w_i$ is $I_{24}+J_{24}$, of determinant $25$, so their root lattice has index five in $L_G$. This identifies $L_G$ as the Niemeier lattice with root system $A_{24}$.

The resulting VOA remains framed. Partition the twenty-four coordinates into six blocks of four. On each block the rows of

\[
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}
\]

have coordinate sum divisible by four and lie in $K$. Across all blocks they give twenty-four mutually orthogonal norm-four vectors. Their rank-one lattice subalgebras supply a forty-eight-vector Ising frame in $V_{L_G}$.

The finite target is therefore concrete: the second normalized Spin lift has an actual bosonic orbifold with character beginning $q^{-1}+624+\cdots$, whereas the first normalized Spin lift has an anomalous residual involution. The difference is a choice of Spin lift on the same orthogonal parity group. No spectral trace identity follows from the construction alone.
