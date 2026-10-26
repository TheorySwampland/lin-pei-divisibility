# Mixed primary and coordinate boundary

Research date: 2026-10-27. The [entry](../ENTRY.md) and current checkpoint were reread in full, continuing from `a49dd72`. This note advances the genuinely mixed negative-product question left by the [eventual-primary theorem](eventual-primary-virasoro-lattice.md). It gives an exact denominator obstruction for the vacuum-Virasoro projection of an actual primitive mixed product. It also constructs an actual coordinate-stable model with unit-paired nonconformal primaries in **every** positive integer weight while its full coordinate \(C_2\)-tower and linear level-zero coordinate span remain infinite.

The latter construction is a tensor obstruction to a proposed sufficient hypothesis, not a divisibility scan. A positive result accompanies it: finiteness of the linear coordinate span for a tensor product is equivalent to that finiteness for both factors, with an explicit dimension bound, at either prime and without native associativity. The mixed projection calculation also shows that maximality of an integral model cannot force its rational vacuum-Virasoro projection to be integral.

## An actual primitive mixed product

Let \(R\) be the supplied characteristic-zero DVR with fraction field \(F\) and uniformizer \(\varpi\). Let \(A\subset V_F\) be an actual graded vertex lattice of a target, with central charge \(c=24n\), normalized integral invariant pairing and the supplied coordinate action. Suppose that there are actual weight-one Virasoro primaries \(a,b\in A_1\) with

\[
a_1b=\epsilon\mathbf1,
\qquad \epsilon\in R^\times.
\tag{1}
\]

This is a primitive contraction: neither input can be divisible by \(\varpi\) in \(A\). The invariant pairing of the two inputs is also a unit, regardless of the sign convention relating that pairing to (1).

Consider the actual full negative product

\[
x=a_{-5}b\in C_2(A)_6.
\tag{2}
\]

