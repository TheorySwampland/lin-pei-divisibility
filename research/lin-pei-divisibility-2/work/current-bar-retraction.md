# Current bar retraction and its cyclic layer

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The actual current-coefficient bar has an integral chain retraction onto the augmented bar of the actual current action, with an explicit Hopf section. Consequently its additional coefficient positions do not supply a filling of the prescribed colored endpoint. Separately, the one-coefficient square-zero sector has an integral homotopy for multiplication by the cyclic parameter: its periodic localization is contractible, while its negative cyclic homology is annihilated by that parameter. These results retain the old source and torsion coefficients. They do not prove the selected arithmetic phase zero.

## The actual associative object

Use the actual current action of [the coefficient construction](current-coefficient-cyclic-bar.md):

\[
\mathsf A=U_R(\mathfrak g),\qquad
\mathsf N=\mathsf M\otimes_R\mathsf A,\qquad
\mathsf E=\mathsf A\ltimes\mathsf N.
\tag{1}
\]

Write \(\Delta,\varepsilon,S\) for the coproduct, counit and antipode. The coefficient actions are

\[
a\cdot(m\otimes u)=\sum a_{(1)}m\otimes a_{(2)}u,
\qquad
(m\otimes u)\cdot a=m\otimes ua.
\tag{2}
\]

Let \(C^{(1)}_\bullet(\mathsf E)\) be the normalized Hochschild summand containing exactly one entry in the auxiliary square-zero ideal \(\mathsf N\). This count differs from the physical dual-color count; all constructions can also be restricted to exactly one physical dual color.

Give \(\mathsf M\) the bimodule structure

\[
a\cdot m=am,\qquad m\cdot a=\varepsilon(a)m,
\tag{3}
\]

denoted by \(\mathsf M_\varepsilon\). Its normalized coefficient Hochschild complex is the augmented module bar

\[
\mathcal B_q(\mathsf A,\mathsf M)
=\mathsf M\otimes_R\overline{\mathsf A}^{\otimes q},
\tag{4}
\]

with differential

\[
\begin{aligned}
\beta(m[a_1|\cdots|a_q])
={}&\varepsilon(a_1)m[a_2|\cdots|a_q]\\
&+\sum_{i=1}^{q-1}(-1)^i
m[a_1|\cdots|a_i a_{i+1}|\cdots|a_q]\\
&+(-1)^q a_qm[a_1|\cdots|a_{q-1}].
\end{aligned}
\tag{5}
\]

The following are identities of these displayed complexes. They require neither a PBW basis, flat coefficients, nor identification with the native punctured-normalization bimodule. They also work over the separated-mark coefficient ring at a fixed sewing truncation. No unverified derived-functor description replaces (4).

## Bringing the unique coefficient to the root

There is a chain retraction

\[
r:C^{(1)}_\bullet(\mathsf E)
\longrightarrow C_\bullet(\mathsf A,\mathsf N).
\tag{6}
\]

If the unique coefficient \(n\) occupies position \(j\) in degree \(q\), set

\[
\boxed{
r_q(a_0[a_1|\cdots|a_{j-1}|n|a_{j+1}|\cdots|a_q])
=(-1)^{qj}
n[a_{j+1}|\cdots|a_q|a_0|\cdots|a_{j-1}].
}
\tag{7}
\]

For \(j=0\), this is the identity. A scalar unit in a bar position on the right makes the term zero. Every original degenerate entry remains a bar entry after bringing the unique coefficient to the root, so the formula descends to normalization.

To verify \(rb=br\), view the boundary faces as consecutive edges of the cyclic word. A face away from \(n\) multiplies consecutive algebra entries; a face adjacent to \(n\) is its actual left or right bimodule action. Rotation turns these into the internal and endpoint faces of the coefficient boundary. The sign in (7) is exactly the signed cyclic-rotation sign. When the original root is a scalar unit, the rotated chain is degenerate and its two nondegenerate endpoint faces cancel. For example,

\[
r_1(a[n])=-n[a],\qquad r_2(a[n|b])=n[b|a],
\]
\[
r_1b(a[n|b])
=(an)[b]+(nb)[a]-n[ba]=br_2(a[n|b]).
\tag{8}
\]

