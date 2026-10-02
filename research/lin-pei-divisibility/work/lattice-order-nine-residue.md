# Order-nine lattice residue

The later [quadratic trace theorem](lattice-order-nine-quadratic.md) completes Lin–Pei for every actual fixed-point-free type-zero order-nine lattice normal form, with the stronger divisor 24 when the primitive third-root multiplicity is positive. The reductions and additional formulas below remain valid; any remaining obstruction within that fixed-point-free target is superseded by the later theorem. Nonzero fixed spaces are not covered by that completion.

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), [order-nine projection](lattice-order-nine-projection.md), [Leech continuation](lattice-order-nine-leech.md), and [discriminant-gluing improvement](order-nine-discriminant-gluing.md) were read for this continuation. The Markdown style skill is applied. This note extracts an exact residue from the actual cube-twisted character. It proves new sufficient families and identifies the remaining seed-lattice congruence; it does not assert that congruence for every lattice.

## Result

Let $L$ be a positive-definite even unimodular lattice of rank $24n$, and let $\nu$ be a fixed-point-free isometry of exact order nine. Assume that its standard lift $g$ has type zero, and write

\[
\chi_\nu=\Phi_3^s\Phi_9^t,
\qquad s+3t=12n,
\qquad t>0,\qquad 3\mid t.
\tag{1}
\]

Let $W=V_L^{\operatorname{orb}(g)}$ be the actual canonical orbifold, and use character polynomials

\[
\frac{\theta_L}{\eta^{24n}}=P_L(j),\qquad Z_W=P_W(j).
\]

Put $F=L^{\nu^3}$, $\det F=3^{a_3}$, and

\[
D_h=3^d,\qquad d=\frac{3t-a_3}{2}\in\mathbb Z,
\qquad d\ge\left\lceil\frac t2\right\rceil\ge2.
\tag{2}
\]

