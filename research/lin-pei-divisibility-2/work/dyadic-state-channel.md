# Dyadic state channel and finite mode compression

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. Two actual constructions advance the dyadic comparison. First, integral generalized Zhu residues compress every finite balanced ordinary mode word to a state with the same action on every grade through a chosen cutoff. This proves equality of the physical state and ordinary mode orders at two as well as three, without asserting associativity of an unsaturated native presentation. Second, the quadratic and quartic coordinate states give ordinary words creating the first eight divided translates of the conformal vector. On the conformal-line branch with odd \(n\), these yield actual critical state operators with the full denominator \(12n\), on an explicitly described part of the critical grade.

No selected trace vanishing follows. Higher divided descendants remain outside the proved channel coverage, and an integral state representative is not itself a relation annihilating the Lin–Pei value.

## Integral composition on every old grade

Let \(M\) be the given integral vertex model over either prime-local DVR \(R\), and let \(W=\bigoplus_{r\ge0}W_r\) be a graded module on which the state modes act integrally. For a homogeneous state \(a\) of weight \(h_a\), set

\[
o_{q,m}(a)=a_{h_a+m-q-1},
\tag{1}
\]

and extend this notation linearly to inhomogeneous states. This operator has degree \(q-m\).

For nonnegative integers \(m,p,q\), define the actual integral state product

\[
\boxed{
a*_{m,p}^{q}b
=\sum_{i=0}^{p}(-1)^i\binom{m+q-p+i}{i}
\operatorname{Res}_z
\frac{(1+z)^{h_a+m}}{z^{m+q-p+i+1}}Y(a,z)b.
}
\tag{2}
\]

