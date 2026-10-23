# Colored unit current primitive

Status: the retained scalar-current cycle has an explicit integral relative primitive after the genuine dual color is allowed to move from the main module into an integrated field. A single global elliptic collision kernel gives the primitive, with all marked-point faces accounted for. It uses \(d\mathbf1\in I\) and a dual-state field; it uses neither \(D_{\mathbf1}\) nor division by \(d\). The old scalar-current cycle, lift-period ambiguity, and extension of the fractional cyclic pairing remain explicit. Written 2026-10-23.

## The colored coefficient module

The [entry](../ENTRY.md) was read in full. Retain

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad
I=A\cap\nu^{-1}U,
\qquad
C=L\cap\nu^{-1}U,
\qquad
M=U/C.
\tag{1}
\]

The submodule \(C\) is stable under all \(A\)-modes and the supplied coordinate operations: both \(L\) and \(\nu^{-1}U\) have those properties. Consequently \(\epsilon C\) is a square-zero vertex ideal in the actual cotangent algebra

\[
W=A\oplus\epsilon U,\qquad \epsilon^2=0.
\]

In particular,

\[
W_{\mathrm{main}}=W/\epsilon C=A\oplus\epsilon M
\tag{2}
\]

is an actual \(W\)-module, indeed a quotient vertex algebra. Use the integrated label ideal and the auxiliary module

\[
\boxed{
J=I\oplus\epsilon U\subseteq W,
\qquad
W_{\mathrm{aux}}=A_I^\circ\oplus\epsilon U,
\qquad
A_I^\circ=R\mathbf1+I.
}
\tag{3}
\]

The auxiliary module is \(J\)-stable. An \(I\)-field preserves \(A_I^\circ\) and \(U\); an \(\epsilon U\)-field sends \(A_I^\circ\) into \(\epsilon U\), and kills \(\epsilon U\). This uses the actual mixed field

\[
Y(\epsilon v,z)a
=\epsilon e^{zT}Y_U(a,-z)v.
\tag{4}
\]

Take the part of the collision complex with exactly one \(\epsilon\) color among all integrated labels and coefficient states. Every differential preserves that part. It includes the original sector \(\epsilon M\otimes A_I^\circ\), but also allows the dual color in the auxiliary module or an integrated field. Thus this is a specified enlargement of the original fixed-color current cone, rather than a consequence internal to its old Chevalley presentation.

The old source remains the \(I\)-labelled complex on \(\epsilon M\). No old current with an \(\epsilon U\)-label is needed below. Vacuum insertion embeds that source in the first coefficient summand of the new two-mark complex.

## The retained scalar cycle

Write \(I_0=dR\mathbf1\), with the chosen nonzero generator \(d\). For a homogeneous \(v\in U_k\), \(k>0\), let \(\bar v\) be its class in \(M\). Put

\[
H_t(z)=Z(z/t,Q)-Z(z,Q),
\]
\[
D_c=H_t(z)z^{\mathrm{wt}(c)-1}c\,dz,
\qquad
E_d=d\mathbf1\,\frac{dz}{z}.
\tag{5}
\]

The allowed scalar current \(D_{d\mathbf1}\) has separate main and auxiliary actions \((-d,+d)\). Hence

\[
\begin{aligned}
\sigma_{\mathrm{main}}(\bar v)
&=[D_{d\mathbf1};\epsilon\bar v\otimes\mathbf1],\\
\sigma_{\mathrm{aux}}(v)
&=[D_{d\mathbf1};\mathbf1\otimes\epsilon v]
\end{aligned}
\tag{6}
\]

are genuine degree-one cycles. Their total actions cancel by scalar balancing. This is true before imposing \(d\bar v=0\).

The old current \(E_d\) has no residue at the retained main mark. Its logarithmic node residues are part of the usual dualizing differential and are retained by the accepted forward sewing relation. On the old marked module it acts as zero. Consequently

\[
\boxed{
\Omega(v)=-[E_d;\epsilon(T+k)\bar v]
}
\tag{7}
\]

is an actual old degree-one cycle.

## A single global collision kernel

