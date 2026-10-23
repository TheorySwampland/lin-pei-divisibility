# Global Ward translation relation

Research date: 2026-10-23. The full global Ward problem can be transported to the actual divided-translation direct limit without discarding unbounded conformal tails. Its solvability has an exact finite-certificate criterion: a finite current/input chain obstructs a completed lift precisely when its nonvacuum endpoint becomes zero at a finite stage of the direct limit but its prescribed vacuum pairing remains nonzero. For the first stress current, an integral elliptic identity and a third divided translation reduce the selected boundary to two explicit global currents. Their sewing-degree-two equations retain a genuine inhomogeneous pairing with the degree-two correction. No three-primary certificate or full Ward solution is constructed here.

The [entry](../ENTRY.md) was reread in full from clean `5238d08`. The inputs are the [completed translation invariant](completed-translation-invariant.md), the [original-row extension](original-row-invariant.md), the [simultaneous Virasoro system](virasoro-torsion-correction.md), and the [actual stress boundary](torsion-stress-restriction.md). This is an author derivation, not an independent review. Work above three with \(3\nmid n\), \(V_2=F\omega\), \(\nu=n/12\), and \(\kappa=12n\).

## The full relation map

Retain the actual linking-dual sequence

\[
0\longrightarrow V_\nu=A/I
\longrightarrow\mathcal Q=U/C
\longrightarrow W_\nu=U/(A+C)\longrightarrow0,
\qquad C=L\cap\nu^{-1}U,
\tag{1}
\]

with \(W_{\nu,b}^{\vee}=H_{I,b}\). For a positive graded state carrier \(M\) stable under the supplied divided translations, let \(D(M)\) be its quotient by all relations

\[
T^{(j)}v-(-1)^j\binom{b+j-1}{j}v,
\qquad v\in M_b,\quad b>0,\quad j\ge1.
\tag{2}
\]

The preceding note gives the actual presentation

\[
D(M)=\varinjlim_r M_{P_r},\qquad P_r=3^r,
\tag{3}
\]

with transition

\[
M_{P_r}\longrightarrow M_{P_s},\qquad
c(P_s,P_r)^{-1}T^{(P_s-P_r)},
\quad
c(m,b)=(-1)^{m-b}\binom{m-1}{b-1}.
\tag{4}
\]

Every denominator in (4) is a unit. A finite positive state \(v=\sum_{b\le B}v_b\) is represented in grade \(P=3^r\ge B\) by

\[
\Xi_P(v)=\sum_{b\le B}c(P,b)^{-1}T^{(P-b)}v_b.
\tag{5}
\]

This construction is exact on the positive part of (1), because filtered direct limits of the compatible grade-wise exact sequences are exact. The vacuum grade is separate and is fixed by translation. Thus no new unidentified kernel is introduced when (1) is passed through (2).

Fix a sewing cutoff \(S_N^Q=S[Q]/Q^{N+1}\), and let \(\mathcal C_{I,N}\) be the free module of finite actual global current/input chains

\[
[J;x],\qquad J\in\mathfrak g_I(Q),\quad
x\in W_\nu\otimes_S S_N^Q.
\tag{6}
\]

Choose any lift of \(x\) to \(\mathcal Q\). Every \(I\)-labelled current annihilates \(V_\nu\), so its boundary \(\rho(J)x\in\mathcal Q\otimes S_N^Q\) is independent of that lift. Define

\[
\begin{aligned}
d_{\mathrm{tr}}[J;x]
&=[\rho(J)x]\in D(W_\nu)\otimes_S S_N^Q,\\
\gamma_N[J;x]
&=[Q^N]B(\rho(J)x,v_\nu)\bmod S\in F/S.
\end{aligned}
\tag{7}
\]

The first line projects the full state boundary to \(W_\nu\), then imposes (2); the vacuum component consequently has zero image there. The second line retains its actual prescribed vacuum linking value. Both maps extend linearly to every finite chain.

The correct transported object is this relation map. An individual current generally does not define an operator on \(D(W_\nu)\): translation normalizes the family of global currents, but a fixed current need not preserve the relation submodule (2). Nothing below assumes such an action.

## An exact finite certificate

There is an equivalence for the full correction module and its complete conformal support:

\[
\boxed{
\begin{gathered}
\text{An ordinary global Ward lift exists modulo }Q^{N+1}\\
\Longleftrightarrow\quad
\gamma_N|_{\ker d_{\mathrm{tr}}}=0.
\end{gathered}
}
\tag{8}
\]

For necessity, normalize a Ward lift under all formal translations by the established compactness theorem. Its correction \(h\in\widehat H_I[Q]/Q^{N+1}\) defines a functional \(\ell_h\) on \(D(W_\nu)\otimes S_N^Q\), using the linking pairing followed by extraction of \(Q^N\). The Ward equations give

