# Framed character at the elliptic point

The full [entry](../ENTRY.md) and the current framed-route records were read on 2026-09-29. The Markdown skill was read before writing this note. Throughout, $V$ is an actual strongly rational holomorphic framed VOA of central charge $24n$, $n\ge1$, with the normalization in [the problem](../input/problem.md). Its frame has length $r=48n$, structure codes $(C,D)$ with $C=D^\perp$, and $s=\dim D$.

## Result

Write $\chi_V=P_V(j)$ with $P_V\in\mathbb Z[j]$. The genuine code-module decomposition implies

\[
\boxed{2^{s-8n}P_V(0)\in\mathbb Z.}
\tag{1}
\]

Equivalently, $v_2(P_V(0))\ge\max\{0,8n-s\}$, with the usual convention for zero. Using the established constant-term congruence $\dim V_n\equiv P_V(0)\pmod{24}$ and the [framed factor of three](framed-arithmetic.md), this proves

\[
\boxed{3\cdot2^{\min\{3,\max\{0,8n-s\}\}}\mid\dim V_n.}
\tag{2}
\]

In particular, if $a(n)=\max\{0,2-v_2(n)\}$, then the full Lin–Pei target holds whenever

\[
s\le8n-a(n).
\tag{3}
\]

When $4\mid n$, the framed factor of three already proves the target with no condition on $s$. For $n\ge2$, (2) substantially extends the fixed bounds $s\le6,7,8$ in the earlier note. The earlier $s\le7$ result remains stronger at $n=1$, a case also covered by the general central-charge-24 theorem.

The proof uses all support sectors through one Fourier expansion. It does not require an integral invariant-ring theorem or an internal-orbifold transfer assumption. The exact residual congruence for the remaining large-$s$ case is given below.

## Fourier expansion of an actual sector

Let $a,b,c$ be the three Ising characters, of highest weights $0,1/2,1/16$, and set

\[
x=a+b,\qquad y=a-b,\qquad z=\sqrt2c.
\]

For $I\in D$, put $t=|I|$, let $u_I$ be the rank of restriction $D\to\mathbb F_2^I$, and let

\[
H_I=\{\beta\in D:\operatorname{supp}(\beta)\subseteq I^c\}.
\]

Then $\dim H_I=s-u_I$ and the projection of $C$ to $I^c$ is $H_I^\perp$. The exact multiplicity and single-orbit statement from the [source-audited framed decomposition](framed-route.md) say that the sector $V^I$ has character

\[
\chi_{V^I}=2^{t/2-u_I}c^t
\sum_{w\in w_I+H_I^\perp}a^{r-t-|w|}b^{|w|}
\]

for an actual outside-label coset $w_I+H_I^\perp$. Fourier inversion for this coset gives

\[
\sum_{w\in w_I+H_I^\perp}a^{r-t-|w|}b^{|w|}
=\frac1{|H_I|}\sum_{\beta\in H_I}
(-1)^{\langle w_I,\beta\rangle}
x^{r-t-|\beta|}y^{|\beta|}.
\]

Define $\epsilon(I,\beta)=(-1)^{\langle w_I,\beta\rangle}\in\{\pm1\}$. The powers of two cancel exactly:

\[
\frac{2^{t/2-u_I}c^t}{|H_I|}
=2^{t/2-u_I-(s-u_I)-t/2}z^t
=2^{-s}z^t.
\]

Therefore

\[
\boxed{
2^s\chi_V
=\sum_{\substack{I,\beta\in D\\I\cap\beta=\varnothing}}
\epsilon(I,\beta)\,
x^{r-|I|-|\beta|}y^{|\beta|}z^{|I|}.}
\tag{4}
\]

The zero and full supports satisfy the same formula; no omission or limiting case is required. The signs come from the actual constituent cosets, rather than being independently chosen formal parameters.

The code $D$ is triply even. Hence all three exponents in every monomial in (4) are multiples of eight. On setting

\[
X=x^8,\qquad Y=y^8,\qquad Z=z^8,
\]

we obtain an integral homogeneous polynomial $F_V(X,Y,Z)$ of degree $6n$ such that

\[
2^s\chi_V=F_V(X,Y,Z).
\tag{5}
\]

The complement $\gamma=\mathbf1+I+\beta$ also belongs to $D$, so (4) may equally be viewed as a signed sum over ordered partitions of the coordinate set into three codewords.

## Evaluation at $j=0$

The Ising theta formulas give

\[
x=\sqrt{\theta_3/\eta},\qquad
y=\sqrt{\theta_4/\eta},\qquad
z=\sqrt{\theta_2/\eta}.
\]

Jacobi's identities imply

\[
X=Y+Z,\qquad XYZ=16,
\qquad Y^2+YZ+Z^2=\frac{E_4}{\eta^8}.
\tag{6}
\]

