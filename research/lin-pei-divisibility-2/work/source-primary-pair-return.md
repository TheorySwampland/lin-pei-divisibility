# Primary pair return

Research date: 2026-10-27, bounded batch 46. The [entry](../ENTRY.md) and latest next step were read in full. This note computes the first retained positive-level coefficient of an actual primary pair and gives two explicit current-pair \(C_2\) identities. The weight-four identity has a nonzero vacuum stress-square coefficient whenever the retained current pairing is nonzero. Every coupled primary channel remains in the relation.

The universal Virasoro decomposition, primary projectors, and retained outputs are the accepted constructions of [Virasoro source reduction](positive-virasoro-source-reduction.md). No new positivity premise, primary conjugation, PBW Gram computation, or VOA-family check is used.

## First retained coefficient

Let \(c>1\), let \(\mathsf P_r\) project onto the Virasoro primary space \(\mathcal P_r\), and take

\[
 a\in\mathcal P_p,\qquad b\in\mathcal P_q,
 \qquad p,q,r>0.
 \tag{1}
\]

At output weight \(N=r+2\), put

\[
 n=p+q-r-3,\qquad
 C_{pqr}(a,b)=\mathsf P_r a_{(p+q-r-1)}b.
 \tag{2}
\]

The retained level-two map and its scalar Gram are

\[
 \mathcal T_{r,1}
 =L_{-2}-\frac3{2(2r+1)}D^2,\qquad
 \sigma_{r,1}
 =\frac c2+\frac{r(8r-5)}{2r+1}.
 \tag{3}
\]

**Proposition 1.** The exact return of the pair is

\[
 \boxed{\quad
 \mathcal T_{r,1}^{\,t}(a_{(n)}b)
 =\gamma_{pqr}\,C_{pqr}(a,b),
 \qquad
 \gamma_{pqr}
 =\frac{r(r-1)+(2r+1)(p+q)-3(p-q)^2}{2(2r+1)}.
 \quad}
 \tag{4}
\]

Here the transpose includes projection to \(\mathcal P_r\).

**Proof.** Primary covariance gives

\[
 [L_j,a_{(n)}]=\bigl((j+1)(p-1)-n\bigr)a_{(n+j)}.
 \tag{5}
\]

The positive modes kill \(b\), so

\[
 \begin{aligned}
 \mathsf P_rL_2(a_{(n)}b)
 &=(r+2p-q)C_{pqr},\\
 \mathsf P_rL_1^2(a_{(n)}b)
 &=(r+p-q+1)(r+p-q)C_{pqr}.
 \end{aligned}
 \tag{6}
\]

Subtracting the second line with coefficient \(3/[2(2r+1)]\) yields (4). \(\square\)

The corresponding component of the full retained output is therefore

\[
 \frac{\gamma_{pqr}}{\sigma_{r,1}}\,
 \mathcal T_{r,1}C_{pqr},
 \qquad
 \frac{\gamma_{pqr}}{\sigma_{r,1}}
 =
 \frac{r(r-1)+(2r+1)(p+q)-3(p-q)^2}
 {c(2r+1)+2r(8r-5)}.
 \tag{7}
\]

This retains the original pair inputs and its explicit nonzero Gram denominator.

When \(n\leq-2\), the input is an actual \(C_2\) pair. With \(m=-n\geq2\),

\[
 a_{(-m)}b
 =\frac1{(m-1)!}(D^{m-2}a)_{(-2)}b.
 \tag{8}
\]

Moreover \(r\geq p+q-1\), and the numerator in (4) is increasing in \(r\). At its least allowed value it is

\[
 12pq-4(p+q)+2>0.
 \tag{9}
\]

Thus \(\gamma_{pqr}>0\) for every such positive-weight \(C_2\) input. This is a scalar coefficient statement, independent of positivity of the original primary multiplicity form.

It does not isolate (7) as a \(C_2\) relation. The full retained projector \(\mathsf R_N\) preserves \(C_2\) because \(x-\mathsf R_Nx=\mathsf C_Nx\) has the explicit Virasoro-word witnesses of the preceding note. Its different even-level primary components remain coupled. Each input in that compensation is the actual covariant \(\mathsf P_sW_\mu^t(a_{(n)}b)\), rather than an independently chosen primary label.

## Current pair at weight three

Take \(a,b\in V_1=\mathcal P_1\), and write \(u=a_{(0)}b\). Then

\[
 \boxed{\quad
 \mathsf P_3(a_{(-2)}b)
 +\frac2{c+2}\mathcal T_{1,1}u
 =
 a_{(-2)}b-\frac12D(a_{(-1)}b)
 +\frac1{12}D^2u.
 \quad}
 \tag{10}
\]

