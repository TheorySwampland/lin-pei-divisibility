# Circle relative state witness

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. The complete ordinary-circle series has an exact decomposition into \(2n\) actual state representatives and one explicit higher-circle series. Both representatives for each index \(r\) are integral sums of level-\(r-1\) circles. Their zero modes are precisely the two lower-grade returns in [the relative operator carrier](circle-relative-return-carrier.md).

The principal identity is literal in the state space. It needs no associative integral higher-Zhu quotient, no division by a translation factorial, and no inference from equality on a selected module. Its higher-circle remainder has the unit permutation source supplied by [the higher-circle return](permutation-higher-circle-return.md). It does not yet identify the complete magnetic charged source with this family.

## Actual state family

Let \(M\) be the supplied graded, mode-closed vertex model over a characteristic-zero DVR \(R\). Its divided translations are the actual integral operators \(T^{(k)}w=w_{-k-1}\mathbf1\). No perfect invariant pairing is assumed. Fix \(n\geq1\), homogeneous states \(a\in M_A\), \(b\in M_B\), and define

\[
C_{j,q}(a,b)
=\operatorname{Res}_z
\frac{(1+z)^{A+j}}{z^{2j+q+2}}Y(a,z)b,
\qquad j,q\geq0,
\tag{1}
\]

\[
\mathcal C_j(a,b;t)
=\sum_{q\geq0}t^qC_{j,q}(a,b)
=\operatorname{Res}_z
\frac{(1+z)^{A+j}}{z^{2j+1}(z-t)}Y(a,z)b.
\tag{2}
\]

The last expression is expanded first in \(t\). Every coefficient is a finite state residue. All formulas extend to inhomogeneous inputs by their actual weight decomposition.

For \(1\leq r\leq n\), put \(p=n-r\) and set

\[
\begin{aligned}
\phi_{n,r}(z)
&=(1+z)^n
\sum_{i=0}^{p}(-1)^i
\binom{n+r+i}{i}z^{-n-r-i-1},\\
\psi_{n,r}(z)
&=(-1)^{n+r}
\sum_{i=0}^{p}
\binom{n+r+i}{i}
(1+z)^{r+i-1}z^{-n-r-i-1}.
\end{aligned}
\tag{3}
\]

Both are finite Laurent polynomials with integer coefficients. They satisfy the exact kernel reflection

\[
\boxed{
\psi_{n,r}(z)
=-\frac1{(1+z)^2}
\phi_{n,r}\!\left(-\frac z{1+z}\right).
}
\tag{4}
\]

Define the two actual state representatives

\[
\begin{aligned}
D_{n,r}(a,b)
&=\operatorname{Res}_z(1+z)^A\phi_{n,r}(z)Y(a,z)b,\\
E_{n,r}(a,b)
&=\operatorname{Res}_z(1+z)^A\psi_{n,r}(z)Y(a,z)b.
\end{aligned}
\tag{5}
\]

