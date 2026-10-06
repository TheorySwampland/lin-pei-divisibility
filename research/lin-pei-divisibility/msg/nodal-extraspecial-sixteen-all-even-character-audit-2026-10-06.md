# All-even Pauli critical character audit

Under the actual coherent-operator hypothesis stated below, every positive even $n$ in the canonical sixteen-dimensional Pauli family has an even critical coefficient. Together with the independently established level-sixteen current factor, its critical coefficient is divisible by six. This bounded independent audit gives an analytic proof for every such $n$; it does not extrapolate from finite coefficient checks. The earlier [$n=6$ audit](nodal-extraspecial-sixteen-character-audit-2026-10-06.md) remains unchanged.

The full [entry](../ENTRY.md) governs the task. The [untwisted parity candidate](root-extraspecial-sixteen-untwisted-parity-2026-10-06.md) was read completely and checked independently. The actual positive quarter chart, GSO branches, and trace covariance are retained from the [Spin constituent](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md) and the [actual eight-dimensional trace argument](fusion-extraspecial-eight-extension-and-anticommuting-trace-2026-10-06.md). The separate anomaly and extension gate must supply actual coherent linear $A$-operators, with self-insertion $e^{2\pi iL_0}$. Existence of those operators and of the magnetic extension is an explicit hypothesis here.

## Full critical Fock space

Let $n>0$ be even, put $N=24n$, and let $G=2_+^{1+8}$ with quotient $A=C_2^8$. Write $q$ for its Pauli quadratic form and $B$ for the polarization. Fix an anisotropic label $v$. Its actual canonical twisted lattice module has

\[
L=D_N^+,\qquad a=(1/4)^N,\qquad
L+a=(D_N+a)\sqcup(D_N-a).
\tag{1}
\]

The two branches have unique ground lines at weight $N/32=3n/4$. Each has even fermion number. In one branch the creation spaces are $S$ at energies $j+1/4$ and $S^*$ at energies $j+3/4$, for $j\ge0$, with $\dim S=N$; the other branch exchanges the two representations. The excess to weight $n$ is $n/4$. Therefore its quarter-energy degree is $n$, and its relative representation is

\[
F_n=[t^n]\bigotimes_{j\ge0}
\left(\Lambda_{t^{4j+1}}S\otimes\Lambda_{t^{4j+3}}S^*\right).
\tag{2}
\]

Every creation degree is odd, so degree $n$ has even creator number automatically. No extra factor of one half or parity projection belongs in (2). With

\[
f(t)=\prod_{j\ge0}(1+t^{2j+1}),\qquad
D_n=[t^n]f(t)^{24n},\qquad
k=n/2,\qquad A_n=[u^k]f(u)^{12n},
\tag{3}
\]

each branch has dimension $D_n$ at weight $n$.

## Actual trace and coherent ground line

Use the source complex structure to define its fermion-number current $J$. Its zero mode on the two ground lines has charge $\pm N/4=\pm6n$. Every creator changes that charge by one in absolute value, and a degree-$n$ monomial has at most $n$ creators. Thus every critical state has

\[
|J(0)\text{-charge}|\ge5n>0.
\tag{4}
\]

Put $H=v^\perp$, of order $128$. An insertion outside $H$ has an anticommuting Pauli lift and sends the actual current $J$ to $-J$. Actual twisted-module covariance consequently sends its charge-$c$ subspace to the charge-$-c$ subspace. Equation (4) proves zero critical trace, regardless of scalar normalization. At ground weight it exchanges the two ground lines. This argument retains the shifted physical charges; it does not replace actual intertwiners by formal signs.

Insertions in $H$ are complex-linear and preserve both Fock branches. Their ground-line characters $\lambda_\pm:H\to\{\pm1\}$ coincide: any actual operator outside $H$ exchanges the lines, while the assumed linear $A$-action makes it commute with every operator in $H$. Write the common character as $\lambda$. The physical self-insertion gives

\[
\lambda(v)=e^{2\pi i(3n/4)}=(-1)^k.
\tag{5}
\]

For $w\in H\setminus\{0,v\}$, the action on $S$ has eigenvalues $\zeta,-\zeta$, each with multiplicity $12n$, where $\zeta^2=\sigma=(-1)^{q(w)}$. Indeed both its real trace and the real trace after multiplication by the source complex structure vanish, since the labels $w$ and $v+w$ are noncentral. Its dual has the same squared eigenvalue. Hence the full relative Fock trace is exactly

\[
\begin{aligned}
\operatorname{Tr}_{F_n}(w)
&=[t^n]\prod_{j\text{ odd},\,j>0}(1-\sigma t^{2j})^{12n}\\
&=[u^k]f(-\sigma u)^{12n}
=(-\sigma)^k A_n.
\end{aligned}
\tag{6}
\]

