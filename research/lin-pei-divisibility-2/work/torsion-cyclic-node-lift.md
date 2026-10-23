# Torsion cyclic node lift

Constant torsion coefficients admit an actual normalized negative cyclic lift of the scalar node class. The construction uses a Frobenius correction, followed by boundary choices in a specified normalized bar kernel. It does not stop at a closed differential form. Modulo a prime, the same correction has a deck-invariant Tate differential extension. A compatible Tate bar construction and a comparison with the native colored chiral complex remain separate.

## Constant coefficient and scalar node diagram

The [entry](../ENTRY.md) was reread in full. Let \(R\) be the coefficient DVR and let \(M_0\) be a constant \(R\)-module killed by a positive integer \(m\). Put

\[
S=R[t,t^{-1},(t-1)^{-1}],\qquad
\mathcal B=S[g,g^{-1}],\qquad \delta=t-1.
\tag{1}
\]

Use the actual normalized Hochschild mixed complex over \(R\), tensoring its coefficient modules over \(R\) with \(M_0\):

\[
C_\bullet(\mathcal B/R;M_0)
=C_\bullet(\mathcal B/R)\otimes_RM_0.
\tag{2}
\]

This is not tensoring an absolute mixed complex over \(S\) with an arbitrary varying module. Its Connes operator is \(R\)-linear, and is not \(S\)-linear.

The two branches are the actual algebra maps \(g\mapsto t\) and \(g\mapsto1\). Let

\[
\boxed{
K=\ker\left(
C_\bullet(\mathcal B/R;M_0)
\longrightarrow C_\bullet(S/R;M_0)^{\oplus2}
\right).
}
\tag{3}
\]

The map is a map of normalized mixed complexes. It is degreewise split surjective over \(R\): if

\[
e=(g-1)/\delta,
\]

then the leading coefficients \(e\) and \(1-e\), with all barred inputs taken from \(S\), lift the separate branch chains. This splitting also proves surjectivity after tensoring with \(M_0\).

The target of (3) is the direct sum of the two branch bar complexes. It must not be identified literally with \(C_\bullet((S\oplus S)/R;M_0)\), which also has cross-idempotent bar chains. The usual product-algebra comparison gives the same branch homology, but the strict kernel used here is exactly (3).

## A torsion correction with no new localization

Set

\[
\boxed{h_m=e^m=\left(\frac{g-1}{t-1}\right)^m.}
\tag{4}
\]

Its branch values are \((1,0)\), and

\[
dh_m=m e^{m-1}de=0
\quad\text{after tensoring with }M_0.
\tag{5}
\]

For \(v\in M_0\), the normalized degree-one chain

\[
\boxed{
\xi_1(v)=\left(g^{-1}|g-(h_m/t)|t\right)\otimes v
\in K_1
}
\tag{6}
\]

lies literally in the strict branch kernel. Its differential form is

\[
\alpha_m(v)=\left(dg/g-h_m\,dt/t\right)\otimes v.
\tag{7}
\]

Both branch restrictions vanish. It is closed, since

\[
d\alpha_m(v)
=-\frac{m e^{m-1}}{t\delta}\,dg\wedge dt\otimes v=0.
\tag{8}
\]

The alternative correction \((g^m-1)/(t^m-1)\) works when its denominator is inverted. For \(m\) a power of the residue prime, that denominator is already invertible on the coefficient module by reduction modulo the prime and nilpotent lifting. Formula (4) avoids that extra localization altogether and works for every integer annihilating \(M_0\).

## The actual normalized negative cyclic chain

The diagonal Koszul resolution for the two coordinates \(t,g\), followed by localization, computes

\[
HH_j(\mathcal B/R;M_0)
\cong\Omega^j_{\mathcal B/R}\otimes_RM_0,
\qquad HH_j(\mathcal B/R;M_0)=0\quad(j>2).
\tag{9}
\]

For \(S/R\), the corresponding vanishing starts at degree two. The integral Koszul comparison uses the antisymmetric two-bar representative of \(dt\wedge dg\); it does not divide an antisymmetrization by two. Under this comparison the operator induced by \(B\) on Hochschild homology is the de Rham differential. The same computation remains valid with (2): the scalar algebras and the Koszul terms are flat over \(R\), and the comparison may be tensored with the constant coefficient module.

The homology sequence of the degreewise split sequence (3) consequently gives

\[
\boxed{
H_2(K,b)\cong\Omega^2_{\mathcal B/R}\otimes_RM_0,
\qquad H_j(K,b)=0\quad(j\ge3).
}
\tag{10}
\]

The class of \(B\xi_1(v)\) in the first group of (10) is exactly (8), and hence vanishes. Therefore choose an actual normalized chain \(\xi_3(v)\in K_3\) with

\[
b\xi_3(v)=-B\xi_1(v).
\]

After any such choice, \(B\xi_3(v)\) is a \(b\)-cycle in \(K_4\), whose homology vanishes by (10). Continuing gives actual normalized chains satisfying

\[
\boxed{
b\xi_{2j+1}(v)=-B\xi_{2j-1}(v)\quad(j\ge1).
}
\tag{11}
\]

These are recursive boundary choices in the specified bar complex, not a declaration that a differential form is a cyclic chain. Each new choice extends the preceding finite chain, so they give a compatible completed cycle

\[
\boxed{
\Xi^-(v)=\sum_{j\ge0}u^j\xi_{2j+1}(v)
\in Z_1(CC^-(K)),\qquad |u|=-2.
}
\tag{12}
\]

Every finite truncation is also an actual cycle. Both branch chains are zero in every component. The choices can be made once for \(M_0=R/mR\) and \(v=1\). The degreewise branch splitting identifies

