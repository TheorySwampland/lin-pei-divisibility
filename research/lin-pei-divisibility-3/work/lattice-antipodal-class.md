# An actual lattice antipodal class

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the thirteenth batch. This is one mechanism test of the [marked antipodal class](charged-heisenberg-koszul.md#independent-virasoro-contact-and-the-first-extension-class), not a family survey. The calculation below gives a nonzero class in an eligible holomorphic lattice VOA. Its chosen rank-one Heisenberg commutant has currents, so it tests the proposed general source-extension shortcut and does not settle the maximal-rank-one residual case with \(C[1]=0\).

The explicit product calculation is an author derivation awaiting independent review. The integral seed and original cap are specified below rather than replaced by a factor-compatible rank-one Fock lattice.

## Explicit lattice and physical grade

Take \(L=E_8^{\oplus12}\), so \(V_L\) has central charge \(96=24n\), with \(n=4\). The divisor in the specified proposition is then three. This is an eligible strongly rational holomorphic VOA: positive-definite lattice VOAs are regular and their simple modules are indexed by \(L^*/L\), which is trivial here; see [Dong–Li–Mason, Theorem 3.16](https://arxiv.org/pdf/q-alg/9508018). The implication from regularity to rationality and \(C_2\)-cofiniteness for CFT-type VOAs is recorded in [Abe–Buhl–Dong](https://arxiv.org/pdf/math/0204021). Simplicity, CFT type, and the nondegenerate invariant form are supplied by the positive-definite lattice construction.

In the integer, even-coordinate-sum sublattice \(D_8\subset E_8\), put

\[
\begin{aligned}
a&=(1,1,1,1,0,0,0,0),\\
r&=(1,1,0,0,0,0,0,0),\\
v&=(-1,0,0,0,1,0,0,0),\\
h&=(a,a,a,0,\ldots,0),\\
\alpha&=(-a,0,\ldots,0),\\
\gamma&=(r,v,0,\ldots,0).
\end{aligned}
\tag{1}
\]

The last three lines specify vectors in the twelve-factor lattice \(L\). Direct inner products give

\[
h^2=12,\quad \alpha^2=4,\quad\gamma^2=4,
\qquad
(h,\alpha)=-4,\quad(h,\gamma)=1,
\quad(\alpha,\gamma)=-2.
\tag{2}
\]

The vector \(h\) is primitive in \(L\), since \((h,\gamma)=1\) in an integral lattice.

Use the actual lattice states

\[
U=V_-=e^\alpha,\qquad b=e^\gamma,
\qquad \delta=2\alpha+\gamma=(r-2a,v,0,\ldots,0).
\tag{3}
\]

They have physical weights \(2,2,2\), and are Heisenberg ground. The output momentum satisfies

\[
\delta^2=12,\qquad(h,\delta)=-7.
\tag{4}
\]

Thus \(e^\delta\) has physical weight six, which is exactly the target grade \(n+2\) for the independent source descendant \(L_{-2}b\in V_n\). The commutant weight of each insertion is \(d=2-16/24=4/3\), so \(D=d+2/3=2\) and the fixed kernel is \(G(t)=\varepsilon^{-1}t\). The Heisenberg-ground mark \(g_2\) defined below and the target \(e^\delta\) both have commutant weight

\[
4-\frac1{24}=6-\frac{49}{24}=\frac{95}{24}.
\tag{5}
\]

The unprojected \(L_{-2}b\) retains its Heisenberg oscillator components; it is not assigned a single commutant weight. The example uses the original physical grade and charge shifts, rather than an unrelated oscillator degree.

It also retains the literal lowest-ground condition on the inserted commutant states. Every \(E_8\) root is either \(\pm e_i\pm e_j\) or a half-integral root with coordinates \(\pm\tfrac12\). Hence its inner product with \(a\) has absolute value at most two. A root of \(L\) lies in one factor, so \(V_1\) has no charge-\(-4\) state for this \(h\). A commutant \(M_8\) state of weight \(1/3\) would dress with momentum \(-h/3\) to precisely such a state. The possible weights are \(1/3+\mathbb Z\), so their minimum is at least \(4/3\), and \(e^\alpha\) attains it. The two fields used here therefore come from actual lowest \(M_8\) ground states.

## Full product and fixed evaluator

Let \(\eta\in\{\pm1\}\) be the actual product cocycle factor in the fixed lattice section. The ordinary lattice vertex-operator product is

\[
\boxed{
Y(e^\alpha,st)Y(e^\alpha,s)e^\gamma
=\eta\,t^{-2}(t-1)^4
\exp\!\left(
\sum_{m>0}\frac{s^m(t^m+1)}m\alpha_{-m}
\right)e^\delta.
}
\tag{6}
\]

The scale exponent of the bare momentum term is zero, since \(2(\alpha,\gamma)+\alpha^2=0\). Every nonconstant exponential term has strictly positive scale degree and strictly positive oscillator weight.

For the exact class from the preceding note,

\[
\Psi_2(b)=
I_t\operatorname{CT}_s\left[
s^2G(t)\,s^{-2}(t^{-2}+1)
Y(e^\alpha,st)Y(e^\alpha,s)e^\gamma
\right].
\tag{7}
\]

Consequently the full scale coefficient has no oscillator contribution:

\[
\Psi_2(b)
=\eta\varepsilon^{-1}
I\!\left((t^{-2}+1)t^{-1}(t-1)^4\right)e^\delta.
\tag{8}
\]

Using the original recurrence \(I(t^{m+1})=(3m+1)I(t^m)/(3m+2)\),

\[
I(t^{\pm1})=\frac12,\qquad
I(t^{\pm2})=\frac25,\qquad
I(t^{\pm3})=\frac7{20}.
\]

The exact numerator is

\[
(t^{-2}+1)t^{-1}(t-1)^4
=t^3-4t^2+7t-8+7t^{-1}-4t^{-2}+t^{-3}.
\]

Hence

\[
\boxed{\Psi_2(b)=-\frac72\,\eta\varepsilon^{-1}e^\delta.}
\tag{9}
\]

Its scalar is a three-unit. Both cocycle units are retained; neither is an arithmetic normalization replacing an original cap.

## Creation quotient at the selected momentum

In the momentum-\(\delta\) sector of \(V_L\), the minimum physical weight is \(\delta^2/2=6\). Every creator \(h_{-m}\) preserves full lattice momentum and raises weight by \(m>0\). Therefore no creation boundary reaches this momentum sector in physical grade six. For the original integral seed specified below, the bare lattice vector \(e^\delta\) is primitive, and its contribution to the actual target quotient is

\[
H_0K(M_{-7})[\delta,6]=R e^\delta.
\tag{10}
\]

It follows from (9) that

\[
\boxed{
[\Psi_2(b)]\ne0
\quad\text{in}\quad H_0K(M_{-7})/3.
}
\tag{11}
\]

This argument uses the complete product and the full momentum grading. It does not infer a quotient class from the isolated \(h_2\) coefficient.

## Original conformal seed at three

Work over \(R=\mathbb Z_3\), or the fixed finite extension containing the retained cocycle coefficients. Let \(S_R\) be the standard lattice integral form tensored with \(R\). For \(\lambda\in L\), its oscillator generators are the coefficients

\[
\sum_{r\ge0}s_{\lambda,r}z^r
=\exp\!\left(\sum_{m>0}\frac{\lambda_{-m}}m z^m\right).
\tag{12}
\]

Their products, multiplied by bare \(e^\mu\), give a momentum-graded integral basis. In particular, the lowest line at each momentum is exactly \(R e^\mu\), with no division by three. This is the standard integral form of [Dong–Griess, Theorem 3.3](https://arxiv.org/pdf/1201.3411), not a new rank-one polynomial Fock lattice.

The original, unscaled conformal vector belongs to this seed because \(L\) is unimodular: [McRae, Proposition 5.8](https://arxiv.org/pdf/1401.2505) proves this for the standard lattice integral form. His Theorem 4.3 establishes the integral vertex-algebra structure, and §4 identifies the Hasse-translation closure. No replacement of \(\omega\) by \(3\omega\), or of \(L_{-2}b\) by a scaled surrogate, is made.

One can also see the relevant three-adic point directly. For a lattice basis \(\{a_i\}\) and its dual basis \(\{a^i\}\), unimodularity gives \(a^i\in L\), and

\[
\omega=\frac12\sum_i(a_i)_{-1}(a^i)_{-1}\mathbf1
\tag{13}
\]

has only the three-unit denominator two. Since \(h\in L\), the current \(h_{-1}\mathbf1\) lies in the same seed. Its modes preserve \(S_R\), and the literal creation closure of the preceding construction is therefore

\[
\boxed{M_q=S_R\cap V_{h_0=q}.}
\tag{14}
\]

This equality does not give a factorization into the norm-twelve Heisenberg lattice and its commutant. The commutator is still \([h_m,h_{-m}]=12m\).

## Full physical mark

Write \(\chi=\eta\varepsilon^{-1}\), retaining this fixed unit. The same scale argument gives

\[
\Phi(b)=\Psi_1(b)=0,
\qquad
\Psi_{1,1}(b)=\frac{21}{10}\chi e^\delta.
\tag{15}
\]

The first two vanish because they would have to reach the momentum-\(\delta\) sector below its minimum weight. For the third,

\[
I\!\left((t^{-1}+1)^2t^{-1}(t-1)^4\right)=\frac{21}{10}.
\tag{16}
\]

To include the complete conformal descendant, use the original free-boson formula

\[
L_{-2}e^\gamma
=\gamma_{-2}e^\gamma
 +\frac12\sum_i(a_i)_{-1}(a^i)_{-1}e^\gamma.
\tag{17}
\]

Commuting these original currents through both insertions and then taking the complete target ground coefficient yields the scalar multiplier

\[
-(\gamma,\alpha)p_2^-
+\frac{\alpha^2}{2}(p_1^-)^2
=2p_2^-+2(p_1^-)^2.
\tag{18}
\]

All remaining target creation terms lie above the selected momentum minimum and vanish under this scale coefficient. Thus

\[
\boxed{
\Phi(L_{-2}b)
=2\Psi_2(b)+2\Psi_{1,1}(b)
=-\frac{14}{5}\chi e^\delta.
}
\tag{19}
\]

The actual integral Heisenberg-ground vector from the preceding chain calculation is

\[
g_2=12L_{-2}b-h_{-2}b-\frac12h_{-1}^2b.
\tag{20}
\]

It belongs to the original seed, and its three summands have not been divided by twelve. Applying the full product gives

\[
\boxed{
\Phi(g_2)
=12\Phi(L_{-2}b)-4\Psi_2(b)-8\Psi_{1,1}(b)
=-\frac{182}{5}\chi e^\delta.
}
\tag{21}
\]

This is a three-unit multiple of the primitive target line. In source creation homology, \([g_2]=12[L_{-2}b]\), whereas its prescribed target ground image is not divisible by three. Therefore no integral map of the full creation-Koszul complexes can preserve this actual ground operation, even if its higher chain components are allowed to vary.

This conclusion does not require a prospective chain map to preserve full lattice momentum. Projecting its target homology to the direct momentum-\(\delta\), grade-six summand already gives the contradiction.

The canonical characteristic-zero extension displays the same defect:

\[
\boxed{
F_K(L_{-2}b)
=\Phi(L_{-2}b)
-\frac13\bigl(\Psi_2(b)+2\Psi_{1,1}(b)\bigr)
=-\frac{91}{30}\chi e^\delta.
}
\tag{22}
\]

Its coefficient has valuation \(-1\). Equations (19)–(22) include the original conformal-vector term and the complete \(h_2,h_1^2\) contact. They do not mistake a raw oscillator denominator for the physical result.

## Original cap and scope

Use the standard lattice section and the invariant bilinear form normalized by \(B(\mathbf1,\mathbf1)=1\). Its original momentum cap is

\[
B(e^\lambda,e^{-\lambda})=1,
\qquad
B(h_{-m}v,w)=-B(v,h_mw),
\tag{23}
\]

as fixed in [Dong–Griess, the proof of Theorem 3.3](https://arxiv.org/pdf/1201.3411). Thus pairing the complete result (9) with the actual target ground state \(e^{-\delta}\) gives \(-7\chi/2\), a three-unit. This functional annihilates creation boundaries and is integral on the original seed. It therefore witnesses the nonzero quotient class directly.

For that standard bimultiplicative lattice section, the product sign in (6) is explicitly \(\eta=\epsilon_L(\alpha,\gamma)\epsilon_L(\alpha,\alpha+\gamma)=\epsilon_L(\alpha,\alpha)=(-1)^{\alpha^2/2}=1\). The separate dressing cocycle \(\varepsilon\) in the prescribed kernel is still retained, so \(\chi=\varepsilon^{-1}\) in this convention.

The opposite insertion states \(e^{-\alpha}\) and the source state \(e^{-\gamma}\) have these same original unit momentum caps. They are actual entries of the original coevaluation, not replacement dual vectors chosen to cancel a denominator. The norm-twelve Heisenberg factors and the source relation (20) remain unchanged.

This is a nonzero component of the actual multilinear charged operation. It does not evaluate the entire opposite-cap return or its sum over every ground basis, and it does not show failure of the Lin–Pei divisibility proposition. The chosen rank-one commutant contains all 95 transverse Heisenberg currents, so the example does not belong to the residual \(C[1]=0\) setting. It rules out an unconditional source-extension argument based only on charged Ward identities, complete translation cancellation, and conformal-seed integrality.
