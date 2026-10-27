# Associator coherence of the layer product

Author derivation, 2026-10-27, from clean synchronized commit \(\mathtt{6566892}\). The [entry](../ENTRY.md) and current next step were reread in full. The accepted quadratic transfer and fused-state identities are used without a new audit. This note supplies actual three-input data: a Borcherds associator, a trace annihilation theorem for the regular correction, and operator-level transport of the mixed product return.

The new vanishing is specific and useful. The regular correction \(\Theta_c\) has zero trace against every retained ordinary Möbius commutant, including every finite word in the actual fused operators \(W_{a,b}\) and current zero modes. The cubic transfer still retains products of two or three \(\Theta\)'s, both block-switching channels, and the outgoing state and divided-root grades. No full state action on the finite exact-depth Griess algebra is inferred.

## Actual associator and its current

Use the finite quasiprimary algebra from the [fused-state note](layer-fused-state-commutant.md):
\[
A_R=\ker(L_1:M_2\to M_1),\qquad
a*b=p(a_1b),\qquad p=1-\tfrac12TL_1.
\]
It has unit \(\omega/2\), and its exact-depth quotient
\(A_e=A_R/(A_R\cap F^{e+1})\) has the perfect invariant form \(\beta_e\). This is a commutative algebra; associativity has not been assumed. Write \(E=L_1\), \(T=L_{-1}\), and let \(a,b,c\in A_R\).

The actual Griess associator has the finite state formula
\[
\boxed{
(a*b)*c-a*(b*c)
=p\left(
b_2a_0c-b_1a_1c-\tfrac12a_0b_2c
+\tfrac12(a_2b)_0c
\right).
}
\tag{1}
\]
To derive it, use \(p(a_1Tv)=p(a_0v)\) for \(v\in M_1\), since
\(a_1T=Ta_1+a_0\) and \(pT=0\). Then
\[
a*(b*c)=p\left(a_1b_1c-\tfrac12a_0b_2c\right).
\]
The iterate identity
\[
(a_1b)_1=[a_1,b_1]+[b_2,a_0]
\]
and \((a*b)_1=(a_1b)_1+\tfrac12(a_2b)_0\) give (1). Its intermediate grades are three, two, and one. The last term is an actual current action; it is not removed by quasiprimary projection of \(a,b,c\).

The state commutator also has a useful integral representative:
\[
\boxed{
\psi_{a,b}=a_0b-\tfrac12T(a_1b),\qquad
[a_1,b_1]=o(\psi_{a,b}),\qquad
\psi_{b,a}=-\psi_{a,b}.
}
\tag{2}
\]
It has weight three and
\[
E\psi_{a,b}=-\tfrac12T(a_2b).
\tag{3}
\]
Thus it need not be quasiprimary. The integral state
\(6\psi_{a,b}+T^{(2)}(a_2b)\) is quasiprimary, but its coefficient of \(\psi_{a,b}\) is divisible by three. Equation (2), with its current in (3), is the actual commutator used below. No division by three or assumption \(V_1=0\) is made.

By invariance of the exact-depth form,
\[
\beta_e((x*y)*z,\mathbf1_*)=\beta_e(x*(y*z),\mathbf1_*),
\qquad \mathbf1_*=\omega/2,
\]
and the critical functional \(t(x*y)=\bar D\,\beta_e(x,y)/(2\bar\varepsilon)\), \(3=\varepsilon\pi^e\), therefore satisfies
\[
t((x*y)*z-x*(y*z))=0.
\tag{4}
\]
Equation (4) is a statement about the actual associator state, not an assertion that it vanishes in \(A_e\). Representatives of \(A_e\) may still act differently on layers above depth \(e\).

## Jordan defect and three-state coherence

On a fixed actual pairing layer write \(A_a=o(a)\), and put
\[
\Phi(a,b)=A_a\circ A_b-A_{a*b},
\qquad X\circ Y=\tfrac12(XY+YX).
\]
The exact finite fusion from the quadratic-transfer note gives
\[
\boxed{
\Phi(a,b)=Y_{a,b}-\mathscr L_{a,b},
\qquad
\mathscr L_{a,b}|_{G_h}
=\sum_{r=1}^{h}
(a_{1-r}b_{1+r}+b_{1-r}a_{1+r}),
}
\tag{5}
\]
where \(Y_{a,b}=W_{a,b}-2A_{a*b}\) and
\(W_{a,b}=o((a_{-1}b+b_{-1}a)/2)\).
Every term of \(\mathscr L\) factors through a strictly lower old grade. Thus \(\Phi\) is a specified actual state-product defect.

