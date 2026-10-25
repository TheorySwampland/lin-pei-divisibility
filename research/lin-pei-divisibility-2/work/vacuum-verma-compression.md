# Vacuum compression and the Verma correction

Author derivation, 2026-10-25, continuing from commit 564cb86. The [entry](../ENTRY.md) was reread in full. The first three layers above the actual conformal state admit integral vacuum compression, even for arbitrary projected input labels. Their comparison with the universal highest-weight-two Verma module has an explicit vacuum-return correction. This identifies why unimodularity of the short Verma slab does not by itself prove the [full secondary-kernel source condition](full-nodal-character-lift.md).

The inputs are the [actual bottom trace](nodal-bottom-trace.md), [orthogonal projection and linking lattice](stress-projection-glue.md), and the supplied integral Virasoro and divided-translation actions. No unitarity, integral splitting in all grades, or independent review is assumed.

## The actual short lattice

Use the standing DVR \(S\) above three, with fraction field \(F\), \(3\nmid n\), \(c=24n\), and

\[
\kappa=c/2=12n,\qquad
A\subseteq L=L^\#\subseteq U=A^\#,\qquad
C=L\cap3U.
\tag{1}
\]

Assume \(V_2=F\omega\), as on the remaining conformal-line branch. Then \(V_1=0\), \(A_2=C_2=S\omega\), and \(B(\omega,\omega)=\kappa\). Write \(\mathcal W\) for the rational vacuum Virasoro summand, \(\pi\) for orthogonal projection onto it, and \(\mathcal K=(\pi(A+C))_{>0}\).

Set

\[
e=\omega,\qquad t=T\omega,\qquad
u=L_{-2}\omega,\qquad v=T^2\omega.
\tag{2}
\]

These are actual integral states. The respective vacuum spaces in physical grades two, three, and four have bases \(e\), \(t\), and \((u,v)\). Their Gram matrices divided by \(\kappa\) are

\[
1,\qquad 4,\qquad
G_{\mathrm{vac}}=
\begin{pmatrix}
8+2\kappa&12\\
12&40
\end{pmatrix},
\qquad
\det G_{\mathrm{vac}}=16(11+5\kappa)\in S^\times.
\tag{3}
\]

For example, \(L_2u=(8+2\kappa)\omega\), \(L_2v=L_1^2u=12\omega\), and \(L_1^2v=40\omega\). The extra \(\kappa\) in the first entry comes from \(L_{-2}L_2\omega=\kappa\omega\).

**Integral projection theorem.** One has

\[
\boxed{
\mathcal K[2]=S\omega,\qquad
\mathcal K[3]=ST\omega,\qquad
\mathcal K[4]=SL_{-2}\omega\oplus ST^2\omega.
}
\tag{4}
\]

Here \(\mathcal K[m]=\mathcal K\cap\mathcal W_m\). Below, \(\mathcal K^{\mathrm{sec}}\) denotes the secondary submodule from the full-character note.

For proof, pair \(a\in A_j\), \(j=2,3,4\), against the displayed rows. Move their positive Virasoro adjoints to \(a\). The result is a pairing of \(\omega\) with an element of \(A_2=S\omega\), so every row value lies in \(\kappa S\). For \(a\in C_j\subseteq3U_j\), the same bound follows because every row lies in \(A_j\) and \(3S=\kappa S\). Orthogonal projection retains these row values. Invertibility of all three matrices in (3) puts the projected state in the stated integral span. The reverse inclusion holds because each basis state belongs to \(A\).

The same argument in grade five uses rows \(L_{-5}\mathbf1\) and \(L_{-3}\omega\), both in the integral Virasoro orbit of \(\omega\), with matrix

\[
\kappa^{-1}G_5=
\begin{pmatrix}
20&8\\8&12+4\kappa
\end{pmatrix},
\qquad
\det(\kappa^{-1}G_5)=16(11+5\kappa).
\tag{5}
\]

For the first row, \(L_{-5}\mathbf1=L_{-2}T\omega-L_{-3}\omega\); its positive adjoint therefore also reduces to grade two. Thus the analogous projection equality holds in grade five. No assertion about all higher grades follows from these matrices.

The companion [vacuum lattice calculation](low-grade-vacuum-lattice.md) extends the actual equality through weight seven and isolates a single possible enlargement direction in weight eight. It treats the unit divided-cubic line separately, rather than applying the scaled-pairing bound indiscriminately.

## Compression of every actual label

For \(a\in\mathcal W\), define

\[
R_j(a)=\operatorname{Tr}_{\mathcal W_{2+j}}o(a),
\qquad j=0,1,2.
\tag{6}
\]

In particular \(R_0=\mathcal E\). These are actual vacuum-module traces, with physical dimensions \(1,1,2\).