Use the global elliptic kernel from [the product calculation](elliptic-product-kernel.md):

\[
K_t(z,w)=Z(z/w)-Z(z)+Z(w)-Z(t),
\qquad
F_t(z,w)=K_t(z,w)H_t(w).
\]

Define

\[
\boxed{
G_t(z,w)
=F_t(z,w)-H_t(z)H_t(w)
=H_t(w)\bigl(Z(z/w)-Z(z/t)+Z(w)-Z(t)\bigr).
}
\tag{8}
\]

It is elliptic separately in the two variables and integral over the marked-point ring. Its possible poles lie only at the main mark, auxiliary mark, and diagonal. Its node representatives are the difference of the already constructed representatives for \(F_t\) and the product of the two Cauchy differences. In particular it adds no new denominator, vertical pole, or normalization at two or three.

Let \(\mathcal P(v)\) be the actual global two-field collision chain with first label \(d\mathbf1\), second label \(\epsilon v\), both coefficient states equal to the genuine \(A\)-vacuum, and scalar kernel \(G_t\). This chain has exactly one dual color. It is linear in the actual integral state \(v\).

Its complete boundary is

\[
\boxed{
d_{\mathrm{coll}}\mathcal P(v)
=\sigma_{\mathrm{main}}(\bar v)+i\Omega(v).
}
\tag{9}
\]

The next paragraph computes every face of (9); no replacement by an abstract Chevalley degree-two relation is used.

## The marked and collision face

The following computation uses the ordered-current convention of the [elliptic product kernel](elliptic-product-kernel.md). The scalar label has weight zero and only mode \((d\mathbf1)_{-1}=d\,\mathrm{id}\).

* **Auxiliary second-variable face.** Since \(K_t(z,t)=H_t(z)\), the bracket in (8) vanishes at \(w=t\). It cancels the simple pole of \(H_t(w)\). This face is zero.
* **Main first-variable face.** The principal coefficients of \(K_t(z,w)\) and \(H_t(z)\) at \(z=1\) are both \(-1\). Their difference is regular there. The scalar field has no other mode, so this face is zero.
* **Auxiliary first-variable face.** The term \(-Z(z/t)\) has principal coefficient \(-1\). With the differential's first-variable action sign, this face is
  \[
  +d[D_{\epsilon v};\mathbf1\otimes\mathbf1].
  \]
* **Diagonal face.** Only \(Z(z/w)\) has a diagonal pole. The actual collision is \((d\mathbf1)_{-1}\epsilon v=d\,\epsilon v\). Its face is
  \[
  -[D_{d\epsilon v};\mathbf1\otimes\mathbf1]
  =-d[D_{\epsilon v};\mathbf1\otimes\mathbf1].
  \]
  Thus the two preceding faces cancel exactly. Neither is discarded merely because its state is a scalar multiple.
* **Main second-variable face.** For \(w=1+x\), the coefficient family for \(F_t\) has \(B_{k,-2}=-1\), \(B_{k,-1}=-k\). The product kernel \(H_t(z)H_t(w)\) has coefficient \(-H_t(z)\) at \(x^{-1}\) and no \(x^{-2}\) term. Since \((\epsilon v)_{-2}\mathbf1=\epsilon Tv\) and \((\epsilon v)_{-1}\mathbf1=\epsilon v\), this face is exactly
  \[
  [D_{d\mathbf1};\epsilon\bar v\otimes\mathbf1]
  -[E_d;\epsilon(T+k)\bar v\otimes\mathbf1].
  \]
  This is the right side of (9).

Every other mode of \(\epsilon v\) on the vacuum is zero. The node-branch contributions are paired using the full opposite-coordinate action and sewn coevaluation exactly as for \(F_t\) and \(H_t(z)H_t(w)\) separately. Thus (9) is an integral identity in the specified forward-sewn collision enlargement.

For comparison, the product kernel alone gives

\[
d_{\mathrm{coll}}\mathcal S(v)
=\sigma_{\mathrm{aux}}(v)-\sigma_{\mathrm{main}}(\bar v),
\tag{10}
\]