Let \(\mathfrak a(a,b,c)=(a*b)*c-a*(b*c)\). Associativity of the actual mode compositions gives
\[
\boxed{
\begin{aligned}
A_{\mathfrak a(a,b,c)}
={}&\tfrac14[A_b,[A_a,A_c]]
-\Phi(a,b)\circ A_c+A_a\circ\Phi(b,c)\\
&-\Phi(a*b,c)+\Phi(a,b*c).
\end{aligned}}
\tag{6}
\]
Indeed, the associator of the Jordan product in an associative operator algebra is
\[
(A_a\circ A_b)\circ A_c-A_a\circ(A_b\circ A_c)
=\tfrac14[A_b,[A_a,A_c]].
\]
Substitution of the definition of \(\Phi\) proves (6). Equations (1), (2), and (5) identify every part of this coherence by actual VOA modes, including the current and lower-grade channels.

The critical cubic trace has the more quantitative form
\[
\boxed{
\begin{aligned}
\sum_{s\ge e}\operatorname{Tr}_{(G_s)_n}(A_aA_bA_c)
={}&\overline{\frac D6 B(a*b,c)}\\
&+\sum_{s\ge e}\operatorname{Tr}_{(G_s)_n}
 \bigl(\Phi(a,b)A_c+\Phi(a*b,c)\bigr).
\end{aligned}}
\tag{7}
\]
For quasiprimary inputs the trace of three zero modes is symmetric in all inputs: adjointness reverses their order and ordinary cyclicity supplies the other permutations. The first term of (7) is also symmetric, by invariance and commutativity of the Griess product. Consequently the complete correction
\[
\boxed{
\mathcal R_n(a,b;c)
=\sum_{s\ge e}\operatorname{Tr}_{(G_s)_n}
 \bigl(\Phi(a,b)A_c+\Phi(a*b,c)\bigr)
}
\tag{8}
\]
is a symmetric trilinear functional. Its permutation differences are the full critical trace of the actual coherence (6), using (4).

The norm in (7) is evaluated in the original DVR before reduction. Products retain depth \(e\), not an additive depth. The critical functional descends to \(A_e\); the individual operators and correction terms on the higher critical layers are not asserted to descend to that quotient.

## A trace annihilator for the regular correction

Retain the first-root Casimir \(C=H^2-H-TE\), \(P=C^2\), \(Q=1-P\), and \(R_h=Q(G_s)_h\). On a regular edge \(k\equiv1\pmod3\),
\[
t_k=T:R_k\xrightarrow{\cong}R_{k+1},
\qquad t_k^{-1}=(2+C)E,
\]
and the actual quasiprimary state transport is
\[
t_k^{-1}(A_c)_{R_{k+1}}t_k
=-(A_c)_{R_k}+\Theta_{c,k}.
\tag{9}
\]

Let \(Z\) be an actual degree-zero operator family commuting with ordinary \(E,T,H\), with its adjoint retained on the same layer. Then
\[
\boxed{
\operatorname{Tr}_{R_k}(Z_k\Theta_{c,k})=0
\qquad(k\equiv1,\ c\in A_R).
}
\tag{10}
\]
This is stronger than the unweighted trace of \(\Theta\).

Here is a proof retaining the nilpotent Casimir. First suppose \(Z^\dagger=Z\). It commutes with \(C,P,Q\) and intertwines the regular edge. At \(j\equiv0\), the known identities \(C_jE=EC_j=0\) imply
\[
\operatorname{Tr}_{R_j}(Z_jC_jA_c)=0.
\tag{11}
\]
Multiply \([E,c_0]=2c_1\) by \(Z_jC_j\), and use rectangular cyclicity and the commutation of \(Z\) with \(E\); both commutator terms vanish. The remaining weighted regular calculation is
\[
\begin{gathered}
a_{k+1}(Z)=a_k(Z)+2b_k(Z)+a_k(Z)+2c_k(Z),\\
c_k(Z)=c_{k-1}(Z)-b_k(Z),
\end{gathered}
\]
where \(a_k(Z)=\operatorname{Tr}Z_kA_c\),
\(b_k(Z)=\operatorname{Tr}Z_kc_0E\), and
\(c_k(Z)=\operatorname{Tr}Z_kCA_c\).
The second equality uses adjointness and the fact that \(Z\) commutes with \(T,E\). Equation (11) therefore gives
\(a_{k+1}(Z)=-a_k(Z)\). Comparing with (9) proves (10).

