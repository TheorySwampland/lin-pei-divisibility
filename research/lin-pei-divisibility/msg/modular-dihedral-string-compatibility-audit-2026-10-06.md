# Dihedral global String compatibility audit

**PASS for every positive integer $n$.** Let

\[
G=D_8=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle,
\qquad t=r^2,
\]

act on $\rho=R^{\oplus24n}$, where $R$ is the defining real plane. Its rank is $48n$. All four Spin lifts are parity-normalized and have vanishing integral String obstruction. Relative to the canonical special-unitary lift, the two lifts giving the good rotation branch are precisely

\[
\ell(r)=n\pmod2,\qquad \ell(s)\in\mathbb F_2.
\tag{1}
\]

For either of these two Spin lifts there is a unique equivalence class of global String trivializations whose restrictions to both

\[
K_s=\langle t,s\rangle,\qquad K_{rs}=\langle t,rs\rangle
\]

have the vacuum normalization required by the frozen binary sigma comparison. The rotation restriction is simultaneously the fixed good cyclic-four class. The affine compatibility claim is proved using a String extension to an explicitly constructed order-sixteen dihedral action. It does not follow merely from the cohomological image or from two independent framed existence statements.

This note addresses the global topological and local sigma-normalization gate in [the dihedral prospect](root-dihedral-fermion-next-2026-10-06.md). Actual bosonic twisted modules and their physical centralizer operators are handled separately.

## Global String obstruction

Put $U=R\otimes_{\mathbb R}\mathbb C$. Its determinant is the reflection sign character $\beta$, and let $\alpha$ be the other sign character defined by

\[
\alpha(r)=-1,\quad\alpha(s)=1,
\qquad \beta(r)=1,\quad\beta(s)=-1.
\]

Write $x=c_1(\alpha)$ and $y=c_1(\beta)$; both are killed by two. The representation identities

\[
U\otimes\alpha\cong U,
\qquad
\psi^2U=1+\alpha-\beta+\alpha\beta
\tag{2}
\]

follow directly from their characters. The first implies

\[
x^2+xy=0,
\]

using $c_1(U)=y$ and the integral rank-two tensor formula. Computing the second Chern class of the virtual representation in (2) gives

\[
c_2(\psi^2U)=x^2+xy=0.
\]

The splitting principle gives $c_2(\psi^2U)=4c_2(U)$, so $4c_2(U)=0$ globally in $H^4(BG;\mathbb Z)$.

Now $W=U^{\oplus12n}$ has trivial determinant and gives a special-unitary lift of $\rho$. Its complex orientation agrees with the original real plane-block orientation, since the complexification of each real plane reverses the orientation of its two real copies, and there are $12n$ such pairs. The integral Chern formula is

\[
c_2(W)=12n\,c_2(U)+\binom{12n}{2}y^2=0.
\tag{3}
\]

Indeed, the first coefficient is divisible by four and $\binom{12n}{2}=6n(12n-1)$ is even. The induced Spin lift therefore has

\[
\lambda(\rho)=-c_2(W)=0.
\]

This directly proves the particular obstruction vanishes; it does not require an assumed exponent for the entire degree-four cohomology group.

## Spin choice and rotation

The special-unitary lift has positive central parity: $t$ acts as $-I$ on the complex space of dimension $24n$, and its lift is $(-1)^{12n}$ times the positive real volume, hence the positive volume. The four lifts form a torsor under

\[
\operatorname{Hom}(D_8,C_2)=\langle\alpha,\beta\rangle\cong C_2^2.
\]

All characters kill $t=r^2$, so all four retain that parity. The already proved universal central-Spin-character calculation shows that such changes preserve $\lambda$: its restriction to the central Spin kernel is zero, and $B\operatorname{Spin}\times BC_2$ has no mixed degree-four term. Thus (3) applies to every lift.

On $\langle r\rangle$, the complexification description has $12n$ weights $+1$ and $12n$ weights $-1$. Reversing the latter complex planes preserves orientation. The special-unitary path correction differs from the all-positive scalar-quarter-turn lift by $(-1)^{6n}=1$. Therefore the canonical lift restricts to $s_0$ of [the frozen quartic theorem](../work/quartic-fermion-sigma-comparison.md). In that theorem $m=3n$, and its good branch is $s_{m\bmod2}$. Twisting by $\ell$ changes this branch by $\ell(r)$, proving (1). The value of $\ell(s)$ remains free.

## String-choice restriction

