# Vanishing from an auxiliary String fiber

Status: author complete saved-file readback and root's sole independent proof and primary-source review **PASS**. This note computes the proposed higher-semiadditive integral over an auxiliary finite String trivialization space. Its Morava-\(E\) value is zero. The argument does not assert that the corresponding \(K(2)\)-local TMF class has no torsion.

## Statement

Work at the prime \(2\). Let \(E\) be the elliptic Morava \(E\)-theory of a universal deformation of a supersingular elliptic curve, with its sigma orientation. Put \(m=2^r\), \(r\geq1\), and \(K=K(C_m,2)\). Write \(\delta_j:K(C_m,j)\to K(\mathbb Z,j+1)\) for the integral Bockstein. The central real String map \(w_{\mathbb R}:K(\mathbb Z,3)\to GL_1(E)\) defines

\[
u=w_{\mathbb R}\circ\delta_2\in E^0(K)^\times,
\qquad
\boxed{\int_Ku=0,\quad \int_K1=1.}
\tag{1}
\]

Let \(G\) be a finite \(2\)-group and \(\rho:BG\to B\operatorname{Spin}\) a rank-\(d\) representation, with \(\lambda(\rho)=p_1(\rho)/2\). Choose a map \(b:BG\to K(C_m,3)\) and a homotopy \(\delta_3b\simeq\lambda(\rho)\). Such data exist whenever \(m\lambda(\rho)=0\), by the Bockstein exact sequence. Set

\[
\pi:X=\operatorname{hofib}(b)\longrightarrow BG.
\tag{2}
\]

The chosen data and the tautological nullhomotopy on \(X\) give a String lift \(\ell\) of \(\pi^*\rho\). Then

\[
\boxed{\int_Xe_\sigma(\pi^*\rho,\ell)=0
\quad\text{in }E^d(*)=\pi_{-d}E.}
\tag{3}
\]

In particular, for \(d=48n\), this construction cannot produce the required nonzero normalized character of a holomorphic VOA. If \(\lambda(\rho)\ne0\), the same vanishing holds for **every** String lift of \(\pi^*\rho\), not only the tautological one. If \(\lambda(\rho)=0\), (3) still holds for the tautological lift when an auxiliary fiber with \(m>1\) is introduced, but need not hold for a lift pulled back from the base. Taking \(m=1\) introduces no fiber and presupposes an existing String lift.

## Central unit and its character

