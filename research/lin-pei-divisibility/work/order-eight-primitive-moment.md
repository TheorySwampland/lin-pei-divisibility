# Primitive moment in the content-eight branch

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown skill is applied. This note isolates the remaining content-eight parity in an ordinary weighted theta sum. It also gives an actual higher-defect example showing that a coefficientwise strengthening would be false. The critical constant coefficient remains a separate question.

## Setup

Use the hypotheses and notation of [the content-eight current reduction](order-eight-content-eight.md). Thus \(L\) is positive definite even unimodular of rank \(24n\), \(g=\widehat\nu e^{2\pi i h_0}\) has actual order eight and type zero, and both

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

have full bilinear pairing content eight. Put \(F=L^{\nu^2}\), \(Q=L^{\nu^4}\), and choose \(v,w\in N\) with \(B(v,w)=8m\), where \(m\) is odd. Write

\[
\mathcal A_j=\operatorname{Tr}_{V_L}
\bigl(g^jv_0w_0q^{L_0-n}\bigr),\qquad
C_L=\operatorname{CT}(E_2Z_L).
\]

Let

\[
\Theta_{\mathrm{out}}
=\sum_{\lambda\in L\setminus Q}
B(v,\lambda)B(w,\lambda)q^{B(\lambda,\lambda)/2}.
\tag{1}
\]

The exclusion \(\lambda\notin Q\) means that its primitive-eighth component is nonzero. The following reduction holds without imposing a lower bound on the fourth defect:

\[
\boxed{
\mathcal A_0+\mathcal A_4
\equiv \eta(\tau)^{-24n}\Theta_{\mathrm{out}}
\pmod{64\mathbb Z((q))}.
}
\tag{2}
\]

## Phase and oscillator

Write the eigenvalue multiplicities as \(r,t,s,s,u,u,u,u\), with \(t=r\). The ordinary and fourth-inserted oscillator factors are

\[
O_0=\eta(\tau)^{-24n},\qquad
O_4=\frac{\eta(\tau)^{4u-2r-2s}}{\eta(2\tau)^{4u}}.
\]

Consequently

\[
\frac{O_4}{O_0}
=\left(\frac{\eta(\tau)^2}{\eta(2\tau)}\right)^{4u}
=\vartheta_4(2\tau)^{4u}
\equiv1\pmod{8\mathbb Z[[q]]}.
\tag{3}
\]

Here \(\vartheta_4(2\tau)=1+2\sum_{j\ge1}(-1)^j q^{j^2}\); the fourth power of any series in \(1+2\mathbb Z[[q]]\) is one modulo eight.

