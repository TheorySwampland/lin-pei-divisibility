# Primary coordinate and Zhu return

Research date: 2026-10-27, continuing batch 40. The [entry](../ENTRY.md) was read in full. Arbitrary integral primary weights admit an exact full-state coordinate formula, including when the target has \(V_1=0\). Its image in the actual generalized-circle presentation is particularly simple: the fixed coordinate used by the [formal bottom certificate](formal-coordinate-bottom-certificate.md) transports every homogeneous state by left multiplication by its vacuum series.

The integral [coordinate stabilizer argument](coordinate-stabilizer-zhu.md) supplies the relation-space statement for all states. This note derives its extension to an arbitrary negative coordinate, gives the complete primary field kernel and a division-free mode formula, and identifies what the resulting one-primary circle identities do and do not impose. No primary projection, target torsion cancellation, or native associativity at two is used.

## Actual presentation

Let \(A\) be an actual nonnegative graded, fully coordinate-stable conformal vertex \(R\)-order at \(c=24n\), with the supplied divided translations \(T^{[j]}\). Write

\[
\begin{aligned}
a*b&=\sum_{i=0}^{r}\binom ri a_{i-1}b,\\
\mathsf C_q(a,b)&=\sum_{i=0}^{r}\binom ri a_{i-q-2}b,\\
\mathsf S_j(a)&=T^{[j]}a-\binom{-r}{j}a
\qquad(a\in A_r,\ q\ge0,\ j\ge1),
\end{aligned}
\tag{1}
\]

and let \(O=O^{\mathrm{pres}}_0(A)\) be their specified relation span. Brackets below mean classes in the linear presentation \(A/O\), extended coefficientwise to formal series. A displayed product always means the actual state operation in (1).

The coordinate convention is

\[
U(z+\epsilon z^{-1})=1-\epsilon L_{-2}.
\tag{2}
\]

Consequently coordinate composition acts in the pullback order,
\(U(g\circ f)=U(f)U(g)\). The accepted splitting on the negative-coordinate group is used throughout.

The [stabilizer theorem](coordinate-stabilizer-zhu.md) gives, for every negative coordinate \(f\) fixing \(-1\),

\[
\begin{aligned}
U(f)O&\subseteq O,\\
[U(f)v]&=[U(f)\mathbf1*v]=[v*U(f)\mathbf1]
\qquad(v\in A).
\end{aligned}
\tag{3}
\]

In particular, the actual operator \(v\mapsto U(f)\mathbf1*v\) preserves \(O\) in its second input. This is enough for the transport and field calculations below. The companion theorem also proves that the state product descends bilinearly; no associativity of the entire target presentation is used.

## Translation to the fixed point

Work over a finite nilpotent parameter \(R\)-algebra \(S\), or coefficientwise in its formal completion. A negative coordinate has the form

\[
g(z)=z+u_0+\sum_{j=1}^{N}u_jz^{-j},
\qquad u_j\in I,
\tag{4}
\]

where \(I\) is the parameter ideal. Put

\[
\lambda_g=-g(-1)\in1+I,\qquad
\widehat g(z)=g(z)+\lambda_g-1,\qquad
Z_g=U(g)\mathbf1.
\tag{5}
\]

Then \(\widehat g(-1)=-1\). Writing \(\tau_s(z)=z+s\), the identity
\(g=\tau_{1-\lambda_g}\circ\widehat g\) gives

\[
U(g)=U(\widehat g)e^{(\lambda_g-1)T},
\qquad
U(\widehat g)\mathbf1=Z_g.
\tag{6}
\]

For an actual homogeneous \(v\in A_r\), the Hasse relations give

\[
\left[e^{(\lambda_g-1)T}v\right]
=\sum_{j\ge0}\binom{-r}{j}(\lambda_g-1)^j[v]
=\lambda_g^{-r}[v].
\tag{7}
\]

Apply the relation-preserving operator \(U(\widehat g)\), and then (3). This proves the full integral identity

