# Divided Möbius source relation

Author derivation, 2026-10-25, continuing from ad4ed3f. The [entry](../ENTRY.md) was read in full. The positive coordinate used to normalize the mixed stress compensator acts integrally on the full projected lattice, including its vacuum line. It therefore gives actual divided operators on the projected linking quotient. Their first characteristic-three obstruction is nonzero on an explicit universal state. The third divided conjugation also detects the Frobenius vector field that ordinary commutators miss.

These are additional source constraints, not a proof of the full secondary-kernel theorem. In particular the third divided relation couples two quotient classes; it does not declare either one zero.

## The full actual projected row

Use the conformal-line branch above three, with \(3\nmid n\), \(c=24n\), and the standing actual lattices

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad C=L\cap3U.
\tag{1}
\]

Let \(\mathcal W\) be the rational vacuum Virasoro summand, let \(\pi\) be its orthogonal projection, and put

\[
\overline{\mathcal K}=\pi(A+C)
=S\mathbf1\oplus\mathcal K,\qquad
\mathcal M=\mathcal W/\overline{\mathcal K}.
\tag{2}
\]

All states have finite conformal support. The vacuum line in (2) is essential: positive coordinates can create a nonzero vacuum component from a positive state. The [mixed completion calculation](mixed-stress-completion.md) gives an explicit unit vacuum component from the actual divided cubic.

The supplied coordinate operations preserve \(A,L,U,C\). Their preservation of \(U\) follows equally from the invariant pairing and the adjoint negative-coordinate distributions. Orthogonal projection commutes with every Virasoro expression: both the vacuum summand and its orthogonal complement are invariant. Consequently positive integral coordinates preserve \(\overline{\mathcal K}\).

Consider

\[
g(u)=u+\frac{u^2}{2},\qquad
g^{-1}(y)=\sqrt{1+2y}-1.
\tag{3}
\]

Since two is a unit, recursive inversion with linear coefficient one gives both series over \(S\). The positive-coordinate subgroup is split. On every finite state, only finitely many lowering terms contribute, so its actions

\[
\mathscr C=U(g),\qquad \mathscr C^{-1}=U(g^{-1})
\tag{4}
\]

are inverse automorphisms of \(\overline{\mathcal K}\) and of \(\mathcal M\). No completion of the state inputs is used. The [projected translation calculation](projected-translation-glue.md) uses the same full-row convention.

## Integral divided compensator

The ordinary mixed compensator is

\[
\mathsf P_2=4L_1+\sum_{m\ge3}(-1)^{m+1}L_m.
\tag{5}
\]

Its sums are locally finite. The exact coordinate identity proved in the mixed completion note is

\[
\mathscr C\mathsf P_2\mathscr C^{-1}=4L_1.
\tag{6}
\]

The Schwarzian scalar vanishes for this vector field. Define the divided operators

\[
\boxed{
\mathsf D_r
=\mathscr C^{-1}\frac{L_1^r}{r!}\mathscr C
=\frac{\mathsf P_2^r}{4^r r!}
\qquad(r\ge0).
}
\tag{7}
\]

Despite the displayed factorial, each operator preserves \(\overline{\mathcal K}\). Indeed \(L_1^r/r!\) is the coefficient of the integral Möbius coordinate action, and (4) preserves the lattice in both directions. Thus (7) defines actual operators on \(\mathcal M\), with

\[
\mathsf D_i\mathsf D_j
=\binom{i+j}{i}\mathsf D_{i+j}.
\tag{8}
\]

This conclusion concerns the supplied coordinate distributions. It does not follow from ordinary \(\mathsf P_2\)-stability alone.

If a quotient class \(m\in\mathcal M\) satisfies \(\mathsf D_1m=0\), then \(\mathsf D_2m=0\), because two is invertible. Equation (8) gives

\[
3\mathsf D_3m
=\mathsf D_2\mathsf D_1m=0.
\]

There is therefore a well-defined \(S\)-linear map

\[
\boxed{
\beta_3:\ker(\mathsf D_1:\mathcal M\to\mathcal M)
\longrightarrow\mathcal M[3]\cap\ker\mathsf D_1,
\qquad m\longmapsto\mathsf D_3m.
}
\tag{9}
\]

It is the first divided obstruction to promoting ordinary invariance to invariance under the whole Möbius coordinate action. It is computed in the actual projected quotient; no new coefficient module has been substituted for it.

## A nonzero universal class

The map (9) is not automatically zero. First work in the conjugated \(L_1\) coordinate and take

\[
u=\frac13L_{-5}\mathbf1.
\tag{10}
\]

The numerator is an actual ordinary Virasoro state. The exact commutators give

\[
L_1u=2L_{-4}\mathbf1,\qquad
L_1^2u=10L_{-3}\mathbf1,\qquad
\frac{L_1^3}{6}u=\frac{20}{3}\omega.
\tag{11}
\]

Hence \([u]\in\mathcal M\) is killed by \(L_1\), while its third divided image is nonzero: the established actual grade-two lattice is

\[
\overline{\mathcal K}[2]=S\omega,
\]

and \(20\) is a unit at three. That divided image has exact additive order three. In particular \([u]\ne0\); its order is also exactly three because \(3u\) is actual.

