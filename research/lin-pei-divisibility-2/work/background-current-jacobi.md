# Background current and centered Jacobi trace

Research date: 2026-10-23. The entry was reread in full for the continuation from `be338b4`. This note proves that a weight-one current \(u\) in a nonnegative holomorphic \(C_2\)-cofinite VOA cannot satisfy \(L_1u=a1\) with \(a\ne0\) if \(u_0\) has real spectrum. No scalar-level, semisimplicity or rational-charge hypothesis is needed for this final theorem. The first part proves centered Jacobi modularity for a scalar OPE; the final trace-ideal argument extends it to an arbitrary level \(u_1u\in H_0\), replacing the level by its residue only after proving the required radical vanishing. This strengthens [the finite-order spectral-flow calculation](background-current-spectral-flow.md). The proofs are author deductions from the cited one-point modularity, recursion and spanning results; no separate review is claimed.

The continuation [Complex current trace and asymptotic charge ellipse](complex-current-trace.md) proves that full modular covariance forces the asymptotic complex-charge body to be an ellipse. A nonzero anomaly requires positive area and quantitative square-root transverse charge growth; a degenerate ellipse reduces to the real-spectrum case and is excluded. The structural bridge excluding the remaining nondegenerate ellipse is still open.

## Setting

Let

\[
H=\bigoplus_{n\geq0}H_n
\]

be a rational, \(C_2\)-cofinite VOA with finite-dimensional grades. For the scalar modular statement below assume that \(H\) is its only irreducible ordinary module. No hypothesis \(H_0=\mathbb C1\) is imposed. Suppose that \(u\in H_1\) satisfies

\[
L_1u=a1,\qquad u_0u=0,\qquad u_1u=\kappa1,
\qquad a,\kappa\in\mathbb C.
\tag{1}
\]

Higher nonnegative products in (1) vanish by weight. Set

\[
D=u_0,\qquad Q=D+\frac a2\operatorname{id},\qquad
F(z,\tau)=\operatorname{Tr}_H
e^{2\pi i zQ}q^{L_0-c/24},\qquad q=e^{2\pi i\tau}.
\tag{2}
\]

Local finiteness of \(D\) follows from \([L_0,D]=0\) and finite-dimensional grades. Its spectrum may be complex and its Jordan blocks may be nontrivial.

**Proposition.** The series (2) converges locally uniformly on \(\mathbb C\times\mathbb H\), defines a function holomorphic in both variables, and satisfies

\[
F\!\left(\frac{z}{c_\gamma\tau+d_\gamma},
\frac{a_\gamma\tau+b_\gamma}{c_\gamma\tau+d_\gamma}\right)
=\rho(\gamma)
\exp\!\left(\frac{\pi i\kappa c_\gamma z^2}
{c_\gamma\tau+d_\gamma}\right)F(z,\tau)
\tag{3}
\]

for \(\gamma=\left(\begin{smallmatrix}a_\gamma&b_\gamma\\c_\gamma&d_\gamma\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbb Z)\), where \(\rho\) is the scalar ordinary-character multiplier. In particular \(\rho(S)=1\), so

\[
F(z/\tau,-1/\tau)=e^{\pi i\kappa z^2/\tau}F(z,\tau).
\tag{4}
\]

This is the modular part of a Jacobi transformation law. No elliptic translation law in \(z\) is asserted: without an integral charge lattice such a law need not be available.

## Square-bracket centering

Use the convention

\[
Y[v,x]=Y(e^{xL_0}v,e^x-1)
=\sum_{j\in\mathbb Z}v[j]x^{-j-1}.
\tag{5}
\]

