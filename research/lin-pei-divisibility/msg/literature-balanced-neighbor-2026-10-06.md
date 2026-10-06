# Actual neighbor geometry for the balanced seed

This is a new derivation for review, not an asserted solution. It follows [the assigned seed question](order-nine-seed-assignment-2026-10-06.md). Write $K=L^\nu=J(9)$, $C=L\cap K^\perp$, $r=8a$, and $3\nmid n$. The frozen arithmetic gives $a\not\equiv0\pmod3$ and $a\ge1$. Identify the discriminant gluing of $L$ with a graph

\[
\gamma:A_K\longrightarrow A_C,
\qquad q_C\gamma=-q_K.
\]

The action of $\nu$ on $A_C$ is trivial, because it acts trivially on $K$ and preserves this graph.

## Full fixed-space companion

The subgroup $H=3A_K$ is maximal isotropic: $A_K\cong(\mathbb Z/9)^r$, $|H|=3^r$, and a representative $k/3$ has integral quadratic norm $Q_J(k)$. Also $H^\perp=H$. Let $C^+$ be the actual even overlattice of $C$ corresponding to $\gamma H$. Then

\[
K^+=K+H=K/3\cong J,
\qquad C^+\text{ is even unimodular},
\]

and

\[
L^+=K^+\perp C^+
\]

is an actual positive even unimodular lattice of the same rank. The action extends to $C^+$ and has the same rational profile. This construction uses the full discriminant graph; it is not only a local existence assertion. Its intersection with $L$ is the original graph restricted to $H$, and has index $3^r$ in both $L$ and $L^+$.

Moreover its top theta coefficient is exactly zero:

\[
P_{L^+}(0)=0.
\]

Indeed $\Theta_J$ has weight $4a$ and is a polynomial in $E_4,\Delta$. Every term contains $E_4^{a-3i}$, with exponent at least $a\bmod3\in\{1,2\}$. Thus $E_4$ divides $\Theta_{L^+}=\Theta_J\Theta_{C^+}$, so the coefficient of $\Delta^n$ vanishes. What is missing is a modulo-27 transfer from $L^+$ back to $L$; arbitrary maximal-isotropic gluing changes cannot be assumed to preserve that coefficient.

## Individual three-neighbor

Use the identification of the underlying module of $K$ with $J$, and let $v$ represent a nonzero line $h\subset J/3J$. Write $k\in K$ for the corresponding vector. Define

\[
M_h=\{x\in L:B(x,k)\equiv0\pmod3\},
\qquad L_h=M_h+\mathbb Z k/3.
\]

Here $Q(k)=9Q_J(v)$, so the added vector has integral quadratic norm and pairs integrally with $M_h$. Primitivity of $K$ ensures that the displayed character on $L$ is nonzero. Thus $L_h$ is an actual even unimodular three-neighbor. The definition depends only on the line $h$: changing $k$ by $3k_0$ changes the generator by $k_0\in M_h$ and does not change the kernel. Since $k$ is fixed, $\nu$ preserves the neighbor. Its fixed lattice is exactly

\[
K_h=K+\mathbb Z k/3.
\]

If $Q_J(v)\not\equiv0\pmod3$, then locally $K_h$ has one unimodular line and $r-1$ nine-level lines. Hence $d_0=1$ and its primitive defect is $3D\ge27$. The standard lift is still type zero: its rational eigenvalues and unshifted vacuum energy are unchanged. The already proved $d_0=1$, $D\ge3$ criterion in [the primitive-sector note](../work/order-nine-primitive-sum.md#result) therefore proves $24\mid\dim(V_{L_h}^{\operatorname{orb}(\widehat\nu)})_n$ for every such anisotropic line. This does not directly imply $27\mid P_{L_h}(0)$, because its fixed lattice is no longer $J(9)$ and the final theta simplification in the balanced reduction does not automatically apply.

## Exact incidence relation

The neighbor average can be written without dropping outside cosets. Put

\[
M=\{x\in L:B(x,K)\subset3\mathbb Z\},
\qquad U=M^*=L+K/3,
\]

and let $\Theta_{U,\mathrm{int}}$ count precisely the vectors of $U$ with integral quadratic norm. Let $N=(3^r-1)/2$ be the number of lines in $J/3J$. Then

\[
\boxed{\sum_h\Theta_{L_h}
=\Theta_{U,\mathrm{int}}
+\frac{3^{r-1}-3}{2}\Theta_L
+3^{r-1}\Theta_M.}
\]

To verify every multiplicity: a vector $x\in M$ occurs in all $N$ kernels; a vector $x\in L\setminus M$ occurs in $(3^{r-1}-1)/2=N-3^{r-1}$ kernels. Every vector of $U\setminus L$ determines one nonzero line through its class in $U/L\cong J/3J$. Writing it as $x+k/3$, its norm is integral exactly when $B(x,k)\equiv0\pmod3$, so it occurs in precisely that neighbor. These statements give the displayed identity.

Since $r\ge8$, the coefficient of $\Theta_L$ is divisible by three and $3^{r-1}\Theta_M$ vanishes modulo 27. The uncontrolled term $\Theta_{U,\mathrm{int}}$ remains. In particular this incidence identity supplies no division by a three-adic unit that could transfer the known companion statement to the desired $P_L(0)/9$ residue.

The same identity holds with the quadratic weight $q_S$ from the frozen balanced proof. That operator preserves $L\otimes\mathbb Z_{(3)}$, is self-adjoint and kills $K$. Consequently $B(k,Sx)=0$ and $S(k/3)=0$, so it preserves all the displayed neighbors, $M$, and $U$ over $\mathbb Z_{(3)}$. Moreover $q_S(x+k/3)=q_S(x)$, so this weight remains three-integral on $U$. The same incidence proof applies. Each weighted series has orbit factor nine after the fixed and cube-fixed vectors disappear. Even after division by nine, the coefficient of the original weighted series remains divisible by three. Thus the most immediate weighted averaging variant has the same explicit obstruction.

## Current implication

Actual companion existence is available, and many individual neighbors have already covered orbifolds. What is not yet available is the geometric relation on the remaining gluing coefficients that would transfer the critical residue. A promising refinement would need more than this ordinary incidence sum, for example a controlled identity for the integral-norm part of $M^*$ or additional vector-valued theta information. None of those additional identities is asserted here.
