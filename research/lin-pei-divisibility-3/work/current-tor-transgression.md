# Full-current transgression of the separating coefficient Tor

Thirteenth-batch author derivation, 2026-10-28; awaiting independent review. The original coefficient-Tor edge has a left inverse after taking the complete integral outgoing-current complex and deriving its reduction. Its marked current class cannot be removed by a higher-current transgression unless it was already an actual boundary in the original relative-current complex. The proof below gives the cone cycle and the positive-sign Bockstein explicitly.

The ordinary reduced-current two-extension has its own concrete degree-two lifting test. It must be distinguished from that original derived target. Actual supersingular current rows retain vacuum terms in their lifts, and the completed divided-center comparison identifies the remaining class with a specified current-normalizer defect. None of these calculations supplies the missing separating-family primitive.

The [entry](../ENTRY.md) was read in full. The preceding [separating coordinate calculation](separating-coordinate-return.md) is accepted input and is not repeated. The current coefficient is the actual bounded module [\(L_e=S+\frac1{12}I_\omega\)](selected-dual-residue.md), with all original state modes, Hasse relations, and residual channels retained.

## The actual coefficient sequence

Work at three. Let \(\mathcal A\) be a finite integral parameter chart for the separating family, flat over the arithmetic DVR \(R\), and put \(\mathcal B=\mathcal A/3\mathcal A\). The current construction uses the retained smooth markings and the actual nodal frame. Write \(\Gamma\) for its full outgoing-current envelope and \(\bar\Gamma\) for the genuine reduced envelope. On the retained affine complement, raw state sections base-change and every finite full-Hasse relation lifts coefficientwise. The ordinary relation cokernel therefore gives \(\bar\Gamma=\Gamma/3\Gamma\). This does not make \(\Gamma\) flat over the coefficient ring; the derived algebra is retained below.

Since four is a unit,
\[
L_e=S+\frac13I_\omega,\qquad E_e=L_e/S,\qquad3E_e=0.
\]
The actual coefficient map
\[
\theta:E_e\longrightarrow\bar S=S/3S,
\qquad [v]\longmapsto3v\pmod{3S}
\]
identifies \(E_e\) with
\[
J=(I_\omega+3S)/3S.
\tag{1}
\]
In particular,
\[
\eta_\omega=[\omega/3]\longmapsto\bar\omega,
\qquad
\eta_A=[A/3]\longmapsto\bar A,
\qquad A=L_{-2}^2\mathbf1.
\tag{2}
\]
All unaffected insertion factors may be tensored into these formulas; their actual diagonal outgoing-current action is retained.

Put \(\bar L=L_e/3L_e\) and \(C=\bar S/J\). There are two exact sequences of actual \(\bar\Gamma\)-modules:
\[
0\longrightarrow J\xrightarrow{\iota}\bar S\longrightarrow C\longrightarrow0,
\tag{3}
\]
\[
0\longrightarrow C\longrightarrow\bar L\xrightarrow{\rho}J\longrightarrow0.
\tag{4}
\]
Here \(\rho(\bar v)=3v\bmod3S\). The image of \(\bar S\to\bar L\) is \(C\), not \(\bar S\). Their splice is the actual coefficient complex
\[
K=[\bar S\xrightarrow{i}\bar L],
\qquad H_1(K)=J,\quad H_0(K)=J,
\tag{5}
\]
with \(\bar S\) in homological degree one. The two occurrences of \(J\) are kept separate.

## An ordinary reduced comparison

Choose a free right \(\bar\Gamma\)-resolution \(P_\bullet\to\mathcal B\) of the actual augmentation module. A concrete beginning takes \(P_0=\bar\Gamma\), a free generator \([x]\) for every specified generator of its augmentation ideal, and
\[
d_1([x]u)=xu.
\tag{6}
\]
Take free generators in \(P_2\) for every actual relation in \(\ker d_1\), and continue by free modules on all successive kernels. Thus the presentation retains scalar relations, the full Hasse-relation kernel, Lie relations, and their syzygies. It does not replace this resolution by an ordinary Chevalley complex without its projectivity hypotheses.

