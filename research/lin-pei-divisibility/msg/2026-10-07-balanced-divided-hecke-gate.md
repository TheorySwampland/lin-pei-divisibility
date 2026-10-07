# Divided Hecke gate for the balanced order-nine residue

The full [entry](../ENTRY.md) governs this continuation. The Markdown style skill is applied. This note uses the actual integral theta difference supplied by the [cube-fixed companion](../work/order-nine-cube-companion.md). It proves an exact obstruction to ordinary differential and $U_3$ control, then gives two divided Hecke identities that detect the missing coefficient. The resulting degree-drop condition is equivalent to the remaining residue condition; its validity for every actual balanced lattice is not proved here.

## Integral input

Let $L$ and $L_{\mathrm a}$ be the actual balanced order-nine lattice and its cube-fixed companion from the cited theorem, of rank $24n$, with $3\nmid n$. Thus

\[
\chi_\nu=\Phi_1^r\Phi_3^r\Phi_9^t,
\qquad r=8a,\quad t=r+4c,\quad n=3a+c,
\qquad c>0,\quad c\equiv a\pmod3.
\]

The companion theorem gives

\[
\frac{P_L(j)-P_{L_{\mathrm a}}(j)}9\in\mathbb Z[j],
\qquad
27\mid P_{L_{\mathrm a}}(0),
\qquad j=\frac{E_4^3}{\Delta}.
\tag{1}
\]

Both character polynomials are monic of degree $n$. Therefore

\[
H:=\frac{\Theta_L-\Theta_{L_{\mathrm a}}}9
=\sum_{j=1}^{n}h_j B_j\in S_{12n}(\mathbb Z),
\qquad
B_j:=E_4^{3(n-j)}\Delta^j,
\qquad h_j\in\mathbb Z.
\tag{2}
\]

Here $S_k(\mathbb Z)$ denotes level-one cusp forms with integral Fourier coefficients. The basis in (2) is integral: its leading terms are $q^j$, and the standard dimension of $S_{12n}$ is $n$. In particular,

\[
h_n=\frac{P_L(0)-P_{L_{\mathrm a}}(0)}9.
\tag{3}
\]

The remaining Lin–Pei condition is precisely $h_n\equiv0\pmod3$. All divisions below act on the actual integral form (2). The diagonal neighbor $M_R$ is a different lattice and is not substituted for $L_{\mathrm a}$.

## Ordinary operator obstruction

Write $D=q\,d/dq$ and $\partial_{12n}=D-nE_2$. Ramanujan's identities $DE_4=(E_2E_4-E_6)/3$ and $D\Delta=E_2\Delta$ give, for $j<n$,

\[
\partial_{12n}B_j
=-(n-j)E_4^{3(n-j)-1}E_6\Delta^j,
\qquad
\partial_{12n}B_n=0.
\tag{4}
\]

Consequently the Serre derivative loses $h_n$ exactly over $\mathbb Z$. Dividing a known divisibility of this derivative cannot recover a coefficient that is absent from (4).

For Fourier series, set

\[
U_3\!\left(\sum_{m\ge0}b_mq^m\right)
=\sum_{m\ge0}b_{3m}q^m,
\qquad
V_3f(q)=f(q^3).
\]

Let $\varphi(q)=\prod_{m\ge1}(1-q^m)$. Modulo three,

\[
E_2=E_4=E_6=1,
\qquad
\Delta=q\varphi(q)^{24}=q\varphi(q^3)^8,
\qquad
D\Delta^j=j\Delta^j.
\tag{5}
\]

Thus $\Delta^j$ has Fourier support in the residue class $j$ modulo three. Frobenius also gives $\Delta^{3k}=V_3(\Delta^k)$, so

\[
U_3\Delta^{3k}=\Delta^k,
\qquad
U_3\Delta^{3k+1}=U_3\Delta^{3k+2}=0
\quad\text{in }\mathbb F_3[[q]].
\tag{6}
\]

The powers $\Delta,\ldots,\Delta^n$ are linearly independent because their initial exponents are distinct. In their span, the joint kernel of $\partial_{12n}$ and $U_3$ is therefore

