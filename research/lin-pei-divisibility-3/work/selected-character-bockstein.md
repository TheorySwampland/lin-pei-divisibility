# The selected character and its finite Bockstein test

The natural marked bilinear polarization gives an exact one-cochain on the original sphere source, so its creation-normalized character is zero. The raw endpoint observation has the opposite defect: with the physical half normalization it is nonzero on an explicit integral unit boundary, and is therefore not a sphere cocycle.

The strict relative cap construction also cannot supply the desired finite Bockstein by a change of terminology. It raises current degree by one and has an explicit contraction on every positive-degree cycle. Its marked value is a degree-zero endpoint observation; it does not define a functional on original sphere \(H_1\).

The remaining candidate has a precise form: an integral evaluated degree-two datum on the actual residue relations, rationally exact, whose primitive takes the canonical weighted period to the selected physical value. No such datum is constructed here. These are author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full and the Markdown style skill applied. No child agent was spawned.

## The original finite presentation and required value

Use the accepted full sphere source
\[
C_\bullet=C_\bullet^{\mathrm{sp}}(S;S^\vee,S)
\]
with all diagonal-pole, Hasse, unit and endpoint relations. Its original finite presentation is
\[
R^b\xrightarrow{A}\mathcal E_S\longrightarrow H\longrightarrow0,
\qquad H=H_1(C_\bullet).
\tag{1}
\]
Every column of \(A\) has an actual finite residue or Hasse witness. Generic rationality makes \(A_K\) surjective and \(H\) finite torsion; these facts are used as inputs from [finite-sphere-period-saturation.md](finite-sphere-period-saturation.md#the-finite-bockstein-lies-one-degree-higher).

The fixed source class is
\[
W_n=\frac D6\sum_{r=0}^{n-2}(n-r-1)\Theta_{r,\omega},
\tag{2}
\]
with the full opposite reflection and every original lower dual retained in [the complete trace-adjoint comparison](selected-current-period-comparison.md#the-complete-trace-adjoint-chain-fixes-every-weight). Let \(w\in\mathcal E_S\) be its actual reduction.

On the residual dyadic branch, the desired comparison would identify an original character \(\chi_{\mathrm{sel}}\) with
\[
\chi_{\mathrm{sel}}(W_n)
=\frac{n^2D^2}{24}\pmod R.
\tag{3}
\]
The right side is the retained physical half-class on the hard branch. Equation (3) is a target for a proof, not a definition of a character.

A genuine character is represented by a rational covector
\[
x\in\mathcal E_S^*\otimes_RK,
\qquad
A^{\mathsf t}x\in R^b,
\tag{4}
\]
modulo an integral covector. Its actual torsion Bockstein is
\[
y=A^{\mathsf t}x,\qquad
[y]\in\operatorname{Tor}_R\operatorname{coker}(A^{\mathsf t}),
\]
and its value on (2) is
\[
\chi(W_n)=x(w)\pmod R.
\tag{5}
\]
The construction must supply \(x\), or the intrinsic evaluated relation vector \(y\), from the original physical source. Choosing a dual class merely because it has value (3) would not provide the missing comparison.

## The natural marked polarization is an exact cochain

Keep the actual selected trace state
\[
\tau=\frac D{12}\omega,\qquad
B(\omega,\omega)=12n.
\]
For an original equal-grade zero-chain, define the rational functional
\[
g_\tau(\varphi\otimes v)
=n\,\varphi(\tau_1v).
\tag{6}
\]
This is exactly the original marked physical polarization on the corresponding rank-one trace-adjoint input. On grade \(m\), it is
\[
g_\tau(\varphi\otimes v)
=\frac{nD}{12}\,m\,\varphi(v).
\]

The full one-current differential gives
\[
\boxed{
\begin{aligned}
(g_\tau d_1)[a;j;\varphi;v]
&=n\,\varphi([\tau_1,a_j]v)\\
&=\frac{nD}{12}
(\operatorname{wt}a-j-1)\varphi(a_jv).
\end{aligned}
}
\tag{7}
\]
Both endpoints occur in this commutator. The formula is valid with the actual original dual functional; no perfect physical lattice is needed.

Let \(\mathsf H\) be the original creator homotopy,
\[
d_1\mathsf H(c)=c-\epsilon(c)c_0.
\]
For every one-current chain \(q\), creation normalization makes (7) identically zero:
\[
\begin{aligned}
(g_\tau d_1)(q-\mathsf H d_1q)
&=g_\tau d_1q-g_\tau d_1\mathsf H d_1q\\
&=0,
\end{aligned}
\tag{8}
\]
since \(\epsilon d_1=0\). In particular it vanishes on every original finite generator \(Q(g_i,j;\varphi)\).

Thus the resulting finite covector and Bockstein are
\[
\boxed{x=0,\qquad [A^{\mathsf t}x]=0.}
\tag{9}
\]
Reducing (7) modulo \(R\) does not change this conclusion. The marked physical bilinear polarization alone supplies no nonzero normalized vacuum extension and cannot prove (3).

This does not rule out a construction retaining the quadratic exterior correction and its higher current data. It rules out identifying the linear endpoint transgression itself with that construction.

## The raw half-cap fails an actual unit relation

Define the original raw endpoint observation
\[
e_1[a;j;\varphi;v]=\varphi(a_jv).
\]
The full sphere source has the literal diagonal-pole unit boundary
\[
\boxed{
d_2\left(
\frac{\mathbf1\otimes\mathbf1\otimes\varphi_0\otimes\mathbf1}
{z_2(z_1-z_2)}
\right)
=[\mathbf1;-1;\varphi_0;\mathbf1].
}
\tag{10}
\]
This is the original normalization from [holomorphic-cycle-period.md](holomorphic-cycle-period.md#moving-the-endpoint-state-to-the-vacuum), with all endpoint residues included.

The raw endpoint observation of the right side is one. Consequently
\[
\frac n2e_1
\]
takes the actual boundary (10) to \(n/2\pmod R\), which is the retained nonzero half normalization on the hard dyadic branch. It is therefore not a cochain inducing a character of the original sphere \(H_1\).

Deleting the unit current would change the full residue source and its marked vacuum datum. The physical quadratic vacuum value belongs to its specified derived vacuum cell; it cannot be reassigned to the unit-current cycle in (10).

## The relative physical operation has the wrong degree for this extraction

Use the actual cap-even two-ended current complex \(C_{\mathrm{ev}}\) and relative target \(R_{\mathrm{prod}}\) of [incoming-secondary-quadratic-coherence.md](incoming-secondary-quadratic-coherence.md#a-strict-lift-of-the-entire-cap-even-current-complex). Their strict operation
\[
\mathsf T:C_{\mathrm{ev},k}\longrightarrow R_{\mathrm{prod},k+1}
\]
satisfies
\[
D\mathsf T=-\mathsf T d.
\]
The physical evaluator is on \(H_1(R_{\mathrm{prod}})\), so its composition with \(\mathsf T\) observes degree-zero endpoint cycles. It has no degree-one source value merely by that composition.

More concretely, for every positive-degree closed current \(z\), the actual kernel component gives
\[
\boxed{
\mathsf T(z)=D\mathsf J(z),
\qquad
\mathsf J(z)=(0,(0,a z)).
}
\tag{11}
\]
The full original \(z\) remains in that primitive. Any closed scalar two-cochain on the relative target therefore evaluates \(\mathsf T(z)\) to zero. Hence even adding such a scalar cochain to change the apparent degree produces the zero character on transported original \(H_1\).

On the finite carrier, this means the evaluated covector has zero value modulo \(R\) on each original cycle generator. Its Bockstein class in (4)–(5) is zero. This is stronger than an unspecified failure to identify the character: the prescribed relative contraction explicitly kills this particular extraction.

The opposite physical endpoint and the vacuum value \(n/2\) remain nonzero data in the relative target. The conclusion concerns only their attempted extraction as an ordinary sphere character.

## The missing evaluated two-cochain has a concrete test

A possible nonzero construction must supply an integral two-cochain
\[
c:C_2\longrightarrow R
\]
respecting the actual higher relations, together with a rational one-cochain \(f:C_1\to K\) satisfying
\[
f d_2=c.
\tag{12}
\]
The cochain \(f\) must also respect the original Hasse and unit quotients. Then \(f\bmod R\) is a genuine sphere cocycle, and its creation-normalized values give (4). The original finite relation values of \(c\) are the vector \(y=A^{\mathsf t}x\).

For this finite extraction, the relation vector must annihilate every rational syzygy:
\[
z\in\ker(A_K)\quad\Longrightarrow\quad z^{\mathsf t}y=0.
\tag{13}
\]
Conversely, this condition puts \(y\) in \(\operatorname{im}(A_K^{\mathsf t})\), giving the unique rational covector \(x\). Thus specifying values on a few selected rows is insufficient; all relations among the actual residue rows must be retained.

The value can then be calculated without ambiguity from an actual finite primitive. If \(aW_n=d_2B\), with the original source and some nonzero \(a\in R\), then
\[
\boxed{
\chi(W_n)=\frac{c(B)}a\pmod R.
}
\tag{14}
\]
The rational exactness in (12) makes this independent of the chosen \(B\). Using (14) is an evaluation of a fixed character, not cancellation of \(a\) in homology. The original \(\alpha\)-witness must still retain its descendant and Ward terms before it provides any such primitive.

No original physical two-cochain satisfying (12)–(14), with value (3), has been obtained. The known bilinear cochain gives \(c=0\) and the zero Bockstein. The raw half-cap fails (10). The strict relative operation gives the zero extraction by (11). A successful further construction must keep the full wedge/exchange source and produce the missing evaluated degree-two datum; the solved primal conformal column alone does not supply it.
