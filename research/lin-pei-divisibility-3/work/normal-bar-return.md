# The actual normal bar return

Fourteenth-batch author derivation, 2026-10-28; awaiting independent review. The full original current label is the overlap current \(j\) of the four-mark separating family. Its relative bar correction \([j]\eta_{j^2v}\) has an explicit normal expansion, including the same-mark \(L_0\) return. Its boundary is exactly the sum of the three original left restricted-center coefficients. This gives a genuine primitive for that orbit sum before any cofinite quotient.

The normal state coefficient has no single right-hand \(A_{\rm Vir}\) insertion: two right creations cost normal degree four. Explicit scalar-bar homotopies retain the coefficient-slot correction, and the strict-boundary reduction leaves the divided left vacuum row as a domain-sensitive contact. These calculations do not fill the original horizontal normal relation or kill \(\alpha z^2\eta_A\).

The [entry](../ENTRY.md) was read in full. The [smoothing Cartan homotopy](smoothing-cartan-homotopy.md), [actual separating current jet](separating-current-jet.md), and [relative bar-domain comparison](selected-smoothing-transgression.md#a-relative-bar-filling-of-the-current-cube-word) are accepted inputs. The split current-Tor edge and ideal-current criterion are not rederived.

## The original coefficient and bar sign

Work over
\[
\mathcal A=k[\alpha,z]/(\alpha^3,z^3),\qquad
\varepsilon=z^2,\qquad \operatorname{char}k=3.
\]
Keep the original fractional coefficient sequence
\[
0\longrightarrow E_{\rm orb}\longrightarrow F_{\rm orb}
\longrightarrow Q_{\rm orb}\longrightarrow0,
\qquad q_0=[v/3]\in F_{\rm orb},
\]
with \(v=\mathbf1^{\otimes4}\). The stress-generated coefficient \(\eta_w=[w/3]\) lies in \(E_{\rm orb}\) whenever \(w\) is in the actual conformal insertion ideal. These are the original coefficients before replacing their action by that on \(B_1\).

Use the absolute bar over \(k\), with its original augmentation module \(\mathcal A\). Its relevant differentials are
\[
d([u]m)=\epsilon(u)[]m-[]um,
\]
\[
d([u|w]m)=\epsilon(u)[w]m-[uw]m+[u]wm.
\tag{1}
\]
Thus the specified chains satisfy literally
\[
\boxed{
d([j|j^2]q_0)=-[j^3]q_0+[j]\eta_{j^2v},
\qquad
d([j]\eta_{j^2v})=-\eta_{j^3v}.
}
\tag{2}
\]
No coefficient is moved between bar factors in (2).

## Actual marked Laurent coefficients

The geometric functions on the finite base are
\[
q=1-\alpha-\alpha^2,\qquad
r=-1-\alpha+\alpha^2,\qquad
d=1-\alpha+\alpha^2,\qquad
\Delta=1+\alpha^2,
\]
\[
qr=-1,\qquad s^2=\varepsilon\Delta^{-1},\qquad
\lambda=\frac{d(\alpha)}{r(\alpha+\varepsilon)}.
\tag{3}
\]
Here \(q\) is the quadratic branch root, not the fractional vacuum \(q_0\). The actual overlap current is \(j=\lambda j_V\), where
\[
V=\frac{s^2x-r}{y}D_F.
\]
Fix the inherited Ward sign: a geometric field \(a(w)\partial_w\) acts by \(-\sum_m[w^{m+1}]a(w)L_m\). The explicitly plus-residue current \(J_V\) used in [normal-current-tor-relation.md](normal-current-tor-relation.md) is consequently \(-j_V\), and the exact conversion is \(j=-\lambda J_V\). This does not change the original Cartan equation \(gDg^{-1}-D=L_j\).

At the first three marks \(i=0,1,-1\), with marked coordinate \(y\), the simple-pole coefficient of \(\lambda V\) is
\[
c_i=d+\varepsilon q(i-1),
\tag{4}
\]
and its linear regular coefficient is
\[
b_i=-\varepsilon\Delta.
\tag{5}
\]
Its cubic regular coefficient is zero modulo \(z^3\). To derive (5), put \(\sigma=s^2\). The local numerator of \(V(y)\) is
\[
(\sigma x-r)F'(x)
=r-\sigma x-r\alpha\sigma(x^3+x).
\]
Its derivative at a first branch root is \(-\sigma(1+r\alpha)\), while \(F'(i)=-(1+\alpha\sigma i)\). This gives the linear coefficient \(\sigma(1+r\alpha)\) before multiplying by \(\lambda\), and hence (5). The quadratic term in the inverse local parameter is already of order \(\sigma\), so its contribution to the cubic regular coefficient is of order \(\sigma^2=0\).

At the fourth mark, the simple-pole coefficient of \(\lambda V\) is
\[
c_+=\varepsilon\Delta^{-1}.
\tag{6}
\]
Its entire Laurent series is of order \(\varepsilon\). These are the actual germs of the global current; no separate extension of its boundary and normal pieces as global outgoing currents is assumed.

## Complete vacuum and square columns

Let \(M_i=L_{-2}^{(i)}\) at the four named marks, and set
\[
P=M_0+M_1+M_{-1},\qquad
Q=M_0-M_{-1},\qquad R=M_+,\qquad \Omega=Pv.
\tag{7}
\]
These letters denote state operators, not replacement current algebras. The full vacuum column is
\[
\boxed{jv=-d\Omega+\varepsilon qQv-\varepsilon\Delta^{-1}Rv.}
\tag{8}
\]
The square includes the regular return (5). Since \(L_0\omega=2\omega\), its complete residual state formula is
\[
\boxed{
j^2v=(1+\alpha)P^2v
+\varepsilon\left((1+\alpha+\alpha^2)PQv
-(1-\alpha)PRv+q\Omega\right).
}
\tag{9}
\]
All positive modes of index at least four kill the intermediate stress states. The fourth-mark regular coefficients multiply an already order-\(\varepsilon\) creation and therefore do not contribute. Integral vacuum returns are retained before passing to the original relative coefficient; their third-divided primal images vanish in \(F_{\rm orb}\), rather than being assigned a new scalar normalization.

The term \(+\varepsilon q\Omega\) is the actual same-mark \(L_0\) contact. In particular,
\[
[\alpha z^2]j^2v=PQv+PRv-\Omega.
\tag{10}
\]
The weight-four expressions are
\[
\begin{aligned}
P^2v&=\sum_{i=0,1,-1}A_i
+2\sum_{i<j}\omega_i\omega_j,\\
PQv&=A_0-A_{-1}+\omega_1\omega_0-\omega_1\omega_{-1},\\
PRv&=(\omega_0+\omega_1+\omega_{-1})\omega_+,
\end{aligned}
\tag{11}
\]
where \(A_i=(L_{-2}^{(i)})^2v\). There is no \(A_+\) in (9): its coefficient would require two fourth-mark creations and is divisible by \(\varepsilon^2\).

Substitution of (9) into the middle chain of (2) gives the concrete original bar chain
\[
\boxed{
[j]\Bigl((1+\alpha)\eta_{P^2v}
+\varepsilon\bigl((1+\alpha+\alpha^2)\eta_{PQv}
-(1-\alpha)\eta_{PRv}+q\eta_\Omega\bigr)\Bigr).
}
\tag{12}
\]
All displayed parameter factors in (12) remain in the insertion coefficient. Moving them to the leftmost \(\mathcal A\)-factor requires actual coefficient-bar homotopies and is treated next.

## The original cube return and its primitive

Let \(E_L=L_0^{(0)}+L_0^{(1)}+L_0^{(-1)}\). On the vacuum tower needed for the cube, the marked expansions above give
\[
\rho(j)=-dP+\varepsilon
\left(qQ+\Delta E_L-\Delta^{-1}R+K\right).
\tag{13}
\]
The remaining positive-mode part \(K\) kills \(v,Pv,P^2v\) in the original residual insertion. Its possible weight-four vacuum return is a multiple of the original central coefficient and vanishes in that residual state module. It is not used to remove a divided nonprimal scalar.

Before simplifying the parameter coefficients, (9) is
\[
j^2v=d^2P^2v+\varepsilon
\left(dqPQv-d\Delta^{-1}PRv+d\Delta Pv\right).
\tag{14}
\]
Use \(E_LP^2v=4P^2v=P^2v\) in characteristic three. Applying (13) to (14), the normal coefficients cancel in three separate pairs:
\[
-d(dq)+d^2q=0,\qquad
d(d\Delta^{-1})-d^2\Delta^{-1}=0,\qquad
-d(d\Delta)+d^2\Delta=0.
\]
Since \(d^3=1\), this proves the actual original state identity
\[
\boxed{
j^3v=-P^3v=-C_0-C_1-C_{-1},\qquad
C_i=(L_{-2}^{(i)})^3v.
}
\tag{15}
\]
The four marked operators commute with one another, so the mixed terms in \(P^3\) have coefficient three. The fourth-mark cube has coefficient \(\varepsilon^3=0\). Equation (15) has no \(\alpha\)- or normal-parameter term.

The coefficients \(C_i\) are retained in the original conformal insertion ideal. They are not set to zero using the cofinite \(B_1\)-action before forming their original third-divided classes. Substituting (15) into (2) gives
\[
\boxed{
d\mathcal B=\eta_{C_0}+\eta_{C_1}+\eta_{C_{-1}},
\qquad
\mathcal B=[j]\eta_{j^2v},
}
\tag{16}
\]
with the complete normal primitive \(\mathcal B\) specified by (12). This is a genuine full-current boundary for the original left orbit sum. It is not a boundary for an individual \(\eta_{C_i}\) or for \(\eta_{A_+}\).

The square state itself has a genuine ideal-coefficient primitive:
\[
d(-[j]\eta_{jv})=\eta_{j^2v}.
\tag{17}
\]
The next bar degree keeps the distinction between this state relation and the current-bearing chain (16):
\[
\boxed{
d([j|j]\eta_{jv})
=-[j^2]\eta_{jv}+[j]\eta_{j^2v}.
}
\tag{18}
\]
Thus (17) does not justify removing the second term of (18). There is also the explicit degree-three compatibility
\[
d([j|j|j]q_0)
=-[j^2|j]q_0+[j|j^2]q_0-[j|j]\eta_{jv}.
\tag{19}
\]
These are literal bar faces with the source and signs in (1), rather than a replacement by a restricted envelope.

## The coefficient-slot homotopy

The absolute bar is over \(k\), not over \(\mathcal A\). For a scalar \(f\in\mathcal A\), represented by its scalar envelope element, the exact identities are
\[
\begin{aligned}
d([f|j]m)&=f[j]m-[fj]m+[f]jm,\\
d([j|f]m)&=-[jf]m+[j](fm).
\end{aligned}
\tag{20}
\]
Because \(f\) is central in the envelope, subtraction gives
\[
\boxed{
[j](fm)=f[j]m+[f]jm
-d\bigl([f|j]m-[j|f]m\bigr).
}
\tag{21}
\]
The first term on the right has its scalar in the leftmost coefficient factor. The second is a retained scalar-bar current return.

For (12), use the four actual pairs
\[
\begin{array}{c|c}
f_r&m_r\\ \hline
1+\alpha&\eta_{P^2v}\\
\varepsilon(1+\alpha+\alpha^2)&\eta_{PQv}\\
-\varepsilon(1-\alpha)&\eta_{PRv}\\
\varepsilon q&\eta_\Omega
\end{array}
\tag{22}
\]
and define the explicit chains
\[
\begin{aligned}
\mathcal B_{\rm left}&=\sum_r f_r[j]m_r,\\
\mathcal B_{\rm coef}&=\sum_r[f_r]jm_r,\\
\mathcal H_{\rm coef}&=\sum_r([f_r|j]-[j|f_r])m_r.
\end{aligned}
\]
Their exact normal comparison is
\[
\boxed{
\mathcal B=\mathcal B_{\rm left}+\mathcal B_{\rm coef}
-d\mathcal H_{\rm coef}.
}
\tag{23}
\]
Every current label remains the actual \(j\). In particular, the normal movement of the global section is not replaced by an arbitrarily extended boundary current.

Nilpotence such as \(\varepsilon^2=0\) applies inside a single geometric coefficient ring. Products occupying distinct absolute-bar slots must first be compared by (20)–(23); they are not silently multiplied across those slots. Conversely, these extra coefficient chains do not authorize lowering the geometric normal degree of a state term. Formula (9) is an equality in the actual state module, where its normal degree is unambiguous.

The sign conversion to the plus-residue current in the complementary direct row also has an explicit homotopy:
\[
\boxed{
[j]m=-\lambda[J_V]m-[\lambda]J_Vm
+d([\lambda|J_V]m).
}
\tag{24}
\]
For \(m=\eta_{j^2v}\), its scalar-bar term includes the original cube return, since \(J_V\eta_{j^2v}=-\lambda^{-1}\eta_{j^3v}\). It cannot be omitted when the two current conventions are compared.

## The strict-boundary reduction and its domain limit

At \(z=0\), the current \(j_0\) acts on the relevant left insertions as \(-dP\). The actual boundary current \(\mathfrak p=-d^{-1}j_0\) therefore acts as \(P\). For each of the actual ideal coefficients \(\eta_{Pv},\eta_{Qv},\eta_{Rv}\), there are explicit current primitives
\[
d(-[\mathfrak p]\eta_{Pv})=\eta_{P^2v},\qquad
d(-[\mathfrak p]\eta_{Qv})=\eta_{PQv},\qquad
d(-[\mathfrak p]\eta_{Rv})=\eta_{PRv}.
\tag{25}
\]
The scalar \(-d^{-1}\) is kept inside the actual current label, so no bar balancing is suppressed.

The remaining lower state has a different domain:
\[
\eta_\Omega=Pq_0,\qquad
d(-[\mathfrak p]q_0)=\eta_\Omega.
\tag{26}
\]
This primitive is in \(F_{\rm orb}\), because \(q_0=[v/3]\) is not in the intrinsic single-dual ideal coefficient \(E_{\rm orb}\). Thus the \(+\varepsilon q\eta_\Omega\) term in (12) is not removed in \(E_{\rm orb}\) merely by calling \(P\) an outgoing row. Nor are the boundary primitives (25) asserted to extend to global currents over the smoothed family; their full normal correction is part of the problem.

This is a concrete remaining current contact of the bar-square calculation. It records the divided left vacuum row and its coefficient-slot correction, rather than replacing \(j^2v\) by a single right-hand descendant.

## Relation to the horizontal selected column

The accepted normalization-channel comparison identifies the right component of the original \(\eta_{h_2}\) at the closed boundary point with \(\eta_A\). It retains all its other marked and lower-state components. The normal bar-square column is different already at the state level: (9) contains only a right stress insertion in \(PRv\), while the selected component has right weight four.

Consequently (12) is not a direct primitive for \(\alpha z^2\eta_A\). Its right-bearing coefficient is exactly
\[
-z^2(1-\alpha)\,\Omega m,\qquad m=\eta_{\omega_+}.
\tag{27}
\]
The complementary [complete local action and balanced primitive](normal-current-tor-relation.md#an-explicit-primitive-for-the-normal-difference) supplies the actual direct relation
\[
\boxed{
d\mathcal H
=\alpha z^2\eta_{A_+}
-c(\alpha)\bigl(\Omega m+z^2\Xi m+z^2m\bigr),
\quad c(\alpha)=-\alpha+\alpha^2,\quad
\Xi=\omega_1-\omega_{-1}.
}
\tag{28}
\]
Its scalar-bar balancing and lifted vacuum contact remain as specified in that record. Equation (27) carries an extra factor \(z^2\) compared with the whole-orbit term \(c(\alpha)\Omega m\) in (28). Substituting one for the other would require division by the nilpotent normal parameter or an additional actual current relation. Neither follows from the bar filling (2).

The available exact comparison is therefore (16), (23), and (28), together with the separate original horizontal-domain homotopy. The orbit restricted-center sum has a real primitive, and the remaining bar contact has its explicit normal state and coefficient-slot formulas. No filling of the original \(\alpha z^2\eta_A\), or vanishing of the complete current return in (28), is proved here.
