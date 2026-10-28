# Genus two and the selected trace norm

Seventh-batch research record. The target of this branch is integrality of the actual selected contraction

\[
\mathcal T_2=B(\tau_n,\tau_n)=\frac{nD^2}{12},
\qquad
D=\dim V_n,\qquad \tau_n=\frac D{12}\omega.
\]

This would establish the full ternary part of Lin–Pei and its dyadic condition for even \(n\), while leaving the second factor of two when \(n\) is odd and \(v_2(D)=1\). Selected integrality remains unproved. The stronger assertion that the actual genus-two Siegel form always has integral Fourier coefficients is false: the exact moment below has unbounded denominators at two and three in the already constructed symbolic permutation-orbifold example. The global integral primal genus-one evaluator is accepted with its actual state-bundle source.

These new author derivations await independent review. The actual example rejects an intermediate premise; it is not another VOA-family divisibility survey.

## The actual separating source

Let \(S\) be the arithmetic conformal seed over a DVR \(R\), and let \(M=S_2\). Write \(b:M\to M^*\) for its physical Gram map. The actual critical one-point functional is

\[
\alpha_n:M\longrightarrow R,
\qquad a\longmapsto\operatorname{Tr}_{S_n}o(a).
\]

Under the physical identification over the fraction field,

\[
b^{-1}\alpha_n=\tau_n.
\]

The literal mixed propagator \(\operatorname{coev}_M\in M\otimes_RM^*\) is integral. Closing its two legs with the two physical trace blocks instead applies

\[
\alpha_n\otimes(\alpha_n\circ b^{-1}),
\]

and gives

\[
(\alpha_n\otimes(\alpha_n\circ b^{-1}))
(\operatorname{coev}_M)
=B(\tau_n,\tau_n)=\mathcal T_2.
\]

