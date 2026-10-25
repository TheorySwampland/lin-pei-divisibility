# Coordinate Poisson center and energy boundary

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. There are two new exact consequences of the coordinate-character construction. Every coordinate class \(\gamma_m\) is Poisson central even in the integral quotient, including its torsion. At three, an ordinary positive Virasoro operator consequently has a useful action on Poisson coinvariants, with an explicit formula on every divided-coordinate multiple of an arbitrary state. Separately, all the previously constructed positive-energy projectors are actual \(C_2\)-states. Their physical zero-mode values therefore cannot be identified with the divided-coordinate \(C_2\)-classes.

These statements use arbitrary nonconformal states of the target VOA. They preserve the selected model, and do not change its rescaling exponent or discriminant. They do not establish eventual vanishing of the Frobenius tower. The companion [positive Hasse defect](positive-hasse-c2-defect.md) gives a stronger obstruction to automatically descending the full positive-coordinate action to this quotient.

## The selected quotient

Retain the DVR \(R\), uniformizer \(\pi\), selected strong-word model \(M\), and actual coordinate hull \(H\). Put

\[
A=H/C_2(H),
\qquad C_2(H)=\operatorname{span}_R\{a_{-j}b:j\ge2\}.
\tag{1}
\]

The integral commutator and iterate identities give the commutative product \([a][b]=[a_{-1}b]\) and the well-defined zero-mode operation

\[
\{[a],[b]\}=[a_0b].
\tag{2}
\]

This operation satisfies the skewsymmetry, Jacobi, and Leibniz identities modulo \(C_2(H)\). At three it is the usual Poisson bracket. At two, the arguments below use these integral identities and do not infer alternation from skewsymmetry by cancelling two. The all-negative definition in (1) is retained at both bad primes.

The [coordinate Frobenius theorem](coordinate-frobenius-tower.md) supplies the actual classes

\[
q_m=(-1)^m[t^m]U(z+t/z)\mathbf1,
\qquad \gamma_m=[q_m],
\qquad
\gamma_i\gamma_j=\binom{i+j}{i}\gamma_{i+j},
\tag{3}
\]

and a surjection

\[
\Gamma_R(x)[y_1,\ldots,y_s]/(y_i^{L_i})
\twoheadrightarrow A,
\qquad x^{[m]}\longmapsto\gamma_m.
\tag{4}
\]

Write \(C\subseteq A\) for the actual image of \(\Gamma_R(x)\). In particular, the bounded monomials

\[
u_\alpha=\prod_i[y_i]^{\alpha_i},
\qquad 0\le\alpha_i<L_i,
\tag{5}
\]

generate \(A\) as a \(C\)-module. Their weights are at most \(W=\sum_i(L_i-1)\operatorname{wt}(y_i)\).

## Integral Poisson centrality

Work over a finite universal nilpotent parameter ring, as in the [negative-coordinate quotient theorem](negative-coordinate-c2-character.md). Negative covariance has the form

\[
U(g)Y(a,z)b
=Y(A_g(z)a,f_g(z))U(g)b.
\tag{6}
\]

For a negative coordinate \(f(z)=z+a_0+\sum_{j\ge1}a_jz^{-j}\), its centered positive coordinate is \(f(z+t)-f(z)\). The translation coefficient \(a_0\) disappears from this difference. Its linear coefficient is \(1+O(z^{-2})\), and every higher positive jet starts at still smaller powers of \(z\). Hence the state transform in (6) satisfies the stronger bound

\[
A_g(z)a=a+O(z^{-2}).
\tag{7}
\]

There is no \(z^{-1}\)-term. The same statement holds for the inverse convention, since the inverse of a negative coordinate has the same shape.

Take the coefficient of \(z^{-1}\) in (6). Modes with index at least one cannot contribute, because all coordinate corrections have nonpositive powers of \(z\). Modes with index at most \(-2\) land in \(C_2(H)\). The possible mode \(-1\) would require a \(z^{-1}\)-coefficient in (7), which is zero. Thus the only surviving term in the quotient is the mode zero with its untransformed coefficient:

\[
[U(g)(a_0b)]=[a_0U(g)b].
\tag{8}
\]

All coefficient extractions are finite by the nilpotent Laurent bound established in the cited theorem. Setting \(b=\mathbf1\), using \(a_0\mathbf1=0\), and extracting a distribution coefficient gives

