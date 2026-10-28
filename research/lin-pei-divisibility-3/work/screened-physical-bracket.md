# The screened bracket on the original physical space

The post-screened critical bracket has an actual Jacobi obstruction in the original BRST cohomology. For every even \(n\ge4\), if the eligible VOA has nonabelian \(V_1\), the bracket obtained by applying the constructed charge-\(-Q\) screening after the ordinary BRST bracket fails Jacobi on \(H^1_{\mathrm{rel}}(Q)\simeq V_n\). Its Jacobiator is nonzero in cohomology, so no higher homotopy with the original BRST differential and this unchanged binary operation can repair it.

This is a theorem about the proposed screening mechanism, not a counterexample to Lin–Pei. The proof uses the actual low-energy physical space, a nonzero two-screening return, and the unavoidable current descendants. When \(V_1\) is abelian, the same critical bracket is two-step nilpotent; when \(V_1=0\), it is zero. The full odd map is now an explicit finite Virasoro operator; under its specified null-gauge identifications, the critical-primary scalar \(2n/45\) does not extend to every descendant.

No unitary structure or family scan is used. The new derivations await independent review.

## Original complex

Keep the original differential \(d\) and relative condition \(b_0=0\). Set
\[
U=\mathbb Ze\oplus\mathbb Zf,\quad(e,f)=1,\qquad
Q=e+(n-1)f,\quad Q^2=2(n-1),
\]
and use the shifted ground weight
\[
h_Q(\alpha)=\frac{\alpha^2}{2}-(Q,\alpha).
\]
The algebraic quartet contraction identifies
\[
H:=H^1_{\mathrm{rel}}(Q)\simeq V_n.
\tag{1}
\]
It preserves the action of current zero modes, since those commute with the Virasoro operators and the longitudinal contraction. Let \(B\) be the nondegenerate physical bilinear form on \(H\). The background-charge pairing pairs momentum \(\alpha\) with \(2Q-\alpha\), so \(H\) is self-paired.

The actual even and odd operators \(S\) are those of [the screening note](brst-screening-repair.md). They have momentum \(-Q\), commute with \(d,b_0\), and commute with every \(a_0\), \(a\in V_1\). In the odd case, the last assertion holds because its matter fields are Virasoro descendants of the vacuum.

