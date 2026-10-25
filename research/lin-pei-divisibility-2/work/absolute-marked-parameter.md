# Absolute marked parameter and the old source

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. The actual coordinate connection gives an integral mixed enlargement of the current bar in which the marked parameter is a differential variable. Its exact connection sequence has connecting map \(u\nabla_t\). For the old source, whose objects are defined before the moving mark is introduced, an integral bar comparison realizes this enlargement in the actual absolute Hochschild complex. In particular, adjoining the logarithmic marked-parameter chain is an actual chain operation on any already supplied old state-labelled cyclic cycle. This settles the parameter operation, not the separate scalar-to-state identification or the canonical coevaluation comparison.

## Base and grading convention

Fix a finite sewing order and write

\[
K=R[Q]/Q^N,\qquad
S=K[t,t^{-1},(t-1)^{-1}].
\tag{1}
\]

The same formulas extend continuously, coefficientwise, with \(K=R[[Q]]\). Every differential below fixes \(Q\). “Absolute” means absolute in \(t\), hence Hochschild chains over \(K\), or over \(R\) at the node. It does not add a \(dQ\)-direction.

Hochschild and mixed degrees are homological: \(|b|=-1\), \(|B|=1\), and \(|u|=-2\). In the parameter enlargement, \(|dt|=1\). Thus the parameter term in the negative cyclic differential is \(u\,dt\,\nabla_t\), of degree \(-1\). This differs from the ordinary parameter de Rham totalization in [the moving-mark transgression](moving-mark-transgression.md), where the unweighted parameter one-form was assigned degree \(-1\). No identification of those two gradings is made by omitting the factor \(u\).

## The actual connection is a derivation of the current algebra

Use the actual current action and coefficient algebra

\[
\mathsf A=U_S(\mathfrak g),\qquad
\mathsf N=\mathsf M\otimes_S\mathsf A,
\qquad
\mathsf E=\mathsf A\ltimes\mathsf N
\tag{2}
\]

from [the coefficient construction](current-coefficient-cyclic-bar.md). Its left and right actions are the given Hopf-diagonal and regular actions. On current labels, differentiate the actual global coefficient while holding the global field coordinate fixed. This gives a \(K\)-linear derivation \(\nabla_{\mathsf A}\) extending \(\partial_t\) on \(S\).

On the two-mark coefficient module, the actual coordinate connection is

\[
\nabla_{\mathsf M}
=\partial_t+t^{-1}(T+L_0)_{\mathrm{aux}}.
\tag{3}
\]

