# Full coordinate transport of the Gram filtration

The full positive-coordinate action need not preserve the original integral Gram filtration, and it can also fail to preserve its reduced Jantzen flag. An explicit dyadic obstruction already occurs between weight-nine and weight-five words in the original stress vector. There is nevertheless a uniform finite-jet correction, and the original flag is stable under the first Frobenius kernel of every finite coordinate-jet group.

For a coordinate coefficient lowering weight by \(d\), the adjoint denominator divides
\[
D_d=\left\lfloor\frac d2\right\rfloor!.
\tag{1}
\]
Thus its loss of pairing depth is at most \(v_\pi(D_d)\). This includes the ramification factor \(v_\pi(p)\); it is not a bound measured only in powers of \(p\). The first possible loss occurs at weight drop four at two and weight drop six at three. Both bounds are attained by actual coefficients on stress words for the integral pairing filtration. The stronger reduced-flag failure at two is proved separately below.

These are eleventh-batch author derivations awaiting independent review. The [entry](../ENTRY.md) was read in full. The argument uses the actual [integral coordinate seed](integral-coordinate-action.md), its unscaled conformal vector, and the original invariant form. It supplies neither a new VOA structure on the layer sum nor an integral physical sewing cap, and does not establish Lin–Pei divisibility.

## Original filtration and exact coefficient loss

Let \(R\) be a characteristic-zero DVR with fraction field \(K\), uniformizer \(\pi\), and residue field \(k\) of characteristic \(p\). Put \(e=v_\pi(p)\). Let
\[
S=\bigoplus_{h\ge0}S_h\subset V_K
\]
be the actual graded integral seed: its pieces are finite free, \(S_0=R\mathbf1\), \(\omega\in S\), all modes preserve \(S\), and the normalized invariant form \(B\) is integral and nondegenerate over \(K\). Divided translation and divided \(L_1\) preserve \(S\). The full positive-coordinate action is an integral Hopf coaction.

Use the notation of the [original Gram-layer construction](residual-form-trace-obstruction.md):
\[
S_h^{[s]}=\{x\in S_h:B(x,S_h)\subset\pi^sR\},
\qquad
F_h^s=(S_h^{[s]}+\pi S_h)/\pi S_h.
\tag{2}
\]
Set \(S_h^{[s]}=S_h\) for \(s\le0\). The reduced layer is \(J^s=F^s/F^{s+1}\). The integral lattice filtration \(S^{[s]}\), its reduced flag \(F^s\), and its successive quotient \(J^s\) are distinct objects throughout this note.

Let \(A:S_h\to S_r\) be one integral coefficient of a coordinate matrix. Its physical adjoint is characterized by
\[
B(Ax,y)=B(x,A^\dagger y).
\]
Define
\[
\epsilon(A)=\min\{a\ge0:\pi^aA^\dagger S_r\subset S_h\}.
\tag{3}
\]
Then
\[
\boxed{
A S_h^{[s]}\subset S_r^{[s-\epsilon(A)]},
\qquad
\overline A F_h^s\subset F_r^{s-\epsilon(A)}.
}
\tag{4}
\]
Indeed the adjoint identity bounds the pairing with every original \(y\in S_r\); the already integral positive coefficient ensures \(Ax\in S_r\).

