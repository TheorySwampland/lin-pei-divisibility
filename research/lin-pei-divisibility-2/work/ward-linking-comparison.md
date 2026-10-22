# Ward linking comparison

Status: the canonical divided Tate operators \(\mathcal R_2\) and \(\mathcal R_3\) do descend to the original integral global Ward quotient. Their previously isolated obstruction \(\alpha_p\) is zero by an explicit lift on global-current relations. A separate Tate periodization gives an actual first-smoothing chain comparison for the cleared colored coevaluation. Its unscaled target is naturally dual-valued, and its exact integral descent defect is recorded below. These results do not annihilate the selected linking value \(nd_n/12\bmod R\).

The [entry](../ENTRY.md) was reread in full. The clean preceding batch \(9f53f7c\), the [global Tate connection](tate-global-euler-lift.md), the [restricted-curvature calculation](tate-restricted-curvature.md), and the [colored-order construction](colored-sewing-composition.md) are accepted inputs. This batch constructs their relation-level comparison. No perfect vertex lattice, inverse integral sewing map, or cyclic structure on an arbitrary native coefficient bimodule is assumed.

## The divided operator preserves the global relation

Retain \(A=R[[Q]]\), \(D=Q\partial_Q\), \(\widehat E=M[[Q]]\), and the original closed global Ward submodule \(I_R\subseteq\widehat E\). The coefficient DVR is at \(p=2\) or \(p=3\); all reductions in this note are modulo \(pR\), also when \(R\) is ramified.

Write

\[
 v=D-F(u,Q)\partial_u,\qquad
 \nabla=D+\operatorname{Res}F(u,Q)Y(\omega,u)\,du.
 \tag{1}
\]

Let \(H\delta\) be the integral global vector field lifting \(v^p-v\) modulo \(p\), and let \(J_H\) be its Virasoro current, as constructed in the preceding note. Thus

\[
 \mathcal R_p=
 \frac{\nabla^p-\nabla+\rho(J_H)}p
 \tag{2}
\]

is already an integral operator on \(\widehat E\), and its map to \(\mathcal H_R=\widehat E/I_R\) is independent of the lift \(H\).

**Theorem.** The original relation module is preserved:

\[
 \boxed{\mathcal R_p I_R\subseteq I_R,\qquad
 \alpha_p=0,\qquad p=2,3.}
 \tag{3}
\]

The proof below takes place in the raw state-current bundle, before quotienting by its connection image. In particular, it never divides an element of a possibly torsion current quotient or deduces (3) from a scalar trace.

## Restricted action on the raw current bundle

For a local vector field \(w=D+g(x,Q)\partial_x\), define its state-density action by

\[
 \mathcal L_r(w)
 =D+g\partial_x-\sum_{j\geq1}g^{[j]}L_{j-1}+r g',
 \qquad r=0,1.
 \tag{4}
\]

Here \(g^{[j]}\) is the integral Hasse derivative. For \(g=-F\), this is exactly the accepted state or current operator \(K_r\). In particular \(K=K_1=\mathcal L_1(v)\), including every nonprimary term.

There is an explicit restricted-action proof. Introduce a moving coordinate \(t\), and prolong \(w\) to

\[
 \operatorname{prol}(w)
 =D+g(x,Q)\partial_x
   +\bigl(g(x+t,Q)-g(x,Q)\bigr)\partial_t.
 \tag{5}
\]

In the coordinates \(x,y=x+t\), this derivation acts on each of \(x\) and \(y\) by the same vector field \(w\), with the common base derivative \(D\). Consequently, in characteristic \(p\),

\[
 \operatorname{prol}(w)^p=\operatorname{prol}(w^p).
 \tag{6}
\]

The positive-coordinate Witt algebra acts on the density-\(r\) state module by

\[
 t^{m+1}\partial_t\longmapsto-L_m+r\delta_{m0},
 \qquad m\geq0.
 \tag{7}
\]

This is restricted. For \(m>0\), use the accepted coordinate-hull identity for \(L_m^p\); for \(m=0\), use integer conformal weights and \(r\in\{0,1\}\). Adding coefficient derivations gives the corresponding restricted semidirect-product action. This can be checked on coefficient derivations and on individual coefficient multiples of (7), then on their sums by the Jacobson formula. At each finite conformal filtration only a finite jet acts, so no unrestricted infinite-operator identity is needed.

Applying this representation to (5) gives (4). Equations (6)–(7) therefore prove

\[
 K^p-K=\mathcal L_1(v^p-v)\pmod p
 \tag{8}
\]

