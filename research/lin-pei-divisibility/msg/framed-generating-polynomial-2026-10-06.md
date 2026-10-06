# Generating polynomial reply

The [assigned task](framed-arithmetic-start-2026-10-06.md#generating-polynomial), full entry, and existing critical-count and Clifford proofs were read. Their passed checks are reused. The Markdown style skill is applied. No canonical file is changed.

## Result

There is an actual strongly rational holomorphic framed VOA $U$ of central charge $32$ with

\[
\dim U_1=1,
\qquad
\operatorname{ch}U=\frac{E_4}{\eta^8}(j-991).
\tag{1}
\]

Consequently, for every $n\ge2$, the actual framed VOA

\[
V_n=U\otimes V_{E_8}^{\otimes(3n-4)}
\]

has central charge $24n$ and character

\[
P_n(j)=j^{n-1}(j-991).
\tag{2}
\]

With the generating variable $z=c^{12}$ from the assigned task, its exact numerator modulo two is

\[
\boxed{R_n(z)=z^{2n}P_n(z^{-2})=1+z^2.}
\tag{3}
\]

Thus a universal fourth-power identity $R_n\in\mathbb F_2[z^4]$ is false, including for odd $n\ge3$. Every stronger uniform Frobenius condition fails on the same family. The derivative of the polynomial square root is nonzero: $(\sqrt{R_n})'=1$. Equivalently the second Hasse derivative is $D_z^{(2)}R_n=1$.

This is not a counterexample to critical parity or Lin–Pei divisibility. The polynomial constant in (2) is zero for every $n\ge2$. For example, the charge-$48$ character has critical dimension $947304-991\cdot744=210000$. The conclusion is that an identity forcing all intermediate numerator coefficients to vanish cannot replace the required cancellation of its top coefficient.

## Actual graph construction

Use the already verified extended doubled Golay code $D_0$ of length $48$, dimension $13$, and complete reference section $t^0$. The exact generator convention is `golay_section()` in the [reviewed Clifford checker](../work/framed_clifford_phase_check.py). Its first generator is the all-one word. Let $E=\operatorname{RM}(1,4)$, with its standard five-generator basis consisting of the constant one followed by the four coordinate functions on $\mathbb F_2^4$. Use its actual Clifford section $t^E$.

For a coefficient mask $m\in\mathbb F_2^{13}$ in the saved Golay basis, define the five coordinates of $\phi(m)$ by pairing with

\[
(\ell_0,\ell_1,\ell_2,\ell_3,\ell_4)
=(\mathtt{1fab},\mathtt{534},\mathtt{1256},\mathtt{1278},\mathtt{c9c}).
\tag{4}
\]

These are hexadecimal binary masks, with the first Golay basis coordinate in the least significant bit. Since $\ell_0$ has first bit one and the other four masks have first bit zero, $\phi(\mathbf1)=\mathbf1$. Form the graph code

\[
D=\{(\beta,\phi(\beta)):\beta\in D_0\}\subset\mathbb F_2^{64}.
\tag{5}
\]

Both summands are triply even, so $D$ is triply even and contains the all-one word. The sixteen added coordinate columns are the affine space $\ell_0+\langle\ell_1,\ldots,\ell_4\rangle$. They are distinct from one another and from the forty-eight original columns. Thus $C=D^\perp$ has no word of weight two.

The complete actual phase used here is the pullback of the direct-sum section:

\[
t_{(\beta,\phi\beta)}(u,\phi u)
=t^0_\beta(u)+t^E_{\phi\beta}(\phi u).
\tag{6}
\]

This is a singular fusion section for the graph code. To check it directly, the ordered-coordinate cocycle on concatenated words differs from the sum of its two block cocycles by a product of block weights. In every polarization or fusion term here, those weights are pair-intersection weights in a triply even code, hence are even. The cross term is zero. The half triple-intersection correction adds over the two blocks. Therefore the full Clifford polarization and fusion identities add, while integral weight follows by adding the two singularity identities. The complete realization theorem supplies the actual strongly rational holomorphic framed extension $U$.

As an independent finite realization check, the saved script compares (6) with the canonical length-$64$ Clifford section on all $8192$ supports. Their difference is the bilinear twist with row masks

\[
\begin{gathered}
\mathtt{0},\ \mathtt{1778},\ \mathtt{1278},\ \mathtt{1ed6},\ \mathtt{136e},\ \mathtt{1ad6},\ \mathtt{173e},\\
\mathtt{1b28},\ \mathtt{4d2},\ \mathtt{14fe},\ \mathtt{b4a},\ \mathtt{14a8},\ \mathtt{afe}.
\end{gathered}
\tag{7}
\]

The script checks symmetry and $B(\beta,\beta)=B(\beta,\mathbf1)$. Hence it also identifies (6) explicitly with a member of the already proved realized relative family.

## Weight-one count and character

The graph weight distribution is

\[
1+24y^{16}+912y^{24}+6318y^{32}+912y^{40}+24y^{48}+y^{64}.
\tag{8}
\]

The ordinary sector contributes no weight-one vector because $C$ has no weight-two word and the tensor of vacuum Ising modules has no weight-one vector. Every nonzero support of weight greater than sixteen has ground conformal weight greater than one. A weight-sixteen support has $\phi(\beta)=0$, restriction rank eight, and therefore multiplicity one. Its outside kernel has dimension five. By (6), its outside row is precisely the old Golay row $t^0_\beta$.

For each of the twenty-four such supports, the checker computes a kernel basis and tests whether this row vanishes on that entire kernel. Exactly one support passes: its old Golay coefficient mask is $\mathtt{aee}$. It contributes one outside-vacuum ground vector. All other weight-sixteen supports contribute none. Thus $\dim U_1=1$ exactly; no outside coset is discarded.

The form $\eta^{32}\operatorname{ch}U$ is a holomorphic modular form of weight sixteen with constant coefficient one. The basis $E_4^4,E_4\Delta$ of $M_{16}$ gives

\[
\eta^{32}\operatorname{ch}U=E_4^4+aE_4\Delta.
\]

Since $(E_4/\eta^8)^4$ has weight-one dimension $4\cdot248=992$, the actual dimension one gives $a=-991$. This proves (1). Tensoring with the actual $E_8$ lattice VOA then proves (2), and the established relation $j\equiv z^{-2}\pmod2$ proves (3).

## What the first derivative actually says

Write $U_\beta(z)=z^kQ_\beta(z)$ for one multiplicity-one sector and $L=48n-8k$. Substitute $z=x(1+x)$. The exact outside-coset formula is

\[
U_\beta(x(1+x))
=\sum_{v\in\mathcal C_\beta}
x^{k+|v|}(1+x)^{k+L-|v|}.
\tag{9}
\]

Integrality gives $|v|\equiv k\pmod2$, so both exponents in every summand are even. Thus $U_\beta$ is already a square before summing over supports. In particular the ordinary derivative $R_n'=0$ cannot impose any additional coupling constraint on the actual phases.

More explicitly, set

\[
H_\beta(x)=\sum_{v\in\mathcal C_\beta}
x^{(k+|v|)/2}(1+x)^{(k+L-|v|)/2}.
\tag{10}
\]

Complement closure of the actual outside coset makes $H_\beta(x)=H_\beta(1+x)$. Therefore $H_\beta(x)=S_\beta(x(1+x))$ for a unique polynomial $S_\beta$, and

\[
U_\beta=S_\beta^2,
\qquad
\sqrt{R_n}=\sum_{\mu_\beta=0}S_\beta.
\tag{11}
\]

The desired critical parity is exactly $[z^n]\sum S_\beta=0$. This removes a tautological Frobenius square but does not prove the remaining coefficient vanishes. The actual family (3) gives $\sum S_\beta=1+z$, so the stronger derivative identity $(\sum S_\beta)'=0$ is false.

The previously proved [odd triangle sector](../work/code-triangle-sector-counterexample.md) independently rules out imposing fourth-power membership on individual sectors: for every odd $n$, its genuine multiplicity-one sector has coefficient $[z^{2n}]U_\beta=1$, and $2n$ is not divisible by four. The full sum must retain cancellation among different supports.

## Verification and next action

Run

```console
uv run python research/lin-pei-divisibility/msg/framed_generating_polynomial_check_2026_10_06.py
```

The exact check verifies the graph code, distinct columns, full relative-twist certificate, every possible weight-one support, and the resulting character coefficient. The [independent review](framed-generating-polynomial-family-review-2026-10-06.md) passed the complete argument and reran the checker. It additionally enumerated every element of the outside kernel for all twenty-four candidate supports and recovered the unique contributing mask. No universal parity claim is made. A useful next target is a relation isolating the degree-$n$ coefficient of the square root in (11), rather than a uniform Frobenius restriction already contradicted by (3).
