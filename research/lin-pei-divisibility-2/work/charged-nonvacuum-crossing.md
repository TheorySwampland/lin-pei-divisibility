# Charged nonvacuum crossing

Author derivation, 2026-10-27, batch 44. The [entry](../ENTRY.md) and current next step were read in full. This note changes the external charged sector in the actual weight-two Borcherds iterate. The resulting contraction gives a complete nonvacuum return for the folded first anti-necklace source. A second ordering gives a different complete return with an explicit integral half at the selected conductor. Both retain their positive charge-two partners and the current Ward correction.

There is also an exact fixed-seed simplification of the original exterior-current kernel. Summing its actual root coefficients removes every coupling between distinct positive seed-mode indices. Against the original self-adjoint insertion, the remaining mixed current terms form twice an explicit return. Their half is moved to the secondary scalar, with its actual exterior-current conductor stated separately from the selected mode conductor.

Neither comparison proves that the complete first trace is even. The nonvacuum return and its companion half remain different contractions. The diagonal seed-current return, the complementary neutral source grades, \(\Omega\), and \(e_2\) remain in the complete formula.

## Complete folded insertion

Use

\[
h=nm,\qquad N=2h,\qquad H=P^+_h,\qquad
\epsilon=(-1)^h,
\tag{1}
\]

with the original dual bases \(u_i\in H\), \(v^i\in P^-_h\), and actual reflection \(\sigma\). Put \(r=\sigma|_U\). Adjoint \(*\) on \(H\) refers to the symmetric reflected form
\(\beta(x,y)=B(x,\sigma y)\).

