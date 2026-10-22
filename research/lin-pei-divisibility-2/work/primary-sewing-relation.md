# Three-primary sewing relation

Research date: 2026-10-23. The [entry](../ENTRY.md) and the committed [characteristic OPE comparison](characteristic-ope-relation.md) were reread in full. The scope remains every VOA in the specified strongly rational holomorphic class, without unitarity or a perfect integral pairing. No earlier result or individual VOA family is rechecked.

There are three concrete advances at three. The actual weight-two quasiprimary projection preserves the cubic trace phase and sends the conformal vector directly to the desired value. The actual outgoing coordinate action detects \(n\dim V_n\bmod3\) on the doubled fixed divisor of the threefold action, as a relative determinant class. Finally, the holomorphic trace Casimir imposes a condition on the entire invariant form if this congruence fails: every Virasoro image then lies in its mod-three radical. The available OPE contraction does not yet trivialize the selected determinant class, and the resulting radical quotient is not excluded by the stated hypotheses.

## An actual translation-invariant cubic trace

Let \(R\) be the supplied DVR at three, \(K\) its fraction field, and \(M\) its coordinate hull. Write \(N=M^\vee\) for the pairing-dual lattice, \(B\) for the normalized invariant form, and \(D=\dim V_n\).

Unlike at two, the weight-two quasiprimary projection is integral:

\[
p:M_2\to M_2,\qquad p(w)=w-\frac12T L_1w,
\qquad T=L_{-1}.
\tag{1}
\]

The strong CFT-type identity \(L_1M_1=0\) gives \(L_1Tv=2v\), so \(p\) kills \(TM_1\) and is the identity on \(\ker L_1\cap M_2\). Thus it is an actual integral splitting of \(M_2\to M_2/TM_1\).

On the critical grade, put

\[
X_w=o_n(w),\qquad J_w=o_n(L_1w),\qquad
H_w=o_n(p(w))=X_w+\tfrac12J_w.
\tag{2}
\]

The invariant-form adjoint satisfies \(X_w^\dagger=X_w+J_w\) and \(J_w^\dagger=-J_w\). Taking traces of the adjoints gives

\[
\operatorname{Tr}(J_w^3)=0,
\qquad
\operatorname{Tr}(X_w^2J_w)=-\operatorname{Tr}(X_wJ_w^2).
\]

Expansion therefore gives the exact identity

\[
\boxed{\quad
\operatorname{Tr}(H_w^3)-\operatorname{Tr}(X_w^3)
=-\frac34\operatorname{Tr}(X_wJ_w^2)\in3R.
\quad}
\tag{3}
\]

Consequently the actual cubic phase is unchanged by the translation correction. It defines

\[
\theta:M_2/(TM_1+3M_2)\longrightarrow\tfrac13R/R,
\qquad
\theta([w])=\frac13\operatorname{Tr}(H_w^3)
=\frac13\operatorname{Tr}(X_w^3)\pmod R.
\tag{4}
\]

This function is additive: \(\operatorname{Tr}((A+B)^3-A^3-B^3)=3\operatorname{Tr}(A^2B+AB^2)\). Changing \(w\) by \(3v\) changes (4) integrally. Scaling by \(r\) multiplies it by \(r^3\), so over \(R/3R\) it is Frobenius-semilinear, not generally linear.

At the actual conformal state, \(p(\omega)=\omega\) and \(H_\omega=nI\). Hence

\[
\boxed{\quad
\theta(\omega)=\frac{n^3D}{3}
=\frac{nD}{3}\pmod R.
\quad}
\tag{5}
\]

The last equality uses the integer divisibility \(3\mid n^3-n\). Thus the conformal state itself gives the correct three-primary normalization: no division by \(n\) or extra energy factor is necessary. This is different from the dyadic square, where weighting the input can lose the required information.

For an actual sum of transition states, the accepted \(UF/FU\) comparison identifies the cubic trace with the cube trace of the integral vacuum-contraction matrix \(G\). Its expansion is

