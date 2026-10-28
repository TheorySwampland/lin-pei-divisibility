# Derived evaluator at the fourfold collision

Research date: 2026-10-28. There is an explicit integral derived comparison from the actual fourfold creator source to the finite-flat collision's different complex. It retains the original mixed coevaluation and the actual \(L_0\) insertion. The sign class maps into a specified \(\Lambda/4\Lambda\) module and has a corrected homotopy-fixed representative. In the complete Tate collision complex it becomes an explicit boundary, but the fixed residue evaluator fails exactly on the new incoming norm term.

The collective residue thus gives a concrete secondary evaluator whose contact can be followed through the entire coefficient comparison. The integral correction kills the source class while retaining a residue of \(1/2\) at the missing norm compatibility. Extending the comparison to full four-field chiral collision, with its current and Hasse terms, remains open.

These are author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full for the sixth batch. The starting source is the [complete cyclic sphere ladder](dyadic-sphere-transgression.md), and the geometric input is the [collective divisor and current construction](holomorphic-sphere-descent.md). The companion [Cartier interface](dyadic-cartier-interface.md) treats the distinct Fourier, Hopf, and Hasse comparison. No perfect VOA pairing or generic character decomposition is assumed.

## The original top creator source

Let \(R\) be a characteristic-zero DVR over two, \(K\) its fraction field, \(S\) the conformal seed, and \(P=S_n\), of rank \(D\). Use its literal dual \(P^\vee\), identified with \(P^\#\) only by the original invariant form. The actual creator space is
\[
\mathcal H_n=z^{-1}P\otimes_RP^\vee\otimes_R R\mathbf1.
\tag{1}
\]
Creation gives an integral identification
\[
\eta:\mathcal H_n\longrightarrow E=\operatorname{End}_R(P),\qquad
z^{-1}u\otimes\varphi\otimes\mathbf1
\longmapsto (w\mapsto\varphi(w)u).
\tag{2}
\]
It is the critical-grade component of the first sphere boundary term, using \(u_{-1}\mathbf1=u\). The canonical primitive
\[
h_n=\sum_i z^{-1}u_i\otimes\varphi_i\otimes\mathbf1
\tag{3}
\]
maps to \(I_P\). Hence every original inverse-Gram leg is still present.

Each factor of \(\mathcal H_n\) has homological degree one. On \(T=\mathcal H_n^{\otimes4}\), let \(g\) act by left cyclic Koszul rotation. The actual fourfold current contraction
\[
\ell_4(a_1a_2a_3a_4)
=\operatorname{Tr}_P\!\left(o(\omega)\eta(a_1)\eta(a_2)
\eta(a_3)\eta(a_4)\right)
\tag{4}
\]
satisfies
\[
\ell_4(gz)=-\ell_4(z),\qquad
\ell_4(h_n^{\otimes4})=nD.
\tag{5}
\]
The minus sign is the rotation of four odd chains. Cyclicity of the ordinary matrix trace applies because \(o(\omega)=nI_P\). Thus \(\ell_4\) is an integral equivariant map to the sign module \(R_-\), not a claimed Euler eigenvalue of the closed sphere source.

Define the full finite free sublattice
\[
T_{\mathrm{ev}}=\{z\in T:\ell_4(z)\in2R\}.
\tag{6}
\]
It is \(C_4\)-stable, and
\[
\ell_4/2:T_{\mathrm{ev}}\longrightarrow R_-
\tag{7}
\]
is an actual integral equivariant map. On the remaining branch \(n\) odd and \(D\) even, \(h_n^{\otimes4}\in T_{\mathrm{ev}}\). No half-trace map on all of \(T\) is asserted.

## The collective mixed coevaluation has a different factor

Set
\[
\Lambda=R[x]/(x^4-1),\qquad
\lambda(f)=[x^3](f\bmod(x^4-1)).
\tag{8}
\]
The collective residue pairing \((a,b)\mapsto\lambda(ab)\) is perfect over \(R\). Its dual basis to \(1,x,x^2,x^3\) is \(x^3,x^2,x,1\), so its exact coevaluation and handle contraction are
\[
C_\Lambda=\sum_{j=0}^3x^j\otimes x^{3-j},\qquad
\mu(C_\Lambda)=4x^3=f'(x).
\tag{9}
\]
This is a perfect scalar residue pairing, not a perfect pairing on the VOA seed.

The literal \(R\)-dual of \(P\otimes_R\Lambda\) is \(P^\vee\otimes_R\Lambda^\vee\). Using the residue identification of the second dual, its actual mixed coevaluation is
\[
\mathsf c_{P\otimes\Lambda}
=\mathsf c_P\otimes C_\Lambda.
\tag{10}
\]
Closing this source by multiplication and collective residue gives
\[
D\,\lambda(\mu C_\Lambda)=4D.
\tag{11}
\]
Thus the full collective coevaluation has four times the original closed rank. Perfectness of the residue does not supply a normalization retaining just \(D\). Generically, the separability tensor divides (9) by \(4x^3\). Such division is unavailable over the dyadic seed.

There is also an integral rank-one selector, projection to the coefficient of \(1\), on the free \(R\)-module \(\Lambda\). It retains rank \(D\) after tensoring with \(P\), but is not equivariant for the constant-\(C_4\) action \(x\cdot-\). Its four conjugates sum to \(I_\Lambda\). Replacing the full coevaluation by this selector therefore requires the equivariant correction being investigated, rather than providing it automatically.

## The derived diagonal retains \(\Lambda/4\)

The missing different has a finite exact derived carrier. Over
\[
\Lambda^e=R[x,y]/(x^4-1,y^4-1),
\]
put
\[
t=x-y,\qquad s=x^3+x^2y+xy^2+y^3.
\tag{12}
\]
The periodic free bimodule resolution of \(\Lambda\) has alternating maps \(t,s\). This is the commutative specialization of the small monogenic resolution in [Carboni–Guccione–Guccione, arXiv:0705.1152v1, §§1.1 and 2](https://arxiv.org/html/0705.1152v1#S1.SS1). Here exactness follows directly before quotienting: both \(t\) and \(s\) are monic nonzerodivisors in \((R[y]/(y^4-1))[x]\), and \(ts=x^4-1\). Consequently the kernel of either factor modulo their product is the image of the other.

Tensoring along the diagonal \(x=y\) gives alternating maps \(0,4x^3\). In particular, positive odd Hochschild homology of the coefficient algebra is
\[
HH_{2j+1}(\Lambda/R)=\Lambda/4\Lambda,\qquad
HH_{2j+2}(\Lambda/R)=0\quad(j\ge0).
\tag{13}
\]
This is the derived diagonal of the coefficient algebra; it is not an identification of full VOA chiral homology with ordinary Hochschild homology.

For the selected comparison, retain the two-term different complex
\[
\mathcal D_\Lambda=
[\Lambda\xrightarrow{\,4x^3\,}\Lambda]
\tag{14}
\]
in cohomological degrees two and three. Its third cohomology is \(\Lambda/4\Lambda\). The choice of degree records its comparison with the third group-cohomology term of the sphere ladder. Repeating (14) periodically gives the corresponding positive diagonal piece; no Connes operator or periodic cyclic-homology theorem is being silently substituted.

The logarithmic-residue convention \([x^0]\), used in the companion, changes the unit \(x^3\) in (14) and makes the different equal to \(4\). It does not remove the quotient \(\Lambda/4\Lambda\).

## An explicit map from the sign resolution

Regard \(\Lambda=R[C_4]\), with \(x\) the constant group generator acting on coefficient modules by multiplication. This is the module action associated with the coordinate algebra, not a substitution \(x\mapsto ix\), a \(\mu_4\)-comodule grading, or an asserted geometric deck action on all chiral fields. Write
\[
b=x^3-x^2+x-1,\qquad (x+1)b=0,\qquad x^3b=-b,\qquad\lambda(b)=1.
\tag{15}
\]
The standard resolution of the trivial module, evaluated in the sign module, has alternating maps \(-2,0\). Its selected two-term part is
\[
\mathcal C_-=[R_-\xrightarrow{\,-2\,}R_-]
\tag{16}
\]
in degrees two and three, with \(H^3(\mathcal C_-)=R_-/2R_-\).

There is a literal \(\Lambda\)-linear chain map
\[
\boxed{
\begin{array}{ccc}
R_-&\xrightarrow{-2}&R_-\\
\big\downarrow{\scriptstyle b}&&\big\downarrow{\scriptstyle 2b}\\
\Lambda&\xrightarrow{4x^3}&\Lambda.
\end{array}}
\tag{17}
\]
Indeed \(4x^3b=-4b=(2b)(-2)\). Both vertical maps are equivariant because their images are annihilated by \(x+1\). They extend periodically, using \(b\) in even degree and \(2b\) in odd degree.

On the relevant cohomology, (17) is the injection
\[
\boxed{R_-/2R_-\longrightarrow\Lambda/4\Lambda,\qquad
\bar r\longmapsto2rb.}
\tag{18}
\]
Its kernel is zero: a coefficient of \(b\) is a unit, so \(2rb\in4\Lambda\) implies \(r\in2R\). This remains valid over a ramified DVR.

Applying group cochains to (7), then composing with (17), constructs the promised derived comparison from the original top creator source. It is not a character decomposition or a chosen isomorphism \(P=P^\#\).

## The normalized residue is a secondary cocycle

The functional
\[
\epsilon_\Lambda:\mathcal D_\Lambda^3\longrightarrow K/R,\qquad
z\longmapsto\frac{\lambda(z)}4\bmod R
\tag{19}
\]
is an \(R\)-linear cocycle on the two-term different complex: \(\epsilon_\Lambda(4x^3z)=\lambda(x^3z)=0\bmod R\). It is not asserted to be equivariant on all of \(\Lambda\). The full group-resolution comparison is computed below. On (18) it gives the exact linking evaluation
\[
\boxed{\epsilon_\Lambda(2rb)=\frac r2\bmod R.}
\tag{20}
\]
Thus the integral collective residue has a definite derived normalization. It does not kill the sign extension.

For the canonical top chain, (5), (7), and (17) give the marked collision class
\[
\xi_{n,P}=nD\,b+4\Lambda\in H^3(\mathcal D_\Lambda).
\tag{21}
\]
This formula uses the original cyclic coevaluation and the actual conformal zero mode. The division by two occurred only in the integral map on (6); the final representative (21) has no denominator.

On \(n\) odd and \(D\) even,
\[
\boxed{\epsilon_\Lambda(\xi_{n,P})
=\frac{nD}4\bmod R
=nq(t).}
\tag{22}
\]
Moreover \(\xi_{n,P}\) is zero exactly when \(4\mid nD\). On the possible failure branch it is a specified nonzero order-two class in \(\Lambda/4\Lambda\), lying in the image of (18).

No nonzero \(R\)-valued cocycle on (14) can replace (19): if \(f:\Lambda\to R\) satisfies \(f(4x^3z)=0\) for every \(z\), then \(f=0\), since \(R\) is torsion-free and \(x\) is a unit. The \(K/R\)-valued secondary residue is therefore different from an ordinary integral closed trace.

## What this map does and does not extend

The actual sphere ladder has
\[
\begin{aligned}
dK_1&=c^{\otimes4}-v^{\otimes4},&
dK_2&=(g-1)K_1,\\
dK_3&=-NK_2,&
dK_4&=(g-1)K_3,\qquad NK_4=0,
\end{aligned}
\]
with \(K_4=h_n^{\otimes4}\). The endpoint difference is already a boundary. The preceding note computes the obstruction to extending its fixed evaluator as \(F_3dK_4=nq(t)\).

Equations (7), (17), and (19) give an actual equivariant derived realization at the selected sign/different level. The next section completes its group-resolution comparison and identifies a new norm contact. These coefficient maps still do not supply a map from every lower sphere chain and every four-field OPE collision. Such a map must also intertwine the current differential, Hasse translation, the vacuum return, and the original mixed-dual bridge.

This boundary matters because the naive state quotient \(S\otimes\Lambda\) is not preserved by the full Hasse current operations. On the vacuum, the fourth translated Hasse operation sends
\[
\mathbf1\otimes(x^4-1)\longmapsto\mathbf1\otimes1.
\tag{23}
\]
The companion derives this obstruction and the lower Hasse carry. Normal and principal-part jets must remain in the genuine chiral collision object; neither exact \(\mu_4\) grading nor a coefficientwise Frobenius pairing can replace them.

An additional chiral correction could act on the class (21) only through this larger collision complex. It must exhibit the image or boundary of \(nD\,b\), together with an extension of the fixed evaluator (19). A scalar residue identity on \(\Lambda\), an integral Wu shift, or ordinary source homology vanishing does not provide that extension.

## The full norm comparison has an explicit incoming contact

Give the group resolution degree \(p\), the two-term different complex internal cohomological degree \(q=2,3\), and total degree \(p+q\). Use
\[
\mathfrak d=d_{\mathrm{int}}+(-1)^q\delta,\qquad
\delta=
\begin{cases}
x-1,&p\text{ even},\\
N=1+x+x^2+x^3,&p\text{ odd}.
\end{cases}
\tag{24}
\]
First retain \(p\ge0\), the homotopy-fixed total complex. The sign image has the explicit degree-three cocycle
\[
\boxed{
Z=(2b)_{(p,q)=(0,3)}+b_{(1,2)}.}
\tag{25}
\]
Indeed \(-(x-1)(2b)=4b\), while \(d_{\mathrm{int}}b=4x^3b=-4b\); these terms cancel, and \(Nb=0\). The even generator of (16) maps to \(b_{(0,2)}\), whose differential is \(-2Z\). Thus (25), together with that even component, is the complete integral comparison from the sign-resolution segment to the homotopy-fixed different complex. The extra \(b_{(1,2)}\) is a necessary coherence, not an optional normalization.

The functional which is \(\lambda/4\bmod R\) on \((0,3)\) and zero on \((1,2)\) is a cocycle functional of total degree three on this nonnegative total complex. Its only incoming degree-two source is \((0,2)\), and that differential evaluates integrally. Its value on \(Z\) is \(1/2\).

Now allow negative \(p\), retaining the complete Tate resolution. There is an additional integral primitive:
\[
\boxed{
Y=(x^2+1)_{(0,2)}+2_{(-1,3)},\qquad
\mathfrak dY=Z.}
\tag{26}
\]
Both components are required. The direct identities are
\[
(x-1)(x^2+1)=b,\qquad
4x^3(x^2+1)-2N=2b.
\tag{27}
\]
Thus the regular coefficient collision really does kill the sign source class in the complete Tate complex. This is consistent with Tate acyclicity of induced modules; it is not a claim that the original bare coevaluation is a norm in its original source.

The fixed evaluator does not extend with it. Its failure on the new incoming norm is
\[
\boxed{
\epsilon_\Lambda\!\left(-N z\right)
=-\frac{\operatorname{aug}(z)}4\bmod R,\qquad
\operatorname{aug}(x)=1.}
\tag{28}
\]
Here \(Nz=\operatorname{aug}(z)N\) and \(\lambda(N)=1\). On the added component \(2_{(-1,3)}\), the value is \(-1/2\). The other component of \(Y\) contributes the integral scalar \(\lambda(x^3(x^2+1))=1\), hence zero in \(K/R\). The full obstruction has therefore moved to a definite norm boundary.

For the original marked source put \(m=nD/2\in R\). The derived image and its complete Tate primitive are \(mZ\) and \(mY\), with
\[
\boxed{
\epsilon_\Lambda(mZ)=\frac m2\bmod R,\qquad
\epsilon_\Lambda(-2mN)=-\frac m2\bmod R
=nq(t)}
\tag{29}
\]
on the residual branch. The equality of the last two residues uses that this value has order at most two.

Inside this coefficient complex, no additional functional on \((1,2)\) can repair (28) while keeping the prescribed \((0,3)\) functional: the differential of \((-1,3)\) lands only in \((0,3)\). A genuine chiral enlargement could have additional terms, but it must exhibit a further evaluator contact cancelling (28). Merely using the integral primitive (26) and declaring its selected evaluation zero would discard the missing compatibility.

## Remaining comparison

The new result is a concrete chain map attached through (4)–(7) to the actual original four-creator source, its homotopy-fixed coherence (25), and its complete Tate primitive (26). The fixed secondary residue has an explicit incoming norm failure (28). The distinction between killing the source and extending the evaluator is now an exact calculation in the collision complex.

The remaining task is a genuine four-field chiral confluence map extending this top comparison through all current and normal-jet terms. No such map giving the desired vanishing has been constructed here. The coefficient calculation instead states exactly which torsion class and which evaluator that map must preserve or cancel.
