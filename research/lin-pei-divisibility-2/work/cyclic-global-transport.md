# Cyclic global transport

Status: ramification supplies integral finite Taylor transport through the required order three or four, using the actual first-order Tate Ward connection and a separate integral motion of the retained marks. Its selected all-vacuum output is cyclic invariant in the actual integral Ward quotient and evaluates to the required coefficient modulo three or four. This does not assume a full divided Tate connection or prove the critical norm cancellation. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full, starting from the clean batch \(771d43e\). The [global plumbing comparison](global-plumbing-comparison.md) and [global Tate Euler connection](tate-global-euler-lift.md) are accepted inputs. The target remains the full nonunitary Lin–Pei proposition.

On the cyclic deformation planes, the retained marked points and smoothing parameter have the form

\[
Q=a(\lambda)q^r,\qquad
p_i=q^{k_i}U_i(q,\lambda),\qquad
k_i=i-1,\quad U_i\in S[[q]]^\times,
\tag{1}
\]

where \(r=3,4\), \(a=-\lambda(\lambda-1)\) or \(\lambda^2\), and \(S\) is the DVR with the required shape units adjoined. The first mark is \(p_1=1\). The radial parameter change is \(q\mapsto u q\), with \(u=1+\epsilon\).

The retained marks are part of the construction. They are not removed by applying the unmarked Tate connection.

## A ramification lemma for operator polynomials

Let \(R\) have residue characteristic \(p\), and let \(r=p^a\), \(a\geq1\). For every integer \(j\) and every \(0\leq k<pr\),

\[
\boxed{\binom{j+rX}{k}\in R[X].}
\tag{2}
\]

Here the coefficients are obtained from \(\mathbb Z_{(p)}[X]\); the assertion remains valid over a ramified DVR.

**Proof.** In the numerator
\(\prod_{\ell=0}^{k-1}(j-\ell+rX)\), factor
\(p^{\min(a,v_p(j-\ell))}\) from each term, interpreting \(v_p(0)=\infty\). Among any \(k\) consecutive integers, at least \(\lfloor k/p^b\rfloor\) are divisible by \(p^b\). Therefore the extracted power has valuation at least

\[
\sum_{b=1}^{a}\left\lfloor\frac{k}{p^b}\right\rfloor
=v_p(k!),
\]

where the equality uses \(k<p^{a+1}=pr\). This cancels the entire \(p\)-part of the denominator; its remaining part is a unit in \(R\). ∎

Consequently an integral first-order operator \(X\) has an integral ramified Taylor polynomial

\[
\mathcal B_u^{<pr}(X)
=\sum_{k=0}^{pr-1}\epsilon^k\binom{rX}{k}
\pmod{\epsilon^{pr}}.
\tag{3}
\]

If \(X\) preserves a Ward relation submodule, every coefficient of (3) preserves it. This uses the integral polynomial (2), rather than dividing a Ward relation by \(k!\).

For a connection \(X\) satisfying the Leibniz rule for \(D_Q=Q\partial_Q\), (3) is semilinear for \(Q\mapsto u^rQ\). This can be checked over the fraction field using the formal Euler transport, then as an identity of integral operators on the ambient torsion-free state module. It supplies the inverse transport to the same order by \(u\mapsto u^{-1}\). No torsion-freeness of the Ward quotient is needed.

In particular, cubic ramification gives integral coefficients through order eight, and fourth-power ramification through order seven. Both ranges include the selected orders needed here.

## The selected polynomial and its first limitation

At the selected order,

\[
\begin{aligned}
B_3(X)&=\binom{3X}{3}
=X+\frac92(X^3-X^2),\\
B_4(X)&=\binom{4X}{4}
=\frac{32}{3}X^4-16X^3+\frac{22}{3}X^2-X.
\end{aligned}
\tag{4}
\]

Thus

\[
B_3(X)\equiv X\pmod3,\qquad
B_4(X)\equiv X+2(X^2-X)\pmod4.
\tag{5}
\]

The second congruence is an operator statement. It is not permissible to replace it by \(B_4(X)\equiv X\pmod4\) merely because that replacement is valid on integer eigenvalues. The extra term is twice the restricted Euler-curvature expression. Its behavior on the actual Ward quotient is a separate input.