The relative bracket is the restriction of the [Lian–Zuckerman physical bracket](https://arxiv.org/html/hep-th/9211072v1). For \(x,y\in H\), their ordinary bracket has momentum \(2Q\), and
\[
[x,y]_S:=S[x,y]
\tag{2}
\]
returns to \(H\). Only this operation and the original complex are considered below; no \(d+tSb_0\) replacement is made.

## Low physical channel

Put \(\mathfrak a=V_1\), with its nondegenerate invariant form \(\kappa\). Strong rationality makes \(\mathfrak a\) reductive; see [Dong–Mason, *Rational Vertex Operator Algebras and the Effective Central Charge*](https://arxiv.org/abs/math/0201318).

At momentum \(2Q\), the matter ground weight is zero. The matter weight-one space is
\[
\mathfrak a\otimes e^{2Q}
\;\oplus\;
\{u_{-1}e^{2Q}:u\in U_{\mathbb C}\}.
\]
Every such vector is primary: on the auxiliary part,
\[
L_1^Q u_{-1}e^{2Q}
=((u,2Q)-2(u,Q))e^{2Q}=0.
\]
The one derivative relation is
\[
L_{-1}e^{2Q}=2Q_{-1}e^{2Q}.
\]
Thus
\[
\boxed{
H^1_{\mathrm{rel}}(2Q)
\simeq
\mathfrak a\oplus(U_{\mathbb C}/\mathbb C Q).
}
\tag{3}
\]
This can also be read directly from the small relative ghost complex: ghost degree one is \(c_1\) times matter weight one, ghost degree zero supplies \(e^{2Q}\), and its BRST image is the displayed derivative. No negative matter level occurs in this sector.

At momentum zero the auxiliary physical current is instead \(Q^\perp\), giving
\[
H^1_{\mathrm{rel}}(0)\simeq\mathfrak a\oplus Q^\perp.
\tag{4}
\]
Here the \(L_1\) constraint is \((Q,u)=0\), and the derivative of the vacuum is zero. Equations (3) and (4) are paired nondegenerately.

A current \(u\in Q^\perp\) acts on every vector of momentum \(Q\) by the scalar \((u,Q)=0\). Invariance of the physical pairing therefore shows that the auxiliary component of \([x,y]\) in (3) is zero for all \(x,y\in H\).

Choose the compatible nonzero cocycle normalizations of the current components and define
\[
\kappa(\mu(x,y),a)=B(a_0x,y),\qquad
\mu:\Lambda^2H\longrightarrow\mathfrak a.
\tag{5}
\]
The original critical bracket is precisely this current moment map. Define its screened current inclusion
\[
E:\mathfrak a\longrightarrow H,\qquad
E(a)=S[c_1a\otimes e^{2Q}].
\]
Then the entire critical operation is
\[
\boxed{[x,y]_S=E\mu(x,y).}
\tag{6}
\]
A common nonzero normalization of (5) may equivalently be absorbed into \(E\). The nonvanishing statements below do not depend on that choice.

## Nonzero even screening return

Assume \(n\) is even. Write
\[
t=\frac{n-2}{2},\qquad
s=-e+tf,\qquad
k=3t+1,\qquad
S=(e^s)_0(e^{-f})_0^k.
\tag{7}
\]
The screeners commute. Since \((-f,2Q)=-2\), repeated null screening gives
\[
(e^{-f})_0^{2k}e^{2Q}
=f_{-1}^{2k}e^{-2s}
\]
up to the nonzero common lattice-cocycle factor.

The vacuum coefficient after the remaining two screenings is the iterated residue
\[
\operatorname{Res}_{z_1}\operatorname{Res}_{z_2}
(z_1-z_2)^{-2t}z_1^{4t}z_2^{4t}
(z_1^{-1}+z_2^{-1})^{2k},
\qquad |z_1|>|z_2|.
\tag{8}
\]
Each \(f_{-1}\) contracts with the sum \(z_1^{-1}+z_2^{-1}\), because \((f,s)=-1\). Expanding the two factors in (8), the residue condition is \(r+j=2t+1\). Consequently
\[
\boxed{
S^2e^{2Q}=\varepsilon_n C_n\mathbf1,\qquad
C_n=[x^{2t+1}](1+x)^{6t+2}(1-x)^{-2t}>0,
}
\tag{9}
\]
where \(\varepsilon_n\ne0\) is the retained lattice-cocycle scalar. Positivity here is only positivity of an integer coefficient. It is not a positivity assumption on \(V\).

For \(t\ge1\), every coefficient in the two binomial factors is nonnegative and at least one contribution is positive. For \(t=0\), \(C_n=2\). Thus the return is nonzero for all even \(n\ge2\).

Each even weight-one primary screening zero mode is skew-adjoint for the invariant bilinear pairing. Since there are \(R=3n/2-1\) commuting factors,
\[
S^\dagger=(-1)^R S.
\]
Because the even screening acts only on the auxiliary Fock factor, (9) gives
\[
\boxed{
B(Ea,Eb)=\gamma_n\kappa(a,b),\qquad
\gamma_n\ne0,
}
\tag{10}
\]
with \(\gamma_n\) equal to the nonzero return in (9), the adjoint sign, and the fixed pairing normalization. In particular, \(E\) is injective. No arbitrary integral rescaling has been used to infer (10).

## Exact Jacobiator

Let \(E^\dagger:H\to\mathfrak a\) be the adjoint for \(B,\kappa\), and set
\[
K=\ker E^\dagger.
\]
By (10),
\[
E^\dagger E=\gamma_n I,\qquad
H=E(\mathfrak a)\mathbin{\perp}K,
\tag{11}
\]
and \(B|_K\) is nondegenerate. Both summands are \(\mathfrak a\)-stable because \(E\) intertwines current zero modes.

Equation (5) and equivariance give
\[
\mu(Ea,Eb)=\gamma_n[a,b],
\qquad
\mu(Ea,x)=0\quad(x\in K).
\tag{12}
\]
For example,
\[
\kappa(\mu(Ea,x),b)
=B(E[b,a],x)=0.
\]
Thus the screened brackets of \(E(\mathfrak a)\) with \(K\) vanish, although \([K,K]_S\) can lie in \(E(\mathfrak a)\).

For \(a\in\mathfrak a\) and \(x,y\in K\), the cyclic Jacobiator has the exact value
\[
\boxed{
J_S(Ea,x,y)=
\gamma_n\,E[\mu(x,y),a].
}
\tag{13}
\]
Only the term \([[x,y]_S,Ea]_S\) survives. This is an identity in the original \(H^1_{\mathrm{rel}}(Q)\), not in a changed complex.

Hence a necessary condition for Jacobi is
\[
\mu(K,K)\subseteq Z(\mathfrak a).
\tag{14}
\]
If the semisimple part of \(\mathfrak a\) acts nontrivially on \(K\), this condition fails. Indeed, choose \(b\) in that semisimple part and \(x\in K\) with \(b_0x\ne0\). Nondegeneracy of \(B|_K\) supplies \(y\in K\) with
\[
\kappa(\mu(x,y),b)=B(b_0x,y)\ne0.
\]
Thus \(\mu(x,y)\) has a nonzero semisimple component and is not central; some \(a\) makes (13) nonzero.

## Unavoidable current descendant

For even \(n\ge4\), a nonzero simple ideal \(\mathfrak s\subseteq\mathfrak a\) acts nontrivially on \(K\).

The Virasoro module generated by each current is the Verma module of central charge \(24n\) and highest weight one. It is irreducible: at \(c>25\), all Kac-degenerate highest weights are nonpositive. The determinant criterion is the same one used in [the even screening isomorphism](brst-screening-repair.md#even-charge-comparison).

Since \(L_m\) commute with current zero modes, the weight-\(n\) current descendant space contains
\[
\mathfrak s^{\oplus p(n-1)}
\]
as an \(\mathfrak s\)-module, where \(p\) is the partition number. The map \(E^\dagger\) is equivariant and its target contains just one copy of the adjoint \(\mathfrak s\). Therefore its kernel on this descendant space contains at least \(p(n-1)-1\) adjoint copies. This number is positive for \(n\ge4\).

Combining this with (13) proves:
\[
\boxed{
n\ge4\text{ even and }V_1\text{ nonabelian}
\quad\Longrightarrow\quad
[\ ,\ ]_S\text{ fails Jacobi on }V_n.
}
\tag{15}
\]
The argument concerns the whole stated subclass; it does not depend on checking particular VOAs.

A higher operation with unary differential \(d\) cannot repair this unchanged binary operation. Any \(L_\infty\) structure with that differential induces an honest Lie bracket on \(H(d)\), while (15) exhibits a nonzero Jacobiator there. A correction would have to alter the binary operation by a nonzero cohomology class, not just by a BRST boundary.

## Abelian current case

If \(\mathfrak a\) is abelian, equivariance gives \(\mu(Ea,x)=0\) for every \(x\), independently of (10). Thus (6) is two-step nilpotent:
\[
[H,H]_S\subseteq E(\mathfrak a),\qquad
[E(\mathfrak a),H]_S=0.
\tag{16}
\]
If \(V_1=0\), the critical bracket is identically zero. This does not constrain the dimension \(D\) by itself and does not trivialize its eta character.

## Odd descendant distinction

The [full descendant calculation](odd-screening-descendant.md) constructs the physical lifts \(\iota_\pm\) and the exact target projection \(\pi_-\), giving
\[
\mathcal S_n=\pi_-\sigma_0(e^{-f})_0^{(3n-1)/2}\iota_+
\quad\text{on }V_n.
\]
Its equation (15) is a finite residue and coefficient formula for every descendant. The source lift is recursively determined by positive Virasoro operators, and the target projection contracts every remaining null oscillator. No unspecified longitudinal remainder or inverse Gram matrix of \(V_n\) is left in that formula.

The odd screening's physical primary scalar remains
\[
\lambda_0=\frac{2n}{45}.
\tag{17}
\]
The same calculation finds a different scalar already on the first descendant of an actual primary \(u\) of weight \(n-1\):
\[
\boxed{
\lambda_1=\frac{(n-1)(45-2n)}{45}
\quad\text{on the class corresponding to }L_{-1}u.
}
\tag{18}
\]
That calculation uses the complete longitudinally corrected representatives and the target physical quotient. It disproves extending (17) to all of \(V_n\) under those explicit null-gauge identifications. If the stated primary space is zero, (18) supplies no vector in that VOA; the universal operator calculation remains applicable where that sector occurs.

The exact prime valuation in (17) is
\[
v_p(\lambda_0)=v_p(2n)-2\mathbf1_{p=3}-\mathbf1_{p=5}.
\]
The descendant coefficient (18) retains its own numerator and the same denominator 45. Neither scalar is renormalized away, and neither primary dimension is substituted for \(D\).

## Consequence for the arithmetic route

The even screening is an actual isomorphism between complete isotropic physical sectors, but its post-composition with the original bracket does not supply a universal centered Lie algebra. Equation (15) rules out that particular binary operation with any homotopy preserving the original cohomology operation. The odd map is also more than a uniform multiple of the identity.

The remaining viable comparison must retain the complete odd operator and its normalization, or change the centered binary operation through genuinely new OPE information. The original determinant still carries \(\chi_\eta^{\,nD}\); none of the bracket identities here proves or disproves its required triviality.
