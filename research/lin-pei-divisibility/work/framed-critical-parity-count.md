# An exact count for framed critical parity

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown style skill were read. This note reduces critical parity to a finite count in the actual outside-label cosets. Together with the [explicit Clifford phase](framed-clifford-phase.md), it gives a binary test involving only the support code and its realized bilinear twist. It does not prove that the count is always even.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, with support code $D\subset\mathbb F_2^{48n}$ and $C=D^\perp$. For $\beta\in D$, put

\[
I=\operatorname{supp}\beta,\qquad
k=|I|/8,\qquad
\mu_\beta=|I|/2-\dim(\beta D).
\tag{1}
\]

The convention for $\beta=0$ is $k=\mu_0=0$. Let $\mathcal C_\beta$ be the actual coset of outside $0,1/2$ labels in $\mathbb F_2^{I^c}$. Then

\[
\boxed{
\dim V_n\equiv
\sum_{\substack{\beta\in D,\ k\le2n\\\mu_\beta=0}}
\#\left\{v\in\mathcal C_\beta:
\begin{array}{l}
w=|v|\le2n-k,\\
(2n-k-w)\mathbin{\&}(44n-6k-1)=0
\end{array}\right\}
\pmod2.}
\tag{2}
\]

Here $\&$ means bitwise conjunction of nonnegative integers. Thus (2) is an unsigned parity count with a binary digit condition. It includes the ordinary sector $\mathcal C_0=C$. Sectors of multiplicity at least two contribute zero modulo two.

The cosets in (2) are determined by actual fusion data. Specifically, put

\[
H_\beta=\{u\in D:\beta u=0\}.
\]

For the explicit reference rows $t_\beta$ and a realized bilinear twist $B\in Q_D$ of the Clifford construction, they are exactly

\[
\boxed{\mathcal C_\beta=
\{v\in\mathbb F_2^{I^c}:
\langle v,u\rangle=t_\beta(u)+B(\beta,u)
\text{ for all }u\in H_\beta\}.}
\tag{3}
\]

The pairing in (3) uses the extension of $v$ by zero on $I$. Thus the rows in this test cannot be replaced by independently selected outside cosets.

## Ising reduction modulo two

Use the normalized Ising characters $a,b,c$ of highest weights $0,1/2,1/16$. Work with their formal series, reduced coefficientwise modulo two after all displayed integral expressions have been formed. The needed identities are

\[
c(a^2+b^2)=1,\qquad abc=c^{12}
\quad\text{over }\mathbb F_2.
\tag{4}
\]

The first is the reduction of the exact identity $c(a^2-b^2)=1$, obtained from the free-fermion products. For the second, the usual Ising theta expressions give

\[
abc=
\left(\sum_{j\ge0}q^{(2j+1)^2/2}\right)
\frac{\eta(2\tau)}{\eta(\tau)^2}.
\]

The eta quotient on the right is one modulo two, since each factor $(1-q^{2m})/(1-q^m)^2$ is one modulo two and its leading power of $q$ is zero. On the other hand, writing $F(q)=\prod_{m\ge1}(1-q^m)$, the fermion product and Jacobi's identity give

\[
\begin{aligned}
c^{12}
&\equiv q^{1/2}F(q)^{12}
=q^{1/2}F(q^4)^3\\
&\equiv q^{1/2}\sum_{j\ge0}q^{2j(j+1)}
=\sum_{j\ge0}q^{(2j+1)^2/2}.
\end{aligned}
\]

This proves (4) as a formal identity, without inferring it from a finite expansion.

Write $L=48n-8k$ and let

\[
W_\beta(a,b)=\sum_{v\in\mathcal C_\beta}a^{L-|v|}b^{|v|}.
\]

Since $\mathbf1\in C$, projection to $I^c$ shows that $\mathcal C_\beta$ is closed under complementation. Hence $W_\beta$ is symmetric in $a,b$. In a formal extension adjoining $\sqrt c$, put

\[
A=a\sqrt c,\qquad B_0=b\sqrt c,\qquad z=c^{12}.
\]

