# Marked defect characteristic

Research date: 2026-10-23. Status: the physical midpoint gives an actual marked vertex-extension class, and its OPE defect maps to a relative Hochschild chain whose connecting class is the previously constructed colored torsion class. Under the exact fractional-cochain integrality condition, the cubic linking tensor evaluates that same class with coefficient one. The fractional third leg has a concrete torsion-vacuum module extension. Neither a negative-cyclic comparison nor the required holomorphic vanishing is proved.

The [entry](../ENTRY.md) was reread in full. The [finite marked cyclic vertex algebra](discriminant-sewing-invariant.md#a-finite-marked-cyclic-subquotient), [canonical overorder](module-multiplication-descent.md), and [actual colored row order](colored-sewing-composition.md#the-midpoint-row-filtration) are accepted inputs. This note develops a new comparison from actual fields; it does not define a new invariant by prescribing the numerical value \(n\dim V_n/12\).

## The actual marked extension

Use the coefficient DVR \(S\), fraction field \(F\), uniformizer \(t\), and actual lattices

\[
 A=\mathcal A(L)\subseteq L=L^\#\subseteq U=A^\#,
 \qquad U=\operatorname{span}_S Y(L)L.
 \tag{1}
\]

Put \(H=L/A\), \(K=U/L\). Their perfect linking pairing and full mode defect are

\[
 \lambda:K_h\times H_h\longrightarrow F/S,\qquad
 \mu_m:H_a\otimes H_b\longrightarrow K_{a+b-m-1},
 \tag{2}
\]

\[
 \lambda(X+L,w+A)=B(X,w)\bmod S,\qquad
 \mu_m(u+A,v+A)=u_mv+L.
 \tag{3}
\]

Every mode is retained, including negative modes. The images of \(\mu\) span \(K\). The actual cubic tensor is

\[
 \beta_m(x,y,z)=\lambda(\mu_m(x,y),z).
 \tag{4}
\]

The earlier finite construction, for a chosen \(e\geq1\), gives an actual vertex algebra with perfect invariant linking form

\[
 E=E_e^{\mathrm{cyc}}
   =\bar A\oplus H_e\oplus K_e\oplus J_e,
 \quad
 \bar A=A/C_e,\quad H_e=H[t^e],\quad
 K_e=K/t^eK,\quad J_e=J[t^e].
 \tag{5}
\]

The four summands are filtration degrees zero through three. Write \(P_3\) for its invariant form, valued naturally in \((F/S)[t^e]\). Its only nonzero pairings have total filtration degree three. In particular, \(H_e\) and \(K_e\) pair perfectly.

The submodule

\[
 \mathcal N=K_e\oplus J_e
 \tag{6}
\]

is a square-zero vertex ideal: every mode product of two elements of \(\mathcal N\) vanishes. The quotient is the actual semidirect vertex algebra

\[
 \mathcal B=E/\mathcal N=\bar A\ltimes H_e,\qquad
 Y(H_e)H_e=0\quad\text{in }\mathcal B.
 \tag{7}
\]

The physical section \(s:\mathcal B\to E\) has image \(\bar A\oplus H_e\). It preserves the coefficient-module decomposition, grading, vacuum, and supplied divided coordinate operators, but is not generally a vertex homomorphism. Its defect is

\[
 f_m(b,c)=s(b)_m s(c)-s(b_mc)\in\mathcal N.
 \tag{8}
\]

The only nonzero component of (8) is

\[
 \boxed{f_m(x,y)=\mu_m(x,y)\in K_e\qquad(x,y\in H_e).}
 \tag{9}
\]

Thus (8) is determined by the original OPE with coefficient one.

## A normalized relative vertex-extension class

There is an explicit integral extension complex sufficient for this construction. A degree-one cochain is a graded linear map \(\phi:\mathcal B\to\mathcal N\), zero on \(\bar A\) and commuting with the retained divided translations. Its section-change differential is

\[
 (\delta\phi)_m(b,c)
 =b_m\phi(c)+\phi(b)_mc-\phi(b_mc).
 \tag{10}
\]

The two actions in this formula are the actual left and opposite \(\mathcal B\)-actions on \(\mathcal N\). They are well-defined because \(\mathcal N^2=0\).

A degree-two cochain is a truncated family of bilinear modes satisfying vacuum normalization, skew symmetry, and divided-translation covariance. For example,

\[
 f_m(\mathbf1,b)=f_m(b,\mathbf1)=0,\qquad
 f_m(b,c)=\sum_{j\geq0}(-1)^{m+j+1}T^{(j)}f_{m+j}(c,b),
 \tag{11}
\]

\[
 f_m(T^{(j)}b,c)=(-1)^j\binom mj f_{m-j}(b,c).
 \tag{12}
\]

The cocycle condition is the linearized Borcherds identity:

\[
\begin{aligned}
&\sum_{i\geq0}\binom mi
 \left[
 f_{m+k-i}(b_{n+i}c,d)+f_{n+i}(b,c)_{m+k-i}d
 \right]\\
&=\sum_{i\geq0}(-1)^i\binom ni
 \left[
 f_{m+n-i}(b,c_{k+i}d)
 +b_{m+n-i}f_{k+i}(c,d)\right.\\
&\hspace{40mm}\left.
 -(-1)^n f_{n+k-i}(c,b_{m+i}d)
 -(-1)^n c_{n+k-i}f_{m+i}(b,d)
 \right].
\end{aligned}
\tag{13}
\]

Expanding actual Jacobi in \(E=\mathcal B\oplus\mathcal N\) proves (13). The identity is linear because products with two \(\mathcal N\)-inputs vanish. Changing a section gives (10), so (10) automatically satisfies (13). These formulas define the quotient of normalized cocycles by section-change coboundaries, denoted \(\mathsf{Ext}_{\mathrm{mark}}^2(\mathcal B,\mathcal N;\bar A)\) here. This notation means the displayed split-module vertex-extension complex; it is not an assertion that an unspecified associative or chiral cohomology theory agrees with it.

The actual class has the exact detection property

\[
 \boxed{
 [f]=0
 \iff\mu|_{H_e\otimes H_e}=0\text{ in }K_e
 \iff\beta|_{H_e^{\otimes3}}=0
 \iff s(\mathcal B)\text{ is a vertex subalgebra}.
 }
 \tag{14}
\]

Indeed, for \(x,y\in H_e\), their product in \(\mathcal B\) is zero. The two remaining terms of \((\delta\phi)_m(x,y)\) lie in \(J_e\): \(H_e\) acts on \(K_e\) into \(J_e\), and acts on \(J_e\) by zero. Hence the \(K_e\)-component \(\mu_m\) is unchanged by every allowed section change. Conversely \(\mu=0\) makes the original \(f\) zero. Perfect \(H_e\)-\(K_e\) duality proves the middle equivalence.

The cyclic representative is precisely

\[
 P_3(f_m(x,y),z)=\beta_m(x,y,z).
 \tag{15}
\]

It is section-independent because the change lies in \(J_e\), which pairs trivially with \(H_e\). This is a marked characteristic of the actual extension. The alternative closed Lagrangian \(\bar A\oplus K_e\) is not a section of \(E\to\mathcal B\), since its projection contains no \(H_e\)-summand. Its existence therefore does not trivialize (14).

No averaging over three slots, division by \(6\), or division by \(12\) occurs. Pairing a vertex-extension cocycle with a third input also does not, by itself, identify it with a cyclic or chiral homology class.

## The OPE defect supplies a relative bar chain

Fix a critical grade \(n>0\), let \(P=A_n\), and assume its rank \(d_n\) is positive. The form identifies

\[
 U_n=P^\vee,\qquad
 Q_L=B(L_n,-)|_P\subseteq P^\vee,\qquad
 P^\vee/Q_L=K_n.
 \tag{16}
\]

In the first equality, \(U_n\) is identified with its image under the pairing, rather than being equated to the abstract dual without that identification.

Keep the actual creation columns \(P\), the object identities, and respectively the midpoint or full dual annihilation rows:

\[
 T_L=P\otimes_SQ_L,\qquad
 \Lambda_L=
 \begin{pmatrix}
 S&Q_L\\
 P&S1_P+T_L
 \end{pmatrix}
 \subseteq
 \Lambda_U=
 \begin{pmatrix}
 S&P^\vee\\
 P&\operatorname{End}_S(P)
 \end{pmatrix}.
 \tag{17}
\]

These are the actual selected orders of the earlier colored construction. For \(p\in P\) and \(X\in U_n\), denote their column and row by \(C_p\) and \(A_X\). Thus \(C_pA_X=p\otimes B(X,-)\) in the \(P\)-corner and \(A_XC_p=B(X,p)\) in the vacuum corner.

Use the unnormalized Hochschild chains \(C_\bullet(\Lambda)\), with \(b(x|y)=xy-yx\), and the quotient complex

\[
 C_\bullet^{\mathrm{rel}}
 =C_\bullet(\Lambda_U)/C_\bullet(\Lambda_L).
 \tag{18}
\]

The inclusions of these chain modules are injective over the DVR. The column-row tensor block gives an injective map

\[
 \iota_1:P\otimes K_n\longrightarrow C_1^{\mathrm{rel}},
 \qquad
 p\otimes(X+L_n)\longmapsto C_p\,|\,A_X.
 \tag{19}
\]

Changing \(X\) by \(L_n\) changes the chain by a chain in \(\Lambda_L\). Injectivity follows from the direct matrix-block decomposition and freeness of \(P\).

The boundary of (19) lies in the lower diagonal block

\[
 D_0=\operatorname{End}_S(P)/(S1_P+T_L)
 \subseteq C_0^{\mathrm{rel}}.
 \tag{20}
\]

Its vacuum block has disappeared in the relative quotient. Consequently (19) identifies the following two-term complex with an actual subcomplex:

\[
 D_1=P\otimes K_n
   \cong\operatorname{End}_S(P)/T_L
 \ \xrightarrow{\ d\ }\
 D_0,\qquad d\text{ is the quotient map}.
 \tag{21}
\]

Take a basis \(p_i\) of the free lattice \(P\) and its \(B\)-dual basis \(p^i\in U_n\). The element

\[
 \boxed{
 \chi_n=\sum_i p_i\otimes(p^i+L_n)\in D_1
 }
 \tag{22}
\]

is canonical and lies in \(\ker d\): it is the identity endomorphism modulo \(T_L\). Its relative chain is a cycle. A lift to the full order has boundary

\[
 b\sum_i C_{p_i}|A_{p^i}
 =e_P-d_ne_{\mathrm{vac}}\in\Lambda_L.
 \tag{23}
\]

The connecting map in the homology sequence of (18) therefore gives

\[
 \boxed{
 \partial[\iota_1(\chi_n)]
 =\alpha_L=[e_P-d_ne_{\mathrm{vac}}]
 \in HH_0(\Lambda_L).
 }
 \tag{24}
\]

This is a chain-level comparison, with its sign fixed by the displayed bar convention. The established exact cocenter calculation gives

\[
 \operatorname{Ann}_S(\alpha_L)=\operatorname{Ann}_S(K_n).
 \tag{25}
\]

The chain \(\chi_n\) has that same annihilator: \(a1_P\in T_L\) exactly when \(aP^\vee\subseteq Q_L\). Its relative homology class also has exactly this annihilator. If a smaller scalar made that class a boundary, (24) would annihilate \(\alpha_L\), contradicting (25). Thus additional relative bar boundaries do not remove the comparison.

Now put

\[
 \mathcal F_n=
 \bigoplus_{a+b-m-1=n}H_a\otimes_SH_b.
 \tag{26}
\]

The actual modes give a surjection \(\mu:\mathcal F_n\to K_n\). Tensoring with the free \(P\), and then applying (19), yields the canonical map

\[
 P\otimes\mathcal F_n
 \ \xrightarrow{\ 1\otimes\mu\ }\
 D_1
 \ \xrightarrow{\ \iota_1\ }\
 C_1^{\mathrm{rel}},
 \quad
 p\otimes x\otimes y\longmapsto C_p|A_{u_mv},
 \tag{27}
\]

where \(u,v\in L\) lift the indicated homogeneous inputs. Changes of lifts and elements of \(\ker\mu\) map to zero in the relative chain module. In particular, every finite OPE presentation

\[
 \chi_n=\sum_s p_s\otimes\mu_{m_s}(x_s,y_s)
 \tag{28}
\]

produces the same relative chain class (22), whose boundary is (24). Such a finite presentation exists because (26) surjects and a tensor has finite support. This is the required actual transport from the full multiplication defect to the selected colored class. It does not assert a map from the entire vertex-extension cohomology group to Hochschild homology.

## The cubic tensor evaluates the existing colored linking

Let \(\nu\in F\). The midpoint colored cochain is integral exactly when

\[
 \nu J_L\subseteq S,\qquad J_L=B(A_n,L_n).
 \tag{29}
\]

Since \(L_n=L_n^\#\), the exact equivalent condition is

\[
 \boxed{\nu P\subseteq L_n.}
 \tag{30}
\]

Under this condition there is a canonical linear third leg

\[
 r_\nu:P\longrightarrow H_n,\qquad
 p\longmapsto\nu p+A_n.
 \tag{31}
\]

Define the functional on the actual relative tensor block by

\[
 \Phi_\nu:P\otimes K_n\longrightarrow F/S,\qquad
 \Phi_\nu(p\otimes k)=\lambda(k,r_\nu p).
 \tag{32}
\]

It is well-defined precisely because (30) holds. Evaluating the canonical free-lattice coevaluation gives

\[
 \boxed{
 \Phi_\nu(\chi_n)
 =\sum_i B(p^i,\nu p_i)\bmod S
 =\nu d_n\bmod S.
 }
 \tag{33}
\]

Applying (32) to an actual OPE presentation (28) gives the sharper cubic form of the same equality:

\[
 \boxed{
 \sum_s\beta_{m_s}(x_s,y_s,r_\nu p_s)
 =\Phi_\nu(\chi_n)
 =\ell_\nu(\alpha_L)
 =\nu d_n\bmod S.
 }
 \tag{34}
\]

The equality with the previously defined \(\ell_\nu\) is a comparison, not a new definition by its value. Indeed that linking functional is induced by the integral cochain \(\nu t_Pb\). If \(D\) clears the full dual rows, its actual primitive is \(c_D=\sum_i C_{p_i}|DA_{p^i}\), with \(bc_D=D(e_P-d_ne_{\mathrm{vac}})\). Dividing its integral evaluation by \(D\) gives exactly (33).

The sum in (34) is independent of the presentation (28), because it factors through \(\chi_n\) by (32). Its coefficient is one. The only coevaluation used is that of the finite free lattice \(P\). Perfect linking duality on the possibly nonprojective torsion modules \(H_n,K_n\) has not been mistaken for the existence of a tensor coevaluation.

For any finite presentation (28), choose \(e\) large enough to retain its finitely many source grades and grade \(n\). Then the cubic tensor in (34) is the tensor (15) of the finite marked object (5). Thus the finite vertex characteristic, its actual OPE presentation, and the colored linking are related without a global bound on the exponents of \(H\).

Taking \(\nu=n/12\) gives the selected Lin–Pei obstruction only under (29). The accepted conformal-line result controls the original row ideal \(B(A_n,A_n)\); it does not automatically imply the stronger midpoint condition (29). No enlargement from those original rows to midpoint rows is implicit in (34).

## The fractional leg has an actual torsion-vacuum extension

Suppose now \(\nu=u/d\notin S\), where \(u\in S^\times\) and \(d=t^s\), \(s>0\). The degreewise map (31) need not extend to a map \(A\to H\). Its precise global domain is the actual vertex ideal

\[
 \mathcal D_\nu=A\cap dL.
 \tag{35}
\]

It is stable under every \(A\)-mode and the supplied translations, since both \(A\) and \(L\) are. Skew symmetry gives the opposite ideal action. Scalar multiplication defines an \(A\)-module map

\[
 r_\nu:\mathcal D_\nu\longrightarrow H,\qquad
 a\longmapsto\nu a+A,
 \tag{36}
\]

with exact sequence

\[
 \boxed{
 0\longrightarrow dA
 \longrightarrow\mathcal D_\nu
 \xrightarrow{\ r_\nu\ }H[d]
 \longrightarrow0.
 }
 \tag{37}
\]

The kernel is \(dA\), since \(u\) is a unit. If \(l+A\in H[d]\), then \(u^{-1}dl\in A\cap dL\) maps to it. This proves surjectivity without any global annihilator assumption.

There is also an actual residue-vertex interpretation:

\[
 H[d]\xrightarrow{\sim}\mathcal D_\nu/dA
 \subseteq A/dA,\qquad l+A\longmapsto dl+dA.
 \tag{38}
\]

The target is a vertex ideal. Under (38), its product on \(H[d]\) is \(dY\). The unit \(u\) only changes the chosen module map (36); no denominator or averaging is used to define this residue ideal.

The selected integrality premise (30) says exactly \(P\subseteq(\mathcal D_\nu)_n\). However \((\mathcal D_\nu)_0=dS\mathbf1\), so the vacuum of \(A\) is outside this ideal.

The obstruction to extending (36) is particularly concrete. Set

\[
 \boxed{
 \mathcal E_\nu=(\nu A+L)/A.
 }
 \tag{39}
\]

This is an actual graded \(A\)-module, not a claimed vertex algebra. There is a short exact sequence

\[
 0\longrightarrow H
 \longrightarrow\mathcal E_\nu
 \longrightarrow A/\mathcal D_\nu
 \longrightarrow0.
 \tag{40}
\]

The last map sends \(\nu a+l+A\) to \(a+\mathcal D_\nu\). Changing its expression changes \(a\) by an element of \(\mathcal D_\nu\), and its kernel is exactly \(L/A\).

Equivalently, (40) is the pushout of \(0\to\mathcal D_\nu\to A\to A/\mathcal D_\nu\to0\) by (36):

\[
 (A\oplus H)/\{(a,-r_\nu a):a\in\mathcal D_\nu\}
 \ \xrightarrow{\sim}\ \mathcal E_\nu,
 \quad
 (a,l+A)\longmapsto\nu a+l+A.
 \tag{41}
\]

Thus its Yoneda extension class is canonical in the category of graded actual \(A\)-modules. No projective-resolution hypothesis is needed to construct it.

Any degree-preserving \(A\)-module homomorphism \(A\to H\) is zero. Its value on \(\mathbf1\) belongs to \(H_0=0\), and \(a=a_{-1}\mathbf1\) then forces its value on every \(a\) to vanish. It follows from the pushout criterion that

\[
 \boxed{
 [\mathcal E_\nu]=0
 \iff r_\nu:\mathcal D_\nu\to H\text{ is zero}.
 }
 \tag{42}
\]

Under (30), if \(P\ne0\), this extension is nonsplit: a primitive \(p\in P\) has \(\nu p\notin A_n\), whereas \(\nu p\in L_n\), so \(r_\nu(p)\ne0\).

The actual torsion vacuum makes the obstruction visible:

\[
 v_\nu=\nu\mathbf1+A\in(\mathcal E_\nu)_0,\qquad
 \operatorname{Ann}_S(v_\nu)=dS,
 \tag{43}
\]

\[
 a_{-1}v_\nu=\nu a+A.
 \tag{44}
\]

For \(a=p\in P\) under (30), the right side lies in \(H_n\) and is exactly the third leg \(r_\nu(p)\) of (34). Thus that leg is an actual creation coefficient from a specified torsion vacuum, not a scalar insertion justified only grade by grade.

The extension (40) also explains why ordinary vacuum cyclicity cannot be invoked to force this leg to vanish: the required map \(A\to H\) does not exist when the selected nonzero fractional leg exists. The nonvanishing of (40) does not imply that its contracted scalar (34) is nonzero; cancellations in the trace remain possible.

## The remaining comparison

The actual marked extension class (14) detects the retained multiplication defect. Its OPE products give the relative chain (27), the canonical identity tensor gives the connecting relation (24), and the invariant linking form yields the exact cubic evaluation (34). The fractional third leg is realized by the actual module and torsion vacuum (39)–(44). These are new structural comparisons through the same original fields.

There are three distinct limits. First, (27) is a comparison in degree-one Hochschild chains, not a construction compatible with the Connes operator or the complete negative-cyclic series. Second, (34) requires the midpoint pairing premise (29), which may be stronger than the premise available for the original state rows. Third, no holomorphic relation has been proved that annihilates the resulting linking value while retaining that integral cochain and the physical vacuum endpoint.

Full \(U_n\)-rows kill \(\alpha_L\), but their pairing-value ideal is \(S\); a fractional \(\nu\) then loses the integral cochain. The nonsplit module (40) similarly prevents a naive extension of the fractional cubic leg to the regular vacuum module. These facts identify actual relative defects, rather than supplying a vanishing theorem. The universal proposition \(12\mid n\dim V_n\) remains unresolved.
