# Gaussian glue model

## Result and scope

The missing parity identified in this model is now resolved by the [current-orbit theorem](gaussian-current-orbit.md): every displayed graph seed with nonzero \(J\) satisfies \(48\mid P_L(0)\), for all \(s\ge t\). The structural and exact shell formulas below remain useful; their original parity question is no longer open in this family.

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(\nu\) be a fixed-point-free isometry of order four. Suppose its minus-one lattice is

\[
N=L\cap\ker(\nu+1)=\sqrt2J,
\]

where \(J\) is even unimodular of rank \(t\). Write

\[
M=L\cap N_{\mathbb R}^{\perp},\qquad
\operatorname{rank}M=2s,\qquad
\iota=\nu|_M,\qquad \iota^2=-1.
\tag{1}
\]

Thus \(t+2s=24n\). Put \(\pi=1-\iota\) and \(D=\pi M^*\). The actual discriminant gluing gives

\[
\pi M\subset D\subset M,\qquad
[M:D]=2^{s-t},\qquad
D/\pi M\cong J/2J.
\tag{2}
\]

In particular \(s\ge t\), and equality is equivalent to \(D=M\). After an explicitly described orthogonal rotation, the lattice is

\[
\boxed{
L\cong\frac1{\sqrt2}
\left\{(x,u)\in J\perp D:
u+\pi M=f(x+2J)\right\},
}
\tag{3}
\]

where \(f\) is an isometry of finite quadratic spaces over \(\mathbb F_2\). The formulas below describe every such actual gluing and give its exact shell count. They reduce the missing modulo-sixteen statement to a parity of actual coset counts; they do not prove that parity vanishes for every Gaussian complement.

The case \(t=s=24\), \(n=3\), has \(J\) a Niemeier lattice and \(D=M\). The final section specializes the remaining parity test to this case.

## Discriminant and defect

For an even lattice \(Q\), use the discriminant quadratic form

\[
A_Q=Q^*/Q,\qquad q_Q(v+Q)=v^2\pmod{2\mathbb Z}.
\]

Both \(N\) and \(M\) are primitive in \(L\). The quotient \(L/(N\perp M)\) is a graph of a discriminant anti-isometry

\[
\phi:A_N\longrightarrow A_M.
\tag{4}
\]

For completeness, primitiveness makes each graph projection injective. The determinant identity for the unimodular overlattice gives that the square of the graph order is \(|A_N||A_M|\). Since its order is at most either factor, both projections must be bijective. Evenness says exactly that the graph is isotropic, which gives (4).

As \(N=\sqrt2J\),

\[
N^*=J/\sqrt2,\qquad A_N\cong J/2J,
\qquad |A_N|=2^t.
\]

Its discriminant form takes integral values modulo two. Consequently \(A_M\) has exponent two, \(\det M=2^t\), and the norms in \(M^*\) are integers.

The action of \(-1\) on \(A_N\) is trivial. Equivariance of the actual graph (4) therefore makes \(\iota\) trivial on \(A_M\). Equivalently,

\[
(1-\iota)M^*\subset M.
\]

This proves \(D\subset M\); the other inclusion \(\pi M\subset D\) follows from \(M\subset M^*\). Since \(\pi^*\pi=2\) and the real dimension of \(M\) is \(2s\), its real determinant is \(2^s\). Therefore

\[
[M:D]
=\frac{\operatorname{covol}(\pi M^*)}{\operatorname{covol}(M)}
=\frac{2^s}{\det M}=2^{s-t}.
\tag{5}
\]

Multiplication by \(\pi\) identifies \(A_M\) with \(D/\pi M\). Define

\[
q_J(x+2J)=x^2/2\pmod2,\qquad
q_D(u+\pi M)=u^2/2\pmod2.
\tag{6}
\]