Returning to the original coordinate, put \(q=\mathscr C^{-1}u\). Then

\[
\mathsf P_2q=8\mathscr C^{-1}L_{-4}\mathbf1
\in\overline{\mathcal K},
\qquad
\boxed{
\beta_3([q])
=\left[\mathscr C^{-1}\frac{20}{3}\omega\right]\ne0.
}
\tag{12}
\]

The nonvanishing follows from the actual automorphism (4), not from an assumption that its positive part alone is preserved. This gives an explicit ordinary-compensator solution with a nontrivial divided obstruction, uniformly on the standing target branch. It is not an actual secondary triple: no assertion that a required negative-generator output of this \(q\) is actual is made.

## The divided field action

For a Laurent vector field \(f(y)\partial_y\), write \(L_f\) for its Virasoro operator, in the convention

\[
[L_1,L_f]=L_{\delta f},\qquad
\delta f=2yf-y^2f'.
\]

Möbius conjugation has no Schwarzian scalar. Its full divided action is

\[
e^{tL_1}L_fe^{-tL_1}
=L_{\mathscr J(t)f},
\qquad
\boxed{
\mathscr J(t)f(y)
=(1+ty)^2f\!\left(\frac{y}{1+ty}\right).
}
\tag{13}
\]

If \(\mathscr J_r\) denotes the coefficient of \(t^r\), then

\[
\mathscr J_r(y^s)
=\binom{2-s}{r}y^{s+r}.
\tag{14}
\]

Every coefficient is integral, including for negative Laurent exponents. This proves the integrality of the divided adjoint action directly, without reducing an ordinary commutator divided by a nonunit.

Let \(s=\sqrt{1+2y}\). In the normalized coordinate (3), the negative generators have the accepted fields

\[
a(y)=\frac{s^3}{(s-1)^2},\qquad
b(y)=\frac{s^4}{(s-1)^4}.
\tag{15}
\]

Their Schwarzian residues under \(\mathscr C\) are zero. In the residue field \(k\) of characteristic three, their difference is

\[
f(y)=b(y)-\frac12a(y)
=y^2\frac{s^3}{(s^3-1)^2}.
\tag{16}
\]

Put \(Y=y^3\), \(t_0=s^3=\sqrt{1+2Y}\), and

\[
F(Y)=\frac{t_0}{(t_0-1)^2}.
\]

Then \(f=y^2F(y^3)\), so its ordinary action \(\delta f\) vanishes. However (13) gives in characteristic three

\[
\mathscr J(t)f
=y^2F\!\left(\frac{Y}{1+t^3Y}\right).
\]

Since

\[
F'(Y)=-\frac{t_0+1}{t_0(t_0-1)^3},
\]

the first nonzero positive divided coefficient is

\[
\boxed{
\mathscr J_3f
=\frac{y^8(t_0+1)}{t_0(t_0-1)^3}
\ne0.
}
\tag{17}
\]

Its leading Laurent term is \(2y^{-1}\). Thus the Frobenius direction is invisible to the first two positive divided coefficients, but not to the third. Ordinary \(\delta^3=6\mathscr J_3\) cannot see this coefficient after reduction.

## The actual coupled quotient constraint

There is a precise reason that detecting (17) does not by itself cancel the source. Work in the \(L_1\) coordinate and let \(X\) be an actual lattice-preserving mode operator whose divided conjugates \(X_r\) satisfy

\[
e^{tL_1}Xe^{-tL_1}=\sum_{r\ge0}t^rX_r.
\tag{18}
\]

For example, \(X=\mathscr C\mathsf B\mathscr C^{-1}\), or \(X=\mathscr C(\mathsf B-\mathsf A/2)\mathscr C^{-1}\), has this property. Its negative part is finite and its positive part acts locally finitely. Both conjugating coordinate actions and the original integral generators preserve the full projected row.

Let \(m\in\mathcal M\) obey \(L_1m=0\) and \(Xm=0\). The third coefficient of \(e^{tL_1}X=(\sum t^rX_r)e^{tL_1}\) is

\[
\frac{L_1^3}{6}X
=X\frac{L_1^3}{6}
+X_1\frac{L_1^2}{2}
+X_2L_1+X_3.
\]

Applying it to \(m\), the first two divided derivatives of \(m\) vanish. Hence

\[
\boxed{
X_3m=-X\beta_3(m).
}
\tag{19}
\]

Here \(\beta_3\) denotes the conjugated version of (9). The right side is killed by three. It need not be zero, as ordinary invariance does not force \(\beta_3(m)=0\).

For a rational input \(q\), the hypotheses \(L_1[q]=0\) and \(X[q]=0\) are literal actuality statements for its compensator and negative-generator output in the full projected row. In a mixed sum with independent inputs, they cannot be imposed on a summand without proof. For the residual operator in (16), separate actuality of the corresponding residual output is likewise required.

Equations (9), (17), and (19) isolate the next coordinate datum missing from an ordinary-commutator argument. The full actual secondary triple may impose stronger coupled relations on this divided obstruction. No such vanishing theorem is established here, and no quotient class is discarded because its order or its scalar period agrees with another one.
