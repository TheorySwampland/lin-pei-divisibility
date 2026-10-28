# Azumaya reduction of the actual selected carrier

The characteristic-three differential carrier admits an exact description at the cusp. Its quotient by zero logarithmic \(p\)-curvature is a matrix order whose scalar trace target is already projective, even before \(q\) is inverted. Consequently the actual selected evaluator splits after that quotient, and the marked value lies in its projective scalar summand. Azumaya projectivity or ordinary Cartier descent alone cannot make that value vanish.

This is an eighth-batch author derivation awaiting independent review. It uses the actual full-source evaluator and Ward operator from [the finite differential carrier](cofinite-logarithmic-operator.md), without identifying its added polynomial rows with Ward boundaries. The companion [cusp calculation](cusp-morita-boundary.md) gives an explicit projective, perfectly paired formal carrier with arbitrary selected value. Such a carrier is not asserted to be a VOA current complex.

## Actual source and scalar phase

Let \(R\) be a conformal-model DVR above three and \(k=R/\varpi R\). In this note

\[
A=k[[q]],\qquad \Theta=q\partial_q,\qquad
D=A[\delta;\Theta],\qquad [\delta,q]=q.
\tag{1}
\]

The actual derived current complex carries the raw Ward action. Write \(v\) for the image of the original vacuum and \(e=\delta v\) for the image of the original conformal vector. The raw evaluator is \(D\)-linear and has

\[
\phi(v)=P(q),\qquad \phi(e)=\Theta P(q),\qquad P(0)=1.
\tag{2}
\]

Its selected functional is still

\[
\ell_n\phi(e)=[q^n]\Theta P(q)=n\dim V_n\pmod{\varpi}.
\tag{3}
\]

For the actual selected scalar \(n\dim V_n\in\mathbb Z\), vanishing in \(k\) is equivalent to divisibility by three, even if \(R\) is ramified. This observation uses its rational-integral origin; a general element of \(R\) killed modulo \(\varpi\) need not vanish modulo \(3R\). No change to the character gauge or to a discriminant-horizontal gauge is made.

Let

\[
\psi=\delta^3-\delta,\qquad
G(\delta)=\delta(\delta-1)(\delta-2)(\delta-3)=\delta\psi
\tag{4}
\]

in characteristic three. Both \(\psi\) and \(q^3\) are central. Define

\[
D_G=D/\langle\delta\psi\rangle_{\rm two\text{-}sided},\qquad
B=D/(\psi).
\tag{5}
\]

The reduction of the actual finite carrier modulo \(\varpi\) is a derived \(D_G\)-module. Its further derived base change to \(B\) is allowed because \(\psi\) annihilates the target \(A\). Denote its zeroth homology by \(M_0\). The original source still maps to \(M_0\), and (2)–(3) still hold there. This passage does not assert that \(\psi\) is a Ward boundary in the unmodified source.

## Exact cusp layer before restricted reduction

Centrality of \(\psi\) gives

\[
[\delta\psi,q]=q\psi.
\tag{6}
\]

Therefore

\[
\boxed{\langle G(\delta)\rangle
=\langle\delta\psi,q\psi\rangle.}
\tag{7}
\]

The right side is a two-sided ideal: both displayed relations are stable under multiplication by \(A\) and \(\delta\), using \(\Theta(a)\in qA\). Conversely (6) puts both generators in the ideal on the left.

Ore normal form now gives an \(A\)-module decomposition

\[
\boxed{D_G=A\cdot1\oplus A\cdot\delta\oplus A\cdot\delta^2
\oplus k\cdot\psi.}
\tag{8}
\]

Here \(\delta^3=\delta+\psi\), and the extra summand satisfies

\[
q\psi=\delta\psi=\psi^2=0.
\tag{9}
\]

For independence, the first three summands map to the monic Ore quotient \(B\), which is free on \(1,\delta,\delta^2\) over \(A\). The remaining \(\psi\) is nonzero after \(q=0\), where the algebra maps onto \(k[\delta]/(\delta^4-\delta^2)\). Thus there is an exact square-zero extension

\[
\boxed{0\longrightarrow k\psi\longrightarrow D_G
\longrightarrow B\longrightarrow0.}
\tag{10}
\]

