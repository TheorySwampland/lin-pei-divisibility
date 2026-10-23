# Characteristic-four square deformation

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The original characteristic-four quotient admits a genuine square reindexing with conformal vector \(u_2\), central parameter \(12n\), and half-central parameter \(6n\). This is an action-specific descent: square substitution is not a Frobenius morphism modulo four, but its carry terms are annihilated by the actual coordinate action. The already established [quartic conformal quotient](quartic-frobenius-conformal.md) appears after passing through one further characteristic-two quotient.

The formerly uncertain second coordinate layer is nonzero for odd \(n\). It contains an actual order-two stress state with a half-valued linking norm, and its operators take the quarter-order vacuum through

\[
\mathbf1\longmapsto u_2\longmapsto2n\mathbf1.
\]

An explicit divided-square relation connects this layer to the order-four state \(v_4\). The same middle module is exactly the obstruction to doubling an allowed half-correction into a quarter-correction. A specified obstruction survives the larger correction module that includes the midpoint lattice. These statements do not prove the selected quarter-phase vanishes; they identify concrete additional data required beyond solving its doubled equation.

Continuation: [selected dyadic lifting](dyadic-selected-lifting.md) identifies the full selected quarter-phase with the normalized trace of an actual integral divided commutator defect, extends the lifting criterion to completed midpoint corrections, and computes the selected secondary row. It also detects a nonzero obstruction to a stronger divided-eigenlift condition. Ordinary global-current invariance and the required nonvacuum cancellation remain unresolved.

## The original quotient

Work over the coefficient DVR \(R\) above two, in the conformal-line branch with odd \(n\). Retain the actual coordinate-stable lattices and scalar

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad \nu=n/12,
\qquad c=24n.
\tag{1}
\]

The accepted model has \(A_2=R\omega\), an integral invariant form \(B\), and the integral coordinate distributions. Set

\[
I_4=A\cap4U,
\qquad I_2=A\cap2U,
\qquad \mathcal N_4=A/I_4,
\qquad \mathcal N_2=A/I_2.
\tag{2}
\]

These are actual vertex ideals and quotients. The original-row quotient is \(\mathcal N_4\), since \(\nu^{-1}U=4U\). Its grades are finite modules over \(R/4R\); they need not be free. The pairing \(B\bmod4R\) on each grade is perfect in the sense of \(R/4R\)-duality. This follows from the defining annihilator \(I_4\) and finite torsion duality over the DVR. The corresponding linking pairing is \(\nu B\bmod R\).

The [quartic model calculation](quartic-vacuum-model.md) gives

\[
L_mA\subseteq I_4,
\qquad
Q_{m,2}A\subseteq I_2,
\qquad
Q_{m,2}=\frac{L_m^2+(m+1)L_{2m}}2.
\tag{3}
\]

The last expression denotes an integral coordinate distribution before reduction. Consequently

\[
L_m=0,\qquad 2Q_{m,2}=0
\quad\text{on }\mathcal N_4.
\tag{4}
\]

In particular, \(\mathcal N_4\) has no odd original grades. Its fields contain only even powers of the original coordinate. Neither assertion sets its second coordinate coefficients to zero.

## Square descent with the carry retained

The following elementary observation applies also to series whose coefficients are operators on a nonfree \(R/4R\)-module. Suppose a series \(F(\boldsymbol a)\) has every partial derivative zero. Odd exponents in any parameter have zero coefficient, because their derivative coefficients are units. There is therefore a unique series \(\widetilde F\) such that

\[
F(\boldsymbol a)=\widetilde F(\boldsymbol a^2),
\qquad
2\frac{\partial\widetilde F}{\partial b_i}=0
\quad\text{for every }i.
\tag{5}
\]

The second assertion follows by comparing each even coefficient in the original derivative. Taylor expansion modulo four then gives the useful exact identity

\[
\boxed{
\widetilde F(\boldsymbol b+2\boldsymbol h)
=\widetilde F(\boldsymbol b).
}
\tag{6}
\]

