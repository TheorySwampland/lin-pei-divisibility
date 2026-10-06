# Eight-dimensional extraspecial Spin and cyclic-type gate

Reviewer: pfaffian_bridge. Date: 2026-10-06. **Result: PASS.** This independently verifies the actual normalized Spin/GSO action and the proposed cyclic-type function. It does not compute the integral String class, the full quotient anomaly, an extension, or a trace comparison.

Write

\[
R=(\mathbb R^2)^{\otimes3},\qquad
G=\langle X_i,Z_i,t=-I\rangle,\qquad
A=G/\langle t\rangle.
\]

Fix $n\ge1$, put $M=24n$, and use the orthogonal representation $R^{\oplus6n}$ of real dimension $2M=48n$. The bosonic lattice VOA is

\[
V=V_{D_M^+}
=V_{D_M}\oplus V_{\sigma+D_M},
\qquad
\sigma=(1/2)^M.
\]

## Actual group and spectrum

Every group element has a unique expression

\[
t^\epsilon X^xZ^z,\qquad
\epsilon\in\mathbb F_2,\quad x,z\in\mathbb F_2^3.
\]

On the tensor basis indexed by $u\in\mathbb F_2^3$, the operator $X^x$ translates $u$ by $x$, and $Z^z$ multiplies it by $(-1)^{z\cdot u}$. These matrices are distinct, proving the order $128$ and faithfulness. The relations give

\[
(t^\epsilon X^xZ^z)^2=t^{x\cdot z},
\qquad
[X^xZ^z,X^{x'}Z^{z'}]
=t^{x\cdot z'+x'\cdot z}.
\]

The alternating commutator form is nondegenerate. Hence

\[
Z(G)=[G,G]=\langle t\rangle,\qquad
A\cong\mathbb F_2^6,
\qquad
q(x,z)=x\cdot z.
\tag{1}
\]

Each $X_i$ is the product of four transpositions of the tensor basis; each $Z_i$ has four negative entries. Thus all generators have determinant one, and $R$ is an actual representation into $SO(8)$.

For a noncentral element, the trace on $R$ is zero: if $x\ne0$, its permutation has no fixed point; if $x=0,z\ne0$, the diagonal signs sum to zero. Therefore:

* If $q(v)=0$ and $v\ne0$, either representative has real spectrum $+1$ with multiplicity four and $-1$ with multiplicity four.
* If $q(v)=1$, either representative squares to $-I$, and its complex spectrum is $+i$ with multiplicity four and $-i$ with multiplicity four.

## Canonical lift and positive parity

Pair the $6n$ real copies as $3n$ copies of the complexification $R_{\mathbb C}$. Since $\det R=1$, this gives an actual homomorphism

\[
G\longrightarrow SU(8\cdot3n)=SU(M)
\longrightarrow\operatorname{Spin}(2M).
\]

Call this Spin lift $s_0$. The second map is the canonical lift of special-unitary realification. The identification with the stated repeated real representation preserves its orientation: for each real eight-dimensional pair, changing the two-block real basis to the complex-interleaved basis has sign

\[
(-1)^{8\cdot7/2}=+1.
\]

This is valid for every $n$.

The parity image has the positive sign. On $\mathbb C^M$, $t$ is $-I_M$. A path to it inside the special-unitary torus has angle parameters

\[
c_t=((1/2)^{M/2},(-1/2)^{M/2}).
\]

Use Clifford convention $e_i^2=-1$, write $B_j=e_{2j-1}e_{2j}$, and let $\omega=B_1\cdots B_M$. The Spin endpoint of this path is

\[
\prod_{j\le M/2}B_j\prod_{j>M/2}(-B_j)
=(-1)^{M/2}\omega
=\omega,
\]

because $M/2=12n$ is even. Since $M=24n$ is divisible by eight, this raw global volume acts by $+1$ on the even exterior half-spin module selected by $D_M^+$. Thus

\[
\boxed{s_0(t)=\omega.}
\tag{2}
\]

## All normalized lifts and the actual quotient action

Every other Spin lift of the fixed orthogonal representation is