\[
\ell_h\circ d_{\mathrm{tr}}=\gamma_N.
\tag{9}
\]

Conversely, the right side of (8) makes

\[
d_{\mathrm{tr}}c\longmapsto\gamma_N(c)
\tag{10}
\]

a well-defined functional on \(\operatorname{im}d_{\mathrm{tr}}\). Since \(F/S\) is injective over the DVR, it extends to the entire target of (7). The exact linking duality and (3) identify that extension with a completed, fully translation-invariant \(H_I\)-valued correction. Equation (9) then supplies all actual Ward equations. Multiplying a chain by every permitted power of \(Q\) recovers every coefficient equation from the extraction at \(Q^N\).

In particular, failure of completed solvability has a genuinely finite witness. It is a finite chain \(c\), together with one sufficiently large \(P=3^r\), such that

\[
\boxed{
\Xi_P\!\left(\overline{\rho(c)}\right)=0
\text{ in }W_{\nu,P}\otimes S_N^Q,
\qquad
\gamma_N(c)\ne0.
}
\tag{11}
\]

Here the bar is the actual projection of the entire endpoint to \(W_\nu\); its finite conformal support permits (5). Equality in a filtered direct limit is equality after some finite transition, proving the assertion. This certificate retains all \(H_I\) tails through its exact dual meaning. It is not a test obtained by setting high correction grades to zero.

Criterion (8) is an equivalence for existence, not a claim that the kernel has been computed. It gives a precise target for an obstruction: the nonvacuum endpoint must be killed in the actual divided-translation quotient while its vacuum linking survives.

## The actual first stress current

Put \(z=1+u\), \(\delta=z\partial_z\), and use the primal current convention

\[
R_f=\operatorname{Res}_{u=0}zf(z,Q)Y(\omega,u)\,du,
\qquad H=T+L_0.
\tag{12}
\]

Thus \(R_1=H\). These are the transposes of the adjoint operators used in the simultaneous-system note. Define

\[
\begin{aligned}
x&=\frac{z}{(1-z)^2}
+\sum_{r\ge1}\frac{rQ^r}{1-Q^r}(z^r+z^{-r}-2),\\
y&=(\delta x-x)/2,\qquad
S_j=\sum_{r\ge1}\frac{r^jQ^r}{1-Q^r}.
\end{aligned}
\tag{13}
\]

Let \(\mathcal P_2\) be the accepted periodized scalar kernel for \(J_2(\omega)\), whose nodal value is \(z^3/(z-1)^5\). There is an exact identity

\[
\boxed{\mathcal P_2=-xy-\frac{5S_3+S_1}{6}.}
\tag{14}
\]

The scalar series is integral, since \(6\mid5r^3+r\) for every integer \(r\). To verify (14), write

\[
x_0=u^{-2}+u^{-1},\qquad
y_0=-u^{-3}-2u^{-2}-u^{-1}.
\]

The corrections are \(x-x_0=S_3u^2-S_3u^3+O(u^4)\) and \(y-y_0=S_3u-S_3u^2+O(u^3)\). Their cross terms introduce no negative principal part in \(xy\). Thus \(\mathcal P_2+xy\) is regular on the proper Tate curve and is constant. The constant terms in \(u\) are respectively \((S_3-S_1)/6\) and \(-S_3\), giving (14). The added holomorphic-current coefficient begins \(-Q-8Q^2\).

The actual commutator is

\[
[H,R_f]=-R_{\delta f}.
\tag{15}
\]

Its central term is zero because the coefficient of \(H\) is linear in \(u\). Hence in the quotient by output translation relations,

\[
[R_{\delta f}v]=[R_fHv].
\tag{16}
\]

Since \(xy=(\delta(x^2)-2x^2)/4\), equations (14)–(16) give

\[
[R_{\mathcal P_2}v]=\tfrac14[R_{x^2}(2-H)v].
\tag{17}
\]

This is a relation among actual current/input boundaries. It illustrates why the input transform cannot be omitted when a current is transported.

## The third divided translation retains a pole-four term

On homogeneous finite inputs the supplied dual translation is

\[
V_{1+t}=\left(\sum_{j\ge0}t^jT^{(j)}\right)(1+t)^{L_0},
\qquad
V_kv=\sum_{j=0}^k\binom{\mathrm{wt}(v)}{k-j}T^{(j)}v.
\tag{18}
\]

Coordinate covariance and output translation relations give

\[
\boxed{[R_{\binom\delta k f}v]=[R_fV_kv].}
\tag{19}
\]

The coefficient \(\binom\delta k f\) is extracted from \(f((1+t)z,Q)\); it is an integral global coefficient. This identity uses all supplied divided operations and makes no division by \(k!\) in the coefficient module.