\[
\begin{aligned}
\operatorname{Tr}(G^3)
={}&\sum_iG_{ii}^3
+3\sum_{i<j}(G_{ii}+G_{jj})G_{ij}G_{ji}\\
&+3\sum_{i<j<k}
(G_{ij}G_{jk}G_{ki}+G_{ik}G_{kj}G_{ji}).
\end{aligned}
\tag{6}
\]

Thus actual crossed three-cycle contractions vanish in the phase modulo \(R\); they have not been omitted before applying the OPE. Equations (1)–(6) remove the translation-correction obstruction at three. They do not assert that an ordinary Zhu primitive or a global sewing relation annihilates (4). The state-domain restriction remains \(w\in M_2\); a state known only to lie in \(N_2\) need not act integrally on \(M_n\).

## The holomorphic Casimir transports the pairing

The accepted [corrected trace Casimir](nondegenerate-collision-trace.md#finite-coefficient-class) uses holomorphicity and gives

\[
\kappa_n=\frac D{12}\omega\in N_2.
\tag{7}
\]

The canonical dual is an integral \(M\)-module. Its opposite field gives an integral operation \(N\times M\to N((z))\), using the divided translation stability; over \(K\), this is the usual field under the invariant-form identification. Applying the zero mode of (7) on an arbitrary grade \(r\) therefore proves

\[
\boxed{\quad
\frac{rD}{12}M_r\subseteq N_r,
\qquad rD\,B(M_r,M_r)\subseteq12R.
\quad}
\tag{8}
\]

This uses an actual opposite OPE operation, rather than treating dual states as integral endomorphisms of \(M\). In particular, if \(3\nmid D\), then

\[
B(M_r,M_r)\subseteq3R\qquad(3\nmid r).
\tag{9}
\]

Thus a single unit pairing in any grade not divisible by three would force \(3\mid D\). When \(3\mid n\), the desired primary divisibility is already automatic; otherwise (9) is a necessary degeneration if the desired congruence fails.

The ideal statement also factors through an explicit weight-two OPE row. For the integral bilinear corrected Casimir \(K_r(x,y)\in M_2\), one has \(B(K_r(x,y),\omega)=rB(x,y)\). Thus, with \(I_\omega=B(\omega,M_2)\),

\[
rB(M_r,M_r)\subseteq I_\omega,
\qquad D I_\omega\subseteq12R.
\tag{9a}
\]

The first inclusion is the actual bilinear OPE identity; the second is the holomorphic trace-Casimir statement (7). Their composition is precisely (8).

### The full Virasoro consequence

There is a stronger mode statement. If \(3\nmid D\), then \(D\) is a unit in \(R\), and (7) gives \(\omega/3=(4/D)\kappa_n\in N_2\). Every mode of its opposite field preserves the dual output lattice, so

\[
\boxed{\quad L_mM\subseteq M\cap3N
\quad\text{for every }m\in\mathbb Z.\quad}
\tag{10}
\]

Set \(k=R/3R\), let \(\overline M=M/3M\), and let \(\mathfrak r\) be the radical of its induced pairing. Integral adjoints of all state modes show that \(\mathfrak r\) is a vertex ideal: pairing a mode applied to a radical vector can be moved to an integral mode on the other factor. Equation (10) puts every Virasoro image in this radical.

The quotient \(\mathcal V=\overline M/\mathfrak r\) is nonzero, because \(B(\mathbf1,\mathbf1)=1\). On it, every \(L_m\) acts by zero. In particular,

\[
\mathcal V_r=0\quad(3\nmid r),\qquad T=0.
\tag{11}
\]

The translation identity \(\partial_zY(a,z)=Y(Ta,z)\) then forces

\[
Y_{\mathcal V}(a,z)
\text{ to contain only powers }z^{3j}.
\tag{12}
\]

Indeed, the coefficient multiplying a mode \(a_m\) under differentiation is \(-m-1\), which is a unit in characteristic three unless \(m+1\) is divisible by three. The divided translation identity \(T T^{(i-1)}=iT^{(i)}\) also shows that every \(T^{(i)}\) with \(3\nmid i\) is zero on the quotient. Thus failure of the desired congruence forces a specific Frobenius-type degeneration of the actual modular reduction.

This description can be made literal after reduction to the residue field. If \(\mathcal Q\) is the corresponding nonzero quotient by the form radical, define

\[
\mathcal W_h=\mathcal Q_{3h},\qquad
a'_r=a_{3r+2},\qquad
T_{\mathcal W}^{(j)}=T_{\mathcal Q}^{(3j)}.
\tag{12a}
\]

These define a graded vertex algebra whose fields recover those of \(\mathcal Q\) by the variable substitution \(z\mapsto z^3\). Vacuum and creation are inherited. The divided-translation composition law follows from \(\binom{3(i+j)}{3i}=\binom{i+j}{i}\) in characteristic three. Locality follows by choosing the old locality exponent to be a multiple of three and using \((z-w)^3=z^3-w^3\); the coefficient identities are equivalently obtained by Lucas reduction of the old Borcherds identity. No new conformal vector or VOA structure on \(\mathcal W\) is asserted.

This quotient need not be a vertex centre: fields in (12) can still have poles \(z^{-3s}\), and divided translations of order \(3j\) may survive. Nor may the form radical be treated as a nilpotent error. Under the present degeneration it contains \(\omega\), and \(e=\omega/2\) satisfies \(e_1e=e\); the accepted primitive conformal line makes its reduction nonzero. Thus repeated mode-one products need not kill the radical.

No theorem here excludes this quotient. Generic strong rationality does not give a simple, nondegenerate, or flat modular reduction. Nor is a unit pairing in (9) available universally. For example, in the permitted structural case \(V_2=K\omega\), the integral conformal line is \(M_2=R\omega\). The one-pair corrected OPE Casimir \(K_r(x,y)\in M_2\) satisfies
\(B(K_r(x,y),w)=B(o_r(w)x,y)\). Pairing with \(\omega\) gives

\[
K_r(x,y)=\frac{rB(x,y)}{12n}\omega,
\qquad rB(M_r,M_r)\subseteq12nR.
\tag{13}
\]

At \(r=n\), this already forces \(B(M_n,M_n)\subseteq12R\), independently of the desired divisibility. Thus the unit-pair criterion cannot be promoted to an assumption for the entire target class. No individual family is needed for this limitation.

## The actual determinant on the doubled fixed divisor

Normalize the three finite points as \(0,1,\lambda\). Cyclic relabeling is realized by

\[
f(Z)=\frac{Z-1}{\lambda-1},\qquad
\sigma\lambda=\frac1{1-\lambda}.
\tag{14}
\]

At the outgoing point \(\infty\), use \(w=1/Z\). Its actual local-coordinate change is

\[
f_\infty(w)=\frac{(\lambda-1)w}{1-w},
\qquad a_1=\lambda-1.
\tag{15}
\]

The formal coordinate action preserves the finite filtration \(M_{\le n}\), and its action on \(\operatorname{gr}_nM\) is \(a_1^n\). Therefore the genuine relative determinant line

\[
\mathcal L_n=\det M_{\le n}\otimes(\det M_{\le n-1})^{-1}
\tag{16}
\]

has coordinate character \(a_1^{nD}\). This uses the filtration and includes its lower-weight Möbius corrections; it does not assume that \(M_n\) is itself stable under every coordinate change.

The fixed divisor is \(\lambda^2-\lambda+1=0\). In characteristic three, put \(z=\lambda+1\). Its algebra becomes

\[
A=k[z]/(z^2),\qquad
\sigma z=\frac z{1+z}=z\text{ in }A,
\qquad a_1=1+z.
\tag{17}
\]

Thus the base action is trivial on the whole doubled divisor, but the line action is

\[
\boxed{\quad g|_{\mathcal L_n}=1+nDz.\quad}
\tag{18}
\]

It is invisible on the reduced point \(z=0\). Since the base action is the identity, multiplying a frame by a unit of \(A\) cannot alter (18). Consequently an equivariant nonvanishing trivialization of this selected line over the doubled divisor exists if and only if \(nD=0\) in \(k\), equivalently \(3\mid nD\).

There is a precise relative trace interpretation. The split augmentation \(A\to k\) identifies

\[
K_1(A,(z))\cong1+zk\cong(k,+),
\qquad [g]\longmapsto nD.
\tag{19}
\]

Here both rings are local and commutative, so the ordinary \(K_1\) is detected by determinant. The first relative differential of the actual action is

\[
d\log\det g=nD\,dz\in\Omega^1_{A/k};
\tag{20}
\]

the relation \(d(z^2)=2z\,dz=0\) makes this expression exact as written. This is a concrete coordinate-action class, not a conjectural orientation from the VOA to \(\mathrm{TC}\).

### What the existing OPE contraction trivializes

The actual creation map in the finite \(UF/FU\) comparison has an input-label bundle \(\operatorname{gr}_nM\), with the same determinant character as (16). Its canonical dual-label bundle has the inverse character. Thus the canonical coevaluation cancels

\[
(1+nDz)(1-nDz)=1.
\tag{21}
\]

It gives an equivariant pairing, not a trivialization of the single determinant line against a trivially acted-on multiplicity space. In same-state coordinates, the Gram matrix changes as \(G\mapsto a_1^{2n}G\), and its inverse as \(G^{-1}\mapsto a_1^{-2n}G^{-1}\). The propagator has the same cancellation. This bookkeeping is valid generically even when the inverse Gram matrix is nonintegral; no integral higher-genus vacuum section is assumed.

Accordingly (18) identifies a sharp selected extension condition, but the existing OPE determinant comparison does not prove that condition. A vanishing of ordinary \(p\)-curvature would not suffice either: for the Euler derivation \(\partial=t\,d/dt\) and an integer weight \(a\), the logarithmic connection \(\nabla_\partial=\partial-a\) has \(p\)-curvature \(a-a^3=0\) in characteristic three. Its determinant can still retain the exponent modulo three at the boundary.

## An explicit coordinate decomposition in characteristic three

The remaining coordinate contribution can be located more precisely using actual modes. For this paragraph reduce to the residue field \(\kappa=R/\mathfrak m\), and write \(\overline M\) for that reduction. Put

\[
S=L_1,\quad T=L_{-1},\quad H=L_0,\qquad
C=TS-H(H-1).
\tag{22}
\]

Divided-coordinate stability gives \(S^3=T^3=0\), while integer grading gives \(H^3=H\). The usual \(\mathfrak{sl}_2\) commutators show that \(C\) commutes with \(S,T,H\), and

\[
0=T^3S^3
=\prod_{j=0}^2\bigl(C+(H-j)(H-j-1)\bigr)
=C^2(C-1).
\tag{23}
\]

The last equality follows on each \(H\)-eigenspace: the three scalar terms are \(0,0,2\). Thus \(P=C^2\) is a projector, and \(Q=1-P\) has \(C^2Q=0\).

Using \(ST=C+H(H+1)\) and \(TS=C+H(H-1)\) gives actual translation isomorphisms

\[
P\overline M_{3k+2}\cong P\overline M_{3k+3}
\cong P\overline M_{3k+4},
\qquad
Q\overline M_{3k+1}\cong Q\overline M_{3k+2}.
\tag{24}
\]

The inverses are \(S\) on the first triples and \((2-C)S\) on the second pairs. Also \(P\overline M_0=P\overline M_1=0\), by the absence of negative grades.

Writing \(d_r=\dim V_r\) and

\[
a_k=\dim_\kappa Q\overline M_{3k},\quad
b_k=\dim_\kappa Q\overline M_{3k+1},\quad
p_k=\dim_\kappa P\overline M_{3k+2},\quad p_{-1}=0,
\]

one obtains exact integer identities

\[
d_{3k}=a_k+p_{k-1},\qquad
d_{3k+1}=b_k+p_{k-1},\qquad
d_{3k+2}=b_k+p_k.
\tag{25}
\]

Complete coordinate triples and pairs have zero energy residue modulo three. The selected first-jet coefficient is therefore the explicit boundary contribution

\[
nd_n\equiv
\begin{cases}
b_k+p_{k-1},&n=3k+1,\\
-b_k-p_k,&n=3k+2.
\end{cases}
\tag{26}
\]

This does not assert that holomorphicity kills these ranks. It identifies the actual coordinate subquotients to which a proposed cancellation would have to apply.

## The universal threefold twisted-sector comparison

A second possible source of the required determinant relation is the genuine threefold permutation sewing of \(V^{\otimes3}\). Its twisted module has underlying space \(V\) and

\[
L_0^{\mathrm{tw}}=\frac{L_0+8n}{3}.
\tag{27}
\]

This is the general permutation-twisted construction of [Barron–Dong–Mason, Theorem 3.9](https://arxiv.org/pdf/math/9803118v2), without a unitarity hypothesis. Put \(\zeta=e^{2\pi i/3}\). The ground-fixing lift of the cycle is \(A_0=\zeta^{L_0}\), whose action on \(V_n\) has determinant \(\zeta^{nD}\). The lift selecting integral orbifold weights is instead

\[
A_{\mathrm{int}}=e^{2\pi iL_0^{\mathrm{tw}}}
=\zeta^{-n}A_0,
\tag{28}
\]

and acts identically on that grade. The distinction follows from the lift conventions in [van Ekeren–Möller–Scheithauer, Proposition 5.8 and Theorem 5.13](https://arxiv.org/html/1507.08142v3#S5). Thus triviality of the second lift does not prove that the determinant of the first is trivial.

Contragredience pairs the cycle and inverse-cycle twisted sectors. A transposition exchanges them, giving eigenvalues \(\zeta^n\) and \(\zeta^{-n}\), each with multiplicity \(D\). Their determinant product is one for every \(D\); the induced pairing is a self-adjointness relation for the cycle, not an isometry of the individual sector.

For completeness, this universal construction also fixes the character constraint. Write \(f(\tau)=q^{-n}\sum_m d_mq^m\). The type-zero orbifold character is

\[
f_{\mathrm{orb}}(\tau)
=\frac13\left(f(\tau)^3+2f(3\tau)
+2\sum_{j=0}^2f((\tau+j)/3)\right).
\tag{29}
\]

The twisted lowest weights \(8n/3\) are positive, so this is within the strongly rational cyclic-orbifold construction. Its critical constant coefficient is
\(\bigl([q^0]f^3+8D\bigr)/3\). Its integrality is automatic from \(f(q)^3\equiv f(q^3)\pmod3\). This actual universal orbifold relation supplies no additional congruence on \(nD\); its new central-charge parameter is \(3n\), where the three-primary target is already automatic.

## Remaining selected trivialization

At three, the actual cubic phase can now be applied to the conformal state with the correct normalization and no translation denominator. The actual coordinate determinant produces a first infinitesimal obstruction, invisible at the reduced fixed point, and the holomorphic Casimir imposes the full radical condition (10) if the target fails.

The unresolved step is a holomorphic OPE construction trivializing the single line (16) over the doubled fixed divisor, or another selected relation annihilating (4) without discarding its value. Canonical duality cancels two opposite line characters, the threefold orbifold changes the lift normalization, and the radical quotient is not ruled out by generic holomorphicity. No full integral higher-genus section, integral perfect VOA pairing, or \(\mathrm{TC}\) orientation has been inferred. The three-primary divisibility remains open in this approach.
