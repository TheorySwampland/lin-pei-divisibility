# The fixed selected collision and its coefficient action

This eleventh-batch continuation keeps the literal holomorphic witness, the complete polar primitive, and the point-permutation bar in the same source. It gives an exact coefficient-action formula for the surviving mixed row and a finite current-inserted trace formula for its closed coevaluation part. The common-coefficient coherent holomorphic sum cancels in the weight-four/current-dual projection. The actual diagonal higher-circle row is compared with that sum by its specified norm primitive; neither that primitive nor its geometric coefficient faces is discarded.

The [entry](../ENTRY.md) has been read in full. This is an author derivation, not an independent review. The starting source and the original five-residue replacements are [the global polar comparison](global-mixed-polar-comparison.md#replacement-inside-the-fixed-selected-cycle). The clearing scalar, the separated cubic-torsion coefficient, every original functional dual, and the ordinary/cylinder normalization remain part of the formulas below.

## Literal witness and exact norm coefficient

Fix the actual finite state equality

\[
\alpha\omega=\sum_i x_i,\qquad
x_i=a_i\circ b_i=\sum_m c_{i,m}y_{i,m},\qquad
c_{i,m}=\binom{h_i}{m+2},\quad y_{i,m}=(a_i)_m b_i.
\tag{1}
\]

All sums in (1) are finite state sums, and \(\alpha\) need not be a unit. Put \(A_i=(a_i^{\otimes3})\circ_2(b_i^{\otimes3})\). For a nonconstant cyclic mode tuple \(\boldsymbol m=(m_1,m_2,m_3)\), put

\[
d_i(\boldsymbol m)=\binom{3h_i+2}{m_1+m_2+m_3+8}
-\prod_{j=1}^3c_{i,m_j}.
\tag{2}
\]

Choose one representative of each nonconstant cyclic tuple. The actual integral state \(P_i\) is the sum of \(d_i(\boldsymbol m)y_{i,m_1}\otimes y_{i,m_2}\otimes y_{i,m_3}\) over those representatives, together with the diagonal term

\[
\sum_m\frac{\binom{3h_i+2}{3m+8}-c_{i,m}^3}{3}
y_{i,m}^{\otimes3}.
\]

The numerator in the displayed diagonal coefficient is divisible by three. Thus, for the external sheet norm \(N_g=1+g+g^2\),

\[
A_i-x_i^{\otimes3}=N_gP_i.
\]

Let \(P_{\mathrm{mix}}\) be the sum of \(x_i\otimes x_j\otimes x_k\) over one representative of each nonconstant cyclic witness-index tuple. The fixed norm primitive is

\[
\Xi_\alpha=\sum_iP_i-P_{\mathrm{mix}},\qquad
\sum_iA_i=\alpha^3\omega^{\otimes3}+N_g\Xi_\alpha.
\tag{3}
\]

Equation (3) follows by expanding the actual state tensors. It is the selected diagonal sum of higher circles. It is not replaced by an unlabelled coherent cube of bilocal functions. The full mode and witness coefficients of \(\Xi_\alpha\) remain in every following operation.

The retained weight channels are explicitly finite. For homogeneous \(a_i,b_i\) of weights \(h_i,k_i\), put \(y_i^{(w)}=(a_i)_{h_i+k_i-w-1}b_i\). Direct coefficient extraction gives

\[
\operatorname{pr}_w x_i=\binom{h_i}{w-k_i-1}y_i^{(w)},\qquad
\operatorname{pr}_w^{\otimes3}A_i
=\binom{3h_i+2}{3w-3k_i-3}(y_i^{(w)})^{\otimes3}.
\]

Thus only the original right-input weights \(k_i\le3\) enter the weight-four cube, and only \(k_i\le4\) enter the weight-five cube. This does not bound the left-input weights or replace the original higher-weight witness fields. Distinct physical-dual labels still use the full tensor (3), not a repeated scalar functional.

There is nevertheless an exact cancellation for the entire fused mixed column. Let \(\operatorname{pr}_4\) be the original state-weight projection on each sheet. The conformal term has weight two in each factor, so

\[
\boxed{
\operatorname{pr}_4^{\otimes3}\sum_i A_i
=\operatorname{pr}_4^{\otimes3}N_g\Xi_\alpha.
}
\tag{3a}
\]

Apply any common linear original-dual block, full state-frame, and residue operation to the two sides. Their values cancel exactly, including the actual mixed unit \(1/3\) term and any common \(1/27\) or attachment scale. This is an equality before reduction modulo an integral lattice; it does not require either side to be separately integral. The pre-collision source applies coefficient- and label-dependent maps. Its difference from this common fused map is what (4), (13), and the actual Čech seam compute. Equation (3a) does not identify those maps prematurely.

## An exact vacuum-refinement homotopy

There is a concrete check on which part of (3) can be a selected invariant. Use the actual weight-four states \(u=g_+\), \(v=g_-\) from [the framed mixed calculation](ternary-zero-jet-relation.md#the-complete-mixed-polarization), whose two current-image coordinates are \((1,0)\) and \((0,1)\). Add the three vacuum witness pairs

\[
(u,\mathbf1),\qquad (u+v,\mathbf1),\qquad (-2u-v,\mathbf1).
\tag{3b}
\]

Their sum is literally zero in the bilinear witness, including its translation term. The corresponding diagonal cubic sum changes. The full integral tensor

\[
R_0=-2u\otimes u\otimes u-3u\otimes u\otimes v-u\otimes v\otimes v
\]

satisfies

\[
N_gR_0=u^{\otimes3}+(u+v)^{\otimes3}-(2u+v)^{\otimes3}.
\tag{3c}
\]

The higher circle with vacuum is the integral divided-translation polynomial

\[
S_5(T)=\sum_{j=0}^5\binom{14}{5-j}T^{[j]}.
\]

Here \(T\) acts on the full three-sheet state, and all divided descendants are kept. Consequently the complete change of the diagonal state row is

\[
\boxed{\Delta\sum_i A_i=N_gR_{\mathrm{vac}},\qquad
R_{\mathrm{vac}}=S_5(T)R_0.}
\tag{3d}
\]

On the weight-four-in-each-sheet component, the symmetric integer functional \(\Lambda=E_{21}-E_{12}\) has

\[
\Lambda(R_{\mathrm{vac}})=\binom{14}{5}(-2)=-4004\equiv1\pmod3.
\tag{3e}
\]

Thus a nonzero raw unit-layer correction can be created by a zero change of the original bilinear witness. It must be paired with the change of the diagonal cubic row.

The actual norm primitive from (3) obeys \(N_g(\Delta\Xi_\alpha-R_{\mathrm{vac}})=0\). On the finite tensor-state span, \(\ker N_g=\operatorname{im}(g-1)\) integrally: a fixed basis tensor has no norm kernel over the torsion-free DVR, and on a three-element orbit a coefficient vector \((a_0,a_1,a_2)\) with sum zero is

\[
(g-1)(-a_0e_0+a_2e_1).
\]

This supplies a literal neighboring-column Tate homotopy between the two choices of norm primitive. Applying an actual equivariant linear current map with the original invariant three-sheet cap retains that homotopy and its current-action boundary. Multiplication by an external-sheet-invariant coefficient still commutes with it. Point rotation instead produces the explicit additional coefficient faces (4) below. This proves the presentation-change cancellation on the actual state/current interface, including all divided translations; it is not an assertion that an unspecified higher collision comparison is an equivalence.

## Coefficient action in the point-permutation bar

The external sheet rotation \(g\) fixes scalar point coefficients. The point rotation \(\rho\) acts on those coefficients and commutes with \(g\). Put \(\sigma=\rho^{-1}g\). On a raw coefficient-state tensor \(T\), the actual degree-one point-bar chain

\[
\mathcal B_k(T)=\sum_{j=1}^2[\rho^{-j};k\,g^jT]
\]

has the exact boundary

\[
\boxed{
d_{\mathrm{pt}}\mathcal B_k(T)
=k(N_\sigma-N_g)T
+\sum_{j=1}^2(\rho^{-j}k-k)\sigma^jT.
}
\tag{4}
\]

Indeed, the \(j\)-th bar boundary is \((\rho^{-j}k)\sigma^jT-kg^jT\). This proves (4) without division by three and before any collision quotient. Thus applying a geometric norm to the coefficient-weighted selected primitive produces the two explicit coefficient faces

\[
\mathcal E_{\mathrm{pt}}(k;\Xi_\alpha)
=\sum_{j=1}^2(\rho^{-j}k-k)\sigma^j\Xi_\alpha.
\tag{5}
\]

The residue, Hasse, and node differentials of \(\mathcal B_k\) are additional faces of the total differential. Formula (4) neither removes them nor identifies \(g\) with \(\rho\). For the actual polar row, \(k\) includes the original \((x-1)^2\Delta_3X\), Cauchy coefficient, and state-frame factors; these cannot be replaced by an elliptic constant. Its nonelliptic Čech differences are the explicit ones in [the polar comparison](global-mixed-polar-comparison.md#global-overlap-of-the-fixed-polar-primitive).

An integrally weighted external sheet norm is killed by a symmetric trilinear functional valued in \(\frac13R/R\). This observation alone does not apply after separating a \(1/27\) cap or a nonunit attachment factor. In the present source the exact equality (4), with those coefficients retained, is the usable statement.

## Closed coevaluation and the actual mode-word defect

For an integral endomorphism \(X_r\) of the original grade \(P_r=S_r\), let its marked trace state be defined by

\[
B(\tau^X_{r,4},v)=\operatorname{Tr}_{P_r}(X_r o(v)),\qquad v\in S_4.
\tag{6}
\]

This definition uses the original functional dual; it does not assert that \(\tau^X_{r,4}\) is primal. The two current-image functionals, evaluated on \(x\in S_1\), are

\[
\begin{aligned}
\mathcal A_r(X;x)&=\operatorname{Tr}_{P_r}(X_r o(T^{[3]}x))
=-\operatorname{Tr}_{P_r}(X_rx_0),\\
\mathcal C_r(X;x)&=\operatorname{Tr}_{P_r}(X_r o(L_{-2}Tx)).
\end{aligned}
\tag{7}
\]

They are precisely the pairings of the actual positive-Virasoro images \(L_1^{[3]}\tau^X_{r,4}\) and \(L_1L_2\tau^X_{r,4}\), with the retained invariant pairing convention. The images themselves can lie in the physical-dual lattice. Passing from these integral functionals to their state representatives retains the original inverse Gram matrix; a nonzero representative is not silently fed into a detector defined only for primal inputs. The exact zero for scalar marks below needs no such integrality assertion. Write \(\chi_r=\operatorname{Tr}_{P_r}(X_rx_0)\), and put

\[
A_k(r)=\operatorname{Tr}_{P_r}(X_rL_{-k}x_k),\qquad
B_k(r)=\operatorname{Tr}_{P_r}(X_rx_{-k}L_k).
\]

The actual normal-order formula, with the \(p=-1\) term commuted once, gives

\[
\boxed{
\mathcal C_r(X;x)=-(r+2)\chi_r
-\sum_{k=1}^r(k+1)A_k(r)
+\sum_{k=1}^r(k-1)B_k(r).
}
\tag{8}
\]

In particular, the modes are composed before taking their trace. For a family of marks \(X_0,\ldots,X_r\), rectangular cyclicity gives the exact recursions

\[
\begin{aligned}
A_k(r)&=A_k(r-k)+k\chi_{r-k}+D^x_{k,r},\\
B_k(r)&=B_k(r-k)+k\chi_{r-k}+D^L_{k,r},\\
D^x_{k,r}&=\operatorname{Tr}_{P_{r-k}}
(x_kX_r-X_{r-k}x_k)L_{-k},\\
D^L_{k,r}&=\operatorname{Tr}_{P_{r-k}}
(L_kX_r-X_{r-k}L_k)x_{-k}.
\end{aligned}
\tag{9}
\]

The recursions stop below grade \(k\). They follow from \([x_k,L_{-k}]=kx_0\) and \([L_k,x_{-k}]=kx_0\). Equations (7)–(9) evaluate the full closed-coevaluation current projection using original finite matrices and their actual transport defects. They do not set an unpaired physical-dual insertion to a trace.

For scalar marks, the current trace \(\operatorname{Tr}_{P_s}x_0\) is zero in every grade, and the unmarked recursions show that the remaining two-mode traces are zero. Hence both functionals in (7) vanish for every scalar \(X_r\). Applied to the literal complete matrix witness

\[
\sum_{i,t}t(P_{i,t}-Q_{i,t})=\alpha r I_{P_r},
\tag{10}
\]

linearity proves vanishing of its complete marked-coevaluation projection without division by \(\alpha\). Its complete ordered composition cube also projects to zero, since its sum is \((\alpha r)^3I\). The corresponding complete tensor cube has zero block in each factor. These are actual holomorphic subrow cancellations; they do not identify (3) with the coherent matrix cube.

For a coefficient-weighted ordered composition, let \(C_\lambda\) be the actual signed terms of (10), and define

\[
X_r(k)=\sum_{\lambda_1,\lambda_2,\lambda_3}
k_{\lambda_1\lambda_2\lambda_3}
C_{\lambda_3}C_{\lambda_2}C_{\lambda_1}.
\]

For any retained common coefficient \(k_0\), the exact reduction is

\[
\begin{aligned}
X_r(k)&=k_0(\alpha r)^3I+\Delta X_r(k),\\
\Delta X_r(k)&=\sum_{\lambda_1,\lambda_2,\lambda_3}
(k_{\lambda_1\lambda_2\lambda_3}-k_0)
C_{\lambda_3}C_{\lambda_2}C_{\lambda_1}.
\end{aligned}
\tag{11}
\]

Only the explicit difference \(\Delta X_r(k)\) contributes to (7)–(9). The actual selected coefficients, their point rotations, their Hasse derivatives, and their overlap differences supply the coefficients in (11); this is not permission to choose them constant. Cyclic reordering also retains its exact marked defect, for example

\[
\operatorname{Tr}(x_0ABC)-\operatorname{Tr}(x_0BCA)
=\operatorname{Tr}([x_0,A]BC).
\tag{12}
\]

Thus the complete common-coefficient holomorphic cancellation leaves a finite coefficient-action/current-commutator target, rather than a blanket vanishing of raw mixed tensors.

## The assembled differential commutator

Work in the retained raw ordered residue source with its point bar, full Hasse resolution, finite Čech model, and actual derived node coefficient. Let \(D\) be its total differential. Multiplication by a coefficient \(k\) is an operator on this raw source, before passing to any quotient. Its full defect is

\[
\mathfrak C_k=[D,M_k]=DM_k-M_kD.
\tag{13}
\]

This has the exact identities

\[
D\mathfrak C_k+\mathfrak C_kD=0,\qquad
\mathfrak C_{k\ell}=\mathfrak C_kM_\ell+M_k\mathfrak C_\ell.
\tag{14}
\]

They follow directly from \(D^2=0\). In particular, the mixed point/residue, Hasse/residue, and overlap/residue faces cannot be independently suppressed: they are the components of one anticommuting operator.

Suppose \(d_{\mathrm{res}}\Phi_i=Q_i\) is one of the actual integral sphere primitives, with all of its marked endpoints. The fixed selected source supplies specific labels \(\lambda\), coefficients \(k_\lambda\), and original duals. Define the literal finite sum

\[
\Phi_{\mathrm{sel}}=\sum_\lambda M_{k_\lambda}\Phi_{i_\lambda}.
\tag{15}
\]

Its full boundary gives the exact replacement

\[
\boxed{
\sum_\lambda M_{k_\lambda}Q_{i_\lambda}
=D\Phi_{\mathrm{sel}}-
\sum_\lambda\left(
\mathfrak C_{k_\lambda}\Phi_{i_\lambda}
+M_{k_\lambda}(D-d_{\mathrm{res}})\Phi_{i_\lambda}
\right).
}
\tag{16}
\]

This is a formula for the complete fixed sum, rather than a claim that the isolated residue of a cube is the selected cycle. Its residue components are the five explicit rows in [the polar primitive](polar-primitive-residue.md#complete-finite-correction-for-both-primitives). Its point component is (4), its Hasse component is the actual divided Leibniz sum, and its Čech component is the original nonelliptic overlap. The third-tree chain and its regular \(\mathcal W/4\) term remain in the original complementary part of the selected cycle. The formula uses the same \(\Xi_\alpha\) from (3); no termwise change of orbit representative is made after evaluation.

For a formerly zero \(T^{[3]}x\) insertion, its Hasse component is already nonzero at the source:

\[
-[x;k'+2z\partial^{[2]}k+z^2\partial^{[3]}k].
\tag{17}
\]

There is a further exact reduction of every actual weight-four/current-dual primitive. Write its accepted integral current-descendant projection as

\[
g=L_{-3}x_1+L_{-2}Tx_2+T^{[3]}x_3+g_\perp,
\]

where the indicated complementary block has its previously established CM evaluation zero. The unit projection matrix gives

\[
\boxed{
\Upsilon_g=x_1-x_2
=\frac{(L_3-2L_1L_2+3L_1^{[3]})g}{2(24n-1)}\in S_1.
}
\tag{17a}
\]

Indeed, the row \((1,-2,3)\) times that matrix is \(2(24n-1)(1,-1,0)\). The denominator is a unit above three. With the same original coefficient \(K\) and functional \(\varphi\), linearity gives

\[
\Phi_{1,K}(x_1,\varphi)+\Phi_{2,K}(x_2,\varphi)
=\Phi_{\Sigma,K}(x_2,\varphi)+\Phi_{1,K}(\Upsilon_g,\varphi).
\tag{17b}
\]

The [literal equal-label sum](selected-polar-cech-seam.md#literal-sum-and-its-hasse-witness) has the exact representative

\[
\begin{aligned}
\Phi_{\Sigma,K}(x,\varphi)
={}&\frac{Q'(z_2)}{z_1-z_2}\,
\omega\otimes x\otimes\varphi\otimes\mathbf1
-2K\,x\otimes\omega\otimes\varphi\otimes\mathbf1\\
&-\varphi(x)Q\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1
-d_HW_H,
\qquad Q(z_2)=z_2^2K(z_2).
\end{aligned}
\tag{17c}
\]

Here \(z_i=x_i-1\) and \(W_H\) is the sum of the two actual first-Hasse relation generators. Their coefficient derivatives obey \((\partial_{z_1}+\partial_{z_2})(Q(z_2)/(z_1-z_2))=Q'(z_2)/(z_1-z_2)\). Consequently the Cauchy-square faces cancel in the first term of (17b), with the whole Hasse witness retained. The remaining Cauchy-square current is the explicit \(\Upsilon_g\). The full zeroth and infinity endpoints of (17c), including \(\varphi\circ x_0\), are [equation (28) of the companion](selected-polar-cech-seam.md#complete-endpoint-of-the-literal-sum). A different original coefficient is handled through (13)–(16), not made common for this reduction.

The leftover current has a real factor of three on an integral marked coevaluation, before any second physical-dual pairing. For \(\tau=\tau^X_{r,4}\), the full normal-order formula gives

\[
B(L_3\tau,x)=-(2r+1)\chi_r
+\sum_{p=1}^r(p-2)A_p(r)-\sum_{p=1}^r(p+2)B_p(r).
\]

Combining this with (7)–(8) cancels every \(\chi_r\) term and yields

\[
\boxed{
B\bigl((L_3-2L_1L_2+3L_1^{[3]})\tau,x\bigr)
=3\sum_{p=1}^r p\bigl(A_p(r)-B_p(r)\bigr).
}
\tag{17d}
\]

The difference in (9) telescopes using only \(D^x_{p,r}-D^L_{p,r}\); its scalar \(p\chi\) contributions also cancel. The [exact original state identification](marked-ternary-polarization.md#the-residual-current-image-of-a-marked-coevaluation) is

\[
B(\kappa_r^X,x)=\operatorname{Tr}_{P_r}(X_r o(\omega\circ x)),
\qquad
\kappa_r^X=L_3\tau^X_{r,4}+2L_2\tau^X_{r,3}+L_1\tau^X_{r,2},
\]

so that \(\Upsilon_\tau=3\kappa_r^X/[2(24n-1)]\). Equivalently, the full translation identities \(L_1\tau^X_{r,4}=-3\tau^X_{r,3}\), \(L_1^{[3]}\tau^X_{r,4}=-\tau^X_{r,1}\), and \([L_1,L_2]=-L_3\) prove the same factor directly. This is a genuine reduction to an actual mixed Zhu-circle current. The remaining current-dual state need not be primal; a second original physical-dual contraction and the separated \(1/27\) scale are still retained. Equation (17d) does not assert blanket three-integrality after those operations.

At a separated cubic-torsion point \(x=\xi(1+t)\), the full actual endpoint operator remains

\[
\mathscr P_\xi^h(f;b,v)
=\xi^h\sum_j[t^j]
\bigl(\Delta_3X(\xi(1+t))(1+t)^{h-1}f(\xi-1+\xi t)\bigr)b_jv.
\tag{18}
\]

For a vacuum endpoint its principal contribution is

\[
\frac{\xi^h}{27}
\left(f(\xi-1)Tb+
\bigl(hf(\xi-1)+\xi f'(\xi-1)\bigr)b\right).
\tag{19}
\]

Thus the derivative, the zeroth contact, and the original state weight occur together. In particular, the cancellation of a good-CM equal-input cube or of a common-coefficient trace state does not delete (19). The distinct-point primitive still has its two original labelled caps and, for \(\Phi_1\), its separate scalar-vacuum endpoint.

## Complete marked Čech interface

The [companion seam calculation](selected-polar-cech-seam.md#actual-coefficient-in-the-seam) transports each original row in the invariant current frame \(\mathcal A(a,x)=x^{\operatorname{wt}a}Y(a,x)\). For a raw two-current coefficient \(f\), its actual differential coefficient is \(\widehat f=x_1^{1-\operatorname{wt}a}x_2^{1-\operatorname{wt}b}f\). Thus the four coefficients of \(\Phi_\Sigma\), in their original order and with source signs \((-1,-1,-2,-\varphi(x))\), are

\[
x_1^{-2}F,\qquad (x_1x_2)^{-1}F,\qquad
x_2^{-1}K,\qquad (x_1x_2)^{-1}Q,
\quad F=\frac{Q(x_2)}{x_1-x_2},\quad Q(x_2)=(x_2-1)^2K(x_2).
\tag{19a}
\]

All four transformed coefficients, including the nonelliptic \((qx_2-1)^2\) and differential powers, are given explicitly in the companion table (33). Their apparent inverse powers of \(q\) are implemented by its nonnegative-power finite node tensor identity, not by localizing the node jet ring.

Let \(B\) be the actual pinned mark and \(P\) the original remaining operator word at a chosen cut. The exact dilation relation \(\mathcal A(a,qx)q^{L_0}=q^{L_0}\mathcal A(a,x)\) gives

\[
\boxed{
\operatorname{Tr}(BP\mathcal A(a,qx)q^{L_0})
-\operatorname{Tr}(B\mathcal A(a,x)Pq^{L_0})
=\operatorname{Tr}([\mathcal A(a,x),B]Pq^{L_0}).
}
\tag{19b}
\]

For an original rank-one endpoint \(R_{v,\varphi}\), this is the literal difference \([A,R_{v,\varphi}]=R_{Av,\varphi}-R_{v,\varphi\circ A}\). The opposite coordinate transport of the functional is retained. In particular, the shift \(x=1+z\) gives \(\varphi_\infty^x=\sum_j\varphi\circ L_1^{[j]}\) on the actual finite window. It is not replaced by a new grade-one functional. The original inversion frames of \(T\omega\) and \(Tx\) retain their lower-state terms, as displayed in companion equation (20).

Write \(\tau_i\widehat f=\widehat f(x_1,\ldots,qx_i,\ldots)\), and let \(G\) be the trace before the cut change and \(W_i\) its commutator trace in (19b). Coefficientwise annular Stokes gives the complete interface

\[
\boxed{
\operatorname{CT}_{x_i}\bigl((\tau_i\widehat f-\widehat f)G
+(\tau_i\widehat f)W_i\bigr)
=-\mathsf P_i(\widehat fG),
}
\tag{19c}
\]

Here \(\mathsf P_i\) includes all original endpoint, moving diagonal, and cubic-torsion residues crossed by that seam. This is an actual residue identity for the full primitive. The mixed corner is the original OPE identity \([A,[C,B]]-[C,[A,B]]=[[A,C],B]\). Thus a complete periodic cap cancels its coefficient overlap against the polar boundary. A pinned cap leaves the actual finite commutator sum in (19b); no extra arbitrary scalar seam is introduced.

For a mode \(A:S_s\to S_r\), a return \(P:S_r\to S_s\), and \(M=\max(r,s)\), the divided-energy row is exactly

\[
q^{M-s}q^s\operatorname{Tr}_{S_s}(E_sPA)
-q^{M-r}q^r\operatorname{Tr}_{S_r}(E_rAP)
=\frac{s-r}{12}q^M\operatorname{Tr}_{S_s}(PA).
\tag{19d}
\]

Here \(E_s=sI/12\). All intermediate grades and remaining propagators are kept. Summing the actual marked-cut faces of a closed mode loop cancels by \(-\sum d_i/12=0\). A coefficient of degree \(\nu\) keeps its differentiated coefficient term as well; an absolute \(q\)-derivative is not replaced by that internal cut sum. The original selected propagator still has \(q^{r+s+t-3n}\), with the actual kernel degree included.

Finally, \(E'_s=(s-n)I/12\) has the same commutator as \(E_s\), but the original node tensors satisfy

\[
\boxed{
\Gamma_N(E')-\Gamma_N(E)=-\frac n{12}\Delta_N,
\qquad
\operatorname{ev}\Gamma_N(E')-\operatorname{ev}\Gamma_N(E)
=-\frac n{12}P_N(q).
}
\tag{19e}
\]

For the three-sheet selected source the corresponding central shift is the retained \(3n\). The creator-cube endpoint and its ordinary/cyclic \(D^3-D\) contact remain as originally constructed. Equations (19b)–(19d) cancel complete commutator seams; they do not identify these absolute normalized endpoints. The original attachment remains \(q_{\mathrm{node}}=a_{\mathrm{node}}Y\), \(a_{\mathrm{node}}^2=-3\beta\), with its scale applied to each actual state and opposite dual before any paired contraction.

For an incompletely closed original endpoint there is an exact finite residual, rather than a free cap parameter. If \(v\in S_s\), \(\psi\in S_t^\vee\), and the actual word \(P:S_s\to S_t\), the current-edge cut sum is

\[
-\frac{t-s}{12}\psi(Pv).
\tag{19f}
\]

The actual endpoint cut of \(R_{v,\psi}\) contributes its negative and completes the cancellation. It cannot be added by scalar cyclicity if absent from the supplied source. For the transported original current functional \(\psi=\varphi\circ L_1^{[j]}\) and \(v=\mathbf1\), the missing endpoint term is \((j+1)\varphi(L_1^{[j]}P\mathbf1)/12\), with the original coefficient, all three propagators and node-frame factors. The [finite labelled endpoint sum](selected-polar-cech-seam.md#explicit-dual-grade-endpoint-contact) retains every \(j\) in the actual finite state window. Its separated \(1/27\) residues are included in those coefficients. This identifies the source face needed to close each such path; it does not assert that all those endpoint faces are already supplied by the unresolved point/node comparison.

## Higher dual-grade contact

The complete current-dual zero does not exhaust the selected finite source. For the next actual slot, let \(p_i\in S_2\) be true primary states and \(\varphi_i\in S_2^\vee\) be the original functionals. The [higher mixed calculation](higher-mixed-cm-period.md#original-gram-contraction-into-an-actual-state), with the eleventh-batch complete primary-descendant state reduction, gives

\[
R_{L_{-3}p}=16(11-54n)p.
\]

Consequently an actual labelled sum has the CM cap

\[
\boxed{
\sum_i\epsilon\bigl((L_{-3}p_i)_2a_{\varphi_i}\bigr)
=\frac{8}{3}(11-54n)a\,\operatorname{Tr}A,
\quad A=\sum_i p_i\otimes\varphi_i.
}
\tag{20}
\]

The trace is the literal finite trace on \(S_2\); the original Gram inverse has contracted through the original evaluation pairing. A point-dependent coefficient gives \(A(k)=\sum_i k_ip_i\otimes\varphi_i\), together with the derivative and overlap terms of (13)–(16). It does not give \(k\operatorname{Tr}A\) unless the actual coefficient is common. The [complete aggregate primitive](complete-mixed-cm-functional.md#the-same-trace-occurs-in-the-full-sphere-primitive) has exactly \(-\operatorname{Tr}(A)\mathcal B\) as its original vacuum term, with \(\mathcal B=z_2^2\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1\). Its boundary is the original sum plus the translation-current row \(t(\nu)\), where

\[
\nu=\sum_i\varphi_i\circ T\circ(p_i)_1.
\tag{21}
\]

At the critical node, a complete unmarked trace functional annihilates true weight-two primaries because \(\tau_{n,2}=(D/12)\omega\). The full coherent scalar witness marks have the same exact zero. This proves cancellation of those specified complete subrows of (20), before division by three. It does not make an independently transported \(A(k)\), its translation functional (21), or a higher dual-grade cap a commutator. No such identification is assumed.

For a fixed primary \(p\) and an actual complete marked-trace subrow, the surviving coefficients have the exact finite values

\[
r(k)=\operatorname{Tr}_{P_n}(\Delta X(k)o(p)),\qquad
\nu(k)(x)=-\operatorname{Tr}_{P_n}(\Delta X(k)(p_1x)_0).
\tag{21a}
\]

The common scalar part of the original witness cancels in both expressions. For a general original cap the aggregate functional in (21) remains. The total replacement of its primitive is (16) with the additional term \(-M_k t(\nu)\), as in [the complete mixed functional, equation (9)](complete-mixed-cm-functional.md#exact-fixed-polar-transport). Thus its vacuum and translation terms are tied to the same actual cap rather than treated as independent scalar adjustments.

## Retained current-change contact

The cofinite quotient can bound the primal state list of (16) while leaving every original cap unchanged. For a genuine original-current coefficient extension \(0\to N\to L\to Q\to0\), with the own-current envelope \(\Lambda=\Gamma/J\) acting on \(Q\), the [actual conormal transgression](conormal-insertion-transgression.md#the-actual-first-lift-action) is

\[
\tau_1:(J/J^2)\otimes_\Lambda Q\longrightarrow N/JN,
\qquad [j]\otimes q\longmapsto[j\widetilde q].
\tag{22}
\]

An actual multiplication relation \(\sum_i a_ib_i=0\) has the next image \(\sum_i a_i\otimes b_i\widetilde q\) in the retained first Tor group. Thus an ideal current with zero action on the quotient can still act on the lifted selected physical coefficient. The scalar-modulus and current parts of the original envelope ideal are both retained. Equations (22) and (16) are evaluated on their actual coefficient modules; the former is not asserted to annihilate the latter.

## Remaining total evaluation

The common fused weight-four cube cancels exactly by (3a), including its fractional scales. The common critical-node coherent marked sum cancels by (10)–(12). The complete periodic ordinary cap has no extra scalar Čech anomaly: its overlap, polar boundary and all supplied closed-return mark cuts cancel by (19b)–(19d). The two actual current-descendant primitives reduce to (17b), and their remaining marked-coevaluation Cauchy-square current has the real factor three in (17d). These are cancellations in specified complete subrows of the fixed source.

The finite remaining observations are now concrete: the point-coefficient faces (5) of the fully labelled \(\Xi_\alpha\); the mixed-circle current \(\kappa_r^{\Delta X}\) and its original dual pairing; the aggregate \(r(k),\nu(k)\) in (20)–(21a); and the unpaired endpoint commutators in (19b), with their full transported higher dual grades. The actual higher dual-grade slots outside these two channels remain in the original finite residue list. The third-tree relation and its \(\mathcal W/4\) row still require their full point/Hasse comparison, rather than an oriented quotient divided by three.

The ordinary sewn cancellation does not identify its tensor with the independent nonflat cubic-node comparison fiber. Its shifted jet-residue observations remain, as do the conormal action (22) and all higher own-current Tor terms. The absolute cylinder shift and original vacuum return in (19e) remain. Every separated cubic-torsion cap still carries \(1/27\), every holomorphic term carries its original \(\alpha^3\), and the original attachment scale is applied before paired contraction.

No relation in this note sets the complete sum of those remaining observations to zero. They retain actual mode-word and dual-functional information beyond the rank of a critical grade; none is replaced by the known scalar mark. Thus this bounded comparison does not yet cancel \(nD/4\bmod3\) or prove universal Lin–Pei divisibility. Its next required step is a source-compatible cancellation of this specified residual sum, with its absolute normalization retained.
