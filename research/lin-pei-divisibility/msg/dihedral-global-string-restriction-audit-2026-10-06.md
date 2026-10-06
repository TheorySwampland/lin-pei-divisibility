# Dihedral String restriction and affine compatibility

**PASS for the cohomological gate.** The formerly pending affine normalization is now resolved for both good Spin lifts by [the completed compatibility audit](modular-dihedral-string-compatibility-audit-2026-10-06.md), using one global String reference on a modified order-sixteen dihedral representation. The bounded cohomological calculation below is unchanged.

For the order-eight group

\[
G=D_8=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle,
\qquad t=r^2,
\]

put

\[
K_s=\langle t,s\rangle,\qquad K_{rs}=\langle t,rs\rangle.
\]

Both subgroups are Klein four groups. The integral restriction map relevant to changing a String trivialization is

\[
\boxed{
H^3(BG;\mathbb Z)=\mathbb Z/2
\longrightarrow
H^3(BK_s;\mathbb Z)\oplus H^3(BK_{rs};\mathbb Z)
=(\mathbb Z/2)^2,
\qquad c\longmapsto(c,c).
}
\tag{1}
\]

Consequently, a global String change switches the two local classes together. It cannot switch only one of them. The class on the rotation subgroup cannot change, since $H^3(BC_4;\mathbb Z)=0$.

This is the bounded compatibility gate requested in [the dihedral assignment](root-dihedral-fermion-next-2026-10-06.md). It does not establish the actual group action, vanishing of its String obstruction, or either absolute physical normalization.

## Degree and upper bound

For a finite group $H$, the exact sequence $0\to\mathbb Z\to\mathbb R\to U(1)\to0$, together with averaging in positive-degree real group cohomology, gives natural isomorphisms

\[
H^2(H;U(1))\cong H^3(BH;\mathbb Z).
\tag{2}
\]

The degree here is the String-choice or discrete-torsion degree. It is not the orbifold-anomaly degree $H^3(H;U(1))\cong H^4(BH;\mathbb Z)$.

For the split extension $C_4\to G\to C_2$, use the Lyndon--Hochschild--Serre spectral sequence with coefficients $U(1)$. In total degree two, its only potentially nonzero term is

\[
E_2^{1,1}=H^1(C_2;H^1(C_4;U(1))).
\]

Indeed, $E_2^{2,0}=H^2(C_2;U(1))=0$ and $E_2^{0,2}=H^2(C_4;U(1))=0$. The character group $H^1(C_4;U(1))$ is $\mathbb Z/4$, and reflection acts by inversion. The cyclic resolution therefore gives

\[
E_2^{1,1}
=\frac{\ker(1+(-1):\mathbb Z/4\to\mathbb Z/4)}{((-1)-1)(\mathbb Z/4)}
=\frac{\mathbb Z/4}{2(\mathbb Z/4)}
=\mathbb Z/2.
\]

Thus $H^2(G;U(1))$ has at most two elements. The explicit nontrivial cocycle below supplies the lower bound, so no assertion about spectral-sequence differential vanishing is needed.

