# Open-chain current boundary

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `564cb86`. This note extends [cyclic current locality](cyclic-current-locality.md) to the actual open-chain extensions. Their simple current factors consist, for all sufficiently large lengths, of translates of fixed interior factors and two fixed boundary lists. The resulting Sugawara charge has an exact linear slope and a nonnegative boundary deficit. Charge saturation gives an additional Witt-class restriction on the interior affine algebra, without assuming unitarity or rationality of an arbitrary coset.

## The fixed interval data

Use the paired base \(U\), actual open-chain extensions \(B_\ell\), and cyclic endpoints \(W_k\) from [endpoint current transport](cyclic-endpoint-current-transport.md). Thus \(c(B_\ell)=24n\ell\), and

\[
\mathfrak b_\ell=(B_\ell)_1
=\bigoplus_{I\subseteq[0,\ell-1]}E_I,
\qquad
1\le|I|\le s,
\qquad
\dim E_I=d_{|I|}.
\tag{1}
\]

The exact-support blocks are nondegenerate and mutually orthogonal for \(\kappa(a,b)\mathbf1=a_1b\), disjoint blocks commute, and the products on every fixed interval are independent of the ambient chain. Put

\[
D=\sum_{r=1}^s d_r,
\qquad
q_0=\sum_{r=1}^s(r-1)d_r.
\tag{2}
\]

For \(\ell\ge s\),

\[
\dim\mathfrak b_\ell=\ell D-q_0.
\tag{3}
\]

If \(D=0\), every current algebra here is zero. Otherwise retain the constants \(B,r_*,d_*,L,K\) of the locality note, in particular

\[
B=(2s-1)D,
\qquad
L=sd_*+2(s-1).
\tag{4}
\]

Every simple ideal of \(\mathfrak b_\ell\) has dimension at most \(d_*\) and support in an interval of length at most \(L\). The proof is the same local argument already given for a cycle: the adjoint rank of a vector in one support block is at most \(B\); a simple factor therefore has bounded rank and dimension; connected projected generators and orthogonality localize the ideal. On an open chain there are only fewer support blocks at the ends, so the bounds remain valid for every \(\ell\). No cyclic symmetry is needed for this step.

The fixed local ideal test in the locality note also defines a finite list \(\mathcal A\) of interior simple ideals, each with support starting at zero. Equivalently, form the compatible union of all finite interval current algebras on the integer line. Each \(a\in\mathcal A\) is a finite-dimensional simple ideal of that union. Write

\[
\mathfrak s_a\text{ for its simple type},
\qquad k_a\text{ for its affine level},
\qquad
w_a=\max\operatorname{supp}(a)+1\le L.
\tag{5}
\]

Its translates are distinct simple ideals. For sufficiently long cycles, \(\mathcal A\) gives precisely one representative of every translation orbit. Thus the eventual cyclic pattern is

\[
\mathfrak g_*=
\mathbb C^{z_*}\oplus\bigoplus_{a\in\mathcal A}\mathfrak s_a,
\qquad
z_*=D-\sum_{a\in\mathcal A}\dim\mathfrak s_a.
\tag{6}
\]

Repeated types in \(\mathcal A\) are retained separately because their support spans can differ.

## The boundary list is finite and constant

Every translate of an interior ideal whose support lies in \([0,\ell-1]\) is an actual simple ideal of \(\mathfrak b_\ell\). For a pattern \(a\) this occurs at precisely

\[
p=0,1,\ldots,\ell-w_a,
\tag{7}
\]

so its multiplicity is \(\ell-w_a+1\).

Consider any other simple ideal \(T\) of \(\mathfrak b_\ell\). If its support has distance at least \(s-1\) from both ends, every current interval on the integer line that meets that support already lies inside \([0,\ell-1]\). All outside current intervals commute with \(T\). Its ideal property inside \(\mathfrak b_\ell\) therefore makes it an ideal of the full interval union, hence one of the translates in (7). This contradiction proves that every additional ideal meets an end strip of width \(s-1\).

Since its support has span at most \(L\), such an ideal is contained in a fixed-width left or right end interval. For example, put

\[
H=L+s.
\tag{8}
\]

The left boundary list is computed inside the fixed algebra on \([0,H+s-2]\): take its simple ideals contained in the subalgebra on \([0,H-1]\), and omit the interior translates from (7). Every current that can interact with one of these ideals lies in the larger displayed interval. Consequently this is exactly the left boundary list in every sufficiently long \(B_\ell\). The right list is defined in the same way on a fixed interval ending at zero, followed by translation to the right endpoint. No reflection symmetry between the two lists is assumed.

Let their semisimple direct sums be \(\mathfrak q_-\) and \(\mathfrak q_+\), with the inherited forms and affine levels. For instance \(\ell>2(H+s)\) separates the two tests. We obtain the exact orthogonal decomposition