Let \(\Theta_Q\) be the same weighted theta sum as (1), over \(Q\). Let \(\Theta_{Q,\psi}\) include the actual fourth phase \(\psi_4\). The [established characteristic-phase calculation](order-eight-content-eight.md#structural-input-and-exact-phase) gives \(\psi_4\in\{1,-1\}\), invariant under both \(\nu\) and negation. It also gives even \(N\)-charges on \(Q\) and charges divisible by four on \(F\).

Every signed \(\nu\)-orbit in \(Q\) with nonzero charge product contributes a multiple of thirty-two to \(\Theta_Q\). If its \(\Phi_4\)-component is nonzero, its signed orbit has size eight and the charge product is divisible by four. Otherwise it lies in \(F\), where the product is divisible by sixteen and antipodal pairing supplies two. Therefore

\[
\Theta_Q\in32\mathbb Z[[q]],\qquad
\Theta_{Q,\psi}-\Theta_Q\in64\mathbb Z[[q]].
\tag{4}
\]

The second assertion is orbitwise: replacing the phase \(+1\) by \(-1\) changes that orbit's contribution by twice a multiple of thirty-two. Equations (3)–(4) imply

\[
\mathcal A_4=O_4\Theta_{Q,\psi}
\equiv O_0\Theta_Q\pmod{64}.
\]

Since \(\mathcal A_0=O_0(\Theta_{\mathrm{out}}+\Theta_Q)\), the extra \(2\Theta_Q\) vanishes modulo sixty-four. This proves (2).

## Critical coefficient

Every nonzero weighted signed orbit in \(L\setminus Q\) has size sixteen. Its primitive-eighth component forces a \(\nu\)-orbit of size eight. Its nonzero \(N\)-component prevents negation from belonging to that orbit. Thus

\[
\mathcal O_{\mathrm{out}}:=\Theta_{\mathrm{out}}/16
\in\mathbb Z[[q]].
\tag{5}
\]

Put \(\phi(q)=\prod_{j\ge1}(1-q^j)\). Equation (2) identifies the desired constant-term condition as

\[
\boxed{
\operatorname{CT}(\mathcal A_0+\mathcal A_4)\in64\mathbb Z
\quad\Longleftrightarrow\quad
[q^n]\phi(q)^{-24n}\mathcal O_{\mathrm{out}}\equiv0\pmod4.
}
\tag{6}
\]

The elementary binomial congruence gives

\[
\phi(q)^{-24n}\equiv\phi(q^4)^{-6n}\pmod4.
\tag{7}
\]

Hence only momentum shells of half-norm congruent to \(n\pmod4\) contribute to (6). In particular, for odd \(n\), only odd half-norm shells matter.

When \(D_4\ge4\) and \(n\) is odd, the existing theorem gives \(48\mid C_L\) and

\[
\operatorname{CT}\mathcal A_0=\frac{2m}{3}C_L.
\]

Since \(m\) is odd, (6) is exactly the parity

\[
\frac{C_L}{48}+\frac{\operatorname{CT}\mathcal A_4}{32}\pmod2
\]

in the content-eight criterion. Thus the characteristic fourth phase disappears from this formulation, while the actual shell coefficients remain. For \(D_4=1\), equation (2) still holds, but the higher-defect theorem does not identify this expression with the full orbifold condition.

## Regular-module moment

The [local regular splitting](order-eight-local-trace.md#local-splitting) supplies \(M\cong\mathbb Z_2[C_8]^r\). Let \(E\) be an integral projection onto one free coordinate, extended by zero on the orthogonal complement. All endomorphisms in this paragraph are defined over \(\mathbb Z_2\). For an integral commuting endomorphism \(P\), define the ordinary weighted series, with coefficients in \(\mathbb Z_2\),

\[
\mathcal M_P
=\eta^{-24n}\sum_{\lambda\in L}B(\lambda,P\lambda)q^{\lambda^2/2}.
\]

The [contracted seed-moment identity](order-eight-content-four-completion.md#seed-constant-and-orbifold) gives

\[
\operatorname{CT}\mathcal M_E=\frac23 C_L,\qquad
\operatorname{CT}\mathcal M_{\nu^kE}=0\quad(1\le k\le7).
\tag{8}
\]

Indeed, the corresponding traces are eight and zero. In particular, the alternating norm operator \(\sum_{k=0}^7(-1)^k\nu^kE\) has the same constant moment as \(E\).

There is also an insertion already supported outside \(Q\):

\[
P=(1-\nu^4)E,\qquad
\operatorname{Tr}P=8,\qquad
\operatorname{CT}\mathcal M_P=\frac23 C_L.
\tag{9}
\]

Its weight vanishes on \(Q\), and

\[
B(\lambda,P\lambda)
=\frac12 B\bigl((1-\nu^4)\lambda,E(1-\nu^4)\lambda\bigr).
\]

Equations (8)–(9) are identities for complete constant moments. A congruence comparing their outside \(Q\) weights with the charge product in (1) has not been established. The trace-two obstruction for self-adjoint integral operators in this branch remains applicable.

## A nonconstant coefficient obstruction

Start with the [actual odd-neighbor example](order-eight-odd-neighbor.md), using the Leech lattice as its rank-twenty-four factor. Its rank is \(120\), its fourth defect is one, and its root system is exactly \(D_{12}^8\). Write \(P=D_{12}^+\), \(s=(1/2)^{12}\in P\), and \(a=e_1+e_2\in D_{12}\). Choose the two minus currents with alternating coordinate values \(s,-s,\ldots\) and \(a,-a,\ldots\). Their pairing is

\[
B(v,w)=8(s,a)=8.
\]

For one \(D_{12}\) block,

\[
\sum_{\alpha\in D_{12},\ \alpha^2=2}(s,\alpha)(a,\alpha)=44.
\tag{10}
\]

To see this directly, roots \(e_i-e_j\) have zero pairing with \(s\). The two roots \(\pm(e_i+e_j)\) contribute twice the number of indices from \(\{1,2\}\) in the pair; each of these two indices appears in eleven pairs. All roots in the eight blocks lie outside \(Q\). Thus the weighted root coefficient is

\[
[q]\Theta_{\mathrm{out}}=8\cdot44=352\equiv32\pmod{64}.
\tag{11}
\]

There is no weighted zero-momentum term. Hence \(\mathcal A_0+\mathcal A_4\) has coefficient \(352\) at \(q^{-4}\), which is not divisible by sixty-four. The actual critical coefficient is covered by the separate exact calculation in the odd-neighbor note; (11) concerns a different grade.

This obstruction can also occur with higher fourth defect. On \(E_8=D_8\cup((1/2)^8+D_8)\), let \(\sigma\) be two negative four-cycles, one on each group of four coordinates. Each cycle sends \((x_1,x_2,x_3,x_4)\) to \((-x_4,x_1,x_2,x_3)\). There are two sign reversals in total, so both \(D_8\) and its spinor coset are preserved. One has

\[
\chi_\sigma=\Phi_8^2,\qquad \sigma^4=-1.
\]

Its standard lift has order eight, since \(B(\lambda,\sigma^4\lambda)=-\lambda^2\) is even. A fourvolution on \(E_8\) is similarly obtained from four negative two-cycles; its standard lift has order four.

Take four copies of the primitive-eighth action and two copies of the fourvolution. This rank-forty-eight block has

\[
(r,t,s,u)=(0,0,8,8),\qquad
\rho=17/8,
\]

so its standard lift is type zero. It has no fixed or minus-one vector. Its fourth-fixed lattice consists of the two fourvolution factors and is unimodular, whereas its fourth-moving space has rank thirty-two. Therefore its fourth defect is \(2^{16}\).

Tensoring this block with the rank-\(120\) example gives an actual rank-\(168\) action with \(n=7\), the same \(K\) and \(N\), and \(D_4=2^{16}\ge4\). New roots have zero \(N\)-charge, so (11) is unchanged. In this higher-defect example the coefficient at \(q^{-6}\) is again \(352\), and again is not sixty-four-divisible. No claim about failure of the critical coefficient is made.

A bounded exact check enumerated the \(240\) roots of \(E_8\), verified preservation by both signed-cycle actions, and verified their powers. It separately enumerated the \(D_{12}\) roots to reproduce (10), and checked the rational vacuum energies \(11/32\) and \(3/8\) of the two rank-eight actions, hence \(17/8\) for the rank-forty-eight block.

## Status

The phase-free reduction and the regular-module identities are exact. The explicit coefficient in (11) rules out coefficientwise sixty-four-divisibility, including within the higher-defect branch. The unresolved target is the particular shell-and-oscillator convolution in (6).

The author and supervising reviewer independently read the complete saved note and recomputed the orbit divisibilities, oscillator congruence, regular-module moments, signed-cycle actions and weighted root coefficient. Both reviews passed, including separate bounded exact checks of the \(240\) roots of \(E_8\), the \(D_{12}\) root moment \(44\), and the added vacuum energy \(17/8\). The note is frozen at this scope; the critical parity in (6) remains open.
