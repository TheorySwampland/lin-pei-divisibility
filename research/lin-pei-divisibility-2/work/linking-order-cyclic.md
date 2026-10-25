# Linking order and its retained cyclic trace

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. The actual critical state order and its integral creation and annihilation rows form a two-object linking algebra with genuine evaluation products. Its vacuum-relative cocenter is exactly the cocenter of the discriminant order. A normalized cyclic trace on this category retains the original critical rank, and the critical identity is an actual negative cyclic cycle. The coupling removes the independent square-zero Euler derivation, but it transports the selected phase rather than annihilating it. The integral dual row, the pairing-value ideal, and the discriminant remain explicit.

## Actual critical datum

Use a fixed accepted integral model over the DVR \(R\), with fraction field \(K\), and fix the critical grade \(n\). Put

\[
P=A_n,\qquad d=\operatorname{rank}_R P>0,\qquad
Q=j(P)\subseteq P^*,\qquad j(v)=B(v,-).
\tag{1}
\]

Let \(C=C_n\subseteq\operatorname{End}_R(P)\) be the actual critical physical state order. The [critical projector](selected-scalar-channel.md#the-physical-tower-splits-completely) makes this a unital energy factor. The [actual row comparison](selected-exterior-comparison.md#an-unconditional-relative-endomorphism-lift) gives its right action on \(Q\), with

\[
j(v)c=j(c^\dagger v).
\tag{2}
\]

The existing [critical transition calculation](critical-quotient-relation.md) supplies the actual pairing ideal

\[
T=PQ=P\otimes_R Q\subseteq C,
\qquad
p q:P\longrightarrow P,\quad x\longmapsto p\,q(x).
\tag{3}
\]

Here \(P\otimes Q\to\operatorname{End}_R(P)\) is injective: it becomes an isomorphism onto the full matrix algebra over \(K\), and its domain is torsion free. Its image is a two-sided ideal of \(C\), by (2). Write

\[
QP=\langle q(p):q\in Q,\ p\in P\rangle=gR,
\qquad
\delta R=\operatorname{Ann}_R(P^*/Q).
\tag{4}
\]

The symbols \(g,\delta\) denote nonzero generators up to units. No unimodularity or unit pairing value is assumed.

## A genuine coupled algebra

The block lattice

\[
\boxed{
\mathcal L=
\begin{pmatrix}
R&Q\\
P&C
\end{pmatrix}
\subseteq\operatorname{End}_R(R\oplus P)
}
\tag{5}
\]

is closed under ordinary matrix composition. In particular,

\[
\begin{pmatrix}r&q\\p&c\end{pmatrix}
\begin{pmatrix}r'&q'\\p'&c'\end{pmatrix}
=
\begin{pmatrix}
rr'+q(p')&rq'+qc'\\
pr'+cp'&pq'+cc'
\end{pmatrix}.
\tag{6}
\]

The only potentially new lower-right products are \(pq'\), which belong to the actual physical ideal (3). The upper-left products are the actual integral evaluations \(q(p')\). Thus (5) neither saturates \(C\) nor replaces \(Q\) by the full dual.

Equivalently, use the \(R\)-linear category \(\mathscr L\) with two objects \(0,1\) and

\[
\operatorname{End}(0)=R,\quad
\operatorname{End}(1)=C,\quad
\operatorname{Hom}(0,1)=P,\quad
\operatorname{Hom}(1,0)=Q.
\tag{7}
\]

Its compositions are exactly (6). Denote the two identity idempotents in (5) by \(e\) and \(f\). Object \(0\) is the vacuum reference; object \(1\) is the actual critical row.

This is an associative coefficient construction from actual integral operator data. It is not yet a map from the full current or collision complex. In particular, the existence of each rank-one product in the physical order does not identify an arbitrary global-current bracket or colored collision with a composition in (7).

## The two corner ideals retain the discriminant

Direct multiplication gives

\[
\boxed{
\mathcal L e\mathcal L=
\begin{pmatrix}R&Q\\P&T\end{pmatrix},
\qquad
\mathcal L/\mathcal L e\mathcal L\cong C/T,
}
\tag{8}
\]

and

\[
\boxed{
\mathcal L f\mathcal L=
\begin{pmatrix}gR&Q\\P&C\end{pmatrix},
\qquad
\mathcal L/\mathcal L f\mathcal L\cong R/gR.
}
\tag{9}
\]