on the raw density-current bundle.

The adjoint representative must be chosen carefully. Put

\[
 G_H=-\mathcal L_1(H\delta).
 \tag{9}
\]

If \(H\delta=g(x,Q)\partial_x\), then, on \(a f\,dx\) with \(a\in M_h\),

\[
 G_H(a f)
 =a\bigl(-gf'+(h-1)g'f\bigr)
  +\sum_{j\geq2}f g^{[j]}L_{j-1}a.
 \tag{10}
\]

This is the geometric current derivative. Integration by parts in the actual Virasoro commutator gives

\[
 [\rho(J_H),\rho(J)]=\rho(G_HJ).
 \tag{11}
\]

The unintegrated vertex-bracket representative differs from (10) by the raw connection image \((T+\partial_x)(gfa)\). Its residue is zero. We use (9), whose global regularity is geometric, rather than declaring those representatives equal before quotienting.

Since \(H\delta\equiv v^p-v\), equations (8)–(9) give the raw identity

\[
 K^p-K+G_H=0\pmod p.
 \tag{12}
\]

## Division in the original global lattice

The operator in (12) is globally regular on the raw current bundle. On the node, in the accepted logarithmic frame, the extra operator is

\[
 G_H=
 -H\delta+(\delta H)(L_0-1)
 +\sum_{j\geq1}
 \binom{\delta+1}{j+1}(H)L_j.
 \tag{13}
\]

Every coefficient is integral and regular. The binomial differential acts on \(z^aw^b\) by the integer \(\binom{a-b+1}{j+1}\); the state sum is finite on a fixed conformal filtration.

Equality (12) on the smooth annulus extends across the node. In the reduction of \(R[[z,w]]\), the element \(z\) is a nonzerodivisor even when \(R/pR\) is nonreduced. The finite-filtered raw node module is free over that ring, so localization in \(z\) is injective. The regular operators on both sides of (12) therefore agree at the node as well.

It follows that

\[
 \boxed{\mathcal T_p=\frac{K^p-K+G_H}{p}}
 \tag{14}
\]

is an integral operator on the original global raw current sections. Locally, each coefficient of the numerator is divisible by \(p\). The local quotients patch uniquely because the bundle is \(p\)-torsion-free. This argument does not require surjectivity of global sections after reduction, saturation of the current relation, or flatness of the Ward quotient.

## An explicit lift on the Ward presentation

Use the actual current presentation with generators \([J;w]\) and differential

\[
 d[J;w]=\rho(J)w.
 \tag{15}
\]

One may retain a completed free presentation on these generators; imposing the usual coefficient balancing gives the equivalent tensor formula below. All states and currents have coefficientwise finite conformal support.

The identities \([\nabla,\rho(J)]=\rho(KJ)\) and (11) give

\[
 \begin{aligned}
 [\mathcal R_p,\rho(J)]
 ={}&\rho(\mathcal T_pJ)\\
 &+\sum_{j=1}^{p-1}
 \frac{\binom pj}{p}\rho(K^jJ)\nabla^{p-j}.
 \end{aligned}
 \tag{16}
\]

Indeed, expand \([\nabla^p,\rho(J)]\) by repeated commutation. Its \(j=p\) term, together with the two corrections in (2), is exactly \(p\rho(\mathcal T_pJ)\). Every remaining displayed coefficient is an integer.

Consequently the following is an actual integral relation lift:

\[
 \boxed{
 \begin{aligned}
 \mathcal R_{p,1}[J;w]
 ={}&[\mathcal T_pJ;w]+[J;\mathcal R_pw]\\
 &+\sum_{j=1}^{p-1}
 \frac{\binom pj}{p}[K^jJ;\nabla^{p-j}w],\\
 d\mathcal R_{p,1}&=\mathcal R_p d.
 \end{aligned}}
 \tag{17}
\]

On the balanced current tensor presentation, this is the expansion of
\((\nabla_1^p-\nabla_1+G_H\otimes1+1\otimes\rho(J_H))/p\), where
\(\nabla_1=K\otimes1+1\otimes\nabla\). Formula (17) gives its integral terms directly.

At two, the only mixed term is \([KJ;\nabla w]\). At three, the mixed terms are \([KJ;\nabla^2w]+[K^2J;\nabla w]\). Thus (17) is a finite primitive for the image of each generating global Ward relation. Continuity in \(Q\) then proves (3) for the original closed relation span.

