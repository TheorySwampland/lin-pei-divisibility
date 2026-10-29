# The original selected endpoint integration

Research date: 2026-10-28. This fifteenth-batch note concerns the actual endpoint distribution lift of the original selected sphere character. It records author derivations awaiting independent review. The [entry](../ENTRY.md) was read in full; the Markdown style skill is applied. The [conditional unscaled theorem](unscaled-selected-period.md), [divided trace calculation](divided-translation-period.md), [secondary current map](incoming-secondary-quadratic-coherence.md), and [full coefficient current](incoming-quadratic-current-map.md) are inputs.

No genuine selected character has yet been supplied by the coordinated character construction. Consequently no selected endpoint lift is claimed. The present construction and obstruction apply to the fixed original character when it is supplied, and do not replace it by the zero character of a split coefficient extension.

## The fixed input

Write
\[
H=H_1C_\bullet^{\mathrm{sp}}(S;S^\vee,S),\qquad
\chi:H\longrightarrow M,
\]
for the original finite torsion sphere carrier and its genuine character. Its creation-normalized extension is
\[
E_\chi=(S\otimes_RM)\oplus S,\qquad
\varphi(\xi(a)_mv)
=\chi\bigl([a;m;\varphi;v]-\mathsf H(d[a;m;\varphi;v])\bigr).
\tag{1}
\]
Physical grading requires the original stress value to vanish, not a change of the vacuum grade. The desired selected value remains
\[
\chi(W_n)=\frac{n^2D^2}{24}\pmod R,\qquad
W_n=\frac D6\sum_{r=0}^{n-2}(n-r-1)\Theta_{r,\omega},
\tag{2}
\]
with the original opposite reflection and every lower original dual conductor. Equation (2) is the target of the character construction, not an established character identity.

For an actual annihilator \(p^kH=0\), the distribution order required by the input theorem is
\[
J=p^s>n,\qquad s\ge k+v_p((n-1)!).
\tag{3}
\]
Every operator \(D_j\), \(0\le j\le J\), must act on this same extension, with degree \(j\), endpoint restrictions \(T^{[j]}\), derivative \(D_1=L_{-1}\), full state-mode covariance, and the additive distribution law through total order \(J\).

## An actual reconstruction from vacuum state equations

Put \(N=S\otimes_RM\), retain the normalized section \(s(v)=v_{-1}e\), and write
\[
X_r(a)=a_{r-1}e\in N\qquad(r\ge1).
\]
These are fixed by (1). For a proposed finite list of actual states
\[
t_j\in S_j\otimes_RM\qquad(1\le j\le J),\qquad t_1=L_{-1}e,
\]
define operators on the original extension by
\[
\boxed{
\begin{aligned}
D_j|_N&=T^{[j]},\\
D_js(v)&=s(T^{[j]}v)+\sum_{\ell=1}^jv_{\ell-j-1}t_\ell.
\end{aligned}}
\tag{4}
\]
This is the actual upper-triangular operator formula: the state Hasse identity gives \((T^{[j-\ell]}v)_{-1}=v_{\ell-j-1}\). No state is moved to a different physical grade.

The complete finite endpoint lift is equivalent to the following vacuum equations, with every original state retained:
\[
\boxed{
\begin{aligned}
T^{[j]}X_{m+1}(a)
={}&(-1)^j\binom mjX_{m-j+1}(a)\\
&+\sum_{\ell=1}^j(-1)^{j-\ell}\binom m{j-\ell}
a_{m-j+\ell}t_\ell,
\qquad a\in S,\ m\ge0,
\end{aligned}}
\tag{5}
\]
and
\[
\boxed{
T^{[i]}t_j=\binom{i+j}{i}t_{i+j}
\qquad(i,j\ge1,\ i+j\le J).
}
\tag{6}
\]
In (5), the first term is zero for \(m<j\), because its literal binomial coefficient is zero; no undefined negative-index vacuum value is introduced. Necessity is direct coefficient extraction of the original mode covariance and additive law. Sufficiency follows from the integral iterate identity below; it does not assume that covariance on the vacuum alone is generally sufficient without that identity.

Work over \(R[t]/(t^{J+1})\), set \(e_t=e+\sum_{j=1}^Jt_jt^j\), and let
\[
Y^t(a,z)=Y_E(a,z+t),\qquad
a_m^t=\sum_{h=0}^J(-1)^h\binom mh a_{m-h}t^h.
\]
These translated fields satisfy the original integral module identities: state Hasse covariance identifies them with \(Y_E(U(t)a,z)\), where \(U(t)=\sum T^{[j]}t^j\) is the original state automorphism over the truncated parameter ring. Define \(F_t=\sum D_jt^j\) by (4). On \(N\), it is the original state translation; on the normalized section it satisfies
\[
F_ts(v)=v_{-1}^te_t.
\]
Equation (5) says exactly that \(F_t(a_me)=a_m^te_t\) for all \(m\ge0\).

