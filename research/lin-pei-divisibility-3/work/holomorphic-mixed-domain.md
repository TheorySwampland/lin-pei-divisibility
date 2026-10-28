# The mixed domain of the holomorphic witness

The literal cleared holomorphic witness has an exact obstruction to being divided through the intrinsic selected module. At a DVR above three, put
\[
K_\omega=3S+I_\omega=3L_e,\qquad
Q_\omega=S/K_\omega.
\]
The class
\[
\mathfrak o_\gamma=
\left[\frac{\gamma\omega}{3}\right]
\in L_e/O(S;L_e)
\]
vanishes precisely when \(\gamma\omega\) has a full state-level circle representation whose every right factor \(v\) satisfies \(v/3\in L_e\). It is a canonical connecting class of an actual coefficient extension, is killed by three, and preserves the original scalar \(\gamma\).

Only right weights divisible by three, including weight zero, can contribute. On the conditional branch \(S_1=0\), \((I_\omega)_0\subset3R\mathbf1\), a weight-two state detector sends \(\mathfrak o_\gamma\) to \(\gamma\omega\bmod3S_2\). Thus a unit-cleared witness cannot have the requested mixed domain on that branch. This does not assert that every seed satisfies the stated vacuum-ideal condition, or that the actual clearing scalar is a unit.

These thirteenth-batch author derivations await independent review. The [literal holomorphic source](holomorphic-trace-source.md) supplies the witness, and the [selected stress module](selected-stress-module.md) supplies the intrinsic module and its full ideal. The ordinary circle is Zhu's original residue operation; see [Zhu, *Modular invariance of characters of vertex operator algebras*, §2](https://www.ams.org/jams/1996-9-01/S0894-0347-96-00182-8/S0894-0347-96-00182-8.pdf). The integral coefficient and obstruction assertions below are proved directly.

## The intrinsic divisible-right lattice

Let \(R\) be the original characteristic-zero DVR above three. Retain its possible ramification, and put \(A=R/3R\). The original conformal seed \(S\) has finite free grades, full mode closure, Hasse translation and the accepted coordinate action. Let
\[
I=I_\omega,\qquad
L_e=S+\frac1{12}I.
\tag{1}
\]
Since four is a unit in \(R\),
\[
L_e=S+\frac13I,\qquad
3L_e=3S+I\subset S.
\tag{2}
\]
Consequently
\[
\boxed{
v/3\in L_e
\quad\Longleftrightarrow\quad
v\in K_\omega:=3S+I.
}
\tag{3}
\]
This is an equality of the actual lattices. In particular, an arbitrary primal state is not declared divisible in \(L_e\).

The state ideal contains
\[
\omega_1v=h\,v\in I
\qquad(v\in S_h).
\tag{4}
\]
If \(3\nmid h\), then \(h\) is a unit in \(R\), so
\[
S_h=I_h=(K_\omega)_h,
\qquad
(L_e)_h=\frac13S_h.
\tag{5}
\]
For such a state the explicit selected expression is
\[
\frac v3=\frac{4}{h}\frac{\omega_1v}{12}\in L_e.
\tag{6}
\]
Thus every nonzero right weight prime to three is automatically admissible.

The quotient
\[
Q_\omega=S/(3S+I)
\tag{7}
\]
is an actual vertex-algebra quotient and an actual \(S\)-module. It is killed by three and supported in weights divisible by three:
\[
(Q_\omega)_h=0\qquad(3\nmid h).
\tag{8}
\]
A weight divisible by three is only a possible obstruction; its actual class in (7) can still vanish.

There is also the actual coefficient extension
\[
\boxed{
0\longrightarrow L_e
\longrightarrow \frac13S
\xrightarrow{\ q\ }Q_\omega
\longrightarrow0,
\qquad
q(v/3)=v\bmod(3S+I).
}
\tag{9}
\]
All modules and maps retain the original modes, Hasse translations and coordinate action.

## The circle on the right-domain quotient is zero

For homogeneous \(u\in S_h\), use the full state operation
\[
u\circ m
=\operatorname{Res}_z\frac{(1+z)^h}{z^2}Y(u,z)m
=\sum_{j=0}^{h}\binom hj u_{j-2}m.
\tag{10}
\]
No individual homogeneous component of this generally inhomogeneous state is discarded.