All terms of degree at least two in the increment vanish, and each linear term is killed by the second condition in (5). At fixed parameter order these are finite statements.

Apply this to either split coordinate action on \(\mathcal N_4\). Its translated infinitesimal derivatives are zero by (4), so it has the form (5). If \(P(\boldsymbol a,\boldsymbol d)\) is a universal integral coordinate multiplication law, then

\[
P(\boldsymbol a,\boldsymbol d)^2
-P(\boldsymbol a^2,\boldsymbol d^2)
\in2R[[\boldsymbol a,\boldsymbol d]].
\tag{7}
\]

Equation (6) kills exactly this difference. Injectivity of substitution in the universal variables then proves that the descended series obeys the original coordinate group law in its new parameters. Thus this is a genuine descended action over \(R/4R\), although the square map itself is not a group-scheme Frobenius there.

The mixed scalar descends as well. Use the already proved [integral scalar root](quartic-scalar-root.md), writing \(F=C_{6n}\). Tensor multiplicativity gives \(C_{24n}=F^4\) and \(C_{12n}=F^2\). Since the universal coefficients are integral,

\[
F(\boldsymbol a)^2-F(\boldsymbol a^2)\in2\mathbb Z[[\boldsymbol a]],
\]

and squaring this congruence yields

\[
\boxed{
C_{24n}(\boldsymbol a)
\equiv C_{12n}(\boldsymbol a^2)\pmod4.
}
\tag{8}
\]

The same argument applies to the multipoint scalar, with insertion coordinates squared as well. No new scalar calibration is needed.

## The conformal vertex algebra over \(R/4R\)

Define

\[
\mathcal V_r=(\mathcal N_4)_{2r},
\qquad
Y'(a,t)=\sum_{j\in\mathbb Z}a_{2j+1}t^{-j-1},
\qquad t=z^2.
\tag{9}
\]

Its Hasse translations and positive Möbius operators are \(T'^{(j)}=T^{(2j)}\) and \(E'^{(j)}=L_1^{(2j)}\). To justify descent of the vertex identities over characteristic four, rather than invoke a nonexistent Frobenius morphism, first note that

\[
\partial_zY_{\mathcal N_4}(a,z)=0
\quad\Longrightarrow\quad
2\partial_tY'(a,t)=0.
\tag{10}
\]

Thus the difference between \((z+s)^2\) and \(z^2+s^2\) is invisible to the new fields by the same Taylor argument as (6). The original Hasse translation action descends by (5)–(7), and its covariance identity descends using (10). Vacuum and creation descend directly. Locality also descends: multiplying an old commutator by \((z^2-w^2)^N=(z-w)^N(z+w)^N\) kills it once \(N\) is an old locality bound. These give the vertex algebra identities for (9), including the Hasse translation structure.

