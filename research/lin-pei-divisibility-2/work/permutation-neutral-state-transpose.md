# Permutation neutral state transpose

Research date: 2026-10-27, batch 44. The [entry](../ENTRY.md) and latest next step were read in full. Every opposite-top charged product has an actual state formula in the canonical seed tensor dual. Its numerator is a finite Barron–Dong–Mason root-action matrix coefficient. Contracting the original top coevaluation turns that numerator into an ordinary trace and removes the top Gram inverse from the contraction. The output tensor dual remains, with an exact coefficientwise Smith valuation test.

The same formula applies before the integral occupied-slot reduction. It gives a finite, explicit numerator for the full singular correction caused by reversing a twisted circle's orientation. All its OPE outputs are retained. No full magnetic neutral lattice, uniform conductor, or endpoint-only replacement is assumed.

## Canonical action and original normalization

Let \(S\subset V_K\) be the supplied fully coordinate-stable seed order over a characteristic-zero DVR \(R\), with finite free graded pieces and integral invariant form \(B_V\). Let \(m>\max(2n,3)\) be the auxiliary prime, a unit in \(R\), and include the allowed unramified extension containing \(\zeta_m\). Put

\[
T=S^{\otimes m},\qquad
U_R=T^{\langle g\rangle},\qquad
h=nm,\qquad
L=S_n,\qquad H=L_K.
\tag{1}
\]

The actual magnetic extension has neutral algebra \(U_K\) and opposite charged tops \(P^+_h,P^-_h\). Its normalized neutral form is the restriction of \(B_V^{\otimes m}\). Identify \(P^+_h\) with the canonical twisted seed top \(H=V_n\), and identify \(P^-_h\) with \(H^\vee\) by the actual invariant pairing. The positive embedding's scalar and its inverse on the negative side cancel in the original coevaluation. Thus this convention preserves that coevaluation; it introduces no new charged product or normalization.

For a homogeneous tensor \(b=b_0\otimes\cdots\otimes b_{m-1}\in T_a\), let

\[
\boxed{
\Phi_{m,a}(b)
=P_n\operatorname{Rat}_{x_j=\zeta_m^j}
\left[
\prod_{j=0}^{m-1}
Y\bigl(\zeta_m^{jL_0}D_mb_j,x_j\bigr)
\right]P_n.
}
\tag{2}
\]

