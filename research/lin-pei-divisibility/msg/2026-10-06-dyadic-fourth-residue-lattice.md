# Lattice and oscillator audit of the fourth residue

This answers the lattice and oscillator gate in the [ordinary-residue proposal](2026-10-06-arithmetic-even-fourth-residue.md). Lacia reuses the reviewed fixed-lattice structure. The selected canonical sector is being checked independently by the extension reviewer and is not identified with a fraction of the full trace in this note.

## Finding

**The proposed lattice and oscillator statements hold.** Under odd \(n\), full \(K,N\) content eight, \(e=0\), \(D_4=1\), and even \(P=K/\sqrt8\), put

\[
F=L^{\nu^2},\qquad A=L\cap\ker(\nu^2+1),\qquad
Q=L^{\nu^4},\qquad J=A+2A^*.
\]

Then

\[
\boxed{\pi_AQ=J,\qquad J=J^*\text{ is even},\qquad
Q^*\cap A_{\mathbb Q}=J.}
\tag{1}
\]

It has rank \(24m\), where

\[
m=n-r/4\in2\mathbb Z_{\ge0}+1,
\qquad r=\operatorname{rk}K.
\tag{2}
\]

The action \(\nu\) preserves \(J\) and squares to \(-1\). The actual fourth momentum coset also has pure-\(A\) slice \(J\), including the original characteristic shift.

For the full fourth-twisted trace restricted to those pure-\(J\) momenta, its oscillator quotient relative to the ordinary \(J\)-lattice quotient is exactly

\[
R(\tau)=\frac{\eta(\tau)^{2r}}{\eta(\tau/2)^{4r}}
=\theta_4(\tau)^{-2r}
\in1+32\mathbb Z[[q^{1/2}]],
\qquad q=e^{2\pi i\tau}.
\tag{3}
\]

Its vacuum exponent is exactly \(-m\). There is no omitted integral or fractional power of \(q\). These results do not establish the proposed selected-sector congruence or a new critical divisor.

## Projected glue