The centered coordinate in general field covariance has the same type of square carry. Its contribution is killed by (10) and by the identities \(2\partial\widetilde U=0\) for the descended local coordinate action. Hence the full descended coordinate action is compatible with \(Y'\). Its mixed scalar is (8).

Let \(D_m\) be the new infinitesimal generators. The first descended coefficient is the old second one. With the original sign convention it is \(-D_m\), and (4) makes the sign immaterial:

\[
D_m=Q_{m,2},\qquad 2D_m=0.
\tag{11}
\]

The mixed central relation at central parameter \(12n\) is

\[
\boxed{
[D_r,D_s]=(r-s)D_{r+s}
+\delta_{r+s,0}\,6n\binom{r+1}{3}\operatorname{id}
\quad\text{on }\mathcal N_4.
}
\tag{12}
\]

The half-central parameter \(6n\) is nonzero modulo four when \(n\) is odd. Scaling and the Möbius directions give

\[
D_0|_{\mathcal V_r}=r,
\qquad D_{-1}=T^{(2)},
\qquad D_1=L_1^{(2)}.
\tag{13}
\]

The actual state

\[
u_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1\in I_2
\tag{14}
\]

is the first descended negative-coordinate vacuum coefficient. The established integral field identity says that \((u_2)_{2m+3}-Q_{m,2}\) is a sum of nonempty ordinary Virasoro words. These words vanish exactly on \(\mathcal N_4\), not merely after residue reduction. Therefore

\[
\boxed{
(u_2)_{2m+3}=D_m
\quad(m\in\mathbb Z),
\qquad
Y'([u_2],t)=\sum_mD_mt^{-m-2}.
}
\tag{15}
\]

This proves all-mode conformality of \([u_2]\) for \(\mathcal V\). It is a conformal vector of order two in a vertex algebra over \(R/4R\), with central normalization (12). Its nonflat graded modules are part of the construction, not a characteristic-zero deformation assumption.

## A nonzero ladder and the divided square

Put \(\kappa=B(\omega,\omega)=12n\). Direct Virasoro commutation gives

\[
L_2u_2=(\kappa+1)\omega,
\qquad L_4u_2=-2\kappa\mathbf1,
\qquad
B(u_2,u_2)=\frac{\kappa(\kappa+3)}2
=18n(4n+1).
\tag{16}
\]

For odd \(n\), the last quantity is twice a unit. Since \(u_2\in I_2\), its class in \(\mathcal N_4\) has exact annihilator \(2R\). The functional \(B(-,u_2)/B(u_2,u_2)\bmod2R\), with the common factor two canceled in numerator and denominator, splits off its \(R/2R\)-line in grade four. Its original linking norm is

\[
\nu B(u_2,u_2)
=\frac{3n^2(4n+1)}2\pmod R,
\tag{17}
\]

an exact half-value. Moreover, (16) computes

\[
Q_{2,2}u_2=\frac{\kappa(\kappa-5)}2\mathbf1.
\]

Thus the actual operators exhibit the nonzero ladder

\[
\boxed{
D_{-2}[\mathbf1]=[u_2],
\qquad D_2[u_2]=2n[\mathbf1],
\qquad D_2[\mathbf1]=0.
}
\tag{18}
\]

In particular, the second coordinate coefficient does not annihilate its own order-two image. Equivalently, (12) gives \([D_2,D_{-2}]=2n\operatorname{id}\).

For every \(m\), let \(\Gamma_m=Q_{m,4}\) be the old fourth coefficient of \(U(z+a z^{m+1})\). It is the second coefficient of the new curve \(t+b t^{m+1}\). The integral second-coefficient identity for that curve, with its factor two retained, gives

\[
\boxed{
2\Gamma_m=D_m^2+(m+1)D_{2m}.
}
\tag{19}
\]

This is an equality of actual operators on \(\mathcal N_4\). It connects the second and fourth coordinate layers without dividing an operator by two. On the vacuum at \(m=-2\), it gives

\[
\boxed{
2[v_4]=D_{-2}[u_2]-D_{-4}[\mathbf1]
=(u_2)'_{-1}[u_2]-T^{(4)}[u_2].
}
\tag{20}
\]

For the last equality, creation for the new conformal field gives \(D_{-4}\mathbf1=T'^{(2)}u_2=T^{(4)}u_2\). The left side is nonzero: \(v_4\) has unit norm, so its class has exact order four as established in the quartic note.

## The middle linking module

There are canonical identifications

\[
\mathcal N_4[2]=I_2/I_4,
\qquad
2\mathcal N_4\simeq\mathcal N_2,
\qquad
J:=\frac{\mathcal N_4[2]}{2\mathcal N_4}
=\frac{I_2}{I_4+2A}.
\tag{21}
\]

The middle module \(J\) has the perfect \(R/2R\)-valued pairing

\[
\boxed{
b_J([x],[y])=\frac{B(x,y)}2\pmod{2R},
\qquad x,y\in I_2.
}
\tag{22}
\]

The numerator is divisible by two. Changing either representative by \(I_4+2A\) changes the quotient by an element of \(2R\). Perfectness follows from the perfect linking pairing on \(\mathcal N_4\): the annihilator of \(\mathcal N_4[2]\) is \(2\mathcal N_4\). This argument also applies when \(R\) is ramified and \(R/2R\) is nonreduced.

The class of \(u_2\) survives in \(J_4\), with

\[
b_J([u_2],[u_2])=9n(4n+1)\pmod{2R},
\tag{23}
\]

a unit. If \(u_2\) belonged to \(I_4+2A\), its norm would instead be divisible by four. Hence its line splits orthogonally in \(J_4\). This is a primitive middle-layer state, not the double of a quarter-order state.

Each \(D_m\) maps \(\mathcal N_4\) into \(\mathcal N_4[2]\), kills \(2\mathcal N_4\), and induces an operator on \(J\). Formula (19) reduces there to

\[
D_m^2=(m+1)D_{2m}\quad\text{on }J.
\tag{24}
\]

Together with (12), whose central term now vanishes, these are the restricted Witt relations. Their failure on the characteristic-four module is measured exactly by the doubled quartic operator in (19).

There is also a concrete relation between the outer and middle pairings. Write

\[
P=\mathcal N_4/2\mathcal N_4,
\qquad 0\longrightarrow J\longrightarrow P
\longrightarrow\mathcal N_2\longrightarrow0,
\]

and put \(X=D_{-2}\), \(Y=D_2\). Their integral adjoints agree modulo \(I_4\). They define maps

\[
\delta_+:P_h\longrightarrow J_{h+4},\quad [x]\longmapsto[Xx],
\qquad
\delta_-:P_h\longrightarrow J_{h-4},\quad [x]\longmapsto[Yx].
\]

The adjoint identity and (18) give the Gram relation

\[
\boxed{
b_J(\delta_+x,\delta_+y)
-b_J(\delta_-x,\delta_-y)
=nB(x,y)\pmod{2R}.
}
\tag{25}
\]

Indeed, the left side is \(B(x,(YX-XY)y)/2\bmod2R\). Thus for \(\delta=(\delta_+,\delta_-)\), the radical of the form on \(\delta P_h\) is \(\delta J_h\), and

\[
\delta P_h/\delta J_h\simeq(\mathcal N_2)_h
\tag{26}
\]

with the form multiplied by the unit \(n\). At the vacuum, this map is exactly \(\mathbf1\mapsto([u_2],0)\). It records how an outer quarter-order line transfers to the middle half-linking layer.

On \(\mathcal N_2\), the operators \(D_m\) vanish. A further characteristic-two square descent gives the previously constructed quartic conformal algebra, now already over \(R/2R\); reduction to the residue field gives the earlier formulation. Under \(2\mathcal N_4\simeq\mathcal N_2\), the fourth operators \(\Gamma_m\) induce its coordinate generators. In contrast, the intermediate quotient \(P\) retains the nonzero middle ideal \(J\) and cannot discard that second layer.

## A correction Bockstein with an explicit obstruction

The actual smaller correction modules at the two scalar levels are

\[
K_4=\nu I_4/A,
\qquad K_2=2\nu I_2/A.
\tag{27}
\]

They are well-defined because \(4\nu\) is a unit and \(2A\subseteq I_2\), \(4A\subseteq I_4\). Also \(K_2\subseteq K_4\). There is an exact sequence of the actual current modules

\[
\boxed{
0\longrightarrow K_2\longrightarrow K_4
\xrightarrow{\ 2\ }K_2
\xrightarrow{\ \theta\ }J\longrightarrow0,
\qquad
\theta(2\nu a+A)=[a].
}
\tag{28}
\]

For the kernel of multiplication by two, use \(I_4\cap2A=2I_2\). For its cokernel, divide the expression by \(2\nu\): its denominator becomes exactly \(I_4+2A\). Thus \(J\) is the precise obstruction to choosing a quarter-correction whose double is a specified allowed half-correction.

For example, the actual half-correction

\[
h_2=2\nu u_2+A\in K_2
\]

satisfies

\[
\boxed{\theta(h_2)=[u_2]\ne0.}
\tag{29}
\]

It has no preimage under doubling in \(K_4\).

This specified obstruction is not removed by admitting the midpoint contribution. Define the full allowed modules

\[
H_4=(\nu I_4+L)/A,
\qquad H_2=(2\nu I_2+L)/A.
\tag{30}
\]

They satisfy \(2H_4\subseteq H_2\), and there is a canonical injection

\[
\boxed{J\hookrightarrow H_2/(2H_4).}
\tag{31}
\]

To prove it, suppose \(2\nu a+A\in K_2\) is twice an element of \(H_4\). Then for some \(i\in I_4\), \(l\in L\),

\[
2\nu a=2\nu i+2l\pmod A,
\qquad a-i\in4L+2A.
\]

As \(A\cap4L\subseteq I_4\), this forces \(a\in I_4+2A\). Hence \(K_2\cap2H_4=2K_4\), proving (31). In particular, the half-correction in (29) cannot be doubled from \(H_4\) either. This does not assert that it is forced in every solution of the current equations.

## The two-stage invariant criterion

The sequence (28) gives a useful exact criterion for the smaller actual invariant problem. Let \(\mathfrak g\) be the chosen current operator algebra, and let \(c_4\in Z^1(\mathfrak g,K_4)\) be its selected vacuum cocycle. The construction applies to the corresponding smaller current problem whenever this cocycle has values in \(K_4\); it does not assume an arbitrary \(H_4\)-valued cocycle lies there. Put \(M=2K_4\subseteq K_2\), and use the same algebraic completions or finite selected truncation as in the original current construction.

Suppose first that the doubled equation has a solution \(h_2\in K_2\):

\[
dh_2=2c_4.
\tag{32}
\]

Then \(\theta(h_2)\) is invariant, since \(\theta(2c_4)=0\). Changing the half-solution adds an element of \(K_2^{\mathfrak g}\). Thus the first additional obstruction is the canonical class

\[
\boxed{
[\theta(h_2)]\in
J^{\mathfrak g}/\theta(K_2^{\mathfrak g}).
}
\tag{33}
\]

It vanishes exactly when the half-solution can be chosen in \(M=2K_4\). Having made that choice, lift it to \(h_4\in K_4\). The residual cocycle

\[
b=c_4-dh_4
\tag{34}
\]

has values in \(K_2\), because its double is zero. A different lift of the same half-solution changes it by a \(K_2\)-coboundary. A different divisible half-solution changes its class by the connecting image of \(M^{\mathfrak g}\) for

\[
0\longrightarrow K_2\longrightarrow K_4
\xrightarrow{\ 2\ }M\longrightarrow0.
\]

Consequently the remaining obstruction is the canonical coset

\[
\boxed{
[b]\in
H^1(\mathfrak g,K_2)/\partial(M^{\mathfrak g}).
}
\tag{35}
\]

After (32) and (33), its vanishing is equivalent to vanishing of the original quarter-cocycle class in \(H^1(\mathfrak g,K_4)\). An unqualified secondary \(H^1\)-class would omit the ambiguity in choosing the divisible half-solution.

The selected arithmetic value is still

\[
\nu\dim V_n=\frac{n\dim V_n}{12}\pmod R.
\tag{36}
\]

When \(\dim V_n\) is even, its double is already integral, while (36) can retain an order-two value if \(\dim V_n\equiv2\pmod4\). Thus solving only the doubled scalar equation cannot supply the quarter lift. Equations (28)–(35) exhibit the actual middle module and the two additional tests rather than infer that lift from characteristic-two data.

Finally, the original critical grade is absent from \(\mathcal N_4\) for odd \(n\), because \(L_0=0\) and \(n\) is a unit. It is therefore also absent from (25). The original rank \(\dim V_n\) is retained in the free carrier and its correction kernel, not recovered from the reindexed quotient alone. The square deformation, the divided relation (19), and the explicit obstruction (29) do not decide whether the actual selected cocycle meets (33) and (35), nor do they establish its required nonvacuum trace cancellation.