Thus the vacuum corner is full precisely when \(T=C\), equivalently \(1_P\in T\), equivalently \(Q=P^*\). The final equivalence can be checked on a basis: if \(1_P=\sum_i p_iq_i\), composing with every \(\alpha\in P^*\) writes \(\alpha=\sum_i\alpha(p_i)q_i\in Q\). The converse follows from an ordinary dual basis. The critical corner is full precisely when \(g\) is a unit. These are different conditions.

The quotient \(C/T\) in (8) is the same physical discriminant order already identified by the critical transition theorem. The linking construction does not make it vanish. It introduces genuine evaluator products while retaining exactly the obstruction to a full vacuum Morita reduction.

Replacing \(Q\) in (5) by \(P^*\) is not harmless. Closure under the new cross products requires

\[
PP^*=\operatorname{End}_R(P)\subseteq C,
\]

so \(C=\operatorname{End}_R(P)\). Therefore using a full dual to force the vacuum corner to be full silently saturates the actual order unless that equality was independently established.

## Why the square-zero Euler contraction no longer applies

The two cross products in (6) are nonzero. A derivation that fixes both diagonal corners, counts \(P\) with weight one, and fixes \(Q\), would have to satisfy

\[
0=\partial(qp)=q\,\partial(p)=q(p)
\]