For skew-adjoint \(Z\), its trace against the self-adjoint \(A_c\) is zero in each grade. Since it still intertwines the edge, (9) again gives (10). Splitting a general retained \(Z\) into its self-adjoint and skew-adjoint parts proves the assertion.

Every finite ordered word in the actual fused operators \(W_{a,b}\) and current zero modes meets this ordinary-root condition, and its adjoint is another retained word. Hence (10) applies to those higher insertions on each individual pairing layer. It asserts a trace annihilation, not that \(\Theta_c=0\). These words have not been promoted to a full divided or full state-mode action.

In particular, finite fusion of \(W_{a,b}\) gives the concrete third-input constraint. Its regular compression retains
\(M^Q_{a,b}=\tfrac12(QA_aPA_bQ+QA_bPA_aQ)\):
\[
\boxed{
\operatorname{Tr}_{R_k}
\Theta_c(A_{a,Q}\circ A_{b,Q})
=-\operatorname{Tr}_{R_k}
\Theta_c\bigl(A_{a*b,Q}+Q\mathscr L_{a,b}Q+M^Q_{a,b}\bigr).
}
\tag{12}
\]
The right side contains the actual Griess product, its lower state returns, and the intermediate opposite block. The mixed term is required even though \(W_{a,b}\) itself preserves the regular block.

## Operator transport of the mixed product

Let \(S_h=P(G_s)_h\). Define the symmetric mixed return on each block by
\[
\begin{aligned}
M^P_{a,b}&=\tfrac12(PA_aQA_bP+PA_bQA_aP),\\
M^Q_{a,b}&=\tfrac12(QA_aPA_bQ+QA_bPA_aQ),
\end{aligned}
\]
and put
\[
N^X_{a,b}=M^X_{a,b}+X\mathscr L_{a,b}X,\qquad X=P,Q.
\tag{13}
\]
The diagonal block of the finite fusion is the operator identity
\[
(W_{a,b})_X
=(A_a)_X\circ(A_b)_X+(A_{a*b})_X+N^X_{a,b}.
\tag{14}
\]
It retains the intermediate opposite block, before taking any trace.

Since \(W_{a,b}\) commutes with ordinary translation, its two edge transports give
\[
\boxed{
j_h^{-1}(N^P_{a,b})_{h+2}j_h
=(N^P_{a,b})_h+2(A_{a*b})_{S_h},
\qquad j_h=T^2,\quad h\equiv2,
}
\tag{15}
\]
and
\[
\boxed{
\begin{aligned}
t_k^{-1}(N^Q_{a,b})_{k+1}t_k
={}&(N^Q_{a,b})_k+2(A_{a*b})_{R_k}
-\Theta_{a*b,k}\\
&+(A_a)_{R_k}\circ\Theta_{b,k}
+\Theta_{a,k}\circ(A_b)_{R_k}
-\Theta_{a,k}\circ\Theta_{b,k},
\qquad k\equiv1.
\end{aligned}}
\tag{16}
\]
These equations follow by conjugating (14). In (15), both zero modes and the fused weight-two state reverse sign. In (16), use (9) separately for \(a,b,a*b\). No trace has yet removed \(\Theta_{a*b}\).

For example multiplication of (16) by the third lower-grade zero mode gives
\[
\begin{aligned}
&\operatorname{Tr}_{R_k}
(A_c)_{R_k}
\bigl(t_k^{-1}(N^Q_{a,b})_{k+1}t_k-(N^Q_{a,b})_k\bigr)\\
&\quad=2\operatorname{Tr}_{R_k}(A_cA_{a*b})
-\operatorname{Tr}_{R_k}(A_c\Theta_{a*b})\\
&\qquad\quad+\operatorname{Tr}_{R_k}A_c
\bigl(A_a\circ\Theta_b+\Theta_a\circ A_b-\Theta_a\circ\Theta_b\bigr).
\end{aligned}
\tag{17}
\]
Transport of the third insertion itself adds its own \(\Theta_c\). Thus the newly visible term \(\operatorname{Tr}A_c\Theta_{a*b}\) cannot be discarded by the old unweighted trace identity.

The mixed operators in (13) retain their actual grades. In residue two their trace is represented by the return \(a_0b_2\) through grade \(h-1\); in residue one it is represented by \(a_2b_0\) through grade \(h+1\), with the factor two recorded in the quadratic-transfer note. The latter outgoing state grade remains present in (15)–(17).

