# BRST resolution and BV descent of the Pfaffian line

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full. The finite twist, mapping-torus representative, corrected Pfaffian line and filling state in [ope-boundary-trivialization.md](ope-boundary-trivialization.md) are retained without reconstruction.

Two concrete constructions advance the closing-monodromy problem. A background-charge extension produces a finite, globally defined, nilpotent BRST complex whose cohomology is the original critical bundle. Independently, finite BV contraction and Gaussian spectral-band elimination construct the inverse Pfaffian line itself, with its unsquared transition maps. Neither construction makes its closing monodromy trivial. The first preserves the complete bundle with connection; the second leaves an explicit determinant volume and analytic connection to be supplied.

## Input

Put

\[
f=48n-22,\qquad N=3n-1,\qquad
\mathcal W(T)=
\underline V\otimes\mathcal H(T_{\mathbb C})
\otimes\underline{\mathrm{SF}(1)},
\tag{1}
\]

where \(T\) has rank \(f\). The accepted OPE bundle satisfies

\[
c_{\mathcal W}=24N,\qquad
[\mathcal W(T)_N]_{\mathrm s}
=[E_V(T)_{\mathbb C}].
\tag{2}
\]

On the accepted mapping-torus family \(\pi:T_\phi\to S^1\), the corrected inverse Pfaffian line \(\mathcal L_V\) has

\[
\operatorname{hol}_{\mathcal L_V}(\gamma_n)
=\exp\left(2\pi i\,\frac{n\dim V_n}{12}\right).
\tag{3}
\]

The question is whether an actual field operation identifies the analytic filling state across the closing monodromy.

## Finite global BRST resolution

The scalar [background-charge construction](../../lin-pei-divisibility/work/background-charge-brst.md) extends to the super-bundle (1). Its role here is to construct a parallel resolution of the finite geometric twist, rather than another realization of a character coefficient.

Use a constant real hyperbolic plane with basis \(e,u\),

\[
(e,e)=(u,u)=0,\qquad(e,u)=1,
\qquad a=e+(N-1)u.
\tag{4}
\]

The Heisenberg conformal vector shifted by \(a(-2)\mathbf1\) has

\[
L_m^a=L_m^U-(m+1)a_m,\qquad
c_a=2-12(a,a)=26-24N.
\tag{5}
\]

Take its Fock module with momentum \(a\). Its ground weight is

\[
h_a(a)=\frac{(a,a)}2-(a,a)=1-N.
\tag{6}
\]

Consequently \(\mathcal W(T)\otimes\mathcal F_{a,a}\) has matter central charge \(26\). Adjoining ordinary \(bc\) ghosts gives the usual Virasoro BRST operator

\[
Q^2=0,\qquad \{Q,b_0\}=L_0^{\rm tot},
\qquad [Q,L_0^{\rm tot}]=0.
\tag{7}
\]

