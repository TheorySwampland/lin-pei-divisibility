# Pointed character quotient

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note separates the geometric and character inputs in the [mixed block completion](mixed-block-completion.md), proves an exact character quotient for a broader lattice class, and derives a single-block consequence. It does not assert that an arbitrary framed or holomorphic VOA admits the required pointed presentation.

## Comparison criterion

Let $A=\bigperp_{i=1}^k A_i$ be a nondegenerate quadratic space over $\mathbb F_2$ of plus type and dimension $2d$, so its maximal totally singular spaces have dimension $d$. The local spaces need not have plus type. Suppose a fixed rational tensor subVOA has these spaces as its simple-current module labels, and its actual holomorphic extensions have multiplicity-one characters

\[
Z_L(z)=\sum_{x\in L}\prod_{i=1}^k\chi_i(x_i;z),
\tag{1}
\]

where $L$ is maximal totally singular. Use a common Laurent variable $z$ for which every local character belongs to $\mathcal R=\mathbb Z((z))$, and for which the desired critical dimension is $\operatorname{CT}_z Z_L$.

Select a nonempty set $I$ of local coordinates. For $i\in I$, fix a nonzero singular subspace $P_i$, a dual singular subspace $P_i^*$, and a decomposition

\[
A_i=R_i\perp(P_i\oplus P_i^*),\qquad E_i=P_i^\perp=R_i\oplus P_i.
\]

Let $\mathcal I_i\subseteq\operatorname{Fun}(A_i,\mathcal R)$ consist of the functions supported on $E_i$ and invariant under translation by $P_i$ there. This is an $\mathcal R$-submodule. It is generally not an ideal for arbitrary pointwise multiplication, so the quotient below is a module quotient.

For $R\subseteq I$, put $P_R=\bigoplus_{i\in R}P_i$, and project $L\cap P_R^\perp$ along $P_R$ using the fixed split. Define

\[
t_R=\dim(L\cap P_R),\qquad
L_R=\pi_R(L\cap P_R^\perp)\oplus P_R^*,\qquad
\mathsf T_R[L]=2^{t_R}[L_R].
\tag{2}
\]

These are integer-linear operators on the free abelian group of maximal singular spaces. The proof in the mixed completion works with $\dim P_i$ arbitrary: the projected space has dimension $d-\dim P_R$, and, for disjoint $R,S$,

\[
(L_R)_S=L_{R\cup S},\qquad
\dim(L_R\cap P_S)=t_{R\cup S}-t_R.
\tag{3}
\]

Consequently the operators $\mathsf T_i$ commute and are idempotent. A fixed global function containing a factor in $\mathcal I_i$ satisfies $\Phi_H\mathsf T_i=\Phi_H$, where $\Phi_H([L])=\sum_{x\in L}H(x)$. This remains true with arbitrary dependence on all other coordinates.

Fix an integer $\mu>0$. Assume that every comparison space $L_R$ is realized by an actual extension and that

\[
\mu\mid\operatorname{CT}_z Z_{L_R}\qquad(\varnothing\ne R\subseteq I).
\tag{4}
\]

Choose fixed integral representatives $\rho_i$ such that

\[
\chi_i-\rho_i\in\mathcal I_i+\mu\operatorname{Fun}(A_i,\mathcal R)
\quad(i\in I),
\qquad
\chi_i\equiv\rho_i\pmod\mu\quad(i\notin I).
\tag{5}
\]

With $\mathsf D=\prod_{i\in I}(1-\mathsf T_i)$, exact annihilation and the integer weights give

\[
\boxed{\operatorname{CT}_z Z_L
\equiv\operatorname{CT}_z\bigl(\Phi_{\prod_i\rho_i}\mathsf D\bigr)([L])\pmod\mu.}
\tag{6}
\]

Thus the alternating functional depends only on the local character classes modulo $\mathcal I_i$ and $\mu$. Separate tensor coordinates justify replacing one representative at a time; no multiplication inside a quotient ring is being used. If the right side vanishes, the desired divisor follows. It is enough that the residual coefficient itself be divisible by $\mu$ on every maximal singular space. Equations (4) and (5), and this arithmetic vanishing, are additional hypotheses beyond the quadratic geometry.

## Local arithmetic condition

A useful sufficient condition for the residual vanishing in (6) is entirely in terms of local series and dimensions. Write $J_i=\mathbf1_{q_i=0}$, and suppose