\[
\boxed{
[U(g)v]
=\lambda_g^{-r}[Z_g*v]
=\lambda_g^{-r}[v*Z_g]
\qquad(v\in A_r).
}
\tag{8}
\]

Only a formal parameter unit is inverted. In particular, (8) does not introduce a power of the DVR uniformizer, or cancel an integer in \(A/O\).

There is an explicit first-jet form of the vacuum factor. Use the coordinate states \(Q(s)=U(z+s/z)\mathbf1=\sum_m(-s)^mq_m\). In the universal coordinate Virasoro order \(W_R\), let \(P_v(X)\) be the polynomial image in its [torsionfree binomial presentation](coordinate-binomial-zhu.md). The integral negative-mode recurrence there is

\[
P_{L_{-r}v}(X)=(-1)^r\bigl((r-1)X+d\bigr)P_v(X)
\quad(v\in(W_R)_d,\ r\ge1).
\tag{8a}
\]

Over the fraction field, record the weight by replacing \(P_v\) with \(x^dP_v\). The operator \(L_{-r}\) then acts as
\((-1)^r x^r(x\partial_x+(r-1)X)\). Its negative-coordinate pullback representation is

\[
\rho(g)F(x)
=g'(-1/x)^X F\!\left(-\frac1{g(-1/x)}\right).
\tag{8b}
\]

