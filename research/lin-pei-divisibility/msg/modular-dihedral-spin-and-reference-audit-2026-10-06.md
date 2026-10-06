# Dihedral Spin and coherent reference audit

This audit addresses the global String obstruction and the affine compatibility gate in [the dihedral assignment](root-dihedral-fermion-next-2026-10-06.md). It reuses the frozen binary comparison and the frozen cyclic-four comparison. It does not repeat their proofs or the independent actual-action gate.

Let

\[
G=D_8=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle,
\qquad t=r^2,
\]

and let $P$ be the defining real plane, with $r$ a positive quarter-turn and $s$ a reflection. The representation is $\rho=P^{\oplus24n}$, of real dimension $48n$.

## Direct global String obstruction

Put $U=P\otimes_{\mathbb R}\mathbb C$. Define complex sign characters $\alpha,\beta$ by

\[
\alpha(r)=-1,\quad\alpha(s)=1,
\qquad
\beta(r)=1,\quad\beta(s)=-1,
\]

so $\det U=\beta$. Write $x=c_1(\alpha)$ and $y=c_1(\beta)=c_1(U)$; both are killed by two. The two-dimensional representation satisfies $U\otimes\alpha\cong U$. Its second Chern class therefore gives the integral relation

\[
x^2+xy=0.
\tag{1}
\]

The character identity

\[
\psi^2U=1+\alpha-\beta+\alpha\beta
\tag{2}
\]

follows either by evaluating the five conjugacy classes or from $U\otimes U=1+\alpha+\beta+\alpha\beta$ and $\Lambda^2U=\beta$. Its total Chern class through degree four is

\[
\frac{(1+x)(1+x+y)}{1+y},
\]

whose second Chern class is $x^2+xy=0$. The splitting principle gives $c_2(\psi^2U)=4c_2(U)$, hence

\[
4c_2(U)=0\quad\text{globally on }BG.
\tag{3}
\]

Now $W=U^{\oplus12n}$ has determinant one and realification $\rho$. The complex orientation differs from the product plane orientation by $(-1)^{12n}=1$, so this identifies the oriented representations. Since $\binom{12n}{2}=6n(12n-1)$ is even,

\[
c_2(W)=12n\,c_2(U)+\binom{12n}{2}y^2=0.
\tag{4}
\]

Thus its special-unitary Spin lift has $\lambda=-c_2(W)=0$ for every $n\ge1$. This proof requires no unverified exponent assertion for $H^4(BD_8;\mathbb Z)$.

## Spin and rotation normalization

At parity, $W(t)=-I_{24n}$. The determinant-one path correction relative to positive Clifford volume is $(-1)^{12n}=1$, so the special-unitary Spin lift sends $t$ to positive volume. The four Spin lifts form a torsor under $\operatorname{Hom}(D_8,C_2)=\langle\alpha,\beta\rangle$. All four characters kill $t$, and therefore all four lifts preserve positive parity.

Central Spin-character twisting preserves $\lambda$, by the already proved central-twist calculation: the restriction of $\lambda$ to the central $BC_2$ factors through the weight-two Spin circle and is zero, and there is no mixed degree-four class on $B\operatorname{Spin}\times BC_2$. Hence all four lifts admit String structures for every $n$.

The restriction of $W$ to $\langle r\rangle$ has $12n$ copies of each quarter-turn weight $1$ and $-1$. Changing to the all-positive complex chart reverses $12n$ planes and has Spin path correction $(-1)^{6n}=1$. Therefore the initial restriction is the frozen quartic lift $s_0$. Since its parameter is $m=3n$, the good rotation lift is selected precisely by

\[
\ell(r)=n\pmod2.
\tag{5}
\]

The two globally allowed choices are $\ell=n\alpha+e\beta$, with $e\in\mathbb F_2$; their reflection value remains free.

## Local binary reference

For $h=s$ or $h=rs$, write $K_h=\langle t,h\rangle$. Its real sign representation has two characters $p,q$, each of multiplicity $24n$, with

\[
p(t)=q(t)=1,\qquad p(h)=0,\qquad q(h)=1.
\]

After pairing equal real characters, its complex representation is $12np+12nq$. The cubical presentation

\[
W|_{K_h}-24n=-3n\bigl((1-p)^3+(1-q)^3\bigr)
\]

gives, by the frozen complex spectral formula,

\[
k(g,u)=n\bigl(p(g)p(u)+q(g)q(u)\bigr).
\tag{6}
\]

Put $X=p+q$, so $X(t)=0$ and $X(h)=1$. The vacuum row is $k(t,u)=nX(u)$. The unique alternating form with this $t$ row is

\[
A(g,u)=n\bigl(p(g)X(u)+X(g)p(u)\bigr),
\]

and the normalized phase becomes

\[
k'(g,u)=nX(g)X(u).
\tag{7}
\]

The matched complex restriction theorem permits the prescribed Spin restriction to be represented by reversing an even number of paired planes. Its fixed-frame corrections vanish on every contributing full Euler pair. Consequently this description also specifies a local reference for either parity-normalized Spin choice.

On a rank-two group containing $t$, an alternating form with $t$ in its radical is zero. The final relative-extension adjustment in the frozen binary theorem therefore has no residual parameter on contributing pairs. Once the vacuum row is normalized, the comparison has the actual framed-extension character for this local action.

Equations (6) and (7) alone do not prove that the two local references extend globally. The following construction supplies that missing affine statement.