\[
K(R;R/mR)\otimes_{R/mR}M_0\cong K(R;M_0).
\]

Tensor each chosen component with \(v\). This gives an \(R/mR\)-linear chain map

\[
M_0[1]\longrightarrow CC^-(K(R;M_0))
\]

that is natural in constant modules killed by \(m\), and compatible with every finite cyclic truncation. The universal primitive choices are noncanonical, but a coefficient-linear choice therefore exists. This construction is componentwise; it does not interchange tensor product with the infinite completion.

There is a useful explicit check on the coefficient correction itself. In normalized bars, put

\[
H_m(x)=\sum_{i=1}^{m-1}x^{m-1-i}|x|x^i.
\]

Direct telescoping of the Hochschild differential gives the integral identity

\[
\boxed{bH_m(x)=m\,(x^{m-1}|x)-\bigl(1|x^m\bigr).}
\tag{13}
\]

Since \(B(x^m)=1|x^m\), formula (13) shows

\[
b\bigl(H_m(e)\otimes v\bigr)
=-B\bigl(h_m\otimes v\bigr).
\tag{14}
\]

The chain \(H_m(e)\) vanishes at both branches, since \(e\) becomes either zero or one in its barred inputs. All further obstructions for this degree-zero lift lie in the vanishing groups \(H_{2j+1}(K,b)\), \(j\ge1\). Thus the Frobenius coefficient itself has a negative cyclic lift with branch values exactly \((v,0)\). This illustrates concretely why \(dh_m=0\) is useful although \(B(h_m)\) is generally not the zero bar chain.

## The residue and the selected coefficient

The normalized residue cochain

\[
\rho(a_0|a_1\otimes v)
=\operatorname{Res}_{g=0}(a_0\,d_ga_1)\,v
\tag{15}
\]

vanishes on the other total components. It kills Hochschild boundaries and Connes images of degree-zero chains. Hence it is a continuous scalar-geometric cocycle on the displayed negative cyclic complex, and

\[
\boxed{\rho(\Xi^-(v))=v.}
\tag{16}
\]

The correction term in (6) has no \(dg\) component and changes no residue. The lift is therefore not a cyclic boundary when \(v\ne0\). A linking functional on the constant coefficient module may be composed with (15); its existence and its prescribed value remain the separate finite linking condition from the earlier work.

For the selected VOA coefficient, this construction applies to a constant torsion state such as \(v_0=(\lambda/d)L_{-n}\mathbf1\pmod C\), whenever it is taken in its established integral domain. The actual moving endpoint is \(v_n=f_{2,n+1}(t,Q)v_0\). Multiplication of an absolute cyclic cycle by that nonconstant scalar is not automatically a mixed-chain operation. In particular, closedness forces the residue to be horizontal, whereas \(d(fv_0)=(df)v_0\) need not vanish. Transporting this construction to \(v_n\), or using the inverse factor in the linking correction, still requires the coefficient connection and its normalization. Equation (16) does not silently make that comparison.

## A Tate differential extension modulo the residue prime

Suppose now that \(pM_0=0\). In this subsection \(d\) is relative to the formal base \(R[[Q]]\): the sewing parameter \(Q\) is fixed, while \(t\) and the cover coordinate vary. No comparison involving an additional \(dQ\) component is asserted. Let \(G\) denote the theta ratio normalized to have nodal value \(g=(z-t)/(z-1)\), and let \(Z\) be the accepted integral Tate zeta function. Their deck identities are

\[
G(Qz)=tG(z),\qquad Z(Qz)=Z(z)-1.
\tag{17}
\]

The following differential on the Tate cover, retaining variation of the marked parameter \(t\), is defined with constant coefficient \(v\in M_0\):

\[
\boxed{
\alpha_{\mathrm{Tate}}(v)
=\bigl(d\log G+(Z^p-1)d\log t\bigr)\otimes v.
}
\tag{18}
\]

It is closed because \(d(Z^p)\otimes v=0\). It is deck invariant because \((Z-1)^p=Z^p-1\) on \(M_0\), and the added \(d\log t\) from the first identity in (17) cancels that change.

At \(Q=0\), the actual coordinate identities are

\[
Z=\frac{t-g}{t-1}=1-e,
\qquad Z^p-1=-e^p\quad\text{on }M_0.
\tag{19}
\]

Thus (18) specializes exactly to (7) with \(m=p\). This proves a closed, deck-invariant Tate differential extension of the nodal Frobenius form. It does not yet produce a normalized negative cyclic Tate chain with compatible node and deck homotopies. That chain construction, and then its native chiral comparison, remain to be supplied.

There is a limitation for a simple higher-torsion extension. In a rational localization admitting the indicated nilpotent translations, suppose a coefficient-valued function \(F(Z)\) satisfies \(F'(Z)=0\) and

\[
F(Z+1)-F(Z)=v.
\]

If its coefficients are killed by a power of \(p\), Hasse differentiation gives \(r\partial^{[r]}F=0\). Therefore \(p^r\partial^{[r]}F=0\), and the finite nilpotent Taylor expansion implies \(F(Z+p)=F(Z)\). Iterating the unit translation instead gives \(F(Z+p)-F(Z)=pv\). Consequently

\[
\boxed{pv=0.}
\tag{20}
\]

A correction depending rationally only on \(Z\) with zero derivative cannot support an increment of exact order \(p^k\), \(k\ge2\). This excludes that particular higher-torsion ansatz, including a quarter-valued dyadic increment. It does not exclude corrections using other Tate functions, other differential components, or a larger derived carrier.

The proved scalar result is (12), with its strict node normalization and nonzero residue (16). The new Tate result is the differential candidate (18). Both retain the torsion period; neither is a proof that the selected arithmetic period vanishes.
