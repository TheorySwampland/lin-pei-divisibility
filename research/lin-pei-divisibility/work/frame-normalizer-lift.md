# The Spin normalizer lift of a frame symmetry

Status: author full saved-file readback and root's sole independent complete proof and source review **PASS**; the note is frozen. This note proves an oriented finite-group lift of the action on the code algebra, an actual-action-compatible Spin lift, and a common-base reduction to an actual finite $2$-group orbifold of $V_{D_{24n}^+}$. It does not assert a String structure or a sigma comparison for the resulting twisted traces.

The subsequent [Semispin vanishing theorem](semispin-omitted-holonomy.md) proves that every quotient holonomy pair with noncommuting Spin lifts has zero actual twisted trace. The global anomaly and surviving-phase comparison remain separate.

## Statement

Let $V$ be a strongly rational holomorphic framed VOA of central charge $24n$, with ordered frame

\[
T=L(1/2,0)^{\otimes r},\qquad r=48n,
\]

structure codes $C=D^\perp$, and decomposition $V=\bigoplus_{\beta\in D}V^\beta$. Let $K\leq\operatorname{Aut}(V)$ be a finite group preserving the frame as a set. After identifying $V^0$ with the standard code VOA $V_C$, there is a canonical fiber-product extension

\[
1\longrightarrow D\longrightarrow E\longrightarrow K\longrightarrow1
\tag{1}
\]

and a real representation

\[
\rho_E:E\longrightarrow\operatorname{SO}(r).
\tag{2}
\]

Its restriction to $D$ is the coordinate-sign representation. Every element of $E$ acts on the free-fermion algebra by the signed permutation $\rho_E(e)$, and its restriction to $V_C$ is the action of the corresponding element of $K$. If $K$ is a $2$-group, so is $E$.

The representation need not be faithful. More precisely,

\[
\ker\rho_E\cong\ker\bigl(K\longrightarrow\operatorname{Aut}(V_C)\bigr).
\tag{3}
\]

Thus the construction retains automorphisms that act trivially on $V_C$ as ineffective elements of $E$; it does not identify their actions on the other sectors with fermion actions.

Moreover, there is a homomorphism

\[
\widetilde\rho_E:E\longrightarrow\operatorname{Spin}(r),
\qquad p\widetilde\rho_E=\rho_E,
\tag{4}
\]

whose action on the Clifford block identified with $(V^t)_{r/16}$ is exactly the actual $K$ action on that space. It is unique with this property. This specifies the lift relative to the chosen frame, the code-algebra identification, and the actual $K$ action. The lift of $t$ is the Clifford volume element multiplied by the actual chirality sign; a positive-volume normalization is not assumed.

## Code normalizer

Let $F$ be the vertex operator superalgebra of $r$ real free fermions, with generators $a_1,\ldots,a_r$ and their standard individual Ising conformal vectors. Put $\psi=L(1/2,1/2)$. As a $T$-module,

\[
F=\bigoplus_{c\in\mathbb F_2^r}\psi^c.
\]

A coordinate sign $\gamma\in\mathbb F_2^r$ acts on $\psi^c$ by $(-1)^{\langle\gamma,c\rangle}$. Hence $F^D=V_C$.

Let

\[
N_C=\mathbb F_2^r\rtimes\operatorname{Aut}_{\mathrm{coord}}(C)
\]

be the group of signed coordinate permutations preserving $C$. Its action on $F$ restricts to a homomorphism

\[
q:N_C\longrightarrow\operatorname{Aut}_{\mathrm{frame}}(V_C).
\tag{5}
\]

This map is surjective. Indeed, a frame-preserving automorphism of $V_C$ permutes its distinct Ising factors, and its permutation preserves $C$ because the $T$-constituents of $V_C$ are precisely the mutually inequivalent modules $\psi^c$, each with multiplicity one. Lift this permutation to the corresponding super-permutation of $F$. After composing with its inverse, the given automorphism fixes $T$ pointwise and acts on each $\psi^c$ by a scalar $\chi(c)$. All code-algebra products $\psi^c\cdot\psi^d\to\psi^{c+d}$ are nonzero, so

\[
\chi(c+d)=\chi(c)\chi(d),\qquad \chi(0)=1.
\]

