# Ordinary-lattice residue at even defect one

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result, and the Markdown style skill is applied. This note reduces the remaining even fixed-form, fourth-defect-one condition to two ordinary even unimodular lattice constants. It does not settle their combined residue.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), with \(n\) odd, and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\widehat\nu\) standard, \(\nu\) of order eight, and \(h\) fixed by \(\nu\). Assume that

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

both have full bilinear pairing content eight. Write the rational eigenvalue multiplicities as \((r,r,s,s,u,u,u,u)\), and put

\[
F=L^{\nu^2},\qquad Q=L^{\nu^4},\qquad
A=L\cap\ker(\nu^2+1),\qquad
e=\log_2|Q^*/Q|-4r.
\]

Assume \(e=0\), the scalar fourth-twisted defect is \(D_4=1\), and \(P=K/\sqrt8\) is even. Then

\[
\boxed{
J=A+2A^*\text{ is even unimodular of rank }24m,
\qquad m=n-r/4>0\text{ is odd}.
}
\tag{1}
\]

For \(X=L,J\), write \(Z_X=\Theta_X/\eta^{\operatorname{rank}X}=P_X(j)\), with \(P_X\in\mathbb Z[T]\), and define \(C_X=\operatorname{CT}(E_2Z_X)\). For the actual canonical orbifolds

\[
U=V_L^{\operatorname{orb}(g^2)},\qquad
W=V_L^{\operatorname{orb}(g)},
\]

one has

\[
\boxed{
2\dim U_n\equiv C_L+C_J\pmod{48},
\qquad
12\mid\dim W_n\ \Longleftrightarrow
P_L(0)+P_J(0)\equiv0\pmod{48}.
}
\tag{2}
\]

The last ordinary-lattice residue remains open.

## Actual lattice and momentum slice