There is also a useful commutation statement on the quotient. The identity \([v,v^p-v]=0\), together with the raw current formula for \(KJ_H\), gives
\(KJ_H\equiv0\pmod p\). The only additional Virasoro term has coefficient \(c/2=12n\), which is divisible by \(p\). The same raw-bundle division therefore gives an integral global current \(KJ_H/p\), and

\[
 [\nabla,\mathcal R_p]=\rho(KJ_H/p)
 \quad\Longrightarrow\quad
 [\nabla,\mathcal R_p]=0\text{ on }\mathcal H_R.
 \tag{18}
\]

Thus the quotient now carries a canonical divided operator with
\(2\mathcal R_2=\nabla^2-\nabla\) at two, and a canonical third binomial operator
\[
 \binom{\nabla}{3}_{\mathrm{can}}
 =\frac{\mathcal R_3-\nabla^2+\nabla}{2}
\]
at three. These identities describe the constructed operators, including on torsion. They do not assert an arbitrary division on \(\mathcal H_R\), or construct the fourth binomial operator at two.

## An actual global current for the selected collision

The cleared colored primitive can now be compared with the original global Ward presentation. Fix \(n>0\), and write

\[
 k_n(z)=\frac{z^{n+1}}{(z-1)^{2n+1}},
 \qquad
 w_r=\binom{n+r}{2n}\quad(r\geq n),
 \qquad w_{n-1}=0.
 \tag{19}
\]

Define its Tate periodization on the annular charts by

\[
 \boxed{
 \begin{aligned}
 \mathcal P_n(z,Q)
 &=\sum_{\ell\in\mathbb Z}k_n(Q^\ell z)\\
 &=k_n(z)+\sum_{r\geq n}\frac{Q^r}{1-Q^r}
   \bigl(w_rz^{-r}-w_{r-1}z^r\bigr).
 \end{aligned}}
 \tag{20}
\]

The sum is interpreted coefficientwise on the annulus. The kernel decays at both ends of the multiplicative line, so index shifting proves \(Q\)-periodicity with no added quasiperiod. Its only poles on the Tate quotient are at the marked identity, of order at most \(2n+1\).

Regularity at the node is explicit. With \(zw=Q\), its logarithmic-frame coefficient is

\[
 \mathcal P_n
 =\sum_{r\geq n}
 \frac{w_r w^r-w_{r-1}z^r}{1-Q^r}.
 \tag{21}
\]

This is an integral regular node function. On the larger formal node open its constant coefficient is
\[
 \frac{w^n}{(1-w)^{2n+1}}
 -\frac{z^{n+1}}{(1-z)^{2n+1}},
\]
and each higher \(Q\)-coefficient is a finite polynomial correction. Thus it is regular on the same accepted node open with \(1-z\) and \(1-w\) inverted. For \(u\in M_n\),

\[
 J_n(u)=\mathcal P_n(z,Q)\,z^{n-1}u\,dz
 \tag{22}
\]

is an actual integral global current. Its expression on the opposite branch includes the supplied divided \(L_1\)-coordinate transition. It is not an arbitrary extension of a local node section.

Put \(a=\iota_n(v)=(-1)^ne^{L_1}v\), componentwise in its conformal weights, and define

\[
 \begin{aligned}
 C_r^+(u,a)&=\sum_{j\geq0}\binom{n-1-r}{j}u_ja,\\
 C_r^-(u,a)&=\sum_{j\geq0}\binom{n-1+r}{j}u_ja,\\
 G_r(u,v)&=w_{r-1}C_r^-(u,a)-w_rC_r^+(u,a).
 \end{aligned}
 \tag{23}
\]

Each sum is finite by truncation. Taking the external residue at \(z=1\) in (20) gives the exact state identity

\[
 \boxed{
 \rho(J_n(u))\iota_n(v)
 =S_n(u,v)
 -\sum_{r\geq n}\frac{Q^r}{1-Q^r}G_r(u,v).
 }
 \tag{24}
\]

The first term is precisely the previously constructed transition state, since
\(z^{n-1}k_n(z)=z^{2n}/(z-1)^{2n+1}\). Thus (24) globalizes the first smoothing relation at the level of actual states and currents, not only its zero-mode trace.

The first correction has vacuum component

\[
 G_n(u,v)=B(v,u)\mathbf1+G_n^+(u,v),
 \qquad G_n^+(u,v)\in M_{>0}.
 \tag{25}
\]

The positive-weight term in (25) and every higher \(Q\)-term in (24) are retained. There is no assertion that \(G_n^+\) is separately a global Ward boundary.

