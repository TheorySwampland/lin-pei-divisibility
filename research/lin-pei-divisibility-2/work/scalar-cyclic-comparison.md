# Scalar cyclic comparison

Status: the scalar geometric sector has an actual integral negative-cyclic lift, including an explicit filling in the nodal normalization diagram. Constant torsion coefficients also admit an absolute nodal cyclic lift with zero branch chains; modulo a prime, its differential extends to the Tate curve. The retained scalar-current lattice has a torsion cycle detected by a residue retraction. The map to the ambient unit lattice kills that cycle as a chain; its comparison cone retains a degree-two class with a closed normalized residue pairing. This gives a precise obstruction and a minimal derived alternative to a normalization-preserving scalar comparison. It does not furnish a mixed structure on the full current or collision cone, or identify the scalar cyclic diagram with native derived sewing. Written 2026-10-23.

## The required distinction

The [entry](../ENTRY.md) was reread in full. Keep the notation

\[
M=U/C,\qquad I_0=dR\mathbf1,\qquad
\nu=n/12,
\qquad
v_n=\frac{\lambda f_{2,n+1}}dL_{-n}\mathbf1\pmod C,
\quad dv_n=0.
\tag{1}
\]

The [colored primitive](colored-unit-current-primitive.md) gives an actual collision identity \(bP(v_n)=\sigma(v_n)\) in the specified relative enlargement. A strict degree-one cocycle must vanish on this boundary. A total cyclic cocycle need not be a strict degree-one cocycle. If a genuine mixed enhancement has \(|b|=-1\), \(|B|=1\), and \(|u|=-2\), then

\[
(b+uB)P=\sigma+uBP.
\tag{2}
\]

For a finite continuous total functional with components \(\phi_j:C_{1+2j}\to T\), the equation at \(P\) is

\[
\phi_0(\sigma)=-\phi_1(BP).
\tag{3}
\]

Thus a higher component can move the period to \(BP\). It cannot give a nonzero period to the canonical cyclic boundary (2). Moreover, the bare \(\sigma\) is a cyclic cycle only if \(B\sigma=0\); existence of a higher cyclic lift is separate. No \(B\) on the displayed chiral primitive is supplied merely by this equation. The [mixed endpoint calculation](mixed-cyclic-endpoint-period.md) gives the exact finite, completed and periodic conventions, including the continuity needed to evaluate a scalar cochain on a completed tower. The scalar construction below is in a genuine normalized cyclic bar complex, where its \(B\) is defined.

## A genuine scalar cyclic lift

Work first at the nodal coefficient \(Q^0\), over

\[
S=R[t,t^{-1},(t-1)^{-1}].
\]

On the punctured normalization, put

\[
g=\frac{z-t}{z-1},\qquad
\mathcal B=S[g,g^{-1}].
\]

The actual scalar Cauchy differential is

\[
\eta_t=H_t(z)\frac{dz}{z}=d_z\log g.
\tag{4}
\]

Use normalized Hochschild bars relative to \(S\), with their actual operators \(b,B\). Let

\[
c_{2j+1}=g^{-1}|g|g^{-1}|g|\cdots|g^{-1}|g
\]

have \(2j+2\) entries. Direct normalized-bar calculation gives

\[
bc_1=0,\qquad Bc_{2j-1}=j\,bc_{2j+1}\quad(j\ge1).
\]

Consequently, for every finite truncation,

\[
\boxed{
\operatorname{ch}_{1,N}(g)=
\sum_{j=0}^{N}(-1)^j j!u^j c_{2j+1}
\in Z_1\bigl(C^-_\bullet(\mathcal B/S)/(u^{N+1})\bigr).
}
\tag{5}
\]

There is no factorial division. These cycles are compatible under truncation. The residue functional

\[
\rho(a_0|a_1)=\operatorname{Res}_{g=0}a_0\,d_ga_1,
\qquad \rho=0\text{ on the other total components},
\tag{6}
\]

is a chain map to \(S[1]\): it kills \(bC_2\), and residues of exact differentials vanish. It satisfies

\[
\boxed{\rho\bigl(\operatorname{ch}_{1,N}(g)\bigr)=1.}
\tag{7}
\]

The geometric current is therefore not a degenerate scalar-unit bar. Its logarithmic geometry survives ordinary cyclic normalization.

The same residue is an immediate comparison test: no \(b\)-chain map defined on the colored primitive \(P(v)\) can send its boundary \(\sigma(v)\) to the leading logarithmic cycle with residue \(v\ne0\). Such a map would send a boundary to a cycle on which the chain map (6) is nonzero. A comparison must therefore retain an extra relative or higher term; it cannot identify the two leading cycles directly.