The independently reviewed [restriction audit](dihedral-global-string-restriction-audit-2026-10-06.md) proves

\[
H^3(BG;\mathbb Z)=\mathbb Z/2,
\qquad
\operatorname{res}_{K_s,K_{rs}}(c)=(c,c)
\in(\mathbb Z/2)^2.
\tag{4}
\]

One explicit generator is the factor set of the central extension $D_{16}\to D_8$. In normal-form coordinates $g=r^a s^b$, $h=r^c s^d$, with $0\le a,c<4$ and $b,d\in\{0,1\}$, it is

\[
\beta_0(g,h)=(-1)^{\left\lfloor(a+(-1)^b c)/4\right\rfloor}.
\tag{5}
\]

Its torus factor is minus one on $(t,s)$ and on $(t,rs)$. Thus a global String change flips both binary vacuum signs together. It cannot repair unequal signs. Equivalently, if the two required local classes differ from restrictions of one global reference by $e_s,e_{rs}\in\mathbb F_2$, the invariant affine obstruction is

\[
\mathcal O=e_s+e_{rs}.
\tag{6}
\]

This bit is independent of the global reference. The restriction map alone does not determine it. The rotation subgroup has $H^3(BC_4;\mathbb Z)=0$, so a global String change leaves its equivalence class fixed.

## Degree-four detection for the larger group

Let

\[
\widehat G=D_{16}=\langle u,s:u^8=s^2=1,\ sus=u^{-1}\rangle.
\]

Restriction gives an isomorphism

\[
\boxed{
H^4(B\widehat G;\mathbb Z)
\xrightarrow{\ \cong\ }
H^4(BC_8;\mathbb Z)\oplus H^4(B\langle s\rangle;\mathbb Z)
\oplus H^4(B\langle us\rangle;\mathbb Z)
\cong\mathbb Z/8\oplus(\mathbb Z/2)^2.}
\tag{7}
\]

Here is a direct proof, including the integral detection assertion. The Lyndon–Hochschild–Serre spectral sequence for $C_8\rtimes C_2$ has only three possibly nonzero terms in total degree four. They are

\[
E_2^{0,4}=\mathbb Z/8,\qquad
E_2^{2,2}=H^2(C_2;(\mathbb Z/8)_{-})=\mathbb Z/2,
\qquad E_2^{4,0}=\mathbb Z/2.
\]

Inversion is trivial on $H^4(BC_8;\mathbb Z)$ and is minus one on $H^2$. The cyclic resolution computes the middle group as the order-two invariants modulo the zero norm map. The spectral sequence therefore bounds the order of $H^4(B\widehat G;\mathbb Z)$ by $32$, independently of its differentials or extension problems.

There are three actual characteristic classes that surject under the displayed restriction. Let $P_0=p_1$ of the usual real plane, let $b$ be the first Chern class of its determinant character, and let $a$ be that of the rotation sign character $u\mapsto-1$, $s\mapsto1$. If $z$ generates $H^2(BC_8;\mathbb Z)$ and $v$ generates the corresponding group on a reflection, their restrictions are

\[
P_0\longmapsto(z^2,0,0),\qquad
b^2\longmapsto(0,v^2,v^2),\qquad
a^2\longmapsto(0,0,v^2).
\]

For $P_0$, a reflection splits the plane as $1\oplus\mathrm{sign}$ and hence has zero $c_2$ after complexification. For $a^2$, the rotation restriction is $(4z)^2=0$ in $H^4(BC_8;\mathbb Z)$. These images generate a group of order $32$. The upper bound proves (7). Thus these three cyclic restrictions really do detect the full integral obstruction for this larger group.

## Modified rotation and String extension

Fix either good Spin lift in (1), and put $N=24n$ and $\delta=n\bmod2$. On the $N$ real planes, extend the orthogonal action to $\widehat G$ as follows. Let $s$ retain the usual reflection on every plane. Let $u$ rotate by $\pi/4$ on every plane except that, if $\delta=1$, it rotates by $5\pi/4$ on one plane. Write the corresponding odd weights as $a_j$, so all are one except for the optional single five. Since both angles square to $\pi/2$ modulo $2\pi$, the subgroup $\langle u^2,s\rangle$ acts by exactly the original $D_8$ representation.

Use an oriented orthonormal basis $(e_j,f_j)$ on each plane, with negative Clifford squares. A lift of the rotation is

\[
\widehat u=\prod_{j=1}^{N}
\exp\left(\frac{a_j\pi}{8}e_jf_j\right).
\tag{8}
\]