The [coordinate calculation](moving-mark-transgression.md#the-parameter-connection-on-every-displayed-face) proves

\[
[\nabla_{\mathsf M},\rho(J)]=\rho(\partial_tJ).
\tag{4}
\]

It uses actual module translation, grading, and residue integration by parts. In particular it preserves the established integral lattices and introduces no residue-prime denominator. Differentiation may increase a marked pole order; all currents with the allowed marked poles are retained. For a specified finite jet of relations, only a correspondingly enlarged finite pole and mode horizon is needed.

Define

\[
\nabla_{\mathsf N}(m\otimes a)
=\nabla_{\mathsf M}m\otimes a+m\otimes\nabla_{\mathsf A}a.
\tag{5}
\]

The two Leibniz rules make this well defined on the balanced tensor product. Equation (4), and its extension through the actual enveloping action, give

\[
\nabla_{\mathsf N}(a n)
=(\nabla_{\mathsf A}a)n+a\nabla_{\mathsf N}n,
\qquad
\nabla_{\mathsf N}(n a)
=(\nabla_{\mathsf N}n)a+n\nabla_{\mathsf A}a.
\tag{6}
\]

Thus

\[
\boxed{\nabla_{\mathsf E}
=\nabla_{\mathsf A}\oplus\nabla_{\mathsf N}}
\tag{7}
\]

is an actual \(K\)-linear algebra derivation of \(\mathsf E\), lifting \(\partial_t\). It preserves the count of auxiliary square-zero coefficients and the physical dual-color count separately.

On normalized relative bars \(C=C_\bullet(\mathsf E/S)\), apply (7) to each entry and sum:

\[
\nabla_C(a_0[a_1|\cdots|a_q])
=\sum_{j=0}^q a_0[a_1|\cdots|\nabla_{\mathsf E}a_j|\cdots|a_q],
\tag{8}
\]

with the evident interpretation at the root. This is well defined under \(S\)-balancing and normalization: the derivative of an \(S\)-scalar unit is again an \(S\)-scalar unit. The algebra derivation rule gives, strictly,

\[
\boxed{[\nabla_C,b]=0,\qquad [\nabla_C,B]=0.}
\tag{9}
\]

These are identities of the actual normalized bar operators. They do not infer a Connes operator on a different collision presentation.

## An integral mixed parameter envelope

For any relative mixed complex with a connection satisfying (9), define

\[
C^{\mathrm{par}}=C\oplus dt\,C,
\]
\[
\boxed{
\begin{aligned}
b_{\mathrm{par}}(c+dt\,q)&=bc-dt\,bq,\\
B_{\mathrm{par}}(c+dt\,q)&=Bc+dt(\nabla_Cc-Bq).
\end{aligned}}
\tag{10}
\]

The symbol \(dt\) is written on the left. Equations (9) give

\[
b_{\mathrm{par}}^2=B_{\mathrm{par}}^2
=b_{\mathrm{par}}B_{\mathrm{par}}
+B_{\mathrm{par}}b_{\mathrm{par}}=0.
\tag{11}
\]

Thus (10) is an honest mixed complex over \(K\), including with torsion coefficient entries. It has the short exact mixed sequence

\[
0\longrightarrow dt\,C
\longrightarrow C^{\mathrm{par}}
\longrightarrow C\longrightarrow0,
\tag{12}
\]

where both odd operators on \(dt\,C\) have the shifted negative sign. This is a connection envelope. For a general moving current algebra, it is not declared automatically quasi-isomorphic to \(C_\bullet(\mathsf E/K)\). The actual comparison proved below uses the additional, canonical factorization of the old source.

The negative cyclic differential is explicitly

\[
\boxed{
D_{\mathrm{par}}(c+dt\,q)
=D_Cc+dt(u\nabla_Cc-D_Cq).
}
\tag{13}
\]

Consequently the connecting map of (12), after negative cyclic completion, is represented by

\[
\boxed{c\longmapsto u\,dt\,\nabla_Cc.}
\tag{14}
\]

For an actual relative negative cyclic cycle \(c\), a lift with its fixed projection exists exactly when

\[
\boxed{D_Cq=u\nabla_Cc}
\tag{15}
\]

has a solution in the indicated relative complex. This is the exact connection equation, not simply the assertion that a marked-parameter enlargement is needed. A horizontal relative cycle lifts with \(q=0\). Conversely, an unpaired moving coefficient is subject to the actual derivative in (15); no scalar gauge has replaced (3).

The operator

\[
\iota_{\log t}:C[1]\longrightarrow C^{\mathrm{par}},
\qquad c\longmapsto dt\,t^{-1}c
\tag{16}
\]

is a strict mixed map, with the shifted signs on \(C[1]\). In particular any supplied relative cyclic cycle gives a closed absolute-parameter logarithmic class one degree higher. There is no factor two, averaging, or arithmetic denominator in (16).

## The old inclusion is horizontal

The old current algebra and its old coefficient module are defined before introducing the auxiliary mark \(t\). Let \(\mathsf E_{\mathrm{old},0}\) denote that actual algebra over \(K\). Its marked-base extension is canonically

\[
\boxed{\mathsf E_{\mathrm{old}}
=\mathsf E_{\mathrm{old},0}\otimes_K S.}
\tag{17}
\]

The old state labels, global old kernels, and main local coordinate are unchanged; only their scalar coefficients are extended. Hence the old connection is coefficient differentiation. The inclusion into (2), together with the actual auxiliary vacuum insertion, obeys

\[
\boxed{\nabla_{\mathsf E}\,i=i\,\partial_t,}
\tag{18}
\]

because \((T+L_0)\mathbf1=0\). It follows that (10) gives a strict map of the old and new parameter envelopes and of their relative cones.

In the labelled global-current presentation the derivative of the Cauchy scalar current still contains its actual translation-null and old terms, as recorded in [the native connection note](native-mark-connection.md#the-connection-fixed-by-coordinate-motion). Equation (18) does not remove those terms; it concerns the old inclusion itself, which is independent of the moving mark. For the displayed genuine collision faces, the previously proved \([\nabla_t,d_{\mathrm{coll}}]=0\) retains all those labelled derivatives.

## An actual absolute bar comparison for the old source

The factorization (17) supplies more than the abstract envelope. The base algebra \(S/K\) has the integral mixed model

\[
\Omega_S=S\oplus S\,dt,
\qquad b=0,
\qquad B(f)=\partial_tf\,dt,
\qquad B(S\,dt)=0.
\tag{19}
\]

There is a strict mixed projection

\[
\pi:C_\bullet(S/K)\longrightarrow\Omega_S,
\]
\[
\pi_0(f)=f,
\quad \pi_1(f_0|f_1)=f_0\partial_tf_1\,dt,
\quad \pi_j=0\quad(j\ge2).
\tag{20}
\]

Its Hochschild comparison is the one-variable diagonal Koszul resolution, followed by the already allowed localizations at \(t\) and \(t-1\). It is integral, and is a quasi-isomorphism for \(b\). No antisymmetrization factor is divided out: there is just one base differential coordinate.

For precision, choose the Hochschild section

\[
i_0(f)=f,
\qquad i_1(f\,dt)=f|t.
\tag{21}
\]

The normalized bar/Koszul comparison supplies an integral \(S\)-linear homotopy \(h\), of degree one, with

\[
bh+hb=1-i\pi,\qquad \pi h=0.
\tag{22}
\]

One may choose it in the kernel of \(\pi\); that kernel is contractible over \(S\). Concretely the normalized bar terms are free \(S\)-modules, using the partial-fraction \(K\)-basis of \(S\), and the one-variable diagonal resolution gives the successive split boundary equations. Each chosen image is a finite normalized bar chain. These choices use only integral module splittings and the stated geometric inverses.

There is then an explicit compatible negative cyclic section

\[
\boxed{I_u=(1+u hB)^{-1}i
=\sum_{r\ge0}(-u hB)^r i.}
\tag{23}
\]

Every fixed coefficient is finite. Since \(\pi Bh=0\) by degree, \(\pi BI_u=\pi Bi=d_t\). Using (22) in \(I_u=i-u hBI_u\) gives

\[
(1+u hB)(b+uB)I_u=u\,i\,d_t.
\]

Therefore

\[
\boxed{(b+uB)I_u=I_u(u d_t),\qquad \pi I_u=1.}
\tag{24}
\]

This proves the required actual cyclic section, rather than replacing an absolute bar chain by a differential form without a lift.

Apply the integral signed shuffle and cyclic-shuffle coextension to

\[
C_\bullet(\mathsf E_{\mathrm{old},0}/K)
\otimes_K C_\bullet(S/K).
\]

Together with (23), it gives an actual negative cyclic chain comparison from the old parameter envelope to

\[
C^-_\bullet(\mathsf E_{\mathrm{old},0}\otimes_KS/K).
\tag{25}
\]

All operations are finite in each fixed cyclic and sewing coefficient, and are compatible with the old state labels and their actions. The shuffle map is the integral one used in [the Tate lift](tate-deck-cyclic-lift.md#the-integral-product-and-two-small-primitives); no commutativity of \(\mathsf E_{\mathrm{old},0}\) is needed for the map to its tensor product with the central base algebra. The construction is natural for algebra maps on the old factor. Applying the actual old inclusion therefore gives absolute old chains in the new current algebra over \(K\) as well. This does not require a comparison from the entire moving connection envelope to the new absolute bar.

## The exact logarithmic source chain

The one-form \(dt/t\) can be lifted by the already specified integral odd Chern cycle

\[
\chi(t)=\sum_{r\ge0}(-1)^r r!u^r
(t^{-1}|t|\cdots|t^{-1}|t).
\tag{26}
\]

It is an actual absolute base cycle with leading chain \(t^{-1}|t\). This choice is compatible with (23). Their two lifts of \(dt/t\) have the same leading term; the higher one-variable Hochschild groups vanish, so the difference is an actual compatible negative cyclic boundary. Alternatively normalize the section on this logarithmic summand to (26): the residue functional \(\operatorname{Res}_{t=0}\) vanishes on every derivative \(df\), so this change does not alter the function-to-one-form equation in (24).

For any supplied old relative negative cyclic chain \(X\), define the degree-one operation

\[
\boxed{\mathcal L_t(X)=(-1)^{|X|}X\star\chi(t).}
\tag{27}
\]

Here \(\star\) denotes the same integral shuffle/cyclic-shuffle comparison to the absolute tensor-product algebra. The sign makes (27) a chain map from the shifted complex. It realizes (16): if the relative leading form of \(X\) has degree \(q\), then the leading absolute form is \(dt\wedge X/t\), with the indicated order.

In the scalar global old algebra \(\mathcal O_Q\), the [old nodal construction](old-node-cyclic-bockstein.md) supplies

\[
\overline Z_{m-1}=z_{m-1,1}+u z_{m-1,3}
\quad\pmod{u^2},
\qquad
[z_{m-1,1}]=\overline\omega_{m-1}.
\tag{28}
\]

The parameter operation is consequently exactly

\[
\boxed{
\mathcal L_t(\overline Z_{m-1})
=-\overline Z_{m-1}\star\chi(t)
=Y_m^{\mathrm{old}}\pmod{u^2}.}
\tag{29}
\]

Its leading form is \(-\overline\omega_{m-1}\wedge d\log t\), and it has the already specified strict branch normalization. Thus the \(d\log t\)-slot is now realized by the same absolute-parameter chain operation available for the old state-labelled bar. What is not supplied is an old state-labelled cycle representing (28). A scalar function is not silently identified with an integrated state-labelled current or an associative element satisfying its polynomial multiplication relations.

## The remaining native connection condition is explicit

For the actual current bar, (9) proves that no extra connection correction is needed in (10). For a proposed native collision mixed operator \(B_{\mathrm{nat}}\), the known identity \([\nabla_t,d_{\mathrm{coll}}]=0\) alone is weaker. The same trial formula has

\[
B_{\mathrm{par}}^2=dt[\nabla_t,B_{\mathrm{nat}}].
\tag{30}
\]

Thus a strict native mixed enlargement must identify or kill that concrete commutator. A derived version can instead use a formal connection

\[
\mathcal A(u)=\nabla_t+uH_1+u^2H_2+\cdots,
\qquad |H_j|=2j,
\]

in (13). Its exact condition is

\[
\boxed{[d_{\mathrm{coll}}+uB_{\mathrm{nat}},\mathcal A(u)]=0.}
\tag{31}
\]

The first new equation is

\[
[d_{\mathrm{coll}},H_1]=[\nabla_t,B_{\mathrm{nat}}].
\tag{32}
\]

These formulas preserve the actual coordinate connection as the constant term; they do not replace it by the scalar \(f\)-gauge. They also show exactly which homotopy an extension of a partially constructed native cyclic operator must supply.

Finally, adding the absolute parameter does not automatically remove a relative first-Connes obstruction. The natural quotient

\[
C_\bullet(\mathsf E/K)\longrightarrow C_\bullet(\mathsf E/S)
\tag{33}
\]

is a mixed-chain map. An absolute lift with prescribed relative leading class therefore projects to a relative lift. In particular the one-coefficient obstruction for \(J\xi\) from [the current transgression](current-cyclic-transgression.md) remains when that prescribed relative class is retained. A logarithmic parameter wedge is a degree-shifted operation such as (27), not a proof that the original relative endpoint has become cyclically closed.

The actual new comparison is (23)–(29), together with the current connection sequence (12)–(15) and horizontal old inclusion (18). The remaining state attachment must supply the old state-labelled cyclic input, keep the creation/reference and canonical coevaluation data, and act on the lift-period and root Tor classes in their stated degrees. The parameter enlargement does not erase those source requirements or force the selected arithmetic phase to vanish.
