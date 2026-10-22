# Characteristic relation from the OPE transition

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full. The scope is the full strongly rational holomorphic class, without unitarity, a perfect integral invariant form, or a finite residue field. Earlier results are used without another audit.

The characteristic construction admits an actual integral sewing relation: a finite sum of the states \(S_N(u,v)\) has the same characteristic determinant as its matrix of vacuum contractions. This relation retains every crossed contribution to the second Witt coordinate. Inserting the conformal energy once produces a definite additional determinant factor, rather than a cancellation. The actual higher-Zhu order tower and, conditionally, the derived pairing-order recollement identify which ordinary patching and exact-sequence relations can act on this class.

These are OPE-to-characteristic comparisons. They do not supply the additional selected relation forcing \(n\dim V_n=0\pmod4\).

## Notation and the accepted characteristic map

Let \(R\) be the supplied characteristic-zero DVR at two, \(K\) its fraction field, \(k=R/2R\), and \(M\) its coordinate hull. Let \(B\) be the integral, generically nondegenerate invariant form. For a grade \(N\ge1\), write

\[
P=M_N,\qquad d=\operatorname{rank}_R P,\qquad
j(v)=B(v,-)\in P^*,\qquad E=\operatorname{End}_R(P).
\tag{1}
\]

The [actual transition state](critical-transition-state.md) is

\[
S_N(u,v)=\operatorname{Res}_z
\frac{(1+z)^{2N}}{z^{2N+1}}
Y(u,z)(-1)^N e^{L_1}v.
\tag{2}
\]

It lies in \(O_{N-1}^{\mathrm{pres}}(M)\), has zero full zero mode below grade \(N\), and has critical zero mode \(u\otimes j(v)\). The direct integral proof includes the inhomogeneous second input. Thus the transition operators used below come from actual states, at residue two without invoking associativity of the unsaturated Zhu presentation.

For a finite free module and its endomorphism \(X\), use

\[
\mathcal C_X(z)=\det(1-zX)^{-1},\qquad
\chi_2(X)=(\operatorname{Tr}X,-c_2(X))\pmod2\in W_2(k).
\tag{3}
\]

These are the inverse-characteristic convention and its first two two-typical Witt coordinates. The accepted unital map

\[
\gamma_2:W_2(k)\to R/4R,
\qquad(a,b)\mapsto\widetilde a^{\,2}+2\widetilde b
\tag{4}
\]

is valid for ramified \(R\). It gives \(\gamma_2\chi_2(X)=\operatorname{Tr}(X^2)\pmod4\). The critical arithmetic question is the vanishing of \(n\gamma_2\chi_2(I_{M_n})\), with the energy factor outside the raw identity class. No integral Frobenius lift is used.

## An actual determinant sewing identity

Choose finitely many pairs \(u_i,v_i\in M_N\), \(1\le i\le r\), and form the actual state

\[
a=\sum_{i=1}^r S_N(u_i,v_i).
\]

Define creation and annihilation matrices

\[
U:R^r\to P,\quad Ue_i=u_i,
\qquad
F:P\to R^r,\quad F(w)=(B(v_i,w))_i.
\tag{5}
\]

The critical operator and the reversed, vacuum-side contraction are

\[
X=\rho_N(a)=UF,
\qquad G=FU=(B(v_i,u_j))_{ij}.
\tag{6}
\]

Both matrices are integral. Sylvester's determinant identity gives

\[
\boxed{\quad
\det(1-z\rho_N(a))=\det(1-zG),
\qquad \chi_2(\rho_N(a))=\chi_2(G).
\quad}
\tag{7}
\]

For example, eliminate either diagonal block of
\(\begin{psmallmatrix}I&zU\\F&I\end{psmallmatrix}\) over \(R[z]\); this proves the polynomial identity without dividing by a Gram determinant. Equation (7) is an actual change of cut in the finite creation-annihilation operation. It does not identify the canonical dual lattice with \(M_N\).

The first two characteristic coordinates are completely explicit:

\[
\begin{aligned}
\operatorname{Tr}X&=\sum_iG_{ii},\\
c_2(X)&=\sum_{i<j}(G_{ii}G_{jj}-G_{ij}G_{ji}).
\end{aligned}
\tag{8}
\]

Thus the crossed four-leg contraction is part of the characteristic sewing identity. If \(X_i=u_i\otimes j(v_i)\), Witt addition gives the equivalent formula

\[
\boxed{\quad
\chi_2\!\left(\sum_iX_i\right)
=\sum_i{}^{W}\chi_2(X_i)
+V\!\left(\sum_{i<j}G_{ij}G_{ji}\pmod2\right),
\quad V(b)=(0,b).
\quad}
\tag{9}
\]

Indeed \(\chi_2(X_i)=(G_{ii},0)\), and the second Witt coordinate of their sum is \(-\sum_{i<j}G_{ii}G_{jj}\). The last term in (9) restores precisely the missing crossed contractions. After (4), it contributes \(2\sum_{i<j}G_{ij}G_{ji}\pmod4\).

If an integral factorization \(UF=I_P\) is available, then \(FU\) is a rank-\(d\) idempotent on \(R^r\), and

\[
\mathcal C_{UF}(z)=\mathcal C_{FU}(z)=(1-z)^{-d}.
\tag{10}
\]

The sewing relation therefore transports the marked class exactly; it does not make it zero. The canonical factorization using the pairing-dual basis is defined over \(K\). Its input tensor is integral in \(M_N\otimes M_N\) precisely under the previously recorded discriminant condition. Other integral state representatives are not excluded.

## The energy insertion has an exact defect

Let \(C:U_h\to W_{h+r}\) and \(A:W_{h+r}\to U_h\) be actual homogeneous creation and annihilation maps of opposite shifts. Write \(X=CA\), \(T=AC\). Unweighted characteristic sewing gives \(\det(1-zX)=\det(1-zT)\), but the energy operators satisfy

\[
H_WC-CH_U=rC.
\tag{11}
\]

Hence, for every \(m\ge1\),

\[
\operatorname{Tr}_W(H_WX^m)
-\operatorname{Tr}_U(H_UT^m)
=r\operatorname{Tr}_U(T^m).
\tag{12}
\]

This follows by moving \(A\) around the finite matrix trace and using (11). In characteristic-series form,

\[
\frac{\mathcal C_X(z)^{h+r}}{\mathcal C_T(z)^h}
=\mathcal C_T(z)^r.
\tag{13}
\]

For the actual transition (5), the reverse channel is a sum of vacuum lines: \(h=0\), \(r=N\). At the second ghost coordinate,

\[
\boxed{\quad
\operatorname{Tr}_P(H_PX^2)
=N\operatorname{Tr}(G^2)
=N\bigl((\operatorname{Tr}G)^2-2c_2(G)\bigr).
\quad}
\tag{14}
\]

At the raw identity and \(N=n\), this is exactly \(n\dim V_n\). Thus product cyclicity and the true vacuum contraction retain the desired value, but the conformal energy is not an intertwining endomorphism of the creation map. Declaring the vacuum-side weighted trace zero discards the defect (11), which is exactly what the comparison must control.

There is also a precise formula when different channels have different shifts. Let \(R_s=\operatorname{diag}(r_i)\) on their direct sum, and let \(T\) be the reversed contraction matrix. It need not commute with the lower-grade energy. Introduce an auxiliary unit \(q\) and write

\[
\det(1-zq^{R_s}T)=1-a(q)z+b(q)z^2+O(z^3),
\qquad D_q=q\frac{d}{dq}.
\]

Then

\[
\left(aD_qa-D_qb\right)_{q=1}
=\operatorname{Tr}(R_sT^2)
=\sum_i r_i\operatorname{Tr}(T_{ii}^2)
+\sum_{i<j}(r_i+r_j)\operatorname{Tr}(T_{ij}T_{ji}).
\tag{15}
\]