## Cubic transfer with both blocks

For quasiprimary inputs, let
\[
p^{(3)}_h=\operatorname{Tr}_{S_h}(A_{a,P}A_{b,P}A_{c,P}),
\qquad
q^{(3)}_h=\operatorname{Tr}_{R_h}(A_{a,Q}A_{b,Q}A_{c,Q}).
\]
The complete trace is
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{(G_s)_h}(A_aA_bA_c)
={}&p^{(3)}_h+q^{(3)}_h+\mathcal M^{(3)}_h,\\
\mathcal M^{(3)}_h
={}&\sum_{\mathrm{cyc}(a,b,c)}
\left[
\operatorname{Tr}_{S_h}(A_{a,P}M^P_{b,c})
+\operatorname{Tr}_{R_h}(A_{a,Q}M^Q_{b,c})
\right].
\end{aligned}}
\tag{18}
\]
The six mixed terms are the six closed block paths with two switches. There is no discarded regular or Steinberg return.

The Steinberg diagonal cubic trace reverses sign across \(T^2\). The regular diagonal cubic trace satisfies
\[
q^{(3)}_{k+1}=-q^{(3)}_k+\delta^{(3)}_{s,k}(a,b,c).
\]
A symmetric expression for the full regular correction is
\[
\boxed{
\begin{aligned}
\delta^{(3)}_{s,k}
={}&\sum_{\mathrm{cyc}}\operatorname{Tr}_{R_k}
 \Theta_a(A_b\circ A_c)\\
&-\sum_{\mathrm{cyc}}\operatorname{Tr}_{R_k}
 A_a(\Theta_b\circ\Theta_c)
+\operatorname{Tr}_{R_k}\Theta_a(\Theta_b\circ\Theta_c).
\end{aligned}}
\tag{19}
\]
Expand \((-A_a+\Theta_a)(-A_b+\Theta_b)(-A_c+\Theta_c)\) and average the two reverse input orders. The two cubic traces being compared are symmetric, so this uses only division by two.

Equation (12) removes the first line's product of two diagonal zero modes, while retaining its actual mixed and lower returns:
\[
\boxed{
\begin{aligned}
\delta^{(3)}_{s,k}
={}&-\sum_{\mathrm{cyc}}\operatorname{Tr}_{R_k}
 \Theta_a\bigl(A_{b*c,Q}+N^Q_{b,c}\bigr)\\
&-\sum_{\mathrm{cyc}}\operatorname{Tr}_{R_k}
 A_a(\Theta_b\circ\Theta_c)
+\operatorname{Tr}_{R_k}\Theta_a(\Theta_b\circ\Theta_c).
\end{aligned}}
\tag{20}
\]
The terms with two and three \(\Theta\)'s remain. No independent cancellation of them has been established.

At the two critical residues, the full finite reconstruction is therefore
\[
\boxed{
\begin{aligned}
n\equiv1:\quad
\operatorname{Tr}_{(G_s)_n}(A_aA_bA_c)
&=q^{(3)}_n-p^{(3)}_{n-2}+\mathcal M^{(3)}_n,\\
n\equiv2:\quad
\operatorname{Tr}_{(G_s)_n}(A_aA_bA_c)
&=p^{(3)}_n-q^{(3)}_{n-1}
+\delta^{(3)}_{s,n-1}+\mathcal M^{(3)}_n.
\end{aligned}}
\tag{21}
\]
It is a cubic trace identity over \(k\), not an integer dimension equation.

## Full current and critical normalization

For arbitrary weight-two inputs, write
\(A_a=A_{p(a)}-\tfrac12J_a\), \(J_a=(Ea)_0\).
An integral symmetric cubic trace is
\[
\mathsf T_h(a,b,c)=\operatorname{Tr}_{(G_s)_h}
 A_a(A_b\circ A_c).
\]
It is symmetric by cyclicity and uses no division by six. Its exact current correction is
\[
\boxed{
\begin{aligned}
\mathsf T_h(a,b,c)
={}&\mathsf T_h(p(a),p(b),p(c))\\
&+\tfrac14\sum_{\mathrm{cyc}}
\operatorname{Tr}_{(G_s)_h}
 A_{p(a)}(J_b\circ J_c).
\end{aligned}}
\tag{22}
\]
Odd numbers of skew-adjoint currents have zero symmetric trace. The displayed current-pair terms need not vanish. Their regular \(\Theta\) insertion vanishes by (10), since \(J_b\circ J_c\) is a self-adjoint ordinary Möbius commutant; their diagonal cubic trace itself remains.

