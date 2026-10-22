# Critical transition state

Status: an explicit integral OPE state realizes every pairing-defined rank-one operator on the critical grade and vanishes on all lower grades. It belongs to the enlarged higher-Zhu transition kernel at both primes. Its image gives a discriminant bound on the transition cokernel. No quadratic vanishing is asserted.

## Setup

Let \(V\) be in the specified strongly rational holomorphic class with central charge \(24n\), \(n\ge1\). Let \(M\) be its supplied coordinate hull over a characteristic-zero DVR \(R\) at two or three, with fraction field \(K\). Every \(M_h\) is finite free, the normalized invariant bilinear form \(B\) is integral and generically nondegenerate, and the divided operators \(L_1^k/k!\) preserve \(M\). Neither unitarity nor a perfect integral pairing is assumed.

Use the notation of [the higher-Zhu transition construction](higher-zhu-relative-trace.md):

\[
A_N^{\mathrm{pres}}=M/O_N^{\mathrm{pres}},\qquad
K_N=\ker(A_N^{\mathrm{pres}}\to A_{N-1}^{\mathrm{pres}}),
\]

\[
B_N=\operatorname{im}\left(A_N^{\mathrm{pres}}
\longrightarrow\bigoplus_{m=0}^N\operatorname{End}_R(M_m)\right),
\qquad I_N=\ker(B_N\to B_{N-1}).
\tag{1}
\]

Here \(B_N\) is the associative physical state order. At residue two, no associativity assertion about the unsaturated presentation \(A_N^{\mathrm{pres}}\) is needed. All maps below are defined on its underlying module and verified through actual modes.

## Integral state and direct mode calculation

For \(u,v\in M_n\), put

\[
\iota_n(v)=(-1)^n e^{L_1}v
=(-1)^n\sum_{k\ge0}\frac{L_1^kv}{k!},
\]

\[
\boxed{\quad
S_n(u,v)=\operatorname{Res}_z
\frac{(1+z)^{2n}}{z^{2n+1}}
Y(u,z)\iota_n(v).
\quad}
\tag{2}
\]

The sum in \(\iota_n(v)\) is finite because \(L_1\) lowers conformal weight. The state is integral by divided-coordinate stability and mode closure. More explicitly,

\[
S_n(u,v)=(-1)^n
\sum_{k\ge0}\sum_{i=0}^{2n}
\binom{2n}{i}
u_{i-2n-1}\frac{L_1^kv}{k!}.
\tag{3}
\]

The second input in (2) is generally inhomogeneous; the following calculation treats each homogeneous component separately. For \(a\in V_h\), define

\[
T_n(u,a)=\operatorname{Res}_z
\frac{(1+z)^{2n}}{z^{2n+1}}Y(u,z)a.
\]

The zero mode of an inhomogeneous state means the sum of the ordinary zero modes of its homogeneous components. The mode Jacobi identity gives

\[
(u_p a)_q
=\sum_{j\ge0}(-1)^j\binom pj
\left(u_{p-j}a_{q+j}-(-1)^p a_{p+q-j}u_j\right).
\tag{4}
\]

In the \(i\)-th term of \(T_n(u,a)\), insert
\(p=i-2n-1\) and \(q=h+3n-i-1\). Summing the two orderings in (4) yields

\[
\boxed{\quad
o(T_n(u,a))
=\sum_{j\ge0}\binom{2n+j}{2n}
\left(
u_{-1-j}a_{h+n+j-1}
+a_{h-n-2-j}u_{2n+j}
\right).
\quad}
\tag{5}
\]

The two coefficient convolutions follow respectively from

\[
\sum_{i=0}^{2n}\binom{2n}{i}
x^{2n-i}(1-x)^{i-2n-1}
=(1-x)^{-2n-1},
\]

\[
\sum_{i=0}^{2n}(-1)^i\binom{2n}{i}
(1-x)^{i-2n-1}
=x^{2n}(1-x)^{-2n-1}.
\tag{6}
\]

Thus the second ordering has no contribution with rightmost mode index below \(2n\). These are integer identities; (5) uses no division by two or three. Its sums are locally finite on every vector.

On \(V_m\), the rightmost operators in the first and second terms of (5) land respectively in

\[
V_{m-n-j},\qquad V_{m-n-j-1}.
\tag{7}
\]

For \(m\le n\), all terms therefore vanish except the first ordering with \(m=n\), \(j=0\). Consequently

\[
o(T_n(u,a))|_{V_m}=0\quad(m<n),\qquad
o(T_n(u,a))|_{V_n}=u_{-1}a_{h+n-1}|_{V_n}.
\tag{8}
\]

Apply (8) to each homogeneous state \(L_1^kv/k!\), whose weight is \(h=n-k\). The resulting annihilation operator is

\[
q_v=(-1)^n\sum_{k\ge0}
\left(\frac{L_1^kv}{k!}\right)_{2n-k-1}.
\tag{9}
\]

Invariance of \(B\), with the opposite field \(Y(e^{zL_1}(-z^{-2})^{L_0}v,z^{-1})\), gives

\[
q_vw=B(v,w)\mathbf1\qquad(w\in V_n).
\tag{10}
\]

Both sides are integral for \(v,w\in M_n\), so their characteristic-zero equality is also an equality in the lattice. Since \(u_{-1}\mathbf1=u\), this proves