For actual outgoing currents \(\xi,\eta\), one of the degree-two generators is the commutator relation
\[
d_2Q_{\xi,\eta}
=[\xi]\eta-[\eta]\xi-[[\xi,\eta]].
\tag{7}
\]
After tensoring with an actual coefficient module \(M\), its differential is the explicit current chain
\[
[\xi]\otimes\eta m-[\eta]\otimes\xi m
-[[\xi,\eta]]\otimes m.
\tag{8}
\]
The actions in (8) are the original residue actions of the full-Hasse current algebra. This ordinary \(\bar\Gamma\)-resolution is not silently substituted for the derived reduction of the original integral current source.

## The exact degree-two edge map

Apply \(P_\bullet\otimes_{\bar\Gamma}-\) to (5). The [double-complex spectral sequence](https://stacks.math.columbia.edu/tag/012X), applied to this explicit free resolution, has only two coefficient-homology rows:
\[
E^2_{a,b}
=\operatorname{Tor}^{\bar\Gamma}_a(\mathcal B,J),
\qquad b=0,1.
\tag{9}
\]
The only possible differential entering the coefficient-Tor edge is
\[
\boxed{
d_2:\operatorname{Tor}^{\bar\Gamma}_2(\mathcal B,J)
\longrightarrow H_0\bigl(P_\bullet\otimes_{\bar\Gamma}J\bigr).
}
\tag{10}
\]
It is the connecting map of (4), followed by the connecting map of (3). Equivalently, it is the action of their spliced two-extension, with its actual coefficient actions.

There is a direct chain formula. Let \(z\in P_2\otimes J\) be a cycle. Choose a lift \(\ell\in P_2\otimes\bar L\). Then \(d\ell\) lies in \(P_1\otimes C\). Choose \(s\in P_1\otimes\bar S\) satisfying
\[
i(s)=d\ell.
\]
Now \(ds\in P_0\otimes J\), and
\[
\boxed{d_2[z]=[ds].}
\tag{11}
\]
With total differential \(d_P+(-1)^a d_K\), the degree-two total chain \(\ell+s\) has differential \(ds\). This fixes the sign in (11).

In particular,
\[
\boxed{
\operatorname{im}d_2\subset
\ker\left(H_0C(J)\longrightarrow H_0C(\bar S)\right).
}
\tag{12}
\]
Thus a nonzero original primal current class of \(A\) prevents this coefficient transgression from killing \(\eta_A\). Conversely, killing its edge class requires actual finite chains \(\ell,s,r\) with
\[
i(s)=d\ell,\qquad
ds=\eta_A+dr,\qquad r\in P_1\otimes J.
\tag{13}
\]
Equations (11)–(13) specify the required full-current relation, rather than declaring that coefficient Tor disappears after coinvariants.

## The first actual supersingular current chain

At the supersingular elliptic boundary use the original marked coordinate \(z=-x/y\), the curve \(y^2=x^3-x\), and
\[
D_E=2y\partial_x+(3x^2-1)\partial_y.
\]
The accepted global field \(xyD_E\) has marked component
\[
xyD_E(z)=-z^{-5}-4z^{-1}-z^3+O(z^7).
\]
Its outgoing stress current \(\Xi\), with the accepted minus sign for a vertical vector field, therefore acts on the original stress state by
\[
\Xi\omega=L_{-6}\omega+4A+(c/2)\mathbf1.
\tag{14}
\]
Every omitted positive mode kills \(\omega\). Hence the actual degree-one chain in \(C(E_e)\) is
\[
\boxed{
d([\Xi]\otimes\eta_\omega)
=\eta_{L_{-6}\omega}+\eta_A.
}
\tag{15}
\]
The equality uses \(3E_e=0\). It relates \(\eta_A\) to a higher descendant; it does not kill either class.

Its lift to \(\bar L\) retains a further coefficient. If \(\ell_X=X/3\bmod3L_e\), then
\[
\boxed{
\Xi\ell_\omega
=\ell_{L_{-6}\omega}+4\ell_A+4n\mathbf1.
}
\tag{16}
\]
The vacuum term \(4n\mathbf1\) belongs to the actual \(C\)-submodule in (4). It is absent from (15) because \(C\) is the kernel of \(\rho\), not because it is zero in \(\bar L\). Any proposed lift in (11) using this row must retain (16).

There is an actual degree-two relation with the same coefficient. Let \(\xi\) be the outgoing current of \(D_E\) and \(\upsilon\) that of \(yD_E\). Modulo three,
\[
[\xi,\upsilon]=-\xi,
\qquad
\upsilon\eta_\omega=\eta_{L_{-4}\omega},
\qquad \xi\eta_\omega=-T\eta_\omega.
\tag{17}
\]
The bracket is the global identity \([D_E,yD_E]=(3x^2-1)D_E\), with the reduced stress central term zero. Choose \(-[\xi]\) as its free degree-one lift; equivalently retain the corresponding linear-relation generator. Then the actual degree-two chain from (7) satisfies
\[
\boxed{
d(Q_{\xi,\upsilon}\otimes\eta_\omega)
=[\xi]\otimes\eta_{L_{-4}\omega}
+[\upsilon]\otimes T\eta_\omega
+[\xi]\otimes\eta_\omega.
}
\tag{18}
\]
Its right side is an actual degree-one cycle. This primitive verifies the stated commutator row; it is not a primitive for \(\eta_A\) or for the chain in (15). In an integral lift the \(3x^2D_E\) row and every specified vacuum-current correction remain among the full relation generators before reduction.

## The original cone edge and its left inverse

Return to the original integral envelope \(\Gamma\). Choose a free right \(\Gamma\)-resolution \(F_\bullet\to\mathcal A\), and put
\[
C_S=F_\bullet\otimes_\Gamma S_{\mathcal A},\qquad
C_L=F_\bullet\otimes_\Gamma(L_e)_{\mathcal A},\qquad
C_E=F_\bullet\otimes_\Gamma(E_e)_{\mathcal A}.
\tag{19}
\]
Every term of \(C_S,C_L\) is a direct sum of the original \(R\)-flat coefficient lattices. Thus
\[
0\longrightarrow C_S\xrightarrow{i}C_L\longrightarrow C_E
\longrightarrow0
\quad\text{is termwise exact},\qquad
3C_E=0\text{ on the nose}.
\tag{20}
\]
These statements require no flatness of \(\Gamma\).

Use the homological cone
\[
D_m=(C_L)_m\oplus(C_S)_{m-1},\qquad
d_D(\ell,s)=(d\ell+i(s),-ds).
\tag{21}
\]
It is an \(R\)-flat complex and maps quasi-isomorphically to \(C_E\) by \((\ell,s)\mapsto\ell\bmod C_S\). Therefore
\[
D/3D\simeq C_E\otimes_R^{\mathbf L}R/3R
\tag{22}
\]
is the original derived current target with its coefficient Tor retained.

The actual coefficient map \(\theta\) gives a strict chain map
\[
j:C_E[1]\longrightarrow D/3D,
\qquad
e\longmapsto(0,\theta(e)).
\tag{23}
\]
Current-linearity makes it descend through all original outgoing-current boundaries. The sign in the shifted complex is the negative of the differential of \(C_E\), in agreement with (21).

The universal-coefficient Bockstein is
\[
\beta:H_1(D/3D)\longrightarrow H_0(D)[3]
\simeq H_0(C_E).
\tag{24}
\]
For \(e=b\bmod S\), the cycle \(j(e)=(0,3b\bmod3S)\) has integral lift \((0,3b)\). Its differential is
\[
d_D(0,3b)=3(b,0).
\]
Dividing this differential by three and applying \(D\to C_E\) gives \([e]\). Hence
\[
\boxed{\beta\circ j=\operatorname{id}_{H_0(C_E)}.}
\tag{25}
\]
The sign is **positive** for (21). In particular,
\[
\boxed{
H_0C_R(E_e)\xrightarrow{\ j\ }
H_1\bigl(C_R(E_e)\otimes_R^{\mathbf L}R/3R\bigr)
\text{ is split injective}.
}
\tag{26}
\]
For the original marks, the cone representatives are
\[
j(\eta_\omega)=(0,\omega),\qquad
j(\eta_A)=(0,A),
\tag{27}
\]
modulo three. Their Bocksteins are the original full-current classes \(\eta_\omega,\eta_A\), respectively.

This proves an actual current-image statement. A coefficient can already be a boundary in \(C_E\), but its surviving original current class cannot subsequently be erased by forgetting coefficient Tor or by a smaller reduced-current model. The same cone calculation is incorporated in the [full-current image record](current-image-tor.md).

## Retaining the nonflat derived algebra

A reduced-algebra description of the same original target uses a semi-free differential graded resolution
\[
\widetilde\Gamma\longrightarrow\Gamma,
\qquad
G=\widetilde\Gamma\otimes_{\mathcal A}\mathcal B
\simeq\Gamma\otimes_{\mathcal A}^{\mathbf L}\mathcal B.
\tag{28}
\]
One construction starts with the free tensor algebra on raw outgoing-current symbols, adds degree-one generators for all linear, full-Hasse, and enveloping relations, and then adds generators for their successive syzygies. All currents retain finite state support. Because the parameter chart is flat over \(R\), multiplication by three is regular in \(\mathcal A\), and
\[
H_0(G)=\bar\Gamma,\qquad H_1(G)=\Gamma[3].
\tag{29}
\]
The second module is not discarded or assumed zero.

Choose a semi-free right \(\widetilde\Gamma\)-resolution of \(\mathcal A\), such as its bar resolution retaining internal relation generators, and reduce it to a semi-free right \(G\)-resolution \(Q\to\mathcal B\). Then the actual reduced source is
\[
\boxed{
\mathcal B\otimes_G^{\mathbf L}
\bigl((E_e)_{\mathcal A}\otimes_{\mathcal A}^{\mathbf L}\mathcal B\bigr).
}
\tag{30}
\]
The coefficient object in parentheses is represented by (5), with its induced \(G\)-action. Derived base change identifies (30) with (22).

For explicit lifting, set \(Q^0=Q\otimes_G\bar\Gamma\). It is a complex of free right \(\bar\Gamma\)-modules, retaining the higher algebra correction, and need not be an ordinary resolution of \(\mathcal B\) over \(\bar\Gamma\). The analogues of (9)–(11) use
\[
E^2_{a,b}=H_a(Q^0\otimes_{\bar\Gamma}J),\qquad b=0,1,
\tag{31}
\]
and \(Q^0\) in the lift equations. Their marked coefficient-edge map is (23). Equation (25) prevents an edge differential in this original model from hitting a nonzero original marked class.

An ordinary \(\bar\Gamma\)-only calculation from (10) therefore needs its full comparison with (30), including (29), before it can be applied to the original source. Although \(3C_E=0\) gives a split description of the underlying derived coefficient reduction, this alone is not a claim of a \(G\)-linear Postnikov splitting. The explicit cone cycle and Bockstein (23)–(25) prove the marked assertion.

## The exact extra chain for a circle witness

Suppose a holomorphic circle witness has first been completed to a **genuine outgoing full-Hasse current** cycle
\[
b\in Q^0_1\otimes_{\bar\Gamma}C.
\tag{32}
\]
Its full elliptic period, descendant, and endpoint correction is part of this hypothesis. An uncorrected local circle row is not substituted for (32).

Let \(b_L\) be the image of \(b\) in \(Q^0_1\otimes\bar L\). The extra degree-two cycle in \(J\) needed for (11) exists exactly when
\[
\boxed{[b_L]=0\text{ in }H_1(\mathcal B\otimes_G^{\mathbf L}\bar L).}
\tag{33}
\]
If \(\ell\in Q^0_2\otimes\bar L\) satisfies \(d\ell=b_L\), then
\[
z=\rho\ell\in Q^0_2\otimes J,
\qquad dz=0,
\tag{34}
\]
and its connecting class through (4) is \([b]\). Conversely the long exact sequence of (4) makes (33) necessary. This specifies an actual degree-two primitive, not equality of a finite set of mode observations.

The obstruction has an explicit original numerator detector. Suppose an integral current lift \(\widetilde b\in(C_S)_1\) has
\[
d\widetilde b=\gamma\in3L_e.
\tag{35}
\]
Its image modulo three is a current cycle in \(C_L/3C_L\). The Bockstein of \(C_L\), followed by the original coefficient quotient, gives
\[
\boxed{
[b_L]\longmapsto[\gamma/3]\in H_0C_R(L_e)
\longmapsto[\gamma/3]\in H_0C_R(E_e).
}
\tag{36}
\]
Every term of \(\gamma\) occurs before this division. In particular, period rows and the vacuum term \(4n\mathbf1\) in (16) cannot be removed. If the last class in (36) is nonzero, no primitive (33) exists. Any degree-two boundary has zero Bockstein.

Thus a mixed-domain circle connecting class is not yet an edge-killing transgression. It must satisfy the additional full-current nullhomology (33), and any use in the original target must respect the left inverse (25).

## The completed divided-center row

The coordinated [selected Tor/current calculation](selected-tor-trace-relation.md#a-genuine-divided-center-transfer) supplies a further actual reduction without assuming that a divided state operator preserves current boundaries. With
\[
D_5=(L_{-2}^3\mathbf1)_5/3,
\qquad B_{\rm Vir}=L_{-4}\mathbf1,
\]
it constructs a specified global-current primitive for \(\eta_B=[B_{\rm Vir}/3]\). Its lift retains the vacuum term \(16n\mathbf1\). It then proves
\[
\boxed{
[\eta_A]=-[\mathcal E_5]\quad\text{in }H_0C_R(E_e),
\qquad
\mathcal E_5=[D_5,\rho(J_{D_E})](2Te).
}
\tag{37}
\]
The exact primitive, its chain sign convention, and the additional marked poles of a global completion are retained in that record. No such completion is inferred from the invertible coefficient block of \(D_5\).

Applying the current-linear cone edge and its left inverse gives the new derived-source consequence
\[
\boxed{j([\eta_A])=-j([\mathcal E_5]),
\qquad
\beta j([\mathcal E_5])=[\mathcal E_5].}
\tag{38}
\]
Thus the same explicitly named normalizer defect survives in the original coefficient-Tor edge whenever its original current class survives. A degree-two argument must supply an actual primitive for this defect, or a separate trace-annihilating comparison retaining its complete marked return; reducing the coefficient block alone cannot do so.

## The surviving-state criterion

Under (1), an exact criterion can be stated with only original states and currents. For \(X\in I_\omega\),
\[
\boxed{
[X/3]=0\text{ in }H_0C_R(E_e)
\quad\Longleftrightarrow\quad
X\in3S+\mathfrak g I_\omega.
}
\tag{39}
\]
Here \(\mathfrak g\) is the genuine full outgoing current algebra, and the right side uses finite sums of its actual residue actions. A successful primitive is therefore a literal relation
\[
X=3s+\sum_i\xi_i u_i,
\qquad s\in S,\quad \xi_i\in\mathfrak g,\quad u_i\in I_\omega.
\tag{40}
\]
The weaker relation \(X\in3S+\mathfrak gS\) only kills its image in the primal current quotient. Its residual connecting obstruction lies in
\[
\frac{(I_\omega+3S)\cap(\mathfrak gS+3S)}
{\mathfrak gI_\omega+3S}.
\tag{41}
\]
This is precisely the distinction between a primitive using arbitrary primal inputs and a primitive in the actual conformal-ideal coefficient.

For the finite separating-family mark, the exact remaining relation is
\[
\boxed{
\alpha z^2A\in3S_{\mathcal A}
+\mathfrak g_{\mathcal A}(I_\omega)_{\mathcal A}.
}
\tag{42}
\]
The split edge applies to this full-family class as well. Nonzero specialization of the unmultiplied boundary class does not decide (42), since normal nilpotents can interact with nonflat current coinvariants. No flatness in the smoothing parameter is assumed.

The new completed result is the explicit split original current edge, its exact comparison with the ordinary reduced \(d_2\), the degree-one/two current chains, and the obstruction (33) to converting a corrected circle cycle into an edge transgression. The selected class has the concrete alternative representative (37). An actual normal-family primitive or a trace-annihilating global completion of that representative remains unproved.