The fourth-power identity is [DLMF 20.7.5](https://dlmf.nist.gov/20.7.E5); the theta-constant product formulas in [DLMF 20.4](https://dlmf.nist.gov/20.4) give $\theta_2\theta_3\theta_4=2\eta^3$. The equality with $E_4$ is the standard theta expression $(\theta_2^8+\theta_3^8+\theta_4^8)/2$ used in the $E_8$ frame calculation in [Dong–Griess–Höhn](https://arxiv.org/abs/q-alg/9707008).

Choose an elliptic point $\tau_0$ with $j(\tau_0)=0$. Since $E_4(\tau_0)=0$, equations (6) give

\[
\frac YZ=\zeta,\qquad
\frac XZ=1+\zeta=-\zeta^2,
\qquad \zeta^2+\zeta+1=0.
\]

The product identity ensures $X,Y,Z$ are all nonzero, so these ratios are defined. It also gives

\[
XYZ=-Z^3=16,
\qquad Z^{6n}=2^{8n}.
\tag{7}
\]

Every monomial of the integral polynomial $F_V$, which has total degree $6n$, therefore evaluates to $2^{8n}$ times a unit in the Eisenstein-integer ring $\mathbb Z[\zeta]$. It follows that

\[
2^{s-8n}P_V(0)
=2^{-8n}F_V(X(\tau_0),Y(\tau_0),Z(\tau_0))
\in\mathbb Z[\zeta].
\]

The left side is rational. Since $\mathbb Z[\zeta]\cap\mathbb Q=\mathbb Z$, this proves (1). The eighth powers remove the square-root branch choices before evaluation.

The [modular arithmetic route](modular-route.md) proves $\operatorname{CT}P(j)\equiv P(0)\pmod{24}$ for every integral polynomial $P$. Combining it with (1) and $3\mid\dim V_n$ proves (2)–(3).

The valuation bound in (1) is sharp as a uniform statement about the polynomial constant. The [lattice endpoint](framed-orbifold.md) $V_{D_{24n}^{+}}$ has a frame with $D=\langle\mathbf1\rangle$, so $s=1$, and its character is

\[
\chi_{V_{D_{24n}^{+}}}
=\frac{x^{48n}+y^{48n}+z^{48n}}2
=\frac{X^{6n}+Y^{6n}+Z^{6n}}2.
\]

At $j=0$ each of the three summands equals $2^{8n}$, giving $P_V(0)=3\cdot2^{8n-1}$. Thus $v_2(P_V(0))=8n-s$ for this actual VOA family. This concerns the polynomial constant; the dimension itself remains subject to its separate congruence modulo 24.

## Exact remaining congruence

The same evaluation gives a finite integer expression for the unknown polynomial constant. For each ordered partition $(\gamma,\beta,I)$ in (4), set

\[
A=|\gamma|/8,\qquad B=|\beta|/8,\qquad C=|I|/8.
\]

Thus $A+B+C=6n$. For $j\in\{0,1,2\}$ define the signed count

\[
N_j=\sum_{\substack{I,\beta\in D,\ I\cap\beta=\varnothing\\
2A+B\equiv j\; (\mathrm{mod}\;3)}}
\epsilon(I,\beta)(-1)^A.
\tag{8}
\]

Substitution of $(X/Z,Y/Z,1)=(-\zeta^2,\zeta,1)$ gives

\[
2^{s-8n}P_V(0)=N_0+N_1\zeta+N_2\zeta^2.
\]

The left side is rational, so $N_1=N_2$, and hence

\[
\boxed{P_V(0)=2^{8n-s}(N_0-N_1).}
\tag{9}
\]

For $a(n)=\max\{0,2-v_2(n)\}$, the missing $2$-primary part of Lin–Pei is therefore exactly

\[
\boxed{
2^{\max\{0,s-8n+a(n)\}}\mid N_0-N_1.}
\tag{10}
\]

In the range $s>8n$, integrality of $P_V(0)$ supplies the factor $2^{s-8n}$, while the conjecture needs up to two additional factors of two. Those factors must come from compatibility of the actual signs $\epsilon(I,\beta)$ or another structural input. Replacing these signs by arbitrary choices would discard the extension information and would not establish a theorem for VOAs.

Equation (10) is a finite code-and-coset reformulation of the remaining framed problem, not a claimed proof of it. It retains all genuine sector data and exhibits exactly which extra divisibility is still required.

## Frame dimension and limitation

Triply evenness alone does not force the inequality in (3). For example, $\operatorname{RM}(1,4)$ has length 16 and dimension five, and the direct sum of $3n$ such codes has length $48n$ and dimension $15n$. These are actual support codes: the corresponding frames occur in $V_{E_8}^{\otimes3n}$, by the $E_8$ frame classification in Dong–Griess–Höhn. The same VOA also has a tensor product of the repetition-code frames, with support-code dimension $3n$. This example illustrates why optimizing the frame can help, but it supplies no universal theorem about the minimum frame dimension.

A proof that every relevant framed VOA admits a frame satisfying (3) would finish the framed target by the present argument. No such theorem has been established here. Likewise, local frame changes or triality should not be treated as reducing the support-code dimension without checking that the required conformal subalgebra and its extension action exist in the given VOA.

The present bound, together with the exact residual count (10), is concrete progress beyond fixed small-code cases. The subsequent [sign-compatibility note](framed-sign.md) determines all realizable relative bilinear twists for a fixed code, rewrites the elliptic constant as a Walsh transform over that actual family, and transfers divisibility from one known extension to every extension when $s\le8n-\max\{0,2-v_2(n)\}+1$. The unrestricted framed $2$-primary assertion remains open.

## Independent verification

The `elliptic_review` agent independently rederived the Fourier normalization in (4), including zero and full supports, checked the theta identities and nonvanishing, and verified the Eisenstein-integer intersection argument. It also checked the signed-count formula (8)–(9) and the exact residual divisibility (10). Its audit passed on 2026-09-29. The research lead independently verified the Fourier normalization and the homogeneous degree. The proof uses exact identities rather than numerical evaluation at an elliptic point.
