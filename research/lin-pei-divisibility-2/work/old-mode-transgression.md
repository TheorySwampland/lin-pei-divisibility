# Old mode transgression and the torsion reference

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The old descendant \((T+k)v\) has an explicit integral commutator homotopy in a finite full-mode bar, with its scalar-current label retained. Critical compression has no omitted-grade correction for this particular homotopy, so it does not secretly produce the canonical return. Separately, the actual quotient color \(U/C\) changes the reference coefficient lattice: at a local-unit weight its conformal return has exact order \(m\), whereas at the relevant even dyadic weight that return is already zero. In the first case a torsion first cyclic layer exists, but the prescribed logarithmic connecting cycle has a detected color differential. Thus retaining the Tor connecting data is stronger than constructing an abstract finite-order class.

## A full-mode identity for the old state

Let \(v\in U_k\) be a homogeneous integral dual state. For an energy shift \(s\), write

\[
\mathsf J_s(v)=v_{k-1-s},
\qquad
[L_0,\mathsf J_s(v)]=s\mathsf J_s(v).
\tag{1}
\]

The notation extends linearly to inhomogeneous states by using their own weights in each summand. Translation gives \((Tv)_j=-jv_{j-1}\), hence

\[
\boxed{
\mathsf J_s((T+k)v)=s\mathsf J_s(v)
=[L_0,\mathsf J_s(v)].
}
\tag{2}
\]

