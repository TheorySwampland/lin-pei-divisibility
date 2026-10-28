# Charged elliptic composition and the selected index

Research date: 2026-10-28. The full [entry](../ENTRY.md) was read for the thirteenth batch. This note studies composition of the actual charged elliptic operations, separately from extension of their integral Koszul source. It is an author derivation awaiting independent review. The universal Lin–Pei assertion is not proved here.

## Original source and scope

Retain the actual associated-lattice presentation with full rank-one lattice \(\langle12\rangle\), its positive strongly rational commutant \(C\), and the actual simple-current modules \(M_x=C_x\). Thus

\[
c_C=24n-1,\qquad h(M_x)\equiv-\frac{x^2}{24}\pmod1,
\qquad E=n-\frac1{24},
\]

and the original selected residue in this residual branch is

\[
D\equiv\dim M_1[E]-\dim M_5[E]\pmod3.
\tag{1}
\]

Take actual primary ground states in \(M_8[d]\), with \(d\ge4/3\) and \(d\equiv1/3\pmod1\), and their opposite cap in \(M_4[d]\). Put \(\Delta=d+2/3\in\mathbb Z\), to avoid using the symbol \(D\) for the dressed-field weight. The dressed states have charges \(-4\) and \(+4\), respectively. No choice of these states is assumed to generate an invertible operator. The original charged Gram matrices, their inverses, and the outer contragredient caps remain.

Arithmetic assertions use an actual arithmetic realization and the accepted graded conformal seed. Let \(R\) be its DVR over three, \(K\) its fraction field, and normalize \(v_3(3)=1\). No factor-compatible integral Fock order is assumed. The extension question for the actual partial map belongs to [the ground extraction problem](derived-heisenberg-projection.md); its vanishing is not assumed below.

## Original cap direction

Let \(z=(st,s)\), \(w=(ru,r)\), and write the ordinary dressed products as \(O_-(z)\) and \(O_+(w)\), in the actual radial order with the \(w\) insertions outside the \(z\) insertions. The current normalization is

\[
[h_m,h_{-m}]=12m.
\]

The source-preserving characteristic-zero comparisons are

\[
T_-(z)=\exp\!\left(-\sum_{m>0}\frac{z_1^{-m}+z_2^{-m}}{3m}h_m\right),
\quad
T_+(w)=\exp\!\left(+\sum_{m>0}\frac{w_1^{-m}+w_2^{-m}}{3m}h_m\right).
\tag{2}
\]