A lift of the simultaneous reflection is one of the two signs of $\widehat s=f_1\cdots f_N$. It squares to $(-1)^{N(N+1)/2}=1$. Moreover,

\[
\widehat u^8=(-1)^{\sum_j a_j}=1,
\qquad
\widehat s\widehat u\widehat s^{-1}=\widehat u^{-1}.
\]

Thus (8) and the chosen sign of $\widehat s$ define an actual Spin homomorphism on $\widehat G$. Replacing one weight one by five changes $\widehat u^2$ by $-1$, so the restricted rotation lift is precisely $s_\delta$. The sign of $\widehat s$ can be chosen to match either value of $\ell(s)$. Hence both good $D_8$ Spin lifts extend. Also $\widehat u^4$ is the positive volume, so the same parity normalization is retained.

The integral String obstruction of this extended Spin representation vanishes. On $C_8$, the weights define a Spin circle cocharacter because their sum is even. Its half-Pontryagin class is

\[
\lambda|_{BC_8}
=\frac12\sum_j a_j^2\,z^2
=12(n+\delta)z^2=0\in\mathbb Z/8.
\tag{9}
\]

The last equality uses that $n+\delta$ is even. Each of $s$ and $us$ is a reflection on every real plane, so its negative eigenspace has dimension $N=24n$. Pairing equal real characters gives $12n$ complex sign lines and $12n$ trivial lines. Their determinant is trivial and their second Chern class is $\binom{12n}{2}v^2=0$. The induced Spin lift has zero $\lambda$, and central Spin-character invariance gives the same answer for the actual lift in (8). By the integral isomorphism (7),

\[
\lambda(\widehat\rho)=0\in H^4(B\widehat G;\mathbb Z).
\tag{10}
\]

Thus an actual global String class on the larger representation exists. The single-plane modification is essential for odd $n$: the unmodified rotation would have nonzero restricted class $12nz^2$ on $C_8$.

## Affine compatibility from one global class

Choose any String class $\widehat\ell$ on the lifted $\widehat G$ representation, and restrict it to $G=\langle u^2,s\rangle$. This supplies one specific global reference $\ell_0$. Its two binary references are therefore restrictions of the same global data, rather than separately chosen cubical origins.

Conjugation by $u$ fixes $t=u^4$ and sends $s$ to $u^2s=rs$. The sigma Euler class attached to $\widehat\ell$ is one actual Borel class. Its HKR character is invariant under simultaneous conjugation. Consequently its values satisfy the exact equality

\[
E_{\widehat\ell}(t,s)=E_{\widehat\ell}(t,rs).
\tag{11}
\]

This uses only the defining conjugation invariance of a character of a global class. It assumes no physical trace comparison or additional Tate expansion theorem.