Here \(D_m=\Delta_m(1)\) is the complete actual coordinate operator, and \(\operatorname{Rat}\) is the finite pole-cleared root evaluation from the [root-action calculation](permutation-return-root-operator.md#finite-ordinary-mode-formula). The product has its stated order. No projection is inserted between its fields.

For fixed \(a\), that formula uses seed weights at most

\[
n+m(n+a),
\tag{3}
\]

with only unit root differences and the supplied coordinate operations in its denominators. Hence

\[
\Phi_{m,a}:T_a\longrightarrow\operatorname{End}_R(L)
\tag{4}
\]

is an actual integral linear map. It retains every homogeneous component of the transformed labels and every intermediate seed grade in the finite formula.

On \(b\in(U_R)_a\), it is \(o_{\rm tw}(b)|_H\). Moreover,

\[
\Phi_{m,a}(gb)=\Phi_{m,a}(b).
\tag{5}
\]

Indeed, a nonfixed \(g\)-eigenlabel has fractional twisted mode indices, whereas a mode from seed grade \(n\) back to grade \(n\) has index \(a-1\). Equivalently, rotating all cover points conjugates the root action by \(\zeta_m^{L_0}\), which is scalar on both exterior copies of \(V_n\). Thus the balanced root action already includes the invariant selector.

## Whole bilinear state formula

For \(u\in H\), \(v\in H^\vee\), define

\[
C_a(u,v)=u_{2h-a-1}v\in U_a,
\qquad
\mathcal B_m(u,v;t)=t^{2h}Y(u,t)v
=\sum_{a\ge0}t^aC_a(u,v).
\tag{6}
\]

All charged top states are primary. For every homogeneous \(b\in U_a\), primary adjointness gives

\[
B_U(b,C_a(u,v))
=(-1)^h\langle v,u_{a-1}b\rangle.
\tag{7}
\]

Skew symmetry writes \(Y(u,z)b=e^{zT_{\rm tw}}Y_{\rm tw}(b,-z)u\). In the coefficient \(u_{a-1}b\), every positive divided translation would begin below charged weight \(h\), so those terms vanish by the actual charged gap. Consequently

\[
u_{a-1}b=(-1)^a o_{\rm tw}(b)u,
\qquad
\boxed{
B_U(b,C_a(u,v))
=(-1)^{h+a}\langle v,\Phi_{m,a}(b)u\rangle.
}
\tag{8}
\]

The neutral test state \(b\) need not be primary. In this orientation no \(L_1b\) terms are omitted or needed.

Choose any homogeneous seed bases \(e_{d,\alpha}\) and their actual \(B_V\)-dual bases \(e_d^\alpha\). For a tensor tuple of total weight \(a\), write \(e_{\boldsymbol\alpha}\) and \(e^{\boldsymbol\alpha}\) for their tensor products. The actual state reconstruction is

\[
\boxed{
C_a(u,v)
=(-1)^{h+a}
\sum_{|\boldsymbol\alpha|=a}
\langle v,\Phi_{m,a}(e_{\boldsymbol\alpha})u\rangle
e^{\boldsymbol\alpha}.
}
\tag{9}
\]

This is finite at each \(a\). Equation (5) makes its right side invariant under cyclic rotation, so it already lies in \(U_K\). Its pairings with all invariant test states are (8), which proves (9) by nondegeneracy. In particular, no additional averaging factor is present.

Equivalently, the entire neutral series is

\[
\boxed{
\mathcal B_m(u,v;t)
=(-1)^h\sum_{\boldsymbol\alpha}
(-t)^{|\boldsymbol\alpha|}
\langle v,\Phi_{m,|\boldsymbol\alpha|}
(e_{\boldsymbol\alpha})u\rangle
e^{\boldsymbol\alpha}.
}
\tag{10}
\]

The dual tensor states in (9)–(10) are literal seed invariant-form duals. They have not been declared integral. For \(u\in L\), \(v\in L^\vee\), the integral numerator (4) proves exactly

\[
C_a(u,v)\in(U_R^\#)_a
=\bigl((S^\#)^{\otimes m}\bigr)^{\langle g\rangle}_a.
\tag{11}
\]

This supplies a state-level formula for the dual-valued conclusion of the [canonical top construction](permutation-top-lattice.md#nonperfect-seed).

## Original coevaluation and exact Smith cost

Let \(u_i,v^i\) be the original invariant-pairing dual charged top bases. Define the normalized original Casimir coefficients

\[
P_a=(-1)^h\sum_i C_a(u_i,v^i),
\qquad
P(t)=\sum_{a\ge0}t^aP_a.
\tag{12}
\]

Contract the complete original coevaluation first. Since \(\sum_i\langle v^i,A u_i\rangle=\operatorname{Tr}_H A\), equations (9)–(10) become

\[
\boxed{
P_a=(-1)^a
\sum_{|\boldsymbol\alpha|=a}
\operatorname{Tr}_H\Phi_{m,a}(e_{\boldsymbol\alpha})
\,e^{\boldsymbol\alpha},
\qquad P_0=(\dim H)\mathbf1.
}
\tag{13}
\]

Thus the top Gram inverse has cancelled inside the trace. The remaining inverse pairing is exactly the displayed output seed tensor dual. This cancellation concerns the contracted state; it does not assert that every original negative charged basis vector is integral in an independently chosen magnetic lattice.

There is a precise canonical coefficient test. In each seed weight, choose the paired Smith data

\[
S=\bigoplus_\alpha R y_\alpha,\qquad
S^\#=\bigoplus_\alpha R x_\alpha,\qquad
x_\alpha=\pi^{-d_\alpha}y_\alpha,\qquad
B_V(e_\alpha,x_\beta)=\delta_{\alpha\beta}.
\tag{14}
\]

Then \(e_\alpha\) is another integral basis of \(S\). This diagonalizes the lattice inclusion, not the bilinear form in one basis.

For a cyclic necklace \(O\) of tensor indices, set

\[
u_O=\sum_{\boldsymbol\alpha\in O}y_{\boldsymbol\alpha},
\qquad
D_O=\sum_jd_{\alpha_j},
\qquad
\Phi_O=\Phi_{m,a}(e_{\boldsymbol\alpha}),
\qquad
\tau_O=\operatorname{Tr}_H\Phi_O,
\tag{15}
\]

where \(a=\sum_j\operatorname{wt}(y_{\alpha_j})\). Equation (5) makes \(\Phi_O\) independent of the representative. The simultaneous lattice bases are the actual [necklace Smith bases](charged-necklace-conductor.md#exact-necklace-discriminant). Equations (9) and (13) now read

\[
\boxed{
\begin{aligned}
C_a(u,v)
&=(-1)^{h+a}\sum_{a_O=a}
\pi^{-D_O}\langle v,\Phi_Ou\rangle u_O,\\
P_a
&=(-1)^a\sum_{a_O=a}
\pi^{-D_O}\tau_Ou_O.
\end{aligned}
}
\tag{16}
\]

Every numerator in (16) is integral for canonical integral inputs. No orbit length is divided.

For a scalar or integral matrix \(F\), let \(\nu(F)\) be its valuation or the minimum valuation of its entries, with \(\nu(0)=+\infty\). Empty maxima below are zero. Since the \(u_O\) form an integral basis, the exact conductors are

\[
\boxed{
\begin{aligned}
d^{\rm bil}_{m,a}
&=\max_{a_O=a}\bigl(D_O-\nu(\Phi_O)\bigr)_+,\\
d^{\rm coev}_{m,a}
&=\max_{a_O=a}\bigl(D_O-\nu(\tau_O)\bigr)_+.
\end{aligned}
}
\tag{17}
\]

The first is the least exponent clearing every bilinear output for \(u\in L,v\in L^\vee\); the second clears the single original contracted state \(P_a\). These are exact selected numerator conditions. Ambient Smith growth alone supplies neither a lower bound for them nor a cancellation of their displayed numerators.

## Reverse orientation without a new pairing

Actual skew symmetry gives the complete reverse state family

\[
t^{2h}Y(v,t)u=e^{tT_U}\mathcal B_m(u,v;-t).
\tag{18}
\]

Its coefficient of \(t^a\) is \(\sum_{j=0}^{a}(-1)^{a-j}T_U^{(j)}C_{a-j}(u,v)\). The transformation is its own inverse after replacing \(t\) by \(-t\). Since the Hasse translations preserve \(U_R\), the least common conductor for coefficients through any fixed weight is the same in both orientations.

The physical reflection \(r_0\) preserves the original coevaluation and exchanges its two charged factors. Hence

\[
r_0P(t)=e^{tT_U}P(-t).
\tag{19}
\]

This is an actual state identity. If the enlarged Hasse presentation is used, it has the explicit consequence \([r_0P(t)]=[P(-t/(1+t))]\). Neither (18) nor (19) removes the output tensor dual in (16).

For a grade-preserving mark \(J\in\operatorname{End}_K(H)\), the unscaled marked v-first state has the different pairing convention

\[
\boxed{
\begin{aligned}
B_U\!\left(b,\sum_i(v^i)_{2h-a-1}J u_i\right)
&=(-1)^h\operatorname{Tr}_H
\left(J\,\rho_m(e^{L_1}b)\right),\\
\rho_m(e^{L_1}b)
&=\sum_{k=0}^{a}
\Phi_{m,a-k}\bigl((L_1^U)^{(k)}b\bigr).
\end{aligned}
}
\tag{19a}
\]

Indeed, the adjoint of the zero mode of \(b\in U_a\) is \((-1)^a o(e^{L_1}b)\), and that sign cancels the skew-symmetry sign. Formula (19a) retains every nonprimary descendant. It is the unscaled marked state; multiplication by the normalization \((-1)^h\) used in (12) removes the displayed sign. Integrality or a conductor for the mark \(J\) is retained as its own actual data.

## Explicit reoriented-circle correction

We now apply the transpose before any endpoint reduction. Use the actual orientation formula of the [reflected circle source](charged-reflection-circle-source.md). For homogeneous tensor eigenlabels \(a\in T_A^r\), \(b\in T_B^{-r}\), \(1\le r<m\), put

\[
\begin{aligned}
\mathsf B^g_{r,q}(a,b)
&=\operatorname{Res}_z
\frac{(1+z)^{A-1+r/m}}{z^{q+1}}Y(a,z)b,\\
r'&=m-r,\qquad
a'=r_0a,\qquad b'=r_0b,\qquad
\delta_r=\frac{2r}{m}-1.
\end{aligned}
\tag{20}
\]

Splitting \((1+z)^{\delta_r}\) at degree \(q\) gives the exact full-state relation

\[
\boxed{
\begin{aligned}
r_0\mathsf B^g_{r,q}(a,b)
={}&\sum_{k=0}^{q}\binom{\delta_r}{k}
\mathsf B^g_{r',q-k}(a',b')
+\mathcal E_{r,q}(a,b),\\
\mathcal E_{r,q}(a,b)
={}&\sum_{\substack{k\ge q+1\\j\ge0}}
\binom{\delta_r}{k}
\binom{A-r/m}{j}\,
a'_{j+k-q-1}b'.
\end{aligned}
}
\tag{21}
\]

Every correction mode is nonnegative. For fixed labels the sum is finite, by truncation of \(a'_s b'\). All scalar coefficients belong to \(\mathbb Z[1/m]\), so canonical integral tensor labels give

\[
\mathcal E_{r,q}(a,b)\in T^{\langle g\rangle}.
\tag{22}
\]

No pairing is inserted in (21). Its output weight is at most \(A+B-1\), and every vacuum or nonprimary output meeting that bound remains. At the dyadic prime, \(\delta_r=(2r-m)/m\) is a unit, so the leading \(q=0\) term supplies no automatic extra factor of two.

Fix the finite choices in the [occupied-slot reduction](permutation-tensor-normal-form.md#finite-normal-form-and-formal-family), and apply them to each integral necklace basis state of weight \(a\):

\[
u_O=\mathsf S(c_O)+\Xi_O,\qquad
\Xi_O=\sum_\nu \xi_{O\nu}
\mathsf B^g_{r_\nu,q_\nu}(a_\nu,b_\nu).
\tag{23}
\]

All labels and coefficients in this expression are integral. The basic occupied-slot algorithm uses \(q_\nu=0\), has at most \(m-1\) stages along a branch, and never increases total state weight. Additional supplied generalized-circle words can be treated with the same formula (21).

Let \(\widetilde\Xi_O\) denote the circle part obtained from the first line of (21), and define the complete singular correction

\[
\mathcal E_O
=\sum_\nu\xi_{O\nu}\mathcal E_{r_\nu,q_\nu}(a_\nu,b_\nu)
=\sum_P R_{PO}u_P.
\tag{24}
\]

The matrix \(R_{PO}\) is integral and explicit: its entries are the finite sums of the binomial coefficients in (21), the coefficients \(\xi_{O\nu}\), and the actual tensor-mode structure constants of \((r_0a_\nu)_{j+k-q_\nu-1}(r_0b_\nu)\). For the basic occupied-slot source, every output necklace \(P\) has weight strictly below \(a\).

Because \(r_0\mathsf S(c_O)=\mathsf S(c_O)\), the actual reflected source is

\[
(1-r_0)u_O=\Xi_O-\widetilde\Xi_O-\mathcal E_O.
\tag{25}
\]

Insert the already contracted coefficients (16), preserving their original normalization. The complete singular correction attached to \(P_a\) is therefore

\[
\boxed{
\mathcal E(P_a)
=(-1)^a\sum_{a_O=a}\pi^{-D_O}\tau_O\mathcal E_O
=(-1)^a\sum_P
\left(\sum_{a_O=a}\pi^{-D_O}R_{PO}\tau_O\right)u_P.
}
\tag{26}
\]

This is a concrete state numerator for the reoriented remainder, not only its action on the selected seed grade. All positive OPE modes in (21) remain in the state numerator; none is replaced by a selected zero-mode trace or endpoint comparison.

To retain cancellations among the complete source terms, put \(D_*=\max_{a_O=a}D_O\) and form the integral numerators

\[
\boxed{
N_P=\sum_{a_O=a}
\pi^{D_*-D_O}R_{PO}
\operatorname{Tr}_H\Phi_O.
}
\tag{27}
\]

Then \(\mathcal E(P_a)=(-1)^a\pi^{-D_*}\sum_PN_Pu_P\), so its exact conductor in the canonical tensor order is

\[
\boxed{
d^{\rm orient}_{m,a}
=\max_P\bigl(D_*-\nu(N_P)\bigr)_+.
}
\tag{28}
\]

The output coefficients must be added before their valuations are taken. A termwise ambient bound can lose cancellation in (27). Conversely, if an actual \(N_P\) has insufficient valuation, its primitive basis coefficient makes the stated cost unavoidable for this state in the prescribed canonical order.

## Finite actual return label

The same reconstruction applies directly to the complete two-mode source supplied in the [reflected circle calculation](charged-reflection-circle-source.md#state-source-for-every-original-mode-block). Let \(A,i\in\mathbb Z_{\ge0}\) be the selected truncation level and original charged level, respectively, and put \(d=A-h-i\). Then \(d>0\) implies \(d<A\), and the original modes have indices \(p=h-d-1\) and \(q=h+d-1\). Use the actual kernel \(\phi_{A,s}\) of the [relative state witness](circle-relative-state-witness.md#actual-state-family), and define the finite integer coefficients

\[
\begin{aligned}
\kappa_{A,s;j}
&=[z^{2h-j-1}](1+z)^h\phi_{A,s}(z),
&&1\le s\le A,\\
\chi_{A;j}
&=[z^{2h-j-1}]
\sum_{\ell=0}^{A}(-1)^\ell\binom{A+\ell}{\ell}
\frac{(1+z)^{h+A}}{z^{A+\ell+1}}.
\end{aligned}
\tag{29}
\]

Write \(C_j^+=u_{2h-j-1}v\) and \(C_j^-=v_{2h-j-1}u\). The literal complete state is

\[
\boxed{
\mathcal L_{A,d}(v,u)=
\begin{cases}
\displaystyle\sum_{j\ge0}\kappa_{A,d;j}C_j^-,
&d>0,\\[2mm]
\displaystyle\sum_{j\ge0}\chi_{A;j}C_j^-,
&d=0,\\[2mm]
\displaystyle
\mathbf1_{s\le A}\sum_{j\ge0}\kappa_{A,s;j}C_j^+
+\sum_{\ell=0}^{2h-1}
\binom{h+s-1}{\ell}C_{2h-\ell-1}^-,
&d=-s<0.
\end{cases}
}
\tag{30}
\]

The first line is \(D_{A,d}(v,u)\), the second is \(v*_A u\), and the last line includes both the reverse-path state and the entire singular commutator. Its zero mode on every magnetic grade through \(A\) is \(v_pu_q\): for \(d<0\), commute the two modes, retain the full commutator, and use the actual lower-grade path only when \(s\le A\). Formula (30), rather than that operator statement alone, specifies the state being reconstructed.

Both kernels in (29) have lowest Laurent exponent \(-2A-1\), so only \(C_j^\pm\) with \(j\le2h+2A\) can occur. The singular commutator has \(j\le2h-1\). In the original range \(A\le4h\), the complete reconstruction therefore uses neutral weights at most \(10h\) and, by (3), seed operations through weight \(n+m(n+10h)\). This is a finite bound for the actual source, with all its state outputs.

Every sum in (29)–(30) is finite. Apply (9) to \(C_j^+\) and the full Hasse identity (18) to \(C_j^-\). After contracting the original top coevaluation, define

\[
\mathcal L^{\rm coev}_{A,d}
=(-1)^h\sum_i\mathcal L_{A,d}(v^i,u_i),
\qquad
P_j^-=\sum_{k=0}^{j}(-1)^{j-k}T_U^{(k)}P_{j-k}.
\tag{31}
\]

Then (30) is the same explicit formula with \(C_j^+\) replaced by \(P_j\) and \(C_j^-\) by \(P_j^-\). This gives the actual canonical seed tensor state for the whole two-mode return, including its commutator and every nonprimary component. Its anti-neutral source is obtained by applying \(r_0-1\) to these literal outputs.

For its orientation correction, apply (21)–(24) to the resulting finite canonical basis states. Let \(R_{P,jO}\) be the integral matrix obtained by composing the explicit kernel coefficients, Hasse translations, occupied-slot words, and singular OPE returns. With \(D_*\) the maximum \(D_O\) over the finite input list, the complete numerator is

\[
\boxed{
N^{\rm ret}_P
=\sum_{j,O}
(-1)^j\pi^{D_*-D_O}
R_{P,jO}\operatorname{Tr}_H\Phi_{m,j}(e_O).
}
\tag{32}
\]

The correction state has coefficients \(\pi^{-D_*}N^{\rm ret}_P\) in the integral output basis. Thus (28) applies with this entire numerator. No part of the singular commutator or the orientation correction is replaced by its action on the \(2n\) endpoint labels.

## Scope of the state comparison

Equations (9)–(17) supply the actual whole bilinear neutral series and its original-coevaluation contraction. Equations (21)–(28) then compute the complete orientation correction using only integral tensor state operations. This adds no Gram inverse after the original transpose and retains its precise output-dual valuations.

The four-top source \(F_h-X_h\), with two original coevaluations, requires its own full contracted numerator, including its additional intermediate seed duals. Once that numerator is supplied, the finite integral correction matrix in (24) acts on its complete coefficients in the same way. The single-coevaluation trace in (13) is not substituted for that different contraction.

The remaining source-normalization condition is the actual numerator divisibility: a desired clearing exponent \(d\) requires \(\nu(N_P)\ge D_*-d\) in (27), and the same inequality for the complete \(N_P^{\rm ret}\) in (32), at every retained output. In particular, canonical integrality requires \(d=0\). These conditions, and a uniform desired bound on \(d\), have not been proved. The construction also does not identify an arbitrary magnetic circle with a physical tensor circle or replace the full reflected source by the finite endpoint-label condition. The new result is the explicit state transpose, cancellation of the original top Gram in its contracted numerator, and the finite canonical numerator for the entire reorientation correction.

Author verification checks the primary adjoint sign, charged-gap use in skew symmetry, balanced root invariance, original coevaluation trace, paired Smith reconstruction, the integral reverse transformation, and the full singular-tail composition. No unchanged kernel or endpoint certificate was rerun.
