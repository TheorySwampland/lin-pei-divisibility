# Affine BPZ duality and the oscillator orientation line

Affine BPZ duality gives a canonical square trivialization of the finite critical determinant line. It also pairs the determinant lines of opposite centered momenta. These are genuine finite orientation data, but their extension to the polarized null-ray Fock product retains the eta character.

The precise distinction is visible at a finite cutoff: the \(2n\)-th power of every centered finite Fock supercharacter is invariant under \(\tau\mapsto\tau+1\), for every integer \(D\). The vacuum normalization that gives the prescribed infinite product contributes exactly \(\exp(2\pi i nD/12)\). Thus the missing phase is located in the infinite vacuum normalization, rather than in an unperformed cancellation of finite BRST pairs.

The zero-momentum Clifford module is kept separate throughout. Adding its uninserted supertrace would change the observable. The new derivations below have not received an independent proof review.

## Original finite complex and sign

Let \(C_\alpha\) be the original relative BRST complex at total conformal weight zero, with differential \(Q_B\) and ghost degree \(g\). It is finite-dimensional in each fixed momentum. Put
\[
Q=e+(n-1)f,\qquad
K_\beta=C_{Q+\beta}[1],\qquad
K_\beta^r=C_{Q+\beta}^{r+1},
\qquad d_K=-Q_B.
\tag{1}
\]
This shift is bookkeeping: it retains the same differential and cohomology up to their degree labels. In particular,
\[
\chi(K_\beta)
=\sum_g(-1)^{g+1}\dim H^g(C_{Q+\beta})
=c(-\beta^2/2).
\tag{2}
\]

Use the relative BPZ pairing with the \(c_0\) insertion,
\[
B_{\rm rel}(x,y)=B_{\rm abs}(x,c_0y).
\tag{3}
\]
It pairs \(C_\alpha^g\) with \(C_{2Q-\alpha}^{2-g}\). Normalize the physical ghost pairing on \(c_1\)-states to one.

The sign is essential. With \(g+h=2\),
\[
\boxed{
B_{\rm rel}(x,y)=(-1)^{(g-1)(h-1)}B_{\rm rel}(y,x).
}
\tag{4}
\]
One can derive this directly from the absolute ghost-number-three BPZ form. Move \(c_0\) across that form using \(c_0^\dagger=-c_0\), including the ghost parity sign. Reversing the two remaining arguments gives \((-1)^{g+1}\), equal to the sign in (4).

The differential compatibility is
\[
B_{\rm rel}(Q_Bx,y)=(-1)^g B_{\rm rel}(x,Q_By).
\tag{5}
\]
The possible \(\{Q_B,c_0\}\) term pairs to zero because both arguments remain in \(\ker b_0\), whereas a nonzero absolute ghost pairing requires the missing \(c_0\) zero mode. After (1), equations (4)–(5) become the ordinary degree-zero graded-symmetric duality
\[
\boxed{K_{-\beta}\simeq K_\beta^\vee.}
\tag{6}
\]

At \(\beta=0\), the algebraic quartet contraction gives
\[
H^0(K_0)\simeq W:=V_n,\qquad H^r(K_0)=0\quad(r\ne0).
\tag{7}
\]
The induced pairing on \(W\) is its symmetric invariant bilinear form. It is not alternating. The ghost shift in (1) does not turn the physical critical space into a symplectic vector space or force \(D=\dim W\) to be even.

## Finite determinant line

Define the determinant line, with its usual parity retained separately, by
\[
\lambda_\beta=\det K_\beta
=\bigotimes_r(\det K_\beta^r)^{(-1)^r}.
\]
Then (6) induces a canonical evaluation
\[
\boxed{\lambda_\beta\otimes\lambda_{-\beta}\longrightarrow\mathbb C.}
\tag{8}
\]
This agrees with determinant cancellation on cohomology; acyclic pairs do not leave an unexplained extra factor.

At the fixed momentum,
\[
\lambda_0\simeq\det W.
\]
The determinant of the actual symmetric form \(B_W\) is a nonzero element
\[
\det B_W\in(\det W^*)^{\otimes2}.
\]
It gives
\[
\boxed{\lambda_0^{\otimes2}\simeq\mathbb C}
\tag{9}
\]
on the underlying ordinary line. Its determinant parity remains \(D\bmod2\).

Equation (9) is a square trivialization, not a distinguished nonzero vector of \(\lambda_0\). A unit volume is a choice of \(v\in\det W\) satisfying \((\det B_W)(v,v)=1\); there are two such choices. An orthogonal reflection of \(W\) interchanges them. Hence the orthogonal-duality data alone cannot select one naturally. The even power \(\lambda_0^{2n}\) is canonically trivialized using (9), but this is a finite zero-sector determinant statement.

In a family, changing a unit orientation can contribute only a \(\{\pm1\}\)-valued character. Its \(2n\)-th power is identically one. Thus finite quadratic-line orientation choices cannot alter the character of the completed \(2n\)-th power, even before asking whether an orientation has been selected canonically.