\[
\boxed{\quad
o(S_n(u,v))|_{M_m}
=\begin{cases}
0,&m<n,\\
u\,B(v,-),&m=n.
\end{cases}
\quad}
\tag{11}
\]

Formula (2) is also the product \(u*_{n,0}^{\,n}\iota_n(v)\) of [Dong–Jiang, *Bimodules associated to vertex operator algebras*, §§2–4, Proposition 3.4 and Lemma 4.1](https://arxiv.org/html/math/0601626v2). The direct proof (4)–(11) establishes the integral physical statement independently of an integral bimodule-associativity theorem.

## Actual transition class

For homogeneous \(a\in M_h\), the enlarged presentation uses

\[
C_{N,t}(a,b)=\operatorname{Res}_z
\frac{(1+z)^{h+N}}{z^{2N+2+t}}Y(a,z)b,
\qquad t\ge0.
\tag{12}
\]

The second input may be inhomogeneous, by linearity. Combining the two denominators gives the exact state identity

\[
\boxed{\quad
S_n(u,v)
=C_{n-1,1}(u,\iota_n(v))
+C_{n-1,0}(u,\iota_n(v)).
\quad}
\tag{13}
\]

Indeed, their common numerator is \((1+z)^{2n-1}(1+z)\). Thus \(S_n(u,v)\in O_{n-1}^{\mathrm{pres}}\), and (2) induces an integral map

\[
M_n\otimes_RM_n\longrightarrow K_n.
\tag{14}
\]

Define

\[
j_n:M_n\longrightarrow M_n^\vee,\qquad j_n(v)=B(v,-),
\qquad
\mathcal T_n=M_n\otimes_Rj_n(M_n)
\subseteq\operatorname{End}_R(M_n).
\tag{15}
\]

It is a possibly nonunital algebra: for \(A_{u,v}=u\otimes j_n(v)\),

\[
A_{u,v}A_{u',v'}=B(v,u')A_{u,v'}.
\tag{16}
\]

Equations (11) and (13) give the integral inclusion

\[
\boxed{\quad
\mathcal T_n\subseteq\operatorname{im}(K_n\to I_n)
\subseteq I_n\subseteq\operatorname{End}_R(M_n).
\quad}
\tag{17}
\]

This places the pairing-defined vacuum-factorized operators in the critical **state** order, not merely in the order generated by balanced mode words. It holds at both primes under the same coordinate-hull hypotheses.

## Coevaluation and discriminant bound

If \(M_n=0\), all assertions in this section are trivial. Otherwise choose a basis \(e_i\), let \(G=(B(e_i,e_j))\), and let

\[
e^i=\sum_j(G^{-1})_{ij}e_j\in M_n\otimes_RK.
\]

The generic coevaluation tensor and its state image are

\[
\operatorname{coev}_B=\sum_i e_i\otimes e^i,
\qquad
c_n=\sum_iS_n(e_i,e^i).
\tag{18}
\]

Both are basis independent. By (11), \(c_n\) acts as the identity on \(V_n\) and by zero on lower grades; the individual \(S_n(e_i,e^j)\) act as the critical matrix units.

Put

\[
\mathfrak d_n=\operatorname{Ann}_R(M_n^\vee/j_n(M_n)).
\tag{19}
\]

In the chosen basis \(\mathcal T_n=\operatorname{Mat}_D(R)G\), where \(D=\operatorname{rank}M_n\). Therefore, for \(r\in R\),

\[
\begin{aligned}
r\operatorname{coev}_B\in M_n\otimes_RM_n
&\Longleftrightarrow rG^{-1}\in\operatorname{Mat}_D(R)\\
&\Longleftrightarrow rI\in\mathcal T_n\\
&\Longleftrightarrow r\in\mathfrak d_n.
\end{aligned}
\tag{20}
\]

If the Smith exponents of \(G\) are \(a_i\), then \(\mathfrak d_n=(\pi^{\max_i a_i})\). The same matrix calculation gives \(\mathfrak d_n\operatorname{End}_R(M_n)\subseteq\mathcal T_n\). Combining this with (17) proves

\[
\boxed{\quad
\mathfrak d_n\operatorname{End}_R(M_n)
\subseteq\operatorname{im}(K_n\to I_n),\qquad
\mathfrak d_n\operatorname{coker}(K_n\to I_n)=0.
\quad}
\tag{21}
\]

In particular, if \(j_n\) is perfect, the integral state \(c_n\) realizes the raw critical identity and (17) is the full matrix order.

The converse distinction is essential. Equation (20) characterizes integrality of the **coevaluation input tensor**, equivalently membership of the identity in the specified factorized lattice \(\mathcal T_n\). It does not prove that the resulting state \(c_n\) can be integral only in that case: its state image could lie in \(M\) through cancellations not visible in the input lattice. Nor does it exclude another integral state realizing the same critical identity. The bound (21) requires neither converse.

The construction supplies an actual OPE-to-operator comparison and a quantitative integral obstruction. It does not make the transition class a quadratic null class or establish the Lin–Pei divisibility.

The subsequent [full-field transition relation](critical-quotient-relation.md) strengthens (17) to equality with the physical presentation-kernel image. Every generalized circle has an explicit critical rank-one formula, and the states above give a canonical module section. The remaining full state-order quotient is exactly the presentation-torsion transition cokernel, acting faithfully on the discriminant.
