# Integrated tail and the retraction kernel

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full, together with the current next step, for batch 33 from `ad4ed3f`. The actual one-coefficient Hochschild bar admits a complete integral contraction onto the free mixed envelope of its coefficient bar. Consequently the kernel of the current-module retraction has three explicit homology summands, not only Connes images of current-module cycles. An actual scalar-current construction realizes the additional summand with its dual color in the free enveloping coefficient. It retains the integrated \(C\)-lift and has an integral detector on the actual scalar/dual-current subdiagram. By contrast, placing the dual color in the auxiliary coefficient gives an explicit boundary for its selected denominator multiple. The full-current stress relation retains noncentral return terms, so neither full survival of the new candidate nor its identification with the native root correction is asserted.

## The coefficient bar retains the free enveloping factor

Use the actual associative coefficient object

\[
\mathsf A=U(\mathfrak g),\qquad
\mathsf N=\mathsf M\otimes\mathsf A,
\qquad
\mathsf E=\mathsf A\ltimes\mathsf N,
\]
\[
a\cdot(m\otimes u)=\sum a_{(1)}m\otimes a_{(2)}u,
\qquad
(m\otimes u)\cdot a=m\otimes ua.
\tag{1}
\]

The physical dual color is retained separately from the auxiliary square-zero ideal \(\mathsf N\). Let

\[
\mathcal C=C^{(1)}_\bullet(\mathsf E),
\qquad
\mathcal D=C_\bullet(\mathsf A,\mathsf N),
\qquad
\mathcal B=\mathcal B_\bullet(\mathsf A,\mathsf M).
\tag{2}
\]

Here \(\mathcal D\) is the coefficient-root Hochschild bar, while \(\mathcal B\) is the current module bar. They are different actual chain complexes. Write \(i:\mathcal D\to\mathcal C\) for root inclusion, \(r:\mathcal C\to\mathcal D\) for signed rotation of the unique coefficient to the root, and

\[
\pi:\mathcal D\longrightarrow\mathcal B,
\qquad
\pi((m\otimes u)[a_1|\cdots|a_q])
=\varepsilon(u)m[a_1|\cdots|a_q].
\]

