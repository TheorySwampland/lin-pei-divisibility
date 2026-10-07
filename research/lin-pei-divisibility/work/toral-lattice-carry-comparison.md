# Toral lattice carry comparison

Status: proof complete and frozen. Complete author readback and the research lead's sole independent whole-proof review both passed. This note extends the local operator comparison to every prime; the [odd-order proof](toral-lattice-operator-comparison.md) remains frozen.

## Result

Put \(N=24n\), \(D=D_N\), \(L=D_N^+\), and \(B=V_L\). Normalize the vector-Cartan form by \(\langle x,y\rangle=\sum_i x_i y_i\). The Spin torus is \(T=\mathbb R^N/D\), and its basic class \(\lambda\) has quadratic polynomial \(\langle x,x\rangle/2\).

Let \(A\leq T\) be any finite subgroup. Choose representatives \(v_g\in D\otimes\mathbb Q\), with \(v_1=0\), and set
\[
s_g=-v_g,\qquad
c(g,h)=v_g+v_h-v_{gh},\qquad
d(g,h)=s_g+s_h-s_{gh}=-c(g,h)\in D.
\tag{1}
\]
There is no parity restriction on these carries. Let \(M_g=\Delta_{-v_g}B\), retaining its label \(g\) even when the action of \(A\) on \(B\) is ineffective.

Choose an integral bilinear form \(J:L\times L\to\mathbb Z\) with \(J+J^t=\langle\ ,\ \rangle\), and put \(\epsilon(r,t)=e^{\pi iJ(r,t)}\) on rational charges. The construction below gives actual fusion maps whose right-to-left associator is
\[
\alpha_{\mathrm{carry}}(g,h,k)
=e^{\pi i\langle s_g,d(h,k)\rangle}
\frac{\epsilon(d(g,h),d(gh,k))}
     {\epsilon(d(h,k),d(g,hk))}.
\tag{2}
\]
Its exponential Bockstein is \(+\lambda|_A\). This is also the literal cochain of the basic Spin path gerbe in its lattice carry-lift frame, with the composition and loop-cocycle conventions specified below.

The canonical commuting carry frame corresponds to the actual operator
\[
U_g(h)=C_g(h)
=e^{-\pi i\langle v_g,v_h\rangle}K_g(h),
\qquad
C_g(g)=e^{-2\pi iL_0^g},
\tag{3}
\]
where \(K_g(h)\) is the honest action of \(h\) on the underlying Li module. In particular this comparison includes its marked rotation, spinor fields, and ineffective positive-volume kernel. It applies when \(\lambda|_A\ne0\).

## Charge lattice and extension

Set
\[
Q=L+\sum_{g\in A}\mathbb Zs_g,\qquad
K=\{\ell\in L:\langle\ell,s_g\rangle\in\mathbb Z
\text{ for every }g\in A\}.
\tag{4}
\]
These are full-rank lattices, \(K\) is even, \(Q\subseteq K^*\), and \(B^A=V_K\). The last assertion follows from the torus character on each lattice exponential; all Heisenberg oscillators are torus-invariant. If \(A_0\) is the kernel of the action on \(B\), then \(Q/L\cong A/A_0\). The fine grading used for ordinary lattice-module intertwiners is \(Q/K\).