The standard Schur-multiplier value is also recorded in [Feng--Hanany--He--Prezas, Section 4](https://arxiv.org/pdf/hep-th/0010023#page=12), whose Proposition 4.1 uses a binary dihedral Schur cover. The ordinary dihedral cover used below gives a particularly simple representative of the same nonzero $U(1)$ class.

## Explicit central extension

Take the order-sixteen dihedral group

\[
\widetilde G=\langle R,S:R^8=S^2=1,\ SRS=R^{-1}\rangle.
\]

Its central element $z=R^4$ has order two, and the map $R\mapsto r$, $S\mapsto s$ gives

\[
1\longrightarrow\langle z\rangle\longrightarrow\widetilde G\longrightarrow G\longrightarrow1.
\]

Write each element of $G$ uniquely as $r^a s^b$, with $0\le a<4$ and $b\in\{0,1\}$, and choose the section $\sigma(r^a s^b)=R^aS^b$. If $[m]_4\in\{0,1,2,3\}$ denotes the residue of an integer, then

\[
(r^a s^b)(r^c s^d)=r^{[a+(-1)^b c]_4}s^{[b+d]_2}.
\]

Push the central kernel into $U(1)$ by $z\mapsto-1$. The factor set is the normalized two-cocycle

\[
\boxed{
\beta(r^a s^b,r^c s^d)
=(-1)^{\left\lfloor\frac{a+(-1)^b c}{4}\right\rfloor}.
}
\tag{3}
\]

Negative arguments use the ordinary integer floor. The cocycle identity follows directly from associativity in $\widetilde G$.

For commuting $g,h$, the scalar

\[
\epsilon_\beta(g,h)=\frac{\beta(g,h)}{\beta(h,g)}
\tag{4}
\]

is unchanged by a $U(1)$ coboundary. The lifts of $t$ and $s$ are $R^2$ and $S$, and their commutator is $R^4=z$. Likewise, $R^2$ and $RS$ have commutator $z$. Hence

\[
\epsilon_\beta(t,s)=\epsilon_\beta(t,rs)=-1.
\tag{5}
\]

This proves that $[\beta]$ is nonzero globally and on both Klein-four subgroups. The upper bound then proves $H^2(G;U(1))=\mathbb Z/2$.

## Restriction calculation

For either $h=s$ or $h=rs$, use the coordinates $t^p h^b$ with $p,b\in\{0,1\}$. Substituting $r^{2p}s^b$ for $h=s$, and $r^{2p+b}s^b$ for $h=rs$, gives the same restricted formula in both cases:

\[
\beta_h((p,b),(q,d))=(-1)^{pq+bq}.
\tag{6}
\]

The factor $(-1)^{pq}$ is the coboundary of the one-cochain $a(p,b)=i^p$. Thus the restriction is cohomologous to $(-1)^{bq}$, the nontrivial class of $H^2(C_2^2;U(1))=\mathbb Z/2$. Its torus factor is

\[
\epsilon_h((p,b),(q,d))=(-1)^{bq+dp}.
\tag{7}
\]

It equals minus one precisely when the two elements are linearly independent over $\mathbb F_2$. Equations (2), (5), and (6) prove (1), including the choice of generators.

As a finite arithmetic check of the displayed representative, all $8^3=512$ cocycle identities were checked directly, as were all sixteen ordered pair values of (6) in each of the two subgroups. These checks supplement the central-extension proof.

## Affine obstruction

Fix a global Spin lift $\widetilde\rho$ whose String obstruction vanishes, and retain this same lift when restricting to either subgroup. Let $\mathcal S_G$ and $\mathcal S_h$ denote the sets of equivalence classes of String trivializations for these fixed bundles. They are torsors under the corresponding third integral cohomology groups. Choose any global class $\ell_0\in\mathcal S_G$.

Suppose the physical comparison prescribes local classes $L_s\in\mathcal S_s$ and $L_{rs}\in\mathcal S_{rs}$. Define $e_s,e_{rs}\in\mathbb F_2$ by

\[
L_h=\operatorname{res}_{K_h}(\ell_0)+e_h[\beta_h].
\tag{8}
\]

The exact obstruction to extending these two prescribed local equivalence classes is

\[
\boxed{\mathcal O(L_s,L_{rs})=e_s+e_{rs}\in\mathbb F_2.}
\tag{9}
\]

Replacing $\ell_0$ by the other global class adds one to both coordinates, so $\mathcal O$ is independent of this reference choice. By (1), a global matching class exists if and only if $\mathcal O=0$. When it exists it is unique as a global equivalence class, because the map (1) is injective. This does not assert a preferred cocycle representative or uniqueness of an equivalence between trivializations.

Equivalently, choose separate local reference origins $M_s,M_{rs}$ without assuming that they extend. Let $L_h=M_h+b_h[\beta_h]$, and put $\kappa=\mathcal O(M_s,M_{rs})$. Then the extension criterion is

\[
b_s+b_{rs}=\kappa.
\tag{10}
\]

The bit $\kappa$ is the absolute offset that a physical or spectral normalization calculation must determine. One cannot replace it by zero merely because the two local choices carry the same convenient label.

Both subgroups meet in the parity subgroup $\langle t\rangle$. Its third integral cohomology vanishes, so all local String classes restrict to the same equivalence class there. Agreement on this intersection is therefore insufficient to prove (9). Similarly, $H^3(BC_4;\mathbb Z)=0$ means that the rotation class presents no additional choice at this degree. These assertions concern equivalence classes; a requirement to preserve specified representative-level identifications on overlaps is additional data and is not supplied by the torsor calculation.

## Remaining comparison

The cohomological calculation supplies exactly one global switch, which changes both binary torus factors on independent pairs simultaneously and leaves the rotation subgroup class unchanged. To complete the proposed application, the actual local normalizations must be compared with restrictions of one global reference, or their relative offset $\kappa$ must be computed by another valid global argument.

Separate framed existence on the two Klein-four subgroups does not compute $\kappa$. This note deliberately leaves that physical comparison to the actual-action and normalization lane. It also does not infer the degree-four String obstruction from any restriction computation in degree three.

## Independent review

An independent reused reader derived the same order-two multiplier, the same nontrivial restriction to both subgroups, the same dihedral-cover cocycle, and the same affine obstruction. Its complete saved-file readback passed, including the LHS upper bound, both exact restricted cocycles, the coboundary computation, the affine criterion, and the representative-level overlap qualification. Its separate finite check also verified all 512 cocycle identities and all 32 restricted cocycle values. No correction was required.