Thus coefficient-position inclusion is split as a Hochschild chain map. A boundary using all coefficient positions cannot kill a coefficient-bar class unless it was already a coefficient-bar boundary. The target here has not been assigned its own Connes operator. In fact \(rB=0\): every normalized Connes term has root \(1\), which becomes a degenerate bar entry after (7).

## The counit retraction and Hopf section

The map

\[
\pi:\mathsf N\longrightarrow\mathsf M_\varepsilon,\qquad
\pi(m\otimes u)=\varepsilon(u)m
\tag{9}
\]

is a bimodule map: the counit identity gives
\(\pi(a\cdot(m\otimes u))=am\,\varepsilon(u)\), and the right action gives
\(\pi((m\otimes u)a)=\varepsilon(a)\varepsilon(u)m\).
It therefore induces a coefficient-bar map.

An explicit section in the opposite direction is

\[
\boxed{
\begin{aligned}
J_q(m[a_1|\cdots|a_q])
={}&\sum
\bigl(m\otimes S(a_{1(1)}\cdots a_{q(1)})\bigr)
[a_{1(2)}|\cdots|a_{q(2)}],\\
J_0(m)={}&m\otimes1.
\end{aligned}}
\tag{10}
\]

The target is \(C_q(\mathsf A,\mathsf N)\), included in \(C_q^{(1)}(\mathsf E)\). A unit bar entry gives a normalized zero, so (10) is well defined.

For the differential, the first endpoint face uses
\(\sum S(a_{1(1)})a_{1(2)}=\varepsilon(a_1)1\)
at the end of the reversed antipode product. Internal faces agree because \(\Delta\) is multiplicative. The final endpoint face uses cocommutativity and

\[
\sum a_{(2)}\otimes a_{(3)}S(a_{(1)})=a\otimes1.
\tag{11}
\]

It leaves the action \(a_qm\) and removes \(a_q\) from the reversed product. These are precisely (5), with its signs. The counit applied to each coproduct gives the second identity below:

\[
\boxed{bJ=J\beta,\qquad \pi rJ=\operatorname{id}.}
\tag{12}
\]

We have therefore constructed the integral chain retract

\[
\boxed{
\mathcal B_\bullet(\mathsf A,\mathsf M)
\underset{\pi r}{\overset{J}{\rightleftarrows}}
C^{(1)}_\bullet(\mathsf E).
}
\tag{13}
\]

For primitive currents, normalized terms with a unit bar vanish, and hence

\[
J_q(m[x_1|\cdots|x_q])
=(m\otimes1)[x_1|\cdots|x_q],
\qquad x_i\in\mathfrak g.
\tag{14}
\]

Thus \(J\) agrees with ordinary coefficient inclusion on current words and with the existing current antisymmetrization after its specified signs.

## Exact reduction of the prescribed filling

Write the actual colored primitive identity as

\[
d_{\mathrm{coll}}P=\sigma+i\Omega,\qquad
\sigma=[c;m_v],\qquad
\Omega=-[e;m_{(T+k)v}],
\tag{15}
\]

where \(c=D_{d\mathbf1}\), \(e=E_d\) is the old current mapped into the new presentation, and the coefficient maps are the actual ones. The desired bar equation is

\[
bp=z_\sigma+f\Phi_1(\Omega).
\tag{16}
\]

Its module-bar image is the explicit cycle

\[
\boxed{
\xi_v=-m_v[c]+m_{(T+k)v}[e]
\in\mathcal B_1(\mathsf A,\mathsf M).
}
\tag{17}
\]

The currents annihilate the indicated coefficients, and the right side of (16) is exactly \(J_1\xi_v\). Consequently

\[
\boxed{
\begin{aligned}
&\exists p\in C_2^{(1)}(\mathsf E):
bp=z_\sigma+f\Phi_1(\Omega)\\
&\hspace{12mm}\Longleftrightarrow
\exists q\in\mathcal B_2(\mathsf A,\mathsf M):
\beta q=\xi_v.
\end{aligned}}
\tag{18}
\]

Both implications construct the required chain: take \(q=\pi r(p)\) or \(p=J_2(q)\). Thus moving the auxiliary coefficient through all cyclic positions adds no filling of this prescribed endpoint. The missing state-product collision relation must already be reflected in the actual module-bar class \([\xi_v]\), or supplied by a different native comparison object.

