# Code plane character residue

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note computes the commuting comparison operators on the full character of an arbitrary actual holomorphic framed VOA. It uses the pointed coordinates already established in [the sign-compatibility theorem](framed-sign.md#complete-relative-family) and the exact Fourier character in [the elliptic-point theorem](framed-parity.md#fourier-expansion-of-an-actual-sector). The result is an exact remaining arithmetic expression, not a proof of general framed twelve-divisibility.

## Ordinary comparison plane

Let the frame length be $\ell=48n$, let its structure codes be $(C,D)$ with $C=D^\perp$, and put $s=\dim D$. Write the actual extension labels as $\lambda_\beta=[V^\beta]$ for $\beta\in D$, and write $\psi_\gamma=M_C(0,\gamma)$ for $\gamma\in\mathbb F_2^\ell/C=D^*$. The full module space and its quadratic form are

\[
\mathcal A=L\oplus S,
\qquad L=\{\lambda_\beta:\beta\in D\},
\qquad S=\{\psi_\gamma:\gamma\in D^*\},
\qquad q(\lambda_\beta+\psi_\gamma)=\langle\mathbf1+\beta,\gamma\rangle.
\tag{1}
\]

In particular, $L$ is singular, $S$ is isotropic for the polar form, and its singular kernel is $S_0=\{\psi_\gamma:|\gamma|\text{ is even}\}$, of dimension $s-1$.

Assume $s\ge3$ and choose coordinates $j_0,j_1,\ldots,j_{s-1}$ whose evaluation columns form a basis of the dual of $D$. Define

\[
u_r=\psi_{e_{j_0}+e_{j_r}}\quad(1\le r<s).
\]

These form a basis of $S_0$. For $1\le r<s$, let $\beta_r\in D$ be the unique word having value zero at $j_0$ and value $\delta_{rt}$ at $j_t$, $1\le t<s$. Then $\mathbf1,\beta_1,\ldots,\beta_{s-1}$ is a basis of $D$, and $b(\lambda_{\beta_r},u_t)=\delta_{rt}$.

Put $h=\lfloor(s-1)/2\rfloor$. For $1\le a\le h$, form dual singular planes

\[
U_a=\langle u_{2a-1},u_{2a}\rangle,
\qquad
P_a=\langle\lambda_{\beta_{2a-1}},\lambda_{\beta_{2a}}\rangle.
\tag{2}
\]

The four-dimensional spaces $P_a\oplus U_a$ are mutually orthogonal. They supply an orthogonal split of the binary module space with a residual space of dimension two or four. No tensor decomposition of the code VOA is asserted.

The plane $U_a$ consists of the even words on the three coordinates $\{j_0,j_{2a-1},j_{2a}\}$. An extension containing $U_a$ contains their even code VOA, the even algebra of three real fermions. Its weight-one currents generate $\mathfrak{sl}_2$ at level two: the three bilinears $\mathrm i\psi_i\psi_j$ have the standard $\mathfrak{so}_3$ current products, with long-coroot norm four. Thus the [triangle-current argument](paired-fermion.md#triangle-current) gives critical dimension divisible by twelve. This comparison construction is also recorded in the [code lattice comparison](code-lattice-comparison.md).

## Exact comparison character

Apply the quotient operator along $P_a$, inserting its dual $U_a$, as in [the pointed comparison criterion](pointed-character-quotient.md#comparison-criterion). For a set $R\subseteq\{1,\ldots,h\}$ put $U_R=\bigoplus_{a\in R}U_a$ and

\[
D_R=\{\beta\in D:\beta_{j_0}=\beta_{j_{2a-1}}=\beta_{j_{2a}}\text{ for every }a\in R\}.
\tag{3}
\]

This code has dimension $s-2|R|$. On the given original extension $L$, the comparison is explicitly

\[
L_R=\{\lambda_\beta:\beta\in D_R\}\oplus U_R,
\qquad
\mathsf T_R[L]=4^{|R|}[L_R].
\tag{4}
\]

Indeed, each $P_a$ lies in $L$, and quotienting removes exactly the selected $\beta_r$ basis directions. The comparison is an actual holomorphic extension with codes $(C_R,D_R)$, where $C_R=C+\langle e_{j_0}+e_{j_{2a-1}},e_{j_0}+e_{j_{2a}}:a\in R\rangle$. Nonempty $R$ gives

\[
12\mid\dim V(L_R)_n.
\tag{5}
\]

Let $a,b,c$ be the three normalized Ising characters, and put $x=a+b$, $y=a-b$, $z=\sqrt2c$. Retain the actual sign $\epsilon(\beta,\delta)$ of the original extension for disjoint codewords. Its full character is

\[
Z_V=2^{-s}\sum_{\substack{\beta,\delta\in D\\\beta\cap\delta=\varnothing}}
\epsilon(\beta,\delta)x^{\ell-|\beta|-|\delta|}y^{|\delta|}z^{|\beta|}.
\tag{6}
\]

Fusion with $\psi_\gamma$ multiplies the summand at $(\beta,\delta)$ by $(-1)^{\langle\gamma,\delta\rangle}$. Summing $\gamma\in U_R$ gives $4^{|R|}$ when $\delta\in D_R$ and zero otherwise. Consequently

\[
Z_{V(L_R)}
=2^{-s}4^{|R|}\sum_{\substack{\beta,\delta\in D_R\\\beta\cap\delta=\varnothing}}
\epsilon(\beta,\delta)x^{\ell-|\beta|-|\delta|}y^{|\delta|}z^{|\beta|}.
\tag{7}
\]

This proves that the comparison inherits the original signs on the restricted pairs. It does not substitute a different extension with those support codes.

Define the full alternating character

\[
\mathcal Z=\sum_{R\subseteq\{1,\ldots,h\}}(-4)^{|R|}Z_{V(L_R)}.
\tag{8}
\]

There are two independent factors $4^{|R|}$ in (7)--(8): the character sum over the inserted plane, and the state-dependent quotient weight in (4). Thus the exact residue is

\[
\boxed{
\mathcal Z=2^{-s}\sum_{\substack{\beta,\delta\in D\\\beta\cap\delta=\varnothing}}
\epsilon(\beta,\delta)x^{\ell-|\beta|-|\delta|}y^{|\delta|}z^{|\beta|}
\prod_{a=1}^{h}\left(1-16\mathbf1_{\{\beta,\delta\in D_{\{a\}}\}}\right).}
\tag{9}
\]

The indicator means that the three selected coordinates have the same color in the ordered partition $(\mathbf1+\beta+\delta,\delta,\beta)$. By (5) and (8),

\[
\operatorname{CT}\mathcal Z\equiv\dim V_n\pmod{48}.
\tag{10}
\]

All signs, vacuum terms, full-support terms, and descendants remain present in (9).

## Remaining arithmetic

Every character in (8) is an integral polynomial in $j$. Let $A_R\in\mathbb Z$ be the elliptic signed count of the restricted pairs, normalized by

\[
P_{V(L_R)}(0)=2^{8n-s+2|R|}A_R,
\]

as in [the exact elliptic formula](framed-parity.md#exact-remaining-congruence). Equation (9) gives

\[
P_{\mathcal Z}(0)=2^{8n-s}\sum_R(-16)^{|R|}A_R.
\tag{11}
\]

Since $\operatorname{CT}P(j)\equiv P(0)\pmod{24}$, four-divisibility is equivalent to

\[
\boxed{
2^{\max(0,s-8n+2)}\mid\sum_R(-16)^{|R|}A_R.}
\tag{12}
\]

For the original Lin--Pei target replace $2$ in the exponent by $\max(0,2-v_2(n))$. This is a coupled residue condition. Equation (5) controls each nonempty comparison, but does not prove (12): after normalization, those terms change the original critical dimension only by multiples of forty-eight. A new argument must use the combined character expression, its signs, or further structure.

The exact module formula also supplies a useful finite restriction on such an argument. For $\beta\in D$, put $w=|\beta|$ and $u=\operatorname{rank}(D\to\mathbb F_2^{\operatorname{supp}\beta})$. Every coefficient of every module with this support has the factor $2^{w/2-u}$. Therefore the critical character modulo four only needs supports satisfying

\[
w\le16n,\qquad w/2-u\in\{0,1\}.
\tag{13}
\]

The first condition is the Ising ground-weight cutoff, and the second is the exact sector multiplicity. Triply evenness makes the restriction code $D|_{\operatorname{supp}\beta}$ doubly even and self-orthogonal: pair intersections have size divisible by four and triple intersections have even size. Thus the surviving restriction codes are self-dual or have dimension one below half the support length. This does not make the surviving sectors separately four-divisible. Their actual outside cosets and relative signs remain necessary.

## Review

The author and two independent readers checked the complete saved proof, including the actual comparison codes, inherited extension signs, separate plane-sum and quotient-weight factors, constant-term congruence, elliptic normalization, and sector cutoff. The research lead also reread the full framed character and sign dependencies and their source inputs. All mathematical reviews passed; one display-spacing typo was corrected. No numerical enumeration or vanishing claim is used.