\[
\rho_i=a_i(z)\delta_0+b_i(z)J_i+c_i(z)(1-J_i),
\qquad a_i,b_i,c_i\in\mathcal R.
\tag{7}
\]

Choose one of the three summands in each coordinate. Let $V$ be the set of vacuum choices, $s=k-|V|$ the number of quadratic-indicator choices, and $w$ the constant coefficient of the product of the selected scalar series. If the prescribed quadratic values have odd sum, the product is zero on every $L$. If their sum is even and $s>0$, its unweighted count is divisible by $2^e$, where

\[
e=\max\left(0,\left\lceil\frac{d-\sum_{i\in V}\dim A_i}{2}\right\rceil-s+1\right).
\tag{8}
\]

Indeed, imposing the vacuum coordinates leaves a linear space of dimension at least the quantity inside the numerator. The total quadratic form vanishes on $L$, so one of the $s$ equations is redundant. Expanding the remaining indicators into quadratic phases proves (8): a quadratic Gauss sum on an $r$-dimensional binary space is zero or divisible by $2^{\lceil r/2\rceil}$, including for degenerate forms and linear terms.

It therefore suffices to check $\mu\mid w2^e$ for every compatible pattern with $s>0$, and $\mu\mid w$ for the all-vacuum pattern, whose count is one. This retains all descendant coefficients in $w$; lowest conformal weights alone do not establish the condition. An odd factor of $\mu$ must come from these scalar coefficients or another theorem, since the Gauss estimate supplies powers of two.

## Exact lattice character class

Let $\Lambda$ be a positive-definite $2$-elementary totally even lattice of rank $r\in8\mathbb Z_{>0}$ and determinant $2^m$. The irreducible modules of $U=V_\Lambda^+$ form a binary quadratic space $A$ of dimension $m+2$. Put

\[
p=[0]^-,\qquad P=\langle p\rangle,\qquad E=P^\perp.
\]