The conformal vector is zero in \(Q_\omega\). Hence every Virasoro mode is zero there, in particular \(T=0\) and \(L_0=0\). Translation covariance gives
\[
\partial_zY(\bar u,z)=Y(T\bar u,z)=0.
\]
Thus the only possibly nonzero mode indices on this quotient are
\[
\bar u_m\ne0\quad\Longrightarrow\quad m\equiv-1\pmod3.
\tag{11}
\]
This uses the fact that an integer prime to three is a unit in \(R/3R\), and remains valid after ramification.

If \(3\nmid h\), the left state \(\bar u\) is zero by (8). If \(h=3a\), reduction of the integer binomial coefficients gives
\[
\binom{3a}{j}\equiv0\pmod3
\qquad(3\nmid j).
\tag{12}
\]
The surviving terms of (10) would therefore have \(j\equiv0\pmod3\), hence mode index \(j-2\equiv1\pmod3\), incompatible with (11). Consequently
\[
\boxed{u\circ q=0\quad\text{for every }u\in S,\ q\in Q_\omega.}
\tag{13}
\]
In particular,
\[
O(S):=\operatorname{span}_R\{u\circ v:u,v\in S\}
\subset K_\omega.
\tag{14}
\]

This does not make \(Q_\omega\) a trivial vertex algebra. Its modes of index \(2\bmod3\) and its Hasse translations of order divisible by three may survive. Equation (13) concerns the specified ordinary circle only.

## The literal mixed-circle complex

For any of the actual coefficient modules \(M\) in (9), define the two-term labelled residue complex
\[
\mathcal Z_1(S;M)
=\bigoplus_{h\geq0}S_h\otimes_R M
\xrightarrow{d_\circ}
\mathcal Z_0(S;M)=M,
\qquad
d_\circ(u\otimes m)=u\circ m.
\tag{15}
\]
The direct sum in the first factor records the left weight used in (10). Ordinary tensor bilinearity is imposed; scalar coefficients may move between the two factors. Write
\[
O(S;M)=\operatorname{im}d_\circ,\qquad
H_0\mathcal Z(S;M)=M/O(S;M).
\tag{16}
\]
This is the literal full-state circle presentation. It is not substituted for a complete geometric derived current complex.

Each \(S_h\) is \(R\)-free, so (9) gives a termwise exact sequence of these two-term complexes. By (13), the quotient differential is zero. Its connecting map is therefore
\[
\boxed{
\begin{aligned}
\delta_{\rm dom}:
\bigoplus_{h\geq0}S_h\otimes_R Q_\omega
&\longrightarrow L_e/O(S;L_e),\\
u\otimes\bar v
&\longmapsto
\left[\frac{u\circ v}{3}\right].
\end{aligned}
}
\tag{17}
\]
The numerator belongs to \(K_\omega=3L_e\) by (14), so the displayed state belongs to \(L_e\). Changing \(v\) by \(k\in K_\omega\) changes it by
\[
u\circ(k/3)\in O(S;L_e).
\]
This proves the full balancing and lift independence of (17).

The relevant part of the long exact sequence is
\[
\begin{aligned}
H_1\mathcal Z(S;\tfrac13S)
&\longrightarrow
\bigoplus_hS_h\otimes_RQ_\omega
\xrightarrow{\delta_{\rm dom}}
L_e/O(S;L_e)\\
&\longrightarrow
(\tfrac13S)/O(S;\tfrac13S)
\longrightarrow Q_\omega
\longrightarrow0.
\end{aligned}
\tag{18}
\]
No assertion about an integral associative Zhu algebra or its flatness is needed.

## The exact obstruction with the original clearing scalar

Retain the literal finite witness
\[
W_\gamma=\sum_i u_i\otimes v_i,
\qquad
d_\circ W_\gamma=\gamma\omega,
\qquad
0\ne\gamma\in R.
\tag{19}
\]
Its inputs can be separated into homogeneous components by bilinearity, without changing the state equality or \(\gamma\). Every output component of (10) remains.

Project only the right factor:
\[
\overline W_\gamma
=\sum_i u_i\otimes\bar v_i
\in\bigoplus_hS_h\otimes_RQ_\omega.
\tag{20}
\]
Then
\[
\boxed{
\delta_{\rm dom}(\overline W_\gamma)
=
\mathfrak o_\gamma
:=
\left[\frac{\gamma\omega}{3}\right]
\in L_e/O(S;L_e).
}
\tag{21}
\]
The selected state \(\omega/3=4e\) is already in \(L_e\); the original scalar \(\gamma\) has not been canceled.

There are three distinct questions.