[Dong–Li–Mason, equation (2.19)](https://arxiv.org/pdf/q-alg/9703016#page=10), gives

\[
L[0]=L_0+\sum_{j\geq1}\frac{(-1)^{j-1}}{j(j+1)}L_j.
\tag{6}
\]

Consequently the state

\[
w=u+\frac a2 1
\tag{7}
\]

satisfies \(L[0]w=w\). It is square-bracket homogeneous of weight one, and its ordinary grade-preserving operator, extended linearly to inhomogeneous states, is \(o(w)=Q\). It is generally **not** square-bracket primary: \(L[1]w=a1\). The proof needs square-bracket homogeneity, not primarity.

The only singular term of \(Y[w,x]w\) is obtained from

\[
\kappa\frac{e^x}{(e^x-1)^2}1
=\kappa\left(x^{-2}-\frac1{12}+O(x^2)\right)1.
\tag{8}
\]

The terms involving the added vacuum in (7) are regular. Thus

\[
w[0]w=0,\qquad w[1]w=\kappa1,
\qquad w[j]w=0\quad(j\geq2).
\tag{9}
\]

Put \(v_0=1\) and \(v_n=w[-1]^n1\) for \(n\geq1\). Then

\[
L[0]v_n=nv_n,\qquad
w[j]v_n=n\kappa\,\delta_{j,1}v_{n-1}\quad(j\geq0).
\tag{10}
\]

The second identity follows from the square-bracket Heisenberg commutator and \(w[j]1=0\) for \(j\geq0\).

## Centered moment recursion

Write

\[
E_2(\tau)=-\frac1{12}
+2\sum_{m\geq1}\frac{m q^m}{1-q^m},
\qquad
M_r(\tau)=\operatorname{Tr}_H Q^r q^{L_0-c/24}.
\tag{11}
\]

Zhu's two-point recursion can retain any insertion commuting with the modes of the first state. Here \(Q\) commutes with every \(u_j\), hence with every mode of \(w\), because \(u_0u=0\). For the formal traces

\[
R_{r,n}(\tau)=\operatorname{Tr}_H
Q^r o(v_n)q^{L_0-c/24},
\tag{12}
\]

the recursion and (10) give

\[
R_{r,n+1}=R_{r+1,n}+n\kappa E_2R_{r,n-1},
\qquad R_{r,0}=M_r.
\tag{13}
\]

This use with an extra zero-mode insertion is also the specialization of [Addabbo–Keller, equation (3.2.2)](https://arxiv.org/html/2411.08008v2#S3.SS2): take the repeated inserted state to be \(w\); all positive iteration terms vanish because \(w[0]w=0\). Their statement expressly allows nonprimary states. The displayed formulas there use a \(2\pi i\)-rescaled bracket coordinate; (13) uses (5). Alternatively, (13) follows directly from the usual cyclic-trace proof: the extra factor \(Q^r\) crosses every current mode unchanged. Linearity covers the ordinary-weight-zero component of \(w\).

Induction on \(n\) gives the Wick polynomial

\[
Z(v_n,\tau):=\operatorname{Tr}_H o(v_n)q^{L_0-c/24}
=\sum_{k=0}^{\lfloor n/2\rfloor}
\frac{n!}{2^k k!(n-2k)!}
(\kappa E_2)^k M_{n-2k}.
\tag{14}
\]

For example,

\[
v_2=u_{-1}u+a u+
\left(\frac{a^2}{4}-\frac\kappa{12}\right)1,
\qquad Z(v_2)=M_2+\kappa E_2M_0,
\tag{15}
\]

which fixes the sign and the vacuum centering in this convention.

Define a formal generating series in \(z\), with holomorphic coefficient functions of \(\tau\), by

\[
\Psi(z,\tau)=\sum_{n\geq0}\frac{(2\pi i z)^n}{n!}Z(v_n,\tau).
\tag{16}
\]

Equation (14) is exactly

\[
\Psi(z,\tau)
=\exp\!\left(\frac{\kappa E_2(\tau)}2(2\pi i z)^2\right)F(z,\tau).
\tag{17}
\]

The identity is first coefficientwise. The convergence argument below makes both sides entire in \(z\), so (17) is also an analytic identity.

## Modular transformation without a vacuum-dimension assumption

[Dong–Li–Mason, Theorems 5.4 and 10.1](https://arxiv.org/pdf/q-alg/9703016), imply

\[
Z(v_n,\gamma\tau)
=\rho(\gamma)(c_\gamma\tau+d_\gamma)^n Z(v_n,\tau).
\tag{18}
\]

Their VOA definition in Section 2 has finite-dimensional integer grades and a lower bound; it does not require a one-dimensional weight-zero space. Theorem 5.4 acts on one-point functions by square-bracket weight, and Theorem 10.1 identifies their space with ordinary traces for a rational \(C_2\)-cofinite VOA. Since the only ordinary irreducible module here is \(H\), its trace line is one-dimensional. These are the inputs needed for (18).

In contrast, [Miyamoto's theta-function paper](https://arxiv.org/pdf/math/9809168) explicitly assumes \(\dim V_0=1\) in its introduction. Its Wick-pairing mechanism motivates the present argument, but its theorem is not invoked to remove that hypothesis. Nor is primarity inferred from \(u\in H_1\).

Summing (18) coefficientwise gives

\[
\Psi\!\left(\frac z{c_\gamma\tau+d_\gamma},\gamma\tau\right)
=\rho(\gamma)\Psi(z,\tau).
\tag{19}
\]

In the normalization (11),

\[
E_2(\gamma\tau)
=(c_\gamma\tau+d_\gamma)^2E_2(\tau)
-\frac{c_\gamma(c_\gamma\tau+d_\gamma)}{2\pi i}.
\tag{20}
\]

Substituting (17) into (19) and using (20) proves (3) formally. Analytic convergence then proves it for all \((z,\tau)\in\mathbb C\times\mathbb H\). Finally, the character at \(\tau=i\) is nonzero, so its \(S\)-transformation at the fixed point forces \(\rho(S)=1\), giving (4).

## Convergence with arbitrary charge spectrum

The charge bound from [the spectral-flow note](background-current-spectral-flow.md#charge-bound-and-ordinary-grading) does not require semisimplicity or rational eigenvalues when it is used only to bound spectra. The derivation \(D\) preserves \(C_2(H)\) and each ordinary grade. Choose finitely many homogeneous generalized \(D\)-eigenvectors \(X\) lifting a basis of \(H/C_2(H)\), and let \(\lambda_x\in\mathbb C\) be their generalized eigenvalues. Set \(C=\max_{x\in X}|\lambda_x|\).

[Li, *Abelianizing vertex algebras*, Theorem 4.7](https://arxiv.org/pdf/math/0409140#page=21), gives a spanning set

\[
x^1_{-n_1}\cdots x^r_{-n_r}1,
\qquad n_1>\cdots>n_r\geq1,
\qquad x^j\in X.
\tag{21}
\]

Every such nonzero monomial is a generalized \(D\)-eigenvector of eigenvalue \(\sum_j\lambda_{x^j}\). This follows by applying the derivation rule repeatedly: \(D-\sum_j\lambda_{x^j}\) acts as a sum of commuting nilpotent actions on its finitely many factors. If the monomial has old weight \(N\), nonnegative generator weights imply

\[
N\geq\sum_{j=1}^r(n_j-1)\geq\frac{r(r-1)}2.
\tag{22}
\]

Therefore every eigenvalue \(\lambda\) of \(D\) on \(H_N\) satisfies

\[
|\lambda|\leq\frac C2\left(1+\sqrt{1+8N}\right).
\tag{23}
\]

Jordan nilpotent parts have no effect on the trace of an exponential. Thus

\[
\left|\operatorname{Tr}_{H_N}e^{2\pi i zQ}\right|
\leq\dim H_N\,
\exp\!\left(2\pi|z|
\left[\frac{|a|}2+\frac C2(1+\sqrt{1+8N})\right]\right).
\tag{24}
\]

On a compact subset of \(\mathbb C\times\mathbb H\), the extra factor is at most \(e^{C_1+C_2\sqrt{N+1}}\), whereas the absolute value of \(q^N\) is at most \(e^{-2\pi\epsilon N}\) for some \(\epsilon>0\). Absorbing the square-root factor into \(e^{\pi\epsilon N}\) reduces normal convergence to convergence of the ordinary character at \(\tau=i\epsilon/2\). That character convergence is part of the one-point modularity input. The same estimate with a polynomial factor in \(N\) gives termwise differentiation in \(z\) and \(\tau\). Hence (2) is holomorphic on \(\mathbb C\times\mathbb H\), and its Taylor coefficients are the moments \(M_r\).

This proves the proposition without any real-spectrum restriction. Consequences that use positivity of individual summands require a separate argument: complex charges can create phases and cancellations even though (3) remains valid.

## Real-spectrum obstruction

**Theorem.** In the setting (1), if every eigenvalue of \(D=u_0\) on \(H\) is real, then \(a=0\). In particular, no scalar-OPE current satisfying \(L_1u=1\) can have real spectrum. Diagonalizability, rational charge, and finite order of \(\exp(2\pi i tD)\) are unnecessary.

First, (3) for \(-I\) gives \(F(-z,\tau)=F(z,\tau)\): the ordinary-character multiplier of \(-I\) is one because the character is nonzero. The linear Taylor coefficient is therefore zero. Grade by grade,

\[
\operatorname{Tr}_{H_n}D=-\frac a2\dim H_n.
\tag{25}
\]

Real spectrum makes the left side real, so \(a\in\mathbb R\). This also shows that the centered charges, namely the eigenvalues of \(Q\), are real. Their multiset is symmetric under sign because the finite exponential polynomial at each grade is even.

For any real \(t\), define the convergent trace function

\[
G_t(\tau)=e^{\pi i\kappa t^2\tau}F(t\tau,\tau)
=\operatorname{Tr}_H
q^{L_0+tD+(at+\kappa t^2)/2-c/24}.
\tag{26}
\]

The exponential in the last expression is interpreted on each finite-dimensional grade; no module structure for \(L_0+tD+(at+\kappa t^2)/2\) is asserted. The charge bound (23) proves convergence for every fixed real \(t\) and every \(\tau\in\mathbb H\). Equation (4), with \(z=t\tau\), says exactly

\[
G_t(\tau)=F(t,-1/\tau).
\tag{27}
\]

Let \(\chi(\tau)=F(0,\tau)\), and put \(\tau=iT\) with \(T>0\). Jordan nilpotent parts do not change the exponential trace. Since the centered eigenvalues are real,

\[
|G_t(iT)|=|F(t,i/T)|
\leq\chi(i/T)=\chi(iT).
\tag{28}
\]

The last equality is ordinary-character \(S\)-invariance. The central charge is rational, hence real, by the rationality conclusion of Dong–Li–Mason. On the other hand, if \(m_{n,\lambda}\) is the algebraic multiplicity of the real eigenvalue \(\lambda\) of \(D\) on \(H_n\), then all summands after removing the common phase of the level are positive:

\[
|G_t(iT)|=
\sum_{n,\lambda}m_{n,\lambda}
\exp\!\left[-2\pi T\left(
n+t\lambda+\frac{at+(\operatorname{Re}\kappa)t^2}{2}-\frac c{24}
\right)\right].
\tag{29}
\]

The old vacuum contributes a summand with \(n=\lambda=0\). Combining (28)–(29) and dividing by \(e^{2\pi Tc/24}\) gives

\[
\exp\!\left[-\pi T\bigl(at+(\operatorname{Re}\kappa)t^2\bigr)\right]
\leq\sum_{n\geq0}\dim H_n\,e^{-2\pi Tn}
\longrightarrow\dim H_0
\quad(T\longrightarrow\infty).
\tag{30}
\]

Thus \(at+(\operatorname{Re}\kappa)t^2\geq0\) for every real \(t\). Letting \(t\) approach zero from either side forces \(a=0\), proving the theorem. In the normalized case \(a=1\), any sufficiently small negative real \(t\) already gives the contradiction.

This is an analytic trace obstruction, not an application of the finite-order twisted-module positivity theorem to an infinite-order or logarithmic module. It bypasses the existence, ordinariness, and modularity questions for those modules entirely.

One additional consequence is that the scalar level is real and nonnegative in the real-spectrum setting. At \(\tau=i\), (4) compares the positive real moment-generating function \(F(-iz,i)\) with \(e^{\pi\kappa z^2}F(z,i)\). For sufficiently small real \(z\), both trace functions are positive real, so \(\kappa\) is real. Equation (30), now with \(a=0\), gives \(\kappa\geq0\). These assertions concern this scalar-OPE real-spectrum subspace and are not a claimed positive-definite form on all of \(H_1\).

## Limit of the present mechanism

The Jacobi identity (3) is established for arbitrary complex charges. The last theorem uses reality in two separate places: the twining trace in (28) is bounded by the ordinary character, and the transformed trace in (29) is a common phase times a sum of positive terms. Neither statement follows for a genuinely complex charge spectrum.

For instance, a nonreal eigenvalue \(\lambda\) gives \(|e^{2\pi i t\lambda}|=e^{-2\pi t\operatorname{Im}\lambda}\), which can exceed one for real \(t\). The difference-one spanning estimate supplies an upper bound \(e^{O(|t|\sqrt n)}\) on that factor in grade \(n\), sufficient for convergence but not for the character domination (28) in the high-temperature limit. On the transformed side, nonreal charges produce grade-dependent oscillatory phases, so a single negative-real-part vacuum contribution does not yield the positive lower bound used in (30).

No assertion here extends Möller's finite-order theorem to general automorphisms. Finite-order approximations within an algebraic torus would require control of which toral derivations are zero modes of weight-one currents; this is a separate lifting question. The current trace calculation does show that a lift with real spectrum is enough, so integral or rational spectrum is no longer needed for that bridge.

The scalar proof above alone does not justify replacing a nonconstant level \(u_1u\) by its residue character. The following trace-ideal argument supplies that extension.

## Radical trace ideal

Continue to assume that \(H\) is simple, nonnegative, rational and \(C_2\)-cofinite, with itself as its only ordinary irreducible module. Write

\[
B=H_0,\qquad R=\operatorname{rad}B,\qquad
\eta:B\longrightarrow\mathbb C
\tag{31}
\]

for its local weight-zero algebra and residue character. For the next lemma rationality, holomorphicity and modularity are not used beyond providing this setting. Its two weight-zero inputs are locality of \(B\) and nilpotence of every \(r_{-1}\), \(r\in R\), on each finite grade of \(H\). These are the properties proved in [the weight-zero comparison](top-weight-zero-comparison.md#every-ordinary-trace-sees-only-the-residue-character); the nilpotence statement is stronger than vanishing of the individual traces and is needed below.

Let now \(u\in H_1\) satisfy only \(L_1u=a1\). Set

\[
p=u_1u\in B,\qquad \kappa=\eta(p),\qquad
D=u_0,\qquad w=u+\frac a2 1,\qquad
\partial=L[-1].
\tag{32}
\]

The letter \(p\) distinguishes the level state from the Fourier variable \(q\). Skew symmetry and weight give

\[
u_0u=\frac12Tp,\qquad
u_0b=Db,\qquad u_jb=0\ (j\geq1),\qquad
b_0u=-Db\quad(b\in B).
\tag{33}
\]

Also \(b_jb'=0\) for \(b,b'\in B\) and \(j\geq0\). The operator \(D\) is a derivation of \(B\), preserves \(R\), and satisfies \(DB\subset R\), since \(B=\mathbb C1\oplus R\).

In the convention (5), the required nonnegative bracket products are

\[
\begin{aligned}
w[0]w&=\tfrac12\partial p,&
w[1]w&=p,& w[j]w&=0\quad(j\geq2),\\
w[0]b&=Db,& b[0]w&=-Db,&
w[j]b=b[j]w&=0\quad(j\geq1),\\
b[j]b'&=0\quad(j\geq0).
\end{aligned}
\tag{34}
\]

Here \(\partial b=Tb\) for \(b\in B\), so \(\partial p=\partial(p-\kappa1)\) is a radical derivative. These formulas follow by substituting (33) into (5); no scalar-OPE assumption is made.

Consider the linear differential sector and its radical part

\[
\mathcal S=\mathbb Cw+
\operatorname{span}\{\partial^j b:b\in B,\ j\geq0\},
\qquad
\mathcal I=\operatorname{span}\{\partial^j r:r\in R,\ j\geq0\}.
\tag{35}
\]

Translation covariance and (34) show

\[
\mathcal S[m]\mathcal S\subset\mathcal S,
\qquad
\mathcal S[m]\mathcal I+\mathcal I[m]\mathcal S\subset\mathcal I
\quad(m\geq0).
\tag{36}
\]

For clarity, this is a statement about a linear span of derivatives; closure under arbitrary normal products is not being assumed in (35). The derivative identities

\[
(\partial^j b)[m]=(-1)^j m(m-1)\cdots(m-j+1)b[m-j]
\tag{37}
\]

and \([w[0],\partial]=0\) verify all the cases of (36). Every positive derivative has zero ordinary zero mode:

\[
o(\partial v)=0.
\tag{38}
\]

Thus zero modes of states in \(\mathcal S\) are linear combinations of \(Q=D+a/2\) and \(M_b=b_{-1}\), while zero modes from \(\mathcal I\) are linear combinations of \(M_r\), \(r\in R\).

**Trace-ideal lemma.** Every ordinary mixed torus trace whose full field insertions and zero-mode insertions belong to \(\mathcal S\), with at least one insertion belonging to \(\mathcal I\), vanishes identically as a formal trace function. The zero-mode factors may occur in any order and need not commute.

First consider a trace containing only zero modes. On each finite-dimensional \(H_N\), the operators \(Q\) and \(M_b\) form a solvable Lie algebra, because

\[
[Q,M_b]=M_{Db},\qquad [M_b,M_{b'}]=0.
\tag{39}
\]

Lie's triangularization theorem makes all these operators upper triangular in a common basis. Each \(M_r\) is nilpotent, hence has zero diagonal in that basis. Any word with a radical factor consequently has zero trace. This proves the lemma with no full field insertion, coefficient by coefficient in \(q\).

For the induction step, use [Addabbo–Keller, Proposition 3.3 and Lemma 3.1](https://arxiv.org/html/2411.08008v2#S3.SS1), the general recursion for possibly noncommuting zero-mode insertions. This algebraic recursion is used here, not their later theorem restricted to central charge \(24p\). It permits nonprimary states. By linearity it also permits the ordinary-inhomogeneous but bracket-homogeneous state \(w\).

Each recursive term has one fewer full field insertion. One term promotes the first field to its ordinary zero mode. In every other term, some zero-mode factors are retained and the remaining factors act successively by bracket zero products on the first field; a nonnegative bracket product then contracts that resulting state with another full field. In the notation of their Lemma 3.1, the state produced by the removed zero-mode factors is, up to the bracket-coordinate constants, an ordered iteration

\[
b^{i_1}[0]\cdots b^{i_s}[0]a^1.
\tag{40}
\]

All resulting states stay in \(\mathcal S\) by (36). Moreover every nonzero recursive term still has a radical insertion. A radical field that is not involved in the contraction survives unchanged. If it is involved, the ideal property in (36) makes the resulting field radical. A radical zero-mode factor either remains in the zero-mode word or occurs in (40); in the latter case its action puts (40) in \(\mathcal I\), where all subsequent operations keep it. Promotion of a radical field produces a radical zero mode or zero, by (38). Thus the induction hypothesis applies to every term, proving the lemma. No assumption that a nonzero-mode radical field is itself a nilpotent operator was needed.

## Passage to the generated sector

The preceding lemma concerns the linear sector \(\mathcal S\); the moment states \(v_n=w[-1]^n1\) are generally outside it. The following coefficient-extraction step is needed before applying the lemma to them.

Let \(K\) be the square-bracket vertex subalgebra generated by \(\mathcal S\), and let \(J\) be its vertex ideal generated by \(R\), equivalently by \(\mathcal I\). Since \(\mathcal S\) closes under nonnegative bracket products and \(\mathcal I\) is an ideal for those products, mode reordering expresses \(K\) as a span of negative-mode words in \(\mathcal S\) acting on \(1\), and expresses \(J\) as a span of such words containing a factor from \(\mathcal I\). Commuting modes during this reordering preserves the radical factor by (36).

Formal associativity realizes an insertion of such a negative-mode word as a Laurent coefficient of a product of its generating fields, expanded near coincident insertion points. Applying this simultaneously to finitely many insertions expresses their correlators as coefficients of the separated \(\mathcal S\)-correlators. A state from \(J\) supplies a radical generating field in each term. Those separated correlators vanish by the trace-ideal lemma, hence all their coefficients vanish. Zero-mode insertions of the composite states are obtained by taking the grade-preserving coefficient of the corresponding cylindrical field, so the same conclusion holds for mixed traces.

It follows that every mixed ordinary torus trace in the generated sector \(K\) with at least one \(J\)-insertion vanishes. This is a formal coefficient argument, not a claim that radical fields vanish as operators on \(H\), and not a claim that the ideal generated by \(R\) in the entire simple VOA \(H\) is proper. The restricted subalgebra \(K\) is essential. In particular this does not conflict with the positive-weight radical detectors in [the regularity note](holomorphic-vacuum-regularity.md#positive-weight-probes-detect-the-radical), whose general field insertions need not belong to \(K\).

Modulo this trace-invisible ideal, the current obeys precisely

\[
w[0]w\equiv0,
\qquad w[1]w\equiv\kappa1,
\qquad w[j]w\equiv0\quad(j\geq2)
\pmod J.
\tag{41}
\]

Also \(D\) acts trivially on \(K/J\): on the generators its values are \(Dw=\tfrac12T(p-\kappa1)\in J\) and \(Db\in R\). Therefore all extra commutator terms caused by moving powers of \(Q\) through fields from \(K\) have a \(J\)-insertion and vanish in these traces.

Consequently the weighted recurrence (13) and Wick formula (14) remain valid with

\[
\kappa=\eta(u_1u),
\tag{42}
\]

even when \(u_1u\) is nonconstant and \(u_0u\ne0\). More explicitly, the identity in (10) holds modulo \(J\); replacing its radical error terms in the mixed recursion by zero is now justified by the preceding trace theorem. This is the precise trace-level reduction to a scalar Heisenberg calculation. It does not provide a scalar Heisenberg subalgebra of \(H\), or a Li pseudoautomorphism for the original nonconstant-level current.

## Nonscalar-level extension

**Theorem.** Let \(H\) be a simple, rational, \(C_2\)-cofinite nonnegative VOA with itself as its only irreducible ordinary module, and let \(u\in H_1\) satisfy \(L_1u=a1\). Then the centered trace (2) satisfies the analytic transformation (3) with \(\kappa=\eta(u_1u)\), without assuming a scalar level or semisimple charge. If all eigenvalues of \(u_0\) are real, then \(a=0\).

The trace-ideal argument proves the same moment recurrence used in the scalar proof. The states \(v_n=w[-1]^n1\) are still square-bracket homogeneous of weight \(n\), so the same one-point modularity gives (18)–(20). The convergence proof (21)–(24) uses only that \(u_0\) is a grading-preserving derivation; it is unchanged. Therefore (3) follows analytically for arbitrary complex charges. Under real spectrum, (25)–(30) apply with the effective level (42), proving \(a=0\).

Thus the scalar-OPE, diagonalizability and rational-spectrum requirements have all been removed from the real-spectrum obstruction. The remaining charge condition is reality, or reality after a common scalar rescaling; genuinely complex charge directions are not covered by the positivity argument. The derivation in this extension is an author proof and has not received a separate review.

## Multivariable real-span condition

Let \(\mathfrak t\subset H_1\) be a finite-dimensional complex space with commuting zero modes and \(L_1\mathfrak t\subset\mathbb C1\). Write \(a:\mathfrak t\to\mathbb C\) for the linear anomaly map, and let \(\Lambda\subset\mathfrak t^*\) be the joint generalized eigencharacters on all the finite grades. Define

\[
\mathfrak t_{\mathbb R}
=\{x\in\mathfrak t:\lambda(x)\in\mathbb R
\text{ for every }\lambda\in\Lambda\}.
\tag{43}
\]

The theorem applied to each \(x\in\mathfrak t_{\mathbb R}\) gives \(a(\mathfrak t_{\mathbb R})=0\). Consequently

\[
\operatorname{span}_{\mathbb C}\mathfrak t_{\mathbb R}=\mathfrak t
\quad\Longrightarrow\quad a|_{\mathfrak t}=0.
\tag{44}
\]

This identifies the exact useful real-span premise in a multivariable formulation. The trace calculation does not prove that premise. A complex current subspace can have no nonzero real-spectrum direction, even inside an ordinary CFT-type lattice VOA: the complex line through \(h_1+i h_2\), with two independent real charge directions, is an elementary example. Its anomaly is already zero, so it is not a counterexample to the desired CFT-type conclusion; it shows why the existence of real directions cannot be inferred merely from having complex currents and a Jacobi transformation law. Obtaining a real-spectrum anomalous current, or establishing the spanning premise (44) for an appropriate current space, remains the separate structural bridge.
