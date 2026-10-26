# Coordinate action on the actual pairing carrier

Author derivation, 2026-10-27, from clean commit \(\mathtt{58fa43f}\). The [entry](../ENTRY.md) and current next step were read in full. On the actual higher pairing layer, the retained regular return has a unit discrepancy between the coordinate state \(q_2\) and the divided grading operator. An explicit generalized circle has the identity as its compression to this return. Both assertions remain nonzero after the complementary Steinberg return is retained.

There is also a genuine finite replacement action: the old-weight-two bottom and either returned copy carry the full level-zero presentation through the bottom action. Every coordinate coefficient then has the exact character \(\lambda=2\). This supplies an actual detector and a transported action, but not a faithful detector of the whole coordinate spectrum or a finite module for all divided Möbius operators.

## Actual layer and retained return

Use the supplied coordinate-stable order \(M\) above three, its normalized form \(B\), and the actual pairing layers

\[
G_s=F^s/(F^{s+1}+\pi F^{s-1}),
\qquad F^s=M\cap\pi^sM^\#,
\qquad e=v_\pi(3).
\tag{1}
\]

Assume the same hypothetical failure \(3\nmid n\dim V_n\) as the [divided regular return](divided-regular-return.md). In particular \(n\in k^\times\), \(c=24n\), and \(V_1=0\). Fix \(s\ge e\) with

\[
X=(G_s)_2\ne0.
\tag{2}
\]

The grade-zero and grade-one pieces of this layer vanish. Thus every positive \(L_j\) annihilates \(X\). Put

\[
T=L_{-1},\quad E=L_1,\quad F=L_{-2},\quad U=L_2,\quad H=L_0,
\qquad B_+=U^3/3,\quad B_-=F^3/3.
\tag{3}
\]

The fractions in (3) denote the supplied integral operators before reduction. In particular \(F^3=U^3=0\) on the layer; no division in \(k\) is made.

Retain the actual Möbius projectors \(P=C^2\), \(Q=1-P\), where \(C=H^2-H-TE\). The two return maps are

\[
i_R=Q_8B_-|_X=TL_{-5}|_X,
\qquad i_S=P_8B_-|_X=B_-|_X-i_R.
\tag{4}
\]

The accepted calculation gives

\[
i_R^\dagger i_R=I,
\qquad i_S^\dagger i_S=nI,
\qquad i_R^\dagger i_S=0,
\qquad B_+|_{(G_s)_8}=i_R^\dagger+i_S^\dagger.
\tag{5}
\]

In the last equality the two adjoints have target \(X=(G_s)_2\); it follows by taking the adjoint of \(B_-|_X=i_R+i_S\). Also \(i_R^\dagger=L_5E\). Both images are nondegenerate and are retained below. Their sum need not be nondegenerate when \(n+1=0\).

For \(x\in X\), abbreviate

\[
z=L_{-5}x,\qquad w=Tz=i_Rx,\qquad b=B_-x,\qquad v_S=i_Sx=b-w.
\tag{6}
\]

The full positive-mode data needed at these grades are as follows. All entries are actual identities on the layer, and the modes with \(j>6\) annihilate all three columns.

| \(j\) | \(L_jz\) | \(L_jw\) | \(L_jb\) |
| --- | --- | --- | --- |
| \(1\) | \(0\) | \(2z\) | \(2z\) |
| \(2\) | \(L_{-3}x\) | \(TL_{-3}x\) | \(F^2x\) |
| \(3\) | \(2Fx\) | \(2TFx+L_{-3}x\) | \(2L_{-3}x\) |
| \(4\) | \(0\) | \(Fx\) | \(Fx\) |
| \(5\) | \(2x\) | \(2Tx\) | \(2Tx\) |
| \(6\) | \(0\) | \(2x\) | \(2x\) |

The first two columns follow directly from Virasoro commutation. The third follows by commuting \(L_j\) through the integral \(F^3/3\) before reduction. For example,