The complex sigma orientation gives a multiplicative central map \(w_{\mathbb C}:K(\mathbb Z,3)\to GL_1(E)\). Precisely, [Chatham–Hahn–Yuan, Construction 7.2, printed p. 201](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/CHY2.pdf#page=37), constructs the spectrum map \(\Sigma^3H\mathbb Z\to\mathrm{gl}_1(E)\), equivalently the \(E_\infty\)-ring map \(\Sigma^\infty_+K(\mathbb Z,3)\to E\). Their Lemma 7.22, printed pp. 209–210, identifies it with the central fiber map of the sigma orientation.

Use the real String orientation refining this complex orientation, supplied by [Ando–Hopkins–Rezk, Theorem 12.3, PDF p. 38](https://rezk.web.illinois.edu/koandtmf.pdf#page=38). For an \(SU\) bundle \(V\), \(p_1(V_{\mathbb R})=-2c_2(V)\), so realification induces degree \(-1\) between the \(K(\mathbb Z,3)\) lifting fibers. Thus \(w_{\mathbb R}(t)=w_{\mathbb C}(-t)\). There is no extra factor two. Since the Bockstein is an infinite-loop map, addition \(\mu:K\times K\to K\) satisfies

\[
\mu^*u=\operatorname{pr}_1^*u\,\operatorname{pr}_2^*u,
\qquad u|_*=1.
\tag{4}
\]

To detect this unit, put \(\Gamma=C_m\times C_m\), and let \(x_1,x_2\in H^1(B\Gamma;C_m)\) be the coordinate classes. Let \(c:B\Gamma\to K\) represent \(x_1\smile x_2\). Its Bockstein generates \(H^3(B\Gamma;\mathbb Z)\cong C_m\): the corresponding \(C_m\)-valued group cocycle is \(((a,b),(a',b'))\mapsto ab'\), whose antisymmetrization takes value \(1\) on the ordered standard generators.

[Ando–French, §8.1, Lemma 8.6](https://arxiv.org/html/math/0308068v1#S8.SS1), identifies the complex sigma character of this Bockstein with the elliptic Weil pairing. Evaluate at the universal full level-\(m\) structure over \(D_r\). After inverting \(2\), the two level points form a basis of the elliptic \(m\)-torsion, so their Weil pairing \(\zeta_m\) has exact order \(m\). In the real convention just fixed,

\[
\Xi(c^*u)=\zeta_m^{-1}\neq1.
\tag{5}
\]

A simultaneous reversal of the conventional generator replaces \(\zeta_m\) by its inverse and changes none of the conclusions. The multiplier appears once when a String lift changes; it is not raised to the rank \(d\). This follows from multiplicativity of the Thom orientation, as explicitly used in [Ando–French, Theorem 9.1 and its proof](https://arxiv.org/html/math/0308068v1#S9).

[Ando–French, Proposition 5.3](https://arxiv.org/html/math/0308068v1#S5), states that \(D_r\) is a finite faithfully flat \(E_0\)-algebra and, for universal Morava \(E\), a domain. Hence \(E_0\hookrightarrow D_r\), and the nonzero element \(\zeta_m^{-1}-1\) can be cancelled. Equivalently one may work in \(D_r[1/2]\), where that element is a unit. Periodicity gives the same detection for every coefficient degree.

## Fiber integral

Higher semiadditivity supplies integration over \(\pi\)-finite spaces, with base change, invariance under equivalence, and the projection formula. These are the parameterized integration formalism in [Ben-Moshe, §3.2, Definition 3.7](https://arxiv.org/html/2411.00968v1#S3.SS2); Theorem 5.7 makes the transchromatic character map compatible with these integrations for arbitrary \(\pi\)-finite spaces.

Put \(I=\int_Ku\). The shear \(T:K\times K\to K\times K\), \(T(k,h)=(k,k+h)\), is an equivalence over the first factor. Integration along \(\operatorname{pr}_1\), using (4), therefore gives

\[
I
=\int_{\operatorname{pr}_1}\mu^*u
=u\int_{\operatorname{pr}_1}\operatorname{pr}_2^*u
=uI
\quad\text{in }E^0(K).
\tag{6}
\]

Pull back along \(c\) and apply (5). Then \(I(\zeta_m^{-1}-1)=0\) in \(D_r\), so \(I=0\) in \(E_0\).

For comparison, [Ben-Moshe, Theorem 5.8](https://arxiv.org/html/2411.00968v1#S5), gives the height-two cardinality by the rational homotopy cardinality of \(\operatorname{Map}(B\mathbb Z_2^2,K)\), interpreted continuously. This mapping space has \(m\) components, with homotopy groups \(\pi_1=C_m^2\) and \(\pi_2=C_m\) on each component. Thus each component has weight \(1/m\), and the total cardinality is \(1\). Theorem 5.7 also expresses (6), after full-level rationalization, as the character orthogonality calculation

\[
\int_K1=\frac1m\sum_{a\in C_m}1=1,
\qquad
\int_Ku=\frac1m\sum_{a\in C_m}\zeta_m^{-a}=0.
\tag{7}
\]

The unit cardinality consequently does not imply that this sigma-weighted fiber contributes a unit.

## Global pushforward

The space \(X\) is a connected \(\pi\)-finite \(2\)-type, with \(\pi_1X=G\) and \(\pi_2X=C_m\). Its presentation as a homotopy fiber makes \(\pi\) a principal \(K\)-bundle. In a path-space model, a point of \(X\) is a point \(g\in BG\) together with a path from \(b(g)\) to the base point of \(K(C_m,3)\). The action \(a:K\times X\to X\) appends a loop to this path.

The underlying Spin bundle is unchanged by this action. Composing the appended loop with \(\delta_3\) changes the tautological String nullhomotopy by \(\delta_2(k)\). With compatible path conventions, multiplicativity of the Thom orientation and naturality of its zero-section pullback give

\[
a^*e_\sigma(\pi^*\rho,\ell)
=\operatorname{pr}_K^*u\,
  \operatorname{pr}_X^*e_\sigma(\pi^*\rho,\ell).
\tag{8}
\]

Choosing the opposite path convention replaces \(u\) by \(u^{-1}\), with the same conclusion.

Write \(J=\int_Xe_\sigma(\pi^*\rho,\ell)\). The shear \(T_X:K\times X\to K\times X\), \(T_X(k,x)=(k,k\cdot x)\), is an equivalence over \(K\). Integrate (8) along \(K\times X\to K\). Invariance under \(T_X\), base change, and the projection formula give \(J=uJ\) in \(E^d(K)\). Applying (5) again yields \(J(\zeta_m^{-1}-1)=0\). The coefficient ring \(E_*\) is even periodic and torsion-free, so the same faithful coefficient detection proves (3).

This is a direct identity for the global coefficient \(J\). It does not pull a class back along \(X\to BG\) and then assume that pullback is injective. Nor does it assert integral vanishing of the relative class \(\pi_!e_\sigma\in E^d(BG)\); that stronger claim is unnecessary here.

## Arbitrary String lift

Suppose \(\lambda(\rho)\ne0\). Any other String lift differs from \(\ell\) by \(\eta\in H^3(X;\mathbb Z)\). Write \(k\in C_m\) for its restriction to the fiber, using \(\delta_2\) as generator of \(H^3(K;\mathbb Z)=C_m\). The low-degree Serre sequence gives

\[
\operatorname{im}\bigl(H^3(X;\mathbb Z)\longrightarrow C_m\bigr)
=\{k\in C_m:k\lambda(\rho)=0\}.
\tag{9}
\]

Indeed, the transgression of the fiber generator is \(\pm\delta_3b=\pm\lambda(\rho)\). The earlier differentials vanish because \(H^1(K;\mathbb Z)=H^2(K;\mathbb Z)=0\), and no later differential can leave this bidegree. The sign does not affect its kernel.

Since \(\pi_1X\) is finite, \(H^1(X;\mathbb Z)=0\). Integral Künneth in degree three consequently has no mixed tensor or Tor terms, and restriction to the two factors gives

\[
H^3(K\times X;\mathbb Z)
\cong H^3(K;\mathbb Z)\oplus H^3(X;\mathbb Z),
\qquad
a^*\eta=\operatorname{pr}_X^*\eta+k\operatorname{pr}_K^*\delta_2.
\tag{10}
\]

Here the action restricted to \(K\times\{x\}\) is the inclusion of the fiber, and its restriction to \(\{0\}\times X\) is the identity. Thus replacing \(\ell\) by \(\ell+\eta\) changes the multiplier in (8) to \(u^{1+k}\). If \(\lambda(\rho)\) has order \(2^s>1\), (9) forces \(2^s\mid k\), so \(1+k\) is odd. The same shear and full-level evaluation now give

\[
J_{\ell+\eta}(\zeta_m^{-(1+k)}-1)=0,
\qquad J_{\ell+\eta}=0.
\tag{11}
\]

In particular, no global change of String trivialization rescues the proposed integral when the original obstruction class is nonzero. When \(\lambda(\rho)=0\), a base String lift exists; pulling it back permits cancellation of the fiber multiplier and falls outside this strengthened vanishing assertion.

## TMF consequence

Put \(R=L_{K(2)}\mathrm{TMF}\) at \(2\). Applying the same String orientation and higher-semiadditive pushforward in \(R\) may produce a class in \(\pi_{-d}R\). Extension of scalars to \(E\) preserves this integration: it is a left adjoint between the relevant higher-semiadditive module categories, hence preserves their norm identifications; see [Ben-Moshe, Proposition 2.21 and Proposition 3.9](https://arxiv.org/html/2411.00968v1#S2.SS3).

The image of that class in \(\pi_{-d}E\) is \(J=0\). Therefore its modular-form edge character is zero. For \(d=48n\), it cannot equal \(\Delta^{-2n}Z_W\) for an actual holomorphic VOA \(W\), whose vacuum coefficient makes \(Z_W\) nonzero. Possible torsion in \(\pi_{-d}R\) is not ruled out and cannot supply that missing character.

The obstruction is the nontrivial sigma unit on the new \(B^2C_m\) fiber. It is independent of the earlier ordinary quotient-descent obstruction and of any proposed comparison with charged VOA intertwiners.

## Review

Root read the complete saved proof and checked all eight numbered displays. The independent review verified the group-like central map, degree-minus-one realification, primitive Weil character and faithful coefficient detection, both shear arguments, the continuous mapping-space cardinality, and compatibility of scalar extension with integration. The primary passages in Chatham–Hahn–Yuan, Ando–Hopkins–Rezk, Ando–French, and Ben-Moshe were inspected directly. No correction was required. The relative pushforward and possible TMF torsion remain outside the vanishing claim.

Root subsequently supplied the arbitrary-lift strengthening (9)–(11). The original author independently checked the Serre transgression, the complete low-degree Künneth decomposition, the action formula, and the primitive exponent, and passed the strengthening without correction. The case \(\lambda=0\) is explicitly excluded from the strengthened claim.