The retraction and section are natural under the old-current inclusion, which preserves the Hopf and actual coefficient maps. They therefore extend to the relative mapping cones. Equation (18) retains the prescribed old component. If that component may vary by an old cycle, the exact condition is instead vanishing of \((-m_v[c],0)\) in the relative module-bar cone. Neither statement replaces a relative obstruction by the absolute scalar class.

If a particular presentation has the extra projectivity hypotheses making its Chevalley complex a resolution, (18) also reduces to its ordinary-current homology condition. In that setting the [central-transgression criterion](scalar-current-saturation.md#the-exact-ordinary-boundary-criterion) applies to the absolute scalar class. No such hypothesis is needed for (18), and none is asserted universally.

## The integral cyclic contraction

Define the Euler derivation of the auxiliary square-zero extension by

\[
\delta(a,n)=(0,n).
\tag{19}
\]

Its Lie derivative counts the number of \(\mathsf N\)-entries, so

\[
L_\delta=\operatorname{id}\quad\text{on }C^{(1)}_\bullet(\mathsf E).
\tag{20}
\]

Use the integral normalized Cartan operators

\[
e_\delta(a_0[a_1|\cdots|a_q])
=(-1)^{q+1}\delta(a_q)a_0[a_1|\cdots|a_{q-1}],
\tag{21}
\]

\[
E_\delta(a_0[a_1|\cdots|a_q])
=\sum_{1\le i\le j\le q}(-1)^{iq+1}
1[a_i|\cdots|a_{j-1}|\delta(a_j)|a_{j+1}|
\cdots|a_q|a_0|\cdots|a_{i-1}].
\tag{22}
\]

Set \(e_\delta=0\) in degree zero. These finite formulas require no averaging or division. They satisfy

\[
be_\delta+e_\delta b=0,\qquad BE_\delta+E_\delta B=0,
\]
\[
\boxed{
Be_\delta+e_\delta B+bE_\delta+E_\delta b=L_\delta.
}
\tag{23}
\]

The displayed conventions and integral formulas are the normalized Cartan homotopy identities over a commutative ground ring, recorded in [Banerjee, §2, formula (6)](https://www.numdam.org/item/10.1016/j.crma.2009.07.016.pdf#page=3). They apply to the present torsion coefficient entries.

Put \(D=b+uB\), with \(\deg u=-2\). Then (20) and (23) yield

\[
\boxed{
D(e_\delta+uE_\delta)
+(e_\delta+uE_\delta)D=u\,\operatorname{id}.
}
\tag{24}
\]

Therefore the one-coefficient negative cyclic homology is annihilated by \(u\). After inverting \(u\), there is an explicit contracting homotopy

\[
\boxed{
\mathcal H=u^{-1}e_\delta+E_\delta,\qquad
D\mathcal H+\mathcal H D=\operatorname{id}.
}
\tag{25}
\]

This is specifically a one-coefficient assertion; no division by an arbitrary coefficient count is used. The finite operations act continuously on the usual formal cyclic completions.

The operators preserve physical dual-color count and commute with the old-source map. On the relative mixed cone, use the negative of each odd operator on its shifted old summand. Thus (24)–(25) hold for the actual relative current bar as well.

## The first Connes obstruction is exact

Write \(\rho=\pi r\). Both \(B\) and \(E_\delta\) have root \(1\) in every nonzero normalized output. Therefore

\[
\rho B=0,\qquad \rho E_\delta=0.
\tag{26}
\]

Applying \(\rho\) to (23) gives the chain identity

\[
\boxed{\rho=\rho e_\delta B.}
\tag{27}
\]

In particular, since \(\rho J=\operatorname{id}\),

\[
\boxed{\rho e_\delta BJ=\operatorname{id}_{\mathcal B}.}
\tag{28}
\]

The sign identities \(bB=-Bb\) and \(be_\delta=-e_\delta b\) show that (28) descends to homology with the corresponding shifts. Thus \(B\) is injective on the module-bar summand \(JH_\bullet(\mathcal B)\) of Hochschild homology. This does not assert injectivity on the entire one-coefficient Hochschild homology.

Let \(\xi\in Z_q(\mathcal B)\). A negative cyclic lift with prescribed leading chain \(J\xi\) would have

\[
X=J\xi+ux_1+u^2x_2+\cdots,\qquad
BJ\xi+bx_1=0.
\]

Apply \(\rho e_\delta\), use (28), and use anticommutation of \(e_\delta\) and \(b\). The first equation already forces

\[
\xi=\beta(\rho e_\delta x_1).
\]

Conversely, if \(\xi=\beta q_0\), the exact negative cyclic chain \(D(Jq_0)\) has the required leading term. Hence

\[
\boxed{
J\xi\text{ has a negative cyclic lift}
\quad\Longleftrightarrow\quad
[\xi]=0\text{ in }H_\bullet(\mathcal B).
}
\tag{29}
\]

Moreover every such lift is exact. Subtract \(D(Jq_0)\); the difference has zero constant term and is \(uY\), with \(DY=0\). Equation (24) gives
\(uY=D((e_\delta+uE_\delta)Y)\).
The same proof applies in the relative old-source cone, because all the maps and homotopies used above commute with that source.

For the actual endpoint, (29) uses the explicit \(\xi_v\) in (17), with its actual old correction. Thus adding a negative cyclic tower in this associative completion cannot bypass the module-bar obstruction from (18). Its very first Connes equation detects that obstruction exactly.

## Comparison with the actual theta lift

The [prime-power Tate construction](tate-prime-power-cyclic-lift.md) supplies scalar negative cyclic deck chains with constant external torsion coefficients, including the specified quarter-order nodal class. Its coefficient placement is

\[
CC^-_\bullet(\mathcal O)\otimes_R M_0,
\tag{30}
\]

where \(D\) acts on scalar bars and \(M_0\) is constant. It does not insert \(M_0\) as the one square-zero algebra entry of (1). Consequently (29) is not an obstruction to that scalar construction.

The [native mark connection](native-mark-connection.md#retaining-the-prescribed-dual-coefficient) also gives the horizontal prescribed tensor

\[
fv_0\otimes f^{-1}h_0=v_0\otimes h_0
\tag{31}
\]

under its explicit linking-existence premise. It cancels the coefficient-connection defect. If this tensor is used as an external \(M_0\) in (30), it retains the scalar selected period. Turning it into an auxiliary square-zero coefficient does not retain the same cyclic model: the Euler derivation (19) still counts that entire ideal entry as one, independently of the opposite physical weights of its two factors.

Thus a direct attachment of the scalar lift to (1), with leading current chain \(J\xi\), still requires \([\xi]=0\) by (29), and its image is then exact. A closed absolute scalar pairing on that image cannot retain a nonzero period. This does not rule out a source-relative transgression carrying the period in the next degree, or a different native coefficient algebra with genuine evaluator products. It identifies the exact additional comparison that the two new constructions do not yet supply. In particular the degree-two selected cofiber period must not be identified with a nonzero absolute negative cyclic lift of the degree-one current endpoint.

More generally, merely adjoining two separately graded square-zero colors does not remove the Cartan contraction. If either factor admits an independent \(R\)-linear Euler derivation whose Lie derivative is one on the selected sector, (24)–(25) apply to that derivation. This includes a tensor product of two split square-zero algebras: assigning opposite weights to the two colors makes their *combined* Euler weight zero, but leaves each independent counting derivation available. Genuine evaluation products relating the two factors to the scalar unit can remove that separate derivation; keeping a coefficient external, as in (30), also avoids counting it as an algebra entry. These are different constructions. The currently established paired scalar model uses external coefficients and their linking evaluation. It supplies neither such a coupled native algebra nor an OPE comparison realizing its nonzero evaluator products.

## The surviving arithmetic question

The periodic contraction exists for every coefficient module and current action in (1). It uses the auxiliary square-zero ideal, rather than holomorphic VOA sewing. Vanishing after periodic localization therefore does not prove Lin–Pei divisibility. A normalization-preserving pairing that remains injective on the selected period under that localization would be additional data.

Negative cyclic theory leaves a precise possible location for the signal: a first \(u\)-torsion layer. A scalar target \((F/R)[2]\) with \(u=0\) is compatible with this layer and can retain a nonzero selected cofiber period. Hence (24) does not imply
\(\mu=\lambda n\dim(V_n)/12=0\bmod R\).

The exact new conclusions are (18), (24), and (29). All coefficient positions together add no Hochschild filling, and the first Connes equation already detects the module-bar class. The periodic contraction is automatic but can discard a negative cyclic torsion period. The genuine colored collision diagram already has an endpoint primitive. A successful native comparison must explain how its state-product relation is represented beyond the module-bar obstruction, then identify and cancel the selected normalized class with its source shift and paired coefficient retained. Those steps remain open.