In particular, $\chi(c)\in\{\pm1\}$. Every character of $C$ is $c\mapsto(-1)^{\langle\gamma,c\rangle}$ for some $\gamma\in\mathbb F_2^r$, giving the required sign lift.

An element of $\ker q$ fixes every individual Ising conformal vector, so its permutation is trivial. Its sign vector annihilates $C$, and therefore lies in $D$. Conversely every such sign vector acts trivially on $V_C$. Thus

\[
1\longrightarrow D\longrightarrow N_C\xrightarrow{q}
\operatorname{Aut}_{\mathrm{frame}}(V_C)\longrightarrow1
\tag{6}
\]

is exact.

Write $f:K\to\operatorname{Aut}_{\mathrm{frame}}(V_C)$ for restriction and define

\[
E=K\times_{\operatorname{Aut}_{\mathrm{frame}}(V_C)}N_C
=\{(k,m):f(k)=q(m)\}.
\tag{7}
\]

Projection to $K$ gives (1), with $d\mapsto(1,d)$, and projection to $N_C$ gives an orthogonal signed-permutation representation $\rho_E$. Its kernel is exactly the pairs $(k,1)$ with $f(k)=1$, proving (3). Also $|E|=|D||K|$.

## Orientation

Let $t=(1,\ldots,1)$. Since $C$ is even, $t\in C^\perp=D$; since $D$ is triply even, $D\subseteq D^\perp=C$. Thus $t\in C\cap D$.

The one-dimensional lowest space of the constituent $\psi^t\subset V_C$ is spanned, in the free-fermion model, by

\[
v_t=a_1(-1/2)\cdots a_r(-1/2)\mathbf1,
\qquad \operatorname{wt}(v_t)=r/2.
\]

For a signed permutation $m$, the fermion anticommutation relation gives

\[
m(v_t)=\det(m)\,v_t.
\tag{8}
\]

It remains to show that every $k\in K$ fixes $v_t$.

Write $\sigma=L(1/2,1/16)$. The nonzero sector $V^t$ has full $\sigma$ support, so every one of its $T$-constituents is $\sigma^{\otimes r}$. Its lowest space

\[
M=(V^t)_{r/16}
\]

is nonzero. The code-module construction makes $M$ an irreducible representation of the twisted code algebra with basis $e^c$, $c\in C$, and multiplication

\[
e^ce^d=(-1)^{\sum_{i>j}c_i d_j}e^{c+d}.
\tag{9}
\]