The dual branch gives the same trace. The relative action of $v$ on degree $n$ is $i^n=(-1)^k$ on either branch. Together with (5), its full action at weight $n$ is one. Thus the identity and $v$ each have full trace $2D_n$, whereas every other $w\in H$ has full trace $2\lambda(w)(-\sigma)^kA_n$.

## Character projection

Let $\chi$ be any selected magnetic character, so $\chi(v)=1$, and set $\eta=\chi^{-1}\lambda$ on $H$.

Suppose first that $n\equiv2\pmod4$, so $k$ is odd and $\eta(v)=-1$. Define the linear functional $\ell$ by $\eta(w)=(-1)^{\ell(w)}$. The form $q+\ell$ descends to the six-dimensional nondegenerate quotient $H/\langle v\rangle$, because $q(v)=\ell(v)=1$. Its Gauss sum is $\varepsilon8$ for some $\varepsilon\in\{\pm1\}$. Both excluded terms $w=0,v$ contribute one to the sum over $H$. Projection over all $256$ elements of $A$ therefore gives

\[
d_{v,\chi}(n)
=\frac{4D_n-2A_n(\varepsilon16-2)}{256}
=\frac{D_n+A_n}{64}-\varepsilon\frac{A_n}{8}.
\tag{7}
\]

Suppose instead that $n\equiv0\pmod4$. Then $k$ is even, $\eta(v)=1$, and (6) is simply $A_n$. Ordinary character orthogonality on $H$ gives

\[
d_{v,\chi}(n)
=\frac{4D_n+2A_n(128\delta_{\eta=1}-2)}{256}
=\frac{D_n-A_n}{64}+A_n\delta_{\eta=1}.
\tag{8}
\]

Here $\eta=1$ means trivial on all of $H$. These formulae include the factor of two from the two GSO branches and the two exceptional insertions. The operators outside $H$ contribute zero by (4).

For any positive integer $r$, the formal series $tf'/f$ is integral. Exact logarithmic differentiation shows

\[
[t^r]f(t)^{24r}
=24[t^r]\frac{tf'(t)}{f(t)}f(t)^{24r}
\in24\mathbb Z.
\tag{9}
\]

Applying this with $r=n$ and $r=k$ proves $24\mid D_n$ and $24\mid A_n$. In (7), $A_n/8$ is integral, and the two signs differ by $A_n/4\in6\mathbb Z$. Actual multiplicity integrality makes the common term $(D_n+A_n)/64$ integral. In (8), the two alternatives differ by the even integer $A_n$, and integrality similarly gives $(D_n-A_n)/64\in\mathbb Z$. Thus, at each fixed positive even $n$, all anisotropic fluxes have the same parity, independently of their actual coherent characters. Their number is $120$, so their total is even. Nonzero singular fluxes start at weight $3n/2>n$ and contribute nothing.

## Untwisted parity and conclusion

For completeness, the untwisted argument was independently checked as follows. Write the real fermions as $R_{16}\otimes M$, where $\dim M=3n$ is even, and choose an orthogonal complex structure $J_M$ on $M$. The actual transformation $T=I\otimes J_M$ commutes with $G$ and squares to central fermion parity. It therefore squares to one on the $G$-invariant Neveu–Schwarz Fock space, so its trace and dimension have the same parity at each grade. The spinor summand begins at $3n>n$ and is irrelevant here.

For $g=1,t$ and the $270$ lifts of nonzero singular labels, $gT$ has eigenvalues $\pm i$ with equal multiplicities $24n$. For the $240$ anisotropic lifts its eigenvalues are $\pm1$ with those multiplicities. Averaging the natural exterior Fock trace over $G$ gives

\[
\operatorname{Tr}(T\mid\mathrm{Fer}^G_n)
=\frac1{512}[q^n]\left(272f(q)^{24n}+240f(-q)^{24n}\right)
=D_n,
\tag{10}
\]

because $n$ is even. Equation (9) therefore proves that the untwisted contribution is even. Combined with (7)–(8), this proves critical evenness of every actual coherent magnetic extension in the stated all-even family. The independently supplied level-sixteen criterion gives $24\mid16\dim W_n$, hence $3\mid\dim W_n$, so

\[
\boxed{6\mid\dim W_n\qquad(n>0\text{ even}).}
\tag{11}
\]

This implies the required divisor $12/\gcd(12,n)$ for every even $n$. The argument does not assert that individual anisotropic flux multiplicities are even, nor that the full characters are independent of coherent choice. The complete saved audit was read back with all eleven equations checked; mathematical status is **conditional PASS**, with actual extension existence and its current algebra supplied by the separate gate.