For arbitrary original states \(a,v\) and any integer mode \(m\), the full iterate relation gives
\[
\begin{aligned}
a_ms(v)
={}&s(a_mv)
-\sum_{i\ge1}(-1)^i\binom mi a_{m-i}X_i(v)\\
&+(-1)^m\sum_{i\ge0}(-1)^i\binom mi
v_{m-1-i}X_{i+1}(a).
\end{aligned}
\tag{7}
\]
Every term after the first is in \(N\), and every sum is finite on the stated vacuum lift. Apply \(F_t\), use its already known intertwining on \(N\), and then substitute (5). The translated version of the same iterate identity yields
\[
F_t(a_ms(v))=a_m^tF_ts(v).
\]
Together with the restriction to \(N\), this proves full covariance on all of \(E_\chi\), for every mode including negative modes. The full original collision relation is used in (7); no scalar cap replaces it.

Finally, both \(F_uF_t\) and \(F_{u+t}\) intertwine the original fields with the fields shifted by \(u+t\), modulo total parameter degree above \(J\). They agree on \(N\) by the original Hasse law and agree on \(e\) precisely by (6). A translated module map is determined by its values on \(N\) and \(e\), since \(s(v)=v_{-1}e\). Hence they agree on the entire extension. This proves the additive distribution law for (4), not merely its vacuum coefficients.

Thus (4) is an explicit construction of the entire endpoint lift whenever the actual state equations (5)–(6) are solved for the fixed \(X_r\). It changes neither the character (1) nor the original extension. It is not yet a solution of those equations for the unconstructed selected character (2).

## The finite state equation at the next order

If \(t_1,\ldots,t_{j-1}\) are fixed, the new unknown is one actual state \(t_j\in S_j\otimes M\). All new equations are linear in that state. Define the already specified right side
\[
\begin{aligned}
R_{j;a,m}={}&T^{[j]}X_{m+1}(a)
-(-1)^j\binom mjX_{m-j+1}(a)\\
&-\sum_{\ell=1}^{j-1}(-1)^{j-\ell}\binom m{j-\ell}
a_{m-j+\ell}t_\ell.
\end{aligned}
\]
The new stage is exactly
\[
\boxed{
a_mt_j=R_{j;a,m}\quad(a\in S,\ m\ge0),\qquad
\binom ji t_j=T^{[i]}t_{j-i}\quad(1\le i<j).
}
\tag{8}
\]
The operators in (8) are literal original mode and Hasse matrices. In particular, the required \(t_j\) is not a functional added on an abstract cell. Solving these rows and inserting the state in (4) gives a lift to the next order.

For the stated target \(M=K/R\), this is a finite-length state problem at every fixed order. If \(p^k\chi=0\), then \(p^kt_1=0\). The \(i=j-1\) row of (6) implies
\[
j\,t_j=T^{[j-1]}t_1,
\qquad
p^{k+v_p(j)}t_j=0
\tag{9}
\]
after multiplication by a local unit. Consequently the unknown lies in the actual finite-length module
\[
S_j\otimes_R(K/R)[p^{k+v_p(j)}].
\]
Although (8) retains all original state rows, their solution set is determined by a finite subpacket: a descending family of nonempty affine solution submodules in a finite-length module stabilizes. This finiteness statement supplies no uniform mode or state cutoff and is not used to omit an unexamined original current relation. The required finite presentation must still be extracted from the actual source if one performs the computation.

## A first obstruction that coefficient enlargement cannot remove

The [original Gram calculation](selected-endpoint-gram-distribution.md) strengthens the first obstruction without the current-free hypothesis. For \(a\in S_2\), put \(t_a=a_0e\) and \(s(a)=a_1e\). The complete retained equations are
\[
2t_2=Tt_1,\quad
a_0t_2=T^{[2]}(a_0e),\quad
a_1t_2=a_0t_1,\quad
a_2t_2=a_0e,\quad
a_3t_2=3a_2t_1-3a_1e.
\tag{10}
\]
Physical conformal covariance also gives \(L_1t_2=t_1\). The original full opposite adjoint, including its positive-coordinate contact, gives
\[
a_2t_1=B(L_1a,t_1)\mathbf1,\qquad
a_3t_2=\bigl(B(a,t_2)+B(L_1a,L_1t_2)\bigr)\mathbf1.
\]
The accepted original current identity is \(2s(a)=-(L_1a)_1t_1=B(L_1a,t_1)\), with the physical current sign retained. Substitution in (10) gives the exact integral identity
\[
\boxed{\beta_{2,M}(t_2)=s.}
\tag{11}
\]
In particular, the positive-\(L_1\) correction has been used, not deleted by a quasiprimary assumption.