The infinitesimal formula and the pullback composition law verify (8b). Applying it to the vacuum \(F=1\), and then setting \(x=1\), gives \(P_{Z_g}(X)=g'(-1)^X\). Make this comparison first over a universal truncated parameter ring \(R[u_0,\ldots,u_N]/(u_0,\ldots,u_N)^D\), which is finite free over \(R\). Both sides have integral binomial coefficients, so torsionfreeness of the universal source descends the identity coefficientwise before any specialization to \(S\). It proves

\[
[Z_g]=\left[\sum_{m\ge0}(g'(-1)-1)^mq_m\right]
=[Q(1-g'(-1))]
\quad\text{in }A^{\mathrm{pres}}_0(W_R)\otimes_R S.
\tag{8c}
\]

The bilinear descent of the actual target product now permits this source relation to be multiplied by \(v\). Thus (8) has the more explicit form

\[
\boxed{
[U(g)v]
=(-g(-1))^{-r}[Q(1-g'(-1))*v]
\qquad(v\in A_r).
}
\tag{8d}
\]

This source calculation cancels no target torsion. The value and first derivative of \(g\) at \(-1\) determine its action on a homogeneous class in exactly the sense of (8d). The relation-preservation theorem used here remains the fixed-point assertion (3).

For the two coordinates relevant here, write

\[
\begin{aligned}
g_t(z)&=z+t/z,
&
Q(t)&=U(g_t)\mathbf1=\sum_{m\ge0}(-t)^mq_m,\\
f_t(z)&=z+t(z^{-1}+z^{-2}),
&
Z(t)&=U(f_t)\mathbf1.
\end{aligned}
\tag{9}
\]

Their fixed-point values are \(-g_t(-1)=1+t\) and \(f_t(-1)=-1\). Thus (8) specializes to

\[
\boxed{
[U(g_t)v]=(1+t)^{-r}[Q(t)*v],
\qquad
[U(f_t)v]=[Z(t)*v]
\quad(v\in A_r).
}
\tag{10}
\]

The second identity is an actual relation for the same whole state series that occurs in the formal bottom certificate. It holds for every homogeneous state, including nonprimary states and every nonconformal output of a mixed product.

## A full primary field kernel

Let \(a\in A_h\), \(h>0\), be an actual Virasoro primary. There is no hypothesis that \(h=1\), that \(a\) has a unit pairing, or that a rational primary projection preserves \(A\). Primary covariance gives the actual state identity

\[
Y(a,z)Z_g
=U(g)\,g'(z)^h e^{g(z)T}a.
\tag{11}
\]

Each fixed parameter and Laurent coefficient in (11) is a finite integral sum. The creation series uses the supplied Hasse translations.

Apply (8) to \(T^{[j]}a\), whose weight is \(h+j\). Since multiplication by \(Z_g\) preserves \(O\) in its second input by (3) and (5), one obtains

\[
[U(g)T^{[j]}a]
=\binom{-h}{j}\lambda_g^{-h-j}[Z_g*a].
\tag{12}
\]

Substituting (12) in (11) sums an ordinary integral binomial series:

\[
\begin{aligned}
[Y(a,z)Z_g]
&=g'(z)^h\sum_{j\ge0}
  \binom{-h}{j}\lambda_g^{-h-j}g(z)^j[Z_g*a]\\
&=\left(\frac{g'(z)}{g(z)-g(-1)}\right)^h[Z_g*a].
\end{aligned}
\tag{13}
\]

Thus the entire field image is

\[
\boxed{
[Y(a,z)Z_g]
=
\left(\frac{g'(z)}{g(z)-g(-1)}\right)^h[Z_g*a].
}
\tag{14}
\]

The expansion in (14) is first in the nilpotent or formal parameters and then in \(z\) about zero. At parameter degree zero, its scalar kernel is \((1+z)^{-h}\), as required by the Hasse relation for \(Y(a,z)\mathbf1=e^{zT}a\). The notation denotes coefficientwise relations in the full state presentation; it is not an equality of rational projections.

For the simple coordinate, this becomes

\[
\boxed{
[Y(a,z)Q(t)]
=
\left(\frac{z^2-t}{z(z+t)(1+z)}\right)^h[Q(t)*a].
}
\tag{15}
\]

For the certificate coordinate, the identity
\(f_t(z)+1=(1+z)(1+tz^{-2})\) gives

\[
\boxed{
[Y(a,z)Z(t)]
=
\left(
\frac{1-tz^{-2}-2tz^{-3}}
     {(1+z)(1+tz^{-2})}
\right)^h[Z(t)*a].
}
\tag{16}
\]

Equations (15) and (16) specify every mode image at once. They remain integral at two and three.

## The generalized-circle image

For the coordinate (4), set

\[
D_g(z)=\frac{g(z)-g(-1)}{1+z}.
\tag{17}
\]

The elementary identity

\[
\frac{z^{-j}-(-1)^j}{1+z}
=\sum_{r=1}^{j}(-1)^{j-r}z^{-r}
\tag{18}
\]

shows that \(D_g(z)\in1+Iz^{-1}S[z^{-1}]\) over a finite nilpotent parameter ring. Its inverse is an integral Laurent polynomial after truncating the parameters. Hence

\[
H_{g,h}(z)
:=
\left(\frac{g'(z)}{D_g(z)}\right)^h
\in1+Iz^{-1}S[z^{-1}].
\tag{19}
\]

In particular, \(H_{g,h}\) has constant Laurent coefficient one and no positive powers of \(z\). Multiply (14) by \((1+z)^h\). Taking the residue with \(z^{-1}\), or with \(z^{-q-2}\), proves

\[
\boxed{
[a*Z_g]=[Z_g*a],
\qquad
[\mathsf C_q(a,Z_g)]=0
\quad(q\ge0).
}
\tag{20}
\]

This supplies a direct all-weight check of the stabilizer comparison on a primary sector. More significantly for the search, after retaining the full field output, all these primary-first generalized circles already vanish through the elementary Laurent property (19). They impose no additional equation on the factor \([Z_g*a]\), and do not yield a relation killing the vacuum series \(Z_g\).

The conclusion applies equally to primaries of weight at least two. The current-free case therefore does not require an unproved extension of a weight-one contraction argument.

## Division-free actual mode

There is also a useful full-state formula before taking any quotient. In (11), choose \(g=g_t\) and expand

\[
g_t'(z)^h g_t(z)^r
=z^r(1-tz^{-2})^h(1+tz^{-2})^r.
\tag{21}
\]

For \(m\in\mathbb Z\) and \(\ell\ge0\) such that \(r=2\ell-m-1\ge0\), define the ordinary integer

\[
B_{h,m,\ell}
=[x^\ell](1-x)^h(1+x)^{2\ell-m-1}.
\tag{22}
\]

Taking the coefficient of \(z^{-m-1}\) in (11) gives

\[
\boxed{
a_mQ(t)
=U(g_t)
\sum_{\substack{\ell\ge0\\2\ell-m-1\ge0}}
B_{h,m,\ell}\,t^\ell T^{[\,2\ell-m-1\,]}a.
}
\tag{23}
\]

This is an equality of actual integral states, not merely a Zhu identity. Each coefficient is finite, and every complementary output is present on the right.

The polynomial in (22) has degree \(2\ell-m-1+h\). Thus its displayed coefficient vanishes unless

\[
\ell\ge m+1-h.
\tag{24}
\]

For \(j\ge h\), take \(m=j+h-1\). At \(\ell=j\), the extracted coefficient is the top coefficient \((-1)^h\). Comparing with \(Q(t)=\sum_i(-t)^iq_i\) proves

\[
\boxed{
a_{j+h-1}q_i=0\quad(0\le i<j),
\qquad
a_{j+h-1}q_j=(-1)^{j+h}T^{[j-h]}a
\quad(j\ge h).
}
\tag{25}
\]

For \(h=1\), this recovers the leading Faber return in the [current calculation](current-coordinate-vacuum-return.md). For \(h>1\), it gives the corresponding full-state return without a factorial or a primary-projection denominator. Formula (14), rather than an inference from this adjoint return, determines its actual linear level-zero image.

## What finite closure still needs

The state identity \([U(f_t)v]=[Z(t)*v]\) now connects coordinate transport to the actual relation module for every state. It does not assert that finitely many such transported families span a space closed under a further multiplication by \(Z(t)\). That is the finite multiplication condition required by the [formal certificate](formal-coordinate-bottom-certificate.md).

The one-primary calculation alone cannot supply that condition. To see this within actual vertex algebra operations, take the minimal coordinate Virasoro order \(W_R\) and a coordinate-stable integral positive-weight Virasoro module \(M_{h,R}\), \(h\ge2\), realized as in the [square-zero construction](square-zero-ope-model.md#integral-model-at-the-relevant-prime). The split conformal vertex algebra

\[
E_R=W_R\oplus M_{h,R},
\qquad M_{h,R}M_{h,R}=0,
\tag{26}
\]

has \(E_1=0\), the primary covariance used above, and a graded coordinate vertex-algebra projection \(E_R\to W_R\). It therefore retains the full universal binomial vacuum quotient.

If a primitive formal polynomial relation for \(Z(t)\) held in \(E_R\), its projection and the [universal binomial calculation](coordinate-binomial-zhu.md) would imply

\[
\overline F(t,(1+t)^b)=0
\quad\text{for every }b\in\mathbb Z_{\ge0}.
\tag{27}
\]

The polynomials \((1+t)^b\) are distinct over \(k\), so a nonzero polynomial over \(k(t)\) cannot have all of them as roots. Thus no such primitive relation follows from the one-primary covariance data. The same projection excludes a finite polynomial matrix closure containing the vacuum.

The auxiliary algebra (26) is not strongly rational or holomorphic and is not a counterexample to the target assertion. Its purpose is narrower: it separates the newly proved coordinate-to-\(O^{\mathrm{pres}}\) comparison from the missing target-specific multiplication. A successful finite table must use actual mixed products linking primary sectors and the vacuum. Formula (10) allows their coordinate transforms to be kept as whole states; it does not authorize replacing those states by rational primary projections or dropping their nonconformal components.

## Verification

The proof of (8) uses only the established fixed-point relation-preservation theorem, the pullback composition convention, and integral Hasse relations. The two specialized fixed-point values, the kernels (15)–(16), the Laurent division identity (18), and the signs and weight shifts in (23)–(25) were checked directly. The leading return at \(h=1\) agrees with the existing current identity. The rational recurrence for the simple-coordinate primary image also agrees coefficientwise through order eight with \((1-t)^X(1+t)^{-h}\); this is a sign check, not the integral proof.

No family divisibility scan, target primary projection, new saturation, or target native-associativity claim is used. The universal Lin–Pei proposition remains unresolved.
