# Conormal transgression of the selected insertion

The change of current envelope and the change of insertion coefficient have a common connecting operation. For a surjection \(U\to V=U/J\) and an actual coefficient extension \(0\to N\to L\to Q\to0\), with \(JQ=0\), its first map is
\[
\tau_1:(J/J^2)\otimes_VQ\longrightarrow N/JN,
\qquad [j]\otimes q\longmapsto[j\ell],
\]
where \(\ell\) lifts \(q\). Its next map sends an actual multiplication relation \(\sum_i a_ib_i=0\) to the coefficient cycle \(\sum_i a_i\otimes b_i\ell\). These maps use the original noncentral envelope ideal and the original insertion action.

For the selected lattice \(L_e=S+I_\omega/12\), the full integral envelope kernel includes the scalar coefficient modulus as well as ideal currents. Its scalar conormal class gives the original normalized first return, while a scalar-current multiplication relation gives a precise degree-two coherence. Zero action on \(L_e/N_e\) does not identify either connecting map with zero.

These are eleventh-batch author derivations awaiting independent review. The actual current quotient and selected coefficient modules are the inputs from [the own-current comparison](cofinite-current-comparison.md) and [the insertion construction](cofinite-insertion-bockstein.md). The new maps and their balancing proofs are given below. Standard derived tensor and free-resolution facts may be found in [Stacks, Differential Graded Algebra](https://stacks.math.columbia.edu/tag/09JD) and [Stacks, Spectral sequences for Tor](https://stacks.math.columbia.edu/tag/061Y).

## The actual first lift action

Let \(U\to V=U/J\) be a surjection of unital associative rings, and let
\[
0\longrightarrow N\xrightarrow{\iota}L\xrightarrow{\pi}Q
\longrightarrow0
\tag{1}
\]
be an exact sequence of left \(U\)-modules. Assume that the action on \(Q\) factors through \(V\). Thus \(JL\subset N\), while \(L\) and \(N\) need not be \(V\)-modules. Both \(J/J^2\) and \(N/JN\) carry their induced \(V\)-actions, with both actions retained on the former.

For \(q\in Q\), choose any \(\ell\in L\) with \(\pi(\ell)=q\). Define
\[
\boxed{
\tau_1:(J/J^2)\otimes_VQ\longrightarrow N/JN,
\qquad
\tau_1([j]\otimes q)=[j\ell].
}
\tag{2}
\]
This is canonical and left \(V\)-linear. Its full balancing is as follows.

* Replacing \(\ell\) by \(\ell+n\), \(n\in N\), adds \(jn\in JN\).
* Replacing \(j\) by \(j+\sum a_ib_i\), with \(a_i,b_i\in J\), adds \(\sum a_i(b_i\ell)\in JN\), since each \(b_i\ell\) belongs to \(N\).
* For \(u\in U\), the two representatives \((ju)\ell\) and \(j(u\ell)\) are equal. This proves the right \(V\)-balancing, including independence of the lift of \(\bar u\in V\).
* The equality \((uj)\ell=u(j\ell)\) proves left \(V\)-linearity. Changing \(u\) by an element of \(J\) changes the result by \(JN\).

In particular,
\[
\boxed{\operatorname{im}\tau_1=JL/JN\subset N/JN.}
\tag{3}
\]
This is the action before the quotient, not the zero map \(J\otimes_UQ\to Q\).

The intermediate extension
\[
0\longrightarrow N/JN\longrightarrow L/JN\longrightarrow Q
\longrightarrow0
\tag{4}
\]
is naturally an extension of \(U/J^2\)-modules. Its ideal action is exactly (2), since \(J^2L\subset JN\). It is an extension of \(V\)-modules precisely when \(\tau_1=0\). There is always the further quotient extension
\[
0\longrightarrow N/JL\longrightarrow L/JL\longrightarrow Q
\longrightarrow0
\tag{5}
\]
over \(V\). Passing from (4) to (5) kills exactly the image in (3).

## The coefficient connecting map

Tensoring \(0\to J\to U\to V\to0\) with \(Q\) gives the canonical identification
\[
\operatorname{Tor}_1^U(V,Q)
\cong J\otimes_UQ
\cong(J/J^2)\otimes_VQ.
\tag{6}
\]
The first map \(J\otimes_UQ\to U\otimes_UQ\) is zero because \(JQ=0\). The long exact Tor sequence of (1) contains
\[
\begin{aligned}
\operatorname{Tor}_1^U(V,L)
&\longrightarrow(J/J^2)\otimes_VQ
\xrightarrow{\ \partial_1\ }N/JN\\
&\longrightarrow L/JL\longrightarrow Q\longrightarrow0.
\end{aligned}
\tag{7}
\]
With the connecting-map convention \([z]\mapsto[d\widetilde z]\) for a lifted homological cycle, one has
\[
\boxed{\partial_1=\tau_1.}
\tag{8}
\]

For a direct chain proof, take a free right \(U\)-resolution of \(V\) beginning with \(F_0=U\) and a free surjection \(F_1\twoheadrightarrow J\). Lift \(j\) to \(\widetilde j\in F_1\). The cycle \(\widetilde j\otimes q\) lifts to \(\widetilde j\otimes\ell\); its boundary is \(j\ell\in N\). No flatness over a separate coefficient ring enters this computation.

## Compatibility with the current-change triangle

Use cohomological grading, so \(H^{-i}(M\otimes_U^{\mathbf L}N)=\operatorname{Tor}_i^U(M,N)\). Put
\[
\mathcal C=V\otimes_U^{\mathbf L}V,
\qquad
\mathcal E=\operatorname{Fib}(\mathcal C\xrightarrow{\mathrm{mult}}V),
\qquad
D_M=V\otimes_U^{\mathbf L}M.
\tag{9}
\]
The two relevant triangles are
\[
\mathcal E\otimes_V^{\mathbf L}Q
\xrightarrow{\jmath_Q}D_Q\longrightarrow Q\longrightarrow[1]
\tag{10}
\]
and
\[
D_N\longrightarrow D_L\longrightarrow D_Q
\xrightarrow{\delta}D_N[1].
\tag{11}
\]
Their common source defines the canonical operation
\[
\boxed{
\Phi_{N,L,Q}
=\delta\circ\jmath_Q:
\mathcal E\otimes_V^{\mathbf L}Q
\longrightarrow D_N[1].
}
\tag{12}
\]
Its degree \(-1\) map is exactly (2):
\[
H^{-1}(\mathcal E\otimes_V^{\mathbf L}Q)
=(J/J^2)\otimes_VQ
\xrightarrow{\ H^{-1}\Phi\ }H^0(D_N)=N/JN.
\tag{13}
\]
Here the degree-zero map \(D_Q\to Q\) is the identity, so (10) identifies all negative cohomology of the fiber with that of \(D_Q\).

Let \(A\) now denote the fixed right \(V\)-module used for current coinvariants, normally the augmentation coefficient module. Set
\[
C_U(M)=A\otimes_U^{\mathbf L}M,
\qquad
C_V(Q)=A\otimes_V^{\mathbf L}Q,
\qquad
T_Q=A\otimes_V^{\mathbf L}\mathcal E\otimes_V^{\mathbf L}Q.
\tag{14}
\]
Derived associativity sends (12) to
\[
\boxed{
\Phi_A:T_Q\longrightarrow C_U(N)[1].
}
\tag{15}
\]
It is the restriction of the actual coefficient boundary
\(C_U(Q)\to C_U(N)[1]\) along the first arrow of the actual current-change triangle
\[
T_Q\longrightarrow C_U(Q)\longrightarrow C_V(Q)\longrightarrow T_Q[1].
\tag{16}
\]
Thus the square
\[
\begin{array}{ccc}
T_Q&\longrightarrow&C_U(Q)\\
\big\downarrow\Phi_A&&\big\downarrow\delta_A\\
C_U(N)[1]&=&C_U(N)[1]
\end{array}
\tag{17}
\]
commutes in the derived category. All tensors here use the actual rings and valid projective or semi-free resolutions.

On the first correction module, (15) is the explicit map
\[
\boxed{
A\otimes_V(J/J^2)\otimes_VQ
\longrightarrow A\otimes_UN,
\qquad
a\otimes[j]\otimes q\longmapsto a\otimes j\ell.
}
\tag{18}
\]
For a nontrivial right module \(A\), the right action on \(A\) in this formula is retained; it is not replaced by a scalar augmentation.

One necessary compatibility is now concrete. The change-of-rings sequence contains
\[
\operatorname{Tor}_2^V(A,Q)
\longrightarrow A\otimes_V(J/J^2)\otimes_VQ
\longrightarrow\operatorname{Tor}_1^U(A,Q).
\tag{19}
\]
Map (18) vanishes on the image of the first arrow. Indeed, it factors through the second arrow and then through the coefficient connecting map \(\operatorname{Tor}_1^U(A,Q)\to A\otimes_UN\). This is the precise balancing relation imposed by the preceding current transgression.

## The multiplication-kernel action in degree two

Retain the actual bimodule
\[
K_2=\ker\!\left(J\otimes_UJ\xrightarrow{\mathrm{mult}}J\right)
\cong\operatorname{Tor}_2^U(V,V).
\tag{20}
\]
For \(\eta=\sum_i a_i\otimes b_i\in K_2\), one has \(\sum_i a_ib_i=0\). Both outer \(J\)-actions on \(K_2\) vanish. For example,
\[
j\eta
=\sum_i ja_i\otimes b_i
=j\otimes\sum_i a_ib_i=0,
\qquad j\in J,
\tag{21}
\]
and the right action vanishes by the analogous balancing. Thus \(K_2\) is a \(V\)-bimodule without any centrality assumption.

There is a canonical left \(V\)-linear map
\[
\boxed{
\begin{aligned}
\tau_2:K_2\otimes_VQ
&\longrightarrow\operatorname{Tor}_1^U(V,N)
=\ker(J\otimes_UN\longrightarrow N),\\
\left(\sum_i a_i\otimes b_i\right)\otimes q
&\longmapsto\sum_i a_i\otimes b_i\ell.
\end{aligned}
}
\tag{22}
\]
The target multiplication sends the displayed element to \(\sum_i a_ib_i\ell=0\), so it is an actual cycle. Changing the lift by \(n\in N\) adds
\[
\sum_i a_i\otimes b_in
=\left(\sum_i a_ib_i\right)\otimes n=0
\quad\text{in }J\otimes_UN.
\tag{23}
\]
The balancing relation \((au)\otimes b=a\otimes(ub)\) is preserved by (22), and right \(V\)-balancing follows from using \(u\ell\) as a lift of \(\bar u q\). The left \(J\)-action on the target cycle is zero by the same calculation as (21), now using \(\sum_i a_i(b_i\ell)=0\). This proves every required independence directly.

The map (22) is the degree-two part of (12), restricted along the natural edge
\[
\varepsilon_2:K_2\otimes_VQ\longrightarrow
\operatorname{Tor}_2^U(V,Q):
\qquad
\boxed{\tau_2=\partial_2\circ\varepsilon_2.}
\tag{24}
\]
For an explicit resolution construction of \(\varepsilon_2\), choose a free right \(U\)-module \(F\twoheadrightarrow J\), with kernel \(Z\), and lifts \(\widetilde a_i\in F\) of the \(a_i\). Then
\[
t=\sum_i\widetilde a_ib_i\in Z,
\qquad
t\otimes q\in\ker(Z\otimes_UQ\to F\otimes_UQ).
\tag{25}
\]
The latter kernel is \(\operatorname{Tor}_1^U(J,Q)=\operatorname{Tor}_2^U(V,Q)\). Replacing a lift changes \(t\otimes q\) by \(\sum_i z_ib_i\otimes q=0\), since \(JQ=0\). Completing \(F\to U\to V\) to a free resolution and lifting \(q\) to \(\ell\) gives boundary \(\sum_i\widetilde a_i\otimes b_i\ell\). Under the target identification in (22), this is exactly the displayed formula.

The edge (24) is not asserted to be an isomorphism. The first two cohomology layers of \(\mathcal E\) give the exact sequence
\[
\operatorname{Tor}_2^V(J/J^2,Q)
\longrightarrow K_2\otimes_VQ
\xrightarrow{\varepsilon_2}\operatorname{Tor}_2^U(V,Q)
\longrightarrow\operatorname{Tor}_1^V(J/J^2,Q)
\longrightarrow0.
\tag{26}
\]
The first map is the Postnikov differential of the actual derived bimodule. In particular, (22) kills its image. Formula (26) retains the additional tensor relation layer; the multiplication kernel alone need not exhaust the degree-two correction.

## The selected integral coefficient extension

Let \(R\) be the original characteristic-zero DVR, let \(\mu\in R\) be the coefficient modulus of the actual cofinite quotient, and write
\[
J_{\rm state}
=\{s\in S:s\bmod\mu S\in I_{\mu,M}\},
\qquad
B=S/J_{\rm state},
\qquad A=R/\mu R.
\tag{27}
\]
The ideal is full-coordinate and Hasse stable and contains \(\mu S\). Define
\[
I=I_\omega,
\qquad
L_e=S+\frac1{12}I,
\qquad
N_e=J_{\rm state}+\frac1{12}(J_{\rm state}\cap I),
\qquad
Q_e=L_e/N_e.
\tag{28}
\]
Every state mode of \(J_{\rm state}\) sends \(L_e\) into \(N_e\): it sends \(S\) into \(J_{\rm state}\), and sends \(I/12\) into \((J_{\rm state}\cap I)/12\). Also \(\mu L_e\subset N_e\). Therefore \(Q_e\) is the actual \(B\)-module from the insertion construction.

For the literal extension
\[
0\longrightarrow N_e\longrightarrow L_e\longrightarrow Q_e
\longrightarrow0,
\tag{29}
\]
use the integral current envelope: \(L_e\) and \(N_e\) are torsion-free \(R\)-lattices and are not modules over an envelope with \(\mu=0\). Let
\[
\mathfrak g_R\twoheadrightarrow\mathfrak h_A,
\qquad
\mathfrak k=\ker(\mathfrak g_R\to\mathfrak h_A),
\qquad
U=U_R(\mathfrak g_R),
\qquad
V=U_A(\mathfrak h_A).
\tag{30}
\]
Here the current map is the actual raw-current and full-Hasse quotient map. The same exact raw presentation used in the own-current comparison gives
\[
\mathfrak k
=\frac{W(J_{\rm state})+N(S)}{N(S)}
\cong
\frac{W(J_{\rm state})}{W(J_{\rm state})\cap N(S)}.
\tag{31}
\]
Thus ideal currents are taken modulo the extra relations inherited from the original full Hasse presentation. The notation \(N(S)\) in (31) denotes the raw Hasse-relation submodule, not the insertion lattice \(N_e\).

The actual associative kernel in this integral comparison is
\[
\boxed{
\mathfrak J=\ker(U\to V)
=\mu U+U\,\operatorname{im}(\mathfrak k\to U)\,U.
}
\tag{32}
\]
The scalar summand is necessary: quotienting an enveloping algebra by a Lie kernel alone does not impose \(\mu\mathbf1=0\). Formula (32) follows from the universal property, with no PBW or flatness hypothesis. It is distinct from the reduced current ideal
\(\ker(U_A(\mathfrak g_A)\to U_A(\mathfrak h_A))\). That reduced ideal may be used after making the coefficient reduction genuinely derived, or after replacing (29) by its actual reduced coefficient diagram; it cannot act on the torsion-free terms of (29) by an underived identification.

This distinction has an exact derived comparison. Put \(\Gamma=U/\mu U\), so the map factors as \(U\to\Gamma\to V\). In the accepted raw base-change model, \(\Gamma\) is the reduced original current envelope \(U_A(\mathfrak g_A)\). For any two of these rings write
\[
\mathcal E_{X,Y}
=\operatorname{Fib}(Y\otimes_X^{\mathbf L}Y\to Y).
\]
The composite multiplication maps
\[
V\otimes_U^{\mathbf L}V
\longrightarrow V\otimes_\Gamma^{\mathbf L}V
\longrightarrow V
\]
give the canonical transitivity triangle
\[
\boxed{
V\otimes_\Gamma^{\mathbf L}\mathcal E_{U,\Gamma}
\otimes_\Gamma^{\mathbf L}V
\longrightarrow\mathcal E_{U,V}
\longrightarrow\mathcal E_{\Gamma,V}
\longrightarrow[1].
}
\tag{32a}
\]
The last fiber is exactly the earlier change from reduced original currents to own currents. The first fiber retains coefficient reduction, including any envelope torsion. The scalar class \([\mu]\) maps from that first correction; it is not a new generator asserted to lie in the reduced current ideal.

For the literal integral extension, the outer right module in (14) is \(A=R/\mu R\). Thus \(A\otimes_U^{\mathbf L}L_e\) is the derived reduction of the original integral current source, not its underived replacement. Tensoring (32a) with \(A\) and \(Q_e\) keeps both corrections in the same diagram. The normalized scalar return below is located in the coefficient-reduction part of this diagram; the pure current contribution remains available through the last fiber.

Every term in (32) takes \(L_e\) into \(N_e\), so (2) now gives
\[
\boxed{
\tau_{e,1}:(\mathfrak J/\mathfrak J^2)\otimes_VQ_e
\longrightarrow N_e/\mathfrak JN_e.
}
\tag{33}
\]
For a genuine ideal current \(\xi\in\mathfrak k\), the formula on the retained state lift \(\ell=s+i/12\) is
\[
\tau_{e,1}([\xi]\otimes[\ell])
=\left[\rho(\xi)s+\frac1{12}\rho(\xi)i\right].
\tag{34}
\]
The two terms lie respectively in \(J_{\rm state}\) and \((J_{\rm state}\cap I)/12\). Locally, \(\rho(\xi)\) is the actual finite residue sum of state modes with its original current coefficient. A raw Hasse relation acts as zero on this module, so (34) respects the full kernel in (31), including its extra Hasse syzygy. For an envelope word,
\[
\tau_{e,1}([u\xi v]\otimes q)
=\bar u\,\tau_{e,1}([\xi]\otimes\bar vq).
\tag{35}
\]
This retains the two noncentral envelope actions.

## The scalar-current degree-two coherence

The scalar \(\mu\) is central in \(U\) and belongs to \(\mathfrak J\). Hence every \(\xi\in\mathfrak J\) defines the actual multiplication-kernel element
\[
\eta_{\mu,\xi}
=\mu\otimes\xi-\xi\otimes\mu
\in\ker(\mathfrak J\otimes_U\mathfrak J\to\mathfrak J).
\tag{36}
\]
It is not assumed to vanish in this tensor product. It does vanish when \(\xi\in\mu U\), by the tensor balancing; for a general ideal current the construction retains its actual class.

Applying (22) to the selected extension gives
\[
\boxed{
\tau_{e,2}(\eta_{\mu,\xi}\otimes[\ell])
=\mu\otimes\rho(\xi)\ell-\xi\otimes\mu\ell
\in\operatorname{Tor}_1^U(V,N_e).
}
\tag{37}
\]
Both coefficient entries lie in \(N_e\), and their multiplication boundary is
\(\mu\rho(\xi)\ell-\rho(\xi)\mu\ell=0\). This is a chain-level coherence between the current lift action and the coefficient Bockstein. Replacing either coefficient entry by zero because \(\mathfrak JQ_e=0\) would discard the cycle itself.

More generally, every actual relation \(\sum_i a_ib_i=0\) in the full kernel (32) gives
\[
\sum_i a_i\otimes
\left(b_is+\frac1{12}b_ii\right)
\in\ker(\mathfrak J\otimes_UN_e\to N_e).
\tag{38}
\]
All higher envelope correction terms still belong to (12) and (15). Formula (37) provides a concrete degree-two input; it is not a claim that this one family generates the entire multiplication kernel.

## The normalized return before quotient

The scalar conormal insertion is particularly explicit:
\[
\boxed{
\tau_{e,1}([\mu]\otimes[\ell])=[\mu\ell]
\in N_e/\mathfrak JN_e.
}
\tag{39}
\]
Its ordinary action on \(Q_e\) is zero. Before taking the target quotient, dividing the actual coefficient \(\mu\ell\) by \(\mu\) returns \(\ell\). This is the precise place where the original normalization is retained.

There is a necessary descent condition for evaluating that return. Suppose \(\sigma\) is the original Ward evaluator on \(L_e\), with values in its original fractional scalar target, and suppose
\[
\sigma(N_e)\subset R[[q]].
\tag{40}
\]
For the one-selected-insertion evaluator, the actual ideal trace estimate is
\(\sigma(N_e)\subset(\mu/12)R[[q]]\), so (40) holds at the precisions with \(\mu/12\in R\). Define
\[
\lambda_N(n)=\frac{\sigma(n)}\mu\pmod{R[[q]]}.
\tag{41}
\]
The original raw evaluator still uses its established precision, such as \(\mu=16\) for one selected insertion modulo four. Condition (40) alone concerns the relative fractional target and does not replace that precision or restore a primal vacuum lost at a smaller modulus.

The Ward property kills every summand of \(U\mathfrak kU\cdot N_e\) under \(\sigma\); scalar multiplication gives
\(\lambda_N(\mu n)=\sigma(n)=0\bmod R[[q]]\). Therefore (41) kills \(\mathfrak JN_e\) and descends to the augmentation coinvariants of \(N_e/\mathfrak JN_e\). This is a property of the original evaluator and the actual kernel (32), not of an arbitrary linear functional.

Composing (39) with this descended functional gives
\[
\boxed{
\lambda_N\tau_{e,1}([\mu]\otimes[\ell])
=\sigma(\ell)\pmod{R[[q]]}.
}
\tag{42}
\]
In the original Tate energy normalization, \(e=\omega/12\) has zero mode \(L_0/12\). With \(D=\dim V_n\), its retained critical observation is therefore
\[
[q^n]\,\lambda_N\tau_{e,1}([\mu]\otimes[e])
=\frac{nD}{12}\pmod R.
\tag{43}
\]
The sign is the positive connecting convention fixed in (8). Equation (43) is a new map realizing the previously computed selected return; it is not a vanishing statement.

For a pure outgoing ideal-current row, the complete Ward evaluation of (34) is zero already before dividing by \(\mu\). An isolated state mode, a paired endpoint, or a selected critical matrix entry need not have that property. Such observations must be supplied with their actual endpoint correction before being treated as a functional on (18). This distinction prevents a mode-level first return from being mistaken for a complete outgoing Ward relation.

There is also an evaluated degree-two map retaining a genuine current conormal factor. Work locally in the original trace trivialization and set
\[
T=\frac{(1/12)R[[q]]}{R[[q]]},
\]
with trivial current action. The assumptions above make \(T\) an \(A\)-module, make (41) a \(U\)-linear map \(N_e\to T\), and make
\[
\bar\sigma:Q_e\longrightarrow T,\qquad
[\ell]\longmapsto\sigma(\ell)\bmod R[[q]]
\]
a \(V\)-linear map. Write \(\epsilon:U\to R\) for the actual integral current augmentation. Equation (32) gives the well-defined bimodule functional
\[
d_\mu:\mathfrak J/\mathfrak J^2\longrightarrow A,
\qquad
d_\mu([j])=\frac{\epsilon(j)}\mu\bmod\mu.
\tag{43a}
\]
Here \(A\) carries the two augmentation actions. Indeed, \(\epsilon(\mathfrak J)\subset\mu R\), while \(\epsilon(\mathfrak J^2)\subset\mu^2R\). The evaluated first action is therefore
\[
\lambda_N\tau_{e,1}([j]\otimes q)
=d_\mu([j])\,\bar\sigma(q).
\tag{43b}
\]
This formula locates the complete one-point return in the scalar component while retaining the unevaluated current map (34).

Apply the coefficient map \(\lambda_N:N_e\to T\) to the target of (22). Since \(\mathfrak JT=0\), its target is
\[
\operatorname{Tor}_1^U(V,T)
=(\mathfrak J/\mathfrak J^2)\otimes_VT.
\]
For an actual multiplication relation, the resulting map is
\[
\boxed{
\left(\sum_i a_i\otimes b_i\right)\otimes q
\longmapsto
\sum_i[a_i]\otimes d_\mu([b_i])\,\bar\sigma(q).
}
\tag{43c}
\]
All balancing in (43c) is inherited from the proven coefficient cycle (22); it is not a separately imposed bilinear operation.

For a pure ideal current \(\xi\), one has \(\epsilon(\xi)=0\), while \(d_\mu([\mu])=1\). Thus the scalar-current class has the exact image
\[
\boxed{
\eta_{\mu,\xi}\otimes q
\longmapsto-[\xi]\otimes\bar\sigma(q)
\quad\text{in }(\mathfrak J/\mathfrak J^2)\otimes_VT.
}
\tag{43d}
\]
At the selected insertion, \(\bar\sigma([e])\) is the residue whose critical energy observation is (43). This gives a concrete coupling between that residue and the genuine current conormal. It does not assert that \(\eta_{\mu,\xi}\), its coefficient transgression, or its image (43d) is zero. A proposed nullhomology of the degree-two source would have to account for this image.

On any prescribed finite set of low source and target grades, the state-ideal action has an additional literal form. If the cofinite cutoff is above those grades, then an ideal-state mode \(x:S_h\to S_k\) has
\[
\rho(x)_{kh}=\mu T_{x,kh},
\qquad T_{x,kh}:S_h\to S_k\text{ integral}.
\tag{44}
\]
Thus its zero action after coefficient reduction has a potentially nonzero first return \(T_{x,kh}\). On \(L_e\), the same calculation retains the displayed factor \(1/12\) on an ideal input. Equation (44) is asserted for the actual retained blocks only. It does not identify the full submodule \((\mathfrak JN_e)_k\) with \(\mu(N_e)_k\): high intermediate states and full current relations remain in that submodule.

## The resulting current interface

For the selected quotient \(Q_e\), maps (33), (37) and (38) are the first two explicit components of
\[
\boxed{
A\otimes_V^{\mathbf L}\mathcal E\otimes_V^{\mathbf L}Q_e
\longrightarrow A\otimes_U^{\mathbf L}N_e[1].
}
\tag{45}
\]
They retain the state ideal, its Hasse relation kernel, both envelope actions, the scalar modulus, and the original fractional insertion. Any proposed filling obtained by changing to the cofinite quotient's own current algebra has to pass through this operation and its degree-two coherence.

The scalar class (39) evaluates to the original marked return, while the pure ideal-current part requires the actual full Ward or OPE evaluation. No relation killing the class in (43) is established here. The maps now specify the coefficient cycle that such a relation must produce, rather than inferring it from the zero action on \(Q_e\).
