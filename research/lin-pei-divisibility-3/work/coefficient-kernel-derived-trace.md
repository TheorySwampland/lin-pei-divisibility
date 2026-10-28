# The actual coefficient-kernel class and its derived trace

The selected coefficient kernel has a concrete finite resolution inside the original physical modules. On the nontrivial ternary branch, the inclusion \(S_4\subset(L_e)_4\) has an actual rank-one direct summand
\(RA_{\mathrm{Vir}}\subset R(A_{\mathrm{Vir}}/3)\).
Its complex is \([R\xrightarrow{3}R]\), and the original double evaluator induces multiplication by its original numerator on both degrees of the reduced complex.

The marked Tor trace is therefore retained even though the ordinary supertrace of a lifted endomorphism of this complex is zero. Its exact obstruction is the pushout extension \(3z=b\,u\), where \(b\) is the original evaluation of \(A_{\mathrm{Vir}}\otimes\mathbf1\). A genuine current or cyclic boundary can kill this marked value only if that actual numerator vanishes modulo \(3R\).

This thirteenth-batch note is an author derivation awaiting independent review. It uses the coefficient kernel in [scalar-separating-evaluator.md](scalar-separating-evaluator.md#the-coefficient-kernel-that-must-remain), the original Tor transport in [aggregate-interlayer-evaluator.md](aggregate-interlayer-evaluator.md#the-coefficient-tor-class-that-ordinary-reduction-loses), and the [finite all-channel cyclic carrier](cofinite-relative-cyclic-trace.md). It does not replace the physical cap, remove a coefficient kernel, or identify coefficient Tor degree with an elliptic homological mark.

## The original coefficient module

Work over the original DVR \(R\) above three, with fraction field \(K\), and assume \(n\in R^\times\). This is the nontrivial ternary branch. Set

\[
\bar R=R/3R,\qquad
e=\frac{\omega}{12},\qquad
L_e=S+\frac1{12}I_\omega,\qquad
E_e=L_e/S,
\]

\[
A_{\mathrm{Vir}}=L_{-2}^2\mathbf1.
\tag{1}
\]

The accepted module is full-coordinate compatible and preserves the original modes and physical form. At three,

\[
3L_e\subset S,\qquad
\frac{A_{\mathrm{Vir}}}{3}
=4\omega_{-1}e\in L_e.
\tag{2}
\]

Every retained grade of \(S\) and \(L_e\) is finite free over \(R\). In particular, the actual coefficient complex

\[
\mathsf G_4=[S_4\longrightarrow(L_e)_4]
\tag{3}
\]

lies in cohomological degrees \(-1,0\), resolves \((E_e)_4\), and is already a finite free coefficient resolution.

## A canonical selected three-cell inside the coefficient complex

The original functional

\[
q_\omega(s)=\frac{B(e,s)}{n},\qquad s\in S_2,
\tag{4}
\]

is integral and satisfies \(q_\omega(\omega)=1\). The actual Virasoro relation is

\[
L_2A_{\mathrm{Vir}}=(24n+8)\omega.
\tag{5}
\]

Indeed, \([L_2,L_{-2}]=4L_0+12n\) applied to the two factors of \(L_{-2}^2\mathbf1\) gives (5). The scalar \(c_A=24n+8\) is a unit at three.

Define

\[
\lambda_A(x)=c_A^{-1}q_\omega(L_2x).
\tag{6}
\]

Then

\[
\lambda_A(S_4)\subset R,\qquad
\lambda_A(A_{\mathrm{Vir}})=1,\qquad
\lambda_A((L_e)_4)\subset3^{-1}R.
\]

The last containment follows from \(3L_e\subset S\). Consequently the actual projection

\[
p_A(x)=\lambda_A(x)A_{\mathrm{Vir}}
\tag{7}
\]

preserves both lattices in (3). It gives simultaneous integral splittings

\[
\boxed{
S_4=RA_{\mathrm{Vir}}\oplus S_4',
\qquad
(L_e)_4=R(A_{\mathrm{Vir}}/3)\oplus L_4',
}
\tag{8}
\]

with the original inclusion block diagonal. Thus (3) has the literal direct summand

\[
\boxed{
\mathsf P_A=
[R s\xrightarrow{\,3\,}R h],
\qquad
s\longmapsto A_{\mathrm{Vir}},
\quad h\longmapsto A_{\mathrm{Vir}}/3.
}
\tag{9}
\]

In particular, the selected cyclic summand satisfies

\[
R[A_{\mathrm{Vir}}/3]\cong R/3R
\quad\text{inside }E_e.
\]

Its annihilator is exactly \(3R\), including after ramification.

The projection (7) is a coefficient-complex projection. It is not asserted to commute with every current or mode. The complement, all nonvacuum module channels, and the off-diagonal actions between the two coefficient summands remain in the full current source.

## The exact derived reduction

Since (9) is a finite free resolution, derived reduction is computed literally:

\[
\mathsf P_A\otimes_R^{\mathbf L}\bar R
=
[\bar R s\xrightarrow{\,0\,}\bar R h].
\tag{10}
\]

Its degree-minus-one generator is the selected Tor class

\[
\eta_A=[A_{\mathrm{Vir}}/3]
\in\operatorname{Tor}_1^R(E_e,\bar R).
\]

Under the original coefficient connecting map,

\[
\boxed{
\eta_A\longmapsto
A_{\mathrm{Vir}}\pmod{3S}
\in\ker(S/3S\longrightarrow L_e/3L_e).
}
\tag{11}
\]

The degree-zero copy is retained as well. Replacing the coefficient sequence by its underived image would remove the degree-minus-one class in (10).

The full current functor may impose additional relations, but there is no assumption that coefficient Tor injects into current homology. The chain map (9) into the full coefficient/current cone retains exactly this question. In particular, the coefficient splitting alone is not used as a splitting of current homology.

## The actual scalar resolution and its marked trace map

Use the fixed original CM evaluations and the chosen Hodge frames. Define the actual double observation on the left insertion by

\[
\epsilon(s)=\epsilon_L(s)\epsilon_R(\mathbf1),
\qquad
b=\epsilon(A_{\mathrm{Vir}})\in R.
\tag{12}
\]

The same construction applies to the right-hand Tor return with its supplied orientation. The accepted residue-field values give

\[
\bar b=-na^2,\qquad a=a_n\equiv D\pmod3.
\tag{13}
\]

We retain \(b\bmod3R\) at full coefficient precision; (13) is its residue-field image.

The generic extension of the original evaluator sends \(L_e\) into \(3^{-1}R\), by (2). It therefore gives a chain map

\[
\begin{array}{ccc}
S_4&\longrightarrow&(L_e)_4\\
\epsilon\downarrow&&\downarrow\epsilon_K\\
R&\longrightarrow&3^{-1}R,
\end{array}
\tag{14}
\]

where both rows have degrees \(-1,0\). The target is the actual scalar resolution

\[
\mathsf J_3=[R\longrightarrow3^{-1}R]
\]

of \((3^{-1}R)/R\). It is not a map from \(L_e\) to an already integral scalar line.

On the selected summand (9), the map (14) is

\[
s\longmapsto b,\qquad h\longmapsto b/3.
\tag{15}
\]

Choosing \(1/3\) as the displayed basis of the degree-zero target makes the differential in \(\mathsf J_3\) multiplication by three and makes (15) multiplication by \(b\) in both degrees. After derived reduction, the marked degree-minus-one map is exactly

\[
\boxed{
H^{-1}(\mathsf P_A\otimes^{\mathbf L}\bar R)
\longrightarrow
H^{-1}(\mathsf J_3\otimes^{\mathbf L}\bar R),
\qquad
\eta_A\longmapsto b\bmod3R.
}
\tag{16}
\]

Equivalently, the original relative evaluator gives

\[
\epsilon_{\mathrm{rel}}(\eta_A)=[b/3],
\qquad
\operatorname{num}_3([b/3])=b\bmod3R.
\tag{17}
\]

Here \(\operatorname{num}_3:(3^{-1}R)/R\to R/3R\) is the specified numerator isomorphism. It is not multiplication by three inside \(K/R\), which would kill the class.

Thus the finite derived trace calculation preserves the physical numerator \(-na^2\) after passing to the residue field. No arbitrary cyclic functional, quotient character, or new perfect pairing appears in (14)–(17).

## The exact Ext obstruction

Push out the original selected coefficient extension along \(\epsilon\). Its finite presentation is

\[
\boxed{
\mathsf E_b=
(Ru\oplus Rz)/(3z-bu),
\qquad
0\longrightarrow Ru\longrightarrow\mathsf E_b
\longrightarrow R/3R\longrightarrow0.
}
\tag{18}
\]

The vector \(u\) is the external scalar pushout generator; it is not the original VOA vacuum. This extension represents

\[
\boxed{
[b]\in\operatorname{Ext}_R^1(R/3R,R)
\simeq R/3R.
}
\tag{19}
\]

It splits exactly when \(b\in3R\): replacing \(z\) by \(z-cu\) makes it three-torsion precisely when \(b=3c\).

Equations (11), (16), and (19) are the same obstruction in three forms: the coefficient kernel, its marked derived trace, and the pushout extension. More explicitly,

\[
(\epsilon\bmod3)\bigl(\partial_{\mathrm{coeff}}\eta_A\bigr)
=b\bmod3R.
\tag{20}
\]

This is an actual connecting calculation on the original physical modules. It does not infer vanishing from the existence of the extension or from its generic splitting.

## The full cofinite mode source acts on the coefficient complex

Choose the accepted lifted central quotient at sufficient primal precision so that it acts on both \(S/3S\) and \(L_e/3L_e\), with every finite grade under consideration preserved. For the bound \(L_e\subset3^{-1}S\), primal precision modulo \(9R\) supplies the required coefficient control, as in [the cofinite two-input cap construction](global-selected-cap-comparison.md#a-cofinite-two-input-carrier-with-the-original-cap). Choose its central-tail weight above the retained finite state range.

The finite universal higher-Zhu/mode-transition category of that genuine quotient is kept in full. It acts on the actual coefficient complexes

\[
\mathsf G_m\otimes_R\bar R
=
[S_m/3S_m\longrightarrow(L_e)_m/3(L_e)_m]
\tag{21}
\]

by chain maps: the original mode words preserve \(S\subset L_e\). The universal category is not replaced by the image on (21). All nonvacuum channels remain in its source, and a complete mode word is applied before restricting to its protected endpoints.

The selected summand (9) is not made into a subrepresentation by discarding off-diagonal mode entries. It supplies a finite marked chain map into (21), while the full category retains how other states and current relations can meet that mark.

For the geometric current source, use the same original outgoing-current algebra on \(S\) and \(L_e\), and its actual derived current functor. The coefficient inclusion gives

\[
\mathscr C_e
=
\operatorname{Cone}
\bigl(\mathsf C(S)\longrightarrow\mathsf C(L_e)\bigr).
\tag{22}
\]

The original evaluator and its bounded generic extension give an actual chain map

\[
\boxed{
F_{\mathrm{cur}}:\mathscr C_e\longrightarrow\mathsf J_3.
}
\tag{23}
\]

In positive current-chain degree the scalar evaluator is zero; the original Ward identities give the chain condition. Multiplication by three reduces the dual assertion to the original primal Ward identity, so no additional integral scalar evaluator on \(L_e\) is presumed.

The two literal states in (9) define a chain map

\[
\mathsf P_A\longrightarrow\mathscr C_e
\tag{24}
\]

whose composite with (23) is precisely (15). This remains true after derived reduction. Thus any current relation affecting \(\eta_A\) must be tested against the original map (16), not against an ordinary Euler trace.

Finiteness here is the actual coefficient resolution (9), its scalar comparison, and the finite evaluation cone below. The entire geometric current complex is not asserted finite or perfect. Its higher coefficient and change-of-rings terms remain. The finite universal mode source supplies the genuine action on every retained coefficient block, but does not authorize truncating an unknown current nullhomotopy.

## Ordinary supertrace cancels the wrong quantity

An actual closed mode word acts on both \(S_m\) and \((L_e)_m\), with compatible matrices. Their generic fibers are the same original \(V_m\)-representation, so

\[
\operatorname{Tr}_{(L_e)_m}(X)
=\operatorname{Tr}_{S_m}(X)
\quad\text{in }R.
\]

Therefore its ordinary supertrace on the coefficient complex is

\[
\boxed{
\operatorname{str}_{\mathsf G_m}(X)
=
\operatorname{Tr}_{(L_e)_m}(X)
-
\operatorname{Tr}_{S_m}(X)
=0.
}
\tag{25}
\]

The equality survives reduction and is compatible with rectangular cyclicity on the full mode category. It applies to the actual lifted mode operations; it does not identify the marked map (16) with a supertrace.

The distinction is already exact on (9). In the displayed bases, its comparison with \(\mathsf J_3\) is multiplication by \(b\) in both degrees. The ordinary alternating trace of that standard three-cell endomorphism is \(b-b=0\), while its induced map on the degree-minus-one class in (10) is \(b\bmod3R\).

The zero in (25) concerns both coefficient degrees simultaneously. The selected physical observation is the degree-minus-one map followed by the numerator normalization (17). Canceling the two degrees in an Euler or Hattori–Stallings rank discards that marked observation rather than proving it zero.

## The concrete evaluation cone

The finite cone of the selected comparison (15) is the actual three-term complex

\[
\boxed{
\operatorname{Cone}(F|_{\mathsf P_A})
=
\left[
R\xrightarrow{\binom{b}{-3}}R^2
\xrightarrow{(3\;\;b)}R
\right]
}
\tag{26}
\]

in degrees \(-2,-1,0\). Its differential squares to zero because \(3b-3b=0\). This is the finite Koszul comparison associated to the original numbers \(3\) and \(b\), not an arbitrary formal model.

Let \(gR=(3,b)\). Directly solving its one relation gives

\[
H^0\operatorname{Cone}(F|_{\mathsf P_A})\simeq R/gR,
\qquad
H^{-1}\operatorname{Cone}(F|_{\mathsf P_A})\simeq R/gR,
\qquad
H^{-2}=0.
\tag{27}
\]

In particular, if \(b\) is a unit, this cone is contractible even though the marked reduced trace (16) is a unit. Acyclicity of this evaluation cone would express invertibility of the marked comparison, not trace-nullity.

By contrast, the selected trace map itself is nullhomotopic over \(R\) exactly when

\[
\boxed{b\in3R.}
\tag{28}
\]

Indeed, a homotopy between multiplication by \(b\) and zero on
\([R\xrightarrow3R]\) must be multiplication by some \(c\) from degree zero to degree minus one, and its two homotopy equations are \(b=3c\). This is the same condition as splitting (18).

Thus the finite cone, the ordinary supertrace, and the original marked trace answer different questions. None may be substituted for another.

## What a genuine cyclic or current transgression can change

Suppose an actual full-current or mode-cyclic comparison supplies a degree-minus-two chain whose reduced boundary is the marked image of \(\eta_A\). Composing with the original chain map (23) gives a boundary in \(\mathsf J_3\otimes_R^{\mathbf L}\bar R\). The latter complex has zero differential and no degree-minus-two term. Therefore such a transgression would force

\[
b\bmod3R=0.
\tag{29}
\]

This is a genuine sufficient source relation. It is not implied by forming a relative cone.

More generally, if a supplied chain has boundary

\[
\eta_A-\xi,
\]

the original evaluations satisfy

\[
F_{\mathrm{cur}}(\eta_A)=F_{\mathrm{cur}}(\xi).
\tag{30}
\]

The other current, vacuum, period, and descendant contacts in \(\xi\) must remain. A relation whose complete trace is zero can transport the marked value to these contacts without making it zero. Only an additional trace-nullity statement for the retained remainder would turn (30) into (29).

Changing a current representative by a genuine boundary, or changing (23) by a genuine chain homotopy, does not alter its induced map on the Tor class. Likewise, a relative cyclic quotient is usable only when the original marked evaluator descends through its deleted rows. The exact return-trace obstruction in [cofinite-relative-cyclic-trace.md](cofinite-relative-cyclic-trace.md#the-relative-quotient-and-its-exact-trace-obstruction) remains applicable; an abstract cyclic relation does not give permission to discard a trace-bearing endpoint.

On the residue-field separating chart, (16) has the fixed image

\[
-na^2=2na^2.
\]

Multiplying by the supplied geometric coefficient \(\alpha z^2\) recovers the original mixed obstruction. This uses the original coefficient connecting map and the original cap normalization; it does not identify coefficient Tor degree with an elliptic \(H_1\) mark or suppress the ramified precision \(R/3R\).

## The remaining finite source requirement

The new concrete calculation is the actual selected summand (9), its original trace map (15)–(17), the extension (18), and the evaluation cone (26). They exhibit the retained coefficient kernel on a finite derived source and show exactly why ordinary supertrace cancellation is irrelevant.

A successful additional holomorphic/current relation must make the marked map (16) zero, or supply a transgression with a remainder proved trace-null under the original evaluator. Existing cones and current homotopies preserve that map. No such new relation is established here, and no universal divisibility theorem is claimed.