The integral Weierstrass identities imply

\[
\begin{aligned}
\delta x&=x+2y,&\delta y&=3x^2-y+a_4,&a_4&=-5S_3,\\
\delta^2x&=6x^2+x+2a_4,&&&\\
\binom\delta3x&=4xy-x^2+y-a_4.&&&
\end{aligned}
\tag{20}
\]

For the last equality, \(\delta^3x=12x^2+24xy+x+2y\), which gives the displayed integral result after forming \((\delta^3-3\delta^2+2\delta)x/6\). Combining (14), (19), and (20) yields

\[
\boxed{
[R_{\mathcal P_2}v]
=-\tfrac14[R_{x^2}v]
+[R_x((H-1)v/8-V_3v/4)].
}
\tag{21}
\]

All discarded terms are scalar multiples of the actual translation boundary \(Hv\). The ordinary second derivative gives only

\[
6[R_{x^2}v]=[R_x(H^2-1)v].
\tag{22}
\]

Dividing this equation by three is not permitted. The valid full-distribution reduction (21) leaves the pole-four current with a unit coefficient.

## The exact mixed sewing equation

Use the actual dual input \(a=\omega/\kappa\in U_2\), and put

\[
\begin{aligned}
b&=\tfrac18a-\tfrac18Ta-\tfrac12T^{(2)}a-\tfrac14T^{(3)}a,\\
B&=(L_{-5}+3L_{-4}+3L_{-3}+L_{-2})a,\\
C&=R_{x,0}b=(L_{-3}+2L_{-2}+T)b.
\end{aligned}
\tag{23}
\]

These are actual \(U\)-states; only powers of two were inverted. Equation (21) becomes

\[
[R_{\mathcal P_2}a]=-[R_{x^2}a]/4+[R_xb].
\tag{24}
\]

The required finite coordinate expansions are

\[
\begin{aligned}
x={}&x_0+Q\frac{u^2}{z}
+Q^2u^2\left(\frac1z+\frac{2(z+1)^2}{z^2}\right)+O(Q^3),\\
x^2={}&x_0^2+2Q+Q^2(16+z^2+z^{-2})+O(Q^3).
\end{aligned}
\tag{25}
\]

On the specified input they give

\[
R_{x^2}a=B+2QHa+18Q^2Ha+O(Q^3),
\quad
[R_{x^2}a]=[B]+O(Q^3).
\tag{26}
\]

For the second current,

\[
R_xb=C+QL_1b+Q^2(9L_1+2L_3-2L_4+2L_5)b+O(Q^3).
\tag{27}
\]

The exact mode computations are

\[
\begin{aligned}
L_1b&=-a/2-5Ta/2-3T^2a/4,\\
L_3b&=-\mathbf1/2-2a,\qquad
L_4b=L_5b=-5\mathbf1.
\end{aligned}
\tag{28}
\]

Relations (2) give \([Ta]=-2[a]\) and \([T^2a]=6[a]\). Thus the entire sewing-degree-one term disappears, and

\[
\boxed{[R_xb]=[C]-Q^2[\mathbf1+4a]+O(Q^3).}
\tag{29}
\]

With the accepted selected endpoint \(R_{\mathcal P_2}a=S_2-Q^2G_2\), equations (24), (26), and (29) prove

\[
[S_2]=-[B]/4+[C],\qquad [G_2]=[\mathbf1+4a].
\tag{30}
\]

Now suppose a full global Ward lift has been normalized as

\[
s=\nu\mathbf1-\sum_{q=0}^{2}Q^qh_q\pmod{Q^3},
\qquad h_q\in(\widehat H_I)^{\widehat{\mathbb G}_m}.
\tag{31}
\]

The two genuine current equations above imply

\[
\boxed{
\langle B,h_2\rangle=0,\qquad
\langle C,h_2\rangle-4\langle a,h_0\rangle=-\nu\pmod S.
}
\tag{32}
\]

This is exactly the selected first-stress equation under (30). Its coefficient involving \(h_1\) vanishes by full translation invariance; \(h_1\) has not been assumed nodally Ward invariant. The term \(\langle C,h_2\rangle\) is retained because \(h_2\) satisfies an inhomogeneous nodal equation. Only \(h_0\) is required to satisfy the homogeneous nodal system. Applying that homogeneous conclusion to \(h_2\) would incorrectly remove the remaining term.

Every input and output in this finite subsystem has weight at most eight. For any \(P=3^r\ge8\), its exact condition on the full inverse-limit towers is

\[
\langle\Xi_P(\bar B),h_{2,P}\rangle=0,
\qquad
\langle\Xi_P(\bar C),h_{2,P}\rangle
-4\langle\Xi_P(\bar a),h_{0,P}\rangle=-\nu.
\tag{33}
\]

