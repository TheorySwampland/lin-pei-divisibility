# Fractional circle tail

Author derivation, 2026-10-27, batch 44, beginning at synchronized commit 6566892. The [entry](../ENTRY.md) and current next step were read in full. The actual reflection correction from the [paired circle source](charged-reflection-circle-source.md#complete-orientation-correction) has a finite primitive parameter recurrence with scalar circle-preserving edges. Its boundary states are exactly its retained singular OPE outputs. An explicit finite set of parameter coefficients recovers every one of those states through a matrix with unit determinant.

This gives both a finite source construction and a genuine obstruction to deleting its boundary. The complete correction is uniformly circle-valued exactly when its finitely many actual singular outputs have circle witnesses. In an actual integral lattice example, finitely many coefficients recover a unit vacuum, although the constant correction coefficient has no vacuum part. Thus the whole correction cannot in general be made into a primitive circle relation by a contractive iteration. The result concerns that individual source family; it does not decide cancellation in the complete prescribed coevaluation sum or construct a polynomial annihilator for \(Z(t)\).

## Actual orientation family

Let \(R\) be the selected characteristic-zero DVR, with uniformizer \(\pi\) and residue field \(k\) of characteristic \(p\), and let \(m\in R^\times\) be an odd positive integer. Include the \(m\)-th roots of unity by the supplied finite étale extension when Fourier labels are used. Write \(T_R\) for the actual tensor order, \(g\) for its cycle, and \(r_0\) for its reflection.

Fix \(1\le r<m\), homogeneous actual inputs

\[
a\in(T_R)^r_A,\qquad b\in(T_R)^{-r}_B,
\qquad a'=r_0a,\qquad b'=r_0b,
\]

and put

\[
\delta=\frac{2r}{m}-1,\qquad
\beta=A-\frac rm,\qquad
f(t)=(1+t)^\delta.
\tag{1}
\]

The entire source identity established in the [reflection note](charged-reflection-circle-source.md#complete-orientation-correction) is

\[
\begin{aligned}
r_0\mathcal B_r(a,b;t)
&=f(t)\mathcal B_{m-r}(a',b';t)+J(t),\\
J(t)
&=\operatorname{Res}_z
(1+z)^\beta
\frac{(1+z)^\delta-(1+t)^\delta}{z-t}
Y(a',z)b'.
\end{aligned}
\tag{2}
\]

The quotient in (2) is its regular double power series at \(z=t=0\). Thus only the actual singular states \(a'_j b'\), \(j\ge0\), enter \(J(t)\). Choose \(N\ge0\) with

\[
a'_j b'=0\qquad(j>N).
\tag{3}
\]

If there are no singular outputs, \(J=0\) and the statements below are empty. Otherwise such an \(N\) exists by truncation; nonnegative grading permits \(N=A+B-1\).

Reduce \(\delta\) to

\[
\delta=\frac{a_0}{m_0},
\qquad
m_0\ge2,\qquad
\gcd(a_0,m_0)=1,\qquad p\nmid m_0.
\tag{4}
\]

The denominator is at least two because \(m\) is odd and \(0<r<m\). All binomial coefficients in (1)–(2) belong to \(\mathbb Z_{(p)}\subset R\).

## Finite tail extraction

For \(s\ge0\), define the scalar tail

\[
c_j=\binom{\delta}{j},
\qquad
h_s(t)=
\frac{f(t)-\sum_{j=0}^sc_jt^j}{t^{s+1}}
=\sum_{n\ge0}c_{n+s+1}t^n.
\tag{5}
\]

The division in (5) is a shift of formal coefficients. Put

\[
\boxed{B_\delta(N)=(m_0-1)N+|a_0|.}
\tag{6}
\]

This is at least \(N+1\).

**Finite extraction theorem.** The \(B_\delta(N)\)-by-\((N+1)\) scalar matrix

\[
C_{n,s}=c_{n+s+1},
\qquad
0\le n<B_\delta(N),\quad 0\le s\le N,
\tag{7}
\]

has a square \((N+1)\)-minor in \(R^\times\). Consequently, for arbitrary actual states \(V_0,\ldots,V_N\), the family \(X(t)=\sum_{s=0}^NV_sh_s(t)\) satisfies the exact equality of \(R\)-spans

\[
\boxed{
\operatorname{span}_R\{[t^n]X:n\ge0\}
=\operatorname{span}_R\{[t^n]X:0\le n<B_\delta(N)\}
=\operatorname{span}_R\{V_0,\ldots,V_N\}.
}
\tag{8}
\]

Here an actual state may also be a finite tuple of states and retained source entries. Every component must use the same scalar coefficients.

To prove the minor assertion, reduce (7) modulo the residue characteristic. Suppose a nonzero vector \((\alpha_0,\ldots,\alpha_N)\) annihilates its rows over \(k\). Multiplying the corresponding linear combination of (5) by \(t^{N+1}\) gives

\[
P(t)\bar f(t)-Q(t),
\qquad
P(t)=\sum_{s=0}^N\alpha_st^{N-s},
\qquad
\deg P,\deg Q\le N,
\tag{9}
\]

with order at least \(N+1+B_\delta(N)\). The polynomial \(P\) is nonzero. Since

\[
\bar f(t)^{m_0}=(1+t)^{a_0},
\tag{10}
\]

the following is a nonzero polynomial:

\[
\mathcal N(t)
=P(t)^{m_0}(1+t)^{\max(a_0,0)}
-Q(t)^{m_0}(1+t)^{\max(-a_0,0)}.
\tag{11}
\]

Indeed, if (11) were zero, the rational function \(Q/P\) would have order \(a_0/m_0\) at \(t=-1\), impossible because this number is not an integer. Factoring the difference of \(m_0\)-th powers in \(k[[t]]\) shows

\[
\operatorname{ord}_t\mathcal N
\ge\operatorname{ord}_t(P\bar f-Q)
\ge N+1+B_\delta(N),
\qquad
\deg\mathcal N\le m_0N+|a_0|.
\tag{12}
\]

The lower order bound exceeds the upper degree bound by one. This contradiction proves full column rank of (7) over \(k\). A nonzero residue minor lifts to a unit minor over \(R\); its ordinary adjugate gives an integral left inverse. Applying that inverse to the corresponding coefficients of \(X\) proves (8). No factorial, residue prime, or state is divided.

The proof gives a finite construction: calculate the binomial entries in (7), choose a full-rank set of rows modulo \(p\), and invert that unit submatrix over \(R\). It does not assert that the first \(N+1\) rows are invertible.

## Exact singular state span

Expanding the regular kernel in (2) by powers of \(z\) gives

\[
\frac{(1+z)^\delta-(1+t)^\delta}{z-t}
=\sum_{s\ge0}h_s(t)z^s.
\tag{13}
\]

Therefore the complete state correction has the finite expression

\[
\boxed{
J(t)=\sum_{s=0}^NV_sh_s(t),
\qquad
V_s=\sum_{j=s}^N
\binom{\beta}{j-s}a'_j b'.
}
\tag{14}
\]

The matrix from the singular outputs \(a'_j b'\) to the \(V_s\) is upper triangular with diagonal one. Its inverse is integral; it is obtained by using the coefficients of \((1+z)^{-\beta}\). Combining this with (8) proves

\[
\boxed{
\operatorname{span}_R\{[t^n]J:n\ge0\}
=\operatorname{span}_R\{[t^n]J:0\le n<B_\delta(N)\}
=\operatorname{span}_R\{a'_j b':0\le j\le N\}.
}
\tag{15}
\]

This is an equality of actual state submodules. It retains nonprimary outputs, the vacuum output when present, and the original label coefficients.

Let \(\mathscr N\) be any specified \(R\)-submodule of the ambient state space. Then

\[
\boxed{
J(t)\in\mathscr N[[t]]
\quad\Longleftrightarrow\quad
a'_j b'\in\mathscr N\quad(0\le j\le N).
}
\tag{16}
\]

For example, \(\mathscr N\) may be \(O_0^{\mathrm{pres}}(T_R)+\pi T_R\), a specified twisted-circle module plus \(\pi T_R\), or a fixed lattice retaining additional source rows. No saturation of that module is taken.

There is also an equivalence of effective witnesses in (16). Given the finitely many actual circle witnesses on the right, substitute them into the finite formula (14) and use the supplied scalar tails. This produces one uniform full-state witness for \(J(t)\). Conversely, take the finitely many coefficients selected by the unit minor from a supplied uniform witness for \(J\), and apply its integral inverse and the inverse triangular table. This supplies a finite actual witness for each singular output.

The equality also preserves the original conductor exactly. For any fixed scalar \(\lambda\),

\[
\lambda J(t)\in\mathscr N[[t]]
\quad\Longleftrightarrow\quad
\lambda a'_j b'\in\mathscr N\quad(0\le j\le N).
\tag{17}
\]

Thus moving to the whole parameter family neither improves nor worsens that conductor. For a fixed coevaluated sum of label pairs having the same \(A\) and \(\delta\), the same proof applies to the contracted singular outputs. It does not separate summands that already cancel in that complete contracted source.

## Primitive parameter recurrence

The finite scalar carrier in (14) has an explicit contractive recurrence. Choose \(\ell\ge1\) with

\[
q=p^\ell\equiv1\pmod{m_0},
\qquad
k=(q-1)\delta\in\mathbb Z,
\qquad
A_\delta(t)=(1+t)^{-k}.
\tag{18}
\]

The function \(A_\delta\) belongs to \(R[t,(1+t)^{-1}]\) and has constant coefficient one. There is an exact scalar identity

\[
\boxed{
f(t)=A_\delta(t)f(t^q)+pE(t),
\qquad
E(t)=
A_\delta(t)\frac{f(t)^q-f(t^q)}p
\in\mathbb Z_{(p)}[[t]].
}
\tag{19}
\]

For integrality, reduction of every coefficient of \(f\) belongs to \(\mathbb F_p\), so \(\bar f(t)^q=\bar f(t^q)\). The displayed quotient therefore has integral scalar coefficients. Equation (19) is a finite formula for those coefficients, proved simultaneously for all orders; it is not division of a vertex state by \(p\). The exact equality follows from \(f(t)^q=(1+t)^k f(t)\).

Let

\[
\tau_sF(t)=
\frac{F(t)-\sum_{j=0}^s[t^j]F\,t^j}{t^{s+1}},
\qquad
\Delta F(t)=F(t)-F(0).
\tag{20}
\]

For \(0\le s\le N\), write

\[
M_s=\left\lfloor\frac sq\right\rfloor,
\qquad
b_s=q(M_s+1)-s-1\in\{0,\ldots,q-1\},
\qquad
P_{M_s}(t)=\sum_{j=0}^{M_s}c_jt^j.
\tag{21}
\]

Taking the tail of (19) gives

\[
h_s(t)
=\tau_s\!\left(A_\delta(t)P_{M_s}(t^q)\right)
+t^{b_s}A_\delta(t)h_{M_s}(t^q)
+p\tau_sE(t).
\tag{22}
\]

The second term begins beyond degree \(s\) before the tail is taken, which proves (22) without a negative parameter power.

Define the centered tails \(x_s=h_s-c_{s+1}\), and put

\[
\begin{aligned}
R_s(t)
&=\Delta\!\left[
\tau_s\!\left(A_\delta(t)P_{M_s}(t^q)\right)
+c_{M_s+1}t^{b_s}A_\delta(t)
\right],\\
E_s(t)&=\Delta\tau_sE(t).
\end{aligned}
\tag{23}
\]

Both series have zero constant coefficient; \(R_s\) is an explicitly given rational function regular at zero, with only a power of \(1+t\) in its parameter denominator. For every specified actual state \(v\), set \(H_{v,s}(t)=v\,x_s(t)\). Equations (22)–(23) give the exact primitive state recurrence

\[
\boxed{
H_{v,s}(t)
=R_s(t)v+pE_s(t)v
+t^{b_s}A_\delta(t)H_{v,M_s}(t^q).
}
\tag{24}
\]

Only the states \(v=V_0,\ldots,V_N\) and the finitely many indices \(0\le s\le N\) are needed for (14). The leading coefficient in (24) is one. Every edge is scalar multiplication by the formal unit \(A_\delta(t)\), a nonnegative power of \(t\), and substitution \(t\mapsto t^q\). These operations preserve the full actual circle module and any retained source tuple.

Every \(H_{v,s}\) starts in \(tT_R[[t]]\). An edge sends order \(d\ge1\) to at least \(b_s+qd\), so every directed cycle strictly increases parameter order. After \(j\) edges the order is at least \(q^j\). Thus the coefficient of degree \(n\) uses only paths of length at most \(\lfloor\log_q n\rfloor\). This is an actual finite instance of the [contractive compiler](contractive-circle-certificate.md#contractive-recursion), with all state outputs retained. Since \(p\in\pi R\), its scalar error term is valid over a ramified DVR as well.

The boundary terms \(R_s(t)v\) in (24) are essential. When the finitely many \(v\) have actual circle witnesses modulo \(\pi\), those terms have uniform witnesses and (24) compiles them to the complete tails. Without those witnesses, (24) is a finite source closure with a retained boundary, not an annihilation statement. Equation (15) shows that no choice of this contractive expansion can erase the boundary without also proving its actual state membership.

## Unit vacuum obstruction

The preceding boundary can be nonzero in the strongest possible way. If an actual singular output is

\[
a'_j b'=u\mathbf1,\qquad u\in R^\times,
\tag{25}
\]

then (15) extracts a unit vacuum from finitely many coefficients of \(J\). Consequently \(J\) cannot be a series in any relation module whose normalized vacuum action is zero, even after adjoining \(\pi\) times the state lattice.

Here is an actual source at both residue primes. Use the [accepted standard integral lattice VOA](minimal-coordinate-countermodel.md#the-actual-lattice-and-every-integer-primary-weight) \(V_{E_8^{\oplus3}}\), choose a root \(\alpha\) of norm two, and put

\[
u=e^\alpha,\qquad v=e^{-\alpha},
\qquad m=5,\qquad r=1.
\tag{26}
\]

The two charged exponentials are actual weight-one states with unit opposite pairing. Form the Fourier tensor states \(a=U_1(u)\), \(b=U_{-1}(v)\), and reflect them as in (1). The leading exponential OPE, including its cocycle sign \(\epsilon\in R^\times\), gives

\[
a'_1b'=5\epsilon\mathbf1,\qquad
a'_0b'=\epsilon\,\mathsf S(\alpha(-1)\mathbf1),
\qquad
a'_j b'=0\quad(j\ge2).
\tag{27}
\]

Different tensor slots have no singular part. Thus \(N=1\), \(\delta=-3/5\), \(\beta=4/5\), and

\[
V_1=5\epsilon\mathbf1,\qquad
V_0=\epsilon\,\mathsf S(\alpha(-1)\mathbf1)+4\epsilon\mathbf1,
\qquad
J=V_0h_0+V_1h_1.
\tag{28}
\]

The general bound gives \(B_\delta(1)=7\). At two, \(-3/5\equiv9\pmod{16}\), so binomial digit reduction gives

\[
\begin{pmatrix}c_1&c_2\\c_7&c_8\end{pmatrix}
\equiv
\begin{pmatrix}1&0\\0&1\end{pmatrix}\pmod2.
\tag{28a}
\]

Hence parameter coefficients \(0\) and \(6\) recover \(V_0,V_1\) through an integral unit inverse. At three, \(-3/5\equiv3\pmod9\), and the corresponding reduction is

\[
\begin{pmatrix}c_2&c_3\\c_3&c_4\end{pmatrix}
\equiv
\begin{pmatrix}0&1\\1&0\end{pmatrix}\pmod3.
\tag{28b}
\]

Here coefficients \(1\) and \(2\) suffice.

The physical ordinary twisted-circle relations annihilate the actual permutation-twisted lowest lattice, whose underlying seed space is \(R\mathbf1\); the identity state acts as one. Therefore they cannot contain the extracted \(5\epsilon\mathbf1\) modulo the residue prime. More generally, the same unit-vacuum argument applies to an ordinary seed circle presentation by its vacuum augmentation.

This obstruction is invisible in the constant correction alone. Indeed, \(c_1=-3/5\) and \(c_2=12/25\), so (28) gives

\[
[t^0]J
=-\frac35\epsilon\,\mathsf S(\alpha(-1)\mathbf1),
\tag{29}
\]

with exact cancellation of its vacuum part. The entire parameter family nevertheless recovers the vacuum by (28). This is a source-level counterexample to dropping all the orientation corrections; it is not a VOA counterexample to Lin–Pei.

## Complete algebraic carrier

The same extraction argument handles the complete fractional-mode return carrier, where finite endpoint mode words accompany the singular states. A useful form is the following.

Let \(M\) be the finite \(R\)-span of the coefficients of two actual state or operator polynomials \(P(t),Q(t)\). Suppose

\[
X(t)=t^{-K}u(t)^{-1}\bigl(P(t)f(t)+Q(t)\bigr)\in M[[t]],
\qquad K\ge0,\qquad u(0)\in R^\times,
\tag{30}
\]

where \(u(t)\in R[[t]]\) is specified by a finite formula, \(f\) satisfies (4), and the numerator is divisible by \(t^K\). The coefficient carrier \(M\) is finite over \(R\); it is torsionfree for ordinary actual state or operator carriers, but finite torsion source rows are permitted as well. The case \(P=Q=0\) is empty. Otherwise put

\[
D=\max\!\left\{
m_0\deg P+\max(a_0,0),\quad
m_0\deg Q+\max(-a_0,0)
\right\}.
\tag{31}
\]

Zero polynomials may be omitted from the maximum. Then the coefficients of \(X\) through the finite range

\[
0\le n<\max(1,D-K+1)
\tag{32}
\]

span exactly \(M\).

For a proof, apply any residue linear functional on \(M/\pi M\) annihilating those coefficients. Multiplication by the unit \(u(t)\) shows that its scalar \(P\bar f+Q\) has order exceeding \(D\). The nonzero norm polynomial has degree at most \(D\), as in (11), so this is impossible unless the functional annihilates every coefficient of both \(P\) and \(Q\). Those coefficients generate \(M/\pi M\). Hence (32) spans that quotient, and finite-module Nakayama makes the integral span equal to \(M\). This proof involves only the stated finite actual carrier.

Formula (30) can be obtained by clearing powers of \(1+t\) and the removable parameter denominators of finitely many fractional tails. It retains the combined endpoint and singular coefficients. It must be applied to that complete numerator, not to a list of separately traced terms or to a larger unrelated collection of mode words.

## Remaining source comparison

The paired-direction consistency

\[
r_0J_r(a,b;t)
=-(1+t)^{\delta_r}J_{m-r}(r_0a,r_0b;t)
\tag{33}
\]

from the [reflection source](charged-reflection-circle-source.md#complete-orientation-correction) is compatible with (15): it pairs the complete singular carrier by an integral invertible convolution. It supplies neither a factor of two nor separate vanishing of either carrier.

The constructive advance is that the actual correction's infinitely many parameter coefficients now have a finite primitive recurrence, an exact finite extraction, and a complete boundary criterion. The unit vacuum example proves that its boundary cannot generally be discarded. In the original coevaluated source, cancellations among the contracted singular outputs, the endpoint returns, the secondary term, and the retained source rows must still be established with their original coefficients.

No polynomial \(F(t,Z(t))\) has been produced here. Generic rationality and equality on a selected matrix block do not supply the finite actual boundary witnesses in (16). The new finite source criterion is available for that next state comparison; it does not replace it.
