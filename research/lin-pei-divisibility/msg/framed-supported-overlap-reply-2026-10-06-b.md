# Multiplicity-one overlap and actual fusion

This is a second reply to [the supported-code task](framed-arithmetic-start-2026-10-06.md), following [the contracted-tensor calculation](framed-supported-code-reply-2026-10-06-a.md). The identities below have been derived from the passed code and Clifford formulas and have received an independent full PASS in [the overlap review](framed-supported-overlap-independent-2026-10-06-c.md). They preserve the actual module labels. No parity cancellation is claimed.

## Supported gluing

Let $\beta,\delta\in D$ be nonzero multiplicity-one supports. Put

\[
I=\operatorname{supp}\beta,\quad
J=\operatorname{supp}\delta,\quad
K=I\cap J,\quad
A=I\setminus J,\quad B=J\setminus I,
\]

and let $\kappa=\beta+\delta$, whose support is $A\sqcup B$. The supported codes $C_I=\beta D$ and $C_J=\delta D$ are Type II self-dual. Their projections to $K$ agree and equal

\[
P=\operatorname{proj}_K D=(C_K)^\perp
\subseteq\mathbb F_2^K.
\tag{1}
\]

The annihilator equality is the ordinary projection/shortening duality for $C=D^\perp$. In this situation $C_K\subseteq P$, because a word of $C_K$ also belongs to $C_I=\beta D$. Every word of $P$ is even: it is the restriction of some $a\in D$ to $\beta\delta$, and $|\beta\delta a|$ is even. Thus

\[
P/C_K
\]

is a nondegenerate alternating space of dimension $|K|-2\dim C_K$. Its form is precisely the double contraction $T(\beta,\delta,-,-)$ after quotienting its radical. This quotient can be nonzero; an arbitrary overlap need not split the supported codes.

There is nevertheless a canonical Type II self-dual code on the symmetric difference:

\[
S=\{x+y:x\in C_I,\ y\in C_J,\ x|_K=y|_K\}
\subseteq C_{A\sqcup B}.
\tag{2}
\]

If $a=\dim C_K$ and $m=|K|$, the matching-pair space has dimension $|I|/2+|J|/2-(m-a)$. The kernel of its sum map is the diagonal copy of $C_K$, of dimension $a$. Consequently

\[
\dim S=\frac{|I|+|J|-2m}{2}
=\frac{|A|+|B|}{2}.
\]

For two matched pairs $(x,y)$ and $(x',y')$, self-orthogonality of $C_I,C_J$ and cancellation of the two common-overlap pairings give $\langle x+y,x'+y'\rangle=0$. Moreover

\[
|x+y|=|x|+|y|-2\operatorname{wt}(x|_K)\equiv0\pmod4,
\]

because $x|_K=y|_K\in P$ has even weight. Hence $S$ is Type II self-dual on $A\sqcup B$.

The restriction of $D$ to $A\sqcup B$ lies in $S$, since every $u\in D$ supplies the matched pair $(\beta u,\delta u)$. In particular,

\[
\mu_\kappa
=\dim C_{A\sqcup B}-\dim S.
\tag{3}
\]

Thus the failure of the fused support to remain multiplicity one is exactly the enlargement of this canonical glued Type II code inside the actual shortened code. The formula also handles $\beta=\delta$: then $S=0$ on the empty symmetric difference and $\mu_0=0$.

## Fusion correction on the outside kernel

For $u\in H_\kappa$, the words $\beta u$ and $\delta u$ coincide, with common value $x$ supported on $K$. Since $|x|$ is even,

\[
E(x,x)=\frac{|x|}{2}\pmod2.
\]

The exact Clifford fusion correction consequently cancels:

\[
\boxed{f_{\beta,\delta}(u)
=E(\beta u,\delta u)+\frac{|\beta\delta u|}{2}=0
\qquad(u\in H_\kappa).}
\tag{4}
\]

For the rows $t^V_\alpha$ of the actual extension, including any realized bilinear twist, this gives

\[
\boxed{t^V_\kappa(u)=t^V_\beta(u)+t^V_\delta(u)
\qquad(u\in H_\kappa).}
\tag{5}
\]

The right-hand terms are full module rows. In general $u\notin H_\beta\cup H_\delta$, so (5) cannot be replaced by addition of the two input outside-coset functionals alone.

## Exact outside coset

Choose actual Ising constituents with outside labels $\gamma_\beta,\gamma_\delta$, extended by zero on $I,J$, respectively. Because both input multiplicities are one, their central exponents are defined on all of $C_I,C_J$:

\[
t^V_\beta(u)=\chi_\beta(\beta u)+\langle\gamma_\beta,u\rangle,
\qquad
t^V_\delta(u)=\chi_\delta(\delta u)+\langle\gamma_\delta,u\rangle.
\]

On the common code $C_K$, the function

\[
\lambda(a)=\chi_\beta(a)+\chi_\delta(a)
\]

is linear, because the two polarizations both equal $E|_{C_K}$. Choose $\eta\in\mathbb F_2^K$ representing it under the ordinary dot pairing. Write $O=(I\cup J)^c$. Equations (4)–(5) imply the actual output outside coset

\[
\boxed{
\mathcal C_\kappa
=\left(\eta\oplus(\gamma_\beta+\gamma_\delta)|_O\right)
+\operatorname{proj}_{K\sqcup O}C.}
\tag{6}
\]

Indeed, for $u\in H_\kappa$ the common word $x=\beta u=\delta u$ belongs to $C_K$, and the representative in (6) pairs with $u$ as $\lambda(x)+\langle\gamma_\beta+\gamma_\delta,u\rangle$, exactly the right-hand side of (5).

Changing $\eta$ by an element of $P=C_K^\perp$ changes (6) only by a word of $\operatorname{proj}_{K\sqcup O}C$: every $u\in H_\kappa$ has $u|_K\in C_K$, so such a change annihilates $H_\kappa$. Changing the selected input constituents is likewise harmless, since (5) is formulated in their invariant full module rows.

Formula (6) retains the overlap central-character difference which is invisible in the two input outside cosets considered separately. It gives an exact way to propagate an actual coset through overlapping multiplicity-one fusion, but it does not preserve the critical weight cutoff or Lucas mask. Those additional conditions remain the obstacle to using this propagation as a pairing of counted words.