For an arbitrary original label \(a\in V\), the compressed operator on \(\mathcal W_m\) satisfies

\[
\boxed{\pi\,o(a)|_{\mathcal W_m}=o(\pi a)|_{\mathcal W_m}.}
\tag{7}
\]

Indeed, pair against a second vector in \(\mathcal W_m\). Invariance expresses the resulting matrix coefficient as the pairing of \(a\) with a state formed from two vacuum-Virasoro inputs. That state is again in \(\mathcal W\), so the complementary component of \(a\) contributes zero. Nondegeneracy on \(\mathcal W_m\) proves (7).

For a label in \(A\), its zero mode sends each row of (2) into \(A\). For a label in \(C\), it sends those rows into \(C\): opposite skew symmetry expresses this action in terms of the actual \(A\)-module structure on \(C\) and its divided translations. Equation (4) then proves

\[
\boxed{R_j(\mathcal K)\subseteq S\qquad(j=0,1,2).}
\tag{8}
\]

This holds for inputs of every conformal weight. It does not require \(V_3\) or \(V_4\) to equal their vacuum subspaces, and it does not say that these compressed operators form a representation of every state product.

## The first descendant correction

Let \(a\in\mathcal W\) be homogeneous of weight \(b\). Extend all formulas linearly to finite sums, and give \(\mathcal E\) vacuum value one. Let

\[
p(a)=P_a(2),\qquad
\delta(a)=\mathcal E(a)-p(a).
\tag{9}
\]

The universal Verma module of highest weight two has \(L_1L_{-1}|2\rangle=4|2\rangle\). Commuting \(L_1\) through \(o(a)\), and using \([a_m,T]=m a_{m-1}\), gives both formulas

\[
\begin{aligned}
R_1(a)
&=\mathcal E(a)+\frac{b-1}{4}
\bigl(\mathcal E(L_1a)+b\mathcal E(a)\bigr),\\
T_1(a)(2)
&=p(a)+\frac{b-1}{4}
\bigl(p(L_1a)+bp(a)\bigr).
\end{aligned}
\tag{10}
\]

For the actual module, the possible weight-one intermediate vector is zero. The highest-weight module has the corresponding lowering action zero by definition. Consequently the exact discrepancy is

\[
\boxed{
\delta_1(a):=R_1(a)-T_1(a)(2)
=\delta(a)+\frac{b-1}{4}
\bigl(\delta(L_1a)+b\delta(a)\bigr).
}
\tag{11}
\]

Thus the first comparison already requires the original bottom-versus-Zhu discrepancy on transformed actual inputs. Unimodularity of the level-one Gram matrix does not remove it.

## The second descendant matrix

An equally explicit finite formula keeps the vacuum return at level two. For a linear functional \(\varphi\) on \(\mathcal W\), define, on homogeneous \(a\) of weight \(b\),

\[
\begin{aligned}
C_\varphi(a)&=2b\varphi(a)+
\sum_{j\ge1}(-1)^j\varphi(L_ja),\\
H_\varphi(a)&=b(b+1)\varphi(a).
\end{aligned}
\tag{12}
\]

The sum is finite. Let \(r(a)\) denote the vacuum coefficient of \(a_{b+1}\omega\), with \(r(\mathbf1)=0\). Put \(F_{\varphi,r}=C_\varphi+r\). The exact mode commutator gives

\[
\boxed{
\operatorname{coeff}_{\omega}(a_{b+1}L_{-2}\omega)
=F_{\mathcal E,r}(a),\qquad
\operatorname{coeff}_{\omega}(a_{b+1}T^2\omega)
=H_{\mathcal E}(a).
}
\tag{13}
\]

For the first identity, move \(L_{-2}\) to the left. Its action on the vacuum return supplies \(r(a)\), while

\[
[a_{b+1},L_{-2}]
=2b\,a_{b-1}+\sum_{j\ge1}(-1)^j(L_ja)_{b-j-1}.
\tag{14}
\]

For the second identity, move \(T^2\) to the left; the remaining derivative of a vacuum or weight-one state vanishes. In the Verma calculation the same formulas use \((\varphi,r)=(p,0)\).

For \(t=1,2\), let

\[
G_t=
\begin{pmatrix}8+t\kappa&12\\12&40\end{pmatrix}.
\tag{15}
\]

Define \(N_t(\varphi,r;a)\) by the following four entries, abbreviating \(F=F_{\varphi,r}\), \(H=H_\varphi\):