The supplied original seed has \(B(S_2,S_2)\subset4R\), so \(\beta_2=2\widetilde\beta_2\) for an actual integral lattice map. From (10)–(11),
\[
\boxed{s=\widetilde\beta_{2,M}(Tt_1).}
\tag{12}
\]
The division here defines a matrix over the original lattice before tensoring; it does not divide a torsion value. Thus
\[
\boxed{t_1=0\quad\Longrightarrow\quad s(a)=0\quad(a\in S_2).}
\tag{13}
\]
This applies to every coefficient module, including \(K/R\), and includes the current-free case. An injective enlargement of the coefficient module preserves a nonzero \(s\), so it cannot repair a violation of (13). More generally, if \(\beta_2\) has entries in \(2^bR\) and \(2^k\chi=0\), (12) forces
\[
2^{\max(k-b+1,0)}s=0.
\tag{14}
\]
For the supplied \(4R\) Gram divisibility, a character killed by two must therefore have \(s=0\), even when \(t_1\ne0\). The remaining annihilator and all-state equations in (8) can impose further obstructions; these Gram conditions are not asserted sufficient.

## The original current and group-bar obstruction

The [derived endpoint calculation](selected-endpoint-derived-extension.md) supplies a direct original sphere representative for the covariance defect. With \(U(t)=\sum T^{[j]}t^j\), set
\[
\rho_t\xi(a,z)=U(-t)\xi(a,z+t)U(t),\qquad
b(t)=U(-t)\sum_{j>0}t_jt^j.
\]
For \(C_b(v)=v_{-1}b\) and \((dC_b)(a,z)=Y(a,z)C_b-C_bY(a,z)\), the exact two requirements are
\[
\boxed{
dC_{b(t)}=\xi-\rho_t\xi,\qquad
b(t+u)=b(u)+U(-u)b(t).
}
\tag{15}
\]
The companion gives an explicit finite original sphere cycle \(\Omega_j(a,m;\eta,v)\), with its original mode and dual, whose \(\chi\)-value is the order-\(j\) coefficient of \(\rho_t\xi\). Thus (15) asks for actual state primitives of specified original character values, followed by their additive group coherence. It is not the assignment of a new character to an equivariant quotient.

The defect of the second equality, after the first has been solved, is an actual positive-grade vacuum-like state defining a map \(S\to S\otimes M\). A degree-\(j\) such map is killed by \(j\), by physical \(L_0\)-grading. This identifies the residue-characteristic obstruction channel without declaring it zero. The companion's narrow universal Virasoro tensor detector shows that it can obstruct \(D_2\) on a physically graded genuine source character; it is expressly outside the strongly rational holomorphic target class and is used only to exclude an automatic formal bar-lift argument.

At a sequential step \(q=p^r\), the original distribution rows also show that any two candidate states \(t_q\) differ by a vector killed by \(p\). If \(\beta_q\) has entries in \(pR\), their original Gram images are therefore identical. The Gram companion records the exact forced image in terms of the lower \(t_j\), so this new prime-power ambiguity cannot be used to adjust a failed scalar row.

The same original adjoint calculation gives a finite-range test. If \(t_1=0\), the action exists through \(J=p^b\), and \(B(S_l,S_l)\subset p^bR\) for \(1\le l\le J\), then
\[
\boxed{a_{h-1}e=0\qquad(a\in S_h,\ 1\le h\le p^b).}
\tag{16}
\]
Indeed, \(lt_l=0\) kills every \(t_l\) in this range by \(p^b\). Every scalar contact \(a_{h+l-1}t_l\) is the original pairing of \(t_l\) with the full adjoint-vacuum state \(a_{h+l-1}^{\star}\mathbf1\in S_l\), so original Gram divisibility kills it. The remaining order-\(J\) vacuum covariance coefficient is \(\binom{J+h-1}{J}\), a local unit for \(h\le J\). The supplied simultaneous \(12R\) form therefore gives top-functional vanishing through weight four at two and weight three at three under the respective finite lifts, without setting the intermediate torsion states to zero.

## Source requirement

The actual relative homotopies \(\mathsf T,\mathsf W,\mathsf J\) retain original currents in a cap-kernel cone. They do not provide a vector \(t_2\) satisfying (10)–(12), nor a mode cocycle (1) with selected value (2). Similarly, an ordinary pullback from an original state-order quotient has a scalar vacuum lift and gives a split extension; its character is exactly zero.

An actual derived-current construction must therefore provide both its normalized cocycle and its endpoint state coefficients. Translation on a retained extra point must descend through the original point-removal, collision, norm and merge faces. The new finite obstruction above is a test of that descent on the fixed character; it cannot be repaired by relabeling a weight-two state as a grade-zero vacuum.

The physical normalization \(B(\omega,\omega)=12n\), original vacuum half-value \(n/2\), all lower dual conductors, and holomorphic clearing scalar \(\alpha\) remain unchanged. No factor two, residue prime, or \(\alpha\) is canceled.

The completed bounded result is the explicit full-mode reconstruction (4)–(7), the finite state problem (8), and the original Gram/current obstructions above. The coordinated character construction still has no genuine selected cocycle satisfying (2). Consequently the actual selected endpoint states through (3), and therefore the selected finite distribution lift, remain unconstructed. The universal Lin–Pei divisibility problem is unresolved.