* Every displayed \(v_i\) satisfies (3): the given terms divide directly.
* The combined chain \(W_\gamma\) lies in
  \[
  \mathcal Z_1(S;K_\omega)
  =\bigoplus_hS_h\otimes_RK_\omega.
  \]
  This holds exactly when (20) vanishes, and allows bilinear regrouping of the displayed terms.
* A different full state witness for the same \(\gamma\omega\) has that mixed domain. This holds exactly when (21) vanishes.

For the last assertion, multiplication by three is an isomorphism of the actual coefficient modules \(L_e\to K_\omega\), and it intertwines their circle maps. Hence
\[
3\,O(S;L_e)=O(S;K_\omega).
\]
It follows that
\[
\boxed{
\begin{aligned}
\mathfrak o_\gamma=0
&\Longleftrightarrow
\gamma\omega\in O(S;K_\omega)\\
&\Longleftrightarrow
\gamma\omega=\sum_j a_j\circ k_j,\qquad
k_j\in K_\omega,\quad k_j/3\in L_e.
\end{aligned}
}
\tag{22}
\]
A mixed primitive for \(\gamma\omega/3\) gives the displayed witness by multiplying every right factor by three, and conversely.

Changing \(W_\gamma\) to another literal witness changes it by an actual full-state cycle \(Z\in\ker d_\circ\). Its right residue belongs to the kernel of (17), by (18). Thus (21) is independent of the witness with fixed \(\gamma\). More explicitly, a replacement exists exactly when there is such a cycle with
\[
W_\gamma-Z\in\mathcal Z_1(S;K_\omega).
\tag{23}
\]
A cycle is not declared to be a boundary in a larger physical current complex. Equation (23) is the exact freedom of replacing one full-state circle witness by another.

Finally,
\[
\boxed{3\mathfrak o_\gamma=0.}
\tag{24}
\]
Indeed, \(\gamma\omega=d_\circ W_\gamma\) already belongs to \(O(S;S)\subset O(S;L_e)\). This gives an annihilator of the obstruction, not permission to divide the original witness scalar.

## A finite state matrix for the remaining right factor

Choose \(N\) so that every term in the retained witness has
\[
\operatorname{wt}u_i+\operatorname{wt}v_i+1\leq N.
\]
For an actual graded module \(M\), put
\[
\mathcal Z_{1,\leq N}(S;M)
=\bigoplus_{h+k+1\leq N}S_h\otimes_RM_k,
\qquad
\mathcal Z_{0,\leq N}(S;M)=\bigoplus_{r=0}^N M_r.
\tag{25}
\]
The circle map preserves this bound, since the output weight of its \(j\)-term is
\[
h+k-j+1,\qquad 0\leq j\leq h.
\tag{26}
\]
Thus every inhomogeneous component is present in the finite target of (25).

Define the finite obstruction module
\[
\boxed{
\mathcal D_N
=
\frac{d_\circ\mathcal Z_{1,\leq N}(S;S)}
{d_\circ\mathcal Z_{1,\leq N}(S;K_\omega)}.
}
\tag{27}
\]
Its numerator is contained in \((K_\omega)_{\leq N}\) by (14), and it is killed by three because \(3S\subset K_\omega\). It is a finite \(R/3R\)-module. The exact class
\[
\theta_{\gamma,N}=
\gamma\omega
\bmod d_\circ\mathcal Z_{1,\leq N}(S;K_\omega)
\in\mathcal D_N
\tag{28}
\]
vanishes precisely when a witness with the same \(\gamma\) and the same allowed state bound can be replaced by a good-right witness.

The finite source quotient is
\[
\frac{\mathcal Z_{1,\leq N}(S;S)}
{\mathcal Z_{1,\leq N}(S;K_\omega)}
\cong
\bigoplus_{\substack{h+k+1\leq N\\k\equiv0\ (3)}}
S_h\otimes_R(Q_\omega)_k.
\tag{29}
\]
It contains exactly the vacuum right sector and the positive right weights divisible by three. Its connecting image, after scaling the target by three, is (27).

Given bases of the actual grade lattices, the matrix of (25) has the columns
\[
\sum_{j=0}^h\binom hj u_{j-2}v
\]
with their entries in all output grades \(0,\ldots,N\). Solving the boundary equation in that entire matrix gives an actual replacement chain in (22). Testing selected zero modes, or discarding the entries above weight two, does not solve this equation. The sublattices \(I_h\) used in the matrix are the actual ideal grades; they are not assumed to be generated only by mode paths whose intermediate grades lie below \(N\).

