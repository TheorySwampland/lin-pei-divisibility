# The single-factor period and its extension trace

The original period \(\Theta_{k,a}\) has a concrete trace interpretation through an actual normalized vacuum extension: its value is the trace of creation by \(a\), followed by a vacuum-defect map. It is not the ordinary zero-mode trace of \(a\).

For the conformal input there is an exact two-current finite-difference relation
\[
\Theta_k(T\omega)
=2(\Theta_{k+1,\omega}-\Theta_{k,\omega})-d_2B_{k+1,\omega}.
\]
Its complete current endpoint functional vanishes by an integral Virasoro/current trace recurrence. This gives a finite weighted summation-by-parts formula with the original vacuum endpoint retained. On the normalized descendant form of the holomorphic row, the factor \(\alpha/2\) returns as \(\alpha\); it is not canceled.

The unit [ENTRY.md](../ENTRY.md) was reread in full. These are author derivations awaiting independent review. Every grade-dependent coevaluation, original dual, translation contact and original \(\alpha\)-row is retained. No ordinary trace map is assumed to descend to sphere \(H_1\), and no vanishing of every \(\Theta\) is asserted.

## The actual normalized extension

Let \(H=H_1(C_\bullet^{\mathrm{sp}}(S))\), with the full Hasse and diagonal-pole sphere source. An \(R\)-linear period character \(\chi:H\to N\) corresponds to the actual graded extension
\[
0\longrightarrow S\otimes_RN\longrightarrow E_\chi\longrightarrow S\longrightarrow0
\]
constructed in [finite-sphere-period-saturation.md](finite-sphere-period-saturation.md#an-integral-low-degree-extension-comparison). Choose its vacuum lift \(e\in(E_\chi)_0\) and the normalized section \(s(v)=v_{-1}e\).

For \(r\ge1\), define the actual vacuum-defect operator
\[
X_r:S_k\longrightarrow S_{k-r}\otimes_RN,\qquad
X_r(v)=v_{r-1}e.
\tag{1}
\]
Its value lies in the kernel because a nonnegative mode kills the original vacuum. Put
\[
t=Te\in S_1\otimes N,\qquad
s_\omega=L_0e\in N\mathbf1.
\]
The original current and Virasoro identities give \(2s_\omega=0\).

For \(a\in S_2\), write
\[
t_a=a_0e\in S_1\otimes N,\qquad
s_a=a_1e\in N\mathbf1.
\]
The complete translation and \(L_1\) contacts are
\[
\boxed{
t_a=a_1t,\qquad
2s_a=-(L_1a)_1t.
}
\tag{2}
\]
Indeed \([a_1,T]=a_0\) and \(T(a_1e)=0\). Also \(L_1e=0\), \(L_1S_1=0\), and
\([L_1,a_0]=(L_1a)_0+2a_1\); for a current \(x\), \(x_0e=x_1t\).
For quasiprimary \(a\), the second relation reduces to \(2s_a=0\). It is not replaced by that statement for general \(a\).

## Creation followed by the defect

Retain literal dual frames \(e_i,\eta_i\) of \(P_k=S_k\), and define
\[
\Theta_{k,a}=\sum_iQ(a_{-1}e_i,1;\eta_i).
\]
Then
\[
\boxed{
\chi(\Theta_{k,a})
=\operatorname{Tr}_{P_k}\!\left(X_2a_{-1}\right).
}
\tag{3}
\]
The trace means contraction of a map \(P_k\to P_k\otimes N\) with its original finite free dual. It is defined even when \(N\) has torsion.

The complete normal-product iterate gives, for \(v\in P_k\),
\[
\boxed{
X_2(a_{-1}v)
=s_av+v_0t_a+\sum_{r=2}^{k}a_{1-r}X_r(v).
}
\tag{4}
\]
All terms are actual module modes. The \(v_0t_a\) term is the retained translation/current contact.

For a general homogeneous \(x\in S_h\), the weight-sensitive cycle
\[
\Theta_k(x)=\sum_iQ(x_{-1}e_i,h-1;\eta_i)
\]
has the same source interpretation:
\[
\boxed{\chi(\Theta_k(x))=\operatorname{Tr}_{P_k}(X_hx_{-1}).}
\tag{5}
\]
Thus the maps \(X_h\) change with the actual state weight. A zero-mode or scalar replacement would lose that information.

## An integral trace lemma for the current contact

For \(x\in S_1\), put
\[
W_r(x)(v)=v_rx,\qquad r\ge0.
\]
Skew symmetry with full Hasse translation is
\[
W_r(x)=\sum_{\ell\ge0}(-1)^{r+\ell+1}T^{[\ell]}x_{r+\ell}.
\tag{6}
\]
Each coefficient trace below is a finite sum.

The original invariant form is generically nondegenerate and gives \(x_0^\dagger=-x_0\), so
\[
\operatorname{Tr}_S(x_0q^{L_0})=0
\]
over \(R\). No perfect integral pairing is used. Define
\[
A_\ell(q)=\operatorname{Tr}_S(T^{[\ell]}x_\ell q^{L_0}).
\]
The actual commutator \([x_m,T]=mx_{m-1}\) gives
\[
x_\ell T^{[\ell]}=\sum_{j=0}^{\ell}\binom{\ell}{j}T^{[j]}x_j.
\]
Rectangular trace cyclicity therefore gives
\[
(1-q^\ell)A_\ell
=q^\ell\sum_{j<\ell}\binom{\ell}{j}A_j.
\tag{7}
\]
Since \(A_0=0\) and \(1-q^\ell\) is a formal-series unit, induction proves \(A_\ell=0\).

More generally, for \(r\ge1\), set
\[
B_{r,\ell}(q)
=\operatorname{Tr}_S(L_{-r}T^{[\ell]}x_{r+\ell}q^{L_0}).
\]
The current is a weight-one primary: \(L_1x=0\), and higher positive Virasoro images vanish by grade. Hence
\([x_m,L_{-r}]=mx_{m-r}\). Moving the complete positive current mode around the trace gives
\[
(1-q^{r+\ell})B_{r,\ell}
=q^{r+\ell}\sum_{j=1}^{\ell}
\binom{r+\ell}{j}B_{r,\ell-j},
\tag{8}
\]
with the remaining terms multiples of the already zero \(A_j\).
Its base \(\ell=0\) and induction give \(B_{r,\ell}=0\).

Equations (6)–(8) prove the actual coefficientwise identities
\[
\boxed{
\operatorname{Tr}_S(W_0(x)q^{L_0})=0,\qquad
\operatorname{Tr}_S(L_{-r}W_r(x)q^{L_0})=0\quad(r\ge1).
}
\tag{9}
\]
They extend \(R\)-linearly to \(x\in S_1\otimes N\). Thus the current term in (4) has zero trace for a proved Ward reason; it has not been deleted from the source.

## The defect-trace generating series

Let
\[
P(q)=\sum_{k\ge0}d_kq^k,\qquad d_k=\operatorname{rank}S_k,
\]
and include the actual vacuum coefficient \(k=0\). Define
\[
\theta_{\chi,a}(q)=\sum_{k\ge0}\chi(\Theta_{k,a})q^k,\qquad
E_{a,r}(q)=\operatorname{Tr}_S(a_{1-r}X_rq^{L_0}),\quad r\ge2.
\]
Equations (3), (4) and (9) give
\[
\boxed{
\theta_{\chi,a}(q)=s_aP(q)+\sum_{r\ge2}E_{a,r}(q).
}
\tag{10}
\]
Here \(E_{a,r}\in q^rN[[q]]\), so the sum is coefficientwise finite. Rectangular cyclicity of the actual creation map gives
\[
\boxed{E_{a,2}(q)=q^2\theta_{\chi,a}(q).}
\tag{11}
\]
These equalities retain all \(k\)-dependent coevaluations and the constant term \(s_a\).

There is also a weighted translation relation, without dividing any integer. The full state identities imply
\[
X_{r+1}T=-rX_r,\qquad
TX_{r+1}=W_r(t)-rX_r.
\]
Using \([T,a_{1-r}]=(r-1)a_{-r}\) and rectangular cyclicity gives
\[
\boxed{
r(1-q)E_{a,r}-(r-1)E_{a,r+1}
=\operatorname{Tr}_S(a_{1-r}W_r(t)q^{L_0}).
}
\tag{12}
\]
For general \(a\), the right side is a specified remaining current return. For \(a=\omega\), it vanishes by (9), so
\[
\boxed{(r-1)E_{\omega,r+1}=r(1-q)E_{\omega,r}.}
\tag{13}
\]
No nonunit coefficient \(r-1\) is canceled.

For example, if
\[
F(x,q)=\sum_{r\ge2}E_{\omega,r}(q)x^{r-2},
\]
then (13) is exactly
\[
\boxed{
\partial_x\left((1-(1-q)x)^2F(x,q)\right)=0.
}
\tag{14}
\]
Over a torsion coefficient module this does not say that the expression is constant: coefficients of degree \(j\) can be killed by \(j\). The bad-index channels remain. Formula (14) is a natural weighted relation, not a formal characteristic-zero integration that would erase them.

## A full two-current finite-difference identity

There is a stronger chain statement for the first conformal descendant. For homogeneous \(x\in S_h\), the identity
\[
(Tx)_{-1}v=T(x_{-1}v)-x_{-1}Tv
\]
and the full Hasse current relation give
\[
\Theta_k(Tx)
=-h\Theta_k(x)-\sum_iQ(x_{-1}Te_i,h;\eta_i).
\tag{15}
\]
Move the \(T\) through the original rectangular coevaluation to grade \(k+1\). With original dual frames \(v_j,\zeta_j\) there, define
\[
B_{k+1,x}
=\sum_jz_2^h\,
\omega\otimes(x_{-1}v_j)\otimes\zeta_j\otimes1,
\]
and the actual current functional
\[
F_{k+1,x}(u)
=\sum_j\zeta_j((x_{-1}v_j)_h u),\qquad u\in S_1.
\]
The full translation residue is
\[
d_2B_{k+1,x}
=h\Theta_{k+1}(x)
+\sum_iQ(x_{-1}Te_i,h;\eta_i)
-Q(\omega,0;F_{k+1,x}).
\]
Thus
\[
\boxed{
\Theta_k(Tx)
=h(\Theta_{k+1}(x)-\Theta_k(x))
-Q(\omega,0;F_{k+1,x})
-d_2B_{k+1,x}.
}
\tag{16}
\]
The \(L_1\)/current endpoint is explicit and remains for a general \(x\).

For \(x=\omega\), that functional is zero as an \(R\)-linear functional. Indeed for \(u\in S_1\), normal ordering gives
\[
(L_{-2}v)_2u
=\sum_{r\ge2}L_{-r}W_r(u)(v)
+v_1Tu+v_0u.
\]
The commutator \([v_1,T]=v_0\) makes \(v_1Tu=TW_1(u)(v)+W_0(u)(v)\). Every resulting trace is zero by (9), including \(r=1\). Therefore
\[
\boxed{
\Theta_k(T\omega)
=2(\Theta_{k+1,\omega}-\Theta_{k,\omega})
-d_2B_{k+1,\omega}.
}
\tag{17}
\]
This is a complete integral source identity with the original grade-\(k+1\) coevaluation. No ordinary zero-mode trace is used as a period evaluator.

## Any prescribed finite weighting retains its endpoints

For fixed original weights \(w_0,\ldots,w_N\in R\), sum (17). Define
\[
B_w=\sum_{k=0}^{N}w_kB_{k+1,\omega}.
\]
Then
\[
\boxed{
\begin{aligned}
\sum_{k=0}^{N}w_k\Theta_k(T\omega)
=2\Bigl(&w_N\Theta_{N+1,\omega}
-w_0q_\omega\\
&+\sum_{k=1}^{N}(w_{k-1}-w_k)\Theta_{k,\omega}\Bigr)
-d_2B_w.
\end{aligned}
}
\tag{18}
\]
The original vacuum is \(\Theta_{0,\omega}=q_\omega\). It is not removed before taking the weighted boundary.

For constant weights, (18) telescopes to its two endpoints. For weights \(w_k=k\), its parenthesis is
\[
N\Theta_{N+1,\omega}-\sum_{k=1}^{N}\Theta_{k,\omega}.
\]
These are formulas for whatever weighting is supplied by the actual selected cap; no new weights are chosen to force a cancellation.

## The full holomorphic row and its normalized descendant

The fixed state equality
\[
\alpha\omega=\sum_i u_i\circ v_i
\]
gives, using the weight-sensitive definition in (5),
\[
\alpha\Theta_k(\omega)
=\sum_i\sum_{j=0}^{h_i}\binom{h_i}{j}
\Theta_k((u_i)_{j-2}v_i).
\tag{19}
\]
Every state component and its actual weight is retained. Under an extension character, the summand is the trace \(X_{\operatorname{wt}(u_i{}_{j-2}v_i)}((u_i{}_{j-2}v_i)_{-1})\), not a common zero-mode trace.

On the current-free branch, the accepted normalized descendant row has \(\alpha=2a\) and
\[
d_\circ W'=-aT\omega
\]
as an actual full state identity; see [cofinite-holomorphic-transgression.md](cofinite-holomorphic-transgression.md#a-normalized-descendant-row-on-the-current-free-branch).
Apply the fixed weighting in (18). Its exact consequence is
\[
\boxed{
\begin{aligned}
\sum_{k=0}^{N}w_k\Theta_k(d_\circ W')
={}&-\alpha\Bigl(
w_N\Theta_{N+1,\omega}-w_0q_\omega\\
&\qquad+\sum_{k=1}^{N}(w_{k-1}-w_k)\Theta_{k,\omega}
\Bigr)+d_2(aB_w).
\end{aligned}
}
\tag{20}
\]
The normalized coefficient \(a=\alpha/2\) multiplies a genuine descendant row, but the selected finite-difference period again carries the original \(\alpha\). No cancellation of that scalar is justified.

The actual elliptic transport of the same row retains its \(q\)-dependent state correction \(\mathcal R_\alpha(q)\). Neither (19) nor (20) deletes that correction or supplies a filling of its normalized divided value.

## What a physical period evaluator must supply

A genuine scalar period evaluator on sphere \(H_1\) is a character \(\chi:H\to K/R\) annihilating the full residue and Hasse relations. Its value on \(\Theta_{k,a}\) is then exactly (3), computed in the corresponding torsion-coefficient vacuum extension. This is the required comparison datum for a physical cap.

The ordinary endpoint observation on the displayed cycle is instead zero:
\[
\sum_i\eta_i((a_{-1}e_i)_1\mathbf1)=0,
\]
because mode \(1\) kills the vacuum. The ordinary zero-mode trace \(\operatorname{Tr}_{S_k}a_1\) is a different quantity, independent of the extension. For the split extension every value in (3) is zero, even when that ordinary trace is nonzero. Conversely, the actual universal torsion extension detects \(\Theta_{0,\omega}=q_\omega\), while the ordinary grade-zero \(L_0\) trace is zero.

Physical grading sets \(s_\omega=0\); it does not by itself set the higher defect-return terms in (10) to zero. The identities above give the actual generating series, weighted relations and full descendant contact that any selected physical period map must respect. They do not construct that map, prove vanishing of every \(\Theta\), or remove the separate quadratic vacuum obstruction.
