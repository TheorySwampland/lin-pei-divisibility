# Full primary cyclic return and Euler correction

Author derivation, batch 45 from `3e3b2d6`. The [entry](../ENTRY.md) and current next step were reread in full. This note constructs a finite cyclic chain for the primary return restored by the original inverse Gram, and an actual finite Euler carrier for the fully contracted second-root commutant. Their comparison retains a specified fused-state term and every lower-grade return. It does not make the original primary handle an integral Euler characteristic.

There is also a concrete obstruction to transporting that commutant as a Möbius commutant. On the actual translation tower of the conformal vector, its compressed action changes at every grade. The resulting commutator is nonzero on the critical translation tower whenever the critical grade is at least two and the ordinary primary space is nonzero. This is a defect of the full original primary source, not of an isolated stress inverse Gram.

## Original source and collision

Keep the notation and normalized invariant form \(B\) of the [complete handle coordinate comparison](global-full-handle-coordinate.md). Write

\[
P=P_2,
\qquad r=\dim P=N_2-N_1-1,
\qquad \kappa=12n,
\qquad \mathfrak c_P=\sum_i p_i\otimes p^i.
\tag{1}
\]

The two primary bases in (1) are dual for the original \(B\). No exact-depth dual or rescaled form replaces them. Let \(\Omega_h\in V_h\otimes V_h\) be the original grade-\(h\) coevaluation. Define

\[
\begin{aligned}
g&=\sum_i(p_i)_1p^i,\\
\mathsf Q_h&=\sum_i(p_i)_1(p^i)_1|_{V_h},\\
\mathsf G_h&=o(g)|_{V_h},\\
\mathsf R_h&=\sum_i(p_i)_{-1}(p^i)_3|_{V_h}.
\end{aligned}
\tag{2}
\]

All statements are first made over the original characteristic-zero field. The source \(\mathfrak c_P\), with its coefficients, is retained when an integral model is considered.

The symmetry of \(\mathfrak c_P\) and skew symmetry of the actual fields imply the state identities

\[
\sum_i(p_i)_2p^i=0,
\qquad
\sum_i(p_i)_0p^i=\frac12Tg,
\qquad
\sum_i(p_i)_3p^i=r\mathbf1.
\tag{3}
\]

For example, exchanging the two factors in the first sum changes its sign; its remaining skew-symmetry term is \(T(r\mathbf1)=0\). The same exchange in the second sum gives twice that sum equal to \(Tg\). These cancellations occur after contraction with the full symmetric source; they do not assert that individual current products vanish.

The complete contracted Jacobi identity is consequently

\[
\boxed{
\sum_i[(p^i)_3,(p_i)_{-1}]
=2o(g)+rI.
}
\tag{4}
\]

Indeed, the four singular terms are

\[
o(Tg/2)+3o(g)+3o(0)+rI
=2o(g)+rI.
\]

Here \(o(Tg/2)=-o(g)\). Thus no external current correction is missing from (4), while the current states in an uncontracted Jacobi identity remain necessary.

