# Selected Möbius-weighted Virasoro trace

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read in full for batch 36 from `47c991a`. The mixed traces of the actual selected operator and the raw top-product Möbius operator are computable by a terminating recursion from the character through the critical weight. Their combined weighted quadratic trace has a strict sign and a quantitative lower bound in absolute value.

The proof constructs a positive Hermitian form only on the finite Virasoro descendant representation used in this calculation. It does not assume that the VOA is unitary, change its invariant form or integral lattice, or infer an individual ordered-row trace from the sum of two orders.

## The actual selected trace

Retain odd \(n\ge3\), central charge \(C_{\rm Vir}=24n\), the conformal-line branch, and

\[
P=V_n,\qquad d=\dim P.
\]

The actual selected operator from the [circle calculation](selected-circle-characteristic-ambiguity.md) is

\[
\boxed{
T=\mathcal K_n^\circ=aM+bI,\qquad
M=L_{-2}L_2|_P,\qquad
a=8n+3,\quad b=27n^2+6n.
}
\tag{1}
\]

The [raw top-product calculation](quadratic-row-nodal-detector.md) gives the actual Möbius operator

\[
\boxed{
G_n=(-1)^n\sum_{r\ge0}L_{-1}^{[r]}L_1^{[r]}\big|_P,
\qquad L_{\pm1}^{[r]}=\frac{L_{\pm1}^r}{r!}.
}
\tag{2}
\]

The sum is finite. Since \(V_1=0\), terms with \(r>n-2\) vanish on \(P\).

Put

\[
m_1=\operatorname{Tr}_P M,\qquad
g_j=\operatorname{Tr}_P(G_nM^j)\quad(j=0,1,2).
\tag{3}
\]

The requested weighted traces are exactly

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_P T&=am_1+bd,\\
\operatorname{Tr}_P(G_nT)&=ag_1+bg_0,\\
\operatorname{Tr}_P(G_nT^2)&=a^2g_2+2abg_1+b^2g_0.
\end{aligned}}
\tag{4}
\]

In particular the basis-independent combination is

\[
\boxed{
\begin{aligned}
W(T)
&=(\operatorname{Tr}T)\operatorname{Tr}(G_nT)
-\operatorname{Tr}(G_nT^2)\\
&=a^2(m_1g_1-g_2)
+ab\bigl(m_1g_0+(d-2)g_1\bigr)
+b^2(d-1)g_0.
\end{aligned}}
\tag{5}
\]

The mixed terms \(g_1,g_2\) are actual simultaneous products. Separate eigenvalue lists for \(G_n\) and \(M\) are insufficient to compute them.

## A finite universal character recursion

Write the unshifted character

\[
Z(q)=\sum_{j\ge0}d_jq^j,\qquad D=q\partial_q.
\tag{6}
\]

For a finite list of integers \(I=(i_1,\ldots,i_s)\) with sum zero, define

\[
\mathcal F(I;q)
=\operatorname{Tr}_V(q^{L_0}L_{i_1}\cdots L_{i_s}).
\tag{7}
\]

Every coefficient is a finite trace on an actual homogeneous state space. Set

\[
\mathcal F(\varnothing;q)=Z(q),\qquad
\mathcal F(0,J;q)=D\mathcal F(J;q).
\tag{8}
\]

For \(m\ne0\) and \(J=(j_1,\ldots,j_s)\) with \(\sum j_\nu=-m\), graded rectangular trace cyclicity gives

\[
\mathcal F(J,m;q)=q^m\mathcal F(m,J;q).
\]

Expanding the commutator of \(L_m\) with the remaining word therefore gives the exact recursion

\[
\boxed{
\begin{aligned}
\mathcal F(m,J;q)
=\frac1{1-q^m}\sum_{\nu=1}^s
\Bigl(
&(m-j_\nu)
\mathcal F(j_1,\ldots,m+j_\nu,\ldots,j_s;q)\\
&+\frac{C_{\rm Vir}}{12}(m^3-m)\,
\delta_{j_\nu,-m}\,
\mathcal F(j_1,\ldots,\widehat{j_\nu},\ldots,j_s;q)
\Bigr).
\end{aligned}}
\tag{9}
\]

The replacement occupies the original position \(\nu\); the other factors keep their order. Thus this is valid for noncommuting mode words.

Every term shortens the word. For a negative first index \(m=-u\), use

\[
\frac1{1-q^{-u}}=-\frac{q^u}{1-q^u}.
\tag{10}
\]

All factors in the resulting recursion are ordinary formal power series with nonnegative powers. Consequently the coefficient through \(q^n\) depends only on \(d_0,\ldots,d_n\). No higher state dimension or conjectural module decomposition enters this calculation.

Let \(J_{r,j}\) be the list consisting, in order, of \(r\) entries \(-1\), \(r\) entries \(1\), and \(j\) consecutive copies of \((-2,2)\). Then

\[
\boxed{
g_j=(-1)^n
\sum_{r=0}^{n-2}\frac1{(r!)^2}
[q^n]\mathcal F(J_{r,j};q),
\qquad j=0,1,2.
}
\tag{11}
\]