\[
[E,B_-]=-L_{-5},\qquad
[U,B_-]=F^2(H+2),\qquad
[B_+,T]=-L_5
\quad\text{on }G_s.
\tag{7}
\]

## Coordinate discrepancy and a full circle

The actual coordinate state and its zero mode are

\[
q_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1,
\qquad
o(q_2)=\binom H2+\mathcal R,
\qquad
\mathcal R=\sum_{j\ge1}L_{-j}L_j.
\tag{8}
\]

This is the integral [normal-order formula](higher-zhu-relative-trace.md#the-first-divided-energy-operators-in-the-mode-order). Every displayed mode sum is finite on a fixed grade. On the vectors in (6), the table gives

\[
\mathcal Rz=0,
\qquad
\mathcal Rw=2w,
\qquad
\boxed{o(q_2)w=0,
\qquad \binom H2w=w.}
\tag{9}
\]

For the middle identity one can instead use the exact integral commutator

\[
[\mathcal R,T]
=3\sum_{j\ge1}L_{-j-1}L_j+2TH.
\tag{10}
\]

Since \(Hz=7z\), its reduction is \(2w\). Equation (9) is an actual coordinate discrepancy, not a comparison of ordinary \(H\)-eigenvalues alone.

There is also a literal full generalized-circle witness:

\[
\mathfrak c
=\mathsf C_1(\omega,\omega)
=L_{-4}\omega+2L_{-3}\omega+L_{-2}\omega
\in O^{\mathrm{pres}}_0(M).
\tag{11}
\]

Its zero mode has the exact integral expression

\[
\boxed{o(\mathfrak c)=\mathcal J,
\qquad
\mathcal J=\sum_{j\ge1}j^2L_{-j}L_j.}
\tag{12}
\]

To derive it without a projection, normal ordering gives

\[
\begin{aligned}
o(L_{-2}\omega)&=H^2+2H+2\mathcal R,\\
o(L_{-3}\omega)&=-2H^2-2H-4\mathcal R,\\
o(L_{-4}\omega)&=3H^2+2H+
\sum_{j\ge1}(j^2+6)L_{-j}L_j.
\end{aligned}
\tag{13}
\]

The combination in (11) cancels the scalar terms and the constant part of each balanced coefficient, leaving (12). Thus the witness belongs to the actual full relation module even though its zero mode need not vanish on old grade eight.

## Both return channels

Here are finite calculations of the complete two-image compressions. They do not assume that either image is invariant under the inserted zero mode. The positive table and \(F^3=0\) give

\[
\begin{aligned}
\mathcal Rw&=2w,\\
\mathcal Rv_S&=
\bigl(2L_{-3}^2+L_{-4}F+2L_{-5}T+2L_{-6}\bigr)x,\\
\mathcal Jw&=
2w+FTL_{-3}x+L_{-4}Fx+2L_{-5}Tx,\\
\mathcal Jb&=
2w+L_{-4}Fx+2L_{-5}Tx.
\end{aligned}
\tag{14}
\]

The required divided commutators, obtained integrally and then reduced, are

\[
\begin{aligned}
[B_+,F]&=(H+2)U^2,\\
[B_+,L_{-3}]&=2TU^2+2L_3,\\
[B_+,L_{-4}]&=U,\\
[B_+,L_{-5}]&=L_{-3}U^2+2TU+2E,\\
[B_+,L_{-6}]&=2L_{-4}U^2+H.
\end{aligned}
\tag{15}
\]

For clarity, the complete returns of the terms in (14) are recorded here; each scalar multiplies the original \(x\).

| Input | \(B_+\) return | \(i_R^\dagger=L_5E\) return |
| --- | --- | --- |
| \(w\) | \(1\) | \(1\) |
| \(FTL_{-3}x\) | \(0\) | \(2\) |
| \(L_{-4}Fx\) | \(2\) | \(2\) |
| \(L_{-5}Tx\) | \(2\) | \(2\) |
| \(L_{-3}^2x\) | \(0\) | \(1\) |
| \(L_{-6}x\) | \(2\) | \(2\) |

For example, \(B_+FTL_{-3}x=0\) follows from (7), (15), and \(U^2TL_{-3}x=0\). Also \(B_+L_{-4}Fx=UFx=2x\), while \(B_+L_{-5}Tx=2ETx=2x\). All other entries follow from the same displayed commutators and the fact that the positive modes kill \(x\).

Since \(i_S^\dagger=B_+-i_R^\dagger\), equations (14)–(15), the table, and self-adjointness of \(\mathcal R,\mathcal J\) give

\[
\boxed{
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
\mathcal R
\begin{pmatrix}i_R&i_S\end{pmatrix}
=
\begin{pmatrix}2I&0\\0&I\end{pmatrix},
\qquad
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
\mathcal J
\begin{pmatrix}i_R&i_S\end{pmatrix}
=
\begin{pmatrix}I&I\\I&2I\end{pmatrix}.}
\tag{16}
\]

Consequently the full coordinate zero-mode compression is

\[
\boxed{
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
o(q_2)
\begin{pmatrix}i_R&i_S\end{pmatrix}
=
\begin{pmatrix}0&0\\0&(n+1)I\end{pmatrix}.}
\tag{17}
\]

The \(q_2\) discrepancy cancels on the unsplit return: \(B_+\mathcal R B_-=(2+1)I=0\). The individual discrepancies in (16) remain units. For the actual circle, even the unsplit return is nonzero:

\[
\boxed{
i_R^\dagger o(\mathfrak c)i_R=I,
\qquad B_+o(\mathfrak c)B_-=2I.}
\tag{18}
\]

Thus neither a scalar check on the unsplit \(q_2\) return nor removal of one Casimir component can substitute for the complete state action.

## Exact obstruction to the proposed descent

First, ordinary grade-eight zero modes do not give a representation of the coordinate binomial algebra on a carrier containing \(i_RX\). In that algebra the relation is \(X^2-X-2\binom X2=0\), whereas its proposed operator image satisfies

\[
\bigl(H^2-H-2o(q_2)\bigr)i_R=2i_R\ne0.
\tag{19}
\]

Second, consider a quotient of the actual retained grade spaces compatible with \(i_R\), \(i_R^\dagger\), and \(o(\mathfrak c)\). If the induced circle operator were zero, (18) would make the induced identity of \(X\) zero. Such a quotient therefore loses the whole retained copy of \(X\). This is an exact obstruction to imposing circle annihilation while preserving this return.

The same conclusion applies to the [corrected finite transfer](layer-mode-transfer.md). Its strict lift of a retained map \(A:G_a\to G_b\) is \(\iota_b A p_a\), with \(p_a\iota_a=I\). Strict lifts compose on the retained path. Lifting the first identity in (18) therefore gives \(\iota_2p_2\), which induces the identity on the nonzero degree-two homology. A chain-homotopy correction cannot make this circle action zero on homology while preserving the actual maps in that identity.

This rules out the proposed ordinary-zero-mode descent and any compatible quotient retaining its unit return. It does not rule out a different faithful finite carrier, a different action, or a target-dependent relation in the coordinate algebra.

## Genuine bottom action and transported detector

There is a positive finite construction on the same actual layer. Since \((G_s)_0=(G_s)_1=0\), \(X\) is a bottom for the full residual \(M\)-module, not merely for the Virasoro subalgebra. Every state mode of negative degree kills it. The integral [bottom identities](formal-coordinate-bottom-certificate.md#actual-lowest-action) therefore give

\[
\rho_2([a])=o_2(a)|_X,
\qquad
\rho_2([a*b])=\rho_2([a])\rho_2([b]),
\qquad
\rho_2(O^{\mathrm{pres}}_0(M))=0.
\tag{20}
\]

Thus \(X\) carries an actual unital action of the full presentation \(Q_M\otimes k\); at this odd prime its native associative interpretation is available as well. This action retains every state, including nonconformal state outputs.

For every \(m\ge0\), the fixed-coordinate bottom identity, together with \([E_m]=[q_m]\), proves the full divided grading match

\[
\boxed{
\rho_2([q_m])=\binom{2}{m}I
=\binom Hm\big|_X,
\qquad
\rho_2(Z(t))=(1+t)^2I.}
\tag{21}
\]

This uses the integral whole-series identity, not an inference from the single scalar \(H=2\) in characteristic three. In particular all higher coordinate digits vanish on \(X\).

Let \(Y_R=i_RX\), \(Y_S=i_SX\), and \(Y=Y_R\oplus Y_S\). The actual return inverses in (5) transport (20) to a genuine unital action on this finite space:

\[
\boxed{
\rho_Y([a])
=i_R\rho_2([a])i_R^\dagger
+n^{-1}i_S\rho_2([a])i_S^\dagger
\quad\text{on }Y.}
\tag{22}
\]

Both summands are required. Their projections add to the identity of \(Y\), and their mixed compositions vanish. Hence (22) preserves products and kills all circles exactly. It has \(\rho_Y(Z(t))=(1+t)^2I_Y\).

Equation (22) is a transported bottom action, not the restriction of the physical zero modes on old grade eight. For example it sends \(q_2\) to \(I_Y\) and \(\mathfrak c\) to zero, unlike (16)–(17). Its complete coordinate character has absolute weight two. The old grading has absolute weight eight, so its full scaling series is \((1+t)^8\); already \(\binom83=2\) differs from \(\binom23=0\) in \(k\). Equality of the ordinary \(H\)-eigenvalue modulo three does not identify those divided torus actions.

The original divided Möbius operations are not supplied on this finite bottom action: for example \(ETx=x\), so \(T\) does not preserve \(X\). No finite full divided \(\mathfrak{sl}_2\) module has been constructed here.

## Exact detected spectrum

Let \(C_3\cong\operatorname{LC}(S_M,k)\) be the actual coordinate image from the [formal coordinate spectrum](formal-coordinate-spectrum.md#actual-coordinate-algebra). The conformal line makes \(X_e\ne0\), so (21) proves the actual spectral inclusion

\[
\boxed{\{0,2\}\subseteq S_M.}
\tag{23}
\]

The point zero is supplied by the vacuum; the point two is supplied by the higher pairing bottom. Every nonzero \(X_s\), and every transported copy in (22), restricts the coordinate algebra to the same evaluation \(\operatorname{ev}_2\). Their combined annihilator in \(C_3\) is exactly

\[
\mathfrak m_2=\{f\in\operatorname{LC}(S_M,k):f(2)=0\}.
\tag{24}
\]

This kernel is provably nonzero. The coordinate idempotent \(1-X^2\) evaluates to one at the vacuum point zero and to zero at two. Thus this entire finite family is not coordinate-faithful. Only finitely many layers contribute to old weight two, so enlarging the family by all of them does not change either its finiteness or its detected character.

Adding the vacuum detector gives the exact action on \(\{0,2\}\), with annihilator the functions vanishing at both points. That enlarged detector is faithful if and only if \(S_M\subseteq\{0,2\}\). No such exclusion of other actual spectral points has been proved. Equations (20)–(22) therefore furnish a valid full-state detector and a concrete replacement action, while locating the remaining obstruction at joint coordinate faithfulness and finite divided-action closure.

The new finite symbolic check used Virasoro commutation on a weight-two highest vector and the integral divided commutators (15). It verified all six pairs of returns in the table, \(\mathcal Rz=0\), \(\mathcal Rw=2w\), (12) on \(w\), and both matrices (16). No VOA-family divisibility test or recheck of unchanged results was used.