The nilpotence criterion is the explicit central-charge cancellation in [Linshaw, arXiv:math/0501117v2, §3, Lemma 3.2](https://arxiv.org/html/math/0501117v2#S3). It is algebraic and does not require a positive Hermitian form on the matter system.

The relative complex is

\[
C_{\rm rel}(T)
=\ker b_0\cap\ker L_0^{\rm tot}
\subset
\mathcal W(T)\otimes\mathcal F_{a,a}\otimes\mathcal F_{bc}.
\tag{8}
\]

Use the shifted cohomological degree

\[
j=\operatorname{gh}-1,
\tag{9}
\]

so the ghost ground state \(c_1|0\rangle\), of ordinary ghost number one, has degree zero. The signed tensor parity is the intrinsic super-parity of \(\mathcal W\) plus this shifted ghost degree.

Every chain vector obeys

\[
r+N_{\rm bos}+N_{\rm gh}^{\rm osc}=N,
\tag{10}
\]

where all three terms are nonnegative integers. Thus (8) has finite rank in every fiber, and only finitely many ghost degrees occur.

With convention (9), the extra boson and relative-ghost factors cancel:

\[
q^{1-N}\prod_{m\ge1}(1-q^m)^{-2}
\;\cdot\;
q^{-1}\prod_{m\ge1}(1-q^m)^2
=q^{-N}.
\tag{11}
\]

It follows that the shifted Euler super-bundle is

\[
\sum_j(-1)^j[C_{\rm rel}^{\,\operatorname{gh}=j+1}(T)]_{\mathrm s}
=[\mathcal W(T)_N]_{\mathrm s}
=[E_V(T)_{\mathbb C}].
\tag{12}
\]

Inside the summands of (12), \([\,\cdot\,]_{\mathrm s}\) uses only the intrinsic \(\mathcal W\)-parity; the displayed factor \((-1)^j\) supplies the ghost parity. Without the ghost shift, the Euler super-bundle is \(-E_V(T)_{\mathbb C}\). The shift is necessary for the displayed sign and is not implicit.

### Parallel quartet contraction

Assign auxiliary degree \(+1\) to \(e_m,c_m\), degree \(-1\) to \(u_m,b_m\), and degree zero to \(\mathcal W\). The lowest-degree part of the relative differential is

\[
Q_0=\sum_{m\ne0}-m(N-1)c_{-m}u_m.
\tag{13}
\]

Here \(N\ge2\), so every indicated coefficient is nonzero. For \(m>0\), use the creation variables

\[
x=e_{-m},\qquad y=u_{-m},\qquad
\beta=b_{-m},\qquad\gamma=c_{-m}.
\]

The differential and a contracting operator on this oscillator factor are

\[
\begin{aligned}
d_m&=-m^2(N-1)\gamma\partial_x
+m(N-1)y\partial_\beta,\\
h_m&=-\frac{x}{m^2(N-1)}\partial_\gamma
+\frac{\beta}{m(N-1)}\partial_y.
\end{aligned}
\tag{14}
\]

Their anticommutator is the total oscillator-number operator. Dividing by that positive integer contracts every nonconstant oscillator monomial; the constant oscillator vacuum survives. The contraction preserves oscillator level.

At the fixed level (10), the filtration is bounded. Its first page is \(\mathcal W(T)_N\) in shifted ghost degree zero, so all higher differentials vanish. Finite homological perturbation gives a deformation retract, and therefore

\[
\boxed{\quad
H_{\rm rel}^{\,\operatorname{gh}=1}(T)
\cong\mathcal W(T)_N,\qquad
H_{\rm rel}^{\,\operatorname{gh}\ne1}(T)=0.
\quad}
\tag{15}
\]

This is an isomorphism of super-bundles with connection. Indeed, the two new bosons and all ghosts are constant bundles, and the differential uses the global conformal vector of \(\mathcal W\). The differential, filtration, contraction and finite perturbation formulas are \(O(f)\)-equivariant. Applying the orthonormal frame bundle therefore makes them parallel.

Equation (15) repairs the failure of the weight-three candidate in the preceding note. It does not assert that this fixed-momentum sector is a vertex algebra: products of two momentum-\(a\) sectors have momentum \(2a\). The ambient state-field operations define the BRST action, but closure of the selected finite sector under those products is not available.

### Real structure and unsquared persistence

The construction first gives a complex resolution. A real form of the full VOA state-field map is not assumed. There is nevertheless enough real structure for the differential and the Pfaffian comparison.

Every target \(V\) is completely reducible as a Virasoro representation at \(c=24n>1\); the hypotheses include \(L_1V_1=0\), supplied by self-contragredience. See [Dong–Jiang, arXiv:0905.1131v2, Propositions 3.1 and 3.3](https://arxiv.org/pdf/0905.1131v2). Choose real multiplicity spaces and the real PBW models of the irreducible summands \(L(24n,h)\), with integral \(h\ge0\). This defines a noncanonical graded real form \(V_{\mathbb R}\) preserved by all \(L_m\).

The BRST differential depends on \(V\) only through those modes. The hyperbolic plane, symplectic fermions and ghosts have real models, and (14) has real coefficients. Hence the resolution and its parallel deformation retract are defined over the reals after this choice. This is a real Virasoro form, not a claim that every non-Virasoro vertex product preserves it.

Choose invariant metrics on the finite \(O(f)\)-representations. The exact summands then split into isomorphic real pairs with the same connection, in opposite total parities. Their twisted Dirac spectra and Pfaffian factors cancel pairwise. The remaining parallel real cohomology is precisely the real associated bundle representing \(E_V(T)\). Thus the BRST resolution identifies the unsquared corrected Pfaffian line with the original one and preserves (3).

This is stronger than an equality of complex Chern characters or of squared determinant lines. It is a persistence statement, not a trivialization. It also shows the exact limitation of the construction: since \(Q\) only uses the stress tensor, it applies to the wrong-phase positive-energy Virasoro example in [net-relative-pairing.md](net-relative-pairing.md). Full non-Virasoro OPE data have not entered its cancellation.

## BV cohomology is a determinant line

For a finite-dimensional complex vector space \(U\), form the polynomial BV complex

\[
\mathcal C(U)=\Lambda U\otimes\operatorname{Sym}(U^*),
\qquad
\Delta=\sum_{i=1}^{r}\partial_{\theta_i}\partial_{x_i},
\qquad r=\dim_{\mathbb C}U.
\tag{16}
\]

The variables \(\theta_i\) are odd and transform in \(U\); the \(x_i\) are even and transform in \(U^*\). The contraction defining \(\Delta\) is basis-independent.

There is a natural explicit deformation retract

\[
\boxed{\quad
H(\mathcal C(U),\Delta)=\det U,
\quad}
\tag{17}
\]

with the determinant placed in parity \(r\bmod2\). Let \(p\) project onto exterior degree \(r\) and symmetric degree zero, and let \(i:\det U\to\mathcal C(U)\) include that subspace. Put

\[
h_0=\sum_i\theta_i x_i,\qquad
K=N_x+r-N_\theta.
\tag{18}
\]

Direct differentiation gives

\[
\Delta h_0+h_0\Delta=K.
\tag{19}
\]

The nonnegative integer operator \(K\) vanishes exactly on \(i(\det U)\). Define \(h=h_0/K\) on its positive eigenspaces and zero on its kernel. Then

\[
\Delta h+h\Delta=1-ip.
\tag{20}
\]

All maps are \(GL(U)\)-natural.

In particular, for \(r>0\) this BV contraction does not produce a natural nonzero scalar-valued functional on cohomology. Such a functional would be a \(GL(U)\)-invariant element of \((\det U)^*\), whereas the determinant representation is nontrivial. A volume must be supplied. A Hermitian metric fixes its norm, not its phase.

This observation applies directly to a proposed OPE trace whose target is a zero-mode BV complex: a canonical chain map into (16) can still leave the nontrivial line (17). It does not imply that the residual BV class has a canonical scalar normalization.

## Gaussian spectral descent

For the real-twisted Dirac family in fiber dimension \(2\bmod8\), take a local spectral cutoff \(a\), and let \(U_a\) be the finite positive-spinor spectral subspace. The chiral Dirac operator defines a skew form

\[
D_a\in\Lambda^2U_a^*.
\]

Its Pfaffian belongs to \(\det U_a^*\); hence the line \(\det U_a\) in (17) has the inverse-Pfaffian orientation.

For two cutoffs \(a<b\), let \(B_{ab}=U_b\ominus U_a\). This band has even dimension and a nondegenerate skew Dirac form. Write

\[
\sigma_{ab}=\operatorname{Pfaff}(D_{B_{ab}})
\in\det B_{ab}^*.
\tag{21}
\]

Gaussian elimination induces

\[
T_{ab}:\det U_b\cong\det U_a\otimes\det B_{ab}
\longrightarrow\det U_a,\qquad
T_{ab}=1\otimes\sigma_{ab}.
\tag{22}
\]

There is an explicit chain map realizing it. On the band complex, put

\[
I_{ab}(f(x)\alpha)
=f(0)\langle\sigma_{ab},\alpha_{\rm top}\rangle.
\tag{23}
\]

Since \(\Delta\) lowers exterior degree, \(I_{ab}\Delta=0\); (17) shows that it is a quasi-isomorphism. Tensoring it with the identity of \(\mathcal C(U_a)\) gives the overlap map.

The Pfaffian in (21) is the top-degree coefficient of the Grassmann Gaussian

\[
\exp\left(\frac12\sum_{ij}(D_{B_{ab}})_{ij}\xi_i\xi_j\right).
\tag{24}
\]

The top-class projection in (23) is necessary. Pairing this Gaussian with every exterior degree would not be a chain map for the undeformed differential in (16), since already \(\Delta(\theta_i x_i)=1\).

Pfaffian multiplicativity for consecutive spectral bands proves

\[
T_{ab}T_{bc}=T_{ac}.
\tag{25}
\]

Thus these actual finite contraction maps descend to the inverse Pfaffian line, including its sign and full two-primary information. They do not select a nonzero global volume in that line.

### Connection defect

The projected connections on \(\det U_a\) do not automatically descend through (22). Their defect is

\[
\omega_{ab}
=\sigma_{ab}^{-1}\nabla\sigma_{ab}
=\frac12\operatorname{Tr}
\left(D_{B_{ab}}^{-1}\nabla D_{B_{ab}}\right).
\tag{26}
\]

For local corrections \(\kappa_a\), compatibility requires

\[
\kappa_b-\kappa_a=\omega_{ab}.
\tag{27}
\]

The Bismut–Freed connection supplies these corrections through the regularized high-spectrum trace, with the Quillen metric:

\[
\nabla^{\rm BF}|_a
=\nabla^{\det U_a}
-\frac12\operatorname{Tr}_{\mathrm{reg},>a}
\left(D^{-1}\nabla D\right).
\tag{28}
\]

The spectral construction and Pfaffian half-factor are described in [Freed, *On determinant line bundles*, §1 and Theorem 3.1](https://people.math.harvard.edu/~dafr/detsur.pdf). Passing from cutoff \(a\) to \(b\) removes exactly the finite trace in (26), giving (27). For a virtual real twist, take the tensor quotient of the constructions for its two actual summands.

The accepted string correction then adds

\[
2\pi i\,\pi_*(H Q_V)
\tag{29}
\]

to (28). This connection is flat, but its holonomy is still (3). Finite Gaussian sewing constructs the line; the analytic regularization supplies its connection. Neither operation makes that flat connection trivial.

## A real taming already exists

Even invertibility of the family does not provide the missing compatibility. The real family index on the chosen loop lies in

\[
KO^{-f}(S^1)
\cong KO^{-2}(S^1)
\cong KO^{-2}(\mathrm{pt})\oplus KO^{-3}(\mathrm{pt})
\cong\mathbb Z/2.
\tag{30}
\]

Restriction to a fiber is an isomorphism. The fiber bounds the accepted string manifold \(W\), and its real twist extends stably over \(W\). Its real index is zero. Consequently

\[
\operatorname{ind}_{KO}(D_{E_V}/S^1)=0.
\tag{31}
\]

The vanishing index therefore admits a real smoothing taming preserving the KO Fredholm symmetries. This is the precise real statement used in [Bunke–Schick, proof of Lemma 3.3, p. 1105](https://msp.org/agt/2008/8-2/agt-v8-n2-p18-p.pdf); their §2.2.6 describes the model in dimension \(2\bmod8\). For the virtual twist one uses its direct-sum/opposite-family realization. No assertion that each virtual summand is separately invertible is needed. The smoothing perturbation is not claimed to be a local endomorphism commuting with tangent Clifford multiplication.

Let \(s_K\) be the unit section determined by such a taming. In the complex eta-form normalization, its corrected connection is

\[
\nabla^{\rm corr}s_K
=-2\pi i
\left(\frac12\widetilde\eta_K^{\,1}
-\pi_*(HQ_V)\right)s_K.
\tag{32}
\]

The determinant connection formula and Pfaffian half-factor are given in [Bunke, arXiv:0909.0846v2, §3.1, equations (14)–(15)](https://arxiv.org/html/0909.0846v2#S3.SS1). Thus the taming gives a nonzero global section, but it is parallel only after controlling the remaining connection. Its period satisfies

\[
\exp\left(2\pi i\int_{S^1}
\left(\frac12\widetilde\eta_K^{\,1}
-\pi_*(HQ_V)\right)\right)
=\operatorname{hol}_{\mathcal L_V}(\gamma_n).
\tag{33}
\]

In particular, an invertible real smoothing perturbation is already available before any new VOA sewing theorem. Merely constructing another invertible or acyclic analytic model cannot imply vanishing; it must additionally determine the eta connection or its period.

## Scope of the remaining operation

The two constructions distinguish three assertions that cannot be substituted for one another. A finite nilpotent BRST resolution exists and can even be taken real for the Virasoro action. A natural BV trace can descend through exact Gaussian overlap maps. A parallel scalar normalization across the closing monodromy is an additional assertion; it is not supplied by either construction.

There is also an elementary obstruction to replacing the original critical bundle by an acyclic finite complex using only a new grading-preserving odd differential. Its Euler super-rank is

\[
\operatorname{srk}\mathcal W(T)_N
=[q^N]\left(\sum_{m\ge0}\dim V_m\,q^m\right)
\prod_{\ell\ge1}(1-q^\ell)^{-(48n-24)}>0.
\tag{34}
\]

Every coefficient of the last product is positive and \(V_0=\mathbb C\). Euler–Poincaré therefore forbids acyclicity of this finite super-space for every such differential, including differentials depending on non-Virasoro OPE fields. A more elaborate construction could act on spinors, modify the state complex, or produce a nontrivial cohomology with a distinguished determinant volume; (34) does not exclude those possibilities.

What is still needed is precisely a nondegenerate holomorphic sewing construction that provides the residual volume and proves compatibility with the analytic connection (28)–(29). The available BRST resolution and BV quantization retain, rather than erase, the full obstruction.

The separate [mapping-torus reduction](mapping-torus-reduction.md) identifies the relative mapping-class quotient carrying the closing datum and proves limits on replacing it by connected-circle monodromy or a standard highly connected fiber. These geometric reductions do not supply the missing OPE-dependent volume.
