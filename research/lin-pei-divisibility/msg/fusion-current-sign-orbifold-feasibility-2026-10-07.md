# Actual secondary orbifold by current signs

Lacia read the entire [entry](../ENTRY.md), both existing [real-sixteen](../work/extraspecial-sixteen-unframed-orbifold.md) and [real-thirty-two](../work/extraspecial-thirty-two-unframed-orbifold.md) physical family proofs, and the complete [current integration source](clifford-current-sign-action-2026-10-07.md). The Markdown style skill is applied. This bounded companion proves a secondary orbifold directly on every already constructed extension; it does not require a general orbifold-in-stages theorem.

## Result

Let $D\in\{16,32\}$, let $n>0$ be even, and put $Dk=48n$. Let $W_c$ be any actual completed Pauli magnetic extension of central charge $24n$ with this real block dimension. Let $C\subseteq\mathbb F_2^k$ contain the all-one word $\mathbf1$, separate every pair of coordinates, and satisfy one of the following conditions: $k$ is odd, or every word of $C$ has even weight. Set

$$
B=C/\langle\mathbf1\rangle,\qquad
\delta(C)=\min_{c\in C\setminus\{0,\mathbf1\}}
\min(\operatorname{wt}(c),k-\operatorname{wt}(c)),\qquad
\lambda=\min\left(\frac{D\delta(C)}{16},\frac{3n}{4}\right).
\tag{1}
$$

There is an actual faithful action of $B$ on every $W_c$ by integrated current zero modes. Its full anomaly is zero. Every nonidentity twisted $W_c$-module has minimum at least $\lambda$. If $\lambda>1$, every coherent secondary magnetic choice gives an actual strongly rational holomorphic VOA $Y$ with

$$
Y_1=0,\qquad 3\mid\dim Y_n.
\tag{2}
$$

If $n\geq4$ and $\lambda>2$, every such $Y$ is unframed. In particular this applies to the real-thirty-two family for every $4\mid n$ with $C=\operatorname{Even}_k$. These VOAs satisfy the full target $12/\gcd(12,n)$. It also gives actual current-free unframed secondary orbifolds of both families at $n=6$, with the explicit codes below; their critical evenness remains open here.

## Actual finite action

The entire current integration calculation establishes the exact connected image on every $W_c$:

$$
G_{\rm cur}=SO(k)\quad(k\text{ odd}),\qquad
G_{\rm cur}=PSO(k)\quad(k\text{ even}).
\tag{3}
$$

This follows on each full actual Pauli-twisted seed module $M_a$, not only on the seed. In a paired multiplicity chart, the repeated Pauli lift has a traceless logarithm on each pair. A full multiplicity rotation has integral charge on every $m\in D_{24n}^+$, so scalar Spin $-1$ acts trivially on every $M_a$. When $k$ is even, rotating all pairs by $\pi$ has even total charge and also acts trivially. These kill the whole center; the adjoint current representation excludes any further kernel. Current modes commute with the actual Pauli centralizer operators, so every selected magnetic constituent is stable. Their degreewise integrated actions preserve all vertex products.

If $k$ is odd, each class of $C/\langle\mathbf1\rangle$ has a unique even representative, and these representatives form the linear even subcode of $C$. If $k$ is even, the hypothesis already gives only even representatives and the all-one word maps to the central element removed in (3). Consequently even diagonal signs give the stated faithful action of $B$ in both cases. Its action on the $ij$ current is $(-1)^{c_i+c_j}$. Complementing a mask does not change this character. Coordinate separation therefore proves

$$
((W_c)_1)^B=0.
\tag{4}
$$

## Actual secondary twisted spectrum

Fix $b\ne0$ and choose an even representative mask $c$ of weight $d$. Pair its selected multiplicity coordinates, and in each selected pair perform the same rotation of the two copies of $R_D$. The sign operation is $\exp(2\pi i h_0)$, where the seed Heisenberg parameter $h$ is $1/2$ on each of the $Dd/2$ complex fermion coordinates in the selected pairs and zero elsewhere. Here $h\in(W_c)_1$, its norm is inherited from the seed, and its zero mode is semisimple. The preceding whole-module calculation proves that this is the actual order-two current automorphism on $W_c$.