Allowing larger state bounds gives the directed system of (27). A failure at one chosen bound need not persist when more actual circle rows are admitted. The unrestricted condition is exactly (22).

There is nevertheless an intrinsic finite marked module without choosing a bound. Put
\[
\mathfrak a_{\rm hol}
=\{r\in R:r\omega\in O(S)\},
\qquad
\mathfrak a_{\rm mix}
=\{r\in R:r\omega\in O(S;K_\omega)\}.
\tag{30}
\]
They are nonzero ideals of the DVR: the first contains \(\gamma\), and the second contains \(3\gamma\). They satisfy
\[
\boxed{
3\mathfrak a_{\rm hol}\subset
\mathfrak a_{\rm mix}\subset
\mathfrak a_{\rm hol}.
}
\tag{31}
\]
Therefore
\[
\boxed{
\mathcal D_\omega=
\mathfrak a_{\rm hol}/\mathfrak a_{\rm mix}
}
\tag{32}
\]
is a finite cyclic \(R/3R\)-module. The class of the original \(\gamma\) vanishes exactly when the unrestricted replacement exists. It embeds into \(L_e/O(S;L_e)\) by
\[
r\longmapsto[r\omega/3].
\]
The increasing marked ideals obtained from finite bounds stabilize because \(R\) is Noetherian. This proves finite realization of the marked condition; no effective universal state bound is claimed.

## The vacuum-right obstruction on the current-free branch

Assume now
\[
S_1=0,\qquad I_0\subset3R\mathbf1.
\tag{33}
\]
In particular the second assumption holds under the proposed condition \(I_0=3R\mathbf1\). It is not imposed on every seed. Under (33),
\[
(K_\omega)_0=3R\mathbf1,\qquad
(L_e)_0=R\mathbf1,\qquad
(L_e)_1=0,\qquad
(L_e)_2=\frac13S_2.
\tag{34}
\]

For a circle with right weight \(k\), its smallest possible output weight is \(k+1\). Thus a mixed circle with a right factor of weight at least two contributes no weight-two component. The only possible right weight in (33) is zero. Creation gives, for \(u\in S_h\),
\[
u\circ\mathbf1=Tu+h\,u.
\tag{35}
\]
Its weight-two part comes only from \(h=2\), since \(S_1=0\), and is \(2u\in S_2\). Hence
\[
\pi_2 O(S;L_e)\subset S_2,
\qquad
\pi_2 O(S;K_\omega)\subset3S_2.
\tag{36}
\]
In fact both inclusions are equalities because two is a unit and the \(h=2\) vacuum rows are available.

The full state projection consequently induces the well-defined detector
\[
\boxed{
L_e/O(S;L_e)
\longrightarrow
(L_e)_2/S_2
\cong S_2/3S_2,
\qquad
[x]\longmapsto3x_2\bmod3S_2.
}
\tag{37}
\]
Its value on the exact domain obstruction is
\[
\boxed{\mathfrak o_\gamma\longmapsto\gamma\omega\bmod3S_2.}
\tag{38}
\]

The conformal vector is primitive in \(S_2\). If \(\omega=\pi u\) for a uniformizer \(\pi\) and \(u\in S_2\), mode closure would make
\[
2\,\operatorname{id}_{S_2}
=\omega_1|_{S_2}
=\pi u_1|_{S_2}
\]
divisible by \(\pi\), impossible on the nonzero finite free module \(S_2\). Therefore \(R\omega\) is saturated in \(S_2\), and
\[
\gamma\omega\in3S_2\quad\Longleftrightarrow\quad\gamma\in3R.
\]
Combining with (38) gives the precise conditional obstruction
\[
\boxed{
S_1=0,\ I_0\subset3R\mathbf1,\ \gamma\omega\in O(S;K_\omega)
\quad\Longrightarrow\quad
\gamma\in3R.
}
\tag{39}
\]
A unit \(\gamma\) is therefore excluded from this mixed domain, even if it is an actual ordinary holomorphic clearing scalar. If an ordinary unit witness exists under (33), then (31) and (39) sharpen to
\[
\mathfrak a_{\rm hol}=R,\qquad
\mathfrak a_{\rm mix}=3R,\qquad
\mathcal D_\omega=R/3R.
\tag{40}
\]
This is conditional; existence of such an ordinary unit witness is not asserted.

## An actual isolation of the vacuum row