The original-field contraction of the [quadratic second-root invariant](layer-two-state-return.md#actual-quadratic-root-commutant) is

\[
\boxed{
\mathsf K_h
=\sum_i\mathsf K_{p_i,p^i}|_{V_h}
=\mathsf Q_h-\mathsf G_h-\mathsf R_h-\frac r2I_h.
}
\tag{5}
\]

It commutes with \(U=L_2\), \(F=L_{-2}\), \(H=L_0\), and the supplied divided second-root operations. Formula (5) is the full-source comparison also used in the [critical primary source](layer-critical-primary-source.md). Its coefficient \(r/2\) is the integer rank divided by two, not a dimension taken only on one pairing layer.

Every current zero mode preserves \(P\) and is skew-adjoint for \(B\). Hence

\[
(v_0\otimes1+1\otimes v_0)\mathfrak c_P=0
\qquad(v\in V_1).
\tag{6}
\]

Current covariance then proves

\[
[v_0,\mathsf Q]=[v_0,\mathsf R]=[v_0,\mathsf K]=0,
\qquad v_0g=0.
\tag{7}
\]

This full-contraction simplification agrees with the [primary product coherence](layer-primary-product-coherence.md). It removes the corresponding current commutator insertion. It does not remove the current-pair block in a product calculation or promote \(\mathsf K\) to a first-root commutant.

## Finite cyclic chain

The passage of the return through the old seam has a literal coevaluation identity. For a primary state \(p\in P\), invariance gives \((p_3)^\dagger=p_{-1}\), and therefore

\[
\boxed{
(1\otimes p_3)\Omega_h
=(p_{-1}\otimes1)\Omega_{h-2}.
}
\tag{8}
\]

Both sides lie in \(V_h\otimes V_{h-2}\); negative grades are zero. Equation (8) is the transpose identity of the actual mode map. Applying it to the contraction with \(\mathfrak c_P\) moves the original outer seam through that map. It does not select a new metric or replace the original outer coevaluation by an unrelated integral dual.

For a finite \(h\), take the characteristic-zero mode category whose objects are the old grades \(V_h,V_{h-2},\ldots\), whose arrows are the indicated restricted actual modes and their compositions, and whose degree-zero identities are the identities of these objects. No full matrix algebra is substituted for its actual arrow images. For composable arrows \(a:X\to Y\) and \(b:Y\to X\), use the degree-one cyclic bar convention

\[
b(a\otimes b)=(ab)_Y-(ba)_X.
\tag{9}
\]

Define the source-bearing chain

\[
\gamma_\ell
=\sum_i
\bigl((p_i)_{-1}:V_{\ell-2}\to V_\ell\bigr)
\otimes
\bigl((p^i)_3:V_\ell\to V_{\ell-2}\bigr),
\qquad \ell\ge2.
\tag{10}
\]

Its coefficient tensor is exactly (1). Equations (4) and (9) give an equality of degree-zero chains, with the object labels retained:

\[
b\gamma_\ell
=(\mathsf R_\ell)_{V_\ell}
-(\mathsf R_{\ell-2}+2\mathsf G_{\ell-2}+rI_{\ell-2})_{V_{\ell-2}}.
\tag{11}
\]

Since \(\mathsf R_0=\mathsf R_1=0\), the finite chain

\[
\Gamma_h
=\sum_{j=0}^{\lfloor h/2\rfloor-1}\gamma_{h-2j}
\tag{12}
\]

has the exact boundary

\[
\boxed{
b\Gamma_h
=(\mathsf R_h)_{V_h}
-\sum_{j=1}^{\lfloor h/2\rfloor}
(2\mathsf G_{h-2j}+rI_{h-2j})_{V_{h-2j}}.
}
\tag{13}
\]

Thus the restored return has a finite actual cyclic representative involving the lower old grades. The lower terms are part of its boundary comparison, not arbitrary scalar corrections. Composing with the ordinary categorical trace, with (8) supplying its original-coevaluation realization, gives

\[
\boxed{
\operatorname{Tr}_{V_h}\mathsf R_h
=\sum_{j=1}^{\lfloor h/2\rfloor}
\left(2t_{h-2j}+r d_{h-2j}\right),
\qquad
t_a=\operatorname{Tr}_{V_a}o(g),\quad d_a=\dim V_a.
}
\tag{14}
\]

The corresponding generating identity is

\[
\sum_{h\ge0}\operatorname{Tr}\mathsf R_h q^h
=\frac{q^2}{1-q^2}
\left(2\sum_{h\ge0}t_hq^h+r\sum_{h\ge0}d_hq^h\right).
\tag{15}
\]

Equation (13), rather than only (15), retains the source needed for an arithmetic comparison.

At the first nonzero grade,

\[
\mathsf R_2=\operatorname{pr}_P:V_2\longrightarrow P,
\qquad
b\Gamma_2=(\operatorname{pr}_P)_{V_2}-(rI_0)_{V_0}.
\tag{16}
\]

This is the actual primary creation/annihilation channel. Deleting its vacuum object while keeping the ordinary trace loses the value \(r\). The [filtered primary lift](layer-filtered-primary-lift.md) records how the original inverse-Gram coefficients restore this projector from the separate depth sectors. That mechanism is retained here through (1) and (10). The value \(r\) is itself integral, so (16) alone is not a nonzero class modulo the coefficient ring and is not a contradiction to first-trace integrality.

Over an integral order, (10) remains a labelled source with the original coefficients of \(\mathfrak c_P\). Integral images of some normalized arrows on one finite grade do not identify this labelled source with the bar generated by integral state labels. No denominator of (1) has been erased by the cyclic move.

## Finite Euler carrier

The commutant \(\mathsf K\) is an actual endomorphism of the two-term complex

\[
\mathcal E_h:\qquad V_h\xrightarrow{\ U\ }V_{h-2},
\tag{17}
\]

with \(V_h\) in degree zero. This is a finite complex on original old grades. Its diagonal endomorphism is \((\mathsf K_h,\mathsf K_{h-2})\), with the complete primary source from (5).

For clarity, the homology can be identified by actual finite mode words. If \(h\ge2\), put \(\ell=h-2\) and define

\[
S_h
=\sum_{a=0}^{\lfloor\ell/2\rfloor}
\frac{(-1)^aF^{a+1}U^a}
{4^{a+1}(a+1)!\prod_{b=0}^{a}(\ell+3n-b)}
:V_{h-2}\longrightarrow V_h.
\tag{18}
\]

Every denominator is nonzero because \(n\ge1\) and \(\ell\ge0\). From

\[
UF^{a+1}U^a
=F^{a+1}U^{a+1}
+4(a+1)(\ell+3n-a)F^aU^a
\quad\text{on }V_\ell,
\tag{19}
\]

the coefficients in (18) telescope to

\[
US_h=I_{h-2},
\qquad
\Pi_h=I_h-S_hU,
\qquad
\operatorname{im}\Pi_h=\ker(U|_{V_h}).
\tag{20}
\]

The top remaining power of \(U\) vanishes by the old grading. Moreover \(S_h\), \(\Pi_h\), and their adjoints are finite actual Virasoro words. In particular \(\Pi_h\) is self-adjoint: each term of \(S_hU\) is a scalar times \(F^{a+1}U^{a+1}\). Hence the original coevaluation on the kernel is \((\Pi_h\otimes1)\Omega_h\). No positive Hermitian form is needed.

Since \(\mathsf K\) commutes with \(U,F,H\), it commutes with these finite maps. Thus the Euler trace of (17) is

\[
\varepsilon_h
:=\operatorname{Tr}_{V_h}\mathsf K_h
-\operatorname{Tr}_{V_{h-2}}\mathsf K_{h-2}
=\operatorname{Tr}_{\ker(U|_{V_h})}\mathsf K_h.
\tag{21}
\]

The trace equality is over the original field. If an integral chain endomorphism with the prescribed full source were supplied, its Euler trace would be integral without requiring an integral splitting (18). This note does not supply that arithmetic descent for \(\mathsf K\).

Combining (5), (14), and (21) gives the exact comparison with the primary handle:

\[
\boxed{
\varepsilon_h
=\operatorname{Tr}\mathsf Q_h-\operatorname{Tr}\mathsf Q_{h-2}
-t_h-t_{h-2}-\frac r2(d_h+d_{h-2}).
}
\tag{22}
\]

Thus the Euler construction carries a specified correction to the handle. The correction is already visible as the finite cyclic source (13); it is not eliminated by second-root commutation.

## Critical first trace

The actual cylinder fused state for this same primary tensor is

\[
\sum_i p_i[1]p^i=g-\frac r6\mathbf1.
\tag{23}
\]

Its one-point function has bracket weight two and zero constant coefficient, by the one-point modularity used in the [full handle calculation](global-full-handle-coordinate.md#full-fused-state-and-global-ward-relation). Consequently

\[
t_n=\frac r6d_n.
\tag{24}
\]

Equations (5) and (14) now identify the precise critical correction:

\[
\boxed{
\operatorname{Tr}_{V_n}\mathsf Q_n
=\operatorname{Tr}_{V_n}\mathsf K_n
+\frac{2r}{3}d_n
+\sum_{j=1}^{\lfloor n/2\rfloor}
\left(2t_{n-2j}+r d_{n-2j}\right).
}
\tag{25}
\]

Equivalently, the first term on the right is \(\sum_{j=0}^{\lfloor n/2\rfloor}\varepsilon_{n-2j}\). This is a finite Euler comparison with the full primary trace, including the explicit lower-grade contacts. It does not assume that the lower fused-state traces are integral.

In the complete ordinary/cylinder handle notation, the underlying operator equality is

\[
\boxed{
C_{n,2}-\frac12C_{n,1}
=\frac n{12}I_n+\mathsf K_n+\mathsf G_n+\mathsf R_n+\frac r2I_n,
\qquad
C_{n,2}[\ ]=\mathsf Q_n.
}
\tag{26}
\]

Thus all original current terms remain exactly as in the [coordinate source](global-full-handle-coordinate.md#the-first-trace-comparison), including its explicit cylinder-translation kernel. No \(V_1=0\) hypothesis has entered (25) or (26). The cancellation of primary terms in the coordinate difference does not authorize replacing one primary endpoint by \(\mathsf K_n\) without the displayed correction.

## A nonzero chain defect

The difference between the primary handle and its Euler endomorphism has a small actual source detector. Equations (3) imply

\[
L_1g=0,\qquad L_2g=2r\mathbf1,
\qquad
g=\frac{r}{6n}\omega+g^{\mathrm{prim}}.
\tag{27}
\]

For any primary \(p\in P\), \(p_1\omega=2p\) and \(p_3\omega=0\). Therefore

\[
\mathsf Q\omega=2g,
\qquad \mathsf G\omega=2g,
\qquad \mathsf R\omega=0,
\qquad \mathsf K\omega=-\frac r2\omega.
\tag{28}
\]

In particular,

\[
\boxed{[L_2,\mathsf Q]\omega=4r\mathbf1.}
\tag{29}
\]

When \(r>0\), \(\mathsf Q\) is not the diagonal chain endomorphism in (17), even over the original field. Its correction by \(\mathsf G+\mathsf R+rI/2\) is necessary at the level of actual state actions. It cannot be justified only by reducing individual integral terms before applying their original dual coefficients.

There is a corresponding conditional arithmetic detector. Under the standing hypothetical ternary failure, the accepted depth statement makes the stress projection \(a\mapsto B(\omega,a)\omega/\kappa\) integral on \(M_2\). Its value on \(\mathsf Q\omega\) is

\[
\operatorname{pr}_{\omega}(\mathsf Q\omega)
=\frac{r}{3n}\omega.
\tag{30}
\]

If \(3\nmid r\), this excludes preservation of \(M_2\) by the full primary handle under that hypothetical failure. This is only an obstruction to this pointwise integral endomorphism premise. It does not exclude a cancellation in the required first trace and does not assert that a VOA violating the desired divisibility exists.

## Actual critical translation defect

The full source \(\mathsf K\) also has a nonzero first-root defect. This can be detected on the original critical translation tower, without assuming that the stress line is a separate integral object.

For \(h\ge2\), put

\[
v_h=T^{[h-2]}\omega,
\qquad
B(v_h,v_h)=\kappa\binom{h+1}{3},
\tag{31}
\]

and let \(\pi_h\) be the original-\(B\) orthogonal projection onto the nonisotropic line spanned by \(v_h\). The divided translation identity gives, for every \(p\in P\),

\[
\boxed{
p_1v_h=hT^{[h-2]}p,
\qquad
p_3v_h=(h+2)T^{[h-4]}p.
}
\tag{32}
\]

The second expression is zero for \(h=2,3\). To see its coefficient for \(h\ge4\), only the \(j=2,3\) terms in

\[
p_3T^{[h-2]}\omega
=\sum_{j=0}^{\min(3,h-2)}\binom3j
T^{[h-2-j]}p_{3-j}\omega
\]

survive; they contribute \(6+(h-4)=h+2\). The first formula uses \(p_1\omega=2p\), \(p_0\omega=Tp\). These are actual mode actions.

Using \((p_1)^\dagger=p_1\), \((p_3)^\dagger=p_{-1}\), and the original descendant pairings, one obtains

\[
\begin{aligned}
\pi_h\mathsf Qv_h
&=\frac{rh^2}{\kappa}v_h,\\
\pi_h\mathsf Gv_h
&=\frac{2rh}{\kappa}v_h,\\
\pi_h\mathsf Rv_h
&=\frac r\kappa
\frac{(h+2)^2(h-3)(h-2)}{h(h+1)}v_h.
\end{aligned}
\tag{33}
\]

The last line is zero at \(h=2,3\). For instance, its ratio of descendant norms is

\[
\frac{\binom{h-1}{3}}{\binom{h+1}{3}}
=\frac{(h-3)(h-2)}{h(h+1)}.
\]

All primary coefficients in (33) come from the full contraction \(\mathfrak c_P\). Combining the three lines gives

\[
\boxed{
\pi_h\mathsf Kv_h=k_hv_h,
\qquad
k_h=\frac r{3n}
\frac{(2h+3)(h-2)}{h(h+1)}-\frac r2.
}
\tag{34}
\]

Since \(Tv_h=(h-1)v_{h+1}\) and \(L_1v_{h+1}=(h+2)v_h\), the projection of \(T\mathsf Kv_h\) onto this next line is determined by \(k_h\), even when \(\mathsf Kv_h\) has other components. Moreover

\[
k_{h+1}-k_h
=\frac{r(h+4)}{n h(h+1)(h+2)}.
\]

Consequently

\[
\boxed{
\pi_{h+1}[\mathsf K,T]v_h
=\frac{r(h-1)(h+4)}{n h(h+1)(h+2)}v_{h+1}.
}
\tag{35}
\]

This is nonzero over the original field for every \(h\ge2\) when \(r>0\). In particular, for \(n\ge2\), the vector \(v_n\in V_n\) detects failure of first-root commutation on the actual critical translation tower. The test does not concern the absent tower at \(n=1\); the global noncommutation at grade two still holds when \(r>0\).

The first step also has an uncompressed state form. Equations (3) and (32) give \(\mathsf Q(T\omega)=9Tg/2\), \(\mathsf G(T\omega)=3Tg\), and \(\mathsf R(T\omega)=0\). Hence

\[
[\mathsf K,T]\omega=\frac32Tg,
\qquad
[L_1,\mathsf K]T\omega=6g.
\tag{36}
\]

Thus the full \(\mathsf K\) cannot be transported as a Möbius commutant in the first-root translation sewing. The [actual inserted contraction](annular-translation-sewing.md#full-inserted-contraction) remains the appropriate type of comparison: it must retain these translated mode terms. Equation (35) does not rule out such a corrected insertion construction.

## Arithmetic scope

The achieved finite source is (13). Its first-trace effect is (14), and its precise critical contribution is (25). The actual Euler carrier (17) uses the full \(\mathsf K\), while (29) and (35) detect two different errors in an uncorrected comparison: replacing the primary handle by that chain endomorphism, and treating the chain endomorphism as a first-root commutant.

The original inverse-Gram tensor and the current correction in (26) remain fixed. The filtered lift controls its individual contact restoration, but does not automatically make (10) or (17) integral at the prescribed source normalization. Conversely, integral power operations or integral Fourier coefficients of the complete cylinder handle have not been imposed. A proof by this finite comparison must control the specified combined Euler and fused-state terms in (25), or identify an actual further source relation cancelling their required arithmetic class. No such cancellation is established here; the universal first-trace integrality remains open.

Three exact symbolic author checks verified the simplification in (34), its finite difference in (35), and agreement of the first line of (33) with the independently derived inserted-primary translation formula at the outer stress vector. The finite cyclic chain and right inverse are derived directly in (11)–(13) and (19)–(20). No unchanged audit or VOA-family scan was performed.