For an ordered triple the further exact term is
\[
\operatorname{Tr}A_aA_bA_c
=\mathsf T_h(a,b,c)+\tfrac12\operatorname{Tr}A_a[A_b,A_c].
\tag{23}
\]
Thus an ordered current contribution is not erased by (22). Weighted identities keep their displayed Jordan ordering; arbitrary additional weights are not presumed to commute with current zero modes.

There is also a canonical three-cycle OPE contraction. With a \(b_s\)-dual basis \(x_i,x^i\), set
\[
\mathcal T^{(3)}_{s,h}
=\sum_{i,j,l}
\widetilde K(x_j,x^i)\otimes
\widetilde K(x_l,x^j)\otimes
\widetilde K(x_i,x^l).
\tag{24}
\]
It evaluates \(\operatorname{Tr}(A_aA_bA_c)\). Its complete critical sum has
\[
\boxed{
\mathcal T^{(3)}_n(\omega,a,b)=n\mathcal Q_n(a,b),
\qquad
\mathcal T^{(3)}_n(\omega,\omega,\omega)=n^3D.
}
\tag{25}
\]
The original integer critical rank is still \(D=\sum_{s\ge e}\dim(G_s)_n\). Neither the three-cycle contraction nor (7) replaces it by a matrix-algebra rank or a power of \(D\).

Every inserted word above has the original trace comparison because it contains a mode of a depth-\(e\) state. Uninserted scalar contractions still retain
\[
\bar\chi_{\rm old}(q)=
\sum_{h\ge0}\sum_{s\ge e}\dim(G_s)_h\,q^h+\ell(q^3),
\qquad \ell(0)=1.
\tag{26}
\]
No additive state depth or deletion of this low-depth term is used.

## Inserted associator and the root endpoint

For any actual degree-zero insertion \(Z\), take the trace of (6). Finite cyclicity gives the exact inserted coherence
\[
\boxed{
\begin{aligned}
\operatorname{Tr}Z A_{\mathfrak a(a,b,c)}
={}&\tfrac14\operatorname{Tr}[Z,A_b]\,o(\psi_{a,c})\\
&-\operatorname{Tr}Z(\Phi(a,b)\circ A_c)
+\operatorname{Tr}Z(A_a\circ\Phi(b,c))\\
&-\operatorname{Tr}Z\Phi(a*b,c)
+\operatorname{Tr}Z\Phi(a,b*c).
\end{aligned}}
\tag{27}
\]
The commutator of the insertion is a retained source. For \(Z=P\), it is
\([P,A_b]=C Z_b+Z_bC\), \(Z_b=b_0E-Tb_2\); for \(Z=Q\), it has the opposite sign. The two cancel only when both complete blocks are summed. Their individual mixed returns remain.

For the two root endpoints, the same term is explicitly
\[
\boxed{
\begin{aligned}
[B_-B_+,A_b]
&=2B_-b_3U^2-2b_{-1}F^2B_+,\\
[B_+B_-,A_b]
&=-2B_+b_{-1}F^2+2b_3U^2B_-.
\end{aligned}}
\tag{28}
\]
The second line includes the actual grade-\(h+6\) excursion. Neither line is set to zero by ordinary-root commutation of a different fused state.

Finally, the complete original critical trace of \(\mathfrak a(a,b,c)\) is zero by (4). Evaluating the joint endpoint identity on this actual associator gives
\[
\boxed{
\left\langle
\mathcal F(n+6)-\mathcal F(n)
+\nu\bigl(\mathfrak P_1(n)+\mathfrak P_2(n^\ast)\bigr),
\overline{\mathfrak a(a,b,c)}
\right\rangle=0,
}
\tag{29}
\]
where \(\nu=n\bmod3\) and \(n^\ast=n-3\) in residue one, \(n^\ast=n+3\) in residue two. Equation (27) supplies the actual three-input operator content of these inserted terms. The complete layer sum and the original trace comparison are required; no individual projector trace is assigned modularity.

The new constraints are the actual associator (1), the finite-word trace annihilator (10), operator transport with the retained \(\Theta_{a*b}\) in (16), the cubic reduction (20), and the inserted coherence (27). They relate the unresolved quadratic regular and mixed returns to genuine third-input state data. A vanishing of the remaining multi-\(\Theta\), mixed, or root-endpoint combination sufficient for the universal divisibility statement is still missing. No unchanged result was reaudited and no VOA-family scan was performed.