The bound in (2) is also meaningful. At the first excluded order,

\[
p\binom{rX}{pr}\equiv X-X^p\pmod p.
\tag{6}
\]

For the two cases this reads
\(3\binom{3X}{9}\equiv X-X^3\pmod3\) and
\(2\binom{4X}{8}\equiv X^2-X\pmod2\).
Thus the finite construction does not assert unrestricted integral formal transport. The first possible later denominator is governed by a restricted-curvature expression. No vanishing of that expression is used to prove (2)–(3).

## Separate the genus change from the mark motion

The radial change of (1) can be performed in two steps:

* Change \(Q\) to \(u^rQ\), holding the marked positions \(p_i\) fixed.
* On the resulting Tate curve, move each mark from \(p_i(q,\lambda)\) to \(p_i(uq,\lambda)\).

The first step uses the actual global Tate connection with those marked points retained. Its order-\(k\) operator is \(\binom{r\nabla_Q}{k}\), which is integral for \(k<pr\) by (2). The second step uses an actual change of local coordinates, rather than a divided polynomial in an unspecified connection.

For clarity, write \(x_i\) for independent marked positions before the substitution (1), and use the local coordinate \(v_i=z/x_i-1\). At \(i>1\), the genus-connection coefficient is

\[
F_i(v_i,Q,x_i)
=(1+v_i)\,
Z(x_i(1+v_i),Q),
\tag{7}
\]

where \(Z\) is the integral Tate kernel. The coefficient at the identity is the established kernel with its simple pole.

After \(x_i=q^{k_i}U_i\), \(0<k_i<r\), the terms potentially involving \(x_i^{-s}\) occur multiplied by \(Q^s\), and have valuation at least \((r-k_i)s\). Terms involving \(x_i^s\) have positive valuation as well. Repeated \(D_Q\)-derivatives with the \(x_i\) held fixed preserve these bounds. Thus the genus-part coefficient operators remain integral in the stable marked coordinates.

The new node lattice also has to be checked. On the semistable resolution charts one may write

\[
z=q^j x,\qquad
w=a q^{r-j-1}y,\qquad xy=q.
\tag{8}
\]

Substituting these into the established integral node coefficient \(Z_B\) gives a regular \(Z_j\). Since \(q^j\) is fixed during the genus variation \(a\partial_a\), the ordinary \(x\)-coordinate vector coefficient is \(xZ_j\). Reweighting directly in the new frame \(x^{L_0}\) gives integral Hasse coefficients
\(\binom{\delta+1}{m}Z_j\), with \(\delta=x\partial_x-y\partial_y\). At the final node one uses \(y'=ay\), so \(xy'=aq\), and the usual logarithmic base lift. This verifies the new regular-current lattice directly; it does not identify it with an unproved saturation of the one-gon lattice.

The detailed state/current identities and marked-point construction are recorded in [the marked radial calculation](marked-radial-connection.md).

## The actual transport of a mark

The ratio

\[
a_i(u,q,\lambda)
=\frac{p_i(uq,\lambda)}{p_i(q,\lambda)}
=u^{k_i}\frac{U_i(uq,\lambda)}{U_i(q,\lambda)}
\tag{9}
\]

is a unit congruent to one modulo \(\epsilon\). The old and new local coordinates are related by

