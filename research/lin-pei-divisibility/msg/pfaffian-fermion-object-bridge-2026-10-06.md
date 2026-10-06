# Twisted Fock object and the localized CAR action

Author: `pfaffian_bridge`. Date: 2026-10-06. This supplements [Stringor coherence](clifford-stringor-coherence-2026-10-06.md) and [the Spin-center calculation](clifford-spin-center-2026-10-06.md). The operator argument below is a new derivation. An independent review checked the Fourier shifts, zero-mode grading, and CAR/Klein argument, and required the left/right twist convention to be made explicit as below. It does not identify the tensor product of the condensed code category with Connes fusion.

## Source boundary

[Carpi–Gaudio–Hillier, v2](https://arxiv.org/html/2304.14263), Examples 7.1–7.2, identifies the real free-fermion VOSA net with the Majorana self-dual CAR net and identifies the graded tensor products. Theorem 6.1 and Remark 7.3 cover unitary subalgebras. These statements identify the vacuum net, including the actual fermion fields. They do not state an equivalence of all twisted graded tensor categories.

[Gui, v3, 18 February 2026](https://arxiv.org/html/2505.03235), Theorem 6.11 and Corollary 6.16, compare actual VOA extensions, their module functors, and tensorators with the corresponding conformal-net extension and Connes fusion. Theorem 6.18 and Example 6.19 apply this to tensor products of unitary minimal Virasoro models and their VOA extensions. Hence the bosonic code VOA $V_C$ is covered. The extension theorem concerns commutative algebras and ordinary local extensions; it does not directly supply the parity-sensitive condensation to the full free-fermion VOSA.

[Marín-Salvador, v3, 4 August 2026](https://arxiv.org/html/2606.03623v3), Propositions 4.4–4.5 and Theorem 4.7, identify localized endomorphisms with twisted net representations, including the scalar intertwiner spaces and Connes tensorators. Theorem 4.8 treats the ordinary rational balance. Definition 2.1 requires ordinary locality. These results can be used for the even subnet; a graded application needs an argument. The companion [fixed-point theorem](https://arxiv.org/abs/2606.06402v2) includes the balanced equivariantization comparison, again for ordinary conformal nets.

The Douglas–Henriques draft does not close the gap: the [separate audit](recent-comparison-fermion-net-draft-2026-10-06.md) locates an unfilled proof dependency. The established KLW Stringor theorem remains independent of that draft.

## Fourier construction

Let $g=g_\beta$ be the diagonal orthogonal involution which is $-1$ on the support of $\beta$ and $+1$ elsewhere. Assume $|\beta|=2m$ is even. Use the complexification of the real one-particle space, with conjugation induced by the real structure. Write $H_{\rm NS}$ for antiperiodic functions and $H_\beta$ for functions satisfying

\[
f(t+2\pi)=-g f(t).
\]

The positive-frequency Lagrangian of $H_{\rm NS}$ has frequencies $r\in\mathbb Z+\tfrac12$, $r>0$. Pair the $2m$ coordinates in the support of $\beta$. In each real two-plane choose $J$ with $J^2=-1$, and choose conjugate complex eigenvectors $u,v$ with eigenvalues $+i,-i$. Set

\[
p_0(t)=\exp(tJ/2)
\]

on each paired plane, and the identity on the remaining coordinates. Then $p_0(t+2\pi)=g p_0(t)$, so multiplication by $p_0$ is a real orthogonal isomorphism $H_{\rm NS}\to H_\beta$. Its action on the paired Fourier modes is

\[
e^{irt}u\longmapsto e^{i(r+1/2)t}u,
\qquad
e^{irt}v\longmapsto e^{i(r-1/2)t}v.
\]

Consequently it maps the NS Lagrangian exactly to the Lagrangian in $H_\beta$ consisting of all positive-frequency modes together with the zero-mode span of the $m$ vectors $v$. This is a standard Ramond zero-mode polarization. The zero-mode exterior algebra has dimension $2^m$; it is the irreducible module of the complex Clifford algebra on the $2m$ zero modes, with the exterior grading. Exterior second quantization gives an even unitary

\[
\mathcal F(p_0):\mathfrak F_{\rm NS}\longrightarrow\mathfrak F_\beta.
\]

Here “even” uses the grading just specified on the target. Reversing that grading produces the other parity choice.

Now let $p$ be any smooth map with $p(t+2\pi)=g p(t)$. The ratio

\[
q=p_0^{-1}p
\]

is a smooth periodic $\operatorname{SO}(N)$ loop. Its multiplication operator lies in the restricted orthogonal group: its Fourier coefficients decay rapidly, so the off-diagonal matrix relative to positive and negative NS modes is Hilbert–Schmidt. Thus it has a Fock implementer $U_q$, unique up to scalar. This produces

\[
T_p=\mathcal F(p_0)U_q:
\mathfrak F_{\rm NS}\longrightarrow\mathfrak F_\beta,
\qquad
T_p c(f)T_p^{-1}=c(pf).
\]

The parity of $T_p$ is the parity of $U_q$. The winding-one two-plane loop shifts one charged fermion mode and has odd implementer. Deforming loops therefore shows that this parity is the image of $[q]\in\pi_1\operatorname{SO}(N)\cong\mathbb Z/2$. Equivalently, it records whether the lifts of $p$ and $p_0$, both starting at $1$, have the same Spin endpoint. This supplies the direct Fourier version of the parity calculation used in the Spin-center note.

## Interval identification

Let $I$ be the upper semicircle and let $\gamma:I\to\operatorname{Spin}(N)$ be a smooth path, constant near its endpoints, from $1$ to a lift $s$ of $g$. On $I$ set $p=\bar\gamma$; on the lower semicircle set $p=g$. Extend quasi-periodically. This is a smooth map between the NS and $\beta$-twisted bundles. For a CAR test function $f$ supported in $I$, the preceding implementer relation gives

\[
T_p^{-1}c_\beta(f)T_p
=c_{\rm NS}(\bar\gamma^{-1} f).
\]

Thus the left action pulls back to $\alpha^{-1}$, where $\alpha=R_0(\gamma)$. The lift of $p$ ends at $s$, so evenness relative to the fixed zero-mode grading means $s=\widetilde p_0(2\pi)$. Had we instead used $p=\bar\gamma^{-1}$, both the automorphism and the Spin endpoint would be inverted. The canonical endpoint squares to $(-1)^m$; it squares to $1$ in the present triply even code, but this should not be used to conceal the convention.

Frame the complementary interval by $g$. Its CAR generators have the form $c_\beta(gf)$, and the same relation gives

\[
T_p^{-1}c_\beta(gf)T_p=c_{\rm NS}(f)
\]

for $f$ supported in that complement. Give this complementary CAR action the usual orientation reversal and Klein twist which turn it into the right action of the interval factor. If $T_p$ is even, it transports the grading, hence transports the Klein twist as well. It therefore identifies the framed twisted Fock bimodule with ${}_{\alpha^{-1}}L^2(A)$. The canonical standard-form implementer $I(\alpha)$ gives the bimodule isomorphism

\[
{}_{\alpha^{-1}}L^2(A)\xrightarrow{\ I(\alpha)\ }L^2(A)_\alpha.
\]

Indeed $I(\alpha)(\alpha^{-1}(a)\xi b)=aI(\alpha)(\xi)\alpha(b)$. The target is the right-twisted standard bimodule convention used for the Stringor functor. Consequently the resulting object is exactly the object associated to $R_0(\gamma)$, after this explicit conversion.

If $T_p$ is odd, it sends $\Gamma_{\rm NS}$ to $-\Gamma_\beta$. For the convention

\[
Z=(1-i\Gamma)/(1-i)
\]

replacing $\Gamma$ by $-\Gamma$ gives $Z'=i\Gamma Z$. Thus the transported right action is additionally twisted by CAR grading. Equivalently, reverse the target Fock grading to make $T_p$ even. This is precisely the datum that is lost by retaining only the orthogonal holonomy. It agrees with the independently checked relation $a(-1)=[\gamma_{\rm CAR}]$ in the parent's note.

The interval bimodule is invertible because it has now been identified with a standard bimodule twisted by an automorphism. Its invertibility does not follow merely from irreducibility of the global twisted Clifford representation.

## What this proves and what remains

With the explicit complement framing and parity convention, this identifies the object furnished by a Stringor path with an actual $\beta$-twisted CAR Fock space. Its finite-energy CAR modes are the free-fermion twisted modes used in the VOA description. It also identifies where the Spin choice enters; choosing a different zero-mode polarization without its grading is insufficient.

This argument does not choose scalar fusion maps between different $\beta$-objects. Scalar conventions also need care: the specific right-twisted bimodule functor in [the Stringor bundle paper, §1.2](https://arxiv.org/html/2206.09797v3) uses an adjoint on a unitary intertwiner, so it sends a central phase $z$ to $\bar z$. This gives the inverse extension class in that convention. It does not affect obstruction vanishing; the convention must nevertheless be stated rather than inferred from the weight-one map into the automorphism crossed module. It does not show that a singular section in $\operatorname{Rep}(V_C)$, after fermionic condensation, has the above framed bimodules as its objects and the Connes tensor product as its multiplication. That is the remaining categorical comparison. Once a full monoidal embedding of that actual condensed category into the interval bimodule category is established, the object's identification here and the factor's one-dimensional intertwiner torsors would remove an additional independent scalar ambiguity: the full subcategories would be compared inside the same bimodule category.

The gauge implementer $T_p$ need not preserve the free conformal Hamiltonian or its vacuum. Thus the Hilbert-bimodule identification is not already a comparison of conformal spin, vacuum normalization, or energy-graded character.

No sigma-orientation or HKR Euler-character assertion follows from this object calculation.