in the scalar corner, contradicting \(QP=gR\ne0\). Hence the independent coefficient-counting derivation of the [one-coefficient square-zero bar](current-bar-retraction.md#the-integral-cyclic-contraction) is absent.

There is a balanced grading,

\[
\partial(P)=P,\qquad \partial(Q)=-Q,\qquad
\partial(R)=\partial(C)=0.
\tag{10}
\]

It is the inner derivation \([f,-]\). Every composable cyclic word in the two-object category has as many \(P\)-arrows as \(Q\)-arrows, so (10) has total weight zero on that cyclic word. In particular it does not act as the identity on the selected sector and gives no contraction of that sector.

This is a concrete removal of the earlier Euler hypothesis. It supplies no arithmetic vanishing theorem by itself.

## The vacuum-relative cocenter

The degree-zero Hochschild group of the category is obtained from \(R\oplus C\) by composition-commutator relations. Critical loops give \([C,C]\). A pair \(p:0\to1\), \(q:1\to0\) gives

\[
(pq)_1-(q(p))_0.
\tag{11}
\]

Thus

\[
HH_0(\mathscr L)
=
\frac{R\oplus C}
{\langle(0,[c,c']),\,(-q(p),pq)\rangle}.
\tag{12}
\]

Equivalently, in the total algebra all off-diagonal entries are already commutators with \(e\) or \(f\), and the remaining diagonal relations are exactly (11).

Use the genuine category inclusion \(\{0\}\hookrightarrow\mathscr L\) for the vacuum-relative complex. It is unital on the object. This avoids treating the nonunital corner embedding \(R\to\mathcal L\), \(1\mapsto e\), as an automatically normalized mixed-algebra map. Its relative degree-zero Hochschild group is

\[
\boxed{
HH_0(\mathscr L,\{0\})
\cong C/([C,C]+T)
\cong HH_0(C/T).
}
\tag{13}
\]

Indeed, quotienting the vacuum component in (12) makes every \(pq\) zero, and their span is \(T\). Formula (13) is an exact calculation, not a Morita equivalence asserted for the full relative derived object.

The ordinary matrix trace of the actual module \(R\oplus P\) is

\[
\operatorname{Tr}_{R\oplus P}
\begin{pmatrix}r&q\\p&c\end{pmatrix}
=r+\operatorname{Tr}_P(c).
\tag{14}
\]

In particular, the critical identity has trace \(d\), not \(d^2\). No regular-module trace on \(C\) is being substituted.

## An exact normalized trace criterion

Let \(\nu\in K\). Prescribe zero on the vacuum object and the functional

\[
c\longmapsto \nu\operatorname{Tr}_P(c)\pmod R
\tag{15}
\]

on the critical object. This is a cyclic trace on \(\mathscr L\), and hence a vacuum-relative scalar Hochschild cocycle, exactly when

\[
\boxed{\nu g\in R.}
\tag{16}
\]

Necessity follows by applying the prescribed trace to (11): its value is \(\nu q(p)\pmod R\), and these evaluations generate \(gR\). For sufficiency, critical commutators have ordinary trace zero, and all cross relations have trace in \(\nu gR\subseteq R\). These are all relations in (12).

In particular the always defined normalized functional

\[
\boxed{
\ell_g:C/([C,C]+T)\longrightarrow K/R,
\qquad
[c]\longmapsto\frac{\operatorname{Tr}_P(c)}g\pmod R
}
\tag{17}
\]

retains the same selected phase as the physical discriminant trace. It is not an \(R\)-valued trace obtained by discarding a denominator.

For the arithmetic normalization \(\nu=n/12\), retain the established premise

\[
r=g\nu=g/\eta\in R,\qquad \eta=12/n.
\tag{18}
\]

The actual selected state \(rE_n\) acts as \(r1_P\), so its relative linking class is \(rf\), and

\[
\boxed{
\ell_g(rf)=\frac{rd}{g}
=\nu d
=\frac{n\dim V_n}{12}\pmod R.
}
\tag{19}
\]

Equivalently, under the same premise (16), the cyclic trace (15) evaluates \(f\) directly to \(\nu d\). The condition (18) is exactly the existing selected scalar integrality premise; this construction does not assert it on an enlarged scope.

## A genuine negative cyclic carrier

Use the normalized mixed complex of the two-object category. Its degree-zero group is \(R\oplus C\), and the critical identity \(f=1_1\) is a Hochschild zero-cycle. Its Connes image is the degenerate chain

\[
B(f)=1_1[1_1]=0.
\tag{20}
\]

Therefore \(f\), and every integral multiple \(rf\), is an actual negative cyclic zero-cycle with no higher correction required in this categorical model. The relative source is the full subcategory \(\{0\}\), so \(rf\) defines a vacuum-relative negative cyclic class.

The functional (17), zero in every other chain degree and on the vacuum, gives a closed map from this relative negative cyclic complex to \((K/R)[0]\), with the cyclic parameter acting as zero on the target. Its closure is precisely the commutator calculation above. Its value on \(rf\) is (19).

One can also display the corresponding closed chain in the normalized mixed complex of the total algebra \(\mathcal L\), where \(f\ne1_\mathcal L\). It is the integral idempotent series

\[
\boxed{
\operatorname{ch}(f)
=f+\sum_{k\ge1}
(-1)^k\frac{(2k)!}{2\,k!}
u^k(2f-1_\mathcal L)
[\underbrace{f|\cdots|f}_{2k}].
}
\tag{21}
\]

Every coefficient is an integer. A direct normalized-bar calculation gives

\[
b\bigl((2f-1)[f^{\otimes2k}]\bigr)
=1[f^{\otimes(2k-1)}],
\]
\[
B\bigl((2f-1)[f^{\otimes2k}]\bigr)
=2(2k+1)\,1[f^{\otimes(2k+1)}].
\tag{22}
\]

The first cancellation uses \(Bf=1[f]\), and the later cancellations use the recursion
\(a_k=-2(2k-1)a_{k-1}\) for the coefficients in (21). Hence \((b+uB)\operatorname{ch}(f)=0\), without inverting two or any factorial. The source-relative statement above is made in the category, rather than through a false strict mixed map from the vacuum corner to the total algebra.

The cyclic carrier is therefore constructed, with genuine evaluator composition and the original rank. Its existence retains a potentially nonzero phase. It is not a cancellation of that phase and does not identify this carrier with the colored endpoint's degree-one cycle or its degree-two source-cofiber period.

## The torsion evaluator requires a secondary comparison

The free annihilation row \(Q\) in (1) must be distinguished from the torsion linking dual \(H_I\) of the coefficient module \(M=U/C_{\mathrm{lat}}\). Here \(C_{\mathrm{lat}}\) denotes the lattice appearing in that torsion quotient, not the critical operator order \(C\).

Any \(R\)-bilinear product

\[
M\otimes_R H_I\longrightarrow R
\tag{23}
\]

is zero: its domain is torsion, and the scalar vacuum \(R\) is torsion free. Thus the actual torsion linking evaluation into \(K/R\) cannot be promoted to a nonzero primary product into an ordinary torsion-free vacuum corner. Merely replacing \(P,Q\) in (5) by the torsion coefficient and its linking dual does not produce the desired coupled scalar evaluation.

The construction (5) instead retains free integral lifts and takes the normalized trace modulo \(R\) only afterwards. A native attachment must specify that secondary passage, or a derived scalar corner, and retain the original current action and old-source terms. The genuine physical rank-one products (3) provide the integral composition datum; they do not by themselves specify the image of the colored collision primitive or its torsion evaluator.

## An exact rank-one cyclic calculation

There is a sharp further calculation for a genuine coupled order, which shows that removing the square-zero derivation does not automatically preserve the order of a torsion Hochschild source. This calculation is for the specified rank-one model; it is not substituted for the full actual critical order.

Let \(\delta\in R\) be nonzero and take

\[
\mathcal L_\delta=
\begin{pmatrix}
R&\delta R\\
R&R
\end{pmatrix}.
\tag{24}
\]

Its category has objects \(e,f\), arrows \(p:e\to f\), \(q:f\to e\), and actual compositions

\[
pq=\delta f,\qquad qp=\delta e.
\tag{25}
\]

Take its normalized mixed complex relative to the vacuum object \(e\). In degree zero put \(A_0=f\); the vacuum identity has been quotiented out. In higher degrees a basis consists of

\[
\begin{aligned}
A_j&=f[\underbrace{p|q|\cdots|p|q}_{2j}],
&
B_j&=e[\underbrace{q|p|\cdots|q|p}_{2j}]
&& (j\ge1),\\
C_j&=p[\underbrace{q|p|\cdots|p|q}_{2j+1}],
&
D_j&=q[\underbrace{p|q|\cdots|q|p}_{2j+1}]
&& (j\ge0).
\end{aligned}
\tag{26}
\]

All other normalized words vanish: a diagonal bar entry is a multiple of the appropriate object identity, and the remaining off-diagonal entries must alternate.

Put \(a_0=A_0\). Direct multiplication of the two endpoint faces gives

\[
\begin{aligned}
bA_j&=C_{j-1}+D_{j-1}=bB_j &&(j\ge1),\\
bC_j&=\delta(A_j-B_j),&
bD_j&=-\delta(A_j-B_j)&& (j\ge1),\\
bC_0&=\delta a_0,& bD_0&=-\delta a_0.
\end{aligned}
\tag{27}
\]

Every internal face vanishes by normalization because (25) replaces its product by a scalar identity in a bar position.

The normalized Connes operator satisfies

\[
BA_j=BB_j=0,\qquad
BC_j=(j+1)(A_{j+1}-B_{j+1}),\qquad
BD_j=-(j+1)(A_{j+1}-B_{j+1}).
\tag{28}
\]

For the first identities, every term has the old root identity in a bar position. For the second, the \(2j+2\) cyclic rotations alternate between the two objects, with alternating signs; there are \(j+1\) copies of each even word. This counts the coefficient in (28) without division.

Make the integral basis change

\[
a_j=A_j-B_j,\quad t_j=B_j\quad(j\ge1),\qquad
c_j=C_j,\quad d_j=C_j+D_j\quad(j\ge0).
\]

The pairs \(t_j,d_{j-1}\) satisfy \(bt_j=d_{j-1}\), and their \(B\)-operators vanish. They form a direct sum of contractible mixed complexes, with integral contraction \(d_{j-1}\mapsto t_j\). The remaining mixed complex is exactly

\[
\boxed{
|a_j|=2j,\quad |c_j|=2j+1,\qquad
ba_j=Ba_j=0,\quad
bc_j=\delta a_j,\quad
Bc_j=(j+1)a_{j+1}.
}
\tag{29}
\]

The contraction also extends coefficientwise to the formal negative cyclic completion; it changes no power of \(u\). Thus (29) computes the question below in the full rank-one relative complex.

## The exact denominator tower

The relative class of \(a_0=f\) in \(HH_0\) has exact annihilator \(\delta R\), since \(bc_0=\delta a_0\). In negative cyclic chains every degree-one candidate has the form

\[
Y=\sum_{j\ge0}u^j y_jc_j,\qquad y_j\in R.
\]

With \(D=b+uB\), equation \(DY=r a_0\) is precisely

\[
\delta y_0=r,\qquad
\delta y_j+j y_{j-1}=0\quad(j\ge1).
\tag{30}
\]

Because \(R\) is a domain and \(\delta\ne0\), the solution over \(K\) is unique:

\[
\boxed{
y_j=(-1)^j\frac{j!\,r}{\delta^{j+1}}.
}
\tag{31}
\]

Consequently

\[
\boxed{
r[a_0]=0\text{ in }HC^-_0(\mathscr L_\delta,\{e\})
\quad\Longleftrightarrow\quad
\frac{j!\,r}{\delta^{j+1}}\in R
\ \text{for every }j\ge0.
}
\tag{32}
\]

This is a necessary and sufficient condition; arbitrary additional words in the original normalized complex do not alter it, by the explicit mixed contraction above.

Let \(\pi\) be a uniformizer, \(s=v_\pi(\delta)>0\), and let the residue characteristic be \(p\), with \(e_R=v_\pi(p)\). Define

\[
F(j)=(j+1)s-e_Rv_p(j!).
\tag{33}
\]

For the truncation modulo \(u^\ell\), \(\ell\ge1\), the exact annihilator of the same class is

\[
\boxed{
\operatorname{Ann}_R[a_0]_{u^\ell}
=\pi^{M_\ell}R,\qquad
M_\ell=\max_{0\le j<\ell}F(j).
}
\tag{34}
\]

Indeed, the first \(\ell\) equations (30) are all the equations in that truncation. The obstruction grows through the actual factorial denominators of (31), rather than through the square-zero Euler calculation.

Legendre's formula gives

\[
F(j)=
s+\left(s-\frac{e_R}{p-1}\right)j
+\frac{e_R}{p-1}s_p(j),
\tag{35}
\]

where \(s_p(j)\) is the sum of the base-\(p\) digits. Therefore

\[
\boxed{
(p-1)s\ge e_R
\quad\Longrightarrow\quad
\operatorname{Ann}_R[a_0]=0
\text{ in full }HC^-_0.
}
\tag{36}
\]

For a strict inequality, the linear term is positive. At equality, the unbounded digit sum still makes \(F(j)\) unbounded. In particular, if \(\delta\) is a unit times \(p^a\), \(a\ge1\), then \(s=a e_R\) and (36) always applies. Even though \(a_0\) is a lift of a \(\delta\)-torsion Hochschild class, its full negative cyclic class is not killed by any nonzero scalar.

For example, over an unramified dyadic DVR with \(\delta=2\),

\[
F(j)=1+s_2(j),\qquad
\operatorname{Ann}_R[a_0]_{u^{2^k}}=2^{k+1}R.
\tag{37}
\]

The ordinary Hochschild annihilator \(2\) is only the first term of this unbounded tower.

Ramification must not be suppressed. When \((p-1)s<e_R\), the full supremum is finite. For an explicit formula, write \(j=\sum_i a_ip^i\), \(0\le a_i<p\), and set

\[
w_i=sp^i-e_R\frac{p^i-1}{p-1}.
\]

Then \(F(j)=s+\sum_i a_iw_i\), and the \(w_i\) eventually become negative. Thus

\[
\boxed{
M=s+(p-1)\sum_{i:\,w_i>0}w_i,\qquad
\operatorname{Ann}_R[a_0]=\pi^M R
\quad((p-1)s<e_R).
}
\tag{38}
\]

The maximum is obtained by taking each positive-weight digit equal to \(p-1\), each negative-weight digit zero, and arbitrary zero-weight digits. This also shows exactly why the stronger no-annihilator assertion needs the hypothesis in (36).

## What the rank-one calculation obstructs

A derived source representing \(R/\delta R\) has the free resolution \(R\xrightarrow{\delta}R\). Sending its degree-zero generator to the negative cyclic cycle \(a_0\) requires a degree-one chain with boundary \(\delta a_0\). Equation (32), with \(r=\delta\), is the exact compatibility test.

For every nonunit \(\delta\), that compatibility already fails modulo \(u^2\): with \(r=\delta\), the first two coefficients in (31) are \(y_0=1\) and \(y_1=-1/\delta\). Equivalently, (34) gives the exact annihilator \(\delta^2R\) at this first higher truncation. The ordinary Hochschild source map, whose homotopy is \(c_0\), therefore has no negative cyclic extension with this prescribed degree-zero image and the same \(R/\delta R\) source. Under (36), the stronger conclusion is that no nonzero scalar multiple of \(a_0\) is a full negative cyclic boundary. This is a new obstruction in a genuinely coupled evaluator algebra: no independent square-zero Euler derivation was used.

The result concerns this explicit rank-one linking category. It does not show that the corresponding class has the same annihilator in the full actual critical category; further actual state or current relations can change that conclusion. It does show that coupled evaluator products and an existing negative cyclic lift of the critical identity do not by themselves supply a negative cyclic map from the original torsion source. A native attachment must retain that source relation and solve its actual higher equations, rather than merely exhibit an absolute cycle.


## Consequence

The coupled order (5), relative cocenter (13), exact trace criterion (16), and negative cyclic class (20) are available from the actual unsaturated critical order. They avoid the independent square-zero Euler obstruction and preserve rank \(d\). The discriminant order and the selected normalized trace remain, rather than being forced to vanish.

The missing step is an actual current/OPE and source-relative comparison taking the selected colored construction to this coupled carrier, with the correct degree shift and secondary linking normalization, followed by a relation annihilating its selected trace. No such map or annihilating relation is supplied by ordinary matrix composition.