Still under (33), collect the terms of \(W_\gamma\) whose right factor is a scalar vacuum and whose left factor has weight two. Absorb those vacuum scalars into the left inputs, and call their sum \(U_2\in S_2\). The full state identity (19), projected only for this calculation, gives
\[
2U_2=\gamma\omega,\qquad U_2=\frac\gamma2\omega.
\tag{41}
\]
Now subtract the entire labelled row, including its higher component:
\[
W_{\rm rem}=W_\gamma-U_2\otimes\mathbf1.
\]
By (35) and (41), the exact full-state boundary is
\[
\boxed{
d_\circ W_{\rm rem}
=-TU_2=-\frac\gamma2T\omega.
}
\tag{42}
\]
Every other original row and every output component remains in \(W_{\rm rem}\). This is an actual chain decomposition, not a zero-mode identity.

Any full-state cycle \(Z\in\ker d_\circ\) has zero aggregate \((h,k)=(2,0)\) component: its weight-two boundary is twice that component and no other row can contribute under (33). Thus \(U_2\) is unchanged by replacing \(W_\gamma\) by a different witness of the same boundary. Its class modulo \(3S_2\) is exactly the persistent vacuum obstruction.

For completeness, the connecting images of the two complete pieces are
\[
\delta_{\rm dom}(U_2\otimes\bar{\mathbf1})
=
\left[\frac{\gamma}{6}T\omega
+\frac{\gamma}{3}\omega\right],
\]
and
\[
\delta_{\rm dom}(\overline W_{\rm rem})
=
\left[-\frac{\gamma}{6}T\omega\right].
\tag{43}
\]
Their descendant terms cancel only after the two original state rows are combined. Removing the descendant from one of them would change the construction.

If the original \(\gamma\) belongs to \(3R\), the isolated vacuum row can be moved into the good-right domain by the literal tensor identity
\[
\boxed{
U_2\otimes\mathbf1
=\frac{\gamma}{6}\omega\otimes3\mathbf1.
}
\tag{44}
\]
The coefficient \(\gamma/6\) is integral under this stated condition. Equation (44) keeps the boundary \(\gamma\omega\) and the descendant term from (42); it does not replace the clearing scalar by \(\gamma/3\). The remaining right residues, including other vacuum rows and positive weights divisible by three, are still measured by (21) and (27). Divisibility of \(\gamma\) by three is therefore necessary here, but is not asserted to be sufficient.

## The possible weight-one channel

When \(S_1\) is nonzero, its states are already in \(K_\omega\) by (5). They give an actual additional weight-two channel. Assuming only \(I_0\subset3R\mathbf1\), define
\[
P_2(S_1)
=\sum_{h\geq1}(S_h)_{h-2}S_1
\subset S_2.
\tag{45}
\]
The full weight formula (26) gives
\[
\boxed{
\pi_2O(S;K_\omega)
=3S_2+P_2(S_1).
}
\tag{46}
\]
A right weight-one state contributes to weight two only in the \(j=h\) term of its circle, with coefficient one. All its other state components remain in the full boundary equation.

Thus the necessary detector in this case is
\[
\gamma\omega
\bmod\bigl(3S_2+P_2(S_1)\bigr).
\tag{47}
\]
At a fixed bound \(N\), replace the sum in (45) by \(h\leq N-2\). Equation (47) identifies a concrete possible current channel; it does not claim that solving this projected equation solves the full finite matrix (25).

## The interface with the actual current transport

All maps above retain the original circle state relation and its actual right insertion module. They solve the mixed-domain question at that exact level.

The full elliptic or separating transport still has its actual correction. In the notation of the [cofinite holomorphic transgression](cofinite-holomorphic-transgression.md),
\[
d\Gamma(W)=d_\circ W+\mathcal R_W(q).
\tag{48}
\]
If a good-right replacement \(W'\) is found, \(\Gamma(W')/3\) is defined in the actual \(L_e\)-insertion source, but its boundary is
\[
\gamma\omega/3+\mathcal R_{W'}(q)/3.
\tag{49}
\]
If \(W-W'\) is a circle cycle, its current image can still have boundary
\(\mathcal R_{W-W'}(q)\). It is not silently set to zero. The parent construction retains these current and evaluator corrections.

The completed construction supplies the exact right-domain extension, the connecting class (21), its finite state matrix (27), and the conditional persistent vacuum detector (38). It supplies the literal replacement (44) when its coefficient is integral. No universal good-right witness and no cancellation of the original \(\gamma\) is proved.