## The cleared colored chain map

If \(d_n=0\), the selected comparison and value are zero. Otherwise let \(P=M_n\), \(N=M^\#\), \(d=d_n\), and choose dual bases \(u_i\in M_n\), \(f^i\in N_n\). Let \(\lambda\) generate
\(\operatorname{Ann}_R(N_n/M_n)\), so \(v_i=\lambda f^i\in M_n\). The physical colored bar chain is

\[
 c_\lambda=\sum_i C_{u_i}|A_{v_i},
 \qquad
 b_Qc_\lambda=\lambda(e_n-Q^nd e_0).
 \tag{26}
\]

Its actual global-current image is

\[
 \boxed{
 z_\lambda=\sum_i[J_n(u_i);\iota_n(v_i)],
 \qquad
 dz_\lambda=W_\lambda(Q),
 }
 \tag{27}
\]

where

\[
 W_\lambda
 =S_\lambda-\sum_{r\geq n}\frac{Q^r}{1-Q^r}G_{r,\lambda},
 \quad
 S_\lambda=\sum_iS_n(u_i,v_i),
 \quad
 G_{r,\lambda}=\sum_iG_r(u_i,v_i).
 \tag{28}
\]

Every expression in (27)–(28) belongs to the original \(M\)-current presentation. In particular,

\[
 W_\lambda
 =S_\lambda-Q^n\lambda d\,\mathbf1
  -Q^nG_{n,\lambda}^++O(Q^{n+1}).
 \tag{29}
\]

Formula (29) exhibits the actual difference between the finite cut and its global state lift. It includes the \(Q^n\) vacuum endpoint.

There is a precise unscaled two-term chain comparison, with its target lattice made explicit. Let
\[
 z_1=\sum_i[J_n(u_i);\iota_n(f^i)]
\]
in the global current presentation with external module \(N\), and put
\(\widetilde W= d_Nz_1=W_\lambda/\lambda\in N[[Q]]\).
Consider the selected two-term source

\[
 A c\longrightarrow A x\oplus A e_0,
 \qquad
 dc=\lambda(x-Q^nd e_0).
 \tag{30}
\]

It maps to the actual global \(N\)-Ward presentation by

\[
 \boxed{
 \Phi_1(c)=z_\lambda,\qquad
 \Phi_0(e_0)=\mathbf1,\qquad
 \Phi_0(x)=\widetilde W+Q^nd\,\mathbf1.
 }
 \tag{31}
\]

Equations (27)–(28) prove \(d_N\Phi_1=\Phi_0d\). The degree-one image is already in the physical \(M\)-presentation. The degree-zero image of \(x\) is the mixed transition state with the full nonvacuum and higher-\(Q\) smoothing correction. This construction is a comparison for the selected first boundary; it is not asserted to be a multiplicative map on the whole colored order or a mixed-complex map.

The exact obstruction to making (31) an \(M\)-valued comparison is

\[
 \boxed{
 \eta_n(Q)=\widetilde W(Q)\bmod M[[Q]]
 \in (N/M)[[Q]],\qquad \lambda\eta_n=0.
 }
 \tag{32}
\]

No inference from integrality of the cleared input tensor removes (32). In the relative current complex
\(\mathcal C_\bullet(N)/\mathcal C_\bullet(M)\), the actual dual chain satisfies
\[
 d[z_1]=\eta_n.
\]
If \(\eta_n=0\), it is a relative cycle, and its connecting class is the genuine global Ward torsion class

\[
 \partial[z_1]=[\widetilde W]\in\mathcal H_R[\lambda],
 \qquad
 \lambda\widetilde W=dz_\lambda.
 \tag{33}
\]

Thus a global linking candidate is identified conditionally by an explicit current primitive. When (32) is nonzero, even that torsion class in the original Ward quotient is not yet defined. Passing directly to the \(N\)-quotient makes \(\widetilde W=d_Nz_1\) a boundary and discards this physical row comparison.

## Applying the divided current operator to the primitive

The new lift (17) applies directly to (27):

\[
 \boxed{
 \mathcal R_pW_\lambda
 =d\sum_i\left(
 [\mathcal T_pJ_n(u_i);\iota_n(v_i)]
 +[J_n(u_i);\mathcal R_p\iota_n(v_i)]
 +\sum_{j=1}^{p-1}\frac{\binom pj}{p}
 [K^jJ_n(u_i);\nabla^{p-j}\iota_n(v_i)]
 \right).
 }
 \tag{34}
\]

Every current in this displayed primitive is integral and global. Hence the action of \(\mathcal R_p\) on the cleared first smoothing relation is computed on chains. Its vanishing in the Ward quotient is now an actual consequence of (34), independently of any trace or torsion argument.

The dual module \(N\) inherits the relevant coordinate distributions by contragredience; the same formulas apply to its presentation. The operator consequently acts on the comparison defect (32) and, when defined, on the relative class (33). Equation (34) does not show that (32) vanishes or that the row-linking class (33) equals the now-zero restricted-curvature obstruction.

The vacuum endpoint is especially instructive. Define the integer-valued scalar

\[
 \kappa_p(m)=\frac{m^p-m}{p}\in\mathbb Z.
 \tag{35}
\]

Since \([\nabla,Q^n]=nQ^n\) and \(\rho(J_H)\) is \(A\)-linear, the exact global endpoint formula is

\[
 \boxed{
 \mathcal R_p(Q^n\mathbf1)
 =Q^n\left(
 \mathcal R_p\mathbf1+\kappa_p(n)\mathbf1
 +\sum_{j=1}^{p-1}\frac{\binom pj}{p}
 n^j\nabla^{p-j}\mathbf1
 \right).
 }
 \tag{36}
\]

At two the extra term is \(n\omega\); at three the extra terms are
\(n\nabla\omega+n^2\omega\). The states \(\mathcal R_p\mathbf1\) have the explicit integral nodal values already recorded in the preceding curvature note. They and the conformal terms in (36) cannot be replaced by zero before passing through the actual Ward comparison.

For the local evaluation-oriented plumbing relation, by contrast, both terms have total energy \(n\), and \(\nabla_{\mathrm{loc}}=D+L_0\otimes1\) multiplies the whole relation by \(n\). Its divided polynomial therefore multiplies it by \(\kappa_p(n)\). Formula (36) records the additional external-state terms that appear when comparing that local eigenvalue calculation with the global Tate presentation.

## The selected linking normalization remains separate

The earlier physical colored order has
\[
 J_n=B(M_n,M_n),\qquad
 \alpha=[e_n-d_ne_0].
\]
When \(\nu J_n\subseteq R\), its integral boundary functional is
\(f_\nu=\nu\,t_Pb\), with the established linking value

\[
 \ell_\nu(\alpha)
 =f_\nu(c_\lambda)/\lambda
 =\nu d_n\bmod R.
 \tag{37}
\]

In particular \(\nu=n/12\) is permitted in the accepted conformal-line branch, where \(J_n\subseteq12R\).

The current comparison preserves the critical numerical normalization with both endpoints present. Indeed, define
\[
 \tau_n(a(Q))
 =[Q^n]\operatorname{Tr}_M\!\left(o(a(Q))Q^{L_0}\right)
\]
over \(F\) when the state is dual-valued. The genuine global Ward relation (28) has \(\tau_n(W_\lambda)=0\). Its transition part has value \(\lambda d_n\); its \(Q^n\) vacuum correction has the same value, while the positive-weight state in (25) has zero vacuum trace. Thus \(\Phi_0(x)\) in (31) has critical value \(d_n\), and \(Q^nd_n\Phi_0(e_0)\) has the same critical value. Keeping the global relation cancels the two endpoints, rather than killing just the selected one.

The ordinary closed trace is not used to prove (3). Nor does its vanishing on (28) extend the fractional partial-trace functional (37) to a global linking functional. Such an extension would have to retain the distinguished vacuum endpoint and the original row lattice, and compare (37) with the actual relative class (33).

Applying the local divided polynomial to the selected relation multiplies its linking value by \(\kappa_p(n)\), not by a fixed unit or by \(n/12\). In particular \(\kappa_p(1)=0\). The exact global correction is (36), not an identification of these two normalizations. Nothing in the new descent theorem supplies that missing comparison.

## The remaining holomorphic step

The divided global-current obstruction has been resolved: \(\mathcal R_2\) and \(\mathcal R_3\) have explicit integral chain lifts and preserve the original Ward relations. The selected coevaluation also has a concrete global first-smoothing current (20)–(28), and the two-term map (31) records its exact physical row-descent defect.

These are relation-level constructions. The global current relation and its divided lift do not themselves use generic holomorphy to eliminate the selected linking class. A further holomorphic comparison must control (32), identify the normalized physical linking functional with a global relative functional, and trivialize its class while retaining the \(Q^n\) vacuum endpoint. That step is not established here; the universal Lin–Pei divisibility remains unresolved.