Apply [Li's construction as stated in Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1) to the actual ordinary $W_c$-module $W_c$. It gives the irreducible $b$-twisted module on the same vector space, with

$$
L_0^{(b)}=L_0-h_0+\frac{(h,h)}2.
\tag{5}
$$

There is no appeal here to an unstated version of Li's theorem for already twisted modules. Formula (5), computed on the actual ordinary extension, is enough.

For each old Pauli flux $a$, its selected constituent is a subspace of the full actual seed module $M_a$. All modes of $h$ preserve this constituent: the actual Pauli centralizers fix the multiplicity current $h$ and hence commute with its modes. Choose a Cartan chart separately for each $a$, diagonalizing its Pauli matrix within each selected pair while preserving $h$. The exact chart has charges $m-u_a$, $m\in L=D_{24n}^+$, and neutral Heisenberg oscillators. Equation (5) gives the energies

$$
\frac{\|m-u_a-h\|^2}{2}+N_{\rm osc},
\qquad N_{\rm osc}\in\mathbb Z_{\geq0}.
\tag{6}
$$

The sign of the actual joint seed lift in (6) is fixed, as follows. On a selected pair, the product of the two canonical $\operatorname{Spin}(D)$ lifts is the unique connected lift of $SO(D)\subset SU(D)$ to $\operatorname{Spin}(2D)$. Thus its logarithm is genuinely traceless, with no hidden scalar Spin correction. The multiplicity half-turn has lift $\Omega_i\Omega_j$, because the interleaving orientation sign is $(-1)^{D(D-1)/2}=1$. It commutes with the paired Pauli action, and exponentiating the sum of their commuting Cartan parameters gives exactly their product lift. The remaining blocks retain their original Pauli lifts. Therefore (6) is the full seed spectrum for the actual joint automorphism $(a,b)$ when all $m$ and oscillators are allowed.

Only the selected old constituent occurs in $W_c$, so the secondary spectrum is a **subset** of the union of these seed spectra. No claim is made that every joint ground vector survives the old projection. The exact joint minima, verified by the Clifford source, are

$$
\rho_V(a,b)=
\begin{cases}
\dfrac D{16}\min(d,k-d),&a=0,\\[2pt]
3n/4,&q(a)=1,\\
3n/2,&a\ne0,\ q(a)=0.
\end{cases}
\tag{7}
$$

For the first line, the integer and spinor lattice cosets give respectively $Dd/16$ and $D(k-d)/16$, with attainable parity. For the second, multiplying a canonical positive quarter block $g$ by its volume gives $g^{-1}$ because $g^2=\Omega$; both have the same positive scalar coefficient, and reversing $D/2$ planes preserves orientation. For the third, the two scalar Spin branches have the same established half-chart minimum. These checks concern the actual seed automorphism, including its Spin sign.

All spectra in (7) lie in $\frac12\mathbb Z$, since these are involution twists with half-integral minima for even $n$. Equations (6)–(7) consequently prove both

$$
\operatorname{Spec}L_0^{(b)}\subseteq\tfrac12\mathbb Z,
\qquad
\rho_{W_c}(b)\geq\min_a\rho_V(a,b)\geq\lambda.
\tag{8}
$$

These are properties of the actual connected action on the prescribed $W_c$. They do not transfer a seed minimum to a different VOA without computing its conformal operator.

## Anomaly and extension

The actual cyclic type of $b$ is $4\rho_{W_c}(b)\bmod2$, hence zero by (8). The complete elementary-binary detector used in both physical Pauli proofs applies in every rank $s$:

$$
H^4(BB;\mathbb Z)\cong
C_2^{s+\binom s2+\binom s3},
\qquad s=\dim B.
\tag{9}
$$

The integral single-, pair-, and triple-support Bockstein classes have cyclic restrictions given by the corresponding squarefree monomials. Values on vectors of weights one, two, and three successively detect every coefficient. Since every cyclic type vanishes, the full actual $B$ anomaly vanishes.

For $T=(W_c)^B$, solvable fixed-point regularity gives strong rationality. The actual orbifold decomposition identifies its simple modules with the untwisted double $B\oplus B^*$. Every nonvacuum electric module has minimum at least one. Every other simple is a constituent of an actual nonidentity twist and has positive minimum by (8). Thus the positivity and isotropic-graph hypotheses of [van Ekeren–Möller–Scheithauer, Theorems 4.1–4.2](https://arxiv.org/html/1507.08142#S4) hold exactly as in the existing Pauli construction. Every coherent secondary magnetic graph therefore gives an actual strongly rational holomorphic extension $Y$.

If $\lambda>1$, equations (4) and (8) imply $Y_1=T_1=0$. If $\lambda>2$, they also imply

$$
Y_2=T_2\subseteq(W_c)_2
\tag{10}
$$

with all products inherited through the common subVOA $T$. Every member of a hypothetical full frame of $Y$ would lie in $T$, so the identical frame would lie in $W_c$. The established unframedness of every old $W_c$ for $n\geq4$ excludes this.

Finally the [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md) applies directly to this actual secondary orbifold. Since $B$ is a two-group, it transfers the old critical divisor three to $Y$ in every coherent normalization. This proves (2), and gives the full target when $4\mid n$. No assertion about the missing two-primary factor follows from this transfer.

## Explicit code

For $D=32$ and $4\mid n$, the even code of length $k=3n/2\geq6$ has $\delta=2$, separates all coordinates, and gives $\lambda=\min(4,3n/4)>2$. It therefore proves the uniform secondary family stated above, for every old and every new coherent choice.

At $n=6$, use the root-visible length-nine affine evaluation code $C_9$ defined in the [joint construction](../work/pauli-sign-code-current-free.md#first-two-primary-test). It has dimension five, contains $\mathbf1$, has weights $0,3,4,5,6,9$, and separates all coordinates. For $D=32$, its length is $k=9$; every quotient class has an even representative. Thus $\dim B=4$, $\delta=3$, and $\lambda=9/2$.

For $D=16$ at the same $n$, put

$$
C_{18}=\{(x,y)\in C_9\oplus C_9:
\operatorname{wt}(x)+\operatorname{wt}(y)\equiv0\pmod2\}.
\tag{11}
$$

It has dimension nine, contains $\mathbf1_{18}$, and has minimum four: a single even nonzero block has minimum four, whereas two odd nonzero blocks have total weight at least six. Its dual is $(C_9^\perp\oplus C_9^\perp)+\langle\mathbf1_{18}\rangle$. The nonzero words of $C_9^\perp$ have weights four or six. Indeed the all-one codeword makes them even, coordinate separation excludes weight two, and weight eight is impossible: the sum of the nine evaluation points is $(1,1,1,1)$, which is not itself an evaluation point. Thus the old dual part has minimum four and maximum twelve; its complements have minimum six. In particular the dual of $C_{18}$ has no weight-two word, proving coordinate separation. We obtain $\dim B=8$, $\delta=4$, and $\lambda=4$.

Both charge-144 examples are therefore actual secondary current-free unframed orbifolds of every prescribed old extension. Their critical parity is a separate open arithmetic gate. This bounded note introduces no higher Pauli block dimension and performs no String or sigma calculation.

## Review

The author read the complete saved note. The [independent whole-file review](fusion-current-sign-orbifold-whole-review-2026-10-07.md) passes all eleven displays, the actual paired lift and Li spectrum comparison, the complete anomaly and extension hypotheses, both code examples, and the stated arithmetic boundary. The author read that saved report in full. The coordinating supervisor also read the complete source and passed the same conclusions without correction. This bounded companion is frozen after these completed reviews.