Equations (8)–(11) are a finite formula for all weighted traces in (4). They retain the simultaneous operator \(G_nM^2\); they do not match or reorder two independent spectral lists. The factorials express the already specified divided operators in (2), not newly divided state labels.

Two parts also have short closed expressions. The word \((-2,2)\) gives

\[
\mathcal F(-2,2;q)
=\frac{q^2}{1-q^2}\left(4D+\frac{C_{\rm Vir}}2\right)Z(q),
\]

hence

\[
\boxed{
m_1=8\sum_{s=1}^{\lfloor n/2\rfloor}(2n-s)d_{n-2s}.
}
\tag{12}
\]

The actual Möbius decomposition gives

\[
\boxed{
g_0=(-1)^n\sum_{h=2}^{n}
(d_h-d_{h-1})\binom{2n-1}{n-h}.
}
\tag{13}
\]

Here \(d_h-d_{h-1}\) is the dimension of the weight-\(h\) kernel of \(L_1\), and the binomial coefficient is the eigenvalue on its divided \(L_{-1}\)-descendant at weight \(n\). This is the same complete opposite-coordinate operator used by the nodal detector.

## A finite positive Virasoro Gram without VOA unitarity

A common positive form for \(L_{\pm1}\) and \(L_{\pm2}\) will give the sign of (5). Its existence through the required finite cutoff has an elementary construction.

Set \(N=24n\). Use the positive Hermitian Fock representation of \(N\) independent Heisenberg oscillators

\[
[\alpha_r^i,\alpha_s^j]
=r\,\delta_{ij}\delta_{r+s,0},\qquad
(\alpha_r^i)^\dagger=\alpha_{-r}^i.
\tag{14}
\]

For a real momentum vector \(p\), the standard quadratic modes

\[
L_m=\frac12\sum_{i=1}^N\sum_{r\in\mathbb Z}
:\alpha_{m-r}^i\alpha_r^i:
\]

satisfy the Virasoro relations with central charge \(N\), and \(L_m^\dagger=L_{-m}\). These statements follow directly from (14): the single contractions give the \((m-k)L_{m+k}\) term, while the double contraction uses \(\sum_{r=1}^{m-1}r(m-r)=(m^3-m)/6\) and gives central coefficient \(N/12\).

For every highest weight \(h>0\), take momentum \(p=(\sqrt{2h},0,\ldots,0)\). Its ground vector has weight \(h\) and norm one. For \(m>0\), the creation part of \(L_{-m}\) is

\[
p_1\alpha_{-m}^1+
\frac12\sum_{i=1}^N\sum_{r=1}^{m-1}
\alpha_{-r}^i\alpha_{-(m-r)}^i,
\tag{15}
\]

and its remaining terms have one creation and one annihilation operator. Thus its maximal increase in oscillator number is two for \(m\ge2\), and one for \(m=1\).

The PBW descendants of the highest vector are linearly independent through every level \(\ell\le n\). Here is a finite proof. In a proposed relation, choose a partition with maximal number

\[
D=r+2l,
\]

where \(r\) is its number of parts equal to one and \(l\) its number of parts at least two. Among partitions with this maximal \(D\), choose one with maximal \(l\). Assign a distinct nonmomentum color to each of its \(l\) parts \(m_j\ge2\), and consider the oscillator monomial

\[
(\alpha_{-1}^1)^r
\prod_{j=1}^{l}
\alpha_{-1}^{j+1}\alpha_{-(m_j-1)}^{j+1}.
\tag{16}
\]

There are enough colors because \(l\le n/2<N-1\). Its coefficient in the chosen descendant is nonzero: each factor uses a creation term from (15), and \(p_1^r\ne0\).

A partition of smaller maximal oscillator number cannot contribute to (16). Among the remaining partitions, producing all \(l\) distinct nonmomentum colors requires at least \(l\) quadratic creation factors. Maximality of \(l\) therefore forces exactly \(l\) of them, leaving only the \(r\) momentum creations. Each colored pair fixes the corresponding part \(m_j\). Thus no different PBW partition in the relation contributes to (16), a contradiction.

For \(h=0\), use zero momentum and the vacuum PBW basis with all parts at least two. The relation \(L_{-1}\mathbf1=0\) is retained. The same argument, using maximal partition length and distinct colors, proves independence through level \(n\) in that vacuum quotient.

It follows that the universal Virasoro contravariant Gram is positive definite on all positive-highest-weight PBW spaces needed through weight \(n\), and on the corresponding vacuum PBW spaces. This is a finite oscillator proof; no Virasoro unitarity classification or assumption about a Hermitian form on the VOA is being invoked.

## The actual finite Virasoro restriction inherits such a form

The actual VOA has its nondegenerate invariant bilinear form \(B\), with

\[
B(L_mx,y)=B(x,L_{-m}y).
\tag{17}
\]

Use it only to decompose the Virasoro representation through weight \(n\).