The first is the known cross-level composition \(a*_{n,n-r}^{\,n}b\). The finite ordinary-mode compiler and its integral proof are already established in [the dyadic state channel](dyadic-state-channel.md#integral-composition-on-every-old-grade); they are used here without claiming a new compiler.

## Whole state identity

Put

\[
f_r^+(t)=\frac{(1+t)^r-1}{t},\qquad
f_r^-(t)=\frac{(1+t)^{-r}-1}{t},\qquad
g_n(t)=\frac{t^{2n}}{(1+t)^n}.
\tag{6}
\]

These all belong to \(\mathbb Z[[t]]\). The division by \(t\) means removal of a zero constant coefficient, not inversion of a scalar in \(R\). The exact entire-family identity is

\[
\boxed{
\begin{aligned}
\mathcal C_0(a,b;t)
={}&\sum_{r=1}^n
\left(f_r^+(t)D_{n,r}(a,b)
+f_r^-(t)E_{n,r}(a,b)\right)\\
&+g_n(t)\mathcal C_n(a,b;t).
\end{aligned}}
\tag{7}
\]

Thus the state series after subtracting its finite return family is an explicit level-\(n\) circle series. Every coefficient of the difference has a displayed circle witness. There is no omitted state component or implicit projection.

Here is a scalar proof valid for every \(n\). The kernel identity underlying (7) is

\[
\boxed{
\begin{aligned}
\frac1{z(z-t)}
={}&\sum_{r=1}^n
\left(f_r^+(t)\phi_{n,r}(z)
+f_r^-(t)\psi_{n,r}(z)\right)\\
&+\frac{t^{2n}}{(1+t)^n}
\frac{(1+z)^n}{z^{2n+1}(z-t)}.
\end{aligned}}
\tag{8}
\]

Set \(x=z^{-1}\) and \(F_r(x)=x^{-2}\phi_{n,r}(x^{-1})\). This is a polynomial of degree at most \(2n-1\), divisible by \((1+x)^n\), with

\[
F_r(x)\equiv
\frac{x^{r-1}}{(1+x)^{r+1}}
\pmod{x^n}.
\tag{9}
\]

Indeed, the finite sum in (3) truncates the binomial expansion of \((1+x)^{-n-r-1}\) through degree \(n-r\). Equation (4) gives

\[
x^{-2}\psi_{n,r}(x^{-1})=-F_r(-1-x).
\tag{10}
\]

The difference between the left side of (8) and its final term, divided by \(x^2\), is the polynomial

\[
\begin{aligned}
P_n(x,t)
&=\frac{1-
\left(t^2x(1+x)/(1+t)\right)^n}{1-tx}\\
&=\frac{1+t+tx}{1+t}
\sum_{j=0}^{n-1}
\left(\frac{t^2x(1+x)}{1+t}\right)^j.
\end{aligned}
\tag{11}
\]

Its degree in \(x\) is at most \(2n-1\). Near \(x=0\), it agrees with \((1-tx)^{-1}\) through order \(n-1\). The generating identity

\[
\sum_{r\geq1}f_r^+(t)
\frac{x^{r-1}}{(1+x)^{r+1}}
=\frac1{1-tx}
\tag{12}
\]

therefore identifies its first \(n\) coefficients with those of \(\sum_{r=1}^nf_r^+(t)F_r(x)\). The other summands in (10) are divisible by \(x^n\).

At \(x=-1\), use \(y=-1-x\) and \(t'=-t/(1+t)\). Since \(-f_r^-(t)=(1+t)^{-1}f_r^+(t')\), the same identity gives the remaining \(n\) coefficients, now those of \((1+t+ty)^{-1}\). Both candidate polynomials have the same residues modulo \(x^n\) and \((1+x)^n\). Their difference has degree below \(2n\) and is divisible by the monic polynomial \(x^n(1+x)^n\), so it is zero. This proves (8) over \(\mathbb Z[t,(1+t)^{-1}]\), without a nonunit division. Multiplying by \((1+z)^AY(a,z)b\) and taking the residue proves (7).

## Explicit lower circle witness

Both state representatives in (5) already lie in the indicated actual lower-circle span. Expanding the finite numerators in (3), with \(p=n-r\), gives the literal identities

\[
\boxed{
\begin{aligned}
D_{n,r}(a,b)
={}&\sum_{i=0}^{p}\sum_{j=0}^{p+1}
(-1)^i\binom{n+r+i}{i}\binom{p+1}{j}
C_{r-1,p+i+1-j}(a,b),\\
E_{n,r}(a,b)
={}&(-1)^{n+r}
\sum_{i=0}^{p}\sum_{j=0}^{i}
\binom{n+r+i}{i}\binom{i}{j}
C_{r-1,p+i+1-j}(a,b).
\end{aligned}}
\tag{13}
\]