To prove this, differentiate \(\log\det(1-zq^{R_s}T)\) and take its coefficient of \(z^2\). The right side is integral, and expansion of the first two determinant coefficients yields the left side without retaining a denominator. Formula (15) identifies the mixed energy correction that a sum of channels must satisfy. It is not legitimate to replace it by a sum of separate rank-one characteristic values.

## Which chain relation the characteristic map respects

The relevant exact structure is the category of perfect complexes with an endomorphism. For a bounded finite-free complex \(C\) and a chain map \(f\), its characteristic series is

\[
\mathcal C(C,f;z)=\prod_i\det(1-zf_i)^{-(-1)^i}.
\tag{16}
\]

It is multiplicative on endomorphism-compatible exact triangles and is unchanged by chain homotopy of \(f\). For the latter assertion, pass to \(K\), where the product is the corresponding alternating product on cohomology, and then use the injection \(R[[z]]\hookrightarrow K[[z]]\). In particular, an actual null-homotopic chain endomorphism gives the trivial characteristic series. A relation among states alone supplies neither the compatible complex nor its endomorphism homotopy.

This is the characteristic invariant encoded by the reduced endomorphism \(K\)-theory to \(\mathrm{TR}\) trace: [Campbell–Lind–Malkiewich–Ponto–Zakharevich, Theorems 8.21 and 9.9](https://arxiv.org/pdf/2005.04334) identify its ghost coordinates with traces of iterates and its degree-zero value with the characteristic polynomial. We use the inverse-characteristic convention (3), differing by additive inversion in the Witt group. No factorization of an arbitrary endomorphism trace through \(\mathrm{TC}\) is assumed.

The actual OPE relation (7) is compatible with this characteristic trace. The additional energy insertion is compatible only after retaining (12) or (15). Consequently, an endomorphism-compatible chain relation proving the selected vanishing must also account for that shift correction. It cannot consist solely of the unweighted change of cut.

## The actual old-grade and critical-grade square

Let \(B_N\) be the finite physical state-zero-mode order on grades \(0,\ldots,N\), let \(B_{N-1}\) be its old-grade image, and let \(C_N\subseteq E\) be its critical projection. Put

\[
I_N=\ker(B_N\to B_{N-1})\subseteq C_N,
\qquad D_N=C_N/I_N.
\tag{17}
\]

For an old-grade element, choose a lift to \(B_N\) and take its critical component modulo \(I_N\). This defines a surjection \(B_{N-1}\to D_N\), independent of the lift, and gives an actual pullback square

\[
\boxed{\quad B_N=B_{N-1}\times_{D_N}C_N.\quad}
\tag{18}
\]

Generic holomorphicity splits the finite-grade matrix blocks, so \(D_N\) is torsion over \(R\). The [state transition](critical-transition-state.md) puts \(T_N=P\otimes j(P)\) inside \(I_N\), with the existing discriminant bound. These statements concern physical associative orders at both primes, not a claimed native presentation at two.

The low-degree Milnor patching sequence is

\[
K_1(D_N)\xrightarrow{\partial}K_0(B_N)
\longrightarrow K_0(B_{N-1})\oplus K_0(C_N)
\longrightarrow K_0(D_N).
\tag{19}
\]

Its application here needs only the surjections in (18), rather than a Tor-unitality assertion or a full excision theorem for \(\mathrm{TC}\). The characteristic effect of its first map can be computed directly. A patching class \(\partial u\) is represented by a projective module \(P_u\) obtained by gluing free modules on the two sides, minus the corresponding free \(B_N\)-module. Both restrict to the identical free \(C_N\)-module. Applying the critical functor

\[
Q\longmapsto Q\otimes_{B_N}P
\tag{20}
\]

therefore gives the same finite free \(R\)-module on both terms. For identity endomorphisms, their characteristic series cancel exactly. The same is true for compatible endomorphism patching when the critical endomorphism is fixed on both terms.

Thus these ordinary congruence-patching boundaries cannot change the selected characteristic class. This is a statement about the actual new/old higher-Zhu square and its endomorphism restriction, not an argument using ordinary Hochschild degree zero. Additional endomorphism data on a patching class could matter; the underlying projective patch alone does not supply it.

## A conditional derived comparison through the pairing order

There is a stronger positive exact-sequence statement when the pairing-value ideal is the unit ideal:

\[
J=B(P,P)=R.
\tag{21}
\]

This does not require a perfect pairing, but it is not asserted universally. Choose \(p,v\in P\) with \(B(v,p)=1\). The actual state \(S_N(p,v)\) has critical operator \(e=p\otimes j(v)\), an idempotent. In the actual state suborder

\[
A=R\oplus T_N,
\]

the accepted [pairing-order calculation](critical-order-descent.md#the-finite-resolution-case-and-its-exact-trace) gives

\[
eAe=R,\qquad Ae\cong P,\qquad eA\cong j(P),
\qquad Ae\otimes_R eA\xrightarrow{\sim}T_N.
\tag{22}
\]

The outer bimodules are finite free over \(R\). Thus the displayed tensor product is also derived, and \(T_N\) is a stratifying ideal. The quotient is the vacuum algebra \(R\), which is perfect over \(A\) by the already established length-one resolution. The resulting perfect-category sequence is

\[
\operatorname{Perf}(R)_{\mathrm{crit}}
\xrightarrow{Ae\otimes_R-}\operatorname{Perf}(A)
\xrightarrow{R\otimes_A^{\mathbf L}-}
\operatorname{Perf}(R)_{\mathrm{vac}}.
\tag{23}
\]

It is split exact: restriction along the augmentation supplies the fully faithful right adjoint of the quotient, and the kernel is generated by \(Ae\). These functors preserve perfect objects under (22) and the finite resolution. The functorial recollement triangle also applies to objects with an endomorphism, so in this particular situation the corresponding endomorphism-category sequence is split exact. This is not a claim that forming an endomorphism category preserves every arbitrary localization.

The endomorphism category here is \(\operatorname{Fun}(B\mathbb N,\operatorname{Perf}(A))\), whose objects are perfect over \(A\); it is not being replaced by \(\operatorname{Perf}(A[t])\). [Blumberg–Gepner–Tabuada, Definition 3.5 and Theorem 3.10](https://arxiv.org/abs/1302.1214) prove the additivity of endomorphism \(K\)-theory on split-exact sequences, which is the property used for (23).

Consequently the relative endomorphism \(K\)-theory of \(A\to R_{\mathrm{vac}}\) is the endomorphism \(K\)-theory of \(R_{\mathrm{crit}}\). The critical embedding, followed by forgetting to \(R\), sends

\[
(X,f)\longmapsto(P\otimes_R X,1\otimes f),
\qquad
\mathcal C_{1\otimes f}(z)=\mathcal C_f(z)^d.
\tag{24}
\]

In particular, the relative generator with identity endomorphism maps to the actual marked characteristic series \((1-z)^{-d}\). The derived vacuum transition has not killed the critical class: its physical multiplicity is exactly \(d\). This explains the surviving rank within an actual integral derived comparison, including the nonperfect cases satisfying (21).

### A relative endomorphism lift of the actual state

An actual critical operator \(a:P\to P\) need not be \(A\)-linear, so it must not simply be declared an endomorphism of the left \(A\)-module \(Ae\). There is a correct relative lift. Here \(a\) denotes the physical operator, rather than its chosen state preimage. For \(a\in T_N\), right multiplication \(R_a:A\to A\) is left \(A\)-linear, and the actual ideal sequence gives an endomorphism-compatible triangle

\[
(T_N,R_a)\longrightarrow(A,R_a)\longrightarrow(R,0).
\tag{24a}
\]

Under the critical equivalence in (23), its first term is

\[
(T_N,R_a)
\cong Ae\otimes_R(Q,q\mapsto qa),
\qquad Q=j(P).
\tag{24b}
\]

The operator \(q\mapsto qa\) on \(\!Q\) has the same characteristic polynomial as \(a\) on \(P\). Over \(K\) it is the transpose action on the perfect dual; equality of the two integral polynomials then holds over \(R\). Thus the relative endomorphism \(K\)-class of (24a), followed by this critical Morita functor and the characteristic trace, is **exactly** the characteristic class of the actual state operator. It includes all finite sums in (6).

More generally, any actual critical operator preserving \(Q\) acts by right multiplication on \(T_N\), so (24b) still gives a relative perfect endomorphism object under (21), even when that operator is not itself in \(T_N\). The triangle (24a) is only asserted when right multiplication extends to \(A\).

The normalization of these functors matters. The Morita image of \((T_N,R_a)\) is the rank-\(d\) object \((Q,qa)\) and has precisely \(\mathcal C_a\). Forgetting \((T_N,R_a)\) directly to \(R\) would instead give its \(d\)-th power. Likewise the Euler relation \([A]-[R]=d[Ae]\) has critical Morita multiplicity \(d\), whereas its underlying \(R\)-rank difference is \(d^2\). The comparison above uses the former and introduces no rank square.

When \(J\ne R\), the accepted pairing-order Tor calculation has nonzero groups in arbitrarily high degrees, so (23) is not being extended to a finite perfect recollement by assumption. The finite physical order tower (18) and the determinant relation (7) remain available.

### The same relation in the full higher-Zhu tower

Under (21), the actual idempotent also lies in \(B_N\), and the same calculation gives

\[
B_Ne=P,\qquad eB_N=Q,\qquad eB_Ne=R,
\qquad B_Ne\otimes_R eB_N\cong T_N.
\tag{24c}
\]

For the first equality, the rank-one ideal already generates every column. For the second, it already generates every row in \(Q\), while the adjoint stability of actual state modes prevents any larger row lattice. Thus \(T_N\) is a stratifying ideal in the full state order too. Its quotient \(\overline B_N=B_N/T_N\) has a projective \(B_N\)-resolution of length at most one. The compact split-exact sequence is therefore

\[
\operatorname{Perf}(R)_{\mathrm{crit}}
\longrightarrow\operatorname{Perf}(B_N)
\longrightarrow\operatorname{Perf}(\overline B_N),
\tag{24d}
\]

and the corresponding endomorphism \(K\)-theory sequence is split exact.

The quotient in (24d) is **not** the old-grade order. There remains the actual surjection

\[
\overline B_N\longrightarrow B_{N-1},
\qquad\ker=I_N/T_N,
\tag{24e}
\]

whose kernel is finite \(R\)-torsion with the accepted discriminant annihilator. No nilpotence, Tor-unitality, or excision theorem for this remaining quotient is assumed.

The [full-field transition relation](critical-quotient-relation.md) now identifies this remaining kernel exactly. If \(\tau_m\) is the \(R\)-torsion in \(A_m^{\mathrm{pres}}\), then

\[
\operatorname{im}(K_N^{\mathrm{pres}}\to I_N)=T_N,
\qquad I_N/T_N\cong\operatorname{coker}(\tau_N\to\tau_{N-1}).
\tag{24h}
\]

The quotient acts faithfully by actual fields on \(M_N^\#/M_N\). Thus (24e) retains a specified presentation-torsion defect, not an unspecified difference of orders. The equality itself holds without the extra unit-ideal hypothesis (21).

For an actual critical state operator \(a\in I_N\), the ideal sequence in the full order gives the precise endomorphism relation

\[
(T_N,R_a)\longrightarrow(B_N,R_a)
\longrightarrow(\overline B_N,R_{\bar a}).
\tag{24f}
\]

The critical Morita image of its first term is again \((Q,q\mapsto qa)\), with characteristic polynomial equal to that of \(a\) on \(P\). Thus (24f) compares the actual characteristic class to the full new/old order tower, retaining the finite discrepancy (24e).

The raw selected identity does not require an integral coevaluation input tensor. Under (21), use the canonical triangle

\[
(T_N,\mathrm{id})\longrightarrow(B_N,\mathrm{id})
\longrightarrow(\overline B_N,\mathrm{id}).
\tag{24g}
\]

Its relative endomorphism class has critical Morita image \((Q,\mathrm{id})\), hence characteristic series \((1-z)^{-d}\) and second ghost value \(d\). At \(N=n\), the required value is obtained by the external energy factor \(n\), or by the bivariate derivative in (15). Replacing the identity endomorphism in (24g) by right multiplication by the energy operator would give the critical endomorphism \(nI\), whose second ghost is \(n^2d\). That replacement loses the selected information when \(n\equiv2\pmod4\).

There is a useful distinction between that relative relation and forgetting everything to \(R\). The quotient \(\overline B_N\) is perfect over the DVR, and \(R_{\bar a}\) is zero after passage to \(K\), since \(a\) is supported only on the removed critical block. Its characteristic series as a perfect \(R\)-complex is therefore exactly \(1\), by (16). A secondary invariant of its torsion could require further data, but its ordinary perfect-complex characteristic does not alter the selected carry. The critical Morita term of (24f), rather than that vanished torsion characteristic, retains the desired class.

## The actual primitive carries the Witt unit

Under (21), the same state \(S_N(p,v)\) is a literal preceding-level Zhu relation, but its critical operator is the rank-one idempotent \(e\). As a finite \(R\)-module with endomorphism,

\[
(P,e)\cong(R,1)\oplus(\ker j(v),0).
\tag{25}
\]

Hence its reduced endomorphism class and characteristic value are the Witt unit:

\[
\chi_2(e)=(1,0),\qquad\gamma_2\chi_2(e)=1\pmod4.
\tag{26}
\]

This actual OPE primitive prevents a functorial characteristic or \(\mathrm{TR}\) comparison from annihilating every preceding-level Zhu relation while preserving physical zero modes. It does not exclude a specially corrected relation for the full marked identity.

Neither duality nor the ordinary Witt Frobenius condition removes this unit. The adjoint \(e^\dagger\) is the actual operator of \(S_N(v,p)\), and has the same characteristic value. Therefore

\[
\chi_2(e\oplus e^\dagger)=2(1,0)=V(1)=(0,1),
\qquad \gamma_2V(1)=2\pmod4.
\tag{27}
\]

Pairing the primitive with its dual retains exactly the nonzero second carry. At Witt length two in characteristic two, restriction is \(R(a,b)=a\) and Frobenius is \(F(a,b)=a^2\), so both kill this carry. More generally, the constant classes \(d[1]\) at all Witt lengths are already compatible with Frobenius and restriction. The coordinatewise injections \(W_r(\mathbb F_2)\hookrightarrow W_r(k)\) show that ramification does not turn the integer rank carry into zero. This excludes cancellation based only on those Witt compatibility conditions, without assuming any new comparison from the integral VOA to \(\mathrm{TC}\).

## The remaining selected relation

The finite actual OPE comparison now preserves the full characteristic determinant, not only its trace. Formula (9) identifies the crossed contraction needed for the second Witt coordinate, and (14)–(15) identify the exact defect from inserting conformal energy once. The actual old/critical order square gives ordinary patching relations invisible to the selected characteristic, while the conditional derived pairing-order comparison transports a nonzero critical generator with multiplicity \(d\).

What remains is an endomorphism-compatible relation specific to the selected global sewing class, whose characteristic contribution cancels the energy-shift factor modulo four. Generic holomorphicity gives the zeroth Zhu algebra and the generic block decomposition used above; it does not supply that extra relation. A derived chiral sewing comparison would need an integral perfect complex or another justified trace-domain construction, its actual endomorphism homotopy, and control of the same mixed-dual discriminant. The characteristic trace of such data would then respect chain homotopies as in (16).

No passage here identifies \(M\) with its canonical dual, removes the Frobenius twist in the alternating Tate carrier, or asserts a native associative presentation at residue two. The universal divisibility remains unproved; the new forward datum is the actual determinant sewing identity together with its explicit once-weighted defect and relative-order comparison.