Let \(\mathcal W=U(\mathrm{Vir})\mathbf1\) be the rational vacuum Virasoro summand, and let \(\rho:V_F\to\mathcal W\) be its rational orthogonal projection. Its generic nondegeneracy is part of the accepted [Virasoro decomposition](unitarity-reduction.md#virasoro-positivity). Put

\[
w=\rho(x).
\tag{3}
\]

No integrality of \(w\) is assumed. In the ordered PBW basis

\[
\mathcal B_6=
\bigl(L_{-6}\mathbf1,
L_{-4}L_{-2}\mathbf1,
L_{-3}^2\mathbf1,
L_{-2}^3\mathbf1\bigr),
\tag{4}
\]

the Gram matrix is

\[
G_6=c
\begin{pmatrix}
35/2&5&18&24\\
5&(5c+16)/2&14&3(3c+16)/2\\
18&14&4(2c+9)&30\\
24&3(3c+16)/2&30&3(c+8)(c+16)/4
\end{pmatrix}.
\tag{5}
\]

The primary commutator \([L_r,a_s]=-s a_{r+s}\), together with \(L_rb=0\) for \(r>0\), gives the actual pairing row

\[
\bigl(B(v,x)\bigr)_{v\in\mathcal B_6}
=\epsilon(5,5,10,15)^T.
\tag{6}
\]

For example, the last row is \(L_2^3a_{-5}b=5\cdot3\cdot1\,a_1b\). Every entry follows by the same finite commutator calculation.

Set

\[
D=c(2c-1)(5c+22)(7c+68).
\tag{7}
\]

Solving \(G_6\,\mathrm{coord}(w)=\epsilon(5,5,10,15)^T\) gives

\[
\frac{\mathrm{coord}(w)}\epsilon=
\begin{pmatrix}
20(c^3+10c^2-4c-4)/D\\
20(5c^2+33c-26)/D\\
5(17c^2+150c-56)/(2D)\\
40(4c-1)/D
\end{pmatrix}.
\tag{8}
\]

Thus the result uses the full actual mixed product and its complete rational projection. No term of the complementary output has been discarded in forming (2).

## Exact binomial-polynomial conductor

Let \(P_w(X)\) be the ordinary Virasoro Zhu polynomial of (3). The PBW reduction gives the four polynomials

\[
5X,\qquad (3X+2)X,\qquad
2X(2X+3),\qquad X(X+2)(X+4)
\tag{9}
\]

for the basis (4). Combining (8)–(9) and changing to the binomial basis yields

\[
P_w(X)=d_1\binom X1+d_2\binom X2+d_3\binom X3,
\tag{10}
\]

where

\[
\begin{aligned}
d_1&=\frac{25\epsilon(4c^3+77c^2+362c-200)}D,\\
d_2&=\frac{20\epsilon(47c^2+492c-248)}D,\\
d_3&=\frac{240\epsilon(4c-1)}D.
\end{aligned}
\tag{11}
\]

In particular \(d_1=P_w(1)\), and \(d_3=\lambda_3(w)\) for the detector \(\lambda_3=3!\ell_3\) of the eventual-primary note.

Write \(e_p=v_\varpi(p)\). Since \(c=24n\), the valuations in (11) are exact:

| Residue prime | \(v_\varpi(d_1)\) | \(v_\varpi(d_2)\) | \(v_\varpi(d_3)\) |
| --- | --- | --- | --- |
| \(3\) | \(-e_3-v_\varpi(n)\) | \(-e_3-v_\varpi(n)\) | \(-v_\varpi(n)\) |
| \(2\) | \(-3e_2-v_\varpi(n)\) | \(-e_2-v_\varpi(n)\) | \(-2e_2-v_\varpi(n)\) |

To check the ternary row, the three noncentral factors of \(D\) are units, so \(v_\varpi(D)=e_3+v_\varpi(n)\). The two polynomial numerators in the first two rows of (11) are units modulo three; the third numerator has valuation exactly \(e_3\). For the dyadic row,

\[
D=192n(48n-1)(60n+11)(42n+17),
\tag{12}
\]

so \(v_\varpi(D)=6e_2+v_\varpi(n)\). The three numerators in (11) have valuations \(3e_2,5e_2,4e_2\), respectively. These computations survive arbitrary ramification. They use the unit contraction in (1).

Define the polynomial conductor by

\[
\mathfrak c_{\mathrm{Bin}}(w)
=\{r\in R:rP_w(X)\in\operatorname{Bin}_R(X)\}.
\tag{13}
\]

The uniqueness of the binomial expansion gives

\[
\boxed{
\mathfrak c_{\mathrm{Bin}}(w)=
\begin{cases}
(3n)R,&\text{above }3,\\
(8n)R,&\text{above }2.
\end{cases}}
\tag{14}
\]

This is the exact conductor of the polynomial. It is only a **necessary** conductor for membership of the state in an actual vertex lattice; polynomial integrality is not asserted to imply state integrality.

The [integral eigenvalue theorem](eventual-primary-virasoro-lattice.md#integral-eigenvalue-without-primary-projection) proves \(P(A'\cap\mathcal W)\subseteq\operatorname{Bin}_R\) for every actual graded vertex lattice \(A'\) of this target. Consequently

\[
\boxed{
w\notin A',\qquad
rw\in A'\Longrightarrow r\in\mathfrak c_{\mathrm{Bin}}(w)
\quad(r\in R).
}
\tag{15}
\]

Already the eigenvalue \(P_w(1)=d_1\) on the nonzero weight-one primary space rules out \(w\): if its zero mode preserved an actual finite free grade, this eigenvalue would be integral over the DVR. Thus neither an integral primary projection nor a primitive primary line in \(A'\) is needed for (15).

There is nevertheless a unit coordinate-leading row at three whenever \(3\nmid n\):

\[
\boxed{
\lambda_3(w)
=\frac{5\epsilon(96n-1)}
{4n(48n-1)(60n+11)(42n+17)}
\in R^\times.
}
\tag{16}
\]

Thus a unit leading coefficient in the projection of an actual mixed \(C_2\)-product does not supply an actual coordinate relation. Its lower binomial coefficients can force a prime denominator. Multiplying the projected equation by the necessary conductor in (14) loses that unit information modulo the residue prime. The actual equality remains

\[
x=w+(1-\rho)x,
\tag{17}
\]

with both summands retained; they need not be actual states separately.

This also rules out an integral-projection consequence of maximality. The accepted standard lattice form \(L\) of \(V_{E_8^{\oplus3}}\) is normalized self-dual and fully coordinate-stable. Every normalized integral vertex overorder \(A'\supseteq L\) lies in \(L^\#=L\), so \(L\) is already maximal. Opposite roots supply (1). With \(n=1\), its state (3) is still excluded by (15), at both primes. A maximal model can therefore have nonintegral vacuum-Virasoro projections of actual mixed products, even when that model itself has [finite integral full \(C_2\)](primitive-lattice-c2-model.md). This is not a counterexample to maximality implying cofiniteness.

## Tensor vacuum retraction of the actual relation space

Let \(A\) and \(B\) now be any nonnegative graded coordinate-stable vertex \(R\)-lattices, with vacuum grades \(R\mathbf1\). Give

\[
T=A\otimes_RB
\tag{18}
\]

the tensor conformal structure. Let \(\varepsilon_A:A\to R\) be projection to its vacuum grade, and define the actual linear maps

\[
r_B=\varepsilon_A\otimes1:T\to B,
\qquad s_B(b)=\mathbf1\otimes b.
\tag{19}
\]

The map \(r_B\) is not a vertex-algebra map. It does, however, preserve the full negative-product relation space and the enlarged **linear** level-zero relation space, with \(r_Bs_B=1\).

For the first assertion, the tensor mode formula is

\[
(u\otimes v)_{-j}(a\otimes b)
=\sum_{r+s=-j-1}u_ra\otimes v_sb.
\tag{20}
\]

If \(j\ge2\), at least one of \(r,s\) is at most \(-2\). Conversely the negative products of either factor are realized using the vacuum in the other factor. Hence

\[
\boxed{
T/C_2(T)
\cong(A/C_2(A))\otimes_R(B/C_2(B)).
}
\tag{21}
\]

Under (21), (19) is the degree-zero augmentation on the first quotient factor. This proves its exact preservation of all mixed \(C_2\)-relations, not only relations with a vacuum input.

For the level-zero assertion, use the actual presentation from the [coordinate-module theorem](cofinite-coordinate-module.md#a-finite-space-acting-on-every-lowest-space):

\[
O_0^{\mathrm{pres}}(D)=
\operatorname{span}_R\left\{
u\circ_ta=\operatorname{Res}_z
\frac{(1+z)^{\mathrm{wt}(u)}}{z^{2+t}}Y(u,z)a,
\quad
T^{(j)}u-\binom{-\mathrm{wt}(u)}j u
\right\}_{t\ge0,\,j\ge1}.
\tag{22}
\]

Take homogeneous inputs of factor weights
\(\mathrm{wt}(u)=\alpha\), \(\mathrm{wt}(a)=\gamma\), and \(\mathrm{wt}(v)=\beta\). Put

\[
\kappa(u,a)=\varepsilon_A(u_{\alpha+\gamma-1}a)\in R.
\tag{23}
\]

This is the sole mode of \(Y(u,z)a\) that can have vacuum output. Expanding \((1+z)^\alpha\) gives the exact formula

\[
\boxed{
r_B\bigl((u\otimes v)\circ_t(a\otimes b)\bigr)
=\kappa(u,a)\sum_{i=0}^{\alpha}
\binom\alpha i\,v\circ_{t+\alpha+\gamma-i}b.
}
\tag{24}
\]

Every circle index on the right is nonnegative, since \(i\le\alpha\). All coefficients and the contraction (23) are actual integral ones. The tensor Hasse identity

\[
T_T^{(j)}(a\otimes b)
=\sum_{i=0}^jT_A^{(i)}a\otimes T_B^{(j-i)}b
\tag{25}
\]

also preserves the relations after applying \(r_B\): its first factor can have vacuum output only when \(a\) is a scalar vacuum and \(i=0\), in which case the total input weight is the weight of \(b\). Therefore (19) descends to split linear maps

\[
\boxed{
A_0^{\mathrm{pres}}(B)
\xrightarrow{\ s_B\ }
A_0^{\mathrm{pres}}(T)
\xrightarrow{\ r_B\ }
A_0^{\mathrm{pres}}(B),
\qquad r_Bs_B=1.
}
\tag{26}
\]

The proof applies before and after reduction at either prime. No associative product on the target presentation is needed.

## Exact tensor criterion for the coordinate span

Use the fixed-coordinate states \(E_m\) of the coordinate-module theorem, with

\[
Z_D(t)=U_D\bigl(x+t(x^{-1}+x^{-2})\bigr)\mathbf1
=\sum_{m\ge0}E_m^Dt^m.
\tag{27}
\]

Coordinate action on the tensor product gives the actual identity

\[
E_m^T=\sum_{i+j=m}E_i^A\otimes E_j^B.
\tag{28}
\]

All components of \(E_i^A\) have positive weight when \(i>0\). Thus

\[
r_B(E_m^T)=E_m^B,
\qquad r_A(E_m^T)=E_m^A.
\tag{29}
\]

Let

\[
\mathscr E_D=\operatorname{span}_k\{[E_m^D]:m\ge0\}
\subset A_0^{\mathrm{pres}}(D)\otimes_Rk.
\tag{30}
\]

There is also a natural surjection of vector spaces

\[
\bigl(A_0^{\mathrm{pres}}(A)\otimes k\bigr)
\otimes_k
\bigl(A_0^{\mathrm{pres}}(B)\otimes k\bigr)
\longrightarrow A_0^{\mathrm{pres}}(T)\otimes k,
\quad [a]\otimes[b]\longmapsto[a\otimes b].
\tag{31}
\]

For well-definedness, generalized circles from a single factor are total circles by inserting the other factor's vacuum in the first input. The factor Hasse relations follow integrally from the triangular circle identities

\[
(a\otimes\mathbf1)\circ_{r-1}(\mathbf1\otimes b)
=\sum_{j=0}^{\min(\mathrm{wt}(a),r)}
\binom{\mathrm{wt}(a)}j
T_A^{(r-j)}a\otimes b\qquad(r\ge1).
\tag{32}
\]

The coefficient of \(T_A^{(r)}a\otimes b\) is one. Induction on \(r\), or the integral generating identity \((1+z)^{\mathrm{wt}(a)}(1+z)^{-\mathrm{wt}(a)}=1\), gives exactly the factor divided-translation relation. The other factor is the same. This proves (31) without dividing an integer.

Equations (26), (28), and (31) now prove the useful finite criterion

\[
\boxed{
\dim_k\mathscr E_T<\infty
\quad\Longleftrightarrow\quad
\dim_k\mathscr E_A<\infty
\text{ and }\dim_k\mathscr E_B<\infty.
}
\tag{33}
\]

If the two dimensions on the right are \(d_A,d_B\), then

\[
\max(d_A,d_B)\le\dim_k\mathscr E_T\le d_Ad_B.
\tag{34}
\]

The upper bound uses the image of \(\mathscr E_A\otimes\mathscr E_B\) under (31), which contains every coefficient (28). The lower bound follows from the two retractions. This is an actual relation-space argument, not a statement about the scalar zero-mode eigenvalues alone.

## Unit-paired primary support does not bound the full span

Fix either prime. Let \(H_{\mathrm{bad}}\) be the accepted [minimal bad coordinate hull](minimal-coordinate-countermodel.md) of the actual holomorphic lattice VOA \(V_{E_8^{\oplus3}}\). It has finite free grades, normalized integral pairing, full coordinate stability, and

\[
(H_{\mathrm{bad}}/C_2(H_{\mathrm{bad}}))\otimes_Rk
\twoheadrightarrow\Gamma_k(x),
\qquad [q_m]\longmapsto x^{[m]},
\tag{35}
\]

with a splitting of the coordinate map. Its reduced linear level-zero presentation also maps onto \(\operatorname{Bin}_k\). Under that map \([E_m]\) goes to \(\binom Xm\): the universal Virasoro Zhu polynomial of \(E_m\) is determined by its value \(\binom hm\) on every highest-weight top, as in (9) of the coordinate-module theorem. Thus

\[
\dim_k\mathscr E_{H_{\mathrm{bad}}}=\infty.
\tag{36}
\]

Let \(L\) be the standard integral coordinate-stable form of another copy of \(V_{E_8^{\oplus3}}\), and set

\[
T=L\otimes_RH_{\mathrm{bad}}.
\tag{37}
\]

This is an actual normalized coordinate-stable vertex model of the strongly rational holomorphic target \(V_{E_8^{\oplus6}}\), with its original total conformal vector. It is not asserted to be maximal.

For every \(h\ge1\), choose \(\alpha_h\in E_8^{\oplus3}\) with \((\alpha_h,\alpha_h)=2h\). Such vectors exist at every weight by the four-square argument already used in the minimal-hull note: a representation of \(2h\) as four squares has even coordinate sum, hence lies in \(D_8\subset E_8\). The actual states

\[
a_h=e^{\alpha_h}\otimes\mathbf1,
\qquad
b_h=e^{-\alpha_h}\otimes\mathbf1
\tag{38}
\]

are Virasoro primary for the **total** conformal structure, and their leading vacuum contraction is a unit:

\[
(a_h)_{2h-1}b_h=\epsilon_h\mathbf1,
\qquad \epsilon_h\in R^\times.
\tag{39}
\]

Their pairing block is unimodular, and their lines are primitive in \(T\). Since the positive-weight Virasoro vacuum module has no nonzero primary vector at this central charge, they are nonconformal states. Thus (37) has actual primitive unit-paired nonconformal primaries in every positive weight, a stronger hypothesis than eventual primary support and integral zero-mode eigenvalues.

Nevertheless (26), (29), and (36) give

\[
\boxed{\dim_k\mathscr E_T=\infty.}
\tag{40}
\]

The full coordinate \(C_2\)-tower also survives. The tensor coordinate states satisfy

\[
q_m^T=\sum_{i+j=m}q_i^L\otimes q_j^{H_{\mathrm{bad}}}.
\tag{41}
\]

Apply the degree-zero augmentation on \(L/C_2(L)\) in (21), followed by (35). Every term in (41) except \(i=0\) vanishes, so the resulting map sends \([q_m^T]\) to \(x^{[m]}\). Consequently

\[
\boxed{
\Gamma_k(x)\hookrightarrow(T/C_2(T))\otimes_Rk
\twoheadrightarrow\Gamma_k(x)
\quad\text{is split}.
}
\tag{42}
\]

This treats every actual mixed negative-product witness in \(T\), because the map is defined on the full quotient (21). In particular no coordinate digit can vanish by adding products involving the abundant unit-paired primaries in the first tensor factor.

The weight-six calculation gives an explicit view of the missing complementary output in this model. Choose the weight-one pair from (38), with unit contraction normalized to one. Its actual \(x=a_{-5}b\) lies entirely in the first factor, so \(r_{H_{\mathrm{bad}}}(x)=0\). For its rational projection \(w\) onto the total vacuum Virasoro summand, \(r_{H_{\mathrm{bad}}}(w)\) is obtained by replacing each negative total Virasoro mode in (8) by the second factor's corresponding mode. Therefore

\[
r_{H_{\mathrm{bad}}}\bigl((1-\rho)x\bigr)
=-r_{H_{\mathrm{bad}}}(w),
\qquad
\lambda_3\bigl(r_{H_{\mathrm{bad}}}(w)\bigr)
=\frac{191}{2011112}\in\mathbb Z_{(3)}^\times.
\tag{43}
\]

Equation (43) is an equality of rational states and scalars; it does not assert separate integral membership of the projected pieces. It exhibits the exact returning complement to the unit leading scalar. Clearing the projection denominator or erasing that complement changes the actual relation being tested.

## Remaining mixed requirement

The new boundary excludes three shortcuts: primitive nonconformal pair existence, even in every weight; reading a unit coefficient only after rational vacuum projection; and expecting maximality to make that projection integral. Each fails in an actual target model or an explicit universal product calculation.

A sufficient mixed mechanism must control the **whole** negative-product or generalized-circle relation, including its nonconformal output, with coefficients that remain primitive modulo the relevant prime. The tensor criterion (33) makes this requirement concrete: improving only one conformal tensor factor cannot bound the total coordinate span while another factor retains its tower. No uniform full mixed relation, universal finite bottom bound, or counterexample to Lin–Pei is obtained here.

The accompanying [symbolic certificate](mixed-primary-coordinate-boundary.py) verifies the actual Ward row, the complete rational projection, its three Newton coefficients, and the exact valuation normalizations in (14), at symbolic \(c=24n\). It uses the existing Virasoro commutator routine without rerunning its earlier certificate. The tensor and relation-space arguments above are integral algebraic proofs.