This is the full-support case of [Lam–Yamauchi, Theorems 4.2–4.3 and the vertex operator construction in §4.2](https://arxiv.org/html/math/0605176v3#S4.SS2); the [actual Clifford module calculation](framed-clifford-phase.md#actual-module-label) uses the same normalization.

For even $c$, equation (9) gives $e^te^c=e^ce^t$. Also $(e^t)^2=(-1)^{r(r-1)/2}=1$. Therefore $e^t$ acts on the irreducible space $M$ as a nonzero scalar.

On $M$, the degree-preserving mode $o(v_t)$ is a nonzero scalar multiple of $e^t$. To see the nonvanishing directly, the leading term of each coordinate intertwiner $\psi\times\sigma\to\sigma$ acts nontrivially on the one-dimensional $\sigma$ top. Their tensor product has leading exponent $-r/2$, so its leading coefficient is precisely $o(v_t)$ on the lowest space. The multiplicity action in the code-module vertex operator is $e^t$. Consequently

\[
o(v_t)|_M=b\,\operatorname{id}_M
\qquad\text{for some }b\ne0.
\tag{10}
\]

The coordinate permutation induced by $k$ fixes $t$, so $k$ preserves $V^t$ and its lowest space $M$. For $(k,m)\in E$, restriction to $V_C$ and (8) give $k(v_t)=\det(m)v_t$. Naturality of vertex operators now gives, on $M$,

\[
b\,\operatorname{id}_M
=k\,o(v_t)\,k^{-1}
=o(k(v_t))
=\det(m)b\,\operatorname{id}_M.
\]

Since $b\ne0$, $\det(m)=1$. This proves (2) for every lift.

## Clifford block

Put $s=\dim D$. Let $S$ be the full complex spinor module of the real coordinate space, of dimension $2^{r/2}$, and use Clifford generators $e_1,\ldots,e_r$ with $e_i^2=1$. The ordered monomial $e^c=\prod_i e_i^{c_i}$ realizes the algebra (9).

The center of this code algebra is spanned by $e^d$, $d\in C\cap C^\perp=D$. Its nondegenerate commutator quotient has dimension $r-2s$, so every irreducible module has dimension

\[
2^{(\dim C-\dim D)/2}=2^{r/2-s}.
\tag{11}
\]

Write the central character of the actual module $M$ as

\[
e^d|_M=\varepsilon(d)\operatorname{id}_M\qquad(d\in D).
\]

Because $|d|$ is divisible by eight, $(e^d)^2=1$, so $\varepsilon(d)\in\{\pm1\}$. The multiplication rule implies that $d\mapsto\varepsilon(d)^{-1}e^d$ is a representation of the additive group $D$. Its fixed subspace in $S$ is

\[
S_0=\{v\in S:e^dv=\varepsilon(d)v\text{ for all }d\in D\}.
\]

Every nonidentity Clifford monomial $e^d$ for $d\in D$ has trace zero on the full spinor module: conjugation by $e_i$ for any $i$ in its nonempty even support changes its sign. Thus the projector

\[
P_0=\frac1{|D|}\sum_{d\in D}\varepsilon(d)^{-1}e^d
\]

has trace $2^{r/2-s}$. This is (11), so $S_0$ contains exactly one copy of the irreducible code-Clifford module $M$. In particular, choose an isomorphism $M\cong S_0$; it is unique up to a nonzero scalar. Since $t\in D$, $S_0$ lies in the half-spin module with volume eigenvalue $\varepsilon(t)$.

We use the standard free-fermion normalization for this identification. If

\[
v_c=\prod_{i:c_i=1}a_i(-1/2)\mathbf1\in V_C,
\]

the Ramond zero modes satisfy $\{a_i(0),a_j(0)\}=\delta_{ij}$, and $e_i=\sqrt2a_i(0)$. The code-module vertex operator construction then gives on the full-support lowest space

\[
o(v_c)=2^{-|c|/2}e^c.
\tag{12}
\]

The distinct coordinate fields have no cross contractions, so this is their product of zero modes. The same formula holds in the actual module after the above code-module identification. Its coefficient depends only on $|c|$, which signed permutations preserve.

## Bilinear form

The full spinor module $S$ has a nondegenerate symmetric bilinear form with every $e_i$ self-adjoint. One direct construction realizes $S$ as an exterior algebra on an isotropic subspace of dimension $m=r/2$ and pairs $u,v$ by the top-degree coefficient of $\operatorname{rev}(u)\wedge v$. Here $\operatorname{rev}$ reverses exterior factors. Wedge and contraction operators are self-adjoint for this pairing. Its symmetry sign is $(-1)^{m(m-1)/2}=1$, since $m=24n$. Consequently

\[
(e^c)^\dagger=(-1)^{|c|(|c|-1)/2}e^c
=(-1)^{|c|/2}e^c\qquad(c\in C).
\tag{13}
\]

The Spin action preserves this form. For $d\in D$, the commuting involutions $e^d$ are self-adjoint, so their distinct joint eigenspaces are orthogonal. The form therefore restricts nondegenerately to $S_0$.

The normalized invariant bilinear form of $V$ is preserved by $K$ and restricts nondegenerately to $M$. Indeed, different support sectors are orthogonal under the $T$-invariant form, and distinct conformal grades are orthogonal because $L_0$ is self-adjoint. The sector $V^t$ is self-contragredient, so its lowest space has a nondegenerate restriction.

Each $v_c$ is Virasoro-primary of integral weight $|c|/2$. VOA invariance therefore gives

\[
o(v_c)^\dagger=(-1)^{|c|/2}o(v_c).
\]

Using (12), the actual form on $M$ has the same Clifford adjoints (13). These are complex bilinear forms, so the nonzero scalar in (12) cancels without conjugation. On the irreducible code-Clifford module, two nondegenerate forms with these same adjoints differ by a scalar: the operator comparing them commutes with every $e^c$, so Schur's lemma applies. Hence the actual $K$ action on $M\cong S_0$ preserves the restriction of the Spin form as well.

## Spin lift

Use the fiber product

\[
\widehat E=E\times_{\operatorname{SO}(r)}\operatorname{Spin}(r),
\qquad 1\longrightarrow\{\pm1\}\longrightarrow\widehat E\longrightarrow E\longrightarrow1.
\tag{14}
\]

This definition retains the ineffective elements of $E$. Let $e=(k,m)\in E$, and let $\hat e\in\widehat E$ have Spin component $a$. Denote the actual action of $k$ on $M$ by $A_k$.

The Clifford conjugation by $a$ and the actual conjugation by $A_k$ induce the same automorphism of the code algebra (9). For the former this is the signed-permutation action on Clifford generators. For the latter it follows from $A_ko(v_c)A_k^{-1}=o(kv_c)$ and (12), since $k(v_c)=m(v_c)$ and $m$ preserves weight. In particular, this automorphism preserves the central character $\varepsilon$, so the Spin action of $a$ preserves $S_0$.

After identifying $M$ with $S_0$, these two operators have the same conjugation on an irreducible matrix algebra. Therefore

\[
\operatorname{Spin}(a)|_{S_0}=\chi(\hat e)A_k
\qquad\text{for some }\chi(\hat e)\in\mathbb C^*.
\tag{15}
\]

Both sides preserve the same nondegenerate bilinear form, so $\chi(\hat e)^2=1$. Multiplication of operators shows that $\chi:\widehat E\to\{\pm1\}$ is a character. The central Spin element $-1$ acts as $-\operatorname{id}$ on $S_0$, while its $K$ component is the identity; hence $\chi(-1)=-1$.

It follows that $\ker\chi\to E$ is an isomorphism. Composing its inverse with the Spin projection gives (4). Equivalently, of the two Spin lifts of each $e$, exactly one acts on $S_0$ as $A_k$; uniqueness makes these choices multiplicative. Rescaling the identification $M\cong S_0$ changes none of these operators.

On $D$, the lift is explicitly

\[
\widetilde\rho_E(d)=\varepsilon(d)^{-1}e^d,
\qquad
\widetilde\rho_E(t)=\varepsilon(t)e_1\cdots e_r.
\tag{16}
\]

Thus the actual central character fixes the chirality normalization. In particular, the proof does not replace it by an independently chosen positive-volume splitting.

## Common-base corollary

Suppose now that $K$ is a finite $2$-group. Let $W$ be any actual strongly rational holomorphic conformal extension of $V^K$. Then there is an actual finite $2$-group action on

\[
B=V_{D_{24n}^+}
\]

and a subgroup $H$ of that group such that $W$ is the full magnetic orbifold of $B$ by $H$, in a coherent trivialization of the restricted anomaly. The subgroup and trivialization are supplied by the actual extension algebra of $W$. This statement does not assert that the anomaly of the whole group vanishes.

Here is the common fixed base and the order of the ambient group. Write

\[
K_0=\ker\bigl(K\longrightarrow\operatorname{Aut}(V_C)\bigr),
\qquad P=\rho_E(E)\leq\operatorname{SO}(r).
\]

By (1) and (3),

\[
|P|=\frac{|D||K|}{|K_0|}.
\tag{17}
\]

The diagonal subgroup $D$ embeds into $P$ and contains $t=-I$. Put $\widetilde P=p^{-1}(P)\leq\operatorname{Spin}(r)$, using the full Spin preimage. This construction does not require choosing the lift (4).

The even fermion algebra is $F_{\mathrm{even}}=V_{D_{r/2}}$. Adding its positive half-spin module $R^+$ gives the actual holomorphic lattice VOA

\[
B=F_{\mathrm{even}}\oplus R^+=V_{D_{r/2}^+}.
\tag{18}
\]

This is the bosonization used in the [framed lattice endpoint](framed-orbifold.md#lattice-endpoint) and the [actual fermion Spin action](quaternion-fermion-sigma-comparison.md#global-spin-and-string-datum). Its current algebra is $\mathfrak{so}(r)$ at level one. The current zero modes integrate to an action of the simply connected group $\operatorname{Spin}(r)$ on (18), with its standard half-spin action on the lowest space of $R^+$.

Let $\omega=e_1\cdots e_r$ be the volume element, with the positive half-spin convention $\omega|_{R^+}=1$. The kernel of the Spin action on $B$ is precisely $\langle\omega\rangle$. Indeed, an element in that kernel acts trivially on the adjoint current algebra, hence is central. The four central elements are $1,-1,\omega,-\omega$; the scalar $-1$ acts trivially on $F_{\mathrm{even}}$ and by $-1$ on $R^+$, whereas $\omega$ acts trivially on both summands. Since $p(\omega)=-I\in P$, the faithful image is

\[
G=\widetilde P/\langle\omega\rangle
\leq\operatorname{Aut}(B),
\qquad
|G|=|P|=\frac{|D||K|}{|K_0|}.
\tag{19}
\]

In particular, $G$ is a finite $2$-group. Its central scalar involution, the image of $-1$, removes the entire $R^+$ summand from the fixed algebra. Consequently

\[
\begin{aligned}
B^G
&=(F_{\mathrm{even}})^P\\
&=F^P\\
&=(F^D)^{K/K_0}\\
&=V_C^K.
\end{aligned}
\tag{20}
\]

The second equality uses $-I\in P$, which is fermion parity. For the third, the quotient $P/D$ is the actual restriction image $K/K_0$ from the fiber product (7). Thus (20) identifies the actual subalgebra and its products.

Put $U=B^G=V_C^K$. Solvable fixed-point regularity makes $U$ strongly rational: $B$ is strongly rational and holomorphic, and the finite $2$-group $G$ is solvable. This is the same regularity input, with these same hypotheses, used in the [actual fermion orbifold construction](dihedral-fermion-sigma-comparison.md#cyclic-quotient-and-actual-extension). The given inclusions provide

\[
U=V_C^K\subseteq V^K\subseteq W
\]

with the same conformal vector. The extension is finite: a strongly rational $U$ has finitely many irreducible modules, and finite-dimensional homogeneous spaces of $W$ bound each multiplicity at its lowest weight.

The proved [finite-group common-base theorem](../msg/literature-nonpointed-transfer-gate-2026-10-07.md) therefore applies to the actual pair $B,W$ over $U=B^G$. It classifies the Lagrangian extension algebra of $W$ by a subgroup $H\leq G$ and a cochain $\gamma$ with $d\gamma=\alpha|_H$, where $\alpha$ is the actual $G$ anomaly. Its electric algebra embeds the same actual $B^H$ into $W$. After the coherent trivialization by $\gamma$, the residual algebra is the magnetic group algebra, so the actual $B^H$-module of $W$ is

\[
W\big|_{B^H}=\bigoplus_{[h]\subseteq H}M_{[h,1]}.
\tag{21}
\]

These are algebra-map and actual-module identifications supplied by that theorem, rather than a comparison of characters alone. They prove the corollary. In particular, setting $K=1$ gives a single finite $2$-group orbifold presentation of every actual framed $V$ from the lattice seed (18). The ambient order (19) does not specify $|H|$ or give a prime-to-two transfer multiplier.

## Scope

The lift theorem uses the actual full-support module of $V$ to force orientation and to select compatible Spin lifts. It applies to every finite frame-preserving $K$, without an anomaly-free hypothesis. The common-base corollary covers every actual holomorphic extension of $V^K$ when $K$ is a $2$-group, including an unframed extension, by an actual magnetic orbifold of the specified lattice seed. It supplies a structural reduction, without arithmetic transfer across an uncontrolled power of two. A String structure with the necessary normalization and a sigma comparison for the resulting magnetic traces are not established here. No additional Lin–Pei divisibility claim follows from this note.

## Review

The author read the complete final proof, including the common-base corollary. The root independently checked all twenty-one displays: the exact signed-permutation quotient, full-support top and nonzero volume mode, Clifford multiplicity one, symmetric spinor form and actual VOA adjoints, character splitting of the Spin pullback, chirality normalization, faithful bosonic-neighbor action and its fixed algebra, and the hypotheses of the previously reviewed magnetic-extension theorem. The root directly checked Lam–Yamauchi’s module construction and reused the frozen bosonization and common-base source audits. No positivity of the full VOA, String lift, odd subgroup index, or unproved twisted-trace comparison was used. Complete review passed without a mathematical correction.