For \(u=\pi v\in D\) and \(m\in M\), one has \((u,\pi m)=2(v,m)\in2\mathbb Z\) and \((\pi m)^2=2m^2\in4\mathbb Z\), so \(q_D\) is well defined. The preceding discriminant identification makes these nondegenerate quadratic spaces of dimension \(t\) over \(\mathbb F_2\). Their values are integers modulo two, where negation is trivial; thus the anti-isometry (4) becomes the isometry \(f\) in (3).

When \(s>t\), the domain of \(q_D\) here is \(D/\pi M\). No quadratic form on all of \(M/\pi M\) is asserted. When \(s=t\), equation (5) gives \(D=M\), and that larger notation is valid.

## Rotation and global gluing

Let

\[
\rho=\pi/\sqrt2.
\]

This is an orthogonal transformation of the real space of \(M\), commuting with \(\iota\). Apply \(\mathrm{id}_{N_{\mathbb R}}\perp\rho\) to the original graph lattice. A vector \(x/\sqrt2+v\in N^*\perp M^*\) becomes

\[
\frac1{\sqrt2}(x,\pi v).
\]

Its glue condition is precisely (3). The forms on \(J\) and \(D\subset M\) in that formula are their original forms, followed by the one common scaling \(1/\sqrt2\). In particular the Gaussian orthogonal complement in the displayed model is \(\pi M/\sqrt2=\rho M\), which is isometric to the original \(M\).

Conversely, start with an even unimodular \(J\), an even lattice \(M\) with an orthogonal \(\iota^2=-1\), and an anti-isometry (4), with \(\iota\) acting trivially on \(A_M\). The inverse image of its graph in \(N^*\perp M^*\) is an even unimodular lattice. The isometry \((-1,\iota)\) preserves it, is fixed-point-free, and has order four when \(M\ne0\). Its minus-one lattice and Gaussian complement are exactly \(N\) and \(M\): the graph condition forces the other discriminant coordinate to vanish when either real coordinate vanishes.