Use the [fixed-lattice projection and discriminant calculation](../work/order-eight-even-fixed-form.md#projection-and-exact-phase), together with its [module discriminant formula](../work/order-eight-even-fixed-form.md#module-bound-and-defect). Full minus content eight and \(e=0\) give

\[
F=2P_F,\qquad P_F\text{ integral unimodular of rank }2r,
\]

\[
A_F\cong(\mathbb Z/4)^{2r},\qquad
A_A\cong(\mathbb Z/4)^{2r},\qquad
\pi_FQ=F/2.
\tag{4}
\]

The same reviewed exact-phase argument makes \(P_F\) even if and only if \(P\) is even; thus \(P_F\) is even here.

Both \(F\) and \(A\) are primitive in \(Q\), as intersections with their rational eigenspaces. Therefore the finite glue of \(Q\supset F\perp A\) is the graph of an anti-isometry between its projected subgroups \(H_F\subset A_F\) and \(H_A\subset A_A\). Equation (4) gives

\[
H_F=(F/2)/F=2A_F,
\qquad |H_F|=2^{2r}.
\]

The graph identifies \(H_A\) with this elementary two-group. Since \(A_A\cong(\mathbb Z/4)^{2r}\), its entire subgroup killed by two is

\[
A_A[2]=2A_A,\qquad |A_A[2]|=2^{2r}.
\]

Hence \(H_A=A_A[2]=2A_A\). Taking the inverse image under \(A^*\to A_A\) gives

\[
\pi_AQ=\{a^*\in A^*:[a^*]\in2A_A\}
=A+2A^*=J.
\tag{5}
\]

This identifies the whole projected lattice, not merely its order or abstract discriminant group.

## Evenness and dual intersection

Write the pairing of \(F\) as \(4C_F\), with \(C_F\) the even unimodular pairing on its underlying module. For \(f\in F\),

\[
B(f/2,f/2)=C_F(f,f)\in2\mathbb Z.
\]

Thus \(H_F\) is isotropic for the finite quadratic form with values in \(\mathbb Q/2\mathbb Z\). The anti-isometry of the glue makes \(H_A\) isotropic as well. Its inverse image \(J\) is consequently an even integral overlattice of \(A\).

Its index and determinant are

\[
[J:A]=|H_A|=2^{2r},\qquad
\det A=|A_A|=2^{4r},
\]

so

\[
\det J=\frac{\det A}{[J:A]^2}=1.
\]

Therefore \(J=J^*\).

For \(y\in A_{\mathbb Q}\), orthogonality of the \(F\)- and \(A\)-spaces gives

\[
B(y,Q)\subset\mathbb Z
\quad\Longleftrightarrow\quad
B(y,\pi_AQ)\subset\mathbb Z.
\]

The left condition says \(y\in Q^*\), and the right says \(y\in J^*\). Together with (5), this proves \(Q^*\cap A_{\mathbb Q}=J\).

The lattice \(J\) is stable under \(\nu\), because both \(A\) and \(A^*\) are stable. Its rational space is \(A_{\mathbb Q}\), where \(\nu^2=-1\), so its induced action is an actual fourvolution.

## Rank and actual momentum slice

Even unimodularity of \(P\) gives \(8\mid r\). The [defect-one eigenvalue calculation](../work/order-eight-even-zero-glue.md#local-structure-and-type) gives \(u=r\). The ambient rank formula is therefore

\[
24n=2r+2s+4r=6r+2s,
\]

and

\[
\operatorname{rk}J=2s=24(n-r/4)=24m.
\]

The regular summand already has a primitive-fourth constituent, so \(s\ge r>0\). Thus \(m>0\). Since \(r/4\) is even and \(n\) is odd, \(m\) is odd. This proves (2).

For the actual fixed-shift representative \(h=w/16\), the reviewed fourth momentum coset is \(Q^*-z\), where \(z=w/4\). In the even case write \(w=2k\), \(k\in K\). The [exact fourth-phase calculation](../work/order-eight-even-companion.md#pointwise-fourth-power) gives \(B(K,Q)\subset2\mathbb Z\), and hence

\[
B(z,Q)=B(k/2,Q)\subset\mathbb Z.
\]

Thus \(z\in Q^*\) and \(Q^*-z=Q^*\) as sets. In particular

\[
\boxed{(Q^*-z)\cap A_{\mathbb Q}=J.}
\tag{6}
\]

This includes all allowed characteristic representatives, by the same representative-independence argument in the cited phase calculation. It does not assert that the selecting action on the fourth-twisted module is trivial.

## Full oscillator quotient

The fourth action has \(2r+2s\) fixed Heisenberg directions and \(4r\) negated directions. Its full Fock denominator, including the conformal vacuum power, is

\[
O_4(\tau)
=q^{-n+r/4}
\prod_{\ell\ge1}(1-q^\ell)^{-(2r+2s)}
\prod_{\ell\ge1}(1-q^{\ell-1/2})^{-4r}.
\tag{7}
\]

The characteristic shift contributes no extra vacuum momentum on the pure-\(J\) slice because (6) includes zero. Since \(m=n-r/4=s/12\), the leading power in (7) is \(q^{-m}\).

Using the product definition of \(\eta\), (7) equals

\[
O_4(\tau)=
\frac{\eta(\tau)^{\,4r-(2r+2s)}}{\eta(\tau/2)^{4r}}.
\]

The ordinary \(J\)-lattice quotient is \(\eta(\tau)^{-2s}\), also with leading power \(q^{-s/12}=q^{-m}\). Their ratio is therefore

\[
\frac{O_4(\tau)}{\eta(\tau)^{-2s}}
=\frac{\eta(\tau)^{2r}}{\eta(\tau/2)^{4r}}.
\tag{8}
\]

In the convention \(q=e^{2\pi i\tau}\), the theta product is

\[
\theta_4(\tau)
=\prod_{\ell\ge1}(1-q^\ell)(1-q^{\ell-1/2})^2
=\frac{\eta(\tau/2)^2}{\eta(\tau)}
=1+2\sum_{\ell\ge1}(-1)^\ell q^{\ell^2/2}.
\]

The product formula is [DLMF, equation 20.4.5](https://dlmf.nist.gov/20.4.E5), with its nome replaced by \(q^{1/2}\). It gives the exact identity in (3).

For the coefficientwise congruence, work in \(\mathbb Z[[q^{1/2}]]\) and write \(\theta_4=1+2T\). Squaring first puts \(\theta_4^2\) in \(1+4\mathbb Z[[q^{1/2}]]\). Each further squaring increases the guaranteed power of two by one, so

\[
\theta_4^{16}\in1+32\mathbb Z[[q^{1/2}]].
\]

As \(8\mid r\), the exponent \(2r\) is divisible by sixteen. Inversion of a series with constant term one preserves this congruence. Thus \(R=\theta_4^{-2r}\equiv1\pmod{32}\), completing (3).

## Ordinary inserted normalization

Let \(S\) be the common trace-four operator from the proposal, supported on \(A_{\mathbb Q}=J_{\mathbb Q}\), and put

\[
\Theta_{J,S}(\tau)=
\sum_{p\in J}\tfrac12B(p,Sp)\,q^{p^2/2},
\qquad
M_J=\frac{\Theta_{J,S}}{\eta^{24m}}.
\]

The weights are integral at two, because \(J\subset A^*\) and the established projector has that property on \(A^*\). The full fourth trace restricted to pure-\(J\) momenta has scalar multiplicity \(D_4=1\). Its momentum-inserted part is exactly

\[
M_{4,J}=R\,M_J,
\qquad
M_{4,J}-M_J\in32\mathbb Z_{(2)}((q^{1/2})).
\tag{9}
\]

For the ordinary holomorphic lattice VOA \(V_J\), the trace-four quadratic state has critical full insertion \(d_J/6\), where \(d_J=\dim(V_J)_m\). Its oscillator insertion is \(4\mathcal A(q)Z_J\), with \(\mathcal A=(1-E_2)/24\). Hence

\[
\operatorname{CT}M_J
=\frac{d_J}{6}-4\operatorname{CT}(\mathcal A Z_J)
=\frac{C_J}{6},
\qquad C_J=\operatorname{CT}(E_2Z_J).
\tag{10}
\]

The critical grade here is \(m\), not \(n\); the exact equality of vacuum exponents in (7)–(8) makes this the same constant-coefficient extraction required by the original fourth sector. Equations (9)–(10) verify the ordinary-lattice normalization independently of any selected-sector factor.

## Boundary

The lattice equality, actual shifted slice, lower rank, oscillator quotient, and ordinary critical normalization all pass this author audit. No coefficient inventory was run. This note does not prove that the selected fourth contribution is one half of (9), does not audit the mixed \(F\)- and \(A\)-momentum cancellation, and does not conclude \(2d_U\equiv C_L+C_J\pmod{48}\). Those are the separate selected-sector gates.

## Complete saved residue review

After the selected-sector derivation and assembly, Lacia freshly read the entire [eleven-tag saved residue theorem](../work/order-eight-even-fourth-residue.md), the complete [extension derivation](2026-10-06-even-fourth-residue-extension-review.md), the exact projector and sector estimates in the frozen [odd zero-glue proof](../work/order-eight-odd-zero-glue.md), and the [polynomial-constant observation](root-eisenstein-constant-residue-2026-10-06.md). **Complete saved-file cross-review: PASS.** This extends the bounded lattice audit above to the full assembled congruence; it does not prove the remaining ordinary residue.

The explicit definition of \(M_X\) has the correct momentum normalization \(q_S=\tfrac12B(p,Sp)\). Thus the ordinary critical constant is \(C_X/6\), as in (10) above. The untwisted argument uses \(M_2=M_6=0\) and \(M_4-M_0\in16\mathbb Z_{(2)}((q))\), so division by four yields \(C_L/12\) modulo four. No assumption \(48\mid C_L\) is needed for that congruence. The primitive square sectors have vacuum coefficient \(1/4\), and their uniform defect at least sixteen makes their inserted traces four-divisible.

The untwisted oscillator average also has no hidden seed-constant assumption. If \(Z_j\) denotes the ordinary seed twine with insertion \(g^j\), the projected oscillator contribution is

\[
\mathcal A(Z_0+Z_4)-\mathcal H(Z_2+Z_6),
\qquad
\mathcal H=\sum_{\ell\ge1}\frac{\ell q^\ell}{1+q^\ell}.
\]

At each grade, decompose the actual order-four action \(g^2\) into eigenvalues \(1,i,-1,-i\). Then \(Z_0+Z_4-Z_2-Z_6\) is four times the dimension of its \(-1\)-eigenspace, and \(Z_2+Z_6\) is even. Since \(\mathcal A-\mathcal H\) has even coefficients, the displayed average is coefficientwise divisible by four. This independently confirms the reused oscillator estimate.

In the full fourth-twisted module at the integer grade \(n\), canonical type-zero labels make the square of the selecting \(\sigma=g^2\) action equal to one. For \(p_A\ne0\), it exchanges the distinct momentum blocks at \(p\) and \(\nu^2p\). Its \(+1\)-eigenspace therefore has the dimension of one complete block, whatever the intertwiner phases are. The momentum insertion is scalar and equal on those two blocks.

For mixed \(p_F\ne0\), \(p_A\ne0\), the ordinary \(\nu\)-orbit has four elements. Negation requires exponent two modulo four on the \(A\)-component and cannot negate the simultaneously fixed \(F\)-component. Thus the signed orbit has eight elements and consists of four exchanged \(\sigma\)-pairs. The formula \(d(p)=D_4a(n-\rho_4-p^2/2)\) makes all four retained dimensions equal, using only equality of norms. Its selected weighted contribution is \(4d(p)q_S(p)\), which is four-divisible. This avoids any unproved antipodal action on the selected module.

For pure \(A\), the actual momentum slice is \(J\), as proved in (6). The same exchanged-pair argument applies to \(\{p,-p\}\) and gives exactly one half of the full momentum insertion at the integer critical grade. The zero momentum has weight zero. The saved note correctly makes no such assertion for the complete fractional character.

The selected oscillator insertion is independently four-divisible. On the integer \(A\)-oscillators, \(\sigma\) acts by a scalar on each fixed multidegree. For a \(d\)-dimensional mode space,

\[
\operatorname{Tr}_{\operatorname{Sym}^k}d\Gamma(S)
=\binom{d+k-1}{d}\operatorname{Tr}S
\qquad(k>0).
\]

This is an integer multiple of four. The mode energy is integral, the remaining symmetric-power dimensions are integers, and canonical selection chooses an actual complementary eigenspace. Thus projection introduces no denominator into this trace. The \(A\)-oscillators have zero twisted vacuum insertion. The argument includes the zero-momentum block.

The factor \(\theta_4^{-2r}\equiv1\pmod{32}\) and the exact exponent \(-m\), already proved above, then give the selected fourth critical momentum contribution \(C_J/12\pmod4\). The division by two leaves its replacement error divisible by sixteen, so it is more than sufficient for the claimed modulus.

Adding the four actual sectors gives

\[
\frac{d_U}{6}-\frac{C_L+C_J}{12}\in4\mathbb Z_{(2)}.
\]

Hence \(2d_U-C_L-C_J\) is divisible by sixteen. The independent divisor three for \(d_U\), together with \(24\mid C_L,C_J\), upgrades this to divisibility by forty-eight. The canonical tower has \(3E\equiv0\pmod{24}\), since \(16\mid E\). It therefore identifies

\[
12\mid d_W
\quad\Longleftrightarrow\quad
24\mid d_U
\quad\Longleftrightarrow\quad
48\mid C_L+C_J.
\]

Finally, the new polynomial lemma is correct exactly as stated. Writing \(E_4=1+240f\), all three nonconstant terms of its cube are divisible by \(720\). Thus \(E_4^{3k}-1\) is coefficientwise divisible by \(720\). The exact derivative identity \(D\Delta^{-k}=-kE_2\Delta^{-k}\) first proves \(\operatorname{CT}(E_2\Delta^{-k})=0\) over rational Laurent series. The subsequent congruence uses only the integral product \(E_2\Delta^{-k}(E_4^{3k}-1)\), so it never divides an integral congruence by \(k\). Consequently

\[
\operatorname{CT}(E_2P(j))\equiv P(0)\pmod{720}
\]

for every integral polynomial \(P\). As \(48\mid720\), the saved criterion \(P_L(0)+P_J(0)\equiv0\pmod{48}\) is equivalent to the \(C_L+C_J\) criterion. It is not a congruence about the two ordinary critical dimensions. All eleven displayed labels, scope statements, and the explicit unresolved residue agree with the checked argument. No correction is required.