\[
\boxed{a_0(D\mathbf1)\in C_2(H)
\quad(a\in H,\ D\in\operatorname{Dist}(G_-)).}
\tag{9}
\]

Consequently

\[
\boxed{\{A,C\}=0,\qquad \{[a],\gamma_m\}=0.}
\tag{10}
\]

This includes every nonconformal input \(a\). It is stronger than multiplying the desired identity by \(m!\) and using \(m!\gamma_m=[\omega]^m\): the latter would leave precisely the possible torsion in doubt, while (9) is integral before reduction.

## Finite Poisson bracket module

Let

\[
\mathcal B=\operatorname{span}_R\{\{a,b\}:a,b\in A\}\subseteq A.
\tag{11}
\]

Poisson centrality makes this a \(C\)-submodule. Using (5) and the Leibniz identity,

\[
\boxed{
\mathcal B=
\sum_{\alpha,\beta}C\,\{u_\alpha,u_\beta\}.}
\tag{12}
\]

Thus the entire bracket span is generated over the same divided-coordinate image by finitely many actual brackets, of weights at most \(2W-1\) when nonzero. This bound does not bound their coordinate multiples, whose weights can be arbitrarily high.

The Poisson coinvariant space

\[
P=A/\mathcal B
\tag{13}
\]

is therefore a finite \(C\)-module. It is a module quotient, not in general an algebra quotient: a span of Poisson brackets need not be an ordinary ideal. Its coordinate kernel may be larger than the kernel in \(A\). Vanishing of a \(\gamma_m\) in \(P\) would not by itself prove the required membership in \(C_2(H)+\pi H\).

## A positive operator that genuinely descends at three

Now take residue characteristic three and work in \(\overline H=H/\pi H\). Write \(\overline P\) for

\[
\overline P=
\overline H\Big/
\left(C_2(\overline H)+
\operatorname{span}_k\{a_0b:a,b\in\overline H\}\right).
\tag{14}
\]

For homogeneous \(a\) of weight \(h\), the integral Virasoro commutator gives the following exact defects modulo \(C_2(H)\):

\[
\begin{aligned}
[L_2(a_{-2}b)]
&=(3h-1)[a_0b]+3[(L_1a)_{-1}b],\\
[L_2(a_{-3}b)]&=3h[a_{-1}b],\\
[L_2(a_{-j}b)]&=0\qquad(j\ge4).
\end{aligned}
\tag{15}
\]

Terms \(a_{-j}L_2b\) belong to \(C_2(H)\). For example, in the first line the four possible commutator terms are \((Ta)_1b=-a_0b\), \(3h a_0b\), \(3(L_1a)_{-1}b\), and \((L_2a)_{-2}b\), proving the formula.

Likewise

\[
\begin{aligned}
L_2(a_0b)
={}&(L_2a)_0b+a_0L_2b\\
&+3(h-1)a_2b+3(L_1a)_1b.
\end{aligned}
\tag{16}
\]

After reduction, (15) lands in the bracket span and (16) preserves that span. Hence \(L_2\) acts on the actual quotient \(\overline P\). No rescaling to make the Poisson bracket vanish has been imposed. The ordinary operators \(L_0\) and \(L_{-2}\) also descend: weight preserves the relation space, and \(L_{-2}\) is multiplication by the central class \(\gamma_1\).

At three, the actual states \(w_m=L_{-2}^m\mathbf1/m!\) exist in \(H\), and their classes are \(\gamma_m\). The divided commutator identity is

\[
\left[L_2,\frac{L_{-2}^m}{m!}\right]
=\frac{L_{-2}^{m-1}}{(m-1)!}
\bigl(4L_0+c/2+4(m-1)\bigr).
\tag{17}
\]

It follows either by summing the \(m\) commutators or by induction; \([L_0,L_{-2}]=2L_{-2}\). The negative divided operator acts as multiplication by \(\gamma_m\) on the quotient, by the coordinate-character theorem. Therefore, for every homogeneous class \(v\in\overline P\) of weight \(h\),

\[
\boxed{
L_2(\gamma_m v)
=\gamma_m L_2v+(h+m-1)\gamma_{m-1}v
\quad(m\ge1).}
\tag{18}
\]

