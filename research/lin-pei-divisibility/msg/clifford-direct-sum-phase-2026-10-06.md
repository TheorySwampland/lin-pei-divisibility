# Clifford phase under direct sum

This is a new algebraic observation in the resumed sigma-comparison lane. It uses the frozen formulas in [the explicit Clifford theorem](../work/framed-clifford-phase.md), without changing that theorem. The formulas below do not identify a sigma orientation or a String reference. Independent review is requested.

## Additivity with ordered blocks

Fix an abstract elementary abelian group $G$ with distinguished $t$ and an ordered basis $d_1=t,d_2,\ldots,d_s$. Let $\rho$ and $\sigma$ be real coordinate sign representations on which $t$ acts by minus one. Each has rank divisible by sixteen and all sign weights divisible by eight. Neither representation need be faithful. Apply formulas (14)–(16) of the frozen theorem to the images of this fixed abstract basis; write the resulting function as $T_\rho(\beta,u)$.

The row, fusion, and singularity identities remain valid on the abstract group even if the basis images are dependent. Their verification uses the weight identities and the free coordinates on $G$, not independence of the images. For a faithful representation these are the actual rows of a holomorphic framed extension. For a nonfaithful representation they need not descend to its effective image.

Order the coordinates of $\rho\oplus\sigma$ by placing the complete $\rho$ block first. Then

\[
\boxed{T_{\rho\oplus\sigma}(\beta,u)
=T_\rho(\beta,u)+T_\sigma(\beta,u).}
\tag{1}
\]

Indeed, concatenation gives

\[
E_{\rho\oplus\sigma}(a,b)
=E_\rho(a_\rho,b_\rho)+E_\sigma(a_\sigma,b_\sigma)
+|a_\sigma||b_\rho|\pmod2.
\]

Every occurrence of $E$ in formulas (14)–(16) has arguments that are products of two codewords. Their weights in each block are divisible by four, so the cross term vanishes. All remaining terms are weights divided by eight, four, or two, or an undivided intersection weight, and are directly additive before reduction modulo two. This proves (1) on all of $G\times G$, including overlapping pairs.

The same argument proves additivity of the polarization and fusion corrections. Thus an integral combination of block rows, whenever compared in one compatible coordinate gauge, satisfies the algebraic laws belonging to the corresponding virtual weight and Clifford data. Equation (1) alone does **not** define a homomorphism from the unordered representation lattice to numerical phases: a coordinate permutation changes the chosen Clifford gauge, as follows.

## Coordinate permutation

For a coordinate permutation $\pi$, let

\[
q_\pi(a)=\sum_{\{i,j\}\text{ inverted by }\pi}a_i a_j\pmod2.
\]

The changed Clifford form obeys

\[
E_\pi(a,b)+E(a,b)
=q_\pi(a+b)+q_\pi(a)+q_\pi(b).
\tag{2}
\]

Writing $\beta=\sum_i x_i d_i$ and $u=\sum_j y_jd_j$, direct substitution in the explicit section gives

\[
\boxed{T_\pi(\beta,u)+T(\beta,u)
=q_\pi(\beta u)+B_\pi(\beta,u),}
\qquad
B_\pi(\beta,u)=\sum_{i,j}x_i y_jq_\pi(d_i d_j).
\tag{3}
\]

To check (3), the change in the quadratic part of $h_i(u)$ is $q_\pi(d_i u)+\sum_jy_jq_\pi(d_i d_j)$. The changed pair-fusion terms supply the polarization needed to combine $\sum_i x_iq_\pi(d_i u)$ into $q_\pi(\beta u)$. Weight terms and the fourth-intersection term do not change.

The function $B_\pi$ is symmetric and bilinear. Its diagonal coefficient is $q_\pi(d_i)$, equal to its $(1,i)$ coefficient because $d_1=t$ acts as the all-one word. Therefore

\[
B_\pi(v,t+v)=0.
\]

On disjoint pairs the $q_\pi(\beta u)$ term vanishes. Consequently changing the coordinate ordering changes the reference sign only by a member of the already realized relative family. This is also the precise correction required when replacing concatenated blocks by a global ordering of coordinate characters.

## The selected Spin splitting

The same construction records an explicit Spin lift. Put

\[
s_\rho(v)=T_\rho(t,v)=T_\rho(v,t)
=\sum_{i<j}x_i x_j E_\rho(d_i,d_j),
\qquad v=\sum_i x_i d_i.
\tag{4}
\]

The first equality follows from (14); for the second, all half-intersection and triple-intersection terms at $u=t$ are even. Since the code is doubly even and self-orthogonal, $E_\rho$ on its image is symmetric alternating. Hence $s_\rho$ has polarization $E_\rho$.

Using ordered coordinate Clifford products $e^{\rho(v)}$, the formula

\[
\widehat\rho(v)=(-1)^{s_\rho(v)}e^{\rho(v)}
\tag{5}
\]

is a homomorphism to $\operatorname{Spin}(r)$. The products lift the diagonal sign matrices because the weights are even; their multiplication cocycle is $E_\rho$ on this self-orthogonal code. Equation (4) cancels that cocycle. Moreover $s_\rho(t)=0$, so $t$ lifts to the chosen oriented volume element. With concatenated coordinates this Spin splitting is additive under direct sum as well.

## Nonfaithful warning

The abstract-group construction can retain information on the kernel of a block. Even with trivial Clifford form, take a repeated two-point block consisting of two disjoint octads, and an abstract basis $t,d_2,d_3$ for which $d_2$ and $d_3$ have the same octad image. Then

\[
T_\rho(x,y)=x_2y_2+x_3y_3,
\qquad
T_\rho(d_2+d_3,d_2)=1,
\]

although $d_2+d_3$ acts trivially on the coordinate representation. The row therefore does not descend to the effective code. In this example it differs from a pulled-back effective reference by an alternating bilinear form with $t$ in its radical, so ordinary discrete torsion accounts for the difference. In general, even the Spin splitting (5) can be nontrivial on a representation kernel, and an additional Spin comparison must then be retained.

Thus ordered-block additivity is an exact algebraic compatibility, and coordinate permutation is controlled explicitly. Turning it into a global sigma comparison still requires compatible Spin and String choices on nonfaithful blocks and a proof that virtual decomposition relations preserve the chosen geometric trivialization. Pointwise nonvanishing generation removes the numerical zero-factor issue after such compatible equalities are known; it does not supply those equalities.