and \(F_t\) gives \(\sigma_{\mathrm{aux}}(v)+i\Omega(v)\). Their difference is (8). Formula (10) explains the color motion, while the single-kernel proof above exhibits all actual collision faces.

## The relative primitive and its scope

Use the cone convention

\[
\partial(y,x)=(dy+ix,-dx).
\]

Since \(d\Omega(v)=0\), equation (9) gives the explicit primitive

\[
\boxed{
\partial\bigl(\mathcal P(v),-\Omega(v)\bigr)
=\bigl(\sigma_{\mathrm{main}}(\bar v),0\bigr).
}
\tag{11}
\]

This proves that the scalar endpoint is zero in the relative homology of the specified colored global collision enlargement. The construction uses the allowed current \(D_{d\mathbf1}\) and the actual dual field \(D_{\epsilon v}\). It never replaces the former by \(D_{\mathbf1}\), and never divides a current or state by \(d\).

The assertion is relative. In the absolute two-mark collision complex, (9) identifies the scalar cycle with the negative of the retained old cycle \(i\Omega(v)\); it does not separately contract that old cycle. Moreover, the original current-cone Shapiro defect is unchanged by this calculation. Equation (11) is a new actual collision relation after allowing the dual color to move, not a proof that the fixed-color Chevalley cone was already acyclic.

## Selected state and lift dependence

The selected endpoint from [global cotangent comparison](global-cotangent-comparison.md) has the form

\[
v_n=\frac{\lambda f_{2,n+1}(t,Q)}d
\,T^{(n-2)}\omega\in U\otimes S
\qquad(n\ge2),
\tag{12}
\]

with \(\lambda\omega\in I\) and \(d\bar v_n=0\). Its integrality is already supplied by the divided dual-basis sum in that construction. Applying (11) to this actual integral state is legitimate; (11) introduces no new division. The resulting old coefficient is

\[
\epsilon(T+n)\bar v_n.
\tag{13}
\]

The allowed multiple \(\lambda\) and its original arithmetic normalization are retained. For \(n=1\) the earlier endpoint is already zero.

If two integral lifts differ by \(c\in C_k\), then

\[
\bigl(\mathcal P(v+c),-\Omega(v+c)\bigr)
-\bigl(\mathcal P(v),-\Omega(v)\bigr)
=\bigl(\mathcal P(c),0\bigr)
\tag{14}
\]

is a degree-two cycle. Thus the boundary statement and relative vanishing are independent of the chosen lift. The primitive itself is determined only up to these explicit cycles. A scalar higher pairing must have compatible periods on (14) before its value can be called lift independent.

There is also a canonical torsion-state formulation. Since \(W/\epsilon C=A\oplus\epsilon M\) is an actual quotient vertex algebra, one may replace both the integrated dual labels and the auxiliary dual summand by \(\epsilon M\), using

\[
J'=I\oplus\epsilon M,\qquad
W'_{\mathrm{aux}}=A_I^\circ\oplus\epsilon M.
\tag{15}
\]

Then (8)–(11) are defined directly and linearly on \(\bar v\), without a lift. This is a specified quotient of the colored collision construction, not a claim that the original integral cyclic pairing descends to the larger torsion-colored domain.

## Pairing limitation

The primitive settles the relative scalar-cycle endpoint in the explicit colored collision enlargement. It does not by itself extend the selected pairing divided by twelve to every new chain and every lift-period cycle.

There is one exact compatibility with an ordinary sewn zero-mode trace: for every homogeneous \(v\in U_k\),

\[
o(Tv)=-k\,o(v),
\qquad
o((T+k)v)=0.
\tag{16}
\]

Thus such a trace gives zero on the old coefficient in (7), with no division. This identity is not a construction of the required fractional higher pairing on \(\mathcal P(v)\), nor an assertion that all its lift periods vanish. The quotient in (15) likewise need not inherit the perfect \(R\)-valued cotangent form.

The remaining comparison is therefore precise: extend the selected normalized cyclic pairing through the actual color-moving chain (8), consistently with (14), and identify that extension with the native sewn bimodule pairing. The scalar endpoint now has an explicit higher primitive; its arithmetic normalization has not been declared automatic.