The universal finite carrier consequently differs from its restricted reduction by a genuine cusp-supported layer. The evaluator annihilates that layer. Removing it preserves (3), although a derived duality statement would have to retain the corresponding derived base-change terms.

After inverting \(q\), relation \(q\psi=0\) forces \(\psi=0\). Thus \(D_G[1/q]=B[1/q]\). This is an algebraic reason why the punctured Azumaya description cannot recover the entire cusp carrier.

## Scalar projectivity at the cusp

Put \(t=q^3\) and \(C=k[[t]]\). The scalar action gives

\[
B\hookrightarrow\operatorname{End}_C(A).
\tag{11}
\]

In the ordered basis \(1,q,q^2\), its image is

\[
\boxed{
B=\begin{pmatrix}
C&tC&tC\\
C&C&tC\\
C&C&C
\end{pmatrix}.}
\tag{12}
\]

Indeed, the three spectral idempotents for \(\delta\) project onto \(C,qC,q^2C\), while multiplication by \(q\) moves around those three summands and contributes \(t\) at the wrap. The nine elements \(q^i e_j\), \(0\le i,j<3\), give the displayed nine entry ideals and are \(C\)-linearly independent. This also proves faithfulness in (11).

For

\[
e_0=1-\delta^2\in B,
\tag{13}
\]

the map

\[
Be_0\longrightarrow A,\qquad be_0\longmapsto b(1)
\tag{14}
\]

is an isomorphism of left \(B\)-modules. Its matrix column is exactly the unrestricted first column in (12). Hence

\[
\boxed{A\text{ is a finite projective left }B\text{-module at the cusp.}}
\tag{15}
\]

The order (12) is not Azumaya at \(t=0\); its special fiber has nontrivial proper ideals. After inverting \(t\), it becomes \(\operatorname{Mat}_3(k((t)))\). This elementary calculation is the zero-\(p\)-curvature specialization of the usual Azumaya picture for crystalline differential operators on the punctured smooth curve. The general theorem and zero-section splitting are [Bezrukavnikov–Mirković–Rumynin, Theorem 2.2.3 and §2.2.5](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n3-p05.pdf); their smooth-curve hypothesis does not identify the logarithmic cusp order with a matrix algebra.

## Splitting of the actual restricted evaluator

The \(B\)-linear evaluator \(\phi:M_0\to A\) is surjective because \(\phi(v)=P\) is a unit. Formula (15) therefore already implies a \(B\)-linear splitting. It has a useful explicit representative:

\[
m_0=e_0(P^{-1}v).
\tag{16}
\]

Since \(\delta e_0=0\) in \(B\),

\[
\delta m_0=0,\qquad \phi(m_0)=1.
\tag{17}
\]

Thus \(s(a)=am_0\) is \(D\)-linear, and

\[
M_0=A m_0\oplus\ker\phi.
\tag{18}
\]

Writing \(v=Pm_0+\kappa\), with \(\kappa\in\ker\phi\), gives the actual decomposition

\[
\boxed{e=\Theta P\,m_0+\delta\kappa.}
\tag{19}
\]

The selected value is entirely in the projective scalar summand. Removing torsion or proving projectivity of \(M_0\) does not force its vanishing. Nor does making \(\psi\) act by zero: that relation has already been imposed in deriving (19).

This splitting is local on the Tate disk and uses the actual unit \(P(q)\). It does not claim a global splitting of the holomorphic VOA coinvariant on the elliptic moduli stack, nor compatibility with the physical pairing.

## A projective model before restricted reduction

Projectivity over the larger algebra \(D_G\) is no stronger as a mechanism for (3). The same expression

\[
E_0=1-\delta^2\in D_G
\tag{20}
\]

is idempotent because \(\delta^4=\delta^2\). Now, however,

\[
\delta E_0=-\psi.
\tag{21}
\]

The projective left module \(L=D_GE_0\) has

\[
L=A E_0\oplus k\psi,
\tag{22}
\]

and the scalar action gives an exact sequence

\[
0\longrightarrow k\psi\longrightarrow L\xrightarrow{\phi}A\longrightarrow0,
\qquad\phi(E_0)=1.
\tag{23}
\]

It is nonsplit: every preimage of \(1\in A\) is \(E_0+a\psi\), whose \(\delta\)-image is \(-\psi\ne0\). For every unit \(P\in A\), choose \(v=PE_0\). Then