\[
\boxed{
\mathfrak b_\ell^{\mathrm{ss}}
\cong
\mathfrak q_-\oplus\mathfrak q_+
\oplus
\bigoplus_{a\in\mathcal A}
\mathfrak s_a^{\oplus(\ell-w_a+1)}.
}
\tag{9}
\]

All factors in (9) are actual current ideals, including the two boundary lists. Their normalized forms and affine levels are unchanged by increasing \(\ell\).

## The central current contribution

Write \(b_\partial=\dim\mathfrak q_-+\dim\mathfrak q_+\). Comparing (3) and (9) gives

\[
\boxed{
\dim Z(\mathfrak b_\ell)=\ell z_*+\zeta,
\qquad
\zeta=
\sum_{a\in\mathcal A}(w_a-1)\dim\mathfrak s_a-q_0-b_\partial.
}
\tag{10}
\]

The constant \(\zeta\) can be negative when \(z_*>0\). The whole dimension in (10) is nonnegative. This formula does not identify a canonical spatial splitting or an integral charge lattice for the center.

As complex metric reductive Lie algebras, there is nevertheless an exact eventual difference formula. Fix any \(\ell_0\) beyond the preceding threshold. Then

\[
\boxed{
(\mathfrak b_\ell,\kappa)
\cong
(\mathfrak b_{\ell_0},\kappa)
\oplus(\mathfrak g_*,\kappa_*)^{\oplus(\ell-\ell_0)}
\qquad(\ell\ge\ell_0).
}
\tag{11}
\]

The simple-factor statement follows from (9), and the centers have the same dimension by (10); nondegenerate symmetric forms over \(\mathbb C\) are classified by dimension. Thus (9) supplies the actual left and right boundary factors, while (11) records the entire metric Lie algebra. Neither equation is a tensor-product assertion for the full VOAs \(B_\ell\).

## The current charge and its boundary deficit

For a reductive current algebra with center dimension \(z\) and simple factors \((\mathfrak s,k)\), define its Sugawara charge by

\[
c_{\mathrm{cur}}
=z+\sum_{(\mathfrak s,k)}
\frac{k\dim\mathfrak s}{k+h^\vee_{\mathfrak s}}.
\tag{12}
\]

Set

\[
c_a=\frac{k_a\dim\mathfrak s_a}{k_a+h^\vee_a},
\qquad
c_*=z_*+\sum_{a\in\mathcal A}c_a,
\qquad
c_\partial=c_{\mathrm{cur}}(\mathfrak q_-)+c_{\mathrm{cur}}(\mathfrak q_+).
\tag{13}
\]

Equations (9)–(10) give an exact eventual formula

\[
\boxed{
c_{\mathrm{cur}}(B_\ell)=\ell c_*-\delta,
\qquad
\delta=
\sum_a(w_a-1)c_a-\zeta-c_\partial.
}
\tag{14}
\]

Both the sign of \(\delta\) and the bound on \(c_*\) follow from actual inclusions.

The VOA generated by any such current algebra is a tensor product of a rank-\(z\) Heisenberg VOA and positive-level affine VOAs. Its unshifted character has, as \(q=e^{-2\pi t}\to1^-\), exponential growth

\[
C\,t^{z/2}
\exp\!\left(\frac{\pi c_{\mathrm{cur}}}{12t}\right),
\qquad C>0.
\tag{15}
\]

For \(B_\ell\), all irreducible lowest weights are nonnegative and the vacuum modular column is positive, by the accepted [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem). Its vacuum character therefore has exponential rate \(24n\ell\). The graded inclusion of the current-generated VOA implies

\[
c_{\mathrm{cur}}(B_\ell)\le24n\ell.
\tag{16}
\]

There is also a compatible actual inclusion

\[
B_\ell\otimes B_m\hookrightarrow B_{\ell+m},
\tag{17}
\]

obtained by taking the unit at the single omitted pairing edge joining the two chains. Its current-generated subVOA lies inside that of \(B_{\ell+m}\), and the gradings agree. Comparing the exponential rates (15) gives superadditivity:

\[
c_{\mathrm{cur}}(B_{\ell+m})
\ge c_{\mathrm{cur}}(B_\ell)+c_{\mathrm{cur}}(B_m).
\tag{18}
\]

No positive-definite form is needed; polynomial factors in (15) do not affect this comparison. Apply (18) with both lengths large and use (14), then with one arbitrary fixed length and the other large. Together with (16) this proves

\[
\boxed{
\delta\ge0,
\qquad
c_{\mathrm{cur}}(B_\ell)\le\ell c_*\le24n\ell
\quad(\ell\ge1).
}
\tag{19}
\]

Thus the fixed boundary data satisfy a concrete inequality. Equivalently,

\[
q_0+b_\partial-c_\partial
\ge
\sum_a(w_a-1)(\dim\mathfrak s_a-c_a).
\tag{20}
\]

The inequality concerns actual local current products and levels. It does not imply that \(\delta\) vanishes, that \(c_*=24n\), or that the interior pattern contains a level-one \(E_8\) factor.

## Saturation eliminates the residual conformal vector

