# Hyperbolic coverage source audit

Date: 2026-10-07. The unit [entry](../ENTRY.md), [fixed problem](../input/problem.md), current status, and frozen [cyclic elliptic congruence](../work/cyclic-elliptic-congruence.md) were read. This audit concerns coverage of arbitrary strongly rational holomorphic complex VOAs. It adds no unitarity or framing hypothesis.

The checked results do not supply universal coverage. For a VOA with $V_1=0$, the proved hyperbolic and inner-orbifold equivalence classes contain only its isomorphism class. The assembled [pointed-extension transfer theorem](../work/pointed-extension-prime-transfer.md), including its local-lattice corollary, passed [whole-file mathematical review](pointed-extension-prime-transfer-review-2026-10-07.md) and the root full-read and scope gate. This transfer does not remove the current-free obstruction.

## Source statement

Möller–Rayhaun, [Part I, arXiv:2408.07117v1](https://arxiv.org/abs/2408.07117), Definition 4.3 uses stabilization by $V_{II_{1,1}}$ preserving the enlarged Cartan subalgebras. Equivalence with the unrestricted stabilization definition is Conjecture 4.4. For strongly rational holomorphic endpoints, Corollary 4.11 gives

\[
V\sim_{\mathrm{hyp}}W
\quad\Longleftrightarrow\quad
c(V)=c(W),\qquad C_V\cong C_W,
\]

where $C_V$ is the Heisenberg commutant. The associated lattices are in the same genus. Example 4.12 records the rigidity when both weight-one spaces vanish. These statements do not assume unitarity. [Part I, §4, especially p. 38](https://arxiv.org/pdf/2408.07117v1#page=38).

The following compact table records the Part II distinctions. Here ordinary Witt equivalence matches central charge and categorical Witt class; strong Witt equivalence additionally fixes the Heisenberg commutant and uses lattice Witt equivalence.

| Location | Statement |
| --- | --- |
| Definition 4.3 | Orbifold equivalence is a chain through common strongly rational conformal subalgebras. |
| Theorem 5.1 | Orbifold equivalence implies ordinary Witt equivalence. |
| Conjecture 5.6 | The converse for positive strongly rational VOAs remains conjectural. |
| Theorem 5.17 | Strong Witt equivalence is equivalent to inner-orbifold equivalence. |
| Corollary 5.19 | Hyperbolic equivalence implies inner-orbifold equivalence. |
| Proposition 8.16 | Hyperbolically equivalent holomorphic VOAs are iterated prime neighbors. |

Source: [Part II, arXiv:2410.18166v2, §3–§5 and §8](https://arxiv.org/html/2410.18166v2). The arXiv records list these as the latest Part I and Part II versions on the check date.

## Coverage deduction

Suppose $V_1=0$. Its Cartan subalgebra is zero, so $C_V=V$ and its associated lattice is zero. If a holomorphic $W$ is hyperbolically equivalent to $V$, its commutant has central charge $c(V)=c(W)$, leaving associated lattice rank zero. The lattice–commutant extension decomposition then gives $W=C_W\cong V$. The same argument applies to strong Witt equivalence and hence to inner-orbifold equivalence.

Thus a distinct lattice VOA cannot be a hyperbolic seed for $V$ at positive central charge. A framed hyperbolic partner would mean that $V$ is already framed. Tensoring with a positive-definite lattice VOA leaves the Heisenberg commutant equal to $V$, so stabilization of that kind does not erase the obstruction.

By contrast, ordinary Witt equivalence gives no such separation: both $V$ and $V_{E_8}^{\otimes3n}$ at central charge $24n$ have representation category $\mathrm{Vec}$. Consequently, the conjectural converse above would supply an orbifold-equivalence chain. It would still be necessary to prove divisibility transfer for that chain: a common rational conformal subalgebra need not describe a canonical cyclic orbifold of order prime to the relevant component. Categorical triviality alone constructs neither the common subalgebra nor the chain.

The independent [invariant audit](hyperbolic-invariant-source-audit-2026-10-07.md) verifies the Cartan convention, Moriwaki's original VH-pair formulation, and the current-free deduction. The separate [2026 hypergroup audit](hypergroup-coverage-source-2026-10-07.md) found no universal connection in Gannon–Rayhaun's newer framework: its correspondence requires an existing symmetry category or conformal inclusion, and its extension construction is conditional. Its standing unitary setting also exceeds the fixed problem's hypotheses. See [arXiv:2606.05279v1](https://arxiv.org/abs/2606.05279v1).

## Prime-avoiding deduction

The following is a deduction developed during this audit with the parent investigation; it is not the wording of Proposition 8.16. Let $V,W$ be hyperbolically equivalent strongly rational holomorphic VOAs of central charge $24n$, with common commutant $C$ and associated lattices $L,M$. Write

\[
d=|L^*/L|=|M^*/M|=|\operatorname{Irr}(C)|.
\]

Fix a prime $\ell\nmid d$. Regard $L,M$ in the same rational quadratic space. A rational orthogonal change of coordinates can make $L\otimes\mathbb Z_\ell=M\otimes\mathbb Z_\ell$: approximate a local isometry, using the rational Cayley parametrization of the identity component and a rational reflection for the other determinant component. The stabilizer of a lattice is open, so sufficiently close approximation gives equality of the local lattices. Rank zero is trivial.

Then $K=L\cap M$ has equal finite indices

\[
[L:K]=[M:K]=m,\qquad \ell\nmid m.
\]

The equality of indices follows from the equal determinants of $L,M$; the prime exclusion follows from local equality. The common conformal subalgebra $U=C\otimes V_K$ is strongly rational and has pointed metric group

\[
D=R_C\oplus(K^*/K),\qquad
|D|=d\,(dm^2)=(dm)^2.
\]

Here the ribbon category is the standard metric category $\mathcal C(D)$: the actual holomorphic gluing gives $\operatorname{Rep}(C)\simeq\operatorname{Rep}(V_L)^{\mathrm{rev}}$. This qualification matters because an arbitrary pointed ribbon category can have negative categorical dimensions, in which case self-braiding and conformal twist need not define the same quadratic form.

The actual endpoints define Lagrangian subgroups $I,J\subset D$ of order $dm$. They can be joined by Lagrangians with successive intersection index prime, using Lemma 8.15 of Part II. Every such prime divides $dm$, so differs from $\ell$.

For completeness, the finite-group step also has a direct proof. If $I\ne J$, choose an order-$p$ class $x+(I\cap J)$ in $J/(I\cap J)$, and set

\[
I_0=I\cap x^\perp,\qquad I'=I_0+\langle x\rangle.
\]

Since $px\in I\cap J$, the nontrivial pairing character $b(-,x)$ on $I$ has order $p$. Therefore $[I:I_0]=p$. Also $[I':I_0]=p$, both summands are mutually orthogonal and isotropic, and $|I'|=|I|$; thus $I'$ is Lagrangian. Moreover

\[
I'\cap J=(I\cap J)+\langle x\rangle,
\qquad
[I':I'\cap J]=[I:I\cap J]/p.
\]

Repeating decreases the positive integer distance to $J$ and terminates. This avoids any fixed-prime lattice-neighbor connectivity assumption.

## Actual extension gate

The nonnegativity and strong-rationality inputs are precise. Part II, Proposition 3.23 gives nonnegative module weights for a strongly rational algebra with twisted-group-double category and an actual holomorphic extension. [CMSY, Theorem 4.10, final arXiv:2409.14618v2, p. 47](https://arxiv.org/pdf/2409.14618v2#page=47) makes a simple nonnegative conformal extension of a strongly rational VOA strongly rational in its convention. **Convention gate:** CMSY does not explicitly include one-dimensional weight zero in that convention. The following argument supplies it in the present setting; the parenthetical assertion of Part II, Proposition 2.17 is not used as a substitute.

In the present construction $U\subset V$ is a multiplicity-free simple-current extension supported on $I$. Characters of $I$ act on its summands, giving an actual finite abelian group $G=\widehat I$ with $U=V^G$. Every irreducible $U$-module occurs in a twisted $V$-module and is therefore nonnegative, by [Möller, Proposition 1.3 and Theorem 1.4](https://arxiv.org/pdf/1803.03702#page=3). Every isotropic subgroup of $D$ defines a simple conformal extension $A$; its weights are integral and nonnegative, so the extension theorem applies. A Lagrangian subgroup makes this extension holomorphic. This argument uses the actual endpoint and does not assume that $C$ is positive.

To establish CFT type for $A$, let $H$ be its finite group of grading characters, so $A^H=U$ and $(A_0)^H=\mathbb C1$. Let $\varphi:A_0\to\mathbb C$ project onto $U_0=\mathbb C1$, with $\varphi(1)=1$. It annihilates $L_1A_1$: $L_1$ preserves the extension grading, and $L_1U_1=0$. The invariant-form construction used in the CMSY proof therefore gives an $H$-invariant bilinear form $B$ on $A$, with $B(1,1)=1$. Simplicity makes it nondegenerate, and weight orthogonality makes its restriction to $A_0$ nondegenerate. For $a,b\in A_0$, invariance gives

\[
B(a,b)=\varphi(a_{-1}b).
\]

The finite-dimensional commutative associative algebra $A_0$ has an $H$-stable radical $R$. Since $R$ contains no unit and $R^H\subset\mathbb C1$, one has $R^H=0$. Averaging over $H$ shows $\varphi(R)=0$. Since $R$ is an ideal, $B(R,A_0)=\varphi(RA_0)=0$, so $R=0$. Thus $A_0$ is semisimple. If its dimension exceeds one, it has a nontrivial idempotent $e$. All products $e_ne$ for $n\ge0$ vanish by grading, so the vertex subalgebra generated by $e$ is commutative differential. Differentiating $e^2=e$ in this subalgebra forces $L_{-1}e=0$. Hence $Y(e,z)$ is constant and central, and its idempotent action splits $A$ into two nonzero ideals, contradicting simplicity. Therefore $A_0=\mathbb C1$.

For adjacent Lagrangians $I',J'$ with intersection $P$ of index $p$, put $B=U_P$, $X=U_{I'}$, and $Y=U_{J'}$. Their metric group is

\[
\operatorname{Rep}(B)\cong\mathcal C(P^\perp/P)
\cong\mathcal C(H_p),\qquad
H_p=(\mathbb F_p^2,q(a,b)=ab/p).
\]

Indeed, the two distinct isotropic order-$p$ subgroups $I'/P,J'/P$ span the group of order $p^2$ and pair nondegenerately. They are its two isotropic axes. All $B$-modules are nonnegative because they restrict to $U$-modules. Every nonzero module on either axis has positive weight: it occurs in the corresponding actual CFT-type holomorphic extension $X$ or $Y$, whose weight-zero space already consists of the vacuum. Every off-axis module has nonintegral weight modulo one, so its nonnegative weight is also positive. Thus $B$ satisfies full positivity.

The character action of $I'/P\cong C_p$ on $X$ has fixed-point algebra $B$. The other axis meets every twisted sector once, with integral weight, forcing anomaly type zero. Its extension is the canonical cyclic orbifold, so $Y\cong X^{\operatorname{orb}(g)}$ with the standard compatible sector normalization. This is the setting of [van Ekeren–Möller–Scheithauer, Theorem 5.13 and Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5). No discrete-torsion choice remains for this prime cyclic step.

## Transfer consequence and boundary

The same proof yields a stronger statement for any common strongly rational CFT-type subalgebra $U$ of central charge $24n$ with standard metric ribbon category $\mathcal C(D)$ and two actual strongly rational holomorphic extensions supported on Lagrangians $I,J$. Put

\[
e=[I:I\cap J]=[J:I\cap J].
\]

The explicit finite-group step reduces this integer by a factor $p$, so the product of all prime step orders is exactly $e$. The extension gate applies to this common-$U$ setting. Composing the frozen elliptic congruence therefore yields

\[
\begin{aligned}
e\text{ odd}&\quad\Longrightarrow\quad
e\dim (U_J)_n\equiv\dim (U_I)_n\pmod4,\\
3\nmid e&\quad\Longrightarrow\quad
e\dim (U_J)_n\equiv\dim (U_I)_n\pmod3.
\end{aligned}
\]

Consequently, full Lin–Pei transfers whenever $\gcd(e,6)=1$. The support overlap can make $e$ substantially smaller than $|I|$. In the hyperbolic construction above, $e\mid dm$, so the selected prime $\ell$ does not divide $e$.

Applying the frozen elliptic congruence at every step proves

\[
\begin{aligned}
2\nmid d&\quad\Longrightarrow\quad
4\mid n\dim V_n\ \Longleftrightarrow\ 4\mid n\dim W_n,\\
3\nmid d&\quad\Longrightarrow\quad
3\mid n\dim V_n\ \Longleftrightarrow\ 3\mid n\dim W_n.
\end{aligned}
\]

The two chains may differ. In particular, if $\gcd(d,6)=1$, the complete Lin–Pei statement is constant across this hyperbolic genus. At positive lattice rank, this numerical range is already covered by the frozen [lattice-subalgebra theorem with $G=1$](../work/lattice-subalgebra-odd-group-eight.md#three-primary-corollary): for Gram content $t$, it gives $24\mid t\dim V_n$, and $\ell\nmid d$ implies $\ell\nmid t$. Thus the hyperbolic corollary supplies a controlled actual transfer construction, not a newly covered numerical family. The new result in this investigation is the exact support-index congruence for a general pointed common subalgebra, stated as (4) in the assembled note. Hyperbolic transfer remains vacuous for changing an arbitrary current-free VOA: there $d=1$ but the genus is a singleton.

A fixed-prime shortcut through Proposition 8.16 should not replace the common-sublattice argument. Its proof invokes fixed-$p$ lattice connectivity without repeating the rank and spinor-genus qualifications discussed in §2.1. It also writes the full discriminant group of an index-$p$ lattice as $H_p$ where only its $p$-primary part has that form when $p\nmid d$. The construction above uses neither shortcut.

## Verification

The hyperbolic invariant and current-free boundary were independently checked against the primary sources. The separate [extension gate audit](hyperbolic-extension-gate-audit-2026-10-07.md) passed the metric qualification, nonnegative-module theorem, CMSY convention repair, actual isotropic extensions, strict positivity, and canonical cyclic normalization. Its reviewer also read this full note and the frozen elliptic congruence and passed the exact-overlap-index transfer, including $p=2$. The complete [assembled theorem](../work/pointed-extension-prime-transfer.md), including all 24 equations and the local-lattice corollary, subsequently passed both the [whole-file review](pointed-extension-prime-transfer-review-2026-10-07.md) and the independent [gate review](pointed-extension-prime-transfer-gate-review-2026-10-07.md). Lacia read the saved audits, the final assembled proof, and both review reports. The root then completed the full main-note read and accepted its statement and scope. Only owned message files are changed. No canonical proof or status file is modified here.
