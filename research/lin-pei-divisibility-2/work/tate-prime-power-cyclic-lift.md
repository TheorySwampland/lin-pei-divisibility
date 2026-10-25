# Tate prime-power cyclic lift

Continuation: [the selected coefficient Bockstein](selected-tate-bockstein.md) proves that the separately constructed prime-power cycles below are not an automatic coefficient-compatible tower. For the prescribed nodes at orders two, three and four, a compatible closed lift to the squared coefficient order exists exactly when the selected scalar phase is zero. The existence and normalization statements here remain at each stated coefficient order.

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. This note constructs a constant-coefficient scalar Tate deck cycle of every prime-power order, including order four. It uses the actual power-substituted Tate function \(Z(z^m,Q^m)\), rather than a polynomial in the original zeta generator. The construction includes normalized negative cyclic chains, an integral deck homotopy, and strict nodal branch normalization. It retains the unit residue; it does not cancel the selected Lin–Pei phase or identify the scalar diagram with the native chiral object.

The initial power construction changes the quarter-order nodal class. An explicit integral elliptic correction removes that change, after which the full nodal cycle is homotopic in the strict branch kernel to the earlier cycle with interpolation coefficient \(e^4\).

## Coefficient and geometric convention

Let \(R\) be the standing coefficient DVR above \(p\), let \(a\ge1\), and put

\[
m=p^a,\qquad k=R/mR.
\tag{1}
\]

All differentials fix \(Q\). The moving point \(t\) and the cover coordinate \(z\) are variables. Normalized bars are relative to \(k\), or relative to \(k[[Q]]\) after coefficientwise extension and \(Q\)-completion. Write

\[
D=b+uB,\qquad |u|=-2.
\tag{2}
\]

The accepted integral Tate zeta function and theta ratio satisfy

\[
\begin{aligned}
Z(z,Q)&=\frac z{z-1}
-\sum_{r\ge1}\frac{Q^r}{1-Q^r}(z^r-z^{-r}),\\
Z(Qz,Q)&=Z(z,Q)-1,\\
G(Qz,t,Q)&=tG(z,t,Q),\qquad
G(z,t,0)=\frac{z-t}{z-1}.
\end{aligned}
\tag{3}
\]

The ordinary coefficient chart used for expansions has rational coefficients in

\[
k[t,t^{-1},(t-1)^{-1},z,z^{-1},(z-1)^{-1},(z-t)^{-1}]
\tag{4}
\]

and \(Q\)-adic completion. Its allowed poles are the usual marked poles and the two normalization branches. Branch specialization below is applied at \(Q=0\), when the displayed chains extend to both branches.

The substitution \(z\mapsto Qz\) is a transition in the actual Tate cover function diagram. It is **not** declared an automorphism of the naive ring (4) completed in \(Q\). The deck equations below are proved directly by reindexing convergent series. In particular, their right-hand sides have integral nonnegative \(Q\)-expansions; no negative power of \(Q\) is introduced by an unproved descent or a generic-fiber choice.

## The elementary rational power

For an auxiliary coordinate \(x\), set

\[
w=(x-1)^{-1},\qquad
\Delta_m(w)=(w+1)^m-w^m.
\tag{5}
\]

Because \(m\) is a power of \(p\),

\[
\Delta_m(w)\equiv1\pmod p.
\]

Consequently \(\Delta_m\) is a unit in \(k[w]\): its inverse is the finite nilpotent series

\[
\Delta_m^{-1}
=\sum_{j=0}^{a-1}(1-\Delta_m)^j.
\tag{6}
\]

The rational function

\[
C_m(x)=\frac{x^m}{x^m-1}
=1+\frac{w^m}{\Delta_m(w)}
\tag{7}
\]

is therefore an actual polynomial in \(w\) over \(k\). Thus its apparent additional poles \(x^m=1\) do not enlarge the open complement of \(x=1\) after reduction modulo \(p^a\). This is an algebraic nilpotent-unit argument, not an assertion about the pole divisor of a characteristic-zero lift.

The elementary identities are

\[
dC_m=0,\qquad C_m(0)=0,\qquad C_m(\infty)=1,
\qquad C_m(x)+C_m(x^{-1})=1.
\tag{8}
\]

For the first identity differentiate (7) before reduction: its derivative is divisible by \(m\). Under inversion,

\[
w\longmapsto-1-w,
\tag{9}
\]

so every expression in (8) is an identity in the same one-coordinate polynomial algebra \(k[w]\). At \(m=4\), the polynomial is particularly simple:

\[
\boxed{C_4(x)=1+w^4-2w^6\quad\text{over }R/4R.}
\tag{10}
\]

