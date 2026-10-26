# Root interface on the pairing layer

Author derivation, 2026-10-27, from clean commit \(\mathtt{5d22ba2}\). The [entry](../ENTRY.md) was reread in full. This note joins the actual [Möbius layer contraction](layer-mobius-euler.md) to the actual [divided root action](layer-divided-curvature.md). It retains the old radical action and the original critical grading throughout.

There is an exact finite trace identity for the critical rank, the second root's Casimir block, and a return through grade \(n+6\). Compressing this identity to the first root's Steinberg block introduces two explicit returns through its regular complement. A concrete ordinary-mode unit return on the depth-\(e\) conformal line proves that this complement cannot be removed from the full Virasoro action. The two root projectors are distinct. These finite interfaces do not yet give a common graded deflation or cancel the critical trace.

## Root projection

Let \(G_s\) be the pairing layer
\[
G_s=F^s/(F^{s+1}+\pi F^{s-1}),\qquad
F^s=M\cap\pi^sM^\#,
\]
over the residue field \(k\) of characteristic three. All modes and divided coordinate operators below preserve this filtration. Under the hypothetical failure \(3\nmid n\dim V_n\), put \(e=v_\pi(3)\); then
\[
D=\dim V_n=\sum_{s\ge e}\dim_k(G_s)_n.
\tag{1}
\]
Each finite collection of grades has only finitely many contributing layers.

On one layer write
\[
T=L_{-1},\quad E=L_1,\quad F=L_{-2},\quad U=L_2,\quad H=L_0,
\]
\[
C_1=ET+TE+H^2,\qquad C_2=H^2+H-FU,\qquad P_i=C_i^2.
\tag{2}
\]
The two cited constructions prove
\[
C_i^2(C_i+1)=0,\qquad P_i^2=P_i=P_i^\dagger.
\tag{3}
\]
Thus each \(P_i\) gives an orthogonal decomposition into regular and Steinberg parts with nondegenerate forms. The subscript records whether the root uses \(L_{\pm1}\) or \(L_{\pm2}\). Commutation of each projector with its own divided root operations does not assert compatibility between the two constructions.

For the first root put
\[
A_{s,q}=(P_1G_s)_{3q-1},\qquad
B_{s,a}=((1-P_1)G_s)_{3a+1},
\qquad A_{s,0}=0.
\]
The exact integer reconstruction is
\[
\boxed{
\begin{aligned}
n=3a+1:\quad
D&=\sum_s\bigl(\dim B_{s,a}+\dim A_{s,a}\bigr),\\
n=3a+2:\quad
D&=\sum_s\bigl(\dim B_{s,a}+\dim A_{s,a+1}\bigr).
\end{aligned}}
\tag{4}
\]
Both terms are actual full divided Möbius modules after the proved regrading: \(A_{s,q}\) has new weight \(q\), and \(B_{s,a}\) has new weight \(a+\tfrac12\). The regular module retains its square-zero \(C_1\). Formula (4) uses the actual translation isomorphisms; neither summand is discarded. The adjacent finite translation complexes in the cited note have Euler characteristic \(D\), with surviving boundary exactly these terms.

For the second root, let \(\mathcal R_{s,r}\) and \(\mathcal S_{s,r}\) be the old residue-\(r\) parts of \((1-P_2)G_s\) and \(P_2G_s\). Their new integer grading \(J\) is
\[
\begin{array}{c|cc}
 &\mathcal R_{s,r}&\mathcal S_{s,r}\\ \hline
h\equiv1\pmod3 &(h-1)/3&(h+2)/3\\
h\equiv2\pmod3 &(h+1)/3&(h-2)/3 .
\end{array}
\]
Its separate exact reconstruction is
\[
\boxed{
\begin{aligned}
n=3a+1:\quad
D&=\sum_s\left(\dim(\mathcal R_{s,1})_a+
                    \dim(\mathcal S_{s,1})_{a+1}\right),\\
n=3a+2:\quad
D&=\sum_s\left(\dim(\mathcal R_{s,2})_{a+1}+
                    \dim(\mathcal S_{s,2})_a\right).
\end{aligned}}
\tag{5}
\]
These whole sectors carry the secondary restricted action with Cartan \(-J-n\). The finite Loewy filtration in the cited note supplies a sufficient refinement whose highest multiplicities carry the full divided action. At the critical residue only the length-two and length-three simple strings contribute. Formula (5) retains both. Its orthogonal summands are defined by \(P_2\), whereas those in (4) are defined by \(P_1\); the decompositions have not been identified.

## Critical trace of the secondary commutator

