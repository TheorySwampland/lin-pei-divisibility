# Order-nine discriminant gluing

The later [quadratic trace theorem](lattice-order-nine-quadratic.md) completes Lin–Pei for every actual fixed-point-free type-zero order-nine lattice normal form, with the stronger divisor 24 when the primitive third-root multiplicity is positive. The reductions and additional formulas below remain valid; any remaining obstruction within that fixed-point-free target is superseded by the later theorem. Nonzero fixed spaces are not covered by that completion.

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), [order-nine projection note](lattice-order-nine-projection.md), and [Leech continuation](lattice-order-nine-leech.md) were read for this continuation. The Markdown style skill is applied. This note proves a stronger sufficient condition for an actual fixed-point-free lattice action. It does not prove the remaining order-nine case or a universal theta congruence modulo twenty-seven.

## Result

Let $L$ be a positive-definite even unimodular lattice of rank $24n$, and let $\nu\in O(L)$ be fixed-point-free of exact order nine. Write

\[
\chi_\nu=\Phi_3^s\Phi_9^t,
\qquad s+3t=12n,
\qquad t>0.
\tag{1}
\]

**Lattice proposition.** If $s>t$, there are $u,v\in F=L^{\nu^3}$ such that

\[
B\bigl(u,(\nu-\nu^2)v\bigr)\not\equiv0\pmod3.
\tag{2}
\]

Consequently the four vectors $u,\nu u,v,\nu v$ span a $\nu$-invariant rational subspace with an integral Gram basis of determinant prime to three.

**Orbifold consequence.** Suppose the standard lift $g=\widehat\nu$ has type zero, and let $W=V_L^{\operatorname{orb}(g)}$ be its canonical orbifold. Then

