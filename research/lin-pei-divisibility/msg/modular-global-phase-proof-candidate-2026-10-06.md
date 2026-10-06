# Candidate global phase proof with the standard suspension normalization

Status: all candidate audits passed, followed by a completed independent saved-file review. The durable theorem is [the framed sigma comparison](../work/framed-sigma-comparison.md). This historical candidate supersedes the extra intersection correction in the first intrinsic-frame proposal: the standard derivative-normalized Spin factor makes that correction unnecessary. The completed complex theorem is unchanged.

## Definition

Fix the ordered real coordinate representation of $D$, a Spin splitting carrying the all-one word $t$ to the positive volume element, and one global String structure $\ell$. Let $U_\sigma\in E^r(BD^{\rho_D})$ be its sigma Thom class.

For $(g,h)$ put $H=\langle g,h\rangle$, and split $\rho_D|_H=F\oplus N$ into its trivial-coordinate subspace and coordinate complement. Let $f=\dim F$. The ordered original coordinates frame $F$. The partial zero section gives

\[
BH^F\xrightarrow{i}BH^{F\oplus N},\qquad
BH^F\cong\Sigma^f BH_+.
\]

Define $\Phi_{g,h}=\Xi_{g,h}(i^*U_\sigma)\in E^{r-f}$, using the usual character point $(C_2)^2\to H$. This is a pullback of the fixed Thom class along a genuine map. In particular it remains defined if the full Euler class is zero. At the character point, the normal Euler factors are units, so $\Phi_{g,h}$ is nonzero.

Use the same invariant differential convention as the spectral sigma orientation. With $y=e^{2\pi iz}$, its derivative-normalized odd factor is

\[
f_\sigma(z)=(y^{1/2}-y^{-1/2})
\prod_{m>0}\frac{(1-q^my)(1-q^my^{-1})}{(1-q^m)^2}
=i\theta_1(z)/\eta^3.
\tag{1}
\]

Its derivative is one in the coordinate $2\pi iz$ at zero. Oppositely signing the invariant differential changes (1) by minus one; all normal complex dimensions below are even, so this does not change the resulting sign.

For the real character multiplicities $m_{ab}$ of $H$, write $q_{ab}=m_{ab}/2$. Each $q_{ab}$ is even. Let $\mathcal M_{g,h}$ be the product of the nonzero theta magnitudes: $(\theta_2/\eta^3)^{q_{10}}(\theta_4/\eta^3)^{q_{01}}(\theta_3/\eta^3)^{q_{11}}$, in the fixed grading/differential convention. The trivial block contributes its derivative frame, equal to one. The local calculation below shows that $\Phi_{g,h}/\mathcal M_{g,h}$ is a sign. Define its exponent as $P(g,h)$ and put

\[
T_\beta(u)=P(t+\beta,t+u).
\tag{2}
\]

The magnitudes may be regarded on the common theta/Hodge cover used to write the standard scalar factors; the spectral class and its partial zero-section map are defined first. The local algebraic cubical calculation proves the ratio is the constant sign, rather than inferring a spectral identity from analytic continuation.

## Local calculation with fixed geometric data

For $K\supset\langle t,g,h\rangle$ of rank at most four, choose the matched complex description of the restriction of the **same** global Spin/String bundle, using the proved complex restriction theorem. Order the coordinates by equal-character planes, and write its complex cube phase as $k_K(g,h)$, including the alternating torsion form that identifies its specified lift with $\ell|_{BK}$. The passed cubical recipe computes the restriction of the actual Thom class in this description.

At the partial zero section, the cube exponential cancels the theta half-period exponential exactly as in the full Euler calculation. The constants from (1) and the half-period $01$ values multiply to

\[
i^{N-q_{00}}i^{q_{01}}=1,
\tag{3}
\]

because $8\mid N$ and $q_{00}+q_{01}$ is the complex sign weight of $\beta=t+g$, hence is divisible by four, while $q_{01}$ is even. Thus in the induced paired real frame the partial-zero sign is exactly $k_K(g,h)$, including zero Euler pairs. There is no $|\beta u|/4$ correction in this convention.