We record an equality statement needed to use the representation category. Let \(V\) be any strongly rational CFT-type VOA satisfying the conformal-base nonnegative-weight conclusion. [Mason, Theorem 3 and Remark 4](https://arxiv.org/html/1110.0544) supply a grading-compatible conformal subalgebra

\[
A\otimes Z\subseteq V,
\qquad
A=V_\Lambda\otimes G,
\qquad
c(A)=c_{\mathrm{cur}}(V),
\qquad
\operatorname{rank}\Lambda=\dim Z(V_1),
\qquad Z_1=0,
\tag{21}
\]

where \(G\) is the positive-level affine algebra generated by the semisimple currents. The lattice is positive definite and even, and \(A\) is strongly rational. No rationality premise for \(Z\) is added.

If \(c_{\mathrm{cur}}(V)=c(V)\), the characters of \(A\) and \(V\) have the same exponential rate and nonzero constant leading factors at \(t\to0^+\). The lattice factor in \(A\) is important here: it removes the Heisenberg power of \(t\) from (15). Coefficientwise inclusion gives, for unshifted characters,

\[
\operatorname{ch}Z(q)
\le\frac{\operatorname{ch}V(q)}{\operatorname{ch}A(q)},
\tag{22}
\]

whose right side remains bounded as \(q\to1^-\). Nonnegative integral coefficients force \(Z\) to be finite-dimensional. Taking the trace of \([L_1,L_{-1}]=2L_0\) on \(Z\) then shows that every positive graded piece vanishes. Its degree-zero space is the vacuum line, so

\[
\boxed{
c_{\mathrm{cur}}(V)=c(V)
\Longrightarrow Z=\mathbb C,
\qquad \omega_V=\omega_A.
}
\tag{23}
\]

Hence \(V\) is an actual finite conformal extension of the rational lattice–affine algebra \(A\). This proves the equality statement without assuming unitarity or a rational-coset theorem.

## The category constraint at saturation

Let

\[
G_*:=\bigotimes_{a\in\mathcal A}L_{\mathfrak s_a}(k_a,0),
\tag{24}
\]

and write \(\mathcal W_{\mathrm{pt}}\) for the subgroup of the Witt group of nondegenerate braided fusion categories generated by pointed categories. Suppose

\[
c_*=24n.
\tag{25}
\]

Every sufficiently long holomorphic cyclic endpoint has current charge \(k c_*=24nk\). By (23), it contains an actual rational conformal subalgebra

\[
V_{\Lambda_k}\otimes G_*^{\otimes k}
\hookrightarrow W_k,
\qquad \operatorname{rank}\Lambda_k=kz_*.
\tag{26}
\]

The connected étale extension to \(W_k\) has trivial local-module category. Witt class is unchanged by such an extension; see [DMNO, §5](https://arxiv.org/pdf/1009.2117). Since a lattice representation category is pointed, (26) gives

\[
[\operatorname{Rep}G_*]^k\in\mathcal W_{\mathrm{pt}}
\quad\text{for every sufficiently large }k.
\]

Two consecutive values of \(k\) therefore imply

\[
\boxed{
c_*=24n\Longrightarrow
[\operatorname{Rep}G_*]\in\mathcal W_{\mathrm{pt}}.
}
\tag{27}
\]

If \(z_*=0\), the lattices in (26) are trivial, and the stronger conclusion is

\[
\boxed{c_*=24n,\ z_*=0
\Longrightarrow[\operatorname{Rep}G_*]=1.}
\tag{28}
\]

There is a further boundary statement if the deficit in (14) also vanishes. The actual category of every open chain is \(\operatorname{Rep}(B_\ell)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\), hence Witt trivial: each internal canonical diagonal algebra removes its paired categorical factors, leaving the two outer factors. Under (25) and \(\delta=0\), equation (23) applies to every sufficiently long \(B_\ell\). Let \(G_-\) and \(G_+\) be the affine VOAs generated by \(\mathfrak q_-\) and \(\mathfrak q_+\), and put \(G_a=L_{\mathfrak s_a}(k_a,0)\). The semisimple decomposition (9), followed by quotienting out the pointed lattice class, yields

\[
\boxed{
[\operatorname{Rep}G_-]\,[\operatorname{Rep}G_+]
\prod_{a\in\mathcal A}[\operatorname{Rep}G_a]^{1-w_a}
\in\mathcal W_{\mathrm{pt}}.
}
\tag{29}
\]

Here (27) removes the \(\ell\)-fold interior class. If the eventual open-chain center is zero, then \(z_*=\zeta=0\), and the class in (29) is actually trivial. The negative powers in (29) are Witt-group inverses, not negative multiplicities of VOA factors.

Without saturation, the residual algebra \(Z\) in (21) need not be trivial and has not been assumed strongly rational. The fixed category of \(B_\ell\) therefore cannot be separated into the current and residual contributions by this argument. The exact boundary formula, nonnegative charge deficit and conditional Witt restrictions are the conclusions established here; none supplies universal Lin–Pei divisibility.