The space $E$ consists of the untwisted labels. Translation by $p$ exchanges their two signs. Nonzero untwisted sign partners have equal full characters. The two twisted characters are independent of the central-character label; denote the integrally graded one by $A_0(\tau)$ and the half-integrally graded one by $A_1(\tau)$. These module and character facts follow from [Shimakura, Proposition 2.5 and Theorems 3.8 and 3.20](https://arxiv.org/html/math/0311141). The rank condition is essential to the binary conformal quadratic form; total evenness by itself does not impose it.

The difference between the two zero-coset characters is the lattice inversion trace

\[
F_\Lambda(\tau)=\chi_0(\tau)-\chi_p(\tau)
=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^r
=q^{-r/24}\prod_{j\ge1}(1+q^j)^{-r}.
\tag{9}
\]

There is an exact identity in the local module quotient:

\[
\boxed{[\chi]=[F_\Lambda\delta_0+A_0J+A_1(1-J)]
\quad\text{in }\operatorname{Fun}(A,\mathcal R)/\mathcal I_P.}
\tag{10}
\]

Outside $E$, the two expressions agree because the character is determined by $q$. Inside $E$, their difference is constant on every $P$-pair. The only exceptional pair is $\{0,p\}$, where (9) makes the two differences equal as well. This verifies the vacuum orbit, rather than discarding it.

Formula (10) is broader than the mixed-block ground reduction and is exact for full characters. It does not automatically supply (4): the standard transverse completion for this orientation contains a twisted singular line $P^*$.

## Single-block consequence

Suppose now that $r=24n$, $n\ge1$, and that $V$ is an actual strongly rational holomorphic simple-current extension of $V_\Lambda^+$. Then

\[
\boxed{12\mid\dim V_n.}
\tag{11}
\]

Let $L\subset A$ be its maximal singular space and write $\dim A=2d$. If $p\in L$, its extension contains $V_\Lambda$. The subgroup $L/P$ gives an even unimodular overlattice $\widetilde\Lambda$, and the extension is the lattice VOA $V_{\widetilde\Lambda}$. Its critical dimension is divisible by twenty-four by the [integral-current criterion](voa-route.md#integral-charge-torus-criterion).

If $p\notin L$, set

\[
K=L\cap E,\qquad L^+=K\oplus P.
\]

Then $\dim K=d-1$ and $L^+$ is maximal singular. Its lattice interpretation gives an actual comparison $V_{\widetilde\Lambda}$ as above. Every nonzero label of $K$ has a distinct $p$-partner of equal character in $L^+$. The vacuum pair instead contributes (9). The $2^{d-1}$ labels in $L\setminus K$ are all twisted and singular. Hence the exact character identity is

\[
Z_V=\frac12 Z_{V_{\widetilde\Lambda}}+\frac12F_\Lambda+2^{d-1}A_0.
\tag{12}
\]

Every twisted module has lowest conformal weight at least $r/16=3n/2>n$, so the last term contributes no constant coefficient. To treat (9), put $f(q)=\prod_{j\ge1}(1+q^j)^{-24n}=\sum_{j\ge0}f_jq^j$. Its logarithmic derivative gives

\[
\frac{qf'(q)}{f(q)}=-24n\sum_{k\ge1}\beta_kq^k,
\qquad
\beta_k=\sum_{j\mid k}(-1)^{k/j-1}j\in\mathbb Z.
\]

Comparison of the coefficient of $q^n$ cancels the positive integer $n$ in an exact integer equality:

\[
\operatorname{CT}F_\Lambda=f_n
=-24\sum_{k=1}^n\beta_kf_{n-k}\in24\mathbb Z.
\tag{13}
\]

The two constant coefficients halved in (12) are therefore both divisible by twenty-four, proving (11). The proof needs no classification of $V$ as an orbifold and no claim that a label isometry lifts to a VOA automorphism. It is a second character proof for a lattice-involution-type family, not a solution of the general framed case.

## Orientation and scope

For tensor applications one can instead choose a twisted singular line as $P$ and take the ordinary minus line as $P^*$. Then every nonempty comparison contains a full local lattice VOA. For example, a local lattice $\sqrt2 J$ with $J$ even unimodular supplies integral-charge currents with pairing two, proving the comparison divisor twelve. This orientation addresses (4), but formula (10) concerns the opposite orientation. A general quadratic isometry exchanging the lines does not preserve the actual local character. The untwisted coset theta series must be retained when computing the new quotient class.

The swapped quotient can be written explicitly. Choose a twisted singular label $a$ with $b(a,p)=1$, and write

\[
A=R\perp\langle a,p\rangle,\qquad
x=u+\alpha a+\beta p,\qquad
q(x)=q_R(u)+\alpha\beta,
\]

where $\alpha,\beta$ take the integer values zero and one. Let $T(x)=A_0J(x)+A_1(1-J(x))$, let $T_R(u)=A_0J_R(u)+A_1(1-J_R(u))$, and put $f(u)=\chi(u+p)$ and $h(u)=f(u)-T_R(u)$. The character $f(u)$ is the untwisted half-coset theta character for $u\ne0$, and $f(0)=\chi_p$. Directly on the four values of $(\alpha,\beta)$ one has

\[
\chi(x)=T(x)+(1-\alpha)h(u)+F_\Lambda\delta_0(x).
\]

The function $(1-\beta)h(u)$ is supported on $a^\perp$ and invariant under translation by $a$. Subtracting it proves

\[
\boxed{[\chi]=[F_\Lambda\delta_0+T+(\beta-\alpha)h]
\quad\text{in }\operatorname{Fun}(A,\mathcal R)/\mathcal I_{\langle a\rangle}.}
\tag{14}
\]

Thus the orientation that supplies lattice currents introduces an explicit additional term containing the coset theta data. Neither the Gauss criterion (7) nor a character-preserving exchange of the two lines is automatic for that term.

Completing on $P$ itself instead of its transverse dual gives a different operator with coefficient $2^{t_R-\dim P_R}$. It is naturally rational, and several coordinates can introduce several factors of two in the denominator. The single-block proof clears its one denominator using twenty-four-divisibility; that argument does not automatically clear every denominator in a tensor product. A congruence modulo $\mu$ also cannot be divided by two without a stronger input.

The Ising module of conformal weight $1/16$ is not a simple current, so individual Ising frame coordinates do not supply the quadratic spaces assumed in (1). A code-VOA approach must first produce an appropriate pointed tensor presentation, with actual comparison extensions and checked local character classes. The broader criterion (6)--(8) identifies what remains to be proved in such a presentation; it does not assume that every framed VOA has one.

## Review

The author and three independent readers checked the complete saved proof, including the arbitrary-dimension quotient operators, the residual Gauss estimate, the vacuum character pair, the actual unimodular lattice comparison, the logarithmic-derivative cancellation, and all four coordinate cases in (14). The readers reopened the cited primary module and character results; a further reader independently checked the lattice section. The earlier independent review also passed the operator, arithmetic criterion, and single-block argument before the write-up. All reviews passed without a mathematical correction. The arguments are exact and require no finite enumeration or new numerical checker.
