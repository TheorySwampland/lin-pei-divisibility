# The derived current Bockstein

The mixed-characteristic comparison has an explicit Koszul model, and the selected conformal mark has an explicit global cycle in that model. Its Bockstein is exactly \(n\nu[1]\), with evaluated class \(nf_V\nu\). With one copy's stress and a second vacuum, the evaluated class is \(nf_V^2\nu\). The central nullhomotopy does not make either class zero.

The construction below keeps the full Hasse current algebra and does not assume its flatness over the DVR or a PBW theorem for that algebra. The ordinary global degree-zero carrier and intrinsic fourth-order operator are accepted inputs from [the preceding construction](global-differential-carrier.md). The new formulas are author derivations awaiting independent review.

## The actual derived reduction

Let \(R\) be a characteristic-zero DVR above two or three, put \(m=12\), and set \(\bar R=R/mR\). Use cohomological degrees. The commutative DG algebra
\[
K_m=R\oplus R\epsilon,\qquad
|\epsilon|=-1,\qquad \epsilon^2=0,\qquad d\epsilon=m
\tag{1}
\]
is a bounded free resolution of \(\bar R\). The square-zero relation is imposed explicitly; it is not inferred by dividing graded commutativity by two. This is the one-element Koszul resolution; see [Stacks, Koszul regular sequences](https://stacks.math.columbia.edu/tag/062D).

For the actual integral current envelope \(U_R\), an explicit DG model of derived reduction is
\[
U_{\mathrm{der}}=U_R\otimes_R K_m.
\tag{2}
\]
Its two possibly nonzero cohomology groups are
\[
H^0(U_{\mathrm{der}})=U_R/mU_R,\qquad
H^{-1}(U_{\mathrm{der}})=U_R[m]\epsilon.
\tag{3}
\]
Thus the actual DG-to-ordinary comparison retains precisely the torsion of the envelope at the algebra level. The kernel of the strict map
\[
U_{\mathrm{der}}\longrightarrow U_R/mU_R
\tag{4}
\]
is the two-term complex \(U_R\epsilon\to mU_R\). It is not assumed acyclic.

Let \(\mathsf C_R\) be the full integral derived current source, with its actual vacuum and state maps. Then
\[
\mathsf C_R\otimes_R K_m
\tag{5}
\]
models its derived reduction. The free resolution (1) suffices for this assertion, even when the source or envelope is not \(R\)-flat. The derived current tensor products themselves must still use valid projective or semi-free resolutions. A naive current Chevalley–Eilenberg complex is not substituted for them.

The existing comparison to the ordinary reduced current source is an isomorphism on zeroth homology. Therefore technical construction of a differential action on the retained higher cone cannot, by itself, impose a new relation on the selected degree-zero scalar. A new relation would require an additional operation and an actual connecting boundary into that mark.

## The local central homotopy

For a Laurent vector field \(V=f(z)\partial_z\), use the actual stress current
\[
j_V=-[\omega\otimes f(z)\,dz].
\]
The normalized integral Virasoro cocycle is
\[
\kappa(V,W)=\operatorname{Res}_{z=0}
  g(z)\,\partial_z^{[3]}f(z)\,dz,
\qquad W=g(z)\partial_z.
\tag{6}
\]
For \(f=z^{r+1}\), \(g=z^{s+1}\), its value is
\(\binom{r+1}{3}\delta_{r+s,0}\). Since \(c=24n\), the scalar commutator defect is
\[
12n\,\kappa(V,W).
\tag{7}
\]
The Hasse form is essential at two and three.

On a complex carrying the corresponding projective action, the explicit homotopy
\[
H(V,W)=n\epsilon\,\kappa(V,W)
\tag{8}
\]
has differential (7). The cocycle identity for \(\kappa\) supplies the arity-three compatibility; \(\epsilon^2=0\) supplies the next compatibility. The companion [central Koszul construction](central-koszul-homotopy.md) gives the complete signs and overlap formulas. In its total-complex convention,
\[
D=d_{K_m}+d_\rho-n\epsilon\,\kappa\wedge,
\qquad D^2=0.
\tag{9}
\]
This identity uses no factorial division.

Equation (9) is a coherent cancellation of a specified central projective action. It is not an assertion that an arbitrary integral current complex already has the required global projective action. The local integral Tate action and the strict ordinary-reduced global action are accepted. An integral global current/Hodge central-algebroid comparison was not supplied by those results.

The coordinate part of the central defect is also integral. If \(g\) is a formal coordinate change, then
\[
\beta_g=
\frac{g^{[3]}}{g'}-
 \left(\frac{g^{[2]}}{g'}\right)^2
\tag{10}
\]
is the Schwarzian coefficient appearing in the full coordinate action:
\[
U(g)\omega=(g')^2\omega+12n\,\beta_g\,1.
\tag{11}
\]
Its composition identity is integral. These formulas identify the local central cocycle that a global comparison must use; they do not license dropping its divided Čech class.

## The selected global Koszul cycle

The selected mark can be treated without constructing a differential action on every higher Tor term.

Let \(X_R=\overline{\mathcal M}_{1,1,R}\), let \(\lambda\) be its Hodge line, and let \(\{X_i\}\) be the actual Weierstrass cover or groupoid used to describe the state sheaf. Trivialize the weight factors locally. The unscaled stress frames \(w_i\), viewed in the degree-zero current source with the appropriate \(\lambda^2\) twist, obey
\[
\check d w=12n\,r\,v,\qquad v=[1],
\tag{12}
\]
where \(r=\{r_{ij}\}\) is the strict Weierstrass cocycle representing
\(\nu\in H^1(X_R,\lambda^2)\). All factors of the Hodge transition are included in the Čech differential. Fix the sign convention of [the modular stress extension](modular-stress-extension.md), so \([r]=\nu\).

This is an actual state-coordinate identity before taking coinvariants: it is the weight-two specialization of the full coordinate law. The vacuum \(v\) is a global degree-zero cycle, and \(\check d r=0\). Therefore the total Čech/current/Koszul complex contains the closed element
\[
\boxed{\quad
\mathfrak w=\{w_i\}-n\epsilon\,\{r_{ij}v\}.
\quad}
\tag{13}
\]
Both terms have total degree zero. Directly,
\[
d_{\rm tot}\mathfrak w
=12n\,r\,v-12n\,r\,v=0.
\tag{14}
\]
No contraction of a current algebra and no semisimplicity of the special fiber is used.

Its image under \(\epsilon\mapsto0\) is the global ordinary-modulo-twelve conformal mark \(\bar\omega\). The connecting morphism of
\[
\mathsf C_R\xrightarrow{12}\mathsf C_R
 \longrightarrow \mathsf C_R\otimes_R^{\mathbf L}\bar R
\tag{15}
\]
sends that mark to
\[
\boxed{\quad
\beta(\mathfrak w)=n\nu\,v.
\quad}
\tag{16}
\]
The map is computed by dividing the actual differential in (12) by twelve. A closed representative after derived reduction is therefore compatible with a nonzero integral Bockstein.

Equivalently, the local cochain \(n b_{2,i}v\) has
\[
\check d(n b_2v)=12n\,r\,v.
\tag{17}
\]
The difference \(w_i-nb_{2,i}v\) is a global integral unscaled-stress correction. Hence replacing (13) by
\[
n b_2v-n\epsilon r v
\tag{18}
\]
changes it by an integral global source class and leaves its Bockstein unchanged. This isolates the selected contact with no appeal to a scalar projective model.

## Evaluation of the secondary class

The actual primal evaluator is a map of the full current source to the Hodge line
\[
\sigma:\mathsf C_R\longrightarrow L,\qquad
L=\lambda^{12n},\qquad \sigma(v)=f_V.
\tag{19}
\]
Its extension to the Koszul model sends (13) to
\[
\{\sigma(w_i)\}-n\epsilon\,\{r_{ij}f_V\}.
\tag{20}
\]
Consequently
\[
\boxed{\quad
\sigma\beta(\mathfrak w)=nf_V\nu.
\quad}
\tag{21}
\]
This is the same normalized class computed by the actual selected trace extension. With
\[
f_V=\sum_{j=0}^n a_j c_4^{3(n-j)}\Delta^j,
\qquad a_n\equiv D\pmod{24},
\]
the accepted cohomology calculation gives
\[
nf_V\nu=na_n\Delta^n\nu,\qquad
\operatorname{Ann}(\Delta^n\nu)=12R.
\tag{22}
\]
Thus the selected scalar remains \(nD\bmod12\).

The coefficient \(n\epsilon\) in (8) is exactly what retains the factor \(n\) in (21). Replacing the central charge by an unnormalized generator, or replacing a nullhomotopy by a strict zero action, can erase this information.

## The one-copy square

For the actual tensor product VOA, use the first copy's stress state
\[
w_i\otimes1,
\]
rather than the diagonal conformal vector. Its coordinate contact is still \(12n\,r\), while the vacuum evaluator is \(f_V^2\). The same construction yields
\[
\boxed{\quad
\beta_{\rm ev}^{(2)}=nf_V^2\nu
 \in H^1(X_R,\lambda^{24n+2}).
\quad}
\tag{23}
\]
The factorization of the primal evaluator here is the actual tensor-product trace. No inverse Gram matrix or identification of a physical dual cap is used.

The terminal coefficient of (23) is \(na_n^2\), since \(c_4\nu=0\). Thus its vanishing is equivalent to
\[
\frac{nD^2}{12}\in R.
\tag{24}
\]
The diagonal stress \(\omega\otimes1+1\otimes\omega\) instead gives \(2nf_V^2\nu\). It loses the binary factor needed by (24). A nullhomotopy for that diagonal class cannot be used as the one-copy comparison.

This constructs the exact mixed-characteristic source of the square obstruction. It does not prove that this class vanishes.

## The central quotient and its normalization

There is a useful strict algebraic version of (8). For a central extension with central generator \(z\), let \(\widehat U\) be its actual envelope and define
\[
B=\widehat U\otimes\Lambda(h),\qquad
|h|=-1,\qquad h^2=0,\qquad dh=z.
\tag{25}
\]
A module on which \(z\) acts as \(12n\) gives a DG action on its \(K_m\)-reduction by
\[
z\longmapsto12n\,\mathrm{id},
\qquad h\longmapsto n\epsilon\,\mathrm{id}.
\tag{26}
\]
The algebra (25) retains
\[
H^{-1}(B)=\operatorname{Ann}_{\widehat U}(z)\,h.
\tag{27}
\]
Hence an ordinary quotient \(\widehat U/(z)\) cannot replace it without a regularity or derived-factorization theorem. If the envelope is only the base tangent algebroid plus an independent central line, its local Ore normal form makes \(z\) regular. That fact does not prove the corresponding assertion for the full nonflat current diagram.

There is a separate normalization distinction:
\[
K_{12n}\longrightarrow K_{12},
\qquad h\longmapsto n\epsilon.
\tag{28}
\]
For a flat insertion module its cone retains a shifted copy of \(M/nM\). It is a quasi-isomorphism only when \(n\) is a unit. The derived central reduction associated with charge \(12n\) is therefore not automatically the original selected reduction modulo twelve.

## The remaining actual relation

The automatic homotopies (8), (13), and (26) are available in projective scalar models with arbitrary vacuum value as well. They do not distinguish the full holomorphic current source. Generic rank one likewise does not force (21) or (23) to vanish.

There is an explicit global model retaining the unscaled stress source, not just a formal differential line. Assume \(n\) is a unit in \(R\), and put
\[
f=c_4^{3n}+\Delta^n,\qquad
H=-n c_4^{3n-1}c_6.
\tag{29}
\]
These are integral modular forms of weights \(12n\) and \(12n+2\). They satisfy the actual Serre derivative identity
\[
H=(\Theta-nE_2)f.
\tag{30}
\]
Let \(\mathcal W_2\) be the integral unscaled stress bundle, whose extension class is \(12n\nu=0\). In its Weierstrass frames define
\[
\sigma_{\rm st}(v)=f,\qquad
\sigma_{\rm st}(w_i)=H+n b_{2,i}f.
\tag{31}
\]
The coordinate identity \(b_{2,j}-b_{2,i}=12r_{ij}\), with weight factors understood, proves that (31) is an actual global bundle map
\[
\sigma_{\rm st}:\mathcal W_2\longrightarrow\lambda^{12n}.
\tag{32}
\]
In the minimal Tate Weierstrass frame \(b_2=1\), equations (30)–(31) give precisely the Hodge-normalized raw stress value
\[
\sigma_{\rm st}(w)=\Theta f+24nS_1 f
 =\prod_{r\geq1}(1-q^r)^{24n}\,\Theta P,
\quad
P=\frac{f}{\prod_{r\geq1}(1-q^r)^{24n}}.
\tag{33}
\]
Thus the vacuum, stress coordinate law, and scalar Ward normalization all agree with the required formulas.

The map (32) is surjective over a DVR above two or three. In the closed fiber \(c_6^2=c_4^3\). If \(H\) vanishes, then \(c_4=0\), and at an interior point \(f=\Delta^n\ne0\). At the cusp \(c_4\ne0\) and \(f\ne0\). Thus \(f\) and \(H\) have no common zero in the closed fiber. Properness of the compactified elliptic stack, or the same direct characteristic-zero calculation, gives surjectivity over the DVR. The resulting evaluated quotient is the actual line \(\lambda^{12n}\), with no primal torsion and with generic rank one.

Nevertheless
\[
nf\nu=n\Delta^n\nu\ne0,
\qquad
nf^2\nu=n\Delta^{2n}\nu\ne0.
\tag{34}
\]
This model also has the integral \(\Delta^n\)-horizontal connection and all Koszul homotopies above. It is a countermodel to deductions from the listed stress and differential data alone. It is not a VOA and does not supply its full OPE, holomorphic module category, or physical sewing. Those missing structures are exactly where a stronger relation must enter.

An arithmetic advance must produce an actual relation that kills the selected evaluated class. In a Čech/current model this means explicit integral local corrections and Ward chains whose total boundary is the relevant one-copy cocycle \(nr_{ij}v\), or a weaker source relation whose evaluation kills precisely \(nr_{ij}f_V\) or \(nr_{ij}f_V^2\). Such a statement must retain all nonvacuum module channels; finite observations of the vacuum representation are insufficient.

There is now a concrete OPE interface for the square class. The [selected multiplicative construction](holomorphic-zhu-multiplicative-boundary.md#a-finite-selected-multiplicative-comparison-that-would-suffice) retains the full physical coevaluation and all descendants and produces
\[
\mathscr E_n=(\ell^2-n\ell)\omega,\qquad
\ell=\frac{nD}{12}.
\tag{35}
\]
Using the original normalization \(B(\omega,\omega)=12n\), its actual conformal pairing is
\[
B(\mathscr E_n,\omega)
=\frac{n^3D^2}{12}-n^3D.
\tag{36}
\]
At three, when \(n\) is a unit, integrality of this one complete contraction is therefore equivalent to the square obstruction (24). It is enough to establish dual integrality for this marked contraction; no universal perfect pairing or integral extraction of every path is needed. The stronger primal conclusion \(\mathscr E_n\in S_2\) gives the monic relation that forces \(\ell\in R\).

Path composition and idempotence alone do not establish either integrality statement. The new Koszul construction does not add it: it computes the same square Bockstein while leaving the physical contraction untouched. This identifies a precise nonformal relation that could improve the arithmetic conclusion.

## A cofinite residual source with the original evaluator

The [restricted conformal-tail construction](restricted-conformal-tail.md) supplies genuine additional states, rather than another scalar operator model. Let \(k=R/\pi R\), with residue characteristic \(p=2\) or \(3\), and put \(S_0=S\otimes_Rk\). Its states
\[
C_2=(L_{-2}^2-L_{-4})1,\qquad
C_3=L_{-2}^3 1
\tag{37}
\]
are central in the residual vertex algebra. The cited construction proves that \(C_p\) is primary for the full formal-coordinate group, of weight \(2p\), and that its full \(C_2\) class is \(z^p\), \(z=[\omega]\). Its vanishing is not asserted.

For \(M\geq1\), let \(a=C_p^{(-1)M}\), of weight \(d=2pM\), and let
\[
I_M=\operatorname{span}_k\{a_{-s}u:s\geq1,\ u\in S_0\},
\qquad Q_M=S_0/I_M.
\tag{38}
\]
This is the actual homogeneous, Hasse-stable, full-coordinate-stable vertex ideal constructed there. All its grades are at least \(d\), and
\[
Q_M/C_2^{\rm full}(Q_M)
 =\bigl(S_0/C_2^{\rm full}(S_0)\bigr)/(z^{pM})
\tag{39}
\]
is finite-dimensional. If the original finite-over-\(k[z]\) spanning set has size \(s\), its dimension is at most \(pMs\). Arbitrarily many prescribed low state grades can therefore be preserved by choosing \(M\) large.

The original graded trace annihilates the **whole** ideal \(I_M\). Here is a direct proof. For \(u\) of weight \(h\), centrality and the full Hasse normal-product identity give
\[
o(a_{-s}u)
=\sum_{r\geq s-1}\binom r{s-1}
a_{-r-1}u_{h+d+r-1}.
\tag{40}
\]
At each energy the sum is finite. The two displayed mode factors commute. Their energy shifts are \(d+r\) and \(-(d+r)\). If \(T_r(q)\) is the graded trace of their product on the original graded module \(S_0\), cyclicity between the corresponding finite-dimensional grades gives
\[
T_r(q)=q^{d+r}T_r(q).
\tag{41}
\]
Since \(d+r>0\), the series \(1-q^{d+r}\) is a unit, and \(T_r=0\). Consequently
\[
\boxed{\quad
\mathsf Z_{S_0}(I_M;q)=0.
\quad}
\tag{42}
\]
No division by \(p\) and no assertion about a simple special fiber is used.

Keep the original full outgoing current algebra \(\mathfrak l_{S_0}\). The short exact sequence of genuine insertion modules
\[
0\longrightarrow I_M\longrightarrow S_0
\longrightarrow Q_M\longrightarrow0
\tag{43}
\]
gives the actual derived current triangle
\[
\mathsf C_{\mathfrak l_{S_0}}(I_M)
\longrightarrow
\mathsf C_{\mathfrak l_{S_0}}(S_0)
\longrightarrow
\mathsf C_{\mathfrak l_{S_0}}(Q_M)
\longrightarrow.
\tag{44}
\]
It can be formed with a free right \(U(\mathfrak l_{S_0})\)-resolution; no flatness of a current envelope is required. Equations (40)–(42) and the original Ward identities give an actual evaluator on the third term:
\[
\boxed{\quad
\overline{\mathsf Z}:
\mathsf C_{\mathfrak l_{S_0}}(Q_M)
\longrightarrow k[[q]],
\qquad
\overline{\mathsf Z}([1])=P(q)\bmod\pi.
\quad}
\tag{45}
\]
Thus the original character is retained as an evaluated vacuum of a genuine residual source with finite full \(C_2\). It is **not** asserted to be the graded character of \(Q_M\). No quotient dual propagator, replacement of the original physical pairing, or identification of higher current homology for \(\mathfrak l_{S_0}\) with that for \(Q_M\) is made.

Full coordinate stability globalizes (43)–(44). The accepted primal evaluator vanishes on this ideal globally: each finite state filtration is a vector bundle over the residue-field elliptic stack, and (42), together with the vector-bundle \(q\)-expansion principle, makes the corresponding morphism to the Hodge line zero. Hence (45) has the same global Hodge interpretation as the original primal evaluator.

The weight-two mark survives whenever \(2pM>2\), as it does here. Its selected evaluated Bockstein remains the reduction of (21), and its one-copy square remains the reduction of (23). The quotient does not lift to an integral cofinite seed, and at two it supplies no automatic lift from characteristic two to modulus four. The source may retain additional special-fiber channels. This is a genuine full-current simplification, but finite residual cofiniteness and centrality alone do not make the selected class vanish.

No selected vanishing boundary is constructed here. The technical central cancellation and its possible Tor are explicit, and the new residual quotient retains the actual evaluator while removing a conformal \(C_2\) tail. The remaining question is a marked integral holomorphic/OPE relation on that source.