Retain the complete source folding from [the anti-necklace return](charged-anti-necklace-borcherds.md#complete-first-source-folding):

\[
\begin{aligned}
f_i&=[y^i]\frac{1+y}{(1-y)^{N-3}},\\
Z=B_{\rm eff}
&=\sum_{i=0}^{N}f_i\mathcal R_{N-2,N-i}
-\mathcal R_{2N-2,0},\\
G_2&=\mathcal C_{2,0}-\mathcal R_{2,0},\\
\Xi_2&=\operatorname{Tr}_H(G_2Z)
+2\epsilon\operatorname{Tr}\mathsf R_2.
\end{aligned}
\tag{2}
\]

Here \(\mathsf R_2\) is the actual secondary return already specified there. All positive levels of the first extraction and the second-grade endpoint occur in \(Z\). It is self-adjoint, since each original \(\mathcal R_{a,i}\) is self-adjoint. No commutation of \(Z\) with a field or a second top matrix is assumed.

## Full weight-two adjoint

Let \(\Gamma_2=\sum_\alpha w_\alpha\otimes w^\alpha\) be the actual coevaluation of \(U_2\), and write \(A_w=o_H(w)\). Define

\[
E_u=\sum_\alpha A_{w_\alpha}A_{w^\alpha},\qquad
E_r=\sum_\alpha A_{w_\alpha}A_{rw^\alpha}.
\tag{3}
\]

The entire weight-two space is used. In particular, no quasiprimary projector or orthogonal integral decomposition is introduced.

For \(w\in U_2\), the Möbius adjoint state is
\(\vartheta w=w+L_1w\), because \(L_1U_1=0\). Thus

\[
A_w^*=A_{r\vartheta w}.
\tag{4}
\]

Put

\[
K_{U,1}=\sum_{\Gamma_{U_1}=\sum x\otimes y}o_H(x)o_H(y).
\tag{5}
\]

The coevaluation adjoint transfer and ordinary translation Ward identity give

\[
(L_1\otimes1)\Gamma_2=(1\otimes T)\Gamma_{U_1},
\qquad o_H(Tx)=-o_H(x)\quad(x\in U_1).
\tag{6}
\]

Since \(r\) fixes \(U_1\) pointwise, (6) yields the exact operator identities

\[
\boxed{
\mathcal C_{2,0}=E_u-K_{U,1},\qquad
\mathcal R_{2,0}=E_r-K_{U,1},\qquad
\mathcal R_{1,0}=-K_{U,1}.}
\tag{7}
\]

The last equality is the actual current kernel. Hence

\[
\boxed{
E_u=\mathcal C_{2,0}-\mathcal R_{1,0},\qquad
E_r=\mathcal R_{2,0}-\mathcal R_{1,0},\qquad
G_2=E_u-E_r.}
\tag{8}
\]

The current correction has coefficient one in each of the first two expressions. It is not zero merely because individual current zero modes have zero trace.

One endpoint below uses both adjoints in (4). Their additional terms cancel exactly, without a division. Applying \(L_1\) to both factors of \(\Gamma_2\) gives
\((L_1\otimes L_1)\Gamma_2=2\Gamma_{U_1}\), since \(L_1Tx=2x\) on \(U_1\). Each single-\(L_1\) term gives \(-K_{U,1}\) by (6), and the double term gives \(+2K_{U,1}\). All three terms are retained in this cancellation.

## Changed external charged sector

Put

\[
p=N-3,\qquad b_j=(-1)^j\binom{N-3}{j}.
\tag{9}
\]

The weight-two fused state is \(a_{N-3}b\), and its zero mode is its mode \(1\). The actual iterate is

\[
(a_p b)_1c
=\sum_{j=0}^{p}b_j
\left(a_{p-j}b_{j+1}c+b_{N-2-j}a_jc\right).
\tag{10}
\]

Here \(p\) is odd. Choose the different external charge arrangement

\[
a=u_i,\qquad b=v^k,\qquad
c=Zu_k\in P^+_h,\qquad d=v^i\in P^-_h.
\tag{11}
\]

Pair (10) with \(d\). Moving only the original primary charged fields across the pairing gives

\[
\begin{aligned}
B\bigl((a_{N-3}b)_1c,d\bigr)
={}&\epsilon\sum_{j=0}^{N-3}b_j
B(b_{j+1}c,a_{j+1}d)\\
&+\epsilon\sum_{j=0}^{h-1}b_j
B(a_jc,b_jd).
\end{aligned}
\tag{12}
\]

The first line is now neutral; its output weights are \(N-j-2\). The second line pairs charge-two states of weights \(N-j-1\ge h\), so it retains every charged level \(0,\ldots,h-1\). The upper bound in that line is the actual charge gap, not a top projection.

Define the literal neutral states

\[
\chi_a^+(Z)=\sum_i(Zu_i)_{N-a-1}v^i,\qquad
\chi_a^-(Z)=\sum_i(v^i)_{N-a-1}Zu_i,
\tag{13}
\]

and the crossed charge-two scalar

\[
Q_j^u(Z)=\sum_{i,k}
B\bigl((u_i)_jZu_k,(v^k)_jv^i\bigr).
\tag{14}
\]

The unweighted state \(\chi_1^+(I)\) is zero: pairing it with a diagonal current gives a constant multiple of the ordinary trace of that current's zero mode on \(H\), which is skew-adjoint. Nondegeneracy on \(U_1\) proves the state equality. Therefore the last, weight-one, term of the first line of (12) is zero in this particular contraction. This does not erase the inserted two-current correction in the preceding vacuum-crossing calculation; that is a different contraction.

The complete new return is

\[
\boxed{
\begin{aligned}
\mathfrak K_2(Z)
={}&\sum_{j=0}^{N-4}b_j
B\bigl(\chi_{N-j-2}^-(Z),\chi_{N-j-2}^+(I)\bigr)\\
&+\sum_{j=0}^{h-1}b_j Q_j^u(Z).
\end{aligned}}
\tag{15}
\]

Every neutral output in (15) has weight at least two, and every positive charge-two partner is still present.

For any \(w\in U_2\), the primary adjoint of a charged top state and skew symmetry give

\[
B(w,a_{N-3}b)=\epsilon B(o_H(w)a,b).
\tag{16}
\]

The potentially higher terms in the skew formula act below the charged lowest weight and vanish. Equation (16) is valid for all \(w\in U_2\), including its translated current states. Expanding the left side of (12) in the actual coevaluation, and summing \(i,k\), now proves

\[
\boxed{
\mathfrak K_2(Z)=\operatorname{Tr}_H(E_uZ)
=\operatorname{Tr}_H\bigl((\mathcal C_{2,0}-\mathcal R_{1,0})Z\bigr).}
\tag{17}
\]

This is the changed-charge nonvacuum comparison. Its neutral Casimir pairing and crossed charge-two contraction are not identified with a single quartic top trace.

## Reflected nonvacuum companion

In the same weight-two iterate, instead take

\[
a=u_i,\qquad b=v^k,\qquad
c=\sigma Zu_k,\qquad d=\sigma v^i.
\tag{18}
\]

Define

\[
\begin{aligned}
\kappa_t^+(I)&=\sum_i(u_i)_{h-t-1}\sigma v^i,\\
\kappa_t^-(Z)&=\sum_k(v^k)_{h-t-1}\sigma Zu_k,\\
P_j^r(Z)&=\sum_{i,k}
B\bigl((u_i)_j\sigma Zu_k,(v^k)_j\sigma v^i\bigr).
\end{aligned}
\tag{19}
\]

This time the first iterate channel has charge two and retains levels \(0,\ldots,h-2\). The second is neutral and ends at weight two. Equation (16) identifies the summed left side as \(\epsilon\operatorname{Tr}(E_rZ)\). The final neutral term has coefficient \(b_{N-3}=-1\), and its scalar is

\[
\boxed{P_{N-3}^r(Z)=\operatorname{Tr}(E_rZ).}
\tag{20}
\]

For an explicit adjoint check, its contraction is
\(\sum_\alpha\operatorname{Tr}(A_{rw^\alpha}^*A_{w_\alpha}^*Z)\).
The leading part is \(\operatorname{Tr}(E_rZ)\). The two single-\(L_1\) corrections and double correction are exactly those following (8), and sum to zero. Thus (20) has not replaced the full source by its primary part.

Move this actual endpoint to the left and define the remaining complete nonvacuum return

\[
\boxed{
\begin{aligned}
\mathfrak N_2(Z)
={}&\sum_{j=0}^{h-2}b_j
B\bigl(\kappa_{h-j-2}^-(Z),\kappa_{h-j-2}^+(I)\bigr)\\
&+\sum_{j=0}^{N-4}b_j P_j^r(Z).
\end{aligned}}
\tag{21}
\]

The neutral corrections in its second line have weights \(3,\ldots,N-1\). The exact companion identity is

\[
\boxed{
\mathfrak N_2(Z)=2\mathfrak H_2(Z),\qquad
\mathfrak H_2(Z)
=\operatorname{Tr}_H\bigl((\mathcal R_{2,0}-\mathcal R_{1,0})Z\bigr).}
\tag{22}
\]

The half \(\mathfrak H_2\) is a specified actual return. It is not obtained by dividing an unspecified even residue. Equations (17) and (22) give

\[
\boxed{
\operatorname{Tr}_H(G_2Z)=\mathfrak K_2(Z)-\mathfrak H_2(Z),
\qquad
2\operatorname{Tr}_H(G_2Z)=2\mathfrak K_2(Z)-\mathfrak N_2(Z).}
\tag{23}
\]

No parity of \(\mathfrak K_2\), \(\mathfrak H_2\), or their difference follows from the factor two in (22).

## Selected scalar normalization

Suppose the original selected mode premise gives a common \(c=\pi^d\) for the finite matrices and maps in the complete relative formula. Then \(cZ\), \(c\mathcal C_{2,0}\), \(c\mathcal R_{2,0}\), and \(c\mathcal R_{1,0}\) are integral matrices. Equations (17) and (22) prove directly

\[
\boxed{
c^2\mathfrak K_2(Z),\quad c^2\mathfrak H_2(Z)\in R,
\qquad c^2\mathfrak N_2(Z)\in2R.}
\tag{24}
\]

This is a cancellation bound for the complete displayed state contractions. The individual states and pairings in (15) and (21) are not declared integral at that scalar. Their separate state actions can require the stronger full magnetic model and its actual top conductor. No neutral Gram inverse in (3) is used to infer (24).

To insert the comparison into the complete defect, keep
\(\mathsf M_c^{(2)},\mathsf S_c^{(2)}\)
from [the full first-source placement](charged-anti-necklace-borcherds.md#complete-selected-secondary-term). The only changed block is the actual \(H\)-block

\[
(cG_2)(cZ)
\quad\rightsquigarrow\quad
\bigl(c\mathcal C_{2,0}-c\mathcal R_{1,0}\bigr)cZ
\ \oplus\
-\bigl(c\mathcal R_{2,0}-c\mathcal R_{1,0}\bigr)cZ.
\tag{25}
\]

Both new blocks are integral. Their traces add exactly to the old block's trace, so the complete first trace is unchanged and the secondary scalar remains \(\mathsf S_c^{(2)}\). Equivalently, if \(\mathsf M_{c,\ne2}\) denotes all the complementary blocks, the full statement is

\[
\boxed{
c^2\frac{E_0}{m}
\equiv\operatorname{Tr}\mathsf M_{c,\ne2}
+c^2\mathfrak K_2(Z)-c^2\mathfrak H_2(Z)
+2\mathsf S_c^{(2)}\pmod{4R}.}
\tag{26}
\]

Thus the new norm relation has been placed in the whole comparison. Replacing \(\mathfrak H_2\) by zero because \(\mathfrak N_2\) is even would change the original first residue. The complementary source grades, both selected physical squares, \(\Omega\), and \(e_2(T_{\rm sel})\) remain.

## Fixed-seed current sum

There is a second exact reduction of the same \(G_2\). Let \(J=V_1\), with its original form and exterior coevaluation \(\Gamma_{\wedge^2J}\). On the fixed seed grade \(H=V_n\), define actual alternating current maps

\[
\begin{aligned}
A_0(x\wedge y)&=[x,y]_0,\\
A_\ell(x\wedge y)&=x_{-\ell}y_\ell-y_{-\ell}x_\ell,
\qquad 1\le\ell\le n.
\end{aligned}
\tag{27}
\]

The explicit anti-necklace root operator is

\[
D_\zeta(a)
=c(\zeta)A_0(a)+\sum_{\ell=1}^{n}d_\ell(\zeta)A_\ell(a),
\quad
c(\zeta)=\frac{1+\zeta}{1-\zeta},\quad
d_\ell(\zeta)=\zeta^{-\ell}-\zeta^\ell.
\tag{28}
\]

All positive-mode excursions are the actual seed paths through \(V_{n-\ell}\). They have not been replaced by an external top projector. Set

\[
K_{rs}=\sum_{\Gamma_{\wedge^2J}=\sum a\otimes b}A_r(a)A_s(b),
\qquad 0\le r,s\le n.
\tag{29}
\]

Because \(m>2n\), the exact root sums over one representative of each nontrivial pair \(\{\zeta,\zeta^{-1}\}\) are

\[
\boxed{
\begin{aligned}
\sum_{d\bmod\pm}c(\zeta_m^d)^2
&=-\frac{(m-1)(m-2)}6=:s_m,\\
\sum_{d\bmod\pm}c(\zeta_m^d)d_\ell(\zeta_m^d)
&=m-2\ell,\\
\sum_{d\bmod\pm}d_\ell(\zeta_m^d)d_k(\zeta_m^d)
&=-m\delta_{\ell k}.
\end{aligned}}
\tag{30}
\]

Here \(s_m\in\mathbb Z\) for the allowed odd primes \(m>3\). For the middle identity, expand

\[
c(\zeta)d_\ell(\zeta)
=\zeta^{-\ell}+\zeta^\ell
+2\sum_{j=-\ell+1}^{\ell-1}\zeta^j.
\tag{31}
\]

The usual sum of powers over the nonidentity roots is \(m-1\) at exponent zero and \(-1\) at every displayed nonzero exponent. This gives the middle and last identities in (30), since \(\ell+k<m\). For the first, logarithmic differentiation of
\((x^m-1)/(x-1)\) at \(x=1\) gives

\[
\sum_{\zeta\ne1}\frac1{1-\zeta}=\frac{m-1}{2},\qquad
\sum_{\zeta\ne1}\frac1{(1-\zeta)^2}
=-\frac{(m-1)(m-5)}{12}.
\tag{32}
\]

Use \(c(\zeta)=2/(1-\zeta)-1\) and pair the inverse roots. These are characteristic-zero evaluations of the finite root sums. The final coefficients in (30) are the stated integers; no termwise division by two is used in an integral estimate.

Substitution in the original exterior-current contraction proves the operator identity

\[
\boxed{
G_2=\frac1{m^3}
\left(s_mK_{00}
+\sum_{\ell=1}^{n}(m-2\ell)(K_{0\ell}+K_{\ell0})
-m\sum_{\ell=1}^{n}K_{\ell\ell}\right).}
\tag{33}
\]

Every coupling between distinct positive indices has canceled exactly. This is a fixed finite family of seed operators; only its displayed integer coefficients depend on the auxiliary prime.

## Mixed current norm and secondary placement

Each \(A_r\) in (27) is skew-adjoint for the actual reflected top form. For \(A_0\), this is the adjoint of a diagonal current zero mode. For the other operators, every \(D_\zeta\) is the actual zero mode, multiplied by the unit \(m\), of a primary reflection-odd weight-two necklace, and is therefore skew-adjoint. Subtract the \(c(\zeta)A_0\) term in (28). The functions \(d_1,\ldots,d_n\) are linearly independent on the \(m\)-th roots: a relation would give a polynomial of degree at most \(2n<m\) vanishing at all \(m\) roots, including \(1\). Hence each remaining \(A_r\) is skew-adjoint over the coefficient field. No integral inverse Fourier matrix is asserted.

Symmetry of the original exterior coevaluation now gives

\[
K_{rs}^*=K_{sr}.
\tag{34}
\]

Define actual fixed-seed operators

\[
\begin{aligned}
D_m&=\frac1{m^3}\left(s_mK_{00}-m\sum_{\ell=1}^{n}K_{\ell\ell}\right),\\
H_m&=\frac1{m^3}\sum_{\ell=1}^{n}(m-2\ell)K_{0\ell}.
\end{aligned}
\tag{35}
\]

Equation (33) becomes the exact norm decomposition

\[
\boxed{G_2=D_m+H_m+H_m^*.}
\tag{36}
\]

For the actual \(Z=B_{\rm eff}=Z^*\), taking adjoints and using trace cyclicity proves

\[
\boxed{\operatorname{Tr}(G_2Z)
=\operatorname{Tr}(D_mZ)+2\operatorname{Tr}(H_mZ).}
\tag{37}
\]

This equality does not commute \(Z\) with any current mode. The mixed current return is an explicit secondary term; the remaining first source contains only \(K_{00}\) and \(K_{\ell\ell}\).

Its normalization must be retained. On a mode-stable seed lattice, the maps \(A_r\) for integral current inputs are integral. If \(\gamma\) is the actual exterior-current coevaluation conductor, then \(\pi^\gamma K_{rs}\) is integral. Thus a bound \(cZ\in\operatorname{End}_R(H_R)\) supplies

\[
\pi^\gamma c\,\operatorname{Tr}(D_mZ),\qquad
\pi^\gamma c\,\operatorname{Tr}(H_mZ)\in R.
\tag{38}
\]

For \(\operatorname{rank}J\ge2\), \(\gamma\) is the sum of the two largest current Smith exponents; otherwise the exterior source is zero. This is the fixed original current conductor, not a growing neutral-weight bound. Nevertheless, \(\pi^\gamma c\) need not divide the selected scalar \(c^2\). Equation (24) does not independently prove integrality of the two separated terms in (37) at \(c^2\).

Before reduction, (37) has the complete exact placement

\[
\boxed{
\begin{aligned}
\frac{E_0}{m}
={}&\operatorname{Tr}\mathsf M_{\ne2}
+\operatorname{Tr}(D_mZ)+V^2\\
&+2\left(\mathsf S^{(2)}
+\operatorname{Tr}(H_mZ)+Vq\right).
\end{aligned}}
\tag{39}
\]

Here \(\mathsf M_{\ne2}\), \(\mathsf S^{(2)}\), \(V\in2\mathbb Z\), and \(q\) are the unchanged complete operators and scalars from the first-source folding. Thus \(\Omega\), \(e_2\), \(\mathsf R_2\), both selected physical squares and all other neutral source grades remain. At a common valid clearing scalar, the new half-return in (39) must be retained modulo four. No original conductor is divided to use it at a smaller normalization.

The forward constraints are the changed-charge nonvacuum identity (17), its companion with specified half (22), and the exact current norm decomposition (36). The explicit state contractions in (15) and (21) have different index patterns from the quartic magnetic state \(Y_h\); an integral witness for \(F_h-X_h-Y_h\) cannot replace them without a further actual contraction comparison. Likewise the complete first trace still requires a relation between \(\mathfrak K_2-\mathfrak H_2\), or its diagonal-current representative, and the complementary blocks in (26). No parity of that full trace or its secondary scalar has been proved. The universal Lin–Pei proposition remains unresolved.