\[
s_\ell(g)=(-1)^{\ell(\bar g)}s_0(g),
\qquad \ell\in A^*.
\tag{3}
\]

Indeed, two lifts differ by a character of the central Spin kernel, and (1) identifies all such characters with $\operatorname{Hom}(A,C_2)$. There are exactly $2^6=64$ choices. Every character kills $t=[G,G]$, so all sixty-four retain (2).

The integrated current action on the full lattice VOA has kernel $\{1,\omega\}$ and sends the scalar Spin element $-1$ to

\[
\tau=\exp(2\pi i e_j(0)),
\]

which is $+1$ on $V_{D_M}$ and $-1$ on $V_{\sigma+D_M}$. The coordinate $j$ does not matter, since $e_j-e_k\in D_M$. This is the actual action obtained by integrating current zero modes, as proved in the [semispin gate](fermion-semispin-fixed-action-gate-2026-10-06.md); it preserves all vertex products, including the spinor extension.

Consequently (3) gives actual homomorphisms

\[
g_\ell:A\longrightarrow\operatorname{Aut}(V),
\qquad
g_\ell(v)=\tau^{\ell(v)}g_0(v).
\tag{4}
\]

They are faithful. If $s_\ell(g)$ acts trivially on $V$, then it belongs to $\{1,\omega\}$, whose orthogonal images are $I$ and $-I$. Faithfulness of $R$ says that only $g=1,t$ have these images. Thus precisely $\langle t\rangle$ is killed. The actual quotient is $C_2^6$, and every nonidentity quotient element is an involution. This follows on the full VOA from the group homomorphism, rather than from an abstract permutation of module labels.

## Order-four representative: canonical sign

Suppose $q(v)=1$. On the paired complex representation $R_{\mathbb C}^{\oplus3n}$, a representative has $+i$ and $-i$ each with multiplicity $12n=M/2$. Diagonalize it by an $SU(M)$ conjugacy. Its canonical Spin action has torus parameter

\[
a=((1/4)^{M/2},(-1/4)^{M/2}).
\tag{5}
\]

This is an exact sign computation: the entries sum to zero, so the path $\operatorname{diag}(e^{2\pi i u a_j})$, $0\le u\le1$, lies in $SU(M)$ and lifts to the specified canonical element.

Reverse the signs of the $M/2=12n$ negative coordinates. This is an even signed Weyl transformation of $D_M$, hence has a Spin representative preserving the selected positive half-spin extension. It conjugates (5) to

\[
a_+=(1/4)^M.
\tag{6}
\]

Conjugation sends the exact toral exponential to the exponential with parameter (6); it introduces no scalar Spin factor. As another check, the sum of the entries in (6) is $M/4=6n$, which is even, so making its path traceless also changes its Spin endpoint by $+1$. The canonical restriction is therefore precisely the previously specified quartic $s_0$ branch.

The other Spin choice in (3) multiplies this actual automorphism by $\tau$, and consequently has parameter $a_++e_1$.

## Order-four representative: actual twisted minimum