Put
\[
B_+=\frac{L_2^3}{3},\qquad B_-=\frac{L_{-2}^3}{3}.
\tag{6}
\]
These denote integral operators supplied before reduction, preserve every layer, are adjoint to one another, and have old degrees \(-6,6\). The divided-curvature calculation gives the whole-layer identity
\[
[B_+,B_-]
=F^2(H+1)U^2+2FH(H+2)U-\binom{-H}{3}+nI.
\tag{7}
\]
The binomial is the integral diagonal operator evaluated at the actual integer grade. It is not a polynomial obtained by dividing by three in \(k\).

Let \(h=3a+r\), \(r=1,2\), and let \(\delta_{r,2}\) be one for \(r=2\) and zero for \(r=1\). On \(G_{s,h}=(G_s)_h\), equation (7) simplifies to
\[
\boxed{
[B_+,B_-]|_{G_{s,h}}
=\bigl(n+a+\delta_{r,2}\bigr)I+rP_2.
}
\tag{8}
\]
For a direct derivation set \(A=FU\). Since
\[
F^2U^2=A(A-H-1),\qquad C_2=h(h+1)-A,
\]
the two return terms in (7) equal \(hA^2+h(h+1)A\). When \(r=1\) this is \(P_2-I\); when \(r=2\) it is \(2P_2\). Finally
\[
\binom{-h}{3}\equiv-a-1\pmod3.
\]
This proves (8) while retaining the ordinary-mode returns.

Define finite traces and ranks
\[
t_s(h)=\operatorname{Tr}_{G_{s,h}}(B_-B_+),\qquad
d_s(h)=\dim_kG_{s,h},\qquad
\sigma_s^{(2)}(h)=\dim_k(P_2G_s)_h.
\tag{9}
\]
Rectangular trace cyclicity between the finite spaces of weights \(h\) and \(h+6\) gives
\[
\boxed{
t_s(h+6)-t_s(h)
=\bigl(n+\lfloor h/3\rfloor+\delta_{r,2}\bigr)d_s(h)
+r\,\sigma_s^{(2)}(h)
\quad\text{in }k.
}
\tag{10}
\]
At \(h=n\), summation over the actual layers gives
\[
\boxed{
t(n+6)-t(n)
=\bigl(n+\lfloor n/3\rfloor+\delta_{n\bmod3,2}\bigr)D
+n\,\sigma^{(2)}(n)
\quad\text{in }k.
}
\tag{11}
\]
Here \(t=\sum_s t_s\) and \(\sigma^{(2)}=\sum_s\sigma_s^{(2)}\). The sums require only the finite set of grades \(n-6,n,n+6\). Layers with zero grade \(n\) contribute zero to both sides: the product at grade \(n+6\) factors through that zero space. No uniform conductor or residual bottom bound is required.

The left side of (11) retains an outgoing return. It is not the trace of a commutator of two endomorphisms of \(G_{s,n}\), since \(B_+\) and \(B_-\) change the grade. Ordinary trace cyclicity therefore does not make it zero.

## Compression and complementary return

Use the first root's projection \(P=P_1\), let \(Q=1-P\), and set \(S_h=(PG_s)_h\). Projections carrying an index act in that grade. Define
\[
\begin{aligned}
u_s(h)&=\operatorname{Tr}_{S_h}
  (P_hB_-P_{h-6}B_+P_h),\\
v_s^+(h)&=\operatorname{Tr}_{S_h}
  (P_hB_+Q_{h+6}B_-P_h),\\
v_s^-(h)&=\operatorname{Tr}_{S_h}
  (P_hB_-Q_{h-6}B_+P_h),\\
\rho_s(h)&=\operatorname{Tr}_{G_{s,h}}(P_1P_2).
\end{aligned}
\tag{12}
\]
Negative-grade spaces and projections are zero. Each expression is an actual finite composition on the layer. The quantity \(\rho_s(h)\) is a trace of two projections; it has not been identified with the rank of an intersection.

Insert \(P+Q\) between the two factors of the commutator, then use rectangular cyclicity on the two terms with middle projection \(P\). Equation (8) gives
\[
\boxed{
u_s(h+6)-u_s(h)+v_s^+(h)-v_s^-(h)
=\bigl(n+\lfloor h/3\rfloor+\delta_{r,2}\bigr)
  \dim_k S_h+r\,\rho_s(h).
}
\tag{13}
\]
This is the exact secondary commutator seen by the first root's contracted Steinberg part. The terms \(v_s^\pm\) pass through its regular complement. They must remain unless an additional identity proves their cancellation. The two diagonal compressed products alone have not been shown to satisfy the second root's restricted or divided relations.

There is no trace-norm positivity argument in (13). For example \(v_s^+(h)\) is the trace of the adjoint product of the actual map \(Q_{h+6}B_-P_h\), but the field has characteristic three and the invariant form is not a positive inner product.

## Actual block exchange