## An actual elementary cyclic lift

There exists a normalized negative cyclic degree-zero cycle

\[
L_m(x)=C_m(x)+uL_{m,2}(x)+u^2L_{m,4}(x)+\cdots
\quad\text{in }C^-(k[w]/k).
\tag{11}
\]

Here all components are finite polynomial bar chains. To see this directly, use the diagonal Koszul resolution of \(k[w]\):

\[
HH_0=k[w],\qquad HH_1=k[w],dw,\qquad HH_j=0\quad(j\ge2).
\tag{12}
\]

The induced Connes map in degrees zero and one is the ordinary derivative. This follows from \(Bf=1|f\) and the integral one-coordinate Koszul comparison; it uses no factorial division. The first obstruction is \(dC_m=0\). Every subsequent obstruction is in a Hochschild group of degree at least three and vanishes by (12). Filling successively proves (11) with compatible finite \(u\)-truncations.

The first filler is explicit. For \(r\ge1\), put

\[
H_r(w)=\sum_{i=1}^{r-1}w^{r-1-i}|w|w^i,
\qquad
bH_r=r(w^{r-1}|w)-1|w^r.
\tag{13}
\]

If \(C_m=\sum_r c_rw^r\), its zero derivative says \(rc_r=0\), and one may take \(L_{m,2}=\sum_{r\ge1}c_rH_r\). For example,

\[
L_{4,2}=H_4(w)-2H_6(w).
\tag{14}
\]

Both evaluations \(w=-1,0\) send all positive normalized bar degrees to zero. Thus the full cycle, not only its leading function, has the exact branch values

\[
L_m(0)=0,\qquad L_m(\infty)=1.
\tag{15}
\]

By (8), the degree-zero negative cyclic cycle

\[
L_m(x)+L_m(x^{-1})-1
\]

has zero leading component. Its first remaining component has degree two. Equation (12), followed by the same successive filling, gives a finite-polynomial-in-each-degree chain

\[
\boxed{
DP_m=L_m(x)+L_m(x^{-1})-1,
\qquad P_m=uP_{m,3}+u^2P_{m,5}+\cdots.
}
\tag{16}
\]

The chain \(P_m\) has total degree one. Its two branch evaluations vanish automatically, since all its bar components have positive degree. These choices are made once in \(k[w]\); there is no appeal to Hochschild smoothness of the entire algebra of theta functions.

## The integral theta series of chains

Define the following degree-zero negative cyclic chain on the actual cover:

\[
\boxed{
\mathscr Z_m(z,Q)
=L_m(z)+\sum_{s\ge1}
\bigl(L_m(Q^s z)-L_m(Q^s/z)\bigr).
}
\tag{17}
\]

Each substitution in (17) is an algebra map from the elementary ring \(k[w]\). For example,

\[
w\big|_{x=Q^sz}=-(1-Q^sz)^{-1},
\]

which has an integral \(Q\)-expansion in (4).

The series converges coefficientwise in every normalized bar degree. The degree-zero component is \(O(Q^{ms})\) in each positive-\(s\) summand, since \(C_m(x)\) vanishes to order \(m\) at zero. For a bar of degree \(2j>0\), each barred polynomial can be reduced by its value at \(w=-1\). Under \(x=Q^sz\), the resulting barred factor is \(O(Q^s)\); the entire bar is therefore \(O(Q^{2js})\). The same argument applies to \(x=Q^s/z\). Thus only finitely many summands contribute to a fixed coefficient of \(Q\) and \(u\).

In particular \(D\mathscr Z_m=0\). Its leading function is

\[
\begin{aligned}
[u^0]\mathscr Z_m
&=C_m(z)+\sum_{s\ge1}
\bigl(C_m(Q^sz)-C_m(Q^s/z)\bigr)\\
&=Z(z^m,Q^m).
\end{aligned}
\tag{18}
\]

The last equality is obtained by expanding \(C_m(Q^sz)\) geometrically and summing over \(s\); it is exactly the integral Fourier series (3) after the power substitution. Consequently

\[
dZ(z^m,Q^m)=0\quad\text{over }k,
\tag{19}
\]

with \(Q\) fixed. This is the additional geometric relation absent from the free three-generator model.

The deck calculation is an identity of the actual chains. Reindexing (17) gives

\[
\begin{aligned}
\mathscr Z_m(Qz,Q)
&=\mathscr Z_m(z,Q)-L_m(z)-L_m(z^{-1})\\
&=\mathscr Z_m(z,Q)-1-DP_m(z).
\end{aligned}
\tag{20}
\]

