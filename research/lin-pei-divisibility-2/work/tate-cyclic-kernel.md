# Tate cyclic kernel

Status: the actual integral Tate kernel satisfies a three-variable Fay identity with no division by two or three. It compares the two ordered global product kernels with the product of Cauchy kernels, up to functions having poles only at the original mark and an explicitly even parameter correction. A six-term cyclic sum has scalar correction \(12S_1(Q)\), but retains its constant term and original-mark poles. These are identities of genuine global scalar kernels; their use as a cyclic chain relation still requires the actual residue faces and state-coordinate maps. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. Work with the accepted integral Tate zeta function

\[
Z(z,Q)=\frac z{z-1}
-\sum_{r\ge1}\frac{Q^r}{1-Q^r}(z^r-z^{-r}),
\]
\[
P(z,Q)=-z\partial_zZ(z,Q),
\qquad
S_1(Q)=\sum_{r\ge1}\frac{rQ^r}{1-Q^r}.
\tag{1}
\]

Every identity below is coefficientwise integral in the Tate expansion. The points are kept disjoint when a Laurent expansion is taken; the identities then extend as meromorphic identities. Only geometric pole divisors are inverted. The formulas may be reduced to any fixed sewing order after they have been proved integrally.

Put

\[
\boxed{K(z,w)=Z(z/w)-Z(z)+Z(w).}
\tag{2}
\]

The quasiperiods cancel separately in \(z\) and \(w\). Thus \(K\) is an actual elliptic function in either moving variable. Its poles are on the diagonal \(z=w\) and at the original mark in either variable. The inversion identity \(Z(z^{-1})=1-Z(z)\) gives

\[
\boxed{K(w,z)=1-K(z,w).}
\tag{3}
\]

The constant one in (3) is retained. Replacing \(K\) by an odd kernel would require subtracting one half and would obscure the integral normalization at two.

## A quadratic kernel identity

The first identity is

\[
\boxed{
K(z,w)(K(z,w)-1)
=P(z/w)+P(z)+P(w)-6S_1.
}
\tag{4}
\]

Here is a principal-part proof that uses only integral coefficients. For \(v=z-1\), the defining series gives

\[
Z(1+v)=v^{-1}+1-2S_1v+S_1v^2+O(v^3),
\]
\[
P(1+v)=v^{-2}+v^{-1}+2S_1+O(v^2).
\tag{5}
\]

Near \(z=w\), with \(v=z/w-1\),

\[
K(z,w)=v^{-1}+1+(P(w)-2S_1)v+O(v^2).
\tag{6}
\]

Near \(z=1\), with \(x=z-1\),

\[
K(z,w)=-x^{-1}+(2S_1-P(w))x+O(x^2).
\tag{7}
\]

Equations (5)–(7) show that the difference of the two sides of (4) has no pole in \(z\). It is therefore constant on the proper Tate curve. Its constant term at \(z=w\) is

\[
2(P(w)-2S_1)-(2S_1+2P(w))+6S_1=0.
\]

This proves (4). The calculation may first be made over the universal characteristic-zero fraction field; every displayed coefficient is integral, so the identity holds before specialization and survives residue-characteristic base change. No division by a nonunit occurs in the identity or its application.

## The integral three-variable relation

Set

\[
L=K(z,w),\qquad M=K(w,t),\qquad N=K(z,t).
\tag{8}
\]

Then

\[
\boxed{
LM-LN-MN+N
=-P(z)-P(w)-P(t)+6S_1.
}
\tag{9}
\]

This can be proved directly, without dividing a polarized version of (4) by two. Consider the difference of the two sides as an elliptic function of \(z\). At \(z=w\), the coefficient of the possible pole is \(M-N(w)=0\). At \(z=t\), it is \(1-L(t)-M=0\), by (3). At \(z=1\), use

\[
L=-x^{-1}+(2S_1-P(w))x+O(x^2),
\quad
N=-x^{-1}+(2S_1-P(t))x+O(x^2).
\]

The double and simple poles cancel against \(P(z)\), and the regular constant is

\[
(2S_1-P(w))+(2S_1-P(t))+2S_1
+P(w)+P(t)-6S_1=0.
\]

There are no other poles, proving (9) integrally. The same formula follows algebraically from (4) and \(K(z/t,w/t)=L+M-N\), but the direct proof displays that no residue-characteristic cancellation is needed.

## Comparison of the two ordered global kernels

Use the original Cauchy normalization

\[
H_t(z)=Z(z/t)-Z(z),
\qquad
K_t(z,w)=K(z,w)-Z(t),
\]
\[
F_t(z,w)=K_t(z,w)H_t(w).
\tag{10}
\]

In particular \(K_t(z,t)=H_t(z)\), so the auxiliary residue of \(F_t\) is exactly the original Cauchy current. Each moving variable is elliptic. Substituting