\[
\delta v=(\Theta P)E_0-P(0)\psi,
\qquad \phi(\delta v)=\Theta P.
\tag{24}
\]

Thus a finite projective module over the unreduced finite algebra can carry any selected coefficient. The cusp extension itself does not turn arbitrary \(P\) into a constrained character. This is a countermodel only to the proposed algebraic implication; no VOA realization is asserted.

## Exact information discarded by Cartier projection

Write

\[
P(q)=P_0(t)+qP_1(t)+q^2P_2(t).
\tag{25}
\]

Then

\[
\Theta P=qP_1(t)+2q^2P_2(t).
\tag{26}
\]

For \(n=3h+r\), \(r\in\{1,2\}\), the selected scalar is

\[
\boxed{[q^n]\Theta P=r[t^h]P_r(t).}
\tag{27}
\]

Projection to the horizontal summand \(C\subset A\) kills (26) for every \(P\). Consequently a scalar obtained by applying that projection is identically zero even when (27) is nonzero. Ordinary Cartier descent identifies a zero-\(p\)-curvature connection with its Frobenius-descended module; it does not say that an arbitrarily marked section is horizontal. See [Katz, Theorem 5.1](https://www.numdam.org/item/PMIHES_1970__39__175_0.pdf) for the ordinary smooth Cartier theorem. At the logarithmic cusp, the residue summands in (25) must be retained explicitly.

In particular, Morita equivalence on the punctured disk retains the module together with a section only when the section is also transported as data. Sending the scalar module merely to its descended rank-one module forgets the two functions in (27).

One can retain the desired residue by using \(\lambda_r(P)=P_r(t)\), rather than the horizontal projection \(\lambda_0\). Then

\[
\lambda_r(\Theta P)=r\lambda_r(P),\qquad
\beta_r(f,g)=\lambda_r(fg),\qquad 0\le r\le2.
\]

The scalar action has adjoint \(\delta^\ast=r-\delta\) for \(\beta_r\). In the basis \(1,q,q^2\), direct multiplication gives

\[
\det\beta_r=-t^{\,2-r},\qquad
A^{\#,\beta_r}=q^{r-2}A.
\]

Thus the residue-two Frobenius pairing is already perfect at the cusp, and the residue-one pairing requires a nontrivial dual lattice. The former still allows an arbitrary value in (27); the latter must transport that lattice as part of any comparison with the physical pairing. A correctly chosen Frobenius functional can preserve the selected coefficient, but its perfectness does not force the coefficient to vanish.

## The actual cusp splitting obstruction

There is also a precise obstruction before imposing \(\psi=0\). Let \(M_G\) be the zeroth homology of the actual \(D_G\)-carrier, let \(K_G=\ker(\phi:M_G\to A)\), and put \(u=P^{-1}v\). Define

\[
\mathfrak o_{\rm cusp}=[\psi u]\in\psi M_G/\psi K_G.
\tag{28}
\]

This class is independent of the chosen preimage of \(1\in A\). Since \(\psi\) commutes with \(A\), \(q\psi=0\), and \(P(0)=1\), it equals \([\psi v]\). Moreover, every \(m\in M_G\) can be written \(m=\phi(m)u+k\), with \(k\in K_G\). It follows that

\[
\psi M_G/\psi K_G=k\,[\psi v],
\tag{29}
\]

so this obstruction space has dimension at most one over \(k\).

The evaluator admits a \(D_G\)-linear section precisely when

\[
\boxed{\mathfrak o_{\rm cusp}=0.}
\tag{30}
\]

If it has such a section, the image \(h\) of \(1\) is horizontal and hence \(\psi h=0\); therefore \(\psi u=\psi(u-h)\in\psi K_G\). Conversely, if \(\psi u=\psi k\) for some \(k\in K_G\), set \(h=E_0(u-k)\). Equations (20)–(21) give \(\phi(h)=1\) and \(\delta h=-\psi(u-k)=0\), so \(a\mapsto ah\) is a section.

This is a source-compatible cusp obstruction, but its vanishing is not the Lin–Pei assertion. The restricted quotient kills it automatically and still retains (27). Also

\[
\psi v=(\delta^2-1)e,\qquad \phi(\psi v)=0
\tag{31}
\]

for every \(P\). Its scalar image cannot distinguish the selected coefficient.

## A boundary on stronger projectivity assumptions

Projectivity over \(D_G\) is different from projectivity over \(B\). In fact,

\[
\boxed{
\begin{gathered}
M\text{ projective over }D_G,\quad \psi M=0\\
\Longrightarrow\quad
\phi(M)\subset qA
\quad\text{for every }D_G\text{-linear }\phi:M\to A.
\end{gathered}}
\tag{32}
\]

To prove this, write \(M\) as a direct summand of a free \(D_G\)-module and extend \(\phi\) to that free module using the complementary projection. Every coordinate of an element of \(M\) is annihilated by \(\psi\). By (8), an element

\[
d=f_0(q)+f_1(q)\delta+f_2(q)\delta^2+a\psi
\]

is annihilated by \(\psi\) exactly when \(f_0(0)=0\). Such an operator sends every scalar series in \(A\) into \(qA\), because \(\Theta A\subset qA\). Applying the extended evaluator coordinate by coordinate proves (32).

Because \(q\psi=0\), a module on which \(q\) acts injectively has \(\psi M=0\). Thus the following three requirements cannot hold together:

* Projectivity over the unreduced algebra \(D_G\).
* Flatness over \(A\), or merely injectivity of multiplication by \(q\).
* A differential evaluator whose vacuum value is a unit.

This obstruction already follows from the evaluator, independently of the target coefficient. It does not exclude projectivity over the restricted cusp order \(B\), nor a perfect derived complex whose zeroth homology is not projective.

There is an analogous limitation for a critical adjoint. The anti-involution

\[
\tau_n(q)=q,\qquad\tau_n(\delta)=n-\delta
\tag{33}
\]

preserves the Ore relation and satisfies

\[
\tau_n(\psi)=-\psi,\qquad
\tau_n(G)=\delta\psi-n\psi.
\tag{34}
\]

Hence when \(3\nmid n\), the two-sided ideal generated by \(G\) and \(\tau_n(G)\) is precisely \((\psi)\). A separating pairing for which the action has adjoint \(\tau_n\) would therefore force \(\psi M=0\) on a \(D_G\)-module: annihilation by \(G\) and nondegeneracy also give annihilation by \(\tau_n(G)\). Combining that property with \(D_G\)-projectivity and the unit evaluator is impossible by (32). This is an operator-level conditional statement; no such pairing on the actual full-source carrier is asserted. The [global quadratic branch](global-quadratic-reciprocity.md) keeps the physical-pairing comparison separate.

## Perfect restricted duality still leaves the mark free

The companion [paired projective model](cusp-morita-boundary.md#a-paired-projective-carrier-with-arbitrary-marked-value) shows that passing to \(B\) does not replace the preceding incompatibility by a divisibility theorem. It constructs a projective generator \(B\oplus Be_1\oplus Be_2\), a perfect horizontal symmetric \(A\)-pairing \(b\), and primitive sections \(v,e=\delta v\) such that

\[
b(v,v)=1,\qquad b(v,e)=b(e,e)=0,
\tag{35}
\]

while a surjective \(B\)-linear evaluator has \(\phi(v)=P\) and \(\phi(e)=\Theta P\) for arbitrary \(P(0)=1\). Thus the characteristic-three vacuum and conformal Gram slots, together with ordinary perfect duality, do not constrain (27).

This formal model does not encode the actual mode adjoint identities, the physical sewing evaluator, or the mixed-characteristic generic-rank-one comparison. Those distinctions are retained as possible locations of genuinely stronger VOA input. The original physical pairing is never replaced by the model pairing.

## Remaining source condition

The new reduction leaves a precise requirement. A useful additional VOA relation must constrain the actual nonhorizontal vacuum component \(P_r(t)\) at the coefficient in (27), while remaining compatible with the physical current source and its original pairing. Neither a matrix-algebra rank condition, vanishing logarithmic \(p\)-curvature, removal of the cusp square-zero layer, nor projectivity of the carrier supplies such a relation.

For example, the formal integral character \(Z=j^n+1\), with \(3\nmid n\), gives \(P=q^nZ\) and a nonzero value in (3). The [positive-spectrum result](nonunitary-route.md) places it within the class of positive integral formal Virasoro spectra. The modules above accept this \(P\), but they do not construct a VOA product or the full holomorphic current source. The missing input is therefore a condition distinguishing that full source from the projective differential and paired module data alone.
