# Full quartic comparison and the local dyadic boundary

Research date: 2026-10-28. This note retains the original cyclic creator endpoints, the finite OPE confluence, and all normal Hasse contacts. It records an actual strongly rational affine example on which the entire local dyadic source exists but the prescribed evaluator has nonzero half-class. Thus local OPE, endpoint, current and Hasse coherence alone cannot supply the desired evaluator correction.

This is a boundary for a proposed proof mechanism, not a counterexample to the holomorphic Lin–Pei proposition. A complete comparison using an additional genuinely holomorphic global relation is still being constructed. The new derivations are not independently reviewed. [ENTRY.md](../ENTRY.md) was reread in full for this batch.

## A dyadic affine boundary for this precise source

Take
\[
U=L_{144}(E_6),\qquad \dim E_6=78,\qquad h^\vee=12.
\]
Its Sugawara central charge is
\[
c(U)=\frac{144\cdot78}{144+12}=72=24\cdot3.
\tag{1}
\]
Positive-integer affine VOAs are regular by [Dong–Li–Mason, Theorem 3.7](https://arxiv.org/html/q-alg/9508018v1#S3), and are \(C_2\)-cofinite; see [Ai–Lin, arXiv:2101.10567v1](https://arxiv.org/abs/2101.10567). With their usual normalized invariant form they are simple, self-contragredient and of CFT type. Thus \(U\) is strongly rational.

The maximal vacuum ideal begins with the singular vector \(e_\theta(-1)^{145}\mathbf1\), by the positive-level presentation in [Adamović, §1](https://onlinelibrary.wiley.com/doi/epdf/10.1155/S0161171203201058). Therefore grades through 144 have the ordinary affine PBW character. In particular,
\[
\begin{aligned}
D=\dim U_3
&=[q^3]\prod_{r\ge1}(1-q^r)^{-78}\\
&=\binom{80}{3}+78^2+78
=88322=2\cdot44161.
\end{aligned}
\tag{2}
\]
The three summands count modes of types \(1+1+1\), \(2+1\), and \(3\). No null relation can affect this computation.

The complete grade-three trace state is still exactly conformal. Its defining trace is \(E_6\)-invariant, and
\[
U_2\simeq E_6(-2)\oplus\operatorname{Sym}^2(E_6(-1)),
\qquad (U_2)^{E_6}=K\omega.
\]
The invariant line in the symmetric square is the quadratic Casimir line. Since \(B(\omega,\omega)=36\) and \(\operatorname{Tr}_{U_3}L_0=3D\),
\[
\boxed{\tau_3=\frac D{12}\omega.}
\tag{3}
\]
This is the full state characterized by the original grade-three coevaluation and its descendant corrections, not only a projection of that state.

Put \(m=44161\). The selected scalars are
\[
\boxed{
\mathcal T_2=\frac{3D^2}{12}=m^2\in2\mathbb Z+1,\qquad
\mathcal T_3=\frac{9D^3}{144}=\frac{m^3}{2},\qquad
3q(t)=\frac{9D^2}{24}=\frac{3m^2}{2}.
}
\tag{4}
\]
Thus this example lies exactly on the residual dyadic branch and has marked value \(1/2\) modulo the dyadic ring. It supplies the missing dyadic counterpart to the earlier [ternary affine boundary](cubic-ope-identity.md).

It is not holomorphic. The integrable module with highest weight \(\theta\) exists because \((\theta,\theta^\vee)=2\le144\), and its lowest conformal weight is
\[
h_\theta=\frac{12}{144+12}=\frac1{13}>0.
\tag{5}
\]
In particular \([\omega]\ne0\) in its ordinary Zhu algebra. The scalar genus-one vacuum-channel exhaustion and the literal holomorphic state relation \(\omega\in O(V)\) are absent.

## What this boundary rules out

The [sphere primitive](holomorphic-vacuum-nullhomotopy.md), [full cyclic ladder](dyadic-sphere-transgression.md), [finite rational-lift OPE collision](quartic-ope-confluence.md), [collective residue and Hasse source](wild-quartic-chiral-collision.md), and actual endpoint commutator are available for \(U\). The integral seed theorem applies to this number-field affine VOA as well. No unitary, Jacobi, translation, finite-generation or local OPE condition used in those constructions is missing.

Nevertheless, its fixed degree-zero cyclic evaluator has the half-class in (4). Therefore no construction valid for that complete package can extend the fixed evaluator through every ladder equation while taking integral values. This rules out the proposed local source as a sufficient package, including its dyadic normalization; it does not rule out an additional relation using holomorphicity.

The remaining comparison must visibly use full module-channel exhaustion or an actual holomorphic state relation. A finite relation only reproducing the action of \(L_0\) on vacuum grades does not distinguish this example. The [finite saturation analysis](marked-derived-saturation.md) explains that distinction.


## The exact lower-to-top endpoint comparison

Let \(P=S_n\), \(W=R\mathbf1\oplus P\), and let \(P_0,P_n\) be its two projectors. For a dual pair \(u_i,\varphi_i\), write
\[
A_i=|u_i\rangle\langle\mathbf1|,\qquad
E_i=|\mathbf1\rangle\langle\varphi_i|.
\]
These are literal integral creation and endpoint maps. They satisfy
\[
\sum_i A_iE_i=P_n,\qquad
\sum_i E_iA_i=D P_0,\qquad E_iE_j=0.
\tag{6}
\]

For the field operators \(Y_j=Y(u_{i_j},x_j)\), put \(C_{ij}=[E_i,Y_j]\). The full interleaved product has the exact reduction
\[
\boxed{
Y_1E_1Y_2E_2Y_3E_3Y_4E_4
=Y_1C_{12}C_{23}C_{34}E_4.
}
\tag{7}
\]
For example \(E_1Y_2E_2=(Y_2E_1+C_{12})E_2=C_{12}E_2\), and repeat twice. Thus no contact has been deleted: the full product is carried by the three displayed commutators.

Each contact is the actual VOA operation
\[
C_{ij}w
=\varphi_i(Y(u_j,x_j)w)\mathbf1
-\varphi_i(w)e^{x_jT}u_j.
\tag{8}
\]
On the rightmost vacuum its second term vanishes, and its first term is \(\varphi_i(u_j)\mathbf1\). Consequently summing over the four original coevaluations gives
\[
\operatorname{Tr}(\text{right side of (7)})=D,\qquad
\operatorname{Tr}(L_0\,\text{right side of (7)})=nD.
\tag{9}
\]
The second trace retains the physical grading. All positive translated descendants remain in the field source; they vanish in these particular grade-\(n\) endpoint evaluations, rather than being omitted from the OPE.

The child [endpoint chain calculation](quartic-endpoint-chain-map.md) gives the full ordered expansion and its finite cutoffs. The identity (7) is its surviving operator expression. Adjacent four-field confluence without (8) has a zero endpoint tail, since \(E_iE_j=0\), and cannot replace (7).

There is an actual first chain-map obstruction. Map the degree-zero \(c,v\) symbols to
\[
c\longmapsto P_n,\qquad v\longmapsto D P_0
\]
and map a fourfold degree-zero word by ordinary operator multiplication. On the one-\(h\) face,
\[
d(h\otimes c^{\otimes3})=(c-v)\otimes c^{\otimes3}
\]
has product image \(P_n\). The literal creator/annihilator bar lift, however, has
\[
b\left(\sum_i A_i\otimes E_i\right)=P_n-DP_0.
\tag{10}
\]
Its defect is exactly \(-D P_0\).

**Strict comparison obstruction.** For \(D>0\), no chain map to the ordinary operator bar complex can have this fixed degree-zero multiplication map.

Indeed, the ordinary trace of every bar boundary is zero, whereas the required boundary \(P_n\) has trace \(D\ne0\) in characteristic zero. No alternative choice of a degree-one lift changes that conclusion. This proves failure of this precise target complex and degree-zero map; it does not forbid a relative chiral target retaining additional vacuum-return terms.

The lower vacuum correction must therefore be part of any genuine comparison. It cannot be repaired solely by choosing a higher primitive or by changing the fourth normal jet.

## The neutral correction is an actual chain, with a contact

The missing neutral observation has a literal unit-current representative. For a grade-preserving \(X\), retain the translated creator and define
\[
J_n^{\mathrm{fld}}(X;x)
=\sum_i[\mathbf1;-1;\varphi_i;X e^{xT}u_i].
\tag{11}
\]
It is a one-cycle because the \((-1)\)-mode of the vacuum is the identity. Its finite-height truncation has the actual two-chain primitive
\[
B_n^{\mathrm{fld}}(X;x)
=\sum_i
\frac{\mathbf1\otimes X e^{xT}u_i\otimes\varphi_i\otimes\mathbf1}
{z_2(z_1-z_2)},
\qquad d_2B_n^{\mathrm{fld}}=J_n^{\mathrm{fld}}.
\tag{12}
\]
In the residue differential the collision term cancels the unit action at infinity, the residue at the other vacuum gives (11), and the remaining dual-endpoint residue vanishes by the retained grading. The finite truncation includes every descendant that its pole window permits.

The raw endpoint observation of (11) is
\[
\sum_i\varphi_i(Xe^{xT}u_i)=\operatorname{Tr}_{P}X.
\tag{13}
\]
For \(X=L_0\), its selected quarter is \(nD/4\). This is the explicit unit-current norm contact supplied by the period branch, now including its translated field source. It is not an arbitrary scalar counterterm.

But \(d_1J_n^{\mathrm{fld}}=0\). Adding (11) to a proposed degree-one comparison does not alter the zero-chain defect (10). Also, an evaluator closed on the full sphere complex must annihilate (11), since (12) is an actual boundary. Its nonzero raw observation (13) therefore requires its own residue/contact correction. Subtracting (13) as a number while omitting (12) would change the selected observation rather than construct a chain map.

## Normal-jet and incoming-norm contacts remain linked

The accepted quartic collision source supplies a normal-jet primitive of
\(b=x^3-x^2+x-1\) using Hasse orders one through four. For the physical coefficient \(nD\,b\), its normalized residues are
\[
-nD,\qquad -15nD/2,\qquad0,\qquad35nD/4.
\tag{14}
\]
On the residual even-\(D\) branch, only the fourth can be fractional. Its exact adjoint kernel is
\[
\partial_x^{[4]}\frac1{x^4-1}
=\frac{35x^{12}+155x^8+65x^4+1}{(x^4-1)^5}.
\tag{15}
\]
Thus every normal jet through the pole-five term is retained in the comparison.

The [derived collision evaluator](dyadic-collision-evaluator.md) also supplies a primitive in the complete Tate coefficient complex. Its new incoming norm contributes the opposite \(nD/4\) contact. These are two actual ways to transfer the observation to another boundary term. Equality of their scalar residues does not identify their complete chiral chains or make either observation zero. Equations (10)–(13) exhibit the lower vacuum and endpoint compatibility that such an identification must additionally satisfy.

The integral finite OPE collision maps remain available on every term of (7), (8), (12), and (15), with the rational lifts and regular Čech terms retained. They preserve the stated identities. They do not change the strict obstruction (10), nor do they authorize replacing the original mixed dual endpoints by a scalar adjacent-field amplitude.

## A complete labelled sphere comparison

There is an integral comparison which preserves the multiplicity labels during the fourth-power operation. It explains exactly where a corrected vacuum return can occur.

Let \(L=P=S_n\), and let \(E_{ij}=|u_i\rangle\langle\varphi_j|\) be its matrix units. Define the actual matrix-labelled chains
\[
\begin{aligned}
\widetilde c&=\sum_{i,j}(\varphi_i\otimes u_j)\otimes E_{ij},\\
\widetilde h&=\sum_{i,j}[u_j;-1;\varphi_i;\mathbf1]\otimes E_{ij},\\
\widetilde v&=c_0\otimes I_L.
\end{aligned}
\tag{16}
\]
They are basis independent: the pairing of the physical rank-one map \(E_{ji}\) with the label \(E_{ij}\) is the canonical trace Casimir of the actual free module \(P\). The sphere differential gives
\[
d\widetilde h=\widetilde c-\widetilde v.
\tag{17}
\]
Taking the label trace recovers \(h,c,Dc_0\), including the original coevaluation.

Apply the genuine \(C_4\) ladder to (17). There are two explicit label closures:
\[
\operatorname{tr}_L^{\otimes4},
\qquad
\operatorname{tr}^{\mathrm{cyc}}_L(A_1\otimes A_2\otimes A_3\otimes A_4)
=\operatorname{Tr}_L(A_1A_2A_3A_4).
\tag{18}
\]
The differential acts on the sphere factors, so both closures are chain maps. Cyclicity makes the second closure equivariant for the Koszul \(C_4\) action. The labels are external multiplicity data; no noncommutative matrix algebra is being assigned a VOA product.

Independent closure gives the original fourth-power ladder and its vacuum endpoint \(D^4c_0^{\otimes4}\). Cyclic closure instead gives
\[
\begin{aligned}
\widetilde c^{\otimes4}\longmapsto
\sum_{i_1,\ldots,i_4}
&(\varphi_{i_1}\otimes u_{i_2})
\otimes(\varphi_{i_2}\otimes u_{i_3})\\
&\otimes(\varphi_{i_3}\otimes u_{i_4})
\otimes(\varphi_{i_4}\otimes u_{i_1}),\\
\widetilde v^{\otimes4}&\longmapsto D\,c_0^{\otimes4}.
\end{aligned}
\tag{19}
\]
The critical endpoint is an integral cyclic reshuffling of the original four primal legs. Ordinary evaluation on its four sphere factors is exactly the original cyclic trace \(D\). The same evaluation on its vacuum endpoint is also \(D\).

This is a full labelled chain comparison on the actual sphere source. The finite OPE collision and Hasse maps act on the physical factors while the four label slots remain spectators; taking the fixed cyclic label trace commutes with those maps wherever they have been constructed. Labels must not be multiplied prematurely into a new VOA coefficient algebra, nor may the regularized open source be replaced by an adjacent scalar correlator.

The comparison retains rather than removes the marked return. Multiplication by \(n/4\) gives \(nD/4\) at both endpoints in (19). On the original unlabelled residual source, the vacuum endpoint instead has value \(nD^4/4\in R\). Their difference is the exact cyclic contact
\[
\frac{n(D-D^4)}4=\frac{nD}{4}\pmod R
\quad(n\ \text{odd},\ D\ \text{even}).
\tag{20}
\]
Thus the labelled comparison repairs the ordinary lower chain balance by retaining the multiplicity space, but does not prove that its selected vacuum observation is integral. In the affine example (1), that observation is genuinely \(1/2\) modulo the dyadic ring.

## Normal-jet compatibility of the neutral branch

The neutral two-chain (12) can be carried through every retained normal jet without dropping a term. For a literal rational lift \(F(x)\), a finite output cutoff, and every \(0\le r\le4\),
\[
d_2\,\partial_x^{[r]}\!\left(FB_n^{\mathrm{fld}}\right)
=\partial_x^{[r]}\!\left(FJ_n^{\mathrm{fld}}\right).
\tag{21}
\]
This follows from the coefficientwise identity (12), including all derivatives of \(F\) and all translated descendants. Collective residue is \(R\)-linear and commutes with this differential. The explicit finite pole and state bounds in the child note ensure that these are genuine finite maps.

In particular, the fourth derivative reaches the pole-five kernel (15). Its selected raw return remains the corresponding multiple of \(nD/4\). The primitive exists; the fixed marked observation still needs its contact. Equation (21) therefore does not repair the first defect (10) or turn the multiplicity-labelled vacuum value in (19) into an integer.

## Scope of the completed obstruction

The operator endpoint comparison has now been carried out with all contacts: its surviving expression is (7), its actual neutral cycle and primitive are (11)–(12), and its first failed chain-map square is (10). A strict map with the naive degree-zero product target is impossible, independently of the divisibility question.

The broader relative chiral target could still contain additional terms. For the known local package, however, the affine example (1)–(5) proves that those terms cannot universally produce the requested integral fixed evaluator: the full dyadic half-class is present in an actual strongly rational VOA satisfying every local identity used here. A successful holomorphic construction must insert a literal holomorphic state relation or full channel-exhaustion constraint before declaring that the extra relative correction exists.

This does not decide the original proposition. It rules out the specified naive full comparison and fixes the exact lower chain-map defect that a genuinely holomorphic replacement must repair.