The second factor is not supplied as an integral functional on \(M^*\) by the primal theorem. This is the source distinction that an actual holomorphic genus-two construction must resolve. Separating VOA sewing is defined by the original invariant dual basis; see [Mason–Tuite, arXiv:0912.0117, §5.3](https://arxiv.org/abs/0912.0117). No assertion equating uncorrected plumbing coefficients with period Fourier coefficients is made here.

The companion [separating source note](genus-two-separating-source.md) studies this obstruction globally, retaining the actual elliptic Gram cone. The [integral Witt-image criterion](genus-geometry.md) remains available if a canonically normalized integral genus-two form can be constructed.

## Selected coefficient rather than full dual integrality

The [selected dual module](selected-dual-residue.md) gives a relative evaluator for \(e=\omega/12\), and the critical coefficient has value \(nD/12\bmod R\). Multiplication by \(D\), retaining the same coefficient map and its normalization, gives

\[
D\,[nD/12]=[\mathcal T_2]\in K/R.
\]

Thus the needed assertion is vanishing of this one multiplied marked value. Requiring the entire physical dual evaluator, or every genus-two coefficient, to be integral is stronger. The mixed source above identifies what must be preserved in any proposed geometric cancellation.

## A finite Fourier moment of the actual genus-two form

Let \(d=\dim V_1\), and define the complete grade-one trace state by

\[
B(\tau_1,a)=\operatorname{Tr}_{V_1}o(a),\qquad a\in V_2.
\]

Its index denotes the observed grade, not the central-charge parameter. Let \(F_{V,2}\) be the canonical Hodge-normalized genus-two Siegel form. The standard genus-two identification of Hodge sections with Siegel forms is recalled in [Cléry–Faber–van der Geer, *Covariants of binary sextics and vector-valued Siegel modular forms of genus two*, §2](https://link.springer.com/article/10.1007/s00208-016-1510-2). For period coordinates \(q_a=e^{2\pi i\Omega_{aa}}\) and \(w=2\pi i\Omega_{12}\), the exact identity is

\[
\boxed{
[q_1q_2w^2]F_{V,2}
=B(\tau_1,\tau_1)-4d+2c.
}
\tag{1}
\]

This uses the original physical pairing. The proof below performs the plumbing and Hodge corrections before extracting the period moment.

### Complete order-two normalization

Temporarily use elliptic sewing coordinates \((\tau_1,\tau_2,\epsilon)\), put \(q_a=e^{2\pi i\tau_a}\), and write

\[
k=c/2=12n,\quad
P(q)=\sum_{m\ge0}d_mq^m,\quad
Z=q^{-n}P,\quad
U(q)=\prod_{r\ge1}(1-q^r)^c,\quad
f=UP,\quad \partial=q\,d/dq.
\]

Use the Eisenstein convention

\[
E^\flat=-E_2/12=-1/12+2q+O(q^2).
\]

[Mason–Tuite, arXiv:0912.0117v1, Theorem 2.3, equation (87), and Theorem 6.1](https://arxiv.org/html/0912.0117v1) supply the period map, square-bracket sewing contraction, and Heisenberg normalization. Through order two they give

\[
\begin{aligned}
2\pi i(\Omega_{11}-\tau_1)&=\epsilon^2E^\flat_2+O(\epsilon^4),\\
2\pi i(\Omega_{22}-\tau_2)&=\epsilon^2E^\flat_1+O(\epsilon^4),\\
w&=-\epsilon+O(\epsilon^3),\\
Z_{M(1),2}
&=\eta_1^{-1}\eta_2^{-1}
\left(1+\frac{\epsilon^2}{2}E^\flat_1E^\flat_2+O(\epsilon^4)\right).
\end{aligned}
\tag{2}
\]

In this convention,

\[
F_{V,2}(\Omega(\tau_1,\tau_2,\epsilon))
=\frac{Z_{V,2}(\tau_1,\tau_2,\epsilon)}
{Z_{M(1),2}(\tau_1,\tau_2,\epsilon)^c}.
\tag{3}
\]

The common Hodge comparison follows from [Carpi–Codogni, arXiv:2605.26972v1, Theorem 8.1](https://arxiv.org/html/2605.26972v1#S8), calibrated by the lattice theta identity in the same sewing coordinates.

Let \(C_\square=[\epsilon^2]Z_{V,2}\), using the square-bracket metric, and let \(\widetilde C=(q_1q_2)^n C_\square\). For the ordinary trace-state series \(T(q)=\sum_{m\ge0}\tau_mq^m\in V_2[[q]]\),

\[
\boxed{
\widetilde C
=B(T(q_1),T(q_2))
-\frac{\partial P_1\,P_2+P_1\,\partial P_2}{12}
+\frac n{12}P_1P_2.
}
\tag{4}
\]

Indeed, decompose weight two into Virasoro primaries, translated weight-one states, and the conformal line. Square-bracket translated states have zero torus trace. The primary states and their pairings are unchanged. The ordinary conformal insertion has trace \(q^{-n}\partial P\); the square-bracket conformal vector \(\widetilde\omega=\omega-n\mathbf1\) has trace \(q^{-n}(\partial P-nP)\) and norm \(k\) in its corresponding metric. Replacing the conformal contribution gives (4). Thus the vacuum shift and every weight-two channel are retained.

Since \(\tau_0=0\),

\[
\begin{aligned}
[1]\widetilde C&=n/12,\\
[q_1]\widetilde C=[q_2]\widetilde C&=(n-1)d/12,\\
[q_1q_2]\widetilde C&=B(\tau_1,\tau_1)+(n-2)d^2/12.
\end{aligned}
\tag{5}
\]

Write \(Q=[w^2]F_{V,2}\). Its diagonal coefficient is \(f_1f_2\). Equations (2)–(3) give

\[
Q=U_1U_2\widetilde C
-kE^\flat_1E^\flat_2f_1f_2
-E^\flat_2(\partial f_1)f_2
-E^\flat_1f_1(\partial f_2).
\tag{6}
\]

Set \(b=d-24n=[q]f\). Since \([q]U=-24n\), the three respective contributions to \([q_1q_2]Q\) are

\[
\begin{aligned}
&B(\tau_1,\tau_1)+(n-2)d^2/12-4n(n-1)d+48n^3,\\
&-n(24-b)^2/12,\\
&-4b+b^2/6.
\end{aligned}
\]

Their sum is \(B(\tau_1,\tau_1)-4d+48n\), proving (1).

## Full genus-two Fourier integrality is false

Write

\[
F_{V,2}=\sum_{m_1,m_2,r}a(m_1,m_2,r)
q_1^{m_1}q_2^{m_2}e^{rw}.
\]

Even weight gives \(a(m_1,m_2,r)=a(m_1,m_2,-r)\). Positive semidefiniteness bounds \(|r|\le2\) for \(m_1=m_2=1\). Hence

\[
[q_1q_2w^2]F_{V,2}=a(1,1,1)+4a(1,1,2).
\tag{7}
\]

Integral Fourier coefficients would make this moment integral.

Use the actual construction already established in [the critical-order note](critical-order.md):

\[
W=V_{E_8}^{\otimes3},\qquad
B_m=\operatorname{Orb}_{C_m}(W^{\otimes m}),\qquad
V^{(m)}=B_m\otimes W.
\]

It is strongly rational and holomorphic, with \(c=24(m+1)\). The nontrivial twisted sectors have lowest weight greater than one, so

\[
(V^{(m)})_1=(E_8)_m^{\oplus3}\oplus(E_8)_1^{\oplus3},
\qquad d=1488.
\tag{8}
\]

For a simple current ideal \(\mathfrak g\) at level \(l\), its complete grade-one trace state is minus the quadratic current Casimir formed with the physical invariant dual. The Sugawara formula therefore gives

\[
\tau_{1,\mathfrak g}
=\frac{2(l+h^\vee)}{l}\omega_{\mathfrak g},
\qquad
B(\tau_{1,\mathfrak g},\tau_{1,\mathfrak g})
=\frac{2\dim\mathfrak g\,(l+h^\vee)}{l}.
\tag{9}
\]

For the norm, use \(B(\omega_{\mathfrak g},\omega_{\mathfrak g})
=l\dim\mathfrak g/[2(l+h^\vee)]\). Distinct commuting ideals have orthogonal Sugawara vectors. With \(\dim E_8=248\) and \(h^\vee=30\), equation (8) gives

\[
B(\tau_1,\tau_1)=47616+\frac{44640}{m}.
\]

Thus the actual normalized form satisfies

\[
\boxed{
[q_1q_2w^2]F_{V^{(m)},2}
=41712+48m+\frac{44640}{m}.
}
\tag{10}
\]

Since \(v_2(44640)=5\) and \(v_3(44640)=2\), these moments have unbounded denominators for \(m=2^a\) and \(m=3^a\). In particular,

\[
m=64:\quad\frac{90963}{2},
\qquad
m=27:\quad\frac{133984}{3}.
\tag{11}
\]

Equation (7) proves that the actual genus-two Fourier expansion is not integral at the indicated prime. This rejects the proposed full genus-two Fourier-integrality premise independently of the earlier genus-three counterexample.

It does not reject selected critical integrality: \(Z_{V^{(m)}}=jP_m(j)\), so its critical coefficient at \(n=m+1\) is divisible by twenty-four. The failure in (10) observes grade one on each torus. Nor does it exclude an independently chosen integral form with the same elliptic boundary; that differs from the actual vacuum section.

## The selected genus-two question remains

The global primal evaluator now extends over good elliptic curves, including at two and three. This removes the earlier primal global-extension premise. It does not by itself evaluate the second physical dual insertion integrally.

The companion note realizes the selected residue through the actual two-torus mixed source and the bounded coefficient extension \(12z=nD^2u\). It identifies the relevant elliptic Gram marks in different cohomological degrees. Their linking is not the cup-square of one odd class, so ordinary graded commutativity gives no automatic ternary cancellation.

The global elliptic Fay coefficient from [the balanced kernel](ternary-balanced-kernel.md) gives an integral trace-one operation on the open three-point configuration, including supplied functional-dual modules. Its diagonal and marked-point poles retain actual OPE residues. It does not create an integral pairing of two physical dual trace states or presently identify their linking with a holomorphic boundary.

The concurrent [cofinite integral-model construction](cofinite-integral-model.md) controls the \(C_2\) quotient over \(R[\omega]\) and isolates the residual periodic torsion tail. Primitive nilpotence of the conformal class remains an additional step. This finiteness information does not supply a physical-dual cap or split the selected two-current Bockstein.

The remaining construction is an actual holomorphic relation annihilating the selected two-current residue, or an integral scalar evaluator on its complete source. Full genus-two Fourier integrality is unavailable as a universal substitute; selected \(\mathcal T_2\) integrality remains weaker and unresolved.
