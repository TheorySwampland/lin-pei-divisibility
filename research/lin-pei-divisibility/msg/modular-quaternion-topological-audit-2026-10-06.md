# Quaternion group and anomaly audit

Status: the topological and character-counting gate passes for the canonical special-unitary lift and even $n$. This responds to [the quaternion assignment](root-quaternion-comparison-next-2026-10-06.md). The physical trace on nonliftable quotient pairs and the actual coherent orbifold are separate gates. The completed cyclic-four comparison is used as a frozen result, not re-audited here. An independent reader separately checked the quotient cohomology, Spin ambiguity, and invariance of the String obstruction under changing the Spin lift.

## Actual representation

Write $Q=Q_8$ with generators $i,j$ and central element $t=-1$. Its defining special-unitary representation $U$ is given by

\[
i\longmapsto\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad
j\longmapsto\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

These matrices square to $-I$ and anticommute. Their underlying real matrices are signed coordinate permutations. For

\[
W=U^{\oplus12n},\qquad \rho=W_{\mathbb R},
\]

the complex and real dimensions are $24n$ and $48n$, respectively. Central parity acts as $-I_{48n}$. The map through $SU(24n)$ supplies an actual Spin lift, denoted $s_0$.

The lift is parity-normalized. In one complex two-dimensional summand, a determinant-one path to $-I$ has angles $(\pi,-\pi)$, and its Spin value is minus the ordered four-dimensional Clifford volume. On $12n$ summands, the product of these signs is $(-1)^{12n}=1$. Thus $s_0(t)$ is the positive ordered volume of all $48n$ coordinates.

## Integral generator from the sphere bundle

The defining $Q$ action on the unit sphere $S(U)=S^3$ is free and orientation preserving. Its Borel sphere bundle

\[
S^3\longrightarrow EQ\times_QS^3\longrightarrow BQ
\]

has total space homotopy equivalent to the oriented spherical space form $M=S^3/Q$. The real Euler class is $e(U_{\mathbb R})=c_2(U)$. The relevant oriented Gysin segment is

\[
0\longrightarrow H^3(BQ;\mathbb Z)
\longrightarrow H^3(M;\mathbb Z)
\xrightarrow{\pi_!}H^0(BQ;\mathbb Z)
\xrightarrow{\cdot c_2(U)}H^4(BQ;\mathbb Z)
\longrightarrow H^4(M;\mathbb Z)=0.
\]

Both middle groups are $\mathbb Z$. Restricting an orientation class of $M$ to the fibre is pullback along the degree-eight covering $S^3\to S^3/Q$. Hence $\pi_!$ is multiplication by eight. Exactness proves

\[
\boxed{H^3(BQ;\mathbb Z)=0,\qquad
H^4(BQ;\mathbb Z)=\mathbb Z/8\{c_2(U)\}.}
\tag{1}
\]

This identifies the particular Chern class as a generator, rather than merely quoting the abstract cohomology group. The group calculations agree with [Tomoda–Zvengrowski, Proposition 3.5 and Theorem 3.6](https://arxiv.org/pdf/0904.1876#page=10), which give the integral cohomology of generalized quaternion groups.

Since $c_1(U)=0$, direct sum introduces no cross term:

\[
c_2(W)=12n\,c_2(U)=4n\,c_2(U)\quad\text{in }\mathbb Z/8.
\]

For the $SU$-induced Spin lift, the universal integral identity is $\lambda(\rho)=-c_2(W)$. Consequently

\[
\boxed{\lambda(\rho)=0\quad\Longleftrightarrow\quad n\text{ is even}.}
\tag{2}
\]

This is a global obstruction. On every cyclic-four subgroup, $U$ restricts to $\chi\oplus\chi^{-1}$ and its second Chern class is minus the square of the degree-two generator. The class $4c_2(U)$ restricts to zero there. Thus the nonzero obstruction for odd $n$ is invisible to all three cyclic-four restrictions; those restrictions alone would not justify a global String lift.

For even $n$, each fixed anomaly-free Spin bundle has one equivalence class of String lifts because the first group in (1) vanishes. This does not assert that its space of representatives and self-equivalences is contractible.

## Four normalized Spin lifts

Parity normalization does not specify a unique Spin lift on $Q$:

\[
\operatorname{Hom}(Q,C_2)\cong C_2^2.
\]

Every such character kills the commutator subgroup $\{1,t\}$, so all four lifts preserve the required value on parity. If the character has values $(-1)^{\epsilon_i}$ and $(-1)^{\epsilon_j}$ on $i,j$, its values on the three cyclic-four generators are

\[
\bigl((-1)^{\epsilon_i},(-1)^{\epsilon_j},
(-1)^{\epsilon_i+\epsilon_j}\bigr).
\tag{3}
\]

The allowed changes therefore flip either none or exactly two of the cyclic restrictions.

All four lifts have the same integral $\lambda$. To verify this without dividing a torsion class, consider central multiplication

\[
\mu:\operatorname{Spin}(48n)\times C_2\longrightarrow\operatorname{Spin}(48n).
\]

Since $B\operatorname{Spin}(48n)$ is 3-connected, degree-four Künneth gives only the summands $\mathbb Z\{\lambda\}$ and $\mathbb Z/2\{u^2\}$, with no mixed or Tor term. Thus $\mu^*\lambda=\lambda+a u^2$. The central $C_2$ factors through $\operatorname{Spin}(2)$, whose vector plane has circle weight two. On its torsion-free degree-four cohomology, $\lambda=2z^2$; restriction to $BC_2$ gives zero. Hence $a=0$. Pulling back proves that twisting a Spin lift by any character leaves $\lambda$ unchanged.

In particular, all four normalized lifts admit String structures when $n$ is even, and none does when $n$ is odd. Each admissible lift has the unique String equivalence class already identified.

## Which cyclic lift is inherited

The canonical $SU$ lift restricts to the first, scalar cyclic-four lift on each of the three cyclic-four subgroups. Here is an explicit check for $\langle i\rangle$. Its complex character has $12n$ copies each of $\chi$ and $\chi^{-1}$. Reverse the complex structure in the $12n$ inverse-character planes. This is orientation preserving, and conjugates the real generator to the scalar quarter-turn on $24n$ complex planes.

Before conjugation, the canonical Spin element is the product of half-angle rotations with opposite signs on the two planes of each defining summand. After the indicated real conjugation it is the product of positive quarter-turn Spin factors. For the scalar $SU(24n)$ lift, the determinant-one path correction contributes $(-1)^{6n}=1$, so this is precisely $s_0$ in the completed cyclic-four comparison. The other two quaternion generators are conjugate to $i$ inside $SU(2)$, so their restrictions agree.

The cyclic-four parameter is $m=3n$. For even $n$, $m$ is even, and the completed cyclic-four theorem selects exactly this first lift as the type-zero bosonic quotient. Therefore the canonical quaternion lift is good on all three cyclic restrictions. By (3), every other normalized quaternion Spin lift is bad on exactly two restrictions. The global String condition alone cannot distinguish these choices.

## Full quotient anomaly detection

Put $A=Q/\{1,t\}\cong C_2^2$ and let $u,v\in H^2(BA;\mathbb Z)$ be the two standard integral degree-two generators. The positive even integral cohomology of $BC_2$ is $\mathbb Z/2$, and its positive odd cohomology vanishes. In degree four, Künneth therefore has precisely the three tensor terms of bidegrees $(4,0),(2,2),(0,4)$; its Tor terms would require total degree five and vanish. Thus

\[
H^4(BA;\mathbb Z)=\mathbb F_2\{u^2,uv,v^2\}.
\]

Restriction to the three order-two subgroups generated by $\bar i,\bar j,\bar i\bar j$ has matrix

\[
\begin{pmatrix}
1&0&0\\
0&0&1\\
1&1&1
\end{pmatrix}.
\tag{4}
\]

It is invertible over $\mathbb F_2$. Equivalently, a class $a u^2+buv+c v^2$ restricts to $(a,c,a+b+c)$.

For a finite group, the exponential coefficient sequence identifies $H^3(A;U(1))$ with $H^4(BA;\mathbb Z)$ naturally under restriction. Therefore the three cyclic quotient restrictions detect the entire ordinary bosonic orbifold anomaly. Once the actual quotient action is supplied, its three type-zero restrictions prove its full anomaly class is zero. There is no additional anomaly class hidden from (4).

For clarity, changing the Spin lift by $(\epsilon_i,\epsilon_j)$ changes the three cyclic types to $(\epsilon_i,\epsilon_j,\epsilon_i+\epsilon_j)$ when $n$ is even. Formula (4) then identifies the quotient anomaly of that changed action as

\[
\epsilon_i u^2+\epsilon_j v^2.
\]

Thus only the canonical choice has zero quotient anomaly, although all four have zero String obstruction upstairs.

## Remaining discrete torsion

There is a separate lower-degree Tor term:

\[
H^3(BA;\mathbb Z)=\mathbb Z/2
\cong H^2(A;U(1)).
\tag{5}
\]

This is discrete torsion, not the degree-three $U(1)$ anomaly. It restricts trivially to every cyclic subgroup. Its nontrivial torus factor can be written, for elements $(r,s),(r',s')\in\mathbb F_2^2$, as

\[
\varepsilon((r,s),(r',s'))=(-1)^{rs'+sr'}.
\]

It equals minus one exactly on independent pairs, and plus one on every dependent pair. Consequently cyclic comparison does not select between the two discrete-torsion choices. If the separately proposed vanishing of all independent-pair physical traces is proved, both choices have the same orbifold character. The current topological calculation does not itself establish that vanishing or identify the resulting extensions.

## Forty commuting pairs and trace normalization

Let $H_i,H_j,H_k$ be the three cyclic-four subgroups and $D=\{1,t\}$. Every noncentral element has centralizer its cyclic-four subgroup. Therefore every commuting ordered pair lies in one of $H_i^2,H_j^2,H_k^2$, and the intersection of any two of these sets is $D^2$.

Inclusion–exclusion gives

\[
|\operatorname{Comm}(Q)|=3\cdot16-3\cdot4+4=40.
\]

Equivalently, the two central elements contribute $2\cdot8$ centralizer elements and the six noncentral elements contribute $6\cdot4$.

For any fixed global cohomology class and its naturally restricted HKR characters $f$, the same pointwise set identity gives

\[
\sum_{\operatorname{Comm}(Q)}f
=\sum_{r\in\{i,j,k\}}\sum_{H_r^2}f-2\sum_{D^2}f.
\]

All elements have two-power order. Thus the height-two character formula at two includes every commuting pair, with the usual raw-pair denominators $8,4,2$. It follows that

\[
\boxed{\tau_Q(e)=\frac12\left(
\tau_{H_i}(e)+\tau_{H_j}(e)+\tau_{H_k}(e)-\tau_D(e)
\right).}
\tag{6}
\]

This is the same normalization as [Strickland, §10, Theorem 10.2](https://arxiv.org/pdf/math/0011109#page=33). The terms in (6) must be restrictions of the same globally supplied class; no independently chosen local String or Spin phases have entered the argument.

There are ten dependent ordered pairs in $A^2$ and six independent ones. Every dependent pair has four commuting lifts to $Q$, accounting for the forty pairs above. Every independent pair has commutator $t$ for all four choices of lifts and is therefore absent from this Borel character sum. This is a nonliftable-holonomy issue, rather than the prime-to-two issue from the mixed-order example.

## Conditional character consequence

For the canonical lift and even $n$, the completed cyclic-four comparison applies to each term of (6), with $m=3n$ and common normalization $\eta^{-48n}$. Its direct parity restriction gives the parity lattice character. The spectral trace therefore has the established edge

\[
\boxed{\phi_2(\tau_Qe)
=\eta^{-48n}\frac{3Z_{V_{L_{3n}}}-Z_{V_{D_{24n}^+}}}{2}.}
\tag{7}
\]

Equation (7) is a spectral conclusion from the audited global lift and subgroup restriction. Identifying its right-hand side with an actual noncyclic orbifold character still requires the physical gate. If the independent quotient-pair traces vanish and the coherent anomaly-free quotient construction is supplied, the ordinary $1/4$ quotient average gives exactly the same formula: its dependent-pair sum is the sum of the three cyclic quotient sums minus twice the untwisted identity trace.

The remaining physical work is therefore precise. It must establish the nonliftable-pair vanishing on the actual twisted modules and supply the coherent bosonic extension, retaining the discrete-torsion distinction in (5). No obstruction remains in the integral group, normalized canonical Spin, global String, quotient anomaly-detection, or spectral counting calculations above.

## Assembly review

The cohomological and spectral portions of [the quaternion assembly](modular-quaternion-comparison-assembly-2026-10-06.md) were read after saving this independent derivation. They pass without correction. In particular, its distinction between the canonical lift, the four normalized Spin choices, quotient anomaly, and quotient discrete torsion matches the calculations above. Its subgroup normalization uses the same global class and the correct denominators.

The optional alternative-Spin conclusion is also now unconditional as a spectral statement for even $n$: central-character twisting preserves $\lambda$ by the integral argument above, so every alternative lift has its unique String equivalence class. Two cyclic restrictions give the complementary quartic trace and one gives the selected quartic trace. Therefore

\[
\phi_2(\tau_Q e_{\sigma,s})
=\frac{\eta^{-48n}}2\left[
2(Z_0-Z_4)+Z_4-Z_0\right]
=\frac{\eta^{-48n}}2(Z_0-Z_4)
\]

for each of the three noncanonical normalized lifts. Their quotient actions have the two nonzero cyclic anomalies identified above, so this formula does not assert an anomaly-free physical extension for those actions.

The assembly's actual-extension source theorem, physical intertwiner vanishing, and weight-one level are covered by their separate assigned gates; this paragraph records the complete group-cohomology and spectral review only.