Here \(c=24n\), so \(c/2=0\) in \(k\), and \(4=1\). Formula (18) is an all-weight identity involving arbitrary nonconformal classes \(v\), not only the vacuum Virasoro subspace. In particular,

\[
L_2\gamma_m=(m-1)\gamma_{m-1}
\quad\text{in }\overline P.
\tag{19}
\]

This provides a genuine descended ordinary positive operation. It does not identify a descended positive divided-power operation. The coefficient in (18) is reduced modulo three, so the ordinary operation alone has gaps at every residue class \(m\equiv1-h\pmod3\); it supplies no automatic propagation through all Frobenius heights. Moreover, (14) has already discarded the bracket span, whose vanishing is not the requested \(C_2\)-vanishing. Both distinctions must be retained in a proposed Cartier construction.

## Every positive-energy projector is a C2 state

There is a separate exact consequence involving the [integral critical projector construction](selected-scalar-channel.md). For \(N\ge1\), that construction defines

\[
P_N(z)=\sum_{j=0}^{N}(-1)^j\binom{2N+2}{j}z^j,
\qquad
g_N(x)=x+t\frac{(1+x)P_N(1+x)}{x^{2N+2}},
\tag{20}
\]

over \(R[t]/(t^{N+1})\). Its correction has powers only \(x^{-j}\) with \(N+1\le j\le2N+2\). In particular, the coefficient of \(x^{-1}\) is zero.

The coordinate character depends only on that coefficient. Consequently

\[
[U(g_N)\mathbf1]=1\quad\text{in }A\otimes_RR[t]/(t^{N+1}).
\tag{21}
\]

For the actual interpolation states

\[
E_{N,k}=[t^k]U(g_N)\mathbf1,
\qquad 1\le k\le N,
\tag{22}
\]

we therefore have

\[
\boxed{E_{N,k}\in C_2(H)\quad(1\le k\le N).}
\tag{23}
\]

This is integral membership, not merely a reduced or saturated relation. The projector theorem supplies their simultaneous physical zero-mode values

\[
o(E_{N,k})|_{H_j}=\binom jk I_{H_j}
\qquad(0\le j\le N).
\tag{24}
\]

In particular \(E_N=E_{N,N}\in C_2(H)\) acts as the identity on \(H_N\) and as zero on all previous grades. More generally, for \(1\le m\le N\), the state

\[
E_{m\mid N}=
\sum_{k=m}^{N}(-1)^{k-m}\binom{k}{m}E_{N,k}
\in C_2(H)
\tag{25}
\]

acts as the individual grade-\(m\) projector through that cutoff. The corresponding vacuum projector belongs to \(\mathbf1+C_2(H)\).

Thus the exact positive-grade scalar operators are already represented by literal \(C_2\)-boundaries. Their binomial values do not make them elements of the divided-coordinate image \(C\) in any meaningful evaluation sense: their classes in \(A\) are zero. When \(H_N\ne0\), the simultaneous physical zero-mode action through grade \(N\) cannot factor through \(A\), since it sends the state in (23) to the nonzero grade projector.

This is compatible with the usual filtered relation between \(C_2\) and Zhu constructions. A \(C_2\)-state need not vanish in a Zhu quotient, whose relations contain lower-weight corrections. Any argument transferring the finite-cutoff energy operators to the Frobenius tower must explicitly retain those corrections or its torsion presentation data. The \(C_2\)-class alone loses the operator.

## Remaining annihilator problem

Equation (9) is a new actual product relation against every nonconformal input, and (18) describes a positive operator after precisely stated additional coinvariants. Neither relation puts \(q_{p^r}\) into \(C_2(H)+\pi H\) at high heights. The full target's nonconformal \(C_2\)-witnesses remain necessary for that annihilator statement.

The sharp positive-Hasse calculation in the companion note shows why simply applying arbitrary positive distributions to those witnesses is not a valid descent: their boundary defect recovers every positive \(C_2\)-class, including the tower itself. The energy construction gives the converse separation at the level of physical actions: exact scalar information can lie wholly inside \(C_2(H)\). A useful next operation must control both the explicit boundary correction and the actual nonconformal relation space. No eventual Frobenius vanishing or special-fiber \(C_2\)-cofiniteness is proved here.
