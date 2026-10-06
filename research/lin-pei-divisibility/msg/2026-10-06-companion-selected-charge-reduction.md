# Selected charge reduction at fourth defect one

This is a bounded response to the [companion assignment](2026-10-06-arithmetic-companion-assignment.md), under the [resumed entry and problem](resume-2026-10-06.md). It proposes an exact reduction for independent review, not a new divisibility theorem. The completed even-parameter and higher-defect results are reused without reopening them.

## Setup

Assume the remaining full-content-eight branch: \(n\) is odd, \(e=0\), \(D_4=1\), and \(P=K/\sqrt8\) is odd. Write \(C=B/8\) on \(K\), let \(w=k_+\) be its characteristic vector, and use the actual shift \(h=w/16\). The reviewed structure gives

\[
u=r,\qquad r\equiv0\pmod4,\qquad s=r+b,\qquad b\equiv0\pmod4.
\tag{1}
\]

Set \(\sigma=g^2\), \(a=g^4\), \(F=L^{\nu^2}\), \(Q=L^{\nu^4}\), and \(W=V_L^{\operatorname{orb}(g)}\). Use the canonical square decomposition

\[
U=V_L^{\operatorname{orb}(\sigma)}
=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30}.
\]

Choose \(v\in K\) with \(C(v,v)=m\) odd, and use \(S=2\operatorname{proj}_v\). Its momentum weight is \(k^2/(8m)\), where \(k=B(v,p)\), and its trace is two. All four sectors of \(U\) have integral \(k\), because \(\sigma\) fixes \(V_K\) pointwise. Put \(R=\mathbb Z_{(2)}\).

Write a subscript \(n,k\) for conformal weight \(n\) and \(v_0\)-charge \(k\). At the critical grade define the two nonnegative integers

\[
A_n(v)=\sum_{k\text{ odd}}\dim(V_L)_{n,k},
\]

\[
B_n(v)=\sum_{k\text{ odd}}\dim V_L(a)_{n,k}.
\tag{2}
\]

The second count is in the **full** actual fourth-twisted module at the integer grade \(n\). It contains both canonical square eigenspaces. Neither count uses a formal replacement character or discards a momentum coset.

The proposed reduction is

\[
\boxed{
\frac{\dim U_n}{12}
\equiv\frac{A_n(v)+2B_n(v)}{32m}
\pmod{2R}.}
\tag{3}
\]