For fixed \(J\) and fixed Gaussian lattice \((M,\iota)\), two glues \(f,f'\) give isomorphic marked pairs \((L,\nu)\) exactly when

\[
f'=\overline c\circ f\circ\overline a^{-1}
\tag{7}
\]

for \(a\in O(J)\) and \(c\in C_{O(M)}(\iota)\), with bars denoting their induced quotient actions. Every isomorphism of marked pairs preserves the two real eigenspaces and restricts to such \(a,c\), proving necessity; the same maps extend across the graph, proving sufficiency. Different marked pairs may have isometric underlying lattices, so (7) is a classification with the specified order-four isometry retained.

## Actual lift and type

This gluing does produce a standard lift of order four. For \(\lambda=v_N+v_M\in L\), \(v_N\in J/\sqrt2\) has integral norm, and

\[
(\lambda,\nu^2\lambda)=v_N^2-v_M^2
=2v_N^2-\lambda^2\in2\mathbb Z.
\]

The standard-lift order criterion in [Gemünden–Keller, Corollary 3.4](https://arxiv.org/html/1802.10581v1) therefore gives order four. The twisted conformal weight, with zero fixed space, is

\[
\rho_{\widehat\nu}=\frac{t}{16}+\frac{3s}{32}.
\]

Thus type zero requires and is equivalent to

\[
2t+3s\equiv0\pmod8.
\tag{8}
\]

Using \(t+2s=24n\), this is \(t\equiv8n\pmod{16}\); for odd \(n\), it is \(t\equiv8\pmod{16}\). The graph construction alone does not impose this congruence. In the equality case \(t=s=8n\), it holds automatically.

## Exact shell convolution

For \(a\in J/2J\), define

\[
\begin{aligned}
j_a(r)&=\#\{x\in a+2J:x^2=2r\},\\
g_{f(a)}(s)&=\#\{u\in f(a)+\pi M:u^2=2s\}.
\end{aligned}
\]

The second coset lies in \(D\). If \(a_m(L)=|L_{2m}|\), formula (3) gives the exact finite sum

\[
\boxed{
a_m(L)=\sum_{a\in J/2J}
\sum_{\substack{r,s\ge0\\r+s=2m}}
j_a(r)g_{f(a)}(s).
}
\tag{9}
\]

Equivalently, with \(\Theta_X(\tau)=\sum_{x\in X}e^{\pi i\tau x^2}\),

\[
\Theta_L(\tau)=
\sum_{a\in J/2J}
\Theta_{a+2J}(\tau/2)
\Theta_{f(a)+\pi M}(\tau/2).
\tag{10}
\]

The finite quadratic condition forces \(r\equiv s\pmod2\), so the total exponent in (10) is integral.

Each positive \(j_a(r)\) is even: opposite vectors stay in the same coset. Each positive \(g_{f(a)}(s)\) is divisible by four: the Gaussian units \(1,\iota,-1,-\iota\) stay in the same coset and act freely on nonzero vectors. Indeed \((\iota-1)u=-\pi u\in\pi M\) because \(u\in D\subset M\).

For positive \(r,s\), set

\[
\alpha_a(r)=j_a(r)/2,\qquad
\beta_{f(a)}(s)=g_{f(a)}(s)/4,
\]

and define the actual integer

\[
S_m(f)=\sum_{a\in J/2J}
\sum_{\substack{r,s>0\\r+s=2m}}
\alpha_a(r)\beta_{f(a)}(s).
\tag{11}
\]

The stratum \(x=0\) in (3) is the rotated copy \(\rho M\), so it contributes \(a_m(M)\). The stratum \(u=0\) is \(\sqrt2J\), whose shell indices are even. Consequently, for every positive odd \(m\),

\[
\boxed{a_m(L)=a_m(M)+8S_m(f).}
\tag{12}
\]

This separates the exact available orbit factors: the mixed stratum has a free action of order eight, while the pure Gaussian stratum has the unit action of order four. In particular \(a_m(L)\equiv a_m(M)\pmod8\). Neither these actions nor (12) supply an extra factor of two automatically.

## Rank-72 parity target

For \(t=s=24\), the [finite shell filter at \(n=3\)](lattice-shell-parity.md#small-parameter) gives

\[
P_L(0)\equiv a_3(L)+4a_1(L)\pmod{16}.
\]

Substituting (12) gives an exact remaining test in the Gaussian lattice and its actual glue:

\[
\boxed{
P_L(0)\equiv a_3(M)+4a_1(M)+8S_3(f)\pmod{16}.
}
\tag{13}
\]

Since \(24\mid P_L(0)\), divisibility by 48 is equivalent to the vanishing of the right side modulo sixteen. The [square-parity criterion](lattice-square-parity.md) then gives the corresponding stronger factor twelve for the actual type-zero standard-lift orbifold.

The Gaussian unit action gives \(4\mid a_1(M)\), so its term in (13) vanishes modulo sixteen. Reducing the remaining congruence modulo eight, using \(24\mid P_L(0)\), also forces \(8\mid a_3(M)\). Thus the exact remaining test is the single parity

\[
\boxed{
48\mid P_L(0)
\quad\Longleftrightarrow\quad
\frac{a_3(M)}8+S_3(f)\equiv0\pmod2.
}
\tag{14}
\]

The divisibility \(8\mid a_3(M)\) follows once one admissible gluing exists; no division by an unproved factor is made.

Equation (13) uses finite shell counts from actual positive definite lattices. No uniform divisibility by eight of Gaussian coset shells in rank 48 has been established here, and no universal vanishing of (13) is claimed.

## Independent review

The `gaussian_glue_review` agent and its independent `gaussian_equality` reviewer checked the defect index, quadratic quotient, orthogonal rotation, converse gluing, marked-pair classification and exact odd-shell identity. The supervising arithmetic agent independently passed the assembled note. The fresh `gaussian_model_whole_review` agent and its independent glue auditor passed the whole proof, including source checks for the lift order and type; the whole reviewer also separately passed the single-parity corollary (14). Final review status: **PASS**.