Induct on the lowest weight of a new primary space. The vacuum descendants have nondegenerate Gram through the cutoff by the preceding construction. Suppose the descendants of all already chosen lower primary spaces have been split off. In weight \(h\), take their \(B\)-orthogonal complement \(H_h\). It is nondegenerate for \(B\).

Every \(x\in H_h\) is Virasoro primary. Indeed, for \(m>0\) and \(y\in V_{h-m}\),

\[
B(L_mx,y)=B(x,L_{-m}y)=0,
\]

because \(L_{-m}y\) belongs to the already constructed lower-primary descendant space. Nondegeneracy of \(B\) on \(V_{h-m}\) gives \(L_mx=0\).

The descendants of \(H_h\) have Gram equal to the universal Virasoro Gram tensored with \(B|_{H_h}\). It is nondegenerate through the cutoff. This proves their independence and permits the next orthogonal step. Distinct primary spaces remain orthogonal under descent by (17).

Consequently the actual representation through weight \(n\) is a direct sum of the finite universal descendant spaces just constructed, with their actual primary multiplicities. Choose any positive Hermitian form on each multiplicity space and use the positive Fock Gram on its universal descendant factor. The resulting auxiliary form satisfies

\[
\boxed{
L_m^\dagger=L_{-m}
\quad\text{whenever both grades lie between \(0\) and \(n\)}.
}
\tag{18}
\]

This form is used only to prove a trace inequality. It need not equal \(B\), preserve the original lattice, or extend to a unitary structure for every vertex operator. The decomposition and universal matrices also give the same traces over any characteristic-zero coefficient field: the trace calculation is determined by the integer primary multiplicities and the rational Virasoro matrices.

For completeness, these multiplicities themselves are determined by the finite character. With \(\mathcal P(q)=\prod_{m\ge1}(1-q^m)^{-1}\),

\[
Z(q)=\mathcal P(q)
\left(1-q+\sum_{h=1}^{n}\dim(H_h)q^h\right)
\pmod{q^{n+1}}.
\tag{19}
\]

This gives an alternative finite Gram algorithm for (4). The mode-word recursion (9) avoids choosing any of those primary bases.

## The strict weighted sign and bound

Put

\[
A_n=(-1)^nG_n.
\]

Using the auxiliary form (18), the actual operators on \(P\) satisfy

\[
\boxed{
A_n=\sum_r(L_1^{[r]})^\dagger L_1^{[r]}\ge I,\qquad
M=L_2^\dagger L_2\ge0,\qquad
T\ge bI.
}
\tag{20}
\]

Let the positive eigenvalues of \(T\) be \(\tau_1,\ldots,\tau_d\), each at least \(b\). The self-adjoint polynomial

\[
S_T=T\bigl((\operatorname{Tr}T)I-T\bigr)
\]

has eigenvalues

\[
\tau_i\sum_{j\ne i}\tau_j\ge b^2(d-1).
\]

Thus

\[
S_T\ge b^2(d-1)I.
\tag{21}
\]

No commutation between \(A_n\) and \(T\) is asserted or needed. Positivity and trace cyclicity give

\[
\operatorname{Tr}(A_nS_T)
\ge b^2(d-1)\operatorname{Tr}A_n
\ge b^2d(d-1).
\]

Since \(W(T)=\operatorname{Tr}(G_nS_T)\), the result is

\[
\boxed{
(-1)^nW(T)
\ge b^2(d-1)|\operatorname{Tr}G_n|
\ge b^2d(d-1).
}
\tag{22}
\]

For the odd critical weight and \(d\ge2\),

\[
\boxed{
W(T)<0,\qquad
|W(T)|\ge(27n^2+6n)^2(d-1)|\operatorname{Tr}G_n|
>|\operatorname{Tr}G_n|.
}
\tag{23}
\]

For \(d=0\) or \(d=1\), the defining polynomial \(S_T\) is zero and \(W(T)=0\). The strict conclusion therefore has exactly the stated rank condition.

## What the bound says about the ordered source

For the two opposite basis orders, the actual ordered operators satisfy

\[
Q_{<}(T)+Q_{>}(T)
=(\operatorname{Tr}T)T-T^2.
\]

Consequently

\[
\operatorname{Tr}(G_nQ_{<}(T))
+\operatorname{Tr}(G_nQ_{>}(T))
=W(T).
\tag{24}
\]

Equations (22)–(23) determine the sign and size of this sum. They do not determine either summand separately, and do not replace either ordered source row by half of the sum. The [ordered-period companion](selected-row-ordered-period.md) retains the exact order-dependent term and applies this bound to the selected row and its retained remainder.

All operators in (1)–(2), and every trace in (4), are the original actual Virasoro words. The finite positive form changes no \(4\mu\)-lift, free \(C\)-relation, auxiliary color, opposite-coordinate correction, or root Tor class. The result supplies a canonical mixed-trace computation and a strict ordinary nodal-period obstruction for the appropriate ordered comparison; it is not a fusion-compatible native nullhomotopy or a proof of the universal divisibility proposition.