No conformal tail has been removed in this formula. The preceding batch proved that \(\bar a\) survives the direct limit with exact annihilator \(3S\). A further current relation or construction is needed to control its cancellation against the \(\bar C\)-term.

## A derivative stress certificate retains the same class

A separate actual current tests whether a divided derivative can remove the nonvacuum endpoint. Put

\[
p=T^2\omega=2L_{-4}\mathbf1\in I_4,
\qquad B(p,p)=40\kappa.
\tag{33a}
\]

Because \(p\in I\), both \(p/3\) and its opposite-coordinate transform belong to \(U\). The field identity is

\[
p_j=j(j-1)L_{j-3}.
\tag{33b}
\]

Modulo three, its surviving operators have \(j\equiv2\pmod3\), hence Virasoro indices congruent to two. Those operators commute in the ordinary characteristic-three reduction. This makes the state a natural candidate for a boundary whose nonvacuum part is integral.

The raw input \(p/3\) does not give the desired vacuum value. The state is not quasiprimary, and

\[
p_7p=840\kappa\mathbf1,
\tag{33c}
\]

which differs from its norm. Thus its first selected vacuum contribution, after division by three and multiplication by \(\nu\), is integral.

To recover the actual norm, use the prescribed opposite input

\[
x=\frac{\iota_4p}{3}
=\frac{p+10T\omega+20\omega}{3}\in U.
\tag{33d}
\]

The first sewing coefficient of the accepted current \(J_4(p)\) is \(z^{-1}p\,du\). Therefore its exact sewing-degree-four output on this input is

\[
\begin{aligned}
[Q^4]\rho(J_4(p))x
&=\frac13\sum_{j=0}^{7}(-1)^jp_j\iota_4p\\
&=-\frac{40\kappa}{3}\mathbf1
+4L_{-5}\mathbf1-\frac83L_{-4}\mathbf1
-\frac{20}{3}L_{-3}\mathbf1.
\end{aligned}
\tag{33e}
\]

Formula (33b), together with the Virasoro commutator, gives this finite expression directly. In the actual positive quotient \(W_\nu\) and then in its translation direct limit, the nonvacuum part is

\[
\boxed{
\left[4L_{-5}\mathbf1-\frac83L_{-4}\mathbf1
-\frac{20}{3}L_{-3}\mathbf1\right]
=40[\omega/3].
}
\tag{33f}
\]

Indeed, \(4L_{-5}\mathbf1\in A\), while \([T^{(2)}(\omega/3)]=3[\omega/3]=0\) and \([T(\omega/3)]=-2[\omega/3]\). The class \(\omega/3\) is a unit multiple of \(\omega/\kappa\), whose direct-limit annihilator is exactly \(3S\). Thus (33f) is nonzero, while the vacuum linking value is the nonintegral class \(-40n^2/3\bmod S\).

This current therefore does not satisfy (11): its nonintegral vacuum value is accompanied by the same surviving conformal-line ambiguity. The calculation does not exclude a further combination of actual global currents that cancels this class; it identifies the term such a combination must remove.

## The critical endpoint and remaining target

For the critical selected chain \(z_n\), the accepted actual endpoint is

\[
\widetilde S_n-Q^n(d_n\mathbf1+\widetilde G_n^+).
\tag{34}
\]

Its transported relation and vacuum value are therefore

\[
d_{\mathrm{tr}}z_n
=[\overline{\widetilde S_n}]
-Q^n[\overline{\widetilde G_n^+}],
\qquad \gamma_n(z_n)=-\nu d_n.
\tag{35}
\]

If this exact endpoint became zero in the actual direct limit, (8) would turn its nonzero vacuum value into an obstruction to a completed Ward lift. If a Ward lift exists, its full nonvacuum pairing instead equals that value. Neither endpoint vanishing nor pairing cancellation follows merely from a choice of translation-invariant tails.

The new finite-certificate criterion includes every global current, the original \(H_I\), and the complete conformal support. The first-stress calculation identifies an actual mixed equation within it and a residual pole-four term that cannot be divided away. Constructing a compatible full Ward functional, or finding a chain satisfying (11) with nonzero three-primary value, remains open. Successor horizontality has not been imposed.

The subsequent [ternary stress tail repair](ternary-stress-tail-repair.md) constructs an actual translation-invariant correction \(h(Q)=Q^2k\), with \(h_0=h_1=0\), for the specified first selected stress line modulo \(Q^3\). It also proves persistence of \(S_2,S_3\) and the divided-square \(w_2\) smoothing endpoint in the full translation quotient. These results do not solve the full Ward system. The [nodal normalizer](ternary-nodal-normalizer.md) retains the exact divided relation \(X^3-X=3Z\) without adding a Ward eigencondition.