Consequently, using the reviewed square divisor three and the [canonical tower criterion](../work/order-eight-content-eight.md#arithmetic-consequence),

\[
\boxed{
12\mid\dim W_n
\quad\Longleftrightarrow\quad
A_n(v)+2B_n(v)\equiv0\pmod{64}.}
\tag{4}
\]

The following proof retains the actual selected sector. In particular, it avoids assuming equality of individual pure-\(K\) selection phases in a companion comparison.

## Oscillator and primitive square contribution

The support of \(S\) is fixed by every power of \(g\). Its oscillator modes are integral, its vacuum anomaly is zero, and every canonical projection acts trivially on this Heisenberg factor. The oscillator contribution on each selected sector is therefore

\[
2\mathcal A(q)\operatorname{ch}Y_{i0},\qquad
\mathcal A(q)=\sum_{j\ge1}\frac{jq^j}{1-q^j},
\]

which has coefficients in \(2R\). This statement concerns the trace of the oscillator derivation; it does not assert that each oscillator eigenvalue of \(S\) is even.

Each full primitive \(\sigma\)-twisted momentum coefficient has the uniform multiplicity \(D_2\ge16\). Its charge weight lies in \((8m)^{-1}\mathbb Z\), so its weighted coefficient is in \(2R\). The sectors \(Y_{10}\) and \(Y_{30}\) are the whole respective integer-weight parts. Thus only the momentum trace in \(Y_{00}\oplus Y_{20}\) remains modulo \(2R\).

## Charge and orbit

The full-content-eight fixed square lattice satisfies \(F^*=F/4\). The [reviewed fixed-lattice and projection statements](../work/order-eight-fixed-lattice.md#even-charge-at-defect-one) give

\[
B(K,F)\subset4\mathbb Z,\qquad
B(K,Q)\subset2\mathbb Z,
\]

\[
(Q^*-w/4)\cap F_{\mathbb Q}=F/2-w/4,
\qquad
(Q^*-w/4)\cap K_{\mathbb Q}=K/2-w/4.
\tag{5}
\]

For the first equality in the second line, use \(\pi_FQ=F/2\) at fourth defect one and take its dual inside \(F_{\mathbb Q}\): \(Q^*\cap F_{\mathbb Q}=2F^*=F/2\). The shift lies in \(F_{\mathbb Q}\). In particular, all fourth-twisted momenta in \(F_{\mathbb Q}\) have even \(K\)-charge.

If a seed momentum has odd charge, it is outside \(Q\). Its \(\nu\)-orbit has length eight and its \(\nu^2\)-orbit length four. Selection of the canonical \(\sigma\)-invariant space retains one quarter of the whole momentum-orbit block. The opposite momentum has opposite nonzero charge and lies in a different \(\nu\)-orbit. Hence

\[
A_n(v)\in16\mathbb Z,
\qquad
\dim(Y_{00})_{n,\mathrm{odd}}=A_n(v)/4.
\tag{6}
\]

If a fourth-twisted momentum has odd charge, (5) excludes \(F_{\mathbb Q}\). Its \(\nu\)-orbit has length four and its \(\nu^2\)-orbit length two. On integer grade the canonical \(\sigma\)-action has square one and exchanges the two momentum blocks, so its \(+1\)-selection retains half their dimension, with the exact factor \(D_4=1\). Opposite charge supplies a distinct orbit. Thus

\[
B_n(v)\in8\mathbb Z,
\qquad
\dim(Y_{20})_{n,\mathrm{odd}}=B_n(v)/2.
\tag{7}
\]

Put

\[
O_n(v)=A_n(v)/4+B_n(v)/2\in4\mathbb Z.
\tag{8}
\]

Every signed orbit packet just considered contributes four identical selected charge weights. Since an odd integer satisfies \(k^2\equiv1\pmod8\), its contribution to the momentum trace differs from its selected dimension divided by \(8m\) by a multiple of four in \(R\). Therefore the total odd-charge contribution is

\[
\frac{O_n(v)}{8m}\pmod{2R}.
\tag{9}
\]

For even charge divisible by four, the individual weight \(k^2/(8m)\) already lies in \(2R\). For charge \(k\equiv2\pmod4\), a seed momentum lies outside \(F\). The action implementing \(g\) pairs two distinct \(\nu^2\)-momentum orbits, and preserves the selected space. Opposite charge doubles this pair again. Thus the selected multiplicity is a multiple of four, making its half-integral weight even at two. This argument permits zero selected multiplicity and retains any oscillator eigenspace condition.

The same reasoning applies to a fourth-twisted momentum outside \(F_{\mathbb Q}\). If it lies in \(F_{\mathbb Q}\setminus K_{\mathbb Q}\), \(\nu\) directly pairs two distinct momentum blocks; opposite charge again gives a multiplicity divisible by four. The only remaining even-charge contribution is the pure-\(K\) fourth slice.

## Pure fixed slice at odd grade

Take \(p\in K/2-w/4\), and write \(p=(2x-w)/4\) with \(x\in K\). Its momentum norm is

\[
\frac{p^2}{2}
=\frac{C(2x-w,2x-w)}4
\equiv\frac r4\pmod{2\mathbb Z}.
\tag{10}
\]

Indeed \(C(x,x)-C(x,w)\) is even and the characteristic-norm congruence gives \(C(w,w)\equiv r\pmod8\). The fourth-twisted oscillator ground weight is \(\rho_4=r/4\). Consequently every pure-\(K\) momentum ground state has **even integral** total conformal weight, because \(r/2\) is even by (1).

Remove this ground power. The full oscillator series and its \(\sigma\)-inserted series are

\[
\mathcal F(q)=
\prod_{j\ge1}(1-q^j)^{-2r-2s}
\prod_{j\ge1}(1-q^{j-1/2})^{-4r},
\]

\[
\mathcal T(q)=
\prod_{j\ge1}(1-q^j)^{-2r}
(1+q^j)^{-2s}
\prod_{j\ge1}(1+q^{2j-1})^{-2r}.
\tag{11}
\]

The last factor combines the \(+i\) and \(-i\) eigenvalues of \(\nu^2\) on the \(\Phi_8\)-oscillators. In (1), \(2r\), \(2s\), and \(2r+2s\) are divisible by eight, while \(4r\) is divisible by sixteen. The elementary congruence

\[
(1\pm X)^8\equiv(1-X^4)^2\pmod4
\]

and its inverted powers imply

\[
\mathcal F(q),\mathcal T(q)\in R[[q^4]]+4R[[q^{1/2}]].
\tag{12}
\]

In particular, both coefficients at an odd integral oscillator energy are divisible by four. On the one-dimensional momentum ground block, the canonical \(\sigma\)-action is some sign \(\varepsilon(p)\): its square is one because the ground weight is integral. For either possible sign, the selected oscillator dimension at the critical odd grade is a coefficient of

\[
\frac{\mathcal F(q)+\varepsilon(p)\mathcal T(q)}2
\]

at an odd integral energy, hence is even. No value of \(\varepsilon(p)\) has been assumed or matched to a companion.

The pure-\(K\) charge is even by (5). If it is two modulo four, its energy has denominator two, but opposite momenta have equal selected dimensions. This uses the canonical self-contragredient sector \(Y_{20}\); it preserves the \(+1\)-selection and sends the momentum to its negative. The resulting two-block contribution is even because the individual selected block dimension just proved is even. Charge divisible by four was already covered. Thus the entire pure-\(K\) fourth contribution lies in \(2R\).

## Residual invariant

All contributions except (9) now lie in \(2R\). The critical quadratic identity gives \(\operatorname{Tr}_{U_n}o(a_S)=\dim U_n/12\). Combining this with (8)–(9) proves (3). Since \(A_n+2B_n=4O_n\), equation (3) is even at two exactly when \(64\mid A_n+2B_n\), proving the equivalence (4).

For an actual covered odd-\(P\) companion, the same argument applies. Its corresponding sum is zero modulo 64, by its established divisibility and the same canonical tower criterion. Thus the requested companion transfer is reduced exactly to preservation of

\[
\bigl[A_n(v)+2B_n(v)\bigr]\in\mathbb Z/64\mathbb Z.
\tag{13}
\]

The orbit count lies in \(16\mathbb Z\) by (6)–(7). The [existing order-four theorem](../work/order-eight-content-eight.md#arithmetic-consequence) gives \(12\mid\dim U_n\) at odd \(n\); together with (3), this improves the count to \(32\mid A_n+2B_n\). Thus the exact remaining invariant is the parity of \((A_n+2B_n)/32\). This calculation does **not** prove that this parity vanishes or is preserved by the companion graph. It removes the pure-fixed selection phase from the critical obstruction by proving an estimate valid for both signs. The remaining data are exact odd-charge seed and full fourth-twist counts, including every oscillator multiplicity.

**Review state:** author derivation complete; independent review requested. No canonical file has been changed.
