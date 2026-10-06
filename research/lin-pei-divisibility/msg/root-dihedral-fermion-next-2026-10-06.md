# Dihedral fermion comparison after the quaternion case

The completed quaternion example reveals an immediate boundary: any group containing a quaternion subgroup whose central element is parity has the same obstruction at odd $n$. Its restricted real representation is $12n$ copies of the defining quaternion module, and the integral String obstruction is nonzero for odd $n$, independently of normalized Spin choice. Thus an extraspecial group containing such a subgroup cannot provide an odd-parameter String example. Do not spend a separate large computation on that already visible restriction.

A more informative next bounded case is the order-eight dihedral group $G=D_8=\langle r,s:r^4=s^2=1,srs=r^{-1}\rangle$, with parity $t=r^2$. Use $24n$ copies of its defining real plane representation, of total rank $48n$. Equivalently, take $12n$ copies of its complexified two-dimensional real representation $U$, whose determinant is the reflection character. Their determinant is trivial, giving a special-unitary Spin lift. Verify this actual lift, positive parity normalization, and its global String obstruction. A candidate calculation is

\[
c_2(U^{\oplus12n})=12n\,c_2(U)+\binom{12n}{2}c_1(U)^2=0:
\]

the first term should vanish because $H^4(BD_8;\mathbb Z)$ has exponent four, and the second because $c_1(U)$ has order two and its coefficient is even. Independently verify the degree-four exponent or derive this particular class directly. The Spin-character invariance of $\lambda$ is already proved in the quaternion note and can be reused.

The actual bosonic quotient is proposed to be $A=G/\langle t\rangle=C_2^2$ on $V_{D_{24n}^+}$. The rotation restriction is the quartic family with $m=3n$. Change the Spin lift by the character whose value on $r$ is $(-1)^n$ to select its good type-zero branch. The two reflection restrictions have real negative space of dimension $24n$, hence candidate twisted minimum $3n/2$ for either quantum-involution choice and type zero for all $n$. Verify their full lattice actions and minima, not just this fermion count. The rank-two quotient anomaly detector would then give full anomaly vanishing, and the positive simple-current existence route is already available.

In the complex chart diagonalizing $r$, the reflection swaps the $+1/4$ and $-1/4$ coordinates without the quaternionic minus sign. The same physical momentum fixedness obstruction should force all six independent quotient-pair traces to vanish, including any extra quantum-involution phase. This must be checked on the actual intertwined twisted module as before.

There is a new spectral compatibility issue. The three maximal abelian subgroups upstairs are one $C_4$ and two $C_2^2$, sharing the parity subgroup. Their commuting-pair union again has forty pairs. However, the binary comparison on each $C_2^2$ requires the restriction of one **global** String trivialization; separate existence of two matching local trivializations is insufficient. Compute $H^3(BD_8;\mathbb Z)$ and its restriction to the two Klein-four subgroups, and match the actual vacuum/sector normalization. The completed framed theorem is available locally, but it must not be applied with unrelated local String choices. This is likely the substantive new gate.

The expected physical character, if both reflection quotients have common character $Z_s$, is

\[
Z_W=\frac{Z_{L_{3n}}+2Z_s-Z_{D_{24n}^+}}2.
\]

For odd $n$, a candidate reflection lattice is the extension of $D_{12n}\perp D_{12n}$ by the four discriminant labels $(0,0),(s,s),(c,v),(v,c)$; the other Spin choice exchanges $s,c$ in both factors and should give an isometric lattice. For even $n$ the corresponding extension should be $D_{12n}^+\perp D_{12n}^+$. These are candidate concrete descriptions to verify. They supply an actual character rather than a formal average. At $n=1$, this predicts $Z_s=j-192$ and $Z_W=j-444$, with 300 currents; the possible $B_{12,2}$ interpretation is optional and not assumed. For larger $n$, the expected fixed current algebra is $D_{12n}$ at level two, which would already give divisor twelve by the intrinsic criterion. The purpose is again the normalized nonabelian comparison at odd parameters, not a claim that the family is arithmetically uncovered.

Keep this bounded to the actual group, full anomaly, omitted trace, and global String restriction gates. A completed negative gate is useful if the proposed simultaneous normalization fails. Reuse frozen proofs and existing reviewers, record detailed communication in the unit, and retain both the original universal goal and the limits of this particular family.