Every circle index on the right is nonnegative. The first uses \((1+z)^{A+n}=(1+z)^{A+r-1}(1+z)^{p+1}\); the second uses the same factorization with the last exponent \(i\). Consequently the representatives belong to the actual span of level-\(r-1\) circles before adjoining any translation relation. They belong to the ordinary full-circle span as well, by expanding the additional numerator \((1+z)^{r-1}\).

In particular, \(D_{n,r}\) is a relation-space representative for a path that passes from grade \(n\) through grade \(n-r\) and back. This strengthens the old compiler's operator equality by specifying an actual circle witness for this lower-grade cut. Applying the old compiler to the two segments of a longer genuine mode path gives the same statement for such a cut; the original intermediate grades are retained.

## Swapped return and its Hasse defect

The actual zero modes of (5), on every grade through \(n\), are

\[
\boxed{
\begin{aligned}
o(D_{n,r}(a,b))
&=a_{A-r-1}b_{B+r-1},\\
o(E_{n,r}(a,b))
&=b_{B-r-1}a_{A+r-1}.
\end{aligned}}
\tag{14}
\]

The first formula is the established integral composition identity. The second has the following explicit state-level comparison, which records precisely the role of divided translation.

For homogeneous \(w\in M_d\), set

\[
s_k(w)=T^{(k)}w-\binom{-d}{k}w.
\tag{15}
\]

Skew symmetry and (4) give

\[
\boxed{
\begin{aligned}
&D_{n,r}(b,a)-E_{n,r}(a,b)\\
&\quad=\sum_{j\in\mathbb Z}\sum_{k\geq0}
(-1)^{j+1}
\bigl[z^{j-k}\bigr]
\left((1+z)^B\phi_{n,r}(z)\right)
s_k(a_jb).
\end{aligned}}
\tag{16}
\]

This is a finite sum: \(a_jb=0\) for large \(j\), while the finite lower Laurent bound of the displayed coefficient forces lower bounds on \(j\) and an upper bound on \(k\). To verify it, write

\[
Y(b,z)a
=\sum_{j,k}(-1)^{j+1}z^{k-j-1}T^{(k)}(a_jb).
\]

Replace \(T^{(k)}(a_jb)\) by \(\binom{-\operatorname{wt}(a_jb)}k a_jb\). The resulting sum is

\[
(1+z)^{-A-B}
Y\!\left(a,-\frac z{1+z}\right)b.
\]

The residue substitution \(z\mapsto-z/(1+z)\) gives \(E_{n,r}\); the difference is exactly (16). The derivative formula proves \(o(s_k(w))=0\) on every graded module. It proves the second line of (14) without requiring \(s_k(w)\) to lie in a circle-only presentation.

