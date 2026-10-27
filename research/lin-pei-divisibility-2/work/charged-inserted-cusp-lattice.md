# Charged inserted cusp lattice

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) was reread in full, together with the current Next step. This note continues the [actual inserted modular transform](charged-inserted-modular-transform.md), keeping its original coevaluation and trace component. It identifies the full carrier with a signed permutation representation on primitive vectors modulo \(2m\), gives explicit transport to every cusp, and isolates the finite twisted-trace test needed to retain the original conductor at the constant term. Elliptic fixed-point equations alone supply no extra divisibility of that component.

## Original component

Keep

\[
h=nm,\qquad N=2h,\qquad k=2N-1=4nm-1,
\qquad m>\max(2n,3)\text{ prime}.
\tag{1}
\]

Write \(w=\mathcal W_{Q,0}=\mathcal C_{Q,0}+r\mathcal C_{Q,0}\), a square-bracket homogeneous state of weight \(k\) in \(U\otimes A^R\). For the actual \(U\)-modules \(U_{a,b}\), let

\[
\begin{aligned}
x_{a,b}&=\operatorname{Tr}_{U_{a,b}\otimes A^R}
o(w)q^{L_0-N},\\
y_{a,b}&=\operatorname{Tr}_{U_{a,b}\otimes A(R)^+}
o(w)q^{L_0-N},\\
z_{a,b}&=\operatorname{Tr}_{U_{a,b}\otimes A(R)^-}
o(w)q^{L_0-N}.
\end{aligned}
\tag{2}
\]

The selected Ward scalar remains

\[
\boxed{b_{N-1}=[q^0]x_{1,0}.}
\tag{3}
\]

The modular matrices are exactly the tensor product of

\[
(S_U)_{(a,b),(c,d)}=m^{-1}\zeta_m^{-(ad+bc)},
\qquad (T_U)_{(a,b),(a,b)}=\zeta_m^{ab},
\tag{4}
\]

with the three-dimensional inserted reflection matrices in the preceding note. Since \(k\) is odd, every component is antisymmetric under \((a,b)\mapsto(-a,-b)\); the \((0,0)\) component is zero. This uses charge conjugation, not unitarity.

Let \(\mathcal O\) be a DVR above two or three containing the roots of unity used below. The source conductor is written \(\pi^\delta\). It means the conductor of the original top coevaluation and actual state products, not a perfect integral pairing. We do not replace it by an unspecified conductor for all transformed modules.

## Exact cusp transport

Make the tame first-factor Fourier transform and use the normalized reflection coordinates

\[
\begin{aligned}
G_{\mathrm A}(a,j)&=\sum_b\zeta_m^{jb}x_{a,b},\\
G_{\mathrm B}(a,j)&=\frac12\sum_b\zeta_m^{jb}(y_{a,b}+z_{a,b}),\\
G_{\mathrm C}(a,j)&=\frac12\sum_b\zeta_m^{jb}(y_{a,b}-z_{a,b}).
\end{aligned}
\tag{5}
\]

The factors \(1/2\) in this change of coordinates are retained. They are not consequences of an integral reflection projector. Direct substitution in (4) gives

\[
\begin{array}{c|c|c}
&\text{first index}&\text{reflection index}\\ \hline
S&(a,j)\mapsto(j,-a)&\mathrm A\leftrightarrow\mathrm B,
\quad\mathrm C\mapsto\mathrm C\\
T&(a,j)\mapsto(a,j+a)&\mathrm B\leftrightarrow\mathrm C,
\quad\mathrm A\mapsto\mathrm A.
\end{array}
\tag{6}
\]

For example, the sum over \(b\) in the \(S\)-transform equals
\(m\delta_{c,j}\); this cancels the \(1/m\) in (4) and leaves the Fourier index \(-a\).

Set \(L=2m\), and identify the reflection labels with nonzero vectors modulo two:

\[
\epsilon_{\mathrm A}=(0,1),\qquad
\epsilon_{\mathrm B}=(1,0),\qquad
\epsilon_{\mathrm C}=(1,1).
\tag{7}
\]

The Chinese remainder theorem identifies a label \(((a,j),\epsilon)\), with \((a,j)\ne(0,0)\), with a primitive row vector

\[
v\in(\mathbb Z/L)^2,
\qquad v\bmod m=(a,j),\quad v\bmod2=\epsilon.
\tag{8}
\]

Here primitive means that its coordinates generate \(\mathbb Z/L\). With the standard weight-\(k\) slash action, equations (6) become

\[
\boxed{G_v|_k M=G_{vM},\qquad G_{-v}=-G_v
\quad(M\in\operatorname{SL}_2(\mathbb Z)).}
\tag{9}
\]

This is the complete charge-antisymmetric representation, of dimension
\(3(m^2-1)/2\). No invariant sum has replaced the original coordinate.

Take

\[
v_0=(m+1,m),\qquad f=G_{v_0}=G_{\mathrm A}(1,0).
\tag{10}
\]

Its stabilizer modulo \(L\) is conjugate to \(\Gamma_1(L)\). Indeed \(v_0\) is primitive, and the action of \(\operatorname{SL}_2(\mathbb Z)\) on primitive vectors modulo \(L\) is transitive. If a cusp is represented by \(M\in\operatorname{SL}_2(\mathbb Z)\), its exact expansion is

\[
\boxed{f|_k M=G_{v_0M}.}
\tag{11}
\]

For \(v_0M=(u,v)\), the cusp width is

\[
w_M=\frac{L}{\gcd(u,L)}\in\{1,2,m,2m\},
\tag{12}
\]

because \((u,v)T^t=(u,v+ut)\). The expansion in (11) uses the ordinary local parameter \(q^{1/w_M}\). There is no additional width or weight normalization factor in its coefficients. The orbit is all primitive vectors, so coefficientwise integrality at every cusp is equivalent to coefficientwise integrality of the finite family (5).

At infinity, the \(T\)-phase of \(x_{1,b}\) is \(\zeta_m^b\), so only \(b=0\) has a constant term. Thus

\[
\boxed{[q^0]f=[q^0]x_{1,0}=b_{N-1}.}
\tag{13}
\]

The scalar form \(f\) is a cusp-transport carrier for precisely the desired coefficient, although its full series is the sum in (10).

## Elliptic equation

The stabilizer of a primitive vector modulo \(L\) has no elliptic element. A matrix stabilizing such a vector has trace \(2\bmod L\); a matrix stabilizing its sign class has trace \(\pm2\bmod L\). An elliptic element of \(\operatorname{SL}_2(\mathbb Z)\), apart from the central matrices, has trace \(0\) or \(\pm1\). Since \(L\geq10\), these cannot agree. The original scalar component therefore has no elliptic stabilizer that would force its value to vanish.

One can see the same fact directly in the full vector equations while retaining the strongest stable integral sublattice. Write the raw reflection coordinates as

\[
\mathsf A=2x,\qquad\mathsf B=y+z,\qquad\mathsf C=y-z.
\tag{14}
\]

On the charge-antisymmetric first-factor space, \(S_U^2=-1\). Since \(k\equiv3\pmod4\), the equation at \(\tau=i\) asks for the eigenvalue \(i\) of the full \(S\)-matrix. For any integral antisymmetric vector \(a\), the abstract value vector

\[
\mathsf A=2a,\qquad
\mathsf B=-iS_U\mathsf A,\qquad
\mathsf C=0
\tag{15}
\]

satisfies that equation after adjoining \(i\). All three coordinates lie in \(2\mathcal O\), while the original \(x=a\) can have a unit coordinate.

Likewise let \(\rho=e^{2\pi i/3}\), \(M_U=S_UT_U\), and
\(\lambda=(\rho+1)^{-k}\). Then \(M_U^3=-1\) on the antisymmetric space and \(\lambda^3=-1\). The \(ST\)-equation at \(\rho\) is satisfied by