The fixed evaluator is \(I(1)=1\), \(I(3t(t-1)f'+(2t-1)f)=0\). With the original cocycle units \(\varepsilon_\pm\), the two primal evaluations are

\[
\begin{aligned}
\mathcal E_-(X)&=I_t\operatorname{CT}_s\left(s^{2\Delta-2}\varepsilon_-^{-1}t(t-1)^{2\Delta-4}X\right),\\
\mathcal E_+(X)&=I_u\operatorname{CT}_r\left(r^{2\Delta+2}\varepsilon_+^{-1}u^3(u-1)^{2\Delta-4}X\right).
\end{aligned}
\tag{3}
\]

The forward map has charge \(1\to-7\) and physical-grade shift \(+2\). The reverse map has charge \(-7\to1\) and shift \(-2\). In particular, the reverse kernel is not copied from the forward kernel with its scale suppressed. The factor \(u^3\) follows from the reverse lattice exponent \(-7/3\).

Over \(K\), put \(F_\pm=\mathcal E_\pm(O_\pm T_\pm)\). These are the full characteristic-zero creation-Koszul comparisons, whether or not they extend integrally to the full source.

## Exact mixed translation and its cancellation

The actual current commutator gives

\[
\boxed{T_+(w)O_-(z)=B(w,z)O_-(z)T_+(w),\qquad
B(w,z)=\prod_{i,j=1}^2(1-z_i/w_j)^{4/3}.}
\tag{4}
\]

The powers use the branch expanded in the stated radial region. The two positive-mode translations commute. Therefore, for an original charge-one Heisenberg ground vector \(b\),

\[
F_+F_-b=\mathcal E_+\mathcal E_-\bigl(B(w,z)O_+(w)O_-(z)b\bigr).
\tag{5}
\]

Equation (5) retains the full four-field product; it is not a product of separately evaluated scalar contacts. All scale selections are the original ones in (3). The formula is interpreted coefficientwise, with the lower truncation supplied by the actual source and target grades.

The mixed factor in (4) cancels a real piece of the ordinary VOA product. Let \(\alpha=h/3\), \(\beta=h/12\). The four-field Heisenberg ground matrix coefficient, before inserting \(B\), is

\[
H_4=\varepsilon_H(z_1z_2)^{-1/3}(w_1w_2)^{1/3}
(z_1-z_2)^{4/3}(w_1-w_2)^{4/3}
\prod_{i,j}(w_i-z_j)^{-4/3}.
\tag{6}
\]

Here \((\alpha,\alpha)=4/3\), \((\alpha,\beta)=1/3\), and \(\varepsilon_H\) is the original product of lattice cocycle units. Consequently

\[
\boxed{B H_4
=\varepsilon_H(z_1z_2)^{-1/3}(z_1-z_2)^{4/3}
(w_1w_2)^{-7/3}(w_1-w_2)^{4/3}.}
\tag{7}
\]

The right side is exactly the forward ground lattice factor times the reverse ground lattice factor. There is no remaining mixed Heisenberg scalar. In the variables of (3), these two factors are

\[
s^{2/3}t^{-1/3}(t-1)^{4/3},\qquad
r^{-10/3}u^{-7/3}(u-1)^{4/3}.
\tag{8}
\]

After multiplying by (3), both commutant scale selections are \(\operatorname{CT}(s^{2d}\cdot)\) or \(\operatorname{CT}(r^{2d}\cdot)\), and both ratio densities are the original
\((t-1)^{2d-2}dt\) or \((u-1)^{2d-2}du\), expressed through the fixed elliptic differential. Thus the complete original-ground composite is exactly the two original elliptic evaluations of the actual four-commutant-field block, capped with the original opposite charged and outer forms.

This is a positive composition identity: the coherent Koszul comparison restores the actual commutant convolution. It does not turn that convolution into the identity. At a paired opposite-field collision, its vacuum channel still has pole \((w_i-z_j)^{-2d}\), together with every neutral commutant OPE return. The cancelled lattice factor has not cancelled those returns.

### Why a separate scalar contact is insufficient

The cancelled factor itself illustrates why an arithmetic conclusion cannot be drawn before (7). Put \(\rho=s/r\). Its first two coefficients are

\[
B_1=-\frac43(t+1)(u^{-1}+1),
\]

\[
B_2=\frac89(t+1)^2(u^{-1}+1)^2
-\frac23(t^2+1)(u^{-2}+1).
\tag{9}
\]

For \(\mathcal A_2=R[t^{\pm1},(1-t)^{-1},u^{\pm1},(1-u)^{-1}]\), the exact moment ideals imply

\[
I_tI_u(B_1\mathcal A_2)=3R,
\qquad I_tI_u(B_2\mathcal A_2)=3^{-1}R.
\tag{10}
\]

For example, \(I_tI_u(B_2)=286/75\). The first term of \(B_2\) is integral after the two evaluations, while the second has the sharp denominator three. Both fixed kernels in (3) are units in \(\mathcal A_2\), so retaining them does not change this image ideal. However, (10) is only a scalar component calculation: the actual four-field lattice factor cancels it exactly through (7). It proves neither nonintegrality of the full composite nor failure of any capped relation.

## The charged cycle changes its geometric source

Consider the same two-\(M_8\) density on the full actual fusion orbit

\[
M_1\longrightarrow M_5\longrightarrow M_9\longrightarrow M_1.
\tag{11}
\]

Its total inserted charge is \(8+8=4\) in \(\mathbb Z/12\). For an initial label \(x\), the ratio monodromy at zero is
\(\exp(2\pi i\,b_C(8,x))=\zeta_3^x\), because \(b_C(8,x)=-2x/3\). At one, the two-field product contributes \(\zeta_3^2\), and the original kernel \((t-1)^{2d-2}\) contributes another \(\zeta_3^2\). Therefore the complete density has monodromies

\[
\boxed{(a_x,b_x,c_x)=(\zeta_3^x,\zeta_3,\zeta_3^{-x-1})}
\tag{12}
\]

at \(0,1,\infty\), respectively. Integer descendant exponents leave this table unchanged.

| Initial label | Ratio monodromy | Projective cubic cover | Primitive ratio cycle |
| --- | --- | --- | --- |
| \(1\) | \((\zeta_3,\zeta_3,\zeta_3)\) | Genus one | The original elliptic cycle |
| \(5\) | \((\zeta_3^2,\zeta_3,1)\) | Genus zero | The unramified infinity loop |
| \(9\) | \((1,\zeta_3,\zeta_3^2)\) | Genus zero | The unramified zero loop |

The genus follows directly from Riemann–Hurwitz: a degree-three cover with three fully ramified points has genus one, whereas one with two fully ramified points has genus zero. The cycle statement follows from the actual twisted-chain boundary

\[
\partial:R e_0\oplus R e_1\longrightarrow R,
\qquad (a_x-1)e_0+(b_x-1)e_1.
\tag{13}
\]

For \(x=5\), its primitive kernel generator is \(e_0+\zeta_3^2e_1\); for \(x=9\), it is \(e_0\). These are the indicated ordinary-residue loops. Thus the elliptic evaluator in the first edge is not transported around (11) as the same marked one-dimensional projective de Rham source. On the other two edges the corresponding projective eigencohomology vanishes, and the puncture residue supplies the remaining class.

There is a separate scale obstruction. The actual conformal residues are

\[
h(M_1)\equiv h(M_5)\equiv-\frac1{24},
\qquad h(M_9)\equiv\frac58\pmod1.
\tag{14}
\]

The required conformal-degree changes in (11) are therefore

\[
0,\quad-\frac13,\quad+\frac13\pmod{\mathbb Z}.
\tag{15}
\]

A matrix coefficient of the full Möbius density acquires common-scale monodromy \(\exp(2\pi i(g_{\mathrm{out}}-g_{\mathrm{in}}))\). The ordinary closed scale circle used in the original operation consequently exists only on the first edge at equal outer grades. On each of the other edges the source and target have disjoint \(L_0\)-spectra. Every degree-preserving operator between them is zero.

In particular, if the original degree-zero two-\(M_8\) operation is extended by zero to the graded direct sum \(M_1\oplus M_5\oplus M_9\), then

\[
\boxed{\mathscr S^2=0.}
\tag{16}
\]

This is an exact support statement, not the Nichols relation for a three-step screening generator. The reverse two-\(M_4\) operation has its only potentially nonzero degree-zero edge \(M_5\to M_1\). Their sum gives the original two-block opposite-cap problem; it does not create a three-cycle on \(M_1[E]\oplus M_5[E]\).

The same point prevents identifying the forward two-field operation with the square of a degree-preserving one-field \(M_8\) operator. A single \(M_8\) step is \(M_1\to M_9\to M_5\to M_1\); its first two degree-zero edges vanish. Any such one-field operator squares to zero on \(M_1\), while the two-field elliptic operation may be nonzero there. A second divided power obtained from the ordinary square by a nonzero scalar cannot fix this discrepancy. Operators on a completed, differently graded source are not excluded.

This distinction matches the precise scope of [Lentner's nonlocal screening construction](https://arxiv.org/html/1702.06431v2#S1.SS2): it integrates a lifted circle that is generally not closed and can involve all nonintegral powers, with output in a completed module. Its Nichols-algebra relations cannot be assigned to the present closed, degree-preserving elliptic operation merely from the shared simple-current braiding.

### The missing scale cycle leaves cyclotomic torsion

The scale obstruction has an integral source. Enlarge \(R\) by the fixed cyclotomic coefficients if necessary and put \(\pi=1-\zeta_3\). The cellular twisted-circle complex for a scale monodromy \(a\) is

\[
C(a)=\left[R\xrightarrow{a-1}R\right],
\tag{17}
\]

in homological degrees one and zero. For the last two edges in (11), \(a=\zeta_3^2\) and \(a=\zeta_3\). Since \(R\) is a domain, both complexes have zero degree-one homology; their degree-zero homology is \(R/\pi R\). They are acyclic after inverting three but are not zero integrally. Their two boundary factors satisfy the exact identity

\[
(1-\zeta_3)(1-\zeta_3^2)=3.
\tag{18}
\]

Replacing each nonclosed scale path by a primitive integral closed path is therefore unavailable. A repair by division on the two edges retains a total denominator three. Over \(R/3R\), one must keep \(\pi^2=-3\zeta_3=0\); setting the quantum phase equal to one before deriving the complex loses this nilpotent boundary. More precisely, each reduced complex has

\[
H_0\cong R/\pi R,\qquad
H_1\cong\pi R/\pi^2R\cong R/\pi R,
\tag{19}
\]

using \(3R=\pi^2R\). The original integral lifts determine their modulo-three Bocksteins explicitly. Represent a degree-one homology class by \(\pi r\). For \(a=\zeta_3\), its lifted differential is
\((\zeta_3-1)\pi r=-\pi^2r=3\zeta_3r\), while for \(a=\zeta_3^2\) it is \(\pi\zeta_3^2\pi r=-3r\). Hence

\[
\beta_{\zeta_3}([\pi r])=[\zeta_3r]=[r],\qquad
\beta_{\zeta_3^2}([\pi r])=[-r]
\quad\text{in }R/\pi R.
\tag{19a}
\]

These are unit isomorphisms between the respective degree-one and degree-zero torsion partners, with their original phase and opposite signs. Thus the missing cycle reappears with its torsion companion, and its integral lift already pairs the two. Neither its ordinary Euler characteristic nor the existence of a derived lift annihilates the original selected dimension difference. A higher-homotopy argument would have to transport the original graded kernel, cokernel, cap, and mark through these specific Bockstein-paired state carriers, rather than declaring a degree-zero order-three action.

## The actual opposite-cap homotopy has a different index

The [complete cap calculation](charged-opposite-cap.md) proves that the original two-field operation is symmetric in its charged inputs. Set

\[
U=M_8[d],\quad W=\operatorname{Sym}^2U,\quad s_W=\dim W,
\quad H_1=M_1[E],\quad H_5=M_5[E].
\]

Let \(P\) be the actual opposite symmetric square in \(M_4[d]^{\otimes2}\), identified with \(W^\vee\) over \(K\) by the original cap. This identification retains the inverse Gram matrix; it is not an integral unimodularity assumption. The complete maps are

\[
A:W\otimes H_1\longrightarrow H_5,\qquad
B:P\otimes H_5\longrightarrow H_1.
\tag{20}
\]

Use the original coevaluation to curry \(A\) to
\(\widetilde A:H_1\to P\otimes H_5\). There is an actual finite two-term complex and an explicit degree-minus-one map

\[
\mathsf C_A=[H_1\xrightarrow{\widetilde A}P\otimes H_5],
\qquad H=B.
\]

Their exact homotopy equation is

\[
\boxed{dH+Hd=\operatorname{diag}(R_1,\widetilde A B),\qquad
R_1=B\widetilde A.}
\tag{21}
\]

The partial trace of the second diagonal block over \(P\) is the complete reverse cap return \(R_5\). Thus supertrace of the genuine homotopy (21) is precisely

\[
\operatorname{Tr}_{H_1}R_1-\operatorname{Tr}_{H_5}R_5=0.
\tag{22}
\]

All original four-field returns, including their lower OPE terms, occur in (21). This is a literal derived relation, not merely an equality of ungraded fusion objects. However, the identity endomorphism of this complex has supertrace

\[
\boxed{\chi(\mathsf C_A)=\dim H_1-s_W\dim H_5,}
\tag{23}
\]

whereas the selected index is \(\dim H_1-\dim H_5\). The partial trace sends \(1_{P\otimes H_5}\) to \(s_W1_{H_5}\). It therefore preserves the cap-return trace while changing the unit that would be needed for an index cancellation. Replacing it by a normalized partial trace would divide by \(s_W\) and change the original cap. If \(t=\dim U\), then \(s_W=t(t+1)/2\), which is a three-unit only when \(t\equiv1\pmod3\). No such universal hypothesis is present.

Tensoring (21) with either specific scale-circle complex (17) gives a legitimate formal tensor construction wherever the coefficient lattices are defined, but its Euler characteristic is zero because each circle complex has one equal-rank term in each degree. It becomes acyclic over \(K\). It does not turn (23) into the original index. Conversely, a comparison of the original two-term kernel/cokernel complex with a complex made only of these torsion circles would force that original complex to be acyclic over \(K\); that is an additional equal-rank statement, not a consequence of the scalar product (18).

There is also an exact trace formulation that avoids adding an auxiliary multiplicity. For any proposed common scalar \(\lambda\), define \(N_x=\lambda1_{H_x}-R_x\). Equation (22) gives

\[
\boxed{\lambda(\dim H_1-\dim H_5)
=\operatorname{Tr}_{H_1}N_1-\operatorname{Tr}_{H_5}N_5.}
\tag{24}
\]

A three-unit integral \(\lambda\), integral physical caps, and modulo-three vanishing of this complete defect trace would supply the desired index statement. No such vanishing has been obtained. The first neutral cap return already retains

\[
a_2=\frac{2dt}{24n-1}\omega_C+p_2,
\qquad o(a_2)|_{H_x}=\frac{dt}{12}1_{H_x}+o(p_2)|_{H_x},
\tag{25}
\]

with both actual endpoint placements and the original primary \(p_2\). The symmetric cap does not remove it. The complete four-field convolution, rather than an isolated identity-channel coefficient, must be used in (24).

There is a concrete analytic reason to retain that complete convolution. The [individual Möbius-block calculation](charged-opposite-cap.md#the-full-möbius-channel-has-a-different-local-system) gives local exponents \(2d-2\equiv2/3\) and \(2p-2\equiv-1/12\) at the pair collision after inserting the elliptic kernel, for an outer primary weight \(p\equiv-1/24\). The complete charged OPE instead has the required exponent \(1/3\). Consequently its original cubic evaluator cannot be applied separately to finitely selected Möbius blocks. The original infinite intermediate-channel continuation, including all lower returns, is part of the actual coefficient map.

## The three-single-field return is a separate operation

There is a different actual fusion path

\[
M_1\xrightarrow{M_8}M_9\xrightarrow{M_8}M_5\xrightarrow{M_8}M_1.
\tag{26}
\]

The degree-zero single-field edge \(M_5\to M_1\) is allowed by the conformal residues. Thus (16) alone does not dispose of a complete three-field return. Its physical lattice charge is \(1\to-11\), with ground energy change

\[
\frac{(-11)^2-1^2}{24}=5.
\tag{27}
\]

We now test the closed, translation-invariant Möbius density for three actual primary ground fields of the same weight \(d\). It is

\[
K_3(z_1,z_2,z_3)=\prod_{i<j}(z_i-z_j)^{d-1}.
\tag{28}
\]

The standard primary Ward formula proves covariance under \(1,z,z^2\): every coordinate occurs in two pair factors, of total exponent \(2d-2\). The total degree is \(3d-3\). No weight-one screening assumption is made.

Each pairwise charged OPE has monodromy \(\zeta_3^2\), whereas each factor in (28) has monodromy \(\zeta_3\). Their product has trivial monodromy along all pairwise collision divisors. This is different from the nonresonant two-field elliptic source.

### Exact primal normalization

Put \(z_1=st,z_2=su,z_3=s\). For a ground input of charge one, the actual three-field lattice factor is

\[
H_3=\varepsilon_3\prod_i z_i^{-1/3}
\prod_{i<j}(z_i-z_j)^{4/3}.
\tag{29}
\]

Its common-scale power is \(s^3\), agreeing with the energy change five minus the three lattice field weights \(3(2/3)=2\). The full dressed source has integer field weight \(\Delta=d+2/3\); the required scale selection is therefore

\[
\operatorname{CT}_s\bigl(s^{3\Delta-5}\cdot\bigr),
\tag{30}
\]

not a degree-zero primal selection. After retaining (29), the ratio differential of the commutant three-field operation is

\[
\boxed{
\eta_3=\varepsilon_3^{-1}(tu)^{1/3}
\bigl((t-u)(t-1)(u-1)\bigr)^{d-7/3}
F_V(t,u,1)\,dt\,du.
}
\tag{31}
\]

Here \(F_V\) is the actual dressed three-field matrix coefficient, with the physical ground input and output caps. Since \(d=4/3+k\) for an integer \(k\ge0\), the exponent \(d-7/3=k-1\) is integral. Ordinary VOA rationality puts the remaining factor in the rational-function ring with poles only at

\[
t=0,\quad u=0,\quad t=1,\quad u=1,\quad t=u,\quad\text{and infinity}.
\]

Thus the rank-one local system of (31) is exactly the one with character \(\zeta_3\) around each of \(t=0,u=0\), and trivial character around the three collision divisors. No unspecified period normalization is used.

### A complete collision-residue relation

Let

\[
Y=(\mathbb C^*)^2,\quad p=(1,1),\quad
D_1=\{t=1\},\ D_2=\{u=1\},\ D_3=\{t=u\},
\quad X=Y\setminus(D_1\cup D_2\cup D_3),
\]

and let \(\mathscr L\) be the local system of \((tu)^{1/3}\). The following argument can equivalently be made over a characteristic-zero arithmetic field with its algebraic twisted de Rham complex.

The cohomology \(H^\bullet(Y,\mathscr L)\) vanishes: it is the tensor product of two nontrivial rank-one local systems on \(\mathbb C^*\). On \(D_1,D_2,D_3\cong\mathbb C^*\), the restricted characters are respectively \(\zeta_3,\zeta_3,\zeta_3^2\), so their unpunctured cohomology also vanishes. Removing \(p\) from each divisor leaves a one-dimensional first cohomology, detected by its ordinary residue at \(p\), because the local system is trivial near that point.

Apply the residue/Gysin sequence after removing \(p\) from \(Y\), so that the three remaining divisors are disjoint. It gives an injection

\[
H^2(X,\mathscr L)\hookrightarrow
\bigoplus_{i=1}^3H^1(D_i\setminus\{p\},\mathscr L|_{D_i}).
\tag{32}
\]

The image is the kernel of the local residue relation at \(p\). In compatible local branches this is a rank-two subspace of three one-dimensional residue spaces. In particular, a two-form class on \(X\) is zero if all three successive collision residues at \(p\) vanish. This retains the full rational numerator; it does not project onto a single intermediate primary channel.

For the actual form (31), each successive residue fuses all three fields at one point. Write \(z_1=z+\alpha,z_2=z+\beta,z_3=z\). The coefficient of a neutral state of conformal weight \(j\) in the full OPE is homogeneous of degree \(j-3d\) in \((\alpha,\beta)\). Multiplying by (28) changes this degree to \(j-3\). A double residue requires total degree \(-2\). Consequently every complete successive collision residue is the vertex operator of an actual state in

\[
C[1].
\tag{33}
\]

All lower OPE contributions have entered this fused state; none is deleted before the residue. In the actual full-rank associated-lattice commutant, \(C[1]=0\). Hence all three residues in (32) vanish, and

\[
\boxed{[\eta_3]=0\text{ in }H^2(X,\mathscr L).}
\tag{34}
\]

Every compact loaded closed period of this particular Möbius three-field density is therefore zero. This gives an actual three-field source relation, independently of whether its original integral Koszul extension exists. It uses the current-free commutant hypothesis; it is not asserted for a nonmaximal Heisenberg commutant with currents. The de Rham primitive and its integral conductor have not been constructed, so (34) is not promoted to a marked integral nullhomotopy.

The same proof applies to three homogeneous Möbius-primary charged states with possibly different weights \(d_1,d_2,d_3\equiv1/3\pmod1\), using

\[
K_3=\prod_{i<j}(z_i-z_j)^{d_i+d_j-d_k-1},
\qquad\{i,j,k\}=\{1,2,3\}.
\tag{34a}
\]

Its collision monodromies still cancel, its total degree is \(d_1+d_2+d_3-3\), and every complete double residue still lands in \(C[1]\). This is a relation for the stated joint closed density; it does not identify that density with an iterated product of separately normalized single-field operators.

### The original lattice return and the remaining cubic operator

The actual lattice state \(e^h\) has weight six. On the charge-\(-11\) Heisenberg ground line, its mode \((e^h)_{10}\) has physical-grade shift \(-5\) and returns the ground momentum \(-11h/12\) to \(h/12\), with its original cocycle unit:

\[
Y(e^h,z)e^{-11h/12}
=\varepsilon_h z^{-11}\bigl(e^{h/12}+\text{positive oscillator powers of }z\bigr).
\tag{35}
\]

This is the genuine ground translation needed after (30). It is not the identity on the full oscillator carrier; the original ground extraction and Gram factors are still required there. Applied to the closed commutant operation in (34), the ground return is zero. A zero ternary operation alone does not prove exactness of a three-complex or divisibility of its original graded homology.

There remains a distinct actual degree-preserving composite: the original two-field elliptic map \(\mathscr S_{u,v}:M_1[E]\to M_5[E]\), followed by the single charged zero mode \(w_{d-1}:M_5[E]\to M_1[E]\). Its three-field density is proportional to

\[
(z_1-z_2)^{2d-2}z_3^{d-1}\,dz_1\,dz_2\,dz_3,
\tag{36}
\]

rather than (28). It is scale homogeneous but not translation invariant, and its one-field factor has the original nonzero Möbius Ward defect. A nonlocal primary completion of that factor retains its complete lower-primary return and inverse Gram matrices. Neither (34) nor the degree support argument (16) kills this different cubic return. It is an additional possible comparison source, but no relation identifying its original selected trace with a three-unit scalar has been established.

## Retained normalization

The algebraic elliptic differential remains

\[
\omega=3\omega_{\min}=3u_0^{-1}\omega_{\mathrm{good}},
\qquad v_3(3u_0^{-1})=\frac34.
\]

There are two independently marked evaluator factors in (5). Neither is replaced by a unit complex period. The higher Virasoro defect of each operation and the inverse quantum phase

\[
\Phi_b(\tau,z+\tau)=\zeta_3^{-b}q^{-R_0}y^{-2R_0}\Phi_b(\tau,z)
\]

remain. The original charged cap is not made unimodular. The next question is therefore a relation for the complete commutant four-field convolution in (7), or an actual homotopy controlling it and the selected graded trace; the existence or integrality of the individual map does not answer that question.

The new actual source relation is the vanishing (34) of the compact loaded Möbius three-field return, with the physical grade-five lattice shift and return (35) retained. The full opposite-cap composition has also been reduced exactly to the original commutant convolution, and its natural finite homotopy is (21). What remains missing is a comparison preserving the original selected index and cap: either a three-unit scalar return with complete defect-trace vanishing in (24), or a marked integral homotopy connecting that same index to the paired scale Bockstein complexes without changing the auxiliary multiplicity. The asymmetric cubic return (36) remains a distinct possible source. No such comparison, universal divisibility proof, or eligible counterexample has been obtained.