Indeed, the retained target at weight three is
\(\mathcal P_3\oplus\mathcal T_{1,1}\mathcal P_1\), and equals the quasiprimary target. Formula (4) gives \(\gamma_{111}=1\), while \(\sigma_{1,1}=(c+2)/2\). Applying the actual Möbius projector

\[
 \Pi_3=I-\frac14DL_1+\frac1{24}D^2L_1^2
 \tag{11}
\]

to \(a_{(-2)}b\) gives the right side of (10).

Every term on that side has a literal \(C_2\) witness:

\[
 a_{(-2)}b
 -\frac12(a_{(-1)}b)_{(-2)}\mathbf1
 +\frac1{12}(Du)_{(-2)}\mathbf1.
 \tag{12}
\]

In the commutative algebra \(V/C_2(V)\), this is the coupled primary relation

\[
 [\mathsf P_3(a_{(-2)}b)]
 +\frac2{c+2}[\omega][u]=0.
 \tag{13}
\]

The first primary channel is retained even though the original unprojected pair lies in \(C_2\).

## Vacuum channel at weight four

For the same current inputs put

\[
 \begin{aligned}
 F_2&=\mathsf P_2(a_{(-1)}b),&
 F_4&=\mathsf P_4(a_{(-3)}b),\\
 a_{(1)}b&=\lambda\mathbf1,&
 \Lambda&=\left(L_{-2}^2-\frac35L_{-4}\right)\mathbf1.
 \end{aligned}
 \tag{14}
\]

The actual vacuum coefficient is \(\lambda=-B(a,b)\) in the normalized invariant bilinear convention. It is not replaced by an absolute value or a positive normalization. The accepted vacuum retained norm is

\[
 \sigma_{0,2}=B(\Lambda,\Lambda)=\frac{c(5c+22)}{10}.
 \tag{15}
\]

Direct primary covariance gives

\[
 \mathsf P_0L_2^2(a_{(-3)}b)
 =3\lambda\mathbf1,\qquad
 \mathsf P_0L_4(a_{(-3)}b)
 =3\lambda\mathbf1.
 \tag{16}
\]

Hence the vacuum retained return is \(6\lambda/5\), and its output coefficient is \(12\lambda/[c(5c+22)]\). The nonvacuum level-two coefficient from (7), with \(p=q=1,r=2\), is \(12/(5c+44)\).

These give the exact full identity

\[
 \boxed{\quad
 F_4+\frac{12}{5c+44}\mathcal T_{2,1}F_2
 +\frac{12\lambda}{c(5c+22)}\Lambda
 =
 a_{(-3)}b-\frac12D(a_{(-2)}b)
 +\frac1{10}D^2(a_{(-1)}b)
 -\frac1{120}D^3u.
 \quad}
 \tag{17}
\]

For completeness, the right side is \(\Pi_4(a_{(-3)}b)\). The only additional quasiprimary Virasoro relation-word channel at weight four is \(X_1\mathcal P_1\), from [the primitive stress channel](source-primitive-stress-channel.md). Its return vanishes on this particular pair:

\[
 X_1^t(a_{(-3)}b)
 =\left(L_3-\frac23L_2L_1+\frac16L_1^3\right)
 (a_{(-3)}b)
 =(3-4+1)u=0.
 \tag{18}
\]

Thus \(\mathsf R_4(a_{(-3)}b)=\Pi_4(a_{(-3)}b)\), proving that no extra primitive relation-word component was omitted from (17).

The right side of (17) has the explicit source witness

\[
 \frac12(Da)_{(-2)}b
 -\frac12(a_{(-2)}b)_{(-2)}\mathbf1
 +\frac1{10}(D(a_{(-1)}b))_{(-2)}\mathbf1
 -\frac1{120}(D^2u)_{(-2)}\mathbf1.
 \tag{19}
\]

Consequently its full primary relation in \(V/C_2(V)\) is

\[
 \boxed{\quad
 [F_4]+\frac{12}{5c+44}[\omega][F_2]
 +\frac{12\lambda}{c(5c+22)}[\omega]^2=0.
 \quad}
 \tag{20}
\]

If \(V_1\neq0\), nondegeneracy of its invariant pairing gives some actual pair with \(\lambda\neq0\). Thus a nonconformal primary pair supplies a relation with a nonzero retained vacuum coefficient. The relation also contains the two displayed nonvacuum primary channels. For example, vanishing of both \([F_4]\) and \([F_2]\) for that same pair would imply \([\omega]^2=0\); their vanishing is additional information.

Equations (10) and (17) retain the actual pair, every derivative correction, and the vacuum. Their scalar denominators, the primary-projector denominators, and the conversion factor in (8) remain part of the source cost. Nonzero return coefficients alone do not separate the coupled channels or establish a selected scalar defect is zero.
