# Independent review of the framed family

**PASS.** The actual family and its complete stated character in [the generating-polynomial reply](framed-generating-polynomial-2026-10-06.md) are correct. The claimed stronger Frobenius identities are therefore false on actual strongly rational holomorphic framed VOAs. This review uses the previously passed full Clifford module and realization theorem; it independently checks the new graph construction, phase restriction, complete weight-one count, and scalar modular calculation.

## Realization

The graph of the displayed linear map has length 64, dimension 13, and contains the all-one word, since the first bit of the five linear forms is \((1,0,0,0,0)\). Both component codes are triply even. The first block makes the graph map injective. The script confirms all 64 coordinate columns are distinct and the complete graph weight distribution is exactly

\[
1+24y^{16}+912y^{24}+6318y^{32}+912y^{40}+24y^{48}+y^{64}.
\]

Pulling back the sum of the two complete sections is legitimate in the actual Clifford fusion space of the graph code. Explicitly, for concatenated words,

\[
E(a_0\oplus a_1,b_0\oplus b_1)
=E(a_0,b_0)+E(a_1,b_1)+|a_1||b_0|\pmod2.
\]

In each needed polarization or fusion use, \(a_i\) and \(b_i\) are pairwise intersections of codewords of a triply even code, so their weights are divisible by four. Hence the cross term is zero. The half triple-intersection term adds as an integer over the two disjoint blocks. The full row-polarization and fusion laws consequently pull back. The singularity identity also adds because the map carries the all-one word to the all-one word. Thus the pulled-back section is a maximal singular graph in the actual module-label quadratic space, so the reviewed realization theorem applies.

The finite relative-twist certificate provides an additional check. The saved script compares every one of the 8192 support rows against the canonical length-64 section on a code basis, verifies linear dependence on the support coordinate, verifies symmetry and the diagonal condition, and obtains precisely the thirteen displayed row masks. Since the two rows have the same polarization, equality on the basis checks their full difference. This is a global realized twist, not a selection of independent sector signs.

## Weight one

There are no weight-two words in \(C=D^\perp\), because the 64 columns are distinct. The vacuum Ising tensor has no weight-one state, so the entire ordinary sector contributes zero.

The only possible nonordinary contribution comes from supports of weight 16. Each such support has zero tail, and its old support already has weight 16. Restricting the graph basis to its support is identical to restricting the old Golay basis. The rank is eight, so the multiplicity is exactly \(2^{8-8}=1\). The outside row of the pulled-back phase is the old Golay row, because its second support is zero.

In addition to running the saved checker, this reviewer independently enumerated all 32 elements of the outside kernel for each of the 24 supports, instead of testing only a kernel basis. Exactly one row vanishes identically, at coefficient mask \(\mathtt{aee}\); the corresponding first-block support is \(\mathtt{c0c03030fc3}\). Every other row has 16 zeros and 16 ones. The support \(\mathtt{aee}\) has zero image under the displayed map. Thus precisely one weight-one ground vector occurs. Supports of larger weight have ground conformal weight greater than one and cannot contribute. Therefore

\[
\dim U_1=1
\]

is the full dimension, including all sectors and all oscillator contributions.

## Character

Multiplication by \(\eta^{32}\) cancels the scalar character multiplier and the vacuum pole. The resulting form lies in \(M_{16}(\operatorname{SL}_2(\mathbb Z))\), has constant coefficient one, and hence has the form

\[
\eta^{32}\operatorname{ch}U=E_4^4+aE_4\Delta.
\]

Write \(f=E_4/\eta^8\), so \(f^3=j\) and \(f=q^{-1/3}(1+248q+\cdots)\). Dividing the preceding identity gives \(\operatorname{ch}U=f^4+af=f(j+a)\). Its weight-one coefficient is \(992+a\), so \(a=-991\) as stated.

For every \(n\ge2\), tensoring with \(3n-4\) copies of the actual framed \(E_8\) lattice VOA preserves all required hypotheses and gives central charge \(24n\). Its character is exactly

\[
f^{3n-3}(j-991)=j^{n-1}(j-991).
\]

Modulo two, the established relation \(j=z^{-2}\) therefore gives \(R_n=1+z^2\), including every odd \(n\ge3\). This fails fourth-power membership, and its square root has ordinary derivative one. The second Hasse derivative of \(R_n\) is also one. The critical constant remains zero because \(n-1\ge1\); the charge-48 critical dimension \(210000\) and its divisibility by 24 are consistent.

## Square-root statement

The additional reduction in the reply is also valid. Integral grading makes both exponents in each summand of equation (9) even. Its displayed \(H_\beta\) is therefore a polynomial square root after the substitution \(z=x(1+x)\). Complement closure makes \(H_\beta\) invariant under \(x\mapsto1+x\); the invariant polynomial ring is \(\mathbb F_2[x^2+x]\). This gives a unique \(S_\beta\), and injectivity of the substitution proves \(U_\beta=S_\beta^2\). Consequently the critical parity remains precisely the degree-\(n\) coefficient of the sum of these square roots. The family above disproves the stronger assertion that this sum has zero derivative; it does not disprove the required individual coefficient cancellation.

## Verification

The complete saved checker passed:

```sh
uv run python research/lin-pei-divisibility/msg/framed_generating_polynomial_check_2026_10_06.py
```

The independent full-kernel enumeration separately reproduced all 24 candidate supports, each restriction rank eight, all 32 kernel elements per support, the unique outside-vacuum sector, and the absence of ordinary weight-one states. No correction to the construction or claimed scope is required.
