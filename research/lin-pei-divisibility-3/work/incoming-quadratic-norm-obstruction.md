# The original dual forces a quadratic norm obstruction

Research date: 2026-10-28. Author derivation awaiting review. The full incoming OPE family forces an original critical-dual coefficient whose physical norm is nonintegral. Consequently the strict multiplication-two quadratic map cannot be extended to every original dual endpoint while retaining its prescribed physical diagonal value. This obstruction is forced by the actual refined seed; it does not require a VOA family calculation or an assumed nonzero Gram entry.

The [entry](../ENTRY.md) was reread in full. The all-weight [incoming OPE transport](exchange-casimir-current-transport.md), [actual product-current map](quadratic-exchange-current-map.md), and [strict secondary span](secondary-physical-quadratic-comparison.md) are inputs in their stated scopes. This is a new obstruction to extending that span with a uniform multiplication-two source. It does not rule out a comparison retaining the original higher conductor, full creator source, and its current correction.

## The retained seed and physical source

Work over the original dyadic DVR \(R\), with fraction field \(K\), on the odd-\(n\) branch. Use the same simultaneous refined seed as in [the relative quadratic evaluator](relative-quadratic-evaluator.md#an-actual-ideal-retaining-the-odd-vacuum):
\[
B(S_h,S_h)\subset12R\qquad(h>0),\qquad
I_{\mathrm v}=2R\mathbf1\oplus S_{>0}.
\tag{1}
\]
The original conformal norm remains \(B(\omega,\omega)=12n\). Put
\[
P=S_n,\qquad
\mathcal N=S+\langle P^\#\rangle_{\mathrm{modes,Hasse,coordinate}}.
\tag{2}
\]
Assume \(P\ne0\). This holds on the residual \(D=2d\), odd-\(d\) branch, and for positive critical dimension generally. If \(P=0\), the witness below is absent; no assertion is made for an empty original critical source.

The complete incoming family has
\[
\Psi_h(\varphi,\mathbf1)=L_1^{[n-h]}\varphi^\#,
\qquad
\boxed{\Psi_n(\varphi,\mathbf1)=\varphi^\#.}
\tag{3}
\]
Thus the original critical dual, not merely its weight-two projection, is a required coefficient module.

The physical product target retains
\[
\mathcal U_L=[L/4S\xrightarrow{12}L/24S],
\qquad
\mathcal U_\Lambda=[\Lambda/4R\xrightarrow{12}\Lambda/24R],
\tag{4}
\]
with the actual two-ended physical cap. Its secondary observation has
\[
H_1(\mathcal U_\Lambda)=2R/4R,
\qquad
\ell_{\mathrm{phys}}(u)=\frac{nu}{4}\pmod R.
\tag{5}
\]
Neither \(4S\) nor \(24S\) is saturated inside the fractional output module.

## A finite original-dual witness is forced

Choose any original basis \(u_1,\ldots,u_D\) of \(P\), its original functional dual \(\varphi_i\), and its physical dual \(u^i=\varphi_i^\#\). Let
\[
G=(B(u_i,u_j)),\qquad A=G^{-1}=(B(u^i,u^j)).
\]
By (1), \(G\in4\operatorname{Mat}_D(R)\). There is an actual state in the finite set
\[
\boxed{
\mathcal W=\{u^i:1\le i\le D\}
\cup\{u^i+u^j:1\le i<j\le D\}
}
\tag{6}
\]
whose norm is nonintegral:
\[
\boxed{B(x,x)\notin R\quad\text{for some }x\in\mathcal W.}
\tag{7}
\]

Indeed, if every displayed norm were integral, then \(A_{ii}\in R\), and
\[
2A_{ij}=B(u^i+u^j,u^i+u^j)-A_{ii}-A_{jj}\in R.
\]
Therefore \(2A\) would be integral. But then
\[
I=GA\in 2\operatorname{Mat}_D(R),
\]
contradicting \(D>0\). This argument is valid over a ramified dyadic DVR: it uses the actual ideals \(2R\) and \(4R\), not a residue-field Frobenius identification.

The existence statement is independent of the chosen frame, although the finite witness list (6) is a convenient way to exhibit one from the original Gram matrix. It uses no replacement perfect lattice. The witness lies in the given \(P^\#\), so it has the same original critical conductor as every other coefficient in (3).

The witness is already present in a literal creator. If \(x=u^i\), take \(\varphi_x=\varphi_i\); if \(x=u^i+u^j\), take \(\varphi_x=\varphi_i+\varphi_j\). In both cases \(\varphi_x(u_i)=1\), and
\[
h_x=[u_i;-1;\varphi_x;\mathbf1]
\]
is an original primal-current chain with
\[
dh_x=\varphi_x\otimes u_i-\varphi_0\otimes\mathbf1.
\tag{8}
\]
Its coefficient slot \(\varphi_x\otimes\mathbf1\) has the exact all-weight image (3), including \(x\) at weight \(n\). The current is \(u_i\in S\); the nonprimal state \(x\) has not been used as a current. All lower divided descendants in (3) remain part of the same family.

There is also a direct multiplication-two landing failure for this witness. If \(2x\in P\), then
\[
4B(x,x)=B(2x,2x)\in4R,
\]
contradicting (7). Hence
\[
\boxed{2x\notin I_{\mathrm v}.}
\tag{9}
\]
This is an actual source coefficient obstruction, before any higher-current homotopy is considered.

## The physical diagonal cannot have a uniform two-torsion source

For a free coefficient module \(M\), the normalized divided square of
\(K_2(M)=[M\xrightarrow2M]\) has
\[
C_0=\Gamma^2M,\quad
C_1=(M\otimes M)\oplus\Gamma^2M,\quad
C_2=M\otimes M,
\]
\[
d_1(v\otimes w)=2(v\cdot w),\quad
d_1\gamma_2(w)=4\gamma_2(w),\quad
d_2(v\otimes w)=(2v\otimes w,-v\cdot w).
\tag{10}
\]
The diagonal cycle is
\[
\kappa(v)=v\otimes v-\gamma_2(v),
\qquad d_2(v\otimes v)=2\kappa(v).
\tag{11}
\]
Thus its homology class is killed by two. The same relation holds for its image in any derived current target, regardless of additional higher Tor groups.

For the original witness (7), however,
\[
q(x)=\frac n2B(x,x)\pmod R
\]
satisfies
\[
\boxed{2q(x)=nB(x,x)\ne0\quad\text{in }K/R,}
\tag{12}
\]
because the odd integer \(n\) is a unit in \(R\). Therefore there is no chain map from \(L\Gamma^2K_2(\mathcal N)\) to the retained physical relative product cone whose diagonal observation is
\[
\ell_{\mathrm{phys}}F_*\kappa(v)=\frac n2B(v,v)\pmod R
\quad\text{for every original }v\in\mathcal N.
\tag{13}
\]
It is enough to restrict such a proposed map to the free rank-one source generated by the actual \(x\). Equation (11) would make the left side of (13) killed by two, contradicting (12). This remains an obstruction if mixed Tor classes, full current degrees, or additional actual product fields are retained: none changes the source boundary in (11).

The existing strict map on \(M_D\) is unaffected. It uses \(B(M_D,M_D)\subset R\), and its marked vacuum and stress values remain \(n/2\) and \(n^2D^2/24\). The impossible operation is the uniform extension of that same physical diagonal prescription to all original dual endpoints using multiplication two.

## The doubled product has a definite nonzero cap defect

The previously retained degree-zero norm obstruction on the enlarged product source is
\[
\widehat\pi(2F_0)(\gamma_2x)
=24B(x,x)\pmod{24R}.
\tag{14}
\]
For the finite original witness (7), (14) is nonzero. The scalar belongs to \(\Lambda\), since it is the actual constant cap of the opposite product field in \(L\). In the characteristic-zero fraction field,
\[
24B(x,x)\in24R\quad\Longleftrightarrow\quad B(x,x)\in R.
\]
Thus \(2F\) does not factor through the actual cap kernel on this all-weight source. The defect is now forced, rather than conditional on a future Gram calculation.

This does not say that the full opposite product field is zero or scalar. The whole field \(\mathscr B(x,x;z)\), its original conductor, every current action, and its opposite physical endpoint remain. The cap detects one nonzero obstruction to the proposed factorization; it does not replace those data.

## An explicit mixed creator test on the smaller module

There is also a direct mixed test, communicated by the parent incoming comparison. Put
\[
a_i=\Phi(E_{ii}),\qquad
\tau=\frac D{12}\omega,\qquad D=2d.
\]
The actual stress zero mode gives
\[
B(a_i,\omega)=\operatorname{Tr}(E_{ii}L_0|_{P})=n,
\]
so
\[
\boxed{B(a_i,\tau)=\frac{nD}{12}=\frac{nd}{6}.}
\tag{15}
\]
When \(n,d\) are odd, \(2B(a_i,\tau)=nd/3\) is a dyadic unit. Therefore the literal symmetric opposite field
\[
X(a_i,\tau)=\mathbf1\otimes
\bigl(\mathscr B(a_i,\tau;z)+\mathscr B(\tau,a_i;z)\bigr)
\]
has cap outside \(2R\). The strict relative cycle \(E(X)=(X,-12X)\) from the selected-module construction is not defined for this mixed input: its second component fails the actual cap-kernel condition. This obstruction already uses \(a_i\in N\) and \(\tau\in M_D\), before the full critical dual is adjoined.

The exact mixed Tor qualification is important. In the complex (10),
\[
\boxed{
\kappa(v+w)-\kappa(v)-\kappa(w)
=d_2(v\otimes w)+(w\otimes v-v\otimes w).
}
\tag{16}
\]
The strict symmetric-field map kills the last mixed cycle. Extending that prescription would therefore require the polarization \(nB(v,w)\) to be integral. Equation (15) violates that requirement on the residual branch.

A different comparison could retain a nonzero image for this mixed Tor cycle. Here \(nB(a_i,\tau)=n^2d/6\pmod R\) has order two, so the mixed calculation alone does not prohibit every possible map. In contrast, the diagonal witness (12) prohibits every uniform multiplication-two extension satisfying (13), independently of its choice on mixed Tor.

## The original higher conductor gives the correct degree

For the witness \(x\), let \(c_x\) generate its actual denominator ideal
\[
\{c\in R:cx\in P\}=c_xR.
\]
Equation (9) says \(2\notin c_xR\), hence \(c_x\in2R\) and its valuation is strictly larger than that of two. There is an actual marked map
\[
K_{c_x}=[R\xrightarrow{c_x}R]
\longrightarrow[I_{\mathrm v}\to\mathcal N],
\quad f_0(1)=x,\quad f_1(1)=c_xx.
\tag{17}
\]
The original primal state \(c_xx\), not \(2x\), supplies its degree-one endpoint.

The normalized divided square retains
\[
L\Gamma^2K_{c_x}
=\bigl[R\xrightarrow{(c_x,-2)}R^2
\xrightarrow{(2c_x,c_x^2)}R\bigr],
\tag{18}
\]
with
\[
H_0=R/(2c_x),\qquad
H_1=(R/2)z_{c_x},\qquad
z_{c_x}=\frac{c_x}{2}x_1-y_1.
\tag{19}
\]
The notation \(x_1,y_1\) denotes the normalized simplicial generators, not the physical dual state.

The actual quadratic value \(q(x)\) belongs naturally to the degree-zero conductor in (19): multiplication by \(2c_x\) gives
\[
2c_xq(x)=nB(c_xx,x)\in R,
\tag{20}
\]
because \(c_xx\in P\) and \(x\in P^\#\). It need not descend to the degree-one group \(R/2\).

The physical order-two state selected by this conductor is instead
\[
v_x=\frac{c_x}{2}x=\frac{c_xx}{2}.
\]
Its value has the permitted order:
\[
\boxed{
q(v_x)=\frac n8B(c_xx,c_xx)\in\frac12R/R,
}
\tag{21}
\]
using the original \(12R\) divisibility in (1). Equations (17)–(21) do not construct a natural full-current evaluator. They identify the exact original source degree and conductor that an incoming comparison must keep, instead of assigning the higher-conductor value \(q(x)\) to the two-torsion cycle \(\kappa(x)\).

## The maximal actual multiplication-two domain

There is a canonical positive extension of the existing strict map. Define
\[
\boxed{
M^{(2)}=\{x\in\mathcal N:2x\in I_{\mathrm v}\}
=\mathcal N\cap\left(R\mathbf1\oplus\frac12S_{>0}\right).
}
\tag{22}
\]
This is the exact largest coefficient submodule of \(\mathcal N\) admitting the original map
\[
K_2(M^{(2)})\longrightarrow[I_{\mathrm v}\to\mathcal N],
\qquad(f_1,f_0)=(2,\mathrm{id}).
\tag{23}
\]
Indeed, if the degree-zero map of any such coefficient comparison is the actual inclusion, its chain condition forces the degree-one map to be \(x\mapsto2x\). Hence its domain must lie in (22). This maximality is a statement about this specified source map; a different derived creator comparison is not covered by it.

The submodule (22) retains the original action. For a primal mode \(a_m\),
\[
2a_mx=a_m(2x)\in I_{\mathrm v},
\]
and \(a_mx\in\mathcal N\), so \(a_mx\in M^{(2)}\). The identical argument applies to the retained divided Hasse and coordinate operations, because both \(I_{\mathrm v}\) and \(\mathcal N\) carry those original operations.

Its exact coefficient obstruction is consequently a genuine current module:
\[
\boxed{
\mathcal N/M^{(2)}\xrightarrow{\ \sim\ }2(\mathcal N/I_{\mathrm v}),
\qquad [x]\longmapsto[2x].
}
\tag{22a}
\]
The map is injective by the definition (22), and is onto the displayed image. It preserves every original linear mode and coordinate operation. The forced witness has a nonzero class in (22a). Applying the actual derived current functor retains its cone and all higher Tor; it does not declare this coefficient class to survive or vanish in current homology.

Moreover,
\[
\boxed{B(M^{(2)},M^{(2)})\subset R.}
\tag{24}
\]
For positive equal grades, write \(x=s/2\) and \(y=t/2\) with \(s,t\in S_h\); then \(B(x,y)=B(s,t)/4\in3R\). Distinct grades are orthogonal, and the vacuum coefficient in (22) is integral. No integral splitting of the nonvacuum Gram matrix is used.

The actual product module \(L\) already contains all opposite products of \(\mathcal N\). Thus the basis-free strict formula extends to \(M^{(2)}\) without further output enlargement. Put
\[
X(v,w)=\mathbf1\otimes
\bigl(\mathscr B(v,w;z)+\mathscr B(w,v;z)\bigr).
\]
Its physical cap is \(2B(v,w)\in2R\). The retained relative chains
\[
E(X)=(X,-12X),\qquad W(X)=(0,2X)
\]
are therefore defined and obey \(dE=0\), \(dW=2E\). On the normalized complex (10), the actual formula is
\[
\boxed{
\begin{aligned}
\Psi^{(2)}|_{C_0}&=0,\\
\Psi^{(2)}(v\otimes w)&=E(X(v,w))
&&\text{on }M^{(2)}\otimes M^{(2)}\subset C_1,\\
\Psi^{(2)}|_{\Gamma^2M^{(2)}\subset C_1}&=0,\\
\Psi^{(2)}(v\otimes w)&=W(X(v,w))
&&\text{on }C_2.
\end{aligned}
}
\tag{25}
\]
The degree-two chain condition is exactly \(dW(X)=2E(X)\). This is the same original physical construction, now on its full allowable multiplication-two coefficient domain.

Since \(2M_D\subset I_{\mathrm v}\), one has \(M_D\subset M^{(2)}\), and (25) restricts to the existing strict map. It retains
\[
\ell_{\mathrm{phys}}\Psi^{(2)}\kappa(v)=\frac n2B(v,v)\pmod R,
\]
including the original vacuum and stress values. In contrast, the forced witness (7) lies outside \(M^{(2)}\) by (9). The full incoming dual coefficient family therefore cannot enter this enlarged domain unchanged.

The map (25) is a strict map from the actual coefficient divided-square source into the full two-ended relative product cone. Stability of (22) does not, by itself, identify every creator/current chain with this source or supply the missing extra-point, exchange, and merge comparison. Those original source faces remain necessary.

## Scope of the obstruction

The new result is a forced finite norm witness in the original full creator source, a nonzero instance of the doubled-product cap defect, and an impossibility theorem for extending the strict physical diagonal map through a uniform multiplication-two source. The original strict formula does extend to the maximal actual multiplication-two domain (22), which excludes the witness. The explicit mixed creator cap gives an additional test on the smaller weight-two module, with its mixed Tor qualification stated in (16).

The full incoming creator is not replaced by \(K_2(\mathcal N)\). A successful comparison may preserve the true conductor source (17), degree-zero norm data, original exchange field, vacuum-critical tensor, and every collision and merge face. The present obstruction does not decide that larger problem or the selected aggregate period. No original holomorphic clearing scalar \(\alpha\) is canceled, no two-current period is declared zero, and the full physical \(12n\), inherited factor two, original \([4S\xrightarrow{12}24S]\) coefficient normalization, opposite stress endpoint, and higher Tor are unchanged. Lin–Pei divisibility remains unresolved.