The generalized binomial coefficients are integers even when \(m+q-p\) is negative. The residue is a finite linear combination of actual state products. This is the formula of [Dong–Jiang, *Bimodules associated to vertex operator algebras*, arXiv:math/0601626v2, §2 and Lemma 4.1](https://arxiv.org/html/math/0601626v2). The following argument uses its integer mode calculation and does not import any integral bimodule-associativity theorem.

**Composition identity.** On every input grade \(W_r\) with \(r\le m\),

\[
\boxed{
o_{q,m}(a*_{m,p}^{q}b)
=o_{q,p}(a)o_{p,m}(b).
}
\tag{3}
\]

There is no restriction \(p\le m\) or \(p\le q\).

To prove (3), apply the mode Jacobi identity to each residue term in (2). Write \(A=m+q-p\). In the ordering with the \(b\)-mode acting first, collect the coefficient of

\[
a_{h_a-q+p-k-1}b_{h_b+m-p+k-1}.
\tag{4}
\]

Its coefficient is

\[
C_k=(-1)^k\sum_{i=0}^{\min(p,k)}
\binom{A+i}{i}\binom{-A-i-1}{k-i}.
\tag{5}
\]

For \(0\le k\le p\), this is the coefficient of \((-x)^k\) in

\[
\sum_{i\ge0}\binom{A+i}{i}x^i(1+x)^{-A-i-1}=1.
\tag{6}
\]

Consequently \(C_0=1\) and \(C_k=0\) for \(1\le k\le p\). For \(k>p\), the rightmost operator in (4) sends \(W_r\) to \(W_{r-m+p-k}=0\). In the reversed ordering, the rightmost modes after the same binomial convolution are \(a_{h_a+m+j}\), \(j\ge0\). They send \(W_r\) to \(W_{r-m-j-1}=0\). Only the \(k=0\) term remains, proving (3). Every coefficient and cancellation is integral.

## Explicit compression of an ordinary word

Fix a cutoff \(N\), and take a homogeneous balanced ordinary mode word

\[
X=a^s_{k_s}\cdots a^1_{k_1}.
\tag{7}
\]

Set

\[
p_0=N,\qquad
p_j=p_{j-1}+\operatorname{wt}(a^j)-k_j-1.
\tag{8}
\]

Balance means \(p_s=N\). If any \(p_j<0\), the word vanishes on every grade at most \(N\), because its corresponding intermediate grade on input \(W_r\) is \(r-N+p_j\). In this case the zero state is a representative.

Otherwise set

\[
b_1=a^1,\qquad
b_j=a^j*_{N,p_{j-1}}^{p_j}b_{j-1}
\quad(2\le j\le s).
\tag{9}
\]

The second input may be inhomogeneous. Applying (3) inductively shows that \(o_{p_j,N}(b_j)\) agrees with the first \(j\) factors of the word on every input grade through \(N\). Hence the final integral state satisfies

\[
\boxed{o(b_s)|_{\bigoplus_{r\le N}W_r}
=X|_{\bigoplus_{r\le N}W_r}.}
\tag{10}
\]

The construction is finite even when some intermediate \(p_j\) exceeds \(N\). For a finite linear combination of words, take the same linear combination of the representatives (9).

In particular, for the physical orders of [the higher-Zhu comparison](higher-zhu-relative-trace.md#the-first-divided-energy-operators-in-the-mode-order),

\[
\boxed{B_N^{\mathrm{mode}}=B_N\quad\text{at both two and three}.}
\tag{11}
\]

One inclusion follows from (10); the other follows because an ordinary zero mode is itself a balanced mode word. This upgrades only the finite physical comparison. It does not establish an integral associative native quotient at two or identify every divided coordinate operator with an ordinary word. Generic rationality and holomorphicity are unnecessary for (3)–(11).

## Quadratic and quartic conformal translation

Now work at two with central charge \(24n\). Use the supplied integral coordinate states

\[
u_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1,
\]

\[
v_4=\left(
\frac{L_{-2}^4}{24}
-\frac{L_{-4}L_{-2}^2}{4}
+\frac{L_{-4}^2}{8}
-\frac{L_{-8}}4
\right)\mathbf1.
\tag{12}
\]

Their integrality is supplied by the [dyadic coordinate construction](dyadic-radical-descent.md), not by division inside \(R\). Put \(T=L_{-1}\), so \(T^{(l)}\omega=L_{-l-2}\mathbf1\).

The quadratic first-mode identity gives

\[
(u_2)_1\omega
=2L_{-2}^2\mathbf1+(12n+1)L_{-4}\mathbf1.
\tag{13}
\]

Thus the ordinary word

\[
\boxed{W_2=\frac{(u_2)_1-2L_{-2}}{12n+1}}
\tag{14}
\]

satisfies \(W_2\omega=T^{(2)}\omega\), with an odd denominator.

There is a corresponding quartic word. The required finite mode values are

\[
\begin{aligned}
(v_4)_3\omega={}&
\frac{4n+1}{2}L_{-2}^3\mathbf1
-\frac{3(20n-1)}2L_{-4}L_{-2}\mathbf1\\
&+(84n+5)L_{-6}\mathbf1
+(1-12n)L_{-3}^2\mathbf1,\\
(u_2)_{-1}\omega={}&
\frac12L_{-2}^3\mathbf1
+\frac32L_{-4}L_{-2}\mathbf1
+12nL_{-6}\mathbf1
+L_{-3}^2\mathbf1.
\end{aligned}
\tag{15}
\]

These are universal identities in the four-dimensional PBW span of vacuum weight six. They follow by substituting (12) into the finite skew formula

\[
a_m\omega=\sum_{j\ge0}(-1)^{m+j+1}T^{(j)}L_{m+j-1}a
\tag{16}
\]

and using the Virasoro commutator with \(c=24n\). In the first line of (15), only \(L_2v_4,\ldots,L_6v_4\) can contribute; the possible vacuum term is killed by its positive translation. In the second line only the analogous terms through \(L_4u_2\) occur. Ordering negative modes yields exactly the four coefficients displayed. The calculation was also performed symbolically with the same commutator recursion, keeping \(n\) indeterminate; no VOA family was sampled.

Subtract \((4n+1)\) times the second identity from the first. The half-integral PBW coefficients cancel. Define

\[
\alpha_n=5+72n-48n^2\in R^\times.
\]

Since \(\alpha_n\) is odd, the ordinary word

\[
\boxed{
W_4=\frac{
(v_4)_3-(4n+1)(u_2)_{-1}
+36nL_{-4}+16nL_{-3}L_{-1}
}{\alpha_n}
}
\tag{17}
\]

is integral and satisfies

\[
W_4\omega=L_{-6}\mathbf1=T^{(4)}\omega.
\tag{18}
\]

Equation (18) is a state-specific identity. It does not identify \((v_4)_3\) with \(T^{(4)}\) on the entire module or settle the remaining general-mode coefficient lemma in [the quartic vacuum note](quartic-vacuum-model.md#the-remaining-fourth-coefficient-calculation).

## The first eight translation words

The first-mode formula

\[
(u_2)_1=T^{(2)}+\sum_{a\ge2}L_{-a}L_{a-2}
\tag{19}
\]

gives a finite ordinary representative for \(T^{(2)}\) on any fixed bounded range. In particular, put

\[
\mathcal D_2=(u_2)_1-\sum_{a=2}^{8}L_{-a}L_{a-2}.
\tag{20}
\]

It agrees with \(T^{(2)}\) on every grade at most six. In addition to (14), (17), define

\[
\begin{aligned}
W_0&=1,& W_1&=T,& W_3&=\tfrac13TW_2,\\
W_5&=\tfrac15TW_4,&
W_6&=\tfrac1{15}\mathcal D_2W_4,&
W_7&=\tfrac17TW_6.
\end{aligned}
\tag{21}
\]

All coefficients are dyadic units. The Hasse identities \(TT^{(l-1)}=lT^{(l)}\) and \(T^{(2)}T^{(4)}=15T^{(6)}\) prove

\[
\boxed{W_l\omega=T^{(l)}\omega\qquad(0\le l\le7).}
\tag{22}
\]

Each \(W_l\) is homogeneous of degree \(l\), built from ordinary modes of integral states. No general word \(W_8\), and no assertion for all \(l\), is supplied.

An integral replacement for the former factor \(L_0/2\) is also available. Define

\[
\Pi_2=(u_2)_3-L_{-1}L_1-L_{-2}L_2.
\tag{23}
\]

The accepted zero-mode formula for \(u_2\) shows that \(\Pi_2\) equals \(\binom{L_0}{2}\) on grades at most two. In particular,

\[
\boxed{\Pi_2\omega=\omega,\qquad\Pi_2\mathbf1=0.}
\tag{24}
\]

Its action on higher grades need not be that binomial operator. Only (24) is used below.

## A critical state channel with the quarter normalization

Assume now

\[
V_2=K\omega,\qquad n\text{ odd}.
\tag{25}
\]

The primitive conformal-line argument gives \(M_2=R\omega\) and \(M_1=0\). Put \(P=M_n\). For \(u\in P\), define

\[
C_7u=\frac1n\sum_{j=0}^{7}(-1)^jT^{(j)}(u_{j+1}\omega).
\tag{26}
\]

Terms with negative intermediate weight are zero. The finite divided Leibniz calculation used in [the ternary descendant channel](descendant-channel-descent.md#an-ordinary-creation-word-through-the-conformal-line), now truncated at seven, gives

\[
\boxed{
C_7u=\frac1n\sum_{l=0}^{7}(-1)^l\binom9{l+2}u_{l+1}T^{(l)}\omega.
}
\tag{27}
\]

Consequently the actual ordinary word

\[
\boxed{
A_u^{[7]}=\frac1n\sum_{l=0}^{7}(-1)^l\binom9{l+2}u_{l+1}W_l\Pi_2
}
\tag{28}
\]

has degree \(n-2\) and satisfies

\[
A_u^{[7]}\omega=C_7u,\qquad A_u^{[7]}\mathbf1=0.
\tag{29}
\]

Its adjoint is again a finite integral ordinary word: the mode-adjoint formula only introduces the supplied integral positive-coordinate transforms of its state labels. Since \(B(\omega,\omega)=12n\),

\[
\boxed{
A_u^{[7]}(A_v^{[7]})^\dagger|_P
=\frac{C_7u\,B(C_7v,-)}{12n}.
}
\tag{30}
\]

On an old grade \(m<n\), the intermediate grade is \(m-n+2\). Negative weight vanishes, grade one is zero, and grade zero is killed by (29). Therefore (30) vanishes on every old grade.

Applying the explicit compression (9), with cutoff \(N=n\), produces an integral state representative for each operator (30). This is a direct dyadic state construction. It uses neither the native algebra at two nor a perfect integral pairing.

In particular,

\[
\frac{B(C_7P,C_7P)}{12n}\subseteq R.
\tag{31}
\]

The denominator in (30) has two-adic valuation exactly two. The construction has therefore retained the full quarter normalization, rather than only its doubled parity value. The span of these rank-one operators is closed under composition through the pairing in (31); it is not asserted to be an ideal in the full critical state order.

## Exact extent of the descendant coverage

Full skew symmetry gives \(nu=\sum_{j\ge0}(-1)^jT^{(j)}(u_{j+1}\omega)\). Comparing with (26),

\[
u-C_7u\in\mathcal D_{\ge8}P,
\qquad
\mathcal D_{\ge8}P=
\sum_{j\ge8}T^{(j)}M_{n-j}.
\tag{32}
\]

Thus

\[
\boxed{P=C_7P+\mathcal D_{\ge8}P.}
\tag{33}
\]

No direct-sum decomposition or integral semisimplicity is asserted. Formula (33) identifies the remaining complement without assuming that ordinary translation generates all Hasse descendants.

The action is especially explicit on a translated Virasoro primary. Let \(a\) be primary of weight \(h\), and suppose \(u=T^{(r)}a\) has weight \(n=h+r\). The derivative formula gives

\[
(T^{(r)}a)_{j+1}\omega
=(-1)^r\binom{j+1}{r}a_{j+1-r}\omega.
\tag{34}
\]

For a primary, the only contributing terms in (26) are \(j=r\), using \(a_1\omega=ha\), and \(j=r-1\), using \(a_0\omega=(h-1)Ta\). Hence

\[
\boxed{
C_7(T^{(r)}a)=
\begin{cases}
T^{(r)}a,&0\le r\le7,\\
-\dfrac{8(h-1)}nT^{(8)}a,&r=8,\\
0,&r\ge9.
\end{cases}}
\tag{35}
\]

Thus the first eight primary translation levels have actual quarter-normalized state channels, while the next level has an explicit multiple-eight coefficient. This is a statement about arbitrary target fields, not a numerical check of a central-charge family. Generic Virasoro decompositions do not turn (35) into an integral decomposition of every \(M_n\).

## Remaining selected trace

The physical state-versus-mode uncertainty at two is removed by (11). Any further finite ordinary construction can now be compressed by an explicit integral residue procedure. This does not put all supplied divided coordinate distributions into that ordinary order.

The new dyadic channel (30) covers \(C_7P\), and (32) locates what it omits. Repeating its rank-one compositions stays in the same normalized pairing span; it does not provide another division by four. On an arbitrary weight-two space, the adjoint in (30) has additional nonconformal components, so the stated rank-one conclusion still requires (25).

Most importantly, the existence of these states does not make the selected identity a trace-zero class. No state relation with normalized trace \(n\dim V_n/12\) has been proved to vanish. A continuation must either create the remaining Hasse descendant channels while retaining their discriminant data and then control that specific scalar, or construct a different selected relation using the actual OPE. The universal proposition remains unresolved.