\[
\mathsf A=2a,\qquad
\mathsf B=\lambda^{-1}M_U\mathsf A,\qquad
\mathsf C=\lambda^{-2}M_U^2\mathsf A.
\tag{16}
\]

Again the raw coordinates lie in \(2\mathcal O^3\). Equations (15)–(16) are algebraic witnesses for the local matrix equations, not assertions about periods or values of an actual VOA form at a complex multiplication point. They show that those equations do not themselves create an extra factor on \(x\). A global Fourier-series witness is given in [the Eisenstein obstruction](charged-inserted-eisenstein-obstruction.md).

## Actual twisted operator

The Fourier transform in (5) has an actual module interpretation. Let \(W=V^{\otimes m}\), with the physical permutation \(g\). Its canonical \(g^a\)-twisted module decomposes over \(U=W^{C_m}\) as

\[
W(g^a)=\bigoplus_b U_{a,b},\qquad
\phi_a(g^j)|_{U_{a,b}}=\zeta_m^{jb}.
\tag{17}
\]

The lift is the type-zero normalization already fixed by the cyclic module matrices. These decompositions and their modular transport use [van Ekeren–Möller–Scheithauer, Theorems 2.1, 2.3 and 5.13](https://arxiv.org/html/1507.08142v3), as in the preceding note. The state inserted below remains the original Casimir; no twisted lowest-space coevaluation is substituted.

Put \(c=\mathcal C_{Q,0}\). On the modules twisted by \(R\) in the second factor, the grade-preserving mode of the \(r\)-odd part of \(c\) is absent. The first component of \(c\) belongs to \(U\), so it is invariant under every physical permutation twist. Consequently,

\[
o_{\mathrm{tw}}(rc)=o_{\mathrm{tw}}(c),\qquad
\boxed{o_{\mathrm{tw}}(w)=2o_{\mathrm{tw}}(c).}
\tag{18}
\]

For the square-bracket homogeneous state, this statement is applied componentwise in ordinary weight, exactly as for the original zero mode. Hence the three transported functions are the literal traces

\[
\begin{aligned}
G_{\mathrm A}(a,j)
&=\operatorname{Tr}_{W(g^a)\otimes A^R}
\bigl(\phi_a(g^j)\otimes1\bigr)o(w)q^{L_0-N},\\
G_{\mathrm B}(a,j)
&=\operatorname{Tr}_{W(g^a)\otimes A(R)}
\bigl(\phi_a(g^j)\otimes1\bigr)o_{\mathrm{tw}}(c)q^{L_0-N},\\
G_{\mathrm C}(a,j)
&=\operatorname{Tr}_{W(g^a)\otimes A(R)}
\bigl(\phi_a(g^j)\otimes R\bigr)o_{\mathrm{tw}}(c)q^{L_0-N}.
\end{aligned}
\tag{19}
\]

The last two lines cancel the formal half in (5) at the level of complex traces. They do not prove that \(o_{\mathrm{tw}}(c)\) preserves an integral module at the original conductor. In particular integrality of the ordinary characters of the modules in (17) supplies no integrality of this inserted operator.

Equation (19) is a concrete all-cusp coefficient test: at every finite energy, apply the original cleared Casimir to these actual permutation-twisted and reflection-twisted modules, with the displayed lifts, and test the resulting traces. It keeps both the original coevaluation conductor and any additional twisted-module conductor visible.

## Constant-term criterion

The constant term requires only the finite energy \(L_0=N\). Write

\[
X_{a,b}=[q^0]x_{a,b},\qquad
Y_{a,b}=[q^0]y_{a,b},\qquad
Z_{a,b}=[q^0]z_{a,b}.
\tag{20}
\]

The exact \(T\)-phases imply

\[
\boxed{Z_{a,b}=0\text{ for all }(a,b),\qquad
X_{a,b}=Y_{a,b}=0\text{ unless }ab=0\pmod m.}
\tag{21}
\]

The first assertion uses the phase \(-\zeta_m^{ab}\ne1\), since \(m\) is odd. Therefore

\[
\begin{aligned}
[q^0]G_{\mathrm A}(a,j)&=\sum_b\zeta_m^{jb}X_{a,b},\\
[q^0]G_{\mathrm B}(a,j)
=[q^0]G_{\mathrm C}(a,j)&=
\frac12\sum_b\zeta_m^{jb}Y_{a,b}.
\end{aligned}
\tag{22}
\]

As \(1/m\) is integral at two and three, Fourier inversion is integral there. It follows that the exact criterion for every cusp constant of \(\pi^\delta f\) to be integral is

\[
\boxed{
\begin{gathered}
\pi^\delta X_{a,0},\ \pi^\delta X_{0,a}\in\mathcal O,\\
\pi^\delta Y_{a,0},\ \pi^\delta Y_{0,a}\in2\mathcal O
\qquad(a\ne0).
\end{gathered}}
\tag{23}
\]

The zero pair vanishes by antisymmetry. Pairing \(a\) with \(-a\) reduces the second line to \(m-1\) finite tests. For \(a\ne0\), its first family is simply

\[
[q^0]G_{\mathrm B}(a,j)
=[q^0]G_{\mathrm C}(a,j)=\frac12Y_{a,0},
\tag{24}
\]

independent of \(j\); the second family is its tame Fourier counterpart on \(a=0\).

If the first line of (23) has already been proved at the source conductor, the second line is the entire additional constant-term condition. Over a DVR above three it is ordinary integrality because two is a unit. Over a DVR above two it is the exact divisibility needed for the unaveraged twisted traces in (19). A full magnetic order controls the original \(X_{a,0}\) traces; it does not automatically supply the electric \(X_{0,a}\) traces or either \(Y\)-family. Those remain separately stated hypotheses.

If \(\pi^\delta Y\) is known integral, the obstruction in the second line of (23) lies in \((\tfrac12\mathcal O)/\mathcal O\), equivalently \(\mathcal O/2\mathcal O\). Without that joint conductor premise it need not be a two-torsion obstruction at the source normalization: the actual twisted trace may have a larger denominator. For full Fourier-series integrality, replace the second line by the coefficientwise conditions

\[
\pi^\delta(y_{a,b}+z_{a,b}),\quad
\pi^\delta(y_{a,b}-z_{a,b})\in2\mathcal O((q^{1/L})),
\tag{25}
\]

and require coefficientwise integrality of all \(\pi^\delta x_{a,b}\). This is precisely the strongest stable sublattice \(2\mathcal O^3\) in the raw coordinates (14); the preceding note's index-two stable enlargement has not been mistaken for it.

## Remaining arithmetic input

At \(t=0\), the Ward state is the actual integer-valued specialization \(\mathcal C_Q(0)\), so no new factorial denominator is introduced by the present argument. Passing to other coefficients of \(\mathcal C_Q(t)=\sum_a t^a\mathcal C_{Q,a}/a!\) still requires the finite factorial conversion and its conductor from the preceding note.

The [actual twisted-mode identity](charged-inserted-twisted-mode.md) gives a further concrete relation on the modules in (19), but retains the regular return \(\mathcal C_{P,-1}\), the higher singular returns and the fractional mode grids. In the pure reflection specialization, its odd coefficient functions vanish identically, so the relation contains no additional charged Ward coefficient. That calculation does not establish the second line of (23) at the original conductor.

Criterion (23) is sharp normalization information, not a sufficient arithmetic hypothesis for divisibility of \(b_{N-1}\). Even the stronger coefficientwise condition (25), holomorphy at every cusp, and the exact representation (9) admit a target constant that is a unit at both two and three, as [the companion construction](charged-inserted-eisenstein-obstruction.md) proves. A successful modular argument must therefore use an additional actual state-product, coevaluation, spectral or geometric integrality constraint beyond this all-cusp Fourier lattice. The universal proposition remains unresolved.
