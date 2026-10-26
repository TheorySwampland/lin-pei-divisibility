# Finite paired-seed charge projection

Research date: 2026-10-27, continuing from clean commit `58fa43f`. The [entry](../ENTRY.md) and current next step were reread. Finitely many paired exponential seeds in a finite-index charge sublattice force every compatible graded lattice to split by charge, even when the residue prime divides that index. The proof constructs actual neutral states from the seeds, takes their Frobenius-scale zero modes on a prescribed finite grade block, and applies the finite unit-resultant argument from the [neutral Fock classification](neutral-fock-order-classification.md#exact-charge-projection-on-a-finite-block).

This removes the mixed-charge part of the unrestricted-competitor gap for the [pinned wild rational order](wild-rational-charge-order.md#a-finite-seed-set-can-fix-the-wild-slope). It does not force the full standard neutral Fock lattice into a competitor, or force its oscillator lattice within one charge to be scalar. The latter issue remains necessary for the unrestricted global-selector conclusion.

## Finite paired input

Let \(R=\mathbb Z_{(p)}\), let \(k=\mathbb F_p\), and let \(\Lambda\) be a positive-definite even integral lattice. Write

\[
L=V_{\Lambda,R}=\bigoplus_{\gamma\in\Lambda}\mathcal S_{\Lambda,R}e^\gamma
\tag{1}
\]

for its standard integral lattice vertex algebra. Only nondegeneracy of the charge pairing is needed below; unimodularity is not required for the charge-projection statement.

Fix a finite-index sublattice \(K\subseteq\Lambda\), an integral basis \(\kappa_1,\ldots,\kappa_d\) of \(K\), and an additive function \(c:K\to\mathbb Z\). Let \(H\) be any \(R\)-linear mode hull containing the finite paired seed set

\[
p^{c(\kappa_i)}e^{\kappa_i},\qquad
p^{-c(\kappa_i)}e^{-\kappa_i}
\quad(1\le i\le d).
\tag{2}
\]

Additional seeds and the supplied coordinate action may be included. In the pinned wild example, \(K=\{\gamma:\ell(\gamma)\in q\mathbb Z\}\) and \(c(\kappa)=a\ell(\kappa)/q\); the finite seeds already displayed there have exactly the form (2).

The leading lattice product has unit coefficient:

\[
(e^\gamma)_{-(\gamma,\eta)-1}e^\eta
=\varepsilon(\gamma,\eta)e^{\gamma+\eta},
\qquad \varepsilon(\gamma,\eta)\in\{1,-1\}.
\tag{3}
\]

Iterating (3) on (2) produces \(p^{c(\kappa)}e^\kappa\in H\) for every \(\kappa\in K\). Opposite pairs therefore give the exact coefficient identity

\[
Y(p^{c(\kappa)}e^\kappa,z)
p^{-c(\kappa)}e^{-\kappa}
=\varepsilon\,z^{-(\kappa,\kappa)}S_\kappa(z),
\qquad
S_\kappa(z)=\sum_{n\ge0}h_n(\kappa)z^n.
\tag{4}
\]

In particular,

\[
\boxed{h_n(\kappa)\in H\quad(\kappa\in K,\ n\ge0).}
\tag{5}
\]

These are actual consequences of the finite paired seeds. The whole neutral lattice \(\mathcal S_{\Lambda,R}\) is not assumed to be in \(H\).

## Exact neutral field

For \(\beta,\delta_j,\gamma\in\Lambda\), the same integral normal-order calculation as in the [wild rational construction](wild-rational-charge-order.md#the-full-negative-product-relation) gives

\[
\begin{aligned}
Y(S_\beta(t),z)
\left(\prod_jS_{\delta_j}(u_j)e^\gamma\right)
={}&\left(1+\frac tz\right)^{(\beta,\gamma)}
\prod_j
\left(\frac{(z+t-u_j)z}{(z+t)(z-u_j)}\right)^{(\beta,\delta_j)}\\
&\hspace{8mm}\cdot
S_\beta(z+t)S_{-\beta}(z)
\prod_jS_{\delta_j}(u_j)e^\gamma.
\end{aligned}
\tag{6}
\]

All exponents are integers. The scalar factors are expanded at \(z=\infty\), and the creation factors use nonnegative powers of \(z,t,u_j\). Thus (6) is an integral coefficient identity. Its proof uses the creation part of the normally ordered exponential, the Heisenberg zero mode on \(e^\gamma\), and the oscillator contraction with each \(S_{\delta_j}(u_j)\). No separately reduced rational factorial occurs.

For a homogeneous state \(v\) of conformal weight \(D\), write \(o(v)=v_{D-1}\) for its grade-preserving zero mode. A coefficient of \(\prod_jS_{\delta_j}(u_j)e^\gamma\) of total parameter degree \(n\) has oscillator weight \(n\) and total weight \((\gamma,\gamma)/2+n\).

## Frobenius-scale zero mode

Choose a positive integer \(N\) with \(N\Lambda\subseteq K\), and write

\[
N=p^a n_0,\qquad p\nmid n_0.
\tag{7}
\]

Fix an integer grade bound \(h\ge0\). Choose \(r\ge a\) with \(Q=p^r>h\). For every \(\alpha\in\Lambda\), the vector \(\beta=Qn_0\alpha\) lies in \(K\). By (5), all actual states

\[
z_{\alpha,m}=h_{Qm}(Qn_0\alpha)\in H,
\qquad m\ge0,
\tag{8}
\]

are available as operator labels.

Apply (6) with \(\beta=Qn_0\alpha\), and reduce its integral coefficients modulo \(p\). The first scalar factor becomes

\[
\left(1+\frac tz\right)^{Qn_0(\alpha,\gamma)}
=\left(1+\frac{t^Q}{z^Q}\right)^{n_0(\alpha,\gamma)}
\quad\text{in characteristic }p.
\tag{9}
\]

Each oscillator contraction factor likewise is a \(Q\)-th power. Its constant coefficient in \(u_j\) is one, and every nonconstant \(u_j\)-degree is a positive multiple of \(Q\). Therefore these factors contribute only their constant terms when extracting any second input of oscillator weight \(n\le h<Q\).

After this extraction, the zero mode of (8) is obtained by taking \(t^{Qm}z^{-Qm}\). The creation ratio \(S_\beta(z+t)S_{-\beta}(z)\) has only nonnegative \(t,z\)-powers and constant coefficient one. A scalar monomial \(t^{Qj}z^{-Qj}\) in (9) could contribute to the required coefficient only together with a creation monomial \(t^Az^B\) satisfying

\[
A+Qj=Qm,\qquad B-Qj=-Qm.
\tag{10}
\]

Hence \(A+B=0\), so \(A=B=0\) and \(j=m\). This proves the precise finite-block identity

\[
\boxed{
o(z_{\alpha,m})\equiv
\binom{n_0(\alpha,\gamma)}m\operatorname{id}
\pmod p
\quad\text{on every charge-}\gamma\text{ block of total grade at most }h.
}
\tag{11}
\]

The statement holds on the entire oscillator block, not just its exponential bottom. Coefficients of products of the Schur series span the standard Fock lattice integrally, so the preceding coefficient calculation covers every vector in those blocks. Every operator in (11) preserves charge over \(R\), preserves conformal grade, and preserves any \(H\)-stable lattice.

## Exact finite charge projector

Let \(I\) be a finite set of conformal grades, put \(h=\max I\), and take the standard finite free block

\[
E=\bigoplus_{j\in I}L_j
=\bigoplus_{\gamma\in S}E_\gamma.
\tag{12}
\]

Positive definiteness makes the occurring charge set \(S\) finite. Fix \(\gamma_0\in S\). For each \(\eta\in S\setminus\{\gamma_0\}\), nondegeneracy supplies \(\alpha_\eta\in\Lambda\) with

\[
n_0(\alpha_\eta,\gamma_0)
\ne n_0(\alpha_\eta,\eta).
\tag{13}
\]

Distinct integers have different \(p\)-adic digit sequences. Their binomial coefficients \(\binom{x}{p^s}\bmod p\) recover those digits, including when \(x<0\). One direct verification is to reduce \((1+T)^x\) modulo \((p,T^{p^{s+1}})\): its coefficient of \(T^{p^s}\) depends only on \(x\bmod p^{s+1}\), where the usual finite base-\(p\) factorization applies. Thus choose \(m_\eta=p^{s_\eta}\) for which

\[
b_\eta=\binom{n_0(\alpha_\eta,\gamma_0)}{m_\eta},
\qquad
a_\eta=\binom{n_0(\alpha_\eta,\eta)}{m_\eta}
\quad\text{satisfy }b_\eta-a_\eta\in R^\times.
\tag{14}
\]

With \(Q\) chosen as above for the whole block, define

\[
D_\eta=o\bigl(h_{Qm_\eta}(Qn_0\alpha_\eta)\bigr),
\qquad
P=\prod_{\eta\ne\gamma_0}
\frac{D_\eta-a_\eta\operatorname{id}}{b_\eta-a_\eta}
\quad\text{on }E.
\tag{15}
\]

Any fixed order of the factors is allowed. They need not commute integrally: modulo \(p\), (11) makes every factor scalar on each charge block. On \(E_{\gamma_0}\) all factors reduce to one; on every other block at least one factor reduces to zero. Consequently

\[
P\in\operatorname{End}_R(E),\qquad
\overline P=\operatorname{pr}_{\gamma_0},
\tag{16}
\]

and \(P\) preserves each charge over \(R\) itself.

Write \(E=E_{\gamma_0}\oplus E_{\rm rest}\), and let \(f_1,f_0\in R[X]\) be the characteristic polynomials of the two restrictions of \(P\). If their ranks are \(d,e>0\), then

\[
\overline f_1=(X-1)^d,\qquad
\overline f_0=X^e.
\tag{17}
\]

Their resultant is a unit. The polynomial Bezout identity over \(R\) therefore produces \(q\in R[X]\) with \(q\equiv1\pmod{f_1}\) and \(q\equiv0\pmod{f_0}\). Cayley–Hamilton gives

\[
\boxed{q(P)=\operatorname{pr}_{\gamma_0}\quad\text{on }E.}
\tag{18}
\]

An empty complementary block uses the identity operator. Thus the projector is a finite \(R\)-linear combination of compositions of zero modes of actual states in the finite-seed hull \(H\). It is exact over \(R\), uses only unit divisions, and requires no completion or limiting process. Its labels and its polynomial depend on the chosen finite block; one uniform word for all conformal grades is not asserted.

## Consequence for every competitor

Let \(B\subseteq V_{\Lambda,\mathbb Q}\) be any graded full lattice with finite free conformal grades, stable under every mode of \(H\). There is no premise \(\mathcal S_{\Lambda,R}\subseteq B\). Every operator in (18) preserves \(B\cap E_{\mathbb Q}\), since it is an integral combination of grade-preserving \(H\)-mode words. Applying it in each individual grade proves

\[
\boxed{
B=\bigoplus_{\gamma\in\Lambda}B_\gamma,
\qquad B_\gamma=B\cap(\mathcal S_{\Lambda,\mathbb Q}e^\gamma).
}
\tag{19}
\]

In particular, every graded vertex order containing the finite paired seeds is charge-graded. This conclusion is independent of normalization, of its invariant pairing, and of whether it contains the standard lattice \(L\).

If in addition \(B\) is a vertex order containing \(H\), normalized by \(B_0=R\mathbf1\), write its one-dimensional charge bottoms as

\[
(B_\gamma)_{(\gamma,\gamma)/2}
=p^{f_B(\gamma)}Re^\gamma.
\tag{20}
\]

The actual leading product (3) implies that \(f_B\) is subadditive. For \(\kappa\in K\), inclusion of the anchor in (4) gives \(f_B(\kappa)\le c(\kappa)\), while multiplication of its bottom vector by the opposite anchor gives \(p^{f_B(\kappa)-c(\kappa)}\mathbf1\in B_0\). Hence

\[
f_B(\kappa)=c(\kappa)\quad(\kappa\in K).
\tag{21}
\]

Extend \(c\) uniquely to a rational additive function \(\lambda:\Lambda\to\mathbb Q\). Since \(N\gamma\in K\), subadditivity and (21) yield

\[
Nf_B(\gamma)\ge f_B(N\gamma)
=c(N\gamma)=N\lambda(\gamma),
\qquad
\boxed{f_B(\gamma)\ge\lceil\lambda(\gamma)\rceil.}
\tag{22}
\]

For the wild rational seeds this is \(\lambda=(a/q)\ell\). Thus no unrestricted competitor can improve any pure exponential bottom beyond the rounded order. Neither (19) nor (22) proves

\[
B_\gamma\subseteq p^{\lceil\lambda(\gamma)\rceil}\mathcal S_{\Lambda,R}e^\gamma
\tag{23}
\]

in positive oscillator degree. The residual simplicity argument proving that stronger statement in the [neutral Fock classification](neutral-fock-order-classification.md#classification-of-every-compatible-lattice) uses all neutral Schur labels, which the present finite-seed argument has not supplied. The remaining unrestricted global-selector problem is therefore precisely an oscillator-lattice problem inside the now separated charge sectors.