Equation (4) gives $A+B_0=1$ and $AB_0=z$. The symmetric polynomial therefore determines a unique polynomial $Q_\beta\in\mathbb F_2[z]$ with

\[
W_\beta(a,b)=c^{-L/2}Q_\beta(z).
\tag{5}
\]

The temporary square root disappears from this identity because $L$ is even. The [exact sector character](code-lattice-comparison.md#full-character-input) is $2^{\mu_\beta}c^{8k}W_\beta(a,b)$. Thus, when $\mu_\beta=0$,

\[
\chi_\beta\equiv z^{k-2n}Q_\beta(z)\pmod2.
\tag{6}
\]

All words of $\mathcal C_\beta$ have weight congruent to $k$ modulo two, by integer conformal grading. Pair each monomial of $W_\beta$ with its complement. Its symmetric residual power is even, so (5) has only powers of $z$ congruent to $k$ modulo two. Consequently every exponent in (6) is even.

## Constant-term projection

One has $z^2=c^{24}\equiv\Delta\pmod2$. Every nonzero integral power of $\Delta$ has zero constant term modulo two. Positive powers have positive order. For a negative power, write $m=2^v m_0>0$ with $m_0$ odd. Since

\[
\Delta\equiv q\prod_{j\ge1}(1+q^{8j})^3,
\]

the product part of $\Delta^{-m}$ contains only powers divisible by $2^{v+3}$. It cannot supply $q^m$, whose valuation is $v$.

Taking the constant term of (6) therefore gives the exact sector formula

\[
\boxed{\dim(V^\beta)_n\equiv
[z^{2n-k}]Q_\beta(z)\pmod2
\qquad(\mu_\beta=0).}
\tag{7}
\]

If $k>2n$, the sector's Ising ground weight exceeds $n$ and there is no contribution. If $\mu_\beta\ge1$, its entire character is even. These observations also account for every omitted sector in (2).

## Coefficient as a word count

Put $M=2n-k\ge0$. In characteristic two, substitute $z=x(1+x)$. The symmetric-polynomial identity gives

\[
Q_\beta(x(1+x))=W_\beta(1+x,x).
\]

The substitution has leading term $x$ and formal derivative one, so coefficient extraction by formal residues yields

\[
\begin{aligned}
[z^M]Q_\beta(z)
&=[x^M]W_\beta(1+x,x)(1+x)^{-M-1}\\
&=\sum_{\substack{v\in\mathcal C_\beta\\w=|v|\le M}}
\binom{L-w-M-1}{M-w}\pmod2.
\end{aligned}
\tag{8}
\]

Every binomial top in (8) is nonnegative: in this range $L-2M-1=44n-6k-1\ge32n-1$. Lucas's binary criterion says that $\binom{a+b}{b}$ is odd exactly when $a\mathbin{\&}b=0$. Here $a=L-2M-1$ and $b=M-w$, which proves (2).

For example, at $n=1$, (2) counts the codewords of $C$ of weight two, the outside words of weight one in multiplicity-one weight-eight sectors, and the outside-vacuum words in multiplicity-one weight-sixteen sectors. It gives the actual weight-one parity directly.

## Boundary and review

Formula (2) retains the actual absolute phase through (3), including its overlapping-support constraints. The unrestricted [relative parity theorem](code-relative-parity.md) says that its value is independent of the realized choice of $B$. The remaining general parity problem is to show that this common count is even. No cancellation achieving that for arbitrary $D$ is asserted here. The separate [fourfold-intersection theorem](code-fourfold-parity.md) already proves the stronger divisor twelve when the fourfold tensor is zero.

Two independent readers checked the complete saved note, including the exact Ising identities, homogeneous scaling, constant-term projection, actual coset condition, zero-support contribution, formal residue, Lucas criterion, and realized-twist scope. Both reviews passed. The proof is by formal identities; no truncated expansion is used to establish them.

Final research-lead review passed the complete formal proof and its stated scope. The count is exact; its universal evenness is not claimed.
