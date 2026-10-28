# Equivariant determinant transport of the vacuum source

Research date: 2026-10-28. The actual complete OPE chain map has a generic cone trivialization by an explicit determinant-one shear. On the original marked identity column, that shear adds \(n\tau=(nD/12)\omega\). Its integrality on that particular column is exactly the local target, although its determinant is already one. This identifies a precise obstruction to extracting the desired marked descent from the ordinary determinant functor.

The full positive-energy completion also gives an actual relative determinant theory with every translation descendant retained. Its canonical transport adds no compensating determinant to the critical polarization. The companion [Deligne calculation](marked-determinant-deligne.md) constructs the normalized elliptic polarization: it recovers the critical determinant, but also recovers the original Gram cost. No holomorphic equivariant comparison trivializing the marked order-twelve character is constructed. The universal proposition remains unresolved; these deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The source is the character-preserving arithmetic representative with its full-coordinate conformal seed. The accepted [cyclic source map](marked-determinant-sewing.md#a-physical-cyclic-subgroup-inside-the-marked-discriminant) is retained, including its distinction between the target restriction and the stronger, unavailable triviality of the entire character.

## The complete source and its normalization

Localize the global model at a prime over two or three. Let \(R\) be the resulting DVR, \(K\) its fraction field, and \(S\) the actual conformal seed. Put

\[
P=S_n,\qquad D=\operatorname{rank}_R P>0,\qquad
E=\operatorname{End}_R(P),\qquad M=S_2.
\]

The case \(D=0\) is automatic. Let \(G\) and \(H\) be Gram matrices of the original invariant form on \(P\) and \(M\). Both are nonsingular over \(K\), but need not be unimodular over \(R\).

The [actual finite node source](integral-nodal-source.md#the-complete-ope-chain-map) consists of homological complexes

\[
F_n=[P\otimes_RP\xrightarrow{\mu}E],\qquad
F_2=[M\xrightarrow{\beta}M^*]
\tag{1}
\]

in degrees one and zero, with

\[
\mu(u\otimes v)(w)=uB(v,w),\qquad \beta(a)=B(a,-).
\tag{2}
\]

Its complete OPE map \(f:F_n\to F_2\) is

\[
f_0(X)(a)=\operatorname{Tr}_P(Xa_1),
\tag{3}
\]

\[
f_1(u\otimes v)
=(-1)^n\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}L_1^{[j]}v,
\qquad \beta f_1=f_0\mu.
\tag{4}
\]

All the maps in (1)–(4) are integral. Equation (4) retains the original modes and every divided positive Möbius correction. Over \(K\), define

\[
\Phi=\beta_K^{-1}f_0=f_1\mu_K^{-1},\qquad
\Phi(I_P)=\tau=\frac D{12}\omega.
\tag{5}
\]

The selected local target is \(n\tau\in M\), equivalently \(12\mid nD\) at the chosen prime. No perfect replacement of \(P\) has been used.

The full derived node retains the mode-transition bimodules and their higher derived tensor product. Its generic acyclicity uses holomorphicity as recorded in the source. The finite physical complexes (1) are already generically acyclic without that further input. None of the conclusions below replaces the full derived node by its finite image.

## An explicit determinant-one trivialization of the OPE cone

The original mapping cone has

\[
C(f)_2=P\otimes P,\qquad
C(f)_1=M\oplus E,\qquad
C(f)_0=M^*,
\]

\[
d_2(z)=(f_1z,-\mu z),\qquad
d_1(y,X)=\beta y+f_0X.
\tag{6}
\]

Over \(K\), define the maps

\[
T_2=I,\qquad T_0=I,\qquad
T_1(y,X)=(y+\Phi X,X).
\tag{7}
\]

These form a literal chain isomorphism

\[
\boxed{T:C(f)_K\xrightarrow{\sim}C(0)_K.}
\tag{8}
\]

Indeed,

\[
d_1^{\,0}T_1(y,X)
=\beta(y+\Phi X)=\beta y+f_0X=d_1^{\,f}(y,X),
\]

and

\[
T_1d_2^{\,f}(z)
=(f_1z-\Phi\mu z,-\mu z)=(0,-\mu z)=d_2^{\,0}(z).
\]

The inverse replaces \(\Phi\) by \(-\Phi\). In the original block decomposition,

\[
T_1=
\begin{pmatrix}
I_M&\Phi\\0&I_E
\end{pmatrix},
\qquad
\boxed{\det T_1=1.}
\tag{9}
\]

Thus the ordinary determinant transports the cone of the complete OPE map exactly as it transports the cone of the zero map. This is an explicit source calculation, not an inference that a marked linking value vanishes because a complex is generically acyclic.

With the homological determinant convention
\[
\det C=\bigotimes_i(\det C_i)^{(-1)^i},
\]
the determinant of (8) is the identity. This agrees with the general homotopy-invariant determinant construction in [Knudsen, *Determinant functors on exact categories and their extensions to categories of bounded complexes*, §§2 and 5](https://pnp.mathematik.uni-stuttgart.de/lexmath/kuenzer/knudsen_determinant_functors.pdf). The calculation (7)–(9) fixes the normalization directly.

The marked vector is not lost in the original complex. The same shear satisfies

\[
\boxed{T_1(0,nI_P)=(n\tau,nI_P).}
\tag{10}
\]

Conformal saturation therefore gives

\[
T_1(0,nI_P)\in M\oplus E
\quad\Longleftrightarrow\quad
\frac{nD}{12}\in R.
\tag{11}
\]

Equation (11) is the precise marked integrality that the determinant-one statement (9) does not imply. Requiring every column of \(\Phi\) to be integral would be a stronger requirement and is not imposed.

These assertions are in the fixed original coordinate of the source. If a geometric construction supplies compatible equivariant versions of \(f,\beta,\mu\), the generic shear is functorial in those maps and its determinant is still one. The present calculation does not manufacture that geometric equivariance by assigning unrelated weights to its terms.

## The marked lattice defect cancels in the ordinary relative determinant

There is an exact two-dimensional calculation inside the original degree-one source. Use the actual integral submodule

\[
\Lambda=R(\omega,0)\oplus R(0,nI_P)
\subset M\oplus E.
\tag{12}
\]

It need not be saturated when \(n\) is a nonunit; it is the specified marked submodule. In its displayed basis, (7) is the shear

\[
T_\Lambda=
\begin{pmatrix}
1&\kappa\\0&1
\end{pmatrix},
\qquad \kappa=\frac{nD}{12}.
\tag{13}
\]

Suppose \(v_\pi(\kappa)=-d<0\). Then, with \(e_1=(\omega,0)\) and \(e_2=(0,nI_P)\),

\[
\Lambda+T_\Lambda\Lambda
=\pi^{-d}R e_1\oplus R e_2,
\]

\[
\Lambda\cap T_\Lambda\Lambda
=R e_1\oplus\pi^dR e_2.
\tag{14}
\]

The two quotients relative to the intersection each have length \(d\):

\[
\ell_R\bigl(\Lambda/(\Lambda\cap T_\Lambda\Lambda)\bigr)
=
\ell_R\bigl(T_\Lambda\Lambda/(\Lambda\cap T_\Lambda\Lambda)\bigr)=d.
\tag{15}
\]

Their relative determinant divisor is therefore zero. More strongly, their top exterior lattices agree inside the same generic determinant line because \(\det T_\Lambda=1\). Nevertheless \(T_\Lambda e_2=e_2+\kappa e_1\) does not belong to \(\Lambda\). The missing marked column is visible even though the ordinary relative determinant is canonically unchanged.

The companion [logarithmic-shear calculation](marked-determinant-deligne.md) finds the geometric version of the same phenomenon on the actual vacuum–trace span. Its coefficient is the retained ordinary-to-cylinder contact \(nD/12\). In both cases determinant cancellation leaves the marked translation unresolved.

## What the ordinary torsion section retains

For the two complexes (1), the original matrices give

\[
\det\mu=(\det G)^D,\qquad \det\beta=\det H.
\tag{16}
\]

The first formula follows by writing \(\mu\) as right multiplication by \(G\) on \(D\times D\) coefficient matrices. It retains the original critical Gram matrix.

Normalize the generic determinant section of a homological two-term complex \([A_1\xrightarrow{d}A_0]\) by the induced element \(\det d\in\det A_0\otimes(\det A_1)^{-1}\). The cone convention (6) then gives, up to the fixed graded sign shared with \(C(0)\),

\[
\boxed{s_{C(f)}=\frac{\det H}{(\det G)^D}.}
\tag{17}
\]

The exact shear (7) proves that (17) is independent of the OPE map \(f\), although the marked homology map \(f_*[I_P]=[\tau]\) depends on that map. In particular, the valuation retained by the determinant is the aggregate conductor difference

\[
v_\pi(s_{C(f)})
=\ell_R(M^*/\beta M)
-D\,\ell_R(P^*/B(P,-)).
\tag{18}
\]

It is not the bounded denominator of the selected marked column.

Integrally, \(f\) need not be a quasi-isomorphism, so the determinant functor does not provide an integral isomorphism of its source and target determinant lines simply because \(f_K\) is one. Passing to the mapping cone does provide a determinant line and the rational section (17), but these discard exactly the unipotent marked data in (10).

The balanced coordinate action on an actual node gives a second normalization check. If the first branch is rotated by \(a\), keeping the sewing parameter fixed rotates the second branch by \(a^{-1}\). On the two critical legs, the factors are \(a^n\) and \(a^{-n}\). Thus \(\mu\) in (2) is equivariant with the conjugation action on \(E\), and

\[
\det(a\mid P\otimes P)=
(a^{nD})^D(a^{-nD})^D=1,
\qquad
\det(a\mid E)=1.
\tag{19}
\]

This is the genuine two-branch normalization. Assigning the same tangent rotation to both legs while leaving the output untwisted would change \(\mu\), rather than construct a determinant trivialization of the original node.

## Relative transport with the entire state completion

The determinant loss is not repaired merely by restoring all translation descendants. There is a concrete construction that keeps them.

Let \(A=R[[z]]\), and set

\[
\widehat S_A=\prod_{m\ge0}(S_m\otimes_R A),\qquad
\mathscr L_n=\ker(\widehat S_A\longrightarrow S_n\otimes_R A).
\tag{20}
\]

This is the actual completion by conformal degree, with its pro-projective topology. The quotient is the original finite projective critical grade. No determinant of an infinite matrix is taken.

Divided translation gives a continuous automorphism

\[
\mathcal U(z)=\sum_{a\ge0}z^aL_{-1}^{[a]},
\qquad
\mathcal U(z)^{-1}=\mathcal U(-z).
\tag{21}
\]

Each fixed output grade receives only finitely many input terms. Its coefficients are integral by the original Hasse-translation theorem. Put

\[
\mathscr L_n(z)=\mathcal U(z)\mathscr L_n.
\]

Then

\[
\widehat S_A/\mathscr L_n(z)
\xrightarrow[\ \pi_n\mathcal U(-z)\ ]{\sim}S_n\otimes_R A.
\tag{22}
\]

The quotient has the actual section \(v\mapsto\mathcal U(z)v=Y(v,z)\mathbf1\). Hence (22) retains the full creation series and every positive-grade descendant.

Choose the relative determinant theory based at the reference lattice \(\widehat S_A\). Its relative line at \(\mathscr L_n(z)\) is

\[
\boxed{
\operatorname{Det}(\widehat S_A,\mathscr L_n(z))
=\det(\widehat S_A/\mathscr L_n(z))
\simeq\det(S_n)\otimes_R A.
}
\tag{23}
\]

The standard relative-determinant transitivity and its Clifford-vacuum realization are [Beilinson–Drinfeld, *Quantization of Hitchin's integrable system and Hecke eigensheaves*, §7.13.16, equations (371)–(372)](https://math.uchicago.edu/~drinfeld/langlands/QuantizationHitchin.pdf). Here (22) constructs the normalization explicitly at every finite quotient, so (23) introduces no independent infinite-product regularization.

For a linear coordinate scaling, the actual Virasoro relation gives

\[
a^{L_0}\mathcal U(z)=\mathcal U(az)a^{L_0}.
\tag{24}
\]

The resulting map from the quotient at \(z\) to that at \(az\), under (22), is exactly \(a^nI\) on \(S_n\). The integral unipotent translation transport therefore contributes no extra determinant factor. At \(z=0\), the character on (23) remains \(a^{nD}\), with the entire state completion and its reference determinant theory retained.

This does not claim that the relative Clifford vacuum in (23) is the holomorphic VOA vacuum. Such an identification is precisely additional sewing data. It proves the narrower useful statement: canonical full-translation transport cannot itself supply a compensating character. The missing operation changes or compares the marked polarization, rather than correcting an omitted infinite tail.

Only the linear coordinate subgroup and translation are used in (20)–(24). No unrestricted action of every nonlinear formal coordinate on the conformal product completion is silently assumed.

## The Deligne polarization and the retained physical cost

The companion [determinant-of-cohomology calculation](marked-determinant-deligne.md) starts from the actual finite elliptic principal-part complex. Its normalized degree-one polarization is a Deligne pairing and recovers the critical coefficient determinant. This gives a genuine geometric interface to (23), rather than an arbitrary choice of line.

That polarization does not remove the physical Gram defect. The unpolarized elliptic complex applies the Gram map in two equal-rank degrees and cancels its determinants. After taking the polarization that retains the critical determinant, the induced map is precisely \(\det B|_{S_n}\), with valuation \(\ell_R(S_n^*/B(S_n,-))\). Thus the construction that retains the character also retains the original Gram cost. Replacing the latter by a perfect auxiliary pairing would change the actual source.

The logarithmic coordinate shear has an analogous cancellation: its ordinary relative determinant is one even when the marked contact is nonintegral. These concrete calculations show why neither a Deligne pairing nor ordinary relative determinant transitivity automatically turns the actual marked source into a vacuum trivialization.

## The remaining comparison

The accepted source relation \(dh_n=c_n-Dc_0\) is an additive chain relation. It is not already an isomorphism between the critical determinant line and the determinant of \(D\) trivially weighted vacua. Creation into \(S_n\) carries conformal degree \(n\), and retaining that degree gives the character in (23). The full chiral or cyclotomic comparison must transport that degree and the scalar vacuum contact together.

The sixth-batch work supplies three concrete maps with their normalization: the full OPE cone shear (7), the full-descendant creation quotient (22), and the elliptic Deligne polarization in the companion note. None forces the marked column (10) to become integral or yields the required equivariant vacuum identification. Ordinary determinant functors retain the aggregate conductor (18) and the balanced node normalization (19), while the selected obstruction remains a marked unipotent extension invisible to their determinant.

A useful continuation must therefore retain that extension in a stronger invariant or construct an actual holomorphic relation transporting it. It cannot infer the result from the determinant-one shear, from generic acyclicity, from a Pfaffian square root, or from a separately normalized infinite vacuum.