\[
v_i=a_i(1+v_i')-1.
\tag{10}
\]

The induced state operator is built from

\[
e^{(a_i-1)T_i}a_i^{H_i},
\qquad T_i=L_{-1}^{(i)},\quad H_i=L_0^{(i)}.
\tag{11}
\]

At a fixed \(\epsilon\)-order this has finite conformal support, and its coefficients are integral by divided translation and integral grading. Together with the substitution of the marked position, (11) conjugates the actual global residue operators to those for the moved marks. This follows directly by changing the residue variable in (10).

Since the displacement is nilpotent and the marks remain on their respective smooth components of the semistable model, the puncture complement and the regular-current presentation are identified coefficientwise. Thus the mark step preserves the global Ward relation submodule. It does not depend on a perfect invariant form.

The two types of motion have an exact compatibility. Put

\[
C_i=H_i+T_i,\qquad
\nabla_i=x_i\partial_{x_i}+C_i
\quad(i>1).
\]

The Möbius coefficient \(1+v_i\) has zero third derivative, so its commutator with the genus coefficient has no central term. Explicitly,

\[
x_i\partial_{x_i}F_i
=x_i(1+v_i)^2 Z'(x_i(1+v_i),Q),
\]
\[
[\operatorname{Vir}(1+v_i),\operatorname{Vir}(F_i)]
=\operatorname{Vir}(F_i-(1+v_i)F_i')
=-\operatorname{Vir}(x_i\partial_{x_i}F_i).
\]

Consequently

\[
[\nabla_i,\nabla_Q]=0,\qquad
[\nabla_i,\nabla_j]=0.
\tag{12}
\]

Thus the two-stage construction is the finite parallel-transport jet of the pulled-back radial connection. It is not an arbitrary sequence of maps chosen only to reproduce a scalar trace.

## The selected vacuum trace

Let \(\mathbf v=\mathbf1^{\otimes r}\) be the state with vacuum at every retained mark, and let \(\mathcal T_u\) denote the two-stage transport. The mark motion acts trivially on \(\mathbf v\). At every \(i>1\), the function \(F_i\) is regular at the mark, so its Virasoro residue annihilates the vacuum. Every iterate of the genus connection therefore leaves those factors in the vacuum; only the distinguished identity factor can become nonvacuum.

Apply the accepted global forward sewing and then its scalar vacuum trace. The ordinary intertwining relation
\(D_Q\mathcal S=\mathcal S\nabla_Q\) gives

\[
\operatorname{Tr}_{\mathrm{sew}}(\mathcal T_u\mathbf v)
=\sum_{h\geq0}d_h(u^rQ)^h
\pmod{\epsilon^{r+1}}.
\tag{13}
\]

This comparison is made on the integral scalar target; no divided sewing identity is inferred by cancelling \(r!\) in an integral Ward quotient. In particular,

\[
\boxed{
\operatorname{CT}_{q}\!
\left(
Q^{-n}[\epsilon^r]\,
\operatorname{Tr}_{\mathrm{sew}}(\mathcal T_u\mathbf v)
\right)
=\binom{rn}{r}d_n
\equiv n d_n\pmod r.
}
\tag{14}
\]

Here \(Q=a(\lambda)q^r\), so the displayed normalization includes its shape unit. The final congruence is the accepted integral Euler-binomial congruence for \(r=3,4\). Formula (14) now comes from an actual retained-mark divided Ward operation, and not solely from applying a formal Hasse derivative to the character.

The [restricted-curvature calculation](tate-restricted-curvature.md) proves the stronger reduction of (5) on the one-point global Ward quotient: the extra dyadic term lies in the Ward submodule modulo four. Applying that assertion to a general marked tensor product requires the corresponding full set of residues. It is not needed for the scalar computation (14).

## The selected cyclic comparison

The selected all-vacuum output admits a stronger comparison than the full transport. Let \(X_s\) be the global genus connection whose kernel pole is at the retained mark \(p_s\), written using the common centered coordinates \(v_i=z/p_i-1\). In the universal pointed family, \(D_Q\) holds all marked positions fixed. Changing the distinguished identity does not change this base derivative. Directly from the residue formula,

\[
\boxed{
X_s-X_t=\rho(J_{s,t}),\qquad
J_{s,t}
=z\left(
Z(z/p_s,Q)-Z(z/p_t,Q)
\right)\omega\,dz.
}
\tag{15}
\]

The coefficient in parentheses is elliptic, because the two quasiperiods cancel. It has poles only at the retained marks. It is integral and regular at every \(I_r\) node. Indeed, in (8), with \(p_s=q^{k_s}U_s\), the ratio is
\(\zeta=z/p_s=q^{j-k_s}x/U_s\). If \(j\geq k_s\), both \(\zeta\) and \(Q/\zeta\) are regular on the node chart. If \(j<k_s\), use
\[
Z(\zeta,Q)=1-Z(\zeta^{-1},Q),
\qquad
\zeta^{-1}=q^{k_s-j-1}U_s y,
\]
and the same regular expansion. The logarithmic expression for the current in (15) is its regular scalar coefficient times \(\omega_{\log}\,d\log z\). The conformal vector has \(L_1\omega=0\), so the branch inversion introduces no additional descendant term. Thus \(J_{s,t}\) belongs to the actual global current lattice; it is not a merely generic current.

Each \(X_s\) normalizes the Ward submodule \(I\). Equation (15) consequently makes the induced operators on the integral quotient equal. Because every coefficient of \(\mathcal B_u^{<pr}(X)\) is an \(R\)-polynomial, it follows that

\[
\mathcal B_u^{<pr}(X_s)
\equiv\mathcal B_u^{<pr}(X_t)\pmod I.
\tag{16}
\]

This step uses neither division in the quotient nor its saturation.

For the all-vacuum source, the full transport with identity \(s\) agrees with the corresponding genus transport on its output:
\[
\mathcal T_{u,s}\mathbf v
\equiv\mathcal B_u^{<pr}(X_s)\mathbf v\pmod I.
\tag{17}
\]
The genus iterates create states only at \(s\); all other factors remain vacuum, and the mark-motion operations on those factors are the identity. The coefficient at \(s\), expressed in its centered coordinate, depends only on \(Q\), so substitution of the other marked positions adds no term. In the frame that keeps the reselected identity fixed, (17) is a literal equality. In an absolute multiplicative frame, a remaining operation at the active mark is trivial modulo \(I\) by the divided-current argument below.

The coordinate comparison is also exact. Under identity reselection \(\zeta=z/p_s\),
\[
\frac{\zeta}{p_i/p_s}-1=\frac z{p_i}-1.
\tag{18}
\]
Thus the centered state coordinates agree. The cyclic graph action permutes the marked factors, fixes \(Q\), and commutes with the radial substitution \(q\mapsto uq\). Equations (16)–(18) prove that the coefficients of \(\mathcal T_u\mathbf v\), in particular the selected order-\(r\) coefficient, define cyclic invariant classes in the actual integral Ward quotient.

If retained deck representatives are reset by powers \(Q^{m_i}\), the genus derivative in the new parameters can acquire \(\sum_i m_i\nabla_i\). The active identity has \(m_s=0\); every other \(\nabla_i\) annihilates the vacuum and all its genus iterates, whose coefficient depends only on \(Q\). Those operators commute with \(X_s\) by (12). Consequently this deck change also leaves the selected polynomial outputs unchanged. No equality on arbitrary colored inputs is inferred from this observation.

There is a separate exact check on potential formal global-translation discrepancies in this sector. The [marked radial calculation](marked-radial-connection.md) constructs integral elliptic currents
\[
\binom{z\partial_z}{j}Z(z/p_s,Q)
\quad(j>0)
\]
whose action on the all-vacuum tensor gives
\((-1)^j\binom{T_s+H_s+j-1}{j}a\) at \(s\). Integral triangular induction yields
\(\binom{T_s+H_s}{j}a\in I\) with all other factors vacuum. Therefore
\[
e^{(b-1)T_s}b^{H_s}
=\sum_{j\geq0}(b-1)^j\binom{T_s+H_s}{j}
\]
acts as the identity in that sector for every formal unit \(b\equiv1\). This is an explicit global-current argument, rather than the invalid inference that ordinary Lie coinvariants automatically kill every divided group action.

The conclusion concerns the selected vacuum-source outputs and their cyclic relabelings. It does not assert cyclic equivariance of the complete transport on arbitrary colored tensor inputs.

## The remaining norm comparison

The finite radial jet, its selected cyclic invariance, and the scalar coefficient (14) are now available on the same global regular-current Ward model. Invariance alone does not make this class a cyclic norm.

The next specific target is to transport the accepted moving-origin norm-one cochain through this finite global Ward comparison, while retaining its selected boundary coefficient. The previous finite pushforward can change the representative while preserving a nonzero Tate class, so it cannot be used as a cancellation theorem. Neither the primitive boundary comparison nor its norm cancellation is proved here.