At either pair the real joint multiplicities are $m_{10}=m_{11}=24n$, $m_{00}=m_{01}=0$. In the derivative-normalized convention of [the frozen framed theorem](../work/framed-sigma-comparison.md#local-normalization), the common nonzero theta factor is

\[
\mathcal M=
\left(\frac{\theta_2}{\eta^3}\right)^{12n}
\left(\frac{\theta_3}{\eta^3}\right)^{12n}.
\]

Dividing (11) by this same nonzero factor gives equality of the two actual local phase bits,

\[
P_{\ell_0}(t,s)=P_{\ell_0}(t,rs).
\tag{12}
\]

There is no fixed real summand at these pairs, so no fixed-suspension frame correction enters this equality.

For a rank-two binary group $K=\langle t,h\rangle$, the frozen theorem identifies its vacuum row as a linear function that vanishes at $t$. Its required normalization is equivalent to the single equation $P(t,h)=0$. Its nonzero $H^3(BK;\mathbb Z)$ class changes this sign, so exactly one local String equivalence class has the required normalization for the fixed Spin lift. Once normalized, no further disjoint-pair correction for a specified actual framed extension is possible or necessary: an alternating form on a rank-two space with $t$ in its radical is zero. Thus the normalized local class is exactly the one used by the frozen binary comparison.

Equation (12) therefore computes the affine obstruction (6): it is zero. If its common bit is zero, take $\ell=\ell_0$. If it is one, take

\[
\ell=\ell_0+[\beta_0],
\tag{13}
\]

using the explicit cocycle (5). This is a single global String correction, and it makes both local vacuum signs positive simultaneously. The injectivity in (4) makes the resulting global equivalence class unique for the chosen good Spin lift. Since the rotation subgroup has zero third integral cohomology, its fixed good String class is unchanged.

The auxiliary overgroup uses the embedding $r=u^2$. This is distinct from the quotient homomorphism $D_{16}\twoheadrightarrow D_8$ used to represent the cocycle (5); the same abstract order-sixteen group serves two different purposes.

This is a construction and a computation of the affine offset. Independent local framed existence, agreement only on central parity, or the diagonal image in (4) by itself would not prove (12).

## Review and limit

The finite-group reader independently checked (4), the explicit cocycle (5), its two restrictions, and the affine invariant (6). It also independently verified the integral degree-four detection proof (7). A separate reused reader independently obtained the global Adams-operation proof (2)–(3), the four lifts, and condition (1), and saved its [Spin and coherent-reference audit](modular-dihedral-spin-and-reference-audit-2026-10-06.md). The modified larger-group construction was independently proposed by another mathematical reader, whose [complete construction](modular-dihedral-global-string-construction-2026-10-06.md) also checks the reflection obstruction through $\lambda\bmod2=w_4$.

The author read this complete saved file and passed it. Both the finite-group reader and the independent construction reader then read the entire saved file and returned **PASS with no correction**, including the affine normalization and its stated scope. The author also read and passed both saved companion proofs. No new numerical test was required for this global existence and compatibility argument.

The substantive global gate is resolved for both good Spin choices and every positive $n$. This note does not assert a physical extension theorem, identify reflection lattices, or claim a complete dihedral spectral/physical comparison. Those remaining statements require their own actual-action and trace proofs.

## Canonical theorem readback

**PASS.** The entire saved [dihedral fermion sigma comparison](../work/dihedral-fermion-sigma-comparison.md) was read as a complete assembled theorem. The frozen framed, quartic, and quaternion proofs were used through their stated conclusions; their proofs were not reopened. The already reviewed physical constituent supplies the actual action, reflection lattice, mixed-sector intertwiner, and scalar-independent zero traces. Their use in the assembled extension and comparison has the required hypotheses and scope.

The new reflection-target paragraph supplies the precise binary applicability check. Relative to $D_{12n}\perp D_{12n}$, the $0,v$ sectors have zero $1/16$ support, and the $s,c$ sectors have full support on their real fermion block of length $24n$. For even $n$, the glue $00,ss,s0,0s$ therefore gives the four support words $00,11,10,01$. For odd $n$, the glue $00,ss,cv,vc$ gives the same four words. Its zero-support algebra is exactly $V_{D_{12n}}\otimes V_{D_{12n}}$, and the support code is the same $K_h$ acting in the binary restriction. Its weights are divisible by eight, it contains parity, and its total length is divisible by sixteen. Thus the local framed theorem applies to the specified actual reflection orbifold, with the fixed positive-parity Spin data. A different Ising frame is not being substituted.

The actual-extension argument is correctly ordered. Full quotient-anomaly vanishing and fixed-point strong rationality precede the module-category statement; every nonvacuum simple has positive weight, including the boundary $n=1$ with rotation minimum one and reflection minimum $3/2$. The established self-braiding argument then supplies integral magnetic grading and the actual holomorphic extension before its character average is used. Both coherent discrete-torsion choices have the same character because their differing pair traces are all zero.

The saved global normalization agrees with the fully reviewed construction above. In particular, the modified order-sixteen Spin/String extension computes the affine offset, the binary vacuum condition fixes each local class, and the diagonal restriction map gives a unique matching global equivalence class for each good Spin lift. All three local comparisons consequently restrict from one global datum.

The three maximal abelian subgroup squares have union of size $3\cdot16-2\cdot4=40$. With denominators eight, four, and two for the full group, its maximal abelian subgroups, and parity, respectively, their inclusion–exclusion gives exactly the factor $1/2$ in equation (13). The text confines that identity to normalized character sums. It then correctly obtains the common factor $\eta^{-48n}=\Delta^{-2n}$ and the actual character relation. The three lattice critical coefficients are divisible by $24$, so their indicated combination divided by two is divisible by $12$.

At $n=1$, the stated lattice current dimensions give $(624+2\cdot552-1128)/2=300$ and character $j-444$. The initial overbroad sharpness wording was corrected to the precise statement that divisor $24$ does not hold throughout this family. The updated introduction, Spin-character notation, anomaly coefficient map, and equation (13) were then read back and passed. No mathematical correction or further test is required. The complete canonical theorem is ready to freeze.