This is the actual cube-twisted defect and its [reviewed ground-trace bound](lattice-order-nine-leech.md#general-ground-trace-bound). The integer $d$ is a valuation, not merely a real lower bound.

Define $z=(\eta(\tau)/\eta(3\tau))^{12}$. The actual cube-twining function is a finite integral Laurent polynomial

\[
T_{03}(\tau)=Q(z(\tau)),\qquad
Q(z)=\sum_j c_jz^j\in\mathbb Z[z,z^{-1}].
\tag{3}
\]

Its constant Laurent coefficient $c_0$ satisfies $D_h\mid c_0$. The exact residue is

\[
\boxed{9P_W(0)\equiv P_L(0)+8c_0\pmod{27}.}
\tag{4}
\]

Consequently:

* Every seed admitting this action satisfies $72\mid P_L(0)$.
* If $D_h\ge27$, then

    \[
    \boxed{3\mid\dim W_n\quad\Longleftrightarrow\quad27\mid P_L(0).}
    \tag{5}
    \]

    In particular, this equivalence holds whenever $t\ge6$.
* For $n\ge2$, the seed condition $27\mid P_L(0)$ is sufficient for $24\mid\dim W_n$, without a condition on $D_h$ beyond (2).

Every actual type-zero fixed-point-free order-nine standard-lift orbifold of $V_{\Lambda^n}$ is therefore covered for $n\ge2$, where $\Lambda$ is the Leech lattice. More generally, the same holds for an orthogonal sum of two or more Niemeier lattices, with no assumption that the isometry preserves the chosen rank-24 factors. A diagonal action on an orthogonal sum of two or more arbitrary rank-$24n_i$ seeds of the same kind is also covered, without assuming divisibility for their individual orbifolds.

The universal factor eight for actual order-nine lattice orbifolds is already proved by the order-three lattice intermediate and its specific residual order-three automorphism; see [the projection note](lattice-order-nine-projection.md#primitive-inserted-trace). Thus proving the factor three here gives the stated divisor 24. The equivalence in (5) is a stronger demand than the Lin–Pei target when $3\mid n$; no claim that this extra factor is required by the original problem is intended.

## Actual trace and primary input

The odd-order lift-power formula makes every power of $g$ standard on its own fixed lattice: [Gemünden–Keller, Theorem 3.3, equation (11), and Corollary 3.4](https://arxiv.org/html/1802.10581v1). Their Theorems 3.7 and 3.8 give the lattice character and oscillator formulas. In particular,

\[
\rho_g=\frac{3s+7t}{27}>n,\qquad
\rho_{g^3}=\rho_{g^6}=\frac t3>0.
\tag{6}
\]

The primitive inequality follows from (1), and applies to every primitive power. Type zero gives $9\rho_g=s+7t/3\in\mathbb Z$, hence $3\mid t$. All nonidentity twisted modules are positive, so [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3) give the actual holomorphic orbifold and compatible type-zero traces $T_{ab}$, with indices modulo nine. They satisfy

\[
T_{ab}(-1/\tau)=T_{b,-a}(\tau),\qquad
T_{ab}(\tau+1)=T_{a,a+b}(\tau),\qquad
9P_W(j)=\sum_{a,b\bmod9}T_{ab}.
\tag{7}
\]

The precise phase-free normalization follows from the EMS Fourier matrix as written out in [cyclic-elliptic-congruence.md](cyclic-elliptic-congruence.md#integral-twisted-traces). Its modular label orbits have representatives $(0,0),(0,1),(0,3)$, of sizes one, 72, and eight.

In a finite-order lattice-VOA normal form $g=\widehat\nu e^{2\pi i h_0}$ with $h$ fixed by $\nu$, fixed-point-freeness forces $h=0$. Thus the present result includes that normal-form case and its conjugates. It is not a statement about isometries with a nonzero fixed lattice or unspecified rational shifts.

## Cube Laurent polynomial

Since $g^3$ and $g^6$ are standard on the same fixed lattice, their twining functions coincide. Applying (7), or the order-three version of it, shows that $T_{03}$ is invariant under $\Gamma_0(3)$. It is holomorphic on the upper half-plane and has possible poles only at the two cusps. Its actual lattice formula is

\[
T_{03}(\tau)
=\frac{\theta_F(\tau)}
{\eta(\tau)^{2s-3t}\eta(3\tau)^{3t}}.
\tag{8}
\]

In particular its Laurent expansion at infinity has integer coefficients, including when $2s-3t<0$.

The function $z$ is a Hauptmodul for $\Gamma_0(3)$ with one simple pole at infinity and one simple zero at the other cusp. This is [Maier, Table 2](https://arxiv.org/html/math/0611041), in the reciprocal normalization $t_3=729/z$. Therefore a modular function with poles only at these cusps is a finite Laurent polynomial in $z$. This first gives (3) with complex coefficients.

For completeness, integrality at infinity makes all of those coefficients integers. One has

\[
z=q^{-1}(1+q\mathbb Z[[q]]),\qquad
z^{-1}=q(1+q\mathbb Z[[q]]).
\]

Starting with the most negative Fourier power, successively subtract the corresponding integral multiple of $z^j$ for positive $j$, then subtract the integral constant. In the remainder, the coefficients of $q,q^2,\ldots$ successively recover the coefficients of $z^{-1},z^{-2},\ldots$, because each has leading coefficient one. The original Laurent polynomial is finite, so this process proves $c_j\in\mathbb Z$ for every $j$. The same argument works for a Laurent polynomial with any common integer denominator after that denominator is scaled out.

Now use the Fricke substitution. Direct eta transformation gives

\[
z\left(-\frac1{3\tau}\right)=\frac{729}{z(\tau)}.
\]

Let $H(\tau)=T_{30}(\tau)$ be the complete cube-twisted character. Exact modular covariance gives

\[
H(3\tau)=Q\left(\frac{729}{z(\tau)}\right).
\tag{9}
\]

The standard twisted-lattice formula is

\[
H(\tau)=D_h\,
\frac{\theta_{F^*}(\tau)}
{\eta(\tau)^{2s-3t}\eta(\tau/3)^{3t}}.
\tag{10}
\]

The coefficient of its lowest power is exactly $D_h$, because zero is the unique zero-energy fixed momentum. The quotient in (10) has integer coefficients, and its exponents lie in $\frac13\mathbb Z$ by the order-three type-zero sector rule. Thus $H(3\tau)/D_h$ has an integral Laurent expansion in $q$. Applying the preceding Laurent-integrality argument to (9), after division by $D_h$, proves

\[
\frac{729^j c_j}{D_h}\in\mathbb Z
\quad\text{for every }j.
\]

Together with $c_j\in\mathbb Z$, this gives the precise coefficient bound

\[
\boxed{
v_3(c_j)\ge\max(0,d-6j),
\qquad
3^{\max(0,d-6j)}\mid c_j.
}
\tag{11}
\]

Here all exponents in the divisibility statement are nonnegative integers. In particular $D_h\mid c_0$.

The cusp orders also show that the powers occurring in $Q$ lie between $-\max(0,3n-t)$ and $n$. If $t\ge3n$, it is a polynomial. Equation (9) and the actual lowest weight give the sharper facts

\[
c_0=0\quad(t>3n),\qquad
c_0=D_h\quad(t=3n).
\tag{12}
\]

These statements refer to the Laurent constant in the coordinate $z$, not to the ordinary Fourier constant of $T_{03}$.

## Primitive elliptic value

Set

\[
x=\left(\frac{\eta(\tau)}{\eta(9\tau)}\right)^3,
\qquad b=\frac t3\in\mathbb Z_{>0}.
\]

Fixed-point-freeness and (1) give the exact primitive twining function

\[
T_{01}(\tau)
=\frac{\eta(\tau)^s\eta(3\tau)^{t-s}}{\eta(9\tau)^t}
=x^b z^{n-b}.
\tag{13}
\]

Negative values of $n-b$ are allowed. The primary-source identities [Maier, Tables 2, 4, and 6](https://arxiv.org/html/math/0611041), in the normalizations just used, are

\[
z=\frac{x^3}{x^2+9x+27},\qquad
j=\frac{(z+27)(z+243)^3}{z^3},
\]

\[
j=
\frac{(x+9)^3(x^3+243x^2+2187x+6561)^3}
{x^9(x^2+9x+27)}.
\tag{14}
\]

They also have the independent exact finite certificates in [the previous note](lattice-order-nine-leech.md#finite-identity-certificate) and its [script](order_nine_eta_check.py).

At every modular translate of $\rho=(-1+\sqrt{-3})/2$, one has $j=0$. There are two possible types of $(x,z)$ value:

\[
x=-9,\ z=-27;
\qquad
x^3+243x^2+2187x+6561=0,\ z=-243.
\tag{15}
\]

The eta quotients are finite and nonzero on the upper half-plane, so no denominator in this deduction contributes a spurious zero. The cubic's Newton polygon has the single edge from $(0,8)$ to $(3,0)$; its roots all have normalized valuation $8/3$ at every place over three. It follows that every primitive twisted trace at $\rho$ has valuation equal to one of

\[
3n-\frac t3,
\qquad
5n-\frac{7t}{9}.
\tag{16}
\]

Since $t\le4n$, these are at least $5n/3$ and $17n/9$, respectively. For $n\ge2$ each is greater than three. If $n=1$, (1) forces $t=3$, and the two valuations are two and $8/3$. Hence every primitive elliptic value has valuation at least two for all $n\ge1$.

The sum of the 72 primitive values has valuation at least three even when $n=1$. Indeed, $ST$ fixes $\rho$ and acts on labels by $(a,b)\mapsto(b,b-a)$. Its primitive-label orbits all have length six. A fixed vector of $(ST)^2$ has $3a=3b=0$, hence is nonprimitive, and no other proper power fixes a primitive label. Exact covariance makes values constant on these six-element orbits, contributing one further factor of three. Thus

\[
\sum_{\gcd(a,b,9)=1}T_{ab}(\rho)
\in27\,\overline{\mathbb Z}_{(3)}.
\tag{17}
\]

Here the notation means divisibility at every valuation over three in a number field containing the values. Their algebraicity follows directly from (14) and the finite modular label orbits.

## Cube elliptic value and exact residue

Every one of the eight nonzero labels divisible by three is a modular translate of $T_{03}=Q(z)$. At $\rho$, its argument $z$ is $-27$ or $-243$, of valuation three or five. For $j\ge1$, (11) gives $v_3(c_jz^j)\ge3j\ge3$. For $j=-k<0$, it gives

\[
v_3(c_{-k}z^{-k})
\ge d+6k-5k=d+k\ge3.
\]

The constant coefficient has valuation at least $d\ge2$. Consequently

\[
Q(-27)\equiv Q(-243)\equiv c_0\pmod{27},
\qquad
v_3(Q(-27)),v_3(Q(-243))\ge2.
\tag{18}
\]

This uses every Laurent coefficient, including negative powers, rather than assuming the cube-twining function is a polynomial.

Evaluating the actual orbifold average (7) at $\rho$, its zero label is $P_L(0)$, its primitive-label sum satisfies (17), and its remaining eight values satisfy (18). Both $P_L(0)$ and $P_W(0)$ are rational integers. Divisibility at a place over three therefore reduces to ordinary integer divisibility for their difference, proving (4).

Reducing (4) modulo nine and using $9\mid c_0$ gives $9\mid P_L(0)$. The lattice theorem $24\mid P_L(0)$ is [Hopkins, Theorem 5.10, with analytic proof in §5.4](https://arxiv.org/pdf/math/0212397#page=15), equivalent to the Borcherds lattice constant theorem. Combining these divisors gives $72\mid P_L(0)$; no divisibility conjecture for $W$ was used in this step.

The [reviewed character congruence](modular-route.md) gives $\dim W_n\equiv P_W(0)\pmod{24}$. Thus (4) is equivalently the exact criterion

\[
\boxed{
3\mid\dim W_n
\quad\Longleftrightarrow\quad
P_L(0)+8c_0\equiv0\pmod{27}.
}
\tag{19}
\]

If $D_h\ge27$, (11) makes $c_0$ divisible by 27, and (19) reduces to (5). The lower bound in (2) makes this automatic for $t\ge6$.

## Sufficient family

Suppose $n\ge2$ and $27\mid P_L(0)$. If $D_h\ge27$, (5) gives the factor three. Otherwise (2) forces $D_h=9$, $t=3$, and $a_3=5$. Then $s=12n-9\ge15>a_3$, so the determinant criterion in [the earlier projection theorem](lattice-order-nine-projection.md#constructing-the-subspace) supplies its invariant Gram-unit rank-four subspace. Its primitive critical spaces are absent by (6), so that theorem applies. In both cases the already proved factor eight completes $24\mid\dim W_n$.

In particular, for $L=\Lambda^n$ one has

\[
P_L(j)=(j-720)^n,\qquad
v_3(P_L(0))=2n.
\tag{20}
\]

Thus every fixed-point-free type-zero order-nine action on this lattice is covered when $n\ge2$, irrespective of whether its permutation and factor actions separate into individually type-zero blocks. The $n=1$ Leech class studied in [the previous note](lattice-order-nine-leech.md) is also covered there. This corollary asserts divisibility for actual actions satisfying the hypotheses; it does not assert the existence of an action with arbitrary spectral multiplicities.

More generally, let $(L_i,g_i)$, $1\le i\le k$, be any $k\ge2$ actual examples satisfying this note's hypotheses, each of rank $24n_i$ with $n_i\ge1$. Their diagonal tensor action on $\bigoplus_iL_i$ is fixed-point-free, of exact order nine and type zero. Character multiplication and the seed result above give

\[
P_L(0)=\prod_iP_{L_i}(0),\qquad
v_3(P_L(0))\ge2k\ge4.
\]

Therefore its orbifold has critical dimension divisible by 24. This conclusion does not assume that any individual $V_{L_i}^{\operatorname{orb}(g_i)}$ already satisfies its missing factor of three. It is a statement about the diagonal cyclic action, not an identification of its orbifold with the tensor product of the individual orbifolds.

For an explicit family outside the earlier Gram-unit criterion, combine $A\ge1$ twisted Leech triples $(x,y,z)\mapsto(y,z,\sigma x)$, where $\sigma$ is a fixed-point-free order-three Leech isometry, with $B\ge1$ standalone Leech `9a` actions. Both actual constructions and their primary sources are recorded in [the projection note](lattice-order-nine-projection.md#actual-current-free-family) and [the Leech continuation](lattice-order-nine-leech.md#result). On $\Lambda^{3A+B}$ this gives

\[
n=3A+B,\quad s=3B,\quad t=12A+3B,
\quad D_h=3^{18A+2B}.
\]

The primitive $\Phi_3$ lattice is the direct sum of $B$ copies of the Leech `9a` cube-fixed lattice, so the earlier no-Gram-unit proof still applies. The primitive and cube lowest weights are

\[
\rho_g=n+\frac{A+B}{9}>n,
\qquad \rho_{g^3}=n+A>n.
\]

Thus all nonidentity critical sectors vanish, while (20) proves divisibility of the remaining untwisted invariant critical space. This gives actual examples with $t>3n$ and no projection witness. No new orbifold isomorphism type is asserted.

## Niemeier sum

Suppose $L=\bigoplus_{i=1}^n N_i$ is an orthogonal sum of Niemeier lattices, $n\ge2$, and has an actual action satisfying this note's hypotheses. Then

\[
\boxed{24\mid\dim V_L^{\operatorname{orb}(g)}{}_n.}
\]

The isometry need not preserve the displayed rank-24 summands. Instead consider the intrinsic irreducible components of the root system of $L$, which are permuted by $\nu$. For an orbit of length $\ell\mid9$, the return map $\nu^\ell$ on one component is fixed-point-free. Otherwise, transporting a nonzero return-fixed vector $u$ around the orbit gives the nonzero $\nu$-fixed vector $\sum_{j=0}^{\ell-1}\nu^j u$; its summands lie in distinct orthogonal component spaces.

Every irreducible root component therefore admits a fixed-point-free automorphism whose order is a power of three dividing nine. Its Coxeter number is divisible by three. Here is a direct check, using the Weyl-group and diagram decomposition in [Serre, Chapter V, §11, Proposition 9, and §§15–16](https://prclare.people.wm.edu/m410f23/Serre_Complex_semisimple_Lie_algebras.pdf#page=42):

* For $A_m$, an odd-order automorphism lies in its Weyl group $S_{m+1}$. On the sum-zero reflection representation, the fixed-space dimension is the number of permutation cycles minus one. A fixed-point-free return map must therefore be one cycle, of length three or nine. Its Coxeter number $m+1$ is divisible by three.
* For $D_m$, $m\ge5$, an odd-order automorphism is a signed permutation in its Weyl group. Each cycle has positive sign product, since a negative cycle would have even order. Each such cycle has a fixed vector, so this root type cannot occur.
* The remaining types $D_4,E_6,E_7,E_8$ have Coxeter numbers $6,12,18,30$, all divisible by three. No existence assertion for a fixed-point-free return map in every one of these types is needed.

In each rooted Niemeier lattice all components have the same Coxeter number $h_i$, and it has $24h_i$ roots; the rootless case has $h_i=0$. These are [Borcherds, thesis, Lemmas 2.2.3–2.2.4](https://math.berkeley.edu/~reb/papers/thesis/thesis.pdf#page=17). The preceding argument on intrinsic components therefore proves $3\mid h_i$ for every original factor, whether or not $\nu$ preserves that factor. The exact theta formula [Nagaoka–Takemori, §3.2, equation (4)](https://arxiv.org/html/1504.06715#S3.SS2) gives

\[
P_{N_i}(j)=j+24(h_i-30),\qquad 72\mid P_{N_i}(0).
\]

Character multiplication now yields $v_3(P_L(0))\ge2n\ge4$. The seed criterion proved above applies. This argument requires neither uniqueness of an orthogonal lattice decomposition nor separate type-zero actions on the chosen Niemeier factors.

## Rank-48 shell criterion

For a rootless rank-48 seed, let $N_4(L)$ be its number of norm-four vectors. Its theta and oscillator expansions give

\[
\frac{\theta_L}{\eta^{48}}
=q^{-2}+48q^{-1}+N_4(L)+1224+O(q),
\]

and therefore

\[
P_L(j)=j^2-1440j+N_4(L)+125280,
\qquad125280=27\cdot4640.
\tag{21}
\]

The only possible $t$ values are three and six. The first lies in the already proved projection range. In the second, $s=t=6$, $D_h\ge27$, and (5) becomes the exact condition

\[
\boxed{24\mid\dim W_2\quad\Longleftrightarrow\quad27\mid N_4(L).}
\tag{22}
\]

There is also an actual constraint on its rank-12 cube-fixed lattice $F$. Since $F$ is rootless and the cube lowest weight is two, (8), (12), and $z=q^{-1}-12+54q+O(q^2)$ give

\[
Q(z)=z^2+18z+N_4(F)-27,
\qquad
\boxed{N_4(F)=27+D_h.}
\tag{23}
\]

In particular $27\mid N_4(F)$, and $F$ contains norm-four vectors. Thus a rank-48 lattice of minimum norm at least six cannot realize this residual $t=6$ case. If it admits a fixed-point-free type-zero order-nine action at all, the remaining $t=3$ case is already covered. This is an exclusion under the actual action hypotheses, not an existence assertion for an extremal lattice with such an action.

## Boundary and review

The [discriminant-gluing theorem](order-nine-discriminant-gluing.md#result) already covers $t<3n$. For $n\ge2$, every numerically remaining case $t\ge3n$ has $D_h\ge27$, so its extra factor of three is exactly the seed congruence $27\mid P_L(0)$ by (5). If $t>3n$, all twisted critical sectors vanish; if $t=3n$, their selected cube contributions are divisible by three by [the ground-trace result](lattice-order-nine-leech.md#selected-cube-sector-divisibility). These facts are consistent with the residue criterion and do not establish the seed congruence universally.

The primitive eta identities are primary-source formulas and also retain their exact coefficient certificates from the preceding note. No additional formal character is being substituted for an actual lattice or orbifold. A failure of the seed congruence is not claimed here for a lattice carrying the required action.

The focused reviewer `/root/literature/normal_form_check/rank120_review` independently developed the Laurent/Fricke coefficient argument, checked the exact primitive valuations, and passed the residue congruence for every $n$, including the length-six orbit argument at $n=1$. The reviewer then passed the complete saved note, including the seed divisor, the two-block and arbitrary-Leech-power consequences, all mixed-family parameters, and all rank-48 expansions and exclusions. The supervising `/root/literature` agent independently passed the same complete saved-note argument. The author reran the exact eta certificate and independently checked the twelve primitive length-six orbits and rank-48 constants with integer arithmetic; all checks passed.

The Niemeier extension was supplied and independently audited by `/root/literature/bridge_search`, with a separate focused check by `/root/literature/bridge_search/root_aut_audit`. The author and supervising `/root/literature` agent independently checked the root-component return argument, ADE cases, and factor-polynomial conclusion. The author reopened the cited primary root and theta sources. The bridge reviewer then passed the complete saved Niemeier section, including its scope for isometries mixing the chosen factors. Final review status: **PASS**.