\[
\boxed{t<3n\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{3}
\]

This improves the sufficient range $t<12n/5$ in the Leech continuation. The lattice proposition itself does not require the type-zero condition or $3\mid t$.

## Equivariant discriminant group

Put

\[
F=L\cap\ker(\nu^2+\nu+1),
\qquad C=L\cap(F\otimes\mathbb Q)^\perp.
\]

Fixed-point-freeness identifies this $F$ with $L^{\nu^3}$, and the characteristic polynomials on $F$ and $C$ are $\Phi_3^s$ and $\Phi_9^t$, respectively. Both sublattices are primitive and preserved by $\nu$. For any nondegenerate integral lattice $M$, write

\[
\Delta_M=M^*/M.
\]

Unimodularity gives a $\nu$-equivariant isomorphism

\[
\Delta_F\cong\Delta_C.
\tag{4}
\]

This standard equivariant gluing fact is used explicitly in [Bayer-Fluckiger, Proposition 3.9, proof](https://arxiv.org/html/2305.10995v3#S3.Thmtheo9). For completeness, here is its direct proof in the present setting. Since $F$ is primitive, an integral functional on $F$ extends to $L$; unimodularity identifies the extended functional with pairing against a vector of $L$. Thus orthogonal projection maps $L$ onto $F^*$. The induced map

\[
L/(F\oplus C)\longrightarrow F^*/F
\]

is surjective. Its kernel is zero: if the $F$ projection of $x\in L$ lies in $F$, subtract that projection to obtain a vector of $C$. Interchanging $F$ and $C$ gives the corresponding isomorphism with $C^*/C$. Both projection maps commute with $\nu$, proving (4). Evenness makes (4) an anti-isometry of discriminant quadratic forms, but only its equivariance as a group isomorphism is needed below.

## Index obstruction to a missing witness

Use the same operator on both rational summands:

\[
A=\nu-\nu^2=\nu(1-\nu).
\]

It preserves each lattice and its dual, and is invertible on both rational spaces. On $F\otimes\mathbb Q$ one has

\[
A^2=-3,\qquad |\det(A|_F)|=3^s.
\tag{5}
\]

On $C\otimes\mathbb Q$ the determinant is

\[
|\det(A|_C)|=|\det(1-\nu|_C)|=\Phi_9(1)^t=3^t.
\tag{6}
\]

The equality $\Phi_9(1)=3$ is immediate from $\Phi_9(X)=X^6+X^3+1$; the general prime-power identity is also [Bayer-Fluckiger, Lemma 3.1(ii)](https://arxiv.org/html/2305.10995v3#S3.Thmtheo1).

Suppose (2) fails for every $u,v\in F$. Then

\[
AF\subset3F^*=-A^2F^*.
\]

Applying $A^{-1}$, and ignoring the harmless sign on a lattice, yields

\[
F\subset AF^*.
\tag{7}
\]

Therefore

\[
\Delta_F/A\Delta_F
\cong F^*/(F+AF^*)
=F^*/AF^*,
\qquad
|\Delta_F/A\Delta_F|=3^s.
\tag{8}
\]

Equivariance in (4) identifies this quotient with $\Delta_C/A\Delta_C$. But

\[
\Delta_C/A\Delta_C
\cong C^*/(C+AC^*)
\]

is a quotient of $C^*/AC^*$, whose order is $3^t$ by (6). Hence failure of (2) implies

\[
s\le t.
\tag{9}
\]

The contrapositive proves the witness assertion. This proof uses ordinary integral lattice indices; no classification over $\mathbb Z_3[\zeta_9]$, and no stronger bound on $\det F$, is assumed.

To check the asserted Gram basis directly, set

\[
B(u,u)=2\alpha,\quad B(v,v)=2\beta,
\quad x=B(u,v),\quad y=B(u,\nu v).
\]

The Gram determinant on $u,\nu u,v,\nu v$ is

\[
\det Q=(3\alpha\beta-x^2-xy-y^2)^2
\equiv(x-y)^4\pmod3.
\tag{10}
\]

Moreover $B(u,Av)=x+2y\equiv x-y\pmod3$. Thus (2) makes the determinant a three-adic unit; the four vectors are independent and give the required basis. Invariance of their span follows from $\nu^2+\nu+1=0$ on $F$.

## Refined finite-group criterion

The same argument gives a criterion that can be checked on the actual discriminant action, even when $s\le t$. Define

\[
d=\log_3|\Delta_F/A\Delta_F|.
\]

The quotient is a quotient of $F^*/AF^*$, which is annihilated by three because $A^2=-3$. Equations (4) and (6) show

\[
0\le d\le\min(s,t).
\tag{11}
\]

On $F/3F$, the bilinear form

\[
\beta(u,v)=B(u,Av)\pmod3
\]

is alternating: on $F$, the adjoint of $A$ is $-A$, and $B(u,Au)=0$. Its radical is $(F\cap AF^*)/3F$, since $Av\in3F^*$ is equivalent to $v\in AF^*$. The index identity

\[
3^s=[F^*:AF^*]
=[F^*:F+AF^*]\,[F+AF^*:AF^*]
=3^d[F:F\cap AF^*]
\]

therefore gives

\[
\boxed{\operatorname{rank}_{\mathbb F_3}\beta=s-d.}
\tag{12}
\]

In particular, $s-d$ is even, and a witness exists exactly when $d<s$. The sufficient inequality $s>t$ follows immediately from (11). This detects the relevant discriminant action, rather than only the order of the discriminant group.

## Orbifold application and remaining boundary

The [reviewed order-nine projection theorem](lattice-order-nine-projection.md#result) needs the subspace just constructed and either a sufficiently large primitive defect or vanishing primitive critical spaces. Fixed-point-freeness always gives the latter. In the normalization of that note,

\[
\rho_g-n=\frac{6s+2t}{216}>0,
\]

and the same inequality holds for all primitive powers. The actual type-zero and positivity hypotheses supply the canonical holomorphic orbifold. Thus the projection theorem proves (3), because $s>t$ is equivalent to $t<3n$ under (1). Its order-three lattice intermediate supplies the factor eight, while the new Gram-unit subspace supplies the factor three.

The unresolved numerical range is now confined to

\[
t\ge3n\quad\Longleftrightarrow\quad s\le t.
\tag{13}
\]

This has a useful spectral interpretation. The cube-twisted lowest weight is $t/3$. For $t>3n$, every nonidentity twisted module starts strictly above the critical weight, so $W_n=(V_L^g)_n$. At $t=3n$, the cube twists meet the critical weight only at zero momentum and with no oscillator excitation. Their selected critical dimensions are divisible by three by the [reviewed ground-trace argument](lattice-order-nine-leech.md#selected-cube-sector-divisibility). Neither observation proves that the remaining untwisted invariant critical dimension is divisible by three. The exact discriminant criterion $d<s$ can still apply within (13).

## Review

The delegated `orthogonal_bound` agent independently developed the discriminant-coinvariant argument and then passed the entire assembled note, including the global index proof, exact alternating-form rank, Gram determinant, both oscillator cutoffs, and source applicability. The supervising `/root/literature` agent and the research lead `/root` each independently read the entire saved note and passed those arguments and the $t<3n$ orbifold consequence. The supervising agent also reopened Bayer-Fluckiger's Proposition 3.9 proof and verified the equivariant discriminant statement. The author completed a final whole-note readback, checking the dual-lattice inclusion, equivariant gluing, determinants, rank formula, and remaining boundary. Final review status: **PASS**.