Keep a finite actual grade horizon large enough for the specified words and their intermediate grades, as in [finite mode curvature](finite-mode-curvature.md#a-finite-horizon-for-specified-actual-relations). Let \(\Pi=\sum_{r=0}^N\Pi_r\), and retain both the ordinary and dual module at those grades. Define

\[
L=\Pi L_0\Pi=\sum_{r=0}^N r\Pi_r,
\]
\[
J_N(v;z)=\sum_{r,s:\,0\le r,r+s\le N}
z^s\Pi_{r+s}\mathsf J_s(\epsilon v)\Pi_r.
\tag{3}
\]

This is a finite sum of actual colored mode blocks. Its coefficients map \(A_r\) into \(\epsilon U_{r+s}\). The ordinary mode algebra acts on that module on both sides. The formal variable only records the energy shift and may be omitted after selecting a finite scalar coefficient.

Since \([\Pi,L_0]=0\), equation (2) gives the exact operator identities

\[
\boxed{
J_N((T+k)v;z)
=[L,J_N(v;z)]
=z\partial_zJ_N(v;z).
}
\tag{4}
\]

There is no boundary term at grade \(N\) in (4). More generally, the ordinary compression identity

\[
\Pi[L_0,J]\Pi-[\Pi L_0\Pi,\Pi J\Pi]
=\Pi L_0(1-\Pi)J\Pi-\Pi J(1-\Pi)L_0\Pi
\]

has both right-hand terms zero. Unlike a product of two grade-changing fields, this commutator does not pass through an omitted intermediate grade.

## An explicit labelled Hochschild homotopy

Keep the actual old scalar label

\[
e=E_d=d\mathbf1\,dz/z
\tag{5}
\]

as a central labelled generator. At this stage it is not replaced by its zero action at the retained mark, nor by the scalar \(d\) in a normalized operator bar. Algebraically this is the tensor product of the actual finite mode algebra with the enveloping algebra of its retained central one-dimensional old-current subalgebra. The construction is on this specified labelled subdiagram; extension to all old-current relations is not inferred.

Suppress \(N,z\) in the notation. The actual colored mode \(J=J_N(v;z)\) belongs to its one-color bimodule. Use the Hochschild convention

\[
b(a[b|c])=ab[c]-a[bc]+ca[b].
\]

Define

\[
\boxed{Q_N(v)=J[e|L]-J[L|e].}
\tag{6}
\]

A direct multiplication of the two boundaries gives

\[
bQ_N(v)
=[L,J][e]+[J,e][L]+J[Le-eL].
\tag{7}
\]

The last two terms vanish for the retained central label (5). Therefore

\[
\boxed{bQ_N(v)=J_N((T+k)v)[e].}
\tag{8}
\]

The old chain is \(\Omega(v)=-[E_d;\epsilon(T+k)\bar v]\). With the existing convention \(\Phi_1([x;m])=-\iota(m)[x]\), its formal state-to-mode image is the right-hand side of (8). Thus (6) is the explicit operator commutator homotopy required by that old coefficient; it does more than observe that its zero mode vanishes.

The coefficient map in this sentence remains substantive. Sending a coefficient vacuum to the unit of an operator algebra does not automatically intertwine the current module action: a colored current can create a state from that vacuum, whereas its commutator with the algebra unit is zero. Consequently (8) is not by itself a current-to-operator comparison on every old chain.

There is now a complementary actual current calculation. The marked-parameter construction supplies an allowed Chevalley two-chain \(C(v)\) with \(bC(v)=-i\Omega(v)\), using the actual dual current, its coordinate connection and the retained central \(E_d\). Applying the established current-bar map gives \(b\Phi_2C(v)=-f\Phi_1\Omega(v)\). Thus \(-\Phi_2C(v)\) and (6) have the required same boundary after a compatible coefficient map has been constructed. Their equality, or a specified higher homotopy between them, is not supplied by equal boundary formulas alone.

The distinction concerning the old label is equally important. Evaluating \(E_d\) as zero at the main marked module sends (6) and (8) to zero. Evaluating it as a scalar identity makes its normalized bar slot degenerate. Neither operation retains the node label and its Tor coefficient. Formula (7) also records the exact extra terms if a proposed node operator for \(e\) fails to commute with the mode or with \(L\).

## Critical compression does not create a return term

Let \(E=\Pi_n\), retaining both colors at the critical grade. Then \(ELE=nE\), so

\[
E[L,J]E=0.
\tag{9}
\]

After normalized bar compression, each term of \(EQ_NE\) has the scalar identity \(nE\) in a bar position and is zero. The established higher compression correction has the form

\[
H_2(J,L)=EJhLE-ELhJE,
\qquad \partial h=1-E,
\]

and here

\[
\boxed{H_2(J,L)=0.}
\tag{10}
\]

Indeed \(hLE=hEn=0\) and \(ELh=nEh=0\). Thus the finite-mode composition homotopy does not turn this old commutator into a nonzero returning path through another grade.

The canonical colored return from [the coevaluation calculation](canonical-mode-coevaluation.md#the-dual-color-gives-the-canonical-return) is instead

\[
\lambda\sum_i B_{p_i}^U\widehat B_{w_i}^{\dagger}
=\lambda\nu\epsilon\iota_P,
\qquad \nu=n/12.
\tag{11}
\]

It involves two actual grade-changing factors. It cannot arise from the vanished correction (10). A comparison from the full collision primitive must therefore retain its remaining product and marked faces; the old commutator homotopy alone does not construct the selected return.

## The quotient color preserves the mode identity

Write \(M=U/C\), with \(C=L\cap\nu^{-1}U\), and retain the actual cotangent quotient \(A\oplus\epsilon M\). Let \(N_U\) be the bimodule of finite words with exactly one dual mode, and let \(N_C\) be the sub-bimodule generated by such words whose dual label is in \(C\). Stability of \(C\) under ordinary modes implies that their outputs lie in \(C\). Thus the quotient is a valid coefficient bimodule and maps to the actual operators \(A_{\le N}\to\epsilon M_{\le N}\).

Equations (4), (6) and (8) are linear in the dual state and descend to \(N_U/N_C\). If \(v\) changes by \(c\in C\), their free-lift difference is the displayed chain \(Q_N(c)\), rather than an unspecified choice. This supplies the operator version of the corresponding lift relation; it does not declare every lift-period class of the original collision cofiber zero.

The quotient must still retain the allowed scalar-label tensor. In particular,

\[
0\longrightarrow M[d]\longrightarrow dR\otimes_R M
\longrightarrow M\longrightarrow M/dM\longrightarrow0
\tag{12}
\]

has middle map multiplication by \(d\), and the first map sends \(\bar v\) to \(d\otimes\bar v\). The operator identities do not replace that tensor by its image in an unrestricted ambient state tensor. The full kernel \(M[d]\), not only the selected scalar value, remains part of a root comparison.

There is a concrete coefficient detector before that replacement. If \(N\ge k\), the vacuum creation block in (3) is \(\Pi_k\mathsf J_k(\epsilon\bar v)\Pi_0\), and sends \(\mathbf1\) to \(\epsilon\bar v\). Thus the state-to-full-mode assignment is injective on this degree of \(M\), including \(M_k[d]\). Retaining the free labelled slot \(e\) preserves this detector on \(dR\otimes_R M_k\); evaluating that label by multiplication by \(d\) destroys it. This is a chain-coefficient statement, not a claim that the resulting class survives every current boundary.

## The actual grade-two reference quotient

Now assume the established conformal-line branch \(V_2=K\omega\), \(A_2=R\omega\), \(n\ge3\). Its dual lattice and reference path are

\[
U_2=\frac1{12n}R\omega,
\qquad e_{\rm ref}(\omega)=\nu\epsilon\omega,
\qquad E_{\rm ref}=Re_{\rm ref}.
\tag{13}
\]

Here \(e_{\rm ref}=n^2q_{\rm ref}\) in the notation of [the colored coefficient map](colored-coefficient-connecting-map.md#the-physical-coefficient-lattice). It is generated by actual paths \(\widehat B_w^\dagger B_p\), not an added dual row. Since

\[
\nu^{-1}U_2=\frac1{n^2}R\omega,
\]

the exact quotient lattice is

\[
\boxed{C_2=L_2\cap n^{-2}R\omega.}
\tag{14}
\]

If \(n\in R^\times\), the second lattice is \(R\omega\), which is already contained in \(L_2\). Therefore

\[
\boxed{n\in R^\times\quad\Longrightarrow\quad C_2=R\omega.}
\tag{15}
\]

This conclusion does not require \(L_2=R\omega\); the self-dual lattice can be larger. Write \(\nu=\kappa/m\), \(\kappa\in R^\times\). The image of the physical path module in \(\operatorname{Hom}(H,\epsilon M_2)\) is then exactly

\[
\boxed{\overline E_{\rm ref}\cong R/mR.}
\tag{16}
\]

The class \(y\) of \(e_{\rm ref}\) is a generator. Its fractional coefficient trace is well-defined:

\[
\bar\tau(ry)=r\nu\pmod R.
\tag{17}
\]

In particular the canonical class \(r y\), \(r=\lambda d_n\), has value \(\mu=\lambda\nu d_n\). This is an actual quotient-state coefficient, not an arbitrarily imposed coefficient reduction.

There is a different outcome at the relevant even dyadic weight. Let \(v_\pi(2)=e_R\), \(v_\pi(n)=e_R\), so \(v_\pi(\nu)=-e_R\). Write \(L_2=R a\omega\). Its self-duality gives

\[
2v_\pi(a)+v_\pi(12n)=0,
\qquad v_\pi(a)=-3e_R/2.
\]

Existence of this rank-one self-dual lattice already imposes the corresponding integrality of that valuation. Since \(-e_R\ge-3e_R/2\), one has \(\nu\omega\in L_2\). Also \(\nu\omega\in n^{-2}R\omega\). Thus

\[
\boxed{\nu\omega\in C_2,
\qquad \overline e_{\rm ref}=0
\quad\text{in the relevant even dyadic case}.}
\tag{18}
\]

Its free coefficient trace \(\nu\bmod R\) is nonzero, so that trace cannot descend through this quotient. For the canonical multiple it descends at the zero reference class only when the selected \(\mu\) is already zero. Passing to the quotient therefore does not prove the even dyadic cancellation.

More generally, put \(a=v_\pi(12)\), \(b=v_\pi(n)<a\). The coefficient exponent of \(C_2\) is \(\max(-(a+b)/2,-2b)\). It follows directly that the order ideal of the image of \(e_{\rm ref}\) is

\[
\boxed{\pi^{\max(a-3b,0)}R.}
\tag{19}
\]

The free coefficient trace has denominator exponent \(a-b\). Equations (15) and (18) are the relevant prime-power cases of this exact difference.

## The torsion reference has a finite first layer

Continue on the local-unit branch (15), with \(k=R/mR\), and take the actual nodal scalar ring

\[
S=R[t,t^{-1},(t-1)^{-1},e,g^{-1}],
\qquad g=1+(t-1)e.
\tag{20}
\]

The concrete reference operator order with the quotient color is

\[
\mathcal E=S\ltimes(yS/mS),\qquad y^2=0.
\tag{21}
\]

Its ordinary scalar part acts on the reference source and quotient target, while \(y\) is the actual path class from (16). In the one-color bar, tensor balance forces every scalar slot to reduce modulo \(m\). That bar is therefore the weight-one bar for the polynomial algebra \(S_k[y]\), where \(S_k=S/mS\); the relation \(y^2=0\) never occurs in weight one. The integral polynomial Koszul model gives

\[
HH_j(\mathcal E/R)^{(1)}
\cong (\Omega^j_{S_k[y]/k})^{(1)},
\qquad B=d.
\tag{22}
\]

As in the free reference calculation, the weight-one de Rham contraction

\[
h(y\alpha+dy\wedge\beta)=y\beta
\]

satisfies \(dh+hd=1\), also over the nonfield ring \(k\). A total degree-zero negative cyclic cycle modulo \(u^2\) has zero constant part because \(d(yf)=0\) forces \(f=0\). Consequently

\[
\boxed{
H_0(CC^-(\mathcal E/R)^{(1)}/u^2)
\cong
u\frac{(\Omega^2_{S_k[y]/k})^{(1)}}
{d(\Omega^1_{S_k[y]/k})^{(1)}}
\cong\Omega^2_{S_k/k}.
}
\tag{23}
\]

The last isomorphism is induced by differentiation; its target is \(dy\wedge\Omega^2_{S_k/k}\). It is now an \(R/mR\)-module. Thus the torsion-free obstruction of the free reference bar genuinely changes after the actual quotient (15).

For example, a scalar first layer \(uY_{m,2}\) has the one-color representative \(u yY_{m,2}\), and this is closed modulo \(u^2\). It can receive an abstract finite-order source class. This observation does not prescribe its source relation homotopy or the image of the original root Tor data.

## The logarithmic connecting cycle has a detected color obstruction

The prescribed scalar modulo-\(m\) connecting cycle has nodal leading Hochschild form

\[
\boxed{x_m=d\log g-e^m d\log t.}
\tag{24}
\]

It is closed over \(k\), since

\[
dx_m=-m e^{m-1}de\wedge d\log t=0\quad\text{in }\Omega^2_{S_k/k}.
\tag{25}
\]

The same leading chain is \(g^{-1}|g-(e^m/t)|t\), with the exact old-node normalization. It is part of the prescribed nullhomotopy \(D\widetilde X=mU_m\), not an optional choice of scalar residue.

Suppose a one-color negative cyclic cycle in the actual reference algebra (21) externalizes to the canonical coefficient \(r y\) times that prescribed scalar class, where \(r=\lambda d_n\). In Hochschild degree one, every possible leading class has the form

\[
y\alpha+dy\,f,
\qquad \alpha=r x_m,\quad f\in S_k.
\tag{26}
\]

The first Connes equation of a negative cyclic lift requires its Connes image to vanish in \(HH_2\). By (22) and (25), this image is

\[
\boxed{dy\wedge(r x_m-df).}
\tag{27}
\]

Take its logarithmic residue at the removed divisor \(g=0\), keeping \(t\) fixed. The term \(-e^m d\log t\) has zero vertical residue, whereas \(d\log g\) has residue one. The derivative of a Laurent function has zero logarithmic residue, over \(R/mR\) as well as over \(R\): the only exponent that could contribute is differentiated with coefficient zero. Therefore

\[
\boxed{
\operatorname{Res}_{g=0}(r x_m-df)=r\pmod m.
}
\tag{28}
\]

If \(r\not\equiv0\pmod m\), the class (27) is nonzero for every choice of the internal-color term \(dy\,f\). Hence no such one-color negative cyclic lift exists, already at its first Connes equation. Since \(\kappa\) is a unit,

\[
\boxed{
\mu\ne0
\quad\Longrightarrow\quad
r y\otimes X_m\text{ has no compatible one-color cyclic lift in (21).}
}
\tag{29}
\]

This is a restriction of the prescribed full connecting datum to its actual node, so a global lift preserving that datum would obey it as well. Higher deck corrections cannot change the residue (28) without changing the prescribed node. The obstruction is the internal color differential \(dy\), not a failure to make the external coefficient horizontal.

Thus an abstract map to the torsion group (23) can still lose the Tor connecting homotopy: multiplying the reference coefficient by \(m\) makes a source relation zero as a chain, but its prescribed connecting cycle is the nonliftable class in (29). Replacing that cycle by the zero nullhomotopy is a change of source data. The full kernel (12) and the actual degree-two cofiber lift relation must therefore remain in the comparison.

The new exact results are the labelled full-mode homotopy (8), its zero compression correction (10), the physical quotient calculation (15)–(19), and the logarithmic color obstruction (27)–(29). They identify what the old-mode step supplies and what a native attachment still has to change. They do not construct a normalized comparison on the entire current/collision complex or prove the selected phase zero.