\[
L=K_t(z,w)+Z(t),\quad
M=H_t(w)+Z(t),\quad
N=H_t(z)+Z(t)
\]

in (9), and using (3), gives

\[
\boxed{
F_t(z,w)+F_t(w,z)
=H_t(z)H_t(w)-P(z)-P(w)+R_t(Q),
}
\tag{11}
\]

where

\[
R_t(Q)=Z(t)(Z(t)-1)-P(t)+6S_1.
\tag{12}
\]

The remainder \(-P(z)-P(w)+R_t\) has no pole at the auxiliary mark and no moving diagonal pole. Its moving poles are only at the original mark. Thus (11) is a global comparison of the two ordered product kernels with a product of Cauchy kernels, modulo an explicit old-mark kernel. There is no averaging by two.

The parameter correction has the sharper integral expansion

\[
\boxed{
R_t(Q)
=-2\sum_{r\ge1}\frac{Q^r}{(1-Q^r)^2}
(t^r+t^{-r}-2).
}
\tag{13}
\]

In particular it is even and has zero constant sewing coefficient. Thus a comparison already multiplied by \(Q^n\), modulo \(Q^{n+1}\), has the exact nodal identity

\[
Q^n\bigl(F_t(z,w)+F_t(w,z)-H_t(z)H_t(w)\bigr)
=-Q^n\left(\frac z{(z-1)^2}+\frac w{(w-1)^2}\right).
\tag{14}
\]

The old-mark double poles in (14) remain actual faces of the global collision calculation; they are not zero scalar functions.

For completeness, (13) has a direct coefficient proof avoiding logarithms and theta denominators. Put \(a_r=Q^r/(1-Q^r)\). The elementary identity

\[
a_ra_s=a_{r+s}(a_r+a_s+1)
\tag{15}
\]

implies

\[
\sum_{r=1}^{k-1}a_ra_{k-r}
=2a_k\sum_{r<k}a_r+(k-1)a_k,
\]
\[
\sum_{r\ge1}a_ra_{r+k}
=a_k\sum_{r\le k}a_r-\sum_{r>k}a_r.
\tag{16}
\]

For \(k>0\), expansion of (12) gives

\[
[t^k]R_t
=\sum_{r=1}^{k-1}a_ra_{k-r}
-2\sum_{r\ge1}a_ra_{r+k}
-(k+1)a_k-2\sum_{r>k}a_r
=-2a_k(1+a_k).
\tag{17}
\]

The negative-power coefficient is the same by inversion symmetry. The constant coefficient is \(4\sum_ra_r(1+a_r)\), using

\[
\sum_{r\ge1}r a_r=\sum_{r\ge1}a_r(1+a_r),
\tag{18}
\]

whose coefficients are the same divisor sum with complementary divisors. This proves (13). All infinite sums are locally finite at each positive sewing order.

## A six-term cyclic identity

Let

\[
A=K(z,w),\qquad B=K(w,t),\qquad C=K(t,z),
\]
\[
J=Z(z/w)+Z(w/t)+Z(t/z)-1=A+B+C-1.
\tag{19}
\]

The sum of the three forward cyclic products is

\[
\Lambda_+=AB+BC+CA
=J-P(z)-P(w)-P(t)+6S_1.
\tag{20}
\]

The reversed products use the three kernels \(1-A,1-B,1-C\), and satisfy

\[
\Lambda_-=(1-A)(1-B)+(1-B)(1-C)+(1-C)(1-A)
=1-J-P(z)-P(w)-P(t)+6S_1.
\tag{21}
\]

Consequently,

\[
\boxed{
\Lambda_++\Lambda_-
=1-2(P(z)+P(w)+P(t))+12S_1,
}
\]
\[
\boxed{\Lambda_+-\Lambda_-=2J-1.}
\tag{22}
\]

These are integral identities for the actual global cyclic kernels. The positive-sewing scalar term in the first identity is visibly divisible by twelve. Its constant one and original-mark pole terms are also explicit and remain present. Dividing just the \(12S_1\) term by twelve is therefore not a proof of integrality or vanishing of an entire selected cyclic pairing.

## Chain-level use and limit

Equations (11) and (22) provide exact scalar relations to insert into the global chiral residue construction. Multiplying by the appropriate logarithmic state-weight frames retains their integrality. The ordered exchange of states and differential forms must still be tracked: the scalar sum in (11) is not, by itself, a statement that a sum of two current-cone classes is a boundary. The actual OPE collision face, both main-point action faces, and the coordinate-transformed dual label remain required.

The result is useful precisely because it isolates those remaining faces. Symmetrizing the two ordered kernels introduces only the old-mark term in (11), with its complete sewing correction (13). The six cyclic terms likewise have the explicit remainder (22), rather than an unspecified scalar ambiguity. No Connes operator on the Chevalley cone, higher Shapiro equivalence, selected denominator cancellation, or holomorphic vanishing is inferred from these kernel identities.