[Li's inner-automorphism realization, recalled in Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1), gives physical momenta $D_M^+-c$ for parameter $c$, with conformal energies

\[
N+\frac12\lVert x-c\rVert^2,\qquad x\in D_M^+,\quad N\in\mathbb Z_{\ge0}.
\tag{7}
\]

For $c=a_+$, each coordinate in either the integral or half-integral lattice coset has distance at least $1/4$. Both bounds are attained: use $x=0$ in $D_M$ and $x=\sigma$ in $\sigma+D_M$. Hence

\[
\rho_0=\frac{M}{32}=\frac{3n}{4}.
\tag{8}
\]

For $c=a_++e_1$, the closest point in the full integer lattice is $e_1$, excluded from $D_M$ by its odd coordinate sum. Restoring even parity costs at least $1/2$ in squared distance, attained by $2e_1$ or $e_1+e_j$, $j\ne1$.

The closest point in the full half-integral lattice is $\sigma+e_1$, also excluded because its difference from $\sigma$ has odd sum. Again the least parity correction costs $1/2$ in squared distance: subtract one from its first coordinate or from any other coordinate. All these corrected points lie in $\sigma+D_M$ and attain that cost. Neither lattice coset can give a smaller energy. Therefore

\[
\rho_1=\frac{M}{32}+\frac14=\frac{3n+1}{4}.
\tag{9}
\]

For the actual order-two quotient automorphism, cyclic type is $4\rho\bmod2$. Equations (8)–(9) give respectively $n$ and $n+1$ modulo two.

## Involutive representative: canonical sign and minimum

Suppose $q(v)=0$ and $v\ne0$. In $R_{\mathbb C}^{\oplus3n}$, its positive and negative complex eigenspaces both have dimension $12n$. Write $m=12n=M/2$. In a special-unitary diagonalizing chart its proposed parameter is

\[
b=(0^m,(1/2)^m).
\]

The canonical sign is again determined by an actual $SU(M)$ path. Since $\sum b_j=m/2=6n$, the vector

\[
b'=b-6n e_1
\]

is traceless, with $e_1$ in the zero block. It has the same matrix endpoint. Its Spin endpoint differs from that of $b$ by $(-1)^{6n}=+1$. Thus the canonical involution is exactly $\exp(2\pi i b(0))$, and the quantum alternative has parameter $b+e_1$.

Every vector in either shifted lattice $D_M^+-b$ or $D_M^+-(b+e_1)$ has $m$ half-integral coordinates and $m$ integral coordinates. Its squared norm is at least $m/4$. For $b$, equality holds with old label $x=0$. For $b+e_1$, equality holds with

\[
x=e_1+e_{m+1}\in D_M.
\]

The latter corrects the required parity while keeping every half-integral coordinate at absolute value $1/2$ and every integral coordinate zero. This proves the actual minimum for both quantum choices:

\[
\boxed{\rho=\frac{m}{8}=\frac{3n}{2},
\qquad
4\rho=6n\equiv0\pmod2.}
\tag{10}
\]

The half-integral seed coset cannot lower this bound, since it only exchanges the integral and half-integral coordinate blocks.

## Cyclic-type conclusion

Combining (3), (8)–(10), the cyclic-type function of the actual faithful quotient action is

\[
\boxed{\operatorname{type}_{\ell}(v)
=(n+\ell(v))q(v)\in\mathbb F_2.}
\tag{11}
\]

This includes the identity with value zero. The sign in (11) is derived from canonical special-unitary paths and the chosen positive GSO action. It is not inferred solely from the orthogonal eigenvalues.

The requested actual Spin/parity/GSO and cyclic gate is complete. No conclusion about the full quotient anomaly or the integral String obstruction is made here.

## Whole-file review

Independently read the complete saved [clifford-extraspecial-eight-actual-action-gate-2026-10-06.md](clifford-extraspecial-eight-actual-action-gate-2026-10-06.md). **Verdict: PASS; no correction required.**

Its actual group, orientation, canonical parity, all sixty-four characters, and faithful full-VOA quotient actions agree with the independent derivation above. The quarter-angle path is traceless and the $12n$ Weyl sign reversals are even; the half-angle traceless correction makes $6n$ full turns and therefore changes no Spin sign. These calculations establish the claimed canonical branches.

The exact shifted-lattice identities in its equation (13) are correct because the all-one vector belongs to $D_M$. They give the stated canonical and quantum-shifted minima, including the parity obstruction in the alternate quarter branch. The half-angle minimum is attained for either sign and is bounded below in both seed lattice cosets, as independently checked above.

The final cyclic selection argument also passes. At even $n$, anisotropic vectors span $A$: the vectors $a_j=e_j+f_j$ and $e_i+a_j,f_i+a_j$ with $i\ne j$ force a character vanishing on anisotropic vectors to vanish on every basis vector. At odd $n$, the three anisotropic vectors $e_1+f_1$, $e_1+e_2+f_2$, and their sum prevent a linear character from taking value one on every anisotropic vector. Thus exactly the canonical character at even $n$ has all cyclic types zero. The note correctly leaves the passage from cyclic restrictions to the full quotient anomaly to the separately assigned gate.
