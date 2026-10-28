# A spectral boundary for the complete ternary return

Research date: 2026-10-28. In the current-free case, monic integrality of the final critical scalar has exactly the strength of the ternary target. A stronger proposed source for it, a finite integral algebra containing all vacuum-normalized triple-return paths, is false. An actual retained ground-channel path already has a nonintegral eigenvalue for the Moonshine VOA, including at the critical outer grade. The proof retains all three intertwiners and their original cap normalization.

The full [entry](../ENTRY.md) was read. The results below are author derivations awaiting independent review. No integral twisted lattice, integral fused state, or positivity hypothesis is introduced. The Moonshine example is one boundary test of an intermediate construction, not a scan of character divisibility.

## Original source

Let

\[
V_1=0,\qquad c_V=24n,\qquad W=V^{\otimes3},\qquad c_W=72n,
\qquad h=\frac{8n}{3},\qquad a=P_V(0).
\]

Work over the finite coefficient field \(K\) of the complete crossed line supplied by [integral return descent](ternary-integral-return.md#descent-of-the-complete-crossed-line), and let \(R\) be a DVR of \(K\) above three. Normalize the valuation by \(v_3(3)=1\). The case \(a=0\) has zero final scalar and needs no nonzero vacuum anchor.

Use the original geometric sheet and cap normalization from [the finite ternary source](ternary-jacobi-source.md):

\[
\kappa_V=3^{-6n}a,\qquad b=3^{6n}v_2=\frac{2a}{9}\Omega,
\qquad \Omega=\omega_1+\omega_2+\omega_3.
\tag{1}
\]

The last equality is the current-free specialization of the [complete state identity](ternary-torsion-trace-relation.md). The selected kernel remains the actual finite sum over

\[
w\le3n,\qquad |r|\le6n,\qquad k+\ell\le36n.
\tag{2}
\]

Let \(\mathsf A=(1,-n)\) be the bare twist simple object, and let \(p\in P_0[h]\), \(q\in Q_0[h]\) be the bare ground vectors, with the prescribed opposite cap equal to one. At \(\delta=0\), the actual maps in the retained path are

\[
U_0[w]\xrightarrow{\mathsf R_w=u_{w-1}}Kp
\xrightarrow{\mathsf M=u_{h-1}}Kq
\xrightarrow{\mathsf L_w=u_{2h-w-1}}U_0[w],
\qquad \mathsf M(p)=\kappa_Vq.
\tag{3}
\]

Thus \(T_{w,0}=\operatorname{Tr}(\mathsf L_w\mathsf M\mathsf R_w)\), with all three intertwiners retained. Its anomaly-normalized return operator is

\[
E_w=3^{6n}\mathsf L_w\mathsf M\mathsf R_w.
\tag{4}
\]

Changing bases or paired lattices conjugates \(E_w\); it does not change its spectrum.

## An actual nonintegral return spectrum

**Proposition.** In the normalization (1)–(3), the retained operators \(E_2\) and \(E_3\) each have rank at most one and, when \(a\ne0\), have the nonzero eigenvalue

\[
\boxed{\rho=\frac{16na}{81}.}
\tag{5}
\]

Only the ground intermediate grades \(k=\ell=0\) are used. Both outer grades occur in (2) for every \(n\ge1\).

To prove this, retain the actual normalized opposite-twist OPE. Its stress and first stress-descendant coefficients are fixed by the Virasoro Ward identity:

\[
\mathsf L_2(q)=\frac{2h}{c_W}\Omega=\frac2{27}\Omega,
\qquad
\mathsf L_3(q)=\frac h{c_W}T\Omega=\frac1{27}T\Omega.
\tag{6}
\]

The original pairings are \(B(\Omega,\Omega)=c_W/2=36n\) and \(B(T\Omega,T\Omega)=2c_W=144n\). These Gram factors are retained in (6); no perfect replacement pairing or positive norm is being used.

There is no additional component in these two grades. Since \(V_1=0\), every state of \(W_2\) or \(W_3\) has only one nonvacuum tensor entry. The seed decompositions are \(V_2=\mathbb C\omega\oplus\mathcal P_2\) and \(V_3=\mathbb CT\omega\oplus T\mathcal P_2\oplus\mathcal P_3\), where \(\mathcal P_d\) denotes the Virasoro-primary space. In the canonical two-twist cover, a seed primary in that entry gives a sphere one-point function, which vanishes. The derivative of a weight-two primary also gives zero. Only the stress tensor and its first derivative survive. This is an application of the actual [permutation-cover correspondence, Gui, Theorem 2.2.6](https://arxiv.org/html/2111.04662v3#S2.SS2), consistent with the explicit [Barron–Dong–Mason twisted-module construction](https://arxiv.org/abs/math/9803118); it is not a generic assertion about an arbitrary simple current.

Skew creation, with the inherited branch, gives

\[
\mathsf R_2(\Omega)=hp,\qquad \mathsf R_3(T\Omega)=2hp.
\tag{7}
\]

The first identity is the ground coefficient of
\(Y(u,z)\Omega=e^{zT}Y(\Omega,-z)u\). The second also follows directly from
\(u_2T\Omega=Tu_2\Omega+2u_1\Omega=2hp\).

Equations (3), (6), and (7) show

\[
E_2(\Omega)=a\frac{2h^2}{c_W}\Omega,
\qquad
E_3(T\Omega)=a\frac{2h^2}{c_W}T\Omega.
\]

Since \(2h^2/c_W=16n/81\), this proves (5). The calculation never replaces a return through a ground line by the rank of that line.

### A failure at the actual critical grade

Take the strongly rational holomorphic Moonshine VOA. Its central charge and character are recorded in [Borcherds, §3](https://math.berkeley.edu/~reb/papers/monster/monster.pdf), and its regularity is proved by [Dong–Li–Mason](https://arxiv.org/abs/q-alg/9508018). It has

\[
n=1,\qquad V_1=0,\qquad Z_V=j-744,\qquad a=-744.
\]

Then \(w=3\) in (3) is exactly the critical grade of \(W\), and

\[
\boxed{\rho=-\frac{3968}{27}\notin R}
\tag{8}
\]

for every valuation ring above three. By contrast, the final fused operator on the same critical space is

\[
b_1\big|_{W_3}=\frac{2a}{3}I=-496I.
\tag{9}
\]

The path \(E_3\) acts on the actual electric summand \(U_0[3]\); extend it by zero on \(U_1[3]\oplus U_2[3]\) when viewing it on \(W_3\). Consequently no finite unital \(R\)-algebra in \(\operatorname{End}_K(W_3)\) can contain this canonical raw return. Every element of such an algebra satisfies a monic polynomial over \(R\), whereas its eigenvalue (8) does not. Equivalently, there is no full lattice on which this actual return is an endomorphism. This obstruction is unchanged by a finite ramified extension or by transporting the three arrows through different lattices.

In general, integrality of (5) would require \(v_3(na)\ge4\), whereas the desired critical scalar requires only \(v_3(na)\ge1\). On the nonzero image line in the Moonshine case,

\[
\det(1-tE_3)=1+\frac{3968}{27}t.
\]

Its minimal integral denominator clearing is \(27+3968t\), with nonunit constant and unit linear coefficient at three. This gives an actual retained block exhibiting the determinant saturation defect; it does not assert that the determinant of the completed sum has this defect.

The conclusion concerns a source that is stronger than the desired final cancellation. It is fully compatible with the integral critical scalar (9), and therefore does not contradict Lin–Pei.

### The three-arrow spectral operation

One can retain the crossed structure before taking a return. On
\(U_0[w]\oplus P_0[h]\oplus Q_0[h]\), form the literal finite cycle

\[
Z_w=
\begin{pmatrix}
0&0&3^{6n}\mathsf L_w\\
\mathsf R_w&0&0\\
0&\mathsf M&0
\end{pmatrix}.
\]

This places the already prescribed anomaly multiplier on the last arrow; it does not change the cap or either ground vector. If \(d_w=\dim U_0[w]\), the split \(U_0[w]=\ker\mathsf R_w\oplus K\Omega\) for \(w=2\), or \(\ker\mathsf R_w\oplus KT\Omega\) for \(w=3\), gives

\[
\boxed{
\det(tI-Z_w)=t^{d_w-1}\left(t^3-\frac{16na}{81}\right).
}
\]

Thus even this finite three-arrow operation has nonintegral spectrum for the actual Moonshine critical source: its three nonzero eigenvalues have \(v_3=-1\). A change in how the fixed anomaly multiplier is distributed among the three arrows gives a conjugate cycle over \(K\) and cannot improve that spectrum. This excludes a common stable lattice for the normalized ground cycle without ever demanding stability under the conformal mode of an individual twisted module.

### The charged kernel retains this block

The boundary does not depend on deleting the Jacobi weights. For \(n=1\), \(w=3\), and \(\delta=0\), the entire positive-charge coefficient multiplying \(\operatorname{Tr}E_3\) in the prescribed finite moment is

\[
\begin{aligned}
\beta_{3,0}
&=\sum_{r=1}^{6}r^2K_{0,r+6}\\
&=\sum_{r=1}^{6}r^2
[y^{r+6}](1-y^2)^{8/3}(1-y)^{16/3}\\
&=-\frac{804448}{3^{14}}.
\end{aligned}
\tag{10}
\]

For direct verification, the finite coefficient formula is

\[
K_{0,t}=\sum_{j=0}^{\lfloor t/2\rfloor}
(-1)^{t-j}\binom{8/3}{j}\binom{16/3}{t-2j}.
\]

Thus this complete weighted block contributes

\[
\boxed{
\beta_{3,0}\operatorname{Tr}E_3
=\frac{3192049664}{3^{17}}\notin R.
}
\tag{11}
\]

Equations (10)–(11) were evaluated using exact rational arithmetic. They use all six positive charges for this fixed return, the original outer grade \(w=3\), all three arrows in (3), and the original ground intermediate grades \(k=\ell=0\). The full moment remains integral in this example because (9) is integral and its prime-form contact is integral. The necessary cancellation therefore occurs between different retained return blocks; it cannot be replaced by integral spectral control of each charged block.

There is a corresponding finite cycle for the complete kernel. For every retained summand \(\alpha_i\operatorname{Tr}(\mathsf L_i\mathsf M_i\mathsf R_i)\), including its kernel weight and \(3^{6n}\), place \(\alpha_i\mathsf L_i\), \(\mathsf R_i\), and \(\mathsf M_i\) in the three blocks above and take the direct sum over all summands. Call the resulting operator \(Z_{\mathrm{ker}}\). Cubing it retains the three cyclic returns on the three different outer spaces. The finite rectangular trace identity then gives

\[
\boxed{
\operatorname{Tr}Z_{\mathrm{ker}}^3
=3\sum_i\alpha_i\operatorname{Tr}(\mathsf L_i\mathsf M_i\mathsf R_i)
=3\mathcal J_n.
}
\]

All bounds in (2) and all intermediate pairings remain in this construction. The complete Ward evaluation makes the right side \(2na\operatorname{CT}(E_2Z_V^3)\), which is already integral and does not imply the desired division by three. The extra factor is the actual number of cyclic starting spaces, not a normalization that can be dropped. Moreover, the negative valuation in (11) excludes integral spectrum for the direct-sum version with the charged weights first collected at each return. The literal finite cycle is therefore not a new monic source for the final critical scalar.

## Exact strength of the final critical spectrum

On the original critical grade \(W_{3n}\), the state relation (1) gives

\[
A=b_1\big|_{W_{3n}}=\lambda I,
\qquad \lambda=\frac{2na}{3}.
\tag{12}
\]

The space is nonzero: \(L_{-3n}\mathbf1\ne0\), as follows by pairing with \(L_{3n}\) and using \(c_W>0\). Since a DVR is integrally closed, the following conditions are equivalent:

* \(A\) satisfies a monic polynomial over \(R\).
* \(\lambda\in R\).
* \(3\mid na\).
* The ternary Lin–Pei conclusion \(3\mid n\dim V_n\) holds.

The last equivalence uses \(a\equiv\dim V_n\pmod{24}\). Thus monic integrality of this particular critical scalar is not stronger than the target. Establishing it from the actual source would be a proof of the ternary part.

The trace does not weaken the condition in this particular situation. Put \(C=\dim W_{3n}\). The characteristic-three identity \(Z_V(q)^3\equiv Z_V(q^3)\) gives

\[
C\equiv\dim V_n\equiv a\pmod3.
\]

If \(3\nmid na\), then \(C\) is a unit at three and \(\operatorname{Tr}A=\lambda C\notin R\). Conversely, \(\lambda\in R\) makes its trace integral. The integral prime-form contact in [the finite source](ternary-jacobi-source.md#complete-ward-cancellation) then gives

\[
\boxed{
\mathcal J_n\in R
\ \Longleftrightarrow\ \operatorname{Tr}A\in R
\ \Longleftrightarrow\ A\text{ is integral over }R
\ \Longleftrightarrow\ 3\mid na.
}
\tag{13}
\]

This equivalence is special to the known scalar action and the character congruence. It does not identify the spectra of the separate paths with the spectrum of their completed Ward contraction.

If \(\lambda\notin R\), then the algebra it generates is \(R[A]=KI\); it is not a finite \(R\)-module. If \(\lambda\in R\), then \(R[A]=RI\). Mere finite-dimensionality over \(K\), or the existence of a rational minimal polynomial, cannot distinguish these cases.

Requiring integral spectrum on every ordinary grade is again stronger: \(b_1\Omega=(4a/9)\Omega\) would force \(9\mid a\), which already fails for \(a=-744\). The restriction to the actual critical grade is essential.

## Fusion relation and remaining task

The categorical relation \(\mathsf A^{\boxtimes3}\simeq\mathbf1\) is a relation between simple objects and full intertwining operations. The maps (3) additionally evaluate chosen states and project to specified conformal grades. Such projected maps are not the invertible categorical fusion isomorphisms. Associativity relates their complete position-dependent sums, with all intermediate channels and descendants present; it supplies no finite-order relation for an individual projected return.

The actual example (8) establishes this boundary even after the geometric cubic normalization is fixed. It rules out deriving the desired monic relation by placing every retained raw return into a common finite integral algebra. It does not rule out a new finite operation constructed only after the entire kernel (2), its prime-form contact, and all three-intertwiner cancellations have been assembled.

A successful spectral argument must therefore construct an integral finite carrier for the completed critical operation itself, while allowing the individual retained paths to have the nonintegral spectrum (5). No such carrier or monic source relation has been proved here.