There is no Pfaffian of the symmetric matrix \(B_W\) that supplies a missing volume. A Pfaffian requires a skew form or an additional skew operator. Artificially doubling \(W\) to \(W\oplus W^*\) supplies a hyperbolic skew form, but it also changes the space under consideration.

## Finite polarization and dihedral orientation

Consider one paired nonzero sector after taking cohomology:
\[
W_+\oplus W_-,\qquad W_-\simeq W_+^*.
\]
Its ordered determinant is canonically trivialized by evaluation. Exchanging the two polarizations changes that ordered volume by
\[
(-1)^{D^2}=(-1)^D.
\tag{10}
\]
For general finite complexes the same statement uses their Euler parity.

The polarized Clifford module is \(\Lambda^\bullet W_+\). A scalar particle-hole reflection requires orientation data. Before choosing a volume, the canonical Hodge operator is line valued:
\[
*:\Lambda^jW\longrightarrow
\Lambda^{D-j}W\otimes(\det W)^*.
\tag{11}
\]
In an orthogonal basis its square is
\[
\boxed{
*^2|_{\Lambda^jW}
=(-1)^{j(D-j)}\,I\otimes\det B_W.
}
\tag{12}
\]
Thus (9) supplies the square of the orientation line and the finite exchange sign, while a numerical Hodge reflection requires a chosen unit volume. This is actual finite dihedral data; it does not supply an additional factor of three.

No identification of these dualities with a recentered VOA product or Lie bracket is used.

## The actual null ray