One may prescribe the original bimultiplicative lattice sign cocycle \(\epsilon_L\), provided its commutator is \((-1)^{\langle\ell,\ell'\rangle}\) and its diagonal is \((-1)^{\langle\ell,\ell\rangle/2}\). In a basis of \(L\), choose \(J_{ii}=\langle e_i,e_i\rangle/2\), choose each \(J_{ij}\) for \(i<j\) with the parity specified by \(\epsilon_L(e_i,e_j)\), and set \(J_{ji}=\langle e_i,e_j\rangle-J_{ij}\). Then
\[
\epsilon(r,t)=e^{\pi iJ(r,t)},\qquad
\kappa(r,t)=\frac{\epsilon(r,t)}{\epsilon(t,r)},\qquad
\epsilon(r,r)=e^{\pi i\langle r,r\rangle/2}
\tag{5}
\]
is a bimultiplicative extension to \(Q\), obtained by rationally extending \(J\). Its restriction to \(L\) is exactly \(\epsilon_L\). Its values have finite order because \(Q/L\) is finite. It includes every electric sign on the spinor coset of \(L\).

The stronger condition \(\kappa(k,r)=(-1)^{\langle k,r\rangle}\) for all \(k\in K,r\in Q\) is neither assumed nor generally possible. If \(a\in D\) is a root and \(s=a/2\), then \(a\in K\) for \(Q=L+\mathbb Zs\), but \(\kappa(a,s)=\kappa(2s,s)=1\), whereas \((-1)^{\langle a,s\rangle}=-1\). The same obstruction is explicitly discussed in Dong–Lepowsky, Remark 12.14. Their construction needs the lattice commutator only on \(K\times K\).

## Actual field and fusion

Use the charged Fock spaces \(\mathcal F_r\) and fields
\[
Y_\epsilon(e^r,z)
=E^-(r,z)E^+(r,z)e_rz^{r(0)},\qquad
e_re_t=\epsilon(r,t)e_{r+t}.
\tag{6}
\]
The construction and Heisenberg contraction identities are those of [Bakalov–Kac, Proposition 5.1 and Section 3.4](https://arxiv.org/html/math/0602072#S5.SS1). Its restriction to \(L\) is the actual VOA \(B\). Identify the usual underlying vector space of \(M_g\) with \(\bigoplus_{p\in L}\mathcal F_{p+s_g}\) by
\[
\mathcal J_s(e^p)=\epsilon(p,s)e^{p+s}.
\tag{7}
\]
Bimultiplicativity verifies this equality for each electric field. The map is the identity on oscillator factors. In these coordinates,
\[
K_g(h)e^{p+s_g}=e^{-2\pi i\langle s_h,p\rangle}e^{p+s_g},
\qquad
L_0^g=L_0-(v_g)_0+\tfrac12\langle v_g,v_g\rangle.
\tag{8}
\]

For a charge \(t\), define
\[
D_g(t)=e^{-\pi i\langle s_g,t\rangle}\kappa(t,s_g),
\qquad
\gamma(g,h)=\frac{e^{\pi i\langle s_g,s_h\rangle}}{\epsilon(s_h,s_g)},
\qquad
\mathcal Y^{\mathrm{mag}}_{g,h}(u,z)=\gamma(g,h)Y_\epsilon(u,z)D_g.
\tag{9}
\]
The right restriction is to \(M_h\). Its complete charged coefficient is
\[
\begin{aligned}
\mathcal Y^{\mathrm{mag}}_{g,h}(e^{p+s_g},z)e^{q+s_h}
&=E_{g,h}(p,q)\,z^{\langle p+s_g,q+s_h\rangle}
E^-(p+s_g,z)e^{p+q+s_g+s_h},\\
E_{g,h}(p,q)
&=e^{-\pi i\langle s_g,q\rangle}
\epsilon(p,q)\epsilon(p,s_h)\epsilon(q,s_g).
\end{aligned}
\tag{10}
\]
No magnetic or carry value of \(\epsilon\) has been discarded. In particular the magnetic coefficient is one, and its output is the specified carry state \(e^{s_{gh}+d(g,h)}\).

These are actual full-\(B\) intertwiners. Here is the check that permits even index. [Dong–Lepowsky, Chapter 12, equation (12.3) and Proposition 12.2](https://www.researchgate.net/profile/Chongying-Dong/publication/240016298_Generalized_Vertex_Algebras_and_Relative_Vertex_Operators/links/55314f360cf20ea0a071a86f/Generalized-Vertex-Algebras-and-Relative-Vertex-Operators.pdf#page=109) require \(Q\subseteq K^*\) and the commutator identity on \(K\times K\); they do not require it on \(K\times Q\). Their fine intertwiner has correction \(D^+_i(t)=e^{\pi i\langle s_i,t\rangle}\kappa(t,s_i)\). For a fine component \(s_i=s_g+p_i\), \(p_i\in L\), one has
\[
\frac{D_g(t)}{D^+_i(t)}
=e^{-\pi i\langle2s_g+p_i,t\rangle}\kappa(t,-p_i).
\tag{11}
\]
Under \(t\mapsto t+k\), \(k\in K\), this ratio changes by
\(e^{-2\pi i\langle s_g,k\rangle}e^{-\pi i\langle p_i,k\rangle}\kappa(k,-p_i)=1\).
Only \(p_i,k\in L\) are used for the commutator cancellation. Thus every fine restriction is a nonzero scalar multiple of an actual \(V_K\)-intertwiner.

For an electric charge \(\ell\in L\), \(r=p+s_g\), the full-field exchange ratio is
\[
\frac{D_g(t)}{D_g(t+\ell)}\kappa(\ell,r)
=e^{\pi i\langle\ell,r\rangle}.
\tag{12}
\]
This cancels the lower-half-plane branch in [CKM, Theorem 3.44, equation (3.24)](https://arxiv.org/pdf/1705.05017#page=73), whose \(l_{-1/2}(z_1-z_2)\), for real \(z_2>z_1>0\), is \(\log(z_2-z_1)-\pi i\). Its product–iterate condition follows from the cocycle identity of \(\epsilon\). Heisenberg contractions prove the same identities on all oscillator descendants. These checks include electric spinor charges, so the relative tensor-product criterion supplies the claimed \(B\)-fusion maps \(m^{\mathrm{mag}}_{g,h}\). They are nonzero maps between invertible sectors, hence isomorphisms. The right unit uses \(-\pi i\), as in [McRae, Section 4.2 after Remark 4.16](https://arxiv.org/html/1910.13226v2#S4.SS2).

## Associator and integral class

Fix the right-to-left associator convention
\[
m_{gh,k}(m_{g,h}\boxtimes1)\mathcal A_{g,h,k}
=\alpha(g,h,k)m_{g,hk}(1\boxtimes m_{h,k}).
\tag{13}
\]
Thus \(\alpha\) is iterate divided by product, and \(m\mapsto\beta m\) changes it to \(\alpha/(\delta\beta)\), with the usual inhomogeneous coboundary.

Before multiplying by \(\gamma\), the iterate-to-product ratio is
\[
\frac{D_{gh}(u)}{D_g(u)D_h(u)}
=e^{\pi i\langle d(g,h),s_k\rangle}\kappa(s_k,-d(g,h)),
\qquad u\in L+s_k.
\tag{14}
\]
The electric part cancels by the commutator on \(L\times L\). Computing \(\delta\gamma\) and retaining the remaining \(\kappa\) gives
\[
\alpha_{\mathrm{mag}}(g,h,k)
=e^{\pi i\langle s_g,d(h,k)\rangle}
\frac{\epsilon(d(g,h),s_k)}{\epsilon(d(h,k),s_g)}.
\tag{15}
\]
In particular the odd-order expression alone is generally not a cocycle at two.

This formula fixes the full class integrally. Define
\[
\alpha_J(g,h,k)=e^{2\pi iJ(s_g,d(h,k))},
\qquad
\eta(g,h)=e^{\pi iJ(s_g,s_h)}.
\tag{16}
\]
Then \(\alpha_{\mathrm{mag}}=\alpha_J\,\delta\eta\). Indeed
\(\delta J(s_g,s_h)=J(d(g,h),s_k)-J(s_g,d(h,k))\).
The real logarithm of \(\alpha_J\) has coboundary
\[
\delta[J(s_g,d(h,k))](g,h,k,l)
=J(d(g,h),d(k,l))\in\mathbb Z.
\tag{17}
\]
This represents the polynomial \(J(x,x)=\langle x,x\rangle/2\) on the cocharacter lattice \(D\). Hence the exponential Bockstein is \(+\lambda|_A\), with its sign fixed in convention (13). No cyclic detection or division by two in group cohomology is used.

## Loop lift and carry normalization

The actual lattice translation on the underlying vector space of \(B\) is right multiplication:
\[
T_a e^p=\epsilon(p,a)e^{p+a},
\qquad
T_aT_b=\epsilon(b,a)T_{a+b},
\qquad a,b\in D.
\tag{18}
\]
It acts identically on nonzero Heisenberg modes and shifts the zero modes. Direct substitution in the fields proves
\(T_aY(e^\ell,z)T_a^{-1}=z^{-\langle a,\ell\rangle}Y(e^\ell,z)\)
for every \(\ell\in L\), including spinor charges. Thus its loop-lift cocycle is \(\sigma_{\mathrm{loop}}(a,b)=\epsilon(b,a)\), the transpose of the charge-lattice cocycle. The [Spin loop-centralizer calculation](spin-loop-centralizer.md) identifies these lifts with the actual basic loop action on both affine summands; the present proof uses only their toral restriction.

In the Fock coordinates (7), the exact transport between logarithms is
\[
\mathcal J_sT_d\mathcal J_{s+d}^{-1}
=\epsilon(d,s)\,\operatorname{id}
\quad\text{on the common charge coset }L+s=L+s+d.
\tag{19}
\]
For a charge \(p+s+d\), its coefficient is
\(\epsilon(p,d)\epsilon(p+d,s)/\epsilon(p,s+d)=\epsilon(d,s)\).
This explains why the transpose in (18) and the order of the two arguments in (19) must both be retained.

Use the raw carry-lift normalization
\[
\beta(g,h)=\epsilon(d(g,h),s_{gh}),
\qquad
m^{\mathrm{carry}}_{g,h}=\beta(g,h)m^{\mathrm{mag}}_{g,h}.
\tag{20}
\]
Equation (19) says that this is exactly the normalization by the actual lift \(T_{d(g,h)}\), rather than a chosen scalar on a carry-free vacuum. As \(A\) is abelian, \(\beta(g,h)=\beta(h,g)\).

The direct bilinear calculation is
\[
\begin{aligned}
\delta[J(d(g,h),s_{gh})]
={}&-J(d(h,k),s_g)+J(d(h,k),d(g,hk))\\
&+J(d(g,h),s_k)-J(d(g,h),d(gh,k)).
\end{aligned}
\tag{21}
\]
Dividing (15) by \(\delta\beta\) gives precisely (2).

For comparison with the geometric gerbe, restrict its path model to linear toral paths \(p_v(t)=e^{2\pi i\rho(t)v}\), with a fixed endpoint-flat parametrization. Its lattice lift group has cocycle \(\sigma_{\mathrm{loop}}=\epsilon^t\), and the path \(p_v\) acts on a lift of the lattice loop \(a\) by \(e^{\pi i\langle v,a\rangle}\). These are [Ganter, equation (7.1), Lemma 7.1, and Lemma 7.5](https://sigma-journal.com/2018/014/sigma18-014.pdf#page=14), using the integral polarization \(J^t|_D\). The half is \(\int_0^1\rho\rho'\,dt=1/2\); it is not an assertion that \(\langle\ ,\ \rangle/2\) is integral as a bilinear form on \(D\).

An arrow \(n:p\to\partial(n)p\) composes by \(n_2\circ n_1=n_2n_1\). The negative-carry arrow \(\mu_{g,h}:p_{v_g}p_{v_h}\to p_{v_{gh}}\) is a lift of \(d(g,h)=-c(g,h)\). In the left fusion order the lift product is
\(\widehat{d(gh,k)}\,\widehat{d(g,h)}\),
and in the right order it is
\(\widehat{d(g,hk)}\,\mathsf A_{p_{v_g}}(\widehat{d(h,k)})\).
Their ratio is
\[
\frac{\sigma_{\mathrm{loop}}(d(gh,k),d(g,h))}
{\sigma_{\mathrm{loop}}(d(g,hk),d(h,k))
 e^{\pi i\langle v_g,d(h,k)\rangle}}
=\alpha_{\mathrm{carry}}(g,h,k).
\tag{22}
\]
Thus \(p_{v_g}\mapsto M_g\), \(\mu_{g,h}\mapsto m^{\mathrm{carry}}_{g,h}\) gives a band-preserving monoidal comparison with the actual basic Spin gerbe on \(A\). The positive class is independently calibrated by (16)–(17); the left-to-right associator has the inverse coefficient. This avoids inferring a variance convention from the word “basic.”

## Commuting insertion and rotation

The crossed braiding uses the \(+\pi i\) branch in McRae's convention. Define its fusion-induced implementer by
\[
(U_g(h)\boxtimes1)\mathcal R_{M_h,M_g}
=(m_{g,h})^{-1}m_{h,g}.
\tag{23}
\]
The pullback is \(T_h(M,Y)=(M,Y\circ(h^{-1}\otimes1))\), so this implementer conjugates \(Y(v)\) to \(Y(hv)\).

Put \(b_g(h)=e^{-\pi i\langle s_g,s_h\rangle}\). The full charged-field equality required by that braiding is
\[
E_{h,g}(q,p)
=b_g(h)e^{-2\pi i\langle s_h,p\rangle}
 e^{\pi i\langle p+s_g,q+s_h\rangle}E_{g,h}(p,q).
\tag{24}
\]
After substituting (10), the exponential is \(e^{\pi i\langle p,q\rangle-\pi i\langle s_h,p\rangle}\), and the only needed interchange is
\(\epsilon(p,q)=(-1)^{\langle p,q\rangle}\epsilon(q,p)\).
The other electric factors are identical. The translated half-turn identity for the Heisenberg oscillators gives the equality on every state. Hence the magnetic normalization has \(U_g(h)=b_g(h)K_g(h)\). The carry normalization has the same operator because the fusion change (20) is symmetric.

Geometrically, the paths for \(g,h\in A\) commute pointwise, and their two negative carries are equal. Their arrow lines therefore have a canonical evaluation frame. The two maps in (23), normalized by (20), have the same magnetic coefficient \(\beta(g,h)\), the same charge state, and the same raw carry lift by (19). Consequently the monoidal comparison just constructed carries that geometric frame to this particular operator, including when a trace vanishes.

For \(\tau_g\alpha(h,k)=\alpha(g,h,k)\alpha(h,k,g)/\alpha(h,g,k)\), equations (15) and (20) give
\[
\tau_g\alpha_{\mathrm{carry}}(h,k)
=e^{\pi i\langle s_g,d(h,k)\rangle},
\qquad
\delta b_g(h,k)=(\tau_g\alpha_{\mathrm{carry}}(h,k))^{-1}.
\tag{25}
\]
Indeed the extra \(\epsilon\) factors cancel in the transgression of (15), and a symmetric fusion change has trivial transgressed coboundary. The honest \(K_g\)'s then prove the projective multiplication directly. Finally (8), the integral grading of \(B\), and \(K_g(g)=e^{2\pi i(v_g)_0}\) prove (3). Since the central charge is \(24n\), replacing \(L_0^g\) by \(L_0^g-c/24\) introduces no extra rotation phase.

## Ineffective label and two-primary check

The action on \(B\) factors through \(\mathbb R^N/L\): a torus element acts trivially precisely when its logarithm belongs to \(L=L^*\). Thus the kernel in the Spin torus is \(L/D\cong C_2\), generated by the positive-volume element with logarithm \(u=(1/2,\ldots,1/2)\). The construction retains distinct \(A\)-labelled copies of a module when their underlying automorphisms agree. Equivalently, it pulls back the actual crossed category of the image \(A/A_0\), with its labelled fusion and pullback action. Every formula above is valid for those labels; none used \(Q/L=A\).

There is also no class conflict at this kernel: \(J\) is integral on the larger cocharacter lattice \(L\), so \(\lambda|_T\) is the pullback of the same quadratic class on \(\mathbb R^N/L\). For the kernel subgroup alone, choose \(s_\omega=u\). Then \(\langle u,u\rangle=6n\), \(d(\omega,\omega)=2u\), and
\[
\alpha_{\mathrm{carry}}(\omega,\omega,\omega)=e^{12\pi in}=1,
\qquad
b_\omega(\omega)=e^{-6\pi in}=1,
\qquad K_\omega(\omega)=1.
\tag{26}
\]
The shifted module is an ordinary copy of \(B\), and its marked rotation is one. Mixed pairs with this kernel are retained by the general formulas, without selecting an independent trivialization of its row.

The carry signs in (2) are necessary. Let \(a,b\in D\) be adjacent roots, with squared norms two and \(\langle a,b\rangle=-1\), and choose \(J(a,a)=J(b,b)=1\), \(J(a,b)=0\), \(J(b,a)=-1\). On the subgroup \(C_2^2\) represented by \(s_{(i,j)}=(ia+jb)/2\), take \(g=(0,1)\), \(h=(1,1)\), \(k=(1,0)\). The first factor of (2) is \(-i\); its carry ratio is \(-1\); the correct associator is \(+i\). Exact rational arithmetic on all triples and quadruples of this subgroup verifies (20)–(21), the cocycle identity for (2), and (25). This check supplements the general identities above.

## Scope and review

The theorem is local to a chosen Spin torus and permits any finite subgroup of that torus. It does not construct a conjugation-natural logarithm at two, a nonabelian anomaly comparison, or a spectral character formula at two. Those remain separate from this actual toral fusion calculation and the [Spin loop-centralizer construction](spin-loop-centralizer.md).

If another comparison of the same two anomaly gerbes is given on \(A\), its difference from this one is represented by an ordinary normalized two-cocycle. Its operator ratio is \(\beta'(h,g)/\beta'(g,h)\), an alternating bicharacter with diagonal one. This is an operator statement, not a quotient of traces.

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof and all twenty-six numbered displays, including the general cocycle extension, fine-lattice hypotheses, full spinor-field identities, both associator normalizations, the positive Bockstein, the transposed loop cocycle and Li transport, the exact carry-frame comparison, the marked rotation, and the ineffective labels. The reviewer independently checked the cited Dong–Lepowsky and Ganter statements and requested no mathematical correction. The source helper's check of the general cocycle extension and the exact Dong–Lepowsky hypotheses was supporting work, not a second whole-proof review. The author read back the final metadata and review changes. This note is frozen; no index or canonical result is changed by it.