For a useful diagnostic, a rank-sixteen restriction with all four complex multiplicities equal to two has $i^{N-q_{00}}=i^6=-1$ and $i^{q_{01}}=i^2=-1$; the two signs cancel. Omitting the first factor would incorrectly add the intersection correction.

## Ordered-frame transition

To express this local complex calculation in the original coordinate order, let $\pi$ be the pairing permutation, and let $\gamma$ select one original coordinate from every plane whose complex structure was reversed in matching the prescribed real orientation and Spin splitting. The fixed subspace at $(t+\beta,t+u)$ is precisely the real coordinate subspace with support $\beta u$.

The determinant of the permutation on that subspace is $(-1)^{q_\pi(\beta u)}$. Each reversed plane contributes minus one exactly when it lies in that subspace. Therefore the local expression for the intrinsically defined (2) is

\[
T_\beta(u)
=k_K(t+\beta,t+u)+q_\pi(\beta u)+\eta_\gamma(\beta,u),
\qquad
\eta_\gamma(\beta,u)=\gamma\cdot(\beta u).
\tag{4}
\]

This transition concerns the actual partial Thom pullback and its suspension frame. Its nontrivial part is handled by the natural zero-section map; no equality of scalar Euler values at zero is being used. Different complex descriptions compute the same $\Phi$ because their underlying real Spin/String data are identified before the computation.

## One global vacuum correction

The vacuum values $T_0(u)=P(t,t+u)$ have no fixed block, so their frame correction in (4) is zero. On $\langle t,u,v\rangle$, the complex laws prove that $u\mapsto T_0(u)$ is linear and vanishes at $t$. These local tests therefore prove one global linear functional $\lambda$ on $D$ with $\lambda(t)=0$.

Choose a global alternating form $A$ with $A(t,u)=\lambda(u)$ and change the global String structure by its torsion class. The change-of-lift theorem acts on the Thom class before the partial zero section, so it also multiplies every $\Phi_{g,h}$ by $(-1)^{A(g,h)}$. This normalizes all vacuum values at once. For every local complex description of the new fixed structure, $k_K(t,x)=k_K(x,t)=0$ and the affine shift becomes $k_K(t+\beta,t+u)=k_K(\beta,u)$.

## Finite law

Choose $K=\langle t,\beta,u,v\rangle$ for row polarization. The paired complex law is $\partial_u k_K(\beta;u,v)=E_{\rm pair}(\beta u,\beta v)$. The quadratic correction satisfies

\[
\partial_u q_\pi(\beta u)
=E_{\rm orig}(\beta u,\beta v)+E_{\rm pair}(\beta u,\beta v),
\]

and $\eta_\gamma$ is bilinear. Hence (4) gives the original ordered Clifford row law.

For fusion choose $K=\langle t,\beta,\delta,u\rangle$. The paired $k_K$ is linear in its first input and its overlap correction is zero. The polarization of $q_\pi$ in the first input contributes $E_{\rm orig}(\beta u,\delta u)+E_{\rm pair}(\beta u,\delta u)$. In the paired model, $E_{\rm pair}(\beta u,\delta u)=|\beta\delta u|/2$. Thus

\[
T_{\beta+\delta}(u)
=T_\beta(u)+T_\delta(u)
+E_{\rm orig}(\beta u,\delta u)+|\beta\delta u|/2.
\]

For the integral-weight condition, restrict to $\langle t,\beta\rangle$ and take $u=t+\beta$. Both frame corrections vanish since $\beta(t+\beta)=0$, and the local complex condition gives $|\beta|/8+T_\beta(t+\beta)=0$. The normalized vacuum row was already proved. Also $T_\beta(0)=0$ follows locally, since there is no fixed block and $k_K(t+\beta,t)=0$.

These are exactly the complete actual Clifford laws. If every construction and transition above passes, the frozen realization theorem supplies an actual singular section with the global sigma signs. The already proved relative-family correction then reaches any specified actual extension, and the trace normalization gives the general framed reference equality. This final promotion remains pending the independent real Thom-frame and normalization audits.