Take \(\beta=mf\), \(m\in\mathbb Z\). Every momentum \(Q+mf\) has \(e\)-coordinate one. Its light-cone quartet coefficients are nonzero, and the same null physical gauge gives
\[
H^0(K_{mf})\simeq W,\qquad
H^r(K_{mf})=0\quad(r\ne0).
\tag{13}
\]
The null screening from [the screening construction](brst-screening-repair.md#null-screening-isomorphism) supplies actual isomorphisms between consecutive full Fock and BRST sectors. Thus the repetition of \(W\) on this ray is realized by the original complexes.

The ground-state BPZ sign can also be recorded explicitly. Choose the hyperbolic-lattice cocycle
\[
\epsilon(ae+bf,a'e+b'f)=(-1)^{ba'}
\]
and normalize \(B(\mathbf1,e^{2Q})=1\). Since \(e^\alpha\) is primary of weight \(h_Q(\alpha)\),
\[
B(e^\alpha,e^{2Q-\alpha})
=(-1)^{h_Q(\alpha)}\epsilon(\alpha,2Q-\alpha).
\]
For \(\alpha=Q+mf\), this is \((-1)^m\). The physical null-ray pairing is consequently
\[
\boxed{B_m=(-1)^m B_W}
\tag{14}
\]
in this gauge. Changing the lattice basis convention moves this scalar into the duality maps; it does not change the index or the oscillator number operator, which uses evaluation and coevaluation together.

## Polarized Fock construction

For a finite mode cutoff \(N\), take the positive null-ray polarization
\[
P_N=\bigoplus_{m=1}^N K_{mf}.
\]
The parity-reversed symmetric algebra, with the induced BRST differential, is the completed exterior/symmetric Fock construction on \(P_N\). Each fixed momentum-energy coefficient is finite. Its cohomology is
\[
\mathcal F_N=\bigotimes_{m=1}^N\Lambda^\bullet W_m,
\qquad W_m\simeq W.
\tag{15}
\]
Acyclic BRST pairs cancel coefficient by coefficient, so the nonzero-mode supercharacter is exactly
\[
\operatorname{Str}_{\mathcal F_N}q^{\sum mN_m}
=\prod_{m=1}^N(1-q^m)^D.
\tag{16}
\]
Here \(N_m\) is exterior degree in the \(m\)-th factor. The energy in (16) is the null-momentum grading used by the Borcherds product, not the total worldsheet \(L_0\), which is zero on each relative complex.

The symmetric normal-ordering choice is
\[
H_N=\sum_{m=1}^N m\left(N_m-\frac D2\right).
\tag{17}
\]
It is determined by the requirement that particle-hole exchange sends \(H_N\) to \(-H_N\). Therefore
\[
\boxed{
Z_N(\tau)=\operatorname{Str}q^{H_N}
=q^{-D N(N+1)/4}\prod_{m=1}^N(1-q^m)^D.
}
\tag{18}
\]

For the finite translation \(T:\tau\mapsto\tau+1\),
\[
Z_N(\tau+1)=
(-1)^{D N(N+1)/2}Z_N(\tau).
\]
Consequently
\[
\boxed{Z_N(\tau+1)^{2n}=Z_N(\tau)^{2n}}
\tag{19}
\]
for every \(D,n,N\). This does not require Lin–Pei divisibility.

The finite particle-hole operators themselves have no invertible limit in the positive-energy Fock completion. They take the empty vacuum to the state with all \(DN\) modes occupied, of excitation energy
\[
D\sum_{m=1}^Nm=\frac{DN(N+1)}2.
\tag{20}
\]
For \(D>0\), these images leave every bounded-energy subspace. In the coefficientwise positive-energy completion they tend to zero, not to an invertible vacuum image. Thus finite dihedral reflection cannot be passed to the infinite polarization by simply taking this cutoff limit.

## Vacuum normalization and the exact residual phase

The nonzero-mode product converges for \(|q|<1\), but the vacuum powers in (18) do not stabilize. The normalization giving the prescribed eta completion is
\[
R_N(\tau)=q^{D N(N+1)/4+D/24}.
\tag{21}
\]
Then
\[
\boxed{
\lim_{N\to\infty}R_N(\tau)Z_N(\tau)
=q^{D/24}\prod_{m\ge1}(1-q^m)^D
=\eta(\tau)^D.
}
\tag{22}
\]
The usual zeta description is the same calculation:
\(-\tfrac D2\sum_{m\ge1}^{\rm reg}m
=-\tfrac D2\zeta(-1)=D/24\).
Equation (21) makes the comparison explicit without treating an infinite determinant as a finite one.

Although (19) is trivial for every cutoff, the normalizing factor has
\[
\boxed{
\frac{R_N(\tau+1)^{2n}}{R_N(\tau)^{2n}}
=\exp\left(\frac{2\pi i\,nD}{12}\right).
}
\tag{23}
\]
The integer \(nD\,N(N+1)/2\) drops out. All of the residual translation phase is therefore carried by the vacuum normalization that matches the original scalar Borcherds lift.

The second isotropic ray supplies the same calculation in the other modular variable. The nonisotropic factor is the invariant Hecke-polynomial part from [the scalar lift](brst-denominator.md#scalar-product). Hence the completed \(2n\)-th power retains precisely
\[
\boxed{\chi_\eta^{\,nD}}
\tag{24}
\]
in either \(SL_2(\mathbb Z)\) variable.

The canonical finite trivialization of \(\lambda_0^{2n}\) from (9) and the cutoff identity (19) both hold before this step. Neither identifies the renormalization line in (21) with the trivial equivariant line. That identification would have to kill the explicitly computed phase (23).

## A genuine Pfaffian line has the same phase

There is a geometric realization of the one-copy oscillator factor with its square-root structure already supplied. In [Freed, *On Determinant Line Bundles*, §3–4](https://people.math.harvard.edu/~dafr/detsur.pdf), the periodic-periodic chiral Dirac family on elliptic curves has a canonical Pfaffian line and flat connection. Its full Pfaffian section is zero because of the kernel; Proposition 4.5 computes the reduced Pfaffian as \(\sqrt{\operatorname{Im}\tau}\,\eta(\tau)\). The kernel line is retained separately. Equation (4.9) gives
\[
s^4=\eta(\tau)^4\,d\tau.
\tag{25}
\]
The metaplectic action on the flat section has the order-24 eta character, with the phase also expressed by the Dirac holonomy formula.

Thus canonical square-root geometry, a flat connection, and a specified kernel line do not force the oscillator character to vanish. Taking \(D\) copies and then the \(2n\)-th power retains the phase in (23). This is a concrete Pfaffian model of the same oscillator factor, not an assumed geometric realization of every VOA correlator.

## Zero mode is a separate object

The fixed centered sector \(\beta=0\) is \(W=V_n\), with the finite determinant line (9). It is not one of the positive-frequency factors in (15)–(22).

If one additionally quantizes \(\mathrm{Cl}(W,B_W)\) and takes an uninserted graded supertrace, the result is zero whenever \(D>0\). Indeed, there is \(w\in W\) with \(B_W(w,w)\ne0\); its Clifford action is an invertible odd operator and identifies the even and odd parts of any finite graded module. Their superdimensions cancel.

To get a nonzero zero-mode functional one must insert an appropriate saturation or retain its spinor/Pfaffian orientation line. Such a choice is extra data. It cannot silently replace the nonzero coefficient \(D\), and multiplying the desired oscillator product by a vanishing zero-mode supertrace would change the observable.

## Research consequence

Affine self-duality supplies actual finite determinant cancellation, an orthogonal square trivialization, and a line-valued reflection with explicit signs. The original complexes also give the polarized nonzero-mode Fock product. The exact cutoff comparison shows where these finite statements stop: the eta vacuum normalization has the residual character \(\chi_\eta^{nD}\).

A successful phase argument must construct a compatible trivialization of that renormalization line using additional VOA data, or a specified anomaly-inflow datum that cancels (23). Finite pair cancellation, a square root, flatness, or adding the zero-mode Clifford supertrace does not perform that task.