## Coherent larger-group construction

Let

\[
\widehat G=D_{16}=\langle u,s:u^8=s^2=1,\ sus=u^{-1}\rangle,
\]

and embed $G$ by $r=u^2$. Choose $j\in\{0,1\}$ with $j\equiv n\pmod2$. Extend the real action by making $u$ rotate $24n-j$ planes through $\pi/4$ and $j$ planes through $5\pi/4$, while $s$ remains the same reflection in every plane. Both rotation weights restrict to the prescribed positive quarter-turn for $r=u^2$.

Let $E_i$ be the oriented Clifford bivector of plane $i$, and let $f_i$ be its negative reflection axis. The explicit lifts

\[
\widetilde u=\prod_i\exp(w_i\pi E_i/8),
\qquad
\widetilde s=\prod_i f_i,
\qquad w_i\in\{1,5\},
\]

obey $\widetilde u^8=\widetilde s^2=1$ and $\widetilde s\widetilde u\widetilde s^{-1}=\widetilde u^{-1}$. Indeed $\sum_iw_i=24n+4j$ is even, and $24n(24n+1)/2$ is even. They define an actual Spin representation of $\widehat G$.

Its parity image is

\[
\widetilde u^4=\prod_iE_i,
\]

the positive volume element, because both weights $1$ and $5$ give $E_i$ at that power. Each changed weight multiplies $\widetilde u^2$ by $-1$, so restriction to $G$ has rotation Spin change $j=n\pmod2$, exactly (5). Replacing $\widetilde s$ by its negative realizes either value of $e$.

### Degree-four detection

Here is a complete detector for the obstruction on $\widehat G$; this calculation was also obtained by the supervising topology lane. The Lyndon--Hochschild--Serre spectral sequence for $C_8\rtimes C_2$ has total-degree-four terms of orders $8,2,2$, respectively at $(0,4),(2,2),(4,0)$. For $(2,2)$, reflection acts by minus one on $H^2(BC_8;\mathbb Z)=\mathbb Z/8$, and the invariants modulo norms have order two. Thus $|H^4(B\widehat G;\mathbb Z)|\le32$ without any assumption about differentials or extensions.

Restriction to the rotation subgroup and the two reflection classes takes the following global classes to

\[
\begin{array}{c|ccc}
&C_8&\langle s\rangle&\langle us\rangle\\\hline
P=p_1(\text{standard plane})&z^2&0&0\\
b^2\ (\text{determinant sign})&0&v^2&v^2\\
a^2\ (\text{rotation sign})&0&0&v^2.
\end{array}
\]

Here $z^2$ generates $\mathbb Z/8$, while each displayed $v^2$ generates $\mathbb Z/2$. The rotation sign has $c_1=4z$ on $C_8$, so its square vanishes there. These images generate a target of order $32$. Hence the restriction map is an isomorphism onto $\mathbb Z/8\oplus\mathbb Z/2\oplus\mathbb Z/2$, and detects every degree-four class.

On the rotation subgroup, the Spin representation extends to the Spin torus and has

\[
\lambda|_{C_8}=\frac12\sum_iw_i^2z^2
=12(n+j)z^2=0,
\]

since $n+j$ is even. Each reflection has negative real multiplicity $24n$. Pairing these into $12n$ complex sign lines gives

\[
\lambda|_{C_2}=-\binom{12n}{2}v^2=0.
\]

The detector proves $\lambda=0$ globally on $B\widehat G$. Therefore the modified action admits a genuine global String trivialization, whose restriction supplies a String trivialization on the desired good Spin lift of $G$.

### Affine normalization

Conjugation by $u$ takes $s$ to $u^2s=rs$ and fixes $t=u^4$. Because the Spin and String data are restrictions of one class on $B\widehat G$, this conjugation identifies the two restricted String data coherently. In particular, naturality of the full sigma Euler class identifies the values at $(t,s)$ and $(t,rs)$.

Their real eigenvalue multiplicities, hence their derivative-normalized theta amplitudes, are identical. There is no fixed-block frame correction because $t$ acts by minus one on every coordinate. Thus their binary vacuum-row bits are equal for this one supplied global reference. This proves equality of the required affine corrections; it is stronger than equality of independently assigned local labels.

The [independently audited restriction calculation](dihedral-global-string-restriction-audit-2026-10-06.md) gives

\[
H^3(BG;\mathbb Z)=\mathbb Z/2
\longrightarrow H^3(BK_s;\mathbb Z)\oplus H^3(BK_{rs};\mathbb Z),
\qquad c\longmapsto(c,c).
\]

If their common vacuum-row bit is one, change the global String class once by this generator; if it is zero, retain it. Both local vacuum rows then vanish simultaneously. The rotation class is unchanged because $H^3(BC_4;\mathbb Z)=0$. The frozen rank-two binary comparison now identifies both reflection restrictions with their actual local characters, while the frozen quartic comparison applies to the good rotation restriction.

This establishes the required coherent global/local matching. It does not determine which representative of the two global String classes has a chosen informal label; no such label is needed. The matching global equivalence class is unique because the displayed restriction map is injective.

## Audit result

The global obstruction vanishes for every $n$, all four Spin choices preserve positive parity, and the good rotation condition is $\ell(r)=n$. For either remaining reflection Spin choice, the modified $D_{16}$ construction produces a coherent global reference whose two local corrections agree. One global String change therefore supplies both required binary normalizations simultaneously, while retaining the good cyclic-four restriction.