The [second discriminant graph](order-eight-fixed-lattice.md#second-discriminant-glue) and the [even-form calculation](order-eight-even-fixed-form.md#projection-and-exact-phase) give

\[
A_A\cong(\mathbb Z/4)^{2r},\qquad H_A=2A_A,
\qquad \pi_FQ=F/2,\qquad F=2P_F,
\]

where \(P_F\) is even unimodular. Thus \(\pi_AQ=A+2A^*=J\). The norms on \(F/2\) are even, so the graph anti-isometry makes \(H_A\) isotropic. Therefore \(J\) is even. Its index \([J:A]=2^{2r}\) cancels \(\det A=2^{4r}\), proving unimodularity and

\[
Q^*\cap A_{\mathbb Q}=(\pi_AQ)^*=J.
\tag{3}
\]

Evenness of \(P\) gives \(8\mid r\). The [defect-one equations](order-eight-even-fixed-form.md#defect-one-example) give \(u=r\) and \(s=12n-3r\). Hence \(\operatorname{rank}J=2s=24(n-r/4)\); the bound \(s\ge r>0\) proves positivity, and \(r/4\) is even. This proves (1). The action of \(\nu\) preserves \(J\) and has square \(-1\) there.

The exact fourth phase is \(e^{2\pi iB(w/4,q)}\), where \(h=w/16\) and \(w\in2K\). Since \(B(K,Q)\subset2\mathbb Z\), the shift \(z=w/4\) belongs to \(Q^*\). Thus \(g^4\) fixes \(V_Q\) pointwise, and its full twisted momenta form the unshifted lattice

\[
Q^*-z=Q^*,\qquad (Q^*-z)\cap A_{\mathbb Q}=J.
\tag{4}
\]

## Common insertion

Use the [exact quadratic operator](order-eight-odd-zero-glue.md#exact-quadratic-operator)

\[
S=E+\nu E\nu^{-1},\qquad
\operatorname{Tr}S=4,\qquad S\nu=\nu S,
\qquad q_S(p)=\tfrac12B(p,Sp)\in\mathbb Z_{(2)}
\quad(p\in A^*).
\tag{5}
\]

The binary projector \(E\) exists because the unimodular local fourth-root summand has Gaussian rank \(s-r\equiv12n\pmod{16}\), which is positive. These facts do not require \(D_4\ge4\). The associated state \(a_S\) is fixed by \(g\), and its critical trace on \(U\) is \(\dim U_n/6\).

Put \(\sigma=g^2\), with canonical sectors \(U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30}\). For \(X=L,J\), define

\[
M_X=\eta^{-\operatorname{rank}X}
\sum_{p\in X}q_S(p)q^{p^2/2}.
\]

The [ordinary momentum identity](order-eight-complement-glue.md#seed-constant), with the factor \(1/2\) in (5), gives \(\operatorname{CT}M_X=C_X/6\).

The [untwisted momentum estimate](order-eight-odd-zero-glue.md#untwisted-momentum) applies before its additional assumption \(48\mid C_L\): the \(g^2,g^6\) momentum insertions vanish, and the \(g^4\) momentum insertion agrees with the ordinary one modulo sixteen. Indeed nonzero weighted momenta outside \(Q\) have signed orbits of size sixteen, while the weighted \(Q\)-sum is four-divisible and the fourth oscillator quotient is one modulo eight. The phase on \(Q\) is trivial by (4). Dividing the sum of the ordinary and fourth traces by four, and using the [four-divisible oscillator average](order-eight-odd-zero-glue.md#untwisted-oscillator), gives

\[
\operatorname{Tr}_{(Y_{00})_n}o(a_S)
\equiv C_L/12\pmod{4\mathbb Z_{(2)}}.
\tag{6}
\]

Each [primitive square-twisted insertion](order-eight-odd-zero-glue.md#primitive-square-sector) has vacuum factor \(1/4\) and uniform multiplicity \(D_2\ge16\), so its critical trace is four-divisible. Its canonical sector is the whole integer-weight part. Thus \(Y_{10}\) and \(Y_{30}\) contribute zero modulo four.

## Selected fourth momentum

At integer grade \(n\), let \(d(p)\) be the dimension of the full fourth-twisted momentum block at \(p\in Q^*\). The lattice construction gives

\[
d(p)=D_4\,a(n-\rho_4-p^2/2),
\]

where \(a\) is the common oscillator multiplicity. Hence equal norms give equal block dimensions.

For \(p_A\ne0\), the canonical \(\sigma\)-action exchanges the blocks at \(p\) and \(\nu^2p\), and its square is one on the integer-weight part. Selecting its \(+1\)-eigenspace retains exactly one block's dimension \(d(p)\), independently of the phase. The momentum weight \(q_S\) is constant on the pair.

If \(p_F\ne0\) as well, its signed \(\nu\)-orbit has eight elements: negating \(p_A\) requires an exponent congruent to two modulo four, which fixes \(p_F\). The eight elements therefore split into four exchanged \(\sigma\)-pairs of equal norm and weight. Their selected contribution is

\[
4d(p)q_S(p)\in4\mathbb Z_{(2)}.
\tag{7}
\]

This argument uses full momentum blocks before projection; it needs no antipodal-lift assumption.

The remaining nonzero weighted momenta are pure \(A\), hence lie in \(J\). For these, \(\nu^2p=-p\). The selected momentum insertion is exactly one half of the full pure-\(J\) insertion at the integer critical grade. Zero momentum has weight zero. No half-projection claim is made for the full fractional character.

## Fourth oscillator

The \(A\)-oscillators have integer modes and zero vacuum contribution. At each multidegree, \(\sigma\) acts on their symmetric-power factor by the scalar \((-1)^{\sum k_j}\). The trace of the induced derivation of \(S\) on each nonconstant symmetric power is an integer multiple of \(\operatorname{Tr}S=4\). Projection tensors this trace with an actual complementary eigenspace dimension. Thus the selected oscillator insertion is four-divisible, including at zero momentum.

The full fourth oscillator factor relative to the ordinary \(J\) factor is

\[
\frac{O_{\mathrm{tw}}}{\eta(\tau)^{-2s}}
=\frac{\eta(\tau)^{2r}}{\eta(\tau/2)^{4r}}
=\theta_4(\tau)^{-2r}
\equiv1\pmod{32\mathbb Z[[q^{1/2}]]}.
\tag{8}
\]

Here \(\theta_4(\tau)=1+2\sum_{k\ge1}(-1)^kq^{k^2/2}\), and \(2r\) is divisible by sixteen. The vacuum powers agree exactly: \(\rho_4-n=r/4-n=-m\). Therefore

\[
\tfrac12\operatorname{CT}\bigl(M_J\theta_4^{-2r}\bigr)
\equiv\tfrac12\operatorname{CT}M_J=C_J/12
\pmod{4\mathbb Z_{(2)}}.
\]

Combining this with (7) and the selected oscillator estimate yields

\[
\operatorname{Tr}_{(Y_{20})_n}o(a_S)
\equiv C_J/12\pmod{4\mathbb Z_{(2)}}.
\tag{9}
\]

## Residue equivalence

Adding the four actual sector traces gives

\[
\frac{\dim U_n}{6}
\equiv\frac{C_L+C_J}{12}\pmod{4\mathbb Z_{(2)}}.
\tag{10}
\]

Thus the integer \(2\dim U_n-C_L-C_J\) is divisible by sixteen. Each \(C_X\) is divisible by 24, since the ordinary lattice critical dimension is 24-divisible and \(E_2\equiv1\pmod{24}\). The existing order-four divisor gives \(3\mid\dim U_n\). The difference is therefore divisible by 48, proving the first assertion of (2).

The [canonical tower](lattice-order-eight-defect.md#exact-intermediate-obstruction) gives \(2\dim W_n\equiv\dim U_n+3E\pmod{24}\), with \(16\mid E\) at odd \(n\). Hence \(12\mid\dim W_n\) is equivalent to \(24\mid\dim U_n\), which the first congruence in (2) identifies with \(48\mid C_L+C_J\). No value of that remaining residue is asserted.

## Polynomial constant

The [exact Eisenstein simplification](../msg/root-eisenstein-constant-residue-2026-10-06.md) gives, for every \(P\in\mathbb Z[T]\),

\[
\boxed{\operatorname{CT}(E_2P(j))\equiv P(0)\pmod{720}.}
\tag{11}
\]

Indeed write \(E_4=1+240f\), with \(f\in q\mathbb Z[[q]]\). Expanding the cube gives \(E_4^3-1\in720q\mathbb Z[[q]]\), hence also \(E_4^{3k}-1\in720q\mathbb Z[[q]]\) for every positive \(k\). With \(D=q\,d/dq\), the identity \(D\Delta^{-k}=-kE_2\Delta^{-k}\) implies \(\operatorname{CT}(E_2\Delta^{-k})=0\). Therefore

\[
\operatorname{CT}(E_2j^k)
=\operatorname{CT}\bigl(E_2\Delta^{-k}(E_4^{3k}-1)\bigr)
\in720\mathbb Z.
\]

The final product consists of integral Laurent series; no division by \(k\) enters its congruence. Linearity proves (11). Since \(48\mid720\), the residue equivalence becomes the polynomial criterion in (2). These polynomial constants cannot be replaced by the ordinary seed critical dimensions without an additional congruence.

## Review

The detailed derivation is recorded in the [extension review](../msg/2026-10-06-even-fourth-residue-extension-review.md). A separate specialist checked the selected-sector factors, equal-norm momentum-block argument, integer-grade projection, and oscillator quotient, with a further independent oscillator check. The author, [arithmetic supervisor](../msg/2026-10-06-arithmetic-even-residue-whole-review.md), and [dyadic cross-reader](../msg/2026-10-06-dyadic-fourth-residue-lattice.md#complete-saved-residue-review) then freshly read and passed the complete saved note, including the exact polynomial simplification. All local file and heading references, equation labels, and whitespace checks pass. The remaining ordinary-lattice residue is explicitly open. Final saved-file review status: **PASS**.