## The nodal diagram has an integral filling

The two branches of the node have \(g\)-values \(t\) and \(1\). Put

\[
\mathcal D=S\oplus S,\qquad e=(1,0),\qquad
q=(t,1)=1+(t-1)e.
\]

The nodal ring is the fiber product

\[
\mathcal A=
\{f\in\mathcal B:f(t)=f(1)\}
=\mathcal B\mathbin{\times}_{\mathcal D}S,
\tag{8}
\]

where \(S\to\mathcal D\) is diagonal. The unit \(g\) itself does not lie in \(\mathcal A\). This fact alone does not obstruct a cyclic lift of its logarithmic differential.

Indeed, in normalized bars of \(\mathcal D/S\),

\[
\boxed{
b\left((t-t^{-1})e|e|e-(t-1)1|e|e\right)
=q^{-1}|q.
}
\tag{9}
\]

More generally, on even positive bar length the differential sends the coefficient pair

\[
(A,B)\longmapsto(A+2B,-B)
\tag{10}
\]

in the basis \((e|e|\cdots|e,1|e|\cdots|e)\). This map is an integral involution. On odd length \(b=0\) and \(B=0\). Starting with (9), equation (10) recursively fills all higher components of the image of (5), without inverting two or three.

Write \(Y_N\) for the resulting total degree-two filling. Let \(G_N\) be the homotopy pullback of the actual truncated negative-cyclic complexes in (8). Explicitly,

\[
(G_N)_k=C^-_{N,k}(\mathcal B/S)
\oplus C^-_{N,k}(S/S)
\oplus C^-_{N,k+1}(\mathcal D/S),
\]
\[
D_G(x,y,z)=(Dx,Dy,f(x)-\Delta(y)-Dz).
\tag{11}
\]

Then

\[
\boxed{\gamma_N=(\operatorname{ch}_{1,N}(g),0,Y_N)
\in Z_1(G_N),\qquad\rho(\gamma_N)=1.}
\tag{12}
\]

The residue in (12) uses only the normalization component of (11). This is an actual normalized cyclic diagram with an explicit nodal homotopy. It is not an appeal to cyclic excision for the singular nodal ring. A comparison \(C^-(\mathcal A/S)\to G_N\), and then to native chiral sewing, still needs its own theorem or chain construction.

The base matters. Over \(R\), branch evaluation of the leading bar carries \(d t/t\); the relative-over-\(S\) filling (9) does not prove that the corresponding absolute node period vanishes. For example, correcting the branch mismatch by

\[
\xi'_1=g^{-1}|g-
\frac{g-1}{t-1}\,t^{-1}|t
\]

has the exact first Connes class