The mixing is visible before dividing a cube. The accepted [conformal-line projection](primary-radical-filtration.md#the-exact-depth-of-the-conformal-line) under the hypothetical failure gives
\[
\bar\omega\ne0\quad\text{in }(G_e)_2,\qquad
B(\omega,\omega)=12n
\]
with exact valuation \(e\). Put
\[
v=L_{-2}^2\mathbf1=F\omega.
\]
The characteristic-zero Virasoro relations give
\[
L_1\omega=0,\qquad L_1v=3T\omega,\qquad
Uv=(c+8)\omega,\qquad
B(v,v)=(c+8)B(\omega,\omega),
\quad c=24n.
\tag{14}
\]
Since \(F\) preserves \(F^e\) and \(c+8\) is a unit at three, \(\bar v\ne0\) in \((G_e)_4\), with nonzero layer norm. Equation (2) in these two grades gives
\[
\boxed{
P_1\bar\omega=\bar\omega,\qquad
P_1\bar v=0,\qquad
F\bar\omega=\bar v,\qquad U\bar v=2\bar\omega.
}
\tag{15}
\]
In particular,
\[
P_{1,2}U(1-P_{1,4})FP_{1,2}\bar\omega=2\bar\omega.
\tag{16}
\]
An actual ordinary mode goes from the first root's Steinberg block into its regular block and returns by a unit. This universal conformal identity uses the actual higher layer and no example family. It rules out treating that Steinberg block alone as a module for the second ordinary root.

The two projectors also differ on this same vector. Since \((G_e)_0=0\), one has \(U\bar\omega=0\). Thus
\[
C_2\bar\omega=(2^2+2)\bar\omega=0,\qquad
P_2\bar\omega=0\ne P_1\bar\omega.
\tag{17}
\]
Also \(C_2\bar v=(1^2+1)\bar v-F(2\bar\omega)=0\). The displayed length-two string belongs to the second root's regular block while crossing the first root's two blocks.

Direct commutation gives the further actual identities
\[
\begin{aligned}
[C_1,U]&=L_3T-U(H+1),\\
[C_1,F]&=-L_{-3}E+F(H-1)
\end{aligned}
\quad\text{in characteristic three}.
\tag{18}
\]
For example, before reduction the first commutator with the integral Casimir \(ET+TE-2H^2\) is
\[
-6E^2-L_3T-TL_3+4HU+4UH,
\]
which reduces to the first identity in (18). The second follows in the same way. These formulas identify actual mixed-mode terms; the regular complement has not become negligible.

The ordinary return (16) does not evaluate the divided returns \(v_s^\pm\) in (13). Those remain exact, explicitly identified terms requiring control. What (15)–(17) prove is that compatibility cannot be inferred merely by naming both decompositions regular and Steinberg.

## Scope of the construction

Both root constructions now act on carriers that retain every contribution to \(D\). The first has full divided Möbius deflation of both blocks. The second has a whole-layer restricted secondary action and a full divided refinement on its Loewy highest multiplicity spaces. The orthogonal rank formulas and the Loewy multiplicities do not themselves produce a common grading compatible with all original Virasoro modes.

Lonergan's unital Frobenius splitting, used in the [divided-curvature note](layer-divided-curvature.md#secondary-action-on-the-whole-layer), does not preserve the toral distribution subalgebra. Its first Cartan is the corrected operator \(-[B_+,B_-]\), rather than an automatic division of \(L_0\); its higher Cartan images cannot automatically be replaced by diagonal binomials in the displayed \(J\). The separately proved full divided action on highest multiplicity spaces retains its own stated grading. A common deflation still requires compatibility of those gradings and the mixed returns (13).

The separate affine/Virasoro character correspondence of Adamović–Möller does not supply that compatibility. Their [Remark 3.4](https://arxiv.org/html/2511.20121#S3.SS1) relates the character construction to a change \(k'+2=(k+2)/3\) followed by Drinfeld–Sokolov reduction, and explicitly distinguishes the first arrow from a functor. Its parameterization is \(c=13-18/t-2t\), \(t=k+2\). For \(c=24n\), the equation \(2t^2+(24n-13)t+18=0\) has a simple root \(t\equiv2\pmod3\), hence a \(3\)-adic unit branch. On that branch the change \(t\mapsto t/3\) introduces an actual denominator three. The cited block equivalences are over characteristic zero and provide no compatibility with these integral pairing layers. No such transport is used here.

Equations (11), (13), and (15)–(17) are the finite compatibility information at this handoff. A universal argument must control the actual regular returns and the joint root or state-mode action. The critical rank cannot be read from one contracted grade, and the Lin–Pei proposition remains unresolved.

The new formulas (8), (10), (13), and (15)–(18) have the direct derivations above. No unchanged result was independently reaudited and no divisibility-family scan was performed.