The exponent in (3) is the smallest nonnegative loss that works for the integral filtration at every depth. To see necessity, write
\[
S_h^\#=\{x\in (V_K)_h:B(x,S_h)\subset R\}.
\]
For sufficiently large \(s\), \(S_h^{[s]}=\pi^sS_h^\#\). A proposed loss \(a\) then implies \(B(S_h^\#,A^\dagger S_r)\subset\pi^{-a}R\), hence \(A^\dagger S_r\subset\pi^{-a}S_h\). No elementary-divisor decomposition is needed for this criterion.

The criterion is about the integral filtration. Failure of (3) with \(a=0\) does not by itself prove failure of the reduced flag: an offending output may still be divisible by \(\pi\). This distinction matters for the low-weight examples below.

## Integral coordinate factorization

Retain the convention
\[
U(f\circ g)=U(f)U(g),\qquad
U(at)=a^{L_0},\qquad
U\left(\frac{t}{1-bt}\right)=\sum_{j\ge0}b^jL_1^{[j]}.
\tag{5}
\]
The conversion from Huang's covariance formula in [Frenkel, §4.1, equation (16)](https://www.numdam.org/item/SB_1999-2000__42__299_0.pdf) is recorded in the [stress-coordinate note](integral-coordinate-stress.md). In this convention the infinitesimal substitution \(t\mapsto t+\varepsilon t^{m+1}\) acts by \(1+\varepsilon L_m\).

Put \(M_H=\bigoplus_{h=0}^HS_h\). Its coordinate action factors through \(f\bmod t^{H+2}\). Introduce the genuine integral coordinates
\[
\phi_b(t)=\frac{t}{1-bt},\qquad
g_{m,b}(t)=t+bt^{m+1}\quad(m\ge2).
\tag{6}
\]
Every universal jet has a unique factorization
\[
\boxed{
f(t)=a_1\bigl(\phi_{b_1}\circ g_{2,b_2}\circ\cdots\circ g_{H,b_H}\bigr)(t)
\pmod{t^{H+2}}.
}
\tag{7}
\]
All \(b_m\) are integral polynomials in \(a_1^{-1}a_2,\ldots,a_1^{-1}a_{m+1}\). Conversely the original coefficients are integral polynomials in the \(b_m\), with powers of the unit \(a_1\). Thus (7) is an integral change of coordinates on the finite jet group.

For the direct recursive proof, first remove the scaling and choose \(b_1\) to remove the quadratic term by composition with \(\phi_{-b_1}\). At stage \(m\), the remaining series is \(t+\gamma t^{m+1}+O(t^{m+2})\). Set \(b_m=\gamma\) and compose on the left with \(g_{m,b_m}^{-1}\). Formal inversion with leading coefficient one is integral. This removes the next coefficient without division. The construction also shows that \(b_m\) is homogeneous of weight \(m\) when \(a_1^{-1}a_{j+1}\) has weight \(j\).

Separating the Möbius factor is essential for the bound (1). Its coefficient adjoints are the already integral \(L_{-1}^{[j]}\), so weight-one divided powers have no denominator cost here.

## Elementary coordinate coefficient

For \(m\ge2\), write the actual action of the polynomial coordinate in (6) as
\[
U(g_{m,b})=\sum_{q\ge0}b^qA_{m,q},\qquad A_{m,0}=I.
\tag{8}
\]
On \(M_H\), terms with \(mq>H\) vanish. Every \(A_{m,q}\) is integral on \(S\), because (8) is a specialization of the actual integral coordinate coaction. Its adjoint need not be integral.

The coefficients admit a direct recurrence without logarithmic coordinate denominators. Over the generic fiber, the infinitesimal right factor in \(g_{m,b+db}=g_{m,b}\circ(\operatorname{id}+db\,v_b)\) is
\[
v_b(t)=\frac{t^{m+1}}{1+(m+1)bt^m}
=\sum_{j\ge0}(-(m+1)b)^jt^{(j+1)m+1}.
\]
Consequently
\[
\frac{d}{db}U(g_{m,b})
=U(g_{m,b})\sum_{j\ge0}(-(m+1)b)^jL_{(j+1)m},
\]
and hence
\[
\boxed{
(q+1)A_{m,q+1}
=\sum_{j=0}^q(-(m+1))^jA_{m,q-j}L_{(j+1)m}.
}
\tag{9}
\]
Induction shows that \(q!A_{m,q}\) is an integral linear combination of actual positive Virasoro words of total index \(mq\). Taking adjoints reverses those words and replaces each \(L_j\) by \(L_{-j}\). All such negative modes preserve \(S\). Therefore
\[
\boxed{
q!A_{m,q}^\dagger S_r\subset S_{r+mq},\qquad
A_{m,q}S_h^{[s]}\subset S_{h-mq}^{[s-e v_p(q!)]}.
}
\tag{10}
\]

The first coefficients are
\[
\begin{aligned}
A_{m,1}&=L_m,\\
A_{m,2}&=\frac{L_m^2-(m+1)L_{2m}}2,\\
A_{m,3}&=\frac{L_m^3-3(m+1)L_mL_{2m}+(m+1)(m+2)L_{3m}}6.
\end{aligned}
\tag{11}
\]
In particular,
\[
\begin{aligned}
A_{2,2}^\dagger
&=\frac{L_{-2}^2-3L_{-4}}2,\\
A_{2,3}
&=\frac{L_2^3-9L_2L_4+12L_6}{6}
=\frac{L_2^3-9L_4L_2+30L_6}{6},\\
A_{2,3}^\dagger
&=\frac{L_{-2}^3-9L_{-4}L_{-2}+12L_{-6}}6.
\end{aligned}
\tag{12}
\]
These are coefficients of \(t+bt^3\), not coefficients of the generally nonintegral flow of \(t^3\partial_t\).

## Finite-jet filtration correction

In the factorization (7), a coefficient lowering weight by \(d=h-r\) is a sum of terms involving a Möbius exponent \(j\) and non-Möbius exponents \(q_m\), with
\[
j+\sum_{m=2}^Hmq_m=d.
\tag{13}
\]
The adjoint denominator divides \(\prod_{m\ge2}q_m!\). Put \(Q=\sum_{m\ge2}q_m\). Then
\[
Q\le\lfloor d/2\rfloor,
\qquad
\prod_mq_m!\mid Q!\mid\lfloor d/2\rfloor!.
\]
The integral polynomial change of jet coordinates introduces no further denominators. Thus every original universal coefficient \(A:S_h\to S_r\) satisfies
\[
\boxed{
D_{h-r}A^\dagger S_r\subset S_h,
\qquad
\epsilon(A)\le\nu_{h-r},
\qquad
\nu_d:=v_\pi(D_d)=e\sum_{a\ge1}
\left\lfloor\frac{\lfloor d/2\rfloor}{p^a}\right\rfloor.
}
\tag{14}
\]
For one prescribed monomial in the factor coordinates, the sharper bound is \(e\sum_m v_p(q_m!)\).

In particular, all coefficients of weight drop \(d<2p\) preserve the original integral filtration. On \(M_H\), the full coordinate action has loss at most \(\nu_H\). A normalized coordinate-stable correction is
\[
\boxed{
\widetilde S_{H}^{[s]}
=\bigoplus_{h=0}^H S_h^{[s-\nu_H+\nu_h]}
\qquad(s\ge0).
}
\tag{15}
\]
It starts at \(\widetilde S_H^{[0]}=M_H\), and
\[
S_{\le H}^{[s]}
\subset\widetilde S_H^{[s]},
\qquad
\widetilde S_H^{[s+\nu_H]}
\subset S_{\le H}^{[s]}.
\tag{16}
\]
For coordinate stability, note that
\[
\nu_h\ge\nu_r+\nu_{h-r}\qquad(0\le r\le h).
\tag{17}
\]
Indeed \(\lfloor h/2\rfloor\ge\lfloor r/2\rfloor+\lfloor(h-r)/2\rfloor\), and the corresponding factorial quotient is an integer. Combining (14) and (17) proves that every coordinate coefficient carries the weight-\(h\) summand of (15) into its weight-\(r\) summand. The same statement applies to the inverse coordinate, so (15) is preserved by the group action, not only by one triangular map.

This correction changes filtration indices and leaves \(B\), \(\omega\), and every mode unchanged. It is a finite state-module filtration. Ordinary modes can raise weight, so no mode-stability or vertex-algebra assertion for the new indexing is inferred from (15).

## First Frobenius kernel

Let \(G_H\) be the finite jet group acting on \(M_H\), and use the coordinates in (7). Over \(k\), the first relative Frobenius kernel has coordinate ring
\[
\mathcal O(G_{H,(1)})
=k[a_1,a_1^{-1},b_1,\ldots,b_H]
/(a_1^p-1,b_1^p,\ldots,b_H^p).
\tag{18}
\]
In the restriction of (8) to this ring, every surviving exponent satisfies \(q<p\). Its factorial is a unit of \(R\). Thus every surviving elementary coefficient has an integral physical adjoint. The Möbius and scaling factors already have integral adjoints. Products preserve the original lattice filtration at every depth.

For a precise lift of this coefficient argument, impose the same monic equations as in (18) over \(R\). The resulting coefficient algebra is finite free over \(R\); it need not be a subgroup scheme in characteristic zero. In this algebra, the coordinate expression has integral adjoint coefficients and preserves \(S^{[s]}\). Reducing modulo \(\pi\) gives the actual subgroup scheme (18). Therefore
\[
\boxed{
G_{H,(1)}\text{ preserves every }F^s_{\le H},
\text{ and acts on the original }J^s_{\le H}.
}
\tag{19}
\]

There is a useful description of the first possible defect. In the factor coordinates, any monomial for which all non-Möbius exponents are smaller than \(p\) preserves the flag. Hence the coaction defect
\[
F^s_{\le H}\longrightarrow
(\overline M_H/F^s_{\le H})\otimes_k\mathcal O(G_H)
\]
has coefficients in the ideal
\[
\boxed{(b_2^p,\ldots,b_H^p).}
\tag{20}
\]
At total parameter degree \(p\), only the pure terms \(b_m^p\), \(m\ge2\), can be defective. A mixed degree-\(p\) monomial with every exponent smaller than \(p\) has only unit factorial denominators. For \(m=2\), the first divided numerators in (12) reduce to
\[
2A_{2,2}\equiv L_2^2-L_4\pmod2,
\qquad
6A_{2,3}\equiv L_2^3\pmod3.
\tag{21}
\]
These are the corresponding positive restricted-Virasoro numerators. Their negative adjoints are the divided operations whose integrality is not supplied by the positive-coordinate seed.

Equations (19)–(20) are kernel compatibility and a coefficient-ideal statement. They do not construct an action of the quotient by the Frobenius kernel on the original layers, or prove full Frobenius descent. If \(R/pR\) is nonreduced, the same unit-factorial argument preserves the images \((S^{[s]}+pS)/pS\) under the first relative Frobenius kernel defined there. Those images are not the residue-field layers \(J^s\), and (19) does not reconstruct the original trace over \(R/pR\).

## Sharp integral loss on the stress word

Put \(x=c/2=12n\), with \(c=24n\), \(n\ge1\), and retain \(B(\mathbf1,\mathbf1)=1\). Define
\[
v_2=L_{-2}^2\mathbf1,\qquad v_3=L_{-2}^3\mathbf1.
\]
For the actual coordinate \(g_{2,b}(t)=t+bt^3\), equations (11)–(12) give
\[
\boxed{
[b^2]U(g_{2,b})v_2=x(x-5)\mathbf1,
\qquad
[b^3]U(g_{2,b})v_3=x(x-7)(x-8)\mathbf1.
}
\tag{22}
\]
The first identity follows from
\[
L_2v_2=(c+8)\omega,\qquad L_4v_2=3c\mathbf1.
\]
For the second,
\[
\begin{aligned}
L_2^3v_3&=6x(x+4)(x+8)\mathbf1,\\
L_2L_4v_3&=x(18x+48)\mathbf1,\\
L_6v_3&=48x\mathbf1.
\end{aligned}
\]
Substitution in (12) yields (22), with its original central normalization.

At two, write \(d=v_\pi(c)\). The two stress words at weight four satisfy
\[
B(v_2,L_{-4}\mathbf1)=3c,
\qquad B(v_2,v_2)=\frac{c(c+8)}2.
\tag{23}
\]
Thus the stress pairing depth of \(v_2\) is exactly \(d\), while
\[
v_\pi(x(x-5))=d-e.
\tag{24}
\]
At three, the stress words at weight six give
\[
\begin{array}{c|c}
w&B(v_3,w)\\ \hline
L_{-6}\mathbf1&24c\\
L_{-4}L_{-2}\mathbf1&\frac c2(9c+48)\\
L_{-3}^2\mathbf1&30c\\
L_{-2}^3\mathbf1&6x(x+4)(x+8)
\end{array}
\tag{25}
\]
Every entry has valuation \(d+e\), whereas
\[
v_\pi(x(x-7)(x-8))=d.
\tag{26}
\]
These attain the allowed loss \(e\) at weight drops four and six respectively.

The assertions can be made in a full integral seed of an actual target VOA. Start with the finite quasiprimary strong generators used in the [seed construction](conformal-dvr-seed.md), leave \(\omega\) fixed, and increase the scaling exponent on every other generator. For a fixed weight, there are finitely many negative generator words. Every word containing a nonconformal generator has a strictly positive scaling weight, so its pairing with a fixed stress word can be made divisible by any prescribed finite power of \(\pi\). All coordinate and singular-product integrality inequalities remain valid when the exponent increases. Apply this at weights four or six to make the pairings with the remaining words at least the depths in (23) or (25).

The resulting seed is fully coordinate-stable, with its original normalized form, and (22) violates preservation of its integral pairing filtration by exactly \(e\). The vacuum coefficients in (22) are still divisible by \(\pi\). Thus these examples alone do not show failure of the reduced flag. In particular, no ternary reduced-flag counterexample is claimed from (25)–(26).

## Dyadic reduced obstruction

There is a higher stress word for which the defect survives reduction. Work at two and again put \(d=v_\pi(c)\), \(e=v_\pi(2)\). Define the actual states
\[
\begin{aligned}
X={}&L_{-9}\mathbf1+L_{-6}L_{-3}\mathbf1
+L_{-5}L_{-4}\mathbf1+L_{-4}L_{-3}L_{-2}\mathbf1,\\
Y={}&L_{-5}\mathbf1+L_{-3}L_{-2}\mathbf1.
\end{aligned}
\tag{27}
\]
Direct Virasoro commutation gives the universal coordinate coefficient
\[
\boxed{
A_{2,2}X=-3(c-27)Y.
}
\tag{28}
\]
Its scalar is a unit at two. For reproducibility, the complete pairing row against the weight-nine stress spanning words is
\[
\begin{array}{c|c}
w&c^{-1}B(X,w)\\ \hline
L_{-9}\mathbf1&212\\
L_{-7}L_{-2}\mathbf1&11c+136\\
L_{-6}L_{-3}\mathbf1&3(15c+104)\\
L_{-5}L_{-4}\mathbf1&2(35c+244)\\
L_{-5}L_{-2}^2\mathbf1&12(5c+31)\\
L_{-4}L_{-3}L_{-2}\mathbf1&5(c+10)^2\\
L_{-3}^3\mathbf1&4(48c+389)\\
L_{-3}L_{-2}^3\mathbf1&3(3c^2+83c+656)
\end{array}
\tag{29}
\]
Since \(8\mid c\), all entries lie in \(4R\), and the first has valuation exactly \(2e\). At weight five the stress Gram matrix, on \((L_{-5}\mathbf1,L_{-3}L_{-2}\mathbf1)\), is
\[
G_5=c\begin{pmatrix}10&4\\4&c+6\end{pmatrix}.
\tag{30}
\]
In particular,
\[
B(Y,L_{-5}\mathbf1)=14c,
\qquad v_\pi(14c)=d+e.
\tag{31}
\]

Use the same finite nonconformal scaling argument to impose simultaneously
\[
X\in S_9^{[d+2e]},
\qquad
B(S_5,L_{-5}\mathbf1)\subset\pi^{d+e}R.
\tag{32}
\]
The pure stress words already satisfy both conditions by (29)–(30); only finitely many other word pairings require extra scaling. This is a refinement of an actual full integral \(\operatorname{Aut}(\mathcal O)\) seed in any number-field target of central charge \(24n\).

No lift of \(\overline Y\) can belong to \(S_5^{[d+e+1]}\). Any other lift is \(Y+\pi z\), with \(z\in S_5\), and
\[
B(Y+\pi z,L_{-5}\mathbf1)
=14c+\pi B(z,L_{-5}\mathbf1)
\]
has valuation exactly \(d+e\) by (31)–(32). Consequently
\[
\overline X\in F_9^{d+2e},
\qquad
\overline{A}_{2,2}\overline X
\notin F_5^{d+e+1},
\tag{33}
\]
and both displayed residue classes are nonzero. The general loss bound (14) places the output in \(F_5^{d+e}\), so this is an exact loss of \(e\) in the reduced flag as well.

Taking the actual integral coordinate \(f(t)=t+t^3\), its weight-five component on \(X\) is precisely (28); no other power of its parameter contributes at that weight. Therefore
\[
\boxed{
U(t+t^3)F^{d+2e}\not\subset F^{d+2e}
}
\tag{34}
\]
for the refined full seed. This is a symbolic mechanism inside the stress sector of the target class, not a family verification or a counterexample to Lin–Pei. Its defective coefficient is exactly the pure Frobenius-degree-two term \(b_2^2\), which vanishes on the first Frobenius kernel, in agreement with (19).

The new outcome is therefore two-sided: the original layer construction has actual height-one coordinate compatibility and an explicit bounded correction for every finite jet, while full coordinate preservation of its unmodified flag is false in general. Extending the original physical pairing or obtaining the selected scalar still requires the separate interlayer product and cap comparisons.