\[
\boxed{[B\xi'_1]=-rac{dg\wedge dt}{t(t-1)}
\in HH_2(\mathcal B/R).}
\tag{12a}
\]

The [geometric normalization calculation](colored-cyclic-normalization.md) proves this using the integral diagonal Koszul resolution and its antisymmetrization, with no division by two. Over free characteristic-zero coefficients, the more general branch obstruction is \([dt/t]\): an exact relative correction changes it by the derivative of a rational function in \(t\), whose residue at zero is zero. This free-coefficient statement must not be applied automatically to the selected torsion coefficients, where Frobenius-power corrections can have zero differential. At nonzero \(Q\), the theta-ratio representing (4) has a deck multiplier. The nodal construction does not silently supply the full Tate descent.

## Constant torsion has a stronger absolute lift

The [torsion cyclic node lift](torsion-cyclic-node-lift.md) resolves that qualification with an actual normalized-bar construction. Let the constant coefficient module \(M_0\) be killed by an integer \(m>0\), and put

\[
e=\frac{g-1}{t-1},\qquad h_m=e^m,
\qquad
\xi_1(v)=\left(g^{-1}|g-\frac{h_m}{t}|t\right)\otimes v.
\tag{12b}
\]

No new geometric denominator is introduced. Both separate branch chains of \(\xi_1\) are zero, and its first Connes homology class is

\[
[B\xi_1(v)]
=-\frac{m e^{m-1}}{t(t-1)}\,dg\wedge dt\otimes v=0.
\tag{12c}
\]

Let \(K\) be the strict kernel of the two branch maps
\(C_\bullet(\mathcal B/R;M_0)\to C_\bullet(S/R;M_0)^{\oplus2}\).
The leading coefficients \(e,1-e\) give a degreewise splitting. The actual diagonal Koszul computations give \(H_2(K,b)=\Omega^2_{\mathcal B/R}\otimes_RM_0\) and \(H_j(K,b)=0\) for \(j\ge3\). Thus (12c) has an actual bar primitive in \(K_3\), and every successive obstruction has an actual primitive in \(K\). This yields

\[
\boxed{
\Xi^-(v)=\sum_{j\ge0}u^j\xi_{2j+1}(v),\qquad
b\xi_{2j+1}=-B\xi_{2j-1},\qquad
\rho(\Xi^-(v))=v.
}
\tag{12d}
\]

Every branch component is zero at the chain level. Choosing the recursive primitives once with universal coefficient \(1\in R/mR\), and then tensoring each component, gives a linear construction for constant \(m\)-torsion coefficients. This does not require tensoring an absolute mixed complex over \(S\), or interchanging a tensor product with an infinite product.

Modulo a prime, there is also an actual Tate differential extension, with \(Q\) fixed and the differential varying the cover coordinate and \(t\). With theta ratio \(G(Qz)=tG(z)\) and zeta function \(Z(Qz)=Z(z)-1\),

\[
\boxed{
\alpha_{\mathrm{Tate}}(v)
=\bigl(d\log G+(Z^p-1)d\log t\bigr)\otimes v,
\qquad pv=0,
}
\tag{12e}
\]

is closed and deck invariant. Its nodal specialization is the form of (12b) with \(m=p\). A normalized Tate bar lift with compatible deck homotopies remains unconstructed. The simple rational \(Z\)-only correction cannot cover an increment of order greater than \(p\): if \(F'=0\) and \(F(Z+1)-F(Z)=v\), nilpotent Taylor expansion gives \(F(Z+p)=F(Z)\), hence \(pv=0\). In particular, replacing \(Z^p\) by \(Z^4\) is not a quarter-valued dyadic extension. This restriction does not exclude more general Tate corrections.

The constant coefficient condition is substantive. The selected endpoint is \(v_n=f_{2,n+1}(t,Q)v_0\); multiplying an absolute cyclic lift by this moving scalar is not automatically a chain operation. The coefficient connection, the inverse factor in the normalized linking functional, and the native chiral comparison still have to be carried together. The torsion lift retains the residue; it does not prove that its selected scalar pairing vanishes.

## A split torsion kernel in the actual cyclic diagram

Let \(J_0=dS\) be a free rank-one label lattice with its retained generator \(\mathbf d\), whose image in the ambient scalar lattice is \(d\). Form the ordinary coefficient complexes

\[
K_{d,N}=J_0\otimes_SG_N\otimes_SM_S,
\qquad
K_{1,N}=G_N\otimes_SM_S,
\]
\[
\boxed{j_N(\mathbf d\otimes x\otimes v)=x\otimes dv.}
\tag{13}
\]

No flatness of \(M_S\) is asserted or needed for the following formulas. The fixed cycle and residue retraction give

\[
\alpha_{d,N}(v)=\mathbf d\otimes\gamma_N\otimes v,
\qquad
r_d(\mathbf d\otimes x\otimes v)=\rho(x)v,
\]
\[
\boxed{D\alpha_{d,N}(v)=0,\qquad
r_d\alpha_{d,N}(v)=v.}
\tag{14}
\]

Here division by \(d\) means the specified basis coordinate on the allowed free label lattice \(J_0\), not inversion of \(d\) in a state module. Thus \(\alpha_{d,N}\) embeds \(M_S\) as a detected summand of \(H_1(K_{d,N})\). For every \(v\in M_S[d]\),

\[
\boxed{j_N\alpha_{d,N}(v)=0\text{ as a complete truncated cyclic chain}.}
\tag{15}
\]

The loss occurs after keeping the full logarithmic cyclic tower and the nodal filling. It is not caused by deleting the geometric current as a unit degeneracy. It is the nonflat scalar-label comparison, now exhibited in a genuine cyclic complex. Formula (15) is the cyclic counterpart of the [ordinary scalar-current comparison](scalar-current-saturation.md), with the additional residue retraction (14).

Let \(\ell:M_S\to T_S\), where \(T_S=(F/R)\otimes_RS\), be any linear functional. The closed degree-one residue cochain

\[
\Phi_{\ell,N}=\ell\circ r_d
\tag{16}
\]

cannot be the pullback of any cochain on \(K_{1,N}\) if \(\ell(v)\ne0\) for some \(v\in M_S[d]\). This obstruction is at chain-map level, before any question of cocycle extension. In particular, higher cyclic components cannot repair this factorization: the entire cycle in (15), not merely its leading Hochschild component, maps to zero.

## The minimal relative alternative retains the period

Take the actual comparison cone

\[
\mathcal R_N=\operatorname{Cone}(j_N),\qquad
\partial(b,a)=(Db+j_Na,-Da).
\]

For \(v\in M_S[d]\), define

\[
\boxed{\Gamma_N(v)=(0,\alpha_{d,N}(v))\in Z_2(\mathcal R_N).}
\tag{17}
\]

Its connecting image is the nonzero class \([\alpha_{d,N}(v)]\) whenever \(v\ne0\), by (14). Therefore \(\Gamma_N(v)\) is itself nonzero. There is an actual closed degree-two cochain

\[
\boxed{\widetilde\Phi_{\ell,N}(b,a)=\ell(r_d a),
\qquad
\widetilde\Phi_{\ell,N}(\Gamma_N(v))=\ell(v).}
\tag{18}
\]

Closure follows directly from \(r_dD=0\); no Ward-invariance assumption on \(\ell\) is needed in this scalar geometric complex. The cochain is normalized because it is defined on normalized bars, and its value is compatible with the finite cyclic truncations. This is a concrete relative cyclic pairing with nonzero period whenever the coefficient pairing is nonzero. Its degree is two, on the comparison cone. It is not a degree-one extension through the colored collision primitive.

For the selected endpoint, take an actual linking correction \(h_t\in H_{I,n}\otimes S\) and \(\ell(v)=B(v,h_t)\bmod R\). When the already stated finite linking criterion permits

\[
\ell(v_n)=\mu=\lambda n d_n/12\pmod R,
\tag{19}
\]

equation (18) has exactly that selected period. Without this criterion, (14) and (17) still provide the unconditional coefficient-valued detected class; a scalar normalization is not invented.

The same construction may use \(M'_S=U/(C+A)\otimes_RS\). Its dual is exactly \(H_I\), and it is an actual \(A\)-module quotient. At selected grade \(n\), \(A_n\subseteq C_n\), so this replacement does not change the selected coefficient. It prevents the use of inadmissible corrections on the distinguished \(A/I\) submodule. It does not remove the kernel (15).

## Consequence for the proposed comparison

There are now two exact alternatives. A comparison that factors through the ambient unit lattice must annihilate every residue period on the kernel (15). A comparison retaining that period must retain the relative class (17), or another explicitly equivalent derived datum. Merely moving the dual color to contract the original scalar endpoint does not identify the two alternatives.

The original three-input cotangent functional also cannot be preserved pointwise on the whole selected tensor carrier by an ordinary degree-one cochain while all its product images are contracted: a single dual basis pair has value \(\lambda n/12\), irrespective of whether its summed coevaluation value \(\mu\) vanishes. The admissible weaker requirement preserves the selected coevaluation line while allowing \(H_I\)-valued corrections elsewhere. The [normalized cyclic cofiber](normalized-cyclic-cofiber.md) gives the exact necessary and sufficient correction criterion and a closed degree-two scalar map on the cofiber of the actual selected collision map. The complementary [lift-period extension](lift-period-extension.md) identifies the unresolved strict and derived lift obstructions in \(\operatorname{Ext}^1(T,Z_2)\) and \(\operatorname{Ext}^1(T,H_2)\). These are actual collision constructions, distinct from the scalar cyclic diagram above.

There is also an actual next collision relation. The [colored ternary unit rotation](colored-ternary-unit-rotation.md) computes, with all marked faces,

\[
\partial R=dP_q(v)-Z_{q,d}(v)+O_{q,d}(v).
\tag{20}
\]

For \(d\bar v=0\), the last two terms are degree-two cycles, and \(dP_q(v)=P_q(dv)\) is a lift-period cycle. The term \(O\) is an old collision chain with a diagonal pole; it is not automatically in the old Chevalley source. After explicitly adjoining that old chain to the source, (20) identifies the relative two-unit class \(Z\) with the lift period. In the model quotienting every dual color by \(C\), that lift-period chain is zero, giving the displayed relative primitive of \(Z\). This is useful actual higher data, but still does not identify \(Z\) with \(BP\).

The remaining native problem is consequently sharper. One must construct a mixed chiral comparison that carries the selected cyclic tensor, its color-moving homotopy and its nodal data to a specified derived relative object, then prove that the selected period of its retained comparison class vanishes or is canceled by an actual higher cyclic class. Equations (12)–(18) supply the scalar cyclic object and its exact obstruction. They neither erase that obstruction nor prove the Lin–Pei divisibility phase zero.