The [Hopf section](current-bar-retraction.md#the-counit-retraction-and-hopf-section) is denoted here by \(j:\mathcal B\to\mathcal D\), so the earlier maps are

\[
J=ij,\qquad \rho=\pi r,\qquad \pi j=1.
\tag{3}
\]

In particular, \(\rho\) forgets more than the position of the coefficient. The counit in \(\pi\) also forgets its positive right enveloping factor. Define the actual chain kernel

\[
\mathcal K=\ker(\pi:\mathcal D\to\mathcal B).
\tag{4}
\]

There is the literal chain decomposition \(\mathcal D=j\mathcal B\oplus\mathcal K\). No acyclicity of \(\mathcal K\) follows from the Hopf section.

## The integral Euler formula contracts every coefficient position

Let \(e,E\) be the integral Euler Cartan operators for the square-zero ideal, with the conventions of the current-bar note. Besides their established Cartan identity, the one-coefficient sector has the literal chain identities

\[
\boxed{eB=ir,\qquad e=ire.}
\tag{5}
\]

To check the first, exactly one normalized summand of \(B\) puts the unique \(\mathsf N\)-entry in the last barred position. Applying \(e\) rotates that entry to the root with exactly the sign used by \(r\); every other summand has zero Euler derivative. For the second, every nonzero output of \(e\) already has its coefficient at the root.

Thus the Cartan identity becomes the explicit chain homotopy

\[
\boxed{1-ir-Bire=bE+Eb.}
\tag{6}
\]

Equivalently, the mixed maps

\[
\mathcal R(c)=rc+\eta rec,
\qquad
\mathcal S(p+\eta q)=ip+Biq
\tag{7}
\]

give an integral deformation retract

\[
\mathcal C\rightleftarrows\mathbb F(\mathcal D),
\qquad
\mathbb F(\mathcal D)=\mathcal D\oplus\eta\mathcal D,
\]

where \(b(p+\eta q)=bp-\eta bq\) and \(B(p+\eta q)=\eta p\). One has \(\mathcal R\mathcal S=1\), and (6) is \(1-\mathcal S\mathcal R=bE+Eb\). These are formulas on the actual normalized tensors. They use neither flatness nor averaging.

The degree-two homotopy is particularly short:

\[
\boxed{
\begin{aligned}
E(n[a|b])&=0,\\
E(a[n|b])&=-1[n|b|a],\\
E(a[b|n])&=-1[b|n|a]-1[n|a|b],
\end{aligned}}
\qquad n\in\mathsf N,\quad a,b\in\mathsf A.
\tag{8}
\]

All barred scalar units are normalized to zero. The identities follow directly from the finite displayed Cartan formula; no matrix-trace quotient is involved.

## The retraction kernel has three homology contributions

Let \(\eta_2\) be an actual two-cycle with \(\rho\eta_2=0\). Equation (6) gives the exact chain formula

\[
\boxed{
\eta_2=i(r\eta_2)+Bi(re\eta_2)+bE\eta_2.
}
\tag{9}
\]

Here \(r\eta_2\in Z_2(\mathcal K)\), while \(re\eta_2\in Z_1(\mathcal D)\). Splitting the latter by (3), put

\[
\xi=\rho e\eta_2,
\qquad
k_1=re\eta_2-j\xi,
\qquad
k_2=r\eta_2.
\]

Then \(\xi\in Z_1(\mathcal B)\), \(k_1\in Z_1(\mathcal K)\), and

\[
\boxed{
[\eta_2]=[ik_2]+[BJ\xi]+[Bik_1].
}
\tag{10}
\]

The homotopy (6) preserves \(\ker\rho\), since \(\rho E=0\). It therefore proves the actual decomposition

\[
\boxed{
H_2(\ker\rho)
\cong H_2(\mathcal K)\oplus H_1(\mathcal B)\oplus H_1(\mathcal K).
}
\tag{11}
\]

The familiar \(BJ\)-cycles give exactly the middle summand. The two remaining summands retain the free enveloping coefficient and cannot be removed by moving its position around the bar.

Every map above is natural for the actual old-current inclusion. On its relative cone, use the negative of each odd Euler operator on the shifted old component. Equations (5)–(11) then hold with \(\mathcal C,\mathcal D,\mathcal B,\mathcal K\) interpreted as the corresponding old-relative complexes. No old cycle has been discarded.

## An actual integrated dual tail gives the additional cycle

Let \(\mathfrak v=\mathbf1\otimes\mathbf1\) be the physical vacuum coefficient. Take an actual scalar central current \(w\) with \(w\mathfrak v=0\), and an actual integrated dual current \(x\). Thus \(\varepsilon(x)=0\), while its physical dual label remains free. Define

\[
\zeta_{x,w}=(\mathfrak v\otimes x)[w]\in\mathcal D_1,
\]
\[
\boxed{
\eta_{x,w}=Bi\zeta_{x,w}
=1[\mathfrak v\otimes x|w]-1[w|\mathfrak v\otimes x].
}
\tag{12}
\]

The actual bimodule action gives

\[
b\zeta_{x,w}
=\mathfrak v\otimes xw-
\bigl(w\mathfrak v\otimes x+\mathfrak v\otimes wx\bigr)=0.
\]

Consequently

\[
\boxed{
b\eta_{x,w}=B\eta_{x,w}=0,
\qquad \rho\eta_{x,w}=\rho e\eta_{x,w}=0,
\qquad re\eta_{x,w}=\zeta_{x,w}.
}
\tag{13}
\]

This lies in the last summand of (11), rather than the \(BJ\) summand. Its free label is in the enveloping factor of the coefficient, not in the main torsion module.

There are horizontal actual old choices. The [old lift construction](old-collision-lift-transgression.md) supplies the \(t\)-independent currents \(w=E_d\) and \(x=O_v\). Equation (12) is then horizontal and linear in the full free \(v\in U\). In the scalar unary sector, take instead

\[
w=E_d=d\mathbf1\,dz/z,
\qquad
x=K_1=\epsilon\mathbf1\,dz/z.
\tag{14}
\]

The [old scalar-current projection](old-unary-source-period.md#the-constant-kernel-in-the-free-source-cone) retains \(K_1\), and the integrated dual label in (14) is allowed in the new colored carrier. The original old source has only ordinary \(I\)-current labels and main torsion color, so (14) is not automatically an old-source chain.

For a linear family \(x_v\), the free-lift identities remain literal:

\[
\boxed{
\eta_{x_{v+c},w}-\eta_{x_v,w}=\eta_{x_c,w},
\qquad
a\eta_{x_v,w}=\eta_{x_{av},w}.
}
\tag{15}
\]

When \(av\in C\), the right side is still an integrated dual-\(C\) chain. It is not set to zero by the main quotient \(U\to M\). In particular, \(d\eta_{K_1,E_d}\) retains the label \(K_d\).

## The scalar subdiagram has an integral detector

Restrict to an actual scalar/dual-current diagram with commuting labelled currents \(w,x\), the vacuum coefficient \(\mathfrak v\), and the actual marked-color outputs of \(x\mathfrak v\). The latter may be the two Cauchy placements \(m_{\rm aux}-m_{\rm main}\), or the old main output \(-m_{K_0v}\). The map sending \(\mathfrak v\) to \(1\) and every colored coefficient output to zero is a module map to the trivial coefficient module for this restricted diagram.

Its enveloping coefficient bar maps to the regular polynomial coefficient bar of

\[
A_{\rm sc}=R[w,x].
\tag{16}
\]

This is a calculation on the labelled restricted diagram; injectivity of its enveloping map into the full current algebra is not presumed. In that target define the actual degree-one Hochschild cocycle

\[
\lambda_w(n[a])=n\,\partial_w a\in R[w,x].
\tag{17}
\]

It kills boundaries by the ordinary Leibniz identity. No division is used, and \(w\) remains the original labelled generator \(E_d\) or \(D_{d\mathbf1}\), not a divided unit current. The image of \(\zeta_{x,w}\) has value

\[
\lambda_w(x[w])=x\ne0.
\tag{18}
\]

Composing (17) with \(re\) detects (12) in degree two. It reads \(x\) on \(\eta_{x,w}\), and \(ax\ne0\) on its nonzero scalar multiple over the DVR. Since \(re\,b=-b\,re\), it kills every two-boundary. The original old physical-color source maps to zero under this restricted coefficient projection, so the same detector is relative to that source.

Thus the integrated-tail candidate and its free \(C\)-multiple are nonzero in this actual restricted diagram. This does not prove survival after all ordinary currents, unary relations and collision products are restored. The explicit full-current compatibility is recorded below.

## Auxiliary coefficient tails have a concrete denominator boundary

The position of the physical dual color matters. Let \(z\) be an ordinary scalar central tail with \(\varepsilon(z)=0\), and set

\[
\zeta_{z,w}(m)=(m\otimes z)[w],
\qquad \eta_{z,w}(m)=Bi\zeta_{z,w}(m).
\]

Take the actual dual Cauchy current \(x_v\), for which

\[
x_v\mathfrak v=m_{\rm aux}(v)-m_{\rm main}(\bar v).
\tag{19}
\]

Both scalar currents have zero total marked action. The actual coefficient two-chain

\[
q(v)=-(\mathfrak v\otimes z)[w|x_v]
+(\mathfrak v\otimes z)[x_v|w]
\tag{20}
\]

therefore has boundary

\[
\boxed{
bq(v)=\zeta_{z,w}(m_{\rm main}(\bar v))
-\zeta_{z,w}(m_{\rm aux}(v)).
}
\tag{21}
\]

Applying \(B\) gives

\[
\eta_{z,w}(m_{\rm aux}(v))
-\eta_{z,w}(m_{\rm main}(\bar v))
=bBi q(v).
\]

If \(a\bar v=0\), then the main-color multiple vanishes as a chain, and

\[
\boxed{
a\eta_{z,w}(m_{\rm aux}(v))=bBi q(av).
}
\tag{22}
\]

This is an actual integral three-chain boundary. Its integrated label \(av\in C\) remains in \(q(av)\); no free color is quotiented out. It also remains a boundary after retaining the old source. Hence these coefficient-color scalar tails cannot carry a nonzero prescribed connecting class \(Z=[a\eta]\). The integrated-tail construction (12) avoids this particular equation because its dual color is the free right enveloping word itself.

## The stress bracket retains its noncentral return

For any actual ordinary currents \(s,t\), write a specific scalar/noncentral bracket decomposition as

\[
[s,t]=j+\gamma c,
\qquad c=D_{d\mathbf1}.
\tag{23}
\]

The currents and coefficient \(\gamma\) must come from the actual global pole calculation. In particular the local Virasoro central term \(12n\) does not by itself identify the global noncentral current \(j\), its old term, or the allowed-label factor in \(\gamma\).

For \(n_x=\mathfrak v\otimes x\), define

\[
P_{s,t}(n_x)=-n_x[s|t]+n_x[t|s],
\qquad
\operatorname{ad}_s(n_x)=s\cdot n_x-n_x\cdot s.
\]

The actual Hopf action computes the coefficient return explicitly:

\[
\boxed{
\operatorname{ad}_s(n_x)
=(s\mathfrak v)\otimes x+
\mathfrak v\otimes[s,x].
}
\tag{24}
\]

Directly taking the Hochschild boundary of \(P_{s,t}\) gives the integral relation

\[
\boxed{
\gamma n_x[c]
=bP_{s,t}(n_x)-n_x[j]
-(\operatorname{ad}_s n_x)[t]
+(\operatorname{ad}_t n_x)[s].
}
\tag{25}
\]

All terms on the right retain their actual main/auxiliary coefficient action and integrated dual-current bracket. Put

\[
\mathscr R_{s,t}(n_x)
=-n_x[j]-(\operatorname{ad}_s n_x)[t]
+(\operatorname{ad}_t n_x)[s].
\]

This combination is a one-cycle, and (25) gives

\[
\boxed{
\gamma\eta_{x,c}
=-bBiP_{s,t}(n_x)+Bi\mathscr R_{s,t}(n_x).
}
\tag{26}
\]

Even if a specified allowed global realization makes \(\gamma\) a unit, (26) reduces the scalar-tail class to these returning terms; it does not set it to zero. Conversely, an actual filler for the complete return supplies an actual filler of the corresponding scalar-tail multiple. A projection killing the nonscalar currents and their returns would generally violate (23). This is the precise limitation of the restricted detector (17), rather than an assumed extension of it to every current.

## The native root cycle still needs its own image

The [root correction](root-transport-resolution.md#the-correction-has-an-explicit-old-face) is the actual relative cycle

\[
\mathcal R(v)=\bigl(Q(v),-[E_d;\epsilon\bar v]\bigr),
\qquad bQ(v)=i[E_d;\epsilon\bar v].
\tag{27}
\]

The new cycle (12) has the required free integrated color and retains a nonzero \(C\)-multiple on its scalar subdiagram. Its horizontal old choices are therefore actual candidates for a component of the image of (27). No equality between them has been proved. The fused state-product face in \(Q\), the specified old component and its scalar unary relation still have to map to the full Hochschild equations.

For the scalar family, a direct map from only the unary Moore quotient would additionally require a boundary for \(d\eta_{K_1,E_d}\). The restricted calculation shows that this boundary is not automatic. The original free source and its connecting class must therefore be retained when attempting the attachment.

The completed result is the chain-level decomposition (9)–(11), the actual integrated-tail family (12), its restricted integral detector, and the explicit exclusion (22) for coefficient-color scalar tails. For a native primitive \(p\), the requirement \(Z=[a(p-J\rho p)]\) can now be tested in the three actual summands of (11). The construction does not identify those components for \(Q(v)\), discard the original Tor kernel, replace the full Tate deck chain, or prove arithmetic period cancellation.