No negative \(Q\)-power occurs: the only positive-series term whose index drops to zero is \(L_m(z^{-1})\), already defined in the same rational elementary chart. This proves the integral deck identity without assuming that an arbitrary substitution acts on the naive completed coordinate ring.

## The prime-power deck cycle

Use the integral odd Chern cycle \(\chi\), the integral cyclic product \(\star\), and the universal multiplicative primitive \(A(t,G)\) from the [prime-order construction](tate-deck-cyclic-lift.md):

\[
D\chi(a)=0,\qquad
DA=\chi(tG)-\chi(t)-\chi(G),\qquad A(t,1)=0.
\tag{21}
\]

Those constructions are integral before reducing coefficients. Set

\[
F_m=\mathscr Z_m-1,
\qquad
X_m=\chi(G)+F_m\star\chi(t),
\qquad
J_m=A-P_m(z)\star\chi(t).
\tag{22}
\]

The degree of \(X_m\) is one and the degree of \(J_m\) is two. The product identity for \(D\), (20), and the theta multiplier give

\[
\boxed{DX_m=0,\qquad (T-1)X_m=DJ_m.}
\tag{23}
\]

Indeed, \((T-1)F_m=-1-DP_m\), so the \(\chi(t)\) contribution from (21) cancels the scalar \(-1\) contribution exactly. Iterating the displayed \(J_m\) gives the compatible homotopies for every deck power, as in the earlier infinite-cyclic construction.

The leading Hochschild form is the explicit geometric differential

\[
\boxed{
\alpha_m=d\log G+
\bigl(Z(z^m,Q^m)-1\bigr)d\log t.
}
\tag{24}
\]

It is closed by (19), and its deck invariance is already strict at the differential-form level. Equation (23) is stronger: it is an actual normalized bar lift with its deck homotopy.

## Nodal branch normalization and residue

At \(Q=0\), write

\[
g=\frac{z-t}{z-1},\qquad
e=\frac{g-1}{t-1}=-\frac1{z-1}.
\tag{25}
\]

The node branches are \(z=0,\infty\), equivalently \(g=t,1\). Equations (15), (17), and (22) give the full strict branch evaluations

\[
\begin{array}{c|cc}
&z=0&z=\infty\\ \hline
G& t&1\\
F_m&-1&0\\
X_m&0&0.
\end{array}
\tag{26}
\]

The deck homotopy at the gluing branch \(z=\infty\) is also zero: \(A(t,1)=0\), and \(P_m\) has zero branch evaluation. Thus the chain construction is compatible with strict two-branch normalization, rather than merely matching residues after an unspecified node adjustment.

The new nodal leading form is

\[
\alpha_{m,0}=d\log g-h_m^{\mathrm{pow}}d\log t,
\qquad
h_m^{\mathrm{pow}}=\frac1{1-z^m}.
\tag{27}
\]

It lies in the same normalization algebra \(S[g,g^{-1}]\), \(S=k[t,t^{-1},(t-1)^{-1}]\), without additional localization. Indeed,

\[
h_m^{\mathrm{pow}}
=\frac{(g-1)^m}{(g-1)^m-(g-t)^m},
\tag{28}
\]

whose denominator reduces modulo \(p\) to \((t-1)^m\), an already inverted geometric unit. Finite nilpotent inversion proves the assertion over \(k\). Its branch values are \(1,0\), and its full differential vanishes over \(k\).

The normalized vertical residue of (24) at the auxiliary divisor is one. The correction is a multiple of \(dt\) and has no vertical logarithmic residue. The same holds for (27). Therefore the established residue cocycle gives

\[
\boxed{\rho(X_m)=\rho(X_{m,0})=1\in R/p^aR.}
\tag{29}
\]

For a constant coefficient module \(M_0\) killed by \(m\), tensor the universally chosen components with \(v\in M_0\). All constructions are coefficient-linear and retain residue \(v\). As before, tensoring is componentwise and is not interchanged with an arbitrary infinite product.

## An elliptic square repairs the quarter-order node

For \(m=p\), (27) agrees with the earlier Frobenius interpolation \(e^p\): modulo \(p\), the denominator in (28) is exactly \((t-1)^p\). At higher prime-power order the interpolations need not agree.

For \(m=4\), (10) and (25) give

\[
h_4^{\mathrm{pow}}=-e^4+2e^6,
\qquad
h_4^{\mathrm{pow}}-e^4=2(e^4+e^6)
\quad\text{in }S[g,g^{-1}].
\tag{30}
\]

Thus the uncorrected and old nodal leading Hochschild forms differ by

\[
-2(e^4+e^6)d\log t.
\tag{31}
\]