\[
\operatorname{span}_{\mathbb F_3}
\{\Delta^j:1\le j\le n,\ j\equiv n\pmod3\}.
\tag{7}
\]

The assumption $3\nmid n$ makes $U_3$ vanish on the entire displayed eigenspace. In particular, both operators discard the target term $h_n\Delta^n$ modulo three.

## Divided identity

For all integers $b,k\ge0$, the following are coefficientwise integral series and satisfy

\[
\boxed{
\frac{U_3(E_4^{3b}\Delta^{3k+1})}{9}
\equiv\Delta^{k+1}\pmod3,
\qquad
\frac{U_3(E_4^{3b}\Delta^{3k+2})}{3}
\equiv-\Delta^{k+1}\pmod3.
}
\tag{8}
\]

The proof uses exact product identities, with no finite Fourier truncation.

### Jacobi dissection

Jacobi's identity is

\[
\varphi(q)^3
=\sum_{\ell\ge0}(-1)^\ell(2\ell+1)q^{\ell(\ell+1)/2}.
\tag{9}
\]

For a printed source, see [Garvan's thesis, Chapter 5, p. 95](https://qseries.org/fgarvan/masters-thesis/msc-ch5.PDF). Separating the terms $\ell=3u+1$ gives exactly $-3q\varphi(q^9)^3$, since

\[
(-1)^{3u+1}(6u+3)=-3(-1)^u(2u+1),
\qquad
\frac{(3u+1)(3u+2)}2
=1+9\frac{u(u+1)}2.
\]

All remaining exponents in (9) are divisible by three. Hence there are integral series $X,Y$ such that

\[
\varphi(q)^3=X(q^3)+3qY(q^3),
\qquad
Y(q)=-\varphi(q^3)^3,
\qquad
X(q)\equiv\varphi(q),\quad
Y(q)\equiv-\varphi(q)^9\pmod3.
\tag{10}
\]

The congruence for $X$ follows by reducing (10) and applying $\varphi(q)^3\equiv\varphi(q^3)$.

Now

\[
\Delta^j
=q^j\bigl(X(q^3)+3qY(q^3)\bigr)^{8j}.
\tag{11}
\]

The term with binomial index $s$ is selected by $U_3$ precisely when $j+s\equiv0\pmod3$. If $j=3k+1$, the least such $s$ is two, proving divisibility by nine. Modulo 27, only $s=2$ survives after selection, and therefore

\[
\frac{U_3\Delta^j}{9}
\equiv
\binom{8j}{2}q^{k+1}X^{8j-2}Y^2
\equiv q^{k+1}\varphi^{8j+16}
=\Delta^{k+1}\pmod3.
\tag{12}
\]

Here $\binom{8j}{2}\equiv1\pmod3$ and $8j+16=24(k+1)$. If $j=3k+2$, the least selected $s$ is one, proving divisibility by three. Modulo nine, only $s=1$ survives, giving

\[
\frac{U_3\Delta^j}{3}
\equiv
8j\,q^{k+1}X^{8j-1}Y
\equiv-q^{k+1}\varphi^{8j+8}
=-\Delta^{k+1}\pmod3,
\tag{13}
\]

because $8j\equiv1\pmod3$ and $8j+8=24(k+1)$.

### Eisenstein correction

The factor $E_4^{3b}$ must be retained until after division. Put $E(q)=\sum_{m\ge1}\sigma_1(m)q^m$. The expansion $E_4=1+240\sum\sigma_3(m)q^m$ gives

\[
E_4^{3b}\equiv1+18bE(q)\pmod{27}.
\tag{14}
\]

Indeed, the linear binomial term is $720b\sum\sigma_3\equiv18bE\pmod{27}$, the quadratic term has the additional factor $3\mid\binom{3b}{2}$, and all higher terms have a factor 27.

If $m\equiv2\pmod3$, divisors of $m$ pair as $d,m/d$ with opposite nonzero residues modulo three. Thus $\sigma_1(m)\equiv0\pmod3$. Together with the support statement in (5), this proves

\[
U_3(E\Delta^{3k+1})\equiv0\pmod3.
\tag{15}
\]

For $j=3k+1$, the correction from (14), divided by nine, is $2bU_3(E\Delta^j)$ and vanishes modulo three by (15). For $j=3k+2$, (14) is already $1$ modulo nine, so its correction vanishes after division by three and reduction modulo three. Combining this with (12) and (13) proves (8). Merely replacing $E_4^3$ by $1$ modulo nine before a division by nine would not justify the first identity.

## Equivalent Hecke condition

Define exact integral coefficient projections in the basis (2) by

\[
\Pi_\alpha H
:=\sum_{\substack{1\le j\le n\\j\equiv\alpha\ (3)}}h_jB_j,
\qquad \alpha\in\{1,2\}.
\tag{16}
\]

These are projections on the canonical integral basis coefficients. They are not defined by discarding Fourier coefficients in a residue class; that description agrees only after reduction modulo three and is insufficient for the divided operations.

At weight $12n$, the level-one Hecke operator is

\[
T_3=U_3+3^{12n-1}V_3.
\]

Equation (8) shows that

\[
G_1:=\frac{T_3\Pi_1H}{9}\in S_{12n}(\mathbb Z),
\qquad
G_2:=\frac{T_3\Pi_2H}{3}\in S_{12n}(\mathbb Z).
\tag{17}
\]

Modularity follows from the Hecke operator, while (8) and the displayed $V_3$ term prove Fourier integrality. The $V_3$ term is zero modulo three after either division, since $12n-1\ge11$. Writing a bar for reduction modulo three, one obtains

\[
\overline{G_1}
=\sum_{\substack{k\ge0\\3k+1\le n}}
\overline{h_{3k+1}}\,\overline\Delta^{k+1},
\qquad
\overline{G_2}
=-\sum_{\substack{k\ge0\\3k+2\le n}}
\overline{h_{3k+2}}\,\overline\Delta^{k+1}.
\tag{18}
\]

Let $\alpha\in\{1,2\}$ be the residue of $n$ modulo three and set $d=\lceil n/3\rceil$. The appropriate series $\overline{G_\alpha}$ is a polynomial in $\overline\Delta$ of degree at most $d$, and its coefficient of $\overline\Delta^d$ is $\overline h_n$ for $\alpha=1$ and $-\overline h_n$ for $\alpha=2$. Consequently

\[
\boxed{
27\mid P_L(0)-P_{L_{\mathrm a}}(0)
\quad\Longleftrightarrow\quad
\deg_{\overline\Delta}\overline{G_\alpha}\le d-1.
}
\tag{19}
\]

The zero polynomial is included in the degree bound. A stronger sufficient condition would be $T_3\Pi_1H\in27S_{12n}(\mathbb Z_3)$ when $\alpha=1$, or $T_3\Pi_2H\in9S_{12n}(\mathbb Z_3)$ when $\alpha=2$. Those conditions kill the whole corresponding coefficient block; (19) requires only its top coefficient to vanish.

## Scope

The normalized Hecke operation compresses the relevant coefficient block from degree $n$ to degree $\lceil n/3\rceil$, preserving the target coefficient up to sign. Unlike the ordinary operators in (7), it can detect that coefficient. The identities are valid for every integral form (2), so they do not themselves impose the degree drop in (19). A proof of the universal lattice claim still needs additional information about the actual theta difference, beyond its integrality, modularity, fixed-lattice comparison, and ordinary operator reduction. No modulo-27 theta theorem or universal Lin–Pei conclusion is asserted.

## Review

The author read back the complete saved note and found every equation and scope statement correct. The [independent saved-file review](2026-10-07-balanced-divided-hecke-review.md) passes all nineteen equations, including the actual integral input, Jacobi extraction, Eisenstein correction, coefficient projections, divided Hecke integrality, and degree-drop equivalence. The arithmetic supervisor separately read the entire saved note and gave **PASS**. Final author, independent, and supervisory status: **PASS**. This note and its independent review are frozen. The modulo-27 lattice residue remains open. No predecessor note, certificate, or numerical inventory was changed or rerun.
