# An explicit Clifford phase for framed codes

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown style skill were read. This note constructs the actual pointed fusion group of a triply even code directly from binary data and the Ising associator. It supplies an explicit reference sign for every holomorphic framed code, including overlapping-support compatibility. Every actual absolute sign extends to a Boolean polynomial of total degree at most four. The [actual $E_8$ obstruction](framed-sign.md#obstruction-to-a-low-degree-absolute-phase) shows that this bound is sharp.

The construction does not establish the remaining framed divisibility theorem. It removes the unspecified reference phase from its finite character sum. In particular, it excludes the [partial model with character $j+15$](code-partial-sign-barrier.md) without assuming that partial sign relations suffice for realization.

## Binary model

Let $D\subset\mathbb F_2^r$ be triply even, contain the all-one word $\mathbf1$, and have dimension $s$. Assume $r\equiv0\pmod {16}$, and put $C=D^\perp$. Coordinate products are written by juxtaposition. Fix an ordering of the coordinates and define

\[
E(a,b)=\sum_{i>j}a_i b_j\pmod2.
\tag{1}
\]

For $\beta,u,v\in D$, triply evenness gives

\[
|\beta u|\equiv0\pmod4,
\qquad |\beta uv|\equiv0\pmod2.
\tag{2}
\]

Thus $E(\beta u,\beta v)$ is alternating and symmetric as a bilinear form in $u,v$. For each $\beta\in D$, let $T_\beta$ be the set of functions $t:D\to\mathbb F_2$ satisfying $t(0)=0$ and

\[
t(u+v)+t(u)+t(v)=E(\beta u,\beta v).
\tag{3}
\]

This is a nonempty affine space over $D^*$. Define

\[
f_{\beta,\delta}(u)
=E(\beta u,\delta u)+\frac{|\beta\delta u|}{2}\pmod2.
\tag{4}
\]

The fractions in (4) and below are integers before reduction modulo two.

**Theorem.** The irreducible $V_C$-modules are parametrized by

\[
\mathcal A_D=\{(\beta,t):\beta\in D,\ t\in T_\beta\}.
\]

They are simple currents. Their actual fusion, twice their conformal weight modulo two, and their monodromy exponent are respectively

\[
\boxed{(\beta,t)+(\delta,z)
=(\beta+\delta,t+z+f_{\beta,\delta}),}
\tag{5}
\]

\[
\boxed{q_2(\beta,t)=\frac{|\beta|}{8}+t(\mathbf1+\beta),}
\tag{6}
\]

\[
\boxed{b_2((\beta,t),(\delta,z))
=\frac{|\beta\delta|}{4}+t(\delta)+z(\beta).}
\tag{7}
\]

Here $q_2=2h\pmod2$, the ribbon twist is $(-1)^{q_2}$, and double braiding is $(-1)^{b_2}$. The group in (5) is an elementary abelian group of order $2^{2s}$, and $b_2$ is nondegenerate.

If an integral fusion section assigns $(\beta,t_\beta)$ to every support, its actual character sign on a disjoint pair is

\[
\boxed{\epsilon(\beta,u)=(-1)^{t_\beta(u)}\qquad(\beta u=0).}
\tag{8}
\]

Equations (3), (5), and (6) are global constraints on module labels. In particular, (5) retains the overlap term $|\beta\delta u|/2$, which is absent from the earlier partial disjoint-pair relations.

## Actual module label

Write $\psi=L(1/2,1/2)$ and $\sigma=L(1/2,1/16)$. The Ising tensor category has a gauge with

\[
F^{\sigma\psi\sigma}_\psi=F^{\psi\sigma\psi}_\sigma=-1,
\quad R^{\sigma\psi}_\sigma=R^{\psi\sigma}_\sigma=-i,
\quad R^{\psi\psi}_1=-1,
\]

\[
R^{\sigma\sigma}_1=e^{-\pi i/8},
\qquad R^{\sigma\sigma}_\psi=e^{3\pi i/8}.
\tag{9}
\]

All scalar $F^{\psi\psi x}$ are one. These values, including their gauge, are listed in [Bonderson–Shtengel–Slingerland, Section 3.6.3](https://arxiv.org/html/0707.4206#S3.SS6.SSS3). They have the twists $e^{2\pi i h}$ of the three Ising VOA modules.

The algebra object for $V_C$ is $A_C=\bigoplus_{c\in C}\psi^c$, with multiplication coefficient $(-1)^{E(c,d)}$. It is associative because $E$ is bilinear and commutative because

\[
E(c,d)+E(d,c)=\langle c,d\rangle
\]

for even $c,d$, exactly compensating the braiding of $\psi^c,\psi^d$. This is a permissible normalization of the actual code-VOA multiplication: the ratio of any two associative commutative multiplication choices is a symmetric complex-valued two-cocycle on $C$, hence a coboundary, removable by rescaling the summands. The equivalence between local algebra modules and actual VOA modules preserves tensor products and braiding by [Creutzig–Kanade–McRae, Theorem 1.3, proved as Theorem 3.65](https://arxiv.org/pdf/1705.05017). Thus the following relative tensor calculation computes actual fusion, rather than a proposed abstract model.

For a support $\beta\in D$, choose an Ising constituent

\[
X_{\beta,\gamma}=\sigma^\beta\psi^\gamma,
\qquad \gamma\beta=0.
\]

Its stabilizer under $C$ is $C_\beta=C\cap\mathbb F_2^\beta$. The multiplicity space is an irreducible representation of the twisted group algebra with basis $e^c$, $c\in C_\beta$, and multiplication $e^ce^d=(-1)^{E(c,d)}e^{c+d}$. This is the central-extension module construction in [Lam–Yamauchi, Sections 4.1–4.2](https://arxiv.org/html/math/0605176v3#S4.SS1).

The radical of the commutator form on $C_\beta$ is

\[
R_\beta=\beta D.
\tag{10}
\]

Indeed, the orthogonal complement of $C_\beta$ inside its coordinate support is the restricted code $\beta D$. Equation (2) puts $\beta D\subseteq C_\beta$. Write its central action as

\[
e^a\big|_{X_{\beta,\gamma}}
=(-1)^{\kappa_X(a)}\operatorname{id},
\qquad a\in R_\beta.
\]

All these scalars are signs because $|a|\equiv0\pmod4$, and

\[
\kappa_X(a+b)+\kappa_X(a)+\kappa_X(b)=E(a,b).
\tag{11}
\]

Set

\[
t(u)=\kappa_X(\beta u)+\langle\gamma,u\rangle.
\tag{12}
\]

This definition is independent of the selected constituent. To see this, move $X$ by $c\in C$. The new outside label is $\gamma+c(\mathbf1+\beta)$. Associativity of the $A_C$-action and the cocycle commutator show that the central exponent changes by $\langle c,a\rangle$. For $a=\beta u$, the outside term changes by

\[
\langle c(\mathbf1+\beta),u\rangle
=\langle c,\beta u\rangle,
\]

since $u\in D=C^\perp$. The two changes cancel. Equation (11) gives (3).

Conversely, (12) determines the module. Put $H_\beta=\{u\in D:\beta u=0\}$. The restriction $t|_{H_\beta}$ is linear and determines the outside-label orbit. Choose an outside $\gamma$ representing that functional. Then $t(u)+\langle\gamma,u\rangle$ factors through $u\mapsto\beta u$ and gives the central character (11). An irreducible twisted-group representation is uniquely determined by this central character. This also proves that every $t\in T_\beta$ occurs. Locality requires exactly $\beta\in C^\perp$.

For completeness, these modules have quantum dimension one without assuming a holomorphic extension in advance. If $w=|\beta|$ and $a=\dim(\beta D)$, then $\dim C_\beta=w-a$. The orbit has $2^{\dim C-\dim C_\beta}$ constituents, each with multiplicity $2^{(\dim C_\beta-a)/2}$ and Ising quantum dimension $2^{w/2}$. Dividing their total dimension by $\dim A_C=2^{\dim C}$ gives one. There are $2^s$ choices of $t$ for each of $2^s$ supports.

The constituent weight is $w/16+|\gamma|/2\pmod\mathbb Z$. Evaluating (12) on $\mathbf1+\beta$ proves (6). Evaluating on $u\in H_\beta$ removes the central term and gives the outside-coset Fourier sign, proving (8).

## Overlap monodromy

Let $M,N$ have labels $(\beta,t),(\delta,z)$. Choose constituents $X=\sigma^\beta\psi^\gamma$ and $Y=\sigma^\delta\psi^\eta$. Put $a=\beta\delta\in C$, and select any underlying Ising fusion channel $X\otimes Y\to Z$ having nonzero image in $M\otimes_{A_C}N$. On the coordinates of $a$, write the output as $\psi^{k_i}$.

Apply the balancing relation for the relative tensor product to the summand $\psi^a\subset A_C$. Its right action on $M$ is the left action composed with the braiding $c_{M,\psi^a}$. The latter contributes $(-i)^{|a|}=1$, by (2). The associator moving this action from $M$ to $N$ contributes

\[
\prod_{i\in a}F^{\sigma\psi\sigma}_{\psi^{k_i}}
=(-1)^{\sum_{i\in a}k_i}.
\]

Consequently

\[
\sum_{i\in a}k_i
=\kappa_X(a)+\kappa_Y(a)\pmod2.
\tag{13}
\]

This is a single-action balancing equation; it multiplies no two code-algebra elements, so there is no additional cocycle coefficient. Double braiding in the selected channel, using (9), is

\[
(-1)^{|a|/4+\sum_{i\in a}k_i
+\langle\gamma,\delta\rangle+\langle\eta,\beta\rangle}.
\]

Substituting (12)–(13) proves (7). Since the actual modules are simple currents, their monodromy is scalar; a nonzero quotient channel computes it. This derives an overlapping-sector constraint from actual fusion and fixes its normalization independently of any reference VOA.

## Fusion law

The product support is $\beta+\delta$. Write its row as $v\in T_{\beta+\delta}$. Pair its monodromy with any module $(u,w)$. Monodromy is multiplicative on simple currents, so (7) gives

\[
\frac{|(\beta+\delta)u|}{4}+v(u)+w(\beta+\delta)
=\frac{|\beta u|}{4}+t(u)+w(\beta)
+\frac{|\delta u|}{4}+z(u)+w(\delta).
\]

Using (3) for $w$, and

\[
\frac{|(\beta+\delta)u|}{4}
=\frac{|\beta u|}{4}+\frac{|\delta u|}{4}
+\frac{|\beta\delta u|}{2}\pmod2,
\]

one obtains (5) for every $u\in D$. The module parametrization makes this an equality of actual module labels.

The formulas also admit a direct binary check. The function $f_{\beta,\delta}$ has precisely the polarization needed in (5); it is symmetric in $\beta,\delta$, satisfies $f_{\beta,\beta}=0$, and obeys the two-cocycle identity. For the last assertion, the $E$-terms cancel by bilinearity, and the two remaining fourth-intersection parities coincide. Thus (5) is elementary abelian. Pairing with $(0,\lambda)$, $\lambda\in D^*$, first detects $\beta$; with $\beta=0$, pairing with arbitrary supports detects $t$. Hence (7) is nondegenerate.

## Explicit singular section

Choose a basis $d_1=\mathbf1,d_2,\ldots,d_s$ of $D$. For $u=\sum_j y_jd_j$, set

\[
h_i(u)=\sum_{j<k}y_jy_k E(d_i d_j,d_i d_k)
+\sum_j a_{ij}y_j,
\tag{14}
\]

where

\[
a_{ij}=\begin{cases}
0,&j>i,\\
|d_i|/8\pmod2,&j=i,\\
|d_i d_j|/4\pmod2,&j<i.
\end{cases}
\tag{15}
\]

Equation (14) has the required polarization (3). Since $r\equiv0\pmod{16}$, one has $a_{11}=0$, and (2) gives $a_{i1}=0$ for $i>1$. Hence $h_i(\mathbf1)=0$, and (6) makes every $(d_i,h_i)$ singular. For $i<j$,

\[
h_i(d_j)+h_j(d_i)=\frac{|d_i d_j|}{4},
\]

so (7) makes these generators pairwise orthogonal. Their support images are a basis. They therefore generate a maximal singular subspace $L\subset\mathcal A_D$ that maps bijectively onto $D$.

The simple-current extension for $L$ is an actual strongly rational holomorphic framed VOA. The positivity and extension hypotheses are the same ones checked in [the complete relative family](framed-sign.md#complete-relative-family): every nonvacuum module has positive lowest weight, and the code VOA is strongly rational. In particular, this step uses the actual module and fusion identification above. Together with the explicit quantum-dimension calculation, it proves the required realization for every abstract code satisfying the stated hypotheses; no prior holomorphic extension or reference character was assumed.

Writing $\beta=\sum_i x_i d_i$, repeated fusion gives the following closed formula for its reference row:

\[
\boxed{
\begin{aligned}
t_\beta(u)={}&\sum_i x_i h_i(u)
+\sum_{i<j}x_ix_j f_{d_i,d_j}(u)\\
&+\sum_{i<j<k}x_ix_jx_k |d_i d_j d_k u|\pmod2.
\end{aligned}}
\tag{16}
\]

Indeed,

\[
f_{a+b,c}(u)=f_{a,c}(u)+f_{b,c}(u)+|abcu|\pmod2,
\]

and the fourth-intersection term is linear in each binary argument. This proves (16) by induction on the ordered basis product.

Each $h_i(u)$ is quadratic. Each $f_{d_i,d_j}(u)$ is quadratic: the half-weight term has polar form $|d_i d_j uv|\pmod2$. The last term in (16) is linear in $u$. Therefore the Boolean polynomial in the combined coordinates $(x_1,\ldots,x_s,y_1,\ldots,y_s)$ has total degree at most four.

For any other actual holomorphic extension, subtract its rows from this section. Row polarization and the fusion correction cancel, so the difference $B(\beta,u)$ is bilinear. Singularity forces $B(\beta,\mathbf1+\beta)=0$; polarizing forces symmetry. Conversely every such $B$ gives an actual maximal singular graph. Consequently every actual absolute sign has the form

\[
\epsilon_B(\beta,u)
=(-1)^{t_\beta(u)+B(\beta,u)}\qquad(\beta u=0),
\tag{17}
\]

with $t_\beta$ explicitly given by (14)–(16). This recovers exactly the relative family $Q_D$, while supplying its previously unspecified absolute reference.

It also gives a necessary and sufficient finite realization test for any prescribed disjoint-pair signs $(-1)^{e(\beta,u)}$. Solve the binary linear system

\[
B(\beta,u)=e(\beta,u)+t_\beta(u)
\qquad(\beta u=0)
\]

in symmetric bilinear $B$ satisfying $B(v,\mathbf1+v)=0$. A solution produces an actual extension with exactly those signs; absence of a solution excludes every choice inside the individual module-character fibers. Equivalently, every linear dependency among the left-hand-side coefficient rows must annihilate the prescribed right-hand side. Thus the reference formula makes global fusion compatibility of complete branching characters an explicit problem in binary linear algebra.

## Exact check

The companion [checker](framed_clifford_phase_check.py) uses only integer and binary arithmetic. For $D=\operatorname{RM}(1,4)$, it exhaustively checks the row polarization, the section fusion identity, the monodromy and grading identities, and the degree of the complete two-variable Boolean function. The degree is exactly four.

For the doubled Golay code of [the partial-sign barrier](code-partial-sign-barrier.md), it uses the generator convention already saved there, puts $\mathbf1$ first, and appends the first linearly independent original generator rows. The explicit section has exactly $48$ outside-vacuum octad sectors; the other $711$ octad sectors have a nontrivial outside character. This gives weight-one dimension $48$, without imposing a divisibility condition during the construction.

More precisely, with $X=x^8,Y=y^8,Z=z^8$, its signed polynomial is

\[
\begin{aligned}
F_{\rm ref}(X,Y,Z)={}&X^6+Y^6+Z^6
+759\sum_{\rm sym}X^4Y^2+18X^2Y^2Z^2\\
&+6672(X^3Y^3+X^3Z^3-Y^3Z^3).
\end{aligned}
\tag{18}
\]

The coefficient $18$ replaces $22770$ in the incompatible model. Since $XYZ=16$ and the Fourier normalization is $2^{13}$, their character difference is

\[
\frac{(18-22770)16^2}{8192}=-711.
\]

Thus the actual reference character is $j-696$, consistent with its $48$-dimensional weight-one space. The checker verifies all $47343$ disjoint pairs and their complete signed weight polynomial, not a sample.

These finite checks distinguish the new absolute construction from the incompatible partial model. The general actual-fusion theorem rests on the module classification and the balanced monodromy proof, rather than on those examples.

## Direct fusion obstruction

The explicit reference also gives an independent binary obstruction to the partial Golay model. For the chosen basis, write a relative twist by its independent entries $B_{11}$ and $B_{ij}$, $i<j$, with $B_{ii}=B_{1i}$ for $i>1$. For coordinate vectors $x,y$, the coefficient of $B_{11}$ in $B(x,y)$ is $x_1y_1$; the coefficient of $B_{1j}$ is

\[
x_1y_j+x_jy_1+x_jy_j;
\]

the coefficient of $B_{ij}$ for $1<i<j$ is $x_iy_j+x_jy_i$.

The partial model makes every disjoint pair of weight-sixteen supports positive. By (17), realizing it would therefore require $B(\beta,u)=t_\beta(u)$ for every such pair. The full system has $11385$ unordered equations, coefficient rank $44$, and augmented rank $45$.

The following seven equations already contradict one another. Masks record basis coefficients with the $d_1$ coefficient in the least significant bit, using precisely the deterministic basis convention in the preceding section and the checker.

| $\beta$ mask | $u$ mask | $t_\beta(u)$ |
| --- | --- | --- |
| `0x2` | `0x600` | $0$ |
| `0x4` | `0x420` | $0$ |
| `0x6` | `0x48b` | $0$ |
| `0x8` | `0x3a0` | $0$ |
| `0xa` | `0x300` | $0$ |
| `0xc` | `0x126` | $1$ |
| `0xe` | `0x180` | $0$ |

Each pair consists of disjoint weight-sixteen words. Put $a=d_2,b=d_3,c=d_4$. By bilinearity, adding the seven left-hand sides gives

\[
B(a,\mathbf1+a+c)+B(b,\mathbf1+b+c)+B(c,a+b)=0,
\]

where the equality uses symmetry and $B(v,\mathbf1+v)=0$. Their reference phases instead sum to one. Thus no allowed relative twist can realize the partial signs. The checker replays this XOR directly, separately from its rank calculation. This conclusion uses actual fusion through (17), and neither the charge-twenty-four divisibility theorem nor classification of weight-one Lie algebras.

## Review status

The Clifford derivation and the $E_8$ calculation were independently reconstructed during development. A separate full proof reviewer passed the actual module classification, constituent transport, overlap balancing, fusion derivation, abstract-code scope, singular section, and quartic bound; that reviewer also ran the checker and independently found the seven-equation obstruction. The supervising reader independently passed the complete proof and source bridge, and obtained the same $48$ Golay ground sectors from a separate Type-II $\mathbb Z_4$ lift construction. The independent reviewer passed a final complete read of both saved files and reran all three checks, including the seven individual certificate values and its bilinear regrouping. Final review status: **PASS**. The remaining divisibility question is to control the finite character sum with the explicit quartic phase (16) and the realized bilinear family (17).