This is generally a nonzero element of \(HH_1(S[g,g^{-1}]/k)\), even though it is closed and has zero vertical residue. It must be corrected before asserting a negative cyclic homotopy with the old fixed leading class.

There is an actual elliptic correction with exactly that value. Put \(D_z=z\partial_z\) and \(P=-D_zZ\). The following function is integral before reduction:

\[
\begin{aligned}
Y(z,Q)
&=-\frac{D_zP+P}{2}\\
&=\frac z{(z-1)^3}
-\sum_{r\ge1}\frac{Q^r}{1-Q^r}
\left(\binom{r+1}{2}z^r-\binom r2 z^{-r}\right).
\end{aligned}
\tag{32}
\]

The second line, with integer binomial coefficients, is the definition on the integral coefficient model; no division by two is required there. Since \(P\) is deck invariant, the first expression proves that \(Y\) is deck invariant in characteristic zero, hence in the displayed torsion-free integral expansion and after every reduction. Its only marked pole is at the main mark. At the node,

\[
Y_0=\frac z{(z-1)^3}=w^2+w^3=e^2-e^3,
\tag{33}
\]

and it vanishes on both branches.

Over \(R/4R\), the following is an explicit finite normalized negative cyclic degree-zero cycle:

\[
\boxed{C_Y=2Y^2+2u(1|Y|Y),\qquad DC_Y=0,\qquad TC_Y=C_Y.}
\tag{34}
\]

Indeed,

\[
b\bigl(2(1|Y|Y)\bigr)
=4(Y|Y)-2(1|Y^2)=-B(2Y^2),
\]

while \(B(1|Y|Y)=0\) in normalized bars. The cycle vanishes on both node branches. Its nodal leading term is

\[
2Y_0^2=2(e^4+e^6).
\tag{35}
\]

Define the corrected quarter-order pair by

\[
\boxed{
\widetilde X_4=X_4-C_Y\star\chi(t),
\qquad \widetilde J_4=J_4.
}
\tag{36}
\]

Because \(C_Y\) is a deck-invariant cycle, (23), (26), and the unit residue (29) remain true for this pair. Its nodal leading function multiplying \(d\log t\) is now

\[
(e^4-2e^6)-2(e^4+e^6)=-e^4\pmod4.
\tag{37}
\]

Thus the complete leading Hochschild class of \(\widetilde X_{4,0}\) agrees exactly with the old nodal class

\[
g^{-1}|g-(e^4/t)|t
\tag{38}
\]

from [the constant torsion node construction](torsion-cyclic-node-lift.md). Both full cycles lie in its strict two-branch kernel \(K\). The previously established computation \(H_j(K,b)=0\) for \(j\ge3\) now gives an actual compatible normalized-bar homotopy to any chosen old lift \(\Xi^-_4\) with leading term (38):

\[
\boxed{
\widetilde X_{4,0}-\Xi^-_4=DV,
\qquad V=uV_4+u^2V_6+\cdots\in CC^-_2(K).
}
\tag{39}
\]

The first difference is a degree-three Hochschild cycle, filled by \(V_4\); successive differences are filled in the higher vanishing groups. This is a homotopy with the prescribed old nodal interpolation, not merely a residue comparison. Its branch components are zero throughout. It uses no change to the coefficient connection.

## Relation to the free-model obstruction

The [free-model obstruction](prime-power-deck-obstruction.md) remains valid. Its hypotheses prescribe a residue in an algebra free on \(t,G,Z\), and its proof extracts a Laurent \(G\)-coefficient before using the polynomial translation of \(Z\).

The present construction uses the additional actual function

\[
Z_m(z,Q)=Z(z^m,Q^m),
\qquad dZ_m=0,
\qquad T(Z_m)=Z_m-1
\tag{40}
\]

over \(R/p^aR\). It is not a function of the old free generator \(Z\) satisfying the hypotheses of that theorem. The power-substituted theta relation is exactly the missing input. The integral rational-polynomial lift and the chain series (17) explain why this input is legitimate on the actual marked cover even though a characteristic-zero expression would display additional torsion poles.

The result concerns constant torsion coefficients, fixes \(Q\), permits the established higher marked poles, and uses the scalar Tate cover diagram. A moving coefficient \(f(t,Q)v\) still requires \((\partial_tf)v=0\) for the original scalar connection, or the specified native coefficient transport. For quarter torsion, (36)–(39) settle the scalar comparison with the exact old nodal class. A full native mixed comparison and arithmetic cancellation of the retained residue are not consequences of that result. For larger prime powers, (23) gives a normalized scalar lift, while matching a separately prescribed nodal interpolation remains additional work.