\[
\begin{aligned}
N_{11}&=(8+t\kappa)\varphi(a)
+F(L_2a)+3F(L_1a)+(2b-2)F(a),\\
N_{12}&=12\varphi(a)
+H(L_2a)+3H(L_1a)+(2b-2)H(a),\\
N_{21}&=12\varphi(a)
+6(b-1)\varphi(L_1a)+6b(b-1)\varphi(a)\\
&\quad+F(L_1^2a)+(2b-4)F(L_1a)
+(b-1)(b-2)F(a),\\
N_{22}&=40\varphi(a)
+20(b-1)\varphi(L_1a)+20b(b-1)\varphi(a)\\
&\quad+H(L_1^2a)+(2b-4)H(L_1a)
+(b-1)(b-2)H(a).
\end{aligned}
\tag{16}
\]

These are row pairings against \(L_2\) and \(L_1^2\). For example,

\[
[L_2,a_{b-1}]
=(L_2a)_{b-1}+3(L_1a)_b+(2b-2)a_{b+1},
\]

\[
[L_1,[L_1,a_{b-1}]]
=(L_1^2a)_{b-1}+(2b-4)(L_1a)_b
+(b-1)(b-2)a_{b+1}.
\tag{17}
\]

Equations (13) and (17), together with the Gram returns in (3), give every entry in (16). The exact two traces are therefore

\[
\boxed{
R_2(a)=\operatorname{Tr}\bigl(G_2^{-1}N_2(\mathcal E,r;a)\bigr),
\qquad
T_2(a)(2)=\operatorname{Tr}\bigl(G_1^{-1}N_1(p,0;a)\bigr).
}
\tag{18}
\]

Both \(G_1\) and \(G_2\) are unimodular over \(S\). Their difference is \(\kappa e_{11}\), but that fact alone gives no congruence between the two rational-label traces.

More precisely, write \(N_1(\varphi)=N_1(\varphi,0;a)\). Then

\[
N_2(\mathcal E,r;a)
=N_1(\mathcal E)+\kappa\mathcal E(a)e_{11}+\mathcal R(a),
\tag{19}
\]

where only the first column of \(\mathcal R\) can be nonzero:

\[
\begin{aligned}
\mathcal R_{11}
&=r(L_2a)+3r(L_1a)+(2b-2)r(a),\\
\mathcal R_{21}
&=r(L_1^2a)+(2b-4)r(L_1a)+(b-1)(b-2)r(a).
\end{aligned}
\tag{20}
\]

For \(a\in\mathcal K\), actual Virasoro stability and the bottom-return theorem give \(\mathcal R(a)\in3M_2(S)\). Thus, with \(\delta_2(a)=R_2(a)-T_2(a)(2)\),

\[
\boxed{
\begin{aligned}
\delta_2(a)
&=\operatorname{Tr}\bigl(G_2^{-1}N_1(\delta)\bigr)\\
&\quad+\operatorname{Tr}\bigl(G_2^{-1}
(\kappa\mathcal E(a)e_{11}+\mathcal R(a))\bigr)\\
&\quad-\kappa\operatorname{Tr}
\bigl(G_2^{-1}e_{11}G_1^{-1}N_1(p)\bigr).
\end{aligned}}
\tag{21}
\]

The middle line is in \(3S\) on actual inputs. The final line cannot be discarded modulo three without integrality of \(N_1(p)\). Nor is \(\delta\) known to be integral on \(\mathcal K\). This is the precise denominator issue left by comparing a short actual slab to a highest-weight-two Verma module.

## The secondary source as a balanced compression

Use \(\mathcal K^{\mathrm{sec}}\) for the full secondary kernel. If \(v\in\mathcal K^{\mathrm{sec}}\), choose actual \(w,k\in\mathcal K\) so that

\[
Pv=0,\qquad Pw=-Dv,\qquad Pk=-Gv-Dw.
\tag{22}
\]

The universal trace identity in the full-character theorem is

\[
T_2(v)+T_1(w)+P(k)=\mathcal E(v).
\tag{23}
\]

Evaluation at highest weight two and (9), (11), (21) give

\[
\boxed{
\mathcal E(v)
=R_2(v)+R_1(w)+R_0(k)
-\bigl(\delta_2(v)+\delta_1(w)+\delta(k)\bigr).
}
\tag{24}
\]

Every \(R_j\)-term and the left side are integral on the actual lattice. Hence the parenthesized combination is integral, even though its individual terms need not be. The desired source vanishing is exactly equality of the two terms on the right modulo \(3S\).

Equation (24) is an actual trace comparison with explicit correction terms, not a proof of that equality. In particular, short-slab unimodularity, integral physical compression, or the fact that the vacuum-return matrix in (20) is divisible by three does not separately establish the secondary-kernel theorem. The [divided higher-Zhu source relation](divided-higher-zhu-source.md) proves cancellation on a genuine additional family of actual kernel elements; extending such relations to all of (22) remains the necessary multiplication problem.