If the enlarged presentation is used, (15) is exactly its supplied Hasse relation from [the higher-Zhu definition](higher-zhu-relative-trace.md#the-integral-definition-matters). No inference from \(T+L_0\) alone is made. The main literal identity (7) and the circle witnesses (13) require neither this quotient convention nor an integral associativity theorem.

## Finite relative family and conductor

Because \(g_n(t)\) starts with \(t^{2n}\), the first \(2n\) coefficients of (7) are exact state identities involving only the \(2n\) states in (5). The integer matrix, whose columns run over \(1\leq r\leq n\) and the two signs, has entries

\[
\binom{r}{q+1},\qquad \binom{-r}{q+1},
\qquad 0\leq q<2n.
\tag{17}
\]

As established in [the companion carrier](circle-relative-return-carrier.md), it is unimodular: the functions \(f_r^\pm\) form an integer basis of \((1+t)^{-n}\mathbb Z[t]_{<2n}\). Thus the first \(2n\) ordinary-circle states and the \(2n\) states (5) have identical integral spans. This means equality of spans; no linear independence of their values in a particular VOA is asserted.

Modulo the actual level-\(n\) circle span, all later coefficients are integral combinations of those first \(2n\) states. Their full omitted part is not merely known to have zero mode: it is the displayed series \(g_n\mathcal C_n\). Explicitly, its coefficient at \(t^q\) is zero for \(q<2n\), and otherwise is

\[
\sum_{j=0}^{q-2n}
(-1)^j\binom{n+j-1}{j}
C_{n,q-2n-j}(a,b).
\tag{18}
\]

Every operation in (7), (13), (16), and (18) preserves any supplied common coefficient conductor. This statement concerns a fixed original label tensor or any given linear combination of such tensors. It does not declare its invariant-form dual integral. No new inverse Gram matrix, factor of two or three, or factorial is introduced.

## Permutation return and source boundary

Use the full coordinate operator \(D_m\) of the permutation construction, with \(m\in R^\times\) and \(m>2n\). For homogeneous \(u\), write \(D_mu=\sum_eu'_e\) and \(v'=D_mv\), retaining every actual weight component. The two established kernel returns are

\[
D_m\mathcal H_{m,j}(u,v;t)
=\sum_e\mathcal C_j(u'_e,v';t),
\qquad j=0,n.
\tag{19}
\]

Set \(D^{(m)}_{n,r}(u,v)=\sum_eD_{n,r}(u'_e,v')\), and similarly \(E^{(m)}_{n,r}\). Applying (7) componentwise gives the literal coordinate-state identity

\[
\boxed{
\begin{aligned}
D_m\mathcal H_{m,0}(u,v;t)
={}&\sum_{r=1}^n
\left(f_r^+(t)D^{(m)}_{n,r}(u,v)
+f_r^-(t)E^{(m)}_{n,r}(u,v)\right)\\
&+g_n(t)D_m\mathcal H_{m,n}(u,v;t).
\end{aligned}}
\tag{20}
\]

For the actual invariant single-slot sum \(\mathsf S(w)=\sum_{\ell=0}^{m-1}w^{(\ell)}\), applying \(\mathsf S D_m^{-1}\) gives the equivalent whole tensor-state source

\[
\boxed{
\begin{aligned}
\mathsf S(\mathcal H_{m,0}(u,v;t))
={}&\sum_{r=1}^n f_r^+(t)
\mathsf S\!\left(D_m^{-1}D^{(m)}_{n,r}(u,v)\right)\\
&+\sum_{r=1}^n f_r^-(t)
\mathsf S\!\left(D_m^{-1}E^{(m)}_{n,r}(u,v)\right)\\
&+g_n(t)\mathsf S(\mathcal H_{m,n}(u,v;t)).
\end{aligned}}
\tag{21}
\]

The entire last term has the explicit full Fourier tensor-circle witness of [the higher return](permutation-higher-circle-return.md#integral-fourier-coefficient). The left term has its [full formal Fourier source](permutation-formal-circle-source.md). These source normalizations divide only by the unit \(m\); (20)–(21) add no division. The coordinate operator and its inverse preserve the supplied fully coordinate-stable order. Formula (14) recovers the companion's finite return operators on the selected \(V_n\) block, with paths through \(V_{n-r}\), and also retains their translated paths on lower seed grades. If the single-slot sums are normalized by \(1/m\) to obtain the corresponding seed zero modes, this is again only the same unit normalization.

Equations (20)–(21) provide an actual finite relative tensor-source witness between the ordinary and selected-level permutation kernels. They are not yet a representation of the complete magnetic source. A state relation proved only in the magnetic extension, or an equality only on its charged top \(P^1_h\cong V_n\), does not supply an identity on all lower seed deck sectors. Likewise, the finite mode expansion of the common seed transfer has paths that never pass below \(n\); the lower-circle lift (13) does not discard them. A complete application must identify the combined source with the displayed kernel family, including that complementary part, using the original charged and coevaluation normalization.

The new kernel identity was checked symbolically for \(1\leq n\leq6\). The proof for arbitrary \(n\), the finite Hasse witness, and both lower-circle decompositions are the displayed author derivations. No unchanged calculation or VOA-family divisibility scan was rerun.
